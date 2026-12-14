# -*- coding: utf-8 -*-
"""Figures originales de la page « Électrochimie et corrosion : exercices corrigés ».

    python frontend/cours/format_v1/outils/figures_livre.py frontend/contenu/exercices-corriges-chimie-superieur/electrochimie-corrosion --planche --jobs 1

Les valeurs affichées (potentiels, pH, points de corrosion) sont recalculées
par ../verifier.py. Couleurs : électrons en bleu, courant en orange,
oxydation (anode) en rouge, réduction (cathode) en vert.
"""

NOTE = r"\otRegular\fontsize{9}{11}\selectfont"
PETIT = r"\otRegular\fontsize{10}{12}\selectfont"
CUIVRE = "otOrange!55!otRed!45"
ACIER = "otMuted!35"
ZINC = "otNavy!22"
EAU = "otSky"


def ch(s):
    """Formule chimique en mode mathématique droit."""
    return rf"$\mathrm{{{s}}}$"


# ---------------------------------------------------------------- 1. échelle des potentiels
COUPLES = [
    ("Au^{3+}", "Au", "1{,}50"),
    ("O_2", "H_2O", "1{,}23"),
    ("Ag^{+}", "Ag", "0{,}80"),
    ("Fe^{3+}", "Fe^{2+}", "0{,}77"),
    ("Cu^{2+}", "Cu", "0{,}34"),
    ("H^{+}", "H_2", "0{,}00"),
    ("Pb^{2+}", "Pb", "-0{,}13"),
    ("Ni^{2+}", "Ni", "-0{,}25"),
    ("Fe^{2+}", "Fe", "-0{,}44"),
    ("Zn^{2+}", "Zn", "-0{,}76"),
    ("Al^{3+}", "Al", "-1{,}66"),
    ("Mg^{2+}", "Mg", "-2{,}37"),
]


def echelle_potentiels():
    pas = 0.56
    n = len(COUPLES)
    s = [r"\begin{tikzpicture}"]
    haut = (n - 1) * pas
    s.append(rf"  \draw[otInk,line width=.8pt,-{{Stealth[length=2.4mm]}}] (0,-.45) -- (0,{haut + .55});")
    s.append(rf"  \node[anchor=south,text=otNavy,font=\bfseries] at (-1.05,{haut + .45}) {{Oxydant}};")
    s.append(rf"  \node[anchor=south,text=otGreenDark,font=\bfseries] at (1.05,{haut + .45}) {{Réducteur}};")
    s.append(rf"  \node[anchor=south,text=otMuted] at (2.65,{haut + .45}) {{$E^\circ$ (V)}};")
    for k, (ox, red, e) in enumerate(COUPLES):
        y = haut - k * pas
        ref = ox == "H^{+}"
        s.append(rf"  \draw[otInk,line width=.6pt] (-.12,{y:.2f}) -- (.12,{y:.2f});")
        coul_o, coul_r = ("otInk", "otInk") if ref else ("otNavy", "otGreenDark")
        s.append(rf"  \node[anchor=east,text={coul_o}] at (-.28,{y:.2f}) {{$\mathrm{{{ox}}}$}};")
        s.append(rf"  \node[anchor=west,text={coul_r}] at (.28,{y:.2f}) {{$\mathrm{{{red}}}$}};")
        s.append(rf"  \node[anchor=east,text={'otInk' if ref else 'otMuted'}] at (3.15,{y:.2f}) {{${e}$}};")
    # flèches des pouvoirs
    s.append(rf"  \draw[otNavy,line width=1pt,-{{Stealth[length=2.6mm]}}] (-2.3,.1) -- (-2.3,{haut - .1});")
    s.append(rf"  \node[rotate=90,anchor=south,text=otNavy,font={NOTE}] at (-2.45,{haut / 2}) {{pouvoir oxydant croissant}};")
    s.append(rf"  \draw[otGreenDark,line width=1pt,-{{Stealth[length=2.6mm]}}] (3.6,{haut - .1}) -- (3.6,.1);")
    s.append(rf"  \node[rotate=-90,anchor=south,text=otGreenDark,font={NOTE}] at (3.75,{haut / 2}) {{pouvoir réducteur croissant}};")
    s.append(rf"  \node[anchor=north,text=otMuted,font={NOTE},align=center] at (.6,-.6) {{Couples rangés par $E^\circ$ croissant à 25 °C.\\Les écarts ne sont pas à l'échelle.}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 2. électrodes de référence
def references():
    k = 4.0  # cm par volt
    y_ecs, y_fer = 0.244 * k, -0.436 * k
    return rf"""
\begin{{tikzpicture}}
  \draw[otInk,line width=.8pt,-{{Stealth[length=2.4mm]}}] (0,{-0.6 * k:.2f}) -- (0,{0.5 * k:.2f});
  \node[anchor=south,text=otMuted,font={PETIT}] at (0,{0.5 * k + .05:.2f}) {{$E$ par rapport à l'ESH (V)}};
  \foreach \y/\c in {{{y_ecs:.3f}/otGreenDark,0/otInk,{y_fer:.3f}/otRed}} {{\draw[\c,line width=1.2pt] (-.15,\y) -- (.15,\y);}}
  \node[anchor=west,text=otGreenDark] at (.3,{y_ecs:.3f}) {{ECS : $+0{{,}}244$ V}};
  \node[anchor=west,text=otInk] at (.3,0) {{ESH : $0$ V (référence)}};
  \node[anchor=west,text=otRed] at (.3,{y_fer:.3f}) {{fer : $-0{{,}}436$ V}};
  \draw[otOrange!85!black,line width=1pt,{{Stealth[length=2.2mm]}}-{{Stealth[length=2.2mm]}}] (-.55,{y_ecs - .06:.3f}) -- (-.55,{y_fer + .06:.3f});
  \node[anchor=east,text=otOrange!75!black,align=right,font={PETIT}] at (-.7,{(y_ecs + y_fer) / 2:.3f}) {{mesure :\\$-0{{,}}680$ V\\par rapport\\à l'ECS}};
\end{{tikzpicture}}"""


# ---------------------------------------------------------------- 3 et 4. pile cuivre-argent
def pile(corrige):
    s = [r"\begin{tikzpicture}"]
    for x0 in (0, 4.0):
        s.append(rf"  \fill[{EAU}] ({x0},0) rectangle ({x0 + 2.4},2.0);")
        s.append(rf"  \draw[otInk,line width=.9pt] ({x0},2.6) -- ({x0},0) -- ({x0 + 2.4},0) -- ({x0 + 2.4},2.6);")
    # électrodes
    s.append(rf"  \draw[otInk,line width=.6pt,fill={CUIVRE}] (.6,.5) rectangle (.9,3.4);")
    s.append(rf"  \draw[otInk,line width=.6pt,fill={ACIER}] (5.5,.5) rectangle (5.8,3.4);")
    s.append(r"  \node[anchor=east,text=otInk] at (.5,3.0) {cuivre};")
    s.append(r"  \node[anchor=west,text=otInk] at (5.9,3.0) {argent};")
    # pont salin (tube en U renversé)
    s.append(r"  \draw[otMuted,line width=7pt,line join=round] (1.85,1.0) -- (1.85,3.05) -- (4.55,3.05) -- (4.55,1.0);")
    s.append(r"  \draw[white,line width=4.6pt,line join=round] (1.85,1.06) -- (1.85,3.05) -- (4.55,3.05) -- (4.55,1.06);")
    # circuit extérieur : résistance et ampèremètre
    s.append(r"  \draw[otInk,line width=.9pt] (.75,3.4) -- (.75,4.4) -- (2.0,4.4) (2.8,4.4) -- (3.72,4.4) (4.28,4.4) -- (5.65,4.4) -- (5.65,3.4);")
    s.append(r"  \draw[otInk,line width=.9pt,fill=white] (2.0,4.26) rectangle (2.8,4.54);")
    s.append(r"  \node[anchor=south,text=otInk] at (2.4,4.6) {$R$};")
    s.append(r"  \draw[otInk,line width=.9pt,fill=white] (4.0,4.4) circle (.28);")
    s.append(r"  \node[text=otInk,font=\bfseries] at (4.0,4.4) {A};")
    if not corrige:
        s.append(rf"  \node[anchor=south,text=otMuted,font={PETIT}] at (3.2,3.35) {{pont salin ({ch('K^+ + NO_3^-')})}};")
        s.append(rf"  \node[anchor=north,align=center,font={PETIT}] at (1.2,-.15) {{{ch('Cu^{2+} + 2\\,NO_3^-')}\\$0{{,}}10$ mol/L ; 50 mL}};")
        s.append(rf"  \node[anchor=north,align=center,font={PETIT}] at (5.2,-.15) {{{ch('Ag^{+} + NO_3^-')}\\$0{{,}}050$ mol/L ; 50 mL}};")
    else:
        # signes des pôles
        s.append(r"  \node[text=otRed,font=\Large\bfseries] at (.35,3.75) {$-$};")
        s.append(r"  \node[text=otGreenDark,font=\Large\bfseries] at (6.05,3.75) {$+$};")
        # électrons (bleu) de Cu vers Ag ; courant (orange) en sens inverse
        s.append(r"  \draw[otNavy,line width=1.2pt,-{Stealth[length=2.4mm]}] (1.05,4.4) -- (1.75,4.4);")
        s.append(r"  \node[anchor=south,text=otNavy] at (1.4,4.5) {$\mathrm{e^-}$};")
        s.append(r"  \draw[otOrange!85!black,line width=1.2pt,-{Stealth[length=2.4mm]}] (5.35,4.4) -- (4.6,4.4);")
        s.append(r"  \node[anchor=south,text=otOrange!75!black] at (4.98,4.5) {$I$};")
        # ions du pont salin
        s.append(r"  \draw[otNavy,line width=1pt,-{Stealth[length=2.2mm]}] (3.0,3.45) -- (2.3,3.45);")
        s.append(rf"  \node[anchor=east,text=otNavy] at (2.25,3.45) {{{ch('NO_3^-')}}};")
        s.append(r"  \draw[otOrange!85!black,line width=1pt,-{Stealth[length=2.2mm]}] (3.4,3.45) -- (4.1,3.45);")
        s.append(rf"  \node[anchor=west,text=otOrange!75!black] at (4.15,3.45) {{{ch('K^+')}}};")
        s.append(rf"  \node[anchor=north,align=center,font={PETIT}] at (1.2,-.15) {{\textcolor{{otRed}}{{anode : oxydation}}\\{ch('Cu \\rightarrow Cu^{2+} + 2\\,e^-')}}};")
        s.append(rf"  \node[anchor=north,align=center,font={PETIT}] at (5.2,-.15) {{\textcolor{{otGreenDark}}{{cathode : réduction}}\\{ch('Ag^+ + e^- \\rightarrow Ag')}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 5. règle du gamma
def gamma():
    k = 3.0
    niveaux = [("Fe^{3+}", "Fe^{2+}", 0.77, "0{,}77"), ("Cu^{2+}", "Cu", 0.34, "0{,}34"),
               ("H^{+}", "H_2", 0.0, "0{,}00"), ("Fe^{2+}", "Fe", -0.44, "-0{,}44")]
    s = [r"\begin{tikzpicture}"]
    s.append(rf"  \draw[otInk,line width=.8pt,-{{Stealth[length=2.4mm]}}] (0,{-0.6 * k:.2f}) -- (0,{0.95 * k:.2f});")
    s.append(rf"  \node[anchor=south,text=otMuted] at (0,{0.95 * k + .05:.2f}) {{$E^\circ$ (V)}};")
    for ox, red, e, txt in niveaux:
        y = e * k
        s.append(rf"  \draw[otInk,line width=.6pt] (-.12,{y:.2f}) -- (.12,{y:.2f});")
        s.append(rf"  \node[anchor=east,text=otNavy] at (-1.3,{y:.2f}) {{$\mathrm{{{ox}}}$}};")
        s.append(rf"  \node[anchor=west,text=otGreenDark] at (1.3,{y:.2f}) {{$\mathrm{{{red}}}$}};")
        s.append(rf"  \node[anchor=east,text=otMuted] at (3.55,{y:.2f}) {{${txt}$}};")
    # question 3 : Fe3+ + Cu (vert) ; question 1 : Cu2+ + Fe (bleu)
    s.append(rf"  \draw[otGreenDark,line width=1.3pt,-{{Stealth[length=2.6mm]}}] (-1.25,{0.77 * k - .08:.2f}) -- (1.25,{0.34 * k + .1:.2f});")
    s.append(rf"  \draw[otNavy,line width=1.3pt,-{{Stealth[length=2.6mm]}}] (-1.25,{0.34 * k - .1:.2f}) -- (1.25,{-0.44 * k + .1:.2f});")
    y0 = -0.6 * k - .45
    s.append(rf"  \draw[otGreenDark,line width=1.3pt] (-2.2,{y0:.2f}) -- (-1.6,{y0:.2f});")
    s.append(rf"  \node[anchor=west,font={PETIT}] at (-1.5,{y0:.2f}) {{{ch('Fe^{3+}')} oxyde {ch('Cu')} (question 3)}};")
    s.append(rf"  \draw[otNavy,line width=1.3pt] (-2.2,{y0 - .5:.2f}) -- (-1.6,{y0 - .5:.2f});")
    s.append(rf"  \node[anchor=west,font={PETIT}] at (-1.5,{y0 - .5:.2f}) {{{ch('Cu^{2+}')} oxyde {ch('Fe')} (question 1)}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 6 et 7. diagramme E-pH du nickel
AXE_EPH = r"""
\begin{axis}[width=6.4cm,height=6.8cm,scale only axis,xmin=0,xmax=14,ymin=-1.0,ymax=1.6,
  axis lines=left,axis line style={otMuted,line width=.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=.5pt},major tick length=3pt,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  XTICKS,ytick={-1,-0.5,0,0.5,1,1.5},
  /pgf/number format/use comma,
  xlabel={pH},ylabel={$E$ (V)},
  every axis x label/.style={at={(ticklabel* cs:1)},anchor=north east,yshift=-14pt,font=\normalsize,text=otMuted},
  every axis y label/.style={at={(ticklabel cs:1)},anchor=south,yshift=6pt,font=\normalsize,text=otMuted},
  clip=false]"""


def eph(corrige):
    s = [r"\begin{tikzpicture}"]
    if corrige:
        xt = "xtick={0,2,4,5.24,7.4,10,12,14},xticklabels={0,2,4,{5,2},{7,4},10,12,14}"
    else:
        xt = "xtick={0,2,4,6,8,10,12,14}"
    s.append(AXE_EPH.replace("XTICKS", xt))
    if corrige:
        s.append(r"  \fill[otOrange!16] (axis cs:0,-0.309) rectangle (axis cs:7.4,1.6);")
        s.append(r"  \fill[otNavy!9] (axis cs:7.4,-0.309) -- (axis cs:14,-0.698) -- (axis cs:14,1.6) -- (axis cs:7.4,1.6) -- cycle;")
        s.append(r"  \fill[otGreen!16] (axis cs:0,-1.0) -- (axis cs:0,-0.309) -- (axis cs:7.4,-0.309) -- (axis cs:14,-0.698) -- (axis cs:14,-1.0) -- cycle;")
    # droites de l'eau
    s.append(r"  \draw[otRed!80,line width=.9pt,dash pattern=on 5pt off 3pt] (axis cs:0,1.23) -- (axis cs:14,0.404);")
    s.append(r"  \draw[otRed!80,line width=.9pt,dash pattern=on 5pt off 3pt] (axis cs:0,0) -- (axis cs:14,-0.826);")
    # frontières du nickel
    s.append(r"  \draw[otNavy,line width=1.5pt] (axis cs:0,-0.309) -- (axis cs:7.4,-0.309) -- (axis cs:14,-0.698);")
    s.append(r"  \draw[otNavy,line width=1.5pt] (axis cs:7.4,-0.309) -- (axis cs:7.4,1.6);")
    if corrige:
        s.append(r"  \node[anchor=west,text=otRed!85!black,font=\otRegular\fontsize{9.5}{11}\selectfont] at (axis cs:14.15,0.404) {$\mathrm{O_2/H_2O}$};")
        s.append(r"  \node[anchor=west,text=otRed!85!black,font=\otRegular\fontsize{9.5}{11}\selectfont] at (axis cs:14.15,-0.826) {$\mathrm{H^+/H_2}$};")
        s.append(r"  \node[align=center] at (axis cs:3.6,0.45) {$\mathrm{Ni^{2+}}$\\[1pt]\textcolor{otOrange!70!black}{corrosion}};")
        s.append(r"  \node[align=center] at (axis cs:2.6,-0.7) {$\mathrm{Ni}$\\[1pt]\textcolor{otGreenDark}{immunité}};")
        s.append(r"  \node[align=center] at (axis cs:10.9,0.12) {$\mathrm{Ni(OH)_2}$\\[1pt]\textcolor{otNavy}{passivation}};")
        s.append(r"  \draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.6pt] (axis cs:5.24,-0.309) -- (axis cs:5.24,-1.0);")
        s.append(r"  \fill[otInk] (axis cs:5.24,-0.309) circle (2.2pt);")
    else:
        s.append(r"  \node[anchor=west,text=otRed!85!black] at (axis cs:14.15,0.404) {(a)};")
        s.append(r"  \node[anchor=west,text=otRed!85!black] at (axis cs:14.15,-0.826) {(b)};")
        s.append(r"  \node[font=\Large\bfseries,text=otNavy] at (axis cs:3.5,0.45) {A};")
        s.append(r"  \node[font=\Large\bfseries,text=otNavy] at (axis cs:2.6,-0.7) {B};")
        s.append(r"  \node[font=\Large\bfseries,text=otNavy] at (axis cs:10.9,0.12) {C};")
    s.append(r"\end{axis}")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 8 et 9. acier galvanisé
def galva(rayure):
    s = [r"\begin{tikzpicture}"]
    L = 4.6
    s.append(rf"  \fill[{EAU}!60] (0,1.6) rectangle ({L},2.25);")
    s.append(rf"  \draw[otInk,line width=.7pt,fill={ACIER}] (0,0) rectangle ({L},1.2);")
    if not rayure:
        s.append(rf"  \draw[otInk,line width=.7pt,fill={ZINC}] (0,1.2) rectangle ({L},1.6);")
        s.append(r"  \draw[otMuted,line width=.4pt] (-.15,1.2) -- (-.75,1.2) (-.15,1.6) -- (-.75,1.6);")
        s.append(r"  \draw[otOrange!85!black,line width=.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-.6,1.22) -- (-.6,1.58);")
        s.append(rf"  \node[anchor=east,text=otOrange!75!black,align=right,font={PETIT}] at (-.75,1.4) {{$e = 85$ µm}};")
        s.append(rf"  \node[anchor=south,text=otMuted,font={PETIT}] at ({L / 2},2.3) {{air humide ou eau de pluie ({ch('O_2')}, {ch('H_2O')})}};")
        s.append(rf"  \node[anchor=west,font={PETIT}] at ({L + .15},1.4) {{zinc}};")
        s.append(rf"  \node[anchor=west,font={PETIT}] at ({L + .15},.6) {{acier}};")
        s.append(rf"  \node[anchor=north,text=otMuted,font={NOTE}] at ({L / 2},-.15) {{Coupe de la tôle (épaisseurs non à l'échelle).}};")
    else:
        g, d = 2.0, 2.9
        s.append(rf"  \draw[otInk,line width=.7pt,fill={ZINC}] (0,1.2) -- ({g},1.2) -- ({g},1.6) -- (0,1.6) -- cycle;")
        s.append(rf"  \draw[otInk,line width=.7pt,fill={ZINC}] ({d},1.2) -- ({L},1.2) -- ({L},1.6) -- ({d},1.6) -- cycle;")
        s.append(rf"  \fill[{EAU}!60] ({g},1.2) rectangle ({d},1.6);")
        # oxydation du zinc (rouge) près de la rayure
        s.append(rf"  \draw[otRed,line width=1.2pt,-{{Stealth[length=2.2mm]}}] (1.0,1.62) -- (1.0,2.2);")
        s.append(rf"  \node[anchor=south,text=otRed,font={PETIT}] at (1.0,2.3) {{{ch('Zn \\rightarrow Zn^{2+} + 2\\,e^-')}}};")
        # réduction du dioxygène (vert) sur l'acier mis à nu
        s.append(rf"  \draw[otGreenDark,line width=1.2pt,-{{Stealth[length=2.2mm]}}] (3.0,2.9) -- ({(g + d) / 2 + .1},1.28);")
        s.append(rf"  \node[anchor=south,text=otGreenDark,font={PETIT}] at (3.3,2.95) {{{ch('O_2 + 2\\,H_2O + 4\\,e^- \\rightarrow 4\\,OH^-')}}};")
        # électrons du zinc vers l'acier, dans le métal
        s.append(rf"  \draw[otNavy,line width=1.2pt,-{{Stealth[length=2.2mm]}}] (.9,.75) -- (2.3,.75);")
        s.append(rf"  \node[anchor=north,text=otNavy] at (1.6,.68) {{$\mathrm{{e^-}}$}};")
        s.append(rf"  \node[anchor=west,align=left,font={PETIT}] at ({L + .15},1.4) {{zinc : \textcolor{{otRed}}{{anode}}}};")
        s.append(rf"  \node[anchor=west,align=left,font={PETIT}] at ({L + .15},.6) {{acier :\\\textcolor{{otGreenDark}}{{cathode, protégé}}}};")
        s.append(rf"  \node[anchor=north,text=otMuted,font={NOTE}] at ({(g + d) / 2},-.15) {{rayure : l'acier est à nu, mais il ne rouille pas}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 10. diagramme d'Evans
EVANS = r"""
\begin{tikzpicture}
\begin{axis}[width=7.4cm,height=6.2cm,scale only axis,xmin=-9,xmax=-2,ymin=-0.7,ymax=0.05,
  axis lines=left,axis line style={otMuted,line width=.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=.5pt},major tick length=3pt,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  xtick={-9,...,-3},ytick={-0.6,-0.4,-0.2,0},
  /pgf/number format/use comma,
  xlabel={$\log |i|$ \ ($i$ en A/cm²)},ylabel={$E$ (V par rapport à l'ESH)},
  every axis x label/.style={at={(ticklabel* cs:1)},anchor=north east,yshift=-14pt,font=\normalsize,text=otMuted},
  every axis y label/.style={at={(ticklabel* cs:1)},anchor=south west,xshift=-28pt,yshift=6pt,font=\normalsize,text=otMuted},
  clip=false]
  % droite anodique : E = -0,50 + 0,060 (log i + 6)
  \draw[otRed,line width=1.5pt] (axis cs:-6,-0.50) -- (axis cs:-2.5,-0.29);
  % droite cathodique : E = -0,059 - 0,120 (log|i| + 7)
  \draw[otGreenDark,line width=1.5pt] (axis cs:-7,-0.059) -- (axis cs:-3.2,-0.515);
  % avec inhibiteur : i0 divisé par 10
  \draw[otGreenDark,line width=1.3pt,dash pattern=on 5pt off 3pt] (axis cs:-8,-0.059) -- (axis cs:-3.5,-0.599);
  \fill[otInk] (axis cs:-4.217,-0.393) circle (2.4pt);
  \fill[otInk] (axis cs:-4.883,-0.433) circle (2.4pt);
  \node[anchor=south,font=\bfseries] at (axis cs:-4.217,-0.36) {A};
  \node[anchor=north,font=\bfseries] at (axis cs:-5.0,-0.47) {B};
  \node[anchor=south east,text=otRed,font=\otRegular\fontsize{9.5}{11}\selectfont] at (axis cs:-2.5,-0.27) {$\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$};
  \node[anchor=south west,text=otGreenDark,font=\otRegular\fontsize{9.5}{11}\selectfont] at (axis cs:-6.9,-0.035) {$\mathrm{2\,H^+ + 2\,e^- \rightarrow H_2}$};
  \node[anchor=west,text=otGreenDark,align=left,font=\otRegular\fontsize{9}{10.5}\selectfont] at (axis cs:-3.4,-0.62) {avec\\inhibiteur};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------- 11. anodes sacrificielles sur une coque
def coque():
    s = [r"\begin{tikzpicture}[scale=.92]"]
    s.append(rf"  \fill[{EAU}] (-.6,0) rectangle (8.2,3.0);")
    s.append(r"  \draw[otNavy!60,line width=.8pt] (-.6,3.0) -- (8.2,3.0);")
    s.append(rf"  \draw[otInk,line width=.9pt,fill={ACIER}] (.6,3.8) -- (1.4,1.2) .. controls (1.6,.85) and (1.9,.8) .. (2.3,.8) -- (5.3,.8) .. controls (5.7,.8) and (6.0,.85) .. (6.2,1.2) -- (7.0,3.8) -- cycle;")
    # anodes en zinc soudées sous la coque
    for x in (2.6, 5.0):
        s.append(rf"  \draw[otInk,line width=.6pt,fill=otNavy!45] ({x - .3},.45) rectangle ({x + .3},.8);")
    # courant de protection (orange) : de l'anode vers la coque, dans l'eau
    s.append(r"  \draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.2mm]}] (2.25,.55) .. controls (1.2,.4) and (.75,1.2) .. (1.05,2.1);")
    s.append(r"  \draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.2mm]}] (5.35,.55) .. controls (6.4,.4) and (6.85,1.2) .. (6.6,2.1);")
    s.append(r"  \node[text=otOrange!75!black] at (.3,1.0) {$I$};")
    s.append(r"  \node[text=otOrange!75!black] at (7.3,1.0) {$I$};")
    # électrons dans l'acier
    s.append(r"  \draw[otNavy,line width=1.2pt,-{Stealth[length=2.2mm]}] (2.8,1.25) -- (4.6,1.25);")
    s.append(r"  \node[anchor=south,text=otNavy] at (3.7,1.3) {$\mathrm{e^-}$};")
    s.append(rf"  \node[align=center,font={PETIT}] at (3.8,2.6) {{coque en acier\\\textcolor{{otGreenDark}}{{cathode, protégée}}}};")
    s.append(rf"  \node[anchor=south east,text=otNavy,font={PETIT}] at (8.1,.12) {{eau de mer}};")
    s.append(rf"  \node[anchor=north,align=center,font={PETIT}] at (3.8,-.1) {{\textcolor{{otRed}}{{anodes en zinc : elles s'oxydent à la place de l'acier}}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- 12. rapport des surfaces (rivets)
def panneau(x0, titre, plaque, rivet, cas_a):
    s = []
    s.append(rf"  \fill[{EAU}] ({x0},.5) rectangle ({x0 + 3.6},2.1);")
    s.append(rf"  \draw[otInk,line width=.7pt,fill={plaque}] ({x0},0) rectangle ({x0 + 3.6},.5);")
    cx = x0 + 1.8
    s.append(rf"  \draw[otInk,line width=.7pt,fill={rivet}] ({cx - .18},-.3) rectangle ({cx + .18},.5);")
    s.append(rf"  \draw[otInk,line width=.7pt,fill={rivet}] ({cx - .42},.5) .. controls ({cx - .42},.82) and ({cx + .42},.82) .. ({cx + .42},.5) -- cycle;")
    s.append(rf"  \node[anchor=south,align=center,font={PETIT}] at ({cx},2.2) {{{titre}}};")
    if cas_a:
        # O2 réduit sur toute la grande plaque de cuivre ; le petit rivet s'oxyde très vite
        for x in (0.35, 0.85, 2.75, 3.25):
            s.append(rf"  \draw[otGreenDark,line width=.9pt,-{{Stealth[length=1.8mm]}}] ({x0 + x},1.25) -- ({x0 + x},.6);")
        s.append(rf"  \node[anchor=south,text=otGreenDark,font={PETIT}] at ({x0 + .6},1.3) {{{ch('O_2')}}};")
        s.append(rf"  \node[anchor=south,text=otGreenDark,font={PETIT}] at ({x0 + 3.0},1.3) {{{ch('O_2')}}};")
        s.append(rf"  \draw[otRed,line width=2.6pt,-{{Stealth[length=3.2mm,width=3.6mm]}}] ({cx},.85) -- ({cx},1.65);")
        s.append(rf"  \node[anchor=south,text=otRed,font={PETIT}] at ({cx},1.68) {{{ch('Fe^{2+}')}}};")
        s.append(rf"  \node[anchor=north,align=center,text=otRed,font={PETIT}] at ({cx},-.4) {{petite anode :\\attaque très rapide}};")
    else:
        s.append(rf"  \draw[otGreenDark,line width=.9pt,-{{Stealth[length=1.8mm]}}] ({cx},1.5) -- ({cx},.85);")
        s.append(rf"  \node[anchor=south,text=otGreenDark,font={PETIT}] at ({cx},1.55) {{{ch('O_2')}}};")
        for x in (0.3, 0.75, 2.85, 3.3):
            s.append(rf"  \draw[otRed,line width=.6pt,-{{Stealth[length=1.4mm]}}] ({x0 + x},.55) -- ({x0 + x},.95);")
        s.append(rf"  \node[anchor=north,align=center,text=otGreenDark,font={PETIT}] at ({cx},-.4) {{grande anode :\\attaque faible et répartie}};")
    return "\n".join(s)


def rivets():
    s = [r"\begin{tikzpicture}"]
    s.append(panneau(0, r"A. rivet en acier\\dans une tôle de cuivre", CUIVRE, ACIER, True))
    s.append(panneau(4.4, r"B. rivet en cuivre\\dans une tôle d'acier", ACIER, CUIVRE, False))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES = {
    "echelle_potentiels": echelle_potentiels(),
    "electrodes_reference": references(),
    "pile_cuivre_argent": pile(False),
    "pile_cuivre_argent_corrige": pile(True),
    "regle_gamma": gamma(),
    "diagramme_e_ph_nickel_enonce": eph(False),
    "diagramme_e_ph_nickel": eph(True),
    "tole_galvanisee": galva(False),
    "tole_galvanisee_rayure": galva(True),
    "diagramme_evans": EVANS,
    "anodes_sacrificielles_coque": coque(),
    "rivets_rapport_surfaces": rivets(),
}
