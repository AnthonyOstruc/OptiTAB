from pathlib import Path
import json,re,shutil
D=Path(__file__).resolve().parent
if (D/'etat.json').exists():
 e=json.loads((D/'etat.json').read_text(encoding='utf-8-sig'))
 assert e.get('statut')!='en_cours' or e.get('agent')=='Codex principal seul',e
B=D/'401_sauvegarde_avant_refonte_20261123';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
(D/'etat.json').write_text(json.dumps(dict(statut='en_cours',agent='Codex principal seul',maj='2026-11-23'),ensure_ascii=False),encoding='utf-8')
p=D.parents[2]/'FILE_CE1.md';s=p.read_text(encoding='utf-8');s=re.sub(r'(\| 401 [^|]+\| )[^|]+(\|)',r'\g<1>EN COURS — Codex principal seul \2',s);p.write_text(s,encoding='utf-8')
print('401 réservé et sauvegardé, aucune écriture distante.')
