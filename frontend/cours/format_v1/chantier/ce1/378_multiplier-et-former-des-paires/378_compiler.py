from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f378',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'379':['c_groupes','c_rectangle','c_zero','c_paires','c_suite']},'fiches':{'317':['f_groupes']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 kind=data['kind']
 if kind=='groups':alt=f"{data['a']} groupes de {data['b']} points ; organisation "+('rectangulaire.' if data['rectangle'] else 'en groupes séparés.')
 elif kind=='pairs':alt=f"Collection de {data['n']} points ; "+('paires complètes entourées, objet isolé visible.' if data['cor'] else 'aucune paire indiquée, associations à chercher.')
 elif kind=='cards':alt='Cartes des nombres 124, 305, 678 et 911 ; classement pair ou impair '+('complété.' if data['cor'] else 'à chercher.')
 elif kind=='sequence':alt=f"Nombres pairs entre {data['start']} et {data['end']}, bornes incluses ; "+('suite complétée de deux en deux.' if data['cor'] else 'nombres intermédiaires et nombre de termes à chercher.')
 else:alt=f"{data['a']} boîtes vides, total de leur contenu "+('complété en vert.' if data['cor'] else 'à chercher.')
 if kind=='groups':alt+=' Produits et total complétés en vert.' if data['cor'] else 'Aucun produit ni total révélé.'
 plan['alt'][name]=alt
for k,ident in enumerate([5029,5030,5031,5032,5033,5034,5035,5036,5037,'nouveau-1'],1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'378_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
