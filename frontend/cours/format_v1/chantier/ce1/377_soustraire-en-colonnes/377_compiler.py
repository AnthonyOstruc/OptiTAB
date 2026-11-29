from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('fig377',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'378':['c_sans_echange','c_echanges','c_zero','c_mille']},'fiches':{'316':['f_zero']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Soustraction posée {data['a']} moins {data['b']}, colonnes milliers, centaines, dizaines et unités alignées. "
 alt+=('Quantités disponibles après échanges : '+', '.join(map(str,data['available']))+' ; différence '+str(data['total'])+' complétée en vert.') if data['cor'] else 'Départ inchangé et quantité à retirer ; différence et échanges à chercher, aucune réponse révélée.'
 plan['alt'][name]=alt
for k,ident in enumerate([5020,5021,5022,5024,5023,5025,5026,5027,5028,'nouveau-1'],1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'377_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
