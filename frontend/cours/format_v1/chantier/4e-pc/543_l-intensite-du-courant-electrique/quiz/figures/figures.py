# -*- coding: utf-8 -*-
r"""Figures du quiz « L'intensité du courant électrique » (physique-chimie 4e, notion 543).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les symboles normalisés du cours (figures/figures.py : dip, pile dont la borne + est du côté du second point,
ampèremètre avec COM côté sortie du courant, DEL dessinée dans le sens passant). Sens conventionnel : de la borne +
vers la borne − à l'extérieur du générateur. Énoncés et contexte sans vert et sans réponse ; vert foncé = réponses ;
aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (INTENSITES).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig543_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
ROUGE = "red!70!black"
dip, ligne, pt, lab, I_fl, com, ecran, num, boucle = _c.dip, _c.ligne, _c.pt, _c.lab, _c.I_fl, _c.com, _c.ecran, _c.num, _c.boucle

# intensités dessinées (relues par la vérification)
INTENSITES = {
    "c1": 0.14, "c2": (0.74, 0.26, 0.48), "c3": (0.27, 0.09, 0.16, 0.52),
    "x": (0.9, 0.34, 0.56), "x7": (0.34, 0.56, 0.75, 1.65), "x8": (1.65, 1.1, 2.75, 2),
}


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(corps) + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def numV(x, y, n):
    return f"\\node[num,draw={VD},text={VD}] at ({f(x)},{f(y)}) {{{n}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, st = {
        "navy": ("otSky", "otNavy", "cel"),
        "vert": ("otGreen!18", VD, f"cel,text={VD}"),
    }[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def pile_boites(lignes, w=5.0, pas=0.4):
    """Cases empilées reliées par des flèches : lignes = [(texte, ton, hauteur)]."""
    s, y = "", 0.0
    for i, (t, ton, h) in enumerate(lignes):
        s += boite(w / 2, y - h / 2, w, h, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += f"\\draw[fl,{col}] ({f(w / 2)},{f(y - h - 0.04)}) -- ({f(w / 2)},{f(y - h - pas + 0.04)});\n"
        y -= h + pas
    return s


def tableau(lignes, larg, h=0.56, styles=None):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne_ in enumerate(lignes):
        for j, t in enumerate(ligne_):
            s += noeud((xs[j] + xs[j + 1]) / 2, -i * h - h / 2, t, styles[i][j] if styles else "cel")
    H = len(lignes) * h
    s += f"\\draw[tabT] (0,0) rectangle ({f(xs[-1])},{f(-H)});\n"
    for x in xs[1:-1]:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(-H)});\n"
    for i in range(1, len(lignes)):
        s += f"\\draw[tabT] (0,{f(-i * h)}) -- ({f(xs[-1])},{f(-i * h)});\n"
    return s


def conversion(chiffres, legende):
    """Tableau de conversion A → mA (unités, dixièmes, centièmes, millièmes = mA)."""
    return (tableau([["A", "dixièmes", "centièmes", "mA"], [f"${c}{{,}}$" if k == 0 else f"${c}$" for k, c in enumerate(chiffres)]], [1.1, 2.1, 2.1, 1.1],
                    styles=[["cel,text=otMuted"] * 4, ["cel"] + [f"cel,text={VD}"] * 3])
            + noeud(3.2, -1.35, legende, f"cel,text={VD}", "north"))


# ###################################################################### QUIZ 1 : schématiser, sens du courant
FIGURES["a1_enonce"] = fig(dip(0, 0, 2.0, 0, "L"), pt(0, 0), pt(2.0, 0))
FIGURES["a1_corrige"] = fig(
    dip(0, 0, 1.6, 0, "L"), lab(0.8, -0.45, "lampe", LV, "north"),
    dip(2.8, 0, 4.4, 0, "A"), lab(3.6, -0.45, "ampèremètre", "legG", "north"),
    lab(2.2, -1.15, r"cercle barré d’une croix : la lampe\\cercle avec la lettre A : l’ampèremètre", LV, "north"))


def regle2():
    W, H = 3.0, 1.8
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "L") + ligne((W, H), (W, 0), (2.2, 0))
    s += "\\filldraw[fill=otMuted!25,draw=otMuted,line width=0.7pt] (0.8,-0.13) rectangle (2.2,0.13);\n" + ligne((0.8, 0), (0, 0))
    s += lab(1.5, -0.3, "règle en plastique", "legG", "north")
    s += lab(1.5, H + 0.35, "lampe", "legG", "south")
    s += lab(1.5, -0.95, r"isolant : le courant ne passe pas,\\la lampe s’éteint", LV, "north")
    return fig(s)


FIGURES["a2_corrige"] = regle2()
SYM3 = [("DEL", r"diode\\électroluminescente"), ("pile", "pile"), ("M", "moteur"), ("K", r"interrupteur\\ouvert")]


def symboles3(cor=False):
    s = ""
    for k, (kind, nom) in enumerate(SYM3):
        x, y = 3.4 * (k % 2), -2.1 * (k // 2)
        s += num(x - 1.25, y, k + 1) + dip(x - 0.75, y, x + 0.75, y, kind)
        if cor:
            s += lab(x, y - 0.42, nom, LV, "north")
    return fig(s)


FIGURES["a3_enonce"] = symboles3()
FIGURES["a3_corrige"] = symboles3(cor=True)


def trajet4(cor=False):
    W, H = 3.4, 2.0
    s = dip(0, H, 0, 0, "pile")                                   # borne + en bas
    s += dip(0, 0, W, 0, "M") + dip(W, 0, W, H, "L", allumee=cor) + dip(W, H, 0, H, "Kf")
    s += lab(W / 2, -0.38, "moteur", "legG", "north") + lab(W + 0.6, H / 2, "lampe", "legG", "west")
    s += lab(W / 2, H + 0.12, "interrupteur", "legG", "south")
    if cor:
        s += I_fl(0.8, 0, "d") + I_fl(W, 0.42, "h") + I_fl(W - 0.65, H, "g")
        s += numV(W / 2, 0.55, 1) + numV(W - 0.75, H / 2, 2) + numV(W / 2, H - 0.55, 3) + numV(0.85, H - 0.62, 4)
        s += lab(W / 2, -0.85, r"de la borne $+$ (en bas)\\à la borne $-$ (en haut)", LV, "north")
    return fig(s)


FIGURES["a4_enonce"] = trajet4()
FIGURES["a4_corrige"] = trajet4(cor=True)


def ventil5(cor=False):
    W, H = 3.0, 1.8
    s = dip(0, H, 0, 0, "pile") if cor else dip(0, 0, 0, H, "pile")
    d = dip(0, H, W, H, "DEL")
    if cor:                                                       # diode bloquante : pas de lumière
        d = "".join(l for l in d.splitlines(keepends=True) if "otOrange" not in l)
    s += d + dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += lab(W / 2, H + 0.55, "diode témoin", "legG", "south") + lab(W + 0.4, H / 2, "ventilateur", "legG", "west")
    if cor:
        s += lab(W / 2, -0.25, r"pile retournée :\\la diode bloque le courant,\\le ventilateur s’arrête", LV, "north")
    return fig(s)


FIGURES["a5_enonce"] = ventil5()
FIGURES["a5_corrige"] = ventil5(cor=True)


# ###################################################################### QUIZ 2 : série ou dérivation, mesure
def maquette1(cor=False):
    W1, W2, H = 2.0, 2.0, 1.9
    xa, xb = W1, W1 + W2
    s = _c.derivation(0.0, W1, W2, H, kinds=("L", "M"), noms=None, allumees=(False, False), noeuds=False)
    s += lab(xa, -0.15, "lampe", "legG", "north") + lab(xb, -0.15, "ventilateur", "legG", "north")
    if cor:
        s = boucle(0.0, 0.0, xb, H, VD) + s
        s += lab(xa - 0.4, H / 2, "grillée", "legR", "east")
        s += lab(xb / 2, -0.7, r"la boucle du ventilateur reste fermée :\\il continue de tourner", LV, "north")
    return fig(s)


FIGURES["b1_enonce"] = maquette1()
FIGURES["b1_corrige"] = maquette1(cor=True)


def branche2(cor=False):
    xa, xb, H, yk = 1.8, 3.6, 2.2, 1.15
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (xb, H)) + ligne((xb, 0), (0, 0))
    s += dip(xa, H, xa, yk, "K" if cor else "Kf", cote=-1) + dip(xa, yk, xa, 0, "L", allumee=not cor, cote=-1)
    s += dip(xb, H, xb, 0, "L", allumee=True, cote=-1)
    s += pt(xa, H) + pt(xa, 0)
    s += lab(xa - 0.4, (H + yk) / 2, "$K$", "leg", "east") + lab(xa - 0.55, yk / 2, "$L_1$", "leg", "east")
    s += lab(xb + 0.55, H / 2, "$L_2$", "leg", "west")
    if cor:
        s = boucle(0.0, 0.0, xb, H, VD) + s
        s += lab(xb / 2, -0.3, r"$K$ ouvert : seule la branche\\de $L_1$ est coupée", LV, "north")
    return fig(s)


FIGURES["b2_enonce"] = branche2()
FIGURES["b2_corrige"] = branche2(cor=True)
FIGURES["b3_corrige"] = fig(conversion((0, 0, 6, 5), r"$0{,}065$ A $= 65$ mA\\(on multiplie par $1~000$)"))


def mesure4():
    W, H = 3.4, 1.9
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 1.6, H, "A") + com(0.95, H - 0.22, "north west")
    s += ligne((1.6, H), (W, H)) + dip(W, H, W, 0, "L", allumee=True, cote=-1) + ligne((W, 0), (0, 0))
    s += I_fl(0.3, H, "d")
    s += lab(1.7, H + 0.5, r"en série : le courant entre\\par A et sort par COM", LV, "south")
    s += lab(1.7, -0.3, r"calibre : le plus grand d’abord,\\puis le plus petit qui convient", LV, "north")
    return fig(s)


FIGURES["b4_corrige"] = mesure4()
FIGURES["b5_enonce"] = fig(_c.multimetre(0.0, 0.0, "$0{,}46$", "2 A"),
                           lab(1.6, 0.3, r"multimètre utilisé\\en ampèremètre,\\calibre $2$ A", "leg", "west"))
FIGURES["b5_corrige"] = fig(
    tableau([["calibre", r"pour $0{,}46$ A $= 460$ mA"],
             ["$200$ mA", r"impossible : $460 > 200$"],
             ["$2$ A", "le plus précis possible"],
             ["$10$ A", "possible, moins précis"]], [1.6, 4.6],
            styles=[["cel,text=otMuted"] * 2, ["cel", f"cel,text={ROUGE}"], ["cel", f"cel,text={VD}"], ["cel", f"cel,text={VD}"]]),
    noeud(3.1, -2.45, r"bornes A et COM inversées :\\l’écran affiche $-0{,}46$", f"cel,text={VD}", "north"))


# ###################################################################### QUIZ 3 : unicité, nœuds, court-circuit
def serie1(cor=False):
    W, H = 4.2, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 1.4, H, "A") + com(0.95, H - 0.25, "north west")
    s += dip(1.4, H, 2.8, H, "L", allumee=True) + ligne((2.8, H), (W, H)) + dip(W, H, W, 0, "M", cote=-1)
    s += ligne((W, 0), (3.0, 0)) + dip(3.0, 0, 1.6, 0, "A") + ligne((1.6, 0), (0, 0)) + com(1.95, -0.14, "north east")
    s += ecran(0.7, H + 0.6, r"$A_1$ : $0{,}14$ A")
    s += ecran(2.3, -0.85, r"$A_2$ : $0{,}14$ A", col=VD) if cor else ecran(2.3, -0.85, r"$A_2$ : ?")
    if cor:
        s += lab(2.1, -1.35, "en série : même intensité partout", LV, "north")
    return fig(s)


FIGURES["c1_enonce"] = serie1()
FIGURES["c1_corrige"] = serie1(cor=True)


def noeuds2(cor=False):
    H = 2.0
    s = _c.derivation(0.0, 2.0, 2.4, H, kinds=("L", "M"), noms=None, allumees=(False, False), noeuds=False)
    s += I_fl(0.75, H, "d", "$I = 0{,}74$ A", "south")
    s += I_fl(2.0, 1.6, "b", "$I_1 = 0{,}26$ A", "west")
    s += I_fl(4.4, 0.4, "b", "$I_2 = 0{,}48$ A" if cor else r"$I_2 = \;?$", "east", st=LV if cor else "legR")
    if cor:
        s += lab(2.2, -0.3, r"$I_2 = I - I_1 = 0{,}74 - 0{,}26 = 0{,}48$ A", LV, "north")
    return fig(s)


FIGURES["c2_enonce"] = noeuds2()
FIGURES["c2_corrige"] = noeuds2(cor=True)


def train3(cor=False):
    H = 2.0
    xs, kinds = (1.7, 3.2, 4.7), ("M", "L", "L")
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
    for k, (x, kind) in enumerate(zip(xs, kinds), 1):
        s += dip(x, H, x, 0, kind, cote=-1) + I_fl(x, 0.4, "b", f"$I_{k}$", "west")
    for x in xs[:2]:
        s += pt(x, H) + pt(x, 0)
    s += I_fl(0.75, H, "d", "$I = 0{,}52$ A" if cor else r"$I = \;?$", "south", st=LV if cor else "legR")
    if cor:
        s += lab(2.4, -0.3, r"$I_2 = 90$ mA $= 0{,}09$ A\\$I = 0{,}27 + 0{,}09 + 0{,}16 = 0{,}52$ A", LV, "north")
    return fig(s)


FIGURES["c3_enonce"] = train3()
FIGURES["c3_corrige"] = train3(cor=True)


def moteur4(cor=False):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "L", allumee=cor) + dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += ligne((W, 1.6), (W + 0.9, 1.6), (W + 0.9, 0.4), (W, 0.4)) + pt(W, 1.6) + pt(W, 0.4)
    s += lab(W + 1.05, 1.0, r"fil de\\connexion", "legG", "west")
    if cor:
        s += I_fl(0.6, H, "d") + I_fl(W + 0.9, 1.0, "b") + I_fl(1.5, 0, "g")
        s += lab(W - 0.45, 1.0, r"le moteur\\s’arrête", LV, "east")
        s += lab(1.5, H + 0.55, "la lampe reste allumée", LV, "south")
    return fig(s)


FIGURES["c4_enonce"] = moteur4()
FIGURES["c4_corrige"] = moteur4(cor=True)


def pile5(cor=False):
    W, H, xf = 4.2, 2.0, 1.6
    s = ""
    if cor:
        s += f"\\draw[red!75!black,line width=3pt,opacity=0.35,line join=round] (0,{H}) -- ({xf},{H}) -- ({xf},0) -- (0,0);\n"
    s += dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.2, H, "F") if cor else ligne((0, H), (1.2, H))
    s += ligne((1.2, H), (W, H)) + dip(W, H, W, 0, "L", cote=-1) + ligne((W, 0), (0, 0))
    s += ligne((xf, H), (xf, 0)) + pt(xf, H) + pt(xf, 0)
    s += lab(xf + 0.15, 1.0, r"fil de\\connexion", "legG", "west")
    if cor:
        s += I_fl(xf, 1.45, "b")
        s += lab(0.6, H + 0.2, "fusible ici", LV, "south")
        s += lab(W + 0.4, H / 2, "éteinte", LV, "west")
        s += lab(2.1, -0.3, r"dans le fil : courant très intense,\\la pile et le fil chauffent", LV, "north")
    return fig(s)


FIGURES["c5_enonce"] = pile5()
FIGURES["c5_corrige"] = pile5(cor=True)


# ###################################################################### ÉPREUVE : la cabane de jardin
XN, XM, HC = 4.3, 5.7, 2.0


def cabane(fleches=False):
    H = HC
    s = dip(0, 0, 0, H, "pile")
    s += ligne((0, H), (0.4, H)) + dip(0.4, H, 1.5, H, "Kf") + dip(1.5, H, 2.5, H, "F") + dip(2.5, H, 3.6, H, "A")
    s += com(3.2, H - 0.25, "north west") + ligne((3.6, H), (XM, H))
    s += dip(XN, H, XN, 1.05, "A") + dip(XN, 1.05, XN, 0, "L", cote=-1) + com(XN + 0.15, 1.22, "north west")
    s += dip(XM, H, XM, 0, "M", cote=-1) + ligne((XM, 0), (0, 0)) + pt(XN, H) + pt(XN, 0)
    s += lab(0.95, H + 0.2, "$K$", "leg", "south") + lab(2.0, H + 0.2, "$F$", "leg", "south")
    s += lab(3.05, H + 0.35, "$A_1$", "leg", "south") + lab(XN + 0.38, 1.6, "$A_2$", "leg", "west")
    s += lab(XN - 0.35, 0.525, "$L$", "leg", "east")
    s += lab(XN, H + 0.1, "$N$", "leg", "south") + lab(XN, -0.1, "$P$", "leg", "north")
    s += lab(0.0, -0.12, "batterie", "leg", "north")
    if fleches:
        s += I_fl(3.95, H, "d") + I_fl(XM, 0.4, "b") + I_fl(2.0, 0, "g")
    return s


FIGURES["x_contexte"] = fig(cabane())
FIGURES["x1_corrige"] = fig(cabane(), lab(0.0, -0.55, "générateur", LV, "north"),
                            lab(2.0, 0.95, r"récepteurs :\\$L$ et $M$", LV, "center"))
FIGURES["x2_corrige"] = fig(cabane(fleches=True),
                            lab(2.9, -0.62, r"sortie par la borne $+$, puis $K$,\\$F$, $A_1$ et les récepteurs", LV, "north"))
FIGURES["x3_corrige"] = fig(boucle(0.0, 0.0, XN, HC, VD), boucle(0.08, 0.08, XM - 0.16, HC - 0.16, "otOrange"), cabane(),
                            lab(2.9, -0.62, r"nœuds $N$ et $P$, deux boucles :\\$L$ et $M$ sont en dérivation", LV, "north"))
FIGURES["x4_corrige"] = fig(conversion((0, 3, 4, 0), r"$340$ mA $= 0{,}34$ A\\(on divise par $1~000$)"))


def cabane5():
    H = HC
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 1.1, H, "A") + com(0.7, H - 0.25, "north west")
    s += dip(1.1, H, 2.1, H, "Kf") + dip(2.1, H, 3.1, H, "F") + ligne((3.1, H), (XM, H))
    s += dip(XN, H, XN, 0, "L", cote=-1) + dip(XM, H, XM, 0, "M", cote=-1)
    s += ligne((XM, 0), (1.1, 0)) + dip(1.1, 0, 0, 0, "A") + com(0.22, -0.16, "north east")
    s += pt(XN, H) + pt(XN, 0) + lab(XN, H + 0.1, "$N$", "leg", "south") + lab(XN, -0.1, "$P$", "leg", "north")
    s += ecran(0.55, H + 0.65, "$0{,}9$ A", col=VD) + ecran(0.55, -0.9, "$0{,}9$ A", col=VD)
    s += lab(2.9, -1.35, r"branche principale : portion en série,\\même intensité partout", LV, "north")
    return fig(s)


FIGURES["x5_corrige"] = cabane5()


def noeud6():
    H = 2.0
    s = _c.derivation(0.0, 2.0, 2.4, H, kinds=("L", "M"), noms=None, allumees=(False, False), noeuds=False)
    s += lab(2.0, H + 0.1, "$N$", "leg", "south")
    s += I_fl(0.75, H, "d", "$I = 0{,}9$ A", "south")
    s += I_fl(2.0, 1.6, "b", "$I_L = 0{,}34$ A", "west")
    s += I_fl(4.4, 0.4, "b", "$I_M = 0{,}56$ A", "east", st=LV)
    s += lab(2.2, -0.3, r"$I_L = 340$ mA $= 0{,}34$ A\\$I_M = 0{,}9 - 0{,}34 = 0{,}56$ A", LV, "north")
    return fig(s)


FIGURES["x6_corrige"] = noeud6()
FIGURES["x7_corrige"] = fig(
    tableau([["branche", "intensité"], ["lampe $L$", "$0{,}34$ A"], ["ventilateur $M$", "$0{,}56$ A"],
             ["chargeur", "$0{,}75$ A"], ["branche principale", "$1{,}65$ A"]], [3.7, 2.0],
            styles=[["cel,text=otMuted"] * 2, ["cel"] * 2, ["cel"] * 2, ["cel"] * 2, [f"cel,text={VD}"] * 2]),
    noeud(2.85, -3.0, r"$0{,}34 + 0{,}56 + 0{,}75 = 1{,}65$ A\\chaque branche garde son intensité", f"cel,text={VD}", "north"))
FIGURES["x8_corrige"] = fig(pile_boites([
    (r"avec le chargeur : $I = 1{,}65$ A", "navy", 0.62),
    (r"avec la pompe : $1{,}65 + 1{,}1 = 2{,}75$ A", "vert", 0.62),
    (r"$2{,}75$ A $> 2$ A : le fusible fond,\\tout le circuit s’éteint", "vert", 0.95)], w=6.2))
