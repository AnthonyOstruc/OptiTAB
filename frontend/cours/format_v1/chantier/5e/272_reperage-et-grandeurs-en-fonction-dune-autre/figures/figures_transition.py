# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (mêmes outils : G(), poly(),
nuage(), tableur(), petit(), lst() et les réglages P40, B40… des graphiques des énoncés). Une lecture ciblée par
question. Valeurs recalculées ici ; TRX est relu par verif_transition_272.py.
Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
TRX = {}
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
STY = {"b": ("otSky", "otNavy"), "o": ("otOrange!22", ORF), "v": ("otGreen!25", VERTF)}


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def seg(x0, y, morceaux, H=.55, tirets=()):
    L, x, bords = [], x0, [x0]
    for k, (e, w, st) in enumerate(morceaux):
        fond, bord = STY[st]
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt%s] (%s,%s) rectangle (%s,%s);"
                 % (fond, bord, ",dashed" if k in tirets else "", f(x), f(y), f(x + w), f(y + H)))
        if e:
            L.append(T(x + w / 2, y + H / 2, e))
        x += w
        bords.append(x)
    return L, bords


def acc(x1, x2, y, txt, c=VERTF, dessous=True):
    if dessous:
        return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s) node[midway,below=5pt,text=%s,inner sep=1pt,align=center] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)
    return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s) node[midway,above=5pt,text=%s,inner sep=1pt,align=center] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)


def carte(x, y, txt, etat="neutre", w=2.6, h=.6):
    st = {"neutre": ("otNavy", "otSky", "otInk"), "ok": (VERTF, "otGreen!22", VERTF), "non": (ORF, "otOrange!14", ORF)}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt, c=st[2])]


def grille(x0, y0, largeurs, lignes, h=.55, couleurs=None):
    couleurs = couleurs or {}
    xs = [x0]
    for w in largeurs:
        xs.append(xs[-1] + w)
    R = len(lignes)
    L = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(xs[0]), f(y0), f(xs[1]), f(y0 - R * h))]
    for r, ligne in enumerate(lignes):
        for c, v in enumerate(ligne):
            L.append(T((xs[c] + xs[c + 1]) / 2, y0 - r * h - h / 2, v, c=couleurs.get((r, c), "otInk")))
    for r in range(R + 1):
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xs[0]), f(y0 - r * h), f(xs[-1]), f(y0 - r * h)))
    for x in xs:
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y0 - R * h)))
    return L


def surpasse(pts, style):
    return r"\draw[%s] " % style + " -- ".join("(axis cs:%g,%g)" % p for p in pts) + ";\n"


ASC = DONNEES["ascenseur"]
P_ASC = (r"width=6.6cm, height=4.6cm, xmin=0, xmax=118, ymin=0, ymax=72, xtick=" + lst(10, 110, 10)
         + r", xticklabels={10,20,30,40,50,60,70,80,90,100,}, ytick=" + lst(10, 70, 10) + r", minor y tick num=1")

# ============================================================== cours
FIGURES["cours_lire"] = G(P_ASC, poly(ASC, points=False) + r"""
  \draw[otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}] (axis cs:10,0) -- (axis cs:10,14);
  \draw[otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}] (axis cs:10,15) -- (axis cs:1,15);
  \pv{10}{15}
  \node[vert,anchor=west] at (axis cs:12,8) {\textcircled{1} on monte};
  \node[vert,anchor=west] at (axis cs:30,15) {\textcircled{2} on lit $15$ m};
""", "temps (s)", "hauteur (m)")
FIGURES["cours_chercher"] = G(P_ASC, poly(ASC, points=False) + r"""
  \draw[niveau] (axis cs:0,45) -- (axis cs:80,45);
  \lirex{45}{45} \lirex{80}{45} \pv{45}{45} \pv{80}{45}
  \node[vert,anchor=south west] at (axis cs:2,46) {$45$ m};
  \node[vert,anchor=north west,align=left] at (axis cs:86,62) {deux réponses :\\$45$ s et $80$ s};
""", "temps (s)", "hauteur (m)")
FIGURES["cours_variations"] = G(P_ASC, poly(ASC, points=False)
    + surpasse([(0, 0), (20, 30)], "otGreenDark,line width=2.6pt") + surpasse([(35, 30), (55, 60)], "otGreenDark,line width=2.6pt")
    + surpasse([(20, 30), (35, 30)], "otNavy,line width=2.6pt") + surpasse([(55, 60), (70, 60)], "otNavy,line width=2.6pt")
    + surpasse([(70, 60), (110, 0)], "otOrange!85!black,line width=2.6pt") + r"""
  \node[vert,anchor=north west] at (axis cs:12,12) {monte};
  \node[bleu,anchor=south east] at (axis cs:30,34) {constante};
  \node[orange,anchor=south west] at (axis cs:92,30) {descend};
  \node[bleu,anchor=south] at (axis cs:62.5,61) {maximum};
""", "temps (s)", "hauteur (m)")
FIGURES["cours_relier"] = (r"\begin{tikzpicture}" + "\n"
    + petit(0, "Nombre d'activités", "otNavy", nuage([(n, 3 + 2 * n) for n in range(0, 5)], "otNavy", 2.1),
            r"on ne relie pas\\($2{,}5$ activités : non)", "otOrange!85!black", "", "€",
            r"xmin=0, xmax=4.8, ymin=0, ymax=30, xtick={1,2,3,4}, ytick={6,12,18,24}")
    + petit(4.9, "Masse accrochée", "otNavy",
            r"\addplot[courbe, domain=0:4.4] {12+3*x};" + "\n" + nuage(DONNEES["ressort"], "otNavy", 2.1),
            r"on relie\\($2{,}5$ kg : oui)", "otGreenDark", "kg", "cm",
            r"xmin=0, xmax=4.8, ymin=0, ymax=30, xtick={1,2,3,4}, ytick={6,12,18,24}")
    + r"\end{tikzpicture}")
FIGURES["cours_tableur_erreur"] = tikz(carte(0, 0, "=12+3A2", "non", w=2.4) + [T(0, -.45, r"le * manque :\\formule refusée", "north", ORF)]
                                       + carte(3.4, 0, "=12+3*A2", "ok", w=2.4) + [T(3.4, -.45, r"formule correcte :\\$L = 12 + 3m$", "north", VERTF)])

# ============================================================== 2940 cuve (V = 2,5 t)
_cuve = [(t, 2.5 * t) for t in (0, 2, 4, 6, 8, 12)]
TRX["2940"] = [v for _, v in _cuve]
FIGURES["tr2940_q5"] = G(P40, B40 + nuage(_cuve, "otGreenDark", 2.6) + r"""
  \lirev{8}{20} \lirev{12}{30}
  \node[vert,anchor=north west,align=left] at (axis cs:0.5,28.8) {$8$ min : $20$ L\\$12$ min : $30$ L};
""", "temps (min)", "volume d'eau (L)")
FIGURES["tr2940_q6"] = G(P40, B40 + r"""
  \fill[otGreenDark] (axis cs:0,0) circle (3pt);
  \node[vert,anchor=north west,align=left] at (axis cs:0.5,32.5) {droite qui passe\\par l'origine};
  \node[vert,anchor=north west] at (axis cs:6.3,9) {$5 \div 2 = 30 \div 12 = 2{,}5$};
""", "temps (min)", "volume d'eau (L)")

# ============================================================== 2938 températures
FIGURES["tr2938_q1"] = G(P38, B38 + r"""
  \lirev{10}{9} \pv{10}{9} \lirev{18}{12} \pv{18}{12}
  \node[vert,anchor=north east] at (axis cs:9.6,17.5) {$10$ h : $9$ °C};
  \node[vert,anchor=south west] at (axis cs:18.4,13) {$18$ h : $12$ °C};
""", "heure (h)", "température (°C)")
_temp = DONNEES["temperature"]
FIGURES["tr2938_q4"] = G(P38, B38
    + surpasse([p for p in _temp if p[0] <= 6], "otOrange!85!black,line width=2.6pt")
    + surpasse([p for p in _temp if 6 <= p[0] <= 14], "otGreenDark,line width=2.6pt")
    + surpasse([p for p in _temp if p[0] >= 14], "otOrange!85!black,line width=2.6pt") + r"""
  \node[orange,anchor=north] at (axis cs:3,2.6) {diminue};
  \node[vert,anchor=east] at (axis cs:10.2,13.5) {augmente};
  \node[orange,anchor=south] at (axis cs:21,13) {diminue};
""", "heure (h)", "température (°C)")
FIGURES["tr2938_q5"] = G(P38, B38 + r"""
  \pv{14}{16} \pv{6}{3}
  \draw[niveau] (axis cs:14,16) -- (axis cs:24.8,16);
  \draw[niveau] (axis cs:6,3) -- (axis cs:24.8,3);
  \draw[otGreenDark,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:24.8,3.2) -- (axis cs:24.8,15.8);
  \node[vert,anchor=east] at (axis cs:24.3,4.6) {$16 - 3 = 13$ °C};
""", "heure (h)", "température (°C)")
TRX["2938"] = (dict(_temp)[10], dict(_temp)[18], max(v for _, v in _temp) - min(v for _, v in _temp))


# ============================================================== 2937 parc de loisirs (P = 3 + 2n)
def tr2937_q2():
    k = .45
    L, b = seg(0, 0, [("$3$", 3 * k, "o")] + [("$2$", 2 * k, "v")] * 3)
    L.append(acc(0, b[1], -.05, "entrée", ORF))
    L.append(acc(b[1], b[-1], -.05, r"$2$ € par activité : $2n$"))
    L.append(T(b[-1] + .15, .275, r"$n = 3$ : $3 + 2 \times 3 = 9$ €", "west", VERTF))
    return tikz(L)


def tr2937_q6():
    k = .42
    L, b = seg(0, 0, [("$3$", 3 * k, "o")] + [("$2$", 2 * k, "v")] * 4 + [("$1$", 1 * k, "b")], tirets=(5,))
    L.append(acc(0, b[-1], .6, r"budget : $12$ €", "otNavy", dessous=False))
    L.append(acc(0, b[-2], -.05, r"$4$ activités : $3 + 2 \times 4 = 11$ €"))
    L.append(T(b[-1] + .12, .275, r"reste $1$ €", "west", "otNavy"))
    TRX["2937"] = (3 + 2 * 4, 12 - 11, 3 + 2 * 5)
    return tikz(L)


FIGURES["tr2937_q2"] = tr2937_q2()
FIGURES["tr2937_q6"] = tr2937_q6()


# ============================================================== 2946 carré (A = c²)
def tr2946_q2():
    u = .3
    L, x = [], 0.0
    for c in (1, 2, 3, 4):
        L.append(r"\fill[otGreen!25] (%s,0) rectangle (%s,%s);" % (f(x), f(x + c * u), f(c * u)))
        L.append(r"\draw[otNavy!45,line width=.3pt,step=%s,shift={(%s,0)}] (0,0) grid (%s,%s);" % (f(u), f(x), f(c * u), f(c * u)))
        L.append(r"\draw[otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(x), f(x + c * u), f(c * u)))
        L.append(T(x + c * u / 2, -.12, r"$c = %d$\\$A = %d$" % (c, c * c), "north", VERTF))
        x += c * u + .75
    TRX["2946_q2"] = [c * c for c in range(6)]
    return tikz(L)


FIGURES["tr2946_q2"] = tr2946_q2()
FIGURES["tr2946_q6"] = G(P46, r"""
  \addplot[courbe, domain=0:5.1, samples=120] {x^2};
""" + nuage(DONNEES["carre"], "otNavy") + r"""
  \draw[prolong] (axis cs:0,0) -- (axis cs:5.2,5.2);
  \node[orange,anchor=west] at (axis cs:3.3,2.2) {droite par $(1\ ;\ 1)$};
  \node[vert,anchor=north west,align=left] at (axis cs:0.3,26.6) {pas une droite :\\$1 \div 1 = 1$, $4 \div 2 = 2$};
""", "côté (cm)", "aire (cm²)")

# ============================================================== 2949 vélo
FIGURES["tr2949_q5"] = G(P49, B49 + r"""
  \draw[otGreenDark,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:63,0.15) -- (axis cs:63,5.85);
  \draw[otOrange!85!black,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:63,6.15) -- (axis cs:63,11.85);
  \draw[niveau] (axis cs:20,6) -- (axis cs:63,6);
  \node[vert,anchor=east] at (axis cs:61.5,3) {avant : $6$ km};
  \node[orange,anchor=east] at (axis cs:61.5,7.1) {après : $6$ km};
""", "temps (min)", "distance parcourue (km)")


def tr2949_q6():
    k = .12
    L = []
    La, ba = seg(0, 0, [("$3$ km", 10 * k * 1.5, "v")] * 2)
    Lb, bb = seg(0, -.9, [("$2$ km", 10 * k * 1.5, "o")] * 3)
    L += La + Lb
    L.append(T(-.15, .275, "avant", "east", VERTF))
    L.append(T(-.15, -.625, "après", "east", ORF))
    L.append(T(ba[-1] + .15, .275, r"$20$ min", "west", VERTF))
    L.append(T(bb[-1] + .15, -.625, r"$30$ min", "west", ORF))
    L.append(T(0, -1.15, r"une case $= 10$ min : $3$ km avant, $2$ km après", "north west", "otInk"))
    TRX["2949"] = (6 / 2, 6 / 3)
    return tikz(L)


FIGURES["tr2949_q6"] = tr2949_q6()


# ============================================================== 2944 périmètre (P = 2L + 6)
def tr2944_q1():
    W, H = 3.6, 1.2
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         T(W / 2, H + .05, "$L$", "south", "otNavy"), T(W / 2, -.05, "$L$", "north", "otNavy"),
         T(-.08, H / 2, "$3$", "east", "otNavy"), T(W + .08, H / 2, "$3$", "west", "otNavy"),
         T(W / 2, -.55, r"$P = L + 3 + L + 3 = 2L + 6$", "north", VERTF)]
    return tikz(L)


def tr2944_q3():
    L, h = [], .5
    for k in range(4):
        y = -k * h
        fond = "otGreen!22" if k == 3 else "white"
        L.append(r"\filldraw[fill=%s,draw=otMuted!80,line width=.6pt] (0,%s) rectangle (2.3,%s);" % (fond, f(y), f(y - h)))
        L.append(T(-.12, y - h / 2, "B%d" % (k + 2), "east", "otNavy"))
        L.append(T(1.15, y - h / 2, r"=2*A\textcolor{%s}{%d}+6" % (VERTF if k == 3 else "otInk", k + 2)))
    L.append(r"\draw[otNavy,line width=1.4pt] (0,%s) rectangle (2.3,%s);" % (f(-3 * h), f(-4 * h)))
    L.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (2.65,-.1) -- (2.65,-1.9);")
    L.append(T(2.85, -1.0, r"recopie vers le bas :\\A5 contient $6$\\$2 \times 6 + 6 = 18$", "west", "otNavy"))
    TRX["2944_q3"] = 2 * 6 + 6
    return tikz(L)


FIGURES["tr2944_q1"] = tr2944_q1()
FIGURES["tr2944_q3"] = tr2944_q3()
FIGURES["tr2944_q5"] = G(P44, r"""
  \addplot[courbe, domain=3:8] {2*x+6};
""" + nuage(DONNEES["perimetre"], "otNavy", 2.2) + r"""
  \liry{7}{20} \lirex{7}{20} \pv{7}{20}
  \node[vert,anchor=north west] at (axis cs:0.4,23.6) {$20$ cm : $L = 7$ cm};
""", "longueur (cm)", "périmètre (cm)")
TRX["2944_q5"] = [L for L in range(3, 9) if 2 * L + 6 == 20]


# ============================================================== 2954 kayak
def tr2954_q1():
    k = .3
    L = []
    La, ba = seg(0, 0, [("$6$", 6 * k, "v")] * 2)
    Lb, bb = seg(0, -.9, [("$10$", 10 * k, "o")] + [("$4$", 4 * k, "v")] * 2)
    L += La + Lb
    L.append(T(-.15, .275, "A", "east", "otNavy", r"\bfseries"))
    L.append(T(-.15, -.625, "B", "east", "otNavy", r"\bfseries"))
    L.append(T(ba[-1] + .15, .275, r"$2 \times 6 = 12$ €", "west", VERTF))
    L.append(T(bb[-1] + .15, -.625, r"$10 + 2 \times 4 = 18$ €", "west", VERTF))
    TRX["2954"] = (2 * 6, 10 + 2 * 4, 6 * 5, 10 + 4 * 5, 6 * 3, 10 + 4 * 3, 6 * 7, 10 + 4 * 7, 42 // 6, (42 - 10) // 4)
    return tikz(L)


FIGURES["tr2954_q1"] = tr2954_q1()
FIGURES["tr2954_q2"] = G(P54, B54 + r"""
  \fill[otOrange!85!black] (axis cs:0,0) circle (3pt);
  \fill[otNavy] (axis cs:0,10) circle (3pt);
  \node[orange,anchor=west,align=left] at (axis cs:4.6,9) {$(d_2)$ part de $0$ :\\formule A};
  \node[bleu,anchor=south west,align=left] at (axis cs:0.3,36) {$(d_1)$ part de $10$ € :\\formule B};
""", "durée (h)", "prix (€)")
FIGURES["tr2954_q6"] = G(P54, B54 + r"""
  \draw[niveau] (axis cs:5,0) -- (axis cs:5,52);
  \node[vert,anchor=north east,align=right] at (axis cs:4.8,51) {moins de $5$ h :\\A moins chère};
  \node[vert,anchor=north west,align=left] at (axis cs:5.2,13) {plus de $5$ h :\\B moins chère};
""", "durée (h)", "prix (€)")

# ============================================================== 2956 trajet de Tom
FIGURES["tr2956_q2"] = G(P56, B56 + r"""
  \lirev{4}{400} \pv{4}{400}
  \node[vert,anchor=north west] at (axis cs:0.5,1180) {demi-tour : $4$ min, $400$ m};
""", "temps (min)", "distance à la maison (m)")
FIGURES["tr2956_q3"] = G(P56, B56 + r"""
  \draw[otGreenDark,line width=2.8pt] (axis cs:8,0) -- (axis cs:10,0);
  \node[vert,anchor=south] at (axis cs:9,640) {à la maison :};
  \node[vert,anchor=south] at (axis cs:9,480) {de $8$ à $10$ min};
  \draw[otGreenDark,line width=0.7pt,-{Stealth[length=2mm]}] (axis cs:9,470) -- (axis cs:9,60);
""", "temps (min)", "distance à la maison (m)")


def tr2956_q6():
    k = .0035
    L, b = seg(0, 0, [(r"$400$", 400 * k, "o"), (r"$400$", 400 * k, "o"), (r"$1\,200$ m", 1200 * k, "v")])
    L.append(acc(0, b[1], .6, "aller-retour", ORF, dessous=False))
    L.append(acc(b[2], b[3], .6, "vers le collège", VERTF, dessous=False))
    L.append(acc(0, b[-1], -.05, r"$400 + 400 + 1\,200 = 2\,000$ m"))
    TRX["2956"] = (400 + 400 + 1200, 10 - 8)
    return tikz(L)


FIGURES["tr2956_q6"] = tr2956_q6()


# ============================================================== 2945 bougie (h = 15 - 2t)
def tr2945_q5():
    k = .3
    L, b = seg(0, 0, [("$9$", 9 * k, "v")] + [("$2$", 2 * k, "o")] * 3, tirets=(1, 2, 3))
    L.append(acc(0, b[-1], .6, r"bougie neuve : $15$ cm", "otNavy", dessous=False))
    L.append(T(b[-1] / 2, -.12, r"en $3$ h : $3 \times 2 = 6$ cm brûlés ; il reste $15 - 6 = 9$ cm", "north", VERTF))
    TRX["2945"] = (15 - 2 * 3, 15 - 2 * 8, 15 - 2 * 2.5, (15 - 5) / 2, 15 / 2)
    return tikz(L)


FIGURES["tr2945_q5"] = tr2945_q5()
FIGURES["tr2945_q7"] = G(P45, r"""
  \addplot[courbe, domain=0:7.5] {15-2*x};
""" + nuage(DONNEES["bougie"], "otNavy", 2.4) + r"""
  \fill[otOrange!85!black] (axis cs:0,15) circle (3pt);
  \node[orange,anchor=north west,align=left] at (axis cs:3.6,15.8) {au départ : $15$ cm, pas $0$\\la droite ne passe pas\\par l'origine};
""", "temps (h)", "hauteur (cm)")

# ============================================================== 2952 randonnée
_pr = DONNEES["profil"]
FIGURES["tr2952_q3"] = G(P52, B52
    + surpasse([p for p in _pr if p[0] <= 5], "otGreenDark,line width=2.6pt")
    + surpasse([p for p in _pr if 5 <= p[0] <= 8], "otOrange!85!black,line width=2.6pt")
    + surpasse([p for p in _pr if 8 <= p[0] <= 9], "otNavy,line width=2.6pt")
    + surpasse([p for p in _pr if p[0] >= 9], "otOrange!85!black,line width=2.6pt") + r"""
  \node[vert,anchor=north west] at (axis cs:2.2,1350) {montée};
  \node[orange,anchor=south west] at (axis cs:6.3,1790) {descente};
  \node[bleu,anchor=north] at (axis cs:8.5,1470) {plat};
""", "distance (km)", "altitude (m)", zero=False)
FIGURES["tr2952_q5"] = G(P52, B52 + r"""
  \draw[niveau] (axis cs:0,1200) -- (axis cs:5,1200);
  \pv{0}{1200} \pv{5}{1850}
  \draw[otGreenDark,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:5,1210) -- (axis cs:5,1840);
  \node[vert,anchor=west,align=left] at (axis cs:5.3,1300) {$1\,850 - 1\,200$\\$= 650$ m};
""", "distance (km)", "altitude (m)", zero=False)
FIGURES["tr2952_q6"] = tikz(grille(0, 0, [2.7, 1.0, 1.0, 1.0, 1.0], [
    [r"distance $d$ (km)", "$1$", "$3$", "$5$", "$10$"],
    [r"durée $D$ (min)", "$20$", "$60$", "$100$", "$200$"]], couleurs={(1, c): VERTF for c in range(1, 5)})
    + [r"\draw[otGreenDark,line width=.85pt,-{Stealth[length=2.2mm]}] (6.85,-.25) to[out=0,in=0,looseness=1.6] (6.85,-.85);",
       T(7.3, -.55, r"$\times 20$", "west", VERTF)])


def tr2952_q7():
    k = .028
    L, b = seg(0, 0, [(r"$100$ min", 100 * k, "v"), (r"$30$", 30 * k, "o"), (r"$100$ min", 100 * k, "v")])
    L.append(T(b[1] + 15 * k, .62, "pause", "south", ORF, PETIT))
    L.append(T(b[0], -.12, "9 h", "north", "otNavy"))
    L.append(T(b[-1], -.12, "12 h 50", "north", VERTF))
    L.append(acc(0, b[-1], -.6, r"$200 + 30 = 230$ min $= 3$ h $50$ min"))
    TRX["2952"] = ([20 * d for d in (1, 3, 5, 10)], 200 + 30, divmod(230, 60), 1850 - 1200)
    return tikz(L)


FIGURES["tr2952_q7"] = tr2952_q7()
