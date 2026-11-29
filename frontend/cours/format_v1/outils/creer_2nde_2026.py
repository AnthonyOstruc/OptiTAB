# -*- coding: utf-8 -*-
"""Crée les deux chapitres de Seconde ajoutés par le programme 2026 (BO du 2/04/2026) :
« Vocabulaire ensembliste et logique » et « Automatismes », chacun dans un thème à lui (après l’algorithmique).

Depuis backend/ :
  manage.py shell -c "exec(open(r'<chemin>', encoding='utf-8').read())"                                (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

Tout est créé INACTIF (thèmes et notions), avec un cours et une fiche « En préparation. » ; on active après l’import
du contenu (activer_notion.py + thème). Relançable sans doublon (get_or_create). Audit : AUDIT_2NDE_MATHS.md, § 5.
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

CTX_2NDE = 45
VIDE = "<!-- optitab:1 -->\n\nEn préparation."
PROGRAMME = [
    (6, "Vocabulaire ensembliste et logique", "Vocabulaire ensembliste et logique",
     "Ensembles, intervalles, cardinal, produit cartésien ; propositions, négation, implication, réciproque, contraposée, contre-exemple, raisonnements."),
    (7, "Automatismes", "Automatismes : calcul, proportions, géométrie et données",
     "Questions flash sans calculatrice : calcul numérique et littéral, proportions et pourcentages, géométrie, lecture de graphiques, statistiques et probabilités."),
]

ctx = MatiereContexte.objects.get(id=CTX_2NDE)
ref = Cours.objects.get(notion_id=165)
ref_f = SynthesisSheet.objects.filter(notion_id=165, sheet_type="summary").first()
print("Contexte :", ctx.id, ctx.titre, "| matière :", ctx.matiere_id)
print("Modèle : cours", ref.id, "(ordre", ref.ordre, ", accès", ref.access_scope, ", difficulté", ref.difficulty, ")",
      "| fiche", ref_f.id if ref_f else "-", (ref_f.access_scope, ref_f.difficulty, ref_f.reading_time_minutes) if ref_f else "")
print("Thèmes actuels :", [(t.id, t.ordre, t.titre) for t in Theme.objects.filter(contexte=ctx).order_by("ordre")])
for ordre, theme, titre, desc in PROGRAMME:
    print(f"  thème {ordre} « {theme} » > chapitre « {titre} »  [NOUVEAU, créé inactif]")

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    with transaction.atomic():
        for ordre, titre_theme, titre, desc in PROGRAMME:
            theme, _ = Theme.objects.get_or_create(
                contexte=ctx, titre=titre_theme,
                defaults=dict(matiere=ctx.matiere, ordre=ordre, description="", est_actif=False))
            notion, _ = Notion.objects.get_or_create(theme=theme, titre=titre, defaults=dict(ordre=1, description=desc, est_actif=False))
            Cours.objects.get_or_create(
                notion=notion,
                defaults=dict(titre=titre, contenu=VIDE, difficulty=ref.difficulty, ordre=ref.ordre, access_scope=ref.access_scope))
            SynthesisSheet.objects.get_or_create(
                notion=notion, sheet_type="summary",
                defaults=dict(titre=titre, summary=VIDE, difficulty=ref_f.difficulty if ref_f else "medium",
                              reading_time_minutes=ref_f.reading_time_minutes if ref_f else 10,
                              access_scope=ref_f.access_scope if ref_f else ref.access_scope))
    for t in Theme.objects.filter(contexte=ctx, ordre__gte=6).order_by("ordre"):
        print(f"  thème {t.id} {t.titre} ({'actif' if t.est_actif else 'inactif'})")
        for n in t.notions.order_by("ordre"):
            c = Cours.objects.filter(notion=n).first()
            f = SynthesisSheet.objects.filter(notion=n).first()
            print(f"    notion {n.id} {n.titre} ({'active' if n.est_actif else 'inactive'}) | cours {c.id if c else '-'} | fiche {f.id if f else '-'}")
