# -*- coding: utf-8 -*-
r"""Figures du quiz « Le circuit électrique » (physique-chimie 5e, notion 559).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Symboles normalisés repris du cours (../../figures/figures.py) : pile (trait long et fin = borne +), lampe, moteur,
DEL (sens passant = pointe du triangle), résistance, interrupteur ouvert ou fermé.
Rigueur : chaque schéma est construit à partir de son relevé (classe Montage) ; le même relevé sert au dessin et au
calcul. Calcul : pile de tension 1, récepteurs identiques de résistance 1 ; une DEL ne conduit que dans son sens
passant (elle est retirée du calcul tant que le courant voudrait la traverser à l'envers) ; un fil ajouté entre deux
bornes court-circuite ce qui est entre elles. Éclat d'une lampe : intensité 1 = normal (comme seule sur la pile),
entre 0 et 1 = faible, 0 = éteinte. Énoncés et contexte : rien d'allumé, pas de vert, pas la réponse.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig559_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
tikz, lab, ligne, pt, dip, I_fl, rep, repn = _c.tikz, _c.lab, _c.ligne, _c.pt, _c.dip, _c.I_fl, _c.rep, _c.repn
tableau_fig, arc_rot = _c.tableau_fig, _c.arc_rot
LV = "leg,text=otGreenDark"
L, LR, LG, LN = "leg", "legR", "legG", "legN"
ROUGE = "red!70!black,line width=1.1pt"


def _k(p):
    return (round(p[0], 3), round(p[1], 3))


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def boucle(pts_, col="green!55!black"):
    return f"\\draw[{col},line width=4pt,opacity=0.3,line join=round] " + " -- ".join(P(x, y) for x, y in pts_) + ";\n"


def lampe(a, b, niv, cote=1):
    """Lampe ; niv 2 = éclat normal, 1 = éclat faible (traits pâles), 0 = éteinte."""
    s = dip(a[0], a[1], b[0], b[1], "L", niv > 0, cote)
    if niv == 1:
        s = s.replace("fill=yellow!45", "fill=yellow!20").replace("otOrange,line width=0.9pt", "otOrange!55,line width=0.6pt")
    return s


def pile_sans_signes(a, b):
    """Symbole de la pile sans les signes + et − (énoncé de a3) ; borne + (trait long et fin) du côté de b."""
    s = dip(a[0], a[1], b[0], b[1], "pile")
    return "".join(l_ + "\n" for l_ in s.split("\n") if l_ and "$+$" not in l_ and "$-$" not in l_)


# ====================================================================== montages : relevé des dipôles + dessin
class Montage:
    """Segments (a, b, nature, nom) ; natures : pile (borne + en b), fil, coupure, L, M, R, K (ouvert), Kf (fermé),
    D (DEL, sens passant de a vers b) ; fils ajoutés (court-circuit) : nature « fil+ », dessinés en rouge."""

    def __init__(self):
        self.segs = []
        self.centre = {}

    def cote_(self, p, q, kinds):
        n = len(kinds)
        for i, (k, nom) in enumerate(kinds):
            a = (p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n)
            b = (p[0] + (q[0] - p[0]) * (i + 1) / n, p[1] + (q[1] - p[1]) * (i + 1) / n)
            if k in ("pile-", "D-"):
                a, b, k = b, a, k[:-1]
            elif k in ("pile+", "D+"):
                k = k[:-1]
            self.segs.append((a, b, k, nom))
            if nom:
                self.centre[nom] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

    def ajoute_fil(self, *pts_):
        for a, b in zip(pts_, pts_[1:]):
            self.segs.append((a, b, "fil+", None))

    def net(self):
        """Relevé électrique : (nature, a, b, nom, fermé) ; pile : a = borne +, b = borne − ; D : a = côté triangle."""
        out = []
        for a, b, k, nom in self.segs:
            if k == "pile":
                out.append(("pile", _k(b), _k(a), "pile", True))
            elif k in ("fil", "fil+"):
                out.append(("fil", _k(a), _k(b), None, True))
            elif k in ("K", "Kf"):
                out.append(("K", _k(a), _k(b), nom, k == "Kf"))
            elif k in ("L", "M", "R", "D"):
                out.append((k, _k(a), _k(b), nom, True))
        return out

    def dessin(self, I=None, cote=None):
        I = I or {}
        cote = cote or {}
        s, s_plus = "", ""
        for a, b, k, nom in self.segs:
            c = cote.get(nom, 1)
            if k == "fil":
                s += ligne(a, b)
            elif k == "fil+":
                s_plus += ligne(a, b, st=ROUGE)
            elif k == "coupure":
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                lg = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
                ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
                m1, m2 = (m[0] - 0.2 * ux, m[1] - 0.2 * uy), (m[0] + 0.2 * ux, m[1] + 0.2 * uy)
                s += ligne(a, m1) + ligne(m2, b) + pt(*m1) + pt(*m2)
            elif k == "L":
                s += lampe(a, b, eclat(I.get(nom, 0)), c)
            elif k == "D":
                s += dip(a[0], a[1], b[0], b[1], "DEL", I.get(nom, 0) > 0, c)
            elif k == "pile":
                s += dip(a[0], a[1], b[0], b[1], "pile", cote=c)
            else:
                s += dip(a[0], a[1], b[0], b[1], k, False, c)
        if s_plus:
            pts_ = {}
            for a, b, k, nom in self.segs:
                if k == "fil+":
                    for p in (a, b):
                        pts_[_k(p)] = pts_.get(_k(p), 0) + 1
            s_plus += "".join(pt(x, y, "red!70!black") for (x, y), n in pts_.items() if n == 1)
        return s + s_plus


def rect(g, h, d, b, W=3.0, H=2.0, x0=0.0, y0=0.0):
    """Boucle rectangulaire ; côtés = listes de (nature, nom) : gauche (de bas en haut), haut (de gauche à droite),
    droite (de haut en bas), bas (de droite à gauche). pile+ : borne + en haut à gauche ; D+ : passant dans ce sens."""
    m = Montage()
    m.cote_((x0, y0), (x0, y0 + H), g)
    m.cote_((x0, y0 + H), (x0 + W, y0 + H), h)
    m.cote_((x0 + W, y0 + H), (x0 + W, y0), d)
    m.cote_((x0 + W, y0), (x0, y0), b)
    m.W, m.H, m.x0, m.y0 = W, H, x0, y0
    return m


def eclat(i_):
    return 2 if i_ == 1 else (1 if i_ > 0 else 0)


# ---------------------------------------------------------------- calcul exact (fractions) : intensités signées
def _resout(net, actifs, pp, pm, f):
    R = [(nom, f(a), f(b)) for k, a, b, nom, _ in net if nom in actifs]
    adj = {}
    for nom, a, b in R:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    vus, pile_ = {pp, pm}, [pp, pm]
    while pile_:
        x = pile_.pop()
        for y in adj.get(x, ()):
            if y not in vus:
                vus.add(y)
                pile_.append(y)
    inc = sorted((n for n in vus if n not in (pp, pm)), key=str)
    idx = {n: i for i, n in enumerate(inc)}
    m = len(inc)
    A = [[Fr(0)] * (m + 1) for _ in range(m)]
    V = {pp: Fr(1), pm: Fr(0)}
    for nom, a, b in R:
        if a not in vus:
            continue
        for u, v in ((a, b), (b, a)):
            if u in idx:
                A[idx[u]][idx[u]] += 1
                if v in idx:
                    A[idx[u]][idx[v]] -= 1
                else:
                    A[idx[u]][m] += V[v]
    for c in range(m):
        piv = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        for r in range(m):
            if r != c and A[r][c] != 0:
                fac = A[r][c] / A[c][c]
                A[r] = [x - fac * y for x, y in zip(A[r], A[c])]
    for n, i in idx.items():
        V[n] = A[i][m] / A[i][i]
    return {nom: ((V[a] - V[b]) if a in vus else Fr(0)) for nom, a, b in R}


def etats(net, grillees=(), ouverts=()):
    """Intensité signée (de a vers b) dans chaque récepteur ; « court-circuit » si la pile est court-circuitée."""
    par = {}

    def f(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for k, a, b, nom, ferme in net:
        f(a), f(b)
        if k == "fil" or (k == "K" and ferme and nom not in ouverts):
            par[f(a)] = f(b)
    pp, pm = next((f(a), f(b)) for k, a, b, nom, _ in net if k == "pile")
    if pp == pm:
        return "court-circuit"
    recs = [nom for k, a, b, nom, _ in net if k in ("L", "M", "R", "D")]
    actifs = {n for n in recs if n not in grillees}
    while True:
        I = _resout(net, actifs, pp, pm, f)
        bloq = [nom for k, a, b, nom, _ in net if k == "D" and nom in actifs and I[nom] < 0]
        if not bloq:
            break
        actifs -= set(bloq)
    return {n: I.get(n, Fr(0)) for n in recs}


def intensites(m, **kw):
    e = etats(m.net(), **kw)
    return {n: abs(v) for n, v in e.items()}


# ---------------------------------------------------------------- sens du courant : flèches posées sur les fils
def sens_boucle(m):
    """Parcours de la boucle unique depuis la borne + : liste ordonnée des segments (a, b) dans le sens du courant."""
    segs = [(_k(a), _k(b), k, nom) for a, b, k, nom in m.segs if k not in ("fil+",)]
    pile = next(s_ for s_ in segs if s_[2] == "pile")
    cur, ordre, reste = pile[1], [], [s_ for s_ in segs if s_ is not pile]
    while reste:
        s_ = next(s_ for s_ in reste if cur in (s_[0], s_[1]))
        reste.remove(s_)
        a, b = (s_[0], s_[1]) if s_[0] == cur else (s_[1], s_[0])
        ordre.append((a, b, s_[2], s_[3]))
        cur = b
    assert cur == pile[0], "la boucle ne revient pas à la borne −"
    return ordre + [(pile[0], pile[1], "pile", "pile")]   # côté de la pile : fils de − vers + (et dans la pile)


def direction_en(m, p):
    """Direction (d, g, h, b) du courant au point p d'un fil de la boucle unique."""
    for a, b, k, nom in sens_boucle(m):
        if min(a[0], b[0]) - 1e-6 <= p[0] <= max(a[0], b[0]) + 1e-6 and min(a[1], b[1]) - 1e-6 <= p[1] <= max(a[1], b[1]) + 1e-6:
            dx, dy = b[0] - a[0], b[1] - a[1]
            return ("d" if dx > 0 else "g") if abs(dx) > abs(dy) else ("h" if dy > 0 else "b")
    raise ValueError(p)


def fleches(liste, num=False, d=0.42):
    """liste = [(x, y, sens)] ; num : pastilles 1, 2, … posées à côté de chaque flèche (hors du fil)."""
    s = ""
    off = {"d": (0, d), "g": (0, d), "h": (d, 0), "b": (d, 0)}
    for n_, (x, y, sens) in enumerate(liste, 1):
        s += I_fl(x, y, sens)
        if num:
            ox, oy = off[sens]
            if num == "ext":
                ox, oy = -ox if x < 0.5 else ox, -oy if y < 0.5 else oy
            s += f"\\node[num] at ({x + ox:.3f},{y + oy:.3f}) {{{n_}}};\n"
    return s


# ====================================================================== quiz 1 : éléments, boucle, schéma, sens
M_A1 = rect([("pile+", "pile")], [("L", "L")], [("M", "M")], [("Kf", "K")], W=3.0, H=1.9)
G_A1 = intensites(M_A1)


def phare(corr):
    m = M_A1
    s = m.dessin(G_A1 if corr else None)
    s += lab(-0.62, 0.95, "pile", L, "east") + lab(1.5, 2.25, "lampe", L, "south") + lab(3.42, 0.95, "moteur", L, "west")
    s += lab(1.5, -0.42, "interrupteur", L, "north")
    if corr:
        s += lab(-0.62, 0.45, "générateur", LR, "east")
        s += lab(1.5, 2.75, "récepteur", LV, "south") + lab(3.42, 0.45, "récepteur", LV, "west")
        s += lab(1.5, -0.82, "ni générateur, ni récepteur", LG, "north")
        s += lab(1.5, -1.45, "récepteurs : la lampe et le moteur ;\\\\l’interrupteur ouvre ou ferme le circuit", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = phare(False)
FIGURES["a1_corrige"] = phare(True)

M_A2 = rect([("pile+", "pile")], [("M", "M")], [("L", "L")], [("Kf", "K")], W=3.0, H=1.9)
G_A2 = intensites(M_A2, grillees=("L",))


def jade(corr):
    m = M_A2
    s = m.dessin(G_A2 if corr else None)
    s += lab(1.5, 2.3, "moteur", L, "south") + lab(3.42, 0.95, "lampe\\\\grillée", LR, "west") + lab(1.5, -0.42, "interrupteur fermé", L, "north")
    if corr:
        s += boucle([(0.0, 0.0), (0.0, 1.9), (3.0, 1.9), (3.0, 1.25)], "red!60")
        s += lab(3.42, 1.75, "boucle ouverte\\\\dans la lampe", LR, "west")
        s += lab(1.5, -0.95, "une seule boucle, ouverte par le filament cassé :\\\\le moteur s’arrête aussi", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = jade(False)
FIGURES["a2_corrige"] = jade(True)

# a3 : la pile est dessinée avec sa borne + EN BAS (pile- sur le côté gauche) : « toujours celle du haut » est faux
M_A3 = rect([("pile-", "pile")], [("Kf", "K")], [("L", "L")], [("fil", None)], W=3.0, H=2.2)
A3_PLUS = _k(next(b for a, b, k, nom in M_A3.segs if k == "pile"))


def malo(corr):
    m = M_A3
    s = m.dessin(intensites(m) if corr else None)
    if not corr:
        s = "".join(l_ + "\n" for l_ in s.split("\n") if l_ and "{$+$}" not in l_ and "{$-$}" not in l_)
    s += lab(1.5, 2.65, "interrupteur fermé", L, "south") + lab(3.42, 1.1, "lampe", L, "west")
    if not corr:
        s += rep(0.0, 1.32, -0.75, 1.75, "borne du haut", "east") + rep(0.0, 0.88, -0.75, 0.45, "borne du bas", "east")
    else:
        s += rep(-0.3, 1.02, -0.85, 0.45, "trait long et fin :\\\\borne $+$", "east", LV)
        s += rep(-0.15, 1.18, -0.85, 1.85, "trait court et épais :\\\\borne $-$", "east", LN)
        s += lab(1.3, -0.4, "ici, la borne $+$ est celle du bas :\\\\c’est le trait long et fin qui l’indique", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = malo(False)
FIGURES["a3_corrige"] = malo(True)

M_A4 = rect([("pile+", "pile")], [("Kf", "K"), ("fil", None), ("L", "L"), ("fil", None)], [("M", "M")], [("fil", None)], W=3.6, H=2.0)
A4_FL = [(1.35, 2.0, "d"), (3.6, 1.55, "h"), (3.6, 0.45, "b"), (2.6, 0.0, "d"), (1.0, 0.0, "g"), (0.0, 0.3, "b")]
A4_JUSTES = [i + 1 for i, (x, y, s_) in enumerate(A4_FL) if direction_en(M_A4, (x, y)) == s_]


def rayan(corr):
    m = M_A4
    s = m.dessin()
    s += lab(0.45, 2.5, "$K$", L, "south") + lab(2.25, 2.5, "lampe", L, "south") + lab(4.05, 1.0, "moteur", L, "west")
    if not corr:
        s += fleches(A4_FL, num="ext")
    else:
        bon = [(x, y, direction_en(m, (x, y))) for x, y, _ in A4_FL]
        s += fleches(bon)
        for n_, (x, y, s_) in enumerate(A4_FL, 1):
            ok = n_ in A4_JUSTES
            ox, oy = {"d": (0, 0.42), "g": (0, 0.42), "h": (0.42, 0), "b": (0.42, 0)}[s_]
            ox, oy = -ox if x < 0.5 else ox, -oy if y < 0.5 else oy
            s += f"\\node[num,{'draw=otGreenDark,text=otGreenDark' if ok else 'draw=red!70!black,text=red!70!black'}] at ({x + ox:.3f},{y + oy:.3f}) {{{n_}}};\n"
        s += lab(1.8, -0.75, f"sens du courant (flèches rouges) : de la borne $+$\\\\vers la borne $-$ ; justes : {', '.join(map(str, A4_JUSTES))}", LV, "north")
    return tikz(s)


FIGURES["a4_enonce"] = rayan(False)
FIGURES["a4_corrige"] = rayan(True)

M_A5 = rect([("pile+", "pile")], [("L", "L")], [("M", "M")], [("fil", None)], W=2.6, H=1.8)
M_A5r = rect([("pile-", "pile")], [("L", "L")], [("M", "M")], [("fil", None)], W=2.6, H=1.8, x0=4.4)
E_A5, E_A5r = etats(M_A5.net()), etats(M_A5r.net())


def arthur(corr):
    s = M_A5.dessin({k: abs(v) for k, v in E_A5.items()} if corr else None)
    s += M_A5r.dessin({k: abs(v) for k, v in E_A5r.items()} if corr else None, cote={"pile": -1})
    s += lab(1.3, -0.35, "avant", L, "north") + lab(5.7, -0.35, "pile retournée", L, "north")
    s += lab(1.3, 2.2, "lampe", L, "south") + lab(5.7, 2.2, "lampe", L, "south")
    if corr:
        for m, e in ((M_A5, E_A5), (M_A5r, E_A5r)):
            x0 = m.x0
            s += fleches([(x0 + 0.5, 1.8, direction_en(m, (x0 + 0.5, 1.8))), (x0 + 1.3, 0.0, direction_en(m, (x0 + 1.3, 0.0)))])
            sens = 1 if e["M"] > 0 else -1
            s += arc_rot(x0 + 2.6, 0.9, 0.55, -50, 50) if sens == 1 else arc_rot(x0 + 2.6, 0.9, 0.55, 50, -50)
        s += lab(3.5, -0.9, "le courant change de sens partout : le moteur tourne\\\\dans l’autre sens, la lampe brille de la même façon", LV, "north")
    return tikz(s)


FIGURES["a5_enonce"] = arthur(False)
FIGURES["a5_corrige"] = arthur(True)

# ====================================================================== quiz 2 : DEL, conducteurs, court-circuit, erreurs
M_B1 = rect([("pile+", "pile")], [("R", "R")], [("D-", "D")], [("Kf", "K")], W=3.0, H=1.9)
M_B1c = rect([("pile+", "pile")], [("R", "R")], [("D+", "D")], [("Kf", "K")], W=3.0, H=1.9, y0=-4.0)
G_B1, G_B1c = intensites(M_B1), intensites(M_B1c)


def chloe(corr):
    s = M_B1.dessin(G_B1 if corr else None, cote={"D": -1})
    s += lab(1.5, 2.3, "résistance", L, "south") + lab(3.7, 0.95, "DEL", L, "west") + lab(1.5, -0.42, "interrupteur fermé", L, "north")
    if corr:
        s += lab(1.5, -0.95, "sens bloquant : la pointe du triangle\\\\est contre le sens du courant", LR, "north")
        s += M_B1c.dessin(G_B1c) + fleches([(0.5, -2.1, "d"), (3.0, -2.45, "b")])
        s += lab(3.45, -3.05, "DEL\\\\retournée", L, "west")
        s += lab(1.5, -4.42, "DEL retournée : sens passant, elle brille", LV, "north")
    return tikz(s)


FIGURES["b1_enonce"] = chloe(False)
FIGURES["b1_corrige"] = chloe(True)


def testeur_(objet, allume=False, dessin_objet=None):
    """Pile, lampe, deux pinces libres sur la droite (sans lettres) ; l'objet testé est placé entre les pinces."""
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + lampe((0, H), (W, H), 2 if allume else 0) + ligne((W, H), (W, 1.38)) + ligne((W, 0.62), (W, 0), (0, 0))
    s += pt(W, 1.38) + pt(W, 0.62)
    s += dessin_objet if dessin_objet else ""
    s += rep(W + 0.25, 1.0, W + 0.65, 1.0, objet, "west")
    return s


def cuillere_(x, y):
    """Cuillère en acier verticale entre les pinces (de y - 0.38 à y + 0.38)."""
    return (f"\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.6pt] ({x:.2f},{y + 0.22:.2f}) ellipse (0.13 and 0.17);\n"
            f"\\draw[otInk!75,line width=1.6pt,line cap=round] ({x:.2f},{y + 0.05:.2f}) -- ({x:.2f},{y - 0.38:.2f});\n")


FIGURES["b2_enonce"] = tikz(testeur_("cuillère\\\\en acier", False, cuillere_(3.0, 1.0)))
FIGURES["b2_corrige"] = tikz(testeur_("cuillère\\\\en acier", True, cuillere_(3.0, 1.0)),
                             lab(1.5, -0.3, "la lampe s’allume : l’acier est un métal,\\\\la cuillère est conductrice", LV, "north"))

B3_OBJ = [("trombone en acier", "métal", True), ("mine d’un crayon à papier", "graphite", True), ("bouchon en plastique", "plastique", False),
          ("bille de verre", "verre", False)]
_obj = ("\\filldraw[fill=otInk!8,draw=otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt,rounded corners=2pt] "
        "(2.78,0.74) rectangle (3.22,1.26);\n")
FIGURES["b3_enonce"] = tikz(testeur_("objet\\\\testé", False, _obj))
_N3 = ["trombone\\\\en acier", "mine d’un crayon\\\\à papier", "bouchon\\\\en plastique", "bille de verre"]
_T3 = [["objet", "matière", "lampe"]] + [[n3, m_, "allumée" if c else "éteinte"] for n3, (n, m_, c) in zip(_N3, B3_OBJ)]
FIGURES["b3_corrige"] = tikz(tableau_fig(_T3, [3.2, 1.7, 1.6]),
                             lab(3.25, -_c.hauteur_tableau(_T3) - 0.15, "métaux et graphite : conducteurs ;\\\\plastique et verre : isolants", LV, "north"))

M_B4 = rect([("pile+", "pile")], [("L", "L1")], [("fil", None), ("L", "L2"), ("L", "L3"), ("fil", None)], [("fil", None)], W=3.0, H=3.2)
M_B4.ajoute_fil((3.0, 2.4), (3.85, 2.4), (3.85, 0.8), (3.0, 0.8))
G_B4 = intensites(M_B4)
B4_ALLUMEES = sum(1 for n_, i_ in G_B4.items() if i_ > 0)


def iris(corr):
    m = M_B4
    s = m.dessin(G_B4 if corr else None)
    s += lab(1.5, 3.55, "$L_1$", L, "south") + lab(2.55, 2.0, "$L_2$", L, "east") + lab(2.55, 1.2, "$L_3$", L, "east")
    s += lab(4.0, 1.6, "fil\\\\ajouté", LR, "west")
    if corr:
        s += boucle([(0.0, 0.0), (0.0, 3.2), (3.0, 3.2), (3.0, 2.4), (3.85, 2.4), (3.85, 0.8), (3.0, 0.8), (3.0, 0.0), (0.0, 0.0)])
        s += lab(1.9, -0.3, "le courant passe par le fil ajouté :\\\\$L_2$ et $L_3$ s’éteignent, $L_1$ brille davantage", LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = iris(False)
FIGURES["b4_corrige"] = iris(True)

M_B5 = rect([("pile+", "pile")], [("Kf", "K")], [("D+", "D")], [("fil", None)], W=3.0, H=1.9)
B5_FL = [(2.5, 1.9, "g"), (1.5, 0.0, "d")]


def manon(corr):
    m = M_B5
    s = m.dessin()
    s += lab(1.5, 2.35, "interrupteur fermé", L, "south") + lab(3.7, 0.95, "DEL", L, "west")
    if not corr:
        s += fleches(B5_FL)
    else:
        s += fleches([(x, y, direction_en(m, (x, y))) for x, y, _ in B5_FL])
        s += rep(-0.2, 0.87, -0.9, 0.2, "trait court\\\\et épais : $-$", "east", LN)
        s += lab(1.5, -0.35, "flèches corrigées : de la borne $+$ vers la borne $-$ ;\\\\DEL dans le sens passant, mais il manque\\\\la résistance de protection dans la boucle", LV, "north")
    return tikz(s)


FIGURES["b5_enonce"] = manon(False)
FIGURES["b5_corrige"] = manon(True)

# ====================================================================== épreuve : le moulin de la kermesse
M_X = rect([("pile+", "pile")], [("Kf", "K"), ("fil", None), ("L", "L"), ("fil", None)], [("M", "M")], [("fil", None)], W=3.6, H=2.0)
G_X = intensites(M_X)
X_ORDRE = [nom for a, b, k, nom in sens_boucle(M_X) if nom and k != "pile"]


def moulin(I=None, m=M_X, extra="", cote=None):
    s = m.dessin(I, cote)
    s += lab(-0.62, 1.0, "pile plate\\\\$4{,}5$ V", L, "east") + lab(0.45, 2.5, "$K$", L, "south") + lab(2.25, 2.5, "lampe", L, "south")
    s += lab(4.05, 1.0, "moteur\\\\(ailes)", L, "west")
    return s + extra


FIGURES["x_contexte"] = tikz(moulin(), lab(1.8, -0.3, "schéma du moulin", LG, "north"))
FIGURES["x1_corrige"] = tikz(moulin(G_X), rep(0.0, 0.5, -0.65, 0.1, "générateur", "east", LV),
                             lab(1.8, -0.3, "la pile fournit le courant : c’est le générateur ;\\\\la lampe et le moteur sont des récepteurs", LV, "north"))
M_X2 = rect([("pile+", "pile")], [("K", "K"), ("fil", None), ("L", "L"), ("fil", None)], [("M", "M")], [("fil", None)], W=3.6, H=2.0)
G_X2 = intensites(M_X2)
FIGURES["x2_corrige"] = tikz(moulin(G_X2, M_X2), lab(1.8, -0.3, "$K$ ouvert : la boucle unique est coupée,\\\\la lampe s’éteint et le moteur s’arrête", LV, "north"))
FIGURES["x3_corrige"] = tikz(moulin(G_X), lab(1.8, -0.3, "le schéma montre l’ordre des branchements :\\\\pile, $K$, lampe, moteur, retour à la pile ;\\\\pas la place des objets sur la table", LV, "north"))
X4_FL = [(1.35, 2.0, "d"), (3.6, 1.6, "b"), (1.8, 0.0, "g"), (0.0, 0.4, "h")]
_pos = {"K": (0.45, 2.0), "L": (2.25, 2.0), "M": (3.6, 1.0)}
FIGURES["x4_corrige"] = tikz(moulin(G_X), fleches([(x, y, direction_en(M_X, (x, y))) for x, y, _ in X4_FL]),
                             "".join(f"\\node[num,draw=otGreenDark,text=otGreenDark] at ({_pos[n_][0] + (0.0 if n_ != 'M' else -0.62):.2f},{_pos[n_][1] + (-0.55 if n_ != 'M' else 0.0):.2f}) {{{i_}}};\n"
                                     for i_, n_ in enumerate(X_ORDRE, 1)),
                             lab(1.8, -0.3, "de la borne $+$ : $K$ (1), la lampe (2), le moteur (3),\\\\puis retour à la borne $-$", LV, "north"))
M_X5 = rect([("pile+", "pile")], [("Kf", "K"), ("fil", None), ("L", "L"), ("fil", None)], [("M", "M")], [("fil", None), ("D+", "D"), ("R", "R")], W=3.6, H=2.0)
G_X5 = intensites(M_X5)
FIGURES["x5_corrige"] = tikz(moulin(G_X5, M_X5, cote={"D": -1}), lab(2.05, -0.5, "DEL", L, "north"), lab(0.35, -0.5, "résistance", L, "north"),
                             lab(1.8, -1.05, "DEL témoin dans son sens passant,\\\\avec sa résistance de protection", LV, "north"))
X6_OBJ = [("ficelle", False), ("trombone en acier", True), ("paille en plastique", False), ("papier d’aluminium", True), ("mine de crayon à papier", True)]
FIGURES["x6_corrige"] = tikz(tableau_fig([["objet", "il est…"]] + [[n, "conducteur" if c else "isolant"] for n, c in X6_OBJ], [4.3, 2.2]),
                             lab(3.25, -_c.hauteur_tableau([["objet"]] + [[n] for n, c in X6_OBJ]) - 0.15, "conducteurs : métaux (acier, aluminium)\\\\et graphite de la mine", LV, "north"))
M_X7 = rect([("pile+", "pile")], [("Kf", "K"), ("fil", None), ("L", "L"), ("fil", None)], [("M", "M")], [("fil", None)], W=3.6, H=2.0)
M_X7.ajoute_fil((1.8, 2.0), (1.8, 1.3), (2.7, 1.3), (2.7, 2.0))
G_X7 = intensites(M_X7)
FIGURES["x7_corrige"] = tikz(moulin(G_X7, M_X7), lab(2.25, 1.2, "fil", LR, "north"),
                             boucle([(0.0, 0.0), (0.0, 2.0), (1.8, 2.0), (1.8, 1.3), (2.7, 1.3), (2.7, 2.0), (3.6, 2.0), (3.6, 0.0), (0.0, 0.0)]),
                             arc_rot(3.6, 1.0, 0.6, 140, 220),
                             lab(1.8, -0.3, "lampe court-circuitée : elle s’éteint ;\\\\le moteur, seul récepteur, reçoit plus\\\\de courant : il tourne plus vite", LV, "north"))
FIGURES["x8_corrige"] = tikz(moulin(G_X), fleches([(x, y, direction_en(M_X, (x, y))) for x, y, _ in X4_FL]),
                             lab(1.8, -0.3, "le courant sort par la borne $+$ (trait long et fin) :\\\\à l’extérieur de la pile, il va de $+$ vers $-$", LV, "north"))
