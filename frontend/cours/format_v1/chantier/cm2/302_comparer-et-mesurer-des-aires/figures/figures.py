# -*- coding: utf-8 -*-
"""Aires CM2 : géométrie exacte et schémas originaux, sans accès réseau."""
from pathlib import Path
from fractions import Fraction as F
import json
FIGURES={}
def node(x,y,t,c='otInk',style=''):
    return rf'\node[text={c}{","+style if style else ""}] at ({x},{y}) {{{t}}};'
def tikz(lines):return '\\begin{tikzpicture}\n'+'\n'.join(lines)+'\n\\end{tikzpicture}'
def poly(points,col='otNavy',fill='otSky',width='1pt'):
    return rf'\draw[draw={col},fill={fill},line width={width}] '+'--'.join(f'({x},{y})' for x,y in points)+'--cycle;'
def grid(w,h,step=.65,x=0,y=0):
    L=[]
    for i in range(w+1):L.append(rf'\draw[otMuted!55,line width=.35pt] ({x+i*step},{y})--({x+i*step},{y+h*step});')
    for j in range(h+1):L.append(rf'\draw[otMuted!55,line width=.35pt] ({x},{y+j*step})--({x+w*step},{y+j*step});')
    return L
def rectangle(x,y,w,h,col='otNavy',fill='otSky'):
    return rf'\draw[draw={col},fill={fill},line width=1pt] ({x},{y}) rectangle ({x+w},{y+h});'

HOUSE=[(0,0),(4,0),(4,1),(2,3),(0,1)]
COURSE_HOUSE=[(0,0),(3,0),(3,1),(2,2),(1,2),(0,1)]
def house(course=False,corr=False):
    p=COURSE_HOUSE if course else HOUSE;w=3 if course else 4;h=2 if course else 3;s=.72
    col='otGreenDark' if corr or course else 'otNavy'
    L=[poly([(x*s,y*s) for x,y in p],col)]
    L+=grid(w,h,s)
    # Les diagonales font exactement des moitiés ; le coloriage les distingue.
    if corr or course:
        pieces=([[(0,1),(1,1),(1,2)],[(2,1),(3,1),(2,2)]] if course else
                [[(0,1),(1,1),(1,2)],[(3,1),(4,1),(3,2)],[(1,2),(2,2),(2,3)],[(2,2),(3,2),(2,3)]])
        for q in pieces:L.append(poly([(x*s,y*s) for x,y in q],'otGreenDark','otOrange!24','.5pt'))
    L.append(node(w*s/2,h*s+.55,r'Un carreau : $1$ cm$^2$'))
    if course:L.append(node(w*s/2,-.6,r'$4+1=5$ cm$^2$ (deux demis font un carreau)','otGreenDark'))
    elif corr:L.append(node(w*s/2,-.6,r'$6+2=8$ cm$^2$ (quatre demis font deux carreaux)','otGreenDark'))
    return tikz(L)

def unit():
    L=[rectangle(0,0,4,4,'otGreenDark','otGreenDark!5')]+grid(10,10,.4)
    L.append(node(2,4.6,r'$10$ cm $=1$ dm'))
    L.append(node(-.6,2,r'$1$ dm',style='rotate=90'))
    L.append(node(2,-.55,r'$10\times10=100$ petits carrés','otGreenDark'))
    L.append(node(2,-1.15,r'$1$ dm$^2=100$ cm$^2$','otGreenDark'))
    return tikz(L)

def course_rectangle():
    L=[rectangle(0,0,3.75,2.25,'otGreenDark','otGreenDark!6')]+grid(5,3,.75)
    L+=[node(1.875,2.8,r'$5$ cm'),node(-.6,1.125,r'$3$ cm'),node(1.875,-.6,r'$3$ rangées de $5$ carrés','otGreenDark'),node(1.875,-1.2,r'$5\times3=15$ cm$^2$','otGreenDark')]
    return tikz(L)

def compare(course=False,corr=False):
    # Deux dessins empilés : même unité géométrique pour chaque paire.
    dims=[(6,2),(4,3)] if course else [(8,1),(3,3)]
    s=.65;L=[]
    for k,(w,h) in enumerate(dims):
        y=-k*4.3;col='otGreenDark' if corr or course else 'otNavy'
        L.append(rectangle(0,y,w*s,h*s,col))
        L.append(node(w*s/2,y+h*s+.55,('A' if k==0 else 'B')+rf' : ${w}$ cm sur ${h}$ cm'))
        if corr or course:
            L.append(node(2.6,y-.6,rf'Aire : ${w*h}$ cm$^2$ ; tour : ${2*(w+h)}$ cm','otGreenDark'))
    return tikz(L)

def superpose(corr=False):
    L=[rectangle(0,0,1.4,2.1),rectangle(3,0,2.8,1.4)]
    L+=[node(.7,2.65,'A'),node(4.4,1.95,'B')]
    if corr:
        L.append(rectangle(3,0,2.1,1.4,'otGreenDark','otGreenDark!15'))
        L.append(node(4.05,.7,'A tournée','otGreenDark',r'font=\small'))
        L.append(node(2.9,-.7,"B contient A et une bande en plus",'otGreenDark'))
    return tikz(L)

def rearrange(corr=False):
    s=.8;L=[]
    L.append(poly([(0,0),(4*s,0),(4*s,s),(2*s,s),(2*s,2*s),(0,2*s)]))
    L.append(rectangle(0,s,2*s,s,'otNavy','otOrange!22'))
    L.append(rf'\draw[otMuted,dashed,line width=.8pt] (0,{s})--({2*s},{s});')
    L.append(node(1.6,2.2,'A : deux morceaux'))
    y=-2.3
    L.append(rectangle(0,y,6*s,s,'otGreenDark' if corr else 'otNavy'))
    if corr:L.append(rectangle(4*s,y,2*s,s,'otGreenDark','otOrange!22'))
    L.append(node(2.4,y-.6,'B : même aire' if corr else 'B','otGreenDark' if corr else 'otNavy'))
    if corr:L.append(node(2.4,-.6,'On déplace la pièce orange','otGreenDark'))
    return tikz(L)

def ellipse_value(x,y):return ((x-F(5,2))/F(11,5))**2+((y-F(5,2))/F(7,4))**2
FULL=[];TOUCH=[];HALVES=[]
for i in range(5):
 for j in range(5):
    if max(ellipse_value(F(x),F(y)) for x in [i,i+1] for y in [j,j+1])<=1:FULL.append((i,j))
    nx=max(F(i),min(F(i+1),F(5,2)));ny=max(F(j),min(F(j+1),F(5,2)))
    if ellipse_value(nx,ny)<1:TOUCH.append((i,j))
for i in range(10):
 for j in range(5):
    if max(ellipse_value(x,F(y)) for x in [F(i,2),F(i+1,2)] for y in [j,j+1])<=1:HALVES.append((i,j))
def oval(mode='enonce'):
    s=.72;L=[]
    if mode=='minimum':
        for i,j in HALVES:L.append(rectangle(i*s/2,j*s,s/2,s,'otGreenDark','otGreenDark!22'))
    elif mode=='maximum':
        for i,j in TOUCH:L.append(rectangle(i*s,j*s,s,s,'otGreenDark','otGreenDark!16'))
    L+=grid(5,5,s)
    for i in range(5):L.append(rf'\draw[otMuted!65,dashed,line width=.35pt] ({(i+.5)*s},0)--({(i+.5)*s},{5*s});')
    L.append(rf'\draw[otNavy,line width=1.2pt] ({2.5*s},{2.5*s}) ellipse [x radius={2.2*s},y radius={1.75*s}];')
    title={'enonce':'Surface à encadrer','minimum':'Morceaux entièrement intérieurs','maximum':'Carreaux qui recouvrent tout'}[mode]
    L.append(node(1.8,4.15,title))
    caption={'enonce':r'Un carreau entier : $1$ u','minimum':r'$16$ demi-carreaux $=8$ u','maximum':r'$25-4=21$ carreaux'}[mode]
    L.append(node(1.8,-.6,caption,'otNavy' if mode=='enonce' else 'otGreenDark'))
    return tikz(L)

def rectangles(corr=False):
    L=[rectangle(0,0,5,1.75),rectangle(0,-4.3,2.25,2.25)]
    L+=[node(2.5,2.3,r'Rectangle : $2$ dm'),node(5.6,.875,r'$7$ cm'),node(1.125,-1.5,r'Carré : $9$ cm')]
    if corr:
        # Les carreaux représentés font 1 cm², même pas dans les deux dessins.
        L+=grid(20,7,.25)
        L+=grid(9,9,.25,y=-4.3)
        L+=[node(2.5,-.65,r'$20\times7=140$ cm$^2$','otGreenDark'),node(2.5,-5,r'$9\times9=81$ cm$^2$','otGreenDark')]
    return tikz(L)

def carpet(corr=False):
    L=[rectangle(0,0,5.4,2.4)]
    L+=[node(2.7,3,r'$9$ m'),node(-.65,1.2,r'$4$ m' if corr else 'Largeur ?', 'otGreenDark' if corr else 'otNavy', 'rotate=90'),node(2.7,1.2,r'Aire : $36$ m$^2$')]
    if corr:
        L+=grid(9,4,.6)
        # Le texte est hors du pavage dans le corrigé.
        L=[line for line in L if 'Aire :' not in line]
        L.append(node(2.7,-.65,r'$9\times4=36$ m$^2$','otGreenDark'))
    return tikz(L)

L_SHAPE=[(0,0),(8,0),(8,4),(5,4),(5,6),(0,6)]
def room(corr=False):
    s=.58;L=[poly([(x*s,y*s) for x,y in L_SHAPE])]
    # Le coin absent est matérialisé par son bord extérieur pointillé.
    L.append(rf'\draw[otMuted,dashed,line width=.7pt] ({5*s},{6*s})--({8*s},{6*s})--({8*s},{4*s});')
    L+=[node(4*s,-.55,r'$8$ m'),node(-.6,3*s,r'$6$ m'),node(6.5*s,6*s+.5,r'$3$ m'),node(8*s+.6,5*s,r'$2$ m')]
    if corr:
        L.append(rectangle(0,0,8*s,4*s,'otGreenDark','otGreenDark!8'))
        L.append(rectangle(0,4*s,5*s,2*s,'otGreenDark','otOrange!20'))
        L+=[node(4*s,2*s,r'$32$ m$^2$','otGreenDark'),node(2.5*s,5*s,r'$10$ m$^2$','otGreenDark'),node(4*s,-1.2,r'$32+10=42$ m$^2$','otGreenDark')]
    return tikz(L)

def terrace(corr=False):
    s=.6;L=[rectangle(0,0,8*s,6*s,'otGreenDark' if corr else 'otNavy')]
    L+=[node(2.4,4.15,r'$4$ m'),node(-.55,1.8,r'$3$ m')]
    if corr:
        L+=grid(8,6,s)
        L.append(node(2.4,-.6,r'$6$ rangées de $8$ : $48$ dalles','otGreenDark'))
    else:
        L.append(rectangle(0,0,s,s,'otNavy','otOrange!24'))
        L.append(node(2.4,-.6,r'Une dalle : côté $50$ cm'))
    return tikz(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def cases(L, w, h, s, x0=0, y0=0, colore=lambda i, j: None):
    """Quadrillage w x h de pas s ; colore(i, j) -> couleur de remplissage ou None."""
    for i in range(w):
        for j in range(h):
            c = colore(i, j)
            if c:
                L.append(rf'\fill[{c}] ({x0 + i * s:.3f},{y0 + j * s:.3f}) rectangle ({x0 + (i + 1) * s:.3f},{y0 + (j + 1) * s:.3f});')
    L += grid(w, h, s, x0, y0)


def c302_aire_perimetre():
    L = [rectangle(0, 0, 4.2, 2.4, 'otNavy', 'otGreen!25'),
         r'\draw[otOrange!85!black,line width=2.2pt] (0,0) rectangle (4.2,2.4);',
         node(2.1, 1.2, r'aire : la surface couverte', 'otGreenDark'),
         node(2.1, 2.85, r'périmètre : la longueur du bord', OR),
         node(2.1, -.5, r'deux grandeurs différentes : cm$^2$ et cm', 'otNavy')]
    return tikz(L)


def q4_4078():
    s = .7
    L = []
    cases(L, 4, 2, s, colore=lambda i, j: 'otGreen!35' if i < 3 else 'otOrange!30')
    L.append(rf'\draw[otNavy,line width=1pt] (0,0) rectangle ({4 * s},{2 * s});')
    L.append(node(1.5 * s, 2 * s + .35, 'A recouvre $6$ carreaux (vert)', 'otGreenDark'))
    L.append(node(4 * s + .2, s, r'$2$ carreaux libres', OR, 'anchor=west'))
    L.append(node(2 * s, -.5, r'B : $8$ carreaux ; $8-6=2$', 'otGreenDark'))
    return tikz(L)


def q4_4085():
    s = .75
    A = [(0, 0), (4, 0), (4, 1), (2, 1), (2, 2), (0, 2)]
    L = [poly([(x * s, y * s) for x, y in A], 'otGreenDark', 'otGreen!12')]
    # Chaque étiquette à l'extérieur de son côté ; dans le coin rentrant, « 1 » (côté vertical) et « 2 » (marche) bien séparés.
    for (x, y, t, a) in [(2 * s, -.12, '$4$', 'north'), (4 * s + .12, .5 * s, '$1$', 'west'), (3.55 * s, s + .08, '$2$', 'south'),
                         (2 * s + .12, 1.5 * s, '$1$', 'west'), (s, 2 * s + .08, '$2$', 'south'), (-.12, s, '$2$', 'east')]:
        L.append(node(x, y, t, 'otGreenDark', 'anchor=' + a))
    x0 = 4 * s + 1.1
    L.append(rectangle(x0, 0, 6 * s, s, 'otNavy', 'otSky'))
    L += [node(x0 + 3 * s, -.12, '$6$', 'otNavy', 'anchor=north'), node(x0 + 6 * s + .12, .5 * s, '$1$', 'otNavy', 'anchor=west')]
    xc = (x0 + 6 * s) / 2
    L.append(node(xc, -.95, r'A : $4+1+2+1+2+2=12$ cm', 'otGreenDark'))
    L.append(node(xc, -1.5, r'B : $6+1+6+1=14$ cm', 'otNavy'))
    L.append(node(xc, -2.05, r'même aire ($6$ cm$^2$), périmètres différents', 'otGreenDark'))
    return tikz(L)


def q4_4074():
    s = .72
    L = [rectangle(0, 0, 4 * s, 3 * s, 'otNavy', 'otOrange!30')]
    L.append(poly([(x * s, y * s) for x, y in HOUSE], 'otGreenDark', 'otGreen!35'))
    L += grid(4, 3, s)
    L.append(node(2 * s, 3 * s + .45, r'rectangle : $4\times3=12$ cm$^2$', 'otNavy'))
    L.append(node(2 * s, -.5, r'non coloré (orange) : $12-8=4$ cm$^2$', 'otGreenDark'))
    return tikz(L)


def q4_4076():
    s = .5
    L = []
    cases(L, 6, 5, s, colore=lambda i, j: 'otGreen!20')
    L.append(rf'\draw[otGreenDark,line width=1pt] (0,0) rectangle ({6 * s},{5 * s});')
    L += [node(3 * s, 5 * s + .35, '$6$ m'), node(-.4, 2.5 * s, '$5$ m')]
    L.append(node(6 * s + .25, 3.5 * s, r'$6\times5=30$ m$^2$', 'otGreenDark', 'anchor=west'))
    L.append(node(6 * s + .25, 2.5 * s, r'$1$ m$^2=100$ dm$^2$', 'otNavy', 'anchor=west'))
    L.append(node(6 * s + .25, 1.5 * s, r'$30$ m$^2=3\,000$ dm$^2$', 'otGreenDark', 'anchor=west'))
    return tikz(L)


def q4_4075():
    s = .2
    L = []
    for k, (n, x0, c) in enumerate([(11, 0, 'otNavy'), (12, 3.4, 'otNavy')]):
        cases(L, n, n, s, x0=x0)
        L.append(rf'\draw[{c},line width=1pt] ({x0},0) rectangle ({x0 + n * s:.2f},{n * s:.2f});')
        L.append(node(x0 + n * s / 2, n * s + .35, rf'côté ${n}$ cm : ${n * n}$ cm$^2$', c))
    L.append(node(3.0, -.5, r'$121<140<144$ : aucun côté entier ne convient', 'otGreenDark'))
    return tikz(L)


def q4_4080():
    s = .4
    L = [rectangle(0, 0, 6 * s, 6 * s, 'otGreenDark', 'otGreen!15'), rectangle(3.4, 0, 9 * s, 4 * s, 'otNavy', 'otSky')]
    L += [node(3 * s, 6 * s + .35, 'carré : $6$ m sur $6$ m', 'otGreenDark'), node(3.4 + 4.5 * s, 4 * s + .35, 'rectangle : $9$ m sur $4$ m', 'otNavy')]
    L += [node(3 * s, -.45, r'bordure : $24$ m', 'otGreenDark'), node(3.4 + 4.5 * s, -.45, r'bordure : $26$ m', 'otNavy')]
    L.append(node(3.5, -1.1, r'même aire $36$ m$^2$ ; $24<26$', 'otGreenDark'))
    return tikz(L)


def q4_4077():
    s = .58
    L = [poly([(x * s, y * s) for x, y in L_SHAPE], 'otGreenDark', 'otGreen!10', '1.4pt')]
    L.append(rf'\draw[otMuted,dashed,line width=.7pt] ({5 * s},{6 * s})--({8 * s},{6 * s})--({8 * s},{4 * s});')
    for (x, y, t, a) in [(4, -.6, '$8$ m', 'north'), (8.3, 2, '$4$ m', 'west'), (6.5, 3.8, '$3$ m', 'north'), (5.25, 5, '$2$ m', 'west'), (2.5, 6.25, '$5$ m', 'south'), (-.3, 3, '$6$ m', 'east')]:
        L.append(node(x * s, y * s, t, 'otGreenDark', 'anchor=' + a))
    L.append(node(4 * s, -1.15, r'$8+4+3+2+5+6=28$ m', 'otGreenDark'))
    L.append(node(4 * s, -1.7, r'comme le rectangle de $8$ m sur $6$ m', 'otNavy'))
    return tikz(L)


def q4_4092():
    s = .45
    L = []
    cases(L, 9, 1, s, colore=lambda i, j: 'otGreen!25')
    L.append(rf'\draw[otGreenDark,line width=1pt] (0,0) rectangle ({9 * s},{s});')
    L.append(node(4.5 * s, s + .35, r'$9$ cm sur $1$ cm : périmètre $20$ cm', 'otGreenDark'))
    cases(L, 3, 3, s, x0=0, y0=-2.2, colore=lambda i, j: 'otSky')
    L.append(rf'\draw[otNavy,line width=1pt] (0,-2.2) rectangle ({3 * s},{-2.2 + 3 * s});')
    L.append(node(3 * s + .25, -2.2 + 1.5 * s, r'$3$ cm sur $3$ cm : périmètre $12$ cm', 'otNavy', 'anchor=west'))
    L.append(node(4.5 * s, -2.75, r'même aire $9$ cm$^2$ ; $20>12$', 'otGreenDark'))
    return tikz(L)


def q4_4093():
    u = .033
    L = [node(90 * u, .95, r'budget : $180$ euros', 'otNavy')]
    for k in range(10):
        L.append(rf'\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.6pt] ({k * 18 * u:.3f},0) rectangle ({(k + 1) * 18 * u:.3f},.55);')
        L.append(node(round((k + .5) * 18 * u, 3), .275, '$18$', 'otGreenDark', r'font=\small'))
    L.append(node(90 * u, -.45, r'$10\times18=180$ euros : il ne reste rien', 'otGreenDark'))
    return tikz(L)


FIGURES['302_cours_aire_perimetre'] = c302_aire_perimetre()
for _k in ('4078', '4085', '4074', '4076', '4075', '4080', '4077', '4092', '4093'):
    FIGURES['302_q4_' + _k] = globals()['q4_' + _k]()


FIGURES['302_cours_pavage']=house(True)
FIGURES['302_cours_unites']=unit()
FIGURES['302_cours_rectangle']=course_rectangle()
FIGURES['302_cours_contours']=compare(True)
for key,fun in [('superposition',superpose),('decoupage',rearrange),('pavage',lambda c:house(False,c)),('rectangles',rectangles),('tapis',carpet),('piece',room),('comparaison',lambda c:compare(False,c)),('terrasse',terrace)]:
    for corr in [False,True]:FIGURES['302_'+key+('_corrige' if corr else '_enonce')]=fun(corr)
for mode in ['enonce','minimum','maximum']:FIGURES['302_ovale_'+mode]=oval(mode)

C={'cours':{'303':{}},'fiches':{'241':{'1':{'fichier':'302_cours_rectangle.png','alt':'Rectangle de 5 cm sur 3 cm : 3 rangées de 5 carrés, 15 cm²'},'2':{'fichier':'302_cours_contours.png','alt':'Deux rectangles de même aire 12 cm² et de contours différents'}}},'exercices':{}}
def put(cat,eid,names,alts):C[cat][str(eid)]={str(i):{'fichier':n+'.png','alt':a} for i,(n,a) in enumerate(zip(names,alts),1)}
put('cours',303,['302_cours_pavage','302_cours_unites','302_cours_rectangle','302_cours_contours'],[
 'Surface quadrillée de quatre carreaux entiers et deux moitiés, aire cinq centimètres carrés en vert',
 'Carré de dix centimètres de côté, dix rangées de dix carrés : un décimètre carré vaut cent centimètres carrés',
 'Rectangle de cinq centimètres sur trois, pavé de quinze carrés de un centimètre carré',
 'Rectangles de six sur deux et quatre sur trois centimètres, même aire douze centimètres carrés et tours différents'])
for eid,key,a,b in [
 (4078,'superposition','Surfaces A verticale et B horizontale à la même échelle, sans superposition ni résultat','A tournée entièrement dans B, bande libre montrant en vert que B a une aire plus grande'),
 (4085,'decoupage','Surface en L avec pièce orange et découpe pointillée, rectangle B à comparer sans dimensions','Pièce orange déplacée à droite de la bande, rectangle B reconstitué sans trou ni chevauchement'),
 (4074,'pavage','Surface sur quadrillage, bords obliques suivant des diagonales, un carreau vaut un centimètre carré','Six carreaux entiers et quatre demi-carreaux distingués, huit centimètres carrés en vert'),
 (4075,'rectangles','Rectangle de deux décimètres sur sept centimètres et carré de côté neuf centimètres, sans aires calculées','Pavages avec la même unité, rectangle cent quarante centimètres carrés et carré quatre-vingt-un'),
 (4080,'tapis','Tapis rectangulaire, longueur neuf mètres, aire trente-six mètres carrés, largeur inconnue','Tapis pavé de quatre rangées de neuf carrés, largeur quatre mètres et aire contrôlée en vert'),
 (4077,'piece','Pièce en L dans un rectangle de huit mètres sur six, coin absent de trois mètres sur deux en pointillé','Pièce partagée en deux rectangles de trente-deux et dix mètres carrés, total quarante-deux en vert'),
 (4092,'comparaison','Rectangle A huit centimètres sur un et carré B de trois centimètres de côté, sans résultats','Aires huit et neuf centimètres carrés, périmètres dix-huit et douze centimètres, résultats verts'),
 (4093,'terrasse','Terrasse de quatre mètres sur trois, une dalle carrée repérée de côté cinquante centimètres','Terrasse pavée de six rangées de huit dalles, quarante-huit dalles en vert')]:
    put('exercices',eid,['302_'+key+'_enonce','302_'+key+'_corrige'],[a,b])
put('exercices',4076,['302_cours_unites'],['Carré de un décimètre de côté partagé en dix rangées de dix carrés de un centimètre carré'])
put('exercices',4083,['302_ovale_enonce','302_ovale_minimum','302_ovale_maximum'],[
 'Ovale sur un quadrillage de cinq sur cinq, pointillés partageant les carreaux en deux, aucun comptage fourni',
 'Seize demi-carreaux entièrement intérieurs colorés en vert, borne inférieure huit unités',
 'Vingt et un carreaux recouvrant tout l’ovale colorés en vert, quatre coins exclus, borne supérieure'])
C['cours']['303']['5'] = {'fichier': '302_cours_aire_perimetre.png', 'alt': 'Rectangle : la surface colorée est l’aire, le bord orange est le périmètre'}
for eid, alt in {4078: 'A recouvre six carreaux de B, deux carreaux restent libres',
                 4085: 'Figure en L de périmètre 12 cm et rectangle de 6 sur 1 de périmètre 14 cm, même aire',
                 4074: 'Rectangle de 4 sur 3 : 8 cm² colorés, 4 cm² non colorés',
                 4076: 'Salle de 6 m sur 5 m : 30 m², soit 3 000 dm²',
                 4075: 'Carrés de côté 11 et 12 cm : 121 et 144 cm², 140 entre les deux',
                 4080: 'Tapis carré 6 m sur 6 m, bordure 24 m ; rectangle 9 m sur 4 m, bordure 26 m',
                 4077: 'Pièce en L : côtés 8, 4, 3, 2, 5 et 6 m, périmètre 28 m',
                 4092: 'Rectangle de 9 sur 1 (périmètre 20 cm) et carré de 3 sur 3 (12 cm), même aire',
                 4093: 'Dix boîtes à 18 euros : 180 euros, tout le budget'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '302_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
    print(len(FIGURES),'figures originales et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
