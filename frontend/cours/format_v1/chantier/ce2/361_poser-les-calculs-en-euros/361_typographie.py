"""Une seule exécution après sauvegarde, puis fichiers finaux souverains."""
from pathlib import Path
import re,shutil
D=Path(__file__).resolve().parent;b=D/'sauvegardes/361_avant_typographie'
assert not b.exists();b.mkdir()
for p in [*D.glob('cours_*.txt'),*D.glob('fiche_*.txt'),D/'exercices.txt']:
 shutil.copy2(p,b/p.name);t=p.read_text(encoding='utf-8')
 t,a=re.subn(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t,c=re.subn(r'(?<=[\d$]) (?=(?:€(?!\w)|c\b))','\u00a0',t)
 t,e=re.subn(r'\d+(?:\s*[×+−÷]\s*\d+)+\s*=\s*\d+',lambda m:m[0].replace(' ','\u00a0'),t)
 p.write_text(t,encoding='utf-8');print(p.name,a,'milliers',c,'unites',e,'calculs')
