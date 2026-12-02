# -*- coding: utf-8 -*-
"""Figures de la notion 292 (CM2 : multiples et diviseurs), style des livres — refonte du 16/11/2026.

Convention : énoncé = support seul ; corrigé = réponses en vert foncé. Aucun texte posé sur un trait.
Toutes les listes dessinées sont recalculées dans verif_292.py.
"""
import json
from pathlib import Path

FIGURES = {}
PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={font=\otRegular\fontsize{9}{11}\selectfont,text=otNavy,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  sachet/.style={draw=otNavy,line width=.7pt,fill=otSky,rounded corners=3pt},
  sachetV/.style={draw=otGreenDark,line width=.8pt,fill=otGreen!10,rounded corners=3pt},
  carre/.style={draw=otNavy,line width=.5pt,fill=otSky},
  carreV/.style={draw=otGreenDark,line width=.5pt,fill=otGreen!15},
  saut/.style={line width=.7pt,-{Stealth[length=1.5mm]}},
}
"""


def tikz(lignes):
    return '\\begin{tikzpicture}\n' + '\n'.join(lignes) + '\n\\end{tikzpicture}'


def f(v):
    return ('%.3f' % v).rstrip('0').rstrip('.')


# ------------------------------------------------------------------ outils
def jetons(L, x, y, n, cols, col='otNavy', ec=.32, r=.09, forme='rond'):
    for k in range(n):
        cx, cy = x + (k % cols) * ec, y - (k // cols) * ec
        if forme == 'rond':
            L.append(rf'\fill[{col}] ({f(cx)},{f(cy)}) circle ({r});')
        else:
            L.append(rf'\fill[{col}] ({f(cx - r)},{f(cy - r)}) rectangle ({f(cx + r)},{f(cy + r)});')


def sachets(L, nb, par, cols, x0=0, y0=0, col='otNavy', style='sachet', par_ligne=2, forme='rond', second=None):
    """nb sachets contenant chacun `par` jetons (rangés sur `cols` colonnes) ; second = (n, col, forme) ajoutés."""
    rows = -(-par // cols)
    if second:
        rows += -(-second[0] // cols)
    w, h = cols * .32 + .22, rows * .32 + .22
    for s in range(nb):
        x = x0 + (s % par_ligne) * (w + .35)
        y = y0 - (s // par_ligne) * (h + .35)
        L.append(rf'\filldraw[{style}] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y - h)});')
        jetons(L, x + .27, y - .27, par, cols, col)
        if second:
            jetons(L, x + .27, y - .27 - (-(-par // cols)) * .32, second[0], cols, second[1], forme=second[2])
    return w, h


def bonds(L, y, pas, maxi, unite, col, communs=(), etiquette=None, montrer=True):
    """Droite de 0 à maxi ; sauts de `pas` ; multiples écrits sous la droite ; communs entourés en vert."""
    L.append(rf'\draw[otNavy,line width=.7pt,-{{Stealth[length=2mm]}}] (0,{y})--({f(maxi * unite + .45)},{y});')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,{f(y - .1)})--(0,{f(y + .1)});')
    L.append(rf'\node[petit,text=otInk,anchor=north] at (0,{f(y - .15)}) {{$0$}};')
    m = pas
    while m <= maxi:
        x = m * unite
        L.append(rf'\draw[{col},saut] ({f((m - pas) * unite + .04)},{f(y + .06)}) to[out=60,in=120] ({f(x - .04)},{f(y + .06)});')
        L.append(rf'\draw[otNavy,line width=.7pt] ({f(x)},{f(y - .1)})--({f(x)},{f(y + .1)});')
        if montrer:
            c = 'otGreenDark' if m in communs else 'otInk'
            L.append(rf'\node[petit,text={c},anchor=north] at ({f(x)},{f(y - .15)}) {{${m}$}};')
            if m in communs:
                L.append(rf'\draw[otGreenDark,line width=.7pt] ({f(x)},{f(y - .36)}) circle (.25);')
        m += pas
    if etiquette:
        L.append(rf'\node[lab,anchor=west,text={col}] at (0,{f(y + .75)}) {{{etiquette}}};')


def venn(L, titre_g, titre_d, g, c, d, corrige=True):
    cg = 'otNavy'
    L += [r'\draw[otNavy,line width=.8pt,fill=otSky,fill opacity=.6] (0,0) ellipse (2.25 and 1.35);',
          r'\draw[otOrange!85!black,line width=.8pt] (2.6,0) ellipse (2.25 and 1.35);',
          r'\draw[otNavy,line width=.8pt] (0,0) ellipse (2.25 and 1.35);',
          rf'\node[lab,anchor=south] at (-.6,1.4) {{{titre_g}}};',
          rf'\node[lab,anchor=south,text=otOrange!85!black] at (3.2,1.4) {{{titre_d}}};']

    def placer(vals, cx, larg, col):
        n = len(vals)
        lignes = [vals[i:i + 2] for i in range(0, n, 2)]
        for j, lg in enumerate(lignes):
            yy = (len(lignes) - 1) * .27 - j * .54
            for i, v in enumerate(lg):
                xx = cx + (i - (len(lg) - 1) / 2) * larg
                L.append(rf'\node[text={col},font=\large] at ({f(xx)},{f(yy)}) {{${v}$}};')
    placer(g, -.95, .7, cg)
    placer(d, 3.55, .7, 'otOrange!85!black')
    if corrige:
        placer(c, 1.3, .6, 'otGreenDark')
        L.append(r'\node[lab,text=otGreenDark,anchor=north] at (1.3,-1.45) {communs};')


def grille_nombres(L, debut, fin, cols, marques, x0=0, y0=0, c=.6):
    """marques : dict nombre -> couleur de fond."""
    for k, n in enumerate(range(debut, fin + 1)):
        x, y = x0 + (k % cols) * c, y0 - (k // cols) * c
        fond = marques.get(n, 'white')
        L.append(rf'\filldraw[fill={fond},draw=otRule,line width=.5pt] ({f(x)},{f(y)}) rectangle ({f(x + c)},{f(y - c)});')
        L.append(rf'\node[petit,text=otInk] at ({f(x + c / 2)},{f(y - c / 2)}) {{${n}$}};')


def rectangle(L, x, y, a, b, style='carre', c=.3):
    """a colonnes, b lignes ; coin haut-gauche (x, y)."""
    for i in range(a):
        for j in range(b):
            L.append(rf'\filldraw[{style}] ({f(x + i * c)},{f(y - j * c)}) rectangle ({f(x + (i + 1) * c)},{f(y - (j + 1) * c)});')


def rectangles(paires, n, style, col):
    L = []
    y = 0
    for a, b in paires:          # a = longueur (colonnes), b = largeur (lignes)
        c = .3 if a <= 20 else .25
        rectangle(L, 0, y, a, b, style, c)
        L.append(rf'\node[lab,anchor=west,text={col}] at ({f(a * c + .3)},{f(y - b * c / 2)}) {{${b}\times{a}={n}$}};')
        y -= b * c + .45
    return tikz(L)


# ------------------------------------------------------------------ cours
def cours_groupes():
    L = []
    sachets(L, 4, 5, 5, par_ligne=4)
    L.append(r'\node[lab,anchor=north] at (3.85,-1.05) {$4$ sachets de $5$ jetons : $4\times5=20$, aucun jeton ne reste};')
    return tikz(L)


def cours_reste():
    L = []
    w, h = sachets(L, 4, 5, 5, par_ligne=4)
    jetons(L, 4 * (w + .35) + .3, -.27, 3, 1, 'otOrange!85!black')
    L += [r'\node[petit,text=otOrange!85!black,anchor=north] at (7.85,-1.05) {reste $3$};',
          r'\node[lab,anchor=north] at (3.6,-1.05) {$23=4\times5+3$ : le reste n’est pas nul};']
    return tikz(L)


def cours_table6():
    L = []
    bonds(L, 0, 6, 36, .22, 'otNavy', etiquette=r'bonds de $6$ : les multiples de $6$')
    return tikz(L)


def cours_grille():
    L = []
    marques = {n: ('otOrange!45' if n % 10 == 0 else 'otOrange!18') for n in range(1, 41) if n % 5 == 0}
    grille_nombres(L, 1, 40, 10, marques)
    L += [r'\filldraw[fill=otOrange!18,draw=otRule] (0,-2.75) rectangle (.4,-3.0);',
          r'\node[petit,text=otInk,anchor=west] at (.5,-2.875) {finit par $5$ : multiple de $5$};',
          r'\filldraw[fill=otOrange!45,draw=otRule] (0,-3.2) rectangle (.4,-3.45);',
          r'\node[petit,text=otInk,anchor=west] at (.5,-3.325) {finit par $0$ : multiple de $10$ et de $5$};']
    return tikz(L)


def cours_venn():
    L = []
    venn(L, r'diviseurs de $16$', r'diviseurs de $24$', [16], [1, 2, 4, 8], [3, 6, 12, 24])
    return tikz(L)


def cours_bonds34():
    L = []
    bonds(L, 1.6, 3, 24, .32, 'otNavy', communs=(12, 24), etiquette=r'bandes de $3$ cm')
    bonds(L, 0, 4, 24, .32, 'otOrange!85!black', communs=(12, 24), etiquette=r'bandes de $4$ cm')
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (3.84,-.85) {longueurs communes : $12$ cm et $24$ cm};')
    return tikz(L)


# ------------------------------------------------------------------ exercices
def jetons_enonce():
    L = []
    jetons(L, 0, 0, 24, 8, 'otNavy', ec=.36, r=.1)
    L += [r'\node[lab,anchor=north] at (1.26,-1.0) {$24$ jetons};',
          r'\filldraw[sachet] (3.6,.15) rectangle (5.86,-.75);',
          r'\node[petit,text=otMuted] at (4.73,-.3) {$6$ places};',
          r'\node[lab,anchor=north] at (4.73,-1.0) {un sachet};']
    return tikz(L)


def jetons_corrige():
    L = []
    sachets(L, 4, 6, 3, col='otGreenDark', style='sachetV', par_ligne=4)
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (3.0,-1.05) {$4$ sachets de $6$ jetons : $4\times6=24$};')
    return tikz(L)


def carres_enonce(n):
    L = []
    for k in range(n):
        x, y = (k % 9) * .45, -(k // 9) * .45
        L.append(rf'\filldraw[carre] ({f(x)},{f(y)}) rectangle ({f(x + .3)},{f(y - .3)});')
    L.append(rf'\node[lab,anchor=north] at (1.88,{f(-(n - 1) // 9 * .45 - .45)}) {{${n}$ carrés identiques}};')
    return tikz(L)


def sachets_enonce():
    L = []
    jetons(L, 0, 0, 18, 6, 'otNavy', ec=.36, r=.11)
    L.append(r'\node[lab,anchor=north] at (.9,-1.05) {$18$ ronds};')
    jetons(L, 3.0, 0, 24, 8, 'otOrange!85!black', ec=.36, r=.1, forme='carre')
    L.append(r'\node[lab,anchor=north,text=otOrange!85!black] at (4.26,-1.05) {$24$ carrés};')
    return tikz(L)


def sachets_corrige():
    L = []
    sachets(L, 6, 3, 4, col='otNavy', style='sachetV', par_ligne=3, second=(4, 'otOrange!85!black', 'carre'))
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (2.7,-2.15) {$6$ sachets : $3$ ronds et $4$ carrés dans chacun};')
    return tikz(L)


def baguettes_enonce():
    L = []
    for k in range(2):
        L += [rf'\filldraw[fill=otSky,draw=otNavy,line width=.7pt] ({f(k * 1.5)},0) rectangle ({f((k + 1) * 1.5)},.4);',
              rf'\node[petit,text=otInk] at ({f(k * 1.5 + .75)},.2) {{$6$ cm}};']
    L.append(r'\node[text=otNavy,font=\large] at (3.4,.2) {$\ldots$};')
    for k in range(2):
        L += [rf'\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] ({f(k * 2.0)},-.6) rectangle ({f((k + 1) * 2.0)},-.2);',
              rf'\node[petit,text=otInk] at ({f(k * 2.0 + 1.0)},-.4) {{$8$ cm}};']
    L.append(r'\node[text=otOrange!85!black,font=\large] at (4.4,-.4) {$\ldots$};')
    L.append(r'\node[lab,anchor=north] at (2.4,-.8) {chaque chemin : une seule sorte de baguettes};')
    return tikz(L)


def baguettes_corrige():
    L = []
    bonds(L, 1.6, 6, 48, .16, 'otNavy', communs=(24, 48), etiquette=r'baguettes de $6$ cm')
    bonds(L, 0, 8, 48, .16, 'otOrange!85!black', communs=(24, 48), etiquette=r'baguettes de $8$ cm')
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (3.84,-.85) {longueurs communes : $24$ cm et $48$ cm};')
    return tikz(L)


def lampes_corrige():
    L = []
    bonds(L, 1.6, 9, 60, .13, 'otNavy', communs=(36,), etiquette=r'lampe A : toutes les $9$ s')
    bonds(L, 0, 12, 60, .13, 'otOrange!85!black', communs=(36,), etiquette=r'lampe B : toutes les $12$ s')
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (3.9,-.85) {ensemble à $36$ s (entre $1$ s et $60$ s)};')
    return tikz(L)


def venn_2030(corrige):
    L = []
    if corrige:
        venn(L, r'diviseurs de $20$', r'diviseurs de $30$', [4, 20], [1, 2, 5, 10], [3, 6, 15, 30])
    else:
        L += [r'\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (2.4,.9);',
              r'\node[text=otNavy,font=\large] at (1.2,.45) {$20$};',
              r'\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.8pt] (3.2,0) rectangle (5.6,.9);',
              r'\node[text=otOrange!85!black,font=\large] at (4.4,.45) {$30$};',
              r'\node[lab,anchor=north] at (2.8,-.15) {chercher les nombres qui divisent les deux};']
    return tikz(L)


def venn_1824():
    L = []
    venn(L, r'diviseurs de $18$', r'diviseurs de $24$', [9, 18], [1, 2, 3, 6], [4, 8, 12, 24])
    return tikz(L)


# ------------------------------------------------------------------ inventaire
FIGURES['292_cours_groupes'] = cours_groupes()
FIGURES['292_cours_reste'] = cours_reste()
FIGURES['292_cours_table6'] = cours_table6()
FIGURES['292_cours_grille'] = cours_grille()
FIGURES['292_cours_rectangles'] = rectangles([(12, 1), (6, 2), (4, 3)], 12, 'carre', 'otNavy')
FIGURES['292_cours_venn'] = cours_venn()
FIGURES['292_cours_bandes'] = cours_bonds34()
FIGURES['292_jetons_enonce'] = jetons_enonce()
FIGURES['292_jetons_corrige'] = jetons_corrige()
FIGURES['292_rectangles_enonce'] = carres_enonce(18)
FIGURES['292_rectangles_corrige'] = rectangles([(18, 1), (9, 2), (6, 3)], 18, 'carreV', 'otGreenDark')
FIGURES['292_rectangles20_corrige'] = rectangles([(20, 1), (10, 2), (5, 4)], 20, 'carreV', 'otGreenDark')
FIGURES['292_listes_enonce'] = venn_2030(False)
FIGURES['292_listes_corrige'] = venn_2030(True)
FIGURES['292_sachets_enonce'] = sachets_enonce()
FIGURES['292_sachets_corrige'] = sachets_corrige()
FIGURES['292_venn1824_corrige'] = venn_1824()
FIGURES['292_bandes_enonce'] = baguettes_enonce()
FIGURES['292_bandes_corrige'] = baguettes_corrige()
FIGURES['292_lampes_corrige'] = lampes_corrige()


# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

def q4_3864():
    L = []
    y = 0
    for a, b in [(12, 2), (8, 3), (6, 4)]:
        rectangle(L, 0, y, a, b, 'carreV', .28)
        L.append(rf'\node[lab,anchor=west,text=otGreenDark] at ({f(a * .28 + .3)},{f(y - b * .14)}) {{${b}\times{a}=24$}};')
        y -= b * .28 + .4
    L.append(rf'\node[lab,anchor=north,text=otGreenDark] at (2.6,{f(y + .1)}) {{tailles possibles : $2$, $3$, $4$, $6$, $8$ et $12$}};')
    return tikz(L)


def q4_3865():
    L = [r'\node[lab,anchor=south] at (3.0,.55) {chiffre des unités du nombre $13\ldots$};']
    for d in range(10):
        x = d * .63
        if d == 0:
            st, tc = 'fill=otOrange!18,draw=otOrange!85!black', 'otOrange!85!black'
        elif d % 2 == 0:
            st, tc = 'fill=otGreen!15,draw=otGreenDark', 'otGreenDark'
        else:
            st, tc = 'fill=white,draw=otRule', 'otMuted'
        L += [rf'\filldraw[{st},line width=.7pt,rounded corners=2pt] ({f(x)},.42) rectangle ({f(x + .5)},-.08);',
              rf'\node[text={tc},font=\large] at ({f(x + .25)},.17) {{${d}$}};']
    L += [r'\node[petit,text=otOrange!85!black,anchor=north,align=center] at (.25,-.2) {écarté : $130$\\est divisible par $10$};',
          r'\node[lab,text=otGreenDark,anchor=north] at (3.9,-1.0) {chiffres pairs gardés : $132$, $134$, $136$, $138$};']
    return tikz(L)


def q4_3871():
    L = []
    bonds(L, 1.7, 6, 60, .11, 'otGreenDark', communs=(60,), etiquette=r'bonds de $6$ : on tombe juste sur $60$')
    bonds(L, 0, 9, 63, .11, 'otNavy', etiquette=r'bonds de $9$ : on passe de $54$ à $63$')
    L += [r'\draw[otOrange!85!black,line width=1.1pt] (6.6,-.16)--(6.6,.16);',
          r'\draw[otOrange!85!black,line width=1.3pt] (5.94,-.85)--(6.6,-.85);',
          r'\draw[otOrange!85!black,line width=.7pt] (5.94,-.75)--(5.94,-.95);',
          r'\draw[otOrange!85!black,line width=.7pt] (6.6,-.75)--(6.6,-.95);',
          r'\node[petit,text=otOrange!85!black,anchor=north] at (6.27,-.95) {de $54$ à $60$ : reste $6$};',
          r'\node[lab,text=otGreenDark,anchor=north] at (3.0,-1.35) {$60=6\times10$ ; $60=9\times6+6$};']
    return tikz(L)


def q4_3873():
    L = []
    y = 0
    for n, a, b, col, st in [(21, 7, 3, 'otNavy', 'carre'), (27, 9, 3, 'otNavy', 'carre'),
                             (23, 23, 1, 'otGreenDark', 'carreV'), (29, 29, 1, 'otGreenDark', 'carreV')]:
        rectangle(L, 0, y, a, b, st, .2)
        txt = rf'${b}\times{a}={n}$' if b > 1 else rf'${n}$ : une seule ligne'
        L.append(rf'\node[lab,anchor=west,text={col}] at ({f(a * .2 + .25)},{f(y - b * .1)}) {{{txt}}};')
        y -= b * .2 + .38
    L.append(rf'\node[lab,anchor=north,text=otGreenDark] at (3.6,{f(y + .05)}) {{deux diviseurs seulement : $23$ et $29$}};')
    return tikz(L)


def q4_3874():
    L = []
    sachets(L, 10, 2, 3, col='otNavy', style='sachetV', par_ligne=5, second=(3, 'otOrange!85!black', 'rond'))
    L += [r'\fill[otNavy] (0,-2.4) circle (.09);', r'\node[petit,text=otInk,anchor=west] at (.15,-2.4) {bille};',
          r'\fill[otOrange!85!black] (1.3,-2.4) circle (.09);', r'\node[petit,text=otInk,anchor=west] at (1.45,-2.4) {calot};',
          r'\node[lab,text=otGreenDark,anchor=north] at (3.8,-2.65) {$10$ sacs : $10\times2=20$ billes et $10\times3=30$ calots};']
    return tikz(L)


def q4_3879():
    L = [r'\node[lab,anchor=south] at (3.6,.65) {$1\,375$ objets rangés par paquets de $5$};']
    x = 0
    for w, haut, bas in [(3.4, r'$1\,000$', r'$200$ paquets'), (2.3, r'$350$', r'$70$ paquets'), (1.5, r'$25$', r'$5$ paquets')]:
        L += [rf'\filldraw[fill=otSky,draw=otNavy,line width=.8pt] ({f(x)},0) rectangle ({f(x + w)},.55);',
              rf'\node[lab] at ({f(x + w / 2)},.275) {{{haut}}};',
              rf'\node[petit,text=otGreenDark,anchor=north] at ({f(x + w / 2)},-.12) {{{bas}}};']
        x += w + .2
    L.append(r'\node[lab,text=otGreenDark,anchor=north] at (3.6,-.6) {$200+70+5=275$ paquets ; $275\times5=1\,375$};')
    return tikz(L)


def q4_3881():
    L = []
    w, h = sachets(L, 4, 4, 2, col='otNavy', style='sachetV', par_ligne=4)
    jetons(L, 4 * (w + .35) + .25, -.27, 2, 1, 'otOrange!85!black', r=.11)
    L += [rf'\node[petit,text=otOrange!85!black,anchor=north] at ({f(4 * (w + .35) + .25)},-.75) {{reste $2$}};',
          r'\node[lab,text=otGreenDark,anchor=north] at (2.4,-1.15) {$18=4\times4+2$ : $4$ ne divise pas $18$};']
    return tikz(L)


def q4_3882():
    L = []
    u = .14
    for k in range(8):
        L += [rf'\filldraw[fill=otSky,draw=otNavy,line width=.7pt] ({f(k * 6 * u)},.6) rectangle ({f((k + 1) * 6 * u)},1.0);',
              rf'\node[petit,text=otInk] at ({f(k * 6 * u + 3 * u)},.8) {{$6$}};']
    for k in range(6):
        L += [rf'\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] ({f(k * 8 * u)},0) rectangle ({f((k + 1) * 8 * u)},.4);',
              rf'\node[petit,text=otInk] at ({f(k * 8 * u + 4 * u)},.2) {{$8$}};']
    L += [r'\node[petit,text=otNavy,anchor=west] at (6.87,.8) {$8$ baguettes};',
          r'\node[petit,text=otOrange!85!black,anchor=west] at (6.87,.2) {$6$ baguettes};',
          r'\draw[otGreenDark,line width=.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-.3)--(6.72,-.3);',
          r'\node[lab,text=otGreenDark,anchor=north] at (3.36,-.42) {$48$ cm : $8\times6=48$ et $6\times8=48$};']
    return tikz(L)


def q4_3884():
    L = [r'\node[lab,anchor=south] at (1.1,.6) {billet $3\,450$};']
    for i, c in enumerate('3450'):
        st = 'fill=otGreen!15,draw=otGreenDark' if i == 3 else 'fill=otSky,draw=otNavy'
        tc = 'otGreenDark' if i == 3 else 'otNavy'
        L += [rf'\filldraw[{st},line width=.8pt,rounded corners=2pt] ({f(i * .6)},.45) rectangle ({f(i * .6 + .5)},-.15);',
              rf'\node[text={tc},font=\large] at ({f(i * .6 + .25)},.15) {{${c}$}};']
    L.append(r'\node[petit,text=otGreenDark,anchor=north] at (2.05,-.25) {unités};')
    for j, s in enumerate([r'par $2$ : oui, $0$ est pair', r'par $5$ : oui, il finit par $0$', r'par $10$ : oui, il finit par $0$']):
        L.append(rf'\node[lab,text=otGreenDark,anchor=west] at (3.1,{f(.55 - j * .5)}) {{{s}}};')
    return tikz(L)


for _k in ('3864', '3865', '3871', '3873', '3874', '3879', '3881', '3882', '3884'):
    FIGURES['292_q4_' + _k] = globals()['q4_' + _k]()


def item(nom, alt):
    return {'fichier': nom + '.png', 'alt': alt}


CORRESPONDANCE = {
    'cours': {'293': {
        '1': item('292_cours_groupes', 'Vingt jetons rangés en quatre sachets de cinq, sans reste'),
        '2': item('292_cours_reste', 'Vingt-trois jetons : quatre sachets de cinq et un reste de trois'),
        '3': item('292_cours_table6', 'Bonds de six sur une droite : 6, 12, 18, 24, 30, 36'),
        '4': item('292_cours_grille', 'Nombres de 1 à 40 : les multiples de 5 et de 10 forment des colonnes'),
        '5': item('292_cours_rectangles', 'Les trois rectangles de douze carrés : 1 sur 12, 2 sur 6, 3 sur 4'),
        '6': item('292_cours_venn', 'Diviseurs de 16 et de 24 ; communs : 1, 2, 4, 8'),
        '7': item('292_cours_bandes', 'Bonds de 3 et de 4 jusqu’à 24 ; longueurs communes 12 et 24')}},
    'fiches': {'231': {
        '1': item('292_cours_rectangles', 'Les trois rectangles de douze carrés'),
        '2': item('292_cours_venn', 'Diviseurs communs de 16 et de 24')}},
    'exercices': {},
}
EXOS = {
    3864: [('292_jetons_enonce', 'Vingt-quatre jetons et un sachet de six places'),
           ('292_jetons_corrige', 'Quatre sachets de six jetons')],
    3866: [('292_rectangles_enonce', 'Dix-huit carrés identiques'),
           ('292_rectangles_corrige', 'Les trois rectangles de dix-huit carrés'),
           ('292_rectangles20_corrige', 'Les trois rectangles de vingt carrés')],
    3874: [('292_listes_enonce', 'Les nombres 20 et 30 à comparer'),
           ('292_listes_corrige', 'Diviseurs de 20 et de 30 ; communs : 1, 2, 5, 10')],
    3881: [('292_sachets_enonce', 'Dix-huit autocollants ronds et vingt-quatre carrés'),
           ('292_venn1824_corrige', 'Diviseurs de 18 et de 24 ; communs : 1, 2, 3, 6'),
           ('292_sachets_corrige', 'Six sachets de trois ronds et quatre carrés')],
    3882: [('292_bandes_enonce', 'Baguettes de 6 cm et de 8 cm alignées'),
           ('292_bandes_corrige', 'Bonds de 6 et de 8 jusqu’à 48 ; longueurs communes 24 et 48')],
    3884: [('292_lampes_corrige', 'Clignotements toutes les 9 s et toutes les 12 s ; ensemble à 36 s')],
}
for eid, alt in {3864: 'Rectangles de 24 carrés : 2 sur 12, 3 sur 8, 4 sur 6 ; tailles 2, 3, 4, 6, 8, 12',
                 3865: 'Chiffres des unités : 2, 4, 6, 8 gardés, 0 écarté car 130 est divisible par 10',
                 3871: 'Bonds de 6 qui tombent sur 60, bonds de 9 qui passent de 54 à 63 avec un reste de 6',
                 3873: 'Rectangles 3 sur 7 et 3 sur 9 ; 23 et 29 ne forment qu’une seule ligne',
                 3874: 'Dix sacs contenant chacun 2 billes et 3 calots',
                 3879: '1 375 découpé en 1 000, 350 et 25 : 200, 70 et 5 paquets',
                 3881: 'Quatre sachets de quatre ronds et deux ronds qui restent',
                 3882: 'Chemin de 48 cm : 8 baguettes de 6 cm ou 6 baguettes de 8 cm',
                 3884: 'Billet 3 450 : chiffre des unités 0, divisible par 2, 5 et 10'}.items():
    EXOS.setdefault(eid, []).append(('292_q4_%d' % eid, alt))

for eid, lst in EXOS.items():
    CORRESPONDANCE['exercices'][str(eid)] = {str(i): item(n, a) for i, (n, a) in enumerate(lst, 1)}

if __name__ == '__main__':
    (Path(__file__).parent / 'correspondance.json').write_text(json.dumps(CORRESPONDANCE, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{len(FIGURES)} figures ; correspondances écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
