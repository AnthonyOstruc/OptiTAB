# -*- coding: utf-8 -*-
"""Active (rend visible) une ou plusieurs notions déjà importées.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','459']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (ajouter '--appliquer' pour écrire)
Refuse une notion sans exercice. Sauvegarde (sérialiseur Django) dans format_v1/sauvegardes/.
"""
import datetime
import sys
from pathlib import Path

from django.core import serializers

from curriculum.models import Exercice, Notion

SORTIE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
ids = [int(a) for a in sys.argv[1:] if a.isdigit()]
notions = list(Notion.objects.filter(id__in=ids))
assert len(notions) == len(ids), "notion introuvable"
for n in notions:
    nb = Exercice.objects.filter(notion=n).count()
    print(f"notion {n.id} « {n.titre} » : {nb} exercices, actif {n.est_actif}")
    assert nb > 0, "notion sans exercice : arrêt"
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"activer_notion_{'_'.join(map(str, ids))}_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    chemin.write_text(serializers.serialize("json", notions, indent=1), encoding="utf-8")
    Notion.objects.filter(id__in=ids).update(est_actif=True)
    print("Activée(s). Sauvegarde :", chemin)
