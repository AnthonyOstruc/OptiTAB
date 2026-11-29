from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
def frac(a,b):return rf'\dfrac{{{a}}}{{{b}}}'
def bands(rows,kind,cor=False):
 H=.65;t='';geometry=[]
 for j,(num,den,W) in enumerate(rows):
  y=-j*2.0;chosen=0 if kind=='construct' and not cor else num
  if chosen:t+=rf'\fill[{G if cor else "otOrange"}!20] (0,{y}) rectangle ({W*chosen/den:.6f},{y+H});'
  t+=rf'\draw[otNavy] (0,{y}) rectangle ({W},{y+H});'
  for k in range(1,den):t+=rf'\draw[otNavy] ({W*k/den:.6f},{y})--({W*k/den:.6f},{y+H});'
  heading=(rf'${frac(num,den)}$' if cor or kind not in ['read','construct'] else 'Tout partagé en '+str(den)+' parts égales')
  if kind=='different':heading=('Petite bande' if j==0 else 'Grande bande')+(rf' : ${frac(num,den)}$' if cor else '')
  t+=label(3.2,y+1.25,heading,G if cor else B,12 if cor else 10)
  geometry.append(dict(num=num,den=den,W=W,H=H,y=y,chosen=chosen,coloredwidth=W*chosen/den,boundaries=[W*k/den for k in range(den+1)]))
 bottom=-2*len(rows)+.7
 relations=[]
 if cor:
  if kind in ['read','construct']:footer=f'{rows[0][0]} parts choisies sur {rows[0][1]}'
  elif kind=='different':footer='Chaque part : moitié de sa bande'
  elif kind=='whole':footer=r'$\dfrac{5}{5}=1$ ; $\dfrac{4}{5}<1$';relations=[(5,5,'=',1,1),(4,5,'<',1,1)]
  else:
   for j in range(0,len(rows),2):
    a,b,_=rows[j];c,d,_=rows[j+1];op='<' if a*d<c*b else '>' if a*d>c*b else '='
    relations.append((a,b,op,c,d))
   footer=' ; '.join(rf'${frac(a,b)}{op}{frac(c,d)}$' for a,b,op,c,d in relations)
  t+=label(3.2,bottom,footer,G,12 if kind not in ['different','read','construct'] else 10)
 else:t+=label(3.2,bottom,'Bandes entières de tailles différentes' if kind=='different' else 'Colorier selon la consigne' if kind=='construct' else 'Nommer la partie coloriée' if kind=='read' else 'Observer les parties choisies',B,10)
 SPECS[CURRENT]=dict(rows=rows,kind=kind,cor=cor,geometry=geometry,relations=relations)
 return t

CASES=[([(3,8,6.4)],'read'),([(3,4,6.4)],'construct'),([(2,6,6.4),(5,6,6.4),(4,8,6.4),(3,8,6.4)],'compare'),([(1,3,6.4),(1,6,6.4)],'compare'),([(1,5,6.4),(1,10,6.4),(1,8,6.4),(1,4,6.4)],'compare'),([(5,5,6.4),(4,5,6.4)],'whole'),([(7,10,6.4),(4,10,6.4)],'compare'),([(1,2,4.0),(1,2,6.4)],'different'),([(2,4,6.4),(1,2,6.4)],'compare'),([(2,5,6.4),(4,5,6.4),(1,4,6.4),(1,8,6.4)],'compare')]
for name,rows,kind in [('c_trois',[(3,8,6.4)],'read'),('c_sixieme',[(2,6,6.4),(5,6,6.4)],'compare'),('c_unitaire',[(1,3,6.4),(1,6,6.4)],'compare'),('c_egalite',[(2,4,6.4),(1,2,6.4)],'compare'),('f_sixieme',[(2,6,6.4),(5,6,6.4)],'compare')]:add(name,bands,rows,kind,True)
for k,(rows,kind) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',bands,rows,kind,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'387_decouvrir-les-fractions/387_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'389':['c_trois','c_sixieme','c_unitaire','c_egalite']},'fiches':{'327':['f_sixieme']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 plan['alt'][name]='Bandes aux parts proportionnelles : '+', '.join(str(a)+' parts choisies sur '+str(b) for a,b,w in data['rows'])+' ; '+('fractions et comparaison complétées en vert.' if data['cor'] else 'données ou construction à réaliser, sans signe de comparaison réponse.')
ids=list(range(5119,5128))+['nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'388_compiler.py').write_text(code.replace('f387','f388').replace('387_compilation','388_compilation'),encoding='utf-8')
code=(D.parent/'387_decouvrir-les-fractions/387_qa.py').read_text(encoding='utf-8').replace('mobile-c388-','mobile-c389-').replace('mobile-f326-','mobile-f327-').replace('387_','388_')
(D/'388_qa.py').write_text(code,encoding='utf-8')
(D/'388_capturer.mjs').write_text((D.parent/'387_decouvrir-les-fractions/387_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
