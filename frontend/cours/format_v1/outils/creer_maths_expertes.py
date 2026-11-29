# -*- coding: utf-8 -*-
"""Crée l'espace « Maths expertes » (option de Terminale) : matière à part, contexte Terminale, 3 thèmes, 8 chapitres.

Depuis backend/ :
  manage.py shell -c "exec(open(r'<chemin>', encoding='utf-8').read())"            (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

Décision du propriétaire (2026-11-25, audit AUDIT_TLE_MATHS.md) : les maths expertes ne doivent plus être un simple
thème mélangé à la spécialité ; elles forment un espace séparé, comme « Maths – Bases ». L'accès des abonnés se fait
par classe (contenu -> chapitre -> thème -> contexte -> classe) : un contexte Terminale garde le même accès.

Étape 1 (ce script) : matière + contexte + thèmes + les 5 chapitres NOUVEAUX, tout INACTIF, avec cours et fiche vides.
Les chapitres existants 102, 103, 104 (thème 47 de la spécialité, visibles) ne sont PAS touchés ici : ils seront
déplacés et renommés au moment de la bascule (outils/basculer_maths_expertes.py), avec la répartition des exercices.
Relançable sans doublon (get_or_create).
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import Matiere, MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

CTX_SPE_TLE = 25
VIDE = "<!-- optitab:1 -->\n\nEn préparation."

# (thème, [(ordre, titre, notion existante à déplacer ou None)])
PROGRAMME = [
    ("Nombres complexes", [
        (1, "Nombres complexes : point de vue algébrique et équations polynomiales", 102),
        (2, "Nombres complexes : module, argument et forme exponentielle", None),
        (3, "Nombres complexes et géométrie", None),
    ]),
    ("Arithmétique", [
        (1, "Divisibilité, division euclidienne et congruences", 103),
        (2, "PGCD, théorèmes de Bézout et de Gauss", None),
        (3, "Nombres premiers et petit théorème de Fermat", None),
    ]),
    ("Graphes et matrices", [
        (1, "Matrices et graphes", 104),
        (2, "Chaînes de Markov", None),
    ]),
]

spe = MatiereContexte.objects.get(id=CTX_SPE_TLE)
maths = spe.matiere
pc = Matiere.objects.get(titre="Physique-Chimie")
ref = Cours.objects.filter(notion__theme__contexte_id=CTX_SPE_TLE).first()
print("Contexte spécialité :", spe.id, spe.titre, "| niveau :", spe.niveau_id, spe.niveau)
print("Ordre des matières :", [(m.id, m.titre, m.ordre) for m in Matiere.objects.filter(id__in=[maths.id, pc.id])])
existant = Matiere.objects.filter(titre="Maths expertes").first()
print("Matière « Maths expertes » :", f"existe déjà (id {existant.id})" if existant else "à créer (ordre 4 ; Physique-Chimie passe de 4 à 5 pour rester après)")
for theme, chapitres in PROGRAMME:
    for o, titre, ancien in chapitres:
        print(f"  {theme} > {o}. {titre}" + (f"   [chapitre existant {ancien}, déplacé à la bascule]" if ancien else "   [NOUVEAU, créé inactif]"))

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        matiere, cree_m = Matiere.objects.get_or_create(
            titre="Maths expertes",
            defaults=dict(ordre=4, description="Option de Terminale : nombres complexes, arithmétique, graphes et matrices.",
                          couleur="#7C3AED", svg_icon=maths.svg_icon, show_on_home=False, est_actif=True))
        if cree_m and pc.ordre <= 4:
            pc.ordre = 5
            pc.save(update_fields=["ordre"])
        ctx, cree_c = MatiereContexte.objects.get_or_create(
            matiere=matiere, niveau_id=spe.niveau_id,
            defaults=dict(titre="Maths expertes (France, Terminale)", ordre=spe.ordre, couleur="#7C3AED",
                          description="Option maths expertes de Terminale générale.", est_actif=False))
        for i, (titre_theme, chapitres) in enumerate(PROGRAMME, 1):
            theme, _ = Theme.objects.get_or_create(
                contexte=ctx, titre=titre_theme,
                defaults=dict(matiere=matiere, ordre=i, description="", est_actif=False))
            for o, titre, ancien in chapitres:
                if ancien:
                    continue
                notion, _ = Notion.objects.get_or_create(theme=theme, titre=titre, defaults=dict(ordre=o, description="", est_actif=False))
                Cours.objects.get_or_create(
                    notion=notion,
                    defaults=dict(titre=titre, contenu=VIDE, difficulty="medium", ordre=ref.ordre, access_scope="paid"))
                SynthesisSheet.objects.get_or_create(
                    notion=notion, sheet_type="summary",
                    defaults=dict(titre=titre, summary=VIDE, difficulty="medium", reading_time_minutes=10, access_scope="paid"))
    print(f"Matière {matiere.id} ({'créée' if cree_m else 'existante'}) ; contexte {ctx.id} ({'créé' if cree_c else 'existant'}, "
          f"{'actif' if ctx.est_actif else 'INACTIF'}) ; Physique-Chimie ordre {Matiere.objects.get(id=pc.id).ordre}")
    for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
        print(f"  thème {t.id} {t.titre} ({'actif' if t.est_actif else 'inactif'})")
        for n in t.notions.order_by("ordre"):
            c = Cours.objects.filter(notion=n).first()
            f = SynthesisSheet.objects.filter(notion=n).first()
            print(f"    notion {n.id} {n.titre} | cours {c.id if c else '-'} | fiche {f.id if f else '-'}")
