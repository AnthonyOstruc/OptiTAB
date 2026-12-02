# -*- coding: utf-8 -*-
"""Figures vectorielles originales : les constructions se complètent en vert."""
from pathlib import Path
import math,json
FIGURES={}
BLUE='otNavy';GREEN='otGreenDark'
def xy(p):return f'({p[0]:.6f},{p[1]:.6f})'
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(a,b,c=BLUE,style=''):return rf'\draw[{c},line width=1pt{","+style if style else ""}] {xy(a)}--{xy(b)};'
def dot(p,n,c=BLUE,dx=0,dy=-.32):return [rf'\fill[{c}] {xy(p)} circle (1.5pt);',node(p[0]+dx,p[1]+dy,f'${n}$',c)]
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def tick(a,b,c=GREEN):
 dx=b[0]-a[0];dy=b[1]-a[1];z=math.hypot(dx,dy);x=(a[0]+b[0])/2;y=(a[1]+b[1])/2
 return line((x-.1*dy/z,y+.1*dx/z),(x+.1*dy/z,y-.1*dx/z),c)
def right(p,a,b,c=GREEN):
 u=(a[0]-p[0],a[1]-p[1]);v=(b[0]-p[0],b[1]-p[1]);un=math.hypot(*u);vn=math.hypot(*v);s=.16
 x=(p[0]+s*u[0]/un,p[1]+s*u[1]/un);z=(p[0]+s*v[0]/vn,p[1]+s*v[1]/vn);y=(x[0]+z[0]-p[0],x[1]+z[1]-p[1])
 return rf'\draw[{c},line width=.7pt] {xy(x)}--{xy(y)}--{xy(z)};'
def poly(p,c=GREEN):return [line(a,b,c) for a,b in zip(p,p[1:]+p[:1])]
def labels(p,names,c=GREEN):
 cx=sum(x for x,y in p)/len(p);cy=sum(y for x,y in p)/len(p);L=[]
 for (x,y),n in zip(p,names):
  dx=x-cx;dy=y-cy;z=math.hypot(dx,dy);L.append(node(x+.32*dx/z,y+.32*dy/z,f'${n}$',c))
 return L
def scaled(p,s=.65,dy=0):return [(x*s,y*s+dy) for x,y in p]
def circle(p,r,c=GREEN,style=''):return rf'\draw[{c},line width=1pt{","+style if style else ""}] {xy(p)} circle ({r:.6f});'

def segment(corr=False):
 s=.55;A=(0,0);B=(6*s,0);M=(3*s,0);C=(9*s,0);L=[line(A,B)]+dot(A,'A')+dot(B,'B')+[node(1.65,.55,'Base : 6 cm')]
 if corr:
  L+=[line(B,C,GREEN)]+dot(M,'M',GREEN)+dot(C,'C',GREEN)
  L += [tick(A,M),tick(M,B),tick(B,C),node(1.65,-1,'AM = MB = BC = 3 cm',GREEN),node(2.5,-1.6,'AC = 9 cm',GREEN)]
 return pic(L)

SLOPE=.25;P=(1.8,2);A=(.7,.175)
FOOT=((P[0]+SLOPE*P[1])/(1+SLOPE**2),SLOPE*(P[0]+SLOPE*P[1])/(1+SLOPE**2))
def directions(corr=False):
 L=[line((-.4,-.1),(4.4,1.1),BLUE,'<->'),node(4.7,1.1,'$d$')]+dot(P,'P',dx=.3,dy=.25)+dot(A,'A',dx=-.25,dy=-.3)
 if corr:
  # Perpendiculaires de direction (-0.25,1), et parallèle de direction (1,0.25).
  for centre in [P,A]:
   L.append(line((centre[0]+.25*1.8,centre[1]-1.8),(centre[0]-.25*1.2,centre[1]+1.2),GREEN))
  L += [line((-.2,1.5),(4.2,2.6),GREEN,'<->'),right(FOOT,(FOOT[0]+1,FOOT[1]+.25),P),right(A,(A[0]+1,A[1]+.25),(A[0]-.25,A[1]+1))]
  L += [node(2,-2.1,'Par P : une parallèle et une perpendiculaire',GREEN),node(2,-2.7,'Par A : une perpendiculaire',GREEN)]
 return pic(L)

def triangle_right(corr=False):
 p=scaled([(0,0),(4,0),(0,3)],.8);L=[line(p[0],p[1])]+dot(p[0],'A')+dot(p[1],'B')+[node(1.6,-.9,'AB = 4 cm')]
 if corr:
  L += [line(p[0],p[2],GREEN),line(p[1],p[2],GREEN),right(p[0],p[1],p[2])]+dot(p[2],'C',GREEN,dx=-.3,dy=.2)+[node(-1,1.2,'3 cm',GREEN),node(1.6,3.2,'Angle droit en A',GREEN)]
 return pic(L)

RECT=[(1,1),(5,1),(5,3),(1,3)]
def gridrect(corr=False):
 s=.65;L=[rf'\draw[otRule,line width=.3pt,step={s}] (0,0) grid ({6*s},{4*s});']
 p=scaled(RECT,s);L += [line(p[0],p[1])]+dot(p[0],'A',dx=-.2)+dot(p[1],'B',dx=.2)
 L += [node(1.95,-.6,'Un intervalle : 1 cm')]
 if corr:
  L += [line(p[1],p[2],GREEN),line(p[2],p[3],GREEN),line(p[3],p[0],GREEN)]
  L+=dot(p[2],'C',GREEN,dx=.25,dy=.3)+dot(p[3],'D',GREEN,dx=-.25,dy=.3)
  for i in range(4):L.append(right(p[i],p[i-1],p[(i+1)%4]))
  L += [node(1.95,3.4,'4 cm sur 2 cm',GREEN)]
 return pic(L)

TILTED=[(1,1),(3,2),(2,4),(0,3)]
def pointed(corr=False):
 p=scaled(TILTED,.8);L=[]
 for x in range(5):
  for y in range(6):L.append(rf'\fill[otRule] ({x*.8},{y*.8}) circle (.8pt);')
 for idx,n,dx,dy in [(0,'A',-.2,-.3),(1,'B',.3,-.1),(3,'D',-.3,.1)]:L+=dot(p[idx],n,BLUE,dx,dy)
 if corr:
  L+=poly(p)+dot(p[2],'C',GREEN,.25,.3)
  for i in range(4):L += [right(p[i],p[i-1],p[(i+1)%4]),tick(p[i],p[(i+1)%4])]
  L.append(node(1.6,-.9,'Quatre côtés égaux, quatre angles droits',GREEN))
 return pic(L)

def circles(corr=False):
 s=.65;O=(0,0);A=(2.5*s,0);L=[line(O,A,BLUE,'dashed')]+dot(O,'O',dx=-.2,dy=-.35)+dot(A,'A',dx=.2,dy=-.35)+[node(.8125,2.15 if corr else .55,'OA = 2,5 cm')]
 if corr:
  L += [circle(O,2.5*s),circle(A,2.5*s),node(.8125,-2.25,'Deux centres, même ouverture : 2,5 cm',GREEN),node(.8125,-2.9,'Chaque diamètre : 5 cm',GREEN)]
 return pic(L)

def ambiguity(corr=False):
 L=[]
 for k in range(2):
  p=scaled([(0,0),(4,0),(4,2 if k==0 else -2),(0,2)],.65,dy=-k*4.1);col=GREEN if corr and k==0 else BLUE
  L+=poly(p,col)+labels(p,'ABCD',col)
  L += [node(1.3,2.3-k*4.1,'Placement '+str(k+1),col)]
  if corr and k==0:
   for i in range(4):L.append(right(p[i],p[i-1],p[(i+1)%4]))
 if corr:L.append(node(1.3,-6.7,'1 : rectangle ; 2 : tracé croisé',GREEN))
 return pic(L)

TRI_X=2.25;TRI_Y=math.sqrt(16-TRI_X**2)
def compass(corr=False):
 s=.65;p=scaled([(0,0),(6,0),(TRI_X,TRI_Y)],s);L=[line(p[0],p[1])]+dot(p[0],'A')+dot(p[1],'B')+[node(1.95,-.9,'AB = 6 cm')]
 if corr:
  L += [rf'\draw[otMuted,dashed] {xy((4*s*math.cos(math.radians(20)),4*s*math.sin(math.radians(20))))} arc[start angle=20,end angle=100,radius={4*s}];',rf'\draw[otMuted,dashed] {xy((6*s+5*s*math.cos(math.radians(110)),5*s*math.sin(math.radians(110))))} arc[start angle=110,end angle=175,radius={5*s}];']
  L += [line(p[0],p[2],GREEN),line(p[1],p[2],GREEN)]+dot(p[2],'C',GREEN,dy=.35)
  L += [node(.2,1.5,'4 cm',GREEN),node(3.2,1.8,'5 cm',GREEN),node(2,-1.55,'Deux arcs de rayons différents',GREEN)]
 return pic(L)

HOUSE=[(0,0),(4,0),(4,4),(0,4)];ROOF=(2,4+math.sqrt(12))
def house(corr=False):
 p=scaled(HOUSE,.65);t=scaled([ROOF],.65)[0];col=GREEN if corr else BLUE;L=poly(p,col)+labels(p,'ABCD',col)+[line(p[3],t,col),line(p[2],t,col)]+dot(t,'T',col,dy=.35)
 for i in range(4):L += [right(p[i],p[i-1],p[(i+1)%4],col),tick(p[i],p[(i+1)%4],col)]
 L += [tick(p[3],t,col),tick(p[2],t,col),node(1.3,-.9,'Côté du carré : 4 cm',col)]
 if corr:
  r=2.6
  L += [rf'\draw[otMuted,dashed] (2.6,2.6) arc[start angle=0,end angle=100,radius={r}];',rf'\draw[otMuted,dashed] (2.6,5.2) arc[start angle=90,end angle=180,radius={r}];',node(1.3,-1.5,'DC = DT = CT = 4 cm',GREEN)]
 return pic(L)

BADGE=[(0,0),(4,0),(4,4),(0,4)]
def badge(corr=False):
 p=scaled(BADGE,.8);O=(1.6,1.6);col=GREEN if corr else BLUE;L=poly(p,col)+labels(p,'ABCD',col)
 L += [line(p[0],p[2],'otMuted','dashed'),line(p[1],p[3],'otMuted','dashed'),circle(O,.8,col)]+dot(O,'O',col,dx=.32,dy=0)
 for i in range(4):L += [right(p[i],p[i-1],p[(i+1)%4],col),tick(p[i],p[(i+1)%4],col)]
 L += [node(1.6,-.9,'Côté : 4 cm ; rayon : 1 cm',col)]
 if corr:L += [node(1.6,-1.5,'Diagonales puis centre O puis cercle',GREEN)]
 return pic(L)

def rect_stages():
 L=[]
 for k in range(3):
  p=scaled([(0,0),(4,0),(4,2),(0,2)],.75,dy=-k*3.8)
  L += [node(1.5,2.3-k*3.8,['1. Tracer la base','2. Tracer les largeurs','3. Relier et coder'][k])]
  L += [line(p[0],p[1])]+dot(p[0],'A')+dot(p[1],'B')
  if k>=1:
   L += [line(p[0],(p[0][0],p[0][1]+1.8),GREEN),line(p[1],(p[1][0],p[1][1]+1.8),GREEN)]+dot(p[3],'D',GREEN,dx=-.3,dy=.2)+dot(p[2],'C',GREEN,dx=.3,dy=.2)
  if k==2:
   L.append(line(p[3],p[2],GREEN))
   for i in range(4):L.append(right(p[i],p[i-1],p[(i+1)%4]))
 return pic(L)

EQ=r'\filldraw[black!55,fill=black!7,fill opacity=.75,line width=.8pt'
def equerre(p,dash=False):
 return EQ+(',dashed' if dash else '')+'] '+'--'.join(xy(q) for q in p)+'--cycle;'
def perp_equerre():
 L=[]
 for k in range(2):
  y0=-k*4.2;P=(2.2,y0+1.9);F=(2.2,y0)
  L += [node(2.3,y0+3.0,['1. Un bord sur d, glisser jusqu\'à P','2. Tracer le long du bord, coder'][k])]
  L += [line((0,y0),(4.6,y0),BLUE,'<->'),node(4.9,y0+.2,'$d$')]
  if k==0:
   L.append(equerre([F,(3.9,y0),(2.2,y0+2.5)]))
   L += dot(P,'P',dx=-.32,dy=0)
  else:
   L += [line((2.2,y0-.8),(2.2,y0+2.6),GREEN),right(F,(3,y0),(2.2,y0+1))]
   L += dot(P,'P',dx=-.32,dy=0)
 return pic(L)
def parallele_regle():
 P=(3.0,2.0)
 L=[line((-.3,0),(5,0),BLUE,'<->'),node(5.3,.2,'$d$')]
 L.append(r'\filldraw[black!55,fill=black!12,line width=.8pt] (0.300000,-0.900000) rectangle (0.650000,3.600000);')
 L.append(equerre([(.65,0),(3.9,0),(.65,1.3)],True))
 L.append(equerre([(.65,2),(3.9,2),(.65,3.3)]))
 L += [rf'\draw[black!60,line width=.8pt,->] (-0.150000,0.400000)--(-0.150000,1.700000);',node(-.75,1.05,'glisser')]
 L += [line((.9,2),(5,2),GREEN)]+dot(P,'P')
 L += [node(.48,-1.3,'règle fixe'),node(2.4,-1.9,'La parallèle à d passe par P',GREEN)]
 return pic(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def c305_programme():
    s = .7
    E, F, I = (0, 0), (5 * s, 0), (2.5 * s, 0)
    L = [circle(I, 2.5 * s, GREEN), line(E, F)] + dot(E, 'E', dx=-.3, dy=-.05) + dot(F, 'F', dx=.3, dy=-.05) + dot(I, 'I', GREEN, dy=-.32)
    L += [tick(E, I), tick(I, F)]
    L += [node(2.5 * s, 2.25, '1. $[EF]$ de $5$ cm ; 2. milieu $I$ ; 3. cercle de centre $I$', BLUE)]
    L.append(node(2.5 * s, -2.25, r'$IE=IF=2{,}5$ cm : le cercle passe aussi par $F$', GREEN))
    return pic(L)


def q4_4137():
    s = .55
    M, B, Cc = (0, 0), (3 * s, 0), (6 * s, 0)
    L = [line(M, Cc, GREEN)] + dot(M, 'M', GREEN) + dot(B, 'B', GREEN) + dot(Cc, 'C', GREEN)
    L += [tick(M, B), tick(B, Cc)]
    L += [node(1.5 * s, .4, '$3$ cm', GREEN), node(4.5 * s, .4, '$3$ cm', GREEN)]
    L.append(node(3 * s, -1.0, r'$MC=3+3=6$ cm ; $B$ est le milieu de $[MC]$', GREEN))
    return pic(L)


def q4_4138():
    a = math.radians(20)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    P0 = (-.4 * u[0], -.4 * u[1])
    L = [line(P0, (5 * u[0], 5 * u[1]), BLUE, '<->'), node(5.25 * u[0], 5.25 * u[1] + .25, '$d$')]
    for t in (1.2, 3.4):
        F = (t * u[0], t * u[1])
        L.append(line((F[0] - .5 * n[0], F[1] - .5 * n[1]), (F[0] + 2.4 * n[0], F[1] + 2.4 * n[1]), GREEN))
        L.append(right(F, (F[0] + n[0], F[1] + n[1]), (F[0] + u[0], F[1] + u[1])))
    L.append(node(2.1, -1.0, 'deux perpendiculaires à $d$ : elles sont parallèles', GREEN))
    return pic(L)


def q4_4142():
    s = .65
    A, B, Cc = (0, 0), (4 * s, 0), (0, -3 * s)
    L = [line(A, B, BLUE), line(A, Cc, GREEN), line(Cc, B, GREEN), right(A, B, Cc)]
    L += dot(A, 'A', BLUE, dx=-.3, dy=.15) + dot(B, 'B', BLUE, dx=.3, dy=.15) + dot(Cc, 'C', GREEN, dx=-.3, dy=0)
    L += [node(2 * s, .35, '$4$ cm', BLUE), node(-.55, -1.5 * s, '$3$ cm', GREEN)]
    L.append(node(1.4, -2.65, 'carte c modifiée : $C$ au-dessous de la base', GREEN))
    return pic(L)


def q4_4140():
    s = .55
    L = [rf'\draw[otMuted!55,line width=.35pt,step={s}] (-{s},-{s}) grid ({5 * s},{5 * s});']
    p = [(0, 0), (4 * s, 0), (4 * s, 4 * s), (0, 4 * s)]
    L += poly(p, GREEN) + labels(p, 'ABCD')
    for i in range(4):
        L.append(right(p[i], p[i - 1], p[(i + 1) % 4]))
    L.append(node(2 * s, -1.0, 'carré : $4$ intervalles sur chaque côté, $4$ cm', GREEN))
    return pic(L)


def carre_tourne(c, a, cote, col):
    t = math.radians(a)
    p = []
    for x, y in [(0, 0), (cote, 0), (cote, cote), (0, cote)]:
        x, y = x - cote / 2, y - cote / 2
        p.append((c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t)))
    L = poly(p, col)
    for i in range(4):
        L += [right(p[i], p[i - 1], p[(i + 1) % 4], col), tick(p[i], p[(i + 1) % 4], col)]
    return L


def q4_4154():
    L = carre_tourne((1.1, 1.1), 0, 2.0, BLUE) + carre_tourne((4.6, 1.1), 30, 2.0, GREEN)
    L.append(rf'\draw[otMuted,line width=.8pt,->] (2.5,2.1) to[out=30,in=150] (3.3,2.1);')
    L.append(node(2.9, 2.55, 'tourner', 'otMuted'))
    L.append(node(2.9, -.75, 'mêmes côtés égaux, mêmes angles droits : toujours un carré', GREEN))
    return pic(L)


def q4_4139():
    s = .7
    O, A = (0, 0), (2.5 * s, 0)
    h = 2.5 * s * math.sqrt(3) / 2
    I = (1.25 * s, h)
    L = [circle(O, 2.5 * s, 'otMuted', 'dashed'), circle(A, 2.5 * s, 'otMuted', 'dashed')]
    L += [line(O, A, GREEN), line(O, I, GREEN), line(A, I, GREEN), tick(O, A), tick(O, I), tick(A, I)]
    L += dot(O, 'O', GREEN, dx=-.25) + dot(A, 'A', GREEN, dx=.25) + dot(I, 'I', GREEN, dy=.32)
    L.append(node(.9, -2.35, r'$IO=IA=OA=2{,}5$ cm : un triangle équilatéral', GREEN))
    return pic(L)


def q4_4156():
    s = .65
    p = [(0, 0), (4 * s, 0), (4 * s, 2 * s), (0, 2 * s)]
    L = poly(p, GREEN) + labels(p, 'ABCD')
    for i in range(4):
        L.append(right(p[i], p[i - 1], p[(i + 1) % 4]))
    L += [tick(p[0], p[1]), tick(p[2], p[3])]
    L += [node(2 * s, -.5, '$AB=4$ cm', GREEN), node(2 * s, 2 * s + .5, '$DC=4$ cm', GREEN)]
    L.append(node(2 * s, -1.1, 'rectangle : côtés opposés de même longueur', GREEN))
    return pic(L)


def q4_4153():
    s = .65
    A, B = (0, 0), (6 * s, 0)
    L = [line(A, B)] + dot(A, 'A', dy=-.32) + dot(B, 'B', dy=-.32)
    L.append(rf'\draw[{GREEN},line width=1.6pt] (0,.08)--({4 * s:.3f},.08);')
    L.append(rf'\draw[{GREEN},line width=1.6pt] ({5 * s:.3f},.08)--({6 * s:.3f},.08);')
    L.append(rf'\draw[{OR},line width=1.6pt] ({4 * s:.3f},.08)--({5 * s:.3f},.08);')
    L.append(rf'\draw[otMuted,dashed] ({4 * s:.3f},0) arc[start angle=0,end angle=70,radius={4 * s:.3f}];')
    L.append(rf'\draw[otMuted,dashed] ({5 * s:.3f},0) arc[start angle=180,end angle=110,radius={1 * s:.3f}];')
    L += [node(2 * s, -.75, '$4$ cm', GREEN), node(5.5 * s, -.75, '$1$ cm', GREEN), node(4.5 * s, -.36, 'écart', OR)]  # sous le segment orange, loin des arcs
    L.append(node(3 * s, -1.4, r'$4+1=5<6$ : les arcs ne se coupent pas', GREEN))
    return pic(L)


def q4_4143():
    p = scaled(HOUSE, .65)
    t = scaled([ROOF], .65)[0]
    contour = [p[0], p[1], p[2], t, p[3]]
    L = [line(p[3], p[2], 'otMuted', 'dashed')]
    L += [rf'\draw[{GREEN},line width=1.8pt] ' + '--'.join(xy(q) for q in contour) + '--cycle;']
    for a, b in zip(contour, contour[1:] + contour[:1]):
        L.append(tick(a, b))
    L += labels(p, 'ABCD') + dot(t, 'T', GREEN, dy=.35)
    L.append(node(1.3, -.75, r'contour : $5$ segments de $4$ cm', GREEN))
    L.append(node(1.3, -1.35, r'$4\times5=20$ cm ; $[DC]$ est à l’intérieur', GREEN))
    return pic(L)


def q4_4151():
    s = .55
    p = [(0, 0), (4 * s, 0), (4 * s, 4 * s), (0, 4 * s)]
    O = (2 * s, 2 * s)
    L = poly(p, BLUE) + labels(p, 'ABCD', BLUE)
    L.append(circle(O, 1 * s, GREEN))
    L.append(circle(O, math.hypot(2 * s, 2 * s), OR, 'dashed'))
    L += dot(O, 'O', GREEN, dx=.3, dy=0)
    L.append(node(2 * s, -1.25, 'vert : rayon $1$ cm (demandé)', GREEN))
    L.append(node(2 * s, -1.8, 'orange : cercle passant par $A$, beaucoup trop grand', OR))
    return pic(L)


FIGURES['305_cours_programme'] = c305_programme()
for _k in ('4137', '4138', '4142', '4140', '4154', '4139', '4156', '4153', '4143', '4151'):
    FIGURES['305_q4_' + _k] = globals()['q4_' + _k]()


COURSE=[('directions',directions(True),'Deux perpendiculaires à d par A et P et une parallèle à d passant par P, constructions et codes verts'),('milieu_report',segment(True),'Segment de six centimètres partagé en deux, report au compas de trois centimètres au-delà de B'),('rectangle_etapes',rect_stages(),'Trois étapes du rectangle quatre sur deux : base, perpendiculaires et reports, fermeture et codes'),('triangle_compas',compass(True),'Triangle de côtés six, quatre et cinq centimètres construit avec deux arcs de rayons différents'),('carre_pointe',pointed(True),'Carré incliné sur support pointé, quatre côtés égaux et quatre angles droits codés'),('badge',badge(True),'Carré de quatre centimètres, diagonales, centre O et cercle de rayon un centimètre construits en vert'),('perpendiculaire_equerre',perp_equerre(),'Deux étapes : équerre posée sur d et glissée jusqu’à P, puis perpendiculaire à d tracée par P et codée en vert'),('parallele_regle',parallele_regle(),'Règle fixe perpendiculaire à d, équerre glissée sans tourner depuis d jusqu’à P, parallèle à d tracée en vert par P')]
C={'cours':{'306':{}},'fiches':{'244':{'1':{'fichier':'305_cours_perpendiculaire_equerre.png','alt':'Perpendiculaire à d par P : équerre posée sur d et glissée, puis tracé codé'},'2':{'fichier':'305_cours_parallele_regle.png','alt':'Parallèle à d par P : règle fixe et équerre glissée sans tourner'}}},'exercices':{}}
for k,(key,value,alt) in enumerate(COURSE,1):
 name='305_cours_'+key;FIGURES[name]=value;C['cours']['306'][str(k)]={'fichier':name+'.png','alt':alt}
for eid,key,fn,alt in [(4137,'segment',segment,'Segment AB de six centimètres et report de la moitié au-delà de B'),(4138,'directions',directions,'Droite d oblique, A sur d et P extérieur, constructions perpendiculaires et parallèle'),(4142,'triangle_rectangle',triangle_right,'Construction du triangle rectangle en A avec deux côtés de quatre et trois centimètres'),(4140,'rectangle_quadrille',gridrect,'Rectangle quatre sur deux sur quadrillage de pas un centimètre'),(4154,'carre_pointe',pointed,'Sommets A B D sur papier pointé puis carré incliné ABCD complété et codé'),(4139,'cercles',circles,'Points O A distants de deux virgule cinq centimètres puis deux cercles de même rayon et centres différents'),(4156,'ambiguite',ambiguity,'Deux placements des sommets, du même côté ou de part et autre de la base'),(4153,'triangle_compas',compass,'Base AB de six centimètres puis triangle ABC construit avec arcs de quatre et cinq centimètres'),(4143,'maison',house,'Modèle du carré de quatre centimètres avec toit équilatéral extérieur, puis construction complétée en vert'),(4151,'badge',badge,'Modèle du carré avec diagonales et petit cercle central, puis figure contrôlée en vert')]:
 C['exercices'][str(eid)]={}
 for corr in [False,True]:
  name='305_'+key+('_corrige' if corr else '_enonce');FIGURES[name]=fn(corr)
  C['exercices'][str(eid)]['2' if corr else '1']={'fichier':name+'.png','alt':alt+(' ; corrigé complété en vert' if corr else ' ; données de départ sans résultat ajouté')}
C['cours']['306']['9'] = {'fichier': '305_cours_programme.png', 'alt': 'Segment EF de 5 cm, milieu I et cercle de centre I passant par E et par F'}
for eid, alt in {4137: 'M, B et C alignés : MB = BC = 3 cm, B milieu de MC',
                 4138: 'Deux perpendiculaires à la droite d : elles sont parallèles',
                 4142: 'Triangle ABC rectangle en A, avec C placé au-dessous de la base',
                 4140: 'Carré ABCD de quatre intervalles de côté sur quadrillage',
                 4154: 'Un carré et le même carré tourné : côtés égaux et angles droits conservés',
                 4139: 'Deux cercles de rayon 2,5 cm : le point commun I forme avec O et A un triangle équilatéral',
                 4156: 'Rectangle ABCD : DC mesure 4 cm comme AB',
                 4153: 'Base de 6 cm : arcs de 4 cm et 1 cm, il reste un écart de 1 cm',
                 4143: 'Contour de la maison : cinq segments de 4 cm, 20 cm',
                 4151: 'Carré de 4 cm : cercle de rayon 1 cm en vert, cercle passant par A trop grand en orange'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '305_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance originales écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
