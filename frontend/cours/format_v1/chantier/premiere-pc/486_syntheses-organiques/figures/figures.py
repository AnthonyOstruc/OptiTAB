# -*- coding: utf-8 -*-
"""Figures de la notion « Synthèses organiques » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Montages de laboratoire (chauffage à reflux, filtration sous vide, chromatographie sur couche mince, banc Kofler,
distillation, ampoule à décanter) ; étapes d'une synthèse ; diagrammes de rendement.
"""

from math import hypot, cos, sin, radians, exp

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
  etap/.style={draw=#1!75!black,line width=0.7pt,fill=#1!9,rounded corners=3pt,text width=4.9cm,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=left,inner sep=4pt,execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  grp/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1pt},
}
"""

FIGURES = {}
TRAIT = "otInk,line width=0.9pt"
LECT = r"otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt"
EAU = "cyan!35!blue!45"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def leader(xa, ya, xt, yt, txt, anc="west", style="leg"):
    return (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
            f"\\node[{style},anchor={anc},align={'left' if anc == 'west' else 'right' if anc == 'east' else 'center'}] at ({xt + (0.03 if anc == 'west' else -0.03 if anc == 'east' else 0):.2f},{yt:.2f}) {{{txt}}};\n")


def numero(xa, ya, xt, yt, n):
    return (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
            f"\\node[draw=otNavy,circle,inner sep=1.2pt,font=\\otRegular\\fontsize{{9}}{{10}}\\selectfont,text=otNavy,anchor=west] at ({xt + 0.02:.2f},{yt:.2f}) {{{n}}};\n")


# ====================================================================== chauffage à reflux
def reflux(etiq, numeros=False):
    s = "\\begin{tikzpicture}\n"
    # support élévateur et chauffe-ballon
    s += "\\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (-1.1,-0.55) rectangle (1.1,-0.25);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] (-0.95,-0.25) -- (-0.95,0.55) arc[start angle=180,end angle=0,radius=0.95] -- (0.95,-0.25) -- cycle;\n"
    # ballon
    s += "\\fill[orange!25] (0,0.95) circle (0.72);\n"
    s += "\\fill[white] (-0.75,1.0) rectangle (0.75,1.75);\n"
    s += "\\draw[verre] (-0.14,2.4) -- (-0.14,1.62) arc[start angle=101,end angle=439,radius=0.72] -- (0.14,2.4);\n"
    s += "\\draw[otInk!40,line width=0.4pt] (-0.68,1.0) -- (0.68,1.0);\n"
    for x, y in ((-0.25, 0.55), (0.1, 0.45), (0.3, 0.7), (-0.05, 0.75)):
        s += f"\\fill[otInk!55] ({x},{y}) circle (0.05);\n"
    # réfrigérant à boules
    s += "\\draw[verre] (-0.14,2.4) -- (-0.14,2.55);\n\\draw[verre] (0.14,2.4) -- (0.14,2.55);\n"
    s += "\\filldraw[fill=cyan!10,draw=otInk!70,line width=0.8pt] (-0.32,2.55) rectangle (0.32,5.15);\n"
    for k in range(4):
        y = 2.95 + 0.6 * k
        s += f"\\draw[otInk!60,line width=0.6pt] (0,{y:.2f}) circle (0.2);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,2.55) -- (0,2.75) (0,3.15) -- (0,3.35) (0,3.75) -- (0,3.95) (0,4.35) -- (0,4.55) (0,4.95) -- (0,5.35);\n"
    # entrées et sorties d'eau : entrée en bas, sortie en haut
    s += "\\draw[otInk!70,line width=0.8pt] (0.32,2.75) -- (0.75,2.75) (0.32,4.95) -- (0.75,4.95);\n"
    s += f"\\draw[{EAU},line width=1.2pt,-{{Stealth[length=2mm]}}] (1.25,2.75) -- (0.8,2.75);\n"
    s += f"\\draw[{EAU},line width=1.2pt,-{{Stealth[length=2mm]}}] (0.8,4.95) -- (1.25,4.95);\n"
    pos = {"refrigerant": (-0.32, 3.9, -1.0, 4.1, "east"), "entree": (1.25, 2.75, 1.4, 2.75, "west"),
           "sortie": (1.25, 4.95, 1.4, 4.95, "west"), "ballon": (0.55, 1.35, 1.4, 1.65, "west"),
           "ponce": (0.3, 0.7, 1.4, 0.55, "west"), "chauffe": (-0.9, 0.2, -1.45, 0.55, "east"),
           "support": (-1.1, -0.4, -1.45, -0.4, "east")}
    for cle, txt in etiq.items():
        xa, ya, xt, yt, anc = pos[cle]
        if numeros:
            if anc == "east":
                s += (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
                      f"\\node[draw=otNavy,circle,inner sep=1.2pt,font=\\otRegular\\fontsize{{9}}{{10}}\\selectfont,text=otNavy,anchor=east] at ({xt - 0.02:.2f},{yt:.2f}) {{{txt}}};\n")
            else:
                s += numero(xa, ya, xt, yt, txt)
        else:
            s += leader(xa, ya, xt, yt, txt, anc)
    return s + "\\end{tikzpicture}"


NOMS_REFLUX = {"refrigerant": "réfrigérant\\\\à boules", "entree": "entrée de\\\\l’eau froide", "sortie": "sortie\\\\de l’eau",
               "ballon": "ballon : mélange\\\\réactionnel", "ponce": "grains de\\\\pierre ponce", "chauffe": "chauffe-\\\\ballon",
               "support": "support\\\\élévateur"}
FIGURES["c_reflux"] = reflux(NOMS_REFLUX)
FIGURES["en2_reflux"] = reflux({k: str(i + 1) for i, k in enumerate(NOMS_REFLUX)}, numeros=True)
FIGURES["ex2_cor"] = reflux({k: f"{i + 1}. {v}" for i, (k, v) in enumerate(NOMS_REFLUX.items())})


# ====================================================================== filtration sous vide
def buchner():
    s = "\\begin{tikzpicture}\n"
    # fiole à vide
    s += "\\fill[yellow!15] (0.21,0.55) -- (0,0) -- (1.8,0) -- (1.59,0.55) -- cycle;\n"
    s += "\\draw[verre] (0.6,2.0) -- (0.6,1.4) -- (0,0) -- (1.8,0) -- (1.2,1.4) -- (1.2,2.0);\n"
    s += "\\draw[verre] (1.2,1.75) -- (1.85,1.75) (1.2,1.6) -- (1.85,1.6);\n"
    s += "\\draw[otInk!60,line width=1.6pt,-{Stealth[length=2mm]}] (1.9,1.675) -- (2.7,1.675);\n"
    # bouchon et Büchner
    s += "\\fill[otInk!60] (0.55,1.95) rectangle (1.25,2.2);\n"
    s += "\\draw[verre] (0.82,1.9) -- (0.82,2.25) (0.98,1.9) -- (0.98,2.25);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (0.82,2.25) -- (0.3,2.35) -- (0.3,3.0) -- (1.5,3.0) -- (1.5,2.35) -- (0.98,2.25) -- cycle;\n"
    s += "\\draw[otInk!50,line width=1.0pt] (0.32,2.42) -- (1.48,2.42);\n"
    s += "\\fill[otInk!12] (0.34,2.44) rectangle (1.46,2.6);\n"
    for x in (0.45, 0.65, 0.85, 1.05, 1.25):
        s += f"\\fill[white] ({x:.2f},2.52) circle (0.045);\n\\draw[otInk!40,line width=0.3pt] ({x:.2f},2.52) circle (0.045);\n"
    s += leader(1.5, 2.85, 2.0, 3.2, "entonnoir Büchner")
    s += leader(1.46, 2.52, 2.0, 2.55, "papier filtre et cristaux")
    s += leader(1.45, 0.9, 2.0, 0.85, "fiole à vide")
    s += leader(1.3, 0.3, 2.0, 0.2, "filtrat")
    s += "\\node[legG,anchor=west,align=left] at (2.75,1.675) {vers la trompe à eau};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_buchner"] = buchner()


# ====================================================================== chromatographie sur couche mince
def plaque(x0, depots, titre, front=4.4, h=5.0, ligne=0.8, w=None):
    """depots : liste (étiquette, [hauteurs des taches au-dessus de la ligne de dépôt])."""
    n = len(depots)
    w = w or 0.7 * n + 0.6
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({x0:.2f},0) rectangle ({x0 + w:.2f},{h:.2f});\n"
    s += f"\\draw[otInk!55,line width=0.5pt] ({x0 + 0.1:.2f},{ligne:.2f}) -- ({x0 + w - 0.1:.2f},{ligne:.2f});\n"
    if front:
        s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] ({x0 + 0.1:.2f},{front:.2f}) -- ({x0 + w - 0.1:.2f},{front:.2f});\n"
    for i, (lab, taches) in enumerate(depots):
        x = x0 + 0.65 + 0.7 * i
        s += f"\\fill[otInk!70] ({x:.2f},{ligne:.2f}) circle (0.04);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{lab}}};\n"
        for t in taches:
            s += f"\\fill[violet!55] ({x:.2f},{ligne + t:.2f}) ellipse (0.16 and 0.1);\n"
    if titre:
        s += f"\\node[legN,anchor=south] at ({x0 + w / 2:.2f},{h + 0.05:.2f}) {{{titre}}};\n"
    return s, w


def ccm(cours=True):
    s = "\\begin{tikzpicture}\n"
    # cuve pendant l'élution
    s += "\\fill[cyan!12] (0,0) rectangle (2.2,0.5);\n"
    s += "\\draw[verre] (0,4.2) -- (0,0) -- (2.2,0) -- (2.2,4.2);\n\\fill[otInk!50] (-0.1,4.2) rectangle (2.3,4.35);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt,rotate around={-8:(1.1,0.05)}] (0.6,0.05) rectangle (1.6,3.9);\n"
    s += "\\draw[otInk!55,line width=0.5pt,rotate around={-8:(1.1,0.05)}] (0.65,0.75) -- (1.55,0.75);\n"
    s += leader(1.6, 0.75, 2.5, 1.0, "ligne\\\\de dépôt")
    s += leader(2.0, 0.3, 2.5, 0.2, "éluant")
    s += "\\node[legN,anchor=north] at (1.1,-0.1) {cuve fermée : élution};\n"
    if cours:
        x0 = 4.8
        p, w = plaque(x0, [("A", [2.4]), ("B", [1.3, 2.4]), ("C", [1.3])], "chromatogramme révélé")
        s += p
        s += leader(x0 + 0.1, 4.4, x0 - 0.3, 4.6, "front de l’éluant", "east", "legN")
        s += (f"\\node[legG,anchor=north,align=center] at ({x0 + w / 2:.2f},-0.55) "
              "{A : produit de référence ;\\\\B : produit synthétisé ;\\\\C : réactif};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_ccm"] = ccm()


def en3_ccm(cotes=False):
    s = "\\begin{tikzpicture}\n"
    p, w = plaque(0, [("1", [1.4, 2.7]), ("2", [2.7]), ("3", [1.4])], None, front=4.6, h=5.2)
    s += p
    if cotes:
        s += "\\draw[otGreenDark,line width=0.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.35,0.8) -- (-0.35,4.6);\n"
        s += "\\node[legV,anchor=east] at (-0.4,2.7) {$H = 6{,}0$ cm};\n"
        s += f"\\draw[otOrange!85!black,line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({w + 0.3:.2f},0.8) -- ({w + 0.3:.2f},3.5);\n"
        s += f"\\node[legO,anchor=west,align=left] at ({w + 0.35:.2f},2.15) {{$h = 4{{,}}2$ cm :\\\\produit attendu}};\n"
    else:
        s += f"\\node[legN,anchor=west] at ({w + 0.1:.2f},4.6) {{front de l’éluant}};\n"
        s += f"\\node[legG,anchor=west] at ({w + 0.1:.2f},0.8) {{ligne de dépôt}};\n"
    s += "\\node[legG,anchor=north,align=center] at (1.25,-0.55) {1 : produit brut ; 2 : produit de référence ;\\\\3 : réactif de départ};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_ccm"] = en3_ccm()
FIGURES["ex3_cor"] = en3_ccm(cotes=True)


# ====================================================================== banc Kofler
def kofler(tf, lab_tf):
    s = "\\begin{tikzpicture}\n"
    xmin, xmax, L = 50, 260, 8.0
    X = lambda t: (t - xmin) / (xmax - xmin) * L
    s += f"\\shade[left color=yellow!25,right color=red!45] (0,0) rectangle ({L:.2f},0.6);\n"
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0) rectangle ({L:.2f},0.6);\n"
    for t in range(50, 261, 25):
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(t):.2f},0) -- ({X(t):.2f},-0.12);\n"
        if t % 50 == 0:
            s += f"\\node[leg,anchor=north] at ({X(t):.2f},-0.12) {{${t}$}};\n"
    s += f"\\node[legG,anchor=west] at ({L + 0.1:.2f},-0.3) {{°C}};\n"
    # poudre (côté froid) et liquide (côté chaud)
    xf = X(tf)
    s += f"\\fill[white] (0.3,0.62) rectangle ({xf:.2f},0.78);\n"
    for k in range(int((xf - 0.3) / 0.12)):
        s += f"\\fill[otInk!45] ({0.36 + 0.12 * k:.2f},0.7) circle (0.04);\n"
    s += f"\\fill[otNavy!25] ({xf:.2f},0.6) rectangle ({min(xf + 1.6, L - 0.1):.2f},0.68);\n"
    s += f"\\draw[otGreenDark,line width=1.0pt] ({xf:.2f},-0.05) -- ({xf:.2f},1.7);\n"
    s += f"\\node[legV,anchor=south] at ({xf:.2f},1.72) {{{lab_tf}}};\n"
    s += (f"\\draw[otMuted,line width=0.4pt] ({xf - 0.9:.2f},0.76) -- ({xf - 0.62:.2f},1.0);\n"
          f"\\node[leg,anchor=south east] at ({xf - 0.5:.2f},1.0) {{poudre solide}};\n")
    s += (f"\\draw[otMuted,line width=0.4pt] ({xf + 0.8:.2f},0.69) -- ({xf + 0.62:.2f},1.0);\n"
          f"\\node[leg,anchor=south west] at ({xf + 0.5:.2f},1.0) {{gouttes de liquide}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_kofler"] = kofler(122, "limite de fusion : $122$ °C")
FIGURES["en7_kofler"] = kofler(131, "limite observée : $131$ °C")


# ====================================================================== distillation
def distillation(numeros=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] (-0.95,-0.25) -- (-0.95,0.55) arc[start angle=180,end angle=0,radius=0.95] -- (0.95,-0.25) -- cycle;\n"
    s += "\\fill[orange!25] (0,0.95) circle (0.72);\n\\fill[white] (-0.75,1.0) rectangle (0.75,1.75);\n"
    s += "\\draw[verre] (-0.14,3.1) -- (-0.14,1.62) arc[start angle=101,end angle=439,radius=0.72] -- (0.14,3.1);\n"
    s += "\\draw[otInk!40,line width=0.4pt] (-0.68,1.0) -- (0.68,1.0);\n"
    # tête de colonne et thermomètre
    s += "\\draw[verre] (-0.14,3.1) -- (-0.14,3.45) (0.14,3.1) -- (0.14,2.85);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0,3.9) -- (0,2.95);\n\\fill[red!65] (0,2.95) circle (0.06);\n"
    s += "\\fill[otInk!60] (-0.18,3.45) rectangle (0.18,3.6);\n"
    # réfrigérant droit descendant
    s += "\\draw[verre] (0.14,2.85) -- (0.6,2.6);\n"
    s += "\\filldraw[fill=cyan!10,draw=otInk!70,line width=0.8pt,rotate around={-28:(0.6,2.6)}] (0.6,2.42) rectangle (3.4,2.78);\n"
    s += "\\draw[otInk!60,line width=0.6pt,rotate around={-28:(0.6,2.6)}] (0.6,2.6) -- (3.6,2.6);\n"
    # eau : entrée en bas (côté sortie du distillat), sortie en haut
    s += f"\\draw[{EAU},line width=1.2pt,-{{Stealth[length=2mm]}}] (3.6,1.8) -- (3.08,1.62);\n"
    s += f"\\draw[{EAU},line width=1.2pt,-{{Stealth[length=2mm]}}] (1.0,2.75) -- (1.25,3.15);\n"
    s += "\\draw[verre] (3.25,1.19) -- (3.5,0.62);\n"
    # erlenmeyer collecteur
    s += "\\fill[yellow!25] (3.17,-0.25+0.35) -- (3.0,-0.25) -- (4.0,-0.25) -- (3.83,0.1) -- cycle;\n"
    s += "\\draw[verre] (3.3,0.75) -- (3.3,0.45) -- (3.0,-0.25) -- (4.0,-0.25) -- (3.7,0.45) -- (3.7,0.75);\n"
    L = [(0.0, 3.85, -0.6, 4.2, "thermomètre", "east"), (2.2, 1.95, 2.6, 2.6, "réfrigérant droit", "west"),
         (3.6, 1.8, 4.1, 1.95, "entrée de l’eau", "west"), (1.25, 3.15, 1.6, 3.55, "sortie de l’eau", "west"),
         (3.8, 0.0, 4.2, 0.15, "distillat", "west"), (0.55, 1.35, -1.2, 1.9, "mélange\\\\à séparer", "east")]
    for i, (xa, ya, xt, yt, txt, anc) in enumerate(L):
        if not numeros:
            s += leader(xa, ya, xt, yt, txt, anc)
        elif anc == "west":
            s += numero(xa, ya, xt, yt, i + 1)
        else:
            s += (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
                  f"\\node[draw=otNavy,circle,inner sep=1.2pt,font=\\otRegular\\fontsize{{9}}{{10}}\\selectfont,text=otNavy,anchor=east] at ({xt - 0.02:.2f},{yt:.2f}) {{{i + 1}}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_distillation"] = distillation()


# ====================================================================== étapes d'une synthèse
def etapes():
    E = [("1. Transformation", "les réactifs réagissent, souvent par chauffage à reflux"),
         ("2. Isolement", "on sépare le produit brut du mélange (filtration, décantation)"),
         ("3. Purification", "on élimine les impuretés (lavage, recristallisation, distillation)"),
         ("4. Analyse", "on identifie le produit et on contrôle sa pureté (CCM, $T_f$, IR)")]
    s = "\\begin{tikzpicture}\n"
    for i, (t, d) in enumerate(E):
        y = -1.35 * i
        s += f"\\node[boite,minimum width=3.3cm] (b{i}) at (0,{y:.2f}) {{{t}}};\n"
        s += (f"\\node[leg,anchor=west,text width=4.5cm,align=left,"
              f"execute at begin node={{\\hyphenpenalty=10000\\exhyphenpenalty=10000}}] at (1.9,{y:.2f}) {{{d}}};\n")
        if i:
            s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.2mm]}}] (b{i - 1}.south) -- (b{i}.north);\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_etapes"] = etapes()


# ====================================================================== ampoule à décanter (lavage)
def ampoule(haut_coul, bas_coul, leg_haut, leg_bas, interface=1.9, niveau=2.75, titre=None):
    contour = ("(-0.14,3.25) .. controls (-0.95,2.95) and (-1.05,1.9) .. (-0.08,0.78) -- (-0.08,0.05) -- "
               "(0.08,0.05) -- (0.08,0.78) .. controls (1.05,1.9) and (0.95,2.95) .. (0.14,3.25) -- cycle")
    s = "\\begin{tikzpicture}\n"
    s += f"\\begin{{scope}}\n\\clip {contour};\n"
    s += f"\\fill[{bas_coul}] (-1.2,0.0) rectangle (1.2,{interface:.2f});\n"
    s += f"\\fill[{haut_coul}] (-1.2,{interface:.2f}) rectangle (1.2,{niveau:.2f});\n"
    s += f"\\draw[otInk!45,line width=0.5pt] (-1.2,{interface:.2f}) -- (1.2,{interface:.2f});\n"
    s += "\\end{scope}\n"
    s += f"\\draw[otInk!70,line width=0.8pt] {contour};\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!75] (-0.2,3.25) rectangle (0.2,3.55);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75] (-0.28,0.38) rectangle (0.28,0.52);\n"
    s += leader(0.75, (interface + niveau) / 2, 1.25, (interface + niveau) / 2 + 0.3, leg_haut)
    s += leader(0.6, (interface + 0.9) / 2, 1.25, (interface + 0.9) / 2 - 0.3, leg_bas)
    if titre:
        s += f"\\node[legN,anchor=north] at (0.4,-0.1) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = ampoule("yellow!30", "cyan!12", "phase organique :\\\\ester ($d = 0{,}87$)", "phase aqueuse\\\\(acide, sels)",
                             titre="après lavage et décantation")


# ====================================================================== rendements (barres)
def rendement(m_th, m_exp, unite="g", titre="", d=2):
    k = 2.2 / m_th
    fm = lambda m: f"{m:.{d}f}".replace(".", "{,}")
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otNavy!25] (0,0) rectangle (1.0,{m_th * k:.3f});\n"
    s += f"\\fill[otGreenDark!70] (1.9,0) rectangle (2.9,{m_exp * k:.3f});\n"
    s += f"\\node[leg,anchor=south] at (0.5,{m_th * k + 0.03:.3f}) {{${fm(m_th)}$ {unite}}};\n"
    s += f"\\node[leg,anchor=south] at (2.4,{m_exp * k + 0.03:.3f}) {{${fm(m_exp)}$ {unite}}};\n"
    s += "\\node[leg,anchor=north,align=center] at (0.5,-0.06) {masse\\\\maximale};\n\\node[leg,anchor=north,align=center] at (2.4,-0.06) {masse\\\\obtenue};\n"
    s += "\\draw[otInk!60,line width=0.5pt] (-0.2,0) -- (3.1,0);\n"
    s += f"\\node[legV,anchor=west,align=left] at (3.35,1.1) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex4_cor"] = rendement(2.44, 1.71, titre="$\\eta = \\dfrac{1{,}71}{2{,}44} \\approx 0{,}70$\\\\soit $70\\ \\%$")
FIGURES["ex12_cor"] = rendement(3.02, 2.27, titre="$\\eta = \\dfrac{2{,}27}{3{,}02} \\approx 0{,}75$\\\\soit $75\\ \\%$")


# ====================================================================== repris de la notion 485
# ====================================================================== formules semi-développées
def demi(txt):
    """Demi-largeur et demi-hauteur approchées d'un groupe d'atomes écrit en LaTeX."""
    n = len(txt.replace("_", "").replace("$", "").replace("\\mathrm", "").replace("{", "").replace("}", ""))
    return 0.07 + 0.12 * n, 0.19


def formule(at, li, dx=0.0, dy=0.0, groupes=(), couleur="otOrange"):
    """at : dict id -> (texte, x, y) ; li : (a, b, ordre) ; groupes : liste de (ids, étiquette) surlignés."""
    s = ""
    P = {k: (x + dx, y + dy) for k, (t, x, y) in at.items()}
    for ids, lab in groupes:
        xs = [P[i][0] for i in ids]
        ys = [P[i][1] for i in ids]
        ws = [demi(at[i][0])[0] for i in ids]
        x0 = min(x - w for x, w in zip(xs, ws)) - 0.1
        x1 = max(x + w for x, w in zip(xs, ws)) + 0.1
        y0, y1 = min(ys) - 0.3, max(ys) + 0.3
        s += f"\\filldraw[fill={couleur}!12,draw={couleur}!70,line width=0.6pt,rounded corners=4pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
        if lab:
            s += f"\\node[legO,anchor=north] at ({(x0 + x1) / 2:.3f},{y0 - 0.02:.3f}) {{{lab}}};\n"
    for k, (t, x, y) in at.items():
        X, Y = P[k]
        s += f"\\node[grp] at ({X:.3f},{Y:.3f}) {{{t}}};\n"
    for a, b, n in li:
        (xa, ya), (xb, yb) = P[a], P[b]
        L = hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L

        def sortie(t, u):
            w, h = demi(t)
            tx = w / abs(u[0]) if abs(u[0]) > 1e-9 else 1e9
            ty = h / abs(u[1]) if abs(u[1]) > 1e-9 else 1e9
            return min(tx, ty) + 0.05

        ra, rb = sortie(at[a][0], (ux, uy)), sortie(at[b][0], (ux, uy))
        x0, y0, x1, y1 = xa + ux * ra, ya + uy * ra, xb - ux * rb, yb - uy * rb
        nx, ny = -uy, ux
        for o in ({1: [0], 2: [-0.05, 0.05], 3: [-0.075, 0, 0.075]}[n]):
            s += f"\\draw[{TRAIT}] ({x0 + nx * o:.3f},{y0 + ny * o:.3f}) -- ({x1 + nx * o:.3f},{y1 + ny * o:.3f});\n"
    return s


# ====================================================================== spectres infrarouges
def spectre(bandes, notes=(), largeur=7.0, hauteur=4.4, titre=None):
    """bandes : (σ, profondeur en %, largeur) ; notes : (σ, transmittance du texte, texte, ancre).
    L'axe horizontal porte -σ, pour que le nombre d'onde décroisse vers la droite avec l'axe des T à gauche."""
    expr = "96" + "".join(f"-{p}*exp(-((-x-{c})/{w})^2)" for c, p, w in bandes)
    corps = f"\\addplot[otNavy,line width=1.0pt,domain=-4000:-500,samples=700] {{{expr}}};\n"
    for sig, T, txt, anc in notes:
        corps += f"\\node[legV,anchor={anc},fill=white,inner sep=1pt,align=center] at (axis cs:{-sig},{T}) {{{txt}}};\n"
    titre_opt = f"title={{{titre}}}, title style={{font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text=otMuted}}, " if titre else ""
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, " + titre_opt +
        f"width={largeur}cm, height={hauteur}cm, xmin=-4000, xmax=-500, ymin=0, ymax=105, "
        "xtick={-4000,-3500,-3000,-2500,-2000,-1500,-1000}, "
        "xticklabels={$4\\,000$,$3\\,500$,$3\\,000$,$2\\,500$,$2\\,000$,$1\\,500$,$1\\,000$,$500$}, "
        "ytick={0,20,...,100}, minor x tick num=1, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\sigma$ (cm$^{-1}$)}, ylabel={$T$ (\\%)}]\n" + corps + "\\end{axis}\n")


# ====================================================================== formules des exercices
def benzene(cx, cy, r=0.55):
    pts = [(cx + r * cos(radians(60 * k)), cy + r * sin(radians(60 * k))) for k in range(6)]
    s = f"\\draw[{TRAIT}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + " -- cycle;\n"
    s += f"\\draw[{TRAIT}] ({cx:.3f},{cy:.3f}) circle ({0.62 * r:.3f});\n"
    return s


def lien(x0, y0, x1, y1):
    return f"\\draw[{TRAIT}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"


GC2, GC, GO, GOH, GHO, GCH, GC3 = (r"$\mathrm{CH_2}$", r"$\mathrm{C}$", r"$\mathrm{O}$", r"$\mathrm{OH}$", r"$\mathrm{HO}$",
                                    r"$\mathrm{CH}$", r"$\mathrm{CH_3}$")


def alcool_benzylique(dx=0.0, dy=0.0):
    s = benzene(dx, dy)
    s += lien(dx + 0.55, dy, dx + 0.97, dy)
    s += formule({"a": (GC2, 1.45, 0), "b": (GOH, 2.55, 0)}, [("a", "b", 1)], dx, dy)
    return s


def acide_benzoique(dx=0.0, dy=0.0):
    s = benzene(dx, dy)
    s += lien(dx + 0.55, dy, dx + 0.96, dy)
    s += formule({"c": (GC, 1.2, 0), "o": (GO, 1.2, 0.95), "d": (GOH, 2.25, 0)}, [("c", "o", 2), ("c", "d", 1)], dx, dy)
    return s


FIGURES["en4_formules"] = tikz(
    alcool_benzylique(),
    "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (3.2,0) -- (4.6,0);\n",
    "\\node[legN,anchor=south] at (3.9,0.1) {oxydation};\n",
    acide_benzoique(dx=5.3),
    "\\node[legN,anchor=north] at (1.15,-0.85) {alcool benzylique};\n",
    "\\node[legN,anchor=north] at (6.3,-0.85) {acide benzoïque};\n")

ACIDE_ETH = ({"a": (GC3, 0, 0), "b": (GC, 1.1, 0), "o": (GO, 1.1, 0.95), "c": (GOH, 2.15, 0)},
             [("a", "b", 1), ("b", "o", 2), ("b", "c", 1)])
ISOAMYL = ({"o": (GHO, 0, 0), "a": (GC2, 1.1, 0), "b": (GC2, 2.25, 0), "c": (GCH, 3.35, 0), "d": (GC3, 4.45, 0),
            "e": (GC3, 3.35, -0.95)},
           [("o", "a", 1), ("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("c", "e", 1)])
ESTER = ({"a": (GC3, 0, 0), "b": (GC, 1.1, 0), "o": (GO, 1.1, 0.95), "p": (GO, 2.0, 0), "c": (GC2, 3.0, 0),
          "d": (GC2, 4.15, 0), "e": (GCH, 5.25, 0), "f": (GC3, 6.35, 0), "g": (GC3, 5.25, -0.95)},
         [("a", "b", 1), ("b", "o", 2), ("b", "p", 1), ("p", "c", 1), ("c", "d", 1), ("d", "e", 1), ("e", "f", 1), ("e", "g", 1)])


def en8_equation():
    s = "\\begin{tikzpicture}[scale=0.85,every node/.append style={transform shape}]\n"
    s += formule(*ACIDE_ETH)
    s += "\\node[grp] at (2.85,0) {$+$};\n"
    s += formule(*ISOAMYL, dx=3.55)
    s += "\\node[legN,anchor=north] at (1.07,-0.75) {acide éthanoïque};\n"
    s += "\\node[legN,anchor=north] at (5.78,-1.6) {3-méthylbutan-1-ol};\n"
    s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (3.2,-2.15) -- (3.2,-2.95);\n"
    s += "\\node[legG,anchor=west,align=left] at (3.4,-2.55) {chauffage à reflux,\\\\acide sulfurique (catalyseur)};\n"
    s += formule(*ESTER, dy=-4.2)
    s += "\\node[grp] at (7.3,-4.2) {$+$};\n\\node[grp] at (8.0,-4.2) {$\\mathrm{H_2O}$};\n"
    s += "\\node[legN,anchor=north] at (3.2,-5.8) {éthanoate de 3-méthylbutyle\\\\(arôme de banane)};\n"
    s += "\\node[legN,anchor=north] at (8.0,-4.95) {eau};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_equation"] = en8_equation()
FIGURES["ex8_cor"] = rendement(17.9, 10.4, d=1, titre="$\\eta = \\dfrac{10{,}4}{17{,}9} \\approx 0{,}58$\\\\soit $58\\ \\%$")
FIGURES["ex11_rdt"] = rendement(3.60, 2.52, titre="$\\eta = \\dfrac{2{,}52}{3{,}60} = 0{,}70$\\\\soit $70\\ \\%$")


# ====================================================================== mélanges à séparer
def becher(x0, genre, lab):
    w, h = 1.5, 1.9
    s = ""
    if genre == "solide":
        s += f"\\fill[cyan!12] ({x0:.2f},0) rectangle ({x0 + w:.2f},1.2);\n"
        for k in range(9):
            xx, yy = x0 + 0.15 + 0.145 * k, 0.07 + 0.06 * (k % 3)
            s += f"\\fill[otInk!40] ({xx:.3f},{yy:.3f}) -- ++(0.08,0.05) -- ++(-0.03,0.07) -- ++(-0.08,-0.04) -- cycle;\n"
    elif genre == "deux":
        s += f"\\fill[cyan!12] ({x0:.2f},0) rectangle ({x0 + w:.2f},0.65);\n"
        s += f"\\fill[yellow!30] ({x0:.2f},0.65) rectangle ({x0 + w:.2f},1.2);\n"
        s += f"\\draw[otInk!45,line width=0.5pt] ({x0:.2f},0.65) -- ({x0 + w:.2f},0.65);\n"
    else:
        s += f"\\fill[yellow!22] ({x0:.2f},0) rectangle ({x0 + w:.2f},1.2);\n"
    s += f"\\draw[verre] ({x0 - 0.08:.2f},{h + 0.06:.2f}) -- ({x0:.2f},{h:.2f}) -- ({x0:.2f},0) -- ({x0 + w:.2f},0) -- ({x0 + w:.2f},{h:.2f});\n"
    s += f"\\node[legN,anchor=north,align=center] at ({x0 + w / 2:.2f},-0.1) {{{lab}}};\n"
    return s


def melanges(cor=False):
    s = "\\begin{tikzpicture}\n"
    M = [("solide", "mélange A :\\\\solide dans l’eau", "filtration\\\\sous vide"),
         ("deux", "mélange B :\\\\deux liquides", "décantation\\\\(ampoule)"),
         ("un", "mélange C :\\\\un seul liquide", "distillation")]
    for i, (g, lab, tech) in enumerate(M):
        x0 = 2.9 * i
        s += becher(x0, g, lab)
        if cor:
            s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.2mm]}}] ({x0 + 0.75:.2f},-0.95) -- ({x0 + 0.75:.2f},-1.45);\n"
            s += f"\\node[boite,anchor=north,minimum width=2.2cm] at ({x0 + 0.75:.2f},-1.5) {{{tech}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_melanges"] = melanges()
FIGURES["ex5_cor"] = melanges(cor=True)


# ====================================================================== solubilité de l'acide benzoïque
def solubilite(cor=False):
    corps = "\\addplot[otNavy,line width=1.1pt,domain=0:100,samples=120] {1.7*exp(0.0349*x)};\n"
    if cor:
        corps += "\\fill[otOrange] (axis cs:100,55.8) circle (2.2pt);\n\\fill[otOrange] (axis cs:0,1.7) circle (2.2pt);\n"
        corps += "\\node[legO,anchor=east,fill=white,inner sep=1pt] at (axis cs:94,56) {$56$ g/L à $100$ °C};\n"
        corps += "\\node[legO,anchor=south west,fill=white,inner sep=1pt] at (axis cs:3,14) {$1{,}7$ g/L à $0$ °C};\n"
        corps += "\\draw[otOrange!80!black,line width=0.4pt] (axis cs:4,14) -- (axis cs:0.9,2.6);\n"
        corps += "\\draw[otGreenDark,line width=1.0pt,-{Stealth[length=2.2mm]}] (axis cs:85,45) -- (axis cs:55,18);\n"
        corps += "\\node[legV,anchor=south east,fill=white,inner sep=1pt] at (axis cs:66,36) {refroidissement};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=100, ymin=0, ymax=60, xtick={0,20,...,100}, ytick={0,10,...,60}, "
        "minor x tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\theta$ (°C)}, ylabel={$s$ (g$\\cdot$L$^{-1}$)}]\n" + corps + "\\end{axis}\n")


FIGURES["en6_solubilite"] = solubilite()
FIGURES["ex6_cor"] = solubilite(cor=True)

# ====================================================================== banc Kofler (suite)
FIGURES["ex7_cor"] = kofler(135, "après recristallisation : $135$ °C")
FIGURES["en12_kofler"] = kofler(169, "limite observée : $169$ °C")

# ====================================================================== lavage de l'ester
FIGURES["c_ampoule"] = ampoule("yellow!30", "cyan!12", "phase organique :\\\\ester, $d = 0{,}87$", "phase aqueuse\\\\salée, plus dense",
                               titre="après agitation et décantation")
FIGURES["en9_ampoule"] = ampoule("yellow!30", "cyan!12", "phase 1", "phase 2")
SP_ESTER = [(2960, 60, 35), (2875, 38, 25), (1742, 82, 22), (1240, 72, 25), (1050, 45, 20), (1465, 25, 14), (1370, 30, 10)]
FIGURES["en9_ir"] = spectre(SP_ESTER)
FIGURES["ex9_ir"] = spectre(SP_ESTER, [(3950, 80, "pas de\\\\O–H", "north west"), (1700, 14, "C=O", "west"),
                                       (2920, 30, "C–H", "north")])


# ====================================================================== distillation : montage et courbe
FIGURES["en10_montage"] = distillation(numeros=True)
PTS = [(0, 20), (1, 24), (2, 35), (3, 55), (3.6, 70), (4, 76), (4.5, 77), (16, 77), (16.5, 88), (17, 100), (17.5, 110),
       (18, 116), (18.4, 118), (30, 118)]


def courbe_dist(cor=False):
    corps = "\\addplot[otNavy,line width=1.1pt] coordinates {" + " ".join(f"({t},{v})" for t, v in PTS) + "};\n"
    if cor:
        corps += "\\node[legV,anchor=south,align=center,fill=white,inner sep=1pt] at (axis cs:10,80) {palier à $77$ °C :\\\\l’ester distille};\n"
        corps += "\\node[legO,anchor=north east,align=center,fill=white,inner sep=1pt] at (axis cs:29.6,108) {palier à $118$ °C :\\\\l’acide distille};\n"
        corps += f"\\draw[{LECT}] (axis cs:16,0) -- (axis cs:16,77);\n"
        corps += "\\node[legN,anchor=west,align=left,fill=white,inner sep=1pt] at (axis cs:16.4,32) {on change\\\\de récipient};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=30, ymin=0, ymax=140, xtick={0,5,...,30}, ytick={0,20,...,140}, "
        "minor y tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$t$ (min)}, ylabel={$\\theta$ (°C)}]\n" + corps + "\\end{axis}\n")


FIGURES["en10_courbe"] = courbe_dist()
FIGURES["ex10_cor"] = courbe_dist(cor=True)


# ====================================================================== CCM de l'aspirine
def ccm_aspirine(cor=False):
    s = "\\begin{tikzpicture}\n"
    p, w = plaque(0, [("1", [1.5]), ("2", [2.9]), ("3", [1.5, 2.9]), ("4", [2.9])], None, front=4.6, h=5.2)
    s += p
    s += f"\\node[legN,anchor=west] at ({w + 0.1:.2f},4.6) {{front de l’éluant}};\n"
    s += f"\\node[legG,anchor=west] at ({w + 0.1:.2f},0.8) {{ligne de dépôt}};\n"
    if cor:
        s += leader(w - 0.2, 3.7, w + 0.35, 3.75, "aspirine", "west", "legV")
        s += leader(w - 0.2, 2.3, w + 0.35, 2.25, "acide salicylique\\\\(réactif restant)", "west", "legR")
    s += (f"\\node[legG,anchor=north,align=center] at ({w / 2 + 0.6:.2f},-0.55) "
          "{1 : acide salicylique ; 2 : aspirine du commerce ;\\\\3 : produit brut ; 4 : produit recristallisé};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en11_ccm"] = ccm_aspirine()
FIGURES["ex11_cor"] = ccm_aspirine(cor=True)


# ====================================================================== protocoles en étapes
COUL = {"transformation": "otOrange", "isolement": "otNavy", "purification": "otGreenDark", "analyse": "violet"}
NOMS = {"transformation": "transformation", "isolement": "isolement", "purification": "purification", "analyse": "analyse"}


def protocole(etapes, classes=None):
    s = "\\begin{tikzpicture}\n"
    for i, txt in enumerate(etapes):
        c = COUL[classes[i]] if classes else "otNavy"
        pos = "at (0,0)" if i == 0 else f"at (e{i - 1}.south)"
        dec = "" if i == 0 else ",yshift=-0.34cm"
        s += f"\\node[etap={c},anchor=north{dec}] (e{i}) {pos} {{{txt}}};\n"
        if i:
            s += f"\\draw[otMuted,line width=0.8pt,-{{Stealth[length=1.8mm]}}] (e{i - 1}.south) -- (e{i}.north);\n"
        if classes:
            s += f"\\node[leg,anchor=west,text={c}!70!black,xshift=0.2cm] at (e{i}.east) {{{NOMS[classes[i]]}}};\n"
    return s + "\\end{tikzpicture}"


SAVON = ["a. Dans un ballon : huile, solution de soude, éthanol, grains de pierre ponce ; chauffage à reflux pendant $30$ min.",
         "b. Verser le mélange refroidi dans de l’eau salée saturée : le savon précipite.",
         "c. Filtrer sous vide sur un entonnoir Büchner.",
         "d. Laver le solide avec un peu d’eau salée glacée.",
         "e. Sécher le savon entre deux feuilles de papier filtre.",
         "f. Mesurer le pH d’une solution du savon et vérifier qu’elle mousse."]
FIGURES["en1_protocole"] = protocole(SAVON)
FIGURES["ex1_cor"] = protocole(SAVON, ["transformation", "isolement", "isolement", "purification", "purification", "analyse"])
PARA = ["1. Mélanger 4-aminophénol, eau et anhydride éthanoïque ; chauffer au bain-marie à $80$ °C pendant $10$ min.",
        "2. Refroidir dans un bain d’eau glacée : des cristaux apparaissent.",
        "3. Filtrer sous vide ; rincer à l’eau glacée.",
        "4. Recristalliser dans l’eau ; filtrer ; sécher à l’étuve.",
        "5. Mesurer la température de fusion ; réaliser une CCM."]
FIGURES["ex12_etapes"] = protocole(PARA, ["transformation", "isolement", "isolement", "purification", "analyse"])


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 10, question 1 : le montage de distillation simple, éléments numérotés et nommés
_s = FIGURES["c_distillation"]
for _i, _t in enumerate(["thermomètre", "réfrigérant droit", "entrée de l’eau", "sortie de l’eau", "distillat", "mélange\\\\à séparer"]):
    assert _s.count("{" + _t + "}") == 1, _t
    _s = _s.replace("{" + _t + "}", "{" + f"{_i + 1}. " + _t + "}")
FIGURES["ex10_montage_cor"] = _s.replace("\\end{tikzpicture}",
    "\\node[legN,anchor=north] at (1.5,-0.45) {montage de distillation simple};\n\\end{tikzpicture}")
