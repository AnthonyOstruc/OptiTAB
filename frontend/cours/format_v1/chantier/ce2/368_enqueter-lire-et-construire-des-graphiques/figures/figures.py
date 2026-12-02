"""Enquêtes et graphiques CE2 : cartes-réponses, comptages, tableaux et diagrammes en barres.

Les hauteurs des barres sont proportionnelles aux effectifs (échelle régulière) et
enregistrées dans SPECS pour être recalculées par verif_368.py.
"""
B = 'otNavy'; G = 'otGreenDark'; RD = 'otRed'
U = .7  # hauteur d'une graduation


def n(x, y, t, c=B, size=17):
    return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'


def line(x, y, a, b, c=B, opt='', w=.9):
    return rf'\draw[{c},line width={w}pt{"," + opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'


def box(x, y, w, h, c=B, fill='white', w_=.9):
    return rf'\draw[{c},fill={fill},line width={w_}pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'


def pic(L):
    return '\\begin{tikzpicture}\n' + '\n'.join(L) + '\n\\end{tikzpicture}'


SPECS = {}
CURRENT = None


def rec(kind, **data):
    SPECS.setdefault(CURRENT, []).append(dict(kind=kind, **data))


def chart(title, cats, vals, step, ngrad, ylabel, green=(), unknown=(), hidden=(), read=None, numbers=True, labels_top=False):
    """Diagramme en barres. vals[i] None si la barre est cachée (énoncé)."""
    BW = 1.0; GAP = .7; X0 = .9
    W = X0 + len(cats)*(BW + GAP)
    L = [n(W/2, ngrad*U + 1.5, title, B, 17), n(-.2, ngrad*U + .6, ylabel, B, 14)]
    for k in range(ngrad + 1):
        y = k*U
        L += [line(0, y, W, y, 'otRule', w=.5), line(-.12, y, 0, y, B)]
        if numbers:
            L += [n(-.55, y, str(k*step), B, 14)]
    L += [line(0, 0, W, 0, B, w=1.1), line(0, 0, 0, ngrad*U + .35, B, '->', 1.1)]
    drawn = []
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = X0 + i*(BW + GAP)
        L += [n(x + BW/2, -.55, c, B, 15)]
        if i in hidden or v is None:
            L += [n(x + BW/2, .5, '?', B, 20)]
            continue
        h = v/step*U
        col = G if i in green else B
        L += [box(x, 0, BW, h, col, col + '!15')]
        if labels_top:
            L += [n(x + BW/2, h + .35, str(v), col, 15)]
        drawn.append((i, v, h))
    if read is not None:
        i, v = read, vals[read]
        x = X0 + i*(BW + GAP); h = v/step*U
        L += [line(0, h, x, h, G, 'dashed', 1.2)]
    rec('chart', cats=list(cats), vals=list(vals), step=step, ngrad=ngrad, drawn=drawn, unit=U)
    return pic(L)


def blank_axes(title, ngrad, ncats, ylabel, numbers=None, cats=None):
    BW = 1.0; GAP = .7; X0 = .9
    W = X0 + ncats*(BW + GAP)
    L = [n(W/2, ngrad*U + 1.5, title, B, 17), n(-.2, ngrad*U + .6, ylabel, B, 14)]
    for k in range(ngrad + 1):
        y = k*U
        L += [line(0, y, W, y, 'otRule', w=.5), line(-.12, y, 0, y, B)]
        if numbers is not None:
            L += [n(-.55, y, str(k*numbers), B, 14)]
    L += [line(0, 0, W, 0, B, w=1.1), line(0, 0, 0, ngrad*U + .35, B, '->', 1.1)]
    for i in range(ncats):
        x = X0 + i*(BW + GAP)
        L += [n(x + BW/2, -.55, cats[i] if cats else '?', B, 15)]
    return pic(L)


def cards(title, answers, per_row=6, w=1.05, h=.75):
    L = [n(per_row*(w + .15)/2, 1.4, title, B, 17)]
    for k, a in enumerate(answers):
        r, c = divmod(k, per_row)
        x = c*(w + .15); y = -r*(h + .2)
        L += [box(x, y, w, h, B, 'otSky'), n(x + w/2, y + h/2, r'\strut ' + str(a), B, 15)]
    rec('cards', answers=list(answers))
    return pic(L)


def tally(title, labels, counts, corr=True, totals=True, wlab=1.6):
    """Une ligne par réponse : un rond par personne, puis l'effectif."""
    L = [n(3.6, 1.4, title, B, 17)]
    for j, (lab, c) in enumerate(zip(labels, counts)):
        y = -j*1.0
        L += [n(wlab/2 - .2, y, str(lab), B, 15)]
        for k in range(c):
            L += [rf'\draw[{G if corr else B},fill={(G if corr else B)}!20,line width=.8pt] ({wlab + .35 + .45*k:.6f},{y:.6f}) circle (.17);']
        if totals:
            L += [n(wlab + .35 + .45*max(counts) + .7, y, str(c), G, 17)]
    if totals:
        y = -len(labels)*1.0 - .2
        L += [n(3.6, y, 'Total : ' + str(sum(counts)), G, 17)]
    rec('tally', labels=list(labels), counts=list(counts))
    return pic(L)


def table(title, header, rows, hi=None, total_row=False, cw=2.0, ch=.85):
    """Tableau dessiné ; hi = (ligne, colonne) de la case croisée, en vert."""
    ncol = len(header)
    L = [n((max(cw, 2.3) + (ncol-1)*cw)/2, 1.3, title, B, 17)] if title else []
    allrows = [header] + rows
    if total_row:
        tot = ['Total'] + [str(sum(int(r[k]) for r in rows)) for k in range(1, ncol)]
        allrows = allrows + [tot]
    w0 = max(cw, 2.3)
    for i, r in enumerate(allrows):
        for k, v in enumerate(r):
            x = 0 if k == 0 else w0 + (k-1)*cw; y = -i*ch
            wk = w0 if k == 0 else cw
            green = (hi is not None and (i - 1, k) == hi) or (total_row and i == len(allrows) - 1 and k > 0)
            fill = 'otSky' if i == 0 or k == 0 else ('otGreen!15' if green else 'white')
            L += [box(x, y, wk, ch, G if green else B, fill), n(x + wk/2, y + ch/2, str(v), G if green else B, 15)]
    rec('table', header=list(header), rows=[list(r) for r in rows], hi=hi, total=total_row)
    return pic(L)


FIGURES = {}


def add(name, fn):
    global CURRENT
    CURRENT = name
    FIGURES[name] = fn()


# ------------------------------------------------------------------ données
R1 = [0, 1, 2, 1, 0, 3, 2, 1, 1, 0, 2, 1]
C1 = [R1.count(k) for k in range(4)]                      # 3, 5, 3, 1
R1b = R1 + [2]
C1b = [R1b.count(k) for k in range(4)]                    # 3, 5, 4, 1
COUL = ['rouge', 'bleu', 'vert', 'jaune']
R2 = ['rouge', 'bleu', 'vert', 'bleu', 'bleu', 'rouge', 'jaune', 'vert', 'bleu', 'rouge', 'bleu', 'vert', 'jaune', 'bleu', 'rouge']
C2 = [R2.count(c) for c in COUL]                          # 4, 6, 3, 2
TRAJ = ['Pied', 'Vélo', 'Bus']
V7 = [25, 15, 10]
V6 = [25, 15, 10, 50]
ACT = [['Dessin', '12', '18'], ['Musique', '8', '7']]
ACT2 = [['Sport', '9', '11', '7'], ['Lecture', '6', '4', '10']]
FRUITS = ['Pomme', 'Poire', 'Banane']
V9 = [7, 3, 5]
CAT1 = ['0', '1', '2', '3']

# ------------------------------------------------------------------ cours
add('cours_cartes', lambda: cards('Les réponses de douze élèves', R1))
add('cours_tri', lambda: tally('Trier puis compter', CAT1, C1))
add('cours_barres', lambda: chart('Comment viennent les élèves ?', TRAJ, V7, 5, 6, 'Élèves'))
add('cours_lire', lambda: chart('Lire la hauteur d’une barre', TRAJ, V7, 5, 6, 'Élèves', green=(1,), read=1))
add('cours_construire', lambda: chart('Frères et sœurs de douze élèves', CAT1, C1, 1, 6, 'Élèves', green=(0, 1, 2, 3)))
add('cours_echelle10', lambda: chart('Une échelle de 10 en 10', ['A', 'B', 'C'], [20, 40, 60], 10, 6, 'Personnes', green=(0, 1, 2)))
add('cours_tableau', lambda: table('Croiser une ligne et une colonne', ['Activité', 'Lundi', 'Mardi'], ACT, hi=(0, 2)))
add('cours_piege', lambda: chart('Une échelle de 2 en 2', ['A', 'B'], [6, 4], 2, 5, 'Élèves', green=(0,), read=0))
add('cours_totaux', lambda: table('Ajouter une ligne des totaux', ['Activité', 'Lundi', 'Mardi'], ACT, total_row=True))
# ------------------------------------------------------------------ fiche
add('fiche_tri', lambda: tally('Compter les réponses', CAT1, C1))
add('fiche_tableau', lambda: table('Lire un tableau', ['Activité', 'Lundi', 'Mardi'], ACT, hi=(0, 2)))
add('fiche_barres', lambda: chart('Lire un diagramme', TRAJ, V7, 5, 6, 'Élèves', green=(1,), read=1))
add('fiche_echelle', lambda: chart('Choisir une échelle', ['A', 'B', 'C'], [20, 40, 60], 10, 6, 'Personnes', green=(0, 1, 2)))
# ------------------------------------------------------------------ exercices
add('ex4923_enonce', lambda: cards('Les réponses des douze élèves', R1))
add('ex4923_corrige', lambda: tally('Les réponses triées', CAT1, C1))
add('ex4923_q4', lambda: tally('Avec un treizième élève', CAT1, C1b))
add('ex4924_enonce', lambda: cards('Les couleurs préférées', R2, per_row=5, w=1.75))
add('ex4924_corrige', lambda: table('Le tableau des couleurs', ['Couleur', 'Élèves'], [[c, str(k)] for c, k in zip(COUL, C2)], total_row=True))
add('ex4924_q4', lambda: chart('Les couleurs préférées', [c.capitalize() for c in COUL], C2, 1, 7, 'Élèves', green=(1,)))
add('ex4925_enonce', lambda: blank_axes('Un graphique à tracer', 6, 4, 'Élèves', cats=CAT1))
add('ex4925_corrige', lambda: chart('Frères et sœurs de douze élèves', CAT1, C1, 1, 6, 'Élèves', green=(0, 1, 2, 3)))
add('ex4925_q4', lambda: chart('Avec la réponse 4', CAT1 + ['4'], C1 + [2], 1, 6, 'Élèves', green=(4,)))
add('ex4928_corrige', lambda: table('Les totaux des deux jours', ['Activité', 'Lundi', 'Mardi'], ACT, total_row=True))
add('ex4928_bar', lambda: chart('Les inscriptions par jour', ['Lundi', 'Mardi'], [20, 25], 5, 6, 'Inscriptions', green=(0, 1)))
add('ex4928_q4', lambda: chart('Avec le mercredi', ['Lundi', 'Mardi', 'Mercredi'], [20, 25, 24], 5, 6, 'Inscriptions', green=(2,), labels_top=True))
add('ex4927_corrige', lambda: table('Croiser Sport et Mardi', ['Activité', 'Lundi', 'Mardi', 'Jeudi'], ACT2, hi=(0, 2), cw=1.75))
add('ex4927_q4', lambda: table('Les totaux des trois jours', ['Activité', 'Lundi', 'Mardi', 'Jeudi'], ACT2, total_row=True, cw=1.75))
add('ex4929_enonce', lambda: chart('Les déplacements des 100 élèves', TRAJ + ['Voiture'], [25, 15, 10, None], 10, 6, 'Élèves', hidden=(3,)))
add('ex4929_corrige', lambda: chart('Les déplacements des 100 élèves', TRAJ + ['Voiture'], V6, 10, 6, 'Élèves', green=(3,)))
add('ex4929_q4', lambda: chart('Le groupe le plus nombreux', TRAJ + ['Voiture'], V6, 10, 6, 'Élèves', green=(3,), labels_top=True))
add('ex4926_enonce', lambda: chart('Les déplacements de 50 élèves', TRAJ, V7, 5, 6, 'Élèves'))
add('ex4926_corrige', lambda: chart('Lire chaque barre', TRAJ, V7, 5, 6, 'Élèves', green=(0, 1, 2), labels_top=True))
add('ex4926_q4', lambda: chart('Le lendemain', TRAJ, [25, 15, 15], 5, 6, 'Élèves', green=(2,), labels_top=True))
add('ex4930_enonce', lambda: blank_axes('Six intervalles à graduer', 6, 3, 'Personnes', cats=['A', 'B', 'C']))
add('ex4930_corrige', lambda: chart('Une échelle de 10 en 10', ['A', 'B', 'C'], [20, 40, 60], 10, 6, 'Personnes', green=(0, 1, 2)))
add('ex4930_q4', lambda: chart('Avec le groupe D', ['A', 'B', 'C', 'D'], [20, 40, 60, 35], 10, 6, 'Personnes', green=(3,), labels_top=True))
add('ex4931_corrige', lambda: tally('Un exemple de comptage', FRUITS, V9, wlab=2.2))
add('ex4931_q4', lambda: chart('Le fruit préféré', FRUITS, V9, 1, 8, 'Personnes', green=(0, 1, 2)))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
