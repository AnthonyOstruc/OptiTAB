"""Finition unique : garder l’unité avec une formule en ligne."""
from pathlib import Path
import re,shutil
D=Path(__file__).resolve().parent;b=D/'sauvegardes/357_avant_espaces_formules'
assert not b.exists();b.mkdir()
for p in [*D.glob('cours_*.txt'),*D.glob('fiche_*.txt'),D/'exercices.txt']:
 shutil.copy2(p,b/p.name);t=p.read_text(encoding='utf-8')
 t,n=re.subn(r'(?<=\$) (?=(?:mm|cm|dm|km|m)\b)','\u00a0',t)
 p.write_text(t,encoding='utf-8');print(p.name,n,'unités liées aux formules')
