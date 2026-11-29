"""Installe une source TikZ indépendante des données de rédaction détaillées."""
from pathlib import Path
import shutil
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
(D/'figures/images').mkdir(exist_ok=True)
shutil.copy2(D/'371_donnees.json',D/'figures/donnees.json')
source=r'''from pathlib import Path
import json
B='otNavy';G='otGreenDark'
DATA=json.loads((Path(__file__).parent/'donnees.json').read_text(encoding='utf-8'))
FIGURES={};SPECS={};CURRENT=''
def note(x,y,text,color=B,size=10):
 return rf'\node[text={color},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{text}}};'
def line(x,y,a,b):
 return rf'\draw[otNavy,line width=.65pt] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def record(kind,**data):SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,**data))
def piece(x,y,value,u=.085):
 w,h=(10*u,10*u) if value==100 else (u,10*u) if value==10 else (u,u)
 t=rf'\draw[otNavy,line width=.65pt] ({x:.5f},{y:.5f}) rectangle ({x+w:.5f},{y+h:.5f});'
 if value==100:
  for j in range(1,10):t+=line(x+j*u,y,x+j*u,y+h)+line(x,y+j*u,x+w,y+j*u)
 if value==10:
  for j in range(1,10):t+=line(x,y+j*u,x+w,y+j*u)
 record('piece',value=value,x=x,y=y,w=w,h=h,unit=u)
 return t
def pic(text):return '\\begin{tikzpicture}\n'+text+'\n\\end{tikzpicture}'
def collection(rep,cor=False,title=None,y=0,total=True,show_zero=True):
 t='';c,d,u=rep
 if title:t+=note(3.25,y+1.4,title)
 for count,value,word in [(c,100,'Plaques de cent'),(d,10,'Barres de dix'),(u,1,'Cubes isolés')]:
  if count==0 and not show_zero:continue
  t+=note(3.25,y+.55,word)
  cols=5 if value==100 else 14 if value==10 else 15
  dx=1.12 if value==100 else .38 if value==10 else .35
  step=1.15 if value==100 else 1.2 if value==10 else .6
  rows=max(1,(count+cols-1)//cols)
  for j in range(count):t+=piece(.4+(j%cols)*dx,y-.85-(j//cols)*step,value)
  bottom=y-.85-(rows-1)*step
  if cor:
   word='centaine' if value==100 else 'dizaine' if value==10 else 'unité'
   if count>1:word+='s'
   t+=note(3.25,bottom-.5,f'{count} '+word,G)
  y=bottom-1.55
 value=100*c+10*d+u
 if cor and total:t+=note(3.25,y+.1,f'Total : {value}',G,11)
 record('collection',rep=list(rep),value=value,cor=cor)
 return t
def table(reps,total,heading):
 t=note(3.25,1.5,heading)
 for k,label in enumerate(['Centaines','Dizaines','Unités']):t+=note(1.1+2.2*k,.6,label)
 for j,rep in enumerate(reps):
  y=-.5-1.1*j
  for k,v in enumerate(rep):
   x=2.2*k
   t+=rf'\draw[otNavy,line width=.7pt] ({x:.4f},{y-.4:.4f}) rectangle ({x+2.2:.4f},{y+.4:.4f});'
   t+=note(x+1.1,y,str(v),G,11)
 t+=note(3.25,-1.4-1.1*len(reps),f'Même total : {total}',G,11)
 record('table',reps=reps,value=total)
 return pic(t)
def exchange(start,end,heading):
 t=collection(start,True,heading,0,False,False)
 # Chaque groupe est séparé ; les quantités inscrites expliquent l'échange du cours.
 height=0
 for count,cols,step in zip(start,[5,14,15],[1.15,1.2,.6]):
  if count:height+=2.4+(((count+cols-1)//cols)-1)*step
 y=-height-2.4
 t+=note(3.25,y+2.3,r'$\Downarrow$',G,15)
 t+=collection(end,True,'Après échange',y,False,False)
 record('exchange',start=start,end=end)
 return pic(t)
def tens():
 rep=[3,5,2]
 t=table([rep,[0,35,2]],352,'Les dizaines dans 352')
 t=t.replace('\\end{tikzpicture}',note(3.25,-5.8,'Chiffre des dizaines : 5',G)+note(3.25,-6.7,'Dizaines complètes : 35',G)+'\\end{tikzpicture}')
 return t
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('c_representer',lambda:pic(collection((3,5,2),True,'Une collection de cubes')))
add('c_unites',lambda:exchange((0,0,17),(0,1,7),'Dix unités deviennent une dizaine'))
add('c_centaines',lambda:exchange((0,13,0),(1,3,0),'Dix dizaines deviennent une centaine'))
add('c_dizaines',tens)
add('f_decompositions',lambda:table([[3,5,2],[2,15,2],[0,35,2]],352,'Trois rangements de 352'))
for k,case in enumerate(DATA,1):
 rep=case['rep'];value=sum(v*m for v,m in zip(rep,[100,10,1]))
 canon=[value//100,value//10%10,value%10]
 if case['id']=='4974':canon=[4,0,7];value=407
 if case['id']=='4966':canon=[3,11,6]
 if case['id']=='4969':canon=[2,10,5]
 if case['id']=='4972':canon=[0,23,6]
 add(f'en{k}_collection',lambda rep=rep:pic(collection(rep,False)))
 # Les chiffres des rangs sont complétés en vert, sans modifier le matériel donné.
 if case['id']=='4971':
  add(f'ex{k}_cor',lambda:table([[5,0,83]],583,'Cinq centaines et le reste'))
 else:
  add(f'ex{k}_cor',lambda canon=canon:pic(collection(canon,True,'Après vérification')))
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
print('Source TikZ installée.')
