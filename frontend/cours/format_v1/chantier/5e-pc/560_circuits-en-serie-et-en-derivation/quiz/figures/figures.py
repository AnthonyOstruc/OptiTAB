# -*- coding: utf-8 -*-
r"""Figures du quiz « Circuits en série et en dérivation » (physique-chimie 5e, notion 560).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Symboles normalisés repris du cours (../../figures/figures.py) : pile (trait long et fin = borne +), lampe, moteur,
interrupteur ouvert ou fermé, nœuds marqués d'un gros point.
Rigueur : chaque schéma est construit à partir de sa liste de dipôles (classe Montage) ; le même relevé sert au dessin
et au calcul. Éclat des lampes (lampes identiques, même pile) calculé par la loi des nœuds avec des récepteurs
identiques : intensité 1 = éclat normal (comme une lampe seule), entre 0 et 1 = éclat faible, 0 = éteinte ; un
interrupteur ouvert, un fil débranché ou une lampe grillée ouvrent leur boucle. Nœuds = points où se rejoignent au
moins trois fils, comptés sur le relevé. Énoncés et contexte sans lampe allumée, sans vert et sans la réponse.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig560_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
tikz, lab, ligne, pt, dip, num_ = _c.tikz, _c.lab, _c.ligne, _c.pt, _c.dip, _c.num_
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
L, LN, LR, LG, LP = "leg", "legN", "legR", "legG", "legP"


def rep(xa, ya, xt, yt, txt, st="leg", anc="west"):
    return _c.rep(xa, ya, xt, yt, txt, anc, st)


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def _k(p):
    return (round(p[0], 3), round(p[1], 3))


# ====================================================================== montages : relevé des dipôles + dessin
class Montage:
    """Segments (p, q, nature, nom, côté) ; nature parmi pile, fil, coupure, L, M, K (ouvert), Kf (fermé)."""

    def __init__(self):
        self.segs = []
        self.centre = {}

    def cote_(self, p, q, kinds, noms, cote=1):
        n = len(kinds)
        for i, k in enumerate(kinds):
            a = (p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n)
            b = (p[0] + (q[0] - p[0]) * (i + 1) / n, p[1] + (q[1] - p[1]) * (i + 1) / n)
            nom = noms.pop(0) if k not in ("fil", "coupure") else None
            self.segs.append((a, b, k, nom, cote))
            if nom:
                self.centre[nom] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

    def net(self):
        """Relevé électrique : (nature, a, b, nom, fermé) ; pile : a = borne +."""
        out = []
        for a, b, k, nom, _ in self.segs:
            if k == "pile":
                out.append(("pile", _k(b), _k(a), "pile", True))
            elif k == "fil":
                out.append(("fil", _k(a), _k(b), None, True))
            elif k in ("K", "Kf"):
                out.append(("K", _k(a), _k(b), nom, k == "Kf"))
            elif k in ("L", "M"):
                out.append((k, _k(a), _k(b), nom, True))
        return out

    def degres(self):
        d = {}
        for a, b, k, nom, _ in self.segs:
            if k == "coupure":
                continue
            for p in (_k(a), _k(b)):
                d[p] = d.get(p, 0) + 1
        return d

    def dessin(self, courants=None, noeuds=True):
        s = ""
        for a, b, k, nom, cote in self.segs:
            if k == "pile":
                s += dip(a[0], a[1], b[0], b[1], "pile")
            elif k == "fil":
                s += ligne(a, b)
            elif k == "coupure":
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                lg = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
                ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
                m1, m2 = (m[0] - 0.22 * ux, m[1] - 0.22 * uy), (m[0] + 0.22 * ux, m[1] + 0.22 * uy)
                s += ligne(a, m1) + ligne(m2, b) + pt(*m1) + pt(*m2)
            elif k == "L":
                i_ = (courants or {}).get(nom, 0)
                s += dip(a[0], a[1], b[0], b[1], "L", eclat(i_), cote)
            else:
                s += dip(a[0], a[1], b[0], b[1], k, False, cote)
        if noeuds:
            s += "".join(pt(x, y, r=0.07) for (x, y), d in sorted(self.degres().items()) if d >= 3)
        return s


def eclat(i_):
    return 2 if i_ == 1 else (1 if i_ > 0 else 0)


def m_serie(haut, droite, bas=("fil",), noms=(), x0=0.0, W=2.6, H=1.8):
    """Une seule boucle : pile à gauche (borne + en haut), éléments en haut, à droite puis en bas."""
    m, noms = Montage(), list(noms)
    m.segs.append(((x0, 0.0), (x0, H), "pile", "pile", 1))
    m.cote_((x0, H), (x0 + W, H), haut, noms)
    m.cote_((x0 + W, H), (x0 + W, 0.0), droite, noms, -1)
    m.cote_((x0 + W, 0.0), (x0, 0.0), bas, noms)
    return m


def m_deriv(branches, princ=("fil",), noms=(), x0=0.0, W1=1.4, dW=1.7, H=1.8, bas_princ=("fil",)):
    """Pile à gauche ; branche principale (fil du haut jusqu'au premier nœud) ; branches verticales ; fil du bas."""
    m, noms = Montage(), list(noms)
    xs = [x0 + W1 + i * dW for i in range(len(branches))]
    m.segs.append(((x0, 0.0), (x0, H), "pile", "pile", 1))
    m.cote_((x0, H), (xs[0], H), princ, noms)
    for xa, xb in zip(xs, xs[1:]):
        m.cote_((xa, H), (xb, H), ("fil",), [])
    for x, br in zip(xs, branches):
        m.cote_((x, H), (x, 0.0), br, noms, -1)
    for xa, xb in zip(xs, xs[1:]):
        m.cote_((xb, 0.0), (xa, 0.0), ("fil",), [])
    m.cote_((xs[0], 0.0), (x0, 0.0), bas_princ, noms)
    m.xs = xs
    return m


# ---------------------------------------------------------------- calcul : intensités relatives (récepteurs identiques)
def etats(net, grillees=()):
    """Intensité dans chaque récepteur (lampe ou moteur), en prenant 1 pour un récepteur seul sur la pile."""
    par = {}

    def f(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for k, a, b, nom, ferme in net:
        f(a), f(b)
        if k == "fil" or (k == "K" and ferme):
            par[f(a)] = f(b)
    pp, pm = next((f(a), f(b)) for k, a, b, nom, _ in net if k == "pile")
    assert pp != pm, "court-circuit de la pile"
    R = [(nom, f(a), f(b)) for k, a, b, nom, _ in net if k in ("L", "M") and nom not in grillees]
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
    out = {nom: (abs(V[a] - V[b]) if a in vus else Fr(0)) for nom, a, b in R}
    out.update({g: Fr(0) for g in grillees})
    return out


def boucle(pts_, col):
    return f"\\draw[{col},line width=4pt,opacity=0.3,line join=round] " + " -- ".join(P(x, y) for x, y in pts_) + ";\n"


def noms_lampes(m, d=0.52, st=L, sauf=()):
    """Étiquettes $L_i$ (ou autres) à droite des dipôles verticaux, au-dessus des dipôles du fil du haut."""
    s = ""
    for nom, (x, y) in m.centre.items():
        if nom in sauf or nom.startswith("_"):
            continue
        txt = {"L1": "$L_1$", "L2": "$L_2$", "L3": "$L_3$", "K": "$K$", "K1": "$K_1$", "K2": "$K_2$"}.get(nom)
        if txt is None:
            continue
        s += lab(x + d, y, txt, st, "west")
    return s


# ====================================================================== quiz 1 : série ou dérivation, nœuds, pannes
M_A1 = m_deriv([("L",), ("M",)], noms=["L", "M"], W1=1.5, dW=2.4)
G_A1 = etats(M_A1.net())


def robot(corr):
    m = M_A1
    s = m.dessin(G_A1 if corr else None)
    s += lab(2.05, 0.9, "lampe\\\\(yeux)", L, "west") + lab(4.32, 0.9, "moteur\\\\(bras)", L, "west")
    if corr:
        s += boucle([(0.0, 0.0), (0.0, 1.8), (1.5, 1.8), (1.5, 0.0), (0.0, 0.0)], "otOrange")
        s += boucle([(3.9, 1.27), (3.9, 1.7), (0.12, 1.7), (0.12, 0.1), (3.9, 0.1), (3.9, 0.53)], "blue!60")
        s += lab(1.95, -0.3, "deux boucles passent par la pile :\\\\montage en dérivation", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = robot(False)
FIGURES["a1_corrige"] = robot(True)

M_A2 = m_serie(("Kf", "L"), ("M",), noms=["K", "L", "M"], W=3.6)
M_A2c = m_serie(("Kf", "L"), ("M",), bas=("fil", "coupure", "fil"), noms=["K", "L", "M"], W=3.6)
G_A2c = etats(M_A2c.net())


def ines(corr):
    m = M_A2c if corr else M_A2
    s = m.dessin(G_A2c if corr else None)
    s += lab(0.9, 2.05, "interrupteur\\\\fermé", L, "south") + lab(2.7, 2.2, "lampe", L, "south") + lab(4.05, 0.9, "moteur", L, "west")
    if corr:
        s += lab(1.8, -0.15, "fil débranché", LR, "north")
        s += lab(1.8, -0.75, "une seule boucle, ouverte :\\\\la lampe et le moteur s’arrêtent", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = ines(False)
FIGURES["a2_corrige"] = ines(True)

M_A3 = m_deriv([("L",), ("L",), ("L",)], noms=["L1", "L2", "L3"], W1=1.4, dW=1.7)
G_A3 = etats(M_A3.net())
A3_NOEUDS = sorted(p for p, d in M_A3.degres().items() if d >= 3)
A3_COINS = sorted(p for p, d in M_A3.degres().items() if d == 2 and p[0] in (0.0, round(M_A3.xs[-1], 3)) and p[1] in (0.0, 1.8))


def poupee(corr):
    m = M_A3
    s = m.dessin(G_A3 if corr else None, noeuds=corr) + noms_lampes(m)
    if corr:
        for x, y in A3_NOEUDS:
            s += lab(x, y + 0.14, "nœud", LR, "south") if y > 0 else lab(x, y - 0.14, "nœud", LR, "north")
        for x, y in A3_COINS:
            s += lab(x, y + 0.14, "coin", LG, "south") if y > 0 else lab(x, y - 0.14, "coin", LG, "north")
        s += lab(2.4, -0.72, "$4$ nœuds : trois fils s’y rejoignent ;\\\\aux coins, seulement deux fils", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = poupee(False)
FIGURES["a3_corrige"] = poupee(True)

M_A4 = m_serie(("L", "L"), ("L",), noms=["L1", "L2", "L3"], W=3.0)
G_A4 = etats(M_A4.net(), grillees=("L2",))


def marionnettes(corr):
    m = M_A4
    s = m.dessin(G_A4 if corr else None)
    s += lab(0.75, 2.25, "$L_1$", L, "south") + lab(3.52, 0.9, "$L_3$", L, "west")
    s += lab(2.25, 2.25, "$L_2$ grillée" if corr else "$L_2$", LR if corr else L, "south")
    if corr:
        s += lab(1.5, -0.3, "la boucle unique est ouverte :\\\\aucune lampe ne reste allumée", LV, "north")
    return tikz(s)


FIGURES["a4_enonce"] = marionnettes(False)
FIGURES["a4_corrige"] = marionnettes(True)

M_A5 = m_deriv([("L",), ("L",)], princ=("L",), noms=["L1", "L2", "L3"], W1=2.0, dW=2.5)
G_A5 = etats(M_A5.net())
G_A5_L2 = etats(M_A5.net(), grillees=("L2",))
G_A5_L1 = etats(M_A5.net(), grillees=("L1",))


def maelys(corr):
    m = M_A5
    if not corr:
        s = m.dessin() + lab(1.0, 2.25, "$L_1$", L, "south") + noms_lampes(m, sauf=("L1",))
        return tikz(s)
    s = m.dessin(G_A5_L2) + lab(1.0, 2.25, "$L_1$", L, "south") + noms_lampes(m, sauf=("L1", "L2"))
    s += lab(2.52, 0.9, "$L_2$\\\\grillée", LR, "west") + lab(5.6, 0.9, "$L_2$ grillée :\\\\$L_1$ et $L_3$ restent\\\\allumées", LV, "west")
    s2 = m.dessin(G_A5_L1) + lab(1.0, 2.25, "$L_1$ grillée", LR, "south") + noms_lampes(m, sauf=("L1",))
    s2 += lab(5.6, 0.9, "$L_1$ grillée :\\\\les trois lampes\\\\s’éteignent", LV, "west")
    return tikz(s, "\\begin{scope}[shift={(0,-3.2)}]\n", s2, "\\end{scope}\n")


FIGURES["a5_enonce"] = maelys(False)
FIGURES["a5_corrige"] = maelys(True)


# ====================================================================== quiz 2 : éclat, interrupteur, maison, pièges
M_B1a = m_serie(("fil",), ("L",), noms=["L"], W=1.6, H=1.6)
M_B1b = m_serie(("L",), ("L",), noms=["L1", "L2"], x0=3.4, W=2.4, H=1.6)
G_B1a, G_B1b = etats(M_B1a.net()), etats(M_B1b.net())


def hugo(corr):
    s = M_B1a.dessin(G_B1a if corr else None) + M_B1b.dessin(G_B1b if corr else None)
    if corr:
        s += lab(0.8, -0.3, "une lampe seule :\\\\éclat normal", LV, "north") + lab(4.6, -0.3, "deux lampes en série :\\\\éclat plus faible", LV, "north")
    else:
        s += lab(0.8, -0.3, "circuit 1", L, "north") + lab(4.6, -0.3, "circuit 2", L, "north")
    return tikz(s)


FIGURES["b1_enonce"] = hugo(False)
FIGURES["b1_corrige"] = hugo(True)

M_B2 = m_deriv([("L",), ("L",)], noms=["L1", "L2"], W1=1.5, dW=1.8)
M_B2r = m_serie(("fil",), ("L",), noms=["L0"], x0=5.1, W=1.5, H=1.8)
G_B2, G_B2r = etats(M_B2.net()), etats(M_B2r.net())


def rose(corr):
    s = M_B2.dessin(G_B2 if corr else None) + noms_lampes(M_B2)
    if corr:
        s += M_B2r.dessin(G_B2r) + lab(5.85, -0.3, "une lampe\\\\seule", L, "north")
        s += lab(3.3, -1.2, "en dérivation, chaque lampe brille normalement,\\\\comme une lampe seule", LV, "north")
    return tikz(s)


FIGURES["b2_enonce"] = rose(False)
FIGURES["b2_corrige"] = rose(True)

M_B3 = m_deriv([("L",), ("M",)], noms=["L", "M"], W1=1.6, dW=2.4)
M_B3c = m_deriv([("L",), ("K", "M")], noms=["L", "K", "M"], W1=1.6, dW=2.4)
G_B3c = etats(M_B3c.net())
B3_POS = {1: ((0.8, 1.8), (0.8, 2.38)), 2: ((1.6, 1.47), (1.05, 1.47)), 3: ((4.0, 1.5), (4.55, 1.5)), 4: ((0.8, 0.0), (0.8, -0.58))}


def arthur(corr):
    if not corr:
        s = M_B3.dessin() + lab(2.1, 0.9, "lampe", L, "west") + lab(4.42, 0.9, "moteur", L, "west")
        for n, (a, b) in B3_POS.items():
            s += _c.repn(a[0], a[1], b[0], b[1], n)
        return tikz(s)
    s = M_B3c.dessin(G_B3c) + lab(2.1, 0.9, "lampe", L, "west") + lab(4.42, 0.45, "moteur", L, "west")
    s += _c.repn(4.15, 1.35, 4.58, 1.35, 3) + lab(4.85, 1.35, "$K$ ouvert", L, "west")
    s += lab(2.4, -0.3, "$K$ dans la branche du moteur : il ne commande\\\\que le moteur, la lampe reste allumée", LV, "north")
    return tikz(s)


FIGURES["b3_enonce"] = arthur(False)
FIGURES["b3_corrige"] = arthur(True)


def boite(x, y0, y1, txt, w):
    return (f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=2pt] {P(x - w / 2, y0)} rectangle {P(x + w / 2, y1)};\n"
            + lab(x, (y0 + y1) / 2, txt, LP, "center"))


def installation(branches, tableau, xs, corr, general=False, legendes_bas=None):
    """Tableau (boîte à gauche) ; branches en dérivation : ('lampe', interrupteur) ou ('boite', texte, largeur, interrupteur)."""
    yh = 2.4
    s = f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.8pt,rounded corners=3pt] (-0.5,-0.2) rectangle (0.9,2.6);\n"
    s += lab(0.2, 1.2, tableau, LP, "center")
    x_dep = 0.9
    if general:
        s += ligne((0.9, yh), (1.2, yh)) + dip(1.2, yh, 1.8, yh, "Kf") + lab(1.5, 2.7, "interrupteur\\\\général", LP, "south")
        x_dep = 1.8
    s += ligne((x_dep, yh), (xs[-1], yh)) + ligne((0.9, 0.1), (xs[-1], 0.1))
    for x, br in zip(xs, branches):
        s += ligne((x, yh), (x, 2.3)) + dip(x, 2.3, x, 1.7, "Kf", cote=-1)
        if br[0] == "lampe":
            s += dip(x, 1.7, x, 0.1, "L", 2 if corr else 0, -1)
        else:
            _, txt, w = br
            s += ligne((x, 1.7), (x, 1.55)) + boite(x, 0.55, 1.55, txt, w) + ligne((x, 0.55), (x, 0.1))
    s += "".join(pt(x, yh, r=0.07) + pt(x, 0.1, r=0.07) for x in xs[:-1])
    for x, t in (legendes_bas or {}).items():
        s += lab(x, -0.05, t, L, "north")
    return s


B4_XS = (1.9, 3.5, 5.25, 7.05)
B4_BR = [("lampe",), ("lampe",), ("boite", "machine\\\\à laver", 1.7), ("boite", "four", 1.0)]


def mehdi(corr):
    s = installation(B4_BR, "tableau\\\\élec-\\\\trique", B4_XS, corr, legendes_bas={1.9: "chambre", 3.5: "couloir"})
    if corr:
        s += lab(3.2, -0.65, "chaque appareil a sa boucle et son interrupteur :\\\\ils sont branchés en dérivation", LV, "north")
    return tikz(s)


FIGURES["b4_enonce"] = mehdi(False)
FIGURES["b4_corrige"] = mehdi(True)

M_B5 = m_deriv([("Kf", "L"), ("L",)], noms=["K", "L1", "L2"], W1=1.6, dW=1.8)
G_B5 = etats(M_B5.net())
B5_NOEUDS = sorted(p for p, d in M_B5.degres().items() if d >= 3)


def nolan(corr):
    m = M_B5
    s = m.dessin(G_B5 if corr else None) + noms_lampes(m, d=0.5)
    if corr:
        for x, y in B5_NOEUDS:
            s += lab(x, y + 0.14, "nœud", LR, "south") if y > 0 else lab(x, y - 0.14, "nœud", LR, "north")
        s += lab(3.4, 1.94, "coin", LG, "south") + lab(3.4, -0.14, "coin", LG, "north")
        s += lab(1.9, -0.7, "deux boucles : $L_1$ et $L_2$ brillent normalement ;\\\\$K$ ne commande que $L_1$", LV, "north")
    return tikz(s)


FIGURES["b5_enonce"] = nolan(False)
FIGURES["b5_corrige"] = nolan(True)


# ====================================================================== épreuve : la maquette de la fête foraine
def maquette(princ="Kf", grillees=(), allume=False):
    m = m_deriv([("L",), ("L",), ("Kf", "M")], princ=(princ,), noms=["K1", "L1", "L2", "K2", "M"], W1=2.2, dW=1.8)
    g = etats(m.net(), grillees)
    return m, g, m.dessin(g if allume else None)


M_X, G_X, _SX = maquette()


def etiquettes_x(sauf=()):
    s = ""
    if "K1" not in sauf:
        s += lab(1.1, 2.18, "$K_1$", L, "south")
    if "L1" not in sauf:
        s += lab(2.72, 0.9, "$L_1$", L, "west")
    if "L2" not in sauf:
        s += lab(4.52, 0.9, "$L_2$", L, "west")
    return s + lab(6.15, 1.35, "$K_2$", L, "west") + lab(6.22, 0.45, "manège", L, "west")


FIGURES["x_contexte"] = tikz(_SX, etiquettes_x(), lab(3.0, -0.3, "schéma de la maquette", LG, "north"))


def x1_fig():
    m, g, s = maquette(allume=True)
    s += boucle([(0.12, 0.12), (0.12, 1.68), (2.2, 1.68), (2.2, 0.12), (0.12, 0.12)], "otOrange")
    s += boucle([(0.0, 0.0), (0.0, 1.8), (4.0, 1.8), (4.0, 0.0), (0.0, 0.0)], "green!55!black")
    s += boucle([(5.8, 0.82), (5.8, 1.92), (-0.12, 1.92), (-0.12, -0.12), (5.8, -0.12), (5.8, 0.08)], "blue!60")
    s += etiquettes_x() + lab(2.9, -0.35, "trois boucles passent par la pile :\\\\$L_1$, $L_2$ et le moteur sont en dérivation", LV, "north")
    return tikz(s), g


FIGURES["x1_corrige"], G_X1 = x1_fig()


def x2_fig():
    m, g, s = maquette()
    s += boucle([(2.2, 1.8), (0.0, 1.8), (0.0, 0.0), (2.2, 0.0)], "blue!60")
    s += lab(2.2, 1.94, "nœud", LR, "south") + lab(2.2, -0.14, "nœud", LR, "north")
    s += etiquettes_x() + lab(2.9, -0.6, "branche principale (en bleu), entre deux nœuds :\\\\elle contient la pile et $K_1$", LV, "north")
    return tikz(s)


FIGURES["x2_corrige"] = x2_fig()


def x3_fig():
    m, g, s = maquette(grillees=("L2",), allume=True)
    s += etiquettes_x() + lab(4.0, -0.14, "$L_2$ grillée", LR, "north")
    s += lab(2.9, -0.72, "$L_1$ reste allumée et le manège tourne :\\\\leurs boucles restent fermées", LV, "north")
    return tikz(s), g


FIGURES["x3_corrige"], G_X3 = x3_fig()

# x4 : quatre montages en série (1 à 4 lampes identiques, même pile)
X4_MONT = {
    4: m_serie(("L", "L"), ("L",), ("L", "fil"), noms=["La", "Lb", "Lc", "Ld"], W=2.2, H=1.3),
    3: m_serie(("L", "L"), ("L",), noms=["La", "Lb", "Lc"], W=2.2, H=1.3),
    2: m_serie(("L",), ("L",), noms=["La", "Lb"], W=2.2, H=1.3),
    1: m_serie(("fil",), ("L",), noms=["La"], W=2.2, H=1.3),
}
X4_I = {n: etats(m.net()) for n, m in X4_MONT.items()}
X4_RANG = sorted(X4_MONT, key=lambda n: X4_I[n]["La"])          # du moins brillant au plus brillant
X4_JAUNE = {Fr(1): 55, Fr(1, 2): 34, Fr(1, 3): 22, Fr(1, 4): 12}


def lampe_I(m, I):
    """Remplace le dessin des lampes : jaune d'autant plus soutenu que l'intensité est grande."""
    s = m.dessin(None)
    pct = X4_JAUNE[I]
    for nom, (x, y) in m.centre.items():
        s += f"\\draw[fil,fill=yellow!{pct}] {P(x, y)} circle (0.25);\n\\draw[fil] {P(x - 0.177, y - 0.177)} -- {P(x + 0.177, y + 0.177)} {P(x - 0.177, y + 0.177)} -- {P(x + 0.177, y - 0.177)};\n"
    return s


def x4_fig():
    s = ""
    pos = [(0.0, 0.0), (3.95, 0.0), (0.0, -2.9), (3.95, -2.9)]
    noms = {1: "une lampe seule", 2: "$2$ lampes en série", 3: "$3$ lampes en série", 4: "$4$ lampes en série"}
    for r, (n, (dx, dy)) in enumerate(zip(X4_RANG, pos), start=1):
        s += f"\\begin{{scope}}[shift={{({dx},{dy})}}]\n" + lampe_I(X4_MONT[n], X4_I[n]["La"])
        s += num_(-0.88, 0.65, r) + lab(1.1, -0.3, noms[n], L, "north") + "\\end{scope}\n"
    s += lab(2.9, -3.8, "rangés de $1$ (lampes les moins brillantes)\\\\à $4$ (lampe la plus brillante) : plus il y a\\\\de lampes en série, plus chacune brille faiblement", LV, "north")
    return tikz(s)


FIGURES["x4_corrige"] = x4_fig()


def x5_fig():
    m, g, s = maquette(princ="K", allume=True)
    s += etiquettes_x(sauf=("K1",)) + lab(1.1, 2.25, "$K_1$ ouvert", L, "south")
    s += lab(2.9, -0.35, "$K_1$ est dans la branche principale :\\\\toutes les boucles sont ouvertes ; les lampes\\\\s’éteignent et le manège s’arrête", LV, "north")
    return tikz(s), g


FIGURES["x5_corrige"], G_X5 = x5_fig()

X6_XS = (2.95, 4.85, 6.75)
X6_BR = [("boite", "grande\\\\roue", 1.4), ("boite", "carrousel", 1.7), ("boite", "stand de\\\\crêpes", 1.6)]


def x6_fig():
    s = installation(X6_BR, "armoire\\\\élec-\\\\trique", X6_XS, True, general=True)
    s += lab(3.4, -0.3, "chaque manège a sa boucle et son interrupteur ;\\\\l’interrupteur général, dans la branche\\\\principale, coupe tout d’un coup", LV, "north")
    return tikz(s)


FIGURES["x6_corrige"] = x6_fig()

M_X7s = m_serie(("L", "L"), ("fil",), noms=["La", "Lb"], W=2.4, H=1.5)
M_X7d = m_deriv([("L",), ("L",)], noms=["La", "Lb"], x0=4.0, W1=1.2, dW=1.6, H=1.5)
G_X7s, G_X7d = etats(M_X7s.net()), etats(M_X7d.net())


def x7_fig():
    s = M_X7s.dessin(G_X7s) + M_X7d.dessin(G_X7d)
    s += lab(1.2, -0.3, "côte à côte, mais une seule\\\\boucle : en série", LN, "north")
    s += lab(5.0, -0.3, "deux boucles :\\\\en dérivation", LN, "north")
    s += lab(3.2, -1.35, "c’est le nombre de boucles qui compte,\\\\pas la place des lampes sur le dessin", LV, "north")
    return tikz(s)


FIGURES["x7_corrige"] = x7_fig()


def x8_fig():
    m, g, s = maquette(allume=True)
    s += etiquettes_x() + lab(2.9, -0.35, "$L_1$ et $L_2$ brillent normalement, avec le même éclat :\\\\chacune a sa propre boucle avec la pile", LV, "north")
    return tikz(s), g


FIGURES["x8_corrige"], G_X8 = x8_fig()
