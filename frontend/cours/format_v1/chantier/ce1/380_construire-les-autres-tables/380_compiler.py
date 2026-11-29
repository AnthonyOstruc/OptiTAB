from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f380',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'381':['c_six','c_huit','c_neuf','c_carres']},'fiches':{'319':['f_neuf']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 kind=data['kind']
 if kind=='rows':alt=f"{data['a']} lignes de {data['b']} points, séparées après {data['split']} lignes ; "+('produits et totaux complétés en vert.' if data['cor'] else 'produits et totaux à chercher, aucune réponse révélée.')
 elif kind=='nine':alt=f"Neuf groupes de {data['b']} retrouvés avec dix groupes moins un ; "+('résultats complétés en vert.' if data['cor'] else 'deux résultats à chercher.')
 elif kind=='squares':alt='Produits sept fois sept, huit fois huit et neuf fois neuf ; '+('résultats complétés en vert.' if data['cor'] else 'résultats à chercher.')
 else:alt='Produits à trou : huit fois un nombre donne quarante-huit, sept fois un nombre donne soixante-trois, un nombre fois neuf donne soixante-douze ; '+('facteurs complétés en vert.' if data['cor'] else 'facteurs inconnus masqués.')
 plan['alt'][name]=alt
ids=[5047,5048,5049,5050,5051,5052,5053,5054,5055,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'380_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
