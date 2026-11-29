from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f392',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'393':['c_pieces','c_places','c_compositions','c_monnaie']},'fiches':{'331':['f_places']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions={'coins':'Pièces schématiques sans échelle ; lire chaque valeur pour rechercher la somme.','convert':'Prix en euros à exprimer en centimes ; euros entiers et centimes restants.','places':'Quatre euros cinq centimes et quatre euros cinquante centimes : deux écritures distinctes.','rank':'Quatre prix à ranger dans l’ordre croissant de leur valeur.','composition':'Deux compositions de pièces en centimes ; comparer leurs valeurs et leurs nombres de pièces.','purchase':'Prix des achats et paiement éventuel ; rechercher le total ou la monnaie rendue. Les bandes représentent des valeurs.','units':'Douze euros et soixante centimes à comparer avec la référence d’un euro.'}
 plan['alt'][name]=descriptions[data['kind']]+(' Corrigé complété avec les valeurs et les unités.' if data['cor'] else ' Les résultats recherchés ne sont pas écrits.')
ids=[5155,5156,5157,5158,5159,5160,5161,5162,5163,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'392_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
