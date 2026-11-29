from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('fig375',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'376':['c_alignement','c_sans_retenue','c_deux_retenues','c_trois_nombres','c_mille']},'fiches':{'314':['f_retenues']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt='Addition posée de '+', '.join(map(str,data['nums']))+' ; chiffres alignés dans les colonnes milliers, centaines, dizaines et unités. '
 alt+=('Somme '+str(data['total'])+' complétée ; groupes reportés indiqués en petits chiffres verts au-dessus de leur colonne d’arrivée.') if data['cor'] else 'Résultat et retenues à chercher, aucune valeur de réponse indiquée.'
 plan['alt'][name]=alt
for k,ident in enumerate([5002,5004,5003,5007,5006,5005,5010,5008,5009,'nouveau-1'],1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'375_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
