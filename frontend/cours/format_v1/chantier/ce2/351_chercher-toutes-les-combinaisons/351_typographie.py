"""Finition unique : conserver chaque code de combinaison sur la même ligne."""
from pathlib import Path
import re,shutil
D=Path(__file__).resolve().parent
B=D/'sauvegardes/351_avant_codes_insecables'
assert not B.exists(),'Finition déjà effectuée : ne pas la rejouer.'
B.mkdir(parents=True)
for name in ('cours_352.txt','fiche_290.txt','exercices.txt'):
 p=D/name;shutil.copy2(p,B/name)
 t=p.read_text(encoding='utf-8')
 t,n=re.subn(r'(?<=[A-Z1-6])-(?=[A-Z1-6])','\u2011',t)
 p.write_text(t,encoding='utf-8')
 print(name,n,'traits insécables')
