# -*- coding: utf-8 -*-
"""Figures de la notion « Lentilles minces et vision » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- lentille mince convergente de centre O, foyers F et F' symétriques, distance focale f' ;
- la position de l’image est calculée (relation de conjugaison, utilisée seulement en interne, hors programme de Seconde)
  pour que les trois rayons particuliers issus de B se coupent exactement en B' ; mêmes échelles horizontale et verticale ;
- grandissement γ = A'B'/AB = OA'/OA (valeurs algébriques), relu par verif_514.py ;
- les schémas d’énoncé ne portent jamais la réponse.
"""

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
  axe/.style={otInk!60,line width=0.6pt,dash pattern=on 4pt off 1.5pt on 1pt off 1.5pt},
  lent/.style={otNavy,line width=1.4pt,{Stealth[length=2.4mm]}-{Stealth[length=2.4mm]}},
  ray/.style={red!75!black,line width=0.9pt},
  rayF/.style={red!75!black,line width=0.9pt,-{Stealth[length=2.2mm]}},
  ray2/.style={otGreenDark,line width=0.9pt},
  ray3/.style={blue!65!black,line width=0.9pt},
  objet/.style={otOrange!85!black,line width=1.6pt,-{Stealth[length=2.6mm]}},
  image/.style={violet!75!black,line width=1.6pt,-{Stealth[length=2.6mm]}},
  cote/.style={otInk!75,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  rappel/.style={otMuted,line width=0.45pt,dash pattern=on 1.5pt off 1.5pt},
}
"""

FIGURES = {}


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.045):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def image_de(f, OA, AB):
    """Position et taille algébriques de l’image (cm réels)."""
    OA2 = 1 / (1 / f + 1 / OA)
    return OA2, AB * OA2 / OA


def lentille(h, x=0.0):
    return f"\\draw[lent] ({x:.3f},{-h:.3f}) -- ({x:.3f},{h:.3f});\n"


def repere(xmin, xmax, f, k, foyers=True, noms=True, y_lab=-0.12):
    s = f"\\draw[axe] ({xmin:.3f},0) -- ({xmax:.3f},0);\n" + pt(0, 0)
    if noms:
        s += lab(-0.06, -0.1, "O", "leg", "north east")
    if foyers:
        s += f"\\draw[otInk!80,line width=0.7pt] ({-f / k:.3f},-0.08) -- ({-f / k:.3f},0.08);\n" + lab(-f / k - 0.05, -0.1, "F", "leg", "north east")
        s += f"\\draw[otInk!80,line width=0.7pt] ({f / k:.3f},-0.08) -- ({f / k:.3f},0.08);\n" + lab(f / k + 0.05, 0.1, "F$'$", "leg", "south west")
    return s


def segment_prolonge(x1, y1, x2, y2, xfin):
    """Point de la droite (x1, y1)-(x2, y2) d’abscisse xfin."""
    return xfin, y1 + (y2 - y1) * (xfin - x1) / (x2 - x1)


def construction(f, OA, AB, k, h_lent=None, xmax_extra=0.8, rayons=(1, 2, 3), image=True, noms=True, objet=True,
                 couleurs=("ray", "ray2", "ray3"), foyers=True, nom_O=True):
    """Construction complète à l’échelle k (cm réels par cm de figure)."""
    OA2, A2B2 = image_de(f, OA, AB)
    xa, yb = OA / k, AB / k
    xi, yi = OA2 / k, A2B2 / k
    h = h_lent or max(abs(yb), abs(yi)) + 0.35
    xmin, xmax = min(xa, -f / k) - 0.5, max(xi, f / k) + xmax_extra
    s = repere(xmin, xmax, f, k, foyers=foyers, noms=nom_O) + lentille(h)
    if objet:
        s += f"\\draw[objet] ({xa:.3f},0) -- ({xa:.3f},{yb:.3f});\n"
        if noms:
            s += lab(xa - 0.04, -0.1, "A", "leg", "north east") + lab(xa - 0.08, yb, "B", "leg", "east")
    xr = xi + 0.6
    if 1 in rayons:            # par le centre optique : non dévié
        x3, y3 = segment_prolonge(xa, yb, 0, 0, xr)
        s += f"\\draw[{couleurs[0]}] ({xa:.3f},{yb:.3f}) -- ({x3:.3f},{y3:.3f});\n"
    if 2 in rayons:            # parallèle à l’axe, puis par F'
        x3, y3 = segment_prolonge(0, yb, f / k, 0, xr)
        s += f"\\draw[{couleurs[1]}] ({xa:.3f},{yb:.3f}) -- (0,{yb:.3f}) -- ({x3:.3f},{y3:.3f});\n"
    if 3 in rayons:            # par F, puis parallèle à l’axe
        x2, y2 = segment_prolonge(xa, yb, -f / k, 0, 0)
        s += f"\\draw[{couleurs[2]}] ({xa:.3f},{yb:.3f}) -- (0,{y2:.3f}) -- ({xr:.3f},{y2:.3f});\n"
    if image:
        s += f"\\draw[image] ({xi:.3f},0) -- ({xi:.3f},{yi:.3f});\n"
        if noms:
            s += lab(xi, 0.12 if yi < 0 else -0.12, "A$'$", "leg", "south" if yi < 0 else "north")
            s += lab(xi - 0.1, yi - 0.06, "B$'$", "leg", "north east")
    return s, (OA2, A2B2)


# ====================================================================== cours : lentille convergente et foyer image
F_C1 = 3.0                                    # cm sur la figure


def foyer_cours():
    s = "\\begin{tikzpicture}\n" + repere(-3.6, 4.6, F_C1, 1.0) + lentille(1.4)
    for y in (-0.9, -0.45, 0.45, 0.9):
        s += f"\\draw[rayF] (-3.4,{y:.2f}) -- (-1.6,{y:.2f});\n\\draw[ray] (-1.6,{y:.2f}) -- (0,{y:.2f});\n"
        x3, y3 = segment_prolonge(0, y, F_C1, 0, 4.4)
        s += f"\\draw[ray] (0,{y:.2f}) -- ({x3:.3f},{y3:.3f});\n"
    s += f"\\draw[cote] (0,-1.75) -- ({F_C1:.2f},-1.75);\n" + lab(F_C1 / 2, -1.83, "distance focale $f'$", "leg", "north")
    s += lab(-3.5, 1.15, "rayons parallèles\\\\à l’axe", "legR", "south west") + lab(0.12, 1.45, "lentille\\\\convergente", "legN", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["c_foyer"] = foyer_cours()


# ====================================================================== cours : les trois rayons particuliers
def rayons_cours():
    s = "\\begin{tikzpicture}\n"
    f, xb, yb = 1.5, -3.0, 0.7
    textes = ["(1) passe par O :\\\\non dévié", "(2) parallèle à l’axe :\\\\ressort par F$'$", "(3) passe par F :\\\\ressort parallèle"]
    for j in range(3):
        y0 = -2.1 * j
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + repere(-3.4, 3.6, f, 1.0, noms=(j == 0)) + lentille(1.0) + pt(xb, yb, "otOrange!85!black", 0.06)
        if j == 0:
            x3, y3 = segment_prolonge(xb, yb, 0, 0, 3.4)
            s += f"\\draw[ray] ({xb},{yb}) -- ({x3:.3f},{y3:.3f});\n"
        elif j == 1:
            x3, y3 = segment_prolonge(0, yb, f, 0, 3.4)
            s += f"\\draw[ray2] ({xb},{yb}) -- (0,{yb}) -- ({x3:.3f},{y3:.3f});\n"
        else:
            x2, y2 = segment_prolonge(xb, yb, -f, 0, 0)
            s += f"\\draw[ray3] ({xb},{yb}) -- (0,{y2:.3f}) -- (3.4,{y2:.3f});\n"
        s += lab(3.7, 0.1, textes[j], "leg", "west") + "\\end{scope}\n"
    s += lab(-3.4, 0.85, "B", "legO", "south")
    return s + "\\end{tikzpicture}"


FIGURES["c_rayons"] = rayons_cours()


# ====================================================================== cours : construction de l’image
F_C, OA_C, AB_C, K_C = 10.0, -15.0, 3.0, 6.0      # cm réels ; cm réels par cm de figure


def image_cours():
    s, (OA2, A2B2) = construction(F_C, OA_C, AB_C, K_C)
    s = "\\begin{tikzpicture}\n" + s
    s += lab(-2.9, -1.6, f"$f' = {F_C:.0f}$ cm ; $OA = {abs(OA_C):.0f}$ cm ; $AB = {fr(AB_C)}$ cm\\\\échelle : $1$ cm pour ${K_C:.0f}$ cm", "legG", "north west")
    s += lab(-2.9, -2.5, f"image : $OA' = {OA2:.0f}$ cm, $A'B' = {fr(abs(A2B2))}$ cm, renversée", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_image"] = image_cours()


# ====================================================================== cours : l’œil et l’œil réduit
def oeil_cours():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,0) circle (1.2);\n"
    s += "\\draw[otNavy!70,line width=1.0pt] (-1.2,0.55) arc[start angle=155,end angle=205,radius=1.3];\n"
    s += "\\filldraw[fill=otSky!35,draw=otNavy!70,line width=0.6pt] (-0.75,0) ellipse (0.16 and 0.42);\n"
    s += "\\draw[otInk!85,line width=1.4pt] (-0.95,0.42) -- (-0.95,0.75) (-0.95,-0.42) -- (-0.95,-0.75);\n"
    s += "\\draw[red!60!black,line width=1.6pt] (1.2,0) arc[start angle=0,end angle=55,radius=1.2] (1.2,0) arc[start angle=0,end angle=-55,radius=1.2];\n"
    s += lab(-1.5, 0.9, "iris", "leg", "east") + lab(-0.75, -1.3, "cristallin", "legN", "north") + lab(1.0, 1.1, "rétine", "legR", "south west")
    s += lab(0, -1.85, "œil réel (simplifié)", "legG", "north")
    x0 = 3.6
    s += f"\\draw[axe] ({x0 - 0.6:.2f},0) -- ({x0 + 2.4:.2f},0);\n"
    s += f"\\draw[otInk!85,line width=1.4pt] ({x0:.2f},0.42) -- ({x0:.2f},0.9) ({x0:.2f},-0.42) -- ({x0:.2f},-0.9);\n"
    s += f"\\draw[lent] ({x0 + 0.25:.2f},-0.7) -- ({x0 + 0.25:.2f},0.7);\n"
    s += f"\\draw[red!60!black,line width=2.0pt] ({x0 + 1.95:.2f},-0.9) -- ({x0 + 1.95:.2f},0.9);\n"
    s += f"\\draw[cote] ({x0 + 0.25:.2f},-1.15) -- ({x0 + 1.95:.2f},-1.15);\n" + lab(x0 + 1.1, -1.23, "$17$ mm", "leg", "north")
    s += lab(x0 - 0.1, 0.75, "diaphragme", "leg", "east") + lab(x0 + 0.25, 0.95, "lentille", "legN", "south")
    s += lab(x0 + 2.05, 0.3, "écran", "legR", "west")
    s += lab(x0 + 1.0, -1.85, "œil réduit (modèle)", "legG", "north")
    return s + "\\end{tikzpicture}"


FIGURES["c_oeil"] = oeil_cours()


# ====================================================================== exercice 1 : reconnaître une lentille convergente
F1_MES = 8.0                                     # cm


def profil(x, bords_minces):
    if bords_minces:
        return (f"\\filldraw[fill=otSky!25,draw=otNavy!70,line width=0.7pt] ({x:.2f},1.0) .. controls ({x + 0.45:.2f},0.5) and ({x + 0.45:.2f},-0.5) .. ({x:.2f},-1.0) "
                f".. controls ({x - 0.45:.2f},-0.5) and ({x - 0.45:.2f},0.5) .. ({x:.2f},1.0);\n")
    return (f"\\filldraw[fill=otSky!25,draw=otNavy!70,line width=0.7pt] ({x - 0.3:.2f},1.0) -- ({x + 0.3:.2f},1.0) .. controls ({x + 0.08:.2f},0.4) and ({x + 0.08:.2f},-0.4) .. "
            f"({x + 0.3:.2f},-1.0) -- ({x - 0.3:.2f},-1.0) .. controls ({x - 0.08:.2f},-0.4) and ({x - 0.08:.2f},0.4) .. ({x - 0.3:.2f},1.0);\n")


def ex1(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (minces, nom) in enumerate(((True, "lentille (a)"), (False, "lentille (b)"))):
        x0 = 4.2 * k
        s += profil(x0, minces) + lab(x0, -1.15, nom, "legN", "north")
        if cor:
            for y in (-0.6, 0.0, 0.6):
                s += f"\\draw[ray] ({x0 - 1.6:.2f},{y:.2f}) -- ({x0:.2f},{y:.2f});\n"
                if minces:
                    x3, y3 = segment_prolonge(x0, y, x0 + 1.6, 0, x0 + 2.3)
                else:
                    x3, y3 = x0 + 1.8, y * 1.9
                s += f"\\draw[ray] ({x0:.2f},{y:.2f}) -- ({x3:.3f},{y3:.3f});\n"
            s += lab(x0 + 0.8, 1.15, "convergente" if minces else "divergente", "legP", "south")
    if not cor:
        s += lab(-0.6, -1.75, "vues de profil : (a) bords minces, centre épais ;\\\\(b) bords épais, centre mince", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex1_focale():
    s = "\\begin{tikzpicture}\n"
    k = 2.0
    s += profil(0, True) + f"\\draw[axe] (-1.8,0) -- ({F1_MES / k + 0.8:.2f},0);\n"
    for y in (-0.7, -0.35, 0.35, 0.7):
        s += f"\\draw[ray] (-1.7,{y:.2f}) -- (0,{y:.2f}) -- ({F1_MES / k:.3f},0);\n"
    s += f"\\fill[otOrange!85!black] ({F1_MES / k:.3f},0) circle (0.08);\n\\draw[otInk!60,line width=1.4pt] ({F1_MES / k + 0.05:.3f},-1.0) -- ({F1_MES / k + 0.05:.3f},1.0);\n"
    s += lab(F1_MES / k + 0.15, 0.95, "feuille", "legG", "south west") + lab(-0.5, 0.95, "lumière du Soleil", "legO", "south east")
    s += f"\\draw[cote] (0,-1.3) -- ({F1_MES / k:.3f},-1.3);\n" + lab(F1_MES / k / 2, -1.38, f"$f' = {fr(F1_MES)}$ cm", "leg", "north")
    return s + "\\end{tikzpicture}"


FIGURES["en1_lentilles"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)
FIGURES["ex1_cor2"] = ex1_focale()


# ====================================================================== exercice 2 : les foyers (f' = 5,0 cm, échelle 1 : 1)
F2 = 5.0


FIGURES["en2_foyers"] = "\\begin{tikzpicture}\n" + repere(-3.0, 3.0, F2, 2.0, foyers=False) + lentille(1.0) + lab(-2.9, -1.2, "lentille de distance focale $f' = 5{,}0$ cm", "legG", "north west") + "\\end{tikzpicture}"


def ex2_cor():
    k = 2.0
    s = "\\begin{tikzpicture}\n" + repere(-3.4, 3.4, F2, k) + lentille(1.0)
    for y in (0.45, 0.8):
        x3, y3 = segment_prolonge(0, y, F2 / k, 0, 3.3)
        s += f"\\draw[ray] (-3.3,{y:.2f}) -- (0,{y:.2f}) -- ({x3:.3f},{y3:.3f});\n"
    # rayon passant par F, ressortant parallèle
    yl = -0.6
    x1, y1 = segment_prolonge(-F2 / k, 0, 0, yl, -3.3)
    s += f"\\draw[ray3] ({x1:.3f},{y1:.3f}) -- (0,{yl:.2f}) -- (3.3,{yl:.2f});\n"
    s += f"\\draw[cote] ({-F2 / k:.2f},-1.3) -- (0,-1.3);\n\\draw[cote] (0,-1.3) -- ({F2 / k:.2f},-1.3);\n"
    s += lab(-F2 / k / 2, -1.38, "$5{,}0$ cm", "leg", "north") + lab(F2 / k / 2, -1.38, "$5{,}0$ cm", "leg", "north")
    s += lab(-3.3, 1.05, "$1$ cm pour $2$ cm", "legG", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor"] = ex2_cor()


# ====================================================================== exercice 3 : les trois rayons particuliers depuis B
F3, OA3, AB3, K3 = 4.0, -7.0, 2.4, 2.0


def ex3(cor=False):
    s, (OA2, A2B2) = construction(F3, OA3, AB3, K3, rayons=(1, 2, 3) if cor else (), image=False, objet=False, xmax_extra=1.2)
    s = "\\begin{tikzpicture}\n" + s + pt(OA3 / K3, AB3 / K3, "otOrange!85!black", 0.07) + lab(OA3 / K3 - 0.1, AB3 / K3, "B", "legO", "east")
    if cor:
        s += pt(OA2 / K3, A2B2 / K3, "violet!75!black", 0.07) + lab(OA2 / K3 - 0.1, A2B2 / K3 - 0.06, "B$'$", "legP", "north east")
    return s + "\\end{tikzpicture}"


FIGURES["en3_rayons"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : construire une image
F4, OA4, AB4, K4 = 4.0, -6.0, 1.5, 2.4


def ex4(cor=False):
    s, (OA2, A2B2) = construction(F4, OA4, AB4, K4, rayons=(1, 2, 3) if cor else (), image=cor)
    s = "\\begin{tikzpicture}\n" + s
    s += lab(OA4 / K4 - 0.4, -1.75, f"$f' = {fr(F4)}$ cm ; $OA = {fr(abs(OA4))}$ cm ; $AB = {fr(AB4)}$ cm\\\\échelle : $1$ cm pour ${fr(K4)}$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en4_image"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : grandissement sur un banc d’optique
F5, OA5, AB5, K5 = 15.0, -20.0, 4.0, 10.0


def banc5():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!20] (-3.4,-0.9) rectangle (6.6,-0.75);\n"
    s += "\\filldraw[fill=yellow!50!orange,draw=otOrange!80!black] (-3.25,0.25) rectangle (-2.95,0.75);\n" + lab(-3.1, 0.8, "lampe", "legO", "south")
    s += f"\\draw[objet] ({OA5 / K5:.2f},0.1) -- ({OA5 / K5:.2f},{0.1 + AB5 / K5:.2f});\n" + lab(OA5 / K5, 0.62, "objet", "legO", "south")
    s += lentille(0.7) + lab(0, 0.75, "lentille", "legN", "south")
    OA2, A2B2 = image_de(F5, OA5, AB5)
    s += f"\\draw[otInk!70,line width=2.0pt] ({OA2 / K5:.2f},-0.75) -- ({OA2 / K5:.2f},1.0);\n" + lab(OA2 / K5, 1.05, "écran", "legG", "south")
    s += f"\\draw[cote] ({OA5 / K5:.2f},-1.2) -- (0,-1.2);\n\\draw[cote] (0,-1.2) -- ({OA2 / K5:.2f},-1.2);\n"
    s += lab(OA5 / K5 / 2, -1.28, "$20$ cm", "leg", "north") + lab(OA2 / K5 / 2, -1.28, "$60$ cm", "leg", "north")
    return s + "\\end{tikzpicture}"


def ex5_cor():
    s, (OA2, A2B2) = construction(F5, OA5, AB5, K5)
    s = "\\begin{tikzpicture}\n" + s
    s += lab(-2.5, -1.75, f"$\\gamma = \\dfrac{{A'B'}}{{AB}} = \\dfrac{{-12}}{{4{{,}}0}} = -3$", "legP", "north west")
    s += lab(-2.5, -2.6, "échelle : $1$ cm pour $10$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en5_banc"] = banc5()
FIGURES["ex5_cor"] = ex5_cor()


# ====================================================================== exercice 6 : projecteur de diapositives (distances non respectées)
F6, OA6, AB6 = 10.0, -10.5, 2.4                  # cm


def projecteur(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[axe] (-2.2,0) -- (6.4,0);\n"
    s += "\\filldraw[fill=yellow!50!orange,draw=otOrange!80!black] (-2.1,-0.3) rectangle (-1.75,0.3);\n" + lab(-1.92, -0.35, "lampe", "legO", "north")
    s += "\\draw[otInk!70,line width=1.0pt] (-1.1,-0.45) rectangle (-1.0,0.45);\n" + lab(-1.05, 0.5, "diapositive\\\\(placée à l’envers)" if cor else "diapositive", "leg", "south")
    s += lentille(0.6) + lab(0, -0.65, "objectif", "legN", "north")
    s += "\\draw[otInk!70,line width=2.4pt] (6.2,-1.95) -- (6.2,1.95);\n" + lab(6.2, 2.0, "écran", "legG", "south")
    s += "\\draw[cote] (-1.05,-2.25) -- (0,-2.25);\n\\draw[cote] (0,-2.25) -- (6.2,-2.25);\n"
    s += lab(-0.52, -2.33, "$10{,}5$ cm", "leg", "north") + lab(3.1, -2.33, "$2{,}10$ m", "leg", "north")
    if cor:
        y_img = 0.3 * 6.05 / 1.05
        s += f"\\draw[objet] (-1.05,0) -- (-1.05,-0.3);\n\\draw[image] (6.05,0) -- (6.05,{y_img:.3f});\n"
        s += f"\\draw[ray] (-1.05,-0.3) -- (6.05,{y_img:.3f});\n"
        s += lab(5.95, -0.15, "image renversée,\\\\$20$ fois plus grande", "legP", "north east")
    s += lab(-2.2, -2.8, "distances et tailles non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en6_projecteur"] = projecteur()
FIGURES["ex6_cor"] = projecteur(cor=True)


# ====================================================================== exercice 7 : œil réduit (distances non respectées)
F7_MM, H7, D7 = 17.0, 10.0, 50.0                 # mm ; m ; m


def oeil_arbre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[axe] (-4.6,0) -- (2.2,0);\n"
    s += "\\draw[otGreenDark,line width=2.0pt] (-4.3,0) -- (-4.3,1.0);\n\\filldraw[fill=green!35,draw=otGreenDark] (-4.3,1.25) circle (0.35);\n" + lab(-4.3, -0.1, "arbre", "legV", "north")
    s += f"\\draw[otInk!85,line width=1.4pt] (0,0.35) -- (0,0.7) (0,-0.35) -- (0,-0.7);\n" + lentille(0.5, 0.15)
    s += "\\draw[red!60!black,line width=2.0pt] (1.9,-0.8) -- (1.9,0.8);\n" + lab(1.95, 0.85, "rétine", "legR", "south")
    s += "\\draw[cote] (0.15,-1.05) -- (1.9,-1.05);\n" + lab(1.02, -1.13, "$17$ mm", "leg", "north")
    s += "\\draw[cote] (-4.3,-1.05) -- (0.15,-1.05);\n" + lab(-2.1, -1.13, "$50$ m", "leg", "north")
    if cor:
        y_r = -1.6 * (1.9 - 0.15) / (0.15 + 4.3)
        s += f"\\draw[ray] (-4.3,1.6) -- (1.9,{y_r:.3f});\n\\draw[image] (1.75,0) -- (1.75,{y_r * 1.6 / 1.75:.3f});\n"
        s += lab(2.0, -0.45, "image\\\\renversée", "legP", "west")
    s += lab(-4.6, -1.6, "distances et tailles non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en7_oeil"] = oeil_arbre()
FIGURES["ex7_cor"] = oeil_arbre(cor=True)
FIGURES["ex7_cor2"] = oeil_cours()


# ====================================================================== exercice 8 : appareil photo
F8_MM, H8_M, D8_M = 50.0, 1.80, 3.0
OA2_8 = 1 / (1 / F8_MM - 1 / (D8_M * 1000))      # mm


def appareil(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (0.6,-0.9) rectangle (2.6,0.9);\n"
    s += lentille(0.75, 0.6) + "\\draw[otInk!80,line width=2.2pt] (2.45,-0.7) -- (2.45,0.7);\n"
    s += lab(2.5, 0.95, "capteur", "leg", "south") + lab(0.6, -0.95, "objectif", "legN", "north")
    s += "\\draw[axe] (-4.4,0) -- (3.0,0);\n" + "\\draw[objet] (-4.1,0) -- (-4.1,1.3);\n" + lab(-4.1, -0.1, "personne", "legO", "north")
    s += "\\draw[cote] (-4.1,-1.4) -- (0.6,-1.4);\n\\draw[cote] (0.6,-1.4) -- (2.45,-1.4);\n"
    s += lab(-1.75, -1.48, "$3{,}0$ m", "leg", "north") + lab(1.52, -1.48, "$50{,}8$ mm", "leg", "north")
    if cor:
        y_r = -1.3 * (2.45 - 0.6) / (0.6 + 4.1)
        s += f"\\draw[ray] (-4.1,1.3) -- (2.45,{y_r:.3f});\n\\draw[image] (2.38,0) -- (2.38,{y_r * 1.78 / 1.85:.3f});\n"
        s += lab(2.7, -0.4, "image renversée", "legP", "west")
    s += lab(-4.4, -1.95, "distances et tailles non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en8_photo"] = appareil()
FIGURES["ex8_cor"] = appareil(cor=True)


def capteur8():
    s = "\\begin{tikzpicture}\n"
    k = 0.1                                   # cm par mm
    h_img = H8_M * 1000 * OA2_8 / (D8_M * 1000)
    for j, (w, hh, titre) in enumerate(((36, 24, "appareil tenu\\\\horizontalement"), (24, 36, "appareil tenu\\\\verticalement"))):
        x0 = 4.4 * j
        s += f"\\filldraw[fill=otSky!12,draw=otInk!70,line width=0.7pt] ({x0:.2f},0) rectangle ({x0 + w * k:.2f},{hh * k:.2f});\n"
        s += f"\\fill[violet!45] ({x0 + w * k / 2 - 0.12:.3f},{(hh - h_img) / 2 * k:.3f}) rectangle ({x0 + w * k / 2 + 0.12:.3f},{(hh + h_img) / 2 * k:.3f});\n" if h_img <= hh else \
            f"\\fill[violet!45] ({x0 + w * k / 2 - 0.12:.3f},{-(h_img - hh) / 2 * k:.3f}) rectangle ({x0 + w * k / 2 + 0.12:.3f},{(hh + (h_img - hh) / 2) * k:.3f});\n"
        s += lab(x0 + w * k / 2, -0.45, titre, "legN", "north")
    s += lab(0, 4.2, f"image de la personne : ${fr(h_img)}$ mm ; capteur de $24$ mm sur $36$ mm", "legP", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor2"] = capteur8()


# ====================================================================== exercice 9 : Python (positions mesurées, f' = 6 cm)
OA9 = [-9, -12, -18, -30]
OA2_9 = [18, 12, 9, 7.5]
AB9 = 4.0


def ex9(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 6.0
    s += repere(-5.5, 3.5, 6.0, k) + lentille(0.9)
    for j, x in enumerate(OA9):
        s += f"\\draw[objet] ({x / k:.2f},0) -- ({x / k:.2f},{AB9 / k:.2f});\n" + lab(x / k, AB9 / k + 0.08, f"A$_{j + 1}$", "legO", "south")
        if cor:
            xi = OA2_9[j] / k
            yi = AB9 * OA2_9[j] / x / k
            s += f"\\draw[image] ({xi:.2f},0) -- ({xi:.2f},{yi:.3f});\n"
    if cor:
        s += lab(3.08, -1.15, "A$'_1$", "legP", "west") + lab(1.2, -0.22, "A$'_4$", "legP", "north east")
        s += lab(-5.4, -1.6, "images renversées, plus petites quand l’objet s’éloigne", "legP", "north west")
    s += lab(-5.4, -0.75, "$1$ cm pour $6$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en9_python"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : image de même taille
F10, OA10, AB10, K10 = 12.0, -24.0, 2.0, 6.0


def ex10(cor=False):
    s, (OA2, A2B2) = construction(F10, OA10, AB10, K10, rayons=(1, 2, 3) if cor else (), image=True, xmax_extra=0.9, foyers=cor, nom_O=not cor)
    s = "\\begin{tikzpicture}\n" + s
    s += f"\\draw[cote] ({OA10 / K10:.2f},-0.75) -- ({OA2 / K10:.2f},-0.75);\n" + lab(0, -0.83, "$48$ cm entre l’objet et l’écran", "leg", "north")
    s += lab(OA10 / K10 - 0.4, -1.4, "$1$ cm pour $6$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en10_meme_taille"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : l’œil qui lit
F11_LOIN, F11_LECTURE, D11_RET = 17.0, 15.9, 17.0     # mm
H11_LETTRE, D11_LIVRE = 3.0, 250.0                   # mm


def oeil_lecture(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[axe] (-4.0,0) -- (2.4,0);\n"
    s += "\\draw[objet] (-3.6,0) -- (-3.6,0.9);\n" + lab(-3.6, -0.1, "lettre", "legO", "north")
    s += "\\draw[otInk!85,line width=1.4pt] (0,0.35) -- (0,0.7) (0,-0.35) -- (0,-0.7);\n" + lentille(0.5, 0.15)
    s += "\\draw[red!60!black,line width=2.0pt] (1.9,-0.8) -- (1.9,0.8);\n" + lab(1.95, 0.85, "rétine", "legR", "south")
    s += "\\draw[cote] (0.15,-1.05) -- (1.9,-1.05);\n" + lab(1.02, -1.13, "$17$ mm", "leg", "north")
    s += "\\draw[cote] (-3.6,-1.05) -- (0.15,-1.05);\n" + lab(-1.72, -1.13, "$25$ cm", "leg", "north")
    if cor:
        yb = 0.9
        y_img = -yb * (1.75 - 0.15) / (0.15 + 3.6)      # rayon par le centre optique (0,15 ; 0)
        y_ret = -yb * (1.9 - 0.15) / (0.15 + 3.6)
        s += f"\\draw[ray] (-3.6,{yb}) -- (1.9,{y_ret:.3f});\n\\draw[image] (1.75,0) -- (1.75,{y_img:.3f});\n"
        s += lab(2.0, -0.4, "image\\\\renversée", "legP", "west")
    s += lab(-4.0, -1.6, "distances et tailles non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


def accommodation():
    s = "\\begin{tikzpicture}\n"
    for j, (f, titre, bombe) in enumerate(((F11_LOIN, "regard au loin : $f' = 17$ mm", 0.12), (F11_LECTURE, "lecture : $f' = 15{,}9$ mm", 0.22))):
        y0 = -2.0 * j
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n"
        s += f"\\filldraw[fill=otSky!35,draw=otNavy!70,line width=0.6pt] (0,0) ellipse ({bombe:.2f} and 0.55);\n"
        s += "\\draw[red!60!black,line width=2.0pt] (1.7,-0.7) -- (1.7,0.7);\n\\draw[axe] (-2.2,0) -- (2.1,0);\n"
        s += lab(-2.2, 0.75, titre, "legN", "south west") + "\\end{scope}\n"
    s += lab(-2.2, -2.85, "pour voir de près, le cristallin se bombe :\\\\il devient plus convergent", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en11_lecture"] = oeil_lecture()
FIGURES["ex11_cor"] = oeil_lecture(cor=True)
FIGURES["ex11_cor2"] = accommodation()


# ====================================================================== exercice 12 : objectif de smartphone
F12_MM, H12_M, D12_M, CAPTEUR12_MM = 4.0, 1.70, 3.4, 3.6
OA2_12 = 1 / (1 / F12_MM - 1 / (D12_M * 1000))


def smartphone(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt,rounded corners=4pt] (1.6,-1.3) rectangle (2.4,1.3);\n"
    s += lentille(0.45, 1.75) + "\\draw[otInk!85,line width=2.0pt] (2.3,-0.45) -- (2.3,0.45);\n"
    s += lab(2.45, 0.5, "capteur", "leg", "west") + lab(1.75, -1.35, "téléphone", "legN", "north")
    s += "\\draw[axe] (-4.3,0) -- (2.35,0);\n\\draw[objet] (-4.0,0) -- (-4.0,1.4);\n" + lab(-4.0, -0.1, "personne", "legO", "north")
    s += "\\draw[cote] (-4.0,-1.75) -- (1.75,-1.75);\n" + lab(-1.12, -1.83, "$3{,}4$ m", "leg", "north")
    if cor:
        y_r = -1.4 * (2.3 - 1.75) / (1.75 + 4.0)
        s += f"\\draw[ray] (-4.0,1.4) -- (2.3,{y_r:.3f});\n\\draw[image] (2.22,0) -- (2.22,{y_r * 0.47 / 0.55:.3f});\n"
        s += lab(2.45, -0.25, "image\\\\renversée\\\\$\\approx 2{,}0$ mm", "legP", "north west")
    s += lab(-4.3, -2.3, "distances et tailles non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en12_smartphone"] = smartphone()
FIGURES["ex12_cor"] = smartphone(cor=True)



# ====================================================================== exercice 3 : un schéma par rayon particulier
def ex3_rayon(n):
    s, (OA2, A2B2) = construction(F3, OA3, AB3, K3, rayons=(n,), image=False, objet=False, xmax_extra=1.2)
    s = "\\begin{tikzpicture}\n" + s + pt(OA3 / K3, AB3 / K3, "otOrange!85!black", 0.07) + lab(OA3 / K3 - 0.1, AB3 / K3, "B", "legO", "east")
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor1"] = ex3_rayon(1)
FIGURES["ex3_cor2"] = ex3_rayon(2)
FIGURES["ex3_cor3"] = ex3_rayon(3)


# ====================================================================== exercice 9, question 1 : distances algébriques
def ex9_sens():
    k = 6.0
    xa, ya = OA9[0] / k, AB9 / k
    xi, yi = OA2_9[0] / k, AB9 * OA2_9[0] / OA9[0] / k
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] (-2.4,0) -- (3.7,0);\n" + lentille(0.9) + pt(0, 0) + lab(-0.06, -0.1, "O", "leg", "north east")
    s += f"\\draw[objet] ({xa:.3f},0) -- ({xa:.3f},{ya:.3f});\n" + lab(xa - 0.04, -0.1, "A", "legO", "north east")
    s += f"\\draw[image] ({xi:.3f},0) -- ({xi:.3f},{yi:.3f});\n" + lab(xi, 0.12, "A$'$", "legP", "south")
    s += f"\\draw[-{{Stealth}},otOrange!85!black,line width=0.9pt] (0,1.2) -- ({xa:.3f},1.2);\n"
    s += lab(xa / 2, 1.28, "$\\overline{OA} = -9$ cm", "legO", "south")
    s += f"\\draw[-{{Stealth}},violet!80!black,line width=0.9pt] (0,-1.75) -- ({xi:.3f},-1.75);\n"
    s += lab(xi / 2, -1.83, "$\\overline{OA'} = +18$ cm", "legP", "north")
    s += "\\draw[-{Stealth},otInk!80,line width=0.9pt] (-2.4,1.95) -- (-1.3,1.95);\n"
    s += lab(-1.2, 1.95, "sens de la lumière : sens positif", "leg", "west")
    s += lab(-2.4, -1.0, "$1$ cm pour $6$ cm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor1"] = ex9_sens()


# ====================================================================== reprise du 27/11 (audit) : formes des lentilles, grandissement, positions d'image
def formes():
    """Cours I : lentille convergente (bords minces) et divergente (bords épais), et leurs symboles."""
    s = "\\begin{tikzpicture}\n"
    s += profil(0, True) + profil(4.0, False)
    s += "\\draw[lent] (1.6,-1.0) -- (1.6,1.0);\n"
    s += "\\draw[otNavy,line width=1.4pt,{Stealth[length=2.4mm,reversed]}-{Stealth[length=2.4mm,reversed]}] (5.6,-1.0) -- (5.6,1.0);\n"
    s += lab(0.8, -1.2, "convergente :\\\\bords plus minces\\\\que le centre", "legN", "north")
    s += lab(4.8, -1.2, "divergente :\\\\bords plus épais\\\\que le centre", "legG", "north")
    s += lab(0, 1.1, "coupe", "legG", "south") + lab(1.6, 1.1, "symbole", "legG", "south")
    s += lab(4.0, 1.1, "coupe", "legG", "south") + lab(5.6, 1.1, "symbole", "legG", "south")
    return s + "\\end{tikzpicture}"


def grandissement():
    """Cours IV : triangles OAB et OA'B' (rayon par O) ; γ = A'B'/AB = OA'/OA = −2."""
    K_G = 7.5
    s, (OA2, A2B2) = construction(F_C, OA_C, AB_C, K_G, rayons=(1,), foyers=False)
    s = "\\begin{tikzpicture}\n" + s
    xa, yb, xi, yi = OA_C / K_G, AB_C / K_G, OA2 / K_G, A2B2 / K_G
    s += f"\\draw[cote] ({xa:.3f},{yi - 0.35:.3f}) -- (0,{yi - 0.35:.3f});\n" + lab(xa / 2, yi - 0.4, "$\\overline{OA} = -15$ cm", "leg", "north")
    s += f"\\draw[cote] (0,{yi - 0.35:.3f}) -- ({xi:.3f},{yi - 0.35:.3f});\n" + lab(xi / 2, yi - 0.4, "$\\overline{OA'} = 30$ cm", "leg", "north")
    s += lab(xa, yb + 0.25, "$\\overline{AB} = 3{,}0$ cm", "legO", "south")
    s += lab(xi + 0.15, yi / 2, "$\\overline{A'B'} = -6{,}0$ cm", "legP", "west")
    s += lab(xa - 0.4, yi - 1.05, "$\\gamma = \\dfrac{-6{,}0}{3{,}0} = \\dfrac{30}{-15} = -2$ :\\\\image renversée, deux fois plus grande", "legV", "north west")
    return s + "\\end{tikzpicture}"


def ecran4():
    """Ex. 4 Q5 : l'écran se place là où les rayons se coupent, à 12 cm derrière la lentille."""
    s, (OA2, A2B2) = construction(F4, OA4, AB4, K4)
    xi = OA2 / K4
    ecr = f"\\fill[otInk!12] ({xi - 0.06:.3f},-1.7) rectangle ({xi + 0.06:.3f},1.0);\n"
    s = "\\begin{tikzpicture}\n" + ecr + s
    s += lab(xi, 1.05, "écran", "legG", "south")
    s += f"\\draw[cote] (0,-2.0) -- ({xi:.3f},-2.0);\n" + lab(xi / 2, -2.05, "$12$ cm en réalité", "leg", "north")
    return s + "\\end{tikzpicture}"


K8_MM = 12.5     # mm réels par cm de figure


def capteur_lointain():
    """Ex. 8 Q5 : objet très lointain : rayons parallèles, image au foyer image, capteur à f' = 50 mm."""
    xF = F8_MM / K8_MM
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[axe] (-3.0,0) -- ({xF + 0.9:.2f},0);\n" + lentille(1.2) + pt(0, 0) + lab(-0.06, -0.1, "O", "leg", "north east")
    for y in (-0.8, 0.0, 0.8):
        s += f"\\draw[rayF] (-2.9,{y:.2f}) -- (-1.4,{y:.2f});\n\\draw[ray] (-1.4,{y:.2f}) -- (0,{y:.2f}) -- ({xF:.3f},0);\n"
    s += f"\\draw[otInk!80,line width=2.4pt] ({xF:.3f},-1.1) -- ({xF:.3f},1.1);\n" + lab(xF + 0.12, 0.9, "capteur", "leg", "west")
    s += lab(xF + 0.08, -0.12, "F$'$", "leg", "north west")
    s += f"\\draw[cote] (0,-1.45) -- ({xF:.3f},-1.45);\n" + lab(xF / 2, -1.5, "$f' = 50$ mm", "leg", "north")
    s += lab(-0.3, -1.0, "rayons venant d’une\\\\montagne très lointaine :\\\\pratiquement parallèles", "legR", "north east")
    return s + "\\end{tikzpicture}"


FIGURES["c_formes"] = formes()
FIGURES["c_grandissement"] = grandissement()
FIGURES["ex4_cor5"] = ecran4()
FIGURES["ex8_cor5"] = capteur_lointain()
