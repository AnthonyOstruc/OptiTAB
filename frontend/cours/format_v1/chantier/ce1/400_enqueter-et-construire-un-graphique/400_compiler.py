from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f400',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'401':['c_releve','c_tableau','c_barres','c_fruits']},'fiches':{'339':['f_barres']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions={k:'Enquête : catégories, relevé et effectifs ; graphique gradué de un en un, une graduation représente une personne.' for k in ['chart','table','tally']}
 plan['alt'][name]=descriptions[data['type']]+(' Corrigé complété avec les valeurs et les unités.' if data['cor'] else ' Les résultats recherchés ne sont pas écrits.')
ids=[5228,5229,5227,5230,5231,5232,5235,5234,5233,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'400_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,sys.argv[1:] or F.FIGURES):print(n,code,out[-400:],flush=True)
