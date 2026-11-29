from pathlib import Path
import importlib.util,subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
O=D.parents[2]/'outils'
spec=importlib.util.spec_from_file_location('fig371',D/'figures/figures.py')
F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
plan={'cours':{'372':['c_representer','c_unites','c_centaines','c_dizaines']},'fiches':{'310':['f_decompositions']},'exercices':{},'alt':{}}
plan['alt'].update({'c_representer':'Trois centaines, cinq dizaines et deux unités représentent une collection de 352 cubes.',
'c_unites':'Dix-sept cubes isolés remplacés par une barre de dix et sept petits cubes, sans changer la quantité.',
'c_centaines':'Treize dizaines remplacées par une plaque de cent et trois barres de dix, avec quantités en vert.',
'c_dizaines':'Deux décompositions de 352 : trois centaines, cinq dizaines, deux unités ; ou trente-cinq dizaines et deux unités.',
'f_decompositions':'Trois rangements de la même quantité 352 : 3 centaines et 5 dizaines ; 2 centaines et 15 dizaines ; 35 dizaines, avec deux unités chaque fois.'})
for k,case in enumerate(F.DATA,1):
 plan['exercices'][case['id']]=[f'en{k}_collection',f'ex{k}_cor']
 c,d,u=case['rep']
 plan['alt'][f'en{k}_collection']=f'Collection initiale de {c} plaques de cent, {d} barres de dix et {u} petits cubes, sans total révélé.'
 plan['alt'][f'ex{k}_cor']='Rangement vérifié de la collection, avec nombres de centaines, dizaines et unités, puis total complété en vert.'
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def compile_one(name):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),name],capture_output=True,text=True,encoding='utf-8')
 (D/f'371_compilation_{name}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return name,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for name,code,output in pool.map(compile_one,F.FIGURES):print(name,code,output[-1200:],flush=True)
''
