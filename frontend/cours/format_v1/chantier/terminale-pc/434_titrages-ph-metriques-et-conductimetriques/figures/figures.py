# -*- coding: utf-8 -*-
"""Figures de la notion « Titrages pH-métriques et conductimétriques » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Repris et adapté du livre OptiTAB de physique-chimie de Terminale
(livre/livre-physique/livre-pc-terminale : figures/03-*.tex, verrerie de pc-livre.sty,
préambule chimie du chapitre 432). Toutes les courbes sont CALCULÉES par chimie_434.py
(électroneutralité exacte, loi de Kohlrausch avec la dilution) : elles sont cohérentes avec
les données des énoncés, ce que verif_434.py contrôle.

Conventions : courbe mesurée en bleu marine ; constructions du cours en gris ; dans les
corrigés, ce que l'élève trace ou trouve est en vert (otGreenDark).
Polices agrandies pour le téléphone (figure affichée à la moitié de ses pixels).
"""
from chimie_434 import (COURS_PH, COURS_SIGMA, EX3, EX5, EX6, EX8, EX9, EX10, EX11, EX12,
                        derivee, droite, intersection, ph_acide_par_soude, ph_base_par_acide,
                        serie, sigma_acide_fort_par_soude, sigma_chlorure_par_argent, sigma_exacte,
                        sigma_soude_par_acide_fort, tangentes)

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\definecolor{otNavyDark}{HTML}{122A66}
\colorlet{otNavyTint}{otNavy!6}
\colorlet{otGreenTint}{otGreen!13}
% ------------------------------------------------------------ verrerie (pc-livre.sty)
\tikzset{
  pcVerre/.style={draw=otNavy,line width=0.7pt,line join=round,line cap=round},
  pcSurface/.style={draw=otNavy!45,line width=0.4pt},
  pcAppareil/.style={draw=otInk!75,line width=0.6pt,fill=otRule!35,line join=round},
  pcFil/.style={draw=otInk!70,line width=0.8pt,line cap=round},
  pcRepere/.style={draw=otMuted,line width=0.45pt},
  pcRepereV/.style={draw=otGreenDark,line width=0.5pt},
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legT/.style={font=\otMedium\fontsize{8.5}{10.5}\selectfont,text=otNavy,inner sep=1.4pt,align=left},
  et/.style={font=\fontsize{10}{12}\selectfont,inner sep=1.5pt,fill=white},
  num/.style={circle,draw=otNavy,line width=0.7pt,fill=white,text=otNavy,
    font=\otMedium\fontsize{8.5}{10}\selectfont,inner sep=0.6pt,minimum size=4.4mm},
  numV/.style={num,draw=otGreenDark,text=otGreenDark},
}
\colorlet{pcEau}{otNavy!9}
\colorlet{pcTitrant}{otNavy!16}
\colorlet{pcMere}{otOrange!22}
\pgfkeys{/pc/.is family,/pc,
  largeur/.store in=\pcL,hauteur/.store in=\pcH,niveau/.store in=\pcN,
  liquide/.store in=\pcC,texte/.store in=\pcT,jauge/.store in=\pcJ}
\newcommand{\pcDefauts}[1]{\pgfkeys{/pc,largeur=1.6,hauteur=2,niveau=1.1,
  liquide=pcEau,texte={},jauge=1,#1}}
\newcommand{\pcbecher}[1][]{%
    \pcDefauts{#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \ifdim\pcN pt>0pt
      \fill[\pcC] ({-\pcl+0.05},\pcN) -- ({-\pcl+0.05},0.15) arc[start angle=180,end angle=270,radius=0.1]
        -- ({\pcl-0.15},0.05) arc[start angle=270,end angle=360,radius=0.1] -- ({\pcl-0.05},\pcN) -- cycle;
      \draw[pcSurface] ({-\pcl+0.05},\pcN) -- ({\pcl-0.05},\pcN);
    \fi
    \foreach \g in {0.42,0.6,0.78}{\draw[otNavy!40,line width=0.4pt] ({\pcl-0.3},{\g*\pcH}) -- ({\pcl-0.09},{\g*\pcH});}
    \draw[pcVerre] ({-\pcl-0.15},{\pcH+0.07}) -- ({-\pcl},{\pcH-0.1}) -- ({-\pcl},0.14)
      arc[start angle=180,end angle=270,radius=0.14] -- ({\pcl-0.14},0)
      arc[start angle=270,end angle=360,radius=0.14] -- ({\pcl},\pcH) -- ++(0.07,0.05);}
\newcommand{\pcfiole}[1][]{%
    \pcDefauts{hauteur=3.1,niveau=1,#1}%
    \def\pcFioleContour{(-0.15,\pcH) -- (-0.15,1.62) .. controls (-0.15,1.36) and (-0.84,1.22) .. (-0.84,0.66)
      .. controls (-0.84,0.3) and (-0.7,0) .. (-0.48,0) -- (0.48,0) .. controls (0.7,0) and (0.84,0.3) .. (0.84,0.66)
      .. controls (0.84,1.22) and (0.15,1.36) .. (0.15,1.62) -- (0.15,\pcH)}%
    \pgfmathsetmacro\pcJauge{\pcH-0.75}%
    \pgfmathsetmacro\pcNiv{\pcN*\pcJauge}%
    \begin{scope}
      \clip \pcFioleContour -- cycle;
      \fill[\pcC] (-1,0) rectangle (1,\pcNiv);
    \end{scope}
    \draw[pcVerre] \pcFioleContour;
    \draw[otNavy,line width=0.55pt] (-0.24,\pcJauge) -- (0.24,\pcJauge);
    \draw[pcVerre] (-0.21,\pcH) -- (0.21,\pcH);}
\newcommand{\pcpipette}[1][]{%
    \pcDefauts{hauteur=4.3,niveau=1,#1}%
    \def\pcPipContour{(-0.015,0) -- (-0.055,0.42) -- (-0.055,1.35) .. controls (-0.055,1.5) and (-0.2,1.52) .. (-0.2,1.72)
      -- (-0.2,2.42) .. controls (-0.2,2.62) and (-0.055,2.64) .. (-0.055,2.8) -- (-0.055,\pcH)
      -- (0.055,\pcH) -- (0.055,2.8) .. controls (0.055,2.64) and (0.2,2.62) .. (0.2,2.42) -- (0.2,1.72)
      .. controls (0.2,1.52) and (0.055,1.5) .. (0.055,1.35) -- (0.055,0.42) -- (0.015,0)}%
    \pgfmathsetmacro\pcJauge{\pcH-0.55}%
    \ifdim\pcN pt>0pt
      \pgfmathsetmacro\pcNiv{\pcN*\pcJauge}%
      \begin{scope}\clip \pcPipContour -- cycle; \fill[\pcC] (-1,0) rectangle (1,\pcNiv);\end{scope}
    \fi
    \draw[pcVerre,line width=0.6pt] \pcPipContour;
    \draw[otNavy,line width=0.55pt] (-0.12,\pcJauge) -- (0.12,\pcJauge);}
\newcommand{\pcburette}[1][]{%
    \pcDefauts{hauteur=5.4,niveau=4.6,#1}%
    \fill[\pcC] (-0.1,0.95) rectangle (0.1,\pcN);
    \draw[pcSurface] (-0.1,\pcN) -- (0.1,\pcN);
    \draw[pcVerre,line width=0.6pt] (-0.012,0) -- (-0.04,0.35) -- (-0.04,0.6);
    \draw[pcVerre,line width=0.6pt] (0.012,0) -- (0.04,0.35) -- (0.04,0.6);
    \filldraw[pcAppareil] (-0.11,0.58) rectangle (0.11,0.86);
    \filldraw[pcAppareil] (0.11,0.67) rectangle (0.42,0.77);
    \draw[pcVerre] (-0.04,0.86) -- (-0.04,0.95) -- (-0.12,0.95) -- (-0.12,\pcH);
    \draw[pcVerre] (0.04,0.86) -- (0.04,0.95) -- (0.12,0.95) -- (0.12,\pcH);
    \foreach \k in {0,...,20}{%
      \pgfmathsetmacro\yy{\pcH-0.25-\k*0.2}%
      \pgfmathsetmacro\ll{ifthenelse(mod(\k,5)==0,0.16,0.08)}%
      \draw[otNavy!55,line width=0.35pt] (-0.12,\yy) -- ({-0.12+\ll},\yy);}}
\newcommand{\pcagitateur}[1][]{%
    \pcDefauts{largeur=2.6,#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \filldraw[pcAppareil,rounded corners=1.2mm] ({-\pcl},0) rectangle ({\pcl},0.5);
    \draw[otInk!60,line width=0.5pt] ({-\pcl+0.1},0.42) -- ({\pcl-0.1},0.42);
    \filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({\pcl-0.38},0.2) circle (0.12);
    \draw[otInk!70,line width=0.5pt] ({\pcl-0.38},0.2) -- ({\pcl-0.38},0.3);}
\newcommand{\pcbarreau}[1][]{%
    \filldraw[fill=otInk!65,draw=otInk!80,line width=0.3pt,rounded corners=0.5mm] (-0.24,0) rectangle (0.24,0.1);}
\newcommand{\pcsonde}[1][]{%
    \pcDefauts{hauteur=2.6,#1}%
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt] (-0.09,0.22) -- (-0.09,\pcH) -- (0.09,\pcH) -- (0.09,0.22) -- cycle;
    \filldraw[fill=otNavyTint,draw=otInk!75,line width=0.6pt] (0,0.15) circle (0.15);
    \filldraw[pcAppareil] (-0.13,{\pcH-0.45}) rectangle (0.13,\pcH);
    \coordinate (sd-haut) at (0,\pcH);}
\newcommand{\pccellule}[1][]{%
    \pcDefauts{hauteur=2.6,#1}%
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt] (-0.1,0.66) rectangle (0.1,\pcH);
    \filldraw[pcAppareil] (-0.13,{\pcH-0.45}) rectangle (0.13,\pcH);
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt] (-0.27,0) -- (-0.27,0.68) -- (0.27,0.68) -- (0.27,0);
    \fill[otInk!75] (-0.17,0.07) rectangle (-0.12,0.55);
    \fill[otInk!75] (0.12,0.07) rectangle (0.17,0.55);
    \coordinate (sd-haut) at (0,\pcH);}
\newcommand{\pcafficheur}[1][]{%
    \pcDefauts{largeur=2.1,hauteur=1.35,texte={7,00},#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \filldraw[pcAppareil,rounded corners=1.5mm] ({-\pcl},0) rectangle ({\pcl},\pcH);
    % écran clair à chiffres foncés (lisible, et aucun texte posé sur un aplat foncé)
    \filldraw[fill=otGreen!10,draw=otInk!80,line width=0.6pt,rounded corners=0.6mm]
      ({-\pcl+0.18},{\pcH-0.62}) rectangle ({\pcl-0.18},{\pcH-0.14});
    \node[text=otInk,font=\otMedium\fontsize{9.5}{10}\selectfont] at (0,{\pcH-0.38}) {\pcT};
    \foreach \xx in {-0.45,0,0.45}{\filldraw[fill=white,draw=otInk!70,line width=0.4pt] (\xx,0.3) circle (0.09);}
    \coordinate (af-prise) at ({-\pcl},0.35);}
\newcommand{\pcpotence}[1][]{%
    \pcDefauts{hauteur=6.2,#1}%
    \filldraw[pcAppareil,rounded corners=0.6mm] (-1.55,0) rectangle (0.75,0.16);
    \fill[otInk!50] (-1.04,0.16) rectangle (-0.96,\pcH);
    \fill[otInk!60] (-1.06,\pcH) rectangle (-0.94,{\pcH+0.06});}
\newcommand{\pcpince}[1][]{%
    \filldraw[pcAppareil] (-1.12,-0.12) rectangle (-0.88,0.12);
    \draw[otInk!70,line width=1.4pt] (-0.88,0) -- (-0.2,0);
    \filldraw[pcAppareil] (-0.22,-0.09) rectangle (-0.13,0.09);
    \filldraw[pcAppareil] (0.13,-0.09) rectangle (0.22,0.09);}
\newcommand{\pcpissette}[1][]{%
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt,rounded corners=1.2mm] (-0.42,0) rectangle (0.42,1.35);
    \fill[pcEau] (-0.36,0.06) rectangle (0.36,0.9);
    \filldraw[pcAppareil] (-0.2,1.35) rectangle (0.2,1.55);
    \draw[otInk!75,line width=0.9pt,line cap=round] (0,1.55) -- (0,1.85) to[out=90,in=150] (0.55,1.9) -- (0.85,1.62);}
"""


def pic(nom, x, y, opts=""):
    """Objet de verrerie tracé dans un scope décalé (pas de « pic » : voir la docstring)."""
    return f"\\begin{{scope}}[shift={{({x},{y})}}]\\pc{nom}[{opts}]\\end{{scope}}"


# ====================================================================== outils
def coords(points, fx="{:.3f}", fy="{:.4f}"):
    return " ".join("(" + fx.format(x) + "," + fy.format(y) + ")" for x, y in points)


def nb(x, dec):
    """Nombre au format français pour LaTeX : 8,64 -> 8{,}64."""
    return f"{x:.{dec}f}".replace(".", "{,}")


def axe(options, corps, nom=None):
    n = f"name={nom}, " if nom else ""
    # Graduations verticales centrées sur leur trait (le style commun les place au-dessus,
    # ce qui, avec un cran par unité de pH, faisait lire les valeurs un demi-cran trop haut).
    return (r"\begin{axis}[otWeb, " + n + r"grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            + r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


XV = r"xlabel={$V_\mathrm{B}$ (mL)}"
XA = r"xlabel={$V_\mathrm{A}$ (mL)}"
XV2 = r"xlabel={$V$ (mL)}"
YPH = r"ylabel={$\mathrm{pH}$}"
YS = r"ylabel={$\sigma$ (mS$\cdot$cm$^{-1}$)}"
GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt"
TANG = r"otMuted,line width=0.9pt"
TANG_V = r"otGreenDark,line width=0.9pt"


def courbe_ph(points, style="courbe"):
    return f"\\addplot[{style}, smooth] coordinates {{{coords(points, '{:.2f}', '{:.3f}')}}};\n"


def construction_tangentes(points, ve, couleur_v=True, xs=(2.4, 2.4), frac=0.85, ymin=0.0):
    """Tangentes parallèles T1, T2, parallèle équidistante D, point E et repères."""
    v1, y1, v2, y2, p, b1, b2, bm, ve_lu, phe = tangentes(points, ve, frac)
    st = TANG_V if couleur_v else TANG
    sd = (r"otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2pt" if couleur_v
          else r"otOrange!90!black,line width=0.9pt,dash pattern=on 4pt off 2pt")
    g = GUIDE_V if couleur_v else GUIDE_G
    a1, a2 = v1 - xs[0], v1 + xs[1]
    c1, c2 = v2 - xs[1], v2 + xs[0]
    m1, m2 = v1 - 0.4 * xs[0], v2 + 0.4 * xs[0]
    out = (f"\\addplot[{st}, domain={a1:.3f}:{a2:.3f}, samples=2] {{{p:.5f}*x+{b1:.5f}}};\n"
           f"\\addplot[{st}, domain={c1:.3f}:{c2:.3f}, samples=2] {{{p:.5f}*x+{b2:.5f}}};\n"
           f"\\addplot[{sd}, domain={m1:.3f}:{m2:.3f}, samples=2] {{{p:.5f}*x+{bm:.5f}}};\n"
           f"\\fill[{'otGreenDark' if couleur_v else 'otInk'}] (axis cs:{v1:.3f},{y1:.3f}) circle (1.5pt);\n"
           f"\\fill[{'otGreenDark' if couleur_v else 'otInk'}] (axis cs:{v2:.3f},{y2:.3f}) circle (1.5pt);\n"
           f"\\draw[{g}] (axis cs:{ve_lu:.3f},{phe:.3f}) -- (axis cs:{ve_lu:.3f},{ymin});\n"
           f"\\draw[{g}] (axis cs:{ve_lu:.3f},{phe:.3f}) -- (axis cs:0,{phe:.3f});\n"
           f"\\fill[otGreenDark] (axis cs:{ve_lu:.3f},{phe:.3f}) circle (2.3pt);\n")
    return out, dict(v1=v1, y1=y1, v2=v2, y2=y2, p=p, b1=b1, b2=b2, bm=bm, ve=ve_lu, phe=phe,
                     a1=a1, a2=a2, c1=c1, c2=c2, m1=m1, m2=m2)


def points_sigma(points):
    return (r"\addplot[only marks, mark=*, mark size=1.7pt, otNavy] coordinates {"
            + coords(points, "{:.2f}", "{:.4f}") + "};\n")


def droite_trace(d, x0, x1, style=r"otGreenDark,line width=0.9pt"):
    a, b = d
    return f"\\addplot[{style}, domain={x0}:{x1}, samples=2] {{{a:.6f}*x+{b:.6f}}};\n"


FIGURES = {}
TOLERE = {}

# ====================================================================== montages
def montage(genre="ph", mode="cours"):
    """Montage de titrage. genre : « ph » ou « sigma » ; mode : « cours », « numeros », « corrige »."""
    ph = genre == "ph"
    yb = 2.75 if ph else 3.25          # bas de la burette
    hb = 4.4
    lb, hbe, nbe = (1.6, 1.9, 1.15) if ph else (2.3, 2.3, 1.75)
    o = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
         pic("potence", 0, 0, f"hauteur={yb + hb + 0.15:.2f}"),
         pic("agitateur", 0, 0.16, f"largeur={lb + 0.7:.2f}"),
         pic("becher", 0, 0.66, f"largeur={lb},hauteur={hbe},niveau={nbe}"),
         pic("barreau", -0.15, 0.74),
         pic("burette", 0.02, yb, f"hauteur={hb},niveau={hb - 0.7:.2f},liquide=pcTitrant"),
         pic("pince", 0, f"{yb + hb - 0.55:.2f}")]
    if ph:
        o += [pic("sonde", 0.42, 0.88, "hauteur=2.5"),
              pic("afficheur", 3.05, 1.75, "largeur=1.8,hauteur=1.2,texte={8,64}")]
    else:
        o += [pic("cellule", 0.55, 0.86, "hauteur=3.0"),
              pic("afficheur", 2.95, 2.15, "largeur=1.8,hauteur=1.2,texte={0,426}")]
    o.append(r"\draw[pcFil] (sd-haut) to[out=90,in=180] (af-prise);")
    # (point visé, point du texte, ancre, texte du cours, numéro, texte du corrigé)
    xg = -1.45
    items = [
        ((-0.10, yb + 3.45), (xg, yb + 3.75), "east", r"burette graduée", 1, r"burette graduée"),
        ((0.0, yb + 2.2), (xg, yb + 2.45), "east",
         r"solution titrante\\(concentration\\connue)", None, None),
        ((-0.45, 1.25), (xg, 2.35 if ph else 2.75), "east",
         (r"solution titrée\\(volume prélevé\\à la pipette jaugée)" if ph else
          r"solution titrée\\+ grand volume\\d'eau distillée"), 4, r"bécher :\\solution titrée"),
        ((-0.3, 0.80), (xg, 1.15), "east", r"barreau aimanté", 5, r"barreau aimanté"),
        ((-(lb + 0.7) / 2, 0.42), (xg - 0.25, 0.42), "east", r"agitateur\\magnétique", 6, r"agitateur\\magnétique"),
        ((0.44, yb + 0.72), (1.35, yb + 1.25), "west", r"robinet", None, None),
        ((0.51, 2.55) if ph else (0.65, 2.9), (1.35, 3.35) if ph else (1.45, 3.75), "west",
         r"sonde de pH" if ph else r"cellule de\\conductimétrie", 2, r"sonde de pH"),
    ]
    for (px, py), (tx, ty), anc, texte, num, corr in items:
        if mode == "cours":
            o.append(f"\\draw[pcRepere] ({px},{py}) -- ({tx},{ty}) node[leg,anchor={anc}] {{{texte}}};")
        elif num is not None:
            o.append(f"\\draw[pcRepere] ({px},{py}) -- ({tx},{ty});")
            sens = -1 if anc == "east" else 1
            cx = tx + sens * 0.24
            o.append(f"\\node[{'numV' if mode == 'corrige' else 'num'}] (n{num}) at ({cx:.2f},{ty}) {{{num}}};")
            if mode == "corrige":
                o.append(f"\\node[legV,anchor={anc}] at ({cx + sens * 0.26:.2f},{ty}) {{{corr}}};")
    lab = r"pH-mètre" if ph else r"conductimètre"
    xa = 3.05 if ph else 2.95
    ya = 1.70 if ph else 2.10
    if mode == "cours":
        o.append(f"\\node[leg,anchor=north] at ({xa},{ya}) {{{lab}}};")
    else:
        o.append(f"\\node[{'numV' if mode == 'corrige' else 'num'}] at ({xa},{ya - 0.3:.2f}) {{3}};")
        if mode == "corrige":
            o.append(f"\\node[legV,anchor=north] at ({xa},{ya - 0.58:.2f}) {{{lab}}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["c_montage_ph"] = montage("ph", "cours")
FIGURES["c_montage_sigma"] = montage("sigma", "cours")
FIGURES["ex7_montage"] = montage("ph", "numeros")
FIGURES["ex7_montage_corrige"] = montage("ph", "corrige")


# ====================================================================== dilution
def dilution(corrige=False, v0=None, v1=None):
    """Trois étapes d'une dilution : prélever, verser, compléter au trait de jauge.

    Figure resserrée (≈ 7,5 cm) et légendes en 9,5 pt : lisible sur téléphone.
    Corrigé : volume prélevé et fiole jaugée en vert.
    """
    o = [r"\begin{tikzpicture}[x=1cm,y=1cm,leg/.append style={font=\otRegular\fontsize{9.5}{11.5}\selectfont}]"]
    # 1. prélever à la pipette jaugée dans un bécher de solution mère
    o += [pic("becher", 0, 0, "largeur=1.4,hauteur=1.5,niveau=0.9,liquide=pcMere"),
          pic("pipette", 0, 0.25, "hauteur=3.9,niveau=1,liquide=pcMere"),
          # 2. verser dans la fiole jaugée contenant un peu d'eau
          pic("fiole", 2.45, 0, "hauteur=3.1,niveau=0.22,liquide=pcMere!55"),
          pic("pipette", 2.45, 1.95, "hauteur=3.9,niveau=0.45,liquide=pcMere"),
          # 3. compléter au trait de jauge
          pic("fiole", 4.9, 0, "hauteur=3.1,niveau=1,liquide=pcMere!45"),
          pic("pissette", 6.15, 0)]
    caps = [(0, r"\textbf{1.} Prélever\\$V_0$"),
            (2.45, r"\textbf{2.} Verser\\dans la fiole"),
            (5.25, r"\textbf{3.} Compléter,\\boucher, agiter")]
    if corrige:
        caps[0] = (0, r"\textbf{1.} Prélever\\\textcolor{otGreenDark}{" + v0 + "}")
    for x, t in caps:
        o.append(f"\\node[leg,anchor=north,align=center] at ({x},-0.25) {{{t}}};")
    o.append(r"\node[leg,anchor=south,align=center] at (0,4.25) {solution\\mère};")
    if corrige:
        o.append(r"\node[legV,anchor=south,align=center,font=\otRegular\fontsize{9.5}{11.5}\selectfont] at (4.9,3.3) {"
                 + v1 + "};")
    else:
        o.append(r"\draw[pcRepere] (5.14,2.35) -- (5.45,2.8) node[leg,anchor=south west,align=left] {trait\\de jauge};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["c_dilution"] = dilution()
FIGURES["ex1_dilution_corrige"] = dilution(True, r"$V_0 = 5{,}0$ mL", r"fiole jaugée\\de $500{,}0$ mL")


# ====================================================================== quantités de matière (Python)
def quantites(n0, cb, vmax, especes, ve, xt, yt, ymax, w="6.6cm", h="4.4cm", vert=False, etiquettes=()):
    """especes : [(style, expression pgfplots en x, )] ; etiquettes : [(x, y, ancre, texte, couleur)]."""
    corps = ""
    for style, expr in especes:
        corps += f"\\addplot[{style}, domain=0:{vmax}, samples=241] {{{expr}}};\n"
    gv = GUIDE_V if vert else GUIDE_G
    corps += f"\\draw[{gv}] (axis cs:{ve},0) -- (axis cs:{ve},{ymax * 0.97:.3f});\n"
    corps += (f"\\node[leg,anchor=south,text={'otGreenDark' if vert else 'otMuted'}] at (axis cs:{ve},{ymax * 0.97:.3f}) "
              f"{{équivalence}};\n")
    for x, y, anc, t, coul in etiquettes:
        corps += f"\\node[et,anchor={anc},text={coul}] at (axis cs:{x},{y}) {{{t}}};\n"
    opts = (f"width={w}, height={h}, xmin=0, xmax={vmax}, ymin=0, ymax={ymax}, xtick={{{xt}}}, ytick={{{yt}}}, "
            r"minor x tick num=1, " + XV + r", ylabel={$n$ (mmol)}, "
            r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2}")
    return tikz(axe(opts, corps))


ROUGE = r"otRed!85!black, line width=1.35pt"
BLEU = r"otNavy, line width=1.35pt"
VERT = r"otGreenDark, line width=1.35pt"
ORANGE = r"otOrange!90!black, line width=1.35pt, dash pattern=on 5pt off 2.5pt"

FIGURES["c_quantites"] = quantites(
    0.200, 0.100, 5, [(ROUGE, "max(0.2-0.1*x,0)"), (BLEU, "max(0.1*x-0.2,0)"), (VERT, "0.1*x"), (ORANGE, "0.2")],
    2.0, "0,1,2,3,4,5", "0,0.1,0.2,0.3,0.4,0.5", 0.58,
    etiquettes=[(5.08, 0.5, "west", r"\cm{Na+}", "otGreenDark"), (5.08, 0.3, "west", r"\cm{HO-}", "otNavy"),
                (5.08, 0.2, "west", r"\cm{Cl-}", "otOrange!80!black"),
                (0.62, 0.34, "south west", r"\cm{H3O+}", "otRed!85!black")])
FIGURES["c_quantites"] = FIGURES["c_quantites"].replace(
    r"\end{axis}", r"\draw[otRed!85!black,line width=0.45pt] (axis cs:0.6,0.142) -- (axis cs:0.82,0.335);" + "\n" + r"\end{axis}")

FIGURES["ex4_quantites_corrige"] = quantites(
    1.00, 0.100, 16, [(ROUGE, "max(1-0.1*x,0)"), (BLEU, "max(0.1*x-1,0)"), (VERT, "0.1*x"),
                      (r"otOrange!90!black, line width=1.35pt", "min(0.1*x,1)")],
    10.0, "0,2,4,6,8,10,12,14,16", "0,0.5,1,1.5", 1.85, vert=True, w="6.3cm",
    etiquettes=[(16.2, 1.6, "west", r"\cm{Na+}", "otGreenDark"), (16.2, 1.0, "west", r"\cm{CH3COO-}", "otOrange!80!black"),
                (16.2, 0.6, "west", r"\cm{HO-}", "otNavy"),
                (1.0, 0.93, "south west", r"\cm{CH3COOH}", "otRed!85!black")])


# ====================================================================== courbes pH-métriques du cours
fe = lambda v: ph_acide_par_soude(v, COURS_PH["va"], COURS_PH["ca"], COURS_PH["cb"], 4.76)
fh = lambda v: ph_acide_par_soude(v, COURS_PH["va"], COURS_PH["ca"], COURS_PH["cb"])
PTS_E = serie(fe, 20, 0.05)
PTS_H = serie(fh, 20, 0.05)
OPT_COURS = (r"width=6.5cm, height=4.9cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,2,...,20}, "
             r"ytick={0,2,...,12}, minor x tick num=1, minor y tick num=1, " + XV + ", " + YPH)

FIGURES["c_comparaison"] = tikz(axe(OPT_COURS,
    courbe_ph(PTS_H) + courbe_ph(PTS_E, r"otGreen!80!black, line width=1.35pt")
    + r"\fill[otNavy] (axis cs:10,7.0) circle (2.2pt);" "\n"
    + f"\\fill[otGreenDark] (axis cs:10,{fe(10):.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=west,text=otNavy] at (axis cs:10.9,7.0) {$\mathrm{pH_E} = 7{,}0$};" "\n"
    + f"\\node[et,anchor=west,text=otGreenDark] at (axis cs:10.9,{fe(10):.3f}) {{$\\mathrm{{pH_E}} \\approx {nb(fe(10), 1)}$}};\n"
    + r"\draw[otNavy,line width=1.35pt] (axis cs:11.2,4.2) -- (axis cs:12.6,4.2);" "\n"
    + r"\node[leg,anchor=west] at (axis cs:12.8,4.2) {acide chlorhydrique};" "\n"
    + r"\draw[otGreen!80!black,line width=1.35pt] (axis cs:11.2,2.6) -- (axis cs:12.6,2.6);" "\n"
    + r"\node[leg,anchor=west] at (axis cs:12.8,2.6) {acide éthanoïque};" "\n"))

_t, T = construction_tangentes(PTS_E, 10.0, couleur_v=False, xs=(3.0, 3.0), frac=0.75)
OPT_TG = (r"width=7.0cm, height=6.2cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,2,...,20}, "
          r"ytick={0,2,...,12}, minor x tick num=1, minor y tick num=1, " + XV + ", " + YPH)
FIGURES["c_tangentes"] = tikz(axe(OPT_TG,
    courbe_ph(PTS_E) + _t
    + f"\\node[et,anchor=north west,text=otInk] at (axis cs:{T['a2'] - 0.4:.2f},{T['p'] * (T['a2'] - 0.4) + T['b1'] - 0.15:.2f}) {{$T_1$}};\n"
    + f"\\node[et,anchor=south east,text=otInk] at (axis cs:{T['c1'] + 0.4:.2f},{T['p'] * (T['c1'] + 0.4) + T['b2'] + 0.15:.2f}) {{$T_2$}};\n"
    + f"\\node[et,anchor=north west,text=otOrange!80!black] at (axis cs:{T['m2'] - 0.2:.2f},{T['p'] * (T['m2'] - 0.2) + T['bm'] - 0.25:.2f}) {{$D$}};\n"
    + f"\\node[et,anchor=south east,text=otGreenDark] at (axis cs:{T['ve'] - 0.25:.2f},{T['phe'] + 0.25:.2f}) {{$E$}};\n"
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:{T['ve'] + 0.15:.2f},0.25) {{$V_\\mathrm{{E}} = 10{{,}}0$ mL}};\n"
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:0.25,{T['phe'] + 0.12:.2f}) {{$\\mathrm{{pH_E}} \\approx {nb(T['phe'], 1)}$}};\n"))
TANG_COURS = T

# pH et dérivée, l'une au-dessus de l'autre (lecture sur téléphone)
PTS_E01 = serie(fe, 20, 0.1)
DER_E = derivee(PTS_E01)


def ph_et_derivee(points, der, vmax, xt, ve, ymax_d, ytd, corrige=True, couleur_v=True, phe=None, label_x=XV,
                  y_lab_d=None, ymax_ph=14, xtick_ph="0,2,...,12", ve_txt=None):
    g = GUIDE_V if couleur_v else GUIDE_G
    c = "otGreenDark" if couleur_v else "otInk"
    o1 = (f"width=6.5cm, height=3.9cm, xmin=0, xmax={vmax}, ymin=0, ymax={ymax_ph}, xtick={{{xt}}}, "
          f"ytick={{{xtick_ph}}}, minor x tick num=1, " + label_x + ", " + YPH)
    c1 = courbe_ph(points)
    o2 = (f"at={{(ph.south west)}}, anchor=north west, yshift=-1.25cm, width=6.5cm, height=3.4cm, xmin=0, xmax={vmax}, "
          f"ymin=0, ymax={ymax_d}, xtick={{{xt}}}, ytick={{{ytd}}}, minor x tick num=1, " + label_x
          + r", ylabel={$\dfrac{\mathrm{d}\,\mathrm{pH}}{\mathrm{d}V}$ (mL$^{-1}$)}")
    c2 = courbe_ph(der, r"otNavy, line width=1.2pt")
    if corrige:
        dmax = max(der, key=lambda t: abs(t[1]))
        c1 += (f"\\draw[{g}] (axis cs:{ve},0) -- (axis cs:{ve},{phe:.3f}) -- (axis cs:0,{phe:.3f});\n"
               f"\\fill[{c}] (axis cs:{ve},{phe:.3f}) circle (2.3pt);\n"
               f"\\node[et,anchor=south west,text={c}] at (axis cs:0.25,{phe + 0.12:.2f}) "
               f"{{$\\mathrm{{pH_E}} \\approx {nb(phe, 1)}$}};\n")
        c2 += (f"\\draw[{g}] (axis cs:{ve},0) -- (axis cs:{ve},{dmax[1]:.2f});\n"
               f"\\fill[{c}] (axis cs:{ve},{dmax[1]:.2f}) circle (2.1pt);\n"
               f"\\node[et,anchor=west,text={c},align=left] at (axis cs:{ve + 0.5 * vmax / 20:.2f},{dmax[1] * 0.62:.2f}) "
               f"{{maximum pour\\\\{ve_txt}}};\n")
    return tikz(axe(o1, c1, "ph"), axe(o2, c2, "d"))


FIGURES["c_derivee"] = ph_et_derivee(PTS_E01, DER_E, 20, "0,2,...,20", 10.0, 18, "0,5,10,15",
                                     couleur_v=False, phe=fe(10), ve_txt=r"$V_\mathrm{E} = 10{,}0$ mL")

# indicateurs colorés : zones de virage superposées à la courbe
ZONES = [(3.1, 4.4, "otOrange!55", r"hélianthine\\3,1 – 4,4"),
         (6.0, 7.6, "cyan!35!otGreen!45", r"bleu de\\bromothymol\\6,0 – 7,6"),
         (8.2, 10.0, "magenta!28", r"phénolphtaléine\\8,2 – 10,0")]


def indicateurs(points, ve, phe, opts, xmax, ylab_pos, vert_phe=False, choisi=None):
    corps = ""
    for a, b, coul, t in ZONES:
        corps += f"\\fill[{coul}] (axis cs:0,{a}) rectangle (axis cs:{xmax},{b});\n"
    corps += courbe_ph(points)
    for (a, b, coul, t), y in zip(ZONES, ylab_pos):
        gras = choisi is not None and t.startswith(choisi)
        st = r"legV,font=\otMedium\fontsize{8.5}{10.5}\selectfont" if gras else "leg"
        corps += f"\\node[{st},anchor=west] at (axis cs:{xmax + 0.4},{y}) {{{t}}};\n"
    c = "otGreenDark" if vert_phe else "otInk"
    corps += (f"\\fill[{c}] (axis cs:{ve},{phe:.3f}) circle (2.3pt);\n"
              f"\\draw[{GUIDE_V if vert_phe else GUIDE_G}] (axis cs:{ve},{phe:.3f}) -- (axis cs:{ve},0);\n")
    return tikz(axe(opts, corps))


FIGURES["c_indicateurs"] = indicateurs(
    PTS_E, 10.0, fe(10),
    r"width=5.6cm, height=5.0cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,5,10,15,20}, ytick={0,2,...,12}, "
    r"minor x tick num=4, minor y tick num=1, " + XV + ", " + YPH, 20, (3.75, 6.8, 9.75))

f5i = lambda v: ph_acide_par_soude(v, EX5["va"], EX5["ca"], EX5["cb"], 4.76)
FIGURES["ex5_indicateurs_corrige"] = indicateurs(
    serie(f5i, 20, 0.05), 10.0, f5i(10),
    r"width=5.6cm, height=5.0cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,5,10,15,20}, ytick={0,2,...,12}, "
    r"minor x tick num=4, minor y tick num=1, " + XV + ", " + YPH, 20, (3.75, 6.8, 9.75), vert_phe=True,
    choisi="phénol")


# ====================================================================== conductimétrie du cours
SIG_C = [(v / 4, sigma_acide_fort_par_soude(v / 4, **COURS_SIGMA)) for v in range(17)]
D1C = droite([p for p in SIG_C if p[0] <= 1.75])
D2C = droite([p for p in SIG_C if p[0] >= 2.25])
VEC = intersection(D1C, D2C)
FIGURES["c_sigma"] = tikz(axe(
    r"width=6.5cm, height=4.6cm, xmin=0, xmax=4, ymin=0, ymax=0.5, xtick={0,0.5,...,4}, ytick={0,0.1,...,0.4}, "
    r"minor x tick num=1, " + XV + ", " + YS
    + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1}, "
      r"xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1}",
    droite_trace(D1C, 0, 2.35, r"otMuted,line width=0.9pt") + droite_trace(D2C, 1.7, 4, r"otMuted,line width=0.9pt")
    + points_sigma(SIG_C)
    + f"\\draw[{GUIDE_V}] (axis cs:{VEC[0]:.3f},{VEC[1]:.3f}) -- (axis cs:{VEC[0]:.3f},0);\n"
    + f"\\fill[otGreenDark] (axis cs:{VEC[0]:.3f},{VEC[1]:.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=south west,text=otGreenDark] at (axis cs:2.05,0.012) {$V_\mathrm{E} = 2{,}0$ mL};" "\n"
    + r"\node[leg,anchor=south west] at (axis cs:0.06,0.02) {\cm{H3O+} remplacé\\par \cm{Na+} :\\$\sigma$ diminue};" "\n"
    + r"\node[leg,anchor=north east] at (axis cs:3.95,0.495) {ajout de \cm{Na+}\\et de \cm{HO-} :\\$\sigma$ augmente};" "\n"))


# Cours V : trois allures de courbes conductimétriques, pentes justifiées par les λ
def _panneau_pentes(y0, titre, pts, avant, apres):
    """Petit repère (σ, V) en (0, y0) ; pts = σ (unités arbitraires) en 0, V_E, 2 V_E ; texte à droite."""
    k = 2.2 / 45.0
    ys = [y0 + v * k for v in pts]
    out = [
        rf"\node[legT,anchor=south west] at (-0.35,{y0 + 2.75:.3f}) {{{titre}}};",
        rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (0,{y0:.3f}) -- (3.35,{y0:.3f});",
        rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (0,{y0:.3f}) -- (0,{y0 + 2.45:.3f});",
        rf"\node[leg,anchor=west] at (3.35,{y0:.3f}) {{$V$}};",
        rf"\node[leg,anchor=west] at (0.1,{y0 + 2.35:.3f}) {{$\sigma$}};",
        rf"\draw[otGreenDark,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt] (1.5,{y0:.3f}) -- (1.5,{ys[1]:.3f});",
        rf"\node[legV,anchor=north] at (1.5,{y0 - 0.05:.3f}) {{$V_\mathrm{{E}}$}};",
        rf"\draw[otNavy,line width=1.3pt,line join=round] (0,{ys[0]:.3f}) -- (1.5,{ys[1]:.3f}) -- (3.0,{ys[2]:.3f});",
        rf"\node[leg,anchor=north west,text width=3.9cm,execute at begin node={{\hyphenpenalty=10000\exhyphenpenalty=10000}}] at (3.75,{y0 + 2.45:.3f}) {{{avant}\\[3pt]{apres}}};",
    ]
    return "\n".join(out)


FIGURES["c_pentes"] = (r"\begin{tikzpicture}[x=1cm,y=1cm]" + "\n"
    + _panneau_pentes(8.0, r"acide chlorhydrique titré par la soude", (42.6, 12.6, 37.5),
                      r"avant : \cm{H3O+} remplacé par \cm{Na+}, bien moins conducteur : $\sigma$~diminue.",
                      r"après : \cm{Na+} et \cm{HO-} s’ajoutent : $\sigma$~augmente.") + "\n"
    + _panneau_pentes(4.0, r"acide éthanoïque titré par la soude", (1.5, 10.6, 35.5),
                      r"avant : \cm{CH3COO-} et \cm{Na+} apparaissent : $\sigma$~augmente lentement.",
                      r"après : \cm{Na+} et \cm{HO-} s’ajoutent : $\sigma$~augmente plus vite.") + "\n"
    + _panneau_pentes(0.0, r"ions chlorure titrés par les ions argent", (12.64, 12.15, 25.5),
                      r"avant : \cm{Cl-} remplacé par \cm{NO3-}, à peine moins conducteur : $\sigma$~baisse un peu.",
                      r"après : \cm{Ag+} et \cm{NO3-} s’ajoutent : $\sigma$~augmente.") + "\n"
    + r"\end{tikzpicture}")

# ====================================================================== exercice 3 : acide chlorhydrique (tangentes)
f3 = lambda v: ph_acide_par_soude(v, EX3["va"], EX3["ca"], EX3["cb"])
PTS3 = serie(f3, 30, 0.05)
OPT3 = (r"width=6.6cm, height=4.9cm, xmin=0, xmax=30, ymin=0, ymax=13, xtick={0,5,...,30}, ytick={0,1,...,12}, "
        r"minor x tick num=4, " + XV + ", " + YPH)
FIGURES["ex3_ph"] = tikz(axe(OPT3, courbe_ph(PTS3)))
_t, T3 = construction_tangentes(PTS3, 15.0, xs=(3.0, 3.0))
FIGURES["ex3_ph_corrige"] = tikz(axe(OPT3,
    courbe_ph(PTS3) + _t
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:{T3['ve'] + 0.3:.2f},0.2) {{$V_\\mathrm{{E}} = 15{{,}}0$ mL}};\n"
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:0.4,{T3['phe'] + 0.1:.2f}) {{$\\mathrm{{pH_E}} = 7{{,}}0$}};\n"
    + f"\\node[et,anchor=west,text=otGreenDark] at (axis cs:{T3['ve'] + 0.5:.2f},{T3['phe'] - 0.3:.2f}) {{$E$}};\n"))
TANG3 = T3

# ====================================================================== exercice 5 : vinaigre (dérivée, indicateur)
f5 = lambda v: ph_acide_par_soude(v, EX5["va"], EX5["ca"], EX5["cb"], 4.76)
PTS5 = serie(f5, 20, 0.1)
DER5 = derivee(PTS5)
FIGURES["ex5_courbes"] = ph_et_derivee(PTS5, DER5, 20, "0,2,...,20", 10.0, 22, "0,5,10,15", corrige=False)
FIGURES["ex5_courbes_corrige"] = ph_et_derivee(PTS5, DER5, 20, "0,2,...,20", 10.0, 22, "0,5,10,15",
                                               phe=f5(10), ve_txt=r"$V_\mathrm{E} = 10{,}0$ mL")

# ====================================================================== exercice 6 : soude par l'acide chlorhydrique
SIG6 = [(v, sigma_soude_par_acide_fort(v, **EX6)) for v in range(21)]
D61 = droite([p for p in SIG6 if p[0] <= 8])
D62 = droite([p for p in SIG6 if p[0] >= 12])
VE6 = intersection(D61, D62)
OPT6 = (r"width=6.5cm, height=4.6cm, xmin=0, xmax=20, ymin=0, ymax=1.4, xtick={0,2,...,20}, ytick={0,0.2,...,1.2}, "
        r"minor x tick num=1, " + XA + ", " + YS
        + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}")
FIGURES["ex6_sigma"] = tikz(axe(OPT6, points_sigma(SIG6)))
FIGURES["ex6_sigma_corrige"] = tikz(axe(OPT6,
    droite_trace(D61, 0, 11.5) + droite_trace(D62, 8.6, 20) + points_sigma(SIG6)
    + f"\\draw[{GUIDE_V}] (axis cs:{VE6[0]:.3f},{VE6[1]:.3f}) -- (axis cs:{VE6[0]:.3f},0);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE6[0]:.3f},{VE6[1]:.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=south west,text=otGreenDark] at (axis cs:10.25,0.03) {$V_\mathrm{E} = 10{,}0$ mL};" "\n"
    + r"\node[legV,anchor=south west] at (axis cs:0.4,0.655) {\cm{HO-} remplacé\\par \cm{Cl-} :\\$\sigma$ diminue};" "\n"
    + r"\node[legV,anchor=north east] at (axis cs:16.6,1.37) {ajout de \cm{H3O+}\\et de \cm{Cl-} :\\$\sigma$ augmente vite};" "\n"))

# ====================================================================== exercice 8 : ions chlorure (précipitation)
SIG8 = [(v, sigma_chlorure_par_argent(v, **EX8)) for v in range(26)]
D81 = droite([p for p in SIG8 if p[0] <= 13])
D82 = droite([p for p in SIG8 if p[0] >= 17])
VE8 = intersection(D81, D82)
OPT8 = (r"width=6.5cm, height=4.6cm, xmin=0, xmax=25, ymin=0.6, ymax=1.4, xtick={0,5,...,25}, ytick={0.6,0.7,...,1.3}, "
        r"minor x tick num=4, " + XV2 + ", " + YS
        + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,"
          r"/pgf/number format/fixed zerofill}, axis lines=left, axis x line shift=0")
FIGURES["ex8_sigma"] = tikz(axe(OPT8, points_sigma(SIG8)))
FIGURES["ex8_sigma_corrige"] = tikz(axe(OPT8,
    droite_trace(D81, 0, 17.2) + droite_trace(D82, 14.3, 25) + points_sigma(SIG8)
    + f"\\draw[{GUIDE_V}] (axis cs:{VE8[0]:.3f},{VE8[1]:.3f}) -- (axis cs:{VE8[0]:.3f},0.6);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE8[0]:.3f},{VE8[1]:.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=south west,text=otGreenDark] at (axis cs:15.5,0.62) {$V_\mathrm{E} = 15{,}2$ mL};" "\n"
    + r"\node[legV,anchor=south west] at (axis cs:0.5,0.63) {\cm{Cl-} remplacé par \cm{NO3-} :\\$\sigma$ diminue un peu};" "\n"
    + r"\node[legV,anchor=north west] at (axis cs:0.5,1.38) {ajout de \cm{Ag+} et de \cm{NO3-} :\\$\sigma$ augmente};" "\n"))

# ====================================================================== exercice 9 : aspirine (dérivée calculée)
f9 = lambda v: ph_acide_par_soude(v, EX9["va"], EX9["ca"], EX9["cb"], 3.5)
V9 = [round(0.5 * k, 2) for k in range(0, 25)] + [round(12.0 + 0.2 * k, 2) for k in range(1, 15)] + \
     [round(15.0 + 0.5 * k, 2) for k in range(1, 21)]
V9 = sorted(set(V9))
MES9 = [(v, round(f9(v), 2)) for v in V9]
TAB9 = [(round(12.8 + 0.2 * k, 1), round(f9(12.8 + 0.2 * k), 2)) for k in range(10)]   # tableau de l'énoncé
OPT9 = (r"width=6.5cm, height=4.7cm, xmin=0, xmax=25, ymin=0, ymax=13, xtick={0,5,...,25}, ytick={0,2,...,12}, "
        r"minor x tick num=4, minor y tick num=1, " + XV + ", " + YPH)
FIGURES["ex9_ph"] = tikz(axe(OPT9,
    r"\addplot[otNavy, line width=1.1pt, mark=*, mark size=1.1pt] coordinates {" + coords(MES9, "{:.2f}", "{:.2f}") + "};\n"))
DELTA9 = [((a + b) / 2, (pb - pa) / (b - a)) for (a, pa), (b, pb) in zip(TAB9, TAB9[1:])]
VMAX9 = max(DELTA9, key=lambda t: t[1])
FIGURES["ex9_derivee_corrige"] = tikz(axe(
    r"width=6.6cm, height=4.4cm, xmin=12.8, xmax=14.6, ymin=0, ymax=23, xtick={12.8,13.2,...,14.6}, "
    r"ytick={0,5,10,15}, minor x tick num=1, xlabel={$V_\mathrm{B}$ (mL)}, "
    r"ylabel={$\dfrac{\Delta\mathrm{pH}}{\Delta V}$ (mL$^{-1}$)}, axis lines=left, "
    r"xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}",
    r"\addplot[ybar, bar width=9pt, fill=otNavy!45, draw=otNavy] coordinates {"
    + coords([d for d in DELTA9 if d != VMAX9], "{:.2f}", "{:.3f}") + "};\n"
    + r"\addplot[ybar, bar width=9pt, fill=otGreen!70, draw=otGreenDark] coordinates {"
    + coords([VMAX9], "{:.2f}", "{:.3f}") + "};\n"
    + f"\\node[et,anchor=west,text=otGreenDark,align=left] at (axis cs:{VMAX9[0] + 0.14:.2f},{VMAX9[1] * 0.72:.2f}) "
      f"{{maximum entre\\\\13{{,}}6 et 13{{,}}8 mL :\\\\$V_\\mathrm{{E}} \\approx 13{{,}}7$ mL}};\n"))

# ====================================================================== exercice 10 : mélange d'acides
f10 = lambda v: sigma_exacte(v, EX10["v0"], EX10["eau"], cb_soude=EX10["cb"], c_acide_fort=EX10["c_acide_fort"],
                             c_ethanoique=EX10["c_ethanoique"])
SIG10 = [(k / 2, f10(k / 2)) for k in range(33)]
D101 = droite([p for p in SIG10 if p[0] <= 1.5])
D102 = droite([p for p in SIG10 if 5 <= p[0] <= 9.5])
D103 = droite([p for p in SIG10 if p[0] >= 12.5])
VE101 = intersection(D101, D102)
VE102 = intersection(D102, D103)
OPT10 = (r"width=6.5cm, height=4.6cm, xmin=0, xmax=16, ymin=0, ymax=1.2, xtick={0,2,...,16}, ytick={0,0.2,...,1.0}, "
         r"minor x tick num=1, " + XV + ", " + YS
         + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1}")
FIGURES["ex10_sigma"] = tikz(axe(OPT10, points_sigma(SIG10)))
FIGURES["ex10_sigma_corrige"] = tikz(axe(OPT10,
    droite_trace(D101, 0, 3.4) + droite_trace(D102, 1.8, 12.6) + droite_trace(D103, 9.6, 16)
    + points_sigma(SIG10)
    + f"\\draw[{GUIDE_V}] (axis cs:{VE101[0]:.3f},{VE101[1]:.3f}) -- (axis cs:{VE101[0]:.3f},0);\n"
    + f"\\draw[{GUIDE_V}] (axis cs:{VE102[0]:.3f},{VE102[1]:.3f}) -- (axis cs:{VE102[0]:.3f},0);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE101[0]:.3f},{VE101[1]:.3f}) circle (2.2pt);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE102[0]:.3f},{VE102[1]:.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=south west,text=otGreenDark] at (axis cs:3.5,0.03) {$V_{\mathrm{E}1} = 3{,}0$ mL};" "\n"
    + r"\node[et,anchor=south west,text=otGreenDark] at (axis cs:11.15,0.03) {$V_{\mathrm{E}2} = 11{,}0$ mL};" "\n"
    + r"\node[num,draw=otGreenDark,text=otGreenDark] at (axis cs:0.8,0.38) {1};" "\n"
    + r"\node[num,draw=otGreenDark,text=otGreenDark] at (axis cs:7.0,0.53) {2};" "\n"
    + r"\node[num,draw=otGreenDark,text=otGreenDark] at (axis cs:12.4,1.0) {3};" "\n"))

# ====================================================================== exercice 11 : déboucheur (base forte)
f11 = lambda v: ph_base_par_acide(v, EX11["vb"], EX11["cb"], EX11["ca"])
PTS11 = serie(f11, 35, 0.05)
OPT11 = (r"width=6.6cm, height=4.9cm, xmin=0, xmax=35, ymin=0, ymax=14, xtick={0,5,...,35}, ytick={0,2,...,12}, "
         r"minor x tick num=4, minor y tick num=1, " + XA + ", " + YPH)
FIGURES["ex11_ph"] = tikz(axe(OPT11, courbe_ph(PTS11)))
_t, T11 = construction_tangentes(PTS11, 17.2, xs=(3.2, 3.2))
FIGURES["ex11_ph_corrige"] = tikz(axe(OPT11,
    courbe_ph(PTS11) + _t
    + f"\\node[et,anchor=south east,text=otGreenDark] at (axis cs:{T11['ve'] - 0.3:.2f},0.2) {{$V_\\mathrm{{E}} = 17{{,}}2$ mL}};\n"
    + f"\\node[et,anchor=north west,text=otGreenDark] at (axis cs:0.4,{T11['phe'] - 0.1:.2f}) {{$\\mathrm{{pH_E}} = 7{{,}}0$}};\n"
    + f"\\node[et,anchor=west,text=otGreenDark] at (axis cs:{T11['ve'] + 0.5:.2f},{T11['phe'] + 0.3:.2f}) {{$E$}};\n"))
TANG11 = T11

# ====================================================================== exercice 12 : ammoniac (conductimétrie)
f12 = lambda v: sigma_exacte(v, EX12["v0"], EX12["eau"], ca_hcl=EX12["ca"], c_ammoniac=EX12["c_ammoniac"])
SIG12 = [(v, f12(v)) for v in range(26)]
D121 = droite([p for p in SIG12 if 3 <= p[0] <= 12])
D122 = droite([p for p in SIG12 if p[0] >= 16])
VE12 = intersection(D121, D122)
OPT12 = (r"width=6.5cm, height=4.8cm, xmin=0, xmax=25, ymin=0, ymax=3.2, xtick={0,5,...,25}, ytick={0,0.5,...,2.5}, "
         r"minor x tick num=4, minor y tick num=1, " + XA + ", " + YS
         + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}")
FIGURES["ex12_sigma"] = tikz(axe(OPT12, points_sigma(SIG12)))
FIGURES["ex12_sigma_corrige"] = tikz(axe(OPT12,
    droite_trace(D121, 0, 16.5) + droite_trace(D122, 11.5, 25) + points_sigma(SIG12)
    + f"\\draw[{GUIDE_V}] (axis cs:{VE12[0]:.3f},{VE12[1]:.3f}) -- (axis cs:{VE12[0]:.3f},0);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE12[0]:.3f},{VE12[1]:.3f}) circle (2.2pt);\n"
    + r"\node[et,anchor=south east,text=otGreenDark] at (axis cs:13.5,0.05) {$V_\mathrm{E} = 14{,}0$ mL};" "\n"
    + r"\node[legV,anchor=north west] at (axis cs:0.6,3.1) {avant l'équivalence :\\formation de \cm{NH4+}\\et ajout de \cm{Cl-}};" "\n"
    + r"\node[legV,anchor=south east] at (axis cs:24.9,0.08) {après\\l'équivalence :\\ajout de \cm{H3O+}\\et de \cm{Cl-}};" "\n"))


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 6, question 3 : avant l'équivalence, chaque ion HO- consommé est remplacé par un ion Cl- (barres ∝ λ)
LAMBDA_HO, LAMBDA_CL = 19.9, 7.63      # mS·m²·mol⁻¹
FIGURES["ex6_ions_cor"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
""" + (f"\\fill[red!55] (0,0.9) rectangle ({LAMBDA_HO * 0.16:.3f},1.3);\n"
       f"\\fill[otGreen!70] (0,0) rectangle ({LAMBDA_CL * 0.16:.3f},0.4);\n") + r"""\node[leg,anchor=east,text=red!70!black] at (-0.1,1.1) {HO$^-$ consommé};
\node[leg,anchor=east,text=otGreenDark] at (-0.1,0.2) {Cl$^-$ apporté};
""" + (f"\\node[leg,anchor=west] at ({LAMBDA_HO * 0.16 + 0.1:.3f},1.1) {{$\\lambda = 19{{,}}9$}};\n"
       f"\\node[leg,anchor=west] at ({LAMBDA_CL * 0.16 + 0.1:.3f},0.2) {{$\\lambda = 7{{,}}63$}};\n") + r"""\node[leg,anchor=north west,align=left] at (-2.4,-0.25) {chaque ajout remplace HO$^-$ par Cl$^-$,\\moins conducteur : $\sigma$ diminue\\($\lambda$ en mS$\cdot$m$^2\cdot$mol$^{-1}$)};
\end{tikzpicture}"""
