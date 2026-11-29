from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('fig374',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'375':['c_dizaines','c_decomposition','c_detour','c_complement']},'fiches':{'313':['f_detour']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 if data['kind']=='flow':
  alt='Étapes depuis '+str(data['start'])+' : opérations '+', '.join(('+' if n>0 else '')+str(n) for n in data['steps'])+'. '
  alt+=('Valeurs calculées : '+', '.join(map(str,data['values']))+'.') if data['cor'] else 'Les résultats intermédiaires et final sont remplacés par des points d’interrogation.'
 elif data['kind']=='parts':alt=f"Deux barres contiguës proportionnelles représentant {data['a']} et {data['b']}. Total "+(str(data['total'])+' complété.' if data['cor'] else 'à chercher, sans valeur révélée.')
 elif data['kind']=='complement':alt='Trajet gradué de 275 à 300 par 280, positions à l’échelle. '+('Ajouts cinq et vingt, total vingt-cinq complété.' if data['cor'] else 'Les deux ajouts et leur total sont inconnus.')
 else:alt='Tableau des centaines, dizaines et unités : 234 devient 294 après ajout de six dizaines ; les quatre unités restent.'
 plan['alt'][name]=alt
for k,ident in enumerate([4994,4995,4993,4998,4996,4997,4999,5001,5000,'nouveau-1'],1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'374_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-400:],flush=True)
