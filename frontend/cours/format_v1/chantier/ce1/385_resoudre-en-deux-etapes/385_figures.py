from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
def calc(a,op,b):
 return a+b if op=='+' else a-b if op=='−' else a*b

def chain(first,second,heads,unit,cor=False):
 a,op,b=first;mid=calc(a,op,b)
 c,op2,d=second
 end=calc(mid if c is None else c,op2,mid if d is None else d)
 t=label(3.2,1.5,'1. '+heads[0],B,11)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,0) rectangle (6.4,.8);'
 t+=label(3.2,.4,f'{a} {op} {b} = '+(str(mid) if cor else '?'),G if cor else B,13)
 t+=r'\draw[otNavy,->] (3.2,-.2)--(3.2,-.7);'
 t+=label(3.2,-1.2,'2. '+heads[1],B,11)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,-2.8) rectangle (6.4,-2.0);'
 left=str(c) if c is not None else str(mid) if cor else '?'
 right=str(d) if d is not None else str(mid) if cor else '?'
 t+=label(3.2,-2.4,f'{left} {op2} {right} = '+(str(end) if cor else '?'),G if cor else B,13)
 t+=label(3.2,-3.5,'Résultats en '+unit,B,10)
 SPECS[CURRENT]=dict(first=first,second=second,mid=mid,end=end,heads=heads,unit=unit,cor=cor)
 return t

CASES=[((125,'+',38),(None,'−',47),['Après l’apport','Après le prêt'],'livres'),((86,'+',74),(245,'−',None),['Rouges et bleues','Vertes'],'perles'),((43,'−',18),(None,'+',27),['Après la descente','Après la montée'],'voyageurs'),((6,'×',2),(None,'+',5),['Six crayons','Avec le cahier'],'euros'),((7,'×',4),(50,'−',None),['Prix des jeux','Monnaie'],'euros'),((3,'+',2),(None,'×',8),['Pour un enfant','Pour huit enfants'],'euros'),((5,'×',6),(None,'+',9),['Dans les sacs','Avec les isolées'],'balles'),((135,'+',78),(260,'−',None),['Places réservées','Places libres'],'places'),((4,'×',5),(30,'−',None),['Prix des livres','Argent restant'],'euros'),((4,'×',8),(None,'−',11),['Dans les boîtes','Après utilisation'],'craies')]
for name,k in [('c_livres',0),('c_perles',1),('c_crayons',3),('c_fournitures',5),('f_livres',0)]:add(name,chain,*CASES[k],True)
for k,data in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',chain,*data,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'384_comparer-deux-quantites/384_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'386':['c_livres','c_perles','c_crayons','c_fournitures']},'fiches':{'324':['f_livres']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Deux calculs enchaînés : {data['heads'][0]}, puis {data['heads'][1]} ; le résultat intermédiaire est repris dans le deuxième calcul ; "
 plan['alt'][name]=alt+('résultats complétés en vert.' if data['cor'] else 'résultats intermédiaire et final masqués.')
ids=[5092,5093,5094,5095,5096,5097,5098,5099,5100,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'385_compiler.py').write_text(code.replace('f384','f385').replace('384_compilation','385_compilation'),encoding='utf-8')
code=(D.parent/'384_comparer-deux-quantites/384_qa.py').read_text(encoding='utf-8').replace("'mobile-c385-'","'mobile-c386-'").replace("'mobile-f323-'","'mobile-f324-'").replace("'384_'","'385_'").replace("D/'384_qa.py'","D/'385_qa.py'")
(D/'385_qa.py').write_text(code,encoding='utf-8')
