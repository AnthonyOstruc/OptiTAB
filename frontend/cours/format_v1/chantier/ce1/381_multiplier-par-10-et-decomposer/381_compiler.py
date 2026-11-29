from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f381',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'382':['c_rangs','c_dizaines','c_parties','c_crayons']},'fiches':{'320':['f_parties']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 if data['kind']=='ranks':alt=f"Multiplication de {data['n']} par dix : valeurs des chiffres dans les rangs centaines, dizaines, unités ; "
 else:alt=f"{data['a']} groupes de {data['b']} points séparés en dix groupes et {data['r']} groupes ; "
 plan['alt'][name]=alt+('résultats complétés en vert.' if data['cor'] else 'résultats à chercher, sans réponse écrite.')
ids=[5056,5057,5058,5059,5060,5061,5062,5063,5064,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'381_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
