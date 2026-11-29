from pathlib import Path
import importlib.util,json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;O=D.parents[2]/'outils'
sp=importlib.util.spec_from_file_location('fig373',D/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
plan={'cours':{'374':['c_rangs','c_file','c_motif','c_pas']},'fiches':{'312':['f_motif']},'exercices':{},'alt':{}}
plan['alt'].update({'c_rangs':'Huit objets rangés depuis la gauche, objet X à la cinquième place, rangs indiqués.',
'c_file':'File de trente personnes : vingt-trois devant la personne vingt-quatrième et six derrière ; total vérifié.',
'c_motif':'Motif R S T répété aux neuf premiers rangs, rangs inscrits sous les cases.',
'c_pas':'Suite 2, 3, 5, 8, 12, 17 ; les pas successifs un à cinq sont indiqués.',
'f_motif':'Motif R S T aux rangs 23 à 26, montrant T au rang 24 puis R au rang 25.'})
descs=[('Six premières lettres de la suite A B répétée, rangs depuis la gauche.','Lettres de la suite A B aux rangs 37 à 41, valeurs complétées en vert.'),
('Rang 63 dans les soixante-dix premières places, quantités devant et derrière à chercher.','Soixante-deux coureurs devant le 63e et sept derrière parmi les soixante-dix premiers.'),
('File de cent-cinq personnes, référence à la personne centième, quantités non complétées.','Quatre-vingt-dix-neuf personnes devant la centième et cinq derrière, total cent-cinq.'),
('Les neuf premières lettres du motif A B C répété, avec leurs rangs.','Motif A B C calculé aux rangs 58 à 63, avec C au rang 60 et A au rang 61.'),
('Suite de pas dix depuis 125, les trois premières valeurs visibles et deux cases à compléter.','Les cinq premières valeurs 125, 135, 145, 155 et 165, avec leurs rangs.'),
('Suite de doubles depuis 2, avec les quatre premières valeurs et deux inconnues.','Les six valeurs 2, 4, 8, 16, 32 et 64 complétées avec leurs rangs.'),
('Suite de pas deux depuis 1, quatre premières valeurs visibles puis des cases sans réponse.','Douze premiers nombres impairs, de 1 à 23, avec les rangs un à douze.'),
('Suite 1, 2, 4, 7, 11 puis deux inconnues ; rangs indiqués sous les cases.','Les sept valeurs 1, 2, 4, 7, 11, 16 et 22 complétées en vert.'),
('File de cent personnes, référence à la personne de rang 37, quantités devant et derrière inconnues.','Trente-six personnes devant la personne de rang 37 et soixante-trois derrière, total cent.'),
('Neuf premiers fanions A A B répétés dans l’ordre, rangs indiqués depuis la gauche.','Fanions aux rangs 28 à 32 : A, A, B, A, A ; rangs 30 et 31 lisibles en vert.')]
for k,ident in enumerate([4984,4985,4986,4987,4988,4989,4990,4991,4992,'nouveau-1'],1):
 plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
 for suf,alt in zip(['en','cor'],descs[k-1]):plan['alt'][f'ex{k}_{suf}']=alt
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def build(n):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),n],capture_output=True,text=True,encoding='utf-8')
 (D/f'373_compilation_{n}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return n,p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(max_workers=4) as pool:
 for n,code,out in pool.map(build,F.FIGURES):print(n,code,out[-900:],flush=True)
