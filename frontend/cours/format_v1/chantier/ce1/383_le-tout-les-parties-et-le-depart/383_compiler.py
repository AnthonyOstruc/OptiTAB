from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f383',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'384':['c_partie','c_total','c_don','c_recu']},'fiches':{'322':['f_partie']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Schéma en barres proportionnelles : {data['names'][0]}, {data['names'][1]} et {data['names'][2]} ; "
 plan['alt'][name]=alt+('inconnue calculée et vérification complétée en vert.' if data['cor'] else 'quantité cherchée remplacée par un point d’interrogation.')
ids=[5074,5075,5076,5077,5078,5079,5080,5081,5082,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'383_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
