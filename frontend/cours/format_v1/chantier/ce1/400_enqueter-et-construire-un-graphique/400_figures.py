from pathlib import Path
D=Path(__file__).resolve().parent
code=r'''FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
SERIES={'activites':(['Lecture','Dessin','Ballon'],[4,3,5],'Activités préférées'), 'fruits':(['Pomme','Poire','Banane'],[6,4,3],'Fruits préférés'), 'ajout':(['Lecture','Dessin','Ballon'],[5,3,5],'Après une réponse Lecture'), 'zero':(['À pied','Vélo','Bus'],[4,0,4],'Trajets des huit élèves')}
RAW=['Lecture','Ballon','Dessin','Ballon','Lecture','Dessin','Lecture','Ballon','Dessin','Ballon','Lecture','Ballon']
def xy(p):return f'({p[0]:.5f},{p[1]:.5f})'
def label(x,y,t,c=B,size=11):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at {xy((x,y))} {{{t}}};'
def add(name,fn,*args):
 global CURRENT
 CURRENT=name;FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'
def chart(key,cor=False):
 names,values,title=SERIES[key];xs=[1.2,3.4,5.6];limit=7
 t=r'\begin{scope}[x=.95cm,y=.55cm]'
 t+=label(3.1,9.8,title,B,12)+label(3.1,8.4,'Nombre de personnes',B,11)
 for y in range(limit+1):
  t+=rf'\draw[otMuted!30,line width=.4pt] (0,{y})--(6.7,{y});\draw[otNavy] (-.08,{y})--(0,{y});'+label(-.45,y,str(y),B,10)
 t+=r'\draw[->,otNavy] (0,0)--(0,7.6);\draw[otNavy] (0,0)--(6.7,0);'
 for x,n,v in zip(xs,names,values):
  t+=label(x,-1,n,B,11)
  if cor:
   if v:t+=rf'\fill[otGreenDark!10] ({x-.48},0) rectangle ({x+.48},{v});\draw[otGreenDark,line width=.9pt] ({x-.48},0) rectangle ({x+.48},{v});'
   t+=label(x,v+.5,str(v),G,11)
 t+=label(3.1,-2.5,'Une graduation = une personne',G if cor else B,10)+r'\end{scope}'
 SPECS[CURRENT]=dict(type='chart',cor=cor,key=key,names=names,values=values,xs=xs,limit=limit,unit=1,width=.96)
 return t
def tally(key='activites',cor=True):
 names,values,title=SERIES[key];t=label(2,2,title,B,12);rows=[]
 for k,(n,v) in enumerate(zip(names,values)):
  y=-1.6*k;t+=label(-.5,y,n,B,11)
  if cor:
   for j in range(v):
    x=1+.45*j;t+=rf'\draw[{G},line width=1pt] ({x},{y-.23})--({x},{y+.23});'
  rows.append(dict(name=n,count=v,y=y))
 t+=label(2,-4.6,'Une marque pour une personne',G if cor else B,11)
 SPECS[CURRENT]=dict(type='tally',cor=cor,key=key,rows=rows)
 return t
def table(key='activites',cor=True):
 names,values,title=SERIES[key];t=label(1.5,2,title,B,12)
 t+=label(0,.9,'Choix',B,11)+label(3,.9,'Effectif',B,11)
 for k,(n,v) in enumerate(zip(names,values)):
  y=-.4-1.3*k;t+=label(0,y,n,B,11)+label(3,y,str(v) if cor else '?',G if cor else B,11)
 t+=label(1.5,-4.4,'Une ligne par choix',G if cor else B,11)
 SPECS[CURRENT]=dict(type='table',cor=cor,key=key,names=names,values=values)
 return t
add('c_releve',tally)
add('c_tableau',table)
add('c_barres',chart,'activites',True)
add('c_fruits',chart,'fruits',True)
add('f_barres',chart,'activites',True)
for k in range(1,11):
 key='activites' if k<=6 else ('zero' if k==10 else 'fruits')
 if k==3:add(f'ex{k}_en',tally,key,False)
 elif k in [1,5]:add(f'ex{k}_en',table,key,False)
 else:add(f'ex{k}_en',chart,key,False)
 add(f'ex{k}_cor',chart,'ajout' if k==6 else key,True)
'''
(D/'figures').mkdir(exist_ok=True);(D/'figures/figures.py').write_text(code,encoding='utf-8')
old=D.parent/'399_plans-et-deplacements'
compiler=(old/'399_compiler.py').read_text(encoding='utf-8').replace('399','400').replace("'400':['c_plan','c_rotations','c_trajet','c_retour']","'401':['c_releve','c_tableau','c_barres','c_fruits']").replace("'338':['f_rotations']","'339':['f_barres']")
compiler=compiler.replace("['route','plan','room','turns','supports']","['chart','table','tally']").replace('Plan ou quadrillage : positions, orientation du pion et instructions de déplacement cohérentes avec le texte.','Enquête : catégories, relevé et effectifs ; graphique gradué de un en un, une graduation représente une personne.')
compiler=compiler.replace("[5218,5219,5220,5223,5221,5222,5225,5224,5226,'nouveau-1']","[5228,5229,5227,5230,5231,5232,5235,5234,5233,'nouveau-1']")
(D/'400_compiler.py').write_text(compiler,encoding='utf-8')
(D/'400_capturer.mjs').write_text((old/'399_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
(D/'400_qa.py').write_text((old/'399_qa.py').read_text(encoding='utf-8').replace('399','400').replace('c400-','c401-').replace('f338-','f339-'),encoding='utf-8')
print('25 figures générées.')
