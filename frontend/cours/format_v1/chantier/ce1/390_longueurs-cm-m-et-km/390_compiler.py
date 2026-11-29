from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('f390',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'391':['c_regle','c_metre','c_comparaison','c_trajet']},'fiches':{'329':['f_regle']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions={'ruler':'Règle graduée en centimètres : lire les repères ou placer les points demandés.','convert':'Même longueur à exprimer en mètres et en centimètres.','compare':'Deux bandes de même échelle, débuts alignés ; comparer leurs longueurs.','cut':'Une bande dont on coupe un morceau ; longueur restante à rechercher.','route':'Trajet de l’école à la piscine en passant par la mairie, deux étapes indiquées.','interval':'Un exemple de longueur strictement entre six et sept centimètres, sans mesure exacte ajoutée.','units':'Livre, porte et trajet entre deux villes : choisir l’unité adaptée.'}
 plan['alt'][name]=descriptions[data['kind']]+(' Corrigé complété avec les valeurs et les unités.' if data['cor'] else ' Les résultats recherchés ne sont pas écrits.')
ids=list(range(5137,5146))+['nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'390_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
