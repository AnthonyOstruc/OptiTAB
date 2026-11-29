from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f391',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'392':['c_balance','c_kilogramme','c_rangement','c_retrait']},'fiches':{'330':['f_balance']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions={'balance':'Balance à bras égaux en équilibre ; lire les masses marquées pour trouver la masse de la boîte.','kg':'Un kilogramme à exprimer en grammes, pour un même contenu.','groups':'Dix contenus de cent grammes à comparer avec un kilogramme de sucre, sans emballages.','rank':'Relevé de masses en grammes et kilogrammes ; ordre à rechercher.','parts':'Représentation proportionnelle des masses initiales et des parties ajoutées ou retirées.','complement':'Un kilogramme à atteindre ; masse disponible et complément à rechercher.','tare':'Récipient vide puis récipient avec gomme ; préparer une mesure de la gomme seule.','sizes':'Grand carton vide et petite boîte de cailloux ; masses non données et tailles sans échelle.','bowl':'Le même bol vide et avec graines ; distinguer la masse du contenu et celle du récipient.'}
 plan['alt'][name]=descriptions[data['kind']]+(' Corrigé complété avec les valeurs et les unités.' if data['cor'] else ' Les résultats recherchés ne sont pas écrits.')
ids=[5146,5147,5148,5149,5150,5151,5152,5153,5154,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'391_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
