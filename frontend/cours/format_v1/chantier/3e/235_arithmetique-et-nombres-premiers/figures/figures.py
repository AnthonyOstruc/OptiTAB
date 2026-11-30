# -*- coding: utf-8 -*-
"""Figures de la notion 235 (3e : arithmétique et nombres premiers), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
"""
import math
from sympy import isprime

PREAMBULE_EXTRA = r"""
\tikzset{
  noeudC/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum width=1.05cm,minimum height=.62cm,inner sep=2pt,text=otNavy,font=\bfseries},
  noeudP/.style={draw=otOrange!85!black,fill=otOrange!16,line width=.8pt,rounded corners=3pt,
    minimum width=.7cm,minimum height=.62cm,inner sep=2pt,text=otInk,font=\bfseries},
  branche/.style={otMuted,line width=.7pt},
}
"""


def f(x):
    """Nombre décimal pour TikZ (point décimal, 3 chiffres)."""
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------ rectangles de diviseurs
def rectangles(n, formes, u=0.2):
    """Rangements de n carreaux en rectangles l × h ; formes = [(l, h, couleur), …]."""
    L = [r"\begin{tikzpicture}"]
    y = 0.0
    for (l, h, coul) in formes:
        if l * u > 3.2:            # rectangle long : étiquette au-dessus (figure moins large)
            L.append(rf"\node[anchor=north west,text=otInk,inner sep=1pt] at (0,{f(y)}) {{${n} = {l} \times {h}$}};")
            y -= 0.5 + h * u
            x1, y1 = l * u, y + h * u
            L.append(rf"\fill[{coul}] (0,{f(y)}) rectangle ({f(x1)},{f(y1)});")
            for i in range(1, l):
                L.append(rf"\draw[otNavy!35,line width=.3pt] ({f(i*u)},{f(y)}) -- ({f(i*u)},{f(y1)});")
            for j in range(1, h):
                L.append(rf"\draw[otNavy!35,line width=.3pt] (0,{f(y+j*u)}) -- ({f(x1)},{f(y+j*u)});")
            L.append(rf"\draw[otNavy,line width=.75pt] (0,{f(y)}) rectangle ({f(x1)},{f(y1)});")
            y -= 0.3
            continue
        y -= h * u
        x1, y1 = l * u, y + h * u
        L.append(rf"\fill[{coul}] (0,{f(y)}) rectangle ({f(x1)},{f(y1)});")
        for i in range(1, l):
            L.append(rf"\draw[otNavy!35,line width=.3pt] ({f(i*u)},{f(y)}) -- ({f(i*u)},{f(y1)});")
        for j in range(1, h):
            L.append(rf"\draw[otNavy!35,line width=.3pt] (0,{f(y+j*u)}) -- ({f(x1)},{f(y+j*u)});")
        L.append(rf"\draw[otNavy,line width=.75pt] (0,{f(y)}) rectangle ({f(x1)},{f(y1)});")
        L.append(rf"\node[anchor=west,text=otInk] at ({f(x1+0.18)},{f(y+h*u/2)}) {{${n} = {l} \times {h}$}};")
        y -= 0.3
    divs = sorted({d for (l, h, _) in formes for d in (l, h)})
    txt = ", ".join(f"${d}$" for d in divs)
    L.append(rf"\node[anchor=north west,text=otGreenDark,inner sep=0pt,align=left] at (0,{f(y-0.05)}) "
             rf"{{Diviseurs positifs de ${n}$ :\\ {txt}}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ crible (nombres premiers < 100)
def crible():
    c = 0.86
    L = [r"\begin{tikzpicture}"]
    for n in range(1, 101):
        r, k = divmod(n - 1, 10)
        x0, y0 = k * c, -(r + 1) * c
        if isprime(n):
            L.append(rf"\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x0+c)},{f(y0+c)});")
    L.append(rf"\draw[otRule,line width=.6pt] (0,{f(-10*c)}) grid[step={f(c)}] ({f(10*c)},0);")
    for n in range(1, 101):
        r, k = divmod(n - 1, 10)
        if isprime(n):
            L.append(rf"\draw[otNavy,line width=.9pt] ({f(k*c)},{f(-(r+1)*c)}) rectangle ({f((k+1)*c)},{f(-r*c)});")
    for n in range(1, 101):
        r, k = divmod(n - 1, 10)
        x, y = (k + .5) * c, -(r + .5) * c
        if isprime(n):
            L.append(rf"\node[text=otNavy,font=\otMedium\bfseries\fontsize{{10.5}}{{12}}\selectfont] at ({f(x)},{f(y)}) {{{n}}};")
        else:
            L.append(rf"\node[text=otMuted!75,font=\otRegular\fontsize{{10}}{{12}}\selectfont] at ({f(x)},{f(y)}) {{{n}}};")
    yl = -10 * c - 0.55
    L.append(rf"\fill[otSky] (0,{f(yl-0.2)}) rectangle (0.4,{f(yl+0.2)});")
    L.append(rf"\draw[otNavy,line width=.9pt] (0,{f(yl-0.2)}) rectangle (0.4,{f(yl+0.2)});")
    L.append(rf"\node[anchor=west,text=otInk] at (0.55,{f(yl)}) {{nombre premier ($25$ nombres inférieurs à $100$)}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ arbres de décomposition
def arbre(n, etapes, dx=1.08, dy=0.95, resultat=""):
    """etapes = [(p, quotient), …] : n = p × quotient, puis quotient = p' × …"""
    L = [r"\begin{tikzpicture}"]
    L.append(rf"\node[noeudC] (c0) at ({f(dx)},0) {{{n}}};")
    for i, (p, q) in enumerate(etapes, start=1):
        dernier = i == len(etapes)
        L.append(rf"\node[noeudP] (p{i}) at ({f((i-1)*dx)},{f(-i*dy)}) {{{p}}};")
        style = "noeudP" if dernier else "noeudC"
        L.append(rf"\node[{style}] (c{i}) at ({f((i+1)*dx)},{f(-i*dy)}) {{{q}}};")
        L.append(rf"\draw[branche] (c{i-1}) -- (p{i}); \draw[branche] (c{i-1}) -- (c{i});")
    k = len(etapes)
    L.append(rf"\node[noeudP,minimum width=.45cm,minimum height=.38cm] (lg) at ({f((k+1)*dx - 2.6)},0) {{}};")
    L.append(r"\node[anchor=west,text=otInk] at ($(lg.east)+(.12,0)$) {facteur premier};")
    L.append(rf"\node[anchor=west,text=otGreenDark,font=\large] at (-0.35,{f(-(k)*dy - 1.0)}) {{${resultat}$}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ 47 billes en sachets de 6
def billes():
    e = 0.28                     # pas entre deux billes
    L = [r"\begin{tikzpicture}"]
    w = 2 * e + 0.36             # largeur d'un sachet (2 colonnes × 3 lignes)
    pas = w + 0.22
    for s in range(7):
        x0 = s * pas
        L.append(rf"\draw[otNavy,line width=.8pt,rounded corners=4pt,fill=otSky] ({f(x0)},0) rectangle ({f(x0+w)},{f(3*e+0.36)});")
        for i in range(6):
            L.append(rf"\fill[otNavy] ({f(x0 + 0.33 + (i % 2) * e)},{f(0.33 + (i // 2) * e)}) circle (3.3pt);")
    x0 = 7 * pas + 0.15
    for i in range(5):
        L.append(rf"\fill[otOrange] ({f(x0 + 0.18 + (i % 2) * e)},{f(0.33 + (i // 2) * e)}) circle (3.3pt);")
    H = 3 * e + 0.36
    br = r"decorate,decoration={brace,amplitude=5pt,raise=3pt,mirror}"
    L.append(rf"\draw[otNavy,line width=.7pt,{br}] (0,0) -- ({f(7*pas-0.22)},0);")
    L.append(rf"\node[anchor=north,text=otNavy] at ({f((7*pas-0.22)/2)},-.32) {{$7$ sachets de $6$ billes : $42$}};")
    L.append(rf"\node[anchor=south,text=otOrange!80!black,align=center] at ({f(x0+0.33)},{f(H+0.12)}) {{reste\\$5$}};")
    L.append(rf"\node[anchor=south west,text=otGreenDark] at (0,{f(H+0.95)}) {{$47 = 6 \times 7 + 5$}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ bus toutes les 12 et 18 min
def frise_bus():
    s = 0.068                    # cm par minute
    T = 108
    L = [r"\begin{tikzpicture}"]
    yA, yB = 1.0, 0.5
    for t in range(0, T + 1, 36):
        L.append(rf"\draw[otGreenDark,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] ({f(t*s)},0) -- ({f(t*s)},{f(yA+0.3)});")
    L.append(rf"\draw[otMuted,line width=.7pt,-{{Stealth[length=2.3mm]}}] (0,0) -- ({f(T*s+0.45)},0);")
    L.append(rf"\node[anchor=west,text=otMuted] at ({f(T*s+0.5)},0) {{min}};")
    for t in range(0, T + 1, 6):
        L.append(rf"\draw[otMuted,line width=.5pt] ({f(t*s)},-0.06) -- ({f(t*s)},0.06);")
    for t in range(0, T + 1, 36):
        L.append(rf"\node[anchor=north,text=otGreenDark,font=\otMedium\bfseries\fontsize{{9.5}}{{11}}\selectfont] at ({f(t*s)},-0.14) {{{t}}};")
    for t in range(0, T + 1, 12):
        L.append(rf"\fill[otNavy] ({f(t*s)},{f(yA)}) circle (2.6pt);")
    for t in range(0, T + 1, 18):
        L.append(rf"\fill[otOrange] ({f(t*s)},{f(yB)}) circle (2.6pt);")
    L.append(r"\fill[otNavy] (0.1,2.35) circle (2.6pt);")
    L.append(r"\node[anchor=west,text=otInk] at (0.25,2.35) {ligne A : toutes les $12$ min};")
    L.append(r"\fill[otOrange] (0.1,1.85) circle (2.6pt);")
    L.append(r"\node[anchor=west,text=otInk] at (0.25,1.85) {ligne B : toutes les $18$ min};")
    L.append(r"\node[anchor=north,text=otGreenDark,align=center] at (" + f(54*s) + r",-0.62) {départs communs : toutes les $36$ min};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ dallage 252 × 180
def dallage(corrige):
    k = 5.4 / 252                # cm par cm réel
    W, H = 252 * k, 180 * k
    L = [r"\begin{tikzpicture}"]
    if corrige:
        d = 36 * k
        L.append(rf"\fill[otGreen!14] (0,0) rectangle ({f(W)},{f(H)});")
        for i in range(1, 7):
            L.append(rf"\draw[otGreenDark,line width=.6pt] ({f(i*d)},0) -- ({f(i*d)},{f(H)});")
        for j in range(1, 5):
            L.append(rf"\draw[otGreenDark,line width=.6pt] (0,{f(j*d)}) -- ({f(W)},{f(j*d)});")
        L.append(rf"\fill[otGreen!45] (0,{f(H-d)}) rectangle ({f(d)},{f(H)});")
        L.append(rf"\draw[otGreenDark,line width=.6pt] (0,{f(H-d)}) rectangle ({f(d)},{f(H)});")
    else:
        L.append(rf"\fill[otSky] (0,0) rectangle ({f(W)},{f(H)});")
    L.append(rf"\draw[otNavy,line width=1pt] (0,0) rectangle ({f(W)},{f(H)});")
    # cotes
    L.append(rf"\draw[cote] (0,-0.35) -- ({f(W)},-0.35);")
    L.append(rf"\node[anchor=north,text=otInk] at ({f(W/2)},-0.45) {{$252$ cm}};")
    L.append(rf"\draw[cote] (-0.35,0) -- (-0.35,{f(H)});")
    L.append(rf"\node[anchor=east,text=otInk] at (-0.45,{f(H/2)}) {{$180$ cm}};")
    if corrige:
        L.append(rf"\draw[cote,otGreenDark] (0,{f(H+0.3)}) -- ({f(36*k)},{f(H+0.3)});")
        L.append(rf"\node[anchor=south,text=otGreenDark] at ({f(18*k)},{f(H+0.38)}) {{$36$ cm}};")
        L.append(rf"\node[anchor=south east,text=otGreenDark] at ({f(W)},{f(H+0.38)}) {{$7 \times 5 = 35$ dalles}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ engrenages 24 et 40 dents
def roue(cx, n, r, coul, phase):
    """Roue dentée : n dents trapézoïdales autour d'un cercle de rayon r (cm)."""
    h = 0.17
    pts = []
    for i in range(n):
        a0 = phase + 360 * i / n
        da = 360 / n
        for (a, rr) in ((a0 - 0.30 * da, r), (a0 - 0.18 * da, r + h), (a0 + 0.18 * da, r + h), (a0 + 0.30 * da, r)):
            pts.append(f"({f(cx + rr*math.cos(math.radians(a)))},{f(rr*math.sin(math.radians(a)))})")
    return rf"\draw[{coul},line width=.8pt,fill={coul}!10] " + " -- ".join(pts) + " -- cycle;"


def engrenages():
    r1 = 1.2
    r2 = r1 * 40 / 24
    h = 0.17
    c1, c2 = 0.0, r1 + r2 + h
    L = [r"\begin{tikzpicture}"]
    # petite roue : une dent pointe vers 0°, grande roue : un creux vers 180°
    L.append(roue(c1, 24, r1, "otNavy", 0))
    L.append(roue(c2, 40, r2, "otOrange!85!black", 180 + 360 / 80))
    L.append(rf"\fill[otNavy] ({f(c1)},0) circle (2.4pt);")
    L.append(rf"\fill[otOrange!85!black] ({f(c2)},0) circle (2.4pt);")
    # dents marquées (en vert) au point de contact
    # dents marquées : remplies en vert (petite roue : dent à 0° ; grande roue : dent à 180° + 4,5°)
    for (cx, n, r, a0) in ((c1, 24, r1, 0.0), (c2, 40, r2, 180 + 360 / 80)):
        da = 360 / n
        pts = []
        for (a, rr) in ((a0 - 0.30 * da, r), (a0 - 0.18 * da, r + h), (a0 + 0.18 * da, r + h), (a0 + 0.30 * da, r)):
            pts.append(f"({f(cx + rr*math.cos(math.radians(a)))},{f(rr*math.sin(math.radians(a)))})")
        L.append(r"\fill[otGreenDark] " + " -- ".join(pts) + " -- cycle;")
    # légende (pas de flèche : elle traverserait les dents au point de contact)
    L.append(rf"\fill[otGreenDark] ({f(c1 - 0.9)},{f(r2 + 0.45)}) rectangle ++(0.3,0.3);")
    L.append(rf"\node[anchor=west,text=otGreenDark] at ({f(c1 - 0.5)},{f(r2 + 0.6)}) {{dents marquées, en contact au départ}};")
    L.append(rf"\node[anchor=north,text=otNavy] at ({f(c1)},{f(-r1-0.35)}) {{$24$ dents}};")
    L.append(rf"\node[anchor=north,text=otOrange!80!black] at ({f(c2)},{f(-r2-0.35)}) {{$40$ dents}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES = {
    "diviseurs_36": rectangles(36, [(36, 1, "otSky"), (18, 2, "otGreen!14"), (12, 3, "otOrange!14"),
                                    (9, 4, "otSky"), (6, 6, "otGreen!14")], u=0.16),
    "diviseurs_48": rectangles(48, [(48, 1, "otSky"), (24, 2, "otGreen!14"), (16, 3, "otOrange!14"),
                                    (12, 4, "otSky"), (8, 6, "otGreen!14")], u=0.135),
    "crible_100": crible(),
    "arbre_360": arbre(360, [(2, 180), (2, 90), (2, 45), (3, 15), (3, 5)],
                       resultat=r"360 = 2^3 \times 3^2 \times 5"),
    "arbre_420": arbre(420, [(2, 210), (2, 105), (3, 35), (5, 7)],
                       resultat=r"420 = 2^2 \times 3 \times 5 \times 7"),
    "billes_47": billes(),
    "frise_bus": frise_bus(),
    "dallage_enonce": dallage(False),
    "dallage_corrige": dallage(True),
    "engrenages": engrenages(),
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _q(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def rencontres_voyants():
    k = 6.4 / 462  # 30/11 : 8 cm donnait 1 071 px, petits nombres illisibles sur téléphone
    s = [r"\begin{tikzpicture}"]
    for y, pas, coul, nom in ((1.1, 42, "otNavy", r"voyant 1\\$42$ s"), (0, 66, "otOrange!85!black", r"voyant 2\\$66$ s")):
        s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (%s,%s);" % (_q(y), _q(462 * k + .5), _q(y)))
        s.append(r"\node[anchor=east,text=%s,font=\small,align=right] at (-.15,%s) {%s};" % (coul, _q(y), nom))
        t = 0
        while t <= 462:
            fin = t in (0, 462)
            s.append(r"\fill[%s] (%s,%s) circle (%s);" % ("otGreenDark" if fin else coul, _q(t * k), _q(y), "2.6pt" if fin else "1.8pt"))
            if t and not fin:
                s.append(r"\node[anchor=%s,text=%s,font=\scriptsize] at (%s,%s) {%d};" % ("south" if y > 0 else "north", coul, _q(t * k), _q(y + (.1 if y > 0 else -.1)), t))
            t += pas
    s.append(r"\draw[otGreenDark,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,-.35) -- (%s,1.45);" % (_q(462 * k), _q(462 * k)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,1.5) {$462$ s};" % _q(462 * k))
    s.append(r"\node[anchor=south,text=otGreenDark] at (0,1.5) {$0$};")
    s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.5) {première rencontre : le plus petit\\multiple commun de $42$ et $66$,\\[2pt]$462 = 11 \times 42 = 7 \times 66$};" % _q(231 * k))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def carnets():
    s = [r"\begin{tikzpicture}"]
    w, h = .32, .9
    for i in range(7):
        bleu = i < 4
        fond, bord = ("otNavy!30", "otNavy") if bleu else ("white", "otMuted")
        x = i * .22
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, _q(x), _q(-i * .06), _q(x + w), _q(h - i * .06)))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (.85,-.55) {un carnet :\\$4$ bleues, $3$ blanches};")
    s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (2.3,.35) {$\times 42$ carnets :\\$42 \times 4 = 168$ feuilles bleues\\$42 \times 3 = 126$ feuilles blanches\\[3pt]$4$ et $3$ n'ont aucun facteur commun :\\on ne peut pas faire plus de $42$ carnets};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_rencontres"] = rencontres_voyants()
FIGURES["cours_carnets"] = carnets()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _cases(valeurs, x0=0.0, y0=0.0, w=.62, h=.6, g=.08, styles=None):
    """Rangée de cases ; styles[i] = (fond, bord, texte)."""
    s = []
    for i, v in enumerate(valeurs):
        fond, bord, tx = (styles[i] if styles else ("otSky", "otNavy", "otInk"))
        x = x0 + i * (w + g)
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y0), f(x + w), f(y0 + h)))
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (tx, f(x + w / 2), f(y0 + h / 2), v))
    return s


def _simplif(num, den, droite=None, note=None, griser=True):
    """Fraction écrite avec ses facteurs premiers ; les paires communes (grisées) se simplifient."""
    gris = ("otMuted!18", "otMuted", "otMuted")
    reste = ("otGreen!25", "otGreenDark", "otInk")
    sn, sd = [reste] * len(num), [reste] * len(den)
    if not griser:
        sn, sd = [("otSky", "otNavy", "otInk")] * len(num), [("otSky", "otNavy", "otInk")] * len(den)
    else:
        libres = list(range(len(den)))
        for i, a in enumerate(num):
            for j in libres:
                if den[j] == a:
                    sn[i], sd[j] = gris, gris
                    libres.remove(j)
                    break
    w, g = .55, .1
    L = max(len(num), len(den)) * (w + g) - g
    s = _cases(num, x0=(L - (len(num) * (w + g) - g)) / 2, y0=.5, w=w, g=g, styles=sn)
    s += [r"\draw[otInk,line width=.9pt] (-.1,.3) -- (%s,.3);" % f(L + .1)]
    s += _cases(den, x0=(L - (len(den) * (w + g) - g)) / 2, y0=-.5, w=w, g=g, styles=sd)
    if droite:
        s.append(r"\node[anchor=west,text=otGreenDark] at (%s,.3) {%s};" % (f(L + .3), droite))
    if note:
        s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.7) {%s};" % (PETIT, f(L / 2 + (1.0 if droite else 0)), note))
    return _tz(*s)


def _somme(chiffres, conclusion, coul="otGreenDark"):
    """Chiffres d'un nombre dans des cases reliées par des « + », somme, conclusion dessous."""
    s, w, g = [], .62, .45
    for i, c in enumerate(chiffres):
        x = i * (w + g)
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);" % (f(x), f(x + w)))
        s.append(r"\node[text=otInk] at (%s,.3) {$%s$};" % (f(x + w / 2), c))
        if i < len(chiffres) - 1:
            s.append(r"\node[text=otMuted] at (%s,.3) {$+$};" % f(x + w + g / 2))
    L = len(chiffres) * (w + g) - g
    tot = sum(int(c) for c in chiffres)
    s.append(r"\node[anchor=west,text=%s] at (%s,.3) {$= %d$};" % (coul, f(L + .15), tot))
    s.append(r"\node[anchor=north west,text=%s] at (0,-.2) {%s};" % (coul, conclusion))
    return _tz(*s)


def _droite(a, b, u, pas_grad, points, arcs=None, crochet=None, bas=None, lab_pas=None, avant=()):
    """Droite graduée de a à b ; points = [(v, texte, couleur, 'h'|'b')] ; arcs = [(v1, v2, texte)]."""
    X = lambda v: (v - a) * u
    s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.2mm]}] (-.2,0) -- (%s,0);" % f(X(b) + .4)]
    v = a
    while v <= b:
        s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(X(v)), f(X(v))))
        if lab_pas and (v - a) % lab_pas == 0:
            s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.12) {$%d$};" % (PETIT, f(X(v)), v))
        v += pas_grad
    if crochet:
        c1, c2, txt = crochet
        s.append(r"\draw[otOrange,line width=3pt,opacity=.45] (%s,0) -- (%s,0);" % (f(X(c1)), f(X(c2))))
        if txt:
            s.append(r"\node[anchor=north,text=%s,font=%s] at (%s,-.55) {%s};" % (ORANGE, PETIT, f((X(c1) + X(c2)) / 2), txt))
    for v1, v2, txt in (arcs or []):
        s.append(r"\draw[%s,line width=.6pt,-{Stealth[length=1.5mm]}] (%s,.15) to[bend left=50] (%s,.15);" % (ORANGE, f(X(v1)), f(X(v2))))
        if txt:
            s.append(r"\node[anchor=south,text=%s,font=\otRegular\fontsize{8}{9}\selectfont] at (%s,.5) {%s};" % (ORANGE, f((X(v1) + X(v2)) / 2), txt))
    for v, txt, coul, pos in points:
        s.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (coul, f(X(v))))
        if txt:
            if pos == "h":
                s.append(r"\node[anchor=south,text=%s] at (%s,.15) {%s};" % (coul, f(X(v)), txt))
            else:
                s.append(r"\node[anchor=north,text=%s] at (%s,-.15) {%s};" % (coul, f(X(v)), txt))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.9) {%s};" % (f(X((a + b) / 2)), bas))
    return _tz(*avant, *s)


def _rencontre(p1, p2, n1, n2, fin, u):
    """Deux phénomènes périodiques (multiples de p1 et de p2) jusqu'à leur premier multiple commun « fin »."""
    s = []
    for y, p, coul, nom in ((1.0, p1, "otNavy", n1), (0, p2, ORANGE, n2)):
        s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (%s,%s);" % (f(y), f(fin * u + .5), f(y)))
        s.append(r"\node[anchor=east,text=%s] at (-.15,%s) {%s};" % (coul, f(y), nom))
        t = 0
        while t <= fin:
            fini = t in (0, fin)
            s.append(r"\fill[%s] (%s,%s) circle (%s);" % ("otGreenDark" if fini else coul, f(t * u), f(y), "2.6pt" if fini else "1.9pt"))
            if t and not fini:
                s.append(r"\node[anchor=%s,text=%s,font=%s] at (%s,%s) {%d};" % ("south" if y > 0 else "north", coul, PETIT, f(t * u), f(y + (.1 if y > 0 else -.1)), t))
            t += p
    s.append(r"\draw[otGreenDark,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,-.35) -- (%s,1.35);" % (f(fin * u), f(fin * u)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,1.4) {$%d$};" % (f(fin * u), fin))
    return s


# ---------------------------------------------------------------- cours
_u = .08
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.2mm]}] (-.2,0) -- (%s,0);" % f(100 * _u + .4)]
for _k in range(15):
    _s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(7 * _k * _u), f(7 * _k * _u)))
for _k in range(14):
    _s.append(r"\draw[otNavy,line width=.55pt] (%s,.08) to[bend left=60] (%s,.08);" % (f(7 * _k * _u), f(7 * (_k + 1) * _u)))
_s.append(r"\draw[otOrange,line width=3pt] (%s,0) -- (%s,0);" % (f(98 * _u), f(100 * _u)))
_s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(100 * _u), f(100 * _u)))
_s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.5) -- (%s,.5);" % f(98 * _u))
_s.append(r"\node[anchor=south,text=otNavy] at (%s,.72) {$14$ bonds de $7$ : $7 \times 14 = 98$};" % f(49 * _u))
_s.append(r"\node[anchor=north,text=otMuted,font=%s] at (0,-.12) {$0$};" % PETIT)
_s.append(r"\node[anchor=north east,text=otMuted,font=%s] at (%s,-.12) {$98$};" % (PETIT, f(98 * _u)))
_s.append(r"\node[anchor=north west,text=otMuted,font=%s] at (%s,-.12) {$100$};" % (PETIT, f(100 * _u)))
_s.append(r"\node[anchor=south west,text=%s] at (%s,.12) {reste $2$};" % (ORANGE, f(100 * _u + .1)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.6) {$100 = 7 \times 14 + 2$ avec $2 < 7$};" % f(50 * _u))
FIGURES["tr_cours_division"] = _tz(*_s)
_s = _cases(list("2340"), w=.7, g=.12, styles=[("otSky", "otNavy", "otInk")] * 3 + [("otOrange!20", ORANGE, "otInk")])
_s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otGreenDark,line width=.7pt] (0,.72) -- (%s,.72);" % f(4 * .82 - .12))
_s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.95) {$2 + 3 + 4 + 0 = 9$ : divisible par $3$ et par $9$};" % f(1.58))
_s.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.8mm]}] (%s,-.05) -- (%s,-.5);" % (ORANGE, f(3 * .82 + .35), f(3 * .82 + .35)))
_s.append(r"\node[anchor=north,text=%s] at (%s,-.5) {chiffre des unités $0$ : divisible par $2$, $5$ et $10$};" % (ORANGE, f(2.0)))
FIGURES["tr_cours_criteres"] = _tz(*_s)
FIGURES["tr_cours_irreductible"] = _simplif(["2", "2", "3", "7"], ["2", "3", "5", "5"], droite=r"$= \dfrac{2 \times 7}{5 \times 5} = \dfrac{14}{25}$",
                                           note=r"les facteurs communs $2$ et $3$ se simplifient")

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2139"] = _tz(
    r"\node[draw=%s,line width=.8pt,rounded corners=3pt,align=center,text=otInk,inner sep=6pt,minimum width=3.6cm] at (0,0) {\textcolor{%s}{on regarde le}\\\textcolor{%s}{chiffre des unités}\\[3pt]pour $2$, $5$ et $10$};" % (ORANGE, ORANGE, ORANGE),
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,align=center,text=otInk,inner sep=6pt,minimum width=3.6cm] at (4.4,0) {\textcolor{otGreenDark}{on additionne}\\\textcolor{otGreenDark}{tous les chiffres}\\[3pt]pour $3$ et $9$};")
FIGURES["tr_en2141"] = _tz(r"\node[noeudC] (c0) at (1.08,0) {420};", r"\node[noeudP] (p1) at (0,-.95) {2};",
                           r"\node[noeudC] (c1) at (2.16,-.95) {?};", r"\draw[branche] (c0) -- (p1); \draw[branche] (c0) -- (c1);",
                           r"\node[anchor=west,text=otMuted,font=%s,align=left] at (3.0,-.5) {on divise par $2$,\\puis on recommence};" % PETIT)
FIGURES["tr_en2192"] = _droite(60, 140, .1, 10, [], crochet=(70, 130, r"de $70$ à $130$, bornes comprises"), lab_pas=10)
_s = []
for _i in range(47):
    _r, _c = divmod(_i, 8)
    _s.append(r"\fill[otNavy] (%s,%s) circle (3.3pt);" % (f(_c * .3), f(1.6 - _r * .3)))
_s.append(r"\node[anchor=north,text=otNavy] at (1.05,-.15) {$47$ billes};")
_s.append(r"\draw[otNavy,line width=.8pt,rounded corners=4pt,fill=otSky] (3.6,.5) rectangle (4.52,1.66);")
for _i in range(6):
    _s.append(r"\fill[otNavy] (%s,%s) circle (3.3pt);" % (f(3.92 + (_i % 2) * .28), f(.77 + (_i // 2) * .3)))
_s.append(r"\node[anchor=north,text=otNavy,align=center] at (4.06,.4) {un sachet :\\$6$ billes};")
FIGURES["tr_en2145"] = _tz(*_s)
FIGURES["tr_en2147"] = _tz(*(_cases(["4", "5"], w=.7, g=.12) + [
    r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt,rounded corners=2pt,fill=otOrange!10] (1.64,0) rectangle (2.34,.6);" % ORANGE,
    r"\node[text=%s] at (1.99,.3) {$a$};" % ORANGE,
    r"\node[anchor=west,text=%s,font=%s] at (2.6,.3) {$a$ : chiffre des unités, de $0$ à $9$};" % (ORANGE, PETIT)]))
FIGURES["tr_en2193"] = _simplif(["2", "2", "2", "2", "3", "3", "7"], ["2", "2", "3", "3", "3", "5"], griser=False,
                                note=r"$F$ écrite avec tous ses facteurs premiers")
FIGURES["tr_en2194"] = _tz(*(_cases(["2", "2", "2", "2"], w=.55) + _cases(["3", "3", "3"], x0=4 * .63 + .3, w=.55,
                             styles=[("otOrange!15", ORANGE, "otInk")] * 3) + [
    r"\node[anchor=south,text=otMuted,font=%s] at (2.45,.7) {$N = 2^4 \times 3^3$ : tous ses facteurs premiers};" % PETIT]))
_s = []
for _k in range(5):
    _s.append(r"\filldraw[fill=otRed!30,draw=otRed!75!black,line width=.6pt,rounded corners=1pt] (%s,%s) rectangle (%s,%s);" % (f(_k * .06), f(_k * .06), f(.9 + _k * .06), f(1.2 + _k * .06)))
    _s.append(r"\filldraw[fill=otNavy!30,draw=otNavy,line width=.6pt,rounded corners=1pt] (%s,%s) rectangle (%s,%s);" % (f(2.0 + _k * .06), f(_k * .06), f(2.9 + _k * .06), f(1.2 + _k * .06)))
_s.append(r"\node[anchor=north,text=otRed!75!black,align=center] at (.57,-.1) {$156$ cartes\\rouges};")
_s.append(r"\node[anchor=north,text=otNavy,align=center] at (2.57,-.1) {$204$ cartes\\bleues};")
_s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (3.4,.65) -- (4.5,.65);")
for _k in range(3):
    _s.append(r"\draw[otGreenDark,line width=.8pt,rounded corners=3pt,dash pattern=on 3pt off 2pt] (%s,.2) rectangle (%s,1.1);" % (f(4.7 + _k * 1.25), f(5.75 + _k * 1.25)))
    _s.append(r"\node[text=otGreenDark] at (%s,.65) {lot};" % f(5.225 + _k * 1.25))
_s.append(r"\node[text=otGreenDark] at (8.55,.65) {$\ldots$};")
_s.append(r"\node[anchor=north,text=otGreenDark,font=%s] at (6.4,.05) {lots tous identiques : combien ?};" % PETIT)
FIGURES["tr_en2153"] = _tz(*_s)
_s = []
for _k, (_t, _c) in enumerate(((r"divisible par $3$", "otGreenDark"), (r"divisible par $8$", "otGreenDark"), (r"pas divisible par $5$", ORANGE))):
    _s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,text=%s,font=%s,minimum width=2.75cm,minimum height=.7cm] at (%s,1.4) {%s};" % (_c, _c, PETIT, f(_k * 3.0), _t))
FIGURES["tr_en2159"] = _droite(90, 160, .1, 10, [], crochet=(100, 150, r"le nombre de Léa est entre $100$ et $150$"), lab_pas=10, avant=_s)

# ---------------------------------------------------------------- corrigés
FIGURES["tr2139_q2"] = _somme(list("2340"), r"$9$ est divisible par $3$ et par $9$ : $2\,340$ aussi")
FIGURES["tr2139_q3"] = _somme(list("731"), r"$11$ n’est pas divisible par $3$ : $731$ non plus", coul=ORANGE)
_s = []
for (_l, _h, _x, _lab) in ((7, 3, 0, r"$21 = 3 \times 7$"), (7, 7, 3.0, r"$49 = 7 \times 7$")):
    _u3 = .3
    _s.append(r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(_x), f(_x + _l * _u3), f(_h * _u3)))
    _s.append(r"\draw[otNavy!35,line width=.3pt] (%s,0) grid[step=%s] (%s,%s);" % (f(_x), f(_u3), f(_x + _l * _u3), f(_h * _u3)))
    _s.append(r"\draw[otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(_x), f(_x + _l * _u3), f(_h * _u3)))
    _s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.12) {%s};" % (f(_x + _l * _u3 / 2), _lab))
_s.append(r"\node[anchor=west,text=otMuted,font=%s,align=left] at (5.4,1.05) {un rectangle d’au moins\\deux lignes : le nombre\\n’est pas premier};" % PETIT)
FIGURES["tr2140_q3"] = _tz(*_s)
FIGURES["tr2141_q4"] = arbre(126, [(2, 63), (3, 21), (3, 7)], resultat=r"126 = 2 \times 3^2 \times 7").replace("(lg) at (1.72,0)", "(lg) at (2.75,0)")
FIGURES["tr2192_q2"] = _droite(60, 140, .1, 10, [(v, r"$%d$" % v, "otGreenDark", "b") for v in (70, 84, 98, 112, 126)],
                               arcs=[(70 + 14 * k, 84 + 14 * k, r"$+14$") for k in range(4)], crochet=(70, 130, None),
                               bas=r"$5$ multiples de $14$ entre $70$ et $130$")
_s = []
for _i in range(25):
    _c = "otGreen!35" if _i < 13 else "otOrange!25"
    _s.append(r"\filldraw[fill=%s,draw=otNavy!45,line width=.4pt] (%s,0) rectangle (%s,.45);" % (_c, f(_i * .3), f((_i + 1) * .3)))
_s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otGreenDark,line width=.7pt] (0,.57) -- (3.9,.57);")
_s.append(r"\node[anchor=south,text=otGreenDark] at (1.95,.78) {encore un paquet de $13$};")
_s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (3.9,.57) -- (7.5,.57);" % ORANGE)
_s.append(r"\node[anchor=south,text=%s] at (5.7,.78) {reste $12 < 13$};" % ORANGE)
_s.append(r"\node[anchor=north,text=otInk] at (3.75,-.15) {le « reste » $25$ dépasse $13$ :};")
_s.append(r"\node[anchor=north,text=otGreenDark] at (3.75,-.65) {$1\,000 = 13 \times 75 + 25 = 13 \times 76 + 12$};")
FIGURES["tr2145_q5"] = _tz(*_s)
_d = [1, 2, 3, 4, 6, 8, 12, 16, 24, 48]
_s = []
for _i, _v in enumerate(_d):
    _s.append(r"\node[draw=otNavy,fill=otSky,line width=.7pt,rounded corners=2pt,minimum width=.62cm,minimum height=.55cm,text=otInk] (d%d) at (%s,0) {$%d$};" % (_i, f(_i * .82), _v))
for _k in range(5):
    _h = .35 + .32 * (4 - _k)
    _x1, _x2 = _k * .82, (9 - _k) * .82
    _s.append(r"\draw[otGreenDark,line width=.7pt] (%s,.3) .. controls (%s,%s) and (%s,%s) .. (%s,.3);" % (f(_x1), f(_x1), f(.3 + _h * 1.3), f(_x2), f(.3 + _h * 1.3), f(_x2)))
_s.append(r"\draw[%s,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,-.5) -- (%s,.45);" % (ORANGE, f(4.5 * .82), f(4.5 * .82)))
_s.append(r"\node[anchor=north,text=%s,font=%s] at (%s,-.5) {$6 \times 6 = 36 < 48$ et $7 \times 7 = 49 > 48$ : on s’arrête après $6$};" % (ORANGE, PETIT, f(4.5 * .82)))
_s.append(r"\node[anchor=south,text=otGreenDark,font=%s] at (%s,1.95) {chaque arc relie deux diviseurs dont le produit vaut $48$};" % (PETIT, f(4.5 * .82)))
FIGURES["tr2146_q3"] = _tz(*_s)
_s = []
_c0 = 1.3
for _a in range(10):
    _s.append(r"\node[text=otInk] at (%s,.35) {$%d$};" % (f(_c0 + _a * .55 + .275), _a))
for _r, (_nom, _ok_) in enumerate(((r"par $2$", lambda a: a % 2 == 0), (r"par $3$", lambda a: (9 + a) % 3 == 0), (r"par $6$", lambda a: a % 2 == 0 and (9 + a) % 3 == 0))):
    _y = -(_r + 1) * .55
    _s.append(r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(_c0 - .1), f(_y + .275), _nom))
    for _a in range(10):
        _x = _c0 + _a * .55
        _vert = _r == 2 and _ok_(_a)
        _s.append(r"\filldraw[fill=%s,draw=otNavy!40,line width=.4pt] (%s,%s) rectangle (%s,%s);" % ("otGreen!40" if _vert else ("otSky" if _ok_(_a) else "white"), f(_x), f(_y), f(_x + .55), f(_y + .55)))
        if _ok_(_a):
            _s.append(r"\fill[%s] (%s,%s) circle (2.6pt);" % ("otGreenDark" if _r == 2 else "otNavy", f(_x + .275), f(_y + .275)))
_s.append(r"\node[anchor=south,text=otMuted,font=%s] at (%s,.65) {valeur de $a$};" % (PETIT, f(_c0 + 2.75)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-1.8) {divisible par $6$ : par $2$ ET par $3$, donc $a = 0$ ou $a = 6$};" % f(_c0 + 2.75))
FIGURES["tr2147_q3"] = _tz(*_s)
FIGURES["tr2193_q1"] = _simplif(["2", "2", "2", "2", "3", "3", "7"], ["2", "2", "3", "3", "3", "5"],
                                droite=r"$= \dfrac{2^2 \times 7}{3 \times 5} = \dfrac{28}{15}$", note=r"deux $2$ et deux $3$ se simplifient")
_s = []
_paires = [("2", "2"), ("2", "2"), ("3", "3"), ("3", "3")]
_x = 0.0
for _k, (_p, _q2) in enumerate(_paires):
    for _j, _v in enumerate((_p, _q2)):
        _ajout = _k == 3 and _j == 1
        _st = ("otGreen!35", "otGreenDark", "otGreenDark") if _ajout else (("otOrange!15", ORANGE, "otInk") if _v == "3" else ("otSky", "otNavy", "otInk"))
        _s += _cases([_v], x0=_x + _j * .6, w=.55, styles=[_st])
    _s.append(r"\draw[decorate,decoration={brace,amplitude=3pt,mirror},otMuted,line width=.6pt] (%s,-.1) -- (%s,-.1);" % (f(_x), f(_x + 1.15)))
    _x += 1.55
_s.append(r"\node[anchor=south,text=otGreenDark,font=%s] at (%s,.7) {facteur $3$ ajouté};" % (PETIT, f(3 * 1.55 + .875)))
_s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.4) {par paires : tous les exposants deviennent pairs};" % (PETIT, f(2.9)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.95) {$N \times 3 = 2^4 \times 3^4 = (2^2 \times 3^2)^2 = 36^2 = 1\,296$};" % f(2.9))
FIGURES["tr2194_q2"] = _tz(*_s)
_s = []
_cols = ["2", "3", "7"]
_rows = [(r"$84$", [2, 1, 1], "otNavy", ""), (r"$126$", [1, 2, 1], "otNavy", ""),
         (r"le plus petit", [1, 1, 1], "otGreenDark", r"$2 \times 3 \times 7 = 42$"),
         (r"le plus grand", [2, 2, 1], ORANGE, r"$2^2 \times 3^2 \times 7 = 252$")]
_s.append(r"\node[anchor=east,text=otMuted,font=%s] at (2.55,.45) {exposant de :};" % PETIT)
for _j, _c in enumerate(_cols):
    _s.append(r"\node[text=otMuted] at (%s,.45) {$%s$};" % (f(3.2 + _j * 1.1), _c))
for _i, (_lab, _ex, _coul, _res) in enumerate(_rows):
    _y = -_i * .6
    _s.append(r"\node[anchor=east,text=%s] at (2.55,%s) {%s};" % (_coul, f(_y), _lab))
    for _j, _e in enumerate(_ex):
        _s.append(r"\node[draw=%s,line width=.6pt,rounded corners=2pt,minimum width=.8cm,minimum height=.45cm,text=%s] at (%s,%s) {$%d$};" % (_coul, _coul, f(3.2 + _j * 1.1), f(_y), _e))
    if _res:
        _s.append(r"\node[anchor=west,text=%s] at (5.95,%s) {%s};" % (_coul, f(_y), _res))
_s.append(r"\draw[otMuted,line width=.5pt] (.6,-.9) -- (9.1,-.9);")
_s.append(r"\node[anchor=north,text=otMuted,font=%s,align=center] at (4.6,-2.15) {plus grand diviseur commun : $42$\\plus petit multiple commun : $252$};" % PETIT)
FIGURES["tr2195_q4"] = _tz(*_s)
_u4 = .045
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.2mm]}] (-.2,0) -- (%s,0);" % f(180 * _u4 + .4)]
for _k, _h in enumerate(["9 h 00", "9 h 36", "10 h 12", "10 h 48", "11 h 24", "12 h 00"]):
    _x = 36 * _k * _u4
    _s.append(r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % f(_x))
    _s.append(r"\node[anchor=north,text=otInk,font=%s] at (%s,-.15) {%s};" % (PETIT, f(_x), _h))
    _s.append(r"\node[circle,draw=otGreenDark,line width=.7pt,inner sep=1.2pt,text=otGreenDark,font=%s] at (%s,.5) {%d};" % (PETIT, f(_x), _k + 1))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.7) {un départ commun toutes les $36$ min : $6$ départs};" % f(90 * _u4))
FIGURES["tr2196_q4"] = _tz(*_s)
_s = [r"\draw[otGreenDark,line width=.8pt,rounded corners=4pt,dash pattern=on 3pt off 2pt] (-.2,-.25) rectangle (5.65,1.55);",
      r"\node[anchor=south west,text=otGreenDark,font=%s] at (-.2,1.6) {un lot};" % PETIT]
for _k in range(13):
    _s.append(r"\filldraw[fill=otRed!30,draw=otRed!75!black,line width=.4pt] (%s,.85) rectangle (%s,1.3);" % (f(_k * .23), f(_k * .23 + .18)))
for _k in range(17):
    _s.append(r"\filldraw[fill=otNavy!30,draw=otNavy,line width=.4pt] (%s,0) rectangle (%s,.45);" % (f(_k * .23), f(_k * .23 + .18)))
_s.append(r"\node[anchor=west,text=otRed!75!black] at (3.05,1.07) {$13$ rouges};")
_s.append(r"\node[anchor=west,text=otNavy] at (3.95,.22) {$17$ bleues};")
_s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (5.95,.65) {$\times 12$ lots\\[2pt]$12 \times 13 = 156$\\$12 \times 17 = 204$};")
FIGURES["tr2153_q3"] = _tz(*_s)
FIGURES["tr2157_q2"] = _tz(*(_rencontre(24, 40, r"petite roue : $24$", r"grande roue : $40$", 120, .055) + [
    r"\node[anchor=north,text=otGreenDark] at (3.3,-.55) {$120 = 5 \times 24 = 3 \times 40$ : les marques se retrouvent};"]))
FIGURES["tr2158_q3"] = _tz(*(_rencontre(4, 6, r"multiples de $4$", r"multiples de $6$", 12, .5) + [
    r"\node[anchor=north,text=%s] at (3,-.55) {$12$ est divisible par $4$ et par $6$, mais pas par $24$};" % ORANGE]))
FIGURES["tr2159_q3"] = _droite(90, 160, .1, 2, [(120, r"$120$ : finit par $0$", ORANGE, "h"), (144, r"$144$", "otGreenDark", "h")],
                               crochet=(100, 150, None), lab_pas=10,
                               bas=r"multiples de $24$ entre $100$ et $150$ : $120$ et $144$\\seul $144$ n’est pas divisible par $5$")
_r84 = [84 % n for n in range(1, 21)]
_s = [r"\node[anchor=east,text=otInk,font=%s] at (.85,.25) {$n$};" % PETIT, r"\node[anchor=east,text=otInk,font=%s] at (.85,-.25) {reste};" % PETIT]
for _n in range(1, 21):
    _x = 1.0 + (_n - 1) * .42
    _z = _r84[_n - 1] == 0
    _s.append(r"\filldraw[fill=%s,draw=otNavy!40,line width=.4pt] (%s,-.5) rectangle (%s,0);" % ("otGreen!40" if _z else "white", f(_x), f(_x + .42)))
    _s.append(r"\filldraw[fill=otSky,draw=otNavy!40,line width=.4pt] (%s,0) rectangle (%s,.5);" % (f(_x), f(_x + .42)))
    _s.append(r"\node[text=otInk,font=%s] at (%s,.25) {$%d$};" % (PETIT, f(_x + .21), _n))
    _s.append(r"\node[text=%s,font=%s] at (%s,-.25) {$%d$};" % ("otGreenDark" if _z else "otMuted", PETIT, f(_x + .21), _r84[_n - 1]))
_s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (5.2,-.65) {reste nul pour $1$, $2$, $3$, $4$, $6$, $7$, $12$ et $14$ :\\ce sont des diviseurs de $84$};")
FIGURES["tr2150_q3"] = _tz(*_s)
_s = [r"\fill[otSky] (0,0) rectangle (6.3,4.5);",
      r"\draw[otNavy!45,line width=.35pt] (0,0) grid[step=.45] (6.3,4.5);",
      r"\draw[otNavy,line width=.9pt] (0,0) rectangle (6.3,4.5);",
      r"\draw[cote] (0,-.3) -- (6.3,-.3);", r"\node[anchor=north,text=otInk] at (3.15,-.42) {$252$ cm $= 14 \times 18$ cm};",
      r"\draw[cote] (-.4,0) -- (-.4,4.5);", r"\node[coteTexte,anchor=east] at (-.5,2.25) {$180 = 10 \times 18$};",
      r"\node[anchor=north,text=otGreenDark] at (3.15,-.95) {$14 \times 10 = 140$ dalles de $18$ cm};"]
FIGURES["tr2155_q4"] = _tz(*_s)
