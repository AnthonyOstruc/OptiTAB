# -*- coding: utf-8 -*-
r"""Figures du quiz « Méthode : réussir l'épreuve de mathématiques du brevet » (3e, notion 253).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Conventions du cours : bleu marine = données, orange = pièges et erreurs, vert foncé = réponses (corrigés seulement).
Figures de géométrie à l'échelle (rampe : pente réelle de 6 %, très plate, comme une vraie rampe d'accès).
Figures d'énoncé (sans vert, sans réponse) : b3, et x_rampe (contexte de l'épreuve). Largeur ≤ 6,9 cm.
"""
import math

G, N, O = "otGreenDark", "otNavy", "otOrange!80!black"

PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  noteV/.style={text=otGreenDark,anchor=north west,align=left,inner sep=1pt,font=\small},
  noteN/.style={text=otInk,anchor=north west,align=left,inner sep=1pt,font=\small},
  noteO/.style={text=otOrange!80!black,anchor=north west,align=left,inner sep=1pt,font=\small},
  fl/.style={line width=.8pt,-{Stealth[length=2.2mm]}},
  bx/.style={rounded corners=3pt,line width=.8pt,align=center,inner sep=3pt,font=\small},
}
"""

FIGURES = {}
TOLERE = {}

# Données relues par verif_quiz.py
DONNEES = {
    "rampe": {"AB": 4.5, "BC": 0.27, "plaque": 1.5, "min_par_point": 7, "points_ex3": 4},
    "voile": (1.6, 3, 3.4),
    "trigo": {"DE": 7, "angle": 36},
    "tarifs": {"A": 8, "B_fixe": 30, "B": 5},
    "remise": {"solde": 92, "taux": 0.20},
}


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def P(p):
    return "(%s,%s)" % (f(p[0]), f(p[1]))


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + corps + [r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.44):
    out = []
    for t, st in lignes:
        out.append(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y), t))
        y -= (.8 if r"\dfrac" in t else dy)
    return out


def coche(c, coul=G):
    x, y = c
    return [r"\draw[%s,line width=1.2pt,line join=round] (%s,%s) -- (%s,%s) -- (%s,%s);"
            % (coul, f(x - .11), f(y + .01), f(x - .03), f(y - .08), f(x + .12), f(y + .13))]


def croix(c, coul=O):
    x, y = c
    return [r"\draw[%s,line width=1.2pt] (%s,%s) -- (%s,%s);" % (coul, f(x - .09), f(y - .09), f(x + .09), f(y + .09)),
            r"\draw[%s,line width=1.2pt] (%s,%s) -- (%s,%s);" % (coul, f(x - .09), f(y + .09), f(x + .09), f(y - .09))]


def liste_verdicts(lignes, dy=.62):
    """Lignes (texte, juste ?) : coche verte ou croix orange, texte de la même couleur."""
    s, y = [], 0.0
    for t, ok in lignes:
        h = .9 if r"\dfrac" in t else dy
        s += (coche if ok else croix)((0, y - h / 2 + .05))
        s.append(r"\node[anchor=west,text=%s,font=\small,inner sep=1pt] at (.3,%s) {%s};" % (G if ok else O, f(y - h / 2 + .05), t))
        y -= h
    return s


def pt(p, nom, ang, coul=N, d=.14):
    a = math.radians(ang)
    q = (p[0] + d * math.cos(a), p[1] + d * math.sin(a))
    return [r"\fill[%s] %s circle (2pt);" % (coul, P(p)),
            r"\node[lab,anchor=%d] at %s {$%s$};" % ((ang + 180) % 360, P(q), nom)]


def angle_droit(p, s_, q, coul=N, r=.2):
    def u(a, b):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        return ((b[0] - a[0]) / L * r, (b[1] - a[1]) / L * r)
    a, b = u(s_, p), u(s_, q)
    return [r"\draw[%s,line width=.65pt] %s -- %s -- %s;" % (coul, P((s_[0] + a[0], s_[1] + a[1])),
                                                          P((s_[0] + a[0] + b[0], s_[1] + a[1] + b[1])), P((s_[0] + b[0], s_[1] + b[1])))]


def lseg(p, q, txt, cote=1, t=.5, d=.14, coul="otInk"):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * cote, dx / L * cote
    m = (p[0] + t * dx + d * nx, p[1] + t * dy + d * ny)
    ang = math.degrees(math.atan2(ny, nx))
    noms = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]
    anc = noms[int(round(((ang + 180) % 360) / 45)) % 8]
    return [r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, P(m), txt)]


def arc(o, a1, a2, r, coul):
    dep = (o[0] + r * math.cos(math.radians(a1)), o[1] + r * math.sin(math.radians(a1)))
    return [r"\draw[%s,line width=.8pt] %s arc (%s:%s:%s);" % (coul, P(dep), f(a1), f(a2), f(r))]


def table(lignes, largeurs, h=.55, fonds=None, coul=None, police=r"\small", entete=True):
    fonds, coul = fonds or {}, coul or {}
    X = [0.0]
    for w in largeurs:
        X.append(X[-1] + w)
    W, nr = X[-1], len(lignes)
    s = []
    if entete:
        s.append(r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(-h)))
    for (i, j), c in fonds.items():
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(X[j]), f(-i * h), f(X[j + 1]), f(-(i + 1) * h)))
    s.append(r"\draw[otNavy!55,line width=.6pt] (0,0) rectangle (%s,%s);" % (f(W), f(-nr * h)))
    for i in range(1, nr):
        s.append(r"\draw[otNavy!55,line width=.6pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(W), f(-i * h)))
    for x in X[1:-1]:
        s.append(r"\draw[otNavy!55,line width=.6pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-nr * h)))
    for i, row in enumerate(lignes):
        for j, t in enumerate(row):
            pol = r"\otRegular\footnotesize" if (entete and i == 0) else police
            s.append(r"\node[text=%s,font=%s,align=center,inner sep=1pt] at (%s,%s) {%s};"
                     % (coul.get((i, j), "otInk"), pol, f((X[j] + X[j + 1]) / 2), f(-(i + .5) * h), t))
    return s, W, nr * h


def frise(blocs, y=0.0, h=.5, ech=.05):
    """Blocs (durée, fond, trait, texte intérieur) côte à côte ; renvoie (code, abscisses des bords)."""
    s, x, bords = [], 0.0, [0.0]
    for d, fond, trait, t in blocs:
        w = d * ech
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)))
        s.append(r"\draw[%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (trait, f(x), f(y), f(x + w), f(y + h)))
        if t:
            s.append(r"\node[font=\small,text=%s] at (%s,%s) {%s};" % (trait, f(x + w / 2), f(y + h / 2), t))
        x += w
        bords.append(x)
    return s, bords


# ================================================================== QUIZ 1 : l'épreuve et les automatismes
def a1_corrige():
    s, b = frise([(20, "otGreen!22", G, r"P1"), (100, "otSky", N, r"Partie 2")])
    s += [r"\node[anchor=north,font=\otRegular\footnotesize,text=otMuted] at (%s,-.06) {%s};" % (f(x), t)
          for x, t in ((b[0], "0"), (b[2], "2 h"))]
    s.append(r"\node[anchor=south,font=\otRegular\footnotesize,text=otGreenDark] at (%s,.56) {20 min};" % f(b[1]))
    s += notes(-.05, -.5, [(r"Partie 1 : $20$ min, $6$ points, sans calculatrice ;", "noteV"),
                           (r"les copies sont ramassées au bout de $20$ min.", "noteV"),
                           (r"Partie 2 : 1 h 40, $14$ points, avec calculatrice.", "noteN")])
    return figure(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    s, b = frise([(12, "otSky", N, r"$12$ points : les exercices"), (2, "otGreen!22", G, r"$2$")], ech=.42)
    s += [r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-.1) -- (%s,-.1);" % f(b[-1]),
          r"\node[anchor=north,font=\small,text=otInk] at (%s,-.28) {partie 2 : $14$ points};" % f(b[-1] / 2)]
    s += notes(-.05, -.85, [(r"$2$ points pour la rédaction et la clarté", "noteV"),
                            (r"des raisonnements.", "noteV")])
    return figure(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    s = liste_verdicts([(r"$-6 + 4 \times 3 = -6 + 12 = 6$", True),
                        (r"$\dfrac{3}{4} - \dfrac{1}{8} = \dfrac{6}{8} - \dfrac{1}{8} = \dfrac{5}{8}$", True),
                        (r"$3^2 \times 3^5 = 9^7$ : faux, c'est $3^7$", False),
                        (r"$0{,}000\,58 = 5{,}8 \times 10^{-4}$", True),
                        (r"$90 = 2 \times 3 \times 5$ : faux, $90 = 2 \times 3^2 \times 5$", False)])
    return figure(s)


FIGURES["a3_corrige"] = a3_corrige()


def a4_corrige():
    s, b = frise([(60, "otSky", N, r"$1$ h $= 60$ min"), (24, "otGreen!22", G, r"$24$ min")], ech=.06)
    s += [r"\node[anchor=north,font=\otRegular\footnotesize,text=otMuted] at (%s,-.06) {%s};" % (f(x), t)
          for x, t in zip(b, ("0", "1 h", "1 h 24"))]
    s += notes(-.05, -.5, [(r"$24$ min $= \dfrac{24}{60}$ h $= 0{,}4$ h", "noteV"),
                           (r"donc 1 h 24 min $= 1{,}4$ h.", "noteV")])
    return figure(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    lignes = [["automatisme", "calcul", "résultat"],
              ["image", r"$(-2)^2 - 5$", r"$-1$"],
              ["antécédent", r"$3x - 6 = 9$", r"$5$"],
              ["médiane", r"$2$ ; $4$ ; $6$ ; $7$ ; $9$", r"$6$"],
              ["étendue", r"$8 - (-3)$", r"$11$"]]
    coul = {(i, 2): G for i in range(1, 5)}
    s, W, H = table(lignes, [2.2, 2.8, 1.3], h=.6, coul=coul)
    s += notes(-.05, -H - .15, [(r"Médiane : on range d'abord la série.", "noteN")])
    return figure(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================== QUIZ 2 : résoudre et rédiger
def b1_corrige():
    a, b, c = DONNEES["voile"]
    k = 1.3
    A, B, C = (0.0, 0.0), (b * k, 0.0), (0.0, a * k)
    s = [r"\fill[otGreen!10] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C)),
         r"\draw[otNavy,line width=.9pt,line join=round] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C))]
    s += angle_droit(B, A, C, G, r=.22)
    s += lseg(A, C, r"$1{,}6$ m", 1, d=.15) + lseg(A, B, r"$3$ m", -1, d=.15) + lseg(C, B, r"$3{,}4$ m", 1, d=.14)
    s += notes(-.6, -.6, [(r"$3{,}4^2 = 11{,}56$ et $1{,}6^2 + 3^2 = 2{,}56 + 9 = 11{,}56$", "noteV"),
                          (r"Réciproque du théorème de Pythagore :", "noteV"),
                          (r"le triangle est rectangle.", "noteV")])
    return figure(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    lignes = [["situation", "outil"],
              [r"une longueur,\\un angle connu", r"trigonométrie"],
              [r"lots identiques,\\le plus possible", r"plus grand\\diviseur commun"],
              [r"tarif le plus\\avantageux", r"équation\\ou graphique"],
              [r"deux tirages\\successifs", r"arbre de\\probabilités"]]
    coul = {(i, 1): G for i in range(1, 5)}
    s, W, H = table(lignes, [3.0, 3.0], h=.88, coul=coul)
    return figure(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3(corrige):
    T = DONNEES["trigo"]
    k = .62
    D, E = (0.0, 0.0), (T["DE"] * k, 0.0)
    F = (E[0], T["DE"] * math.tan(math.radians(T["angle"])) * k)
    s = [r"\fill[%s] %s -- %s -- %s -- cycle;" % ("otGreen!10" if corrige else "otSky", P(D), P(E), P(F)),
         r"\draw[otNavy,line width=.9pt,line join=round] %s -- %s -- %s -- cycle;" % (P(D), P(E), P(F))]
    if corrige:
        s.append(r"\draw[%s,line width=1.3pt] %s -- %s;" % (G, P(E), P(F)))
    s += angle_droit(D, E, F, N, r=.22)
    s += arc(D, 0, T["angle"], .75, "otOrange!90!black")
    s.append(r"\node[text=otOrange!80!black,font=\small] at %s {$36^\circ$};"
             % P((1.15 * math.cos(math.radians(T["angle"] / 2)), 1.15 * math.sin(math.radians(T["angle"] / 2)))))
    s += lseg(D, E, r"$7$ m", -1, d=.15)
    s += lseg(E, F, (r"$\approx 5{,}1$ m" if corrige else r"?"), 1, d=.15, coul=G if corrige else "otInk")
    s += pt(D, "D", 200) + pt(E, "E", 340) + pt(F, "F", 60)
    if corrige:
        s += notes(-.3, -.6, [(r"$\tan(\widehat{EDF}) = \dfrac{EF}{DE}$, donc", "noteN"),
                              (r"$EF = 7 \times \tan(36^\circ) \approx 5{,}1$ m.", "noteV")])
    return figure(s)


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


def b4_corrige():
    s = [r"\node[bx,draw=otMuted,fill=otMuted!12,minimum width=2.6cm,minimum height=.95cm,align=right] (ecr) at (1.3,0) {$\sqrt{40}$\\$6{,}324\,555\ldots$};",
         r"\node[bx,draw=otGreenDark,fill=otGreen!16,text=otGreenDark,minimum height=.7cm] (rep) at (5.25,0) {$BC \approx 6{,}3$ cm};",
         r"\draw[fl,otGreenDark] (ecr.east) -- (rep.west);",
         r"\node[anchor=south,font=\footnotesize,text=otGreenDark] at (3.45,.05) {arrondi};"]
    s += notes(-.05, -.75, [(r"Une valeur arrondie s'écrit avec « $\approx$ ».", "noteV"),
                            (r"« $BC = 6{,}3$ cm » est faux : $6{,}3^2 = 39{,}69 \neq 40$.", "noteO")])
    return figure(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    T = DONNEES["tarifs"]
    ux, uy = .4, .026
    nmax, ymax = 14, 120
    s = [r"\draw[otInk,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f((nmax + 1.3) * ux),
         r"\draw[otInk,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (0,%s);" % f((ymax + 12) * uy)]
    for k in range(0, nmax + 1, 2):
        s.append(r"\draw[otInk,line width=.5pt] (%s,0) -- (%s,-.06);" % (f(k * ux), f(k * ux)))
        s.append(r"\node[anchor=north,font=\otRegular\footnotesize,text=otMuted] at (%s,-.07) {%d};" % (f(k * ux), k))
    for v in range(0, ymax + 1, 40):
        s.append(r"\draw[otInk,line width=.5pt] (0,%s) -- (-.06,%s);" % (f(v * uy), f(v * uy)))
        s.append(r"\node[anchor=east,font=\otRegular\footnotesize,text=otMuted] at (-.08,%s) {%d};" % (f(v * uy), v))
    s.append(r"\node[anchor=north east,font=\footnotesize,text=otMuted] at (%s,-.38) {séances};" % f((nmax + 1.3) * ux))
    s.append(r"\node[anchor=south west,font=\footnotesize,text=otMuted] at (.05,%s) {prix (€)};" % f((ymax + 12) * uy))
    xa = ymax / T["A"]
    s.append(r"\draw[otNavy,line width=1.1pt] (0,0) -- (%s,%s);" % (f(xa * ux), f(ymax * uy)))
    s.append(r"\draw[otOrange!85!black,line width=1.1pt] (0,%s) -- (%s,%s);" % (f(T["B_fixe"] * uy), f(nmax * ux), f((T["B_fixe"] + T["B"] * nmax) * uy)))
    s.append(r"\node[anchor=south east,font=\small,text=otNavy] at (%s,%s) {A};" % (f(xa * ux - .22), f(ymax * uy)))
    s.append(r"\node[anchor=west,font=\small,text=otOrange!80!black] at (%s,%s) {B};" % (f(nmax * ux + .06), f((T["B_fixe"] + T["B"] * nmax) * uy)))
    n0 = T["B_fixe"] / (T["A"] - T["B"])
    y0 = T["A"] * n0
    s.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,%s);" % (f(n0 * ux), f(n0 * ux), f(y0 * uy)))
    s.append(r"\fill[otInk] (%s,%s) circle (1.8pt);" % (f(n0 * ux), f(y0 * uy)))
    s.append(r"\draw[%s,line width=2.2pt] (%s,0) -- (%s,0);" % (G, f(11 * ux), f(nmax * ux)))
    s += notes(-.6, -.6, [(r"À $10$ séances, les deux tarifs coûtent $80$ €.", "noteN"),
                          (r"À partir de $11$ séances, B est moins cher.", "noteV")])
    return figure(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================== QUIZ 3 : temps, pièges, jour J
def c1_corrige():
    s = [r"\node[bx,draw=otNavy,fill=otSky,text width=4.3cm] (q) at (0,0) {bloqué depuis plus de $5$ min ?};",
         r"\node[bx,draw=otGreenDark,fill=otGreen!16,text=otGreenDark,text width=4.3cm] (p) at (0,-1.35) {passer à la question suivante};",
         r"\node[bx,draw=otGreenDark,fill=otGreen!16,text=otGreenDark,text width=4.3cm] (r) at (0,-2.7) {revenir à la fin, s'il reste du temps};",
         r"\draw[fl,otGreenDark] (q.south) -- (p.north);",
         r"\node[anchor=west,font=\footnotesize,text=otGreenDark] at (.1,-.68) {oui};",
         r"\draw[fl,otGreenDark] (p.south) -- (r.north);"]
    return figure(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    R = DONNEES["remise"]
    depart = R["solde"] / (1 - R["taux"])
    s = [r"\node[bx,draw=otGreenDark,fill=otGreen!16,text=otGreenDark,minimum width=1.6cm,minimum height=.75cm] (a) at (0,0) {$%s$ €};" % f(depart),
         r"\node[bx,draw=otNavy,fill=otSky,minimum width=1.6cm,minimum height=.75cm] (b) at (4.6,0) {$%s$ €};" % f(R["solde"]),
         r"\draw[fl,otNavy] (a.north east) to[bend left=22] node[above,font=\small,text=otInk] {$\times\, 0{,}8$ ($-20\ \%$)} (b.north west);",
         r"\draw[fl,otGreenDark] (b.south west) to[bend left=22] node[below,font=\small,text=otGreenDark] {$\div\, 0{,}8$} (a.south east);",
         r"\node[anchor=north,font=\footnotesize,text=otMuted] at (0,-.45) {prix de départ};",
         r"\node[anchor=north,font=\footnotesize,text=otMuted] at (4.6,-.45) {prix soldé};"]
    s += notes(-.8, -1.3, [(r"$92 \div 0{,}8 = 115$ € ; contrôle : $115 \times 0{,}8 = 92$.", "noteV"),
                           (r"$92 \times 1{,}2 = 110{,}40$ € est faux : les $20\ \%$", "noteO"),
                           (r"portent sur le prix de départ, pas sur $92$ €.", "noteO")])
    return figure(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    c = 2.2
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(c), f(c)),
         r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(c), f(c)),
         r"\node[anchor=north,font=\small] at (%s,-.06) {$1$ m $= 100$ cm};" % f(c / 2),
         r"\node[anchor=south,font=\small,rotate=90] at (-.06,%s) {$1$ m $= 100$ cm};" % f(c / 2),
         r"\node[align=center,font=\small] at (%s,%s) {$1$ m²\\$= 100 \times 100$\\$= 10\,000$ cm²};" % (f(c / 2), f(c / 2))]
    s += notes(c + .35, c - .05, [(r"$2{,}3$ m²", "noteN"),
                                  (r"$= 2{,}3 \times 10\,000$ cm²", "noteN"),
                                  (r"$= 23\,000$ cm²", "noteN,text=otGreenDark")])
    return figure(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    s = liste_verdicts([(r"2 h 12 min $= 2 + \dfrac{12}{60} = 2{,}2$ h", True),
                        (r"rapport $\dfrac{1}{2}$ : volumes $\times \left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$", True),
                        (r"$x^2 = 81$ a une seule solution : faux, $9$ et $-9$", False),
                        (r"médiane $7$ : faux, rangée $1$ ; $3$ ; $5$ ; $7$ ; $9$ : $5$", False),
                        (r"$1$ m³ $= 100$ L : faux, $1$ m³ $= 1\,000$ L", False)])
    return figure(s)


FIGURES["c4_corrige"] = c4_corrige()


ETAPES_JOUR_J = ["la veille : préparer le matériel", "partie 1 : remplir toutes les cases",
                 "partie 2 : lire tout le sujet", "commencer par l'exercice le plus sûr", "garder $5$ min pour relire"]


def c5_corrige():
    s = [r"\draw[otGreenDark,line width=.9pt] (0,%s) -- (0,%s);" % (f(-.7 * k - .26), f(-.7 * k - .44)) for k in range(len(ETAPES_JOUR_J) - 1)]
    for k, t in enumerate(ETAPES_JOUR_J):
        y = -.7 * k
        s.append(r"\node[circle,fill=otGreenDark,text=white,font=\small\bfseries,inner sep=1.5pt,minimum size=.45cm] at (0,%s) {%d};" % (f(y), k + 1))
        s.append(r"\node[anchor=west,font=\small,text=otGreenDark] at (.4,%s) {%s};" % (f(y), t))
    return figure(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================== ÉPREUVE : le brevet blanc de Malo
def rampe_pts(k=1.1):
    R = DONNEES["rampe"]
    A, B = (0.0, 0.0), (R["AB"] * k, 0.0)
    C = (B[0], R["BC"] * k)
    return A, B, C


def rampe(corrige_ac=None, angle_vert=False, droit_vert=False):
    A, B, C = rampe_pts()
    s = [r"\fill[%s] %s -- %s -- %s -- cycle;" % ("otGreen!10" if (corrige_ac or droit_vert) else "otSky", P(A), P(B), P(C)),
         r"\draw[otNavy,line width=.9pt,line join=round] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C))]
    if corrige_ac:
        s.append(r"\draw[%s,line width=1.4pt] %s -- %s;" % (G, P(A), P(C)))
    s += angle_droit(A, B, C, G if droit_vert else N, r=.15)
    s += lseg(A, B, r"$4{,}5$ m", -1, d=.15)
    s.append(r"\node[anchor=west,text=otInk] at (%s,%s) {$0{,}27$ m};" % (f(B[0] + .12), f(C[1] / 2)))
    if corrige_ac:
        s.append(r"\node[anchor=south,text=otGreenDark] at (%s,%s) {%s};" % (f(A[0] + (C[0] - A[0]) * .45), f(C[1] * .45 + .12), corrige_ac))
    s += pt(A, "A", 180) + pt(B, "B", 300) + pt(C, "C", 90)
    return s


def x_rampe():
    return figure(rampe())


FIGURES["x_rampe"] = x_rampe()


def x1_corrige():
    s, b = frise([(20, "otGreen!22", G, r"P1"), (100, "otSky", N, r"Partie 2")])
    s += [r"\node[anchor=north,font=\otRegular\footnotesize,text=otMuted] at (%s,-.06) {%s};" % (f(x), t)
          for x, t in ((b[0], "8 h 00"), (b[2], "10 h 00"))]
    s.append(r"\node[anchor=south,font=\otRegular\footnotesize,text=otGreenDark] at (%s,.56) {8 h 20};" % f(b[1]))
    s += notes(-.05, -.5, [(r"Partie 1 : $20$ min, puis ramassage des copies,", "noteV"),
                           (r"à 8 h 20 ; partie 2 jusqu'à 10 h 00.", "noteV")])
    return figure(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    etapes = [(r"$5 - 3 \times (2 - 6)$", "parenthèses"), (r"$5 - 3 \times (-4)$", "multiplication"),
              (r"$5 + 12$", "addition"), (r"$17$", None)]
    s = []
    for k, (t, op) in enumerate(etapes):
        fin = k == len(etapes) - 1
        st = "draw=otGreenDark,fill=otGreen!16,text=otGreenDark" if fin else "draw=otNavy,fill=otSky"
        s.append(r"\node[bx,%s,minimum width=2.6cm,minimum height=.55cm] (e%d) at (1.3,%s) {%s};" % (st, k, f(-1.0 * k), t))
    for k, (t, op) in enumerate(etapes[:-1]):
        s.append(r"\draw[fl,otGreenDark] (e%d.south) -- (e%d.north);" % (k, k + 1))
        s.append(r"\node[anchor=west,font=\small,text=otGreenDark] at (1.5,%s) {%s};" % (f(-1.0 * k - .5), op))
    return figure(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = rampe(corrige_ac=r"$AC$ ?", droit_vert=True)
    s += notes(-.3, -.6, [(r"Triangle rectangle en $B$, deux côtés connus,", "noteV"),
                          (r"le troisième cherché : théorème de Pythagore.", "noteV")])
    return figure(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s = rampe(corrige_ac=r"$\approx 4{,}51$ m", droit_vert=True)
    s += notes(-.3, -.6, [(r"$AC^2 = 4{,}5^2 + 0{,}27^2 = 20{,}3229$", "noteN"),
                          (r"$AC = \sqrt{20{,}3229} \approx 4{,}51$ m", "noteV")])
    return figure(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    R = DONNEES["rampe"]
    s, b = frise([(R["min_par_point"], "otGreen!22", G, r"$7$") for _ in range(R["points_ex3"])], ech=.2)
    s += [r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-.1) -- (%s,-.1);" % f(b[-1]),
          r"\node[anchor=north,font=\small,text=otGreenDark] at (%s,-.28) {$4 \times 7 = 28$ min};" % f(b[-1] / 2),
          r"\node[anchor=south,font=\small,text=otInk] at (%s,.58) {un bloc de $7$ min par point};" % f(b[-1] / 2)]
    return figure(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    s = [r"\node[bx,draw=otOrange!80!black,fill=otOrange!10,minimum width=2.7cm,align=right] (r) at (1.35,0) {mode RAD\\$\arctan(0{,}06)$\\$0{,}059\,93$};",
         r"\node[bx,draw=otGreenDark,fill=otGreen!16,text=otGreenDark,minimum width=2.7cm,align=right] (d) at (4.6,0) {mode DEG\\$\arctan(0{,}06)$\\$3{,}433\,6$};"]
    s += notes(-.05, -.95, [(r"En degrés : $\widehat{BAC} \approx 3^\circ$.", "noteV"),
                            (r"Test : $\cos(60^\circ)$ doit afficher $0{,}5$.", "noteN")])
    return figure(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    R = DONNEES["rampe"]
    ac = math.hypot(R["AB"], R["BC"])
    k = 1.05
    s = []
    for i in range(4):
        x0, x1 = i * R["plaque"] * k, (i + 1) * R["plaque"] * k
        fond, trait = ("otGreen!22", G) if i == 3 else ("otSky", N)
        s.append(r"\fill[%s] (%s,0) rectangle (%s,.4);" % (fond, f(x0), f(x1)))
        s.append(r"\draw[%s,line width=.7pt] (%s,0) rectangle (%s,.4);" % (trait, f(x0), f(x1)))
        s.append(r"\node[font=\small,text=%s] at (%s,.2) {$%d$};" % (trait, f((x0 + x1) / 2), i + 1))
    s.append(r"\draw[otOrange!85!black,line width=1.3pt] (0,-.18) -- (%s,-.18);" % f(ac * k))
    s.append(r"\draw[otOrange!85!black,line width=.8pt] (%s,-.3) -- (%s,-.06);" % (f(ac * k), f(ac * k)))
    s.append(r"\node[anchor=north,font=\small,text=otOrange!80!black] at (%s,-.24) {rampe : $4{,}508$ m};" % f(ac * k / 2))
    s += notes(-.05, -.75, [(r"$3$ bandes : $4{,}5$ m, il manque $8$ mm.", "noteO"),
                            (r"$4{,}508 \div 1{,}5 \approx 3{,}005$ : on arrondit", "noteV"),
                            (r"à l'entier supérieur, $4$ bandes.", "noteV")])
    return figure(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    s = liste_verdicts([(r"calculatrice en mode examen, réglée en degrés", True),
                        (r"calculatrice en partie 1 : interdite", False),
                        (r"partie 2 : l'exercice le plus sûr d'abord", True),
                        (r"case vide en partie 1 : à éviter", False),
                        (r"une phrase de conclusion avec l'unité", True)])
    return figure(s)


FIGURES["x8_corrige"] = x8_corrige()
