from pathlib import Path
import json
D=Path(__file__).resolve().parent
for name in ['cours_300.txt','299_rediger.py']:
 p=D/name;s=p.read_text(encoding='utf8').replace('Multiplier par $10$ rend chaque chiffre dix fois plus grand','Multiplier par $10$ multiplie par dix la valeur représentée par chaque chiffre');p.write_text(s,encoding='utf8')
for name in ['exercices.txt','299_rediger.py']:
 p=D/name;s=p.read_text(encoding='utf8').replace('Les $14$ dixièmes au-delà de $15$ unités ne sont pas à conserver séparément : on regroupe dix dixièmes en une unité.','On peut aussi réunir $8+7=15$ unités et $6+8=14$ dixièmes. Ces quatorze dixièmes font une unité et quatre dixièmes : on obtient $16{,}4$.');p.write_text(s,encoding='utf8')
(D/'etat.json').write_text(json.dumps({'statut':'en_cours','agent':'CM2 B reprise','maj':'2026-11-10'},ensure_ascii=False),encoding='utf8')
