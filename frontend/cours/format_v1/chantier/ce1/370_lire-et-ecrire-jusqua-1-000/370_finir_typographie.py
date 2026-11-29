from pathlib import Path
D=Path(__file__).resolve().parent
for name in ['cours_371.txt','fiche_309.txt','exercices.txt','370_cours_nouveau.txt','370_fiche_nouvelle.txt']:
 p=D/name
 p.write_text(p.read_text(encoding='utf-8').replace('1 000','1\u00a0000'),encoding='utf-8')
