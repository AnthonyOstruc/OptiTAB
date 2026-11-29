"""Finition unique après sauvegarde des textes ; ne pas relancer."""
from pathlib import Path
import shutil,re
D=Path(__file__).resolve().parent;b=D/'sauvegardes/357_avant_typographie'
assert not b.exists();b.mkdir()
for p in [*D.glob('cours_*.txt'),*D.glob('fiche_*.txt'),D/'exercices.txt']:
 shutil.copy2(p,b/p.name);t=p.read_text(encoding='utf-8')
 t,k=re.subn(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t,n=re.subn(r'(?<=\d) (?=(?:mm|cm|dm|km|m)\b)','\u00a0',t)
 t,j=re.subn(r'\d+(?:\s*[×+−÷]\s*\d+)+\s*=\s*\d+',lambda m:m[0].replace(' ','\u00a0'),t)
 p.write_text(t,encoding='utf-8');print(p.name,k,'milliers',n,'unités',j,'calculs')
