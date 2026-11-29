# -*- coding: utf-8 -*-
"""Figures de la notion « Le principe d’inertie » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- chaque force part de son point d’application (poids en G, action d’un support au centre de la surface de contact
  sous G, tension au point d’attache du câble) ; dans les schémas « point matériel », toutes les forces partent de G ;
- longueur d’une flèche = norme / échelle (constantes ECH_*), une couleur par force : poids rouge, support bleu,
  câble vert, frottements orange, force motrice ou poussée sarcelle, somme violette ;
- vecteurs vitesse gris, Δv cyan ; v_i = M_iM_{i+1} / Δt tracé en M_i ; Δv = v_{i+1} − v_i construit en M_{i+1}
  en y reportant v_i (pointillés) ;
- positions calculées par les lois du mouvement (chute libre : y = v0 t − g t²/2) ;
- les schémas d’énoncé ne portent jamais la réponse. verif_510.py relit ces données et les longueurs des flèches.
"""
from math import asin, cos, degrees, exp, radians, sin, sqrt, tanh

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legP/.style={leg,text=violet!75!black},
  legO/.style={leg,text=otOrange!80!black},
  legC/.style={leg,text=cyan!40!black},
  legM/.style={leg,text=teal!70!black},
  fP/.style={red!75!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fR/.style={blue!65!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fT/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fF/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fM/.style={teal!70!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fS/.style={violet!75!black,line width=1.6pt,-{Stealth[length=2.8mm]}},
  copie/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  copieV/.style={otInk!55,line width=1.0pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}},
  vit/.style={otInk!75,line width=1.1pt,-{Stealth[length=2.4mm]}},
  dv/.style={cyan!50!black,line width=1.4pt,-{Stealth[length=2.4mm]}},
  traj/.style={otMuted,line width=0.5pt,dash pattern=on 2.5pt off 2pt},
  grille/.style={otInk!13,line width=0.35pt},
  courbe/.style={otNavy,line width=1.4pt},
  rappel/.style={otMuted,line width=0.45pt,dash pattern=on 1.5pt off 1.5pt},
  objet/.style={draw=otNavy!70,line width=0.7pt,fill=otNavy!5,rounded corners=8pt,minimum width=1.9cm,minimum height=0.75cm,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
  systeme/.style={objet,draw=otOrange!85!black,line width=1.2pt,fill=otOrange!10},
  interD/.style={otInk!75,line width=1.0pt,dash pattern=on 4pt off 2.5pt},
  dep/.style={otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}},
}
"""

FIGURES = {}
G_T = 9.8                    # N/kg (intensité de la pesanteur terrestre)


# ====================================================================== outils
def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pt(x, y, col="otInk"):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle (0.05);\n"


def fl(x, y, dx, dy, style, point=True):
    """Flèche depuis (x, y) ; point d’application marqué si point=True."""
    return (pt(x, y) if point else "") + f"\\draw[{style}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def echelle(x, y, texte, ancre="west"):
    return lab(x, y, f"échelle : {texte}", "legG", ancre)


def sol(x1, x2, y, hachures=True):
    s = f"\\draw[otInk!75,line width=0.8pt] ({x1:.2f},{y:.2f}) -- ({x2:.2f},{y:.2f});\n"
    if hachures:
        x = x1 + 0.1
        while x < x2:
            s += f"\\draw[otInk!40,line width=0.4pt] ({x:.2f},{y:.2f}) -- ({x - 0.15:.2f},{y - 0.15:.2f});\n"
            x += 0.25
    return s


def bonhomme(x, y, col="otNavy", h=1.0):
    return (f"\\fill[{col}] ({x:.2f},{y + 0.9 * h:.2f}) circle ({0.1 * h:.2f});\n"
            f"\\draw[{col},line width=1.0pt] ({x:.2f},{y + 0.8 * h:.2f}) -- ({x:.2f},{y + 0.38 * h:.2f}) "
            f"({x - 0.14 * h:.2f},{y:.2f}) -- ({x:.2f},{y + 0.38 * h:.2f}) -- ({x + 0.14 * h:.2f},{y:.2f}) "
            f"({x - 0.2 * h:.2f},{y + 0.62 * h:.2f}) -- ({x + 0.2 * h:.2f},{y + 0.62 * h:.2f});\n")


def u(a_deg):
    return cos(radians(a_deg)), sin(radians(a_deg))


def etiquettes(P, noms, d=0.34, cote=-1, sauf=()):
    """Nom de chaque point, du côté droit (cote=-1) ou gauche (cote=1) du sens de parcours."""
    s = ""
    n = len(P)
    for i, (x, y) in enumerate(P):
        if i in sauf:
            continue
        a, b = P[max(i - 1, 0)], P[min(i + 1, n - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = sqrt(tx * tx + ty * ty)
        nx, ny = -cote * ty / L, cote * tx / L
        s += lab(x + d * nx, y + d * ny, noms[i], "leg", "center")
    return s


def nomsM(n):
    return [f"M$_{{{i}}}$" for i in range(n)]


def voiture(x, y=0.0, k=1.0, col="otNavy!30"):
    return (f"\\filldraw[fill={col},draw=otInk!75,line width=0.6pt,rounded corners=2pt] ({x - 0.9 * k:.3f},{y + 0.15 * k:.3f}) rectangle ({x + 0.9 * k:.3f},{y + 0.55 * k:.3f});\n"
            f"\\filldraw[fill={col},draw=otInk!75,line width=0.6pt] ({x - 0.55 * k:.3f},{y + 0.55 * k:.3f}) -- ({x - 0.35 * k:.3f},{y + 0.85 * k:.3f}) -- "
            f"({x + 0.3 * k:.3f},{y + 0.85 * k:.3f}) -- ({x + 0.6 * k:.3f},{y + 0.55 * k:.3f}) -- cycle;\n"
            f"\\filldraw[fill=otInk!75] ({x - 0.55 * k:.3f},{y + 0.15 * k:.3f}) circle ({0.15 * k:.3f});\n"
            f"\\filldraw[fill=otInk!75] ({x + 0.55 * k:.3f},{y + 0.15 * k:.3f}) circle ({0.15 * k:.3f});\n")


def graphe(tmax, vmax, kx, ky, pas_t, pas_v, ft, fv, titre_t="$t$ (s)", titre_v="$v$ (m/s)"):
    W, H = tmax * kx, vmax * ky
    s = ""
    t = pas_t
    while t <= tmax + 1e-9:
        s += f"\\draw[grille] ({t * kx:.3f},0) -- ({t * kx:.3f},{H:.3f});\n" + lab(t * kx, -0.08, ft(t), "legG", "north")
        t += pas_t
    v = pas_v
    while v <= vmax + 1e-9:
        s += f"\\draw[grille] (0,{v * ky:.3f}) -- ({W:.3f},{v * ky:.3f});\n" + lab(-0.08, v * ky, fv(v), "legG", "east")
        v += pas_v
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({W + 0.35:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{H + 0.35:.3f});\n"
    s += lab(-0.08, -0.08, "$0$", "legG", "north east")
    s += lab(W + 0.35, -0.5, titre_t, "leg", "north east")
    s += lab(0, H + 0.42, titre_v, "leg", "south")
    return s


def courbe(pts, kx, ky, style="courbe"):
    return f"\\draw[{style}] plot coordinates {{" + " ".join(f"({t * kx:.3f},{v * ky:.3f})" for t, v in pts) + "};\n"


def bande(t1, t2, H, kx, col):
    return f"\\fill[{col}] ({t1 * kx:.3f},0) rectangle ({t2 * kx:.3f},{H:.3f});\n"


def barres(vs, ech, noms, x0=0.0, pas=1.1, nd=2, dv=True):
    """Vecteurs vitesse verticaux (vers le bas) reportés côte à côte à partir d’une même ligne ;
    en cyan, Δv = v_i − v_(i−1) : de l’extrémité de v_(i−1) à celle de v_i."""
    s = f"\\draw[otInk!40,line width=0.5pt] ({x0 - 0.45:.2f},0) -- ({x0 + pas * (len(vs) - 1) + 0.45:.2f},0);\n"
    for i, v in enumerate(vs):
        x = x0 + pas * i
        s += f"\\draw[vit] ({x:.3f},0) -- ({x:.3f},{-v / ech:.3f});\n"
        s += lab(x, 0.08, noms[i], "leg", "south")
        s += lab(x + 0.08, -v / ech, f"${fr(v, nd)}$", "leg", "west")
        if dv and i:
            s += f"\\draw[dv] ({x - 0.16:.3f},{-vs[i - 1] / ech:.3f}) -- ({x - 0.16:.3f},{-v / ech:.3f});\n"
    return s


def construction(bx, by, va, vb, kv, nom_pt, nom_a, nom_b, P=None, kF=None, dv_txt="$\\Delta\\vec{v}$"):
    """En (bx, by) : vb (trait plein) et va reporté (pointillés) ; Δv de l’extrémité de va à celle de vb."""
    ax_, ay_ = va[0] / kv, va[1] / kv
    bx_, by_ = vb[0] / kv, vb[1] / kv
    s = f"\\draw[copieV] ({bx:.3f},{by:.3f}) -- ({bx + ax_:.3f},{by + ay_:.3f});\n"
    s += f"\\draw[vit] ({bx:.3f},{by:.3f}) -- ({bx + bx_:.3f},{by + by_:.3f});\n"
    s += f"\\draw[dv] ({bx + ax_:.3f},{by + ay_:.3f}) -- ({bx + bx_:.3f},{by + by_:.3f});\n"
    s += pt(bx, by)
    ma, mb = (bx + ax_ / 2, by + ay_ / 2), (bx + bx_ / 2, by + by_ / 2)
    if ay_ >= 0:
        s += lab(ma[0] - 0.05, ma[1] + 0.12, f"{nom_a} reporté", "legG", "south east")
    else:
        s += lab(ma[0] + 0.05, ma[1] + 0.12, f"{nom_a} reporté", "legG", "south west")
    if by_ >= 0:
        s += lab(mb[0] + 0.05, mb[1] - 0.12, nom_b, "leg", "north west")
    else:
        s += lab(mb[0] - 0.05, mb[1] - 0.12, nom_b, "leg", "north east")
    s += lab(bx + max(ax_, bx_) + 0.14, by + (ay_ + by_) / 2, dv_txt, "legC", "west")
    s += lab(bx - 0.1, by, nom_pt, "leg", "east")
    if P:
        L = P / kF
        s += f"\\draw[fP] ({bx:.3f},{by:.3f}) -- ({bx:.3f},{by - L:.3f});\n" + lab(bx + 0.1, by - L + 0.22, "$\\vec{P}$", "legR")
    return s


# ====================================================================== cours : somme de deux forces perpendiculaires
F1C, F2C, ECH_SC = 60, 80, 20          # N ; N ; N par cm


def somme_cours():
    a, b = F1C / ECH_SC, F2C / ECH_SC
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!12,draw=otInk!60,line width=0.6pt] (-1.1,-1.1) rectangle (0,0);\n"
    s += lab(-0.55, -0.55, "caisse", "legG", "center")
    s += "\\draw[otInk!50,line width=0.4pt] (0.25,0) -- (0.25,0.25) -- (0,0.25);\n"
    s += fl(0, 0, a, 0, "fF", point=False) + fl(0, 0, 0, b, "fT", point=False)
    s += f"\\draw[copie] ({a:.3f},0) -- ({a:.3f},{b:.3f});\n"
    s += fl(0, 0, a, b, "fS", point=False) + pt(0, 0)
    s += lab(a / 2, -0.12, f"$\\vec{{F}}_1$ : ${F1C}$ N", "legO", "north")
    s += lab(-0.12, 2.6, f"$\\vec{{F}}_2$ : ${F2C}$ N", "legV", "east")
    s += lab(a + 0.12, 1.6, "copie\\\\de $\\vec{F}_2$", "legO", "west")
    s += lab(a, b + 0.12, f"$\\vec{{F}}_1 + \\vec{{F}}_2$ : ${sqrt(F1C ** 2 + F2C ** 2):.0f}$ N", "legP", "south")
    s += lab(0.08, -0.1, "A", "leg", "north west")
    s += echelle(-1.1, -1.55, f"$1$ cm pour ${ECH_SC}$ N")
    return s + "\\end{tikzpicture}"


FIGURES["c_somme"] = somme_cours()


# ====================================================================== cours : palet en mouvement rectiligne uniforme
M_PAL_C, ECH_PC = 0.30, 1.5            # kg ; N par cm
X_PAL_C = [0.5, 2.0, 3.5, 5.0]


def palet_cote(x, y=0.0, gap=0.05, l=0.9, h=0.3):
    return f"\\filldraw[fill=otNavy!15,draw=otInk!75,line width=0.6pt] ({x - l / 2:.3f},{y + gap:.3f}) rectangle ({x + l / 2:.3f},{y + gap + h:.3f});\n"


def inertie_cours():
    s = "\\begin{tikzpicture}\n" + sol(-0.2, 6.0, 0)
    for i, x in enumerate(X_PAL_C):
        corps = palet_cote(x) + pt(x, 0.2, "otInk!70")
        s += corps if i == 2 else "\\begin{scope}[opacity=0.35]\n" + corps + "\\end{scope}\n"
    L = M_PAL_C * G_T / ECH_PC
    x = X_PAL_C[2]
    s += fl(x, 0.2, 0, -L, "fP") + fl(x, 0.05, 0, L, "fR")
    s += lab(x + 0.1, 0.2 - L + 0.22, "$\\vec{P}$", "legR") + lab(x + 0.1, 0.05 + L - 0.22, "$\\vec{R}$", "legB")
    s += lab(x - 0.5, 0.2, "G", "leg", "east")
    s += f"\\draw[vit] ({X_PAL_C[0]:.2f},0.75) -- ({X_PAL_C[1]:.2f},0.75);\n" + lab((X_PAL_C[0] + X_PAL_C[1]) / 2, 0.8, "$\\vec{v}$ constant", "leg", "south")
    s += f"\\draw[otInk!60,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({X_PAL_C[0]:.2f},-0.5) -- ({X_PAL_C[1]:.2f},-0.5);\n"
    s += lab((X_PAL_C[0] + X_PAL_C[1]) / 2, -0.56, "même distance\\\\à chaque $\\Delta t$", "legG", "north")
    s += lab(4.1, 1.45, "$\\vec{P} + \\vec{R} = \\vec{0}$ :\\\\mouvement rectiligne\\\\uniforme", "legP", "west")
    s += echelle(4.1, -0.75, f"$1$ cm\\\\pour ${fr(ECH_PC)}$ N")
    return s + "\\end{tikzpicture}"


FIGURES["c_inertie"] = inertie_cours()


# ====================================================================== cours : construction de Δv (balle lancée)
DT_C, VX_C, VY_C = 0.10, 2.0, 2.5      # s ; m/s ; m/s
K_POS_C, K_V_C = 0.2, 0.5               # m par cm ; (m/s) par cm
POS_C = [(VX_C * DT_C * i, VY_C * DT_C * i - 0.5 * G_T * (DT_C * i) ** 2) for i in range(6)]
V_C = [((POS_C[i + 1][0] - POS_C[i][0]) / DT_C, (POS_C[i + 1][1] - POS_C[i][1]) / DT_C) for i in range(5)]


def deltav_cours():
    s = "\\begin{tikzpicture}\n"
    P_ = [(x / K_POS_C, y / K_POS_C) for x, y in POS_C]
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in P_) + "};\n"
    for x, y in P_:
        s += pt(x, y)
    s += etiquettes(P_, nomsM(6))
    s += lab(-0.4, -0.75, f"positions toutes les ${fr(DT_C, 2)}$ s ; $1$ cm pour ${fr(K_POS_C)}$ m", "legG", "north west")
    s += construction(0.6, -4.3, V_C[1], V_C[2], K_V_C, "M$_2$", "$\\vec{v}_1$", "$\\vec{v}_2$")
    s += lab(-0.4, -1.35, "construction en M$_2$ (agrandie) :", "legN", "north west")
    s += lab(-0.4, -4.85, f"$1$ cm pour ${fr(K_V_C)}$ m/s ; $\\Delta\\vec{{v}} = \\vec{{v}}_2 - \\vec{{v}}_1$ : vertical, vers le bas", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_deltav"] = deltav_cours()


# ====================================================================== cours : chute libre
DT_CH, K_CH, ECH_VCH = 0.10, 0.2, 1.0  # s ; m par cm ; (m/s) par cm
M_BILLE_CH, ECH_FCH = 0.10, 0.5         # kg ; N par cm
Y_CH = [0.5 * G_T * (DT_CH * i) ** 2 for i in range(5)]
V_CH = [(Y_CH[i + 1] - Y_CH[i]) / DT_CH for i in range(4)]


def chute_cours():
    s = "\\begin{tikzpicture}\n"
    for i, y in enumerate(Y_CH):
        s += pt(0, -y / K_CH)
        s += lab(-0.12, -y / K_CH, f"M$_{i}$", "leg", "east") if i % 2 == 0 else lab(0.12, -y / K_CH, f"M$_{i}$", "leg", "west")
    s += lab(-0.15, 0.35, "positions\\\\toutes les\\\\$0{,}10$ s", "legG", "south")
    s += lab(1.3, 0.62, "vecteurs vitesse (m/s)", "legG", "south west")
    s += barres(V_CH, ECH_VCH, [f"$\\vec{{v}}_{i}$" for i in range(4)], x0=1.6)
    xb = 6.3
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({xb:.2f},-0.6) circle (0.22);\n"
    L = M_BILLE_CH * G_T / ECH_FCH
    s += fl(xb, -0.6, 0, -L, "fP") + lab(xb + 0.1, -0.6 - L + 0.25, "$\\vec{P}$", "legR")
    s += lab(xb, -0.3, "bille\\\\de $100$ g", "legN", "south")
    s += lab(xb + 0.1, -1.55, "$1$ cm\\\\pour\\\\$0{,}5$ N", "legG", "west")
    s += lab(-1.0, -4.3, "en cyan : $\\Delta\\vec{v}$, de $0{,}98$ m/s à chaque intervalle,\\\\vertical et vers le bas, comme $\\vec{P}$", "legC", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_chute"] = chute_cours()


# ====================================================================== exercice 1 : les forces se compensent-elles ?
P_LIVRE, ECH_LIVRE = 5.0, 5.0           # N ; N par cm
P_PARA1, ECH_PARA1 = 800, 800           # N ; N par cm (force de l’air égale au poids)
M_VOIT1, F_FREIN1, ECH_VOIT1 = 1000, 6000, 5000   # kg ; N ; N par cm
X1 = (0.0, 2.7, 5.9)


def parachute(x, y0):
    """Voile centrée en (x, y0 + 1.0), personne pieds en (x, y0 − 0.2)."""
    return (f"\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.6pt] ({x - 0.65:.2f},{y0 + 1.0:.2f}) arc[start angle=180,end angle=0,radius=0.65] -- cycle;\n"
            f"\\draw[otInk!45,line width=0.4pt] ({x - 0.65:.2f},{y0 + 1.0:.2f}) -- ({x:.2f},{y0 + 0.55:.2f}) -- ({x + 0.65:.2f},{y0 + 1.0:.2f});\n"
            + bonhomme(x, y0 - 0.2, "otNavy", 0.75))


def ex1_enonce():
    s = "\\begin{tikzpicture}\n"
    x = X1[0]
    s += sol(x - 0.9, x + 0.9, 0) + f"\\filldraw[fill=otNavy!15,draw=otInk!75,line width=0.6pt] ({x - 0.6:.2f},0) rectangle ({x + 0.6:.2f},0.4);\n"
    L = P_LIVRE / ECH_LIVRE
    s += fl(x, 0.2, 0, -L, "fP") + fl(x, 0, 0, L, "fR")
    s += lab(x + 0.1, 0.2 - L + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, L - 0.15, "$\\vec{R}$", "legB")
    s += lab(x, -1.8, "(a) livre posé\\\\$1$ cm pour $5$ N", "legN", "north")
    x = X1[1]
    s += parachute(x, 0)
    L = P_PARA1 / ECH_PARA1
    s += fl(x, 0.15, 0, -L, "fP") + fl(x, 1.3, 0, L, "fF")
    s += lab(x + 0.1, 0.15 - L + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, 1.3 + L - 0.15, "$\\vec{F}$ (air)", "legO")
    s += f"\\draw[vit] ({x - 0.95:.2f},1.0) -- ({x - 0.95:.2f},0.2);\n" + lab(x - 1.03, 0.6, "$\\vec{v}$", "leg", "east")
    s += lab(x, -1.8, "(b) parachutiste\\\\qui descend\\\\$1$ cm pour $800$ N", "legN", "north")
    x = X1[2]
    s += sol(x - 1.3, x + 1.3, 0, hachures=False) + voiture(x)
    LP, Lf = M_VOIT1 * G_T / ECH_VOIT1, F_FREIN1 / ECH_VOIT1
    s += fl(x, 0.4, 0, -LP, "fP") + fl(x, 0, 0, LP, "fR") + fl(x, 0, -Lf, 0, "fF", point=False)
    s += lab(x + 0.1, 0.4 - LP + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, LP - 0.15, "$\\vec{R}$", "legB")
    s += lab(x - Lf + 0.05, 0.1, "$\\vec{f}$", "legO", "south")
    s += f"\\draw[vit] ({x + 0.45:.2f},1.15) -- ({x + 1.3:.2f},1.15);\n" + lab(x + 0.88, 1.2, "$\\vec{v}$", "leg", "south")
    s += lab(x, -1.8, "(c) voiture qui freine\\\\$1$ cm pour $5\\,000$ N", "legN", "north")
    return s + "\\end{tikzpicture}"


def ex1_corrige():
    s = "\\begin{tikzpicture}\n"
    x = X1[0]
    L = P_LIVRE / ECH_LIVRE
    s += fl(x, 0, 0, -L, "fP") + fl(x, 0, 0, L, "fR", point=False) + pt(x, 0)
    s += lab(x + 0.1, -L + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, L - 0.15, "$\\vec{R}$", "legB") + lab(x - 0.1, 0, "G", "leg", "east")
    s += lab(x, -2.25, "(a) $\\vec{P} + \\vec{R} = \\vec{0}$\\\\livre\\\\immobile", "legP", "north")
    x = X1[1]
    L = P_PARA1 / ECH_PARA1
    s += fl(x, 0, 0, -L, "fP") + fl(x, 0, 0, L, "fF", point=False) + pt(x, 0)
    s += lab(x + 0.1, -L + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, L - 0.15, "$\\vec{F}$", "legO") + lab(x - 0.1, 0, "G", "leg", "east")
    s += lab(x, -2.25, "(b) $\\vec{P} + \\vec{F} = \\vec{0}$\\\\vitesse\\\\constante", "legP", "north")
    x = X1[2]
    LP, Lf = M_VOIT1 * G_T / ECH_VOIT1, F_FREIN1 / ECH_VOIT1
    s += fl(x, 0, 0, -LP, "fP") + fl(x, 0, 0, LP, "fR", point=False) + fl(x, 0, -Lf, 0, "fF", point=False) + pt(x, 0)
    s += lab(x + 0.1, -LP + 0.2, "$\\vec{P}$", "legR") + lab(x + 0.1, LP - 0.15, "$\\vec{R}$", "legB")
    s += lab(x - Lf / 2, 0.1, "$\\vec{f}$", "legO", "south") + lab(x + 0.08, -0.12, "G", "leg", "north west")
    s += f"\\draw[vit] ({x + 0.5:.2f},0.5) -- ({x + 1.3:.2f},0.5);\n" + lab(x + 0.9, 0.55, "$\\vec{v}$", "leg", "south")
    s += lab(x, -2.25, "(c) somme $= \\vec{f}$,\\\\opposée à $\\vec{v}$ :\\\\la voiture ralentit", "legP", "north")
    s += lab(-0.9, 2.45, "chaque système est modélisé par un point G", "legG", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en1_situations"] = ex1_enonce()
FIGURES["ex1_cor"] = ex1_corrige()


# ====================================================================== exercice 2 : palet sur coussin d’air
DT_PAL2, PAS_FIG2, K_FIG2 = 0.040, 1.4, 2.0     # s ; cm sur le schéma ; cm réels par cm de schéma
V_PAL2 = PAS_FIG2 * K_FIG2 / 100 / DT_PAL2      # m/s
ECH_V2, M_PAL2, ECH_F2 = 1.0, 0.20, 1.0         # (m/s) par cm ; kg ; N par cm
A2 = 12                                          # inclinaison de la trajectoire sur le schéma (degrés)
P2 = [(PAS_FIG2 * i * cos(radians(A2)), PAS_FIG2 * i * sin(radians(A2))) for i in range(6)]


def ex2(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otSky!8,draw=otInk!35,line width=0.5pt,rounded corners=4pt] (-0.6,-0.85) rectangle (7.6,2.15);\n"
    s += lab(-0.45, 1.95, "table à coussin d’air, vue de dessus", "legG", "north west")
    s += f"\\draw[traj] ({P2[0][0] - 0.3:.3f},{P2[0][1] - 0.06:.3f}) -- ({P2[-1][0] + 0.4:.3f},{P2[-1][1] + 0.085:.3f});\n"
    for x, y in P2:
        s += pt(x, y)
    s += etiquettes(P2, nomsM(6))
    if cor:
        ux, uy = u(A2)
        L = V_PAL2 / ECH_V2
        for x, y in P2[:5]:
            s += f"\\draw[vit] ({x:.3f},{y:.3f}) -- ({x + L * ux:.3f},{y + L * uy:.3f});\n"
        s += lab(-0.3, 1.3, f"vecteurs vitesse : ${fr(V_PAL2, 2)}$ m/s", "leg", "west")
        s += lab(7.45, -0.7, f"$1$ cm pour ${fr(ECH_V2)}$ m/s", "legG", "south east")
    else:
        s += lab(7.45, -0.7, "toutes les $40$ ms", "legG", "south east")
    return s + "\\end{tikzpicture}"


def ex2_forces():
    s = "\\begin{tikzpicture}\n" + sol(-1.5, 1.5, 0)
    s += palet_cote(0, gap=0.06, l=1.2, h=0.3) + lab(-0.65, 0.21, "G", "leg", "east")
    L = M_PAL2 * G_T / ECH_F2
    s += fl(0, 0.21, 0, -L, "fP") + fl(0, 0.06, 0, L, "fR")
    s += lab(0.1, 0.21 - L + 0.22, f"$\\vec{{P}}$ : ${fr(M_PAL2 * G_T, 2)}$ N", "legR") + lab(0.1, 0.06 + L - 0.2, "$\\vec{R}$ (air)", "legB")
    s += lab(1.75, 1.0, "$\\vec{P} + \\vec{R} = \\vec{0}$", "legP", "west")
    s += echelle(1.75, -0.9, f"$1$ cm\\\\pour ${fr(ECH_F2)}$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en2_palet"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)
FIGURES["ex2_cor2"] = ex2_forces()


# ====================================================================== exercice 3 : sonde dans l’espace lointain
V_SONDE3 = 17.0                          # km/s
M_SONDE3, F_SONDE3, DT_SONDE3 = 800, 400, 10.0   # kg ; N ; s
DV_SONDE3 = F_SONDE3 * DT_SONDE3 / M_SONDE3        # m/s
ECH_F3, ECH_DV3 = 200, 2.5               # N par cm ; (m/s) par cm


def sonde(x, y):
    return (f"\\filldraw[fill=otSky!35,draw=otNavy!60,line width=0.5pt] ({x - 0.12:.2f},{y + 0.2:.2f}) rectangle ({x + 0.12:.2f},{y + 0.7:.2f});\n"
            f"\\filldraw[fill=otSky!35,draw=otNavy!60,line width=0.5pt] ({x - 0.12:.2f},{y - 0.2:.2f}) rectangle ({x + 0.12:.2f},{y - 0.7:.2f});\n"
            f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 0.25:.2f},{y - 0.2:.2f}) rectangle ({x + 0.25:.2f},{y + 0.2:.2f});\n"
            f"\\draw[otInk!70,line width=0.7pt] ({x - 0.25:.2f},{y:.2f}) -- ({x - 0.38:.2f},{y:.2f});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({x - 0.5:.2f},{y + 0.3:.2f}) arc[start angle=135,end angle=225,radius=0.42];\n")


def etoile(x, y, r=0.09):
    q = 0.28 * r
    return (f"\\fill[otInk!40] ({x + r:.3f},{y:.3f}) -- ({x + q:.3f},{y + q:.3f}) -- ({x:.3f},{y + r:.3f}) -- ({x - q:.3f},{y + q:.3f}) -- "
            f"({x - r:.3f},{y:.3f}) -- ({x - q:.3f},{y - q:.3f}) -- ({x:.3f},{y - r:.3f}) -- ({x + q:.3f},{y - q:.3f}) -- cycle;\n")


ETOILES3 = [(-0.5, 1.4), (0.9, -1.2), (2.6, 1.6), (4.3, -1.35), (5.4, 1.45), (6.6, -1.0), (6.9, 1.5)]


def ex3_enonce():
    s = "\\begin{tikzpicture}\n"
    for x, y in ETOILES3:
        s += etoile(x, y)
    s += "\\draw[traj] (-0.6,0) -- (7.1,0);\n" + sonde(1.2, 0)
    s += "\\draw[vit] (1.75,0) -- (3.6,0);\n" + lab(2.7, 0.08, f"$\\vec{{v}}$ : ${V_SONDE3:.0f}$ km/s", "leg", "south")
    s += lab(4.4, 0.55, "moteurs éteints,\\\\très loin de toute étoile", "legN", "west")
    return s + "\\end{tikzpicture}"


def ex3_corrige():
    s = "\\begin{tikzpicture}\n"
    for x, y in [(2.9, 1.35), (5.6, 1.2), (6.9, 0.75), (6.6, -1.05)]:
        s += etoile(x, y)
    s += "\\draw[traj] (-0.6,0) -- (7.1,0);\n"
    for i in range(5):
        x = 1.6 * i
        s += pt(x, 0) + f"\\draw[vit] ({x:.2f},0) -- ({x + 1.0:.2f},0);\n" + lab(x, -0.12, f"S$_{i}$", "leg", "north")
    s += lab(-0.6, 0.55, "positions à intervalles de temps égaux :\\\\même écart, même vecteur vitesse", "legG", "west")
    s += lab(-0.6, -0.75, "$\\sum\\vec{F} = \\vec{0}$ : mouvement rectiligne uniforme", "legP", "north west")
    return s + "\\end{tikzpicture}"


def ex3_frein():
    s = "\\begin{tikzpicture}\n" + lab(0, 0.15, "sonde (point G)", "legN", "south")
    LF = F_SONDE3 / ECH_F3
    s += "\\draw[vit] (0,0) -- (2.3,0);\n" + lab(1.4, -0.08, "$\\vec{v}$ (hors échelle)", "leg", "north")
    s += fl(0, 0, -LF, 0, "fM", point=False) + pt(0, 0)
    s += lab(-LF / 2, -0.08, f"$\\vec{{F}}$ : ${F_SONDE3}$ N", "legM", "north")
    LD = DV_SONDE3 / ECH_DV3
    s += f"\\draw[dv] (0,-1.55) -- ({-LD:.3f},-1.55);\n" + pt(0, -1.55, "cyan!50!black")
    s += lab(0.12, -1.55, f"$\\Delta\\vec{{v}}$ : ${fr(DV_SONDE3)}$ m/s, même sens que $\\vec{{F}}$", "legC", "west")
    s += lab(-2.6, -2.05, f"échelles : $1$ cm pour ${ECH_F3}$ N ; $1$ cm pour ${fr(ECH_DV3)}$ m/s", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en3_sonde"] = ex3_enonce()
FIGURES["ex3_cor"] = ex3_corrige()
FIGURES["ex3_cor2"] = ex3_frein()


# ====================================================================== exercice 4 : péniche et deux remorqueurs (vue de dessus)
F4, A4, ECH_F4 = 2.0e4, 30, 1.0e4        # N ; degrés de part et d’autre de l’axe ; N par cm
S4 = 2 * F4 * cos(radians(A4))            # N


def remorqueur(x, y, ang):
    return (f"\\begin{{scope}}[shift={{({x:.3f},{y:.3f})}},rotate={ang}]\n"
            "\\filldraw[fill=otNavy!20,draw=otInk!75,line width=0.6pt] (0,-0.18) -- (0.65,-0.18) -- (0.85,0) -- (0.65,0.18) -- (0,0.18) -- cycle;\n"
            "\\end{scope}\n")


def coque():
    return "\\filldraw[fill=otOrange!10,draw=otInk!70,line width=0.6pt] (-3.2,-0.45) -- (-0.45,-0.45) -- (0,0) -- (-0.45,0.45) -- (-3.2,0.45) -- cycle;\n"


def vecteurs4():
    L = F4 / ECH_F4
    return (L * cos(radians(A4)), L * sin(radians(A4))), (L * cos(radians(A4)), -L * sin(radians(A4)))


def ex4_enonce():
    s = "\\begin{tikzpicture}\n" + coque() + lab(-1.8, 0, "péniche", "legG", "center")
    for (x1, y1), sg in zip(vecteurs4(), (1, -1)):
        ux, uy = u(sg * A4)
        s += f"\\draw[otInk!55,line width=0.5pt] (0,0) -- ({3.0 * ux:.3f},{3.0 * uy:.3f});\n" + remorqueur(3.0 * ux, 3.0 * uy, sg * A4)
        s += f"\\draw[fF] (0,0) -- ({x1:.3f},{y1:.3f});\n"
    s += pt(0, 0) + lab(0.05, -0.2, "A", "leg", "north")
    s += lab(1.6, 1.08, "$\\vec{F}_1$", "legO", "south east") + lab(1.6, -1.08, "$\\vec{F}_2$", "legO", "north east")
    s += "\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 2pt] (0.1,0) -- (1.35,0);\n"
    s += "\\draw[otInk!45,line width=0.4pt] (0.95,0) arc[start angle=0,end angle=30,radius=0.95];\n"
    s += "\\draw[otInk!45,line width=0.4pt] (0.95,0) arc[start angle=0,end angle=-30,radius=0.95];\n"
    s += lab(1.4, 0, "$30°$ et $30°$", "legG", "west")
    s += "\\draw[vit] (-2.6,0.8) -- (-1.4,0.8);\n" + lab(-2.0, 0.85, "$\\vec{v}$", "leg", "south")
    s += echelle(-3.2, -1.95, "$1$ cm pour $1{,}0 \\times 10^4$ N")
    return s + "\\end{tikzpicture}"


def ex4_corrige():
    s = "\\begin{tikzpicture}\n"
    (x1, y1), (x2, y2) = vecteurs4()
    s += f"\\draw[fF] (0,0) -- ({x1:.3f},{y1:.3f});\n\\draw[fF] (0,0) -- ({x2:.3f},{y2:.3f});\n"
    s += f"\\draw[copie] ({x1:.3f},{y1:.3f}) -- ({x1 + x2:.3f},{y1 + y2:.3f});\n"
    s += f"\\draw[fS] (0,0) -- ({x1 + x2:.3f},{y1 + y2:.3f});\n" + pt(0, 0) + lab(-0.1, 0, "A", "leg", "east")
    s += lab(x1 - 0.1, y1 + 0.08, "$\\vec{F}_1$", "legO", "south east") + lab(x2 - 0.1, y2 - 0.08, "$\\vec{F}_2$", "legO", "north east")
    s += lab(x1 + 0.95, y1 / 2 + 0.12, "copie de $\\vec{F}_2$", "legO", "south west")
    s += lab(x1 + x2 + 0.15, 0, f"$\\vec{{S}} = \\vec{{F}}_1 + \\vec{{F}}_2$\\\\${fr(S4 / ECH_F4, 2)}$ cm, soit\\\\$S \\approx {fr(S4 / 1e4)} \\times 10^4$ N", "legP", "west")
    s += echelle(-0.6, -1.85, "$1$ cm pour $1{,}0 \\times 10^4$ N")
    return s + "\\end{tikzpicture}"


def ex4_bilan():
    s = "\\begin{tikzpicture}\n"
    (x1, y1), (x2, y2) = vecteurs4()
    Lf = S4 / ECH_F4
    s += f"\\draw[fF] (0,0) -- ({x1:.3f},{y1:.3f});\n\\draw[fF] (0,0) -- ({x2:.3f},{y2:.3f});\n\\draw[fR] (0,0) -- ({-Lf:.3f},0);\n" + pt(0, 0)
    s += lab(0.05, 0.15, "G", "leg", "south") + lab(x1 + 0.1, y1, "$\\vec{F}_1$", "legO", "west") + lab(x2 + 0.1, y2, "$\\vec{F}_2$", "legO", "west")
    s += lab(-Lf / 2, 0.1, "$\\vec{f}$ (eau)", "legB", "south")
    ox, oy = -1.6, -2.7
    s += f"\\draw[fF] ({ox:.3f},{oy:.3f}) -- ({ox + x1:.3f},{oy + y1:.3f});\n"
    s += f"\\draw[fF] ({ox + x1:.3f},{oy + y1:.3f}) -- ({ox + x1 + x2:.3f},{oy + y1 + y2:.3f});\n"
    s += f"\\draw[fR] ({ox + x1 + x2:.3f},{oy + y1 + y2:.3f}) -- ({ox:.3f},{oy:.3f});\n" + pt(ox, oy)
    s += lab(ox + x1 / 2 - 0.1, oy + y1 / 2 + 0.05, "$\\vec{F}_1$", "legO", "south east") + lab(ox + x1 + x2 / 2 + 0.1, oy + y1 + y2 / 2 + 0.05, "$\\vec{F}_2$", "legO", "south west")
    s += lab(ox + Lf / 2, oy - 0.1, "$\\vec{f}$", "legB", "north")
    s += lab(-3.6, -3.35, "la chaîne se referme : $\\vec{F}_1 + \\vec{F}_2 + \\vec{f} = \\vec{0}$", "legP", "north west")
    s += lab(-3.6, -3.85, "$1$ cm pour $1{,}0 \\times 10^4$ N", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en4_peniche"] = ex4_enonce()
FIGURES["ex4_cor"] = ex4_corrige()
FIGURES["ex4_cor2"] = ex4_bilan()


# ====================================================================== exercice 5 : variation du vecteur vitesse (balle lancée)
DT5, VX5, VY5 = 0.10, 1.5, 4.0          # s ; m/s ; m/s
K_POS5, K_V5 = 0.2, 0.5                 # m par cm ; (m/s) par cm
M_BALLE5, ECH_F5 = 0.058, 0.5           # kg ; N par cm
POS5 = [(round(VX5 * DT5 * i, 3), round(VY5 * DT5 * i - 0.5 * G_T * (DT5 * i) ** 2, 3)) for i in range(8)]
V5 = [(round((POS5[i + 1][0] - POS5[i][0]) / DT5, 2), round((POS5[i + 1][1] - POS5[i][1]) / DT5, 2)) for i in range(7)]


def axes_m(xmax, ymax, k, pas):
    """Axes en mètres, graduations tous les « pas » mètres, échelle k (m par cm)."""
    s = f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({xmax / k + 0.4:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{ymax / k + 0.4:.3f});\n"
    v = pas
    while v <= xmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({v / k:.3f},0) -- ({v / k:.3f},-0.08);\n" + lab(v / k, -0.1, f"${fr(v)}$", "legG", "north")
        v += pas
    v = pas
    while v <= ymax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{v / k:.3f}) -- (-0.08,{v / k:.3f});\n" + lab(-0.1, v / k, f"${fr(v)}$", "legG", "east")
        v += pas
    s += lab(xmax / k + 0.45, 0, "$x$ (m)", "leg", "west") + lab(0, ymax / k + 0.45, "$y$ (m)", "leg", "south")
    return s


def ex5_enonce():
    s = "\\begin{tikzpicture}\n" + axes_m(1.0, 0.8, K_POS5, 0.2)
    P_ = [(x / K_POS5, y / K_POS5) for x, y in POS5]
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in P_) + "};\n"
    for x, y in P_:
        s += pt(x, y)
    s += etiquettes(P_, nomsM(8), sauf=(0,)) + lab(0.1, 0.1, "M$_0$", "leg", "south west")
    s += lab(5.9, 4.4, "toutes les $0{,}10$ s", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex5_corrige():
    s = "\\begin{tikzpicture}\n"
    s += construction(0, 0, V5[2], V5[3], K_V5, "M$_3$", "$\\vec{v}_2$", "$\\vec{v}_3$", P=M_BALLE5 * G_T, kF=ECH_F5)
    s += lab(-0.6, -1.6, f"échelles : $1$ cm pour ${fr(K_V5)}$ m/s ; $1$ cm pour ${fr(ECH_F5)}$ N", "legG", "north west")
    s += lab(-0.6, -2.1, "$\\Delta\\vec{v}$ et $\\vec{P}$ : verticaux, vers le bas", "legC", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en5_balle"] = ex5_enonce()
FIGURES["ex5_cor"] = ex5_corrige()


# ====================================================================== exercice 6 : chute libre verticale
DT6 = 0.050                               # s
Y6 = [0, 1.23, 4.90, 11.03, 19.60, 30.63, 44.10]   # cm (relevés de la chronophotographie)
V6 = [(Y6[i + 1] - Y6[i]) / 100 / DT6 for i in range(6)]
K6, ECH_V6 = 10.0, 0.5                    # cm réels par cm ; (m/s) par cm
M_BILLE6, ECH_F6, ECH_DV6 = 0.020, 0.1, 0.25      # kg ; N par cm ; (m/s) par cm


def regle(x, ymax_cm, k, pas_cm):
    s = f"\\draw[otInk!70,line width=0.7pt] ({x:.2f},0) -- ({x:.2f},{-ymax_cm / k:.3f});\n"
    v = 0
    while v <= ymax_cm + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({x:.2f},{-v / k:.3f}) -- ({x - 0.12:.2f},{-v / k:.3f});\n" + lab(x - 0.15, -v / k, f"${v:.0f}$", "legG", "east")
        v += pas_cm
    return s


def ex6_enonce():
    s = "\\begin{tikzpicture}\n" + regle(-1.1, 50, K6, 10) + lab(-1.1, 0.15, "cm", "legG", "south")
    for i, y in enumerate(Y6):
        s += pt(0, -y / K6)
        s += lab(0.12, -y / K6, f"M$_{i}$", "leg", "west") if i % 2 == 0 else lab(-0.12, -y / K6, f"M$_{i}$", "leg", "east")
    s += lab(0.9, -0.6, "bille lâchée\\\\sans vitesse en M$_0$ ;\\\\positions\\\\toutes les $50$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex6_corrige():
    s = "\\begin{tikzpicture}\n"
    s += lab(-0.6, 0.55, "vecteurs vitesse (m/s), reportés\\\\à partir d’une même ligne", "legG", "south west")
    s += barres(V6[1:5], ECH_V6, [f"$\\vec{{v}}_{i}$" for i in range(1, 5)], x0=0.0, pas=1.25)
    s += lab(4.4, -1.4, "en cyan :\\\\$\\Delta\\vec{v} \\approx 0{,}49$ m/s\\\\à chaque\\\\intervalle", "legC", "west")
    s += lab(-0.6, -4.75, f"échelle : $1$ cm pour ${fr(ECH_V6)}$ m/s", "legG", "north west")
    return s + "\\end{tikzpicture}"


def p_et_dv(m, dv, eF, eV, nom_pt, texte_dv):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] (0,0) circle (0.22);\n"
    LP, LD = m * G_T / eF, dv / eV
    s += fl(0, 0, 0, -LP, "fP") + lab(0.1, -LP + 0.25, f"$\\vec{{P}}$ : ${fr(m * G_T, 2)}$ N", "legR")
    s += f"\\draw[dv] (2.4,0) -- (2.4,{-LD:.3f});\n" + pt(2.4, 0, "cyan!50!black")
    s += lab(2.5, -LD + 0.25, texte_dv, "legC", "west")
    s += lab(-0.3, 0.3, nom_pt, "legN", "south west")
    s += lab(-0.6, -2.35, f"échelles : $1$ cm pour ${fr(eF, 2)}$ N ; $1$ cm pour ${fr(eV, 2)}$ m/s", "legG", "north west")
    s += lab(-0.6, -2.85, "même direction (verticale), même sens (vers le bas)", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en6_chute"] = ex6_enonce()
FIGURES["ex6_cor"] = ex6_corrige()
FIGURES["ex6_cor2"] = p_et_dv(M_BILLE6, 0.49, ECH_F6, ECH_DV6, "bille ($20$ g)", "$\\Delta\\vec{v}$ : $0{,}49$ m/s")


# ====================================================================== exercice 7 : parachutiste, graphique v(t)
VL7, VL7B, T_OUV7, TAU7 = 55.0, 5.0, 25.0, 0.8     # m/s ; m/s ; s ; s
M_PARA7, ECH_F7 = 80, 400                # kg ; N par cm
KX7, KY7 = 0.18, 0.06                    # cm par s ; cm par (m/s)


def v_para7(t):
    if t <= T_OUV7:
        return VL7 * tanh(G_T * t / VL7)
    v0 = VL7 * tanh(G_T * T_OUV7 / VL7)
    return VL7B + (v0 - VL7B) * exp(-(t - T_OUV7) / TAU7)


def f_air7(t):
    """Force de l’air (N) : frottement en v² avant l’ouverture ; m (g + décélération) après."""
    if t <= T_OUV7:
        return M_PARA7 * G_T * (v_para7(t) / VL7) ** 2
    return M_PARA7 * (G_T + (v_para7(t) - VL7B) / TAU7)


PTS7 = [(t / 4, v_para7(t / 4)) for t in range(0, 161)]
PHASES7 = [(0, 15, "A"), (15, 25, "B"), (25, 29, "C"), (29, 40, "D")]


def ex7_graphe(cor=False):
    s = "\\begin{tikzpicture}\n"
    H = 60 * KY7
    if cor:
        for t1, t2, nom in PHASES7:
            s += bande(t1, t2, H, KX7, "otOrange!13" if nom in "AC" else "green!12")
            s += lab((t1 + t2) / 2 * KX7, H + 0.05, nom, "leg", "south")
    s += graphe(40, 60, KX7, KY7, 5, 10, lambda t: f"${t:.0f}$", lambda v: f"${v:.0f}$")
    s += courbe(PTS7, KX7, KY7)
    if cor:
        s += lab(-0.6, -1.0, "vert : vitesse constante (B, D)\\\\orange : vitesse qui varie (A, C)", "legG", "north west")
    return s + "\\end{tikzpicture}"


F7 = {"A": round(f_air7(5), -1), "B": M_PARA7 * G_T, "C": round(f_air7(27), -2), "D": M_PARA7 * G_T}
X7 = {"A": 0.0, "B": 2.2, "C": 4.4, "D": 6.6}


def ex7_forces():
    s = "\\begin{tikzpicture}\n"
    LP = M_PARA7 * G_T / ECH_F7
    legendes = {"A": "A ($t = 5$ s)\\\\$F < P$ :\\\\$v$ augmente", "B": "B\\\\$F = P$ :\\\\$v$ constante",
                "C": "C ($t = 27$ s)\\\\$F > P$ :\\\\$v$ diminue", "D": "D\\\\$F = P$ :\\\\$v$ constante"}
    for nom, x in X7.items():
        LF = F7[nom] / ECH_F7
        s += fl(x, 0, 0, -LP, "fP") + fl(x, 0, 0, LF, "fF", point=False) + pt(x, 0)
        s += lab(x - 0.1, 0, "G", "leg", "east")
        s += lab(x + 0.1, -LP + 0.25, "$\\vec{P}$", "legR") + lab(x + 0.1, LF - 0.2, "$\\vec{F}$", "legO")
        somme = F7[nom] - M_PARA7 * G_T
        if abs(somme) > 1:
            s += f"\\draw[fS] ({x + 0.55:.3f},0) -- ({x + 0.55:.3f},{somme / ECH_F7:.3f});\n"
            s += lab(x + 0.65, somme / ECH_F7 / 2, "$\\sum\\vec{F}$", "legP", "west")
        s += lab(x, -2.3, legendes[nom], "legN", "north")
    s += lab(-0.7, -3.65, f"$P = {M_PARA7 * G_T:.0f}$ N ; échelle : $1$ cm pour ${ECH_F7}$ N", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en7_parachute"] = ex7_graphe()
FIGURES["ex7_cor"] = ex7_graphe(cor=True)
FIGURES["ex7_cor2"] = ex7_forces()


# ====================================================================== exercice 8 : ascenseur
M_ASC8, ECH_F8 = 800, 3000               # kg ; N par cm
A8 = 1.0                                  # m/s² (0 → 2 m/s en 2 s)
T8 = [M_ASC8 * (G_T + A8), M_ASC8 * G_T, M_ASC8 * (G_T - A8)]
PTS8 = [(0, 0), (2, 2), (12, 2), (14, 0)]
KX8, KY8 = 0.45, 1.2


def milliers(x):
    return f"{x:,.0f}".replace(",", "\\,")


def ex8_graphe(cor=False):
    s = "\\begin{tikzpicture}\n"
    H = 2.5 * KY8
    if cor:
        for (t1, t2, nom), col in zip([(0, 2, "1"), (2, 12, "2"), (12, 14, "3")], ["otOrange!13", "green!12", "otOrange!13"]):
            s += bande(t1, t2, H, KX8, col) + lab((t1 + t2) / 2 * KX8, H + 0.05, nom, "leg", "south")
    s += graphe(14, 2.5, KX8, KY8, 2, 0.5, lambda t: f"${t:.0f}$", lambda v: f"${fr(v)}$")
    s += courbe(PTS8, KX8, KY8)
    if cor:
        s += lab(-0.6, -1.0, "1 : $v$ augmente ; 2 : $v$ constante ; 3 : $v$ diminue", "legG", "north west")
    return s + "\\end{tikzpicture}"


def cabine(x):
    return (f"\\filldraw[fill=otSky!15,draw=otInk!75,line width=0.6pt] ({x - 0.5:.2f},0) rectangle ({x + 0.5:.2f},1.0);\n"
            f"\\draw[otInk!35,line width=0.4pt] ({x:.2f},0.05) -- ({x:.2f},0.95);\n")


def ex8_forces():
    s = "\\begin{tikzpicture}\n"
    LP = M_ASC8 * G_T / ECH_F8
    ref = 1.0 + LP
    s += f"\\draw[rappel] (-0.9,{ref:.3f}) -- (5.5,{ref:.3f});\n" + lab(5.55, ref, "niveau\\\\$T = P$", "legG", "west")
    for k, (x, T) in enumerate(zip((0.0, 2.3, 4.6), T8)):
        LT = T / ECH_F8
        s += cabine(x) + f"\\draw[otInk!50,line width=0.5pt] ({x:.2f},1.0) -- ({x:.2f},{1.0 + LT + 0.35:.3f});\n"
        s += fl(x, 1.0, 0, LT, "fT") + fl(x, 0.5, 0, -LP, "fP")
        s += lab(x + 0.1, 1.0 + LT / 2, "$\\vec{T}$", "legV") + lab(x + 0.1, 0.5 - LP + 0.25, "$\\vec{P}$", "legR")
        s += lab(x, -2.3, f"phase {k + 1}\\\\$T = {milliers(T)}$ N", "legN", "north")
        if k != 1:
            sg = 1 if k == 0 else -1
            s += f"\\draw[dv] ({x - 0.72:.2f},{0.5 - 0.35 * sg:.2f}) -- ({x - 0.72:.2f},{0.5 + 0.35 * sg:.2f});\n"
            s += lab(x - 0.8, 0.5, "$\\Delta\\vec{v}$", "legC", "east")
    s += lab(-1.6, -3.2, f"$P = {milliers(M_ASC8 * G_T)}$ N ; échelle : $1$ cm pour ${milliers(ECH_F8)}$ N", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en8_ascenseur"] = ex8_graphe()
FIGURES["ex8_cor"] = ex8_graphe(cor=True)
FIGURES["ex8_cor2"] = ex8_forces()


# ====================================================================== exercice 9 : Δv avec Python
DT9 = 0.040
Y9 = [0, 3.20, 7.97, 14.31, 22.22, 31.70]     # cm, axe vers le bas
V9 = [(Y9[i + 1] - Y9[i]) / 100 / DT9 for i in range(5)]
M_BALLE9, ECH_F9, ECH_DV9 = 0.050, 0.25, 0.2  # kg ; N par cm ; (m/s) par cm
KX9, KY9 = 30.0, 1.2


def ex9_enonce():
    s = "\\begin{tikzpicture}\n" + regle(-1.1, 40, 10, 10) + lab(-1.1, 0.15, "cm", "legG", "south")
    s += "\\draw[otInk!70,line width=0.7pt,-{Stealth[length=2mm]}] (1.3,0) -- (1.3,-1.0);\n" + lab(1.4, -0.5, "axe $y$\\\\vers le bas", "leg", "west")
    for i, y in enumerate(Y9):
        s += pt(0, -y / 10)
        s += lab(0.12, -y / 10, f"M$_{i}$", "leg", "west") if i % 2 == 0 else lab(-0.12, -y / 10, f"M$_{i}$", "leg", "east")
    s += lab(0.9, -1.8, "positions\\\\toutes les $40$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex9_graphe():
    s = "\\begin{tikzpicture}\n"
    s += graphe(0.2, 2.5, KX9, KY9, 0.04, 0.5, lambda t: f"${fr(t, 2)}$", lambda v: f"${fr(v)}$")
    pts = [(DT9 * i, V9[i]) for i in range(5)]
    for i in range(4):
        (t1, v1), (t2, v2) = pts[i], pts[i + 1]
        s += f"\\draw[rappel] ({t1 * KX9:.3f},{v1 * KY9:.3f}) -- ({t2 * KX9:.3f},{v1 * KY9:.3f});\n"
        s += f"\\draw[dv] ({t2 * KX9:.3f},{v1 * KY9:.3f}) -- ({t2 * KX9:.3f},{v2 * KY9:.3f});\n"
    for t, v in pts:
        s += pt(t * KX9, v * KY9, "otNavy")
    s += lab(-0.6, -1.0, "en cyan : $\\Delta v = 0{,}39$ m/s à chaque pas de $40$ ms", "legC", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en9_chute"] = ex9_enonce()
FIGURES["ex9_cor"] = ex9_graphe()
FIGURES["ex9_cor2"] = p_et_dv(M_BALLE9, 0.39, ECH_F9, ECH_DV9, "balle ($50$ g)", "$\\Delta\\vec{v}$ : $0{,}39$ m/s")


# ====================================================================== exercice 10 : voiture dans un rond-point (vue de dessus)
R10, CORDE10, DT10 = 20.0, 10.0, 1.0      # m ; m ; s
K10, ECH_V10 = 5.0, 4.0                    # m par cm ; (m/s) par cm
M_VOIT10, ECH_F10 = 1200, 3000             # kg ; N par cm
TH10 = degrees(2 * asin(CORDE10 / 2 / R10))
ALPHA10 = [-150 + TH10 * i for i in range(6)]
PT10 = [(R10 / K10 * cos(radians(a)), R10 / K10 * sin(radians(a))) for a in ALPHA10]
V10 = CORDE10 / DT10
DV10 = 2 * V10 * sin(radians(TH10) / 2)
S10 = M_VOIT10 * DV10 / DT10


def dir_corde(i):
    (x1, y1), (x2, y2) = PT10[i], PT10[i + 1]
    L = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return (x2 - x1) / L, (y2 - y1) / L


def rondpoint(clip_haut=0.8):
    r = R10 / K10
    return (f"\\begin{{scope}}\n\\clip (-4.3,-4.8) rectangle (4.4,{clip_haut:.2f});\n"
            "\\filldraw[fill=green!10,draw=green!40!black,line width=0.5pt] (0,0) circle (3.0);\n"
            f"\\draw[traj] (0,0) circle ({r:.3f});\n\\end{{scope}}\n" + pt(0, 0) + lab(0.1, 0.08, "O", "leg", "south west"))


def points10(n, sens):
    s = ""
    for i, (a, (x, y)) in enumerate(zip(ALPHA10[:n], PT10[:n])):
        ux, uy = u(a)
        d = 0.36 * sens.get(i, 1)
        s += pt(x, y) + lab(x + d * ux, y + d * uy, f"M$_{i}$", "leg", "center")
    return s


def ex10_enonce():
    s = "\\begin{tikzpicture}\n" + rondpoint() + points10(6, {})
    x2, y2 = PT10[2]
    s += f"\\draw[otInk!50,line width=0.5pt] (0,0) -- ({x2:.3f},{y2:.3f});\n" + lab(x2 / 2 + 0.1, y2 / 2, f"$R = {R10:.0f}$ m", "leg", "west")
    s += lab(-1.4, 0.4, "îlot central", "legV", "center")
    s += lab(-4.4, -4.6, "positions toutes les $1{,}0$ s", "legG", "west")
    return s + "\\end{tikzpicture}"


def ex10_corrige():
    s = "\\begin{tikzpicture}\n" + rondpoint() + points10(6, {3: -1})
    bx, by = PT10[2]
    L = V10 / ECH_V10
    (ax, ay), (cx, cy) = dir_corde(1), dir_corde(2)
    s += f"\\draw[copieV] ({bx:.3f},{by:.3f}) -- ({bx + L * ax:.3f},{by + L * ay:.3f});\n"
    s += f"\\draw[vit] ({bx:.3f},{by:.3f}) -- ({bx + L * cx:.3f},{by + L * cy:.3f});\n"
    s += f"\\draw[dv] ({bx + L * ax:.3f},{by + L * ay:.3f}) -- ({bx + L * cx:.3f},{by + L * cy:.3f});\n"
    s += lab(bx + L * cx + 0.1, by + L * cy, "$\\vec{v}_2$", "leg", "west")
    s += lab(bx + L * ax + 0.1, by + L * ay, "$\\vec{v}_1$ reporté", "legG", "west")
    s += lab(bx + L * (ax + cx) / 2 + 0.15, by + L * (ay + cy) / 2, "$\\Delta\\vec{v}$", "legC", "west")
    LS = S10 / ECH_F10
    nx, ny = -bx / sqrt(bx * bx + by * by), -by / sqrt(bx * bx + by * by)
    s += f"\\draw[fS] ({bx:.3f},{by:.3f}) -- ({bx + LS * nx:.3f},{by + LS * ny:.3f});\n" + pt(bx, by)
    s += lab(bx + 0.2, by + LS * ny * 0.7, "$\\sum\\vec{F}$", "legP", "west")
    s += lab(-4.2, -5.15, f"$1$ cm pour ${fr(ECH_V10)}$ m/s ; $1$ cm pour ${milliers(ECH_F10)}$ N", "legG", "west")
    return s + "\\end{tikzpicture}"


def ex10_verglas():
    s = "\\begin{tikzpicture}\n" + rondpoint() + points10(3, {})
    bx, by = PT10[2]
    tx, ty = u(ALPHA10[2] + 90)
    pas = V10 * DT10 / K10
    s += f"\\draw[otInk!60,line width=0.6pt] ({bx:.3f},{by:.3f}) -- ({bx + 2.2 * pas * tx:.3f},{by + 2.2 * pas * ty:.3f});\n"
    for k in (1, 2):
        s += pt(bx + k * pas * tx, by + k * pas * ty, "otOrange!85!black")
        s += lab(bx + k * pas * tx, by + k * pas * ty - 0.12, f"à $t + {k}$ s", "legO", "north")
    s += lab(-0.2, -1.3, "sur le verglas :\\\\$\\sum\\vec{F} = \\vec{0}$,\\\\la voiture part\\\\en ligne droite", "legP", "center")
    return s + "\\end{tikzpicture}"


FIGURES["en10_rondpoint"] = ex10_enonce()
FIGURES["ex10_cor"] = ex10_corrige()
FIGURES["ex10_cor2"] = ex10_verglas()


# ====================================================================== exercice 11 : balle lancée sur la Lune
DT11, VX11, VY11, G_L11 = 0.50, 2.0, 3.0, 1.6     # s ; m/s ; m/s ; N/kg
M_BALLE11, ECH_F11, K_V11 = 0.20, 0.2, 0.5          # kg ; N par cm ; (m/s) par cm
POS11 = [(round(VX11 * DT11 * i, 2), round(VY11 * DT11 * i - 0.5 * G_L11 * (DT11 * i) ** 2, 2)) for i in range(7)]
V11 = [(round((POS11[i + 1][0] - POS11[i][0]) / DT11, 2), round((POS11[i + 1][1] - POS11[i][1]) / DT11, 2)) for i in range(6)]
Y_SOL11 = -1.5


def ex11_scene(forces=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otInk!10] (-1.0,{Y_SOL11:.2f}) rectangle (6.6,{Y_SOL11 - 0.25:.2f});\n\\draw[otInk!60,line width=0.7pt] (-1.0,{Y_SOL11:.2f}) -- (6.6,{Y_SOL11:.2f});\n"
    s += bonhomme(-0.45, Y_SOL11, "otNavy", 1.8)
    s += f"\\draw[otNavy,line width=1.0pt] (-0.45,{Y_SOL11 + 1.12:.2f}) -- (-0.05,0.0);\n"
    P_ = list(POS11)
    s += "\\draw[traj] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in P_) + "};\n"
    for x, y in P_:
        s += pt(x, y)
    s += etiquettes(P_, nomsM(7), sauf=(0, 4) if forces else (0,)) + lab(0.1, -0.08, "M$_0$", "leg", "north west")
    if forces:
        s += lab(P_[4][0], P_[4][1] + 0.12, "M$_4$", "leg", "south")
    if forces:
        bx, by = P_[4]
        L = M_BALLE11 * G_L11 / ECH_F11
        s += f"\\draw[fP] ({bx:.3f},{by:.3f}) -- ({bx:.3f},{by - L:.3f});\n" + pt(bx, by)
        s += lab(bx, by - L - 0.1, f"$\\vec{{P}}_{{\\mathrm{{L}}}}$ : ${fr(M_BALLE11 * G_L11, 2)}$ N", "legR", "north")
        s += lab(6.5, -1.85, f"échelle : $1$ cm pour ${fr(ECH_F11)}$ N", "legG", "north east")
    else:
        s += lab(6.5, -1.85, "positions toutes les $0{,}50$ s ; $1$ cm pour $1$ m", "legG", "north east")
    return s + "\\end{tikzpicture}"


def doi_balle():
    s = "\\begin{tikzpicture}\n"
    s += "\\node[systeme] (b) at (0,0) {balle};\n\\node[objet] (l) at (4.0,0) {Lune};\n"
    s += "\\draw[interD] (b) -- (l);\n" + lab(2.0, 0.12, "à distance", "legG", "south")
    s += lab(0, -0.65, "après le lancer : plus de contact avec la main ;\\\\pas d’air sur la Lune", "legG", "north")
    return s + "\\end{tikzpicture}"


def ex11_construction():
    s = "\\begin{tikzpicture}\n"
    s += construction(0, 0, V11[3], V11[4], K_V11, "M$_4$", "$\\vec{v}_3$", "$\\vec{v}_4$")
    s += lab(-0.6, -1.65, f"$1$ cm pour ${fr(K_V11)}$ m/s ; $\\Delta\\vec{{v}}$ : $0{{,}}80$ m/s, vertical, vers le bas", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en11_lune"] = ex11_scene()
FIGURES["ex11_cor"] = doi_balle()
FIGURES["ex11_cor2"] = ex11_construction()
FIGURES["ex11_cor3"] = ex11_scene(forces=True)


# ====================================================================== exercice 12 : voiture sur l’autoroute
M_VOIT12, F_FROT12, F_DEP12 = 1300, 650, 1950      # kg ; N ; N (force motrice pendant le dépassement)
ECH_FV12, ECH_FH12, ECH_DV12, ECH_FD12, ECH_DVD12 = 5000, 250, 0.25, 500, 0.5   # N/cm ; N/cm ; (m/s)/cm ; N/cm ; (m/s)/cm
DV12 = F_FROT12 * 1.0 / M_VOIT12
DV12B = (F_DEP12 - F_FROT12) * 1.0 / M_VOIT12


def panneau(x, y):
    return (f"\\draw[otInk!60,line width=0.8pt] ({x:.2f},{y - 0.05:.2f}) -- ({x:.2f},{y - 1.0:.2f});\n"
            f"\\filldraw[fill=white,draw=red!75!black,line width=1.6pt] ({x:.2f},{y + 0.25:.2f}) circle (0.3);\n"
            + lab(x, y + 0.25, "$130$", "leg", "center"))


def ex12_enonce():
    s = "\\begin{tikzpicture}\n" + sol(-1.6, 4.6, 0, hachures=False) + voiture(0.4, 0, 1.3)
    s += "\\draw[vit] (2.1,0.65) -- (3.4,0.65);\n" + lab(2.75, 0.7, "$\\vec{v}$", "leg", "south")
    s += panneau(4.1, 1.0)
    s += lab(-1.5, -0.12, "autoroute rectiligne et horizontale", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex12_forces():
    s = "\\begin{tikzpicture}\n" + sol(-1.8, 2.0, 0, hachures=False) + voiture(0, 0, 1.3)
    LP = M_VOIT12 * G_T / ECH_FV12
    s += fl(0, 0.52, 0, -LP, "fP") + fl(0, 0, 0, LP, "fR")
    s += lab(0.1, 0.52 - LP + 0.25, "$\\vec{P}$", "legR") + lab(0.1, LP - 0.2, "$\\vec{R}$", "legB")
    s += lab(2.2, 1.2, "forces verticales\\\\$1$ cm pour $5\\,000$ N", "legN", "west")
    y0 = -3.0
    LH = F_FROT12 / ECH_FH12
    s += fl(0, y0, LH, 0, "fM", point=False) + fl(0, y0, -LH, 0, "fF", point=False) + pt(0, y0)
    s += lab(0, y0 - 0.12, "G", "leg", "north")
    s += lab(LH - 0.1, y0 + 0.12, "$\\vec{F}$ (motrice)", "legM", "south east") + lab(-LH + 0.1, y0 + 0.12, "$\\vec{f}$ (air, sol)", "legO", "south west")
    s += lab(-2.6, y0 - 0.5, "forces horizontales (modèle du point G)\\\\$1$ cm pour $250$ N", "legN", "north west")
    return s + "\\end{tikzpicture}"


def ex12_pied_leve():
    s = "\\begin{tikzpicture}\n"
    Lf = F_FROT12 / ECH_FH12
    s += "\\draw[vit] (0,0) -- (2.2,0);\n" + lab(1.1, 0.08, "$\\vec{v}$ (hors échelle)", "leg", "south")
    s += fl(0, 0, -Lf, 0, "fF", point=False) + pt(0, 0) + lab(-Lf / 2, 0.08, "$\\vec{f}$ : $650$ N", "legO", "south")
    s += lab(0, -0.12, "G", "leg", "north")
    LD = DV12 / ECH_DV12
    s += f"\\draw[dv] (0,-1.2) -- ({-LD:.3f},-1.2);\n" + pt(0, -1.2, "cyan!50!black")
    s += lab(0.12, -1.2, f"$\\Delta\\vec{{v}}$ en $1$ s : ${fr(DV12, 2)}$ m/s", "legC", "west")
    s += lab(-2.8, -1.75, "$\\sum\\vec{F} = \\vec{f}$ : opposée à $\\vec{v}$, la voiture ralentit", "legP", "north west")
    s += lab(-2.8, -2.25, "$1$ cm pour $250$ N ; $1$ cm pour $0{,}25$ m/s", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex12_depassement():
    s = "\\begin{tikzpicture}\n"
    LF, Lf, LS = F_DEP12 / ECH_FD12, F_FROT12 / ECH_FD12, (F_DEP12 - F_FROT12) / ECH_FD12
    s += fl(0, 0, LF, 0, "fM", point=False) + fl(0, 0, -Lf, 0, "fF", point=False) + pt(0, 0)
    s += lab(LF / 2, 0.08, "$\\vec{F}$ : $1\\,950$ N", "legM", "south") + lab(-Lf / 2, 0.08, "$\\vec{f}$", "legO", "south")
    s += lab(0, -0.12, "G", "leg", "north")
    s += f"\\draw[fS] (0,-1.0) -- ({LS:.3f},-1.0);\n" + lab(LS + 0.12, -1.0, "$\\sum\\vec{F}$ : $1\\,300$ N", "legP", "west")
    LD = DV12B / ECH_DVD12
    s += f"\\draw[dv] (0,-1.8) -- ({LD:.3f},-1.8);\n" + lab(LD + 0.12, -1.8, f"$\\Delta\\vec{{v}}$ en $1$ s : ${fr(DV12B)}$ m/s", "legC", "west")
    s += lab(-1.4, -2.35, "$1$ cm pour $500$ N ; $1$ cm pour $0{,}5$ m/s", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en12_autoroute"] = ex12_enonce()
FIGURES["ex12_cor"] = ex12_forces()
FIGURES["ex12_cor2"] = ex12_pied_leve()
FIGURES["ex12_cor3"] = ex12_depassement()


# ====================================================================== schémas supplémentaires des corrigés (consigne du 23/11)
DT_FREIN1, ECH_DV1 = 0.10, 0.5           # s ; (m/s) par cm
DV_FREIN1 = F_FREIN1 * DT_FREIN1 / M_VOIT1


def ex1_freinage():
    s = "\\begin{tikzpicture}\n"
    Lf = F_FREIN1 / ECH_VOIT1
    s += "\\draw[vit] (0,0) -- (1.6,0);\n" + lab(0.8, 0.08, "$\\vec{v}$", "leg", "south")
    s += fl(0, 0, -Lf, 0, "fF", point=False) + pt(0, 0) + lab(-Lf / 2, 0.08, "$\\sum\\vec{F} = \\vec{f}$", "legO", "south")
    s += lab(0, -0.12, "G", "leg", "north")
    LD = DV_FREIN1 / ECH_DV1
    s += f"\\draw[dv] (0,-1.0) -- ({-LD:.3f},-1.0);\n" + pt(0, -1.0, "cyan!50!black")
    s += lab(0.12, -1.0, f"$\\Delta\\vec{{v}}$ en ${fr(DT_FREIN1, 2)}$ s : ${fr(DV_FREIN1, 2)}$ m/s", "legC", "west")
    s += lab(-1.6, -1.5, "$\\Delta\\vec{v}$ opposé à $\\vec{v}$ : la voiture ralentit", "legP", "north west")
    s += lab(-1.6, -2.0, "$1$ cm pour $5\\,000$ N ; $1$ cm pour $0{,}5$ m/s", "legG", "north west")
    return s + "\\end{tikzpicture}"


def fr_min(x):
    for nd in (1, 2, 3):
        if abs(round(x, nd) - x) < 1e-9:
            return fr(x, nd)
    return fr(x, 3)


def deplacements(pts, k, noms, legende):
    """Un rang par déplacement M_i → M_(i+1), avec ses composantes Δx et Δy (k : m par cm)."""
    s = "\\begin{tikzpicture}\n"
    y = 0.0
    for j in range(len(pts) - 1):
        dx, dy = pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]
        X, Y = dx / k, dy / k
        if j:
            y -= 1.15 + max(0.0, Y)
        s += f"\\draw[rappel] (0,{y:.3f}) -- ({X:.3f},{y:.3f}) -- ({X:.3f},{y + Y:.3f});\n"
        s += f"\\draw[dep] (0,{y:.3f}) -- ({X:.3f},{y + Y:.3f});\n" + pt(0, y)
        s += lab(-0.1, y, noms[j], "leg", "east")
        s += lab(X, y + Y + (0.1 if Y >= 0 else -0.1), noms[j + 1], "leg", "south" if Y >= 0 else "north")
        s += lab(X / 2, y + (-0.08 if Y >= 0 else 0.08), f"$\\Delta x = {fr_min(dx)}$ m", "legG", "north" if Y >= 0 else "south")
        s += lab(X + 0.12, y + Y / 2, f"$\\Delta y = {fr_min(dy)}$ m", "legG", "west")
        y = y + min(0.0, Y)
    s += lab(-0.9, y - 0.75, legende, "legN", "north west")
    return s + "\\end{tikzpicture}"


def ex8_pas(phase):
    """Zoom sur une phase du graphique v(t) de l’ascenseur : marches de 0,50 s et Δv de 0,50 m/s."""
    t0 = 0 if phase == 1 else 12
    kx, ky = 2.0, 1.5
    s = "\\begin{tikzpicture}\n"
    s += graphe(2, 2.5, kx, ky, 0.5, 0.5, lambda t: f"${fr(t + t0, 1)}$", lambda v: f"${fr(v)}$")
    v = (lambda t: 1.0 * t) if phase == 1 else (lambda t: 2.0 - 1.0 * t)
    s += courbe([(0, v(0)), (2, v(2))], kx, ky)
    for i in range(4):
        t1, t2 = 0.5 * i, 0.5 * (i + 1)
        s += f"\\draw[rappel] ({t1 * kx:.3f},{v(t1) * ky:.3f}) -- ({t2 * kx:.3f},{v(t1) * ky:.3f});\n"
        s += f"\\draw[dv] ({t2 * kx:.3f},{v(t1) * ky:.3f}) -- ({t2 * kx:.3f},{v(t2) * ky:.3f});\n"
    if phase == 1:
        s += lab(-0.6, -1.0, "phase 1 : $+0{,}50$ m/s toutes les $0{,}50$ s ($\\Delta\\vec{v}$ vers le haut)", "legC", "north west")
    else:
        s += lab(-0.6, -1.0, "phase 3 : $-0{,}50$ m/s toutes les $0{,}50$ s ($\\Delta\\vec{v}$ vers le bas)", "legC", "north west")
    return s + "\\end{tikzpicture}"


ECH_V10B = 8.0                              # (m/s) par cm pour les vecteurs vitesse de la question 2


def ex10_vitesses():
    s = "\\begin{tikzpicture}\n" + rondpoint() + points10(6, {})
    L = V10 / ECH_V10B
    for i in range(5):
        (x, y), (cx, cy) = PT10[i], dir_corde(i)
        s += f"\\draw[vit] ({x:.3f},{y:.3f}) -- ({x + L * cx:.3f},{y + L * cy:.3f});\n"
    s += lab(0, -1.3, "cinq vecteurs\\\\vitesse de même\\\\norme, $10$ m/s,\\\\de directions\\\\différentes", "leg", "center")
    s += lab(-4.2, -5.15, f"$1$ cm pour ${fr(ECH_V10B)}$ m/s", "legG", "west")
    return s + "\\end{tikzpicture}"


FIGURES["ex1_cor2"] = ex1_freinage()
FIGURES["ex5_cor2"] = deplacements(POS5[2:5], 0.1, ["M$_2$", "M$_3$", "M$_4$"],
                                   "$\\vec{v}_2$ : $(1{,}5 \\,;\\, 1{,}55)$ m/s ; $\\vec{v}_3$ : $(1{,}5 \\,;\\, 0{,}57)$ m/s\\\\échelle : $1$ cm pour $0{,}1$ m")
FIGURES["ex8_cor3"] = ex8_pas(1)
FIGURES["ex8_cor4"] = ex8_pas(3)
FIGURES["ex10_cor3"] = ex10_vitesses()
FIGURES["ex11_cor4"] = deplacements(POS11[3:6], 0.25, ["M$_3$", "M$_4$", "M$_5$"],
                                    "$\\vec{v}_3$ : $(2{,}0 \\,;\\, 0{,}2)$ m/s ; $\\vec{v}_4$ : $(2{,}0 \\,;\\, -0{,}6)$ m/s\\\\échelle : $1$ cm pour $0{,}25$ m")
