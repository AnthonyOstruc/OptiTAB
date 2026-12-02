# -*- coding: utf-8 -*-
"""Constructions et comparaisons d'angles — figures originales CM2."""
from pathlib import Path
import math,json
FIGURES={}
def node(x,y,t,c='otInk',style=''):
 return rf'\node[text={c}{","+style if style else ""}] at ({x:.4f},{y:.4f}) {{{t}}};'
def polar(x,y,r,a):
 t=math.radians(a);return (round(x+r*math.cos(t),5),round(y+r*math.sin(t),5))
def xy(p):return f'({p[0]},{p[1]})'
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def ray(x,y,r,a,c='otNavy',style=''):
 return rf'\draw[->,{c},line width=1pt{","+style if style else ""}] ({x},{y})--{xy(polar(x,y,r,a))};'
def arc(x,y,r,start,angle,c='otNavy',style=''):
 return rf'\draw[{c},line width=.7pt{","+style if style else ""}] {xy(polar(x,y,r,start))} arc[start angle={start},end angle={start+angle},radius={r}];'
def sector(x,y,r,start,angle,col='otNavy',fill='otSky'):
 return rf'\fill[{fill}] ({x},{y})--{xy(polar(x,y,r,start))} arc[start angle={start},end angle={start+angle},radius={r}]--cycle;'
def angle(x,y,a,start=0,r=1.8,c='otNavy',fill=True,label=None):
 L=[]
 if fill:L.append(sector(x,y,.62,start,a,c,'otGreenDark!10' if c=='otGreenDark' else 'otSky'))
 L += [ray(x,y,r,start,c),ray(x,y,r,start+a,c),arc(x,y,.62,start,a,c)]
 L.append(rf'\fill[{c}] ({x},{y}) circle (1.4pt);')
 if label:
  p=polar(x,y,.98,start+a/2);L.append(node(*p,label,c))
 return L
def rightmark(x,y,start=0,c='otMuted'):
 p=polar(x,y,.23,start);q=polar(x,y,.23,start+90);v=(round(p[0]+q[0]-x,5),round(p[1]+q[1]-y,5))
 return rf'\draw[{c},line width=.7pt] {xy(p)}--{xy(v)}--{xy(q)};'
def named(course=False,corr=False):
 a=55 if course else 65;x=y=0;col='otGreenDark' if corr else 'otNavy'
 L=angle(x,y,a,r=2.6,c=col,label=r'$\widehat{a}$')
 names=['O','M','N'] if course else ['B','A','C']
 points=[(0,0),polar(0,0,1.9,0),polar(0,0,1.9,a)]
 for n,p,off in zip(names,points,[(-.25,-.35),(0,-.4),(-.33,.2)]):
  L.append(rf'\fill[{col}] {xy(p)} circle (1.4pt);')
  L.append(node(p[0]+off[0],p[1]+off[1],f'${n}$',col))
 if corr:L.append(node(1,-1,r'$\widehat{ABC}=\widehat{CBA}=\widehat{a}$','otGreenDark'))
 return tikz(L)

TYPES=[('A',50,20),('B',90,-25),('C',125,-10)]
def types(course=False,corr=False):
 L=[]
 for k,(label,a,start) in enumerate(TYPES):
  x,y=[(0,3.3),(3.2,3.3),(1.6,-.7)][k]
  col='otGreenDark' if corr or course else 'otNavy'
  L+=angle(x,y,a,start,1.55,col)
  L.append(node(x+.55,y+2.15,label))
  if corr or course:
   L.append(ray(x,y,1.35,start+90,'otMuted','dashed'))
   L.append(rightmark(x,y,start))
   L.append(node(x+.55,y-1.25,['Aigu','Droit','Obtus'][k],'otGreenDark'))
 return tikz(L)

def copy(corr=False,course=False):
 a=115 if not course else 110;L=[]
 L+=angle(0,3.9,a,r=1.65)
 L.append(node(.8,6,'Modèle'))
 # La demi-droite de départ tourne : le gabarit doit être déplacé et tourné.
 L.append(ray(4.1,3.9,1.9,-25))
 L.append(node(4.1,3.55,'$O$'))
 L.append(node(4.7,6,'Départ en $O$' if not corr else '1. Poser le calque'))
 if corr:
  L+=angle(4.1,3.9,a,-25,1.65,'otOrange',False)
  p=polar(4.1,3.9,1.35,a-25)
  L.append(rf'\fill[otGreenDark] {xy(p)} circle (1.8pt);')
  L.append(node(p[0]+.38,p[1]+.08,'$P$','otGreenDark'))
  L.append(node(2.5,2,'2. Marquer un point $P$','otGreenDark'))
  L+=angle(2.5,-.8,a,-25,1.85,'otGreenDark')
  L.append(node(2.35,-1.2,'$O$','otGreenDark'))
  L.append(node(2.5,-2.25,'3. Retirer le calque et tracer','otGreenDark'))
 return tikz(L)

def addition(corr=False,course=False):
 a,b=(40,65) if course else (35,70);L=[]
 L+=angle(0,3.5,a,r=1.6,label='$a$')
 L+=angle(3.9,3.5,b,r=1.6,label='$b$')
 L+=[node(.7,5.6,'Premier gabarit'),node(4.5,5.6,'Second gabarit')]
 x,y=1.5,-.2
 if corr or course:
  L.append(sector(x,y,1.8,0,a,fill='otOrange!15'))
  L.append(sector(x,y,1.8,a,b,fill='otGreenDark!12'))
  L += [ray(x,y,2,0,'otGreenDark'),ray(x,y,2,a,'otMuted','dashed'),ray(x,y,2,a+b,'otGreenDark')]
  L += [arc(x,y,.68,0,a,'otGreenDark'),arc(x,y,.68,a,b,'otGreenDark')]
  p=polar(x,y,1.06,a/2);L.append(node(*p,'$a$','otGreenDark'))
  p=polar(x,y,1.1,a+b/2);L.append(node(*p,'$b$','otGreenDark'))
  L.append(node(x-.28,y-.35,'$O$','otGreenDark'))
  L.append(node(2.5,-1.1,'Même sommet ; ouvertures juxtaposées','otGreenDark'))
 else:
  L.append(ray(x,y,2,0));L.append(node(x-.25,y-.35,'$O$'))
  L.append(node(2.5,-1.1,'Somme à construire'))
 return tikz(L)

def paper(x,y,a,r=2.1,c='otNavy',half=False,fold=False):
 end=polar(x,y,r,0);other=polar(x,y,r,a)
 mid=((end[0]+other[0])/2,(end[1]+other[1])/2)
 if half:
  L=[rf'\draw[{c},fill=otOrange!16,line width=1pt] ({x},{y})--{xy(end)}--{xy(mid)}--cycle;']
  L.append(arc(x,y,.55,0,a/2,c))
 else:
  L=[rf'\draw[{c},fill=otSky,line width=1pt] ({x},{y})--{xy(end)}--{xy(other)}--cycle;']
  L.append(arc(x,y,.55,0,a,c))
 if fold:
  L.append(rf'\draw[otGreenDark,dashed,line width=1.1pt] ({x},{y})--{xy(mid)};')
  L.append(arc(x,y,.82,0,a/2,'otGreenDark'))
  L.append(arc(x,y,.82,a/2,a/2,'otGreenDark'))
  for direction in [a/4,3*a/4]:
   p=polar(x,y,.75,direction);q=polar(x,y,.89,direction)
   L.append(rf'\draw[otGreenDark,line width=.8pt] {xy(p)}--{xy(q)};')
 return L

def folding(corr=False,course=False):
 a=90 if course else 120;L=[]
 if not corr and not course:
  L+=paper(0,0,a)
  L.append(node(.5,-.6,'Ouverture à partager'))
 else:
  # D'abord la feuille pliée, puis la feuille dépliée avec le pli et le codage.
  L+=paper(0,3.9,a,half=True,c='otGreenDark')
  L.append(node(1,5.6,'1. Côtés superposés'))
  L+=paper(0,0,a,fold=True,c='otGreenDark')
  L.append(node(1,2.8,'2. Déplier et garder le pli'))
  L.append(node(1,-.65,r'Deux moitiés égales' if not course else r'$90\div2=45^\circ$','otGreenDark'))
 return tikz(L)

def equal(corr=False):
 L=[]
 if corr:
  L+=angle(0,0,110,r=2.15,fill=False)
  L+=angle(0,0,70,r=2.15,c='otGreenDark',fill=False)
  L.append(arc(0,0,1.05,0,110))
  L.append(node(2.1,-.65,'A = B ; C plus ouvert','otGreenDark'))
 else:
  L+=angle(0,0,70,r=2.1)
  L+=angle(5.5,0,70,125,2.4)
  L+=angle(2.4,-4,110,r=1.3)
  L+=[node(.9,2.7,'A'),node(4.7,2.7,'B'),node(3,-1.8,'C')]
 return tikz(L)

def fan(x,y,n,g=20,r=1.65,corr=False,old=0):
 L=[]
 for k in range(n):
  col='otGreenDark' if corr and k>=old else 'otNavy'
  L.append(sector(x,y,r,k*g,g,fill='otGreenDark!15' if col=='otGreenDark' else 'otSky'))
  L.append(arc(x,y,.62,k*g,g,col))
 for k in range(n+1):L.append(ray(x,y,r,k*g,'otGreenDark' if corr and k>old else 'otNavy'))
 return L
def reports(corr=False):
 L=angle(0,4.5,20,r=1.45,label='$G$')
 L.append(node(1,6,'Gabarit commun'))
 L+=fan(0,0,3,corr=corr)
 L+=fan(3.9,0,5,corr=corr,old=3)
 L+=[node(.6,2.5,'A'),node(4.2,2.5,'B')]
 if corr:L.append(node(2.6,-.7,r'$3$ reports ; $5$ reports : $2$ à ajouter','otGreenDark'))
 return tikz(L)

def multiples(corr=False):
 L=angle(0,4.5,35,r=1.7,label='$G$')
 L.append(node(1,6,'Gabarit du motif'))
 if corr:
  L+=fan(0,0,2,35,corr=True)
  L+=fan(4,0,3,35,corr=True)
 else:
  L += [ray(0,0,1.8,0),ray(4,0,1.8,0)]
 L+=[node(.7,-.7,'Double aigu' if corr else 'Double à construire','otGreenDark' if corr else 'otInk'),node(4.5,-.7,'Triple obtus' if corr else 'Triple à construire','otGreenDark' if corr else 'otInk')]
 return tikz(L)

def placements(corr=False):
 L=[]
 for k,(x,y) in enumerate([(0,3.8),(4,3.8),(2,0)]):
  L+=angle(x,y,60,r=1.7,fill=False)
  dx,dy,start=(0,0,0) if corr or k==2 else ((.35,.22,0) if k==0 else (0,0,25))
  col='otGreenDark' if corr else 'otOrange'
  L+=angle(x+dx,y+dy,60,start,1.55,col,False)
  L.append(node(x+.7,y+2.3,(['1. Déplacer','2. Tourner','3. Retourner'][k] if corr else f'Essai {k+1}')))
 if corr:L.append(node(2.5,-.75,'Sommets et deux côtés superposés','otGreenDark'))
 return tikz(L)

def synthesis(corr=False):
 L=[]
 if not corr:
  L+=paper(0,0,90,r=2.5)
  L.append(rightmark(0,0,c='otNavy'))
  L.append(node(1.3,3.1,'Coin de feuille rectangulaire'))
  L.append(node(1.3,-.6,r'Angle droit : $90^\circ$'))
 else:
  L+=paper(0,3.8,90,r=2.2,half=True,c='otGreenDark')
  L.append(node(1.1,5.5,r'1. Plier : $45^\circ$'))
  x,y=1,0
  L.append(sector(x,y,1.8,0,90,fill='otSky'))
  L.append(sector(x,y,1.8,90,45,fill='otGreenDark!15'))
  L += [ray(x,y,2.1,0,'otGreenDark'),ray(x,y,2.1,90,'otMuted','dashed'),ray(x,y,2.1,135,'otGreenDark')]
  L.append(rightmark(x,y,c='otGreenDark'))
  L.append(node(2,1,r'$90^\circ$','otGreenDark'))
  p=polar(x,y,1.4,112.5);L.append(node(*p,r'$45^\circ$','otGreenDark'))
  L.append(node(1.3,2.8,'2. Reporter à la suite'))
  L.append(node(1.3,-.7,r'$90+45=135^\circ$ : angle obtus','otGreenDark'))
 return tikz(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'
VE = 'otGreenDark'


def q4_4095():
    A, B, C = (0, 0), (4.2, 0), (1.4, 2.8)
    L = [rf'\draw[otNavy,line width=1pt,fill=otSky] {xy(A)}--{xy(B)}--{xy(C)}--cycle;']
    for P, start, ang, lab, pos in [(A, 0, math.degrees(math.atan2(2.8, 1.4)), r'$\widehat{BAC}$', (-.55, .45)),
                                    (B, 180 - math.degrees(math.atan2(2.8, 2.8)), math.degrees(math.atan2(2.8, 2.8)), r'$\widehat{ABC}$', (4.95, .45)),
                                    (C, 180 + math.degrees(math.atan2(2.8, 1.4)), 180 - math.degrees(math.atan2(2.8, 1.4)) - math.degrees(math.atan2(2.8, 2.8)), r'$\widehat{ACB}$', (1.4, 3.65))]:
        L.append(sector(P[0], P[1], .5, round(start, 3), round(ang, 3), VE, 'otGreenDark!15'))
        L.append(arc(P[0], P[1], .5, round(start, 3), round(ang, 3), VE))
        L.append(node(pos[0], pos[1], lab, VE))
    L += [node(-.3, -.3, '$A$'), node(4.5, -.3, '$B$'), node(1.4, 3.1, '$C$')]
    L.append(node(2.1, -.85, 'la lettre du sommet au milieu', VE))
    return tikz(L)


def q4_4096():
    L = angle(0, 0, 90, r=1.6, c=VE, fill=True)
    L.append(rightmark(0, 0, c=VE))
    L.append(node(.8, -.5, 'coin d’une feuille : droit', VE))
    L += angle(4.2, 0, 25, r=1.9, c=VE, fill=True)
    L.append(node(5.1, -.5, 'pointe d’un crayon : aigu', VE))
    return tikz(L)


def q4_4098():
    L = angle(0, 0, 50, r=1.1, c='otNavy', label='$A$')
    L += angle(2.4, 0, 50, r=2.4, c=VE, label='$D$')
    L.append(node(2.9, -.55, 'même ouverture : A et D sont égaux', VE))
    L.append(node(2.9, -1.1, 'les côtés plus longs ne changent pas l’angle', 'otNavy'))
    return tikz(L)


def q4_4104():
    L = fan(0, 0, 8, 20, r=2.2, corr=True, old=3)
    L += [node(*polar(0, 0, 2.6, 30), r'$A$ : $3$', 'otNavy'), node(*polar(0, 0, 2.65, 110), r'$B$ : $5$', VE)]
    L.append(node(.4, -.55, r'$3+5=8$ reports de $G$', VE))
    return tikz(L)


def q4_4105():
    L = angle(0, 0, 125, r=2.2, c='otNavy', fill=True)
    L.append(rf'\draw[{OR},line width=1pt,dashed] (0,0)--(0,1.9);')
    L.append(rightmark(0, 0, c=OR))
    L.append(node(.55, 2.05, 'coin de l’équerre', OR))
    L.append(node(.1, -.55, 'le côté passe au-delà de l’équerre : obtus', VE))
    return tikz(L)


def somme_ordre(x, a, b, ca, cb, la, lb):
    L = [sector(x, 0, 1.8, 0, a, fill=ca), sector(x, 0, 1.8, a, b, fill=cb)]
    L += [ray(x, 0, 2.05, 0, VE), ray(x, 0, 2.05, a, 'otMuted', 'dashed'), ray(x, 0, 2.05, a + b, VE)]
    L += [node(*polar(x, 0, 1.15, a / 2), la, 'otNavy'), node(*polar(x, 0, 1.15, a + b / 2), lb, 'otNavy')]
    return L


def q4_4106():
    L = somme_ordre(0, 35, 70, 'otOrange!20', 'otGreenDark!15', '$a$', '$b$')
    L += somme_ordre(4.4, 70, 35, 'otGreenDark!15', 'otOrange!20', '$b$', '$a$')
    L += [node(.6, -.5, '$a$ puis $b$', 'otNavy'), node(5.0, -.5, '$b$ puis $a$', 'otNavy')]
    L.append(node(2.8, -1.1, 'même ouverture totale : la somme ne change pas', VE))
    return tikz(L)


def q4_4107():
    a = 120
    L = [sector(0, 0, 2.2, 0, a / 4, fill='otGreenDark!20')]
    L += [ray(0, 0, 2.4, 0, 'otNavy'), ray(0, 0, 2.4, a, 'otNavy')]
    for k in (1, 2, 3):
        L.append(rf'\draw[{VE},dashed,line width=.9pt] (0,0)--{xy(polar(0, 0, 2.2, k * a / 4))};')
    for k in range(4):
        L.append(arc(0, 0, .7 + .0 * k, k * a / 4, a / 4, VE))
    L.append(node(*polar(0, 0, 1.35, a / 8), r'$\frac14$', VE))
    L.append(node(.3, -.5, 'deux pliages : quatre parts égales, le quart', VE))
    return tikz(L)


def q4_4108():
    L = angle(0, 3.2, 35, r=1.5, label='$G$')
    L += fan(3.0, 0, 3, 35, r=1.9, corr=True, old=2)
    L.append(node(3.6, -.55, r'double ($2$ reports) $+$ $G$ : $3$ reports, le triple', VE))
    return tikz(L)


def q4_4112():
    L = [sector(0, 0, .62, 0, 55, fill='otGreenDark!12')]
    L += [ray(0, 0, 1.3, 0, 'otNavy'), ray(0, 0, 1.3, 55, 'otNavy'), arc(0, 0, .62, 0, 55, VE)]
    for a in (0, 55):
        p, q = polar(0, 0, 1.4, a), polar(0, 0, 3.0, a)
        L.append(rf'\draw[{VE},dashed,line width=1pt] {xy(p)}--{xy(q)};')
    L.append(node(1.5, -.5, 'côtés prolongés : même écart, même angle', VE))
    return tikz(L)


def q4_4114():
    L = [sector(0, 0, 1.8, 0, 45, fill='otGreenDark!15'), sector(0, 0, 1.8, 45, 45, fill='otOrange!18')]
    L += [ray(0, 0, 2.1, 0, VE), ray(0, 0, 2.1, 45, 'otMuted', 'dashed'), ray(0, 0, 2.1, 90, VE), rightmark(0, 0, c=VE)]
    L += [node(*polar(0, 0, 1.25, 22.5), r'$45^\circ$', VE), node(*polar(0, 0, 1.25, 67.5), r'$45^\circ$', VE)]
    L.append(node(1.1, -.5, r'$45+45=90^\circ$ : un angle droit', VE))
    return tikz(L)


for _k in ('4095', '4096', '4098', '4104', '4105', '4106', '4107', '4108', '4112', '4114'):
    FIGURES['303_q4_' + _k] = globals()['q4_' + _k]()


FIGURES['303_cours_nommer']=named(True)
FIGURES['303_cours_types']=types(True)
FIGURES['303_cours_reproduire']=copy(True,True)
FIGURES['303_cours_somme']=addition(True,True)
FIGURES['303_cours_pliage']=folding(True,True)
for key,fun in [('nommer',lambda c:named(False,c)),('types',lambda c:types(False,c)),('ouverture',equal),('reports',reports),('reproduire',copy),('somme',addition),('pliage',folding),('motif',multiples),('placement',placements),('enseigne',synthesis)]:
 for c in [False,True]:FIGURES['303_'+key+('_corrige' if c else '_enonce')]=fun(c)
C={'cours':{'304':{}},'fiches':{'242':{'1':{'fichier':'303_cours_types.png','alt':'Angles aigu, droit et obtus comparés au coin d’une équerre'},'2':{'fichier':'303_cours_somme.png','alt':'Deux gabarits a et b reportés côte à côte au même sommet O'}}},'exercices':{}}
def put(cat,eid,names,alts):C[cat][str(eid)]={str(i):{'fichier':n+'.png','alt':a} for i,(n,a) in enumerate(zip(names,alts),1)}
put('cours',304,['303_cours_nommer','303_cours_types','303_cours_reproduire','303_cours_somme','303_cours_pliage'],[
 'Angle MON, points M et N sur les deux côtés issus de O, lettre a repérant l’ouverture',
 'Angles aigu, droit et obtus dans des orientations différentes, coin droit en pointillé pour comparer',
 'Reproduction au calque en trois étapes : aligner, marquer un point puis tracer le second côté en vert',
 'Deux gabarits juxtaposés au même sommet, côté commun intérieur et côtés extérieurs verts',
 'Coin droit plié puis déplié, pli partageant l’ouverture en deux moitiés égales de quarante-cinq degrés'])
for eid,key,a,b in [
 (4095,'nommer','Arc marqué a entre les côtés passant par A et C, point B à leur origine commune, flèches des demi-droites','Sommet B et côtés repérés en vert, noms ABC, CBA et a pour la même ouverture'),
 (4096,'types','Trois ouvertures A, B et C en orientations différentes, sans classification ni mesures','Angles A aigu, B droit et C obtus, comparaison au coin droit en pointillé et résultats verts'),
 (4098,'ouverture','Trois angles A, B et C avec orientations et longueurs des traits différentes, sans égalité annoncée','Superposition de A et B en vert et de C en bleu : même sommet et même côté de départ, C plus ouvert'),
 (4104,'reports','Gabarit G et secteurs de deux angles A et B, reports identiques à compter sans nombres fournis','Trois reports pour A et cinq pour B, deux reports supplémentaires repérés en vert'),
 (4105,'reproduire','Angle obtus modèle et demi-droite de départ en O, second côté à construire','Modèle, calque aligné et point P puis tracé final vert après retrait du calque'),
 (4106,'somme','Gabarits a et b différents, demi-droite de départ en O pour construire la somme','Deux gabarits juxtaposés en O, côté commun pointillé et ouverture totale obtuse délimitée en vert'),
 (4107,'pliage','Ouverture obtuse tracée sur une feuille, sans pli ni partage déjà dessiné','Feuille pliée côtés superposés, puis dépliée : pli et marques égales repérés en vert'),
 (4108,'motif','Petit gabarit G et deux demi-droites de départ pour construire le double et le triple','Deux reports du gabarit formant un angle aigu et trois reports formant un obtus, résultats verts'),
 (4112,'placement','Trois essais de placement du même gabarit orange sur une ouverture bleue, sommets et directions à contrôler','Déplacement, rotation et retournement conduisant à des sommets et des côtés superposés en vert'),
 (4114,'enseigne','Coin de feuille rectangulaire et angle droit connu de quatre-vingt-dix degrés, sans pli ni somme','Pliage pour obtenir quarante-cinq degrés puis report à la suite du droit, somme cent trente-cinq degrés en vert')]:put('exercices',eid,['303_'+key+'_enonce','303_'+key+'_corrige'],[a,b])
for eid, alt in {4095: 'Triangle ABC : angles BAC, ABC et ACB marqués en vert',
                 4096: 'Un angle droit, coin d’une feuille, et un angle aigu, pointe d’un crayon',
                 4098: 'Angles A et D de même ouverture, côtés courts et côtés longs',
                 4104: 'Éventail de huit reports de G : trois pour A, cinq pour B',
                 4105: 'Angle obtus : son second côté dépasse le coin de l’équerre en pointillé',
                 4106: 'a puis b, et b puis a : même ouverture totale',
                 4107: 'Angle partagé en quatre parts égales par deux pliages : un quart en vert',
                 4108: 'Gabarit G et trois reports : le triple de G',
                 4112: 'Angle dont les côtés sont prolongés en pointillé : l’angle ne change pas',
                 4114: 'Deux angles de 45 degrés réunis : un angle droit'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '303_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
