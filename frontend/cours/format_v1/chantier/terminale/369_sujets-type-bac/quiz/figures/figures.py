# -*- coding: utf-8 -*-
r"""Figures du quiz « Sujets type bac » (Terminale, notion 369).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Frises du temps (4 heures, 12 minutes par point), barème, chaînes de rédaction, tableaux de consignes et de
vocabulaire, courbes et diagrammes CALCULÉS ici (g(x) = x + ln x, h(x) = 4/(x + 1), 3x², (2 - x)e^x, loi
B(5 ; 0,2), suite u_{n+1} = 0,6 u_n + 2) ; les valeurs tracées sont relues par verif_quiz.py (COURBES, POINTS).
Énoncés et contexte sans vert et sans réponse ; vert foncé = réponses ; aucun texte posé sur un trait.
"""
import math

FIGURES = {}
COURBES = {}
POINTS = {}
VD = "otGreenDark"
ROUGE = "otRed!85!black"

PREAMBULE_EXTRA = r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=1pt,align=center},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  tabT/.style={otMuted,line width=0.6pt},
}
"""


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    """Case à texte centré : navy (neutre), fort (neutre appuyé), vert (réponse), rouge (à éviter)."""
    rem, cont, st = {
        "navy": ("otSky", "otNavy", "cel"),
        "fort": ("otSky", "otNavy", "cel"),
        "vert": ("otGreen!18", VD, f"cel,text={VD}"),
        "rouge": ("otRed!10", ROUGE, f"cel,text={ROUGE}"),
    }[ton]
    lw = "1.4pt" if ton == "fort" else "0.7pt"
    return (f"\\draw[{cont},fill={rem},line width={lw},rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def chaine(lignes, w=5.2, h=0.62, pas=0.42, x=0.0):
    """Cases empilées reliées par des flèches verticales ; lignes = [(texte, ton, hauteur ou None)]."""
    s, y = "", 0.0
    for i, (t, ton, hh) in enumerate(lignes):
        hh = hh or h
        s += boite(x + w / 2, y - hh / 2, w, hh, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += fleche(x + w / 2, y - hh - 0.04, x + w / 2, y - hh - pas + 0.04, f"fl,{col}")
        y -= hh + pas
    return s


def cases(n, larg, t, total):
    """n cases de largeur larg (une par point), accolade et total en vert."""
    s = ""
    for k in range(n):
        s += (f"\\draw[{VD},fill=otGreen!18,line width=0.7pt] ({f(k * larg)},0) rectangle ({f((k + 1) * larg)},0.62);\n"
              + noeud((k + 0.5) * larg, 0.31, t, f"cel,text={VD}"))
    s += (f"\\draw[decorate,decoration={{brace,amplitude=5pt,mirror}},{VD},line width=0.8pt] "
          f"(0,-0.12) -- ({f(n * larg)},-0.12);\n")
    s += noeud(n * larg / 2, -0.45, total, f"cel,text={VD}", "north")
    return s


def tableau(lignes, larg, h=0.56, styles=None):
    """Tableau à traits gris ; styles[i][j] = style du texte de la case (i, j)."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles[i][j] if styles else "cel"
            s += noeud((xs[j] + xs[j + 1]) / 2, -i * h - h / 2, t, st)
    H = len(lignes) * h
    s += f"\\draw[tabT] (0,0) rectangle ({f(xs[-1])},{f(-H)});\n"
    for x in xs[1:-1]:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(-H)});\n"
    for i in range(1, len(lignes)):
        s += f"\\draw[tabT] (0,{f(-i * h)}) -- ({f(xs[-1])},{f(-i * h)});\n"
    return s


def courbe(nom, expr, domaine, style="courbe", samples=160):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}] {{{expr}}};" + "\n"


def repere(cadre, corps, apres=""):
    return ("\\begin{tikzpicture}\n\\begin{axis}[otWeb, grid=none, " + cadre + "]\n" + corps
            + "\\end{axis}\n" + apres + "\\end{tikzpicture}\n")


def ax(x, y, t, st, ancre="center"):
    return rf"  \node[{st},anchor={ancre}] at (axis cs:{x},{y}) {{{t}}};" + "\n"


def point(nom, x, y, couleur="otNavy"):
    POINTS.setdefault(nom, []).append((x, y))
    return rf"  \fill[{couleur}] (axis cs:{x:.5f},{y:.5f}) circle (2.1pt);" + "\n"


# ====================================================================== quiz 1
# a1 : 8 h + 4 h = 12 h
s = f"\\draw[{VD},fill=otGreen!18,line width=0.8pt] (0,0) rectangle (5,0.62);\n"
s += noeud(2.5, 0.31, r"épreuve : $4$ heures", f"cel,text={VD}")
for k in range(5):
    s += f"\\draw[otMuted,line width=0.6pt] ({f(1.25 * k)},0) -- ({f(1.25 * k)},-0.14);\n"
    s += noeud(1.25 * k, -0.2, f"{8 + k} h", f"cel,text={VD}" if k == 4 else "cel,text=otMuted", "north")
s += noeud(0, 0.72, "début", "petit", "south")
s += noeud(5, 0.72, "fin", f"petit,text={VD}", "south")
FIGURES["a1_corrige"] = fig(s)

# a2 : programme évalué / option non évaluée
s = f"\\draw[{VD},line width=0.9pt,rounded corners=3pt] (0,-0.05) rectangle (6.0,2.25);\n"
s += noeud(3.0, 1.98, r"programme évalué", f"cel,text={VD}")
s += boite(1.525, 1.38, 2.85, 0.56, "Géométrie")
s += boite(4.475, 1.38, 2.85, 0.56, "Analyse")
s += boite(1.525, 0.48, 2.85, 0.56, "Probabilités")
s += boite(4.475, 0.48, 2.85, 0.56, "Algorithmique")
s += noeud(3.0, -0.2, r"+ notions de Première", "petit", "north")
s += boite(3.0, -1.2, 6.0, 0.85, r"option mathématiques\\expertes : non évaluée", "rouge")
FIGURES["a2_corrige"] = fig(s)

# a3 : 7 points × 12 min = 84 min
FIGURES["a3_corrige"] = fig(noeud(0, 0.75, r"$1$ point $\approx 12$ min", "petit", "south west")
                            + cases(7, 0.76, "12", r"$7 \times 12 = 84$ minutes"))

# a4 : organisation des 4 heures
FIGURES["a4_corrige"] = fig(chaine([
    (r"1. lire tout le sujet", "vert", None),
    (r"2. l’exercice le plus sûr", "vert", None),
    (r"3. les autres exercices", "vert", None),
    (r"4. relire : 15 min", "vert", None),
], w=4.8))

# a5 : bloqué depuis 8 minutes
s = chaine([
    (r"question 2 : bloqué\\depuis $8$ min (plus de $5$)", "navy", 0.92),
    (r"question 3 : on utilise\\$P(A) = 0{,}138$, admis", "vert", 0.92),
    (r"à la fin : retour\\à la question 2", "vert", 0.92),
], w=4.8)
s += noeud(2.4, -3.75, r"abandonner ou s’entêter :\\des points perdus", f"cel,text={ROUGE}", "north")
FIGURES["a5_corrige"] = fig(s)

# ====================================================================== quiz 2
# b1 : courbe de f(x) = (x - 2)²/2 + 1 sur [0 ; 4]
CB1 = r"width=4.6cm, height=3.1cm, xmin=-0.3, xmax=4.6, ymin=-0.3, ymax=3.6, xtick={1,2,3,4}, ytick={1,2,3}"
EB1 = "0.5*(x-2)^2+1"
FIGURES["b1_enonce"] = repere(CB1, courbe("b1", EB1, "0:4")
                              + ax(3.75, 2.75, r"$\mathcal{C}_f$", "cel,text=otNavy", "south east"))
FIGURES["b1_corrige"] = repere(
    CB1,
    courbe("b1", EB1, "0:2", f"{VD}, line width=1.5pt") + courbe("b1", EB1, "2:4", "courbe")
    + point("b1", 2, 1, VD)
    + r"  \draw[guide] (axis cs:2,1) -- (axis cs:2,0);" + "\n",
    noeud(2.3, -0.75, r"conjecture, sans preuve :\\$f$ décroissante sur $[0\,;2]$,\\puis croissante sur $[2\,;4]$",
          f"cel,text={VD}", "north"))

# b2 : mots de la consigne
FIGURES["b2_corrige"] = fig(tableau(
    [["consigne", "ce qui est attendu"],
     ["Justifier", "un argument (preuve)"],
     ["En déduire", "le résultat précédent"],
     ["Interpréter", "une phrase en contexte"],
     ["Donner", "la réponse seule"]],
    [2.25, 4.3],
    styles=[["cel,text=otMuted", "cel,text=otMuted"]] + [["cel,text=otNavy", f"cel,text={VD}"]] * 4))

# b3 : g(x) = x + ln x sur [1 ; 4], droite y = 3
ALPHA = 1.0
for _ in range(60):                                   # Newton : x + ln x = 3
    ALPHA -= (ALPHA + math.log(ALPHA) - 3) / (1 + 1 / ALPHA)
CB3 = r"width=4.4cm, height=3.6cm, xmin=-0.3, xmax=4.5, ymin=-0.4, ymax=6.2, xtick={1,2,3,4}, ytick={1,3,5}"
FIGURES["b3_corrige"] = repere(
    CB3,
    courbe("b3", "x+ln(x)", "1:4")
    + r"  \draw[seuil] (axis cs:0,3) -- (axis cs:4.1,3);" + "\n"
    + point("b3", 1, 1) + point("b3", 4, 4 + math.log(4))
    + point("b3", ALPHA, 3, VD)
    + rf"  \draw[{VD},line width=0.8pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:{ALPHA:.4f},3) -- (axis cs:{ALPHA:.4f},0);" + "\n"
    + ax(round(ALPHA - 0.12, 4), 3.25, r"$\alpha$", f"cel,text={VD}", "south east")
    + ax(4.2, 3, r"$y = 3$", "cel,text=otOrange!80!black", "west"),
    noeud(2.2, -0.75, r"$g$ continue et strictement\\croissante sur $[1\,;4]$ :\\une seule solution $\alpha$", f"cel,text={VD}", "north"))

# b4 : h(x) = 4/(x + 1), limite 0 en +∞
CB4 = r"width=5cm, height=3cm, xmin=-0.3, xmax=6.6, ymin=-0.3, ymax=4.4, xtick={2,4,6}, ytick={1,2,3,4}"
FIGURES["b4_corrige"] = repere(
    CB4,
    courbe("b4", "4/(x+1)", "0:6.3")
    + ax(4.3, 3.95, r"on écrit : $\lim\limits_{x \to +\infty} h(x) = 0$", f"cel,text={VD}", "north")
    + ax(4.3, 2.55, r"« $h(+\infty)$ » n’a pas de sens", f"cel,text={ROUGE}", "north")
    + ax(5.6, 0.85, r"$\mathcal{C}_h$", "cel,text=otNavy", "south"))

# b5 : on écrit / on évite
FIGURES["b5_corrige"] = fig(tableau(
    [["on écrit", "on évite"],
     [r"$X$ suit\\$\mathcal{B}(40\,;0{,}15)$", r"« $X$ est\\binomiale »"],
     [r"$\vec{n}$ normal\\au plan", r"« perpendiculaire\\au plan »"],
     [r"par croissance\\comparée", r"une limite\\sans argument"],
     [r"$f$ strictement\\croissante", r"« la courbe\\monte »"]],
    [2.75, 3.2], h=0.9,
    styles=[[f"cel,text={VD}", f"cel,text={ROUGE}"]] * 5))

# ====================================================================== quiz 3
# c1 : calculatrice en mode examen
s = "\\draw[otNavy,fill=otSky,line width=0.9pt,rounded corners=4pt] (0,0) rectangle (1.8,2.6);\n"
s += "\\draw[otNavy,fill=white,line width=0.6pt] (0.14,1.55) rectangle (1.66,2.38);\n"
s += noeud(0.9, 1.965, r"mode\\examen", "petit,text=otNavy")
for i in range(3):
    for j in range(3):
        s += (f"\\draw[otNavy!60,fill=white,line width=0.5pt] ({f(0.3 + 0.45 * j)},{f(0.25 + 0.4 * i)}) "
              f"rectangle ({f(0.6 + 0.45 * j)},{f(0.47 + 0.4 * i)});\n")
s += noeud(2.1, 2.6, r"inaccessibles :", f"cel,align=left,text={ROUGE}", "north west")
s += noeud(2.1, 2.15, r"programmes et notes\\personnels", f"cel,align=left,text={ROUGE}", "north west")
s += noeud(2.1, 1.2, r"disponibles :", f"cel,align=left,text={VD}", "north west")
s += noeud(2.1, 0.75, r"suites, tables,\\intégrales,\\loi binomiale", f"cel,align=left,text={VD}", "north west")
FIGURES["c1_corrige"] = fig(s)

# c2 : ln 8 - ln 2 = 2 ln 2
s = chaine([
    (r"$\ln 8 - \ln 2 = \ln\dfrac{8}{2} = \ln 4$", "navy", 0.85),
    (r"$\ln 4 = \ln\left(2^2\right) = 2\ln 2$\\valeur exacte", "vert", 0.95),
], w=4.8)
s += noeud(2.4, -2.45, r"calculatrice : $2\ln 2 \approx 1{,}386$\\(valeur approchée : contrôle)", "cel,text=otMuted", "north")
FIGURES["c2_corrige"] = fig(s)

# c3 : loi B(5 ; 0,2), P(X >= 1) = 1 - P(X = 0)
PB = [math.comb(5, k) * 0.2 ** k * 0.8 ** (5 - k) for k in range(6)]
POINTS["c3"] = PB
s = ""
for k, p in enumerate(PB):
    xc, hh = 0.85 * k, 5.6 * p
    col = "otOrange,fill=otOrange!45" if k == 0 else f"{VD},fill=otGreen!35"
    s += f"\\draw[{col},line width=0.7pt] ({f(xc - 0.26)},0) rectangle ({f(xc + 0.26)},{f(hh)});\n"
    s += noeud(xc, -0.08, f"${k}$", "cel,text=otMuted", "north")
s += "\\draw[otMuted,line width=0.6pt] (-0.45,0) -- (4.75,0);\n"
s += noeud(0, 5.6 * PB[0] + 0.06, r"$0{,}8^5$", "cel,text=otOrange!80!black", "south")
s += (f"\\draw[decorate,decoration={{brace,amplitude=5pt}},{VD},line width=0.8pt] "
      f"({f(0.85 - 0.3)},{f(5.6 * PB[1] + 0.15)}) -- ({f(4.25 + 0.3)},{f(5.6 * PB[1] + 0.15)});\n")
s += noeud(2.55, 5.6 * PB[1] + 0.45, r"$X \geqslant 1$ : $1 - 0{,}8^5 = 0{,}67232$", f"cel,text={VD}", "south")
s += noeud(2.15, -0.5, r"valeurs de $k$", "petit", "north")
FIGURES["c3_corrige"] = fig(s)

# c4 : valeur moyenne de 3x² sur [0 ; 2]
CC4 = r"width=3.6cm, height=3.6cm, xmin=-0.3, xmax=2.6, ymin=-0.6, ymax=13, xtick={1,2}, ytick={4,8,12}"
FIGURES["c4_corrige"] = repere(
    CC4,
    r"  \addplot[draw=none, fill=otNavy!12, domain=0:2, samples=80] {3*x^2} \closedcycle;" + "\n"
    + rf"  \draw[{VD},fill=otGreen!25,fill opacity=0.7,line width=1pt] (axis cs:0,0) rectangle (axis cs:2,4);" + "\n"
    + courbe("c4", "3*x^2", "0:2.05")
    + ax(2.1, 4, r"$\mu = 4$", f"cel,text={VD}", "west"),
    noeud(1.9, -0.75, r"rectangle $2 \times 4 = 8$\\$= \displaystyle\int_0^2 3x^2\,\mathrm{d}x$", f"cel,text={VD}", "north"))

# c5 : f(x) = (2 - x)e^x ; maximum en 1, inflexion en 0
CC5 = r"width=5cm, height=3.3cm, xmin=-3.6, xmax=2.6, ymin=-2.2, ymax=3.4, xtick={-3,-2,-1,1}, ytick={1}"
EC5 = "(2-x)*exp(x)"
FIGURES["c5_corrige"] = repere(
    CC5,
    courbe("c5", EC5, "-3.5:0") + courbe("c5", EC5, "0:2.18", f"{VD}, line width=1.5pt")
    + point("c5", 0, 2, VD) + point("c5", 1, math.e, "otOrange")
    + ax(-0.12, 2.12, r"$I$", f"cel,text={VD}", "south east")
    + ax(1.12, round(math.e + 0.05, 4), "max", "cel,text=otOrange!80!black", "south west"),
    noeud(2.5, -0.75, r"concave sur $[0\,;+\infty[$ :\\$f''(x) = -xe^x \leqslant 0$\\inflexion en $I(0\,;2)$", f"cel,text={VD}", "north"))


# ====================================================================== épreuve
def bareme():
    """Quatre exercices en grille 2 × 2 ; l'exercice 3 appuyé."""
    s = ""
    for k, p in enumerate([4, 4, 5, 5]):
        xc, yc = 1.35 + 2.8 * (k % 2), -0.5 - 1.15 * (k // 2)
        s += boite(xc, yc, 2.6, 0.95, rf"Exercice {k + 1}\\${p}$ points", "fort" if k == 2 else "navy")
    return s


FIGURES["x_contexte"] = fig(bareme() + noeud(2.75, -2.45, r"exercice 3 : $u_0 = 8$, $u_{n+1} = 0{,}6u_n + 2$", "cel,text=otNavy", "north"))

FIGURES["x1_corrige"] = fig(bareme()
                            + boite(2.75, -2.75, 5.5, 0.9, r"maîtrise de la langue\\$2$ points", "vert")
                            + noeud(2.75, -3.4, r"$4 + 4 + 5 + 5 + 2 = 20$ points", f"cel,text={VD}", "north"))

FIGURES["x2_corrige"] = fig(noeud(0, 0.75, r"$1$ point $\approx 12$ min", "petit", "south west")
                            + cases(5, 1.0, "12", r"$5 \times 12 = 60$ min, environ $1$ h"))

FIGURES["x3_corrige"] = fig(chaine([
    (r"question 2 :\\$u_n \geqslant 5$ pour tout $n$", "navy", 0.92),
    (r"question 3 :\\signe de $u_{n+1} - u_n$\\à l’aide de $u_n \geqslant 5$", "vert", 1.3),
], w=3.6, pas=0.62) + noeud(1.95, -1.23, "« en déduire »", f"cel,text={VD}", "west"))

FIGURES["x4_corrige"] = fig(chaine([
    (r"1. annoncer (question 2) :\\$u_n \geqslant 5$", "vert", 0.92),
    (r"2. calculer :\\$u_{n+1} - u_n = -0{,}4u_n + 2$", "vert", 0.92),
    (r"3. majorer : $-0{,}4u_n \leqslant -2$\\donc $u_{n+1} - u_n \leqslant 0$", "vert", 0.92),
    (r"4. conclure :\\$(u_n)$ est décroissante", "vert", 0.92),
], w=5.0, pas=0.36))

# x5 : table de la calculatrice
U = [8.0]
for _ in range(60):
    U.append(0.6 * U[-1] + 2)
POINTS["x5"] = [(k, U[k]) for k in (0, 1, 2, 3, 50)]


def dec(v):
    return "$" + f"{v:.3f}".rstrip("0").rstrip(".").replace(".", "{,}") + "$"


lig = [["$n$", "$u_n$"]] + [[f"${k}$", dec(U[k])] for k in (0, 1, 2, 3)]
lig += [[r"$\vdots$", r"$\vdots$"], ["$50$", r"$5{,}000$"]]
s = tableau(lig, [0.8, 1.25], h=0.5, styles=[["cel,text=otMuted"] * 2] + [["cel"] * 2] * 6)
s += noeud(2.3, -0.3, r"la table contrôle,\\elle ne prouve pas\\la limite : il faut\\un argument écrit\\(question 4)",
           f"cel,text={VD}", "north west")
FIGURES["x5_corrige"] = fig(s)

# x6 : u_n = 3 × 0,6^n + 5, écart v_n à la droite y = 5
CX6 = (r"axis lines=left, xlabel={}, ylabel={}, width=4.5cm, height=3.6cm, xmin=-0.4, xmax=8.6, ymin=4.6, ymax=8.6, "
       r"xtick={0,2,4,6,8}, ytick={5,6,7,8}")
s = rf"  \draw[{VD},line width=1pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,5) -- (axis cs:8.3,5);" + "\n"
for k in range(1, 6):
    s += rf"  \draw[{VD},line width=1.4pt] (axis cs:{k},5) -- (axis cs:{k},{U[k]:.5f});" + "\n"
for k in range(0, 9):
    s += point("x6", k, U[k])
s += ax(8.45, 5, r"$y = 5$", f"cel,text={VD}", "west")
s += ax(4.6, 8.4, r"$v_n = u_n - 5 = 3 \times 0{,}6^n$", f"cel,text={VD}", "north")
FIGURES["x6_corrige"] = repere(CX6, s)

FIGURES["x7_corrige"] = fig(chaine([
    (r"$0{,}6^n \leqslant \dfrac{1}{300}$", "navy", 0.85),
    (r"$n\ln 0{,}6 \leqslant \ln\left(\dfrac{1}{300}\right)$", "navy", 0.85),
    (r"$n \geqslant \dfrac{\ln\left(\frac{1}{300}\right)}{\ln 0{,}6}$", "vert", 1.05),
], w=3.2, pas=0.5)
    + noeud(3.35, -1.1, r"$\ln$ croissante", "cel,text=otMuted", "west")
    + noeud(3.35, -2.45, r"$\div \ln 0{,}6 < 0$ :\\le sens change", "cel,text=otOrange!80!black", "west"))

# x8 : u_11 > 5,01 >= u_12
CX8 = (r"axis lines=left, xlabel={}, ylabel={}, width=4.4cm, height=3.8cm, xmin=8.5, xmax=14.6, ymin=5, ymax=5.034, "
       r"xtick={9,10,11,12,13,14}, ytick={5,5.01,5.02,5.03}, yticklabels={$5$,$5{,}01$,$5{,}02$,$5{,}03$}")
s = r"  \draw[seuil] (axis cs:8.5,5.01) -- (axis cs:14.6,5.01);" + "\n"
for k in range(9, 15):
    s += point("x8", k, U[k], VD if k >= 12 else "otNavy")
s += ax(12, round(U[12] - 0.0012, 5), r"$n = 12$", f"cel,text={VD}", "north")
FIGURES["x8_corrige"] = repere(CX8, s)
DONNEES = {"alpha": ALPHA, "U": U}
