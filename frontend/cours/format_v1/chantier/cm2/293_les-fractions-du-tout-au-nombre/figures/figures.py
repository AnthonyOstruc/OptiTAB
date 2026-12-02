# -*- coding: utf-8 -*-
"""Fractions CM2 : bandes, mosaïques, reports et demi-droites style livre."""
from pathlib import Path
import json
from fractions import Fraction as F
FIGURES={}
DONNEES={}
def tikz(lines):return '\\begin{tikzpicture}\n'+'\n'.join(lines)+'\n\\end{tikzpicture}'
def node(x,y,s,col='otInk',anchor='center'):
    return rf'\node[anchor={anchor},text={col}] at ({x},{y}) {{{s}}};'
def band(L,n,k,y=0,width=5.8,vert=False,label=None):
    col='otGreenDark' if vert else 'otNavy'
    for i in range(k):L.append(rf'\fill[{col}!25] ({i*width/n},{y}) rectangle ({(i+1)*width/n},{y+.54});')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,{y}) rectangle ({width},{y+.54});')
    for i in range(1,n):L.append(rf'\draw[otNavy,line width=.55pt] ({i*width/n},{y})--({i*width/n},{y+.54});')
    if label:L.append(node(width/2,y+.96,label,col))
def bandes(n,total,vert=False,titre=None):
    L=[];rows=max(1,(total+n-1)//n)
    for j in range(rows):
        y=-j*1.32
        band(L,n,min(n,max(0,total-j*n)),y,vert=vert,label='une unité')
    if titre:L.append(node(2.9,-rows*1.32+.22,titre,'otGreenDark' if vert else 'otInk'))
    return tikz(L)
FIGURES['293_cours_bande']=bandes(8,5,titre=r'$\dfrac58$ : cinq huitièmes')
FIGURES['293_cours_treize']=bandes(5,13,True,r'$\dfrac{13}{5}=2+\dfrac35$')
FIGURES['293_lecture_enonce']=tikz([]) # remplacée ci-dessous
L=[];band(L,8,5,0,label='Bande A : une unité');band(L,6,0,-1.7,label='Bande B : une unité')
FIGURES['293_lecture_enonce']=tikz(L)
FIGURES['293_lecture_corrige']=bandes(8,5,True,r'$5$ parts sur $8$ : $\dfrac58$')
FIGURES['293_sixiemes_corrige']=bandes(6,5,True,r'$\dfrac56$ : cinq cases sur six')
FIGURES['293_onze_enonce']=bandes(4,11)
FIGURES['293_onze_corrige']=bandes(4,11,True,r'$\dfrac{11}{4}=2+\dfrac34$')
FIGURES['293_sept_corrige']=bandes(4,7,True,r'$\dfrac74=1+\dfrac34$')
FIGURES['293_synthese_bandes']=bandes(6,23,True,r'$\dfrac{23}{6}=3+\dfrac56$')

# (entier de départ, dénominateur, nombre de pas, points donnés, points corrigés)
DROITES={
 'cours':(0,6,15,{}, {'A':8,'B':13}),
 'decalee':(4,4,4,{}, {'C':3}),
 'fiche':(2,5,5,{}, {'P':3}),
 'quarts':(0,4,12,{'A':5},{'A':5,'B':9,'C':11}),
 'promenade':(2,8,8,{'P':3},{'P':3,'F':7}),
 'synthese':(3,6,8,{}, {'L':5,'M':7})}
def droite(cle,corrige=False):
    debut,d,n,given,answers=DROITES[cle];w=5.8
    L=[rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({w+.34},0);']
    for k in range(n+1):
        x=k*w/n;h=.12 if k%d==0 else .075
        L.append(rf'\draw[otNavy,line width=.65pt] ({x},{-h})--({x},{h});')
        if k%d==0:L.append(node(x,-.35,f'${debut+k//d}$',anchor='north'))
    for let,k in (answers if corrige else given).items():
        x=k*w/n;col='otGreenDark' if corrige else 'otNavy'
        L += [rf'\fill[{col}] ({x},0) circle (2.2pt);',node(x,.25,f'${let}$',col,'south')]
    if corrige:
        for j,(let,k) in enumerate(answers.items()):
            num=debut*d+k;q,r=divmod(num,d)
            frac=rf'\dfrac{{{num}}}{{{d}}}'
            mix=rf'{q}+\dfrac{{{r}}}{{{d}}}' if r else str(q)
            L.append(node(w/2,-1.12-j*.7,rf'${let}$ : ${frac}={mix}$','otGreenDark'))
    return tikz(L)
for c in DROITES:
    if c in ['cours','decalee','fiche']:
        FIGURES['293_'+c+'_droite']=droite(c,True)
    else:
        FIGURES['293_'+c+'_enonce']=droite(c)
        FIGURES['293_'+c+'_corrige']=droite(c,True)

def choix_unite(corrige=False,unite=False):
    L=[]
    if not unite:
        # Cinq morceaux de largeurs 0,5 ; 0,5 ; 0,5 ; 2 ; 2,3 (total 5,8).
        edges=[0,.5,1,1.5,3.5,5.8]
        L.append(r'\fill[otNavy!25] (0,0) rectangle (1.5,.54);')
        L.append(r'\draw[otNavy,line width=.7pt] (0,0) rectangle (5.8,.54);')
        for x in edges[1:-1]:L.append(rf'\draw[otNavy,line width=.55pt] ({x},0)--({x},.54);')
        L.append(node(2.9,.98,'Bande A : une unité'))
        band(L,12,7,-1.6,vert=corrige,label='Bande B : une unité')
        if corrige:L.append(node(2.9,-2.15,r'B : $\dfrac7{12}$','otGreenDark'))
        offset=-3.4
    else:offset=0
    # u = 2,9 cm ; v = 5,8 cm ; le morceau vaut u/2 = v/4.
    for y,w,n,label in [(offset,2.9,2,r'unité $u$'),(offset-1.55,5.8,4,r'unité $v$')]:
        band(L,n,1,y,width=w,vert=corrige,label=label)
    if corrige:
        L.append(node(2.9,offset-2.18,r'Une même longueur : $\dfrac12\,u=\dfrac14\,v$','otGreenDark'))
    return tikz(L)
FIGURES['293_unite_enonce']=choix_unite()
FIGURES['293_unite_corrige']=choix_unite(True)
FIGURES['293_unites_corrige']=choix_unite(True,True)

MESURES={'cours':(4,[('AB',7)]),'rubans':(6,[('AB',8),('CD',13)])}
def mesure(cle,solution=None):
    d,segments=MESURES[cle];step=.5 if cle=='rubans' else .72
    L=[]
    def segment(n,y,a,b,group=False):
        L.append(rf'\draw[otNavy,line width=.9pt] (0,{y})--({n*step},{y});')
        for k in range(n+1):L.append(rf'\draw[otNavy,line width=.55pt] ({k*step},{y-.08})--({k*step},{y+.08});')
        if a:L.append(node(-.18,y,f'${a}$',anchor='east'))
        if b:L.append(node(n*step+.17,y,f'${b}$',anchor='west'))
        if group:
            for j in range((n+d-1)//d):
                end=min(n,(j+1)*d);x0=j*d*step;x1=end*step
                L.append(rf'\draw[otGreenDark,line width=2.2pt] ({x0+.025},{y+.18})--({x1-.025},{y+.18});')
                lab='$u$' if end-j*d==d else rf'$\dfrac{{{end-j*d}}}{{{d}}}\,u$'
                L.append(node((x0+x1)/2,y+(.62 if end-j*d<d else .5),lab,'otGreenDark'))
    segment(d,0,None,None)
    L.append(node(d*step/2,.55,r'Unité de longueur $u$'))
    for j,(name,n) in enumerate(segments):
        y=-1.6-j*1.8
        segment(n,y,name[0],name[1],solution==name)
        if solution==name:
            q,r=divmod(n,d)
            L.append(node(2.5,y-.65,rf'${name}=\dfrac{{{n}}}{{{d}}}\,u=\left({q}+\dfrac{{{r}}}{{{d}}}\right)u$','otGreenDark'))
    return tikz(L)
FIGURES['293_cours_mesure']=mesure('cours','AB')
FIGURES['293_rubans_enonce']=mesure('rubans')
FIGURES['293_rubans_AB']=mesure('rubans','AB')
FIGURES['293_rubans_CD']=mesure('rubans','CD')

def mosaique(total=0,vert=False):
    L=[];nb=max(1,(total+23)//24)
    for b in range(nb):
        y=-b*3.1;k=max(0,min(24,total-b*24));col='otGreenDark' if vert else 'otNavy'
        L.append(node(2.4,y+.58,'Une mosaïque : une unité'))
        for j in range(4):
            for i in range(6):
                if j*6+i<k:L.append(rf'\fill[{col}!25] ({i*.8},{y-j*.48}) rectangle ({(i+1)*.8},{y-(j+1)*.48});')
        for i in range(7):L.append(rf'\draw[otNavy,line width=.65pt] ({i*.8},{y})--({i*.8},{y-1.92});')
        for j in range(5):L.append(rf'\draw[otNavy,line width=.65pt] (0,{y-j*.48})--(4.8,{y-j*.48});')
    if vert:L.append(node(2.4,-nb*3.1+.45,rf'${total}$ vingt-quatrièmes','otGreenDark'))
    return tikz(L)
FIGURES['293_mosaique_enonce']=mosaique()
FIGURES['293_mosaique17_corrige']=mosaique(17,True)
FIGURES['293_mosaique25_corrige']=mosaique(25,True)


# ---- ajouts de la refonte du 16/11/2026
def comparer_un():
    L=[]
    for j,(k,titre,col) in enumerate([(3,r'$\dfrac34<1$','otNavy'),(4,r'$\dfrac44=1$','otNavy'),(5,r'$\dfrac54>1$','otGreenDark')]):
        y=-j*1.25
        band(L,4,min(k,4),y,width=4.0)
        if k>4:
            band(L,4,k-4,y,width=4.0)
            L.append(rf'\fill[otNavy!25] (4.25,{y}) rectangle (5.25,{y+.54});')
            L.append(rf'\draw[otNavy,line width=.7pt] (4.25,{y}) rectangle (5.25,{y+.54});')
        L.append(node(6.3,y+.27,titre,col))
    L.append(r'\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] (4.0,.8)--(4.0,-2.8);')
    L.append(node(4.0,-3.05,'fin de l’unité',r'otOrange!85!black','north'))
    return tikz(L)

def fraction_entiere():
    L=[]
    for j in range(3):
        band(L,4,4,-j*.8,width=4.4)
    L.append(r'\draw[otGreenDark,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (4.6,.54)--(4.6,-1.6);')
    L.append(node(4.85,-.53,r'$\dfrac{12}{4}=3$ unités','otGreenDark','west'))
    L.append(node(2.2,-2.0,r'$3$ unités de $4$ quarts : $3\times4=12$ quarts','otInk','north'))
    return tikz(L)

def reste3885():
    L=[]
    band(L,8,5,0,vert=True,label='Bande A : une unité')
    for i in range(5,8):
        L.append(rf'\fill[otOrange!30] ({i*5.8/8},0) rectangle ({(i+1)*5.8/8},.54);')
    L.append(r'\draw[otNavy,line width=.7pt] (0,0) rectangle (5.8,.54);')
    for i in range(1,8):L.append(rf'\draw[otNavy,line width=.55pt] ({i*5.8/8},0)--({i*5.8/8},.54);')
    L.append(node(1.81,-.3,r'colorié : $\dfrac58$','otGreenDark','north'))
    L.append(node(4.71,-.3,r'blanc : $\dfrac38$',r'otOrange!85!black','north'))
    L.append(node(2.9,-1.25,r'$\dfrac58+\dfrac38=\dfrac88=1$','otGreenDark','north'))
    return tikz(L)

def encadrer3895():
    w=8.0;L=[rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({w+.4},0);']
    for k in range(5):
        L.append(rf'\draw[otNavy,line width=.8pt] ({k*2},-.13)--({k*2},.13);')
        L.append(node(k*2,-.3,f'${k}$',anchor='north'))
    for let,v,txt in [('E',F(61,60),r'\dfrac{61}{60}'),('D',F(23,8),r'\dfrac{23}{8}'),('G',F(119,30),r'\dfrac{119}{30}')]:
        x=float(v)*2
        L += [rf'\fill[otGreenDark] ({x:.3f},0) circle (2.2pt);',node(f'{x:.3f}',.25,f'${txt}$','otGreenDark','south')]
    return tikz(L)

FIGURES['293_cours_comparer']=comparer_un()
FIGURES['293_cours_entier']=fraction_entiere()
FIGURES['293_reste_corrige']=reste3885()
FIGURES['293_ranger_corrige']=encadrer3895()

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

def grille_bandes(n, pleins, oranges=0, nb=None, par_ligne=1, w=4.0, h=.45, gx=.45, gy=.35, col='otGreenDark'):
    """Bandes-unités de n parts ; les `pleins` premières parts colorées, puis `oranges` en orange."""
    L = []
    nb = nb or -(-(pleins + oranges) // n)
    for b in range(nb):
        x0 = (b % par_ligne) * (w + gx)
        y0 = -(b // par_ligne) * (h + gy)
        for i in range(n):
            k = b * n + i
            if k < pleins:
                L.append(rf'\fill[{col}!25] ({x0 + i * w / n:.3f},{y0:.3f}) rectangle ({x0 + (i + 1) * w / n:.3f},{y0 + h:.3f});')
            elif k < pleins + oranges:
                L.append(rf'\fill[otOrange!35] ({x0 + i * w / n:.3f},{y0:.3f}) rectangle ({x0 + (i + 1) * w / n:.3f},{y0 + h:.3f});')
        L.append(rf'\draw[otNavy,line width=.7pt] ({x0:.3f},{y0:.3f}) rectangle ({x0 + w:.3f},{y0 + h:.3f});')
        for i in range(1, n):
            L.append(rf'\draw[otNavy,line width=.5pt] ({x0 + i * w / n:.3f},{y0:.3f})--({x0 + i * w / n:.3f},{y0 + h:.3f});')
    lignes = -(-nb // par_ligne)
    return L, -(lignes - 1) * (h + gy)


def droite_frac(debut, fin, d, w, points, entiers_bas=True):
    """Demi-droite de debut à fin graduée en 1/d ; points = [(pas depuis debut, texte, couleur)]."""
    n = (fin - debut) * d
    L = [rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({w + .4},0);']
    for k in range(n + 1):
        x = k * w / n
        hh = .13 if k % d == 0 else .075
        L.append(rf'\draw[otNavy,line width=.65pt] ({x:.3f},{-hh})--({x:.3f},{hh});')
        if k % d == 0:
            L.append(node(f'{x:.3f}', -.32, f'${debut + k // d}$', anchor='north'))
    for k, txt, c in points:
        x = k * w / n
        L += [rf'\fill[{c}] ({x:.3f},0) circle (2.3pt);', node(f'{x:.3f}', .25, txt, c, 'south')]
    return L


def c293_decomposer():
    L, yb = grille_bandes(7, 26, w=4.2)
    L.append(r'\draw[otGreenDark,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (4.4,.45)--(4.4,-1.6);')
    L.append(node(4.65, -.58, r'$3$ unités : $21$ septièmes', 'otGreenDark', 'west'))
    L.append(node(4.65, -2.18, r'$5$ septièmes restants', 'otGreenDark', 'west'))
    L.append(node(3.4, yb - .35, r'$\dfrac{26}{7}=3+\dfrac57$', 'otGreenDark', 'north'))
    return tikz(L)


def c293_encadrer():
    L = droite_frac(2, 5, 7, 7.0, [(12, r'$\dfrac{26}{7}$', 'otGreenDark')])
    L += [r'\draw[otOrange!85!black,line width=1.4pt] (2.333,-.95)--(4.667,-.95);',
          r'\draw[otOrange!85!black,line width=.7pt] (2.333,-.85)--(2.333,-1.05);',
          r'\draw[otOrange!85!black,line width=.7pt] (4.667,-.85)--(4.667,-1.05);',
          node(3.5, -1.12, r'entre $3=\dfrac{21}{7}$ et $4=\dfrac{28}{7}$', r'otOrange!85!black', 'north'),
          node(3.5, -2.0, r'$3<\dfrac{26}{7}<4$', 'otGreenDark', 'north')]
    return tikz(L)


def c293_trois_roles():
    L = [node(-.2, .22, 'une partie', 'otNavy', 'east')]
    B, _ = grille_bandes(4, 7, nb=2, par_ligne=2, w=2.0, h=.45, gx=.3)
    L += B
    L.append(node(4.5, .22, r'$7$ quarts de bande', 'otGreenDark', 'west'))
    y = -1.0
    L.append(node(-.2, y, 'une mesure', 'otNavy', 'east'))
    s = .5
    L.append(rf'\draw[otNavy,line width=.9pt] (0,{y})--({4 * s},{y});')
    for k in range(5):
        L.append(rf'\draw[otNavy,line width=.55pt] ({k * s:.2f},{y - .08})--({k * s:.2f},{y + .08});')
    L.append(node(2 * s, y + .35, r'$u$', 'otNavy'))
    L.append(rf'\draw[otGreenDark,line width=1.6pt] (0,{y - .45})--({7 * s:.2f},{y - .45});')
    for k in range(8):
        L.append(rf'\draw[otGreenDark,line width=.55pt] ({k * s:.2f},{y - .53})--({k * s:.2f},{y - .37});')
    L.append(node(7 * s + .2, y - .45, r'$AB=\dfrac74\,u$', 'otGreenDark', 'west'))
    y = -3.0
    L.append(node(-.2, y, 'un nombre', 'otNavy', 'east'))
    D2 = droite_frac(0, 2, 4, 4.4, [(7, r'$\dfrac74$', 'otGreenDark')])
    L.append(r'\begin{scope}[yshift=-3.0cm]')
    L += D2
    L.append(r'\end{scope}')
    return tikz(L)


def q4_3886():
    L, yb = grille_bandes(4, 11, oranges=1, w=4.0)
    L.append(node(4.25, yb + .22, r'le quart ajouté', r'otOrange!85!black', 'west'))
    L.append(node(2.0, yb - .3, r'$\dfrac{11}{4}+\dfrac14=\dfrac{12}{4}=3$', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3889():
    L = droite_frac(0, 2, 4, 6.4, [(7, r'$\dfrac74$', 'otGreenDark'), (8, r'$\dfrac84$', 'otGreenDark')])
    L.append(node(3.2, -1.05, r'$2=\dfrac84$ ; un pas avant : $\dfrac74=1+\dfrac34$', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3892():
    L, _ = grille_bandes(12, 7, oranges=5, w=6.0, col='otNavy')
    L += [node(3.0, .85, 'Bande B : une unité', 'otNavy'),
          node(1.75, -.3, r'colorié : $\dfrac7{12}$', 'otNavy', 'north'),
          node(4.75, -.3, r'blanc : $\dfrac5{12}$', r'otOrange!85!black', 'north'),
          node(3.0, -1.3, r'$\dfrac7{12}+\dfrac5{12}=\dfrac{12}{12}=1$', 'otGreenDark', 'north')]
    return tikz(L)


def q4_3893():
    L, yb = grille_bandes(6, 30, oranges=1, nb=6, par_ligne=2, w=3.0, h=.42, gx=.5, gy=.3)
    L.append(node(3.25, yb - .3, r'$5=\dfrac{30}{6}$ ; avec un sixième de plus : $\dfrac{31}{6}$', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3891():
    s = .36
    L = [node(3.24, 1.0, r'ruban de $\dfrac{13}{6}\,u$ complété jusqu’à $3\,u$', 'otNavy')]
    L.append(rf'\fill[otNavy!22] (0,0) rectangle ({13 * s:.2f},.4);')
    L.append(rf'\fill[otOrange!35] ({13 * s:.2f},0) rectangle ({18 * s:.2f},.4);')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,0) rectangle ({18 * s:.2f},.4);')
    for k in range(1, 18):
        L.append(rf'\draw[otNavy,line width={".9" if k % 6 == 0 else ".45"}pt] ({k * s:.2f},0)--({k * s:.2f},.4);')
    for j in range(3):
        L.append(node(f'{(j * 6 + 3) * s:.2f}', -.25, r'$u$', 'otNavy', 'north'))
    L.append(node(f'{15.5 * s:.2f}', -.75, r'$\dfrac56\,u$ ajoutés', r'otOrange!85!black', 'north'))
    L.append(node(2.0, -.75, r'$3\,u=\dfrac{18}{6}\,u$', 'otGreenDark', 'north'))
    L.append(node(3.24, -1.55, r'$\dfrac{13}{6}\,u+\dfrac56\,u=\dfrac{18}{6}\,u=3\,u$', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3899():
    L = [node(2.4, .58, 'Une mosaïque : une unité')]
    for j in range(4):
        for i in range(6):
            k = j * 6 + i
            c = 'otNavy!25' if k < 17 else 'otOrange!35'
            L.append(rf'\fill[{c}] ({i * .8:.2f},{-j * .48:.2f}) rectangle ({(i + 1) * .8:.2f},{-(j + 1) * .48:.2f});')
    for i in range(7):
        L.append(rf'\draw[otNavy,line width=.65pt] ({i * .8:.2f},0)--({i * .8:.2f},-1.92);')
    for j in range(5):
        L.append(rf'\draw[otNavy,line width=.65pt] (0,{-j * .48:.2f})--(4.8,{-j * .48:.2f});')
    L += [r'\fill[otNavy!25] (5.3,-.35) rectangle (5.65,-.6);', node(5.8, -.47, r'colorié : $\dfrac{17}{24}$', 'otNavy', 'west'),
          r'\fill[otOrange!35] (5.3,-1.15) rectangle (5.65,-1.4);', node(5.8, -1.27, r'blanc : $\dfrac{7}{24}$', r'otOrange!85!black', 'west'),
          node(2.4, -2.2, r'$24-17=7$ ; $\dfrac{17}{24}+\dfrac7{24}=1$', 'otGreenDark', 'north')]
    return tikz(L)


def q4_3903():
    w = 6.4
    L = droite_frac(2, 3, 8, w, [(3, '$P$', 'otNavy'), (7, '$F$', 'otGreenDark')])
    x3, x7 = 3 * w / 8, 7 * w / 8
    L += [rf'\draw[otGreenDark,line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] ({x3:.2f},-.85)--({x7:.2f},-.85);',
          node(f'{(x3 + x7) / 2:.2f}', -1.05, r'$4$ pas : $\dfrac48$ km, un demi-kilomètre', 'otGreenDark', 'north')]
    for k in range(4, 8):
        L.append(rf'\draw[otGreenDark,line width=.7pt,-{{Stealth[length=1.4mm]}}] ({(k - 1) * w / 8 + .05:.2f},.15) to[out=60,in=120] ({k * w / 8 - .05:.2f},.15);')
    return tikz(L)


def q4_3901():
    L, yb = grille_bandes(6, 24, nb=4, par_ligne=2, w=3.0, h=.42, gx=.5, gy=.3)
    L.append(node(3.25, yb - .3, r'$24=4\times6$ : $\dfrac{24}{6}\,u=4\,u$, sans reste', 'otGreenDark', 'north'))
    return tikz(L)


FIGURES['293_cours_decomposer'] = c293_decomposer()
FIGURES['293_cours_encadrer'] = c293_encadrer()
FIGURES['293_cours_trois_roles'] = c293_trois_roles()
for _k in ('3886', '3889', '3892', '3893', '3891', '3899', '3903', '3901'):
    FIGURES['293_q4_' + _k] = globals()['q4_' + _k]()


def item(n,alt):return {'fichier':n+'.png','alt':alt}
CORRESPONDANCE={'cours':{'294':{}},'fiches':{'232':{}},'exercices':{}}
for i,(n,a) in enumerate([
 ('293_cours_bande','Une unité partagée en huit parts égales, cinq sont colorées'),
 ('293_cours_treize','Treize cinquièmes regroupés en deux unités et trois cinquièmes'),
 ('293_cours_comparer','Trois quarts, quatre quarts et cinq quarts comparés à une unité'),
 ('293_cours_entier','Trois unités de quatre quarts : douze quarts égalent trois'),
 ('293_cours_droite','Demi-droite graduée en sixièmes, points huit sixièmes et treize sixièmes'),
 ('293_decalee_droite','Portion de quatre à cinq graduée en quarts, C au troisième pas après quatre'),
 ('293_cours_mesure','Segment AB mesuré avec une unité de longueur partagée en quarts')],1):CORRESPONDANCE['cours']['294'][str(i)]=item(n,a)
CORRESPONDANCE['fiches']['232']['1']=item('293_fiche_droite','Portion de deux à trois en cinquièmes, P au troisième pas après deux')
CORRESPONDANCE['fiches']['232']['2']=item('293_cours_treize','Treize cinquièmes : deux unités et trois cinquièmes')
ALT={
 'lecture_enonce':'Bande A en huitièmes avec cinq parts colorées ; bande B en sixièmes à colorier',
 'lecture_corrige':'Bande en huitièmes : cinq parts sur huit, soit cinq huitièmes',
 'sixiemes_corrige':'Bande en sixièmes : cinq cases sur six colorées',
 'reste_corrige':'Cinq huitièmes coloriés et trois huitièmes blancs font une unité',
 'onze_enonce':'Trois bandes en quarts, onze quarts colorés',
 'onze_corrige':'Onze quarts : deux unités pleines et trois quarts',
 'sept_corrige':'Sept quarts : une unité pleine et trois quarts',
 'quarts_enonce':'Demi-droite graduée en quarts de 0 à 3 avec le point A',
 'quarts_corrige':'A, B et C placés : cinq quarts, neuf quarts, onze quarts',
 'unite_enonce':'Bande A partagée en morceaux inégaux, bande B en douzièmes, unités u et v',
 'unite_corrige':'Bande B : sept douzièmes ; la longueur colorée vaut un demi de u et un quart de v',
 'unites_corrige':'Une même longueur : un demi de u égale un quart de v',
 'rubans_enonce':'Unité u partagée en six, rubans AB et CD gradués en sixièmes',
 'rubans_AB':'AB mesure huit sixièmes de u, une unité et deux sixièmes',
 'rubans_CD':'CD mesure treize sixièmes de u, deux unités et un sixième',
 'mosaique_enonce':'Mosaïque de vingt-quatre carreaux',
 'mosaique17_corrige':'Dix-sept carreaux sur vingt-quatre coloriés',
 'mosaique25_corrige':'Vingt-cinq vingt-quatrièmes : une mosaïque pleine et un carreau d’une autre',
 'promenade_enonce':'Chemin de 2 km à 3 km en huitièmes avec la balise P',
 'promenade_corrige':'P à dix-neuf huitièmes de km, F à vingt-trois huitièmes de km',
 'ranger_corrige':'Les trois fractions placées entre les entiers : 61/60, 23/8, 119/30',
 'synthese_enonce':'Portion de demi-droite de 3 à 4 et au-delà, graduée en sixièmes',
 'synthese_bandes':'Vingt-trois sixièmes : trois unités pleines et cinq sixièmes',
 'synthese_corrige':'L à vingt-trois sixièmes, M à vingt-cinq sixièmes'}
for eid,noms in {
 3885:['lecture_enonce','lecture_corrige','sixiemes_corrige','reste_corrige'],
 3886:['onze_enonce','onze_corrige','sept_corrige'],
 3889:['quarts_enonce','quarts_corrige'],
 3892:['unite_enonce','unite_corrige','unites_corrige'],
 3895:['ranger_corrige'],
 3891:['rubans_enonce','rubans_AB','rubans_CD'],
 3899:['mosaique_enonce','mosaique17_corrige','mosaique25_corrige'],
 3903:['promenade_enonce','promenade_corrige'],
 3901:['synthese_enonce','synthese_bandes','synthese_corrige']}.items():
    CORRESPONDANCE['exercices'][str(eid)]={str(i):item('293_'+n,ALT[n]) for i,n in enumerate(noms,1)}
CORRESPONDANCE['cours']['294']['8'] = item('293_cours_decomposer', 'Vingt-six septièmes : trois bandes pleines et cinq septièmes')
CORRESPONDANCE['cours']['294']['9'] = item('293_cours_encadrer', 'Demi-droite en septièmes : 26/7 entre 3 et 4')
CORRESPONDANCE['cours']['294']['10'] = item('293_cours_trois_roles', 'Sept quarts vus comme une partie de bandes, une longueur et un point de la demi-droite')
for eid, alt in {3886: 'Trois bandes en quarts : onze quarts colorés et le quart ajouté pour faire trois',
                 3889: 'Demi-droite en quarts : 7/4 juste avant 2 = 8/4',
                 3892: 'Bande B en douzièmes : 7 colorés, 5 blancs',
                 3893: 'Cinq bandes de six sixièmes et un sixième de plus',
                 3891: 'Ruban de 13 sixièmes de u complété par 5 sixièmes jusqu’à 3 u',
                 3899: 'Mosaïque : 17 carreaux colorés, 7 blancs',
                 3903: 'Chemin de 2 à 3 km en huitièmes : 4 pas de P à F',
                 3901: 'Quatre bandes de six sixièmes : 24 sixièmes font 4 u'}.items():
    _l = CORRESPONDANCE['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = item('293_q4_%d' % eid, alt)

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf8')
    print(f'{len(FIGURES)} figures originales ; correspondance enregistrée.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
