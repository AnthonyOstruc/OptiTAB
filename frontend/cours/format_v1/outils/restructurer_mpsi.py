# -*- coding: utf-8 -*-
"""Aligne la MPSI / MP2I (contexte 42) sur les 20 chapitres du programme officiel
(arrêté du 5 janvier 2021, BO spécial n° 1 du 11/02/2021), consigne du 2026-11-09.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (ajouter '--appliquer' pour écrire)

- thèmes : « Premier semestre » (56) et « Deuxième semestre » (57) ; 58, 59, 60 supprimés ;
- notion 114 gardée (chapitre 1, en cours de refonte) et renommée au titre officiel ;
- les 14 autres anciennes notions (titres non officiels, AUCUN exercice, inactives) sont
  supprimées avec leurs anciens cours et fiches ;
- les 19 chapitres officiels manquants sont créés INACTIFS avec un cours et une fiche vides
  au format v1 (accès « paid »).
Sauvegarde complète (sérialiseur Django, cascades comprises) dans format_v1/sauvegardes/.
"""
import datetime
import sys
from pathlib import Path

from django.contrib.admin.utils import NestedObjects
from django.core import serializers
from django.db import router, transaction

from cours.models import Cours
from curriculum.models import Exercice, MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

SORTIE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
CTX = 42
VIDE = "<!-- optitab:1 -->\n\nEn préparation."
S1 = ["Raisonnement et vocabulaire ensembliste",
      "Compléments de calcul algébrique et de trigonométrie",
      "Nombres complexes",
      "Techniques fondamentales de calcul différentiel et intégral",
      "Nombres réels et suites numériques",
      "Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité",
      "Arithmétique dans l'ensemble des entiers relatifs",
      "Structures algébriques usuelles",
      "Calcul matriciel et systèmes linéaires",
      "Polynômes et fractions rationnelles"]
S2 = ["Analyse asymptotique",
      "Espaces vectoriels et applications linéaires",
      "Matrices",
      "Groupe symétrique et déterminants",
      "Intégration",
      "Dénombrement",
      "Probabilités",
      "Espaces préhilbertiens réels",
      "Procédés sommatoires discrets",
      "Fonctions de deux variables"]

ctx = MatiereContexte.objects.get(id=CTX)
garde = Notion.objects.get(id=114)
anciennes = list(Notion.objects.filter(theme__contexte=ctx).exclude(id=114))
themes_suppr = list(Theme.objects.filter(contexte=ctx).exclude(id__in=[56, 57]))
assert not Exercice.objects.filter(notion__in=anciennes).exists(), "des exercices existent : arrêt"
assert not any(n.est_actif for n in anciennes), "une ancienne notion est active : arrêt"

print("Gardée : 114 →", S1[0])
print("Supprimées :", [(n.id, n.titre) for n in anciennes])
print("Thèmes supprimés :", [(t.id, t.titre) for t in themes_suppr])
print("Créées (inactives) :", len(S1) - 1 + len(S2), "notions")
ref = Cours.objects.filter(notion__theme__contexte_id=25).first()
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    tout = []
    for groupe in (anciennes, themes_suppr):  # un collecteur par modèle
        collecteur = NestedObjects(using=router.db_for_write(Notion))
        collecteur.collect(groupe)
        tout += [o for objets in collecteur.data.values() for o in objets if o not in tout]
    tout += [garde, Theme.objects.get(id=56), Theme.objects.get(id=57)]
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"restructurer_mpsi_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    chemin.write_text(serializers.serialize("json", tout, indent=1), encoding="utf-8")
    with transaction.atomic():
        for n in anciennes:
            n.delete()
        for t in themes_suppr:
            t.delete()
        Theme.objects.filter(id=56).update(titre="Premier semestre", ordre=1)
        Theme.objects.filter(id=57).update(titre="Deuxième semestre", ordre=2)
        Notion.objects.filter(id=114).update(titre=S1[0], theme_id=56, ordre=1)
        for theme_id, liste in ((56, S1), (57, S2)):
            for j, titre in enumerate(liste, 1):
                if titre == S1[0]:
                    continue
                matiere = Theme.objects.get(id=theme_id).matiere
                n = Notion.objects.create(theme_id=theme_id, titre=titre, ordre=j, description="", est_actif=False)
                Cours.objects.create(notion=n, titre=titre, contenu=VIDE, difficulty="medium",
                                     ordre=ref.ordre, access_scope="paid")
                SynthesisSheet.objects.create(notion=n, sheet_type="summary", titre=titre, summary=VIDE,
                                              difficulty="medium", reading_time_minutes=10, access_scope="paid")
    print("Fait. Sauvegarde :", chemin)
    for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
        print(f"thème {t.id} {t.titre}")
        for n in t.notions.order_by("ordre"):
            print(f"   {n.ordre:2} notion {n.id} {n.titre} (actif {n.est_actif})")
