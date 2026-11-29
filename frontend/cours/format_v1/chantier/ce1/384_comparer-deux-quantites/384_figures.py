from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'383_le-tout-les-parties-et-le-depart/figures/figures.py').read_text(encoding='utf-8').split('def story(')[0]
source+=r'''
def comparison(small,large,unknown,names,unit,cor=False):
 W=6.4;L=W*small/large;gap=large-small
 vals={'small':small,'large':large,'gap':gap}
 def shown(key):return '?' if unknown==key and not cor else str(vals[key])
 t=label(W/2,1.05,names[0]+' : '+shown('small'),G if cor and unknown=='small' else B,11)
 t+=rf'\draw[otNavy] (0,0) rectangle ({L:.6f},.4);'
 t+=label(W/2,-.5,names[1]+' : '+shown('large'),G if cor and unknown=='large' else B,11)
 t+=rf'\draw[otNavy] (0,-1.6) rectangle ({W},-1.2);'
 if gap:
  t+=rf'\draw[otMuted,dashed] ({L:.6f},-1.6)--({L:.6f},-1.2);'
  t+=rf'\draw[otNavy] ({L:.6f},-1.9)--({L:.6f},-2.1)--({W},-2.1)--({W},-1.9);'
 t+=label(W/2,-2.8,'Écart : '+shown('gap')+' '+unit,G if cor and unknown=='gap' else B,11)
 if cor:t+=label(W/2,-3.6,f'{small} + {gap} = {large}',G,11)
 else:t+=label(W/2,-3.6,'Petite quantité, grande et écart',B,10)
 SPECS[CURRENT]=dict(small=small,large=large,gap=gap,unknown=unknown,names=names,unit=unit,cor=cor,width=W,smallwidth=L)
 return t

add('c_noe',comparison,125,153,'large',['Lina','Noé'],'cartes',True)
add('c_zoe',comparison,226,304,'small',['Zoé','Mila'],'perles',True)
add('c_ecoles',comparison,196,238,'gap',['Petite école','Grande école'],'élèves',True)
add('c_egalite',comparison,125,125,'gap',['Lina','Sami'],'carte',True)
add('f_zoe',comparison,226,304,'small',['Zoé','Mila'],'perles',True)
CASES=[(125,153,'large',['Lina','Noé'],'cartes'),(196,238,'gap',['Petite école','Grande école'],'élèves'),(175,221,'large',['Bac bleu','Bac rouge'],'cubes'),(226,304,'small',['Zoé','Mila'],'perles'),(95,140,'gap',['Petite ficelle','Grande ficelle'],'cm'),(125,125,'gap',['Lina','Sami'],'carte'),(38,50,'large',['Premier jeu','Autre jeu'],'euros'),(54,63,'small',['Noé','Lina'],'billes'),(185,240,'gap',['B','A'],'cartes'),(86,103,'gap',['Équipe A','Équipe B'],'bouchons')]
for k,(small,large,unknown,names,unit) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',comparison,small,large,unknown,names,unit,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'383_le-tout-les-parties-et-le-depart/383_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'385':['c_noe','c_zoe','c_ecoles','c_egalite']},'fiches':{'323':['f_zoe']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 alt=f"Deux barres alignées pour {data['names'][0]} et {data['names'][1]}, longueurs proportionnelles aux quantités ; "
 plan['alt'][name]=alt+('inconnue et comparaison complétées en vert.' if data['cor'] else 'quantité ou écart inconnu masqué par un point d’interrogation.')
ids=[5083,5084,5085,5086,5087,5088,5089,5090,5091,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'384_compiler.py').write_text(code.replace('f383','f384').replace('383_compilation','384_compilation'),encoding='utf-8')
code=(D.parent/'383_le-tout-les-parties-et-le-depart/383_qa.py').read_text(encoding='utf-8').replace("'mobile-c384-'","'mobile-c385-'").replace("'mobile-f322-'","'mobile-f323-'").replace("'383_'","'384_'").replace("D/'383_qa.py'","D/'384_qa.py'")
(D/'384_qa.py').write_text(code,encoding='utf-8')
