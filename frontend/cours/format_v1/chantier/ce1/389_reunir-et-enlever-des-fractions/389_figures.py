from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
def frac(a,b):return rf'\dfrac{{{a}}}{{{b}}}'
def operation(cases,kind='operation',cor=False):
 W=6.4;H=.7;t='';geometry=[]
 for j,(a,b,den,op) in enumerate(cases):
  y=-j*(5.0 if cor else 3.5);result=a+b if op=='+' else a-b;missing=den-result
  if kind=='complement':result=b;missing=a
  if kind=='target' and not cor:
   initial=result;second=0;heading=rf'Objectif : ${frac(result,den)}$'
  elif kind=='red':
   initial=b;second=result if cor else 0;heading=rf'Bleu : ${frac(b,den)}$'
  elif kind=='complement':
   initial=a;second=b if cor else 0;heading=rf'Choix initial : ${frac(a,den)}$'
  else:
   initial=a;second=b;heading=rf'${frac(a,den)} {op} {frac(b,den)}$'
  if cor and kind not in ['complement','target','red']:initial=result;second=0
  if initial:t+=rf'\fill[{G if cor and kind not in ["complement","red"] else "otNavy"}!18] (0,{y}) rectangle ({W*initial/den:.6f},{y+H});'
  if second and (op=='+' or kind in ['complement','red']):
   color='red' if kind=='red' else G if kind in ['complement','colors'] else 'otOrange'
   t+=rf'\fill[{color}!20] ({W*initial/den:.6f},{y}) rectangle ({W*(initial+second)/den:.6f},{y+H});'
  elif second and op=='-':
   t+=rf'\fill[otOrange!20] ({W*(a-b)/den:.6f},{y}) rectangle ({W*a/den:.6f},{y+H});'
   for k in range(a-b,a):t+=rf'\draw[otOrange,dashed] ({W*k/den:.6f},{y})--({W*(k+1)/den:.6f},{y+H});'
  t+=rf'\draw[otNavy] (0,{y}) rectangle ({W},{y+H});'
  for k in range(1,den):t+=rf'\draw[otNavy] ({W*k/den:.6f},{y})--({W*k/den:.6f},{y+H});'
  t+=label(3.2,y+1.4,heading,G if cor else B,12)
  if cor:
   if kind=='complement':caption=rf'Complément : ${frac(b,den)}$'
   else:caption=rf'Résultat : ${frac(result,den)}$'
   t+=label(3.2,y-.8,caption,G,12)
   if kind!='complement':t+=label(3.2,y-1.8,rf'Complément : ${frac(missing,den)}$',G,11)
   else:t+=label(3.2,y-1.8,'Les deux parties forment le tout',G,10)
  else:
   t+=label(3.2,y-.7,'Rouge : reste à colorier' if kind=='red' else 'Complément à chercher' if kind=='complement' else 'Construire deux sommes possibles' if kind=='target' else 'Deux choix distincts à réunir' if op=='+' else 'Orange et pointillés : à retirer',B,10)
  geometry.append(dict(a=a,b=b,den=den,op=op,result=result,missing=missing,W=W,H=H,y=y,initial=initial,second=second,boundaries=[W*k/den for k in range(den+1)]))
 SPECS[CURRENT]=dict(cases=cases,kind=kind,cor=cor,geometry=geometry)
 return t

CASES=[([(1,3,6,'+')],'operation'),([(2,3,8,'+'),(4,2,10,'+')],'operation'),([(5,2,6,'-'),(3,1,5,'-')],'operation'),([(2,3,5,'+'),(3,5,8,'+')],'complement'),([(3,1,4,'+')],'operation'),([(4,3,10,'+')],'colors'),([(10,3,10,'-')],'red'),([(1,2,4,'+')],'operation'),([(1,3,6,'+'),(2,2,6,'+')],'target'),([(7,2,8,'-')],'operation')]
for name,cases,kind in [('c_addition',CASES[0][0],'operation'),('c_retrait',[(5,2,6,'-')],'operation'),('c_complement',[(2,3,5,'+')],'complement'),('c_quarts',CASES[7][0],'operation'),('f_addition',CASES[0][0],'operation')]:add(name,operation,cases,kind,True)
for k,(cases,kind) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',operation,cases,kind,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'388_lire-et-comparer-des-fractions/388_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':");end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'390':['c_addition','c_retrait','c_complement','c_quarts']},'fiches':{'328':['f_addition']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 descriptions=[]
 for a,b,den,op in data['cases']:
  if data['kind']=='complement':descriptions.append(f'{a} parts choisies sur {den} parts égales, complément à chercher')
  elif data['kind']=='target':descriptions.append(f'objectif : {a+b} sixièmes à construire par deux sommes')
  else:descriptions.append(f'{a} parts sur {den}, '+('réunies avec ' if op=='+' else 'dont on retire ')+f'{b} parts de même taille')
 plan['alt'][name]='Parts d’un même tout : '+' ; '.join(descriptions)+' ; '+('résultat et complément complétés dans le corrigé.' if data['cor'] else 'résultat non écrit, parts du problème à interpréter.')
ids=list(range(5128,5137))+['nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
(D/'389_compiler.py').write_text(code.replace('f388','f389').replace('388_compilation','389_compilation'),encoding='utf-8')
code=(D.parent/'388_lire-et-comparer-des-fractions/388_qa.py').read_text(encoding='utf-8').replace('mobile-c389-','mobile-c390-').replace('mobile-f327-','mobile-f328-').replace('388_','389_')
(D/'389_qa.py').write_text(code,encoding='utf-8')
(D/'389_capturer.mjs').write_text((D.parent/'388_lire-et-comparer-des-fractions/388_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
