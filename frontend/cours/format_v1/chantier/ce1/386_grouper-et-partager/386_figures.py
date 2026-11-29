from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
def grouping(total,fixed,mode,unit,cor=False):
 q,r=divmod(total,fixed);used=q*fixed
 left=fixed if mode=='partage' else q
 right=q if mode=='partage' else fixed
 t=label(3.2,1.1,f'Collection : {total} {unit}',B,12)
 t+=r'\draw[otNavy,rounded corners=3pt] (0,-.4) rectangle (2.8,.7);'
 t+=r'\draw[otNavy,rounded corners=3pt] (3.6,-.4) rectangle (6.4,.7);'
 t+=label(1.4,.15,(str(left) if cor or mode=='partage' else '?')+r'\\groupes',G if cor and mode!='partage' else B,11)
 t+=label(5,.15,(str(right) if cor or mode!='partage' else '?')+r'\\par groupe',G if cor and mode=='partage' else B,11)
 t+=label(3.2,.15,r'$\times$',B,13)
 t+=r'\draw[otNavy,->] (1.4,-.65)--(1.4,-1.2);'
 t+=r'\draw[otNavy,->] (5,-.65)--(5,-1.2);'
 t+=label(3.2,-1.65,'Objets groupés : '+(str(used) if cor else '?'),G if cor else B,11)
 t+=label(3.2,-2.5,'Objets restants : '+(str(r) if cor else '?'),G if cor else B,11)
 t+=label(3.2,-3.3,f'{used} + {r} = {total}' if cor else 'Groupés + restants = collection',G if cor else B,11)
 t+=label(3.2,-4.1,'Organisation, sans échelle',B,9)
 SPECS[CURRENT]=dict(total=total,fixed=fixed,mode=mode,unit=unit,q=q,r=r,used=used,left=left,right=right,cor=cor)
 return t
CASES=[(36,4,'partage','cartes'),(54,6,'groupes','enfants'),(80,10,'partage','perles'),(120,10,'groupes','cartes'),(25,10,'tout','photos'),(41,6,'groupes','œufs'),(150,5,'partage','cartes'),(189,10,'tout','images'),(75,6,'groupes','œufs'),(27,4,'partage','billes')]
for name,k in [('c_partage',0),('c_equipes',1),('c_oeufs',5),('c_photos',4),('f_partage',0)]:add(name,grouping,*CASES[k],True)
for k,data in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',grouping,*data,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'385_resoudre-en-deux-etapes/385_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'387':['c_partage','c_equipes','c_oeufs','c_photos']},'fiches':{'325':['f_partage']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 plan['alt'][name]=f"Organisation de {data['total']} {data['unit']} en groupes égaux ; nombre de groupes et contenu distingués ; "+('objets groupés et reste complétés en vert.' if data['cor'] else 'quantités recherchées et reste masqués.')
ids=[5101,5102,5103,5104,5105,5106,5107,5108,5109,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'386_compiler.py').write_text(code.replace('f385','f386').replace('385_compilation','386_compilation'),encoding='utf-8')
code=(D.parent/'385_resoudre-en-deux-etapes/385_qa.py').read_text(encoding='utf-8').replace('mobile-c386-','mobile-c387-').replace('mobile-f324-','mobile-f325-').replace('385_','386_')
(D/'386_qa.py').write_text(code,encoding='utf-8')
(D/'386_capturer.mjs').write_text((D.parent/'385_resoudre-en-deux-etapes/385_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
