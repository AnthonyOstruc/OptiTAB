FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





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
