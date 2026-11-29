# -*- coding: utf-8 -*-
"""Crée le squelette (INVISIBLE) de la Physique-Chimie de Cinquième sur le site, chapitre par chapitre.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','1']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (le nombre = combien de chapitres créer, dans l'ordre du programme ; ajouter '--appliquer' pour écrire)

Matière « Physique-Chimie » (existante, id 5) + contexte Cinquième + thèmes (les quatre thèmes du programme
officiel du cycle 4, BO n° 31 du 30 juillet 2020 ; liste justifiée dans chantier/5e-pc/ANALYSE_5E_PC.md) + notions, chacune avec un cours et une fiche vides au format v1.
Tout est créé INACTIF (contexte, thèmes, notions) : rien n'apparaît aux élèves avant activation
(outils/activer_pc.py). Relançable sans doublon (get_or_create) : relancer avec un nombre plus grand
pour créer les chapitres suivants.
Consigne du propriétaire (2026-11-25) : « pour la 5e, même chose que la 4e : tu lis tous les cours et exercices
des sites, surtout officiels, les livres et les annales, puis tu fais chapitre par chapitre sans me demander la suite ».
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import Matiere, MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

NIVEAU_5E = 15
CTX_MATHS_5E = 49
VIDE = "<!-- optitab:1 -->\n\nEn préparation."

PROGRAMME = [
    ("Organisation et transformations de la matière", [
        "Masse et volume",
        "Les états physiques de la matière",
        "Les changements d'état",
        "Mélanges et corps purs",
        "Dissolution, solubilité et miscibilité",
        "Les transformations chimiques",
        "Solutions acides, neutres et basiques",
        "Le système solaire",
    ]),
    ("Mouvement et interactions", [
        "Décrire un mouvement",
        "Les actions mécaniques",
    ]),
    ("L'énergie et ses conversions", [
        "Les formes et les conversions d'énergie",
        "Le circuit électrique",
        "Circuits en série et en dérivation",
    ]),
    ("Des signaux pour observer et communiquer", [
        "Sources de lumière et propagation",
        "Ombres, phases de la Lune et éclipses",
    ]),
]

nombre = int(next((a for a in sys.argv[1:] if a.isdigit()), "1"))
a_creer = []
for i, (theme, chapitres) in enumerate(PROGRAMME, 1):
    for j, titre in enumerate(chapitres, 1):
        a_creer.append((i, theme, j, titre))
a_creer = a_creer[:nombre]

ref = Cours.objects.filter(notion__theme__contexte_id=CTX_MATHS_5E).first()
matiere = Matiere.objects.get(titre="Physique-Chimie")
print("Matière :", matiere.id, matiere.titre, "| contextes existants :",
      [(c.id, c.titre, c.ordre, c.est_actif) for c in MatiereContexte.objects.filter(matiere=matiere)])
print(f"À créer ({len(a_creer)} chapitre(s)) :", [t for _, _, _, t in a_creer], "| accès des cours de maths 5e :", ref.access_scope,
      "| ordre :", ref.ordre)

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        ctx, cree = MatiereContexte.objects.get_or_create(
            matiere=matiere, niveau_id=NIVEAU_5E,
            defaults=dict(titre="Physique-Chimie Cinquième", ordre=1, est_actif=False))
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
