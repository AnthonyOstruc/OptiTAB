# -*- coding: utf-8 -*-
"""Met en ligne l'onglet « Option maths expertes » de Terminale avec les 3 chapitres existants.

Depuis backend/ :
  manage.py shell -c "exec(open(r'<chemin>', encoding='utf-8').read())"                         (simulation)
  manage.py shell -c "import sys; sys.argv=['x','--appliquer']; exec(open(r'<chemin>', encoding='utf-8').read())"

Choix du propriétaire (2026-11-25) : « un onglet en option maths expertes seul », d'abord avec les chapitres actuels,
puis compléter chapitre par chapitre. Ce script :
  - nomme la matière 6 « Option maths expertes » (c'est l'intitulé de l'onglet) ;
  - déplace les chapitres 102 (Nombres complexes), 103 (Arithmétique), 104 (Graphes et matrices) du thème 47 de la
    spécialité vers les thèmes 155, 156, 157 de l'espace « Maths expertes » (contexte 61), en tête de chaque thème ;
    exercices, cours, fiches, quiz et progression des élèves suivent le chapitre (rien n'est recréé) ;
  - active le contexte 61 et ses trois thèmes ; les 5 chapitres nouveaux (563 à 567) restent INACTIFS (vides) ;
  - désactive le thème 47 de la spécialité, devenu vide.
Sauvegarde JSON de l'état d'avant dans format_v1/sauvegardes/.
"""
import datetime
import json
import pathlib
import sys

from django.db import transaction

from curriculum.models import Matiere, MatiereContexte, Notion, Theme

DEPLACEMENTS = {102: 155, 103: 156, 104: 157}
CTX, MATIERE, THEME_SPE = 61, 6, 47

m = Matiere.objects.get(id=MATIERE)
ctx = MatiereContexte.objects.get(id=CTX)
print(f"Matière {m.id} « {m.titre} » -> « Option maths expertes » ; contexte {ctx.id} actif={ctx.est_actif}")
for nid, tid in DEPLACEMENTS.items():
    n = Notion.objects.get(id=nid)
    t = Theme.objects.get(id=tid)
    print(f"  chapitre {n.id} « {n.titre} » : thème {n.theme_id} -> {t.id} « {t.titre} » (contexte {t.contexte_id}) ; "
          f"{n.exercices.count()} exercices, actif={n.est_actif}")
for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
    print(f"  thème {t.id} {t.titre} actif={t.est_actif} -> actif ; chapitres : "
          + ", ".join(f"{n.id}({'actif' if n.est_actif else 'inactif'})" for n in t.notions.order_by("ordre")))
autres = Notion.objects.filter(theme_id=THEME_SPE).exclude(id__in=DEPLACEMENTS)
print(f"Thème {THEME_SPE} : autres chapitres = {list(autres.values_list('id', flat=True))} -> désactivé s'il est vide")

if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    dossier = pathlib.Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
    avant = {
        "matiere": list(Matiere.objects.filter(id=MATIERE).values()),
        "contexte": list(MatiereContexte.objects.filter(id=CTX).values()),
        "themes": list(Theme.objects.filter(id__in=[THEME_SPE, *DEPLACEMENTS.values()]).values()),
        "notions": list(Notion.objects.filter(id__in=DEPLACEMENTS).values()),
    }
    p = dossier / f"avant_bascule_maths_expertes_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    p.write_text(json.dumps(avant, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    with transaction.atomic():
        m.titre = "Option maths expertes"
        m.save(update_fields=["titre"])
        for nid, tid in DEPLACEMENTS.items():
            Notion.objects.filter(id=nid).update(theme_id=tid, ordre=1)
        ctx.est_actif = True
        ctx.save(update_fields=["est_actif"])
        Theme.objects.filter(contexte=ctx).update(est_actif=True)
        if not Notion.objects.filter(theme_id=THEME_SPE).exists():
            Theme.objects.filter(id=THEME_SPE).update(est_actif=False)
    print("Sauvegarde :", p)
    print("Fait. Thème 47 actif :", Theme.objects.get(id=THEME_SPE).est_actif)
    for t in Theme.objects.filter(contexte=ctx).order_by("ordre"):
        print(f"  thème {t.id} {t.titre} actif={t.est_actif} : "
              + ", ".join(f"{n.id} {n.titre} ({'actif' if n.est_actif else 'inactif'}, {n.exercices.count()} ex.)" for n in t.notions.order_by("ordre")))
