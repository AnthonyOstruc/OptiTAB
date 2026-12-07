# -*- coding: utf-8 -*-
r"""Figures du quiz « La résistance électrique et la loi d'Ohm » (physique-chimie 4e, notion 545).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les symboles et les appareils du cours (figures/figures.py : dip, amp, montage, multimetre, composant_R, graphe,
carte, del_circuit, circuit_lampe) : ampèremètre en série (COM en aval), voltmètre en dérivation (borne V côté +),
ohmmètre sur un dipôle retiré du circuit ; pile dont la borne + est du côté du second point ; DEL dans le sens passant
sauf b2 (sens bloquant voulu). Données en bleu ou en noir, réponses en vert foncé ; énoncés et contexte sans vert et
sans réponse ; aucun texte posé sur un trait. Valeurs et anneaux de couleur relus par verif_quiz.py (VALEURS, BANDES).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig545_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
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
dip, ligne, pt, lab, ecran, I_fl, com = _c.dip, _c.ligne, _c.pt, _c.lab, _c.ecran, _c.I_fl, _c.com
amp, lampe, secteur, graphe, carte, multimetre = _c.amp, _c.lampe, _c.secteur, _c.graphe, _c.carte, _c.multimetre
composant_R, montage, circuit_lampe, del_circuit, tikz = _c.composant_R, _c.montage, _c.circuit_lampe, _c.del_circuit, _c.tikz
_c.COULEURS.update({"bleu": "blue!70!black", "gris": "gray!75"})

# valeurs dessinées et anneaux de couleur (relus par la vérification)
VALEURS = {
    "a1": (0.25, 0.10), "a2": 0.16, "a5": 3.30, "b3": (16, 4.0, 48, 12), "b4": ((0, 0), (16, 4), (32, 8), (48, 12)),
    "b5": ((0, 0), (50, 1.0), (100, 3.0), (150, 6.0)), "x4": ((0, 0), (5, 1.8), (10, 3.6), (15, 5.4)),
}
BANDES = {"a3": ("bleu", "gris", "rouge", "or"), "a5": ("orange", "orange", "rouge", "or"), "x2": ("orange", "bleu", "brun", "or")}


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


def chaleur(xc, y0, pas=0.3):
    """Trois ondulations orange (chaleur dégagée), de y0 à y0 + 0.6."""
    s = ""
    for cx in (xc - pas, xc, xc + pas):
        s += (f"\\draw[otOrange!85!black,line width=0.8pt,line cap=round] ({f(cx)},{f(y0)}) .. controls ({f(cx + 0.1)},{f(y0 + 0.1)}) "
              f"and ({f(cx - 0.1)},{f(y0 + 0.2)}) .. ({f(cx)},{f(y0 + 0.3)}) .. controls ({f(cx + 0.1)},{f(y0 + 0.4)}) "
              f"and ({f(cx - 0.1)},{f(y0 + 0.5)}) .. ({f(cx)},{f(y0 + 0.6)});\n")
    return s


def ohm(affiche, calibre, bandes, gauche=False):
    """Multimètre en ohmmètre relié à une résistance retirée du circuit ; gauche : chiffre seul à gauche de l'écran."""
    s = multimetre(0.0, 0.0, "" if gauche else affiche, None, "V$\\Omega$")
    s += f"\\node[legP] at (0.76,0.43) {{{calibre}}};\n"     # calibre au-dessus du bouton, dans le boîtier
    if gauche:
        s += f"\\node[leg,anchor=west,font=\\otRegular\\fontsize{{12}}{{14}}\\selectfont] at (-0.78,0.925) {{{affiche}}};\n"
    s += composant_R(-0.6, 1.8, -2.9, bandes)
    s += "\\draw[black!85,line width=1.4pt] (0.3,-1.42) .. controls (0.3,-2.3) and (-0.6,-2.2) .. (-0.6,-2.84);\n"
    s += "\\draw[red!75!black,line width=1.4pt] (0.9,-1.42) .. controls (0.9,-2.3) and (1.8,-2.2) .. (1.8,-2.84);\n"
    return s


# ====================================================================== quiz 1
FIGURES["a1_enonce"] = tikz(circuit_lampe(0.0, False, 0, "$0{,}25$ A", "circuit A"),
                            circuit_lampe(3.3, True, 0, "?", "circuit B"))
FIGURES["a1_corrige"] = tikz(circuit_lampe(0.0, False, 2, "$0{,}25$ A", "sans résistance :\\\\éclat normal"),
                             circuit_lampe(3.3, True, 1, "$0{,}10$ A", "avec $R$ : intensité\\\\plus petite, éclat faible", LV))


def position(x0, avant, val, legende):
    W, H = 2.4, 1.8
    s = dip(x0, 0, x0, H, "pile")
    if avant:
        s += dip(x0, H, x0 + 1.4, H, "R") + ligne((x0 + 1.4, H), (x0 + W, H)) + lampe(x0 + W, H, x0 + W, 0, 1, cote=-1)
        s += lab(x0 + 0.7, H + 0.25, "$R$", "leg", "south")
    else:
        s += lampe(x0, H, x0 + 1.4, H, 1) + ligne((x0 + 1.4, H), (x0 + W, H)) + dip(x0 + W, H, x0 + W, 0, "R")
        s += lab(x0 + W - 0.3, H / 2, "$R$", "leg", "east")
    s += ligne((x0 + W, 0), (x0 + 1.8, 0)) + amp(x0 + 0.6, x0 + 1.8, 0, val, haut=False, sens=-1) + ligne((x0 + 0.6, 0), (x0, 0))
    s += lab(x0 + W / 2, -1.05, legende, "legG", "north")
    return s


FIGURES["a2_corrige"] = tikz(position(0.0, True, "$0{,}16$ A", "résistance\\\\avant la lampe"),
                             position(3.6, False, "$0{,}16$ A", "résistance\\\\après la lampe"),
                             lab(3.0, -2.0, "même intensité partout en série :\\\\même éclat", LV, "north"))
FIGURES["a3_enonce"] = fig(composant_R(0.0, 2.6, 0.0, BANDES["a3"]), lab(1.3, 0.35, "$6{,}8$ k$\\Omega$", "legB", "south"))
FIGURES["a3_corrige"] = fig(pile_boites([(r"$6{,}8$ k$\Omega$ \quad avec $1$ k$\Omega = 1~000~\Omega$", "navy", 0.6),
                                         (r"$6{,}8 \times 1~000$", "vert", 0.6), (r"$6~800~\Omega$", "vert", 0.6)], w=5.0))
FIGURES["a4_corrige"] = fig(pile_boites([(r"1. retirer la résistance\\du circuit", "vert", 0.85),
                                         (r"2. sélecteur sur la zone $\Omega$,\\choisir un calibre", "vert", 0.85),
                                         (r"3. relier ses pattes aux\\bornes COM et V$\Omega$", "vert", 0.85),
                                         (r"4. lire la valeur, dans\\l’unité du calibre", "vert", 0.85)], w=5.0))
FIGURES["a5_enonce"] = fig(ohm("1", "2 k$\\Omega$", BANDES["a5"], gauche=True),
                           lab(1.6, 0.25, "ohmmètre,\\\\calibre $2$ k$\\Omega$", "leg", "west"),
                           lab(2.2, -2.9, "résistance retirée\\\\du circuit", "legG", "west"))
FIGURES["a5_corrige"] = fig(ohm("$3{,}30$", "20 k$\\Omega$", BANDES["a5"]),
                            lab(1.6, 0.25, "calibre $20$ k$\\Omega$ :\\\\$R = 3{,}30$ k$\\Omega$\\\\$R = 3~300~\\Omega$", LV, "west"),
                            lab(2.2, -2.9, "résistance retirée\\\\du circuit", "legG", "west"))

# ====================================================================== quiz 2
FIGURES["b1_corrige"] = del_circuit("résistance de\\\\protection", fleches=True, pile=None,
                                    legende="$R$ limite l’intensité\\\\qui traverse la DEL", st_leg=LV)


def del_inverse(legende=None):
    """DEL dans le sens bloquant : triangle tourné vers la borne +."""
    W, H = 2.8, 2.0
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, H / 2, "$6{,}0$ V", "legB", "east")
    s += dip(0, H, 1.6, H, "R") + ligne((1.6, H), (W, H)) + lab(0.8, H + 0.25, "$R$", "leg", "south")
    s += dip(W, 0, W, H, "DEL", cote=-1) + lab(W - 0.35, H / 2, "DEL", "leg", "east")
    s += ligne((W, 0), (0, 0))
    if legende:
        s += lab(1.4, -0.3, legende, LV, "north")
    return fig(s)


FIGURES["b2_enonce"] = del_inverse()
FIGURES["b2_corrige"] = del_inverse("le triangle pointe vers la borne $+$ :\\\\sens bloquant, aucun courant,\\\\la DEL reste éteinte")
def montage_bas(val_A, val_V, r_lab="$R$"):
    """Montage du cours (_c.montage : mêmes appareils, mêmes branchements), légende du générateur placée dessous."""
    Wm, Hm = 2.6, 2.0
    s = _c.gen_reglable(0, 0, Hm)
    s += amp(0, 1.6, Hm, val_A) + ligne((1.6, Hm), (Wm, Hm))
    s += dip(Wm, Hm, Wm, 0, "R") + ligne((Wm, 0), (0, 0))
    s += _c.voltmetre_sur(Wm, Hm - 0.25, 0.25, 1.1, val_V, True, "otNavy")
    s += lab(Wm - 0.3, Hm / 2, r_lab, "leg", "east")
    s += lab(0.0, -0.3, "générateur réglable", "legG", "north")
    return tikz(s)


FIGURES["b3_enonce"] = montage_bas("$16$ mA", "$4{,}0$ V")


def proportion():
    T = [["$I$ (mA)", "$16$", "$48$"], ["$U$ (V)", "$4{,}0$", "$12$"]]
    st = [["cel,text=otMuted", "cel", "cel"], ["cel,text=otMuted", "cel", f"cel,text={VD}"]]
    h = 0.6
    s = tableau(T, [1.6, 1.3, 1.3], h=h, styles=st)
    x2, x3 = 2.25, 3.55
    s += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(x2)},0.08) to[bend left=35] ({f(x3)},0.08);\n"
    s += noeud((x2 + x3) / 2, 0.42, "$\\times 3$", f"cel,text={VD}", "south")
    s += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(x2)},{f(-2 * h - 0.08)}) to[bend right=35] ({f(x3)},{f(-2 * h - 0.08)});\n"
    s += noeud((x2 + x3) / 2, -2 * h - 0.42, "$\\times 3$ : $4{,}0 \\times 3 = 12$ V", f"cel,text={VD}", "north")
    return fig(s)


FIGURES["b3_corrige"] = proportion()
FIGURES["b4_corrige"] = graphe(VALEURS["b4"], 54, 13.5, "0,16,32,48", "0,4,8,12", droite=(52, 13),
                               legende="droite passant par l’origine :\\\\$U$ proportionnelle à $I$,\\\\le coefficient est la résistance $R$", st_leg=LV)
T5 = [["$I$ (mA)", "$0$", "$50$", "$100$", "$150$"], ["$U$ (V)", "$0$", "$1{,}0$", "$3{,}0$", "$6{,}0$"]]
FIGURES["b5_enonce"] = fig(tableau(T5, [1.5, 1.1, 1.1, 1.1, 1.1], h=0.6, styles=[["cel,text=otMuted"] + ["cel"] * 4] * 2))
COURBE5 = ("\\addplot[otOrange!85!black,line width=1.0pt,smooth] coordinates {" + " ".join(f"({a:g},{b:g})" for a, b in VALEURS["b5"]) + "};\n"
           "\\addplot[otMuted,line width=0.8pt,dashed] coordinates {(0,0) (160,3.2)};\n")
FIGURES["b5_corrige"] = graphe(VALEURS["b5"], 165, 6.9, "0,50,100,150", "0,1,...,6", extra=COURBE5,
                               legende="$U \\div I$ : $20$, puis $30$, puis $40$ ;\\\\une courbe, pas une droite\\\\passant par l’origine\\\\(pointillés : cas d’une résistance)", st_leg=LV)

# ====================================================================== quiz 3
FIGURES["c1_corrige"] = fig(carte([("\\fontsize{16}{19}\\selectfont $U = R \\times I$", LV),
                                   ("$U$ en volts, $R$ en ohms,", "leg"), ("$I$ en ampères", "leg"),
                                   ("$I = U \\div R$ \\quad et \\quad $R = U \\div I$", "leg")],
                                  larg=6.0, h_l=0.66, titre="loi d’Ohm, pour une résistance"))
FIGURES["c2_enonce"] = montage("$30$ mA", "?", "$R = 330~\\Omega$", col_V="otNavy")
FIGURES["c2_corrige"] = fig(pile_boites([(r"$I = 30$ mA $= 0{,}030$ A", "navy", 0.6),
                                         (r"$U = R \times I = 330 \times 0{,}030$", "vert", 0.6), (r"$U = 9{,}9$ V", "vert", 0.6)], w=5.0))
FIGURES["c3_corrige"] = fig(pile_boites([(r"$I = 27$ mA $= 0{,}027$ A", "navy", 0.6),
                                         (r"$R = U \div I = 8{,}1 \div 0{,}027$", "vert", 0.6), (r"$R = 300~\Omega$", "vert", 0.6)], w=5.0))


def fer():
    H = 2.0
    s = secteur(0, 0, H) + ligne((0, H), (2.2, H)) + dip(2.2, H, 2.2, 0, "R") + ligne((2.2, 0), (0, 0))
    s += lab(-0.5, H / 2, "prise\\\\$230$ V", "legB", "east")
    s += lab(1.85, H / 2, "$25~\\Omega$", "leg", "east")
    s += chaleur(2.85, H / 2 - 0.3, 0.25)
    s += lab(1.1, -0.3, "$I = 230 \\div 25 = 9{,}2$ A ;\\\\la résistance chauffe : effet Joule", LV, "north")
    return fig(s)


FIGURES["c4_corrige"] = fer()
FIGURES["c5_enonce"] = fig(carte([("peau sèche : environ $23~000~\\Omega$", "legB"), ("peau mouillée : environ $1~000~\\Omega$", "legB"),
                                  ("danger au-delà de $30$ mA", "legR")], larg=5.4, h_l=0.58, titre="le corps humain"))
T_C5 = [["peau", "$U$", "$I$", "seuil de\\\\$30$ mA"],
        ["mouillée", "$230$ V", "$230$ mA", "dépassé"],
        ["sèche", "$230$ V", "$10$ mA", "non\\\\dépassé"],
        ["mouillée", "$12$ V", "$12$ mA", "non\\\\dépassé"]]
ST_C5 = [["cel,text=otMuted"] * 4] + [["cel", "cel", f"cel,text={VD}", f"cel,text={ROUGE}" if r[3] == "dépassé" else "cel"] for r in T_C5[1:]]
FIGURES["c5_corrige"] = fig(tableau(T_C5, [1.8, 1.3, 1.5, 2.0], h=0.85, styles=ST_C5),
                            noeud(3.3, -3.6, "$I = U \\div R$, avec $R$ en ohms :\\\\$230 \\div 1~000 = 0{,}230$ A $= 230$ mA", f"cel,text={VD}", "north"))

# ====================================================================== épreuve : la veilleuse de Malo
W, H = 2.8, 2.0


def veilleuse(r_lab="$R$", recep="DEL", eclat=0, sansR=False, r_bas=False, extra=""):
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, H / 2, "$9{,}0$ V", "legB", "east")
    if sansR:
        s += ligne((0, H), (W, H))
    else:
        s += dip(0, H, 1.6, H, "R") + ligne((1.6, H), (W, H))
        s += lab(0.8, H - 0.3, r_lab, "leg", "north") if r_bas else lab(0.8, H + 0.25, r_lab, "leg", "south")
    if recep == "DEL":
        s += dip(W, H, W, 0, "DEL", cote=1) + lab(W - 0.35, H / 2, "DEL", "leg", "east")
    else:
        s += lampe(W, H, W, 0, eclat, cote=-1) + lab(W - 0.5, H / 2, "lampe", "leg", "east")
        s += lab(W + 0.6, H / 2, "$6{,}0$ V ;\\\\$0{,}30$ A", "leg", "west")
    s += ligne((W, 0), (0, 0))
    return fig(s + extra)


FIGURES["x_contexte"] = veilleuse()
FIGURES["x1_corrige"] = veilleuse("$R$ plus grande", extra=lab(1.4, -0.3, "$R$ plus grande : $I$ plus petite,\\\\la DEL brille moins", LV, "north"))
FIGURES["x2_enonce"] = fig(ohm("$0{,}360$", "2 k$\\Omega$", BANDES["x2"]),
                           lab(1.6, 0.25, "ohmmètre,\\\\calibre $2$ k$\\Omega$", "leg", "west"),
                           lab(2.2, -2.9, "résistance retirée\\\\du circuit", "legG", "west"))
FIGURES["x2_corrige"] = fig(ohm("$0{,}360$", "2 k$\\Omega$", BANDES["x2"]),
                            lab(1.6, 0.25, "$R = 0{,}360$ k$\\Omega$\\\\$R = 360~\\Omega$", LV, "west"),
                            lab(2.2, -2.9, "résistance retirée\\\\du circuit", "legG", "west"))
FIGURES["x3_corrige"] = veilleuse(sansR=True, extra=(
    lab(1.4, -0.3, "sans résistance : courant trop intense,\\\\la DEL grille", "legR", "north")
    + lab(1.4, -1.3, "toujours une résistance de protection\\\\en série avec la DEL", LV, "north")))
FIGURES["x4_enonce"] = graphe(VALEURS["x4"], 17, 6.2, "0,5,10,15", "0,1.8,3.6,5.4", droite=(16.5, 5.94))
LECT4 = "\\draw[otGreenDark,line width=0.9pt,dashed] (axis cs:10,0) -- (axis cs:10,3.6) -- (axis cs:0,3.6);\n"
FIGURES["x4_corrige"] = graphe(VALEURS["x4"], 17, 6.2, "0,5,10,15", "0,1.8,3.6,5.4", droite=(16.5, 5.94), extra=LECT4,
                               legende="$I = 10$ mA donne $U = 3{,}6$ V", st_leg=LV)
FIGURES["x5_corrige"] = veilleuse(extra=(
    lab(0.8, H + 0.7, "$U_R = 7{,}2$ V", LV, "south") + lab(W + 0.75, H / 2, "$1{,}8$ V", "legB", "west")
    + I_fl(2.2, H, "d", "$I = 20$ mA", "south", LV)
    + lab(1.4, -0.3, "$I = U_R \\div R = 7{,}2 \\div 360$\\\\$I = 0{,}020$ A $= 20$ mA", LV, "north")))
FIGURES["x6_corrige"] = fig(pile_boites([(r"DEL bleue : $3{,}0$ V et $15$ mA\\pile de $9{,}0$ V", "navy", 0.85),
                                         (r"$U_R = 9{,}0 - 3{,}0 = 6{,}0$ V\\$I = 15$ mA $= 0{,}015$ A", "vert", 0.85),
                                         (r"$R = 6{,}0 \div 0{,}015 = 400~\Omega$", "vert", 0.6)], w=5.2))
FIGURES["x7_enonce"] = veilleuse("$R = ?$", recep="L")
FIGURES["x7_corrige"] = veilleuse("$R$", recep="L", eclat=2, extra=(
    lab(0.8, H + 0.7, "$U_R = 9{,}0 - 6{,}0 = 3{,}0$ V", LV, "south")
    + lab(1.4, -0.3, "$R = 3{,}0 \\div 0{,}30 = 10~\\Omega$", LV, "north")))
FIGURES["x8_corrige"] = veilleuse("$10~\\Omega$", recep="L", eclat=2, r_bas=True, extra=(
    chaleur(0.8, H + 0.3, 0.3)
    + lab(1.4, -0.3, "la résistance chauffe : effet Joule ;\\\\avant ou après la lampe : même intensité,\\\\même éclat", LV, "north")))
