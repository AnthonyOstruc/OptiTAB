from pathlib import Path
from math import sqrt
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B,mask=False):return rf'\node[text={c}{",fill=white,inner sep=1pt" if mask else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'
def marker(p,c=B):return rf'\fill[{c}] ({p[0]:.6f},{p[1]:.6f}) circle (.045);'
def line(p,q,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({p[0]:.6f},{p[1]:.6f})--({q[0]:.6f},{q[1]:.6f});'
def poly(P,c=B,fill=None):return rf'\draw[{c},line width=.85pt{",fill="+fill if fill else ""}] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in P)+'--cycle;'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def proj(p):x,y,z=p;return x+.45*y,z+.35*y
def move(p,o):return p[0]+o[0],p[1]+o[1]
def box(w,d,h,o=(0,0),c=B):
 V=[(0,0,0),(w,0,0),(w,d,0),(0,d,0),(0,0,h),(w,0,h),(w,d,h),(0,d,h)];P=[move(proj(p),o) for p in V];L=[]
 for ids in [[0,1,5,4],[1,2,6,5],[4,5,6,7]]:L.append(poly([P[i] for i in ids],c,c+'!4'))
 for a,b in [(0,3),(3,2),(3,7)]:L.append(line(P[a],P[b],c,'dashed'))
 return L
def pyramid(o=(0,0),c=B):
 P=[move(p,o) for p in [(0,0),(2.4,0),(3.2,.7),(.8,.7),(1.6,2.8)]];L=[poly([P[0],P[1],P[4]],c,c+'!4'),poly([P[1],P[2],P[4]],c,c+'!8')]
 for a,b in [(0,3),(3,2),(3,4)]:L.append(line(P[a],P[b],c,'dashed'))
 L.append(line(P[2],P[4],c));return L
def prism(o=(0,0),c=B):
 P=[move(p,o) for p in [(0,0),(2.2,0),(.6,2),(1.2,.8),(3.4,.8),(1.8,2.8)]];L=[]
 for ids in [[0,1,2],[1,4,5,2]]:L.append(poly([P[i] for i in ids],c,c+'!4'))
 for a,b in [(0,3),(3,4),(3,5)]:L.append(line(P[a],P[b],c,'dashed'))
 return L
def ellipse(x,y,rx,ry,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({x:.6f},{y:.6f}) ellipse ({rx:.6f} and {ry:.6f});'
def sphere(o=(0,0),c=B):
 x,y=o;return [rf'\draw[{c},fill={c}!4,line width=.85pt] ({x},{y}) circle (1);',ellipse(x,y,1,.25,c,'dashed'),rf'\draw[{c},line width=.85pt] ({x-1},{y}) arc[start angle=180,end angle=360,x radius=1,y radius=.25];']
def cylinder(o=(0,0),c=B):
 x,y=o;return [ellipse(x,y,1,.25,c,'dashed'),line((x-1,y),(x-1,y+2.2),c),line((x+1,y),(x+1,y+2.2),c),ellipse(x,y+2.2,1,.25,c),rf'\draw[{c},line width=.85pt] ({x-1},{y}) arc[start angle=180,end angle=360,x radius=1,y radius=.25];']
def cone(o=(0,0),c=B):
 x,y=o;return [ellipse(x,y,1,.25,c,'dashed'),line((x-1,y),(x,y+2.5),c),line((x+1,y),(x,y+2.5),c),rf'\draw[{c},line width=.85pt] ({x-1},{y}) arc[start angle=180,end angle=360,x radius=1,y radius=.25];']
def gallery_poly(corr=False):
 L=[node(1.5,9.5,'Modèle 1')]+box(2,2,2,(0,6))+[node(1.5,3.1,'Modèle 2')]+box(3,1.5,1.6)
 if corr:L += [node(1.5,5,'Cube',G),node(1.5,-1,'Pavé',G)]
 return pic(L)
def gallery_curves(corr=False):
 L=[node(0,14,'Modèle 3')]+sphere((0,12))+[node(0,9.5,'Modèle 4')]+cylinder((0,6))+[node(0,3.8,'Modèle 5')]+cone()
 if corr:L += [node(0,10.4,'Boule',G),node(0,5.1,'Cylindre',G),node(0,-1,'Cône',G)]
 return pic(L)
def gallery_families(corr=False,exercise=False):
 L=[node(1.7,10.9,'Modèle 1' if exercise else 'Modèle 6')]+pyramid((0,7))+[node(1.7,4,'Modèle 2' if exercise else 'Modèle 7')]+prism()
 if corr:
  L += [node(1.7,6,'Pyramide à base carrée',G),node(1.7,-1,'Prisme droit à bases triangulaires',G)]
  if exercise:L += [node(1.7,5.4,'5 faces ; 8 arêtes ; 5 sommets',G),node(1.7,-1.7,'5 faces ; 9 arêtes ; 6 sommets',G)]
 return pic(L)
def cube(corr=False):
 L=[node(1.5,3.9,'Arête : 3 cm')]+box(2,2,2,c=G if corr else B)
 if corr:L += [node(1.5,-1,'6 faces carrées ; 12 arêtes ; 8 sommets',G),node(1.5,-1.7,'Squelette : 36 cm',G)]
 return pic(L)
def pave(corr=False):
 if not corr:return pic([node(1.8,3,'4 cm sur 3 cm sur 2 cm')]+box(3,2.25,1.5))
 L=[]
 for w,h,y in [(4,3,8),(4,2,4),(3,2,0)]:
  L += [poly([(0,y),(.55*w,y),(.55*w,y+.55*h),(0,y+.55*h)],G,G+'!5'),node(1.1,y-.7,rf'2 rectangles : {w} cm sur {h} cm',G)]
 return pic(L)
def pyramid_parts():
 h=sqrt(25-4)*.45;L=[poly([(0,0),(1.8,0),(1.8,1.8),(0,1.8)],G,G+'!5'),poly([(3.3,0),(5.1,0),(4.2,h)],G,G+'!5'),node(.9,2.9,'1 carré',G),node(4.2,2.9,'4 triangles',G),node(.9,-.7,'Côté : 4 cm',G),node(4.2,-.7,'Côtés : 5, 5, 4 cm',G)]
 return pic(L)
def prism_parts():
 L=[poly([(0,4),(1.2,4),(0,5.6)],G,G+'!5'),node(.8,7,'2 triangles',G),node(.8,3.3,'Côtés : 3, 4, 5 cm',G)]
 for w,h,x,y in [(6,3,3.7,4),(6,4,0,0),(6,5,3.7,0)]:
  L += [poly([(x,y),(x+w*.4,y),(x+w*.4,y+h*.4),(x,y+h*.4)],G,G+'!5'),node(x+1.2,y+h*.4+.6,'1 rectangle',G),node(x+1.2,y-.7,rf'6 cm sur {h} cm',G)]
 return pic(L)
NET_A=[(0,0),(1,0),(2,0),(3,0),(1,1),(1,-1)]
NET_B=[(0,0),(1,0),(2,0),(3,0),(1,1),(2,1)]
NET_C=[(0,0),(1,0),(2,0),(1,-1),(1,-2),(1,-3)]
def net_draw(cells,o=(0,0),step=.85,c=B,labels=None,green_cells=(),nums=None):
 L=[]
 for i,(x,y) in enumerate(cells):
  xx=o[0]+x*step;yy=o[1]+y*step;col=G if (x,y) in green_cells else c
  L.append(poly([(xx,yy),(xx+step,yy),(xx+step,yy+step),(xx,yy+step)],col,col+'!4'))
  if labels:
   lab=labels[i]
   if nums and lab in nums:lab=rf'\shortstack{{{lab}\\{nums[lab]}}}'
   L.append(node(xx+step/2,yy+step/2,lab,col))
 return L
def course_net():
 cells=[(0,0),(1,0),(2,0),(3,0),(2,1),(2,-1)]
 return pic(net_draw(cells,c=G)+[node(1.7,2.7,'Un patron valable du cube'),node(1.7,-1.7,'6 carrés de côté 2 cm',G)])
def nets(corr=False):
 L=[]
 for k,cells,y in [('A',NET_A,10),('B',NET_B,5),('C',NET_C,0)]:
  L += net_draw(cells,(0,y),c=B)+[node(1.7,y+(max(v for u,v in cells)+1)*.85+.8,'Disposition '+k)]
  if corr:L.append(node(1.7,y+min(v for u,v in cells)*.85-.8,'Patron' if k!='B' else 'Pas un patron',G))
 return pic(L)
def complete(corr=False):
 cells=NET_A[:5];L=net_draw(cells,labels=list('ABCDE'))
 if corr:L += net_draw([(1,-1)],c=G,labels=['F'])
 else:L += [poly([(.85,-.85),(1.7,-.85),(1.7,0),(.85,0)],'gray',None).replace('line width=.85pt','line width=.85pt,dashed'),node(1.275,-.425,'P')]
 L += [poly([(1.7,.85),(2.55,.85),(2.55,1.7),(1.7,1.7)],'gray',None).replace('line width=.85pt','line width=.85pt,dashed'),node(2.125,1.275,'Q','gray')]
 if corr:L += [node(1.7,-1.7,'F en P, sous B ; Q ne convient pas',G)]
 return pic(L)
def opposite(corr=False):
 nums={'A':1,'B':2,'E':3}
 if corr:nums.update(C=6,D=5,F=4)
 L=net_draw(NET_A,step=1.05,labels=list('ABCDEF'),green_cells=NET_A[2:4]+NET_A[5:] if corr else (),nums=nums)
 if corr:L += [node(2.1,-1.9,'Opposées : A--C ; B--D ; E--F',G)]
 return pic(L)
COLS_EX=[[1,2,1],[2,3,0]];COLS_COURS=[[1,1],[2,1]]
def assembly(corr=False,course=False):
 H=COLS_COURS if course else COLS_EX;occ={(x,y,z) for y,row in enumerate(H) for x,h in enumerate(row) for z in range(h)};faces=[]
 for x,y,z in occ:
  specs=[((x,y-1,z),[(x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)]),((x+1,y,z),[(x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)]),((x,y,z+1),[(x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)])]
  for neighbor,P in specs:
   if neighbor not in occ:
    key=sum(.55*a-b+.35*c for a,b,c in P)/4;faces.append((key,z,P))
 L=[]
 for key,z,P in sorted(faces):L.append(poly([proj(p) for p in P],G if corr else B,(G if corr else B)+'!'+str([8,18,28][z%3])))
 L += [line((1.25,-1),(1.25,-.15),B,'->'),node(1.25,-1.5,'Devant')]
 if corr:
  L += [node(1.8,-2.25,'4 + 1 = 5 cubes' if course else 'Étages : 5 + 3 + 1 = 9 cubes',G)]
 return pic(L)
def heights():
 L=[]
 for y,row in enumerate(COLS_EX):
  for x,h in enumerate(row):L += [poly([(x,y),(x+1,y),(x+1,y+1),(x,y+1)]),node(x+.5,y+.5,str(h))]
 L += [node(1.5,2.7,'Derrière'),line((1.5,-1),(1.5,-.1),B,'->'),node(1.5,-1.5,'Devant : vue de face')]
 return pic(L)
def views():
 L=[node(1.5,6.8,'Vue de dessus',G)]
 for y,row in enumerate(COLS_EX):
  for x,h in enumerate(row):L.append(poly([(x,4+y),(x+1,4+y),(x+1,5+y),(x,5+y)],G,G+'!15' if h else 'white'))
 L += [node(1.5,3.2,'5 emplacements occupés',G),node(1.5,1.9,'Silhouette de face',G)]
 for x,h in enumerate([2,3,1]):
  for z in range(h):L.append(poly([(x,-3+z),(x+1,-3+z),(x+1,-2+z),(x,-2+z)],G,G+'!10'))
 L += [node(1.5,-3.8,'Hauteurs : 2, 3, 1',G)]
 return pic(L)
ROUTE=[(1,1),(1,4),(4,4),(4,2),(3,2)]
PROGRAM=[('A',2),('TG',0),('A',3),('TD',0),('A',2),('TD',0),('A',1)]
PROGRAM_POINTS=[(0,0),(2,0),(2,3),(4,3),(4,2)]
def grid_map(kind='town'):
 L=[]
 for x in range(7):
  L += [line((x,-.2),(x,5.2),'gray!35','line width=.3pt'),node(x,-.7,'ABCDEFG'[x])]
 for y in range(6):L += [line((-.2,y),(6.2,y),'gray!35','line width=.3pt'),node(-.7,y,str(y+1))]
 L += [line((6.9,4.1),(6.9,5.1),B,'->'),node(6.9,5.55,'N')]
 if kind=='town':
  L += [marker((1,1)),marker((3,2)),node(.8,.35,'Mairie',mask=True),node(2.8,2.55,'École',mask=True),node(2.5,4.45,'Rue des Lilas',mask=True)]
 else:
  L += [marker((4,2)),marker((4,1)),line((4.08,2.08),(4.3,2.3)),line((4.08,1.08),(4.3,1.25)),node(4.8,2.45,'Musée',mask=True),node(4.9,1.4,'Boutique',mask=True),node(.5,5.7,'Départ A1 : regard est')]
 return L
def town(corr=False):
 L=grid_map();c=G if corr else B
 for p,q in zip(ROUTE,ROUTE[1:]):L.append(line(p,q,c,'->'))
 L += [line((.45,1),(.45,1.7),B,'->')]
 if corr:L += [node(3,-1.5,'Nord 3 ; est 3 ; sud 2 ; ouest 1',G)]
 return pic(L)
def program(corr=False):
 L=grid_map('program')+[line((0,0),(.65,0),B,'->')]
 if corr:
  for p,q in zip(PROGRAM_POINTS,PROGRAM_POINTS[1:]):L.append(line(p,q,G,'->'))
  L += [line((4,2),(4,1),G,'->,dashed'),node(3,-1.5,'Programme : E3 ; puis DT, R1 : E2',G)]
 return pic(L)
def instructions():
 L=[node(2,4.1,'Le pion regarde vers le bas'),line((2,3.4),(2,2.6),B,'->'),node(2,1.9,'Quart de tour à droite'),line((2.4,1),(1.5,1),G,'->'),node(2,0,'Il regarde vers la gauche',G)]
 return pic(L)
def elements_fig():
 L=box(2.4,2.4,2.4)
 P=[proj(p) for p in [(0,0,0),(2.4,0,0),(2.4,0,2.4),(0,0,2.4)]]
 L += [poly(P,G,G+'!15'),line(proj((2.4,0,2.4)),proj((2.4,2.4,2.4)),G,'line width=2pt'),marker(proj((2.4,2.4,2.4)),G)]
 L += [node(1.2,1.2,'face',G),node(4.45,2.75,'arête',G),line((3.95,2.8),(3.0,2.85),G,'->'),node(4.45,3.6,'sommet',G),line((3.95,3.55),(3.58,3.3),G,'->'),node(1.9,-.7,'Une face, une arête, un sommet',G)]
 return pic(L)
def pieces(dims,title,res):
 L=[node(2.6,2.9,title)];x=0
 for (w,h,n) in dims:
  s=.4;L += [poly([(x,0),(x+w*s,0),(x+w*s,h*s),(x,h*s)],G,G+'!4'),node(x+w*s/2,-.45,f'{n} × {w} cm sur {h} cm',G)];x+=w*s+1.25
 L.append(node(2.6,-1.3,res,G))
 return pic(L)
def notnet():
 cells=[(0,0),(1,0),(0,1),(1,1),(2,1),(3,1)]
 return pic(net_draw(cells,c=G)+[node(1.7,2.6,'Six carrés, mais pas un patron'),node(1.7,-.7,'Bloc de 4 carrés : deux faces se superposent',G)])
def objects_fig():
 L=cylinder((0,0),G)+sphere((4,1),G)+cone((0,-4.5),G)+[node(0,-.8,'canette : cylindre',G),node(4,-.8,'ballon : boule',G),node(0,-5.3,'cornet : cône',G)]
 L += box(1.4,1.4,1.4,(3.3,-4.5),G)+[node(4.3,-5.3,'dé : cube',G)]
 return pic(L)
def skeleton():
 L=box(2.4,2.4,2.4,c=G)+[node(1.9,-.7,'12 arêtes de 5 cm',G),node(1.9,-1.4,'12 × 5 = 60 cm',G)]
 return pic(L)
def strip6():
 cells=[(i,0) for i in range(6)]
 return pic(net_draw(cells,c=G,labels=list('123456'))+[node(2.55,1.5,'Disposition D : six carrés en bande'),node(2.55,-.7,'Les faces 5 et 6 recouvrent 1 et 2 : pas un patron',G)])
def net_fd():
 cells=[(0,0),(1,0),(2,0),(3,0),(1,1),(3,-1)]
 return pic(net_draw(cells,labels=list('ABCDEF'),green_cells=[(3,-1)])+[node(1.7,2.2,'F sous D'),node(1.7,-1.6,'Encore un patron du cube',G)])
def die2():
 cells=[(0,0),(1,0),(2,0),(3,0),(1,1),(1,-1)]
 return pic(net_draw(cells,labels=list('ABCDEF'),green_cells=[(2,0)],nums={'A':'4','C':'3'})+[node(1.7,2.2,'Faces opposées : A et C'),node(1.7,-1.6,'7 − 4 = 3 points sur C',G)])
def heights2():
 L=[]
 for y,row in enumerate([[2,2],[1,1]]):
  for x,h in enumerate(row):L += [poly([(x,y),(x+1,y),(x+1,y+1),(x,y+1)],G,G+'!8'),node(x+.5,y+.5,str(h),G)]
 L += [node(1,2.6,'Derrière : 1 et 1'),node(1,-.5,'Devant : 2 et 2'),node(1,-1.3,'2 + 2 + 1 + 1 = 6 cubes',G)]
 return pic(L)
def small_route(start,pts,look,res):
 L=[]
 for x in range(7):L += [line((x,-.2),(x,5.2),'gray!35','line width=.3pt'),node(x,-.7,'ABCDEFG'[x])]
 for y in range(6):L += [line((-.2,y),(6.2,y),'gray!35','line width=.3pt'),node(-.7,y,str(y+1))]
 L += [line((6.9,4.1),(6.9,5.1),B,'->'),node(6.9,5.55,'N'),marker(start),line(start,(start[0]+look[0]*.6,start[1]+look[1]*.6),B,'->')]
 for a,b in zip([start]+pts,pts):L.append(line(a,b,G,'->'))
 L.append(node(3,-1.5,res,G))
 return pic(L)

FIGURES={'cours_polyedres':gallery_poly(True),'cours_courbes':gallery_curves(True),'cours_familles':gallery_families(True),'cours_patron':course_net(),'cours_cubes':assembly(True,True),'cours_regard':instructions(),'fiche_patron':course_net()}
for c in [False,True]:
 suf='_corrige' if c else '_enonce'
 for stem,fun in [('galerie_poly',gallery_poly),('galerie_courbes',gallery_curves),('galerie_familles',gallery_families),('cube',cube),('pave',pave),('patrons',nets),('completer',complete),('opposes',opposite),('cubes',assembly),('ville',town),('programme',program)]:FIGURES[stem+suf]=fun(c)
 FIGURES['familles'+suf]=gallery_families(c,True)
FIGURES['pyramide_pieces']=pyramid_parts();FIGURES['prisme_pieces']=prism_parts();FIGURES['plan_hauteurs']=heights();FIGURES['vues_corrige']=views()
FIGURES['329_cours_elements']=elements_fig()
FIGURES['329_cours_pieces_pave']=pieces([(5,3,2),(5,2,2),(3,2,2)],'Pièces d’un pavé de 5 cm × 3 cm × 2 cm','Six rectangles, superposables deux à deux')
FIGURES['329_cours_pas_patron']=notnet()
FIGURES['329_q4_4542']=objects_fig()
FIGURES['329_q4_4543']=skeleton()
FIGURES['329_q4_4544']=pieces([(6,2,4),(2,2,2)],'Boîte de 6 cm × 2 cm × 2 cm','4 rectangles 6 × 2 cm et 2 carrés de 2 cm')
FIGURES['329_q4_4547']=strip6()
FIGURES['329_q4_4549']=net_fd()
FIGURES['329_q4_4548']=die2()
FIGURES['329_q4_4550']=heights2()
FIGURES['329_q4_4554']=small_route((3,2),[(3,0)],(-1,0),'Regard ouest ; TG : regard sud ; A2 : D1')
FIGURES['329_q4_4555']=small_route((4,1),[(6,1),(6,2)],(0,1),'TD, A2, TG, A1 : arrivée en G3, regard nord')

if __name__=='__main__':
 C={'cours':{'330':{}},'fiches':{'268':{}},'exercices':{}}
 course=[('cours_polyedres','Cube et pavé en perspective, noms en vert ; arêtes cachées en pointillés.'),('cours_courbes','Boule, cylindre et cône, avec noms verts et contours courbes distincts.'),('cours_familles','Pyramide à base carrée et prisme droit à bases triangulaires, noms en vert.'),('cours_patron','Patron valable de six carrés de côté 2 cm, avec les deux carrés supplémentaires autour du troisième de la bande.'),('cours_cubes','Assemblage de colonnes de hauteurs 1, 1, 2 et 1, avec cinq cubes comptés en vert.'),('cours_regard','Pion regardant vers le bas, puis quart de tour à droite : regard final vers la gauche en vert.')]
 for j,(stem,alt) in enumerate(course,1):C['cours']['330'][str(j)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['268']['1']={'fichier':'fiche_patron.png','alt':course[3][1]}
 maps={4542:['galerie_poly_enonce','galerie_courbes_enonce','galerie_familles_enonce','galerie_poly_corrige','galerie_courbes_corrige','galerie_familles_corrige'],4543:['cube_enonce','cube_corrige'],4544:['pave_enonce','pave_corrige'],4545:['familles_enonce','familles_corrige','pyramide_pieces','prisme_pieces'],4547:['patrons_enonce','patrons_corrige'],4549:['completer_enonce','completer_corrige'],4548:['opposes_enonce','opposes_corrige'],4550:['cubes_enonce','plan_hauteurs','cubes_corrige','vues_corrige'],4554:['ville_enonce','ville_corrige'],4555:['programme_enonce','programme_corrige']}
 alts={'galerie_poly_enonce':'Modèles 1 et 2, cube et pavé à nommer, sans réponse écrite.','galerie_courbes_enonce':'Modèles 3, 4 et 5, boule, cylindre et cône à nommer, sans réponse écrite.','galerie_familles_enonce':'Modèles 6 et 7, pyramide et prisme droit à nommer, sans réponse écrite.','galerie_poly_corrige':'Noms cube et pavé complétés en vert sous les modèles 1 et 2.','galerie_courbes_corrige':'Noms boule, cylindre et cône complétés en vert sous les modèles 3 à 5.','galerie_familles_corrige':'Noms pyramide à base carrée et prisme droit à bases triangulaires complétés en vert.','cube_enonce':'Cube d’arête 3 cm en perspective, arêtes cachées pointillées ; nombres d’éléments à trouver.','cube_corrige':'Cube en vert ; six faces carrées, douze arêtes, huit sommets ; squelette de 36 cm.','pave_enonce':'Pavé de dimensions 4 cm, 3 cm et 2 cm, sans inventaire des faces à découper.','pave_corrige':'Trois types de rectangles verts à préparer chacun en deux exemplaires : 4 sur 3 cm, 4 sur 2 cm, 3 sur 2 cm.','familles_enonce':'Pyramide à base carrée et prisme droit à bases triangulaires, sans nombres de faces, arêtes ou sommets.','familles_corrige':'Descriptions vertes : pyramide cinq faces, huit arêtes, cinq sommets ; prisme cinq faces, neuf arêtes, six sommets.','pyramide_pieces':'Pièces vertes pour fabriquer la pyramide : un carré de côté 4 cm et quatre triangles de côtés 5, 5 et 4 cm.','prisme_pieces':'Pièces vertes du prisme : deux triangles de côtés 3, 4, 5 cm et rectangles de 6 sur 3, 6 sur 4 et 6 sur 5 cm.','patrons_enonce':'Trois dispositions A, B et C de six carrés identiques, sans résultat de validité.','patrons_corrige':'Résultats verts : A et C sont des patrons de cube ; B ne convient pas.','completer_enonce':'Cinq carrés A à E et deux places candidates P sous B, Q au-dessus de C, sans face ajoutée.','completer_corrige':'Sixième face F ajoutée en vert sous B en P ; Q reste une proposition rejetée.','opposes_enonce':'Patron A-B-C-D en bande, E au-dessus de B et F au-dessous ; A porte 1, B 2 et E 3.','opposes_corrige':'Compléments verts C 6, D 5 et F 4 ; paires opposées A-C, B-D et E-F.','cubes_enonce':'Perspective de l’assemblage cohérente avec les colonnes de devant 1, 2, 1 et de derrière 2, 3, 0 ; aucun total indiqué.','plan_hauteurs':'Plan spatial des colonnes : devant 1, 2, 1 ; derrière 2, 3, 0 ; flèche du regard de face.','cubes_corrige':'Assemblage vert avec comptage par étages : cinq cubes, puis trois, puis un, total neuf.','vues_corrige':'Vues complétées en vert : cinq emplacements occupés de dessus et silhouette de face de hauteurs 2, 3, 1.','ville_enonce':'Plan avec nord, adresses et trajet bleu donné de mairie B2 à école D3, orientation initiale nord.','ville_corrige':'Trajet vert B2-B5-E5-E3-D3 et directions nord 3, est 3, sud 2, ouest 1.','programme_enonce':'Quadrillage A à G, lignes 1 à 6, musée E3 et boutique E2, départ A1 vers l’est, sans trajet réponse.','programme_corrige':'Trajet vert A1-C1-C4-E4-E3, puis prolongement vert pointillé E2 après demi-tour et recul.'}
 for oid,stems in maps.items():C['exercices'][str(oid)]={str(j):{'fichier':stem+'.png','alt':alts[stem]} for j,stem in enumerate(stems,1)}
 for k,(n,a) in {'7':('329_cours_elements','Cube en perspective : une face verte, une arête épaisse et un sommet marqués'),'8':('329_cours_pieces_pave','Six rectangles pour un pavé de cinq, trois et deux centimètres : trois paires de faces superposables'),'9':('329_cours_pas_patron','Six carrés avec un bloc de quatre : pas un patron du cube')}.items():C['cours']['330'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4542:'Canette cylindre, ballon boule, cornet cône et dé cube, nommés en vert',4543:'Cube vert : douze arêtes de cinq centimètres, squelette de soixante centimètres',4544:'Pièces d’une boîte de six sur deux sur deux centimètres : quatre rectangles et deux carrés',4547:'Six carrés en bande numérotés : les faces cinq et six recouvrent un et deux, pas un patron',4549:'Patron en bande A B C D avec E au-dessus de B et F vert sous D : patron valable',4548:'Patron de dé : A porte quatre points, la face opposée C en porte trois',4550:'Plan de hauteurs : deux et deux devant, un et un derrière, six cubes',4554:'Quadrillage : départ D3 regard ouest, quart de tour à gauche puis deux cases vers le sud jusqu’en D1',4555:'Quadrillage : départ E2 regard nord, trajet vert vers G2 puis G3'}.items():C['exercices'][str(k)]['%d'%(len(C['exercices'][str(k)])+1)]={'fichier':f'329_q4_{k}.png','alt':a}
 C['fiches']['267' if False else list(C['fiches'])[0]]['2']={'fichier':'329_cours_pas_patron.png','alt':'Six carrés avec un bloc de quatre : pas un patron du cube'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
