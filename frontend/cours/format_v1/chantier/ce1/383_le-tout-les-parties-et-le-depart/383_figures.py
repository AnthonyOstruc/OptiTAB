from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'382_doubles-moities-et-faits-utiles/figures/figures.py').read_text(encoding='utf-8').split('def bars(')[0]
source+=r'''
def story(total,left,right,names,unknown,cor=False,capacity=None):
 W=6.4;cut=W*left/total
 t=label(W/2,1.4,names[0]+' : '+(str(total) if cor or unknown!=0 else '?'),G if cor and unknown==0 else B,12)
 t+=rf'\draw[otNavy] (0,.2) rectangle ({W},.6);'
 t+=rf'\draw[otNavy] (0,-1) rectangle ({cut:.6f},-.6);'
 t+=rf'\draw[otNavy] ({cut:.6f},-1) rectangle ({W},-.6);'
 # Les traits de rappel évitent de serrer les légendes des petites parties.
 for idx,(value,cx,anchor) in enumerate([(left,cut/2,1.4),(right,(cut+W)/2,5.)],1):
  t+=rf'\draw[otMuted] ({cx:.6f},-1.1)--({anchor},-1.7);'
  t+=label(anchor,-2.05,names[idx],B,10)
  t+=label(anchor,-2.65,str(value) if cor or unknown!=idx else '?',G if cor and unknown==idx else B,12)
 if cor:t+=label(W/2,-3.45,f'{left} + {right} = {total}',G,12)
 else:t+=label(W/2,-3.45,'Quantité inconnue à chercher',B,10)
 if capacity is not None:
  t+=label(W/2,-4.2,f'Capacité : {capacity} places',B,10)
  if cor:t+=label(W/2,-4.95,f'{total} − {capacity} = {total-capacity} places',G,10)
 SPECS[CURRENT]=dict(total=total,left=left,right=right,names=names,unknown=unknown,cor=cor,capacity=capacity,width=W,cut=cut,rectangles=[(0,-1,cut,-.6),(cut,-1,W,-.6)])
 return t

add('c_partie',story,360,145,215,['Tout','Vertes','Bleues'],2,True)
add('c_total',story,412,238,174,['Tout','Premier bac','Second bac'],0,True)
add('c_don',story,243,186,57,['Départ','Reste','Données'],0,True)
add('c_recu',story,302,254,48,['Arrivée','Départ','Reçues'],1,True)
add('f_partie',story,360,145,215,['Tout','Vertes','Bleues'],2,True)
CASES=[(360,145,215,['Tout','Vertes','Bleues'],2,None),(412,238,174,['Tout','Premier bac','Second bac'],0,None),(500,367,133,['Places','Occupées','Libres'],2,None),(243,186,57,['Départ','Reste','Données'],0,None),(302,254,48,['Arrivée','Départ','Reçues'],1,None),(125,89,36,['Départ','Restants','Cueillis'],2,None),(363,278,85,['Photos','Lina','Noé'],0,350),(510,384,126,['Départ','Reste','Perdues'],0,None),(165,140,25,['Départ','Reste','Données'],0,None),(340,305,35,['Arrivée','Départ','Reçus'],1,None)]
for k,(total,left,right,names,unknown,capacity) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',story,total,left,right,names,unknown,cor,capacity)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'382_doubles-moities-et-faits-utiles/382_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'384':['c_partie','c_total','c_don','c_recu']},'fiches':{'322':['f_partie']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Schéma en barres proportionnelles : {data['names'][0]}, {data['names'][1]} et {data['names'][2]} ; "
 plan['alt'][name]=alt+('inconnue calculée et vérification complétée en vert.' if data['cor'] else 'quantité cherchée remplacée par un point d’interrogation.')
ids=[5074,5075,5076,5077,5078,5079,5080,5081,5082,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'383_compiler.py').write_text(code.replace('f382','f383').replace('382_compilation','383_compilation'),encoding='utf-8')
code=(D.parent/'382_doubles-moities-et-faits-utiles/382_qa.py').read_text(encoding='utf-8').replace("'mobile-c383-'","'mobile-c384-'").replace("'mobile-f321-'","'mobile-f322-'").replace("'382_'","'383_'").replace("D/'382_qa.py'","D/'383_qa.py'")
(D/'383_qa.py').write_text(code,encoding='utf-8')
