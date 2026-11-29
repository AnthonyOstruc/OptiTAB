# -*- coding: utf-8 -*-
"""Crée le chapitre « Mesure et incertitudes » de la physique-chimie de Seconde (audit du 27/11/2026,
AUDIT_PC_2NDE.md : partie du programme officiel absente du site), dans un thème à lui, placé en tête
(ordre 0) comme dans le programme.

Depuis backend/ :
  manage.py shell -c "exec(open(r'<chemin>', encoding='utf-8').read())"                                (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

Créé INACTIF (thème et notion), avec un cours et une fiche « En préparation. » ; activation après import
(activer_notion.py + activer_theme.py). Relançable sans doublon (get_or_create). Modèle : creer_1ere_2026.py.
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

CTX_PC_2NDE = 57
VIDE = "<!-- optitab:1 -->\n\nEn préparation."
THEME, TITRE = "Mesure et incertitudes", "Mesure et incertitudes"
DESC = ("Variabilité d’une mesure, histogramme, moyenne et écart-type, incertitude-type, écriture d’un résultat avec "
        "des chiffres significatifs adaptés, comparaison à une valeur de référence.")

ctx = MatiereContexte.objects.get(id=CTX_PC_2NDE)
ref = Cours.objects.get(notion_id=499)
ref_f = SynthesisSheet.objects.filter(notion_id=499, sheet_type="summary").first()
print("Contexte :", ctx.id, ctx.titre, "| matière :", ctx.matiere_id)
print("Modèle : cours", ref.id, "(accès", ref.access_scope, ", difficulté", ref.difficulty, ")",
      "| fiche", ref_f.id if ref_f else "-")
print("Thèmes actuels :", [(t.id, t.ordre, t.titre) for t in Theme.objects.filter(contexte=ctx).order_by("ordre")])
print(f"  thème 0 « {THEME} » > chapitre « {TITRE} »  [NOUVEAU, créé inactif]")

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        theme, _ = Theme.objects.get_or_create(contexte=ctx, titre=THEME,
                                               defaults=dict(matiere=ctx.matiere, ordre=0, description="", est_actif=False))
        notion, _ = Notion.objects.get_or_create(theme=theme, titre=TITRE, defaults=dict(ordre=1, description=DESC, est_actif=False))
        Cours.objects.get_or_create(notion=notion, defaults=dict(titre=TITRE, contenu=VIDE, difficulty=ref.difficulty,
                                                                 ordre=ref.ordre, access_scope=ref.access_scope))
        SynthesisSheet.objects.get_or_create(
            notion=notion, sheet_type="summary",
            defaults=dict(titre=TITRE, summary=VIDE, difficulty=ref_f.difficulty if ref_f else "medium",
                          reading_time_minutes=ref_f.reading_time_minutes if ref_f else 10,
                          access_scope=ref_f.access_scope if ref_f else ref.access_scope))
    for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
        print(f"  thème {t.id} ({t.ordre}) {t.titre} ({'actif' if t.est_actif else 'inactif'})",
              [(n.id, n.titre, Cours.objects.filter(notion=n).first().id, SynthesisSheet.objects.filter(notion=n).first().id)
               for n in t.notions.order_by("ordre")][:2])
