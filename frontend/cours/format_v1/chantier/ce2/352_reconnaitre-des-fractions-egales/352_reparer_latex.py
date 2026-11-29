"""Réparation unique des commandes de fractions, avec sauvegarde des textes finaux."""
from pathlib import Path
import re,shutil
D=Path(__file__).resolve().parent
B=D/'sauvegardes/352_avant_reparation_latex'
assert not B.exists(),'Réparation déjà effectuée : ne pas rejouer.'
B.mkdir(parents=True)
for name in ('cours_353.txt','fiche_291.txt','exercices.txt'):
 p=D/name;shutil.copy2(p,B/name)
 t=p.read_text(encoding='utf-8')
 t,count=re.subn(r'(?<!\\)dfrac\{',lambda _:chr(92)+'dfrac{',t)
 p.write_text(t,encoding='utf-8')
 print(name,count,'commandes de fraction réparées')
