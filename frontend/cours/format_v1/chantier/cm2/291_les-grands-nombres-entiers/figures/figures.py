# -*- coding: utf-8 -*-
"""Figures de la notion 291 (CM2 : les grands nombres entiers), style des livres — refonte du 16/11/2026.

Convention : énoncé = support seul ; corrigé = réponses en vert foncé. Aucun texte posé sur un trait.
Les données des graduations (LIGNES) sont relues par verif_291.py.
"""
import json
from pathlib import Path

FIGURES = {}
PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={font=\otRegular\fontsize{9}{11}\selectfont,text=otNavy,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  grad/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,anchor=north,inner sep=1pt},
  gradV/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otGreenDark,anchor=north,inner sep=1pt},
  fleche/.style={otMuted,line width=.7pt,-{Stealth[length=1.8mm]}},
  flecheV/.style={otGreenDark,line width=.8pt,-{Stealth[length=1.8mm]}},
  carton/.style={draw=otNavy,line width=.7pt,fill=otOrange!22,rounded corners=1pt},
  cellule/.style={draw=otNavy,line width=.7pt,fill=otSky,rounded corners=2pt},
  accol/.style={otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
}
"""


def nombre(n):
    return r'\,'.join(f'{n:,}'.split(','))


def tikz(lignes):
    return '\\begin{tikzpicture}\n' + '\n'.join(lignes) + '\n\\end{tikzpicture}'


# ------------------------------------------------------------------ tableau de numération
def tableau(lignes, surligne=None, legende=True):
    """lignes : liste de (étiquette ou None, nombre ou None, couleur des chiffres).
    surligne : {indice de ligne: [colonnes 0..8]} cases à fond orange clair."""
    surligne = surligne or {}
    w, h = .7, .62
    nl = len(lignes)
    L = []
    for i, nom in enumerate(['Millions', 'Milliers', 'Unités simples']):
        x = i * 3 * w
        L += [rf'\fill[otSky] ({x},0) rectangle ({x + 3 * w},.55);',
              rf'\node[lab] at ({x + 1.5 * w},.85) {{{nom}}};']
        for j, t in enumerate(['c', 'd', 'u']):
            L.append(rf'\node[lab] at ({x + (j + .5) * w},.28) {{{t}}};')
    for r, (etiq, n, coul) in enumerate(lignes):
        y0 = -(r + 1) * h
        for col in surligne.get(r, []):
            L.append(rf'\fill[otOrange!30] ({col * w},{y0}) rectangle ({(col + 1) * w},{y0 + h});')
        if etiq:
            L.append(rf'\node[lab,anchor=east,text={coul}] at (-.12,{y0 + h / 2}) {{{etiq}}};')
        if n is not None:
            s = str(n).zfill(9)
            debut = len(s) - len(str(n))
            for k, c in enumerate(s):
                if k >= debut:
                    L.append(rf'\node[text={coul},font=\large] at ({(k + .5) * w},{y0 + h / 2}) {{${c}$}};')
    bas = -nl * h
    for k in range(10):
        epais = '.65pt' if k % 3 == 0 else '.4pt'
        coul = 'otNavy' if k % 3 == 0 else 'otRule'
        L.append(rf'\draw[{coul},line width={epais}] ({k * w},{bas})--({k * w},.55);')
    L.append(rf'\draw[otNavy,line width=.65pt] (0,{bas}) rectangle ({9 * w},.55);')
    for r in range(1, nl):
        L.append(rf'\draw[otRule,line width=.4pt] (0,{-r * h})--({9 * w},{-r * h});')
    L.append(rf'\draw[otNavy,line width=.5pt] (0,0)--({9 * w},0);')
    if legende:
        L.append(rf'\node[petit,text=otMuted,anchor=north] at ({4.5 * w},{bas - .2}) {{c : centaines ; d : dizaines ; u : unités}};')
    return tikz(L)


# ------------------------------------------------------------------ demi-droite graduée
# clé : (début, pas, nombre d'intervalles, étiquettes données (indices), points énoncé, points corrigé)
LIGNES = {
    'cours_droite': (2_000_000, 200_000, 5, [0, 5], {'A': 2}, {'A': 2, 'B': 4}),
    'unites': (350, 1, 6, [0, 6], {'A': 4}, {'A': 4}),
    'milliers': (120_000, 1_000, 6, [0, 6], {}, {'B': 5}),
    'millions': (3_000_000, 200_000, 5, [0, 5], {'C': 3}, {'C': 3, 'D': 4}),
    'musee': (42_500_000, 100_000, 5, [0, 5], {'P': 3}, {'P': 3, 'Q': 1}),
}


def droite(cle, corrige=False, largeur=8.2):
    debut, pas, n, donnees, pts_e, pts_c = LIGNES[cle]
    d = largeur / n
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2.2mm]}}] (-.3,0)--({largeur + .75},0);']
    for k in range(n + 1):
        L.append(rf'\draw[otNavy,line width=.7pt] ({k * d},-.11)--({k * d},.11);')
        if k in donnees:
            L.append(rf'\node[grad] at ({k * d},-.2) {{${nombre(debut + k * pas)}$}};')
        elif corrige:
            L.append(rf'\node[gradV] at ({k * d},-.2) {{${nombre(debut + k * pas)}$}};')
    pts = pts_c if corrige else pts_e
    for lettre, k in pts.items():
        nouveau = corrige and lettre not in pts_e
        col = 'otGreenDark' if nouveau else 'otNavy'
        L += [rf'\fill[{col}] ({k * d},0) circle (2.6pt);',
              rf'\node[anchor=south,text={col},font=\large] at ({k * d},.2) {{${lettre}$}};']
    if corrige:
        L.append(rf'\node[gradV,font=\otRegular\fontsize{{9}}{{11}}\selectfont] at ({largeur / 2},-.9) {{un intervalle (un pas) vaut ${nombre(pas)}$}};')
    return tikz(L)


# ------------------------------------------------------------------ tuiles d'échange (cours)
def echanges():
    L = []
    w, h = 1.3, .6
    for i in range(10):
        x = (i % 5) * (w + .12)
        y = 0 if i < 5 else -(h + .12)
        L += [rf'\filldraw[cellule] ({x},{y}) rectangle ({x + w},{y + h});',
              rf'\node[petit,text=otInk] at ({x + w / 2},{y + h / 2}) {{$100\,000$}};']
    larg = 5 * (w + .12) - .12
    bas = -(h + .12) - .15
    L.append(rf'\draw[accol] ({larg},{bas})--(0,{bas});')
    L += [rf'\node[lab,anchor=north] at ({larg / 2},{bas - .3}) {{dix centaines de mille : $10\times100\,000$}};',
          rf'\node[lab,anchor=north,text=otGreenDark] at ({larg / 2},{bas - .85}) {{$=1\,000\,000=$ un million $=1\,000$ milliers}};']
    return tikz(L)


# ------------------------------------------------------------------ compteur à cases
def compteur(L, n, x0, y, coul='otInk', nb=None, vide=False):
    s = str(n)
    nb = nb or len(s)
    s = s.rjust(nb)
    x = x0
    for k, c in enumerate(s):
        if k and (nb - k) % 3 == 0:
            x += .18
        L.append(rf'\filldraw[cellule] ({x},{y}) rectangle ({x + .5},{y + .62});')
        if not vide and c != ' ':
            L.append(rf'\node[text={coul},font=\large] at ({x + .25},{y + .31}) {{${c}$}};')
        x += .56
    return x


def compteur_cours():
    L = []
    compteur(L, 999_999, 0, 0, nb=7)
    L += [r'\node[lab,anchor=east] at (-.15,.31) {Avant};',
          r'\draw[fleche] (2.1,-.15)--(2.1,-1.0);',
          r'\node[lab,anchor=west] at (2.25,-.58) {$+1$};']
    compteur(L, 1_000_000, 0, -1.7, 'otGreenDark', nb=7)
    L += [r'\node[lab,anchor=east,text=otGreenDark] at (-.15,-1.39) {Après};',
          r'\node[petit,text=otMuted,anchor=north] at (2.1,-1.95) {les six $9$ deviennent des $0$ ;};',
          r'\node[petit,text=otMuted,anchor=north] at (2.1,-2.35) {un $1$ apparaît au rang des millions};']
    return tikz(L)


def compteur_exo(corrige):
    L = []
    if not corrige:
        compteur(L, 9_999_500, 0, 0, nb=8)
        L += [r'\node[lab,anchor=east] at (-.15,.31) {Affichage};',
              r'\draw[fleche] (2.3,-.15)--(2.3,-1.0);',
              r'\node[lab,anchor=west] at (2.45,-.58) {$+\,800$ visites};']
        compteur(L, 0, 0, -1.7, nb=8, vide=True)
        L.append(r'\node[lab,anchor=east] at (-.15,-1.39) {Nouvel affichage};')
        return tikz(L)
    rangs = [(9_999_500, 'otInk', 'Départ'), (10_000_000, 'otGreenDark', 'Cap atteint'), (10_000_300, 'otGreenDark', 'Arrivée')]
    for i, (n, c, t) in enumerate(rangs):
        y = -i * 1.7
        compteur(L, n, 0, y, c, nb=8)
        L.append(rf'\node[lab,anchor=east,text={c}] at (-.15,{y + .31}) {{{t}}};')
        if i:
            L += [rf'\draw[flecheV] (2.3,{y + 1.55})--(2.3,{y + .7});',
                  rf'\node[lab,anchor=west,text=otGreenDark] at (2.45,{y + 1.12}) {{${"+\\,500" if i == 1 else "+\\,300"}$}};']
    return tikz(L)


# ------------------------------------------------------------------ échange (tableau avant / après)
def echange(corrige):
    L = []
    cols = ['Millions', 'Milliers', 'Unités']
    w, h = 1.8, .7
    for j, c in enumerate(cols):
        L += [rf'\filldraw[fill=otSky,draw=otNavy,line width=.6pt] ({j * w},0) rectangle ({(j + 1) * w},{h});',
              rf'\node[lab] at ({(j + .5) * w},{h / 2}) {{{c}}};']
    lignes = [('Avant', ['$4$', r'$1\,008$', '$75$'], 'otInk'),
              ('Après', ['$5$', '$8$', '$75$'] if corrige else [r'$\ldots$', r'$\ldots$', '$75$'], 'otGreenDark' if corrige else 'otInk')]
    for i, (t, vals, c) in enumerate(lignes):
        y = -(i + 1) * h - i * .9
        L.append(rf'\node[lab,anchor=east] at (-.15,{y + h / 2}) {{{t}}};')
        for j, v in enumerate(vals):
            L += [rf'\draw[otNavy,line width=.6pt] ({j * w},{y}) rectangle ({(j + 1) * w},{y + h});',
                  rf'\node[text={c},font=\large] at ({(j + .5) * w},{y + h / 2}) {{{v}}};']
    # flèche courbe des milliers vers les millions, dans l'espace entre les deux lignes
    L.append(rf'\node[petit,text={"otGreenDark" if corrige else "otNavy"}] at ({1.5 * w},{-h - .45}) {{échange : $1\,000$ milliers contre $1$ million}};')
    if corrige:
        L.append(rf'\node[lab,text=otGreenDark,anchor=north] at ({1.5 * w},{-2 * h - 1.1}) {{Nombre total : $5\,008\,075$}};')
    return tikz(L)


# ------------------------------------------------------------------ cartons
def stock(corrige):
    L = []
    def carton(x):
        L.extend([rf'\filldraw[carton] ({x},0) rectangle ({x + 1.05},.8);',
                  rf'\draw[otNavy,line width=.5pt] ({x},.6)--({x + 1.05},.6);',
                  rf'\node[petit,text=otInk] at ({x + .525},.3) {{$1\,000$}};'])
    for i in range(3):
        carton(i * 1.25)
    L.append(r'\node[text=otNavy,font=\large] at (4.0,.4) {$\ldots$};')
    carton(4.55)
    L.append(r'\draw[accol] (5.6,-.15)--(0,-.15);')
    L.append(r'\node[petit,text=otMuted,anchor=south] at (2.8,1.0) {un carton plein contient $1\,000$ brochures};')
    for k in range(4):
        L.append(rf'\filldraw[fill=white,draw=otMuted,line width=.5pt] ({.1 + k * .06},{-2.0 + k * .08}) rectangle ({.9 + k * .06},{-1.45 + k * .08});')
    if corrige:
        L += [r'\node[lab,text=otGreenDark,anchor=north] at (2.8,-.45) {$2\,507$ cartons pleins : $2\,507\,000$ brochures};',
              r'\node[lab,text=otGreenDark,anchor=west] at (1.35,-1.6) {$350$ brochures à part};']
    else:
        L += [r'\node[lab,anchor=north] at (2.8,-.45) {combien de cartons pleins ?};',
              r'\node[lab,anchor=west] at (1.35,-1.6) {combien de brochures à part ?};']
    return tikz(L)


# ------------------------------------------------------------------ cartes chiffres
def cartes(corrige=False):
    L = []
    rows = [('Cartes disponibles', '508291', 'otNavy')]
    if corrige:
        rows += [('Plus grand numéro', '985210', 'otGreenDark'), ('Plus petit numéro', '102589', 'otGreenDark')]
    for j, (titre, chiffres, col) in enumerate(rows):
        y = -j * 1.7
        L.append(rf'\node[lab,anchor=south,text={col}] at (2.5,{y + .5}) {{{titre}}};')
        for i, c in enumerate(chiffres):
            L += [rf'\filldraw[draw={col},line width=.8pt,rounded corners=2pt,fill=otSky] ({i - .33},{y - .38}) rectangle ({i + .33},{y + .38});',
                  rf'\node[text={col},font=\large] at ({i},{y}) {{${c}$}};']
    return tikz(L)


# ------------------------------------------------------------------ encadrements
def encadrement_cours():
    largeur, n = 8.6, 10
    d = largeur / n
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2.2mm]}}] (-.3,0)--({largeur + .7},0);']
    for k in range(n + 1):
        L.append(rf'\draw[otNavy,line width={".9pt" if k in (0, 10) else ".6pt"}] ({k * d},-.11)--({k * d},.11);')
    L += [rf'\node[grad] at (0,-.2) {{$8\,000\,000$}};',
          rf'\node[grad] at ({largeur},-.2) {{$9\,000\,000$}};',
          rf'\node[gradV] at ({2 * d},-.2) {{$8\,200\,000$}};',
          rf'\node[gradV] at ({3 * d},-.75) {{$8\,300\,000$}};',
          rf'\draw[otGreenDark,line width=.4pt] ({3 * d},-.13)--({3 * d},-.72);']
    x = 2.46315 * d
    L += [rf'\fill[otOrange!85!black] ({x},0) circle (2.6pt);',
          rf'\node[lab,anchor=south,text=otOrange!85!black] at ({x},.25) {{$8\,246\,315$}};',
          rf'\node[petit,text=otMuted,anchor=north] at ({largeur / 2},-1.25) {{un intervalle vaut $100\,000$}};']
    return tikz(L)


def encadrement_exo():
    largeur, n = 8.6, 10
    d = largeur / n
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2.2mm]}}] (-.3,0)--({largeur + .7},0);']
    for k in range(n + 1):
        L.append(rf'\draw[otNavy,line width={".9pt" if k in (0, 10) else ".6pt"}] ({k * d},-.11)--({k * d},.11);')
    L += [rf'\node[gradV] at (0,-.2) {{$7\,800\,000$}};',
          rf'\node[gradV] at ({largeur},-.2) {{$7\,810\,000$}};']
    for lettre, v, c in [('N', 2.54, 'otNavy'), ('M', 3.4, 'otGreenDark')]:
        L += [rf'\fill[{c}] ({v * d},0) circle (2.6pt);',
              rf'\node[anchor=south,text={c},font=\large] at ({v * d},.2) {{${lettre}$}};']
    L += [rf'\node[petit,text=otNavy,anchor=north] at ({largeur / 2},-.75) {{$N$ : $7\,802\,540$}};',
          rf'\node[petit,text=otGreenDark,anchor=north] at ({largeur / 2},-1.2) {{$M$ : $7\,803\,400$ (un choix possible)}};',
          rf'\node[petit,text=otMuted,anchor=north] at ({largeur / 2},-1.65) {{un intervalle vaut $1\,000$}};']
    return tikz(L)


# ------------------------------------------------------------------ figures
N_CLASSES = 24_306_081
FIGURES['291_cours_classes'] = tableau([(None, N_CLASSES, 'otInk')])
FIGURES['291_cours_echanges'] = echanges()
FIGURES['291_cours_compteur'] = compteur_cours()
FIGURES['291_cours_comparer'] = tableau([('premier', 24_306_081, 'otInk'), ('second', 24_360_081, 'otInk')],
                                        surligne={0: [4], 1: [4]})
FIGURES['291_cours_encadrer'] = encadrement_cours()
FIGURES['291_cours_droite'] = droite('cours_droite', True)
FIGURES['291_tableau_enonce'] = tableau([(None, None, 'otInk')])
FIGURES['291_lecture_corrige'] = tableau([(None, 7_008_030, 'otGreenDark')])
FIGURES['291_rangs_corrige'] = tableau([(None, 406_072_018, 'otGreenDark')], surligne={0: [4]})
FIGURES['291_echange_enonce'] = echange(False)
FIGURES['291_echange_corrige'] = echange(True)
RANGEMENT = [('D', 3_400_520), ('C', 3_405_020), ('A', 3_405_200), ('E', 3_450_020), ('B', 3_450_200)]
FIGURES['291_ranger_corrige'] = tableau([(e, n, 'otGreenDark') for e, n in RANGEMENT],
                                        surligne={0: [4, 5], 1: [4, 5, 6], 2: [4, 5, 6], 3: [4, 5, 6], 4: [4, 5, 6]})
FIGURES['291_encadrer_corrige'] = encadrement_exo()
for cle in ['unites', 'milliers', 'millions', 'musee']:
    for corrige in (False, True):
        FIGURES[f'291_{cle}_' + ('corrige' if corrige else 'enonce')] = droite(cle, corrige)
FIGURES['291_stock_enonce'] = stock(False)
FIGURES['291_stock_corrige'] = stock(True)
FIGURES['291_compteur_enonce'] = compteur_exo(False)
FIGURES['291_compteur_corrige'] = compteur_exo(True)
FIGURES['291_cartes_enonce'] = cartes()
FIGURES['291_cartes_corrige'] = cartes(True)


# ------------------------------------------------------------------ reprise des schémas (16/11 soir)
def ligne_libre(debut, fin, points, titre, notes, largeur=8.2):
    """points : liste de (valeur, nom, couleur, au-dessus?) ; graduation non régulière."""
    L = [rf'\node[lab] at ({largeur / 2},1.35) {{{titre}}};',
         rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2.2mm]}}] (-.3,0)--({largeur + .6},0);']
    for v, nom, col, haut in points:
        x = (v - debut) / (fin - debut) * largeur
        L += [rf'\draw[{col},line width=.8pt] ({x},-.12)--({x},.12);', rf'\fill[{col}] ({x},0) circle (2.4pt);']
        if haut:
            L.append(rf'\node[anchor=south,text={col},font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({x},.2) {{{nom}}};')
        else:
            L.append(rf'\node[anchor=north,text={col},font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({x},-.2) {{{nom}}};')
    for j, s in enumerate(notes):
        L.append(rf'\node[lab,text=otGreenDark] at ({largeur / 2},{-1.05 - .55 * j}) {{{s}}};')
    return tikz(L)


def blocs_millions():
    L = [r'\node[lab] at (3.9,1.6) {Trois millions};']
    for b in range(3):
        x0 = b * 2.7
        L.append(rf'\draw[otNavy,line width=.8pt,fill=otSky] ({x0},0) rectangle ({x0 + 2.3},1);')
        for k in range(1, 10):
            L.append(rf'\draw[otGreenDark,line width=.5pt] ({x0 + k * .23},0)--({x0 + k * .23},1);')
        L.append(rf'\node[lab] at ({x0 + 1.15},-.3) {{1 million}};')
    L += [r'\node[lab,text=otGreenDark] at (3.9,-.95) {Chaque bande : 10 centaines de mille};',
          r'\node[lab,text=otGreenDark] at (3.9,-1.5) {$3\times10=30$ centaines de mille ; $3\times1\,000=3\,000$ milliers};']
    return tikz(L)


def palettes():
    L = [r'\node[lab] at (4.1,1.9) {2 507 cartons de 1 000 brochures};']
    for b in range(2):
        x0 = b * 3.0
        L += [rf'\draw[otGreenDark,line width=.8pt,fill=otGreenDark!10] ({x0},0) rectangle ({x0 + 2.6},1.3);',
              rf'\node[lab,text=otGreenDark] at ({x0 + 1.3},.85) {{palette}};',
              rf'\node[lab,text=otGreenDark] at ({x0 + 1.3},.4) {{1 000 cartons}};']
    L += [r'\draw[otNavy,line width=.8pt,fill=otOrange!22] (6.1,0) rectangle (8.4,.8);', r'\node[lab] at (7.25,.4) {507 cartons};',
          r'\node[lab,text=otGreenDark] at (4.1,-.5) {$2\,507=2\times1\,000+507$};',
          r'\node[lab,text=otGreenDark] at (4.1,-1.05) {Une palette : $1\,000\times1\,000=1\,000\,000$ brochures};']
    return tikz(L)


def cartes_q4():
    L = [r'\node[lab,anchor=south] at (2.5,.55) {Le 5 aux unités, les autres du plus grand au plus petit};']
    for i, c in enumerate('982105'):
        col = 'otOrange' if c == '5' and i == 5 else 'otGreenDark'
        L += [rf'\filldraw[draw={col},line width=.8pt,rounded corners=2pt,fill=otSky] ({i - .33},-.38) rectangle ({i + .33},.38);',
              rf'\node[text={col},font=\large] at ({i},0) {{${c}$}};']
    L.append(r'\node[lab,text=otGreenDark] at (2.5,-.9) {Plus grand numéro terminé par 5 : $982\,105$};')
    return tikz(L)


FIGURES['291_cours_recomposer'] = tableau([(None, 5_070_030, 'otGreenDark')])
FIGURES['291_cours_echange_classes'] = tableau([(None, 3_004_015, 'otGreenDark')])
FIGURES['291_q4_3843'] = tableau([(None, 90_300_006, 'otGreenDark')])
FIGURES['291_q4_3844'] = tableau([(None, 406_072_018, 'otGreenDark')], surligne={0: [0]})
FIGURES['291_q4_3845'] = blocs_millions()
FIGURES['291_q4_3846'] = ligne_libre(3_400_000, 3_460_000, [(3_405_200, r'$A=3\,405\,200$', 'otNavy', False), (3_420_000, r'$3\,420\,000$', 'otGreenDark', True), (3_450_020, r'$E=3\,450\,020$', 'otNavy', False)], 'Un nombre entre A et E', [r'$3\,405\,200<3\,420\,000<3\,450\,020$'])
FIGURES['291_q4_3854'] = ligne_libre(7_802_538, 7_802_543, [(7_802_540, r'$7\,802\,540$', 'otNavy', False), (7_802_541, r'$7\,802\,541$', 'otNavy', True)], 'Deux entiers consécutifs', ['Aucun entier strictement entre les deux'])
FIGURES['291_q4_3848'] = ligne_libre(120_000, 126_000, [(120_000, r'$120\,000$', 'otNavy', False), (121_000, r'$121\,000$', 'otGreenDark', True), (122_000, '', 'otNavy', False), (123_000, '', 'otNavy', False), (124_000, '', 'otNavy', False), (125_000, r'$B$', 'otNavy', True), (126_000, r'$126\,000$', 'otNavy', False)], 'Un pas vaut 1 000', [r'De $121\,000$ à $B=125\,000$ : 4 pas'])
FIGURES['291_q4_3856'] = palettes()
FIGURES['291_q4_3861'] = ligne_libre(9_999_998, 10_000_002, [(9_999_999, r'$9\,999\,999$', 'otNavy', False), (10_000_000, r'$10\,000\,000$', 'otGreenDark', True), (10_000_001, r'$10\,000\,001$', 'otNavy', False)], '$+1$ puis encore $+1$', ['Écart : 2 ; le nombre à huit chiffres est le plus grand'])
FIGURES['291_q4_3857'] = cartes_q4()

def item(nom, alt):
    return {'fichier': nom + '.png', 'alt': alt}


CORRESPONDANCE = {
    'cours': {'292': {
        '1': item('291_cours_classes', 'Tableau des neuf rangs du nombre 24 306 081, répartis en trois classes'),
        '2': item('291_cours_echanges', 'Dix étiquettes de cent mille forment un million, soit mille milliers'),
        '3': item('291_cours_compteur', 'Compteur passant de 999 999 à 1 000 000 en ajoutant 1'),
        '4': item('291_cours_comparer', 'Deux nombres alignés dans le tableau ; le premier rang différent est surligné'),
        '5': item('291_cours_encadrer', 'Demi-droite de 8 000 000 à 9 000 000 ; 8 246 315 entre 8 200 000 et 8 300 000'),
        '6': item('291_cours_droite', 'Demi-droite de deux à trois millions, pas de 200 000, A et B repérés')}},
    'fiches': {'230': {
        '1': item('291_cours_classes', 'Tableau des classes et des rangs du nombre 24 306 081'),
        '2': item('291_cours_droite', 'Demi-droite graduée de deux à trois millions avec toutes les graduations')}},
    'exercices': {},
}
EXOS = {
    3843: [('291_tableau_enonce', 'Tableau de numération vide à compléter'),
           ('291_lecture_corrige', 'Tableau de numération complété avec 7 008 030')],
    3844: [('291_tableau_enonce', 'Tableau de numération vide à compléter'),
           ('291_rangs_corrige', 'Tableau complété avec 406 072 018, chiffre des dizaines de mille surligné')],
    3845: [('291_echange_enonce', 'Tableau avant et après l’échange de mille milliers contre un million, à compléter'),
           ('291_echange_corrige', 'Après l’échange : 5 millions, 8 milliers, 75 unités, soit 5 008 075')],
    3846: [('291_ranger_corrige', 'Les cinq nombres rangés dans l’ordre croissant, rangs qui décident surlignés')],
    3854: [('291_encadrer_corrige', 'Demi-droite de 7 800 000 à 7 810 000 avec le nombre N et un entier M choisi')],
    3848: [('291_unites_enonce', 'Graduation de 350 à 356 avec le point A'),
           ('291_milliers_enonce', 'Graduation de 120 000 à 126 000'),
           ('291_millions_enonce', 'Graduation de 3 000 000 à 4 000 000 avec le point C'),
           ('291_unites_corrige', 'Graduation de 350 à 356 avec toutes les valeurs ; A repère 354'),
           ('291_milliers_corrige', 'Graduation de 120 000 à 126 000 avec toutes les valeurs ; B placé à 125 000'),
           ('291_millions_corrige', 'Graduation de 3 000 000 à 4 000 000 ; C repère 3 600 000, D placé à 3 800 000')],
    3856: [('291_stock_enonce', 'Cartons de 1 000 brochures et brochures à part, à dénombrer'),
           ('291_stock_corrige', '2 507 cartons pleins et 350 brochures à part')],
    3861: [('291_compteur_enonce', 'Compteur à 9 999 500 et affichage à trouver après 800 visites'),
           ('291_compteur_corrige', 'Compteur : 9 999 500, puis 10 000 000, puis 10 000 300')],
    3857: [('291_cartes_enonce', 'Six cartes chiffres : 5, 0, 8, 2, 9, 1'),
           ('291_cartes_corrige', 'Plus grand numéro 985 210 et plus petit numéro 102 589')],
    3860: [('291_musee_enonce', 'Graduation de 42 500 000 à 43 000 000 avec le point P'),
           ('291_musee_corrige', 'Graduation complète ; P repère 42 800 000, Q placé à 42 600 000')],
}
CORRESPONDANCE['cours']['292']['7'] = item('291_cours_recomposer', 'Tableau de numération : 5 070 030, classes 5, 070 et 030')
CORRESPONDANCE['cours']['292']['8'] = item('291_cours_echange_classes', 'Après l’échange de mille milliers : 3 004 015 dans le tableau')
for eid, (nom, alt) in {3843: ('291_q4_3843', 'Tableau de numération : 90 300 006'),
                        3844: ('291_q4_3844', 'Tableau : 406 072 018, le chiffre 4 des centaines de millions surligné'),
                        3845: ('291_q4_3845', 'Trois bandes d’un million, chacune partagée en dix centaines de mille'),
                        3846: ('291_q4_3846', 'Demi-droite : 3 420 000 placé entre A et E'),
                        3854: ('291_q4_3854', 'Demi-droite : 7 802 540 et 7 802 541 sur deux traits voisins'),
                        3848: ('291_q4_3848', 'Graduation de 1 000 en 1 000 : 121 000 en vert, puis quatre pas jusqu’à B'),
                        3856: ('291_q4_3856', 'Deux palettes de 1 000 cartons et 507 cartons à part'),
                        3861: ('291_q4_3861', 'Demi-droite : 9 999 999, 10 000 000 et 10 000 001'),
                        3857: ('291_q4_3857', 'Cartes 9, 8, 2, 1, 0 et 5 rangées : 982 105')}.items():
    EXOS[eid].append((nom, alt))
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
