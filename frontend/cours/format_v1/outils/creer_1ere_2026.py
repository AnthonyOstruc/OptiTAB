# -*- coding: utf-8 -*-
"""Crée les trois chapitres de Première décidés après l’audit du programme 2026 (BO n° 14 du 2/04/2026) et de
l’épreuve anticipée de juin 2027 (note de service du 11/09/2026) : « Logique et raisonnement » (partie transversale
« Vocabulaire ensembliste et logique »), « Automatismes » et « Épreuve anticipée : sujets types », chacun dans un thème
à lui, après l’algorithmique.

Depuis backend/ :
  manage.py shell -c "exec(open(r'<chemin>', encoding='utf-8').read())"                                (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

Tout est créé INACTIF (thèmes et notions), avec un cours et une fiche « En préparation. » ; on active après l’import
du contenu (activer_notion.py + thème). Relançable sans doublon (get_or_create). Audit : AUDIT_1ERE_MATHS.md, § 5.
Modèle : creer_2nde_2026.py.
"""
import sys

from django.db import transaction

from cours.models import Cours
from curriculum.models import MatiereContexte, Notion, Theme
from synthesis.models import SynthesisSheet

CTX_1ERE = 44
VIDE = "<!-- optitab:1 -->\n\nEn préparation."
PROGRAMME = [
    (6, "Vocabulaire ensembliste et logique", "Logique et raisonnement",
     "Ensembles, cardinal, produit cartésien ; connecteurs, quantificateurs et négations ; implication, réciproque, "
     "contraposée, condition nécessaire ou suffisante ; raisonnements par contre-exemple, disjonction des cas, "
     "contraposée et l’absurde."),
    (7, "Automatismes", "Automatismes : évolutions, calcul, graphiques et probabilités",
     "Questions à réponses courtes sans calculatrice : évolutions et taux, produit nul et signes, lectures graphiques "
     "et droites, statistiques, probabilités conditionnelles, automatismes de Seconde."),
    (8, "Préparation à l’épreuve anticipée", "Épreuve anticipée : sujets types",
     "Sujets complets au format de l’épreuve anticipée de juin 2027 : 2 heures sans calculatrice, automatismes en "
     "questions à réponses courtes (6 points) et exercices (14 points), corrigés détaillés et barème."),
]

ctx = MatiereContexte.objects.get(id=CTX_1ERE)
ref = Cours.objects.get(notion_id=153)
ref_f = SynthesisSheet.objects.filter(notion_id=153, sheet_type="summary").first()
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
