"""Finition unique après sauvegarde ; les fichiers finaux font foi."""
from pathlib import Path
import shutil,re
D=Path(__file__).resolve().parent
backup=D/'sauvegardes/355_avant_typographie'
assert not backup.exists()
backup.mkdir()
for p in [*D.glob('cours_*.txt'),*D.glob('fiche_*.txt'),D/'exercices.txt']:
 shutil.copy2(p,backup/p.name)
 t=p.read_text(encoding='utf-8')
 t,n=re.subn(r'(?<=\d) (?=(?:cm|mm|unités?)\b)','\u00a0',t)
 def join(m):return m[0].replace(' ','\u00a0')
 t,k=re.subn(r'\d+(?:\s*[×+−÷]\s*\d+)+\s*=\s*\d+',join,t)
 p.write_text(t,encoding='utf-8')
 print(p.name,n,'espaces de mesure et',k,'calculs réunis')
