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
for eid, lst in EXOS.items():
    CORRESPONDANCE['exercices'][str(eid)] = {str(i): item(n, a) for i, (n, a) in enumerate(lst, 1)}

if __name__ == '__main__':
    (Path(__file__).parent / 'correspondance.json').write_text(json.dumps(CORRESPONDANCE, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{len(FIGURES)} figures ; correspondances écrites.')
