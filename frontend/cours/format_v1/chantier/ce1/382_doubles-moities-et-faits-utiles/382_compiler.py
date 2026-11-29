from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f382',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'383':['c_double','c_moitie','c_decomposer','c_vingtcinq']},'fiches':{'321':['f_decomposer']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 if data['kind']=='groups':alt='Quatre groupes de vingt-cinq, puis recherche des totaux successifs ; '
 else:alt=f"{'Double' if data['kind']=='double' else 'Moitié'} de {data['n']} représenté par un total et deux parts de même longueur ; décomposition {data['parts']} ; "
 plan['alt'][name]=alt+('quantités complétées en vert.' if data['cor'] else 'quantités cherchées masquées.')
ids=[5066,5065,5067,5068,5069,5070,5071,5072,5073,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'382_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
