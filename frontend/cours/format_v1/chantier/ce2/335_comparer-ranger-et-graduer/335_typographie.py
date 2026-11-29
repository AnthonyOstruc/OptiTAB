"""Finition locale : garder les milliers sur une ligne, sans modifier le LaTeX."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
B=D/'sauvegardes/335_avant_espaces_insecables'
assert not B.exists(),'Finition unique ; ne pas rejouer.'
B.mkdir()
for name in ['cours_336.txt','fiche_274.txt','exercices.txt']:
 p=D/name;t=p.read_text(encoding='utf8');(B/name).write_text(t,encoding='utf8')
 head,body=t.split('\n',1) if name!='exercices.txt' else ('',t)
 body=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',body)
 p.write_text((head+'\n' if head else '')+body,encoding='utf8')
