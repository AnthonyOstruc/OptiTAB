# -*- coding: utf-8 -*-
"""Polygones, relations de droites, cercle/disque et constructions CM2."""
from pathlib import Path
import math,json
FIGURES={}
def node(x,y,t,c='otInk',style=''):
 return rf'\node[text={c}{","+style if style else ""}] at ({x:.5f},{y:.5f}) {{{t}}};'
def xy(p):return f'({p[0]:.5f},{p[1]:.5f})'
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def line(a,b,col='otNavy',style=''):
 return rf'\draw[{col},line width=1pt{","+style if style else ""}] {xy(a)}--{xy(b)};'
def polygon(p,col='otNavy',fill='otSky'):
 return rf'\draw[draw={col},fill={fill},line width=1pt] '+'--'.join(xy(q) for q in p)+'--cycle;'
def transform(p,x=0,y=0,s=1,rot=0):
 a=math.radians(rot);q=[(s*(u*math.cos(a)-v*math.sin(a)),s*(u*math.sin(a)+v*math.cos(a))) for u,v in p]
 mx=min(u for u,v in q);my=min(v for u,v in q)
 return [(u-mx+x,v-my+y) for u,v in q]
def tick(a,b,n=1,col='otNavy'):
 dx=b[0]-a[0];dy=b[1]-a[1];norm=math.hypot(dx,dy);ux,uy=dx/norm,dy/norm
 L=[]
 for k in range(n):
  off=(k-(n-1)/2)*.11;x=(a[0]+b[0])/2+off*ux;y=(a[1]+b[1])/2+off*uy
  L.append(line((x-.105*uy,y+.105*ux),(x+.105*uy,y-.105*ux),col))
 return L
def right(p,prev,nxt,col='otNavy',size=.18):
 u=(prev[0]-p[0],prev[1]-p[1]);v=(nxt[0]-p[0],nxt[1]-p[1]);nu=math.hypot(*u);nv=math.hypot(*v)
 a=(p[0]+size*u[0]/nu,p[1]+size*u[1]/nu);c=(p[0]+size*v[0]/nv,p[1]+size*v[1]/nv);b=(a[0]+c[0]-p[0],a[1]+c[1]-p[1])
 return rf'\draw[{col},line width=.7pt] {xy(a)}--{xy(b)}--{xy(c)};'
def anglecode(p,prev,nxt,n=1,col='otGreenDark',r=.32):
 a=math.degrees(math.atan2(prev[1]-p[1],prev[0]-p[0]));b=math.degrees(math.atan2(nxt[1]-p[1],nxt[0]-p[0]));delta=(b-a)%360
 if delta>180:a,b=b,a;delta=360-delta
 st=(p[0]+r*math.cos(math.radians(a)),p[1]+r*math.sin(math.radians(a)))
 L=[rf'\draw[{col},line width=.7pt] {xy(st)} arc[start angle={a:.6f},end angle={a+delta:.6f},radius={r}];']
 for k in range(n):
  t=math.radians(a+delta/2+(k-(n-1)/2)*12)
  L.append(line((p[0]+(r-.055)*math.cos(t),p[1]+(r-.055)*math.sin(t)),(p[0]+(r+.055)*math.cos(t),p[1]+(r+.055)*math.sin(t)),col))
 return L
def labels(p,names,col='otNavy',offset=.3):
 cx=sum(x for x,y in p)/len(p);cy=sum(y for x,y in p)/len(p);L=[]
 for (x,y),name in zip(p,names):
  dx=x-cx;dy=y-cy;norm=math.hypot(dx,dy)
  L.append(node(x+offset*dx/norm,y+offset*dy/norm,f'${name}$',col))
 return L
def parallelmark(a,b,col='otNavy'):
 dx=b[0]-a[0];dy=b[1]-a[1];z=math.hypot(dx,dy);u=(dx/z,dy/z);n=(-u[1],u[0]);x=(a[0]+b[0])/2;y=(a[1]+b[1])/2
 tip=(x+.11*u[0],y+.11*u[1]);L=[]
 for side in [-1,1]:L.append(line((x-.1*u[0]+side*.09*n[0],y-.1*u[1]+side*.09*n[1]),tip,col))
 return L

POLYS=[[(0,0),(2,0),(.6,1.6)],[(0,0),(1.8,0),(2.3,1.4),(.5,1.4)],[(0,0),(2,0),(2,2),(1,1),(0,2)],[(0,0),(1.8,0),(2.3,.8),(1.7,1.7),(.5,1.8),(-.3,1)]]
def polygons(course=False,corr=False):
 L=[];col='otGreenDark' if course or corr else 'otNavy';names=['Triangle : 3','Quadrilatère : 4','Pentagone : 5','Hexagone : 6']
 count=4 if course else 6
 for k in range(count):
  x=(k%2)*3.7;y=-(k//2)*3.6
  if k<4:
   p=transform(POLYS[k],x,y,.8);L.append(polygon(p,col))
  elif k==4:
   p=[(x,y),(x+.8,y+.6),(x+1.6,y)];L.append(line(p[0],p[1],col));L.append(line(p[1],p[2],col))
  else:L.append(rf'\draw[{col},line width=1pt] ({x+.9},{y+.8}) circle (.8);')
  title=names[k] if (course or corr) and k<4 else ('Ouvert' if corr and k==4 else 'Cercle' if corr and k==5 else chr(65+k))
  L.append(node(x+1,y+2.2,title,col))
 return tikz(L)

def lines(course=False,corr=False):
 L=[];col='otGreenDark' if corr or course else 'otNavy'
 if course:
  lines_data=[('d',(-.5,0),(4.5,0)),('e',(-.5,1.5),(4.5,1.5)),('f',(2,-1),(2,2.7))]
  crosses=[(2,0),(2,1.5)]
 else:
  lines_data=[('d',(-.5,-1/6),(4.3,4.3/3)),('e',(-.5,1.5-1/6),(4.3,1.5+4.3/3)),('f',(.45,3.65),(2.1,-1.3))]
  crosses=[(1.5,.5),(1.05,1.85)]
 for name,a,b in lines_data:
  L.append(line(a,b,col,'<->'))
  if name in ['d','e']:L.append(node(b[0]+.3,b[1],f'$({name})$',col))
  else:L.append(node(b[0]+.65,b[1]-.25,'$(f)$',col))
 if corr or course:
  for p in crosses:
   if course:prev=(p[0]+1,p[1]);nxt=(p[0],p[1]+1)
   else:prev=(p[0]+3,p[1]+1);nxt=(p[0]-1,p[1]+3)
   L.append(right(p,prev,nxt,'otGreenDark'))
  # L'équerre glisse sans tourner ; les deux droites conservent leur direction.
  for name,a,b in lines_data[:2]:L+=parallelmark(a,b,'otGreenDark')
  L.append(node(2,-2.1,r'$d//e$ ; $d\perp f$ ; $e\perp f$','otGreenDark'))
 return tikz(L)

TRIANGLES=[[(0,0),(4,0),(0,3)],[(0,0),(3,0),(1.5,2)],[(0,0),(3,0),(1.5,3*math.sqrt(3)/2)],[(0,0),(3,0),(0,3)]]
def triangles(course=False,corr=False):
 L=[];count=4 if course or corr else 3
 for k in range(count):
  x=(k%2)*3.8;y=-(k//2)*4
  p=transform(TRIANGLES[k],x,y,.6,rot=12 if course else 0);col='otGreenDark' if course or corr else 'otNavy'
  L.append(polygon(p,col))
  if k in [0,3]:L.append(right(p[0],p[1],p[2],col))
  if k==1:L+=tick(p[0],p[2],1,col)+tick(p[1],p[2],1,col)
  if k==2:
   for a,b in zip(p,p[1:]+p[:1]):L+=tick(a,b,1,col)
  if k==3:L+=tick(p[0],p[1],1,col)+tick(p[0],p[2],1,col)
  if course or corr:
   if k in [1,2,3]:
    idx=[0,1] if k==1 else [0,1,2] if k==2 else [1,2]
    for i in idx:L+=anglecode(p[i],p[(i-1)%3],p[(i+1)%3],1,col)
  L.append(node(x+1,y+2.8,f'T{k+1}'))
  if course or corr:L.append(node(x+1,y-.6,['Rectangle','Isocèle','Équilatéral','Rectangle isocèle'][k],col))
 return tikz(L)

QUADS=[[(0,0),(4,0),(4,2),(0,2)],[(0,1.5),(2,0),(4,1.5),(2,3)],[(0,0),(3,0),(3,3),(0,3)]]
def quads(course=False,corr=False):
 L=[];col='otGreenDark' if course or corr else 'otNavy'
 for k in range(3):
  x,y=[(0,4),(3.8,4),(1.9,0)][k];rot=[0,0,20][k] if course else [12,0,35][k]
  p=transform(QUADS[k],x,y,.55,rot);L.append(polygon(p,col))
  for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):L+=tick(a,b,(1 if k else 1+i%2),col)
  if k in [0,2]:
   for i in range(4):L.append(right(p[i],p[(i-1)%4],p[(i+1)%4],col))
  if k==1 and (course or corr):
   for i in range(4):L+=anglecode(p[i],p[(i-1)%4],p[(i+1)%4],1+i%2,col)
  L.append(node(x+1.1,y+3,chr(65+k)))
  if course or corr:L.append(node(x+1.1,y-.6,['Rectangle','Losange','Carré'][k],col))
 return tikz(L)

TRAP_RIGHT=[(0,0),(6,0),(4,3),(0,3)]
TRAP_OTHER=[(0,0),(6,0),(4.8,2.4),(1,2.4)]
def traps(course=False,corr=False):
 L=[];col='otGreenDark' if course or corr else 'otNavy'
 for k,original in enumerate([TRAP_RIGHT,TRAP_OTHER]):
  pts=([(0,0),(5,0),(3,2),(0,2)] if course and k==0 else original)
  p=transform(pts,0,-k*5.5,.58);L.append(polygon(p,col));L+=labels(p,'ABCD' if k==0 else 'EFGH',col)
  L+=parallelmark(p[0],p[1],col)+parallelmark(p[3],p[2],col)
  if k==0:
   L.append(right(p[0],p[3],p[1],col));L.append(right(p[3],p[2],p[0],col))
   L.append(node((p[0][0]+p[1][0])/2,p[0][1]-.7,f'${5 if course else 6}$ cm'))
   L.append(node((p[3][0]+p[2][0])/2,p[3][1]+.65,f'${3 if course else 4}$ cm'))
  L.append(node(1.7,max(y for x,y in p)+1.3,'ABCD' if k==0 else 'EFGH'))
  if course or corr:L.append(node(1.7,min(y for x,y in p)-1.3,'Trapèze rectangle' if k==0 else 'Trapèze sans angle droit',col))
 return tikz(L)

def point(x,y,name,col='otNavy',dx=0,dy=-.35):
 return [rf'\fill[{col}] ({x:.5f},{y:.5f}) circle (1.5pt);',node(x+dx,y+dy,f'${name}$',col)]
def circle_disk():
 L=[]
 for x,fill,title in [(0,'white','Cercle'),(4.1,'otGreenDark!10','Disque')]:
  L.append(rf'\draw[otGreenDark,fill={fill},line width=1.1pt] ({x},0) circle (1.3);')
  L+=point(x,0,'O','otGreenDark')
  L.append(node(x,2,title))
  L.append(node(x,-1.9,'Contour seul' if x==0 else 'Intérieur et contour','otGreenDark'))
 L.append(node(2.05,-2.6,'Même centre, même rayon'))
 return tikz(L)

def distances(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy'
 L.append(rf'\draw[{col},fill={"otGreenDark!8" if corr else "white"},line width=1pt] (0,0) circle (1.8);')
 L+=point(0,0,'O',col,dx=-.25,dy=-.3)
 for x,name,dy in [(1.2,'M',-.4),(1.8,'N',.6),(2.4,'P',-.4)]:L+=point(x,0,name,'otNavy' if name=='P' else col,dx=.35 if name=='N' else 0,dy=dy)
 L.append(node(.3,2.45,'Rayon : $3$ cm'))
 if corr:
  L.append(node(.3,-2.45,'Cercle : N seulement','otGreenDark'))
  L.append(node(.3,-3.1,'Disque : M, N et O ; P à l’extérieur','otGreenDark'))
 return tikz(L)

def circle_parts(corr=False,course=False):
 radius=3 if course else 4;s=.5;r=radius*s;L=[];col='otGreenDark' if corr or course else 'otNavy'
 O=(0,0);A=(-r,0);B=(r,0);C=(-r/2,r*math.sqrt(3)/2);D=(r*math.cos(math.radians(40)),r*math.sin(math.radians(40)))
 L.append(rf'\draw[{col},line width=1pt] (0,0) circle ({r});')
 L += [line(A,B,col),line(A,C,col),line(O,D,col)]
 start=C
 L.append(rf'\draw[otOrange,line width=1.7pt] {xy(start)} arc[start angle=120,end angle=180,radius={r}];')
 for p,n,dx,dy in [(O,'O',0,-.35),(A,'A',-.32,-.12),(B,'B',.32,-.12),(C,'C',-.25,.3),(D,'D',.28,.24)]:L+=point(*p,n,col,dx,dy)
 L.append(node(0,r+.85,'Cercle de centre O'))
 L.append(node(0,-r-.65,f'Rayon donné : ${radius}$ cm'))
 if corr or course:
  L.append(node(0,-r-1.35,rf'OD : rayon ; AB : diamètre ${2*radius}$ cm','otGreenDark'))
  L.append(node(0,-r-2.05,'AC : corde ; orange : arc de cercle','otGreenDark'))
 return tikz(L)

COUNTER=[(0,0),(4,0),(5,2),(1,2)]
def counter(corr=False):
 p=transform(COUNTER,0,0,.65);col='otGreenDark' if corr else 'otNavy';L=[polygon(p,col)]+labels(p,'ABCD',col)
 for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):L+=tick(a,b,1+i%2,col)
 L+=anglecode(p[1],p[0],p[2],1,col)
 if corr:
  b=p[1];L.append(line(b,(b[0],b[1]+1),'otMuted','dashed'))
  L.append(right(b,p[0],(b[0],b[1]+1),'otMuted'))
  L.append(node(1.6,-1,'Angle B obtus : pas un rectangle','otGreenDark'))
 return tikz(L)

ISO_BASE=4;ISO_SIDE=5;ISO_HEIGHT=math.sqrt(ISO_SIDE**2-(ISO_BASE/2)**2)
def base(length=4,y=0,col='otNavy'):
 a=(0,y);b=(length*.5,y);L=[line(a,b,col)]+point(*a,'A',col,dy=-.35)+point(*b,'B',col,dy=-.35)
 return L
def isosceles(corr=False):
 L=[]
 if not corr:
  L+=base();L.append(node(1,.7,'Base : $4$ cm'))
 else:
  L+=base(y=6.9)
  L.append(node(1,7.6,'1. Tracer la base de $4$ cm'))
  # Les arcs sont vraiment centrés aux extrémités, de rayon 5 cm à la même échelle.
  for y in [2.7]:
   L+=base(y=y)
   for x,start,end in [(0,45,88),(2,92,135)]:
    p=(x+2.5*math.cos(math.radians(start)),y+2.5*math.sin(math.radians(start)))
    L.append(rf'\draw[otMuted,dashed,line width=.8pt] {xy(p)} arc[start angle={start},end angle={end},radius=2.5];')
   L+=point(1,y+ISO_HEIGHT*.5,'C','otGreenDark',dy=.35)
   # Les deux rayons de 5 cm, en pointillés fins : on voit d'où partent les arcs.
   for x in (0,2):
    L.append(rf'\draw[otMuted,dash pattern=on 2pt off 2pt,line width=.45pt] ({x},{y}) -- (1,{y+ISO_HEIGHT*.5:.3f});')
  L.append(node(1,6,'2. Arcs de rayon $5$ cm, centrés en A et en B'))
  p=[(0,-1.6),(2,-1.6),(1,-1.6+ISO_HEIGHT*.5)]
  for x,start,end in [(0,45,88),(2,92,135)]:
   q=(x+2.5*math.cos(math.radians(start)),-1.6+2.5*math.sin(math.radians(start)))
   L.append(rf'\draw[otMuted,dashed,line width=.6pt] {xy(q)} arc[start angle={start},end angle={end},radius=2.5];')
  L.append(polygon(p,'otGreenDark','otGreenDark!7'));L+=labels(p,'ABC','otGreenDark')
  L+=tick(p[0],p[2],1,'otGreenDark')+tick(p[1],p[2],1,'otGreenDark')
  for i in [0,1]:L+=anglecode(p[i],p[(i-1)%3],p[(i+1)%3],1,'otGreenDark')
  L.append(node(1,1.55,'3. Relier et coder','otGreenDark'))
  L.append(node(1,-2.6,r'$AC=BC=5$ cm','otGreenDark'))
 return tikz(L)

def other_intersection():
 L=[]
 for x in [0,2]:L.append(rf'\draw[otMuted,dashed,line width=.65pt] ({x},0) circle (2.5);')
 top=(1,ISO_HEIGHT*.5);bottom=(1,-ISO_HEIGHT*.5);a=(0,0);b=(2,0)
 L += [line(a,top,'otMuted'),line(b,top,'otMuted'),polygon([a,b,bottom],'otGreenDark','otGreenDark!6')]
 # A et B écartés des côtés AC, BC (au-dessus) et AK, BK (au-dessous) : lettres sous la base, vers l'extérieur
 for p,n,dx,dy in [(a,'A',-.19,-.34),(b,'B',.19,-.34),(top,'C',0,.35),(bottom,'K',0,-.35)]:L+=point(*p,n,'otGreenDark' if n=='K' else 'otNavy',dx=dx,dy=dy)
 L+=tick(a,bottom,1,'otGreenDark')+tick(b,bottom,1,'otGreenDark')
 L.append(node(1,3.25,'Deux cercles complets, deux intersections'))
 L.append(node(1,-3.25,r'$KA=KB=5$ cm ; $AB=4$ cm','otGreenDark'))
 return tikz(L)

def synthesis(corr=False):
 if not corr:
  return tikz(base(6)+[node(1.5,.7,'Départ : $AB=6$ cm')])
 p=[(0,0),(3,0),(3,2),(0,2)]
 L=[r'\fill[otGreenDark!5] (1.5,0) circle (1.5);',polygon(p,'otGreenDark','none')]
 L.append(r'\draw[otGreenDark,line width=1pt] (1.5,0) circle (1.5);')
 L += [line(p[0],p[2],'otMuted','dashed'),line(p[1],p[3],'otMuted','dashed')]
 for i in range(4):L.append(right(p[i],p[(i-1)%4],p[(i+1)%4],'otGreenDark'))
 L+=labels(p,'ABCD','otGreenDark')
 M=(1.5,0);L+=point(*M,'M','otGreenDark',dy=-.35)
 L+=tick(p[0],M,1,'otGreenDark')+tick(M,p[1],1,'otGreenDark')
 L.append(node(1.5,2.9,'Rectangle et cercle construits'))
 L.append(node(1.5,-2.2,r'$AM=MB=3$ cm ; rayon $3$ cm','otGreenDark'))
 return tikz(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

VE = 'otGreenDark'
OR = 'otOrange!85!black'


def c304_rectangle():
    A, B, C, Dd = (0, 0), (3.6, 0), (3.6, 2.4), (0, 2.4)
    L = [rf'\draw[otMuted,dashed,line width=.7pt] (0,-.3)--(0,3.0);', rf'\draw[otMuted,dashed,line width=.7pt] (3.6,-.3)--(3.6,3.0);']
    L.append(polygon([A, B, C, Dd], VE, 'otGreenDark!7'))
    for p, pr, nx in [(A, Dd, B), (B, A, C), (C, B, Dd), (Dd, C, A)]:
        L.append(right(p, pr, nx, VE))
    L += labels([A, B, C, Dd], 'ABCD', VE, .35)
    L += [node(1.8, -.4, '$6$ cm', 'otNavy'), node(-.55, 1.2, '$4$ cm', 'otNavy')]
    L.append(node(1.8, -1.0, 'perpendiculaires en A et en B (pointillés)', VE))
    L.append(node(1.8, -1.55, 'puis contrôle du quatrième angle droit', VE))
    return tikz(L)


def q4_4116():
    p = [(math.cos(math.radians(22.5 + 45 * k)) * 1.4 + 1.5, math.sin(math.radians(22.5 + 45 * k)) * 1.4 + 1.5) for k in range(8)]
    L = [polygon(p, VE, 'otGreenDark!8')]
    for k, q in enumerate(p):
        L += point(q[0], q[1], str(k + 1), VE, dx=(q[0] - 1.5) * .25, dy=(q[1] - 1.5) * .25)
    L.append(node(1.5, -.8, '$8$ sommets, $8$ côtés : un octogone', VE))
    return tikz(L)


def q4_4123():
    L = [line((-.3, 0), (4.3, 0), 'otNavy'), line((1, -.9), (1, 2.2), VE), line((3, -.9), (3, 2.2), VE)]
    L += [right((1, 0), (1, 1), (2, 0), VE), right((3, 0), (3, 1), (4, 0), VE)]
    L += [node(4.55, 0, '$f$', 'otNavy'), node(1, 2.45, '$d$', VE), node(3, 2.45, '$e$', VE)]
    L.append(node(2, -1.35, '$d\\perp f$ et $e\\perp f$ : $d$ et $e$ sont parallèles', VE))
    return tikz(L)


def q4_4117():
    A, B = (0, 0), (2.4, 0)
    L = [line(A, B, 'otNavy'), line(A, (0, 2.6), OR, 'dashed'), line(B, (2.4, 2.6), OR, 'dashed')]
    L += [right(A, (0, 1), B, OR), right(B, A, (2.4, 1), OR)]
    L += point(*A, 'A', 'otNavy') + point(*B, 'B', 'otNavy')
    L.append(node(1.2, 3.0, 'côtés parallèles : ils ne se rencontrent jamais', OR))
    L.append(node(1.2, -.9, 'pas de troisième sommet : au plus un angle droit', VE))
    return tikz(L)


def q4_4118():
    R = [(0, 0), (3, 0), (3, 1.6), (0, 1.6)]
    L = [polygon(R, 'otNavy', 'otSky')]
    L += tick(R[0], R[1], 1, 'otNavy') + tick(R[2], R[3], 1, 'otNavy') + tick(R[1], R[2], 2, 'otNavy') + tick(R[3], R[0], 2, 'otNavy')
    L.append(node(1.5, -.45, 'rectangle A : pas un losange', 'otNavy'))
    L.append(node(1.5, -1.0, '(deux longueurs de côtés)', 'otNavy'))
    S = [(4.8, 0), (6.4, 0), (6.4, 1.6), (4.8, 1.6)]
    L.append(polygon(S, VE, 'otGreenDark!8'))
    for a, b in zip(S, S[1:] + S[:1]):
        L += tick(a, b, 1, VE)
    for i in range(4):
        L.append(right(S[i], S[i - 1], S[(i + 1) % 4], VE))
    L.append(node(5.6, -.45, 'carré : losange', VE))
    L.append(node(5.6, -1.0, 'et rectangle', VE))
    return tikz(L)


def q4_4119():
    R = [(0, 0), (3.4, 0), (3.4, 1.8), (0, 1.8)]
    L = [polygon(R, VE, 'otGreenDark!8')]
    L += parallelmark(R[0], R[1], VE) + parallelmark(R[3], R[2], VE)
    for a, b in [(R[1], R[2]), (R[0], R[3])]:
        L += parallelmark(a, b, OR)
    L.append(node(1.7, -.45, 'deux paires de côtés parallèles', VE))
    L.append(node(1.7, -1.0, 'au moins une paire : c’est un trapèze particulier', VE))
    return tikz(L)


def cercle(L, r, col=VE, fill='otGreenDark!8'):
    L.append(rf'\draw[{col},fill={fill},line width=1.1pt] (0,0) circle ({r});')


def q4_4120():
    L = []
    cercle(L, 1.5)
    L += point(0, 0, 'O', VE, dx=-.25, dy=-.3)
    L.append(line((0, 0), (1.5 * math.cos(math.radians(35)), 1.5 * math.sin(math.radians(35))), VE))
    L += point(1.5 * math.cos(math.radians(35)), 1.5 * math.sin(math.radians(35)), 'R', VE, dx=.3, dy=.2)
    L.append(node(.55, .7, '$3$ cm', VE, 'font=\\small'))
    L.append(node(0, -1.95, 'OR $=3$ cm $=$ rayon : R sur le cercle et dans le disque', VE))
    return tikz(L)


def q4_4129():
    L = []
    cercle(L, 1.5, fill='white')
    A, B = (-1.5, 0), (1.5, 0)
    L.append(line(A, B, VE))
    P, Q = (1.5 * math.cos(math.radians(120)), 1.5 * math.sin(math.radians(120))), (1.5 * math.cos(math.radians(40)), 1.5 * math.sin(math.radians(40)))
    L.append(line(P, Q, 'otNavy'))
    L += point(*A, 'A', VE, dx=-.3, dy=0) + point(*B, 'B', VE, dx=.3, dy=0) + point(0, 0, 'O', VE, dy=-.32)
    L.append(node(-.8, 1.45, 'une corde', 'otNavy', 'anchor=south east'))
    L.append(node(0, -1.95, 'le diamètre [AB] : $2\\times4=8$ cm, la plus longue corde', VE))
    return tikz(L)


def q4_4132():
    S = [(0, 0), (2, 0), (2, 2), (0, 2)]
    L = [polygon(S, VE, 'otGreenDark!8')]
    for a, b in zip(S, S[1:] + S[:1]):
        L += tick(a, b, 1, VE)
    for i in range(4):
        L.append(right(S[i], S[i - 1], S[(i + 1) % 4], VE))
    L.append(node(3.3, 1.35, 'côtés opposés égaux : oui', VE, 'anchor=west'))
    L.append(node(3.3, .65, 'quatre angles droits : rectangle', VE, 'anchor=west'))
    return tikz(L)


def q4_4135():
    A, B = (0, 0), (2, 0)
    L = [line(A, B, 'otNavy')]
    L.append(rf'\draw[otMuted,dashed,line width=.8pt] (1,0) arc[start angle=0,end angle=80,radius=1];')
    L.append(rf'\draw[otMuted,dashed,line width=.8pt] (1,0) arc[start angle=180,end angle=100,radius=1];')
    L += point(*A, 'A', 'otNavy') + point(*B, 'B', 'otNavy')
    L.append(rf'\fill[{OR}] (1,0) circle (2pt);')
    L.append(node(1, 1.35, 'arcs de $2$ cm : ils se touchent sur la base', OR))
    L.append(node(1, -.85, '$2+2=4$ cm : pas de vrai triangle', VE))
    return tikz(L)


def q4_4136():
    L = []
    cercle(L, 1.5)
    L += point(0, 0, 'M', VE, dx=.3, dy=-.25)
    L.append(node(0, -1.95, 'M, le centre : dans le disque, pas sur le cercle', VE))
    L.append(node(0, 1.9, 'cercle : le contour ; disque : contour et intérieur', 'otNavy'))
    return tikz(L)


FIGURES['304_cours_rectangle'] = c304_rectangle()
for _k in ('4116', '4123', '4117', '4118', '4119', '4120', '4129', '4132', '4135', '4136'):
    FIGURES['304_q4_' + _k] = globals()['q4_' + _k]()


FIGURES['304_cours_polygones']=polygons(True)
FIGURES['304_cours_droites']=lines(True)
FIGURES['304_cours_triangles']=triangles(True)
FIGURES['304_cours_quadrilateres']=quads(True)
FIGURES['304_cours_trapezes']=traps(True)
FIGURES['304_cours_cercle_disque']=circle_disk()
FIGURES['304_cours_cercle_elements']=circle_parts(True,True)
for key,fun in [('polygones',polygons),('droites',lines),('triangles',triangles),('quadrilateres',quads),('trapezes',traps),('distances',distances),('cercle',circle_parts),('contreexemple',counter),('compas',isosceles),('synthese',synthesis)]:
 for corr in [False,True]:
  # Les quatre premiers paramètres ont aussi un argument course en première position.
  if key in ['polygones','droites','triangles','quadrilateres','trapezes']:value=fun(False,corr)
  else:value=fun(corr)
  FIGURES['304_'+key+('_corrige' if corr else '_enonce')]=value
FIGURES['304_compas_autre']=other_intersection()
C={'cours':{'305':{}},'fiches':{'243':{'1':{'fichier':'304_cours_triangles.png','alt':'Triangles codés : rectangle, isocèle, équilatéral, rectangle isocèle'},'2':{'fichier':'304_cours_quadrilateres.png','alt':'Rectangle, losange et carré codés'}}},'exercices':{}}
def put(cat,eid,names,alts):C[cat][str(eid)]={str(i):{'fichier':n+'.png','alt':a} for i,(n,a) in enumerate(zip(names,alts),1)}
put('cours',305,['304_cours_polygones','304_cours_droites','304_cours_triangles','304_cours_quadrilateres','304_cours_trapezes','304_cours_cercle_disque','304_cours_cercle_elements'],[
 'Triangle, quadrilatère, pentagone avec un creux et hexagone, noms et nombres de côtés en vert',
 'Deux droites parallèles et une droite perpendiculaire aux deux, codes d’angles droits et relations en vert',
 'Triangles rectangle, isocèle, équilatéral et rectangle isocèle, codes de longueurs et d’angles égaux',
 'Rectangle, losange et carré dans différentes orientations, codes des propriétés et noms en vert',
 'Trapèze rectangle ABCD et trapèze EFGH sans angle droit, bases parallèles codées',
 'Cercle ne montrant que le contour et disque colorié, même centre et même rayon',
 'Cercle de centre O et rayon trois centimètres, diamètre six centimètres, corde et arc distingués'])
for eid,key,a,b in [
 (4116,'polygones','Six tracés A à F, quatre contours fermés en segments, un tracé ouvert et un contour courbe, sans noms de familles','Polygones nommés en vert avec trois, quatre, cinq et six côtés, tracés ouvert et circulaire distingués'),
 (4123,'droites','Trois droites d, e et f obliques et prolongées par des flèches, relations à contrôler','Droites d et e parallèles, chacune perpendiculaire à f, angles droits codés et relations vertes'),
 (4117,'triangles','Trois triangles T1, T2 et T3, données codées : angle droit ou côtés égaux, sans noms de familles','Trois triangles classés et angles égaux codés en vert, exemple supplémentaire de rectangle isocèle'),
 (4118,'quadrilateres','Trois quadrilatères A, B et C, angles droits et côtés égaux codés sans noms de familles','Rectangle non carré, losange non carré et carré identifiés, angles opposés du losange codés égaux'),
 (4119,'trapezes','Quadrilatères ABCD et EFGH, bases parallèles codées et angles droits en A et D, bases six et quatre centimètres','ABCD identifié comme trapèze rectangle et EFGH comme trapèze sans angle droit, conclusions en vert'),
 (4120,'distances','Cercle de centre O et rayon trois centimètres, points M, N et P situés selon les distances données, sans appartenances écrites','Disque colorié, N sur le cercle et M, N, O dans le disque, P extérieur, résultats verts'),
 (4129,'cercle','Cercle de centre O et rayon quatre centimètres, points A B C D, segments tracés et arc AC orange, sans noms des segments','Rayon OD, diamètre AB de huit centimètres et corde AC identifiés en vert, arc orange distingué'),
 (4132,'contreexemple','Quadrilatère ABCD, côtés opposés de même longueur codés et angle B obtus marqué, sans conclusion','Angle B obtus comparé au coin droit, conclusion en vert : ce quadrilatère n’est pas rectangle'),
 (4135,'compas','Segment AB de quatre centimètres, départ de la construction, aucun sommet C ni arc déjà tracé','Trois étapes : base, deux arcs de cinq centimètres, puis triangle isocèle construit et codé en vert'),
 (4136,'synthese','Segment AB de six centimètres, départ de la construction, aucun rectangle ni cercle final donné','Rectangle ABCD, diagonales AC et BD, M milieu de AB et cercle de centre M et rayon trois centimètres passant par A et B')]:
 put('exercices',eid,['304_'+key+'_enonce','304_'+key+'_corrige'],[a,b])
C['exercices']['4135']['3']={'fichier':'304_compas_autre.png','alt':'Deux cercles de rayon cinq centimètres se coupent en C et K, triangle inférieur AKB isocèle construit en vert'}
C['cours']['305']['8'] = {'fichier': '304_cours_rectangle.png', 'alt': 'Rectangle ABCD de 6 cm sur 4 cm construit avec deux perpendiculaires en A et en B, quatre angles droits codés'}
for eid, alt in {4116: 'Octogone : huit sommets numérotés, huit côtés',
                 4123: 'Droites d et e perpendiculaires à f, donc parallèles',
                 4117: 'Deux perpendiculaires à la base en A et en B : parallèles, elles ne se rencontrent pas',
                 4118: 'Rectangle à deux longueurs de côtés et carré aux quatre côtés égaux',
                 4119: 'Rectangle avec ses deux paires de côtés parallèles codées',
                 4120: 'Cercle de centre O et de rayon 3 cm : R est sur le cercle',
                 4129: 'Cercle : une corde et le diamètre AB de 8 cm',
                 4132: 'Carré : quatre côtés égaux et quatre angles droits codés',
                 4135: 'Base de 4 cm : deux arcs de 2 cm qui se touchent au milieu de la base',
                 4136: 'Disque de centre M : M est dans le disque mais pas sur le cercle'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '304_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures originales et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
