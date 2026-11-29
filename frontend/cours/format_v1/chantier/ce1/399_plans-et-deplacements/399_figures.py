from pathlib import Path
import json
D=Path(__file__).resolve().parent
code=r'''import math
FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def xy(p):return f'({p[0]:.5f},{p[1]:.5f})'
def label(x,y,t,c=B,size=11):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at {xy((x,y))} {{{t}}};'
def add(n,fn,*args):
 global CURRENT
 CURRENT=n;FIGURES[n]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'
DIRS=[(0,1),(1,0),(0,-1),(-1,0)]
ROUTES={
 'simple':((1,1),0,[('A',2),('R',0),('A',1)]),
 'droite':((2,3),1,[('R',0),('A',1)]),
 'trois':((1,1),0,[('A',2),('R',0),('A',3),('R',0),('A',2)]),
 'retour':((1,1),0,[('A',1),('R',0),('A',2),('R',0),('A',1),('R',0),('A',2),('R',0)]),
 'noe':((2,2),3,[('R',0)]),
 'neuf':((1,1),1,[('A',2),('L',0),('A',1),('R',0),('A',1)]),
 'libre':((1,1),0,[('A',2),('R',0),('A',2),('R',0),('A',1),('L',0),('A',1)])}
def trace(start,d,instructions):
 x,y=start;states=[(x,y,d)];moves=[]
 for op,n in instructions:
  old=(x,y)
  if op=='A':dx,dy=DIRS[d];x+=n*dx;y+=n*dy;moves.append((old,(x,y)))
  else:d=(d+(1 if op=='R' else -1))%4
  states.append((x,y,d))
 return states,moves
def arrow(p,d,color):
 dx,dy=DIRS[d];q=(p[0]+.36*dx,p[1]+.36*dy)
 return rf'\draw[->,{color},line width=1.5pt] {xy(p)}--{xy(q)};'
def route(key,cor=False):
 start,d,ins=ROUTES[key];states,moves=trace(start,d,ins)
 t=label(2.5,5.3,'Trajet et regard final' if cor else 'Départ : flèche bleue',B,12)
 for x in range(7):t+=rf'\draw[otMuted!35,line width=.4pt] ({x-.5},-.5)--({x-.5},4.5);'
 for y in range(6):t+=rf'\draw[otMuted!35,line width=.4pt] (-.5,{y-.5})--(5.5,{y-.5});'
 t+=(arrow(start,d,B) if not cor else '')+label(start[0]+(.25 if d==3 and not cor else -.26),start[1]-.25,'D',B,10)
 if cor:
  for p,q in moves:t+=rf'\draw[{G},line width=1.2pt] {xy(p)}--{xy(q)};'
  x,y,df=states[-1];t+=rf'\draw[{G},line width=1.2pt] {xy((x,y))} circle (.12);'+arrow((x,y),df,G)
  t+=label(2.5,-1.4,'Arrivée : flèche verte',G,11)
 else:t+=label(2.5,-1.3,'Suivre les instructions du texte',B,10)
 SPECS[CURRENT]=dict(type='route',cor=cor,key=key,start=start,direction=d,instructions=ins,states=states,moves=moves)
 return t
ZONES={'classe':(-2,1.7,2.8,1.6),'cour':(1.6,0,2.4,5),'cantine':(-2,-1.7,2.8,1.6)}
def plan(cor=False,mode='ecole'):
 t=label(0,4.1,'Exemple de disposition à adapter',B,12)
 for k,(name,(x,y,w,h)) in enumerate(ZONES.items()):
  t+=rf'\fill[otNavy!5] ({x-w/2},{y-h/2}) rectangle ({x+w/2},{y+h/2});\draw[otNavy] ({x-w/2},{y-h/2}) rectangle ({x+w/2},{y+h/2});'
  t+=label(x,y,name.capitalize() if cor else 'ABC'[k],G if cor else B,11)
 t+=label(0,-3.4,r'Choisir les noms\\et conserver les voisinages' if cor else r'Trois zones pour représenter\\un espace familier',G if cor else B,11)
 SPECS[CURRENT]=dict(type='plan',cor=cor,zones=ZONES,mode=mode)
 return t
def room(cor=False):
 door=(0,0);chair=(1,1);table=(4,4)
 t=label(2,6,'Exemple à comparer à ta pièce',B,12)
 t+=r'\draw[otNavy,line width=.8pt] (-.5,0)--(-.5,5)--(5,5)--(5,0)--(.5,0);'
 t+=label(0,-.6,'Porte',B,11)
 for p,name in [(chair,'Chaise'),(table,'Table')]:
  x,y=p;t+=rf'\fill[otNavy!7] ({x-.45},{y-.3}) rectangle ({x+.45},{y+.3});\draw[otNavy] ({x-.45},{y-.3}) rectangle ({x+.45},{y+.3});'+label(x,y+.8,name,B,11)
 if cor:
  t+=label(1,2.3,'Près de la porte',G,10)+label(2.5,3.0,r'Loin de la porte\\Près du mur du haut',G,10)
 SPECS[CURRENT]=dict(type='room',cor=cor,door=door,chair=chair,table=table)
 return t
def turns(cor=True):
 t=label(0,5.8,'Quarts de tour à droite',B,12);rows=[]
 for d in range(4):
  y=4-2*d;p=(-1.7,y);q=(1.7,y);df=(d+1)%4
  t+=arrow(p,d,B)+arrow(q,df,G)+label(0,y,'puis',B,10)
  rows.append(dict(before=d,after=df,p=p,q=q))
 t+=label(0,-3.2,'Tourner se fait sur place',G,11)
 SPECS[CURRENT]=dict(type='turns',cor=True,rows=rows)
 return t
def supports(cor=False):
 t=label(0,4,'Repères schématiques à comparer',B,12);items=[]
 for side in range(2):
  cx=-2.2 if side==0 else 2.2
  for k,p in enumerate([(-.7,.7),(.7,-.7)]):
   x,y=p;q=(cx+x,y)
   t+=rf'\fill[otNavy!5] ({x+cx-.65},{y-.45}) rectangle ({x+cx+.65},{y+.45});\draw[otNavy] ({x+cx-.65},{y-.45}) rectangle ({x+cx+.65},{y+.45});'
   t+=label(*q,('École' if k==0 else 'Cour') if cor else str(k+1),G if cor else B,10)
   items.append(dict(side=side,k=k,point=q))
 t+=label(0,-2.5,r'Illustration seulement : utiliser\\un vrai plan et une vraie photo',B,10)
 if cor:t+=label(0,2.4,'Mêmes voisins ; même orientation',G,10)
 SPECS[CURRENT]=dict(type='supports',cor=cor,items=items)
 return t
add('c_plan',plan,True)
add('c_rotations',turns)
add('c_trajet',route,'simple',True)
add('c_retour',route,'retour',True)
add('f_rotations',turns)
for k,key in [(1,'simple'),(4,'libre'),(5,'droite'),(6,'trois'),(8,'retour'),(9,'noe'),(10,'neuf')]:
 for cor,suffix in [(False,'en'),(True,'cor')]:add(f'ex{k}_{suffix}',route,key,cor)
for k,fn in [(2,plan),(3,room),(7,supports)]:
 for cor,suffix in [(False,'en'),(True,'cor')]:add(f'ex{k}_{suffix}',fn,cor)
'''
(D/'figures').mkdir(exist_ok=True)
(D/'figures/figures.py').write_text(code,encoding='utf-8')
old=D.parent/'398_solides-faces-aretes-et-sommets'
compiler=(old/'398_compiler.py').read_text(encoding='utf-8').replace('398','399').replace("'399':['c_six','c_cube','c_pyramide','c_assemblage']","'400':['c_plan','c_rotations','c_trajet','c_retour']").replace("'337':['f_cube']","'338':['f_rotations']")
compiler=compiler.replace("['poly','six','materials','faces','objects','assembly']","['route','plan','room','turns','supports']").replace('Vue ou modèle de solides : positions dans l’espace, faces et liaisons calculées ; observer les parties visibles et cachées.','Plan ou quadrillage : positions, orientation du pion et instructions de déplacement cohérentes avec le texte.')
compiler=compiler.replace("[5209,5210,5211,5212,5213,5214,5215,5216,5217,'nouveau-1']","[5218,5219,5220,5223,5221,5222,5225,5224,5226,'nouveau-1']")
(D/'399_compiler.py').write_text(compiler,encoding='utf-8')
(D/'399_capturer.mjs').write_text((old/'398_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
(D/'399_qa.py').write_text((old/'398_qa.py').read_text(encoding='utf-8').replace('398','399').replace('c399-','c400-').replace('f337-','f338-'),encoding='utf-8')
print('25 figures générées ; aucune écriture distante.')
