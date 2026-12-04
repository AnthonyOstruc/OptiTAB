# -*- coding: utf-8 -*-
r"""Figures du quiz « Photons et effet photoélectrique » (physique-chimie Terminale, notion 456).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : leg, legV, legG, legN, legO, legR, photon, elec, velec, metal) ; ajouts :
cote, fleche, fil. Figures CALCULÉES : spectres à l'échelle (couleurs par longueur d'onde), courbe E = hc/λ, droite
E_c,max = hν − W et points de mesure, barres d'énergie à l'échelle, bilans de puissance ; valeurs dans POINTS, relues
par verif_quiz.py. Énoncés sans vert ; photons en orange, électrons en bleu marine.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig456_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  fleche/.style={line width=0.8pt,-{Stealth[length=2mm]}},
  fil/.style={otInk,line width=0.8pt},
}
"""
FIGURES = {}
POINTS = {}

H, C, E = 6.63e-34, 3.00e8, 1.60e-19
HC_EV_NM = H * C / E * 1e9          # ≈ 1 243 eV·nm

AXES = (r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
        r"y label style={at={(rel axis cs:0,1)},anchor=south}, ylabel style={rotate=-90}, "
        r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, clip=false, xmajorgrids=false, ymajorgrids=false, "
        r"every tick label/.append style={font=\otRegular\fontsize{9}{11}\selectfont}, ")


def f(x):
    s = f"{x:.3f}"
    return "0.000" if s == "-0.000" else s


def p(x, y):
    return f"({f(x)},{f(y)})"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def v(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


def e_ev(lam_nm):
    return HC_EV_NM / lam_nm


def rgb(l):
    """Couleur approchée d'une radiation visible (algorithme de Bruton)."""
    if l < 440:
        r, g, b = -(l - 440) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, -(l - 510) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, -(l - 645) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    k = 0.35 + 0.65 * (l - 380) / 40 if l < 420 else (0.35 + 0.65 * (780 - l) / 80 if l > 700 else 1.0)
    return max(0, r * k), max(0, g * k), max(0, b * k)


def spectre(lmin, lmax, k, marques=(), zones=(), pas=100, cor=False, titre=None):
    """Bande spectrale à l'échelle (k unité/nm) : UV gris violet, visible en couleurs, IR gris rouge.
    marques : (λ, texte, style) au-dessus de la bande ; zones : (λ0, λ1, couleur, texte) sous la bande."""
    X = lambda l: (l - lmin) * k  # noqa: E731
    s = ""
    hb = 0.42
    a, b = max(lmin, 380), min(lmax, 780)
    if lmin < 380:
        s += f"\\fill[otNavy!12] {p(0, 0)} rectangle {p(X(min(380, lmax)), hb)};\n"
    l = a
    while l < b:
        r_, g_, b_ = rgb(l + 2.5)
        s += f"\\fill[fill={{rgb,1:red,{r_:.3f};green,{g_:.3f};blue,{b_:.3f}}}] {p(X(l), 0)} rectangle {p(X(min(l + 5.4, b)), hb)};\n"
        l += 5
    if lmax > 780:
        s += f"\\fill[otRed!10] {p(X(max(780, lmin)), 0)} rectangle {p(X(lmax), hb)};\n"
    s += f"\\draw[otInk!70,line width=0.5pt] {p(0, 0)} rectangle {p(X(lmax), hb)};\n"
    t0 = (int(lmin) // pas + (1 if lmin % pas else 0)) * pas
    for t in range(t0, int(lmax) + 1, pas):
        s += f"\\draw[otInk,line width=0.5pt] {p(X(t), 0)} -- {p(X(t), -0.08)};\n"
        s += f"\\node[leg,anchor=north] at {p(X(t), -0.1)} {{${t}$}};\n"
    s += f"\\node[leg,anchor=west] at {p(X(lmax) + 0.1, hb / 2)} {{$\\lambda$ (nm)}};\n"
    for z in zones:
        l0, l1, coul, txt = z[:4]
        yz = z[4] if len(z) > 4 else -0.62
        s += f"\\draw[{coul},line width=1.6pt] {p(X(l0), yz)} -- {p(X(l1), yz)};\n"
        if txt:
            s += f"\\node[leg,text={coul},anchor=north] at {p((X(l0) + X(l1)) / 2, yz - 0.06)} {{{txt}}};\n"
    for m in marques:
        lam, txt, style = m[:3]
        hm = hb + 0.3 + (m[3] if len(m) > 3 else 0)
        s += f"\\draw[{style.replace('leg,text=', '')},line width=1.1pt] {p(X(lam), -0.04)} -- {p(X(lam), hm)};\n"
        s += f"\\node[{style},anchor=south] at {p(X(lam), hm)} {{{txt}}};\n"
    if titre:
        s += f"\\node[legG,anchor=south west] at {p(0, hb + 1.25)} {{{titre}}};\n"
    return s


# ====================================================================== quiz 1 : le photon
A1 = {"l1": 410.0, "l2": 680.0}


def a1_corrige():
    e1, e2 = e_ev(A1["l1"]), e_ev(A1["l2"])
    s = (f"\\begin{{axis}}[{AXES}width=7.4cm, height=5.0cm, xmin=380, xmax=780, ymin=1.4, ymax=3.6, "
         r"xtick={400,500,...,700}, ytick={1.5,2,...,3.5}, xlabel={$\lambda$ (nm)}, ylabel={$E$ (eV)}, "
         r"yticklabel={\pgfmathprintnumber[use comma,fixed,precision=1]{\tick}}]" + "\n")
    s += f"\\addplot[otNavy,line width=1.1pt,domain=380:780,samples=100] {{{HC_EV_NM:.3f}/x}};\n"
    for lam, en, nom, anc, pos in ((A1["l1"], e1, "violet", "west", (422, e1 + 0.05)), (A1["l2"], e2, "rouge", "north east", (670, e2 - 0.1))):
        r_, g_, b_ = rgb(lam)
        s += f"\\addplot[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] coordinates {{({lam:.0f},1.4) ({lam:.0f},{en:.4f}) (380,{en:.4f})}};\n"
        s += f"\\fill[fill={{rgb,1:red,{r_:.3f};green,{g_:.3f};blue,{b_:.3f}}},draw=otInk] (axis cs:{lam:.0f},{en:.4f}) circle (2.6pt);\n"
        s += f"\\node[leg,text=otGreenDark,anchor={anc}] at (axis cs:{pos[0]:.0f},{pos[1]:.4f}) {{{nom} : $E \\approx {v(en)}$ eV}};\n"
    s += "\\node[legN,anchor=north east] at (axis cs:775,3.55) {$E = \\dfrac{h\\,c}{\\lambda}$};\n"
    s += "\\end{axis}\n"
    POINTS["a1"] = {"e1": e1, "e2": e2}
    return fig(s)


def a2_corrige():
    lam = 405.0
    en = e_ev(lam)
    s = spectre(250, 850, 0.0105, marques=[(lam, f"$405$ nm\\\\$E \\approx {v(en)}$ eV", "leg,text=otGreenDark")],
                zones=[(250, 380, "otNavy", "UV"), (380, 780, "otInk", "visible"), (780, 850, "otRed", "IR")])
    POINTS["a2"] = {"E": en}
    return fig(s)


def a4_corrige():
    s = "\\node[legN,anchor=south,align=center] at (1.5,1.25) {propagation :\\\\une onde};\n"
    for x in (0.1, 0.4, 0.7, 1.0):
        s += f"\\draw[otNavy,line width=0.7pt] {p(x, -0.9)} -- {p(x, 0.9)};\n"
    s += "\\fill[otInk!70] (1.35,0.12) rectangle (1.5,1.0);\n\\fill[otInk!70] (1.35,-1.0) rectangle (1.5,-0.12);\n"
    for r in (0.35, 0.65, 0.95, 1.25):
        s += f"\\draw[otNavy,line width=0.7pt] ({f(1.5 + r)},0) arc[start angle=0,end angle=55,radius={r}];\n"
        s += f"\\draw[otNavy,line width=0.7pt] ({f(1.5 + r)},0) arc[start angle=0,end angle=-55,radius={r}];\n"
    s += "\\node[leg,anchor=north,align=center] at (1.4,-1.1) {diffraction,\\\\interférences};\n"
    # panneau de droite : photons sur un métal
    x0 = 4.9
    s += f"\\node[legO,anchor=south,align=center] at {p(x0 + 0.2, 1.25)} {{échange d'énergie :\\\\des photons}};\n"
    s += f"\\filldraw[metal] {p(x0 + 0.9, -1.0)} rectangle {p(x0 + 1.25, 0.9)};\n"
    for y in (0.6, 0.05, -0.5):
        s += f"\\draw[photon,otOrange!85!black] {p(x0 - 0.9, y + 0.35)} -- {p(x0 + 0.85, y)};\n"
    s += f"\\node[elec] at {p(x0 + 0.55, -0.85)} {{}};\n"
    s += f"\\draw[velec] {p(x0 + 0.47, -0.85)} -- {p(x0 - 0.2, -0.85)};\n"
    s += f"\\node[leg,anchor=north,align=center] at {p(x0 + 0.3, -1.1)} {{effet\\\\photoélectrique}};\n"
    s += "\\node[legV,anchor=north,align=center] at (3.4,-2.0) {deux descriptions complémentaires,\\\\reliées par $E = h\\,\\nu$};\n"
    return fig(s)


A5 = {"P": 2.0e-3, "N": 5.92e15}


def a5_corrige():
    Eph = A5["P"] / A5["N"]
    lam = H * C / Eph * 1e9
    s = spectre(380, 780, 0.017, marques=[(lam, f"$\\lambda \\approx {lam:.0f}$ nm (jaune orangé)", "leg,text=otGreenDark")],
                pas=50)
    POINTS["a5"] = {"E": Eph, "lam": lam}
    return fig(s)


# ====================================================================== quiz 2 : l'effet photoélectrique
def lampe(x, y, coul, txt, r=0.32):
    s = f"\\filldraw[fill={coul}!35,draw={coul}!80!black,line width=0.8pt] {p(x, y)} circle ({r});\n"
    s += f"\\fill[otInk!60] {p(x - 0.14, y - r - 0.22)} rectangle {p(x + 0.14, y - r + 0.02)};\n"
    s += f"\\node[leg,anchor=east,align=right] at {p(x - r - 0.12, y)} {{{txt}}};\n"
    return s


B1 = {"W": 3.7, "lam": 690.0}


def b1_enonce():
    s = lampe(0, 0.2, "red", "lampe rouge\\\\très intense\\\\($690$ nm)")
    for dy in (0.35, 0.0, -0.35):
        s += f"\\draw[photon,red!75!black] {p(0.45, 0.2 + dy * 0.6)} -- {p(2.85, 0.2 + dy)};\n"
    s += "\\filldraw[metal] (2.95,-0.9) rectangle (3.3,1.3);\n"
    s += "\\node[leg,anchor=west,align=left] at (3.45,0.2) {plaque de\\\\magnésium\\\\$W_{\\mathrm{ext}} = 3{,}7$ eV};\n"
    return fig(s)


def barre(x, h, larg, coul, txt_haut, txt_bas=None, style="leg"):
    s = f"\\filldraw[fill={coul},draw=otInk!70,line width=0.6pt] {p(x - larg / 2, 0)} rectangle {p(x + larg / 2, h)};\n"
    s += f"\\node[{style},anchor=south,align=center] at {p(x, h + 0.05)} {{{txt_haut}}};\n"
    if txt_bas:
        s += f"\\node[leg,anchor=north,align=center] at {p(x, -0.08)} {{{txt_bas}}};\n"
    return s


def b1_corrige():
    k = 0.62
    eph = e_ev(B1["lam"])
    s = f"\\draw[otInk,line width=0.6pt] (-0.4,0) -- (4.0,0);\n"
    s += barre(0.6, eph * k, 0.9, "red!45", f"${v(eph)}$ eV", "un photon\\\\rouge")
    s += barre(3.0, B1["W"] * k, 0.9, "otRule", "$3{,}7$ eV", "travail\\\\d'extraction")
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] {p(0.1, B1['W'] * k)} -- {p(2.55, B1['W'] * k)};\n"
    s += f"\\draw[otGreenDark,line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] {p(0.6, eph * k + 0.42)} -- {p(0.6, B1['W'] * k)};\n"
    s += f"\\node[legV,anchor=west,align=left] at {p(4.2, 1.3)} {{il manque\\\\$\\approx {v(B1['W'] - eph, 1)}$ eV :\\\\aucun électron,\\\\quelle que soit\\\\l'intensité}};\n"
    POINTS["b1"] = {"eph": eph}
    return fig(s)


B3 = {"W": 2.9, "lams": (300, 380, 460)}

B4 = {"W": 2.2, "nus": (6.0, 7.0, 8.0, 9.0)}       # ν en 10^14 Hz


def b4_fig(cor=False):
    a = H * 1e14 / E                                 # eV par 10^14 Hz
    nus = B4["nus"]
    ecs = [a * n - B4["W"] for n in nus]
    nus_s = B4["W"] / a
    s = (f"\\begin{{axis}}[{AXES}width=7.4cm, height=6.0cm, xmin=0, xmax=10, ymin=-2.6, ymax=2.3, axis x line=middle, "
         r"xtick={0,1,...,10}, ytick={-2,-1.5,...,2}, minor x tick num=1, xlabel={$\nu$ ($10^{14}$ Hz)}, ylabel={$E_{\mathrm{c,max}}$ (eV)}, "
         r"yticklabel={\pgfmathprintnumber[use comma,fixed,precision=1]{\tick}}, x label style={at={(rel axis cs:1,0.52)},anchor=west}]" + "\n")
    s += f"\\addplot[otNavy,line width=1.0pt,domain={nus_s:.4f}:9.6] {{{a:.6f}*x-{B4['W']}}};\n"
    s += "\\addplot[only marks,mark=*,mark size=2.2pt,otOrange!85!black] coordinates {" + " ".join(f"({n},{y:.4f})" for n, y in zip(nus, ecs)) + "};\n"
    s += "\\node[legG,anchor=north west] at (axis cs:0.4,2.2) {rubidium : mesures};\n"
    if cor:
        s += f"\\addplot[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt,domain=0:{nus_s:.4f}] {{{a:.6f}*x-{B4['W']}}};\n"
        s += f"\\fill[otGreenDark] (axis cs:{nus_s:.4f},0) circle (2.3pt);\n"
        s += f"\\node[legV,anchor=south east] at (axis cs:{nus_s - 0.15:.4f},0.12) {{$\\nu_{{\\mathrm{{s}}}} \\approx 5{{,}}3$}};\n"
        s += f"\\fill[otGreenDark] (axis cs:0,-{B4['W']}) circle (2.3pt);\n"
        s += f"\\node[legV,anchor=north west] at (axis cs:0.35,-{B4['W'] + 0.12}) {{$-W_{{\\mathrm{{ext}}}} = -2{{,}}2$ eV}};\n"
        s += "\\node[legV,anchor=north west] at (axis cs:7.4,0.55) {pente : $h$};\n"
    s += "\\end{axis}\n"
    POINTS["b4"] = {"a": a, "ecs": ecs, "nus_s": nus_s}
    return fig(s)


B5 = {"W": 4.1, "lam": 200.0}


def b5_enonce():
    s = lampe(0, 0.2, "violet", "lampe UV\\\\($200$ nm)")
    for dy in (0.35, 0.0, -0.35):
        s += f"\\draw[photon,violet!70!black] {p(0.45, 0.2 + dy * 0.6)} -- {p(2.85, 0.2 + dy)};\n"
    s += "\\filldraw[metal] (2.95,-0.9) rectangle (3.3,1.3);\n"
    s += "\\node[elec] at (2.7,-0.6) {};\n\\draw[velec] (2.6,-0.62) -- (1.7,-0.85);\n"
    s += "\\node[legN,anchor=north] at (1.85,-0.9) {électron arraché};\n"
    s += "\\node[leg,anchor=west,align=left] at (3.45,0.2) {plaque\\\\d'aluminium\\\\$W_{\\mathrm{ext}} = 4{,}1$ eV};\n"
    return fig(s)


def pile_energie(eph, W, ec, k, txt_ph, txt_W, txt_ec, x=0.0):
    """Barre empilée : énergie du photon = travail d'extraction + énergie cinétique maximale."""
    s = f"\\filldraw[fill=otRule,draw=otInk!70,line width=0.6pt] {p(x, 0)} rectangle {p(x + 1.0, W * k)};\n"
    s += f"\\filldraw[fill=otGreen!35,draw=otInk!70,line width=0.6pt] {p(x, W * k)} rectangle {p(x + 1.0, eph * k)};\n"
    s += f"\\node[leg,anchor=west] at {p(x + 1.1, W * k / 2)} {{{txt_W}}};\n"
    s += f"\\node[legV,anchor=west] at {p(x + 1.1, (W + eph) * k / 2)} {{{txt_ec}}};\n"
    s += f"\\draw[otOrange!85!black,line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] {p(x - 0.25, 0)} -- {p(x - 0.25, eph * k)};\n"
    s += f"\\node[legO,anchor=east,align=right] at {p(x - 0.32, eph * k / 2)} {{{txt_ph}}};\n"
    return s


def b5_corrige():
    eph = e_ev(B5["lam"])
    ec = eph - B5["W"]
    ecj = ec * E
    vit = (2 * ecj / 9.11e-31) ** 0.5
    s = pile_energie(eph, B5["W"], ec, 0.42, f"photon :\\\\${v(eph)}$ eV", "$W_{\\mathrm{ext}} = 4{,}1$ eV",
                     f"$E_{{\\mathrm{{c,max}}}} \\approx {v(ec)}$ eV")
    s += (f"\\node[legV,anchor=north west,align=left] at {p(-1.6, -0.25)} {{$E_{{\\mathrm{{c,max}}}} \\approx {v(ecj * 1e19)} \\times 10^{{-19}}$ J"
          f" $\\Rightarrow v = \\sqrt{{\\dfrac{{2\\,E_{{\\mathrm{{c,max}}}}}}{{m}}}} \\approx {v(vit / 1e5, 1)} \\times 10^{{5}}$ m$\\cdot$s$^{{-1}}$}};\n")
    POINTS["b5"] = {"eph": eph, "ec": ec, "v": vit}
    return fig(s)


# ====================================================================== quiz 3 : cellules
def cellule(cor=False, lumiere="lumière"):
    s = "\\filldraw[fill=otSky!25,draw=otNavy!60,line width=0.8pt] (0,0) circle (1.1);\n"
    s += "\\draw[otInk!75,line width=2.6pt] (-0.42,0.62) to[bend right=35] (-0.42,-0.62);\n"
    s += "\\draw[otInk!75,line width=2.0pt] (0.5,0.3) -- (0.5,-0.3);\n"
    # fils
    s += "\\draw[fil] (-0.52,-0.55) -- (-0.52,-2.4) -- (0.55,-2.4);\n"
    s += "\\draw[fil] (0.75,-2.4) -- (1.9,-2.4) -- (1.9,-2.18);\n"
    s += "\\draw[fil] (0.5,-0.3) -- (0.5,-1.4) -- (1.9,-1.4) -- (1.9,-1.62);\n"
    # générateur : petite plaque épaisse (−) à gauche, grande plaque fine (+) à droite
    s += "\\draw[otInk,line width=2.2pt] (0.57,-2.25) -- (0.57,-2.55);\n\\draw[otInk,line width=0.9pt] (0.73,-2.12) -- (0.73,-2.68);\n"
    s += "\\node[leg,anchor=south] at (0.45,-2.22) {$-$};\n\\node[leg,anchor=south] at (0.88,-2.1) {$+$};\n"
    s += "\\node[legG,anchor=north] at (0.65,-2.72) {générateur};\n"
    s += "\\draw[otInk,line width=0.8pt,fill=white] (1.9,-1.9) circle (0.28);\n\\node[leg] at (1.9,-1.9) {$\\mu$A};\n"
    # lumière
    for x0, y0, x1, y1 in ((1.0, 1.85, -0.28, 0.42), (0.55, 1.85, -0.3, 0.05), (1.45, 1.6, -0.27, -0.3)):
        s += f"\\draw[photon,otOrange!85!black] {p(x0, y0)} -- {p(x1, y1)};\n"
    s += f"\\node[legO,anchor=south] at (0.95,2.02) {{{lumiere}}};\n"
    s += "\\draw[otMuted,line width=0.4pt] (-0.62,0.0) -- (-1.3,0.0);\n\\node[leg,anchor=east] at (-1.32,0.0) {cathode};\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.55,0.15) -- (1.3,0.15);\n\\node[leg,anchor=west] at (1.32,0.15) {anode};\n"
    if cor:
        for y in (0.3, -0.05, -0.38):
            s += f"\\node[elec] at {p(-0.12, y)} {{}};\n\\draw[velec] {p(-0.02, y)} -- {p(0.4, y * 0.5)};\n"
        s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (0.8,-1.4) -- (1.45,-1.4);\n"
        s += "\\node[legN,anchor=south west] at (0.62,-1.33) {électrons};\n"
        s += "\\node[legV,anchor=west,align=left] at (2.4,-2.05) {$I = N_{\\mathrm{e}}\\,e$ :\\\\proportionnelle au\\\\nombre de photons\\\\reçus par seconde};\n"
    return fig(s)


C1 = {"W": 2.2, "lam": 530.0}
C3 = {"Nph": 3.0e13, "rend": 0.40}


def chaine(Nph, rend, I_txt, Nph_txt, Ne_txt):
    s = "\\fill[otOrange!45] (0,0.55) rectangle (4.6,0.95);\n"
    s += f"\\node[leg,anchor=west] at (4.7,0.75) {{photons reçus : {Nph_txt}}};\n"
    s += f"\\fill[otNavy!55] (0,-0.15) rectangle {p(4.6 * rend, 0.25)};\n"
    s += f"\\node[legN,anchor=west] at {p(4.6 * rend + 0.1, 0.05)} {{électrons collectés : {Ne_txt}}};\n"
    s += f"\\node[legV,anchor=north west] at (0,-0.4) {{{I_txt}}};\n"
    s += "\\node[legG,anchor=south west] at (0,1.0) {par seconde (barres à l'échelle)};\n"
    return fig(s)


def c3_corrige():
    I = C3["Nph"] * C3["rend"] * E
    POINTS["c3"] = {"I": I}
    return chaine(C3["Nph"], C3["rend"], f"$I = N_{{\\mathrm{{e}}}}\\,e = 1{{,}}2 \\times 10^{{13}} \\times 1{{,}}60 \\times 10^{{-19}} \\approx {v(I * 1e6)} \\times 10^{{-6}}$ A",
                  "$3{,}0 \\times 10^{13}$", "$40\\ \\%$, soit $1{,}2 \\times 10^{13}$")


C4 = {"S": 1.2, "ecl": 800.0, "U": 30.0, "I": 5.6}


def c4_enonce():
    s = "\\filldraw[fill=otNavy!70,draw=otInk,line width=0.8pt] (0,0) -- (3.2,0) -- (3.9,1.3) -- (0.7,1.3) -- cycle;\n"
    for i in range(1, 4):
        s += f"\\draw[white,line width=0.4pt] {p(0.8 * i, 0)} -- {p(0.8 * i + 0.7, 1.3)};\n"
    s += "\\draw[white,line width=0.4pt] (0.35,0.65) -- (3.55,0.65);\n"
    s += "\\fill[otOrange!80] (-0.9,2.5) circle (0.32);\n"
    for dx in (0.3, 1.1, 1.9):
        s += f"\\draw[fleche,otOrange!85!black] {p(-0.55 + dx * 0.25, 2.25)} -- {p(dx + 0.3, 1.05)};\n"
    s += "\\node[leg,anchor=north] at (1.6,-0.08) {$S = 1{,}2\\ \\mathrm{m^2}$};\n"
    s += "\\node[legO,anchor=west] at (-0.45,2.55) {éclairement : $800\\ \\mathrm{W\\cdot m^{-2}}$};\n"
    s += "\\node[leg,anchor=west,align=left] at (4.2,0.65) {$U = 30\\ \\mathrm{V}$\\\\$I = 5{,}6\\ \\mathrm{A}$};\n"
    return fig(s)


def c4_corrige():
    Plum = C4["S"] * C4["ecl"]
    Pel = C4["U"] * C4["I"]
    k = 6.0 / Plum
    s = f"\\fill[otOrange!40] (0,0.7) rectangle {p(Plum * k, 1.15)};\n"
    s += f"\\node[leg,anchor=south west] at (0,1.18) {{reçue : $P_{{\\text{{lum}}}} = 800 \\times 1{{,}}2 = {Plum:.0f}$ W}};\n"
    s += f"\\fill[otGreen!45] (0,0) rectangle {p(Pel * k, 0.45)};\n"
    s += f"\\fill[otRed!20] {p(Pel * k, 0)} rectangle {p(Plum * k, 0.45)};\n"
    s += f"\\node[legV,anchor=north west] at (0,-0.05) {{électrique : $U\\,I = 30 \\times 5{{,}}6 = {Pel:.0f}$ W}};\n"
    s += f"\\node[leg,text=otRed!80!black,anchor=north east] at {p(Plum * k, -0.5)} {{pertes : $960 - 168 = {Plum - Pel:.0f}$ W}};\n"
    s += f"\\node[legV,anchor=north west] at (0,-1.05) {{$\\eta = \\dfrac{{P_{{\\text{{él}}}}}}{{P_{{\\text{{lum}}}}}} = \\dfrac{{{Pel:.0f}}}{{{Plum:.0f}}} = {v(Pel / Plum, 3)}$, soit $17{{,}}5\\ \\%$}};\n"
    POINTS["c4"] = {"Plum": Plum, "Pel": Pel}
    return fig(s)


C5 = {"Eg": 1.42}


def c5_corrige():
    lmax = HC_EV_NM / C5["Eg"]
    s = spectre(300, 1100, 0.0085, marques=[(lmax, f"$\\lambda_{{\\max}} \\approx {lmax:.0f}$ nm", "leg,text=otGreenDark")],
                zones=[(300, lmax, "otGreenDark", "photons utiles : $E \\ge 1{,}42$ eV"), (lmax + 8, 1100, "otRed", "sans effet")])
    POINTS["c5"] = {"lmax": lmax}
    return fig(s)


# ====================================================================== épreuve de synthèse : le détecteur de flamme
EX = {"W": 5.0, "W_ba": 2.5, "lam": 220.0, "P": 2.0e-9, "rend": 0.10, "cands": (185, 220, 240, 260, 310)}


def ex_enonce():
    # flamme
    s = "\\fill[otOrange!70] (0,-0.2) .. controls (-0.55,0.3) and (-0.2,0.9) .. (0,1.4) .. controls (0.25,0.9) and (0.55,0.3) .. (0,-0.2);\n"
    s += "\\fill[yellow!70!otOrange] (0,-0.1) .. controls (-0.25,0.25) and (-0.1,0.6) .. (0,0.85) .. controls (0.12,0.6) and (0.25,0.25) .. (0,-0.1);\n"
    s += "\\draw[otInk!60,line width=1.2pt] (-0.5,-0.25) -- (0.5,-0.25);\n"
    s += "\\node[leg,anchor=north] at (0,-0.3) {flamme};\n"
    for y in (0.95, 0.55, 0.15):
        s += f"\\draw[photon,violet!70!black] {p(0.45, y)} -- {p(2.7, y * 0.5 + 0.25)};\n"
    s += "\\node[leg,text=violet!70!black,anchor=south] at (1.5,1.18) {UV de la flamme};\n"
    # détecteur : la face creuse de la cathode regarde la flamme
    s += "\\filldraw[fill=otSky!25,draw=otNavy!60,line width=0.8pt] (3.55,0.5) circle (0.75);\n"
    s += "\\draw[otInk!75,line width=2.4pt] (3.85,0.95) to[bend left=35] (3.85,0.05);\n"
    s += "\\draw[otInk!75,line width=1.8pt] (3.2,0.72) -- (3.2,0.28);\n"
    s += "\\node[leg,anchor=north,align=center] at (3.55,-0.3) {détecteur\\\\(cathode de nickel)};\n"
    s += "\\draw[fil] (4.3,0.5) -- (4.75,0.5);\n\\draw[otInk,line width=0.8pt] (4.75,0.15) rectangle (6.15,0.85);\n"
    s += "\\node[leg] at (5.45,0.5) {alarme};\n"
    # Soleil et éclairage de la pièce
    s += "\\fill[otOrange!80] (5.0,2.45) circle (0.28);\n"
    s += "\\node[legO,anchor=east] at (4.6,2.45) {Soleil : $\\lambda > 290$ nm};\n"
    for dx in (0.0, 0.4):
        s += f"\\draw[photon,otOrange!85!black] {p(4.95 - dx * 0.3, 2.1 - dx * 0.15)} -- {p(4.15 - dx, 1.15 - dx * 0.05)};\n"
    return fig(s)


def x1_corrige():
    k = 0.5
    esol = e_ev(290.0)
    s = f"\\draw[otInk,line width=0.6pt] (-0.4,0) -- (4.0,0);\n"
    s += barre(0.6, esol * k, 0.9, "otOrange!45", "", "photon solaire\\\\le plus\\\\énergétique")
    s += f"\\node[leg,anchor=east,align=right] at {p(0.0, esol * k)} {{${v(esol)}$ eV\\\\($290$ nm)}};\n"
    s += barre(3.0, EX["W"] * k, 0.9, "otRule", "$5{,}0$ eV", "travail\\\\d'extraction\\\\du nickel")
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] {p(0.1, EX['W'] * k)} -- {p(2.55, EX['W'] * k)};\n"
    s += f"\\draw[otGreenDark,line width=0.8pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {p(0.6, esol * k + 0.03)} -- {p(0.6, EX['W'] * k - 0.03)};\n"
    s += f"\\node[legV,anchor=west,align=left] at {p(4.2, 1.5)} {{il manque\\\\$\\approx {v(EX['W'] - esol, 1)}$ eV :\\\\aucun électron,\\\\même en plein\\\\soleil}};\n"
    POINTS["x1"] = {"esol": esol}
    return fig(s)


def x3_corrige():
    ls = HC_EV_NM / EX["W"]
    marques = []
    for i, lam in enumerate(EX["cands"]):
        st = "leg,text=otGreenDark" if lam < ls else "leg,text=otRed"
        marques.append((lam, f"${lam}$", st, 0.42 * (i % 2)))
    k = 0.026
    s = spectre(150, 400, k, marques=marques, pas=50,
                zones=[(150, ls, "otGreenDark", "détectées"), (ls + 3, 400, "otRed", "non détectées")])
    X = (ls - 150) * k
    s += f"\\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] {p(X, -1.2)} -- {p(X, -0.5)};\n"
    s += f"\\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] {p(X, 0)} -- {p(X, 0.42)};\n"
    s += f"\\node[legV,anchor=north] at {p(X, -1.22)} {{$\\lambda_{{\\mathrm{{s}}}} \\approx {ls:.0f}$ nm}};\n"
    POINTS["x3"] = {"ls": ls}
    return fig(s)


def x4_corrige():
    eph = e_ev(EX["lam"])
    ec = eph - EX["W"]
    s = pile_energie(eph, EX["W"], ec, 0.4, f"photon ($220$ nm) :\\\\${v(eph)}$ eV", "$W_{\\mathrm{ext}} = 5{,}0$ eV",
                     f"$E_{{\\mathrm{{c,max}}}} \\approx {v(ec)}$ eV")
    POINTS["x4"] = {"eph": eph, "ec": ec}
    return fig(s)


def x6_corrige():
    N = EX["P"] / (H * C / (EX["lam"] * 1e-9))
    I = N * EX["rend"] * E
    POINTS["x6"] = {"N": N, "I": I}
    return chaine(N, EX["rend"], f"$I = 2{{,}}2 \\times 10^{{8}} \\times 1{{,}}60 \\times 10^{{-19}} \\approx {v(I * 1e11, 1)} \\times 10^{{-11}}$ A, soit ${v(I * 1e12, 0)}$ pA",
                  "$2{,}2 \\times 10^{9}$", "$10\\ \\%$, soit $2{,}2 \\times 10^{8}$")


def x7_corrige():
    lni, lcs = HC_EV_NM / EX["W"], HC_EV_NM / EX["W_ba"]
    s = spectre(150, 800, 0.0112, pas=100,
                marques=[(lni, f"nickel : ${lni:.0f}$ nm", "leg,text=otGreenDark"), (lcs, f"baryum : ${lcs:.0f}$ nm", "leg,text=otRed")],
                zones=[(150, lni, "otGreenDark", "", -0.62), (150, lcs, "otRed", "", -1.02)])
    s += f"\\node[leg,text=otGreenDark,anchor=west] at {p((lni - 150) * 0.0112 + 0.1, -0.62)} {{nickel : UV seulement}};\n"
    s += f"\\node[leg,text=otRed,anchor=north west] at {p(0, -1.08)} {{baryum : UV et visible (fausses alarmes)}};\n"
    POINTS["x7"] = {"lni": lni, "lcs": lcs}
    return fig(s)


def x8_corrige():
    s = "\\node[legG,anchor=south,align=center] at (1.4,2.1) {électrons émis\\\\par seconde};\n"
    s += barre(0.6, 0.8, 0.8, "otNavy!45", "$N$", "flamme\\\\initiale")
    s += barre(2.2, 1.6, 0.8, "otNavy!70", "$2N$", "intensité\\\\$\\times 2$", "legV")
    s += "\\node[legG,anchor=south,align=center] at (5.6,2.1) {$E_{\\mathrm{c,max}}$\\\\de chaque électron};\n"
    s += barre(4.8, 0.65, 0.8, "otGreen!35", "$0{,}65$ eV", "flamme\\\\initiale")
    s += barre(6.4, 0.65, 0.8, "otGreen!35", "$0{,}65$ eV", "intensité\\\\$\\times 2$", "legV")
    s += "\\draw[otInk,line width=0.6pt] (-0.1,0) -- (2.9,0);\n\\draw[otInk,line width=0.6pt] (4.1,0) -- (7.1,0);\n"
    return fig(s)


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_enonce"], FIGURES["b1_corrige"] = b1_enonce(), b1_corrige()
FIGURES["b4_enonce"], FIGURES["b4_corrige"] = b4_fig(False), b4_fig(True)
FIGURES["b5_enonce"], FIGURES["b5_corrige"] = b5_enonce(), b5_corrige()
FIGURES["c1_enonce"], FIGURES["c1_corrige"] = cellule(False, "lumière verte ($530$ nm)"), cellule(True, "lumière verte ($530$ nm)")
FIGURES["c2_enonce"], FIGURES["c2_corrige"] = cellule(False), cellule(True)
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_enonce"], FIGURES["c4_corrige"] = c4_enonce(), c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

# le vert est réservé aux corrigés (et le contrôle commun repère le vert par « otGreenDark »)
for _nom in [n for n in FIGURES if n.endswith("_corrige")]:
    FIGURES[_nom] = FIGURES[_nom].replace("[legV", "[leg,text=otGreenDark")
for _nom, _code in FIGURES.items():
    if not _nom.endswith("_corrige"):
        assert all(m not in _code for m in ("legV", "otGreen")), _nom
