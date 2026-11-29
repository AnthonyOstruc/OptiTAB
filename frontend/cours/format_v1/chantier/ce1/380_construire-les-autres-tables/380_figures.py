from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'379_construire-les-premieres-tables/figures/figures.py').read_text(encoding='utf-8').split("add('c_trois'")[0]
source+=r'''
def rows(a,b,split,cor=False):
 t=groups(a,b,cor,True)
 y=-(split-.5)*.57
 t+=rf'\draw[otMuted,dashed] (-.3,{y:.5f})--({(b-1)*.57+.3:.5f},{y:.5f});'
 if cor:
  t+=label((b-1)*.57/2,-(a-1)*.57-2.3,f'{split*b} + {(a-split)*b} = {a*b}',G)
 SPECS[CURRENT]=dict(kind='rows',a=a,b=b,split=split,cor=cor,coords=[(k*.57,-j*.57) for j in range(a) for k in range(b)])
 return t
def nine(b,cor=False):
 t=label(2.2,1.0,f'9 groupes de {b} : un détour par 10')
 t+=label(0,0,f'10 × {b}',B,12)+label(4.4,0,f'9 × {b}',B,12)
 t+=label(0,-.8,str(10*b) if cor else '?',G if cor else B,14)
 t+=label(4.4,-.8,str(9*b) if cor else '?',G if cor else B,14)
 t+=r'\draw[otNavy,->] (1.0,-.8)--(3.4,-.8);'
 t+=label(2.2,-.1,f'− {b}',B,11)
 t+=label(2.2,-1.8,'Retirer un groupe entier',B,10)
 SPECS[CURRENT]=dict(kind='nine',b=b,start=10*b,end=9*b,cor=cor)
 return t
def squarecards(cor=False):
 t=label(1.4,1.0,'Produits de deux facteurs égaux')
 for j,(a,z) in enumerate([(7,49),(8,64),(9,81)]):t+=label(1.4,-j*.9,f'{a} × {a} = '+(str(z) if cor else '?'),G if cor else B,13)
 SPECS[CURRENT]=dict(kind='squares',inputs=[7,8,9],cor=cor)
 return t
def holes(cor=False):
 t=label(1.2,1.,'Retrouver les facteurs')
 for j,(a,b,z,pos) in enumerate([(8,6,48,1),(7,9,63,1),(8,9,72,0)]):
  left=str(a) if cor or pos!=0 else '?';right=str(b) if cor or pos!=1 else '?'
  t+=label(1.2,-j*.9,f'{left} × {right} = {z}',G if cor else B,13)
 SPECS[CURRENT]=dict(kind='holes',answers=[6,9,8],cor=cor)
 return t
add('c_six',rows,6,7,5,True)
add('c_huit',rows,8,6,4,True)
add('c_neuf',nine,7,True)
add('c_carres',squarecards,True)
add('f_neuf',nine,7,True)
for k,a,b,cut in [(1,6,7,5),(2,6,6,5),(5,8,6,4),(7,7,9,5),(8,7,8,5),(9,8,7,4),(10,9,8,5)]:
 for cor,suffix in [(False,'en'),(True,'cor')]:add(f'ex{k}_'+suffix,rows,a,b,cut,cor)
for cor,suffix in [(False,'en'),(True,'cor')]:
 add('ex3_'+suffix,holes,cor)
 add('ex4_'+suffix,nine,7,cor)
 add('ex6_'+suffix,squarecards,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
