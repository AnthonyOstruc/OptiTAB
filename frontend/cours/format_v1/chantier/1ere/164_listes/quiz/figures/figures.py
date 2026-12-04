# -*- coding: utf-8 -*-
r"""Figures du quiz « Notion de liste » (mathématiques Première, notion 164).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : cases caseL/caseV, police Fira Mono, indices idx/idxV) + styles du quiz.
Toutes les valeurs sont calculées ici par du vrai Python, avec les mêmes instructions que les programmes des
questions (relues par verif_quiz.py via POINTS). Énoncés sans réponse et sans vert ; corrigés en vert ; aucun texte
sur un trait. Balle : hauteur en fonction du temps = arcs de paraboles exacts (g = 981 cm/s², durée ∝ √h).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig164_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  caseO/.style={draw=otOrange!85!black,fill=white,line width=0.9pt,dash pattern=on 2.5pt off 1.8pt},
  caseG/.style={draw=otMuted!60,fill=otMuted!6,line width=0.6pt,dash pattern=on 2pt off 1.5pt},
  valO/.style={font=\otMono\fontsize{10}{12}\selectfont,text=otOrange!85!black},
  valG/.style={font=\otMono\fontsize{10}{12}\selectfont,text=otMuted},
  valS/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk},
  valP/.style={font=\otMono\fontsize{8.5}{10}\selectfont,text=otInk},
  valPV/.style={font=\otMono\fontsize{8.5}{10}\selectfont,text=otGreenDark},
  valSV/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otGreenDark},
  idxO/.style={font=\otMono\fontsize{9}{10}\selectfont,text=otOrange!85!black},
  leg/.style={font=\otRegular\fontsize{9}{11}\selectfont,text=otInk,inner sep=1.3pt},
  legG/.style={leg,text=otMuted},
  legO/.style={leg,text=otOrange!85!black},
  legN/.style={leg,text=otNavy},
  petitG/.style={font=\otRegular\fontsize{8}{9}\selectfont,text=otMuted,inner sep=1pt},
  flN/.style={otNavy!70,line width=0.7pt,-{Stealth[length=2mm]}},
  flV/.style={otGreenDark,line width=0.8pt,-{Stealth[length=2mm]}},
  flO/.style={otOrange!85!black,line width=0.8pt,-{Stealth[length=2mm]}},
  regle/.style={otRule,line width=0.6pt},
  crb/.style={otNavy,line width=1.1pt},
  secO/.style={otOrange!85!black,line width=1pt},
  tgV/.style={otGreenDark,line width=1.05pt},
  guideG/.style={otMuted,line width=0.55pt,dash pattern=on 2pt off 1.6pt},
  seuilO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 5pt off 3pt},
  ligneV/.style={draw=otGreenDark,fill=otGreen!14,line width=0.9pt,rounded corners=2pt},
}
"""
FIGURES = {}
POINTS = {}


# ====================================================================== outils
def f(v):
    s = f"{v:.4f}"
    return "0.0000" if s == "-0.0000" else s


def fr(v, nd=4):
    """Écriture française : 0.35 → 0{,}35 ; -4 → -4."""
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def py(v):
    """Valeur telle qu'on l'écrit dans une case : 160.0 → 160 ; 102.4 → 102.4."""
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return s


def tikz(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def code(t):
    return "{\\otMono " + t + "}"


CASE = {"L": ("caseL", "val"), "V": ("caseV", "valV"), "O": ("caseO", "valO"), "G": ("caseG", "valG"),
        "S": ("caseL", "valS"), "SV": ("caseV", "valSV"), "P": ("caseL", "valP"), "PV": ("caseV", "valPV")}


def cases(vals, x0=0.0, y0=0.0, w=0.8, h=0.62, st=None, defaut="L"):
    """Cases contiguës ; vals = textes TeX ; st = {indice: 'V' | 'O' | 'G' | 'S' | 'SV'}."""
    st = st or {}
    s = ""
    for i, v in enumerate(vals):
        c, t = CASE[st.get(i, defaut)]
        x = x0 + i * w
        s += f"\\draw[{c}] ({f(x)},{f(y0)}) rectangle ({f(x + w)},{f(y0 + h)});\n"
        s += f"\\node[{t}] at ({f(x + w / 2)},{f(y0 + h / 2)}) {{{v}}};\n"
    return s


def rangee(textes, x0=0.0, y=0.0, w=0.8, st=None, defaut="idx", ancre="center"):
    """Une rangée de textes centrés sur les colonnes (indices, rangs…) ; st = {colonne: style}."""
    st = st or {}
    return "".join(f"\\node[{st.get(i, defaut)}, anchor={ancre}] at ({f(x0 + (i + 0.5) * w)},{f(y)}) {{{t}}};\n"
                   for i, t in enumerate(textes))


def gauche(y, texte, style="lib", x=-0.12):
    return f"\\node[{style}, anchor=east] at ({f(x)},{f(y)}) {{{texte}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(f"\\node[{sty},anchor=north west,align=left] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, sty) in enumerate(lignes))


def accolade(x1, x2, y, haut=False):
    m = "" if haut else ", mirror"
    return (f"\\draw[decorate, decoration={{brace{m}, amplitude=5pt}}, otGreenDark, line width=0.8pt] "
            f"({f(x1)},{f(y)}) -- ({f(x2)},{f(y)});\n")


# ====================================================================== quiz 1 : éléments et indices
def a1_corrige():
    L = [8, 3, 8, 5]
    w = 0.85
    s = cases([str(v) for v in L], w=w, st={0: "V", 2: "V"})
    s += rangee([str(i) for i in range(len(L))], y=0.92, w=w)
    s += gauche(0.92, "indice")
    s += accolade(0.04, len(L) * w - 0.04, -0.12)
    s += notes(-0.1, -0.5, [(code("len([8, 3, 8, 5])") + r" vaut $4$", "legendeV"),
                            (r"les deux $8$ occupent deux places :", "legG"),
                            (r"les indices $0$ et $2$", "legG")])
    POINTS["a1"] = len(L)
    return tikz(s)


S_A2 = [21, 34, 18, 27, 40, 25]


def a2_corrige():
    S = S_A2
    w, n = 0.72, len(S_A2)
    s = cases([str(v) for v in S], w=w, st={2: "V", 4: "V"})
    s += rangee([str(i) for i in range(n)], y=0.92, w=w, st={2: "idxV"})
    s += rangee([str(i - n) for i in range(n)], y=-0.32, w=w, st={4: "idxV"}, defaut="idxn")
    s += gauche(0.92, "indice") + gauche(0.31, "S =", "nomvar") + gauche(-0.32, "indice négatif")
    s += notes(-2.3, -0.75, [(code("S[2] + S[-2]") + r" $= 18 + 40 = 58$", "legendeV")])
    POINTS["a2"] = (S[2], S[-2], S[2] + S[-2])
    return tikz(s)


V_A3 = [6, 2, 9, 4, 7]


def a3_corrige():
    V = V_A3
    w, n = 0.75, len(V_A3)
    s = cases([str(v) for v in V] + ["?"], w=w, st={1: "V", 3: "V", 4: "V", 5: "O"})
    s += rangee([str(i) for i in range(n + 1)], y=0.92, w=w, st={1: "idxV", 3: "idxV", 4: "idxV", 5: "idxO"})
    s += rangee([str(i - n) for i in range(n)], y=-0.32, w=w, st={4: "idxV"}, defaut="idxn")
    s += gauche(0.92, "indice") + gauche(0.31, "V =", "nomvar") + gauche(-0.32, "indice négatif")
    s += notes(-2.3, -0.75, [(code("V[1]") + r" $= 2$ ; " + code("V[-1]") + r" $= 7$", "legendeV"),
                             (code("V[len(V) - 2]") + " $=$ " + code("V[3]") + r" $= 4$", "legendeV"),
                             (code("V[5]") + r" : indice hors de la liste", "legO")])
    POINTS["a3"] = (V[1], V[-1], V[len(V) - 2])
    return tikz(s)


def a4_corrige():
    L = [6, 3, 9, 3, 1]
    etats = [(code("L ="), list(L), {1: "O"}, "")]
    L.remove(3)
    etats.append((code("L.remove(3)"), list(L), {1: "O"}, ""))
    x = L.pop(1)
    etats.append((code("x = L.pop(1)"), list(L), {}, code(f"x = {x}")))
    L[0] = x
    etats.append((code("L[0] = x"), list(L), {0: "V"}, ""))
    w, dy = 0.66, 1.18
    s = ""
    for r, (lib, etat, st, droite) in enumerate(etats):
        y = -r * dy
        s += cases([str(v) for v in etat], y0=y, w=w, st=st)
        s += rangee([str(i) for i in range(len(etat))], y=y + 0.84, w=w, defaut="idxn")
        s += gauche(y + 0.31, lib, "code")
        if droite:
            s += f"\\node[legN, anchor=west] at ({f(len(etat) * w + 0.25)},{f(y + 0.31)}) {{{droite}}};\n"
    y = -(len(etats) - 1) * dy - 0.25
    s += notes(-2.45, y, [(r"en orange : l'élément supprimé", "legO"),
                          (r"à la ligne suivante", "legO"),
                          (r"affichage : " + code("[9, 3, 1]"), "legendeV")])
    POINTS["a4"] = list(L)
    return tikz(s)


W_A5 = [3 * n + 1 for n in range(1, 9)]


def a5_corrige():
    w_, w = W_A5, 0.68
    n = len(w_)
    s = cases([str(v) for v in w_], w=w, st={5: "V", 7: "V"})
    s += rangee([str(i) for i in range(n)], y=0.92, w=w, st={5: "idxV", 7: "idxV"})
    s += rangee([f"$w_{{{i + 1}}}$" for i in range(n)], y=-0.34, w=w, st={5: "legendeV", 7: "legendeV"}, defaut="legG")
    s += gauche(0.92, "indice") + gauche(0.31, "w =", "nomvar") + gauche(-0.34, "terme")
    s += notes(-1.25, -0.8, [(code("w[5]") + r" $= w_6 = 19$ ; " + code("w[-1]") + r" $= w_8 = 25$", "legendeV"),
                             (code("w[n - 1]") + r" est le terme $w_n$ (décalage d'un rang)", "legG"),
                             (code("w[8]") + r" n'existe pas : indices de $0$ à $7$", "legO")])
    POINTS["a5"] = (w_[0], w_[5], w_[-1], n)
    return tikz(s)


# ====================================================================== quiz 2 : générer et parcourir
def b1_corrige():
    K = list(range(1, 5))
    R = [3 * k for k in range(1, 5)]
    w = 0.85
    s = cases([str(k) for k in K] + ["5"], y0=1.3, w=w, st={4: "G"})
    s += cases([str(v) for v in R], y0=0.0, w=w, defaut="V")
    for i in range(len(K)):
        s += f"\\draw[flN] ({f((i + 0.5) * w)},1.24) -- ({f((i + 0.5) * w)},0.68);\n"
    s += f"\\node[petitG, anchor=north] at ({f(4.5 * w)},1.24) {{exclu}};\n"
    s += gauche(1.61, code("k"), "code") + gauche(0.31, code("3 * k"), "code")
    s += notes(-1.2, -0.25, [(code("range(1, 5)") + r" : $k = 1$, $2$, $3$, $4$", "legG"),
                             (r"liste obtenue : " + code("[3, 6, 9, 12]"), "legendeV")])
    POINTS["b1"] = R
    return tikz(s)


def b2_corrige():
    v = [100]
    for k in range(4):
        v.append(v[-1] / 2 + 10)
    w, g = 0.85, 0.5
    s = ""
    for i, val in enumerate(v):
        x = i * (w + g)
        st = "V" if i == len(v) - 1 else "L"
        s += cases([py(val)], x0=x, w=w, st={0: st})
        s += f"\\node[{'idxV' if st == 'V' else 'idx'}, anchor=south] at ({f(x + w / 2)},0.72) {{v[{i}]}};\n"
        if i < len(v) - 1:
            s += f"\\draw[flN] ({f(x + w + 0.08)},0.31) -- ({f(x + w + g - 0.08)},0.31);\n"
    s += notes(-0.1, -0.2, [(r"chaque flèche : un " + code("append"), "legG"),
                            (r"de " + code("v[-1] / 2 + 10"), "legG"),
                            (r"$4$ ajouts : $5$ éléments ; " + code("v[-1]") + r" $= 25$", "legendeV")])
    POINTS["b2"] = v
    return tikz(s)


N_B3 = [7, 12, 5, 20, 9, 16]


def b3_corrige():
    N, w = N_B3, 0.8
    garde = [x > 8 for x in N]
    s = cases([str(x) for x in N], y0=1.3, w=w, st={i: ("L" if g else "G") for i, g in enumerate(garde)})
    for i, (x, g) in enumerate(zip(N, garde)):
        xc = (i + 0.5) * w
        if g:
            s += f"\\draw[flN] ({f(xc)},1.24) -- ({f(xc)},0.68);\n"
            s += cases([str(x - 5)], x0=i * w, y0=0.0, w=w, st={0: "V"})
        else:
            s += f"\\node[petitG, anchor=north] at ({f(xc)},1.24) {{écarté}};\n"
    s += gauche(1.61, "N =", "nomvar") + gauche(0.98, code("x > 8") + " ?", "legG") + gauche(0.31, code("x - 5"), "code")
    res = [x - 5 for x in N if x > 8]
    s += notes(-1.25, -0.25, [(r"liste obtenue : " + code("[7, 15, 4, 11]"), "legendeV")])
    POINTS["b3"] = res
    return tikz(s)


L_B4 = [7, 4, 9, 2, 5]


def b4_corrige():
    L, w = L_B4, 0.8
    imin, suivi = 0, []
    for i in range(len(L)):
        if L[i] < L[imin]:
            imin = i
        suivi.append(imin)
    s = cases([str(x) for x in L], w=w, st={imin: "V"})
    s += rangee([str(i) for i in range(len(L))], y=0.92, w=w)
    chg = {i: "valV" for i in range(len(L)) if i > 0 and suivi[i] != suivi[i - 1]}
    s += rangee([str(m) for m in suivi], y=-0.42, w=w, st=chg, defaut="val")
    s += gauche(0.92, code("i"), "code") + gauche(0.31, "L =", "nomvar") + gauche(-0.42, code("imin"), "code")
    s += notes(-1.25, -0.85, [(code("imin") + r" après chaque tour ; en vert : il change", "legG"),
                              (r"affichage : " + code(f"{imin} {L[imin]}"), "legendeV")])
    POINTS["b4"] = (suivi, imin, L[imin])
    return tikz(s)


L_B5 = [5, 9, 2, 9, 4]


def b5_corrige():
    L, w = L_B5, 0.8
    imax = 0
    for i in range(len(L)):
        if L[i] > L[imax]:
            imax = i
    s = cases([str(x) for x in L], w=w, st={imax: "V", 3: "O"})
    s += rangee([str(i) for i in range(len(L))], y=0.92, w=w, st={imax: "idxV", 3: "idxO"})
    s += gauche(0.92, "indice") + gauche(0.31, "L =", "nomvar")
    s += notes(-1.1, -0.25, [(code("imax") + r" $= 1$ : premier $9$ rencontré", "legendeV"),
                             (r"second $9$ : le test $9 > 9$ est faux,", "legO"),
                             (code("imax") + r" ne change pas", "legO"),
                             (r"somme $29$ ; moyenne $29 \div 5 = 5{,}8$", "legendeV")])
    POINTS["b5"] = (imax, sum(L), sum(L) / len(L))
    return tikz(s)


# ====================================================================== quiz 3 : mathématiques, erreurs, lecture
def c1_corrige():
    w = 0.62
    s = f"\\node[legO, anchor=west] at (-0.1,0) {{avec {code('L = L.append(3)')} :}};\n"
    s += "\\node[nomvar] at (0.2,-0.8) {L};\n"
    s += "\\draw[flO] (0.45,-0.8) -- (1.15,-0.8);\n"
    s += "\\node[valO, anchor=west] at (1.2,-0.8) {None};\n"
    s += cases(["1", "2", "3"], x0=2.75, y0=-1.11, w=w, defaut="G")
    s += f"\\node[petitG, anchor=north] at ({f(2.75 + 1.5 * w)},-1.17) {{liste perdue}};\n"
    s += f"\\node[leg, anchor=west] at (-0.1,-2.05) {{avec {code('L.append(3)')} seul :}};\n"
    s += "\\node[nomvar] at (0.2,-2.85) {L};\n"
    s += "\\draw[flN] (0.45,-2.85) -- (1.15,-2.85);\n"
    s += cases(["1", "2", "3"], x0=1.25, y0=-3.16, w=w, st={2: "V"})
    s += notes(-0.1, -3.45, [(code("append") + r" modifie la liste", "legG"),
                             (r"et renvoie " + code("None"), "legG"),
                             (r"jamais " + code("L = L.append(…)"), "legendeV")])
    lst = [1, 2]
    POINTS["c1"] = lst.append(3)
    return tikz(s)


def g_c2(x):
    return -x**2 + 3*x + 2


X_C2 = [-1 + 0.5*k for k in range(7)]
Y_C2 = [g_c2(x) for x in X_C2]


def c2_corrige():
    w, h = 1.05, 0.52
    s = ""
    for i, (x, y) in enumerate(zip(X_C2, Y_C2)):
        yy = -i * h
        st = {0: "SV", 1: "SV"} if i == 3 else {}
        s += cases([f"${fr(x)}$", f"${fr(y)}$"], x0=0.0, y0=yy, w=w, h=h, st=st, defaut="S")
        s += f"\\node[{'idxV' if i == 3 else 'idx'}, anchor=east] at (-0.15,{f(yy + h / 2)}) {{{i}}};\n"
    s += f"\\node[lib, anchor=south] at (-0.35,{f(h + 0.08)}) {{indice}};\n"
    s += f"\\node[nomvar, anchor=south] at ({f(w / 2)},{f(h + 0.08)}) {{X}};\n"
    s += f"\\node[nomvar, anchor=south] at ({f(1.5 * w)},{f(h + 0.08)}) {{Y}};\n"
    yb = -6 * h - 0.2
    s += notes(-0.9, yb, [(code("Y[3]") + r" $= g(0{,}5) = 3{,}25$", "legendeV"),
                          (r"$g(3) = 2$ : ce n'est pas " + code("Y[3]"), "legO")])
    POINTS["c2"] = (X_C2[3], Y_C2[3], g_c2(3))
    return tikz(s)


def c3_enonce():
    R = 1.35
    s = ""
    for k in range(5):
        a1 = 126 - 72 * k
        a0 = a1 - 72
        fill = "otNavy!7" if k % 2 == 0 else "otNavy!16"
        s += f"\\filldraw[fill={fill}, draw=otNavy, line width=0.8pt] (0,0) -- ({a0}:{R}) arc[start angle={a0}, end angle={a1}, radius={R}] -- cycle;\n"
        am = (a0 + a1) / 2
        s += f"\\node[font=\\otMedium\\fontsize{{12}}{{14}}\\selectfont, text=otNavy] at ({am}:{f(0.66 * R)}) {{{k + 1}}};\n"
    s += "\\filldraw[fill=white, draw=otNavy, line width=0.8pt] (0,0) circle (0.12);\n"
    s += f"\\filldraw[fill=otOrange, draw=otOrange!80!black, line width=0.6pt] (-0.16,{f(R + 0.42)}) -- (0.16,{f(R + 0.42)}) -- (0,{f(R + 0.06)}) -- cycle;\n"
    s += f"\\node[legG, anchor=west] at (0.3,{f(R + 0.3)}) {{repère}};\n"
    return tikz(s)


E_C3 = [58, 63, 61, 52, 66]


def c3_corrige():
    E = E_C3
    autres = " ".join(f"({k + 1},{e})" for k, e in enumerate(E) if k != 2)
    s = ("\\begin{axis}[otBarres, width=4.6cm, height=3.0cm, ymin=0, ymax=78, ytick={0,20,40,60}, xtick={1,2,3,4,5},\n"
         "  xlabel={secteur}, xlabel style={at={(current axis.right of origin)}, anchor=west, xshift=4pt, yshift=-2pt},\n"
         "  ylabel={effectif}, ylabel style={at={(current axis.north west)}, anchor=south, rotate=-90, yshift=4pt},\n"
         "  bar width=14pt, enlarge x limits=0.14]\n")
    s += f"\\addplot[fill=otNavy!55, draw=otNavy, bar shift=0pt] coordinates {{{autres}}};\n"
    s += f"\\addplot[fill=otGreen!70, draw=otGreenDark, bar shift=0pt] coordinates {{(3,{E[2]})}};\n"
    s += f"\\node[legendeV, anchor=south] at (axis cs:3,{E[2]}) {{${E[2]}$}};\n"
    for k in range(5):
        st = "idxV" if k == 2 else "idxn"
        s += f"\\node[{st}, anchor=north] at ([yshift=-15pt]axis cs:{k + 1},0) {{E[{k}]}};\n"
    s += "\\end{axis}\n"
    s += notes(-0.2, -1.05, [(code("E[2]") + r" : effectif du secteur $3$", "legG"),
                             (code("E[2] / len(R)") + r" $= 61 \div 300 \approx 0{,}203$", "legendeV")])
    POINTS["c3"] = (E[2], sum(E), E[2] / sum(E))
    return tikz(s)


def c4_corrige():
    s = ("\\begin{axis}[otWeb, width=4.6cm, height=5.0cm, xmin=-0.15, xmax=2.35, ymin=-1.6, ymax=9.2,\n"
         "  xtick={1,2}, ytick={2,4,6,8}, xlabel={$x$}, ylabel={$y$}]\n")
    s += "\\addplot[crb, domain=0:2.08, samples=80] {x^3};\n"
    s += "\\draw[secO] (axis cs:0.78,{7*0.78-6}) -- (axis cs:2.04,{7*2.04-6});\n"
    s += "\\draw[secO] (axis cs:0.72,{4.75*0.72-3.75}) -- (axis cs:1.55,{4.75*1.55-3.75});\n"
    s += "\\draw[tgV] (axis cs:0.45,{3*0.45-2}) -- (axis cs:1.55,{3*1.55-2});\n"
    s += "\\pnt{1}{1}\\pnt{2}{8}\\pnt{1.5}{3.375}\n"
    s += "\\node[leg, anchor=south east] at (axis cs:0.95,1.15) {$A$};\n"
    s += "\\node[leg, anchor=west] at (axis cs:2.06,7.85) {$M_1$};\n"
    s += "\\node[leg, anchor=west] at (axis cs:1.57,3.3) {$M_2$};\n"
    s += "\\node[leg, anchor=east] at (axis cs:1.98,8.95) {$y = x^3$};\n"
    s += "\\end{axis}\n"
    s += notes(-0.4, -0.55, [(r"$M_1$ : $h = 1$, pente $7$ ; $M_2$ : $h = 0{,}5$, pente $4{,}75$", "legO"),
                             (r"vert : tangente en $A$, pente $3 = f'(1)$", "legendeV")])
    POINTS["c4"] = [((1 + h)**3 - 1) / h for h in (1, 0.5, 0.1, 0.01)]
    return tikz(s)


def c5_corrige():
    L = [1]
    lignes = [("départ", "", "[1]")]
    for k in range(1, 5):
        ajout = L[-1] * k + 1
        lignes.append((f"${k}$", f"${L[-1]} \\times {k} + 1 = {ajout}$", None))
        L.append(ajout)
        lignes[-1] = (lignes[-1][0], lignes[-1][1], "[" + ", ".join(str(v) for v in L) + "]")
    cols = [0.0, 0.85, 3.1, 6.65]
    hd = 0.52
    s = ""
    for j, t in enumerate([code("k"), "élément ajouté", code("L")]):
        s += f"\\node[legG] at ({f((cols[j] + cols[j + 1]) / 2)},0) {{{t}}};\n"
    s += f"\\draw[regle] (0,{f(-hd / 2)}) -- ({f(cols[-1])},{f(-hd / 2)});\n"
    for r, (k, aj, lst) in enumerate(lignes, start=1):
        y = -r * hd
        der = r == len(lignes)
        s += f"\\node[{'legG' if k == 'départ' else 'leg'}] at ({f((cols[0] + cols[1]) / 2)},{f(y)}) {{{k}}};\n"
        if aj:
            s += f"\\node[leg] at ({f((cols[1] + cols[2]) / 2)},{f(y)}) {{{aj}}};\n"
        s += f"\\node[{'valV' if der else 'val'}, font=\\otMono\\fontsize{{9}}{{10}}\\selectfont] at ({f((cols[2] + cols[3]) / 2)},{f(y)}) {{{lst}}};\n"
    yb = -len(lignes) * hd - hd / 2
    s += f"\\draw[regle] (0,{f(yb)}) -- ({f(cols[-1])},{f(yb)});\n"
    s += notes(0.0, yb - 0.12, [(r"$4$ tours ; " + code("len(L)") + r" $= 5$", "legendeV"),
                                (code("L[3]") + r" $= 16$ ; " + code("L[-1]") + r" $= 65$", "legendeV")])
    POINTS["c5"] = L
    return tikz(s)


# ====================================================================== épreuve : rebonds d'une balle
G_CM = 981.0                       # cm/s²


def hauteurs(n):
    H = [200]
    for k in range(n):
        H.append(0.8 * H[-1])
    return H


H6 = hauteurs(5)


def trajectoire(H):
    """Segments (début, fin, sommet, centre) de la hauteur en fonction du temps : chute puis arcs."""
    t0 = math.sqrt(2 * H[0] / G_CM)
    seg = [(0.0, t0, H[0], 0.0)]
    t = t0
    for h in H[1:]:
        tau = math.sqrt(2 * h / G_CM)
        seg.append((t, t + 2 * tau, h, t + tau))
        t += 2 * tau
    return seg


def balle(contacts=False):
    seg = trajectoire(H6)
    tfin = seg[-1][1]
    s = ("\\begin{axis}[otBarre, width=5.0cm, height=3.3cm, xmin=0, xmax=" + f(tfin + 0.35) + ", ymax=245,\n"
         "  xtick=\\empty, ytick={200}, xlabel={temps}, ylabel={hauteur (cm)}]\n")
    for a, b, h, c in seg:
        s += f"\\addplot[crb, domain={f(a)}:{f(b)}, samples=60] {{{f(h)} - {G_CM / 2:.1f}*(x - {f(c)})^2}};\n"
    s += "\\fill[otOrange] (axis cs:0,200) circle (2.6pt);\n"
    s += "\\node[leg, anchor=south west] at (axis cs:0.06,203) {$h_0$ (lâcher)};\n"
    for n in (1, 2):
        a, b, h, c = seg[n]
        s += f"\\draw[guideG] (axis cs:{f(c)},0) -- (axis cs:{f(c)},{f(h)});\n"
        s += f"\\node[leg, anchor=south, inner sep=1.5pt] at (axis cs:{f(c)},{f(h + 4)}) {{$h_{n}$}};\n"
    if contacts:
        for k, (a, b, h, c) in enumerate(seg, start=1):
            s += f"\\fill[otGreenDark] (axis cs:{f(b)},0) circle (2.2pt);\n"
            s += f"\\node[legendeV, anchor=north] at ([yshift=-3pt]axis cs:{f(b)},0) {{{k}}};\n"
    s += "\\end{axis}\n"
    return s, seg


def ex_enonce():
    s, seg = balle(False)
    POINTS["ex"] = [h for _, _, h, _ in seg]
    return tikz(s)


def x1_corrige():
    H = hauteurs(4)
    w = 1.2
    s = cases([py(v) for v in H], w=w, st={4: "PV"}, defaut="P")
    s += rangee([str(i) for i in range(len(H))], y=0.92, w=w, st={4: "idxV"})
    s += gauche(0.92, "indice") + gauche(0.31, "H =", "nomvar")
    s += f"\\draw[flV] ({f(3.5 * w)},-0.06) to[bend right=55] ({f(4.5 * w)},-0.06);\n"
    s += f"\\node[legendeV, anchor=north] at ({f(4 * w)},-0.42) {{$\\times 0{{,}}8$}};\n"
    s += notes(-1.0, -0.95, [(r"ajout : " + code("0.8 * H[-1]") + r" (le dernier)", "legendeV"),
                             (r"avec " + code("H[0]") + r" : toujours $160$", "legO")])
    POINTS["x1"] = H
    return tikz(s)


def x2_corrige():
    w, n = 0.72, len(H6)
    s = cases([f"$h_{i}$" for i in range(n)] + ["?"], w=w, st={5: "V", 6: "O"})
    s += rangee([str(i) for i in range(n + 1)], y=0.92, w=w, st={5: "idxV", 6: "idxO"})
    s += rangee(["-1"], x0=5 * w, y=-0.32, w=w, defaut="idxV")
    s += gauche(0.92, "indice") + gauche(0.31, "H =", "nomvar")
    s += notes(-1.0, -0.65, [(r"dernier élément : " + code("H[5]") + ", c'est-à-dire " + code("H[-1]"), "legendeV"),
                             (code("H[6]") + r" : hors de la liste (erreur " + code("IndexError") + ")", "legO")])
    POINTS["x2"] = (n, H6[-1] == H6[5])
    return tikz(s)


def x3_corrige():
    H = [200]
    lignes = [("départ", r"$h_0 = 200$", "0")]
    for k in range(5):
        nv = 0.8 * H[-1]
        lignes.append((f"${k}$", f"$0{{,}}8 \\times {fr(H[-1])} = {fr(nv)}$", str(len(H))))
        H.append(nv)
    cols = [0.0, 1.0, 4.05, 4.95]
    hd = 0.52
    s = ""
    for j, t in enumerate([code("k"), "élément ajouté", "indice"]):
        s += f"\\node[legG] at ({f((cols[j] + cols[j + 1]) / 2)},0) {{{t}}};\n"
    s += f"\\draw[regle] (0,{f(-hd / 2)}) -- ({f(cols[-1])},{f(-hd / 2)});\n"
    for r, (k, aj, ind) in enumerate(lignes, start=1):
        y = -r * hd
        vert = ind == "3"
        if vert:
            s += f"\\draw[ligneV] (0.04,{f(y - hd / 2 + 0.04)}) rectangle ({f(cols[-1] - 0.04)},{f(y + hd / 2 - 0.04)});\n"
        st = "legendeV" if vert else "leg"
        s += f"\\node[{'legG' if k == 'départ' else st}] at ({f((cols[0] + cols[1]) / 2)},{f(y)}) {{{k}}};\n"
        s += f"\\node[{st}] at ({f((cols[1] + cols[2]) / 2)},{f(y)}) {{{aj}}};\n"
        s += f"\\node[{'idxV' if vert else 'idx'}] at ({f((cols[2] + cols[3]) / 2)},{f(y)}) {{{ind}}};\n"
    yb = -len(lignes) * hd - hd / 2
    s += f"\\draw[regle] (0,{f(yb)}) -- ({f(cols[-1])},{f(yb)});\n"
    s += notes(0.0, yb - 0.12, [(code("H[3]") + r" $= h_3 = 102{,}4$ cm :", "legendeV"),
                                (r"c'est le quatrième élément", "legendeV")])
    POINTS["x3"] = H
    return tikz(s)


def x5_corrige():
    s, seg = balle(True)
    s += notes(-0.3, -0.75, [(r"entre deux contacts : $h_i$ en montée,", "legG"),
                             (r"puis $h_i$ en descente", "legG"),
                             (r"$d = h_0 + 2(h_1 + h_2 + \dots + h_5)$", "legendeV"),
                             (r"$d \approx 1\,275{,}7$ cm", "legendeV")])
    d = H6[0]
    for i in range(1, len(H6)):
        d = d + 2 * H6[i]
    POINTS["x5"] = (len(seg), d)
    return tikz(s)


H11 = hauteurs(10)


def x7_corrige():
    haut = " ".join(f"({n},{f(h)})" for n, h in enumerate(H11) if h > 50)
    bas = " ".join(f"({n},{f(h)})" for n, h in enumerate(H11) if h <= 50)
    s = ("\\begin{axis}[otBarres, width=5.4cm, height=3.0cm, ymin=0, ymax=225, ytick={50,100,150,200},\n"
         "  xtick={0,1,...,10}, xlabel={$n$}, xlabel style={at={(current axis.right of origin)}, anchor=west, xshift=4pt, yshift=-2pt},\n"
         "  ylabel={$h_n$ (cm)}, ylabel style={at={(current axis.north west)}, anchor=south, rotate=-90, yshift=4pt},\n"
         "  bar width=8pt, enlarge x limits=0.07]\n")
    s += f"\\addplot[fill=otGreen!70, draw=otGreenDark, bar shift=0pt] coordinates {{{haut}}};\n"
    s += f"\\addplot[fill=otNavy!35, draw=otNavy, bar shift=0pt] coordinates {{{bas}}};\n"
    s += "\\draw[seuilO] (axis cs:-0.7,50) -- (axis cs:10.7,50);\n"
    s += "\\end{axis}\n"
    nb = len([x for x in H11 if x > 50])
    s += notes(-0.3, -0.85, [(r"en orange : le seuil de $50$ cm", "legO"),
                             (r"$7$ hauteurs dépassent $50$ cm : $h_0$ à $h_6$", "legendeV")])
    POINTS["x7"] = (len(H11), nb)
    return tikz(s)


def x8_corrige():
    pts = "".join(f"\\pnt{{{n}}}{{{f(h)}}}" for n, h in enumerate(H6))
    s = ("\\begin{axis}[otBarre, width=4.8cm, height=3.2cm, xmin=0, xmax=5.6, ymax=228, ytick={50,100,150,200},\n"
         "  xtick={0,1,...,5}, xlabel={$n$}, ylabel={$h_n$ (cm)}]\n")
    s += "\\draw[seuilO] (axis cs:0,200) -- (axis cs:5,0);\n"
    s += pts + "\n"
    s += "\\end{axis}\n"
    s += notes(-0.3, -0.7, [(r"en orange : droite par les deux premiers points", "legO"),
                            (r"les autres points s'en écartent : pas alignés", "legO"),
                            (r"$h_{n+1} = 0{,}8\,h_n$ : le quotient est constant", "legendeV")])
    POINTS["x8"] = [H6[i + 1] / H6[i] for i in range(len(H6) - 1)]
    return tikz(s)


FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"] = c3_enonce()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()

_VERTS = ("otGreenDark", "caseV", "valV", "idxV", "legendeV", "valSV", "ligneV", "flV")
for _nom, _src in FIGURES.items():
    if _nom.endswith("_enonce"):
        assert not any(m in _src for m in _VERTS), f"vert dans l'énoncé {_nom}"
