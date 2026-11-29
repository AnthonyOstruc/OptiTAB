from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f388',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'389':['c_trois','c_sixieme','c_unitaire','c_egalite']},'fiches':{'327':['f_sixieme']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 plan['alt'][name]='Bandes aux parts proportionnelles : '+', '.join(str(a)+' parts choisies sur '+str(b) for a,b,w in data['rows'])+' ; '+('fractions et comparaison complétées en vert.' if data['cor'] else 'données ou construction à réaliser, sans signe de comparaison réponse.')
ids=list(range(5119,5128))+['nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'388_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
