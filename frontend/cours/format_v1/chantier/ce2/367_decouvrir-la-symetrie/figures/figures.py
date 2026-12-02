"""Symétrie axiale CE2 : quadrillages, axes, figures et symétriques calculés.

Chaque symétrique dessiné en vert est calculé par réflexion exacte et enregistré
dans SPECS pour être recalculé indépendamment par verif_367.py.
"""
from pathlib import Path
import json

B = 'otNavy'; G = 'otGreenDark'; O = 'otOrange'; RD = 'otRed'
U = .7  # un carreau


def n(x, y, t, c=B, size=17):
    return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'


def seg(p, q, c=B, opt='', w=.9):
    return rf'\draw[{c},line width={w}pt{"," + opt if opt else ""}] ({U*p[0]:.6f},{U*p[1]:.6f})--({U*q[0]:.6f},{U*q[1]:.6f});'


def pic(L):
    return '\\begin{tikzpicture}\n' + '\n'.join(L) + '\n\\end{tikzpicture}'


def dot(p, c=B):
    return rf'\fill[{c}] ({U*p[0]:.6f},{U*p[1]:.6f}) circle (.07);'


def cross(p, c=RD):
    x, y = U*p[0], U*p[1]; e = .13
    return [rf'\draw[{c},line width=1.2pt] ({x-e:.6f},{y-e:.6f})--({x+e:.6f},{y+e:.6f});',
            rf'\draw[{c},line width=1.2pt] ({x-e:.6f},{y+e:.6f})--({x+e:.6f},{y-e:.6f});']


def grid(w, h):
    L = [seg((i, 0), (i, h), 'otRule', w=.5) for i in range(w + 1)]
    L += [seg((0, j), (w, j), 'otRule', w=.5) for j in range(h + 1)]
    return L


def reflect(p, axis):
    kind = axis[0]
    if kind == 'v':
        return (2*axis[1] - p[0], p[1])
    if kind == 'h':
        return (p[0], 2*axis[1] - p[1])
    (ax, ay), (bx, by) = axis[1], axis[2]
    dx, dy = bx - ax, by - ay; t = ((p[0]-ax)*dx + (p[1]-ay)*dy) / (dx*dx + dy*dy)
    fx, fy = ax + t*dx, ay + t*dy
    return (2*fx - p[0], 2*fy - p[1])


def axis_line(axis, w, h, c=O, opt='', ext=.5):
    if axis[0] == 'v':
        return seg((axis[1], -ext), (axis[1], h + ext), c, opt, 2)
    if axis[0] == 'h':
        return seg((-ext, axis[1]), (w + ext, axis[1]), c, opt, 2)
    return seg(axis[1], axis[2], c, opt, 1.6)


def label(p, name, axis, c=B, side=None):
    """Étiquette posée à l'écart des traits : vers l'extérieur de l'axe."""
    if side is not None:
        dx, dy = side
    elif axis and axis[0] == 'v':
        dx = -.42 if p[0] < axis[1] else .42; dy = .38
        if p[0] == axis[1]:
            dx, dy = .45, .38
    elif axis and axis[0] == 'h':
        dx = -.42; dy = .38 if p[1] > axis[1] else -.38
        if p[1] == axis[1]:
            dx, dy = -.42, .38
    else:
        dx, dy = -.42, .38
    return n(U*p[0] + dx, U*p[1] + dy, name, c, 16)


def outlabel(p, nbrs, name, axis, c=B, dist=.5):
    """Étiquette posée à l'opposé de ses voisins sur la ligne (jamais sur un segment)."""
    from math import hypot
    on_axis = axis and ((axis[0] == 'v' and p[0] == axis[1]) or (axis[0] == 'h' and p[1] == axis[1]))
    if on_axis and nbrs:
        my = sum(q[1] for q in nbrs) / len(nbrs); mx = sum(q[0] for q in nbrs) / len(nbrs)
        if axis[0] == 'v':
            sy = 1 if p[1] >= my else -1
            return n(U*p[0] + .45, U*p[1] + .45*sy, name, c, 16)
        else:
            sx = 1 if p[0] >= mx else -1
            return n(U*p[0] + .45*sx, U*p[1] + .45, name, c, 16)
    else:
        vx = vy = 0
        for q in nbrs:
            l = hypot(p[0]-q[0], p[1]-q[1]) or 1
            vx += (p[0]-q[0])/l; vy += (p[1]-q[1])/l
        l = hypot(vx, vy)
        if l < 1e-6:
            if axis and axis[0] == 'v':
                vx, vy = (-1 if p[0] < axis[1] else 1), 0
            else:
                vx, vy = 0, (1 if not axis or p[1] > axis[1] else -1)
            l = 1
        dx, dy = vx/l, vy/l
    l = hypot(dx, dy)
    return n(U*p[0] + dist*dx/l, U*p[1] + dist*dy/l, name, c, 16)


def neighbours(path_pts, closed):
    res = []
    k = len(path_pts)
    for i in range(k):
        nb = []
        if i > 0 or closed:
            nb.append(path_pts[i-1])
        if i < k-1 or closed:
            nb.append(path_pts[(i+1) % k])
        res.append(nb)
    return res


SPECS = {}
CURRENT = None


def rec(kind, **data):
    SPECS.setdefault(CURRENT, []).append(dict(kind=kind, **data))


def sym_figure(title, w, h, axis, pts, names, closed=False, show_image=False, notes=(), extra=None):
    """Figure de départ en bleu, symétrique en vert (calculé)."""
    L = [n(U*w/2, U*h + 1.3, title, B, 17)] + grid(w, h) + [axis_line(axis, w, h)]
    path = pts + ([pts[0]] if closed else [])
    L += [seg(a, b, B, w=1.6) for a, b in zip(path, path[1:])]
    nb = neighbours(pts, closed)
    for p, nm, ng in zip(pts, names, nb):
        L += [dot(p), outlabel(p, ng, nm, axis)]
    if show_image:
        img = [reflect(p, axis) for p in pts]
        ipath = img + ([img[0]] if closed else [])
        L += [seg(a, b, G, w=1.6) for a, b in zip(ipath, ipath[1:])]
        inb = neighbours(img, closed)
        for p, q, nm, ng in zip(pts, img, names, inb):
            if q != p:
                L += [dot(q, G), outlabel(q, ng, nm + "'", axis, G)]
        rec('reflect', axis=axis, pairs=list(zip(pts, img)))
    if extra:
        L += extra
    for k, t in enumerate(notes):
        L += [n(U*w/2, -.9 - 1.3*k, t, G, 17)]
    return pic(L)


def points_figure(title, w, h, axis, pts, names, images=False, notes=(), extra=None):
    """Points isolés et, au corrigé, leurs symétriques."""
    L = [n(U*w/2, U*h + 1.3, title, B, 17)] + grid(w, h) + [axis_line(axis, w, h)]
    for p, nm in zip(pts, names):
        L += [dot(p), label(p, nm, axis)]
    if images:
        img = [reflect(p, axis) for p in pts]
        for p, q, nm in zip(pts, img, names):
            if q != p:
                L += [dot(q, G), label(q, nm + "'", axis, G)]
        rec('reflect', axis=axis, pairs=list(zip(pts, img)))
    if extra:
        L += extra
    for k, t in enumerate(notes):
        L += [n(U*w/2, -.9 - 1.3*k, t, G, 17)]
    return pic(L)


def wrong_figure(title, w, h, axis, p, name, wrong, correct=True, notes=()):
    """Point P, point proposé (croix rouge) et, au corrigé, le bon symétrique."""
    L = [n(U*w/2, U*h + 1.3, title, B, 17)] + grid(w, h) + [axis_line(axis, w, h)]
    L += [dot(p), label(p, name, axis)] + cross(wrong) + [label(wrong, 'Q', axis, RD, (.42, -.38))]
    if correct:
        q = reflect(p, axis)
        L += [dot(q, G), label(q, name + "'", axis, G, (.42, .38))]
        rec('reflect', axis=axis, pairs=[(p, q)])
        rec('wrong', axis=axis, p=p, wrong=wrong)
    for k, t in enumerate(notes):
        L += [n(U*w/2, -.9 - 1.3*k, t, G, 17)]
    return pic(L)


def shape_axes(title, pts, axes, candidates=(), labels_=None, notes=(), offset=(0, 0), show_axes=True, nonaxes=()):
    """Polygone et ses axes (verts) ; essais (pointillés) ; non-axes (rouge) avec image."""
    ox, oy = offset
    P = [(x + ox, y + oy) for x, y in pts]
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    cx = (min(xs) + max(xs)) / 2
    top = max(ys + [q[1] for a, b in nonaxes for q in [reflect(p, ('l', (a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy))) for p in P]])
    L = [n(U*cx, U*top + 1.3, title, B, 17)] if title else []
    L += [seg(a, b, B, w=1.6) for a, b in zip(P, P[1:] + P[:1])]
    for k, (a, b) in enumerate(candidates):
        a2 = (a[0] + ox, a[1] + oy); b2 = (b[0] + ox, b[1] + oy)
        L += [seg(a2, b2, B, 'dashed', 1.1)]
        if labels_:
            L += [n(U*b2[0] + .3, U*b2[1] + .3, labels_[k], B, 15)]
    if show_axes:
        for a, b in axes:
            L += [seg((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), G, '', 1.6)]
        rec('axes', pts=P, axes=[((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy)) for a, b in axes])
    for a, b in nonaxes:
        a2 = (a[0] + ox, a[1] + oy); b2 = (b[0] + ox, b[1] + oy)
        img = [reflect(p, ('l', a2, b2)) for p in P]
        L += [seg(a2, b2, RD, 'dashed', 1.4)] + [seg(p, q, RD, 'dashed', 1.1) for p, q in zip(img, img[1:] + img[:1])]
        rec('nonaxe', pts=P, line=(a2, b2), image=img)
    low = min(ys + [q[1] for a, b in nonaxes for q in [reflect(p, ('l', (a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy))) for p in P]])
    for k, t in enumerate(notes):
        L += [n(U*cx, U*low - .9 - 1.3*k, t, G, 17)]
    return L


FIGURES = {}


def add(name, fn):
    global CURRENT
    CURRENT = name
    FIGURES[name] = fn()


RECT = [(0, 0), (6, 0), (6, 3), (0, 3)]
RECT_AXES = [((3, -.6), (3, 3.6)), ((-.6, 1.5), (6.6, 1.5))]
SQ = [(0, 0), (4, 0), (4, 4), (0, 4)]
SQ_AXES = [((2, -.6), (2, 4.6)), ((-.6, 2), (4.6, 2)), ((-.4, -.4), (4.4, 4.4)), ((-.4, 4.4), (4.4, -.4))]
SQ3 = [(0, 0), (3, 0), (3, 3), (0, 3)]
SQ3_AXES = [((1.5, -.6), (1.5, 3.6)), ((-.6, 1.5), (3.6, 1.5)), ((-.4, -.4), (3.4, 3.4)), ((-.4, 3.4), (3.4, -.4))]
DIAM = [(2, 0), (4, 2), (2, 4), (0, 2)]
DIAM_AXES = [((2, -.6), (2, 4.6)), ((-.6, 2), (4.6, 2)), ((.4, .4), (3.6, 3.6)), ((.4, 3.6), (3.6, .4))]
TRI = [(1, 1), (5, 1), (3, 5)]
HOUSE = [(1, 0), (5, 0), (5, 3), (3, 5), (1, 3)]
QUAD = [(0, 0), (5, 0), (6, 3), (1, 3)]


def rect_and_square(title_left='2 axes', title_right='4 axes'):
    L = shape_axes('', RECT, RECT_AXES, notes=['Rectangle : ' + title_left])
    L += shape_axes('', SQ3, SQ3_AXES, notes=['Carré : ' + title_right], offset=(8.5, 0))
    return pic([n(U*5.3, U*3 + 1.6, 'Les axes du rectangle et du carré', B, 17)] + L)


def compter(title, w, h, axis_y, p, notes):
    L = [n(U*w/2, U*h + 1.3, title, B, 17)] + grid(w, h) + [axis_line(('h', axis_y), w, h)]
    q = reflect(p, ('h', axis_y))
    L += [dot(p), label(p, 'A', ('h', axis_y)), dot(q, G), label(q, "A'", ('h', axis_y), G)]
    d = abs(p[1] - axis_y)
    for k in range(d):
        L += [n(U*(p[0] + .55), U*(axis_y + k + .5), str(k + 1), B, 14), n(U*(p[0] + .55), U*(axis_y - k - .5), str(k + 1), G, 14)]
    rec('reflect', axis=('h', axis_y), pairs=[(p, q)])
    for k, t in enumerate(notes):
        L += [n(U*w/2, -.9 - 1.3*k, t, G, 17)]
    return pic(L)


# ------------------------------------------------------------------ cours
add('cours_rect_carre', lambda: rect_and_square())
add('cours_sym_v', lambda: sym_figure('Compléter autour d’un axe vertical', 8, 7, ('v', 4), [(4, 6), (1, 5), (2, 2), (4, 1)], list('PQRS'), show_image=True, notes=['Même ligne, même nombre de carreaux']))
add('cours_sym_h', lambda: sym_figure('Compléter autour d’un axe horizontal', 7, 8, ('h', 4), [(1, 4), (2, 7), (5, 6), (6, 4)], list('PQRS'), show_image=True, notes=['Même colonne, même nombre de carreaux']))
add('cours_point_axe', lambda: points_figure('Un point sur l’axe', 6, 5, ('v', 3), [(3, 4), (1, 2)], ['A', 'B'], images=True, notes=['A est sur l’axe : il reste à sa place']))
add('cours_non_axe', lambda: pic(shape_axes('Une diagonale n’est pas un axe', RECT, [], nonaxes=[((0, 0), (6, 3))], show_axes=False, notes=['Les bords ne se superposent pas'])))
add('cours_triangle', lambda: pic(shape_axes('Un triangle avec un seul axe', TRI, [((3, .4), (3, 5.6))], notes=['Un seul axe : le pli vertical'])))
add('cours_erreur', lambda: wrong_figure('Une erreur de distance', 8, 4, ('v', 4), (1, 2), 'P', (6, 2), notes=['P est à 3 carreaux : P’ aussi']))
add('cours_compter', lambda: compter('Compter les intervalles', 5, 7, 3, (2, 5), ['2 carreaux de chaque côté']))
add('cours_maison', lambda: pic(shape_axes('Une maison symétrique', HOUSE, [((3, -.6), (3, 5.6))], notes=['Un axe vertical'])))
# ------------------------------------------------------------------ fiche
add('fiche_axes', lambda: rect_and_square())
add('fiche_v', lambda: sym_figure('Axe vertical', 6, 5, ('v', 3), [(3, 4), (1, 3), (2, 1), (3, 1)], list('PQRS'), show_image=True))
add('fiche_h', lambda: sym_figure('Axe horizontal', 6, 6, ('h', 3), [(1, 3), (2, 5), (4, 4), (5, 3)], list('PQRS'), show_image=True))
add('fiche_erreur', lambda: wrong_figure('Contrôler la distance', 8, 5, ('v', 4), (2, 3), 'P', (5, 3), notes=['P est à 2 carreaux : P’ aussi']))

# ------------------------------------------------------------------ exercices
E1 = dict(w=8, h=6, axis=('v', 4), pts=[(4, 5), (1, 4), (3, 2), (4, 1)], names=list('ABCD'))
add('ex4916_enonce', lambda: sym_figure('Compléter autour de l’axe', **E1))
add('ex4916_corrige', lambda: sym_figure('La ligne brisée complétée', **E1, show_image=True))
add('ex4916_q4', lambda: wrong_figure('Le point de Noé', 8, 6, ('v', 4), (1, 4), 'B', (6, 4), notes=['B est à 3 carreaux : B’ aussi']))

add('ex4915_enonce', lambda: pic(shape_axes('Quatre plis à tester', SQ, [], candidates=[((2, -.6), (2, 4.6)), ((-.6, 2), (4.6, 2)), ((-.4, -.4), (4.4, 4.4)), ((4.4, -.4), (-.4, 4.4))], labels_=['1', '2', '3', '4'], show_axes=False)))
add('ex4915_corrige', lambda: pic(shape_axes('Les quatre axes du carré', SQ, SQ_AXES, notes=['4 axes de symétrie'])))
add('ex4915_q4', lambda: pic(shape_axes('Le carré posé sur une pointe', DIAM, DIAM_AXES, notes=['Toujours 4 axes'])))

add('ex4914_enonce', lambda: pic(shape_axes('Trois plis à tester', RECT, [], candidates=[((3, -.6), (3, 3.6)), ((-.6, 1.5), (6.6, 1.5)), ((-.4, -.2), (6.4, 3.2))], labels_=['1', '2', '3'], show_axes=False)))
add('ex4914_corrige', lambda: pic(shape_axes('Les deux axes du rectangle', RECT, RECT_AXES, notes=['2 axes de symétrie'])))
add('ex4914_diag', lambda: pic(shape_axes('Plier sur une diagonale', RECT, [], nonaxes=[((0, 0), (6, 3))], show_axes=False, notes=['Les bords ne se superposent pas'])))
add('ex4914_q4', lambda: rect_and_square())

E4 = dict(w=6, h=8, axis=('h', 4), pts=[(1, 4), (2, 7), (4, 5), (5, 4)], names=list('ABCD'))
add('ex4919_enonce', lambda: sym_figure('Compléter autour de l’axe', **E4))
add('ex4919_corrige', lambda: sym_figure('La ligne brisée complétée', **E4, show_image=True))
add('ex4919_q4', lambda: sym_figure('Un triangle à compléter', 6, 8, ('h', 4), [(1, 6), (4, 7), (4, 5)], list('PQR'), closed=True, show_image=True))

E5 = dict(w=7, h=8, axis=('h', 4), pts=[(1, 6), (3, 5), (5, 1), (6, 4)], names=list('ABCE'))
add('ex4917_enonce', lambda: points_figure('Des points de part et d’autre du pli', **E5))
add('ex4917_corrige', lambda: points_figure('Les points correspondants', **E5, images=True))
add('ex4917_q4', lambda: compter('Compter les intervalles pour A', 3, 8, 4, (1, 6), ['2 carreaux au-dessus, 2 au-dessous']))

add('ex4920_enonce', lambda: pic(shape_axes('Un quadrilatère penché', QUAD, [], show_axes=False, labels_=None) + [n(U*-.4, U*-.4, 'A', B, 16), n(U*5.3, U*-.4, 'B', B, 16), n(U*6.4, U*3.4, 'C', B, 16), n(U*.6, U*3.4, 'D', B, 16)]))
add('ex4920_v', lambda: pic(shape_axes('Essai du pli vertical du milieu', QUAD, [], nonaxes=[((3, -.8), (3, 3.8))], show_axes=False, notes=['La figure pliée ne se superpose pas'])))
add('ex4920_h', lambda: pic(shape_axes('Essai du pli horizontal du milieu', QUAD, [], nonaxes=[((-.8, 1.5), (6.8, 1.5))], show_axes=False, notes=['La figure pliée ne se superpose pas'])))
add('ex4920_q4', lambda: pic(shape_axes('Essai de la diagonale AC', QUAD, [], nonaxes=[((0, 0), (6, 3))], show_axes=False, notes=['Pas de superposition non plus'])))

E7 = dict(w=6, h=6, axis=('v', 3))
add('ex4918_enonce', lambda: points_figure('Un segment dans le pli', **E7, pts=[(3, 5), (3, 2), (1, 4)], names=['A', 'B', 'C'], extra=[seg((3, 5), (3, 2), B, w=2.6)]))
add('ex4918_corrige', lambda: points_figure('A et B restent, C se reporte', **E7, pts=[(3, 5), (3, 2), (1, 4)], names=['A', 'B', 'C'], images=True, extra=[seg((3, 5), (3, 2), B, w=2.6)]))
add('ex4918_q4', lambda: points_figure('Un point à droite de l’axe', **E7, pts=[(4, 1)], names=['D'], images=True, notes=['D se reporte à gauche']))

add('ex4922_enonce', lambda: wrong_figure('Le point Q de Lina', 8, 5, ('v', 4), (1, 3), 'P', (6, 3), correct=False))
add('ex4922_corrige', lambda: wrong_figure('Corriger le point de Lina', 8, 5, ('v', 4), (1, 3), 'P', (6, 3), notes=['Déplacer Q d’un carreau vers la droite']))
add('ex4922_q4', lambda: wrong_figure('Un autre point de Lina', 8, 5, ('v', 4), (2, 4), 'R', (6, 3), notes=['Garder la même ligne que R']))

add('ex4921_enonce', lambda: pic([n(U*3, U*6 + 1.3, 'Trois points à relier', B, 17)] + grid(6, 6) + [dot(p) for p in TRI] + [n(U*1 - .4, U*1 - .4, 'A', B, 16), n(U*5 + .4, U*1 - .4, 'B', B, 16), n(U*3, U*5 + .45, 'C', B, 16)]))
add('ex4921_corrige', lambda: pic(shape_axes('Le pli vertical par C', TRI, [((3, .4), (3, 5.6))], notes=['C’est un axe de symétrie'])))
add('ex4921_h', lambda: pic(shape_axes('Essai d’un pli horizontal', TRI, [], nonaxes=[((.2, 3), (5.8, 3))], show_axes=False, notes=['Ce n’est pas un axe'])))
add('ex4921_q4', lambda: pic(shape_axes('Une maison avec un seul axe', HOUSE, [((3, -.6), (3, 5.6))], notes=['Un seul axe : le pli vertical'])))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
