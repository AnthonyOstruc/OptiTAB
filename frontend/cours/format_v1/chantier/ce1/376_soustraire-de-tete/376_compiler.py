from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('fig376',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'377':['c_dizaines','c_franchir','c_neuf','c_rond']},'fiches':{'315':['f_neuf']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 if data['kind']=='flow':
  alt='Étapes depuis '+str(data['start'])+' : opérations '+', '.join(('+' if n>0 else '')+str(n) for n in data['steps'])+'. '
  alt+=('Valeurs calculées : '+', '.join(map(str,data['values']))+'.') if data['cor'] else 'Les résultats intermédiaires et final sont inconnus, masqués par des points d’interrogation.'
 elif data['kind']=='round':alt='Six cents décomposé en cinq cent quatre-vingt-dix et dix unités ; zoom des dix dernières unités, quatre prises et six restantes, résultat cinq cent quatre-vingt-seize.'
 else:alt='Départ sept cents et reste six cent quatre-vingt-quinze connus ; quantité retirée '+('cinq complétée en vert.' if data['cor'] else 'inconnue, masquée par un point d’interrogation.')
 plan['alt'][name]=alt
for k,ident in enumerate([5012,5013,5011,5015,5014,5016,5019,5017,5018,'nouveau-1'],1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'376_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
