"""Lier aussi les minutes aux heures, une seule fois après sauvegarde."""
from pathlib import Path
import re,shutil
D=Path(__file__).resolve().parent;b=D/'sauvegardes/362_avant_heures_liees'
assert not b.exists();b.mkdir()
for p in [*D.glob('cours_*.txt'),*D.glob('fiche_*.txt'),D/'exercices.txt']:
 shutil.copy2(p,b/p.name)
 t,count=re.subn(r'(?<=\u00a0h) (?=\d{2}\b)','\u00a0',p.read_text(encoding='utf-8'))
 p.write_text(t,encoding='utf-8');print(p.name,count,'groupes horaires lies')
