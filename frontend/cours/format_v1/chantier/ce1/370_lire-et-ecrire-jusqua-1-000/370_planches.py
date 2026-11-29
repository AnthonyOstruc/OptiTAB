from pathlib import Path
import subprocess,sys,json
D=Path(__file__).resolve().parent
plan=json.loads((D/'figures/plan.json').read_text(encoding='utf-8'))
names=list(plan['alt'])
for i in range(0,len(names),3):
 subprocess.run([sys.executable,str(D.parents[2]/'outils/chaine/planche_noms.py'),str(D/'figures/images'),str(D/f'370_planche_{i//3+1:02}.png'),*names[i:i+3]],check=True)
