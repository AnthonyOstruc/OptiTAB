from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f386',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'387':['c_partage','c_equipes','c_oeufs','c_photos']},'fiches':{'325':['f_partage']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 plan['alt'][name]=f"Organisation de {data['total']} {data['unit']} en groupes égaux ; nombre de groupes et contenu distingués ; "+('objets groupés et reste complétés en vert.' if data['cor'] else 'quantités recherchées et reste masqués.')
ids=[5101,5102,5103,5104,5105,5106,5107,5108,5109,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'386_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
