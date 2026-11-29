FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'
def groups(a,b,cor=False,rectangle=False):
 coords=[];t=''
 if rectangle:
  for j in range(a):
   for k in range(b):coords.append((k*.57,-j*.57))
  cx=(b-1)*.57/2
  t+=label(cx,1.05,f'{a} lignes de {b} points')
  bottom=-(a-1)*.57-1
 else:
  cols=min(a,3);rows=(a+cols-1)//cols;cx=(cols-1)*2.0/2
  for j in range(a):
   x=(j%cols)*2.;y=-(j//cols)*2.
   t+=rf'\draw[otNavy!45,rounded corners=4pt] ({x-.65:.5f},{y-.65:.5f}) rectangle ({x+.65:.5f},{y+.65:.5f});'
   for k in range(b):coords.append((x+(k%3-1)*.34,y+((b+2)//3-1)*.17-(k//3)*.34))
  t+=label(cx,1.1,f'{a} '+('groupe' if a==1 else 'groupes')+f' de {b} points')
  bottom=-(rows-1)*2.-1.15
 for x,y in coords:t+=point(x,y)
 t+=label(cx,bottom,f'{a} × {b} = {a*b}' if cor else 'Total à chercher',G if cor else B)
 if rectangle and cor:t+=label(cx,bottom-.65,f'{b} × {a} = {a*b}',G)
 SPECS[CURRENT]=dict(kind='groups',a=a,b=b,coords=coords,cor=cor,rectangle=rectangle)
 return t
def pairs(n,cor=False):
 t=label(2.2,1.0,f'{n} objets à associer deux par deux');coords=[];boxes=[]
 if cor:
  for j in range(n//2):
   x=j%4*1.4;y=-(j//4)*1.0
   boxes.append((x,y))
   t+=rf'\draw[otGreenDark,rounded corners=4pt] ({x-.25:.5f},{y-.3:.5f}) rectangle ({x+.85:.5f},{y+.3:.5f});'
   coords.extend([(x,y),(x+.6,y)])
  rows=(n//2+3)//4
  if n%2:coords.append((2.2,-rows*1.0))
  bottom=-rows*1.0-1
  t+=label(2.2,bottom,f'{n//2} paires ; {n%2} objet isolé',G)
  t+=label(2.2,bottom-.65,f'{n//2} × 2 + {n%2} = {n}',G)
 else:
  coords=[((j%6)*.8,-(j//6)*.8) for j in range(n)]
  t+=label(2.2,-((n+5)//6)*.8-.6,'Paires et objet isolé à chercher')
 for x,y in coords:t+=point(x,y)
 SPECS[CURRENT]=dict(kind='pairs',n=n,coords=coords,boxes=boxes,cor=cor)
 return t
def cards(nums,cor=False):
 t=label(1.6,1.0,'Quels nombres sont pairs ?')
 for j,n in enumerate(nums):
  x=j%2*3.2;y=-(j//2)*1.7
  t+=label(x,y,str(n),B,15)
  if cor:t+=label(x,y-.6,'pair' if n%2==0 else 'impair',G)
 SPECS[CURRENT]=dict(kind='cards',nums=nums,cor=cor)
 return t
def sequence(start,end,cor=False):
 t=label(2.0,1.0,f'Pairs de {start} à {end}')
 nums=list(range(start,end+1,2))
 if cor:
  for j,n in enumerate(nums):t+=label(j%3*2.0,-(j//3)*1.05,str(n),G,13)
  t+=label(2.,-2.5,'Un pas : ajouter 2',B)
 else:
  t+=label(2.,0,'Bornes incluses')+label(2.,-.8,'Avancer de 2 en 2')+label(2.,-1.6,'Nombres à écrire')
 SPECS[CURRENT]=dict(kind='sequence',start=start,end=end,nums=nums,cor=cor)
 return t
def empty(a,cor=False):
 t=label(1.8,1.,f'{a} boîtes vides')
 for j in range(a):
  x=j%3*1.8;y=-(j//3)*1.4
  t+=rf'\draw[otNavy!45,rounded corners=4pt] ({x-.55:.5f},{y-.4:.5f}) rectangle ({x+.55:.5f},{y+.4:.5f});'
 t+=label(1.8,-3.0,f'{a} × 0 = 0' if cor else 'Nombre d’objets à chercher',G if cor else B)
 SPECS[CURRENT]=dict(kind='empty',a=a,cor=cor)
 return t
def add(name,func,*args,**kw):
 global CURRENT
 CURRENT=name;FIGURES[name]='\\begin{tikzpicture}\n'+func(*args,**kw)+'\n\\end{tikzpicture}'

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
