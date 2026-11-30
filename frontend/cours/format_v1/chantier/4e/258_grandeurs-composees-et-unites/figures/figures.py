# -*- coding: utf-8 -*-
"""Figures de la notion 258 (4e : grandeurs composées et unités), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Frises des durées (base 60), schémas de trajets (distance, durée, vitesse),
conversion km/h et m/s, robinets et réservoirs (débit), tableau de conversion
des volumes et contenances, cubes (masse volumique), graphique distance-durée,
aquarium et piscine, compteurs, orage, ligne de bus, iceberg.
Bleu marine = données, vert foncé = éléments de réponse (corrigés), orange = repères.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt,text=otMuted},
  route/.style={otNavy,line width=1.6pt},
  fleche/.style={otOrange!90!black,line width=1pt,-{Stealth[length=2.4mm]}},
  flecheV/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]}},
  axe/.style={otMuted,line width=.7pt,-{Stealth[length=2.3mm]}},
  solide/.style={otNavy,line width=.9pt,line join=round},
  cache/.style={otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt},
  eau/.style={fill=otSky},
  ligne/.style={otNavy,line width=1.35pt,line join=round},
  accol/.style={decorate,decoration={brace,amplitude=5pt},otMuted,line width=.7pt},
}
\pgfplotsset{gm/.style={grid=both, minor grid style={otRule!75,line width=0.35pt}, minor tick length=0pt}}
"""

FIGURES = {}
TOLERE = {}
V = "otGreenDark"


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def P(x, y):
    return f"({f(x)},{f(y)})"


def tikz(L, opts="line cap=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(L) + "\n\\end{tikzpicture}"


def vert(s):
    return r"\textcolor{otGreenDark}{" + s + "}"


# ================================================================== FRISES DES DURÉES
def frise(hmax, cm_h, pas_min, majeurs, haut, bas, marque=None):
    """Droite graduée des durées. majeurs : heures décimales des grands traits ;
    haut / bas : étiquettes (heures décimales / minutes) aux grands traits ;
    marque : (heure, texte vert au-dessus, accolade (début, texte) ou None)."""
    L = []
    W = hmax * cm_h
    L.append(rf"\draw[axe] (-0.15,0) -- ({f(W + 0.45)},0);")
    n = int(round(hmax * 60 / pas_min))
    for k in range(n + 1):
        x = k * pas_min / 60 * cm_h
        L.append(rf"\draw[otMuted,line width=.5pt] {P(x, -0.07)} -- {P(x, 0.07)};")
    for h, th, tb in zip(majeurs, haut, bas):
        x = h * cm_h
        L.append(rf"\draw[otNavy,line width=.9pt] {P(x, -0.16)} -- {P(x, 0.16)};")
        L.append(rf"\node[anchor=south,text=otNavy] at {P(x, 0.24)} {{{th}}};")
        L.append(rf"\node[anchor=north,text=otInk] at {P(x, -0.24)} {{{tb}}};")
    if marque:
        h, texte, acc = marque
        x = h * cm_h
        L.append(rf"\fill[otGreenDark] {P(x, 0)} circle (2.4pt);")
        L.append(rf"\node[anchor=south,text=otGreenDark] at {P(x, 0.95)} {{{texte}}};")
        L.append(rf"\draw[otGreenDark,line width=.5pt,dash pattern=on 1.5pt off 1.5pt] {P(x, 0.12)} -- {P(x, 0.9)};")
        if acc:
            x0 = acc[0] * cm_h
            L.append(rf"\draw[accol,otGreenDark] {P(x, -0.95)} -- {P(x0, -0.95)};")
            L.append(rf"\node[anchor=north,text=otGreenDark] at {P((x + x0) / 2, -1.12)} {{{acc[1]}}};")
    return tikz(L)


FIGURES["cours_durees"] = frise(
    1, 5.6, 5, [0, 0.25, 0.5, 0.75, 1],
    [r"$0$ h", r"$0{,}25$ h", r"$0{,}5$ h", r"$0{,}75$ h", r"$1$ h"],
    [r"$0$ min", r"$15$ min", r"$30$ min", r"$45$ min", r"$60$ min"])

FIGURES["ex2642_frise"] = frise(
    2, 2.9, 15, [0, 1, 2], [r"$0$ h", r"$1$ h", r"$2$ h"], [r"$0$ min", r"$60$ min", r"$120$ min"],
    marque=(1.75, r"$1{,}75$ h $= 1$ h $45$ min", (1, r"$0{,}75 \times 60 = 45$ min")))


# ================================================================== SCHÉMA DE TRAJET
def trajet(duree, distance, vitesse, reponse=None, L_cm=5.0, noms=("A", "B")):
    """Route de A à B : durée au-dessus, cote de la distance, vitesse sous la route.
    reponse : texte vert écrit sous le schéma (corrigé)."""
    L = [
        rf"\draw[route] (0,0) -- ({f(L_cm)},0);",
        rf"\node[geoPoint] at (0,0) {{}};",
        rf"\node[geoPoint] at ({f(L_cm)},0) {{}};",
        rf"\node[anchor=east,text=otInk] at (-0.15,0) {{${noms[0]}$}};",
        rf"\node[anchor=west,text=otInk] at ({f(L_cm + 0.15)},0) {{${noms[1]}$}};",
        rf"\draw[cote] (0,0.5) -- ({f(L_cm)},0.5);",
        rf"\draw[otMuted!70,line width=.4pt] (0,0.12) -- (0,0.62) ({f(L_cm)},0.12) -- ({f(L_cm)},0.62);",
        rf"\node[anchor=south,text=otInk] at ({f(L_cm / 2)},0.64) {{distance : {distance}}};",
        rf"\draw[fleche] ({f(L_cm / 2 - 1.1)},-0.32) -- ({f(L_cm / 2 + 1.1)},-0.32);",
        rf"\node[anchor=north,text=otInk] at ({f(L_cm / 2)},-0.48) {{durée : {duree}}};",
        rf"\node[anchor=north,text=otInk] at ({f(L_cm / 2)},-1.06) {{vitesse : {vitesse}}};",
    ]
    if reponse:
        L.append(rf"\node[anchor=north,text=otGreenDark] at ({f(L_cm / 2)},-1.85) {{{reponse}}};")
    return tikz(L)


FIGURES["cours_trajet"] = trajet(r"$t = 3$ h", r"$d = 210$ km", r"$v = \dfrac{d}{t} = \dfrac{210}{3} = 70$ km/h")
FIGURES["ex2644_trajet"] = trajet(r"$2$ h $30$ min", r"$d = $ ? km", r"$80$ km/h")
FIGURES["ex2644_trajet_corrige"] = trajet(r"$2$ h $30$ min $= 2{,}5$ h", vert(r"$d = 200$ km"), r"$80$ km/h",
                                          reponse=r"$d = v \times t = 80 \times 2{,}5 = 200$ km")
FIGURES["ex2662_trajet_corrige"] = trajet(
    r"$4$ h $30$ min (pause : $30$ min)", vert(r"$378$ km"), vert(r"$\dfrac{378}{4{,}5} = 84$ km/h"),
    reponse=r"conduite : $4$ h, soit $\dfrac{378}{4} = 94{,}5$ km/h", noms=(r"\text{Départ}", r"\text{Arrivée}"), L_cm=4.2)


# ================================================================== CONVERSION km/h ⇄ m/s
def conversion():
    L = [
        r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,minimum width=2.6cm,minimum height=1.05cm,align=center] (a) at (0,0) {vitesse\\en m/s};",
        r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,minimum width=2.6cm,minimum height=1.05cm,align=center] (b) at (4.4,0) {vitesse\\en km/h};",
        r"\draw[fleche] (a.north east) to[bend left=28] node[midway,above=2pt,text=otOrange!80!black] {$\times\, 3{,}6$} (b.north west);",
        r"\draw[fleche] (b.south west) to[bend left=28] node[midway,below=2pt,text=otOrange!80!black] {$\div\, 3{,}6$} (a.south east);",
        r"\node[anchor=north,text=otMuted,align=center] at (2.2,-1.55) {$20$ m/s $= 72$ km/h\\$54$ km/h $= 15$ m/s};",
    ]
    return tikz(L)


FIGURES["cours_conversion"] = conversion()


# ================================================================== ROBINETS ET RÉSERVOIRS
def reservoir(W, H, niveau, debit, volume, lignes=(), bonde=None, nom=None):
    """Réservoir ouvert W × H (cm) rempli jusqu'à `niveau` (fraction), robinet à gauche.
    debit : texte du robinet ; volume : texte écrit dans l'eau ; lignes : textes sous le réservoir ;
    bonde : texte de la bonde (écoulement en bas à droite)."""
    h = H * niveau
    L = [
        rf"\fill[otSky] (0,0) rectangle ({f(W)},{f(h)});",
        rf"\draw[otNavy!45,line width=.5pt] (0,{f(h)}) -- ({f(W)},{f(h)});",
        rf"\draw[solide,line width=1.2pt] (0,{f(H)}) -- (0,0) -- ({f(W)},0) -- ({f(W)},{f(H)});",
        # robinet : tuyau horizontal puis bec vers le bas
        rf"\draw[otMuted,line width=4pt] (-1.1,{f(H + 0.75)}) -- (0.55,{f(H + 0.75)}) -- (0.55,{f(H + 0.45)});",
        rf"\fill[otMuted] (-0.55,{f(H + 0.75)}) circle (3.2pt);",
        rf"\draw[otMuted,line width=1.4pt] (-0.55,{f(H + 0.75)}) -- (-0.55,{f(H + 1.05)}) (-0.75,{f(H + 1.05)}) -- (-0.35,{f(H + 1.05)});",
        # filet d'eau
        rf"\draw[otNavy!45,line width=2.2pt] (0.55,{f(H + 0.38)}) -- (0.55,{f(h + 0.02)});",
        rf"\node[anchor=west,text=otInk] at (0.95,{f(H + 0.75)}) {{débit : {debit}}};",
        rf"\node[text=otNavy] at ({f(W / 2 + 0.3)},{f(h / 2)}) {{{volume}}};",
    ]
    if nom:
        L.append(rf"\node[anchor=north,petit] at ({f(W / 2)},-0.12) {{{nom}}};")
    if bonde:
        L += [rf"\draw[otMuted,line width=3pt] ({f(W - 0.5)},0) -- ({f(W - 0.5)},-0.45) -- ({f(W + 0.3)},-0.45);",
              rf"\draw[otNavy!45,line width=2pt] ({f(W + 0.38)},-0.45) -- ({f(W + 0.38)},-0.95);",
              rf"\node[anchor=west,text=otInk] at ({f(W + 0.6)},-0.6) {{bonde : {bonde}}};"]
    y = -0.5 if not bonde else -1.25
    for t in lignes:
        L.append(rf"\node[anchor=north,text=otGreenDark] at ({f(W / 2 + 0.6)},{f(y)}) {{{t}}};")
        y -= 0.62
    return tikz(L)


FIGURES["cours_robinet"] = reservoir(4.2, 2.0, 0.55, r"$15$ L/min", r"cuve de $240$ L",
                                     [r"durée $= \dfrac{240}{15} = 16$ min"])
FIGURES["ex2647_robinet"] = reservoir(5.0, 1.6, 0.6, r"$12$ L/min", r"baignoire de $150$ L")
FIGURES["ex2647_robinet_corrige"] = reservoir(5.0, 1.6, 0.6, r"$12$ L/min", r"baignoire de $150$ L",
                                              [r"$150 \div 12 = 12{,}5$ min $= 12$ min $30$ s"])
FIGURES["ex2659_baignoire"] = reservoir(3.8, 1.6, 0.6, r"$15$ L/min", r"pleine : $180$ L", bonde=r"$6$ L/min")
FIGURES["ex2659_baignoire_corrige"] = reservoir(3.8, 1.6, 0.6, r"$15$ L/min", r"pleine : $180$ L", bonde=r"$6$ L/min",
                                                lignes=[r"débit réel : $15 - 6 = 9$ L/min", r"$180 \div 9 = 20$ min"])


# ================================================================== TABLEAU DE CONVERSION DES VOLUMES
def tableau_volumes(lignes, legende=None, nb_lignes=None):
    """9 colonnes : m³ (3), dm³ (3), cm³ (3). lignes : [[(colonne, texte, couleur)]]."""
    cw, hh = 0.8, 0.6
    n = nb_lignes or max(len(lignes), 1)
    W = 9 * cw
    L = [rf"\fill[otSky] (0,0) rectangle ({f(W)},{f(2 * hh)});"]
    # filets
    L.append(rf"\draw[otNavy,line width=.8pt] (0,{f(-n * hh)}) rectangle ({f(W)},{f(2 * hh)});")
    L.append(rf"\draw[otNavy,line width=.6pt] (0,{f(hh)}) -- ({f(W)},{f(hh)}) (0,0) -- ({f(W)},0);")
    for k in range(1, n):
        L.append(rf"\draw[otRule,line width=.5pt] (0,{f(-k * hh)}) -- ({f(W)},{f(-k * hh)});")
    for j in range(1, 9):
        x = j * cw
        if j % 3 == 0:
            L.append(rf"\draw[otNavy,line width=.6pt] ({f(x)},{f(-n * hh)}) -- ({f(x)},{f(2 * hh)});")
        else:
            L.append(rf"\draw[otRule,line width=.5pt] ({f(x)},{f(-n * hh)}) -- ({f(x)},{f(hh)});")
    for i, u in enumerate(["m³", "dm³", "cm³"]):
        L.append(rf"\node[text=otNavy,font=\otMedium\small] at ({f((3 * i + 1.5) * cw)},{f(1.5 * hh)}) {{{u}}};")
    for j, u in zip(range(3, 9), ["hL", "daL", "L", "dL", "cL", "mL"]):
        L.append(rf"\node[text=otNavy,font=\otRegular\small] at ({f((j + 0.5) * cw)},{f(0.5 * hh)}) {{{u}}};")
    for i, ligne in enumerate(lignes):
        for col, t, c in ligne:
            L.append(rf"\node[text={c}] at ({f((col + 0.5) * cw)},{f(-(i + 0.5) * hh)}) {{${t}$}};")
    if legende:
        L.append(rf"\node[anchor=north,align=center,text=otInk] at ({f(W / 2)},{f(-n * hh - 0.15)}) {{{legende}}};")
    return tikz(L)


I_ = "otInk"
FIGURES["cours_tableau_volumes"] = tableau_volumes(
    [[(2, "1{,}", I_), (3, "2", I_), (4, "0", V), (5, "0", V)]],
    r"$1{,}2$ m³ $= 1\,200$ dm³ $= 1\,200$ L\\{\small trois colonnes par unité de volume}")
FIGURES["ex2646_tableau"] = tableau_volumes([], nb_lignes=2)
FIGURES["ex2646_tableau_corrige"] = tableau_volumes(
    [[(2, "2{,}", I_), (3, "5", I_), (4, "0", V), (5, "0", V)],
     [(5, "0{,}", V), (6, "7", I_), (7, "5", I_), (8, "0", I_)]],
    vert(r"$2{,}5$ m³ $= 2\,500$ L") + r"\quad " + vert(r"$750$ mL $= 0{,}75$ L"))


# ================================================================== CUBES (MASSE VOLUMIQUE)
def cube(x0, a, fond, haut, cote_, masse, nom, rho=None, cote=False):
    dx, dy = 0.45 * a, 0.32 * a
    L = [
        rf"\fill[{fond}] {P(x0, 0)} rectangle {P(x0 + a, a)};",
        rf"\fill[{haut}] {P(x0, a)} -- {P(x0 + dx, a + dy)} -- {P(x0 + a + dx, a + dy)} -- {P(x0 + a, a)} -- cycle;",
        rf"\fill[{cote_}] {P(x0 + a, 0)} -- {P(x0 + a + dx, dy)} -- {P(x0 + a + dx, a + dy)} -- {P(x0 + a, a)} -- cycle;",
        rf"\draw[solide] {P(x0, 0)} rectangle {P(x0 + a, a)};",
        rf"\draw[solide] {P(x0, a)} -- {P(x0 + dx, a + dy)} -- {P(x0 + a + dx, a + dy)} -- {P(x0 + a + dx, dy)} -- {P(x0 + a, 0)};",
        rf"\draw[solide] {P(x0 + a, a)} -- {P(x0 + a + dx, a + dy)};",
        rf"\draw[cache] {P(x0, 0)} -- {P(x0 + dx, dy)} -- {P(x0 + a + dx, dy)} {P(x0 + dx, dy)} -- {P(x0 + dx, a + dy)};",
        rf"\node[anchor=north,text=otNavy] at {P(x0 + (a + dx) / 2, -0.15)} {{{nom}}};",
        rf"\node[anchor=north,text=otInk] at {P(x0 + (a + dx) / 2, -0.7)} {{{masse}}};",
    ]
    if rho:
        L.append(rf"\node[anchor=north,text=otGreenDark] at {P(x0 + (a + dx) / 2, -1.25)} {{{rho}}};")
    if cote:
        L += [rf"\draw[cote] {P(x0 - 0.3, 0)} -- {P(x0 - 0.3, a)};",
              rf"\node[anchor=east,text=otInk] at {P(x0 - 0.38, a / 2)} {{$10$ cm}};"]
    return L


def cubes(corrige):
    a = 1.45
    mats = [("otMuted!40", "otMuted!25", "otMuted!32", r"masse : $7{,}8$ kg", "fer", r"$\rho = 7{,}8$ g/cm³"),
            ("otMuted!14", "otMuted!6", "otMuted!10", r"masse : $2{,}7$ kg", "aluminium", r"$\rho = 2{,}7$ g/cm³"),
            ("otOrange!35", "otOrange!18", "otOrange!26", r"masse : $600$ g", "bois", r"$\rho = 0{,}6$ g/cm³")]
    L = []
    for k, (fo, ha, co, m, nom, rho) in enumerate(mats):
        L += cube(k * 2.55, a, fo, ha, co, m, nom, rho if corrige else None, cote=(k == 0))
    return tikz(L)


FIGURES["ex2648_cubes"] = cubes(False)
FIGURES["ex2648_cubes_corrige"] = cubes(True)


# ================================================================== GRAPHIQUE DISTANCE-DURÉE (2649)
P49 = (r"width=6.2cm, height=5cm, xmin=0, xmax=3.3, ymin=0, ymax=195, "
       r"xtick={0.5,1,1.5,2,2.5,3}, xticklabels={$0{,}5$,$1$,$1{,}5$,$2$,$2{,}5$,$3$}, "
       r"ytick={20,40,60,80,100,120,140,160,180}, yticklabels={,$40$,,$80$,,$120$,,$160$,}, "
       r"minor ytick={10,30,50,70,90,110,130,150,170,190}, "
       r"xlabel={durée (h)}, ylabel={distance (km)}, "
       r"every axis x label/.style={at={(current axis.right of origin)},anchor=north east,yshift=-14pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted}, "
       r"every axis y label/.style={at={(current axis.above origin)},anchor=south west,xshift=2pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted}")
B49 = r"""
  \draw[ligne] (axis cs:0,0) -- (axis cs:1,60) -- (axis cs:1.5,60) -- (axis cs:3,165);
  \fill[otNavy] (axis cs:0,0) circle (2.1pt); \fill[otNavy] (axis cs:1,60) circle (2.1pt);
  \fill[otNavy] (axis cs:1.5,60) circle (2.1pt); \fill[otNavy] (axis cs:3,165) circle (2.1pt);
"""


def graphe(corrige):
    s = r"\begin{tikzpicture}" + "\n" + r"\begin{axis}[otWeb, gm, " + P49 + "]\n" + B49
    if corrige:
        s += r"""
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.62,30) {$60$ km/h};
  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.25,66) {arrêt};
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:2.2,96) {$70$ km/h};
"""
    return s + "\\end{axis}\n\\end{tikzpicture}"


FIGURES["ex2649_trajet"] = graphe(False)
FIGURES["ex2649_trajet_corrige"] = graphe(True)


# ================================================================== ALLER-RETOUR (2650)
def aller_retour(corrige):
    W = 5.6
    L = [
        r"\node[geoPoint] at (0,0) {};",
        rf"\node[geoPoint] at ({f(W)},0) {{}};",
        r"\node[anchor=east,text=otInk] at (-0.15,0) {$A$};",
        rf"\node[anchor=west,text=otInk] at ({f(W + 0.15)},0) {{$B$}};",
        rf"\draw[otNavy,line width=1.1pt,-{{Stealth[length=2.6mm]}}] (0.25,0.38) -- ({f(W - 0.25)},0.38);",
        rf"\draw[otOrange!90!black,line width=1.1pt,-{{Stealth[length=2.6mm]}}] ({f(W - 0.25)},-0.38) -- (0.25,-0.38);",
        rf"\node[anchor=south,text=otNavy] at ({f(W / 2)},0.55) {{aller : $30$ km à $20$ km/h}};",
        rf"\node[anchor=north,text=otOrange!80!black] at ({f(W / 2)},-0.55) {{retour : $30$ km à $30$ km/h}};",
    ]
    if corrige:
        L += [rf"\node[anchor=south,text=otGreenDark] at ({f(W / 2)},1.05) {{durée : $\dfrac{{30}}{{20}} = 1{{,}}5$ h}};",
              rf"\node[anchor=north,text=otGreenDark] at ({f(W / 2)},-1.05) {{durée : $\dfrac{{30}}{{30}} = 1$ h}};",
              rf"\node[anchor=north,text=otGreenDark,font=\bfseries] at ({f(W / 2)},-2.0) {{total : $60$ km en $2{{,}}5$ h}};"]
    return tikz(L)


FIGURES["ex2650_aller_retour"] = aller_retour(False)
FIGURES["ex2650_aller_retour_corrige"] = aller_retour(True)


# ================================================================== PAVÉ AVEC EAU (aquarium, piscine)
def bassin(w, h, d, niveau, la, lb, lc, ln, reponse=None):
    """Pavé w × h (face avant), profondeur d (oblique), eau jusqu'à la fraction `niveau`.
    la : longueur (bas), lb : largeur (oblique), lc : hauteur (gauche), ln : hauteur d'eau (droite)."""
    dx, dy = 0.55 * d, 0.4 * d
    he = h * niveau
    A, B, C, D = (0, 0), (w, 0), (w, h), (0, h)
    E, F, G, H = (dx, dy), (w + dx, dy), (w + dx, h + dy), (dx, h + dy)
    Q = lambda p: P(*p)
    L = [
        # eau : face avant, face droite, surface
        rf"\fill[otSky] {Q(A)} -- {Q(B)} -- {Q(F)} -- {P(w + dx, he + dy)} -- {P(dx, he + dy)} -- {P(0, he)} -- cycle;",
        rf"\fill[otNavy!12] {P(0, he)} -- {P(w, he)} -- {P(w + dx, he + dy)} -- {P(dx, he + dy)} -- cycle;",
        rf"\draw[otNavy!50,line width=.5pt] {P(0, he)} -- {P(w, he)} -- {P(w + dx, he + dy)};",
        rf"\draw[cache] {Q(A)} -- {Q(E)} -- {Q(F)} {Q(E)} -- {Q(H)};",
        rf"\draw[solide] {Q(A)} -- {Q(B)} -- {Q(C)} -- {Q(D)} -- cycle;",
        rf"\draw[solide] {Q(B)} -- {Q(F)} -- {Q(G)} -- {Q(H)} -- {Q(D)} {Q(C)} -- {Q(G)};",
        # cotes
        rf"\draw[cote] (0,-0.3) -- ({f(w)},-0.3);",
        rf"\node[anchor=north,text=otInk] at ({f(w / 2)},-0.36) {{{la}}};",
        rf"\draw[cote] ({f(w + 0.3)},-0.12) -- ({f(w + dx + 0.3)},{f(dy - 0.12)});",
        rf"\node[anchor=north west,text=otInk] at ({f(w + dx / 2 + 0.38)},{f(dy / 2 - 0.12)}) {{{lb}}};",
        rf"\draw[cote] (-0.3,0) -- (-0.3,{f(h)});",
        rf"\node[anchor=east,text=otInk] at (-0.38,{f(h / 2)}) {{{lc}}};",
        rf"\draw[cote,otOrange!90!black] ({f(w + dx + 0.35)},{f(dy)}) -- ({f(w + dx + 0.35)},{f(he + dy)});",
        rf"\node[anchor=west,text=otOrange!80!black] at ({f(w + dx + 0.45)},{f((he) / 2 + dy)}) {{{ln}}};",
    ]
    if reponse:
        L.append(rf"\node[anchor=north,text=otGreenDark] at ({f(w / 2)},-0.95) {{{reponse}}};")
    return tikz(L)


FIGURES["ex2652_aquarium"] = bassin(3.4, 1.9, 1.5, 40 / 45, r"$80$ cm", r"$35$ cm", r"$45$ cm", r"eau : $40$ cm")
FIGURES["ex2652_aquarium_corrige"] = bassin(3.4, 1.9, 1.5, 40 / 45, r"$80$ cm", r"$35$ cm", r"$45$ cm", r"eau : $40$ cm",
                                            reponse=r"$112\,000$ cm³ $= 112$ L")
FIGURES["ex2660_piscine"] = bassin(3.7, 1.1, 1.8, 1.25 / 1.5, r"$10$ m", r"$4$ m", r"$1{,}5$ m", r"eau : $1{,}25$ m")
FIGURES["ex2660_piscine_corrige"] = bassin(3.7, 1.1, 1.8, 1.25 / 1.5, r"$10$ m", r"$4$ m", r"$1{,}5$ m", r"eau : $1{,}25$ m",
                                           reponse=r"$10 \times 4 \times 1{,}25 = 50$ m³")


# ================================================================== COMPTEURS
def compteur(x0, y0, chiffres, decimales, unite, titre, sous_titre=None, couleur="otInk"):
    """Afficheur à tambours : chiffres entiers (chaîne) + décimales (chaîne, sur fond orange)."""
    c, hgt = 0.42, 0.6
    n = len(chiffres) + len(decimales)
    W = n * c + 0.3 + (0.18 if decimales else 0)
    L = [rf"\draw[otNavy,fill=otSky!60,line width=.9pt,rounded corners=4pt] {P(x0, y0)} rectangle {P(x0 + W + 1.0, y0 + hgt + 0.36)};"]
    x = x0 + 0.15
    for k, ch in enumerate(chiffres + decimales):
        if k == len(chiffres):
            L.append(rf"\fill[otInk] {P(x + 0.04, y0 + 0.22)} circle (1.3pt);")
            x += 0.18
        fond = "otOrange!25" if k >= len(chiffres) else "white"
        L.append(rf"\draw[otNavy,fill={fond},line width=.6pt] {P(x, y0 + 0.18)} rectangle {P(x + c - 0.05, y0 + 0.18 + hgt)};")
        L.append(rf"\node[text={couleur},font=\otMedium\large] at {P(x + (c - 0.05) / 2, y0 + 0.18 + hgt / 2)} {{{ch}}};")
        x += c
    L.append(rf"\node[anchor=west,text=otNavy,font=\otMedium] at {P(x + 0.12, y0 + 0.18 + hgt / 2)} {{{unite}}};")
    L.append(rf"\node[anchor=south,text=otNavy] at {P(x0 + (W + 1.0) / 2, y0 + hgt + 0.48)} {{{titre}}};")
    if sous_titre:
        L.append(rf"\node[anchor=north,text=otInk] at {P(x0 + (W + 1.0) / 2, y0 - 0.12)} {{{sous_titre}}};")
    return L


FIGURES["ex2653_compteur"] = tikz(compteur(0, 0, "12458", "0", "kWh", "compteur au début du mois"))
FIGURES["ex2653_compteur_corrige"] = tikz(
    compteur(0, 1.9, "12458", "0", "kWh", "début du mois")
    + compteur(0, 0, "12498", "2", "kWh", "fin du mois", r"$12\,458{,}0 + 40{,}2 = 12\,498{,}2$ kWh", couleur="otGreenDark"))
FIGURES["ex2662_compteurs"] = tikz(
    compteur(0, 0, "45872", "", "km", r"départ à $7$ h $50$ min")
    + compteur(4.0, 0, "46250", "", "km", r"arrivée à $12$ h $20$ min"))


# ================================================================== ORAGE (2657)
def orage(corrige):
    L = [r"\draw[otGreenDark!70,line width=1pt] (-0.6,0) -- (7.0,0);"]
    # observateur (silhouette)
    L += [r"\fill[otNavy] (0,1.12) circle (0.14);",
          r"\draw[otNavy,line width=1.6pt] (0,0.97) -- (0,0.5) (0,0.5) -- (-0.17,0.02) (0,0.5) -- (0.17,0.02) (-0.25,0.8) -- (0.25,0.8);",
          r"\node[anchor=north,petit] at (0,-0.12) {Lucas};"]

    def nuage(xc, yc, pale=False):
        col = "otMuted!20" if pale else "otMuted!40"
        return [rf"\fill[{col}] {P(xc - 0.5, yc)} circle (0.38) {P(xc, yc + 0.22)} circle (0.48) {P(xc + 0.55, yc + 0.02)} circle (0.4) {P(xc + 0.05, yc - 0.12)} circle (0.36);"]

    def eclair(xc, pale=False):
        col = "otOrange!45" if pale else "otOrange"
        return [rf"\draw[{col},line width=1.6pt,line join=bevel] {P(xc + 0.1, 2.05)} -- {P(xc - 0.15, 1.2)} -- {P(xc + 0.12, 1.25)} -- {P(xc - 0.05, 0.1)};"]

    if not corrige:
        x = 6.0
        L += nuage(x, 2.45) + eclair(x)
        L += [rf"\draw[fleche] {P(x - 0.45, 0.7)} -- (0.55,0.7);",
              rf"\node[anchor=south,text=otOrange!80!black] at {P(x / 2, 0.82)} {{son : $340$ m/s}};",
              rf"\draw[cote] (0,-0.75) -- {P(x - 0.05, -0.75)};",
              rf"\node[anchor=north,text=otInk] at {P(x / 2, -0.85)} {{distance ?}};"]
    else:
        x1, x2 = 6.2, 3.2
        L += nuage(x1, 2.45, pale=True) + eclair(x1, pale=True) + nuage(x2, 2.45) + eclair(x2)
        L += [rf"\node[anchor=south,petit] at {P(x1, 3.3)} {{il y a $5$ min}};",
              rf"\node[anchor=south,petit] at {P(x2, 3.3)} {{maintenant}};",
              rf"\draw[cote] (0,-0.75) -- {P(x2 - 0.05, -0.75)};",
              rf"\node[anchor=north,text=otGreenDark] at {P(x2 / 2, -0.85)} {{$340 \times 3 = 1\,020$ m}};",
              rf"\draw[cote] (0,-1.75) -- {P(x1 - 0.05, -1.75)};",
              rf"\node[anchor=north,text=otGreenDark] at {P(x1 / 2, -1.85)} {{$340 \times 6 = 2\,040$ m}};",
              rf"\draw[flecheV] {P(x1 - 0.4, 1.35)} -- {P(x2 + 0.55, 1.35)};",
              rf"\node[anchor=south,text=otGreenDark] at {P((x1 + x2) / 2 + 0.1, 1.45)} {{$1\,020$ m}};"]
    return tikz(L)


FIGURES["ex2657_orage"] = orage(False)
FIGURES["ex2657_orage_corrige"] = orage(True)


# ================================================================== LIGNE DE BUS (2658)
def ligne_bus(corrige):
    xs = [0, 2.5, 5.4, 7.3]
    km = ["$8$ km", "$12$ km", "$5$ km"]
    pas = ["$30$", "$45$", "$20$"]
    pk = ["$240$", "$540$", "$100$"]
    L = [rf"\draw[otNavy,line width=2.4pt] (0,0) -- ({f(xs[-1])},0);"]
    for x, nom in zip(xs, "ABCD"):
        L += [rf"\draw[otNavy,fill=white,line width=1.4pt] {P(x, 0)} circle (0.13);",
              rf"\node[anchor=south,text=otNavy,font=\bfseries] at {P(x, 0.2)} {{${nom}$}};"]
    for k in range(3):
        m = (xs[k] + xs[k + 1]) / 2
        L += [rf"\node[anchor=south,text=otInk] at {P(m, 0.12)} {{{km[k]}}};",
              rf"\node[anchor=north,text=otOrange!80!black,align=center] at {P(m, -0.22)} {{{pas[k]}\\[-1pt]{{\small passagers}}}};"]
        if corrige:
            L.append(rf"\node[anchor=north,text=otGreenDark,align=center] at {P(m, -1.35)} {{{pas[k]} $\times$ {km[k].replace(' km', '')}\\$=$ {pk[k]}}};")
    if corrige:
        L += [rf"\node[anchor=north,text=otGreenDark,font=\bfseries] at {P(xs[-1] / 2, -2.55)} {{total : $880$ passagers-kilomètres}};"]
    return tikz(L)


FIGURES["ex2658_ligne"] = ligne_bus(False)
FIGURES["ex2658_ligne_corrige"] = ligne_bus(True)


# ================================================================== ICEBERG (2661)
def iceberg(corrige):
    haut = [(-0.7, 0), (-0.45, 0.55), (-0.1, 0.85), (0.3, 0.7), (0.6, 0.3), (0.75, 0)]
    bas = [(0.75, 0), (1.5, -0.6), (1.85, -1.6), (1.4, -2.6), (0.4, -3.1), (-0.8, -2.9), (-1.7, -2.0), (-1.75, -0.9), (-1.2, -0.3), (-0.7, 0)]
    L = [r"\fill[otNavy!14] (-2.6,0) rectangle (4.3,-3.4);",
         r"\fill[white] " + " -- ".join(P(*p) for p in haut) + " -- cycle;",
         r"\fill[white] " + " -- ".join(P(*p) for p in bas) + " -- cycle;",
         r"\draw[solide] " + " -- ".join(P(*p) for p in haut[:-1] + bas) + ";",
         r"\draw[otNavy!60,line width=1pt] (-2.6,0) -- (-0.7,0) (0.75,0) -- (4.3,0);",
         r"\node[anchor=north east,petit,text=otNavy] at (4.2,-0.12) {surface de la mer};"]
    if not corrige:
        L += [r"\node[anchor=west,text=otInk] at (1.0,0.55) {partie visible};",
              r"\node[text=otNavy] at (0.05,-1.6) {partie immergée};"]
    else:
        L += [r"\node[anchor=west,text=otGreenDark] at (1.0,0.55) {partie visible : environ $10{,}2$ \%};",
              r"\node[text=otNavy,align=center] at (0.05,-1.6) {partie immergée\\\textcolor{otGreenDark}{environ $89{,}8$ \%}};"]
    return tikz(L)


FIGURES["ex2661_iceberg"] = iceberg(False)
FIGURES["ex2661_iceberg_corrige"] = iceberg(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ================================================================== reprise des schémas (17/11)
def energie():
    u = 1.15
    L = [r"\fill[otOrange!25] (0,0) rectangle (%s,%s);" % (f(3 * u), f(2 * u))]
    for i in range(3):
        for j in range(2):
            L.append(r"\node[text=otInk,font=\small] at (%s,%s) {$1$ kWh};" % (f((i + .5) * u), f((j + .5) * u)))
    L.append(r"\draw[otOrange!85!black,line width=.4pt,step=%s] (0,0) grid (%s,%s);" % (f(u), f(3 * u), f(2 * u)))
    L.append(r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(3 * u), f(2 * u)))
    L.append(r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(3 * u))
    L.append(r"\node[anchor=north,text=otInk] at (%s,-.38) {durée : $3$ h};" % f(1.5 * u))
    L.append(r"\draw[cote] (-.3,0) -- (-.3,%s);" % f(2 * u))
    L.append(r"\node[anchor=east,text=otInk,align=right] at (-.38,%s) {puissance :\\$2$ kW};" % f(u))
    L.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.95) {une case par kW et par heure :\\$E = 2 \times 3 = 6$ kWh};" % f(1.5 * u))
    return tikz(L)


FIGURES["cours_energie"] = energie()
FIGURES["ex2643_q2_corrige"] = trajet(r"$1$ h $30$ min $= 1{,}5$ h", r"$36$ km", vert(r"$v = \dfrac{36}{1{,}5} = 24$ km/h"),
                                      reponse=r"$30$ min, c'est une demi-heure : $0{,}5$ h, et non $0{,}30$ h")


# ================================================================== TRANSITION TEXTE -> IMAGES (30/11)
PREAMBULE_EXTRA += r"""
\tikzset{pt/.style={font=\otRegular\fontsize{8.5}{10}\selectfont}, flg/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}}}
"""
VERT = "otGreenDark"
ORANGE = "otOrange!85!black"


def _boite(nom, x, y, t, c="otNavy", fond="otSky"):
    return r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (%s) at (%s,%s) {%s};" % (
        c, fond, VERT if c == VERT else "otInk", nom, f(x), f(y), t)


def _chaine(vals, ops, note=None, dx=2.7):
    """Boîtes reliées par des flèches légendées ; la dernière en vert."""
    s = []
    for i, v in enumerate(vals):
        der = i == len(vals) - 1
        s.append(_boite("c%d" % i, i * dx, 0, v, VERT if der else "otNavy", "white" if der else "otSky"))
    for i, op in enumerate(ops):
        s.append(r"\draw[flg] (c%d.east) -- node[above,pt,text=%s,inner sep=3pt] {%s} (c%d.west);" % (i, ORANGE, op, i + 1))
    if note:
        s.append(r"\node[anchor=north west,text=%s,pt] at ([yshift=-8pt]c0.south west) {%s};" % (VERT, note))
    return tikz(s)


def _pile(etapes, notes=(), dy=1.1):
    s = []
    for i, (e, c) in enumerate(etapes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};"
                 % (c, VERT if c == VERT else "otInk", i, f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flg] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if i < len(notes) and notes[i]:
            s.append(r"\node[anchor=west,text=%s,pt] at (.25,%s) {%s};" % (ORANGE, f(-dy * i - dy / 2), notes[i]))
    return tikz(s)


def _droite(a, b, u, grads, lab, points, legende=None):
    """Droite graduée ; points : (valeur, texte, couleur, hauteur, ancre)."""
    X = lambda v: (v - a) * u
    s = [r"\draw[axe] (-.2,0) -- (%s,0);" % f(X(b) + .45)]
    for v in grads:
        s += [r"\draw[otMuted,line width=.5pt] (%s,-.08) -- (%s,.08);" % (f(X(v)), f(X(v))),
              r"\node[anchor=north,text=otMuted,pt] at (%s,-.12) {%s};" % (f(X(v)), lab(v))]
    for v, t, c, h, anc in points:
        s.append(r"\fill[%s] (%s,0) circle (2.5pt);" % (c, f(X(v))))
        if h > .3:
            s.append(r"\draw[%s,line width=.4pt] (%s,.1) -- (%s,%s);" % (c, f(X(v)), f(X(v)), f(h - .04)))
        s.append(r"\node[anchor=%s,text=%s,pt] at (%s,%s) {%s};" % (anc, c, f(X(v)), f(h), t))
    if legende:
        s.append(r"\node[anchor=north west,text=%s] at (-.2,-.6) {%s};" % (VERT, legende))
    return tikz(s)


def _barres_h(items, u, total=None):
    """Barre empilée : items = [(valeur, texte, fond)]."""
    s, x = [], 0.0
    for v, t, fond in items:
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.6);" % (fond, f(x), f(x + v * u)))
        s.append(r"\node[text=otInk,pt] at (%s,.3) {%s};" % (f(x + v * u / 2), t))
        x += v * u
    if total:
        s += [r"\draw[accol] (0,.7) -- (%s,.7);" % f(x), r"\node[anchor=south,text=%s] at (%s,1.0) {%s};" % (VERT, f(x / 2), total)]
    return s


def _energie_rect(P, t, Pt, tt, E):
    """Énergie = puissance x durée : l'aire d'un rectangle."""
    k1, k2 = 2.3, 1.0
    s = [r"\filldraw[fill=otOrange!22,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(t * k1), f(P * k2)),
         r"\node[text=%s] at (%s,%s) {%s};" % (VERT, f(t * k1 / 2), f(P * k2 / 2), E),
         r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(t * k1), r"\node[anchor=north,text=otInk] at (%s,-.38) {durée : %s};" % (f(t * k1 / 2), tt),
         r"\draw[cote] (-.3,0) -- (-.3,%s);" % f(P * k2), r"\node[anchor=east,text=otInk] at (-.38,%s) {%s};" % (f(P * k2 / 2), Pt)]
    return s


# ---------------------------------------------------------------- 2642 : durées
FIGURES["tr2642_q1"] = frise(1, 6.0, 6, [0, .1, .25, .5, .8, 1],
                             [r"$0$", r"$0{,}1$", r"$0{,}25$", r"$0{,}5$", r"$0{,}8$", r"$1$ h"],
                             [r"$0$", r"$6$", r"$15$", r"$30$", r"$48$", r"$60$ min"])
FIGURES["tr2642_q3"] = frise(3, 2.0, 15, [0, 1, 2, 3], [r"$0$ h", r"$1$ h", r"$2$ h", r"$3$ h"], [r"$0$ min", r"$60$ min", r"$120$ min", r"$180$ min"],
                             marque=(2.4, r"$2{,}4$ h $= 2$ h $24$ min", (2, r"$0{,}4 \times 60 = 24$ min")))
FIGURES["tr2642_q4"] = frise(1, 6.0, 5, [0, .25, .5, .75, 1], [r"$0$ h", r"$0{,}25$ h", r"$0{,}5$ h", r"", r"$1$ h"],
                             [r"$0$", r"$15$ min", r"$30$ min", r"$45$ min", r"$60$ min"],
                             marque=(.75, r"$45$ min $= \dfrac{45}{60}$ h $= 0{,}75$ h", None))
FIGURES["tr2642_q5"] = _pile([(r"$3$ h $20$ min", "otNavy"), (r"$3 + \dfrac{1}{3}$ h", "otNavy"), (r"$\dfrac{10}{3}$ h $\approx 3{,}33$ h", VERT)],
                             [r"$20$ min $= \dfrac{20}{60}$ h $= \dfrac{1}{3}$ h", r"en fraction, puis arrondi"], dy=1.35)
FIGURES["tr2642_q6"] = _pile([(r"$2$ h $45$ min + $1$ h $35$ min", "otNavy"), (r"$3$ h $80$ min", "otNavy"), (r"$4$ h $20$ min", VERT)],
                             [r"heures ensemble, minutes ensemble", r"$80$ min $= 1$ h $20$ min"])

# ---------------------------------------------------------------- 2643 à 2645 : vitesses
FIGURES["tr2643_q1"] = trajet(r"$2$ h", r"$150$ km", vert(r"$\dfrac{150}{2} = 75$ km/h"))
FIGURES["tr2643_q3"] = trajet(r"$50$ min $= \tfrac{5}{6}$ h", r"$10$ km", vert(r"$10 \times \dfrac{6}{5} = 12$ km/h"))
FIGURES["tr2643_q4"] = _chaine([r"$5$ m en $10$ min", r"$0{,}5$ m/min", r"$30$ m/h"], [r"$: 10$", r"$\times 60$"], dx=3.0)
FIGURES["tr2643_q6"] = trajet(r"$2$ h $15$ min $= 2{,}25$ h", r"$360$ km", vert(r"$\dfrac{360}{2{,}25} = 160$ km/h"))
FIGURES["tr2644_q3"] = trajet(vert(r"$300 : 120 = 2{,}5$ h $= 2$ h $30$ min"), r"$300$ km", r"$120$ km/h")
FIGURES["tr2644_q5"] = trajet(r"$1$ h $12$ min $= 1{,}2$ h", vert(r"$300 \times 1{,}2 = 360$ km"), r"$300$ km/h")
FIGURES["tr2645_q2"] = _chaine([r"$90$ km/h", r"$25$ m/s"], [r"$\div 3{,}6$"], note=r"$90\,000$ m en $3\,600$ s : $25$ m chaque seconde", dx=3.2)
FIGURES["tr2645_q6"] = _droite(18, 27, .7, [18, 20, 22, 24, 26], lambda v: "$%d$" % v,
                               [(20, r"$1{,}2$ km/min", VERT, .15, "south"), (22.2, r"$80$ km/h", VERT, .7, "south"), (25, r"$25$ m/s", VERT, .15, "south")],
                               legende=r"en m/s : $20 < 22{,}2 < 25$")

# ---------------------------------------------------------------- 2646 à 2648 : volumes, débits, masse volumique
FIGURES["tr2646_q4"] = _chaine([r"$72\,000$ cm³", r"$72$ dm³", r"$72$ L"], [r"$: 1\,000$", r"$1$ dm³ $= 1$ L"], dx=3.0,
                               note=r"$60 \times 30 \times 40 = 72\,000$ cm³")
FIGURES["tr2646_q6"] = _chaine([r"$3$ m³", r"$3\,000$ L", r"$2\,000$ bouteilles"], [r"$\times 1\,000$", r"$: 1{,}5$"], dx=3.1)
FIGURES["tr2647_q3"] = _chaine([r"$12$ L/min", r"$720$ L/h", r"$0{,}72$ m³/h"], [r"$\times 60$", r"$: 1\,000$"], dx=3.0)
FIGURES["tr2647_q4"] = _chaine([r"$86\,400$ gouttes", r"$4\,320$ mL", r"$4{,}32$ L"], [r"$: 20$", r"$: 1\,000$"], dx=3.2,
                               note=r"un jour $= 24 \times 3\,600 = 86\,400$ s, une goutte par seconde")
FIGURES["tr2648_q5"] = _droite(0, 8, .8, [0, 1, 2, 4, 6, 8], lambda v: "$%d$" % v,
                               [(.6, r"bois $0{,}6$", VERT, .15, "south"), (2.7, r"aluminium $2{,}7$", ORANGE, .7, "south"),
                                (7.8, r"fer $7{,}8$", ORANGE, .15, "south")],
                               legende=r"moins de $1$ g/cm³ (l'eau) : flotte ; plus de $1$ : coule")
FIGURES["tr2648_q7"] = _chaine([r"$7{,}8$ g/cm³", r"$7\,800\,000$ g/m³", r"$7\,800$ kg/m³"], [r"$\times 1\,000\,000$", r"$: 1\,000$"], dx=3.4,
                               note=r"$1$ m³ $= 1\,000\,000$ cm³ ; $1$ kg $= 1\,000$ g")

# ---------------------------------------------------------------- 2649 à 2651 : trajets
FIGURES["tr2649_q6"] = frise(3, 2.0, 30, [0, 1, 1.5, 3], [r"$0$", r"$1$ h", r"$1{,}5$ h", r"$3$ h"], [r"", r"$60$ km", r"$60$ km", r"$165$ km"],
                             marque=(1.25, r"pause : $0{,}5$ h", None)).replace(
    r"\end{tikzpicture}", r"\node[anchor=north,text=otGreenDark] at (3,-.85) {conduite : $3 - 0{,}5 = 2{,}5$ h, d'où $\dfrac{165}{2{,}5} = 66$ km/h};" + "\n" + r"\end{tikzpicture}")


def _aller_retour_durees():
    u = 2.4
    s = [r"\filldraw[fill=otOrange!22,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,.6);" % f(1.5 * u),
         r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.6);" % (f(1.5 * u), f(2.5 * u)),
         r"\node[text=otInk,pt] at (%s,.3) {aller : $1{,}5$ h à $20$ km/h};" % f(.75 * u),
         r"\node[text=otInk,pt] at (%s,.3) {retour : $1$ h};" % f(2 * u),
         r"\draw[accol] (0,.7) -- (%s,.7);" % f(2.5 * u),
         r"\node[anchor=south,text=otInk] at (%s,1.0) {$60$ km en $2{,}5$ h : $24$ km/h};" % f(1.25 * u),
         r"\node[anchor=north west,text=%s,pt] at (0,-.12) {il roule plus longtemps à $20$ km/h qu'à $30$ km/h :};" % ORANGE,
         r"\node[anchor=north west,text=%s,pt] at (0,-.55) {la moyenne $25$ km/h ne tient pas compte des durées};" % ORANGE]
    return tikz(s)


FIGURES["tr2650_q5"] = _aller_retour_durees()
FIGURES["tr2651_q1"] = _pile([(r"$2$ h $01$ min $09$ s", "otNavy"), (r"$2 \times 3\,600 + 1 \times 60 + 9$", "otNavy"), (r"$7\,269$ s", VERT)],
                             [r"$1$ h $= 3\,600$ s ; $1$ min $= 60$ s", r"on additionne"])
FIGURES["tr2651_q4"] = _pile([(r"$t = \dfrac{42{,}195}{10} = 4{,}219\,5$ h", "otNavy"), (r"$0{,}219\,5 \times 60 \approx 13{,}17$ min", "otNavy"),
                              (r"$0{,}17 \times 60 \approx 10$ s", "otNavy"), (r"$4$ h $13$ min $10$ s", VERT)],
                             [r"les heures, puis le reste en minutes", r"le reste en secondes", ""], dy=1.35)

# ---------------------------------------------------------------- 2653 à 2656 : énergie, débits, densités
FIGURES["tr2653_q1"] = tikz(_energie_rect(2, 1.5, r"$2$ kW", r"$1{,}5$ h", r"$2 \times 1{,}5 = 3$ kWh")
                            + [r"\node[anchor=north,text=otMuted,pt] at (1.725,-.85) {énergie $=$ puissance $\times$ durée : l'aire du rectangle};"])
FIGURES["tr2653_q4"] = tikz(_barres_h([(24, r"four $24$", "otOrange!22"), (1.8, "", "otGreen!25"), (14.4, r"télé $14{,}4$", "otSky")], .16,
                                      total=r"$24 + 1{,}8 + 14{,}4 = 40{,}2$ kWh")
                            + [r"\draw[otMuted,line width=.4pt] (%s,0) -- (%s,-.35);" % (f(24.9 * .16), f(24.9 * .16)),
                               r"\node[anchor=north,text=otInk,pt] at (%s,-.35) {lampe $1{,}8$};" % f(24.9 * .16)])
FIGURES["tr2654_q1"] = _chaine([r"$9$ L/min", r"$540$ L/h", r"$0{,}54$ m³/h"], [r"$\times 60$", r"$: 1\,000$"], dx=3.0)
FIGURES["tr2654_q2"] = _chaine([r"$6$ m³/h", r"$6\,000$ L/h", r"$100$ L/min"], [r"$\times 1\,000$", r"$: 60$"], dx=3.0)


def _densites():
    lignes = [("Paris", r"$\dfrac{2\,100\,000}{105} = 20\,000$"), ("France", r"$\dfrac{66\,000\,000}{550\,000} = 120$"),
              ("Lozère", r"$\dfrac{77\,000}{5\,170} \approx 14{,}9$")]
    s = []
    for i, (n, t) in enumerate(lignes):
        y = -1.0 * i
        s += [r"\node[anchor=east,text=otNavy] at (-.15,%s) {%s};" % (f(y), n), r"\node[anchor=west,text=%s] at (.1,%s) {%s};" % (VERT, f(y), t)]
    s.append(r"\node[anchor=north west,text=otMuted,pt] at (-1.5,-2.5) {en habitants par km²};")
    return tikz(s)


FIGURES["tr2655_q3"] = _densites()
FIGURES["tr2655_q4"] = _chaine([r"$20\,000$ hab./km²", r"$120$ hab./km²"], [r"$: 166{,}7$"], dx=4.4,
                               note=r"Paris est environ $167$ fois plus dense que la France")
FIGURES["tr2656_q1"] = _pile([(r"$t = \dfrac{60 \text{ kWh}}{7 \text{ kW}} \approx 8{,}571$ h", "otNavy"), (r"$0{,}571 \times 60 \approx 34$ min", "otNavy"),
                              (r"$8$ h $34$ min", VERT)], [r"le reste en minutes", ""], dy=1.4)
FIGURES["tr2656_q5"] = tikz(_barres_h([(3.75, "", "otGreen!35")], .36)
                            + [r"\node[anchor=east,text=otInk,pt] at (-.1,.3) {électrique};",
                               r"\node[anchor=west,text=%s,pt] at (%s,.3) {$3{,}75$ €};" % (VERT, f(3.75 * .36 + .1)),
                               r"\filldraw[fill=otOrange!22,draw=otNavy,line width=.8pt] (0,-.9) rectangle (%s,-.3);" % f(12.025 * .36),
                               r"\node[anchor=east,text=otInk,pt] at (-.1,-.6) {essence};",
                               r"\node[anchor=west,text=%s,pt] at (%s,-.6) {$12{,}03$ € environ};" % (ORANGE, f(12.025 * .36 + .1)),
                               r"\node[anchor=north west,text=otMuted,pt] at (0,-1.05) {prix pour $100$ km};"]).replace(
                                   r"(3.75,0) rectangle", r"(3.75,0) rectangle")

# ---------------------------------------------------------------- 2657 à 2662
FIGURES["tr2657_q4"] = _droite(0, 2400, .0025, [0, 1020, 2040], lambda v: r"$%s$ m" % ("{:,}".format(v).replace(",", r"\,")),
                               [(0, "Lucas", "otNavy", .15, "south"), (2040, r"1re mesure", ORANGE, .15, "south"),
                                (1020, r"5 min plus tard", VERT, .15, "south")],
                               legende=r"l'orage s'est rapproché de $2\,040 - 1\,020 = 1\,020$ m")
FIGURES["tr2658_q7"] = trajet(r"$50$ min $= \tfrac{5}{6}$ h", r"$25$ km", vert(r"$25 \times \dfrac{6}{5} = 30$ km/h"), noms=("A", "D"))
FIGURES["tr2659_q3"] = reservoir(3.8, 1.6, .4, r"$15$ L/min", r"$9 \times 8 = 72$ L", bonde=r"$6$ L/min",
                                 lignes=[r"débit réel : $15 - 6 = 9$ L/min, pendant $8$ min"])
FIGURES["tr2660_q3"] = frise(2, 3.0, 60, [0, 1, 1 + 17.666 / 24],
                             [r"sam. $9$ h", r"dim. $9$ h", r"lun. $2$ h $40$"], [r"$0$ h", r"$24$ h", r"$41$ h $40$ min"])
FIGURES["tr2661_q3"] = _chaine([r"$1$ L d'eau", r"$1$ kg", r"$\approx 1{,}087$ L de glace"], [r"$\rho = 1$", r"$: 0{,}92$"], dx=3.1,
                               note=r"le volume augmente d'environ $8{,}7\ \%$")
FIGURES["tr2662_q2"] = frise(4.5, 1.5, 30, [0, .1667, 1.1667, 4.1667, 4.5], [r"$7$ h $50$", r"", r"", r"", r"$12$ h $20$"],
                             [r"", r"$8$ h", r"$9$ h", r"$12$ h", r""]).replace(
    r"\end{tikzpicture}", r"\draw[accol,otGreenDark] (6.75,-.95) -- (0,-.95);" + "\n"
    + r"\node[anchor=north,text=otGreenDark] at (3.375,-1.12) {durée totale : $10$ min + $4$ h + $20$ min $= 4$ h $30$ min};" + "\n"
    + r"\node[anchor=north,text=otInk] at (3.375,-1.65) {dont $30$ min de pause : conduite $4$ h};" + "\n" + r"\end{tikzpicture}")


# ---------------------------------------------------------------- énoncés
def _horloge():
    s = [r"\draw[otNavy,line width=1pt,fill=otSky!50] (0,0) circle (1.2);"]
    from math import cos, sin, pi
    for k in range(60):
        a = pi / 2 - k * pi / 30
        r0 = 1.02 if k % 5 else .9
        s.append(r"\draw[otNavy,line width=%s] (%s,%s) -- (%s,%s);" % (".9pt" if k % 5 == 0 else ".4pt", f(r0 * cos(a)), f(r0 * sin(a)), f(1.2 * cos(a)), f(1.2 * sin(a))))
    for m in (0, 15, 30, 45):
        a = pi / 2 - m * pi / 30
        s.append(r"\node[text=otNavy,pt] at (%s,%s) {%d};" % (f(.68 * cos(a)), f(.68 * sin(a)), m))
    s += [r"\fill[otNavy] (0,0) circle (2pt);",
          r"\node[anchor=west,text=otInk] at (1.5,.35) {$1$ h $= 60$ min};",
          r"\node[anchor=west,text=otMuted,pt] at (1.5,-.25) {on compte en base $60$};"]
    return tikz(s)


def _marathon():
    s = [r"\draw[route] (0,0) -- (5.6,0);",
         r"\draw[otNavy,line width=1pt] (0,-.25) -- (0,.25) (5.6,-.25) -- (5.6,.25);",
         r"\node[anchor=north,text=otInk,pt] at (0,-.3) {départ};", r"\node[anchor=north,text=otInk,pt] at (5.6,-.3) {arrivée};",
         r"\draw[cote] (0,.5) -- (5.6,.5);", r"\node[anchor=south,text=otInk] at (2.8,.6) {$42{,}195$ km};",
         r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otInk] at (2.8,-.9) {chrono : $2$ h $01$ min $09$ s};"]
    return tikz(s)


FIGURES["tr_en2642"] = _horloge()
FIGURES["tr_en2651"] = _marathon()

# ---------------------------------------------------------------- cours
FIGURES["tr_cours_aller_retour"] = _aller_retour_durees()
FIGURES["tr_cours_flotte"] = _droite(0, 1.5, 4.0, [0, .5, 1, 1.5], lambda v: ("$%g$" % v).replace(".", "{,}"),
                                     [(.6, r"bois $0{,}6$", VERT, .15, "south"), (.92, r"glace $0{,}92$", VERT, .75, "south"),
                                      (1, r"eau $1$", "otNavy", .15, "south west")],
                                     legende=r"en g/cm³ : moins dense que l'eau, l'objet flotte")


def _conversion_fraction():
    s = [r"\node[text=otInk,font=\large] (a) at (0,0) {$\dfrac{9 \text{ L}}{1 \text{ min}}$};",
         r"\node[text=%s,font=\large] (b) at (4.2,0) {$\dfrac{540 \text{ L}}{60 \text{ min}} = 540$ L/h};" % VERT,
         r"\draw[flg] ([yshift=8pt]a.east) to[bend left=25] node[above,pt,text=%s] {volume $\times 60$} ([yshift=8pt]b.west);" % ORANGE,
         r"\draw[flg] ([yshift=-8pt]a.east) to[bend right=25] node[below,pt,text=%s] {durée $\times 60$ : $1$ h} ([yshift=-8pt]b.west);" % ORANGE]
    return tikz(s)


FIGURES["tr_cours_convertir"] = _conversion_fraction()
