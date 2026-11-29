# -*- coding: utf-8 -*-
"""Crée le squelette (INVISIBLE) de la Physique-Chimie de Seconde sur le site, chapitre par chapitre.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','1']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (le nombre = combien de chapitres créer, dans l'ordre du programme ; ajouter '--appliquer' pour écrire)

Matière « Physique-Chimie » (existante, id 5) + contexte Seconde + thèmes (parties du programme officiel
de l'enseignement commun de Seconde, 2019) + notions, chacune avec un cours et une fiche vides au format v1.
Tout est créé INACTIF (contexte, thèmes, notions) : rien n'apparaît aux élèves avant activation
(outils/activer_pc.py). Relançable sans doublon (get_or_create) : relancer avec un nombre plus grand
pour créer les chapitres suivants.
Consigne du propriétaire (2026-11-20) : « fais le premier chapitre seulement ».
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import Matiere, MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

NIVEAU_2NDE = 18
CTX_MATHS_2NDE = 45
VIDE = "<!-- optitab:1 -->\n\nEn préparation."

PROGRAMME = [
    ("Constitution et transformations de la matière", [
        "Corps purs et mélanges",
        "Solutions aqueuses",
        "Le modèle de l'atome",
        "Vers des entités plus stables",
        "Compter les entités : la mole",
        "Transformations physiques",
        "Transformations chimiques",
        "Synthèse d'espèces chimiques",
        "Transformations nucléaires",
    ]),
    ("Mouvement et interactions", [
        "Décrire un mouvement",
        "Modéliser une action par une force",
        "Le principe d'inertie",
    ]),
    ("Ondes et signaux", [
        "Émission et perception d'un son",
        "Lumière et spectres",
        "Réfraction et dispersion",
        "Lentilles minces et vision",
        "Signaux et capteurs",
    ]),
]

nombre = int(next((a for a in sys.argv[1:] if a.isdigit()), "1"))
a_creer = []
for i, (theme, chapitres) in enumerate(PROGRAMME, 1):
    for j, titre in enumerate(chapitres, 1):
        a_creer.append((i, theme, j, titre))
a_creer = a_creer[:nombre]

ref = Cours.objects.filter(notion__theme__contexte_id=CTX_MATHS_2NDE).first()
matiere = Matiere.objects.get(titre="Physique-Chimie")
print("Matière :", matiere.id, matiere.titre, "| contextes existants :",
      [(c.id, c.titre, c.ordre, c.est_actif) for c in MatiereContexte.objects.filter(matiere=matiere)])
print(f"À créer ({len(a_creer)} chapitre(s)) :", [t for _, _, _, t in a_creer], "| accès des cours de maths 2nde :", ref.access_scope)

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        ctx, cree = MatiereContexte.objects.get_or_create(
            matiere=matiere, niveau_id=NIVEAU_2NDE,
            defaults=dict(titre="Physique-Chimie Seconde", ordre=1, est_actif=False))
        for i, titre_theme, j, titre in a_creer:
            theme, _ = Theme.objects.get_or_create(
                contexte=ctx, titre=titre_theme,
                defaults=dict(matiere=matiere, ordre=i, description="", est_actif=False))
            notion, _ = Notion.objects.get_or_create(
                theme=theme, titre=titre, defaults=dict(ordre=j, description="", est_actif=False))
            Cours.objects.get_or_create(
                notion=notion,
                defaults=dict(titre=titre, contenu=VIDE, difficulty="medium", ordre=ref.ordre, access_scope="paid"))
            SynthesisSheet.objects.get_or_create(
                notion=notion, sheet_type="summary",
                defaults=dict(titre=titre, summary=VIDE, difficulty="medium", reading_time_minutes=10, access_scope="paid"))
    print(f"Contexte {ctx.id} ({'créé' if cree else 'existant'}, {'actif' if ctx.est_actif else 'INACTIF'}) ; nouvelles notions créées INACTIVES")
    for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
        print(f"  thème {t.id} {t.titre}")
        for n in t.notions.order_by("ordre"):
            c = Cours.objects.filter(notion=n).first()
            f = SynthesisSheet.objects.filter(notion=n).first()
            print(f"    notion {n.id} {n.titre} | cours {c.id if c else '-'} | fiche {f.id if f else '-'}")
