# -*- coding: utf-8 -*-
"""Active le niveau « MPSI / MP2I » (niveau 21) sur le site — demande du propriétaire du 2026-11-09.

Depuis backend/ :
  manage.py shell -c "import sys; sys.argv=['x']; exec(open(r'<chemin>', encoding='utf-8').read())"
  (ajouter '--appliquer' pour écrire)

- est_actif = True ;
- ordre = 12 (après la Terminale, ordre 11 ; il était à 1, donc avant le CE1) ;
- filtres d'exercices = types utilisés en MPSI.
Les chapitres restent visibles un par un : seule la notion activée (114, puis les suivantes
au fil des imports) apparaît.
Sauvegarde (sérialiseur Django) dans format_v1/sauvegardes/.
"""
import datetime
import sys
from pathlib import Path

from django.core import serializers

from curriculum.models import MatiereContexte

SORTIE = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\sauvegardes")
Niveau = MatiereContexte._meta.get_field("niveau").related_model
n = Niveau.objects.get(id=21)
assert n.nom == "MPSI / MP2I", n.nom
nouveau = {"est_actif": True, "ordre": 12,
           "exercice_filter_options": ["Découverte", "Entraînement", "Approfondissement", "Type concours"]}
print("Avant :", {k: getattr(n, k) for k in nouveau})
print("Après :", nouveau)
if "--appliquer" not in sys.argv:
    print("Simulation : rien n'a été écrit.")
else:
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"activer_niveau_mpsi_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
    chemin.write_text(serializers.serialize("json", [n], indent=1), encoding="utf-8")
    Niveau.objects.filter(id=21).update(**nouveau)
    n.refresh_from_db()
    print("Fait :", {k: getattr(n, k) for k in nouveau}, "— sauvegarde :", chemin)
