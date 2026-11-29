"""Recomposer les planches de tous les PNG existants, sans recompilation."""
from pathlib import Path
import importlib.util
D=Path(__file__).resolve().parent
p=D.parents[2]/'outils/figures_livre.py'
s=importlib.util.spec_from_file_location('livre297',p)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
fig=m.charger(D)
m.planche(D/'figures',list(fig.FIGURES))
