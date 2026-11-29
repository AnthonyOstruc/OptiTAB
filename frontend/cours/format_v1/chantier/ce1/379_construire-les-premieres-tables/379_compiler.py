from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f379',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'380':['c_trois','c_doubles','c_cinq','c_memo']},'fiches':{'318':['f_doubles']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 kind=data['kind']
 if kind=='groups':alt=f"{data['a']} groupes de {data['b']} points ; total "+('complété en vert.' if data['cor'] else 'à chercher, aucun produit ni résultat révélé.')
 elif kind=='table':alt='Table de trois, de zéro à dix groupes, onze produits '+('complétés en vert.' if data['cor'] else 'à chercher ; aucun résultat affiché.')
 elif kind=='doubles':alt='Départ neuf, puis deux doubles successifs ; '+('dix-huit puis trente-six complétés en vert.' if data['cor'] else 'résultats et produit final masqués.')
 elif kind=='memo':alt='Cinq cartes : quatre fois sept, trois fois huit, cinq fois neuf, quatre fois neuf et trois fois sept ; '+('résultats complétés en vert.' if data['cor'] else 'résultats à retrouver.')
 else:alt='Trente cartes à répartir en trois paquets égaux ; '+('dix cartes par paquet et produit complétés en vert.' if data['cor'] else 'contenu des paquets et réponse à chercher.')
 plan['alt'][name]=alt
ids=[5038,5039,5040,5042,5043,5041,5044,5045,5046,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'379_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
