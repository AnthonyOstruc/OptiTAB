# -*- coding: utf-8 -*-
"""Active (rend visible) un ou plusieurs thèmes dont au moins une notion est active.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x','161']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (ajouter '--appliquer' pour écrire)
Refuse un thème sans notion active. Sauvegarde (sérialiseur Django) dans format_v1/sauvegardes/.
Modèle : activer_notion.py.
"""
import datetime
import sys
from pathlib import Path

from django.core import serializers

from curriculum.models import Theme

SORTIE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
ids = [int(a) for a in sys.argv[1:] if a.isdigit()]
themes = list(Theme.objects.filter(id__in=ids))
assert len(themes) == len(ids), "thème introuvable"
for t in themes:
    actives = list(t.notions.filter(est_actif=True).values_list("id", "titre"))
    print(f"thème {t.id} « {t.titre} » (contexte {t.contexte_id}) : actif {t.est_actif}, notions actives {actives}")
    assert actives, "thème sans notion active : arrêt"
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"activer_theme_{'_'.join(map(str, ids))}_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    chemin.write_text(serializers.serialize("json", themes, indent=1), encoding="utf-8")
    Theme.objects.filter(id__in=ids).update(est_actif=True)
    print("Activé(s). Sauvegarde :", chemin)
