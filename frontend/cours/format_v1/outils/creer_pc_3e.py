# -*- coding: utf-8 -*-
"""Crée le squelette (INVISIBLE) de la Physique-Chimie de Troisième (niveau brevet) sur le site, chapitre par chapitre.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','1']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (le nombre = combien de chapitres créer, dans l'ordre du programme ; ajouter '--appliquer' pour écrire)

Matière « Physique-Chimie » (existante, id 5) + contexte Troisième + thèmes (les quatre thèmes du programme
officiel du cycle 4, celui du brevet) + notions, chacune avec un cours et une fiche vides au format v1.
Tout est créé INACTIF (contexte, thèmes, notions) : rien n'apparaît aux élèves avant activation
(outils/activer_pc.py). Relançable sans doublon (get_or_create) : relancer avec un nombre plus grand
pour créer les chapitres suivants.
Consigne du propriétaire (2026-11-24) : « je te laisse faire le niveau brevet en physique-chimie, même principe
et règles que Terminale, Première et Seconde, chapitre par chapitre, sans t'arrêter ».
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import Matiere, MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

NIVEAU_3E = 17
CTX_MATHS_3E = 47
VIDE = "<!-- optitab:1 -->\n\nEn préparation."

PROGRAMME = [
    ("Organisation et transformations de la matière", [
        "États et changements d'état de la matière",
        "Mélanges, solutions et masse volumique",
        "Atomes, molécules et transformations chimiques",
        "Les constituants de l'atome",
        "Les ions et le pH",
        "Acides, bases et métaux",
        "La matière dans l'Univers",
    ]),
    ("Mouvement et interactions", [
        "Décrire un mouvement",
        "Actions mécaniques et forces",
        "Gravitation et poids",
    ]),
    ("L'énergie et ses conversions", [
        "Les formes et les conversions d'énergie",
        "Énergie cinétique et sécurité routière",
        "Circuits électriques : intensité et tension",
        "Résistance et loi d'Ohm",
        "Puissance et énergie électriques",
    ]),
    ("Des signaux pour observer et communiquer", [
        "Les signaux sonores",
        "Les signaux lumineux",
    ]),
]

nombre = int(next((a for a in sys.argv[1:] if a.isdigit()), "1"))
a_creer = []
for i, (theme, chapitres) in enumerate(PROGRAMME, 1):
    for j, titre in enumerate(chapitres, 1):
        a_creer.append((i, theme, j, titre))
a_creer = a_creer[:nombre]

ref = Cours.objects.filter(notion__theme__contexte_id=CTX_MATHS_3E).first()
matiere = Matiere.objects.get(titre="Physique-Chimie")
print("Matière :", matiere.id, matiere.titre, "| contextes existants :",
      [(c.id, c.titre, c.ordre, c.est_actif) for c in MatiereContexte.objects.filter(matiere=matiere)])
print(f"À créer ({len(a_creer)} chapitre(s)) :", [t for _, _, _, t in a_creer], "| accès des cours de maths 3e :", ref.access_scope,
      "| ordre :", ref.ordre)

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        ctx, cree = MatiereContexte.objects.get_or_create(
            matiere=matiere, niveau_id=NIVEAU_3E,
            defaults=dict(titre="Physique-Chimie Troisième", ordre=1, est_actif=False))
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
