from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f394',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'395':['c_comparer','c_frise','c_jeux','c_lina']},'fiches':{'333':['f_frise']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions={k:'Durées représentées à une même échelle : les segments sont proportionnels au nombre de minutes.' for k in ['timeline','compare','games','conversions']}
 plan['alt'][name]=descriptions[data['kind']]+(' Corrigé complété avec les valeurs et les unités.' if data['cor'] else ' Les résultats recherchés ne sont pas écrits.')
ids=[5173,5174,5175,5176,5177,5178,5179,5180,5181,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'394_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
