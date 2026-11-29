from pathlib import Path
import json,shutil
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
code=r'''FIGURES={};SPECS={};CURRENT=''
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
   for k in range(b):coords.append((x+(k%3-1)*.34,y+.34-(k//3)*.34))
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
add('c_groupes',groups,3,4,True)
add('c_rectangle',groups,4,6,True,True)
add('c_zero',empty,5,True)
add('c_paires',pairs,17,True)
add('c_suite',sequence,768,778,True)
add('f_groupes',groups,3,4,True)
for name,a,b,rect in [('ex1',4,6,True),('ex2',4,7,False),('ex3',5,3,False),('ex6',1,8,False),('ex7',6,4,False),('ex9',3,8,True),('ex10',8,2,False)]:
 for cor,suffix in [(False,'en'),(True,'cor')]:add(name+'_'+suffix,groups,a,b,cor,rect)
for cor,suffix in [(False,'en'),(True,'cor')]:
 add('ex4_'+suffix,cards,[124,305,678,911],cor)
 add('ex5_'+suffix,sequence,768,778,cor)
 add('ex8_'+suffix,pairs,17,cor)
'''
(D/'figures/figures.py').write_text(code,encoding='utf-8')
print('26 figures définies')
