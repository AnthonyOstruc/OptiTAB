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
 return [rf'\draw[{c},fill={c}!6,line width=1pt] ({x+1.3},{y+1.3}) circle (1.15);',rf'\draw[otMuted,dashed] ({x+2.45},{y+1.3}) arc[start angle=0,end angle=180,x radius=1.15,y radius=.3];',rf'\draw[{c},line width=.8pt] ({x+.15},{y+1.3}) arc[start angle=180,end angle=360,x radius=1.15,y radius=.3];']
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

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def q4_4179():
    L = box(1.6, 1.6, 1.6, 0, .3, c=GREEN) + cylinder(3.3, 0, GREEN) + cone(6.6, 0, GREEN) + prism(10.0, .2, GREEN)
    for x, t in [(1.2, r'\shortstack{cube\\un dé}'), (4.6, r'\shortstack{cylindre\\une boîte}'), (7.9, r'\shortstack{cône\\un cornet}'), (11.4, r'\shortstack{prisme\\une tente}')]:
        L.append(node(x, -1.0, t, GREEN))
    return pic(L, .6)


def q4_4182():
    p = [project(q) for q in box_vertices(2, 2, 2)]
    L = box(2, 2, 2, c=GREEN)
    for a, b in sorted(BOX_EDGES):
        L.append(line(p[a], p[b], GREEN, 'line width=1.8pt' + (',dashed' if (a, b) in BOX_HIDDEN else '')))
    L.append(node(1.45, -.6, r'$12$ arêtes de $3$ cm : $12\times3=36$ cm', GREEN))
    return pic(L)


def q4_4180():
    V = [(0, 0, 0), (2.4, 0, 0), (1.0, 1.8, 0), (1.1, .5, 2.3)]
    E = {(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)}
    Hd = {(0, 2), (1, 2)}
    L = polyhedron(V, [], E, Hd, 0, 0, GREEN)
    L.append(node(1.5, -.6, r'pyramide à base triangulaire', GREEN))
    L.append(node(1.5, -1.15, r'$4$ faces, $6$ arêtes, $4$ sommets', GREEN))
    return pic(L)


def q4_4190():
    u = .7
    cells = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
    L = [rect(a * u, b * u, u, u, GREEN, GREEN + '!12') for a, b in cells]
    L.append(rect(2 * u, 2 * u, u, u, OR, 'otOrange!20', 'dashed'))
    L.append(r'\node[anchor=west,text=otOrange!85!black] at (2.25,1.75) {7e carré : sur une face déjà fermée};')
    L.append(node(1.4, -.5, 'un cube a exactement $6$ faces', GREEN))
    return pic(L)


def q4_4183():
    u = .8
    cells = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
    L = []
    for a, b in cells:
        L.append(rect(a * u, b * u, u, u, GREEN, GREEN + '!12'))
        L.append(line((a * u + u / 2, b * u), (a * u + u / 2, b * u + u), 'otMuted', 'line width=.4pt'))
        L.append(line((a * u, b * u + u / 2), (a * u + u, b * u + u / 2), 'otMuted', 'line width=.4pt'))
    L.append(node(1.6, -.5, r'$4$ carreaux par carré : $6\times4=24$ cm$^2$', GREEN))
    return pic(L)


def q4_4184():
    s = .42
    L = []
    x = 0
    for n, w in [('A', 4), ('B', 3), ('C', 4), ('D', 3)]:
        L.append(rect(x * s, 0, w * s, 2 * s, GREEN, GREEN + '!8'))
        L.append(node((x + w / 2) * s, s, n, GREEN))
        L.append(node((x + w / 2) * s, -.3, f'${w}$', GREEN))
        x += w
    L.append(rf'\draw[{GREEN},line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] (0,-.55)--({14 * s:.2f},-.55);')
    L.append(node(7 * s, -1.05, r'bande : $4+3+4+3=14$ cm', GREEN))
    L.append(rect(15.5 * s, 0, 4 * s, 3 * s, BLUE, BLUE + '!6'))
    L.append(node(17.5 * s, 1.5 * s, 'E', BLUE))
    L.append(node(17.5 * s, -.45, r'tour de E : $14$ cm', BLUE))
    return pic(L)


def q4_4198():
    s = .7
    L = [rect(0, 0, 4 * s, 3 * s, 'otMuted', 'white', 'dashed')]
    L.append(rect(0, 0, 4 * s, 2 * s, GREEN, GREEN + '!12'))
    L.append(rect(0, 2 * s, 4 * s, 1 * s, OR, 'otOrange!20'))
    L += [r'\node[anchor=west,text=otGreenDark] at (3.0,0.7) {Z : $4$ cm sur $2$ cm};', r'\node[anchor=west,text=otOrange!85!black] at (3.0,1.75) {reste : $4$ cm sur $1$ cm};']
    L += [node(2 * s, -.35, r'ouverture : $4$ cm sur $3$ cm', 'otMuted')]
    return pic(L)


def q4_4199():
    L = box(3, 2, 1, c=GREEN, hidden=False)
    for x in [1, 2]:
        L += [line(project((x, 0, 0)), project((x, 0, 1)), GREEN), line(project((x, 0, 1)), project((x, 2, 1)), GREEN)]
    L += [line(project((0, 1, 1)), project((3, 1, 1)), GREEN), line(project((3, 1, 0)), project((3, 1, 1)), GREEN)]
    L.append(node(1.9, -.6, r'un étage : $12-6=6$ cubes', GREEN))
    L.append(node(1.9, -1.15, 'la vue de dessus ne change pas', GREEN))
    return pic(L)


def q4_4195():
    L = box(2, 2, 2, c=GREEN)
    L.append(node(1.45, -.6, '« J’ai six faces, toutes des carrés de même taille. »', GREEN))
    return pic(L)


def q4_4196():
    vox = {(x, y, z) for (x, y), h in {(0, 0): 2, (1, 0): 1, (0, 1): 1, (1, 1): 2}.items() for z in range(h)}
    L = []
    for x, y, z in sorted(vox, key=lambda p: (-p[1], p[0], p[2])):
        faces = []
        nouveau = (x, y, z) == (1, 1, 1)
        col = OR if nouveau else GREEN
        if (x, y - 1, z) not in vox:
            faces.append(([(x, y, z), (x + 1, y, z), (x + 1, y, z + 1), (x, y, z + 1)], '!8'))
        if (x + 1, y, z) not in vox:
            faces.append(([(x + 1, y, z), (x + 1, y + 1, z), (x + 1, y + 1, z + 1), (x + 1, y, z + 1)], '!18'))
        if (x, y, z + 1) not in vox:
            faces.append(([(x, y, z + 1), (x + 1, y, z + 1), (x + 1, y + 1, z + 1), (x, y + 1, z + 1)], '!4'))
        for face, fill in faces:
            L.append(poly([project(p) for p in face], col, ('otOrange' if nouveau else col) + fill))
    L += [line((.8, -.6), (.8, -.1), GREEN, '->'), node(.8, -1, 'Avant', GREEN)]
    L.append(node(2.0, 3.3, r'cube ajouté (orange) : derrière à droite', OR))
    L.append(node(2.0, -1.65, r'$5+1=6$ cubes ; la vue de dessus ne change pas', GREEN))
    return pic(L)


for _k in ('4179', '4182', '4180', '4190', '4183', '4184', '4198', '4199', '4195', '4196'):
    FIGURES['307_q4_' + _k] = globals()['q4_' + _k]()


C={'cours':{'308':{}},'fiches':{'246':{'1':{'fichier':'307_cours_patron_cube.png','alt':'Patron de cube en croix, six carrés numérotés et paires de faces opposées'},'2':{'fichier':'307_cours_vues.png','alt':'Quatre vues d’un assemblage de cubes : face, dessus, gauche et droite'}}},'exercices':{}}
for k,(key,value,alt) in enumerate([('familles',families(True),'Sept solides nommés : cube pavé boule cylindre cône pyramide prisme droit, traits cachés en pointillés'),('inventaires',inventories(True),'Cube et pavé avec huit sommets nommés, trois arêtes cachées et inventaire six faces douze arêtes huit sommets'),('prisme_pyramide',comparison(True),'Prisme à bases triangulaires et pyramide à base carrée, cinq faces de natures différentes et inventaires'),('patron_cube',cube_net(True),'Six carrés numérotés en croix, faces opposées un trois, deux quatre, cinq six indiquées en vert'),('patron_pave',pave_net(True),'Patron d’un pavé quatre sur trois sur deux, dimensions de chaque face et trois paires opposées'),('assemblage',assembly(True),'Assemblage de cinq cubes, pile de deux devant à gauche et trois autres piles de un'),('vues',views(True,True),'Quatre vues cohérentes de l’assemblage : face dessus gauche droite, orientations avant arrière indiquées'),('vocabulaire',vocabulaire(),'Cube en perspective : une face colorée, une arête épaisse orange et un sommet marqué, avec leurs noms')],1):
 name='307_cours_'+key;FIGURES[name]=value;C['cours']['308'][str(k)]={'fichier':name+'.png','alt':alt}
for eid,key,initial,final,alt in [(4179,'familles',families(False),families(True),'Sept solides A à G à nommer puis familles identifiées'),(4182,'inventaires',inventories(False),inventories(True),'Cube et pavé en perspective avec arêtes cachées et sommets nommés, puis inventaires complets'),(4180,'comparaison',comparison(False),comparison(True),'Prisme triangulaire P et pyramide carrée Q, puis nature des faces et inventaires'),(4190,'choix_patrons',choose_nets(False),choose_nets(True),'Trois dispositions de six carrés : croix bande rectangle, puis validité du pliage'),(4183,'construire_cube',cube_net(False),cube_net(True),'Patron de cube numéroté à construire avec carrés de deux centimètres, puis faces opposées'),(4184,'patron_pave',pave_net(False),pave_net(True),'Patron de pavé et dimensions des six rectangles, puis trois paires de faces opposées'),(4198,'reparer_patron',pave_net(False,True),pave_net(True,True),'Patron incomplet avec emplacement F vide en pointillés, puis face X quatre sur trois ajoutée'),(4199,'rangement',full_block(False),views(False,True),'Rangement plein de cubes de trois sur deux sur deux, puis quatre vues orthogonales'),(4195,'portraits',portrait(False),portrait(True),'Cube pavé prisme et pyramide à comparer aux portraits, puis réponses et cas indéterminé'),(4196,'reconstruction',views(True,False),assembly(True),'Quatre vues d’un assemblage à reconstruire, puis cinq cubes dont deux empilés devant à gauche')]:
 C['exercices'][str(eid)]={}
 for j,value in enumerate([initial,final],1):
  name='307_'+key+('_enonce' if j==1 else '_corrige');FIGURES[name]=value;C['exercices'][str(eid)][str(j)]={'fichier':name+'.png','alt':alt+(' ; données seules sans réponse ajoutée' if j==1 else ' ; corrigé complété en vert')}
for eid, alt in {4179: 'Un dé, une boîte de conserve, un cornet et une tente : cube, cylindre, cône et prisme',
                 4182: 'Cube aux douze arêtes surlignées : 12 fois 3 cm, 36 cm',
                 4180: 'Pyramide à base triangulaire : 4 faces, 6 arêtes, 4 sommets',
                 4190: 'Patron en croix de six carrés et un septième carré qui se superposerait',
                 4183: 'Patron de cube : chaque carré de 2 cm contient 4 carreaux, 24 cm² en tout',
                 4184: 'Bande des faces A, B, C, D : 4 + 3 + 4 + 3 = 14 cm, le tour de la face E',
                 4198: 'Ouverture de 4 cm sur 3 cm : Z couvre 4 sur 2, une bande de 4 sur 1 reste ouverte',
                 4199: 'Un seul étage de 3 sur 2 : 6 cubes',
                 4195: 'Cube : six faces carrées de même taille',
                 4196: 'Assemblage de six cubes : le cube ajouté derrière à droite en orange'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '307_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
