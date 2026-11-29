from pathlib import Path
import json,re,shutil
D=Path(__file__).resolve().parent
B=D/'384_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for name in ['cours_385.txt','fiche_323.txt','exercices.txt','etat.json']:
 if (D/name).exists() and not (B/name).exists():shutil.copy2(D/name,B/name)
(D/'etat.json').write_text(json.dumps(dict(statut='en_cours',agent='Codex principal seul',maj='2026-11-22'),ensure_ascii=False),encoding='utf-8')
file=D.parents[2]/'FILE_CE1.md';s=file.read_text(encoding='utf-8');s=re.sub(r'(\| 384 [^|]+\| )[^|]+(\|)',r'\g<1>EN COURS — Codex principal seul \2',s);file.write_text(s,encoding='utf-8')
print('384 réservé et sauvegardé, sans écriture distante.')
