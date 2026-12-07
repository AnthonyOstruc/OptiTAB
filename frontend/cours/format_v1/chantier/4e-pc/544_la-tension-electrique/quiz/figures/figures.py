# -*- coding: utf-8 -*-
r"""Figures du quiz « La tension électrique » (physique-chimie 4e, notion 544).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les symboles et les voltmètres du cours (figures/figures.py : dip, voltmetre_sur, voltmetre_h, lampe_eclat) :
voltmètre en dérivation, borne V du côté de la borne + du générateur et COM du côté de la borne − (sauf a3, bornes
volontairement inversées) ; pile dont la borne + est du côté du second point. Tensions données en bleu, réponses en
vert foncé ; énoncés et contexte sans vert et sans réponse ; aucun texte posé sur un trait.
Valeurs relues par verif_quiz.py (TENSIONS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig544_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
dip, ligne, pt, lab, com, ecran = _c.dip, _c.ligne, _c.pt, _c.lab, _c.com, _c.ecran
voltmetre_sur, voltmetre_h, lampe_eclat = _c.voltmetre_sur, _c.voltmetre_h, _c.lampe_eclat

# tensions dessinées (relues par la vérification)
TENSIONS = {
    "a4": (8, 8, 0), "a5": (5, 0, 5, 0), "b1": (7.2, 2.4), "b2": (9, 5.6, 3.4), "b3": (8, 8, 8), "b5": (10, 10, 5, 5),
    "c3": (0.85, 0.9, 12, 20), "c5": ((2, 2.4), (3, 3.6), (1, 1.2), (5, 6)), "x": (9, 3, 1.8, 3.6, 6, 1.5, 6),
}


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(corps) + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, st = {"navy": ("otSky", "otNavy", "cel"), "vert": ("otGreen!18", VD, f"cel,text={VD}")}[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def pile_boites(lignes, w=5.0, pas=0.4):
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


def danger(lignes, legende=None):
    """Tableau tension / danger (cellules sur deux lignes)."""
    st = [["cel,text=otMuted"] * 2] + [["cel", f"cel,text={c}"] for c in (VD, ROUGE, ROUGE)][:len(lignes)]
    s = tableau([["tension", "danger"]] + lignes, [3.6, 2.9], h=0.85, styles=st)
    if legende:
        s += noeud(3.25, -0.85 * (len(lignes) + 1) - 0.25, legende, f"cel,text={VD}", "north")
    return s


# ###################################################################### QUIZ 1 : mesure, tensions particulières
def moteur1():
    W, H = 2.6, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "Kf") + dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_sur(W, 1.7, 0.3, 1.1)
    s += lab(W + 1.1, H + 0.2, r"voltmètre en dérivation\\aux bornes du moteur", LV, "south")
    s += lab(2.4, -0.3, r"borne V du côté de la borne $+$,\\borne COM du côté de la borne $-$", "legG", "north")
    return fig(s)


FIGURES["a1_corrige"] = moteur1()
FIGURES["a2_corrige"] = fig(
    tableau([["V", "dixièmes", "centièmes", "mV"], ["$0{,}$", "$7$", "$5$", "$0$"]], [1.1, 2.1, 2.1, 1.1],
            styles=[["cel,text=otMuted"] * 4, ["cel"] + [f"cel,text={VD}"] * 3]),
    noeud(3.2, -1.35, r"$750$ mV $= 0{,}75$ V\\(on divise par $1~000$)", f"cel,text={VD}", "north"))
FIGURES["a3_enonce"] = fig(_c.multimetre(0.0, 0.0, "$-3{,}27$", "20 V"),
                           lab(1.6, 0.1, r"multimètre utilisé\\en voltmètre,\\calibre $20$ V", "leg", "west"))


def inverse3():
    W, H = 2.6, 2.0
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (W, H)) + dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_sur(W, 1.7, 0.3, 1.1, "$-3{,}27$", None, False, "otInk")
    s += lab(W + 1.1, H + 0.25, r"COM du côté de\\la borne $+$ :\\bornes inversées", LV, "south")
    s += lab(2.2, -0.3, r"$U = 3{,}27$ V :\\seul le signe change", LV, "north")
    return fig(s)


FIGURES["a3_corrige"] = inverse3()


def ouvert4(cor=False):
    W, H = 3.0, 2.0
    col = VD if cor else "otInk"
    vK, vL = ("$8$ V", "$0$ V") if cor else ("?", "?")
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "K") + dip(W, H, W, 0, "L", cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_h(0.75, 2.25, H, 0.9, vK, col) + lab(0.95, H + 0.98, "$V_1$", "legN", "south")
    s += voltmetre_sur(W, 1.7, 0.3, 1.1, vL, "$V_2$", True, col)
    s += lab(W - 0.4, 1.0, "$L$", "leg", "east") + lab(1.5, H - 0.2, "$K$", "leg", "north")
    s += lab(0.0, -0.15, "générateur $8$ V", "legB", "north west")
    if cor:
        s += lab(2.0, -0.7, r"$K$ ouvert : aucun courant ;\\$U_K = 8$ V et $U_L = 0$ V", LV, "north")
    return fig(s)


FIGURES["a4_enonce"] = ouvert4()
FIGURES["a4_corrige"] = ouvert4(cor=True)


def trois_serie(gen, noms, cor_txt=None, grillee=None, valeurs=None):
    """Trois lampes en série : L1 en haut, L2 à droite, L3 en bas ; valeurs = étiquettes vertes des tensions."""
    W, H = 3.2, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "L") + dip(W, H, W, 0, "L", cote=-1) + dip(W, 0, 0, 0, "L")
    s += lab(1.6, H + 0.35, noms[0], "leg", "south") + lab(W + 0.4, 1.0, noms[1], "leg", "west")
    s += lab(1.6, -0.35, noms[2], "leg", "north") + lab(-0.6, 1.0, gen, "legB", "east")
    if valeurs:
        s += lab(1.6, H - 0.35, valeurs[0], LV, "north") + lab(W - 0.4, 1.0, valeurs[1], LV, "east") + lab(1.6, 0.35, valeurs[2], LV, "south")
    if grillee:
        s += lab(W - 0.4, 1.0, "grillée", "legR", "east")
    if cor_txt:
        s += lab(1.6, -0.85, cor_txt, LV, "north")
    return fig(s)


FIGURES["a5_enonce"] = trois_serie(r"USB\\$5$ V", ("$L_1$", "$L_2$", "$L_3$"))
FIGURES["a5_corrige"] = trois_serie(r"USB\\$5$ V", ("$L_1$ : $0$ V", r"$L_2$ :\\$5$ V", "$L_3$ : $0$ V"), grillee=True,
                                    cor_txt=r"$L_2$ grillée ouvre le circuit :\\on retrouve $5$ V à ses bornes")


# ###################################################################### QUIZ 2 : additivité, égalité
FIGURES["b1_corrige"] = trois_serie(r"$7{,}2$ V", ("$L_1$", "$L_2$", "$L_3$"), valeurs=("$2{,}4$ V",) * 3,
                                    cor_txt=r"$7{,}2 \div 3 = 2{,}4$ V")


def serie2():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "L") + dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += lab(-0.6, 1.0, "$U_G = 9$ V", "legB", "east") + lab(1.5, H + 0.35, "$U_L = 5{,}6$ V", "legB", "south")
    s += lab(W + 0.45, 1.0, "$U_M = 3{,}4$ V", LV, "west")
    s += lab(1.5, -0.3, r"$U_M = U_G - U_L = 9 - 5{,}6 = 3{,}4$ V", LV, "north")
    return fig(s)


FIGURES["b2_corrige"] = serie2()


def deriv3():
    s = _c.derivation(0.0, W1=1.6, W2=2.0, H=1.8, noeuds=False, noms=None, allumees=(True, True))
    s += lab(0.0, -0.15, "générateur $8$ V", "legB", "north west")
    s += lab(2.15, 0.9, "$8$ V", LV, "west") + lab(4.15, 0.9, "$8$ V", LV, "west")
    s += lab(2.2, -0.65, r"en dérivation : la même tension,\\aucun partage", LV, "north")
    return fig(s)


FIGURES["b3_corrige"] = deriv3()
FIGURES["b4_corrige"] = fig(tableau(
    [["", "en série", "en dérivation"], ["tension", "$U_G = U_1 + U_2$", "$U_G = U_1 = U_2$"], ["intensité", r"identique\\partout", "$I = I_1 + I_2$"]],
    [1.65, 2.3, 2.7], h=0.85,
    styles=[["cel"] + ["cel,text=otMuted"] * 2, ["cel", f"cel,text={VD}", f"cel,text={VD}"], ["cel", f"cel,text={VD}", f"cel,text={VD}"]]))


def mixte5(cor=False):
    H, xa, xb, ym = 2.2, 1.6, 3.4, 1.1
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (xb, H)) + ligne((xb, 0), (0, 0))
    s += dip(xa, H, xa, 0, "L", cote=-1) + dip(xb, H, xb, ym, "L", cote=-1) + dip(xb, ym, xb, 0, "L", cote=-1)
    s += pt(xa, H) + pt(xa, 0)
    s += lab(xa - 0.4, ym, "$L_1$", "leg", "east") + lab(xb + 0.4, 1.65, "$L_2$", "leg", "west") + lab(xb + 0.4, 0.55, "$L_3$", "leg", "west")
    s += lab(0.0, -0.15, "générateur $10$ V", "legB", "north west")
    if cor:
        s += lab(xa + 0.4, ym, "$10$ V", LV, "west")
        s += lab(xb + 1.0, 1.65, "$5$ V", LV, "west") + lab(xb + 1.0, 0.55, "$5$ V", LV, "west")
        s += lab(2.3, -0.7, r"branches en dérivation : $10$ V chacune ;\\$U_2 + U_3 = 10$ V, donc $5$ V chacune", LV, "north")
    return fig(s)


FIGURES["b5_enonce"] = mixte5()
FIGURES["b5_corrige"] = mixte5(cor=True)


# ###################################################################### QUIZ 3 : vie courante, adapter
FIGURES["c1_corrige"] = fig(danger([["quelques volts", "sans danger"], [r"quelques dizaines\\de volts", r"peut être\\dangereux"],
                                    [r"$230$ V\\(prise de courant)", r"électrocution\\possible"]]))
FIGURES["c2_corrige"] = fig(tableau(
    [["source", "tension"], ["pile bouton de montre", "$3$ V"], ["batterie de trottinette", "$36$ V"],
     ["prise de courant", "$230$ V"], ["caténaire de train", "$25~000$ V"]], [4.4, 2.2],
    styles=[["cel,text=otMuted"] * 2] + [["cel", f"cel,text={VD}"]] * 4))
FIGURES["c3_corrige"] = fig(
    tableau([["tension", "en volts"], ["$850$ mV", "$0{,}85$ V"], ["$0{,}9$ V", "$0{,}9$ V"], ["$12$ V", "$12$ V"], ["$0{,}02$ kV", "$20$ V"]],
            [2.4, 2.4], styles=[["cel,text=otMuted"] * 2] + [["cel", f"cel,text={VD}"]] * 4),
    noeud(2.4, -3.05, r"$0{,}85 < 0{,}9 < 12 < 20$", f"cel,text={VD}", "north"))
FIGURES["c4_corrige"] = fig(
    lampe_eclat(0.0, 1.0, 2.0), lab(0.0, 1.95, "$9$ V", "legB", "south"), lab(0.0, -0.02, r"lampe marquée\\$2{,}8$ V", "legG", "north"),
    lab(1.2, 1.0, r"$9$ V $> 2{,}8$ V : surtension,\\la lampe brille très fort\\et risque de griller", LV, "west"))
FIGURES["c5_corrige"] = fig(
    tableau([["accus", "tension", "éclat"], ["$2$", "$2{,}4$ V", "sous-tension"], ["$3$", "$3{,}6$ V", "éclat normal"],
             [r"$3$, dont\\$1$ retourné", "$1{,}2$ V", "sous-tension"], ["$5$", "$6$ V", "surtension"]], [2.2, 1.6, 2.6], h=0.78,
            styles=[["cel,text=otMuted"] * 3, ["cel", "cel", "cel,text=otNavy"], ["cel", f"cel,text={VD}", f"cel,text={VD}"],
                    ["cel", "cel", "cel,text=otNavy"], ["cel", "cel", f"cel,text={ROUGE}"]]),
    noeud(3.2, -4.15, r"accus en série : les tensions s’ajoutent,\\un accu retourné retranche la sienne", f"cel,text={VD}", "north"))


# ###################################################################### ÉPREUVE : la maison de poupée
HM, XA = 2.2, 1.6


def maison(k_bas=False, noms=True):
    H = HM
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (XA, H)) + dip(XA, H, XA, 0, "L", cote=-1)
    s += dip(XA, H, 3.2, H, "Kf") + dip(3.2, H, 4.2, H, "L") + dip(4.2, H, 5.2, H, "L") + dip(5.2, H, 5.2, 0, "L", cote=-1)
    s += ligne((5.2, 0), (0, 0)) + pt(XA, H) + pt(XA, 0)
    if noms:
        s += lab(XA - 0.4, 1.1, "$L_1$", "leg", "east")
        s += lab(2.4, H - 0.15, "$K$", "leg", "north") if k_bas else lab(2.4, H + 0.2, "$K$", "leg", "south")
        s += lab(3.7, H + 0.35, "$L_2$", "leg", "south") + lab(4.7, H + 0.35, "$L_3$", "leg", "south") + lab(5.55, 1.1, "$L_4$", "leg", "west")
    s += lab(0.0, -0.15, "bloc $9$ V", "legB", "north")
    return s


FIGURES["x_contexte"] = fig(maison())
FIGURES["x1_corrige"] = fig(maison(), voltmetre_sur(XA, 1.8, 0.4, 0.9),
                            lab(2.6, -0.65, r"en dérivation aux bornes de $L_1$ :\\borne V côté $+$, COM côté $-$", LV, "north"))
FIGURES["x2_corrige"] = fig(maison(k_bas=True), voltmetre_h(2.1, 2.7, HM, 0.85, "$0$ V", VD),
                            lab(2.6, -0.65, r"interrupteur fermé : $U_K = 0$ V", LV, "north"))
FIGURES["x3_corrige"] = fig(maison(), lab(3.7, HM - 0.35, "$3$ V", LV, "north"), lab(4.7, HM - 0.35, "$3$ V", LV, "north"),
                            lab(4.85, 1.1, "$3$ V", LV, "east"),
                            lab(2.6, -0.65, r"en série : $9 \div 3 = 3$ V par lampe", LV, "north"))
FIGURES["x4_corrige"] = fig(pile_boites([
    (r"guirlande : $U_2 + U_3 + 1{,}8 = 9$ V", "navy", 0.62),
    (r"$U_2 + U_3 = 9 - 1{,}8 = 7{,}2$ V", "vert", 0.62),
    (r"$U_2 = 7{,}2 \div 2 = 3{,}6$ V", "vert", 0.62)], w=5.6))
FIGURES["x5_corrige"] = fig(maison(), lab(XA + 0.4, 1.1, "$9$ V", LV, "west"),
                            lab(2.6, -0.65, r"$L_1$ et la guirlande en dérivation :\\$U_1 = U_{\text{guirlande}} = 9$ V", LV, "north"))
FIGURES["x6_corrige"] = fig(danger([[r"$9$ V\\(la maison)", "sans danger"], [r"quelques dizaines\\de volts", r"peut être\\dangereux"],
                                    [r"$230$ V\\(prise de courant)", r"électrocution\\possible"]],
                                   r"$230$ V $= 230 \div 1~000 = 0{,}23$ kV"))
FIGURES["x7_corrige"] = fig(
    lampe_eclat(0.0, 1.0, 1.0), lab(0.0, 1.95, "$9$ V", "legB", "south"), lab(0.0, 0.3, "éclat normal", "legG", "north"),
    lampe_eclat(3.4, 1.0, 0.4), lab(3.4, 1.95, "$6$ V", "legB", "south"), lab(3.4, 0.3, r"sous-tension :\\éclat faible", LV, "north"),
    lab(1.7, -0.7, "plafonnier marqué $9$ V", "legG", "north"))


def guirlande8():
    n, p = 6, 0.95
    s = ligne((-0.3, 0), (0, 0))
    for k in range(n):
        s += dip(k * p, 0, (k + 1) * p, 0, "L")
    s += ligne((n * p, 0), (n * p + 0.3, 0)) + pt(-0.3, 0) + pt(n * p + 0.3, 0)
    s += (f"\\draw[decorate,decoration={{brace,amplitude=5pt}},{VD},line width=0.8pt] (-0.3,0.45) -- ({f(n * p + 0.3)},0.45);\n")
    s += lab(n * p / 2, 0.75, r"$9$ V aux bornes de la guirlande", LV, "south")
    s += lab(n * p / 2, -0.45, r"$6 \times 1{,}5 = 9$ V : $9 \div 1{,}5 = 6$ lampes", LV, "north")
    return fig(s)


FIGURES["x8_corrige"] = guirlande8()
