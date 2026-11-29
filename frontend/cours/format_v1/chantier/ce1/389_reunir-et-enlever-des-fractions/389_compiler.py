from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f389',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'390':['c_addition','c_retrait','c_complement','c_quarts']},'fiches':{'328':['f_addition']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions=[]
 for a,b,den,op in data['cases']:
  if data['kind']=='complement':descriptions.append(f'{a} parts choisies sur {den} parts égales, complément à chercher')
  elif data['kind']=='target':descriptions.append(f'objectif : {a+b} sixièmes à construire par deux sommes')
  else:descriptions.append(f'{a} parts sur {den}, '+('réunies avec ' if op=='+' else 'dont on retire ')+f'{b} parts de même taille')
 plan['alt'][name]='Parts d’un même tout : '+' ; '.join(descriptions)+' ; '+('résultat et complément complétés dans le corrigé.' if data['cor'] else 'résultat non écrit, parts du problème à interpréter.')
ids=list(range(5128,5137))+['nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'389_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
