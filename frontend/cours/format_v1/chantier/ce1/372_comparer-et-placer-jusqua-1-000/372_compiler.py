from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
spec=importlib.util.spec_from_file_location('fig372',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
plan={'cours':{'373':['c_comparer','c_encadrer','c_pas','c_distance']},'fiches':{'311':['f_graduation']},'exercices':{},'alt':{}}
descs={'c_comparer':'Comparaison par rangs de 347 et 374, centaines communes puis dizaines différentes.',
'c_encadrer':'Deux portions calculées situent 647 entre 600 et 700, puis entre 640 et 650.',
'c_pas':'Cinq traits de 320 à 360 délimitent quatre intervalles égaux de dix unités.',
'c_distance':'Le point 647 est à sept unités de 640 et à trois unités de 650, distances à l’échelle.',
'f_graduation':'Graduation de 320 à 360, pas de dix ; le point A est placé au nombre 350.'}
plan['alt'].update(descs)
for k,ident in enumerate([4975,4976,4977,4978,4979,4980,4981,4982,4983,'nouveau-1'],1):
 plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
 plan['alt'][f'ex{k}_en']=f'Données graphiques de l’exercice {k}, graduations ou cartes à étudier, sans comparaison ni valeur inconnue révélée.'
 plan['alt'][f'ex{k}_cor']=f'Figure de correction de l’exercice {k}, valeurs lues ou ordre des cartes complétés en vert.'
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def compile_one(name):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),name],capture_output=True,text=True,encoding='utf-8')
 (D/f'372_compilation_{name}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return name,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for name,code,out in pool.map(compile_one,F.FIGURES):print(name,code,out[-1100:],flush=True)
