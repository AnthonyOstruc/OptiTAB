from pathlib import Path
from math import hypot,sqrt,sin,cos,radians
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(p,q,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({p[0]:.6f},{p[1]:.6f})--({q[0]:.6f},{q[1]:.6f});'
def dot(p,name,c=B,dx=.2,dy=.3):return [rf'\fill[{c}] ({p[0]:.6f},{p[1]:.6f}) circle (.035);',node(p[0]+dx,p[1]+dy,name,c)]
def poly(P,c=B):return rf'\draw[{c},line width=.85pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in P)+'--cycle;'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def add(p,q):return p[0]+q[0],p[1]+q[1]
def mul(p,s):return p[0]*s,p[1]*s
def unit(p):return mul(p,1/hypot(*p))
def right(p,v,w,c=B):
 v=mul(unit(v),.2);w=mul(unit(w),.2);return [line(add(p,v),add(add(p,v),w),c),line(add(add(p,v),w),add(p,w),c)]
def hatch(p,q,n=1,c=B,t=.5):
 v=(q[0]-p[0],q[1]-p[1]);u=unit(v);w=(-u[1],u[0]);L=[]
 for j in range(n):
  a=add(add(p,mul(v,t)),mul(u,(j-(n-1)/2)*.085));L.append(line(add(a,mul(w,-.11)),add(a,mul(w,.11)),c))
 return L
def arc(p,r,a,b,c=G):return rf'\draw[{c},dashed,line width=.75pt] ({p[0]+r*cos(radians(a)):.6f},{p[1]+r*sin(radians(a)):.6f}) arc[start angle={a},end angle={b},radius={r:.6f}];'
def angle(p,v,w,r=.3,c=G,double=False):
 from math import atan2,degrees
 a=degrees(atan2(v[1],v[0]));b=degrees(atan2(w[1],w[0]));delta=(b-a)%360
 if delta>180:a,b=b,a
 while b<a:b+=360
 L=[arc(p,r,a,b,c).replace('dashed,','')]
 if double:L.append(arc(p,r+.07,a,b,c).replace('dashed,',''))
 return L
def vocab():
 P=[(0,0),(4,0),(3.4,2),(0.6,2.8)];L=[node(2,3.6,'Un polygone à quatre côtés'),poly(P),line(P[0],P[2],G,'dashed'),line(P[1],P[3],G,'dashed')]
 for p,n,dx,dy in [(P[0],'A',-.2,-.3),(P[1],'B',.2,-.3),(P[2],'C',.2,.3),(P[3],'D',-.2,.3)]:L+=dot(p,n,dx=dx,dy=dy)
 L += [node(2,-1,'Côtés : sur le contour'),node(2,-1.65,'Diagonales : [AC] et [BD]',G)]
 return pic(L)
def triangles(corr=False,course=False):
 L=[]
 for j,y in enumerate([8,4,0],1):
  P=[(0,y),(3,y),(0,y+2)] if j==1 else [(0,y),(3,y),(1.5,y+(2 if j==2 else 1.5*sqrt(3)))];L += [node(4,y+1,'Triangle '+str(j)),poly(P)]
  if j==1:L+=right(P[0],(1,0),(0,1))
  else:
   L+=hatch(P[0],P[2])+hatch(P[1],P[2])
   if j==3:L+=hatch(P[0],P[1])
   if corr:
    for k in ([0,1] if j==2 else [0,1,2]):
     p=P[k];v=(P[(k+1)%3][0]-p[0],P[(k+1)%3][1]-p[1]);w=(P[(k-1)%3][0]-p[0],P[(k-1)%3][1]-p[1]);L+=angle(p,v,w)
  if corr:L.append(node(1.5,y-.65,['Rectangle','Isocèle : angles à la base égaux','Équilatéral : trois angles égaux'][j-1],G))
 return pic(L)
def quads(corr=False):
 L=[]
 for j,y in enumerate([10,5,0],1):
  if j==1:P=[(0,y),(3.6,y),(3.6,y+1.8),(0,y+1.8)]
  elif j==2:P=[(0,y),(2.4,y),(3.84,y+1.92),(1.44,y+1.92)]
  else:P=[(1.5,y),(3,y+1.5),(1.5,y+3),(0,y+1.5)]
  L += [node(5,y+1.2,'Figure '+str(j)),poly(P)]
  if j in [1,3]:
   for i,p in enumerate(P):L+=right(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]))
  for i in range(4):L+=hatch(P[i],P[(i+1)%4],1 if j!=1 or i%2==0 else 2)
  if j==1:
   for p,n,dx,dy in [(P[0],'A',-.25,-.25),(P[1],'B',.25,-.25),(P[2],'C',.25,.25),(P[3],'D',-.25,.25)]:L+=dot(p,n,dx=dx,dy=dy)
  if corr:L.append(node(2.5,y-.7,['Rectangle non carré','Losange non carré','Carré'][j-1],G))
 return pic(L)
def isosceles(corr=False):
 N=(-2.1,0);P=(2.1,0);M=(0,2.8);L=[node(0,4,'MN = MP = 5 cm ; NP = 6 cm')]
 L += [poly([N,P,M])]
 for p,n,dx,dy in [(N,'N',-.25,-.2),(P,'P',.25,-.2),(M,'M',0,.55)]:L+=dot(p,n,dx=dx,dy=dy)
 if corr:L += [arc(N,3.5,40,65),arc(P,3.5,115,140)]+hatch(N,M,c=G)+hatch(P,M,c=G)+angle(N,(1,0),(3,4))+angle(P,(-1,0),(-3,4))+[node(0,-1,'Deux côtés et deux angles à la base égaux',G)]
 return pic(L)
def equilateral(corr=False,course=False):
 s=3 if course else 5;w=3.5;h=w*sqrt(3)/2;A=(w/2,h);Bpt=(0,0);C=(w,0);L=[node(w/2,h+1.2 if corr else 1,'Côté demandé : '+str(s)+' cm'),line(Bpt,C)]+dot(Bpt,'B',dx=-.2,dy=-.3)+dot(C,'C',dx=.2,dy=-.3)
 if corr:
  L += [arc(Bpt,w,45,75),arc(C,w,105,135),line(Bpt,A,G),line(C,A,G)]+dot(A,'A',G,dx=0,dy=.4)
  for p,q in [(A,Bpt),(Bpt,C),(C,A)]:L+=hatch(p,q,c=G)
  L.append(node(w/2,-1,'Trois côtés de '+str(s)+' cm',G))
 return pic(L)
def righttri(corr=False):
 R=(0,0);S=(4,0);T=(0,3);L=[node(2,4,'RS = 8 cm ; RT = 6 cm'),poly([R,S,T])]
 for p,n,dx,dy in [(R,'R',-.25,-.2),(S,'S',.25,-.2),(T,'T',-.25,.2)]:L+=dot(p,n,dx=dx,dy=dy)
 L+=right(R,(1,0),(0,1),G if corr else B)
 if corr:L += [node(2,-1,'Lecture sur papier : ST environ 10 cm',G)]
 return pic(L)
def rectangle(corr=False):
 P=[(0,0),(4.2,0),(4.2,1.8),(0,1.8)];L=[node(2.1,3.1,'AB = 7 cm ; BC = 3 cm'),poly(P)]
 for p,n,dx,dy in [(P[0],'A',-.25,-.3),(P[1],'B',.25,-.3),(P[2],'C',.25,.3),(P[3],'D',-.25,.3)]:L+=dot(p,n,dx=dx,dy=dy)
 if corr:
  L += [line(P[0],P[2],G,'dashed'),line(P[1],P[3],G,'dashed')]
  for i,p in enumerate(P):L+=right(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),G)+hatch(p,P[(i+1)%4],1+i%2,G,t=.25)
  L += [node(2.1,-1,'Diagonales : [AC] et [BD]',G),node(2.1,-1.7,'Contour : 20 cm',G)]
 return pic(L)
def square(corr=False,course=False):
 a=radians(0 if course else 18);u=(cos(a),sin(a));v=(-sin(a),cos(a));w=3.6;K=(0,0);Lp=mul(u,w);M=add(Lp,mul(v,w));N=mul(v,w);P=[K,Lp,M,N];O=mul(Lp,.5)
 L=[node(1.6,5.8 if corr else 2.1,'Côté du carré : '+('8' if course else '6')+' cm'),line(K,Lp)]
 if corr:
  L += [poly(P,G),rf'\draw[{G},line width=.85pt] ({O[0]:.6f},{O[1]:.6f}) circle ({w/2});']
  for i,p in enumerate(P):L+=right(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),G)+hatch(p,P[(i+1)%4],1,G,t=.25)
  L+=dot(O,'O',G,dx=.05,dy=-.38)+[node(1.6,-2.5,'O milieu de [KL] ; rayon '+('4' if course else '3')+' cm',G)]
 for p,n,dx,dy in [(K,'K',-.28,-.2),(Lp,'L',.3,-.15)]+([(M,'M',.25,.25),(N,'N',-.25,.25)] if corr else []):L+=dot(p,n,dx=dx,dy=dy)
 return pic(L)
def rhombus(corr=False):
 A=(0,0);Bp=(3,0);D=(1.8,2.4);C=(4.8,2.4);L=[node(2.4,4,'AB = AD = 5 cm ; angle A non droit'),line(A,Bp),line(A,D)]
 if corr:
  L += [line(Bp,C,G),line(D,C,G),arc(Bp,3,38,68),arc(D,3,-12,12)]
  P=[A,Bp,C,D]
  for i in range(4):L+=hatch(P[i],P[(i+1)%4],c=G)
  for i in [0,2]:
   p=P[i];L+=angle(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),c=G)
  for i in [1,3]:
   p=P[i];L+=angle(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),c=G,double=True)
  L += [node(2.4,-1.1,'Quatre côtés de 5 cm ; angles opposés égaux',G)]
 for p,n,dx,dy in [(A,'A',-.25,-.3),(Bp,'B',.25,-.3),(D,'D',-.25,.3)]+([(C,'C',.2,.3)] if corr else []):L+=dot(p,n,dx=dx,dy=dy)
 return pic(L)
def grids(corr=False,course=False):
 L=[]
 for top in [True,False]:
  y=5.2 if top else 0;step=.65;L.append(node(1.65,y+3.1,'Modèle 1 : quadrillage' if top else 'Modèle 2 : papier pointé'))
  if top:
   L += [rf'\draw[gray!40,step={step}] (-.65,{y-.65}) grid (3.9,{y+2.6});']
  else:
   for i in range(-1,7):
    for j in range(-1,5):L.append(rf'\fill[gray!55] ({i*step:.6f},{y+j*step:.6f}) circle (.022);')
  P=[(0,y),(5*step,y),(5*step,y+3*step),(0,y+3*step)] if top else [(0,y),(4*step,y),(0,y+3*step)]
  L += [poly(P)]
  if top:L.append(line(P[0],P[2]))
  for j,p in enumerate(P):L+=dot(p,('ABCD' if top else 'EFG')[j],dx=-.25 if j in [0,3] or not top and j==2 else .25,dy=-.26 if j<2 else .26)
  if corr:
   if top:
    for i,p in enumerate(P):L+=right(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),G)
   else:L+=right(P[0],(1,0),(0,1),G)
   L.append(node(1.65,y-1.3,'5 intervalles sur 3' if top else '4 intervalles et 3 ; angle droit en E',G))
 return pic(L)
def house(corr=False):
 A=(0,0);Bp=(2.8,0);C=(2.8,-2.8);D=(0,-2.8);E=(1.4,1.4*sqrt(3));P=[A,Bp,C,D];L=[node(1.4,4 if corr else 1,'Carré de côté 4 cm'),poly(P)]
 if corr:
  L += [arc(A,2.8,45,75),arc(Bp,2.8,105,135),line(A,E,G),line(E,Bp,G)]
  for p,q in [(A,Bp),(Bp,C),(C,D),(D,A),(A,E),(E,Bp)]:L+=hatch(p,q,c=G,t=.35)
  for i,p in enumerate(P):L+=right(p,(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1]),(P[(i-1)%4][0]-p[0],P[(i-1)%4][1]-p[1]),G)
  L += dot(E,'E',G,dx=0,dy=.4)+[node(1.4,-4,'Cinq côtés extérieurs de 4 cm : 20 cm',G)]
 for p,n,dx,dy in [(A,'A',-.25,.2),(Bp,'B',.25,.2),(C,'C',.25,-.2),(D,'D',-.25,-.2)]:L+=dot(p,n,dx=dx,dy=dy)
 return pic(L)
def polygons_fig():
 L=[node(3.4,2.3,'Polygones ou non ?'),poly([(0,0),(1.4,0),(.7,1.2)]),node(.7,-.45,'3 côtés'),poly([(2.0,0),(3.3,0),(3.5,1.1),(2.1,1.2)]),node(2.75,-.45,'4 côtés')]
 import math
 pts=[(5.0+.7*math.cos(math.radians(90+72*k)),.55+.7*math.sin(math.radians(90+72*k))) for k in range(5)]
 L += [poly(pts),node(5.0,-.45,'5 côtés'),rf'\draw[{B},line width=.85pt] (7.0,.55) circle (.65);',node(7.0,-.45,'contour courbe')]
 L += [node(5.0,-1.1,'Polygone',G),node(1.7,-1.1,'Polygones',G),node(7.0,-1.1,'Pas un polygone',G)]
 return pic(L)
def tri_fig(P,names,codes_eq,right_at,title,res,arcs=False,s=1):
 L=[node((P[0][0]+P[1][0])/2,max(y for x,y in P)+.9,title),poly(P,G)]
 offs=[(-.3,-.25),(.3,-.25),(0,.32)]
 for pp,nm,(dx,dy) in zip(P,names,offs):L+=dot(pp,nm,G,dx=dx,dy=dy)
 for a,b,n in codes_eq:L+=hatch(P[a],P[b],n,G)
 if right_at is not None:
  i=right_at;o=[j for j in range(3) if j!=i];L+=right(P[i],(P[o[0]][0]-P[i][0],P[o[0]][1]-P[i][1]),(P[o[1]][0]-P[i][0],P[o[1]][1]-P[i][1]),G)
 L.append(node((P[0][0]+P[1][0])/2,-1.0,res,G))
 return pic(L)
def quad_fig(P,names,codes,rights,title,res,diag=False):
 L=[node(sum(x for x,y in P)/4,max(y for x,y in P)+.9,title),poly(P,G)]
 offs=[(-.3,-.25),(.3,-.25),(.3,.25),(-.3,.25)]
 for pp,nm,(dx,dy) in zip(P,names,offs):L+=dot(pp,nm,G,dx=dx,dy=dy)
 for a,b,n in codes:L+=hatch(P[a],P[b],n,G)
 for i in rights:
  a=P[(i+1)%4];b=P[(i-1)%4];L+=right(P[i],(a[0]-P[i][0],a[1]-P[i][1]),(b[0]-P[i][0],b[1]-P[i][1]),G)
 if diag:L += [line(P[0],P[2],G,'dashed'),line(P[1],P[3],G,'dashed')]
 L.append(node(sum(x for x,y in P)/4,min(y for x,y in P)-.9,res,G))
 return pic(L)
def build_rect():
 s=.5;w,h=8*s,2*s;L=[node(w/2,h+1.6,'Construire un rectangle de 8 cm sur 2 cm'),line((0,0),(w,0)),line((0,-.3),(0,h+.6),G,'dashed'),line((w,-.3),(w,h+.6),G,'dashed'),line((0,h),(w,h),G)]
 L += dot((0,0),'A',dx=-.25,dy=-.25)+dot((w,0),'B',dx=.25,dy=-.25)+dot((w,h),'C',G,dx=.3,dy=.15)+dot((0,h),'D',G,dx=-.3,dy=.15)
 L += right((0,0),(1,0),(0,1),G)+right((w,0),(-1,0),(0,1),G)+[node(w/2,-.5,'8 cm'),node(-.55,h/2,'2 cm',G)]
 L += [node(w/2,-1.2,'1. [AB]  2. perpendiculaires en A et B  3. D et C à 2 cm',G)]
 return pic(L)
def two_circles():
 s=.4;K=(0,0);Lp=(6*s,0);L=[node(1.2,2.9,'Deux cercles à ne pas confondre'),line(K,Lp),rf'\draw[{G},line width=.85pt] ({3*s:.6f},0) circle ({3*s:.6f});',rf'\draw[{B},dashed,line width=.85pt] (0,0) circle ({6*s:.6f});']
 L += dot(K,'K',dx=-.25,dy=-.25)+dot(Lp,'L',dx=.25,dy=-.25)+dot((3*s,0),'O',G,dx=0,dy=.3)
 L += [node(1.2,-2.9,'Diamètre [KL] : centre O, rayon 3 cm',G),node(1.2,-3.55,'Centre K passant par L : rayon 6 cm')]
 return pic(L)
def grid_square():
 s=.5;n=4;L=[node(n*s/2,n*s+.9,'Carré de 4 intervalles sur 4')]
 for j in range(-1,n+2):L += [line((j*s,-.5*s),(j*s,(n+.5)*s),'black!20'),line((-.5*s,j*s),((n+.5)*s,j*s),'black!20')]
 P=[(0,0),(n*s,0),(n*s,n*s),(0,n*s)];L += [poly(P,G),line(P[0],P[2],G)]
 L += right(P[0],(1,0),(0,1),G)+right(P[1],(-1,0),(0,1),G)+right(P[2],(-1,0),(0,-1),G)+right(P[3],(1,0),(0,-1),G)
 L += [node(n*s/2,-.9,'4 intervalles par côté',G),node(n*s/2,-1.55,'La diagonale est plus longue qu’un côté',G)]
 return pic(L)
def house2():
 s=.45;w,h=6*s,4*s;A=(0,h);Bp=(w,h);E=(w/2,h+w*0.866);L=[node(w/2,E[1]+.8,'Rectangle 6 cm × 4 cm et triangle équilatéral'),poly([(0,0),(w,0),(w,h),(0,h)],G),line(A,E,G),line(Bp,E,G)]
 L += dot(A,'A',dx=-.3,dy=0)+dot(Bp,'B',dx=.3,dy=0)+dot(E,'E',G,dx=0,dy=.3)+dot((w,0),'C',dx=.3,dy=-.2)+dot((0,0),'D',dx=-.3,dy=-.2)
 L += hatch(A,E,1,G)+hatch(Bp,E,1,G)+hatch((0,h),(w,h),1,G)
 L += [node(w/2,-.9,'Contour A-E-B-C-D-A',G),node(w/2,-1.55,'6 + 6 + 4 + 6 + 4 = 26 cm',G)]
 return pic(L)

FIGURES={'cours_vocabulaire':vocab(),'cours_triangles':triangles(True,True),'cours_equilateral':equilateral(True,True),'cours_quadrilateres':quads(True),'cours_supports':grids(True,True),'cours_carre_cercle':square(True,True),'fiche_quadrilateres':quads(True)}
FIGURES['327_cours_polygones']=polygons_fig()
FIGURES['327_cours_rect_isocele']=tri_fig([(0,0),(2.4,0),(0,2.4)],['R','S','T'],[(0,1,1),(0,2,1)],0,'Rectangle et isocèle en R','Un angle droit et deux côtés égaux')
FIGURES['327_cours_construire_rectangle']=build_rect()
FIGURES['327_q4_4512']=tri_fig([(0,0),(2.2,0),(0,2.2)],['K','L','M'],[(0,1,1),(0,2,1)],0,'Angle droit en K ; KL = KM','Triangle rectangle isocèle en K')
FIGURES['327_q4_4515']=quad_fig([(0,0),(2.2,0),(2.2,2.2),(0,2.2)],['A','B','C','D'],[(0,1,1),(1,2,1),(2,3,1),(3,0,1)],[0,1,2,3],'Figure 4','Quatre angles droits et quatre côtés égaux : carré')
FIGURES['327_q4_4513']=tri_fig([(0,0),(3*.6,0),(1.5*.6,(16-2.25)**.5*.6)],['B','C','A'],[(2,0,1),(2,1,1)],None,'AB = AC = 4 cm ; BC = 3 cm','4 + 4 + 3 = 11 cm')
FIGURES['327_q4_4514']=tri_fig([(0,0),(4*.6,0),(2*.6,3.4641*.6)],['B','C','A'],[(0,1,1),(1,2,1),(2,0,1)],None,'Équilatéral de côté 4 cm','4 + 4 + 4 = 12 cm')
FIGURES['327_q4_4517']=tri_fig([(0,0),(4*.6,0),(0,4*.6)],['U','V','W'],[(0,1,1),(0,2,1)],0,'UV = UW = 4 cm ; angle droit en U','Rectangle et isocèle en U')
FIGURES['327_q4_4519']=quad_fig([(0,0),(2.5,0),(2.5,2.5),(0,2.5)],['E','F','G','H'],[(0,1,1),(1,2,1),(2,3,1),(3,0,1)],[0,1,2,3],'Carré EFGH de 5 cm','Diagonales [EG] et [FH] ; contour 20 cm',diag=True)
FIGURES['327_q4_4520']=two_circles()
FIGURES['327_q4_4521']=quad_fig([(0,0),(2.5,0),(3.75,2.17),(1.25,2.17)],['A','B','C','D'],[(0,1,1),(1,2,1),(2,3,1),(3,0,1)],[],'Losange de côté 5 cm','5 + 5 + 5 + 5 = 20 cm')
FIGURES['327_q4_4524']=grid_square()
FIGURES['327_q4_4522']=house2()

STEMS={4512:('triangles',triangles),4515:('quadrilateres',quads),4513:('isocele',isosceles),4514:('equilateral',equilateral),4517:('rectangle_triangle',righttri),4519:('rectangle',rectangle),4520:('carre_cercle',square),4521:('losange',rhombus),4524:('supports',grids),4522:('assemblage',house)}
for stem,fun in STEMS.values():
 for c in [False,True]:FIGURES[stem+('_corrige' if c else '_enonce')]=fun(c)
if __name__=='__main__':
 C={'cours':{'328':{}},'fiches':{'266':{}},'exercices':{}}
 desc=['Quadrilatère ABCD et ses deux diagonales AC et BD en vert, distinctes du contour.','Trois triangles codés rectangle, isocèle et équilatéral ; égalités d’angles complétées en vert.','Triangle équilatéral de côté 3 cm construit avec deux arcs identiques et côtés égaux codés en vert.','Rectangle non carré, losange non carré et carré avec codes et noms en vert.','Rectangle sur quadrillage avec diagonale et triangle rectangle sur papier pointé ; intervalles et angles droits en vert.','Carré de côté 8 cm et cercle de diamètre KL ; centre O milieu de KL et rayon 4 cm en vert.']
 for j,(stem,alt) in enumerate(zip(list(FIGURES)[:6],desc),1):C['cours']['328'][str(j)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['266']['1']={'fichier':'fiche_quadrilateres.png','alt':desc[3]}
 alts={4512:('Trois triangles codés à nommer, sans réponse écrite.','Triangles nommés en vert et angles égaux indiqués par des arcs verts.'),4515:('Trois quadrilatères avec codes de côtés et angles droits, sans noms de nature.','Noms rectangle non carré, losange non carré et carré ajoutés en vert.'),4513:('Croquis MNP sans codes : MN et MP de 5 cm, NP de 6 cm.','Arcs de rayon 5 cm, côtés égaux et angles à la base codés en vert.'),4514:('Base BC à compléter pour construire un triangle équilatéral de côté 5 cm.','Sommet A, deux arcs de rayon 5 cm et côtés codés égaux ajoutés en vert.'),4517:('Croquis du triangle rectangle RST : RS 8 cm, RT 6 cm, aucune longueur de ST.','Angle droit en R et lecture ST environ 10 cm complétés en vert.'),4519:('Croquis du rectangle ABCD de 7 cm sur 3 cm, sans diagonales ni codes à ajouter.','Diagonales AC et BD, angles droits et côtés opposés égaux codés en vert ; contour 20 cm.'),4520:('Segment incliné KL de 6 cm seul, carré et cercle à construire.','Carré incliné KLMN et cercle de diamètre KL en vert ; O milieu de KL, rayon 3 cm.'),4521:('Deux côtés AB et AD de 5 cm, sans sommet C ni côtés manquants.','Losange complété en vert, avec arcs de rayon 5 cm, côtés égaux et angles opposés égaux.'),4524:('Modèles à reproduire : rectangle ABCD et diagonale sur quadrillage ; triangle EFG sur papier pointé.','Intervalles comptés et angles droits ajoutés en vert sur les deux supports.'),4522:('Carré ABCD de côté 4 cm seul, sans triangle extérieur demandé.','Triangle équilatéral ABE extérieur ajouté en vert, arcs conservés ; contour extérieur de 20 cm.')}
 for oid,(stem,_) in STEMS.items():C['exercices'][str(oid)]={str(j):{'fichier':stem+suf+'.png','alt':alts[oid][j-1]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'7':('327_cours_polygones','Un triangle, un quadrilatère et un pentagone sont des polygones ; un cercle n’en est pas un'),'8':('327_cours_rect_isocele','Triangle RST rectangle en R avec deux côtés égaux codés : rectangle et isocèle'),'9':('327_cours_construire_rectangle','Construction d’un rectangle de huit centimètres sur deux : segment AB, perpendiculaires en A et B, puis D et C')}.items():C['cours']['328'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4512:'Triangle KLM rectangle en K avec KL et KM codés égaux : rectangle isocèle',4515:'Figure 4 : quatre angles droits et quatre côtés égaux, c’est un carré',4513:'Triangle ABC isocèle en A, côtés de quatre centimètres et base de trois : périmètre onze centimètres',4514:'Triangle équilatéral de côté quatre centimètres : périmètre douze centimètres',4517:'Triangle UVW rectangle en U avec UV et UW égaux à quatre centimètres',4519:'Carré EFGH de cinq centimètres avec ses diagonales EG et FH en pointillés',4520:'Segment KL de six centimètres : cercle vert de diamètre KL et cercle pointillé de centre K passant par L',4521:'Losange ABCD de côté cinq centimètres : périmètre vingt centimètres',4524:'Carré de quatre intervalles sur quatre sur quadrillage avec sa diagonale',4522:'Rectangle de six sur quatre et triangle équilatéral sur AB : contour de vingt-six centimètres'}.items():C['exercices'][str(k)]['3']={'fichier':f'327_q4_{k}.png','alt':a}
 C['fiches']['266']['2']={'fichier':'cours_triangles.png','alt':'Trois triangles : rectangle, isocèle et équilatéral, avec leurs codes'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
