from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f385',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'386':['c_livres','c_perles','c_crayons','c_fournitures']},'fiches':{'324':['f_livres']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Deux calculs enchaînés : {data['heads'][0]}, puis {data['heads'][1]} ; le résultat intermédiaire est repris dans le deuxième calcul ; "
 plan['alt'][name]=alt+('résultats complétés en vert.' if data['cor'] else 'résultats intermédiaire et final masqués.')
ids=[5092,5093,5094,5095,5096,5097,5098,5099,5100,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'385_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
