# -*- coding: utf-8 -*-
"""Symétries exactes sur quadrillage, figures originales en TikZ."""
from pathlib import Path
import math,json
FIGURES={};S=.5;BLUE='otNavy';GREEN='otGreenDark'
def xy(p):return f'({p[0]:.6f},{p[1]:.6f})'
def sc(p):return (p[0]*S,p[1]*S)
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(a,b,c=BLUE,style=''):return rf'\draw[{c},line width=1pt{","+style if style else ""}] {xy(a)}--{xy(b)};'
def point(p,n,c=BLUE,dx=-.23,dy=.22):
 p=sc(p);return [rf'\fill[{c}] {xy(p)} circle (1.6pt);',node(p[0]+dx,p[1]+dy,f'${n}$',c)]
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def polygon(p,c=BLUE,style=''):
 return rf'\draw[draw={c},fill={c}!10,line width=1pt{","+style if style else ""}] '+'--'.join(xy(sc(q)) for q in p)+'--cycle;'
def grid(w,h,axis):
 L=[rf'\draw[otRule,line width=.3pt,step={S}] (0,0) grid ({w*S},{h*S});']
 if axis[0]=='v':a=(axis[1],0);b=(axis[1],h);title='Axe vertical'
 elif axis[0]=='h':a=(0,axis[1]);b=(w,axis[1]);title='Axe horizontal'
 elif axis[0]=='up':a=(0,0);b=(w,w);title='Diagonale montante'
 else:a=(0,axis[1]);b=(axis[1],0);title='Diagonale descendante'
 L+=[line(sc(a),sc(b),'otOrange','line width=1.3pt'),node(w*S/2,h*S+.55,title,'otInk')]
 return L
def reflect(p,axis):
 x,y=p;kind,k=axis
 if kind=='v':return (2*k-x,y)
 if kind=='h':return (x,2*k-y)
 if kind=='up':return (y,x)
 return (k-y,k-x)
VERTICAL={'A':(2,4),'B':(1,1),'M':(4,2)};VAX=('v',4)
def vertical(corr=False):
 L=grid(8,6,VAX)
 for n,p in VERTICAL.items():L+=point(p,n)
 if corr:
  for n in ['A','B']:
   p=VERTICAL[n];q=reflect(p,VAX);L.append(line(sc(p),sc(q),'otMuted','dashed'));L+=point(q,n+"'",GREEN,dx=.28)
  L.append(node(2,-.65,'M reste en place',GREEN))
 return pic(L)

FLAG={'S':(2,5),'T':(2,7),'U':(5,7),'V':(2,6)};HAX=('h',4)
def flag(corr=False):
 L=grid(8,8,HAX);L += [polygon([FLAG[n] for n in 'TUV']),line(sc(FLAG['S']),sc(FLAG['T']))]
 for n,p in FLAG.items():L+=point(p,n,dx=.28 if n=='U' else -.28,dy=.23 if n in 'TU' else 0)
 if corr:
  q={n:reflect(p,HAX) for n,p in FLAG.items()};L += [polygon([q[n] for n in 'TUV'],GREEN),line(sc(q['S']),sc(q['T']),GREEN)]
  for n,p in q.items():L+=point(p,n+"'",GREEN,dx=.28 if n=='U' else -.28,dy=-.23 if n in 'TU' else 0)
 return pic(L)

UP_POINTS={'O':(1,1),'A':(4,2),'M':(3,3)};UPAX=('up',0)
def diagonal(corr=False):
 L=grid(6,6,UPAX)
 for n,p in UP_POINTS.items():
  dx,dy={'O':(.28,-.22),'A':(.25,-.25),'M':(.4,.15)}[n];L+=point(p,n,dx=dx,dy=dy)
 if corr:
  p=UP_POINTS['A'];q=reflect(p,UPAX);L.append(line(sc(p),sc(q),'otMuted','dashed'));L+=point(q,"A'",GREEN,dx=-.3,dy=.22)
  L += [line(sc(UP_POINTS['O']),sc((4,1)),'otMuted','dotted'),line(sc((4,1)),sc(p),'otMuted','dotted'),line(sc(UP_POINTS['O']),sc((1,4)),GREEN,'dotted'),line(sc((1,4)),sc(q),GREEN,'dotted'),node(1.5,-.7,'Depuis O : 3 en haut, 1 à droite',GREEN)]
 return pic(L)

DOWN_POINTS={'A':(1,2),'B':(3,2),'O':(3,3)};DOWNAX=('down',6)
def down_segment(corr=False):
 L=grid(6,6,DOWNAX)+[line(sc(DOWN_POINTS['A']),sc(DOWN_POINTS['B']))]
 for n,p in DOWN_POINTS.items():L+=point(p,n,dx=.3 if n=='B' else -.28,dy=-.22)
 if corr:
  a=reflect(DOWN_POINTS['A'],DOWNAX);b=reflect(DOWN_POINTS['B'],DOWNAX);L += [line(sc(a),sc(b),GREEN)]+point(a,"A'",GREEN,dx=.3,dy=.22)+point(b,"B'",GREEN,dx=.3,dy=-.22)
  L.append(node(1.5,-.7,'Même longueur : 2 intervalles',GREEN))
 return pic(L)

TRIANGLE={'A':(1,1),'B':(4,1),'C':(2,4)};TRIAX=('v',5)
def triangle(corr=False):
 L=grid(10,6,TRIAX)+[polygon(list(TRIANGLE.values()))]
 for n,p in TRIANGLE.items():L+=point(p,n,dx=.25 if n=='B' else -.25,dy=.22 if n=='C' else -.22)
 if corr:
  q={n:reflect(p,TRIAX) for n,p in TRIANGLE.items()};L.append(polygon(list(q.values()),GREEN))
  for n,p in q.items():L+=point(p,n+"'",GREEN,dx=-.25 if n=='B' else .25,dy=.22 if n=='C' else -.22)
  L.append(node(2.5,-.7,'A’B’ : 3 intervalles ; mêmes angles',GREEN))
 return pic(L)

def axes(corr=False):
 L=[];sq=[(0,0),(2,0),(2,2),(0,2)];rect=[(4.2,0),(7.2,0),(7.2,1.5),(4.2,1.5)];tri=[(0,-4.8),(2.4,-4.8),(1.2,-4.8+1.2*math.sqrt(3))];centre=(5.7,-3.8)
 for p in [sq,rect,tri]:
  L += [line(a,b) for a,b in zip(p,p[1:]+p[:1])]
 L.append(rf'\draw[{BLUE},line width=1pt] {xy(centre)} circle (1.05);')
 for x,y,t in [(1,2.7,'Carré'),(5.7,2.7,r'\shortstack{Rectangle\\non carré}'),(1.2,-1.7,r'\shortstack{Triangle\\équilatéral}'),(5.7,-1.7,'Cercle')]:L.append(node(x,y,t))
 if corr:
  for a,b in [((-.2,1),(2.2,1)),((1,-.2),(1,2.2)),((-.1,-.1),(2.1,2.1)),((-.1,2.1),(2.1,-.1)),((4,.75),(7.4,.75)),((5.7,-.2),(5.7,1.7))]:L.append(line(a,b,GREEN,'dashed'))
  for i,p in enumerate(tri):
   a=tri[(i+1)%3];b=tri[(i+2)%3];mid=((a[0]+b[0])/2,(a[1]+b[1])/2);L.append(line(p,mid,GREEN,'dashed'))
  for angle in [0,55,110]:
   u=(1.2*math.cos(math.radians(angle)),1.2*math.sin(math.radians(angle)));L.append(line((centre[0]-u[0],centre[1]-u[1]),(centre[0]+u[0],centre[1]+u[1]),GREEN,'dashed'))
  for x,y,t in [(1,-.7,'4 axes'),(5.7,-.7,'2 axes'),(1.2,-5.5,'3 axes'),(5.7,-5.5,'Une infinité')]:L.append(node(x,y,t,GREEN))
 return pic(L).replace(r'\begin{tikzpicture}',r'\begin{tikzpicture}[scale=.8]')

GLIDE_ORIGINAL=[(1,1),(1,4),(3,2)];GLIDE_BAD=[(5,1),(5,4),(7,2)];GLIDEAX=('v',4)
def glide(corr=False):
 L=grid(8,6,GLIDEAX)+[polygon(GLIDE_ORIGINAL)]+point((3,2),'P',dx=-.32,dy=.12)
 if corr:
  q=[reflect(p,GLIDEAX) for p in GLIDE_ORIGINAL];L += [polygon(q,GREEN)]+point((5,2),"P'",GREEN,dx=-.3,dy=0)
  L.append(node(2,-.7,'P et P’ : 1 intervalle de l’axe',GREEN))
 else:
  L += [polygon(GLIDE_BAD,'otMuted','dashed')]+point((7,2),'R','otMuted',dx=.3,dy=0)
 return pic(L)

INVERSE={'A':(2,1),'B':(5,1),'C':(4,3),'D':(2,3)}
def inverse(corr=False):
 L=grid(8,8,HAX)+[polygon(list(INVERSE.values()))]
 for n,p in INVERSE.items():L+=point(p,n+"'",dx=-.26 if n in 'AD' else .26,dy=-.22 if n in 'AB' else .22)
 if corr:
  q={n:reflect(p,HAX) for n,p in INVERSE.items()};L.append(polygon(list(q.values()),GREEN))
  for n,p in q.items():L+=point(p,n,GREEN,dx=-.26 if n in 'AD' else .26,dy=.22 if n in 'AB' else -.22)
 return pic(L)

LOGO={(3,0),(4,0),(4,1),(4,2)};MOTIF={(5,5),(6,5),(6,6)}
def cell(p,c=BLUE):
 x,y=p;return polygon([(x,y),(x+1,y),(x+1,y+1),(x,y+1)],c)
def reflect_cell(p,axis):
 x,y=p;k=axis[1]
 if axis[0]=='v':return (2*k-x-1,y)
 if axis[0]=='h':return (x,2*k-y-1)
 if axis[0]=='up':return (y,x)
 return (k-y-1,k-x-1)
def logo(corr=False):
 L=grid(6,6,UPAX)+[cell(p) for p in sorted(LOGO)]
 if corr:
  L += [cell(reflect_cell(p,UPAX),GREEN) for p in sorted(LOGO)]
  L.append(node(1.5,-.7,'4 cases ajoutées ; 8 cases au total',GREEN))
 return pic(L)
def two_axes(corr=False):
 L=grid(8,8,VAX)+[line(sc((0,4)),sc((8,4)),'otOrange','line width=1.3pt')]+[cell(p) for p in sorted(MOTIF)]
 L[2]=node(2,4.55,'Deux axes de symétrie','otInk')
 if corr:
  top=MOTIF|{reflect_cell(p,VAX) for p in MOTIF};allcells=top|{reflect_cell(p,HAX) for p in top}
  L += [cell(p,GREEN) for p in sorted(allcells-MOTIF)]+[node(2,-.7,'3 cases dans chaque partie : 12 au total',GREEN)]
 return pic(L)

def compter():
 ax=('v',4);L=grid(8,5,ax)
 for n,p,dy in [('A',(1,3),.22),('B',(2,1),-.25)]:
  q=reflect(p,ax);k=abs(4-p[0])
  L += [rf'\draw[otMuted,line width=.8pt,<->] {xy(sc(p))}--{xy(sc((4,p[1])))};',rf'\draw[otGreenDark,line width=.8pt,<->] {xy(sc((4,p[1])))}--{xy(sc(q))};']
  L += [node(sc(((p[0]+4)/2,p[1]))[0],sc(p)[1]+.22,f'${k}$','otMuted'),node(sc(((q[0]+4)/2,p[1]))[0],sc(p)[1]+.22,f'${k}$',GREEN)]
  L += point(p,n,dx=-.25,dy=dy)+point(q,n+"'",GREEN,dx=.3,dy=dy)
 L.append(node(2,-.65,'Même ligne, même nombre d’intervalles',GREEN))
 return pic(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def c306_maison():
    ax = ('v', 4)
    moitie = [(4, 0), (1, 0), (1, 3), (4, 5)]
    L = grid(8, 6, ax)
    L.append(rf'\draw[{BLUE},line width=1.1pt] ' + '--'.join(xy(sc(p)) for p in moitie) + ';')
    image = [reflect(p, ax) for p in moitie]
    L.append(rf'\draw[{GREEN},line width=1.1pt] ' + '--'.join(xy(sc(p)) for p in image) + ';')
    L += point((1, 3), 'P', dx=-.28, dy=.1) + point(reflect((1, 3), ax), "P'", GREEN, dx=.32, dy=.1)
    L.append(line(sc((1, 3)), sc(reflect((1, 3), ax)), 'otMuted', 'dashed'))
    L.append(node(2, -.65, 'chaque sommet : même ligne, même distance', GREEN))
    return pic(L)


def q4_4158():
    ax = ('v', 5)
    L = grid(10, 3, ax)
    E, E2 = (10, 1), (0, 1)
    L += [rf'\draw[otMuted,line width=.8pt,<->] {xy(sc(E))}--{xy(sc((5, 1)))};', rf'\draw[{GREEN},line width=.8pt,<->] {xy(sc((5, 1)))}--{xy(sc(E2))};']
    L += [node(sc((7.5, 1))[0], sc(E)[1] + .25, '$5$', 'otMuted'), node(sc((2.5, 1))[0], sc(E)[1] + .25, '$5$', GREEN)]
    L += point(E, 'E', dx=.3, dy=0) + point(E2, "E'", GREEN, dx=-.32, dy=0)
    L.append(node(2.5, -.6, r'$5+5=10$ intervalles entre $E$ et $E^\prime$', GREEN))
    return pic(L)


def q4_4159():
    L = grid(6, 8, HAX)
    S_, T_ = FLAG['S'], FLAG['T']
    S2, T2 = reflect(S_, HAX), reflect(T_, HAX)
    L += [line(sc(S_), sc(T_), BLUE, 'line width=1.6pt'), line(sc(S2), sc(T2), GREEN, 'line width=1.6pt')]
    L += point(S_, 'S', dx=-.28, dy=0) + point(T_, 'T', dx=-.28, dy=0) + point(S2, "S'", GREEN, dx=-.3, dy=0) + point(T2, "T'", GREEN, dx=-.3, dy=0)
    L.append(node(sc((4, 6))[0] + .3, sc((4, 6))[1], '$ST=2$', BLUE))
    L.append(node(sc((4, 2))[0] + .3, sc((4, 2))[1], r"$S'T'=2$", GREEN))
    L.append(node(1.5, -.6, 'même longueur : deux intervalles', GREEN))
    return pic(L)


def q4_4160():
    L = grid(6, 6, UPAX)
    O, B = (1, 1), (3, 3)
    L += [line(sc(O), sc((3, 1)), 'otMuted', 'dotted'), line(sc((3, 1)), sc(B), 'otMuted', 'dotted')]
    L += [line(sc(O), sc((1, 3)), GREEN, 'dotted'), line(sc((1, 3)), sc(B), GREEN, 'dotted')]
    L += point(O, 'O', dx=.3, dy=-.2) + point(B, 'B', GREEN, dx=.35, dy=-.15)
    L.append(node(1.5, -.6, 'les deux trajets arrivent en $B$ : $B$ ne bouge pas', GREEN))
    return pic(L)


def q4_4161():
    L = grid(6, 6, DOWNAX)
    O, E = (3, 3), (4, 3)
    E2 = reflect(E, DOWNAX)
    L.append(line(sc(E), sc(E2), 'otMuted', 'dashed'))
    L += point(O, 'O', dx=-.3, dy=.15) + point(E, 'E', dx=.3, dy=.15) + point(E2, "E'", GREEN, dx=.32, dy=-.15)
    L.append(node(1.5, -.6, "droite devient bas : $E'$ un intervalle sous $O$", GREEN))
    return pic(L)


def q4_4172():
    L = grid(10, 6, TRIAX)
    B, Cc = TRIANGLE['B'], TRIANGLE['C']
    B2, C2 = reflect(B, TRIAX), reflect(Cc, TRIAX)
    L.append(polygon(list(TRIANGLE.values()), BLUE))
    L.append(polygon([reflect(p, TRIAX) for p in TRIANGLE.values()], GREEN))
    L += [line(sc(B), sc(Cc), BLUE, 'line width=2pt'), line(sc(B2), sc(C2), GREEN, 'line width=2pt')]
    L += point(B, 'B', dx=.25, dy=-.22) + point(Cc, 'C', dx=-.25, dy=.22) + point(B2, "B'", GREEN, dx=-.3, dy=-.22) + point(C2, "C'", GREEN, dx=.3, dy=.22)
    L.append(node(2.5, -.6, "$[BC]$ et $[B'C']$ se superposent : même longueur", GREEN))
    return pic(L)


def q4_4162():
    A, B, Cc, Dd = (0, 1.2), (1.6, 0), (3.2, 1.2), (1.6, 2.4)
    L = [rf'\draw[{BLUE},fill=otSky,line width=1pt] {xy(A)}--{xy(B)}--{xy(Cc)}--{xy(Dd)}--cycle;']
    L += [line((-.3, 1.2), (3.5, 1.2), GREEN, 'dashed'), line((1.6, -.3), (1.6, 2.7), GREEN, 'dashed')]
    L.append(node(1.6, -.75, 'les deux diagonales sont des axes', GREEN))
    L.append(node(1.6, -1.3, 'pas les droites par les milieux des côtés', BLUE))
    return pic(L)


def q4_4177():
    L = grid(8, 6, GLIDEAX) + [polygon(GLIDE_ORIGINAL)]
    L.append(polygon([reflect(p, GLIDEAX) for p in GLIDE_ORIGINAL], GREEN))
    L.append(polygon([(x, y) for x, y in GLIDE_BAD], 'otMuted', 'dashed'))
    L.append(node(2, -.6, 'même aire ; seul le triangle vert est le symétrique', GREEN))
    L.append(node(2, -1.15, 'la copie glissée (pointillés) n’est pas retournée', 'otMuted'))
    return pic(L)


def q4_4175():
    L = grid(8, 8, HAX) + [polygon(list(INVERSE.values()))]
    q = {n: reflect(p, HAX) for n, p in INVERSE.items()}
    L.append(polygon(list(q.values()), GREEN))
    L += [line(sc(q['A']), sc(q['B']), GREEN, 'line width=2pt'), line(sc(q['C']), sc(q['D']), GREEN, 'line width=2pt')]
    for n in 'ABCD':
        L += point(q[n], n, GREEN, dx=-.26 if n in 'AD' else .26, dy=.22 if n in 'AB' else -.22)
    L.append(node(2, -.6, '$AB=3$ intervalles ; $CD=2$ intervalles', GREEN))
    return pic(L)


def q4_4174():
    six = [(3, 0), (4, 0), (5, 0), (4, 1), (5, 1), (5, 2)]
    L = grid(6, 6, UPAX) + [cell(p) for p in six] + [cell(reflect_cell(p, UPAX), GREEN) for p in six]
    L.append(node(1.5, -.6, r'$6$ cases ajoutées : $6+6=12$ cm$^2$', GREEN))
    return pic(L)


def q4_4178():
    top = MOTIF | {reflect_cell(p, VAX) for p in MOTIF}
    tout = top | {reflect_cell(p, HAX) for p in top}
    L = grid(8, 8, VAX) + [line(sc((0, 4)), sc((8, 4)), 'otOrange', 'line width=1.3pt')]
    L[2] = node(2, 4.55, 'Quatre parties identiques', 'otInk')
    L += [cell(p) for p in sorted(MOTIF)] + [cell(p, GREEN) for p in sorted(tout - MOTIF)]
    L.append(node(2, -.6, r'$3$ cases bleues sur $12$ : $\frac{3}{12}$, un quart', GREEN))
    return pic(L)


FIGURES['306_cours_maison'] = c306_maison()
for _k in ('4158', '4159', '4160', '4161', '4172', '4162', '4177', '4175', '4174', '4178'):
    FIGURES['306_q4_' + _k] = globals()['q4_' + _k]()


C={'cours':{'307':{}},'fiches':{'245':{'1':{'fichier':'306_cours_compter.png','alt':'Compter les intervalles jusqu’à l’axe puis reporter le même nombre de l’autre côté, sur la même ligne'},'2':{'fichier':'306_cours_axes.png','alt':'Axes de symétrie du carré, du rectangle non carré, du triangle équilatéral et du cercle'}}},'exercices':{}}
for k,(key,fn,alt) in enumerate([('vertical',vertical,'Points A B et leurs images de part et d’autre d’un axe vertical, point M fixe sur l’axe'),('horizontal',flag,'Drapeau triangulaire et mât retournés de part et d’autre d’un axe horizontal'),('diagonale_montante',diagonal,'Axe diagonal montant, trajets depuis O échangés et A prime construit en vert, M fixe'),('diagonale_descendante',down_segment,'Segment horizontal et son image verticale par une diagonale descendante, longueur deux intervalles'),('triangle',triangle,'Triangle bleu et triangle image vert, longueurs et angles conservés'),('axes',axes,'Quatre axes du carré, deux du rectangle non carré, trois du triangle équilatéral et exemples de droites par le centre du cercle'),('compter',lambda c=True:compter(),'Axe vertical : A à trois intervalles et B à deux intervalles de l’axe, images A prime et B prime aux mêmes distances sur les mêmes lignes')],1):
 name='306_cours_'+key;FIGURES[name]=fn(True);C['cours']['307'][str(k)]={'fichier':name+'.png','alt':alt}
for eid,key,fn,alt in [(4158,'points_vertical',vertical,'Points A B M sur quadrillage et axe vertical ; images construites à égales distances'),(4159,'drapeau_horizontal',flag,'Drapeau de sommets S T U V et axe horizontal ; images sur les mêmes colonnes'),(4160,'points_diagonale',diagonal,'Points O A M et axe diagonal montant ; échanges des trajets depuis O'),(4161,'segment_descendant',down_segment,'Segment AB et point O devant une diagonale descendante ; segment image vertical'),(4172,'triangle_vertical',triangle,'Triangle ABC à gauche d’un axe vertical ; triangle image à droite aux mêmes distances'),(4162,'axes_figures',axes,'Carré rectangle non carré triangle équilatéral cercle ; recherche de tous les axes'),(4177,'erreur_glissement',glide,'Triangle bleu et proposition simplement décalée à comparer au véritable retournement'),(4175,'reconstruction',inverse,'Quadrilatère A prime B prime C prime D prime connu sous un axe horizontal, reconstruction au-dessus'),(4174,'logo',logo,'Quatre cases bleues devant une diagonale montante ; quatre cases images à ajouter'),(4178,'deux_axes',two_axes,'Trois cases bleues dans une partie et deux axes perpendiculaires ; motif complet de douze cases')]:
 C['exercices'][str(eid)]={}
 for corr in [False,True]:
  name='306_'+key+('_corrige' if corr else '_enonce');FIGURES[name]=fn(corr);C['exercices'][str(eid)]['2' if corr else '1']={'fichier':name+'.png','alt':alt+(' ; corrigé complété en vert' if corr else ' ; données de départ sans construction de la réponse')}
C['cours']['307']['8'] = {'fichier': '306_cours_maison.png', 'alt': 'Moitié gauche d’une maison et son image par un axe vertical : la maison complète'}
for eid, alt in {4158: 'E à cinq intervalles à droite de l’axe, E prime à cinq intervalles à gauche : dix en tout',
                 4159: 'Mât ST et son image S prime T prime : deux intervalles chacun',
                 4160: 'Deux trajets depuis O, deux à droite puis deux en haut et l’inverse, arrivent en B sur l’axe',
                 4161: 'Diagonale descendante : E à droite de O a pour image E prime un intervalle sous O',
                 4172: 'Côté BC et son image B prime C prime surlignés : même longueur',
                 4162: 'Losange : les deux diagonales sont ses axes de symétrie',
                 4177: 'Triangle, son symétrique vert et une copie glissée en pointillés : même aire, un seul symétrique',
                 4175: 'Quadrilatère reconstruit au-dessus de l’axe : AB trois intervalles, CD deux',
                 4174: 'Six cases bleues et leurs six images vertes : douze centimètres carrés',
                 4178: 'Motif de douze cases en quatre parties identiques : trois cases bleues, un quart'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '306_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
