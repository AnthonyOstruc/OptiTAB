# -*- coding: utf-8 -*-
"""Solides en projection parallèle, patrons et vues : figures TikZ originales."""
from pathlib import Path
import math,json
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def xy(p):return f'({p[0]:.6f},{p[1]:.6f})'
def node(x,y,t,c=BLUE,size=''):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{size+t}}};'
def line(a,b,c=BLUE,style=''):return rf'\draw[{c},line width=1pt{","+style if style else ""}] {xy(a)}--{xy(b)};'
def pic(L,scale=1):return f'\\begin{{tikzpicture}}[scale={scale}]\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def poly(p,c=BLUE,fill=None,style=''):
 return rf'\draw[draw={c},fill={fill or c+"!8"},line width=1pt{","+style if style else ""}] '+'--'.join(xy(q) for q in p)+'--cycle;'
def project(p):x,y,z=p;return (x+.45*y,z+.32*y)
def placed(p,x=0,y=0,s=1):return [(x+s*u,y+s*v) for u,v in p]
def rect(x,y,w,h,c=BLUE,fill=None,style=''):return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,fill,style)

BOX_FACES=[(0,1,2,3),(1,5,6,2),(3,2,6,7),(4,7,6,5),(0,3,7,4),(0,4,5,1)]
BOX_EDGES={(0,1),(1,2),(2,3),(0,3),(4,5),(5,6),(6,7),(4,7),(0,4),(1,5),(2,6),(3,7)}
BOX_HIDDEN={(0,4),(4,5),(4,7)}
def box_vertices(w=2,d=2,h=2):return [(0,0,0),(w,0,0),(w,0,h),(0,0,h),(0,d,0),(w,d,0),(w,d,h),(0,d,h)]
def box(w=2,d=2,h=2,x=0,y=0,s=1,c=BLUE,hidden=True,letters=False):
 p=placed([project(q) for q in box_vertices(w,d,h)],x,y,s);L=[]
 for k,face in enumerate(BOX_FACES[:3]):L.append(poly([p[i] for i in face],c,c+['!7','!15','!4'][k]))
 for a,b in sorted(BOX_EDGES):
  if (a,b) in BOX_HIDDEN:
   if hidden:L.append(line(p[a],p[b],'otMuted','dashed'))
  else:L.append(line(p[a],p[b],c))
 if letters:
  offsets=[(-.22,-.23),(.22,-.23),(-.3,-.28),(-.22,.12),(-.23,.18),(.24,-.05),(.24,.2),(-.18,.24)]
  for (u,v),n,(dx,dy) in zip(p,'ABCDEFGH',offsets):L.append(node(u+dx,v+dy,f'${n}$',c))
 return L

PRISM_VERTS=[(0,0,0),(2,0,0),(.5,0,1.8),(0,2,0),(2,2,0),(.5,2,1.8)]
PRISM_FACES=[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(0,2,5,3)]
PRISM_EDGES={(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)};PRISM_HIDDEN={(0,3),(3,4),(3,5)}
PYRAMID_VERTS=[(0,0,0),(2,0,0),(2,2,0),(0,2,0),(1,1,2.4)]
PYRAMID_FACES=[(0,3,2,1),(0,1,4),(1,2,4),(2,3,4),(0,4,3)]
PYRAMID_EDGES={(0,1),(1,2),(2,3),(0,3),(0,4),(1,4),(2,4),(3,4)};PYRAMID_HIDDEN={(0,3),(2,3),(3,4)}
def polyhedron(verts,faces,edges,hidden,x=0,y=0,c=BLUE):
 p=placed([project(q) for q in verts],x,y);L=[]
 for a,b in sorted(edges):L.append(line(p[a],p[b],'otMuted' if (a,b) in hidden else c,'dashed' if (a,b) in hidden else ''))
 return L
def prism(x=0,y=0,c=BLUE):return polyhedron(PRISM_VERTS,PRISM_FACES,PRISM_EDGES,PRISM_HIDDEN,x,y,c)
def pyramid(x=0,y=0,c=BLUE):return polyhedron(PYRAMID_VERTS,PYRAMID_FACES,PYRAMID_EDGES,PYRAMID_HIDDEN,x,y,c)
def sphere(x=0,y=0,c=BLUE):
 return [rf'\draw[{c},fill={c}!6,line width=1pt] ({x+1.3},{y+1.3}) circle (1.15);',rf'\draw[otMuted,dashed] ({x+1.3},{y+1.3}) ellipse (1.15 and .3);']
def cylinder(x=0,y=0,c=BLUE):
 return [line((x+.2,y+.3),(x+.2,y+2.3),c),line((x+2.4,y+.3),(x+2.4,y+2.3),c),rf'\draw[{c},fill={c}!6,line width=1pt] ({x+1.3},{y+2.3}) ellipse (1.1 and .3);',rf'\draw[otMuted,dashed] ({x+2.4},{y+.3}) arc[start angle=0,end angle=180,x radius=1.1,y radius=.3];',rf'\draw[{c},line width=1pt] ({x+.2},{y+.3}) arc[start angle=180,end angle=360,x radius=1.1,y radius=.3];']
def cone(x=0,y=0,c=BLUE):
 return [line((x+.2,y+.3),(x+1.3,y+2.65),c),line((x+2.4,y+.3),(x+1.3,y+2.65),c),rf'\draw[otMuted,dashed] ({x+2.4},{y+.3}) arc[start angle=0,end angle=180,x radius=1.1,y radius=.3];',rf'\draw[{c},line width=1pt] ({x+.2},{y+.3}) arc[start angle=180,end angle=360,x radius=1.1,y radius=.3];']
def families(corr=False):
 L=[];names=['Cube','Pavé droit','Boule','Cylindre','Cône','Pyramide','Prisme droit'];col=GREEN if corr else BLUE
 for k in range(7):
  x=(k%2)*4.5;y=-(k//2)*4.8
  if k==0:L+=box(x=x,y=y,c=col)
  elif k==1:L+=box(2.6,1.5,1.7,x,y,c=col)
  elif k==2:L+=sphere(x,y,col)
  elif k==3:L+=cylinder(x,y,col)
  elif k==4:L+=cone(x,y,col)
  elif k==5:L+=pyramid(x,y,col)
  else:L+=prism(x,y,col)
  L.append(node(x+1.4,y+3.4,names[k] if corr else chr(65+k),col))
 return pic(L,.7)
def inventories(corr=False):
 L=[];col=GREEN if corr else BLUE
 for k,(w,d,h,title) in enumerate([(2,2,2,'Cube'),(3,1.5,1.6,'Pavé droit')]):
  y=-k*5.2;L+=box(w,d,h,y=y,c=col,letters=True)+[node(1.5,y+3.4,title,col)]
  if corr:L.append(node(1.5,y-1,'6 faces ; 12 arêtes ; 8 sommets',GREEN))
 return pic(L)
def comparison(corr=False):
 L=[];col=GREEN if corr else BLUE
 for k,fn,title in [(0,prism,'P : prisme droit'),(1,pyramid,'Q : pyramide à base carrée')]:
  y=-k*5.5;L+=fn(y=y,c=col)+[node(1.5,y+3.6,title,col)]
  if corr:L += [node(1.5,y-.7,['2 triangles et 3 rectangles','1 carré et 4 triangles'][k],GREEN),node(1.5,y-1.3,['5 faces ; 9 arêtes ; 6 sommets','5 faces ; 8 arêtes ; 5 sommets'][k],GREEN)]
 return pic(L)

CUBE_NET={1:(0,0),2:(1,0),3:(2,0),4:(3,0),5:(1,1),6:(1,-1)}
NETS=[set(CUBE_NET.values()),{(i,0) for i in range(6)},{(i,j) for i in range(3) for j in range(2)}]
def net_cells(cells,x=0,y=0,unit=.7,c=BLUE,numbered=False,coloured=False):
 L=[]
 for key,(a,b) in cells.items():
  fill=c+'!8'
  if coloured:fill=GREEN+'!12'
  L.append(rect(x+a*unit,y+b*unit,unit,unit,c,fill))
  if numbered:L.append(node(x+(a+.5)*unit,y+(b+.5)*unit,str(key),c))
 return L
def cube_net(corr=False):
 col=GREEN if corr else BLUE;L=net_cells(CUBE_NET,c=col,numbered=True,coloured=corr)
 L += [node(1.4,2.2,'Chaque carré : 2 cm de côté',col)]
 if corr:L.append(node(1.4,-1.35,'Opposées : 1/3 ; 2/4 ; 5/6',GREEN))
 return pic(L)
def choose_nets(corr=False):
 L=[]
 for k,cells in enumerate(NETS):
  y=-k*4.7;col=GREEN if corr and k==0 else BLUE
  L+=net_cells(dict(enumerate(sorted(cells))),y=y,unit=.65,c=col)
  L.append(node(1.95,y+2.15,chr(65+k),col))
  if corr:L.append(node(1.95,y-1.25,['Oui : six faces différentes','Non : des faces se superposent','Non : quatre carrés autour d’un coin'][k],GREEN))
 return pic(L)

PAVE_NET={'A':(0,0,4,2),'B':(4,0,3,2),'C':(7,0,4,2),'D':(11,0,3,2),'E':(0,2,4,3),'F':(0,-3,4,3)}
def pave_net(corr=False,missing=False):
 s=.38;L=[];col=GREEN if corr else BLUE
 for name,(x,y,w,h) in PAVE_NET.items():
  if missing and name=='F' and not corr:
   L += [rect(x*s,y*s,w*s,h*s,'otMuted','white','dashed'),node((x+w/2)*s,(y+h/2)*s,'F ?', 'otMuted')];continue
  fill='white' if corr else BLUE+'!5'
  L += [rect(x*s,y*s,w*s,h*s,col,fill),node((x+w/2)*s,(y+h/2)*s,rf'\shortstack{{{name}\\${w}\times{h}$}}',col,r'\footnotesize ')]
 L.append(node(2.66,2.35,'Dimensions en cm',col))
 if corr:L.append(node(2.66,-1.7,'Opposées : A/C ; B/D ; E/F',GREEN))
 if missing and corr:L.append(node(2.66,-2.35,'X remplace la face F : 4 cm sur 3 cm',GREEN))
 return pic(L)

def full_block(corr=False):
 col=GREEN if corr else BLUE;L=box(3,2,2,c=col,hidden=False)
 # Quadrillages des faces visibles : unités correspondant aux petits cubes.
 for x in [1,2]:
  L += [line(project((x,0,0)),project((x,0,2)),col),line(project((x,0,2)),project((x,2,2)),col)]
 L += [line(project((0,0,1)),project((3,0,1)),col),line(project((3,0,1)),project((3,2,1)),col),line(project((3,1,0)),project((3,1,2)),col),line(project((0,1,2)),project((3,1,2)),col)]
 L += [node(1.95,3.4,r'\shortstack{3 de large ; 2 de profondeur\\2 étages complets}',col),line((1.5,-.6),(1.5,-.1),col,'->'),node(1.5,-1,'Avant',col)]
 if corr:L.append(node(1.95,-1.7,'6 cubes par étage ; 12 cubes',GREEN))
 return pic(L)

HEIGHTS={(0,0):2,(1,0):1,(0,1):1,(1,1):1}
VOXELS={(x,y,z) for (x,y),h in HEIGHTS.items() for z in range(h)}
def assembly(corr=False):
 col=GREEN if corr else BLUE;L=[]
 for x,y,z in sorted(VOXELS,key=lambda p:(-p[1],p[0],p[2])):
  faces=[]
  if (x,y-1,z) not in VOXELS:faces.append(([(x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)],'!8'))
  if (x+1,y,z) not in VOXELS:faces.append(([(x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)],'!18'))
  if (x,y,z+1) not in VOXELS:faces.append(([(x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)],'!4'))
  for face,fill in faces:L.append(poly([project(p) for p in face],col,col+fill))
 L += [line((.8,-.6),(.8,-.1),col,'->'),node(.8,-1,'Avant',col)]
 if corr:L += [node(1.3,3,'2 cubes devant à gauche',GREEN),node(1.3,-1.7,'2 + 1 + 1 + 1 = 5 cubes',GREEN)]
 return pic(L)
def view_cells(heights,x,y,col=BLUE,unit=.7):
 return [rect(x+i*unit,y+j*unit,unit,unit,col,col+'!10') for i,h in enumerate(heights) for j in range(h)]
SMALL_VIEWS={'face':[2,1],'gauche':[2,1],'droite':[1,2]}
def views(small=True,corr=False):
 col=GREEN if corr else BLUE;L=[];u=.7
 specs=[('face',0,0),('dessus',4.2,0),('gauche',0,-4.8),('droite',4.2,-4.8)]
 for key,x,y in specs:
  L.append(node(x+1,y+2.3,'Vue de '+key,col))
  if key=='dessus':
   width=2 if small else 3
   for a in range(width):
    for b in range(2):L.append(rect(x+a*u,y+b*u,u,u,col,col+'!10'))
   L.append(node(x+1,y-.6,'Avant en bas',col))
  else:
   hs=SMALL_VIEWS[key] if small else ([2,2,2] if key=='face' else [2,2])
   L+=view_cells(hs,x,y,col)
   caption='Gauche vers droite' if key=='face' else (r'Avant $\to$ arrière' if key=='gauche' else r'Arrière $\to$ avant')
   L.append(node(x+1,y-.6,caption,col))
 return pic(L,.8)
def portrait(corr=False):
 L=[];col=GREEN if corr else BLUE
 for k,fn,title in [(0,lambda x,y,c:box(x=x,y=y,c=c),'A : cube'),(1,lambda x,y,c:box(2.6,1.5,1.7,x,y,c=c),'B : pavé non cubique'),(2,prism,'C : prisme droit'),(3,pyramid,'D : pyramide')]:
  x=(k%2)*4.5;y=-(k//2)*5.3;L+=fn(x=x,y=y,c=col)+[node(x+1.4,y+3.6,title,col)]
 if corr:L.append(node(3.5,-7,r'\shortstack{Portrait 1 : C ; portrait 2 : D\\Portrait 3 : A ou B}',GREEN))
 return pic(L,.75)

def vocabulaire():
 c=GREEN;p=placed([project(q) for q in box_vertices(2,2,2)])
 L=[poly([p[i] for i in BOX_FACES[0]],c,'otGreenDark!22')]
 for k,face in enumerate(BOX_FACES[1:3]):L.append(poly([p[i] for i in face],c,c+['!12','!5'][k]))
 for a,b in sorted(BOX_EDGES):
  if (a,b) in BOX_HIDDEN:L.append(line(p[a],p[b],'otMuted','dashed'))
  else:L.append(line(p[a],p[b],c))
 L.append(rf'\draw[otOrange,line width=2.4pt] {xy(p[1])}--{xy(p[2])};')
 L.append(rf'\fill[otNavy] {xy(p[6])} circle (2.6pt);')
 L += [rf'\draw[otMuted,line width=.6pt] (-0.700000,1.000000)--(0.700000,1.000000);',node(-1.25,1.0,'face',BLUE)]
 L += [rf'\draw[otMuted,line width=.6pt] (3.450000,1.150000)--(2.080000,1.000000);',node(4.0,1.15,'arête',BLUE)]
 L += [rf'\draw[otMuted,line width=.6pt] (3.400000,3.150000)--(2.980000,2.720000);',node(4.05,3.2,'sommet',BLUE)]
 L.append(node(1.45,-.65,'Une face, une arête, un sommet',GREEN))
 return pic(L)

C={'cours':{'308':{}},'fiches':{'246':{'1':{'fichier':'307_cours_patron_cube.png','alt':'Patron de cube en croix, six carrés numérotés et paires de faces opposées'},'2':{'fichier':'307_cours_vues.png','alt':'Quatre vues d’un assemblage de cubes : face, dessus, gauche et droite'}}},'exercices':{}}
for k,(key,value,alt) in enumerate([('familles',families(True),'Sept solides nommés : cube pavé boule cylindre cône pyramide prisme droit, traits cachés en pointillés'),('inventaires',inventories(True),'Cube et pavé avec huit sommets nommés, trois arêtes cachées et inventaire six faces douze arêtes huit sommets'),('prisme_pyramide',comparison(True),'Prisme à bases triangulaires et pyramide à base carrée, cinq faces de natures différentes et inventaires'),('patron_cube',cube_net(True),'Six carrés numérotés en croix, faces opposées un trois, deux quatre, cinq six indiquées en vert'),('patron_pave',pave_net(True),'Patron d’un pavé quatre sur trois sur deux, dimensions de chaque face et trois paires opposées'),('assemblage',assembly(True),'Assemblage de cinq cubes, pile de deux devant à gauche et trois autres piles de un'),('vues',views(True,True),'Quatre vues cohérentes de l’assemblage : face dessus gauche droite, orientations avant arrière indiquées'),('vocabulaire',vocabulaire(),'Cube en perspective : une face colorée, une arête épaisse orange et un sommet marqué, avec leurs noms')],1):
 name='307_cours_'+key;FIGURES[name]=value;C['cours']['308'][str(k)]={'fichier':name+'.png','alt':alt}
for eid,key,initial,final,alt in [(4179,'familles',families(False),families(True),'Sept solides A à G à nommer puis familles identifiées'),(4182,'inventaires',inventories(False),inventories(True),'Cube et pavé en perspective avec arêtes cachées et sommets nommés, puis inventaires complets'),(4180,'comparaison',comparison(False),comparison(True),'Prisme triangulaire P et pyramide carrée Q, puis nature des faces et inventaires'),(4190,'choix_patrons',choose_nets(False),choose_nets(True),'Trois dispositions de six carrés : croix bande rectangle, puis validité du pliage'),(4183,'construire_cube',cube_net(False),cube_net(True),'Patron de cube numéroté à construire avec carrés de deux centimètres, puis faces opposées'),(4184,'patron_pave',pave_net(False),pave_net(True),'Patron de pavé et dimensions des six rectangles, puis trois paires de faces opposées'),(4198,'reparer_patron',pave_net(False,True),pave_net(True,True),'Patron incomplet avec emplacement F vide en pointillés, puis face X quatre sur trois ajoutée'),(4199,'rangement',full_block(False),views(False,True),'Rangement plein de cubes de trois sur deux sur deux, puis quatre vues orthogonales'),(4195,'portraits',portrait(False),portrait(True),'Cube pavé prisme et pyramide à comparer aux portraits, puis réponses et cas indéterminé'),(4196,'reconstruction',views(True,False),assembly(True),'Quatre vues d’un assemblage à reconstruire, puis cinq cubes dont deux empilés devant à gauche')]:
 C['exercices'][str(eid)]={}
 for j,value in enumerate([initial,final],1):
  name='307_'+key+('_enonce' if j==1 else '_corrige');FIGURES[name]=value;C['exercices'][str(eid)][str(j)]={'fichier':name+'.png','alt':alt+(' ; données seules sans réponse ajoutée' if j==1 else ' ; corrigé complété en vert')}
if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')
