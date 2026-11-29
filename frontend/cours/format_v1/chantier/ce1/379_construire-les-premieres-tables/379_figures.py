from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
# Reprendre les primitives de dessin contrôlées, dans un module autonome.
source=(D.parent/'378_multiplier-et-former-des-paires/figures/figures.py').read_text(encoding='utf-8')
source=source.split("add('c_groupes'")[0]
source=source.replace('y+.34-(k//3)*.34','y+((b+2)//3-1)*.17-(k//3)*.34')
source+=r'''
def table(n,cor=False):
 t=label(2.5,1.,f'Table de {n} : de 0 à 10 groupes')
 values=[]
 for a in range(11):
  values.append(a*n)
  t+=label(a%3*2.5,-(a//3)*.9,f'{a} × {n} = '+(str(a*n) if cor else '?'),G if cor else B)
 SPECS[CURRENT]=dict(kind='table',n=n,values=values,cor=cor)
 return t
def doubles(n,cor=False):
 vals=[n,2*n,4*n];t=''
 for j,v in enumerate(vals):t+=label(j*2.6,0,str(v) if cor or j==0 else '?',G if cor and j else B,15)
 for j in range(2):
  x=j*2.6;t+=rf'\draw[otNavy,->] ({x+.55:.5f},0)--({x+2.05:.5f},0);'
  t+=label(x+1.3,.7,'double',B,10)
 t+=label(2.6,-1.,f'4 × {n} = {4*n}' if cor else 'Produit à retrouver',G if cor else B)
 SPECS[CURRENT]=dict(kind='doubles',n=n,values=vals,cor=cor)
 return t
def memo(cor=False):
 inputs=[(4,7),(3,8),(5,9),(4,9),(3,7)]
 t=label(2.4,1.0,'Cinq cartes de calcul')
 for j,(a,b) in enumerate(inputs):
  x=j%2*4.8;y=-(j//2)*1.1
  t+=label(x,y,f'{a} × {b} = '+(str(a*b) if cor else '?'),G if cor else B,12)
 SPECS[CURRENT]=dict(kind='memo',inputs=inputs,cor=cor)
 return t
def sharing(cor=False):
 if cor:
  t=groups(3,10,True,True)
 else:
  t=label(1.8,1.0,'30 cartes ; 3 paquets égaux')
  for j in range(3):
   x=j*1.8;t+=rf'\draw[otNavy!45,rounded corners=4pt] ({x-.6:.5f},-.5) rectangle ({x+.6:.5f},.3);'
  t+=label(1.8,-1.25,'Cartes par paquet à chercher')
 SPECS[CURRENT]=dict(kind='sharing',total=30,count=3,size=10,cor=cor)
 return t
add('c_trois',table,3,True)
add('c_doubles',doubles,9,True)
add('c_cinq',groups,5,9,True)
add('c_memo',memo,True)
add('f_doubles',doubles,9,True)
for k,a,b in [(1,5,4),(2,2,8),(3,5,9),(6,4,6),(7,8,5),(10,6,3)]:
 for cor,suffix in [(False,'en'),(True,'cor')]:add(f'ex{k}_'+suffix,groups,a,b,cor,True if k in [1,6] else False)
for cor,suffix in [(False,'en'),(True,'cor')]:
 add('ex4_'+suffix,table,3,cor)
 add('ex5_'+suffix,doubles,9,cor)
 add('ex8_'+suffix,sharing,cor)
 add('ex9_'+suffix,memo,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
