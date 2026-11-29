# -*- coding: utf-8 -*-
"""Figures de la notion « Modéliser le hasard, calculer des probabilités » (Seconde).

Compilation (style des livres OptiTAB, contrôle des chevauchements) :

    python ../../../outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Programme de Seconde : arbres de DÉNOMBREMENT (pas de probabilités sur les
branches, réservées aux arbres pondérés de Première), diagrammes de Venn,
diagramme des fréquences observées. Moteur d'arbre repris de la notion
Terminale 179 : coordonnées calculées en Python, issues écrites à droite des
feuilles, jamais sur un trait ; chemins de la réponse en vert (otGreenDark).
Toutes les valeurs sont vérifiées par ../verif_probas.py.
"""
from itertools import permutations

PREAMBULE_EXTRA = r"""
\tikzset{
  evt/.style={font=\normalsize, text=otNavy, inner sep=2.4pt},
  evtV/.style={evt, text=otGreenDark},
  branche/.style={otNavy!65, line width=0.8pt, line cap=round},
  brancheV/.style={otGreenDark, line width=1.6pt, line cap=round},
  issue/.style={font=\small, text=otMuted, anchor=west, inner sep=1.5pt},
  issueV/.style={issue, text=otGreenDark},
  racine/.style={fill=otNavy},
  ensemble/.style={line width=1pt},
  cadre/.style={otInk!80, line width=0.8pt},
  region/.style={font=\normalsize, text=otInk},
  titreCol/.style={font=\otRegular\fontsize{8.5}{10}\selectfont, text=otMuted, anchor=south},
}
"""


# ---------------------------------------------------------------- arbres
def N(nom, *enfants, droite=None, vert=False):
    """Nœud d'arbre de dénombrement : nom (LaTeX, sans $), sous-arbres ;
    pour une feuille, texte « droite » (l'issue) et vert=True pour la mettre en évidence."""
    return {"nom": nom, "enfants": list(enfants), "droite": droite, "vert": vert}


def _vert(n):
    if not n["enfants"]:
        return n["vert"]
    n["vert"] = n["vert"] or any([_vert(c) for c in n["enfants"]])
    return n["vert"]


def _placer(n, prof, y, dy, ecarts, L):
    n["x"] = prof * L
    if not n["enfants"]:
        n["y"] = y
        return y - dy
    ys = []
    for k, c in enumerate(n["enfants"]):
        if k and c["enfants"]:
            y -= ecarts.get(prof + 1, 0)
        y = _placer(c, prof + 1, y, dy, ecarts, L)
        ys.append(c["y"])
    n["y"] = (ys[0] + ys[-1]) / 2
    return y


def arbre(enfants, L=2.0, dy=0.8, ecarts=None, titres=None, ecart_droite="4pt"):
    """Arbre de dénombrement horizontal (racine à gauche).
    titres : textes placés au-dessus de chaque niveau (« 1er lancer »…)."""
    racine = {"nom": None, "enfants": enfants, "droite": None, "vert": False}
    _vert(racine)
    _placer(racine, 0, 0.0, dy, ecarts or {}, L)
    lignes = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    noeuds, aretes, droites = [], [], []
    compteur = [0]

    def visiter(n, parent_ref):
        for c in n["enfants"]:
            compteur[0] += 1
            nom = f"n{compteur[0]}"
            style = "evtV" if c["vert"] else "evt"
            noeuds.append(rf"\node[{style}] ({nom}) at ({c['x']:.3f},{c['y']:.3f}) {{${c['nom']}$}};")
            st = "brancheV" if c["vert"] else "branche"
            aretes.append((st, rf"\draw[{st}] {parent_ref} -- ({nom}.west);"))
            if not c["enfants"] and c["droite"]:
                si = "issueV" if c["vert"] else "issue"
                droites.append(rf"\node[{si}] at ([xshift={ecart_droite}]{nom}.east) {{{c['droite']}}};")
            visiter(c, f"({nom}.east)")

    lignes.append(rf"\coordinate (r) at (0,{racine['y']:.3f});")
    visiter(racine, "(r)")
    lignes += noeuds
    lignes += [a for s, a in aretes if s == "branche"] + [a for s, a in aretes if s == "brancheV"]
    lignes.append(r"\fill[racine] (r) circle (1.9pt);")
    lignes += droites
    if titres:
        haut = max(_tous_y(racine)) + 0.45
        for k, t in enumerate(titres, start=1):
            lignes.append(rf"\node[titreCol] at ({k * L:.3f},{haut:.3f}) {{{t}}};")
    lignes.append(r"\end{tikzpicture}")
    return "\n".join(lignes)


def _tous_y(n):
    ys = [n["y"]]
    for c in n["enfants"]:
        ys += _tous_y(c)
    return ys


def pieces(n, verts=()):
    """n lancers d'une pièce : arbre P / F, issue écrite à droite (« PFP »)."""
    def sous(prefixe, k):
        enfants = []
        for e in "PF":
            issue = prefixe + e
            if k == n:
                txt = "$(" + r"\,;".join(issue) + ")$"
                enfants.append(N(e, droite=txt, vert=issue in verts))
            else:
                enfants.append(N(e, *sous(issue, k + 1)))
        return enfants
    return sous("", 1)


FIGURES = {}

# ================================================================ COURS
# Diagramme de Venn : A, B et leur intersection (en vert)
FIGURES["cours_venn"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
  \begin{scope}
    \clip (-0.75,0) circle (1.45);
    \fill[otGreen!30] (0.75,0) circle (1.45);
  \end{scope}
  \draw[cadre] (-3.3,-1.85) rectangle (3.3,1.85);
  \draw[ensemble,otNavy] (-0.75,0) circle (1.45);
  \draw[ensemble,otOrange!85!black] (0.75,0) circle (1.45);
  \node[region,text=otNavy] at (-1.5,0) {$A$};
  \node[region,text=otOrange!85!black] at (1.5,0) {$B$};
  \node[region,text=otGreenDark] at (0,0) {$A\cap B$};
  \node[region,text=otMuted,anchor=north west] at (-3.2,1.75) {$\Omega$};
\end{tikzpicture}"""

# Contraire (gauche) et événements incompatibles (droite)
FIGURES["cours_contraire_incompatibles"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
  % --- contraire
  \fill[otGreen!25] (0,0) rectangle (4.1,3);
  \fill[white] (1.75,1.5) circle (1.0);
  \draw[cadre] (0,0) rectangle (4.1,3);
  \draw[ensemble,otNavy] (1.75,1.5) circle (1.0);
  \node[region,text=otNavy] at (1.75,1.5) {$A$};
  \node[region,text=otGreenDark] at (3.35,0.55) {$\overline{A}$};
  \node[region,text=otMuted,anchor=north west] at (0.08,2.92) {$\Omega$};
  \node[note,anchor=north] at (2.05,-0.12) {$A$ et son contraire $\overline{A}$};
  % --- incompatibles
  \begin{scope}[xshift=4.8cm]
    \draw[cadre] (0,0) rectangle (4.1,3);
    \draw[ensemble,otNavy] (1.1,1.35) circle (0.8);
    \draw[ensemble,otOrange!85!black] (3.0,1.35) circle (0.8);
    \node[region,text=otNavy] at (1.1,1.35) {$A$};
    \node[region,text=otOrange!85!black] at (3.0,1.35) {$B$};
    \node[region,text=otMuted,anchor=north west] at (0.08,2.92) {$\Omega$};
    \node[note,anchor=north] at (2.05,-0.12) {$A\cap B=\varnothing$ : incompatibles};
  \end{scope}
\end{tikzpicture}"""

# Deux lancers d'une pièce : arbre de dénombrement
FIGURES["cours_arbre_pieces"] = arbre(pieces(2), L=2.0, dy=0.85, ecarts={1: 0.25},
                                      titres=[r"1\textsuperscript{er} lancer", r"2\textsuperscript{e} lancer"])

# ================================================================ EXERCICES
# 1999 : deux tirages sans remise, jetons numérotés R1, R2, B1, B2, B3
_jetons = ["R_1", "R_2", "B_1", "B_2", "B_3"]


def _sans_remise():
    enfants = []
    for a in _jetons:
        feuilles = [N(b, droite=rf"${a[0]}{b[0]}$") for b in _jetons if b != a]
        enfants.append(N(a, *feuilles))
    return enfants


FIGURES["e1999_arbre"] = arbre(_sans_remise(), L=1.9, dy=0.5, ecarts={1: 0.3},
                               titres=[r"1\textsuperscript{er} jeton", r"2\textsuperscript{e} jeton"])

# 1997 : diagramme de Venn des effectifs (Espagnol S, Allemand G)
FIGURES["e1997_venn"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
  \begin{scope}
    \clip (-0.8,0) circle (1.5);
    \fill[otGreen!30] (0.8,0) circle (1.5);
  \end{scope}
  \draw[cadre] (-3.4,-1.9) rectangle (3.4,1.9);
  \draw[ensemble,otNavy] (-0.8,0) circle (1.5);
  \draw[ensemble,otOrange!85!black] (0.8,0) circle (1.5);
  \node[region,text=otNavy,anchor=south] at (-2.05,1.22) {$S$};
  \node[region,text=otOrange!85!black,anchor=south] at (2.05,1.22) {$G$};
  \node[region] at (-1.55,0) {$32$};
  \node[region,text=otGreenDark] at (0,0) {$20$};
  \node[region] at (1.55,0) {$28$};
  \node[region] at (2.75,-1.45) {$40$};
\end{tikzpicture}"""

# 2003 : trois lancers d'une pièce
FIGURES["e2003_arbre"] = arbre(pieces(3), L=1.7, dy=0.62, ecarts={1: 0.2, 2: 0.1},
                               titres=[r"1\textsuperscript{er} lancer", r"2\textsuperscript{e} lancer", r"3\textsuperscript{e} lancer"])
FIGURES["e2003_deux_pile"] = arbre(pieces(3, verts={"PPF", "PFP", "FPP"}), L=1.7, dy=0.62,
                                   ecarts={1: 0.2, 2: 0.1},
                                   titres=[r"1\textsuperscript{er} lancer", r"2\textsuperscript{e} lancer", r"3\textsuperscript{e} lancer"])

# ================================================================ FINITION 2026-11-02
# Styles communs aux nouvelles figures (mêmes graduations que les diagrammes de la notion 174).
STY = (r"\tikzset{grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt},"
       r"valeur/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otInk,inner sep=1.2pt,fill=white},"
       r"axe/.style={otMuted,line width=.6pt},tic/.style={otMuted,line width=.5pt}}")


def fr(x, dec=None):
    s = (f"{x:.{dec}f}" if dec is not None else "%g" % x)
    return s.replace(".", "{,}")


# nouveau-1 (3754) : fréquences observées du dé truqué et repère 1/6 (refaite : style des diagrammes)
def barres_frequences(faces, freqs, ref, dx=1.0, uy=9.0):
    L = [r"\begin{tikzpicture}", STY]
    haut = 0.45
    for v in (0.1, 0.2, 0.3, 0.4):
        L.append(r"\draw[otRule,line width=.35pt] (0,%.3f) -- (%.3f,%.3f);" % (v * uy, (len(faces) + 0.4) * dx, v * uy))
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        L.append(r"\draw[tic] (0,%.3f) -- (-0.09,%.3f);" % (v * uy, v * uy))
        L.append(r"\node[grad,anchor=east] at (-0.13,%.3f) {%s};" % (v * uy, fr(v)))
    for i, (f, q) in enumerate(zip(faces, freqs)):
        X = (i + 0.75) * dx
        L.append(r"\draw[fill=otNavy!22,draw=otNavy,line width=.7pt] (%.3f,0) rectangle (%.3f,%.3f);" % (X - 0.3, X + 0.3, q * uy))
        L.append(r"\node[grad,anchor=north] at (%.3f,-0.13) {%s};" % (X, f))
    xr = (len(faces) + 0.4) * dx
    L.append(r"\draw[seuil] (0,%.4f) -- (%.3f,%.4f);" % (ref * uy, xr, ref * uy))
    L.append(r"\node[anchor=west,text=otOrange!85!black,inner sep=1.5pt] at (%.3f,%.4f) {$\frac{1}{6} \approx 0{,}17$};" % (xr + 0.05, ref * uy))
    L.append(r"\draw[axe,-{Stealth[length=2mm]}] (0,0) -- (0,%.3f);" % (haut * uy + 0.35))
    L.append(r"\draw[axe] (0,0) -- (%.3f,0);" % xr)
    L.append(r"\node[grad,anchor=south west] at (0.08,%.3f) {Fréquence};" % (haut * uy + 0.4))
    L.append(r"\node[grad,anchor=north east] at (%.3f,-0.55) {Face};" % xr)
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["n1_frequences"] = barres_frequences([1, 2, 3, 4, 5, 6], [0.12, 0.11, 0.13, 0.115, 0.125, 0.4], 1 / 6)


# Tableau à double entrée dessiné : cases favorables en vert
def grille(lignes, colonnes, f, verts, nom_l, nom_c, w=0.95, h=0.62):
    L = [r"\begin{tikzpicture}", STY]
    nl, nc = len(lignes), len(colonnes)
    for i, a in enumerate(lignes):
        for j, b in enumerate(colonnes):
            x0, y0 = (j + 1) * w, -(i + 1) * h
            v = (a, b) in verts
            fond = "otGreen!30" if v else "white"
            L.append(r"\draw[otRule,line width=.6pt,fill=%s] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (fond, x0, y0, x0 + w, y0 - h))
            L.append(r"\node[text=%s,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % ("otGreenDark" if v else "otInk", x0 + w / 2, y0 - h / 2, f(a, b)))
    for j, b in enumerate(colonnes):
        L.append(r"\node[text=otNavy,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % ((j + 1.5) * w, -h / 2, b))
    for i, a in enumerate(lignes):
        L.append(r"\node[text=otNavy,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % (w / 2, -(i + 1.5) * h, a))
    L.append(r"\draw[otNavy,line width=.8pt] (%.3f,0.05) -- (%.3f,%.3f);" % (w, w, -(nl + 1) * h))
    L.append(r"\draw[otNavy,line width=.8pt] (-0.05,%.3f) -- (%.3f,%.3f);" % (-h, (nc + 1) * w, -h))
    L.append(r"\node[grad,anchor=south] at (%.3f,0.08) {%s};" % ((nc / 2 + 1) * w, nom_c))
    L.append(r"\node[grad,anchor=south,rotate=90] at (-0.1,%.3f) {%s};" % (-(nl / 2 + 1) * h, nom_l))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


DE4, DE6 = [1, 2, 3, 4], [1, 2, 3, 4, 5, 6]
FIGURES["e1998_somme8"] = grille(DE4, DE6, lambda a, b: a + b,
                                 {(a, b) for a in DE4 for b in DE6 if a + b >= 8},
                                 r"dé à $4$ faces : $a$", r"dé à $6$ faces : $b$")
FIGURES["e1998_un1"] = grille(DE4, DE6, lambda a, b: a + b,
                              {(a, b) for a in DE4 for b in DE6 if a == 1 or b == 1},
                              r"dé à $4$ faces : $a$", r"dé à $6$ faces : $b$")
FIGURES["cours_au_moins_un6"] = grille(DE6, DE6, lambda a, b: a + b,
                                       {(a, b) for a in DE6 for b in DE6 if a == 6 or b == 6},
                                       r"premier dé", r"second dé", w=0.82, h=0.56)

# 1994 : diagramme de Venn des trois événements, nombres de 1 à 15 placés
FIGURES["e1994_venn"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
  \draw[cadre] (-3.6,-3.0) rectangle (3.6,2.55);
  \draw[ensemble,otNavy] (-0.85,0.35) circle (1.5);
  \draw[ensemble,otOrange!85!black] (0.85,0.35) circle (1.5);
  \draw[ensemble,otGreenDark] (0,-1.05) circle (1.5);
  \node[region,text=otNavy] at (-2.1,1.75) {$A$};
  \node[region,text=otOrange!85!black] at (2.1,1.75) {$B$};
  \node[region,text=otGreenDark] at (1.75,-2.35) {$C$};
  \node[region,text=otMuted,anchor=north west] at (-3.5,2.45) {$\Omega$};
  % A seul, B seul, C seul
  \node[region] at (-1.55,0.75) {$6$};
  \node[region] at (1.55,0.95) {$1$};
  \node[region] at (1.95,0.35) {$5$};
  \node[region] at (1.6,-0.2) {$7$};
  \node[region] at (-0.45,-1.95) {$10$};
  \node[region] at (0.45,-1.95) {$14$};
  % A et B seulement, A et C seulement, B et C seulement, les trois
  \node[region] at (-0.25,0.95) {$3$};
  \node[region] at (0.25,0.95) {$9$};
  \node[region] at (-0.8,-0.6) {$12$};
  \node[region] at (1.0,-0.3) {$11$};
  \node[region] at (0.6,-0.85) {$13$};
  \node[region] at (0,0.0) {$15$};
  % hors des trois
  \node[region] at (-3.0,-1.5) {$2$};
  \node[region] at (-3.0,-2.3) {$4$};
  \node[region] at (2.95,-0.9) {$8$};
\end{tikzpicture}"""

# 1996 : la roue dessinée à l'échelle (angles proportionnels aux probabilités)
def roue():
    probs = [("1", 0.12), ("2", 0.35), ("3", 0.28), ("4", 0.25)]
    couleurs = ["otNavy!25", "otOrange!30", "otSky", "otGreen!35"]
    L = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    a = 90.0
    R = 1.75
    for (num, p), col in zip(probs, couleurs):
        b = a - 360 * p
        L.append(r"\fill[%s] (0,0) -- (%.2f:%.2f) arc[start angle=%.2f,end angle=%.2f,radius=%.2f] -- cycle;" % (col, a, R, a, b, R))
        L.append(r"\draw[otNavy,line width=.8pt] (0,0) -- (%.2f:%.2f);" % (a, R))
        m = (a + b) / 2
        L.append(r"\node[text=otNavy,font=\large] at (%.2f:%.2f) {$%s$};" % (m, 0.62 * R, num))
        txt = (r"$p = 0{,}25$" if num == "4" else "$" + fr(p) + "$")
        col_t = "otGreenDark" if num == "4" else "otInk"
        anc = "west" if (m % 360) < 90 or (m % 360) > 270 else "east"
        L.append(r"\node[text=%s,anchor=%s,inner sep=2pt] at (%.2f:%.2f) {%s};" % (col_t, anc, m, R + 0.12, txt))
        a = b
    L.append(r"\draw[otNavy,line width=1pt] (0,0) circle (%.2f);" % R)
    L.append(r"\fill[otNavy] (0,0) circle (1.6pt);")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e1996_roue"] = roue()


# 2000 : les deux fréquences et la probabilité 0,5 sur un axe
def axe_frequences():
    a, b, u = 0.40, 0.70, 26.0
    X = lambda v: (v - a) * u
    L = [r"\begin{tikzpicture}", STY]
    L.append(r"\draw[axe,-{Stealth[length=2mm]}] (0,0) -- (%.3f,0);" % (X(b) + 0.4))
    v = a
    while v <= b + 1e-9:
        L.append(r"\draw[tic] (%.3f,0) -- (%.3f,-0.09);" % (X(v), X(v)))
        L.append(r"\node[grad,anchor=north] at (%.3f,-0.13) {%s};" % (X(v), fr(round(v, 2))))
        v += 0.05
    L.append(r"\draw[seuil] (%.3f,-0.05) -- (%.3f,1.75);" % (X(0.5), X(0.5)))
    L.append(r"\node[anchor=south,text=otOrange!85!black,inner sep=1.5pt] at (%.3f,1.78) {modèle : $p = 0{,}5$};" % X(0.5))
    for f, y, nom, col, e in ((0.54, 0.55, "B", "otGreenDark", "0{,}04"), (0.65, 1.15, "A", "otNavy", "0{,}15")):
        L.append(r"\fill[%s] (%.3f,0) circle (2.6pt);" % (col, X(f)))
        L.append(r"\draw[%s,line width=.5pt,dash pattern=on 1.5pt off 1.5pt] (%.3f,0.1) -- (%.3f,%.3f);" % (col, X(f), X(f), y))
        L.append(r"\draw[%s,line width=.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (%.3f,%.3f) -- (%.3f,%.3f);" % (col, X(0.5), y, X(f), y))
        if f - 0.5 > 0.08:
            L.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%.3f,%.3f) {écart $%s$};" % (col, (X(0.5) + X(f)) / 2, y + 0.03, e))
        else:
            L.append(r"\node[anchor=east,text=%s,inner sep=1.5pt] at (%.3f,%.3f) {écart $%s$};" % (col, X(0.5) - 0.08, y, e))
        L.append(r"\node[anchor=west,text=%s,inner sep=2pt] at (%.3f,%.3f) {$f_%s = %s$};" % (col, X(f) + 0.05, y, nom, fr(f)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e2000_axe"] = axe_frequences()

# 3755 : diagramme de Venn des effectifs (F : filles, D : demi-pensionnaires)
FIGURES["e3755_venn"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
  \begin{scope}
    \clip (-0.8,0) circle (1.5);
    \fill[otGreen!30] (0.8,0) circle (1.5);
  \end{scope}
  \draw[cadre] (-3.4,-1.9) rectangle (3.4,1.9);
  \draw[ensemble,otNavy] (-0.8,0) circle (1.5);
  \draw[ensemble,otOrange!85!black] (0.8,0) circle (1.5);
  \node[region,text=otNavy,anchor=south] at (-2.05,1.22) {$F$};
  \node[region,text=otOrange!85!black,anchor=south] at (2.05,1.22) {$D$};
  \node[region] at (-1.55,0) {$46$};
  \node[region,text=otGreenDark] at (0,0) {$84$};
  \node[region] at (1.55,0) {$66$};
  \node[region] at (2.75,-1.45) {$54$};
  \node[region,text=otMuted,anchor=north west] at (-3.3,1.8) {$\Omega$};
\end{tikzpicture}"""


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _r175(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def loi_de_truque():
    k, dx, larg = 5.0, .75, .22
    s = [r"\begin{tikzpicture}[line cap=round]"]
    for v in (0.1, 0.2, 0.3, 0.4, 0.5):
        s.append(r"\draw[otRule,line width=.35pt] (0,%s) -- (%s,%s);" % (_r175(v * k), _r175(6.4 * dx), _r175(v * k)))
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.08,%s) {$%s$};" % (_r175(v * k), _r175(v).replace(".", "{,}")))
    for i in range(1, 7):
        p = .5 if i == 6 else .1
        x = (i - .2) * dx
        pair = i % 2 == 0
        fond, bord = ("otGreen!45", "otGreenDark") if pair else ("otNavy!30", "otNavy")
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt] (%s,0) rectangle (%s,%s);" % (fond, bord, _r175(x - larg), _r175(x + larg), _r175(p * k)))
        s.append(r"\node[anchor=north,text=otInk] at (%s,-.06) {$%d$};" % (_r175(x), i))
    s.append(r"\draw[otMuted,line width=.6pt] (0,0) -- (%s,0);" % _r175(6.4 * dx))
    s.append(r"\draw[otMuted,line width=.6pt] (0,0) -- (0,%s);" % _r175(.55 * k))
    s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (%s,%s) {en vert : « pair »\\$P(A) = 0{,}1 + 0{,}1 + 0{,}5$\\$= 0{,}7$};" % (_r175(6.6 * dx), _r175(.3 * k)))
    s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%s,-.45) {issue (face du dé)};" % _r175(3.2 * dx))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def venn_cartes():
    s = [r"\begin{tikzpicture}[line cap=round]",
         r"\draw[otMuted,line width=.7pt,rounded corners=3pt] (-2.6,-1.6) rectangle (3.9,2.2);",
         r"\node[anchor=south west,text=otMuted,font=\small] at (-2.5,-1.55) {$32$ cartes};",
         r"\fill[otRed!18,opacity=.9] (0,0) circle (1.25);",
         r"\fill[otNavy!18,opacity=.9] (1.4,0) circle (1.25);",
         r"\begin{scope}\clip (0,0) circle (1.25); \fill[otGreen!40] (1.4,0) circle (1.25); \end{scope}",
         r"\draw[otRed!85!black,line width=.9pt] (0,0) circle (1.25);",
         r"\draw[otNavy,line width=.9pt] (1.4,0) circle (1.25);",
         r"\node[text=otRed!85!black] at (-.55,0) {$5$};",
         r"\node[text=otGreenDark] at (.7,0) {$3$};",
         r"\node[text=otNavy] at (1.95,0) {$9$};",
         r"\node[anchor=south,text=otRed!85!black] at (-.4,1.27) {$A$ : cœur ($8$)};",
         r"\node[anchor=south,text=otNavy] at (2.1,1.27) {$B$ : figure ($12$)};",
         r"\node[anchor=north,text=otInk,align=center] at (.7,-1.75) {$A \cup B$ : $5 + 3 + 9 = 17$ cartes ; dans $8 + 12$,\\les $3$ figures de cœur sont comptées deux fois};",
         r"\end{tikzpicture}"]
    return "\n".join(s)


FIGURES["cours_loi_truque"] = loi_de_truque()
FIGURES["cours_venn_cartes"] = venn_cartes()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def urne_1995():
    s = [r"\begin{tikzpicture}[line cap=round]",
         r"\draw[otNavy,line width=1pt] (-.2,2.0) -- (-.2,.2) to[out=-90,in=180] (.2,-.2) -- (2.6,-.2) to[out=0,in=-90] (3.0,.2) -- (3.0,2.0);"]
    boules = ["R", "R", "R", "B", "B", "B", "B", "V"]
    coul = {"R": ("otRed!70", "otRed!85!black"), "B": ("otNavy!45", "otNavy"), "V": ("otGreen!60", "otGreenDark")}
    pos = [(.3, .3), (.95, .3), (1.6, .3), (2.25, .3), (.6, .95), (1.25, .95), (1.9, .95), (1.25, 1.6)]
    for (x, y), b in zip(pos, boules):
        fond, bord = coul[b]
        epais = "1.6pt" if b != "B" else ".7pt"
        s.append(r"\filldraw[fill=%s,draw=%s,line width=%s] (%s,%s) circle (.27);" % (fond, bord if b == "B" else "otGreenDark", epais, x, y))
    s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (3.4,1.0) {$3$ rouges, $4$ bleues, $1$ verte\\[3pt]« non bleue » (entourées en vert) :\\$3 + 1 = 4$ boules sur $8$\\[3pt]$P(\overline{B}) = \dfrac{4}{8} = \dfrac{1}{2}$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex1995_q3_corrige"] = urne_1995()


# ================================================================== programme 2026 (26/11)
# Le programme de Seconde (BO du 2 avril 2026) introduit les probabilités conditionnelles et les arbres
# PONDÉRÉS : poids posés à côté des branches (au-dessus à gauche pour une branche montante, au-dessous à
# gauche pour une branche descendante), jamais sur le trait.
from fractions import Fraction as _F


def _txt(p):
    if isinstance(p, _F):
        return r"$\frac{%d}{%d}$" % (p.numerator, p.denominator) if p.denominator != 1 else "$%d$" % p.numerator
    if isinstance(p, int):
        return "$" + (f"{p:,}".replace(",", r"\,")) + "$"
    return "$" + (f"{p:.4f}".rstrip("0").rstrip(".").replace(".", "{,}")) + "$"


def arbre_pondere(branches, L=2.1, dy=0.78, ecart_droite="5pt", titre=None):
    """branches = [(nom, poids, [(nom2, poids2, texte_droite, vert), …], vert1), …] (deux niveaux)."""
    feuilles = sum(len(b[2]) for b in branches) + (len(branches) - 1) * 0.35
    y = (feuilles - 1) * dy / 2
    s = [r"\begin{tikzpicture}[x=1cm,y=1cm,poidsB/.style={font=\small,text=otInk,inner sep=1.5pt}]"]
    s.append(r"\coordinate (r) at (0,0);")
    traits, textes = [], []
    for i, (nom, p, enfants, v1) in enumerate(branches):
        ys = []
        for j, (nom2, p2, droite, v2) in enumerate(enfants):
            ys.append(y)
            y -= dy
        y -= 0.35 * dy
        y1 = sum(ys) / len(ys)
        st1 = "brancheV" if v1 else "branche"
        s.append(rf"\node[{'evtV' if v1 else 'evt'}] (a{i}) at ({L:.3f},{y1:.3f}) {{${nom}$}};")
        traits.append((v1, rf"\draw[{st1}] (r) -- (a{i}.west);"))
        mx, my = L / 2, y1 / 2
        ancre = "south east" if y1 > 0 else "north east"
        textes.append(rf"\node[poidsB,anchor={ancre}] at ({mx:.3f},{my + (0.05 if y1 > 0 else -0.05):.3f}) {{{_txt(p)}}};")
        for j, ((nom2, p2, droite, v2), y2) in enumerate(zip(enfants, ys)):
            st2 = "brancheV" if v2 else "branche"
            s.append(rf"\node[{'evtV' if v2 else 'evt'}] (b{i}{j}) at ({2 * L:.3f},{y2:.3f}) {{${nom2}$}};")
            traits.append((v2, rf"\draw[{st2}] (a{i}.east) -- (b{i}{j}.west);"))
            mx2, my2 = 1.5 * L + 0.12, (y1 + y2) / 2
            ancre2 = "south east" if y2 > y1 else "north east"
            textes.append(rf"\node[poidsB,anchor={ancre2}] at ({mx2:.3f},{my2 + (0.05 if y2 > y1 else -0.05):.3f}) {{{_txt(p2)}}};")
            if droite:
                textes.append(rf"\node[{'issueV' if v2 else 'issue'}] at ([xshift={ecart_droite}]b{i}{j}.east) {{{droite}}};")
    s += [t for v, t in traits if not v] + [t for v, t in traits if v]
    s.append(r"\fill[racine] (r) circle (1.9pt);")
    s += textes
    if titre:
        s.append(rf"\node[anchor=north,text=otInk,align=center] at ({L:.3f},{y - 0.1:.3f}) {{{titre}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ---------------------------------------------------------------- cours : arbre pondéré (paiement par carte, fidélité)
FIGURES["cours_arbre_pondere"] = arbre_pondere([
    ("C", 0.6, [("F", 0.3, r"$0{,}6 \times 0{,}3 = 0{,}18$", True),
                (r"\overline{F}", 0.7, r"$0{,}42$", False)], True),
    (r"\overline{C}", 0.4, [("F", 0.1, r"$0{,}04$", False),
                            (r"\overline{F}", 0.9, r"$0{,}36$", False)], False),
], titre=r"au second niveau, les poids sont des probabilités \textbf{conditionnelles}\\(par exemple $P_C(F) = 0{,}3$) ; un chemin : on multiplie")

# cours : test de dépistage sur 1 000 personnes (arbre d’effectifs)
FIGURES["cours_test_1000"] = arbre_pondere([
    ("M", 100, [("T", 90, r"$90$ vrais positifs", True), (r"\overline{T}", 10, r"$10$ faux négatifs", False)], False),
    (r"\overline{M}", 900, [("T", 180, r"$180$ faux positifs", True), (r"\overline{T}", 720, r"$720$ vrais négatifs", False)], False),
], titre=r"sur $1\,000$ personnes : $90 + 180 = 270$ tests positifs,\\dont $90$ chez des malades : $P_T(M) = \frac{90}{270} = \frac{1}{3}$")

# cours : somme de deux dés, cases de somme 7 en vert (remplace le tableau à 7 colonnes)
FIGURES["cours_somme7"] = grille(DE6, DE6, lambda a, b: a + b, {(a, b) for a in DE6 for b in DE6 if a + b == 7},
                                 r"dé rouge", r"dé bleu", w=0.82, h=0.56)


# 1993 : univers du dé à 8 faces et événement A
def univers_de8():
    s = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
         r"\draw[cadre] (-2.6,-1.25) rectangle (2.6,1.25);",
         r"\node[region,text=otMuted,anchor=north west] at (-2.5,1.18) {$\Omega_1$};",
         r"\draw[ensemble,otGreenDark,fill=otGreen!18] (1.15,0) ellipse (0.95 and 0.62);",
         r"\node[region,text=otGreenDark] at (1.15,0.88) {$A$};"]
    pos = {1: (-1.85, 0.35), 2: (-1.15, -0.45), 4: (-0.45, 0.4), 5: (-1.6, -0.75), 7: (-0.4, -0.55), 8: (-1.05, 0.62),
           3: (0.75, 0), 6: (1.55, 0)}
    for k, (x, y) in pos.items():
        coul = "otGreenDark" if k % 3 == 0 else "otNavy"
        s.append(rf"\node[text={coul}] at ({x},{y}) {{${k}$}};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (0,-1.4) {$\Omega_1 = \{1\,;2\,;\ldots\,;8\}$ : $8$ issues ;\\$A$ : les multiples de $3$, soit $3$ et $6$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["e1993_univers"] = univers_de8()

# 2001 : modèle a priori ou fréquences observées
FIGURES["e2001_modeles"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,boite/.style={rectangle,rounded corners=3pt,line width=.8pt,minimum width=4.1cm,minimum height=2.5cm,align=center,inner sep=4pt}]
  \node[boite,draw=otNavy,fill=otSky] at (0,0) {\textcolor{otNavy}{\textbf{Modèle a priori}}\\[2pt]{\small situation symétrique}\\[4pt]$1.$ urne de $5$ boules\\$4.$ dé équilibré à $10$ faces};
  \node[boite,draw=otGreenDark,fill=otGreen!16] at (4.6,0) {\textcolor{otGreenDark}{\textbf{Fréquences observées}}\\[2pt]{\small aucune symétrie}\\[4pt]$2.$ pluie demain\\$3.$ message indésirable\\$5.$ victoire au match};
\end{tikzpicture}"""


# 2002 : fréquence observée et probabilité du 6
def freq_six():
    f, p = 0.18, 1 / 6
    u = 18
    s = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
         r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,0) -- (%.2f,0);" % (0.25 * u + 0.4)]
    for k in (0, 0.05, 0.1, 0.15, 0.2, 0.25):
        s.append(r"\draw[otMuted,line width=.5pt] (%.3f,.06) -- (%.3f,-.06);" % (k * u, k * u))
        s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%.3f,-.08) {$%s$};" % (k * u, f"{k:g}".replace(".", "{,}")))
    s.append(r"\fill[otNavy!35] (0,0.55) rectangle (%.3f,1.0);" % (f * u))
    s.append(r"\node[anchor=west,text=otNavy] at (%.3f,0.78) {fréquence observée : $0{,}18$};" % (f * u + 0.1))
    s.append(r"\fill[otGreen!45] (0,1.25) rectangle (%.3f,1.7);" % (p * u))
    s.append(r"\node[anchor=west,text=otGreenDark] at (%.3f,1.48) {probabilité : $\frac{1}{6} \approx 0{,}167$};" % (p * u + 0.1))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (2.3,-0.65) {$9$ six sur $50$ lancers : $\frac{9}{50} = 0{,}18$, proche de $\frac{1}{6}$ ;\\une autre série de $50$ lancers donnerait une autre fréquence};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["e2002_frequence"] = freq_six()


# nouveau-1 : tableau croisé sport / âge vu comme un rectangle partagé (mosaïque)
def mosaique():
    J, nJ = (120, 80), (90, 110)
    W, H = 2.4, 2.6
    s = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for k, (nom, (sp, ns)) in enumerate(((r"moins de $30$ ans", J), (r"$30$ ans ou plus", nJ))):
        x0 = k * (W + 0.45)
        hs = H * sp / (sp + ns)
        fond = "otGreen!35" if k == 0 else "otNavy!14"
        trait = "otGreenDark" if k == 0 else "otNavy!60"
        s.append(rf"\fill[{fond}] ({x0},0) rectangle ({x0 + W},{hs:.3f});")
        s.append(rf"\fill[otMuted!12] ({x0},{hs:.3f}) rectangle ({x0 + W},{H});")
        s.append(rf"\draw[{trait},line width=.8pt] ({x0},0) rectangle ({x0 + W},{H});")
        s.append(rf"\draw[{trait},line width=.6pt] ({x0},{hs:.3f}) -- ({x0 + W},{hs:.3f});")
        s.append(rf"\node[text={'otGreenDark' if k == 0 else 'otNavy'},align=center] at ({x0 + W / 2},{hs / 2:.3f}) {{sport\\${sp}$}};")
        s.append(rf"\node[text=otMuted,align=center] at ({x0 + W / 2},{(hs + H) / 2:.3f}) {{pas de sport\\${ns}$}};")
        s.append(rf"\node[anchor=north,text=otInk,align=center] at ({x0 + W / 2},-0.08) {{{nom}\\${sp + ns}$ personnes}};")
    s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (2.63,-0.95) {« parmi les moins de $30$ ans » : on se place dans la colonne verte,\\$P_J(S) = \frac{120}{200} = 0{,}6$ ; la hauteur verte est $60\,\%$ de la colonne};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["n175_mosaique"] = mosaique()

# nouveau-2 : arbre du trajet (bus / vélo, à l’heure / en retard)
FIGURES["n175_arbre_bus"] = arbre_pondere([
    ("B", 0.7, [("H", 0.9, r"$0{,}7 \times 0{,}9 = 0{,}63$", True),
                (r"\overline{H}", 0.1, r"$0{,}07$", False)], True),
    (r"\overline{B}", 0.3, [("H", 0.8, r"$0{,}24$", False),
                            (r"\overline{H}", 0.2, r"$0{,}06$", False)], False),
], titre=r"$B$ : bus ; $H$ : à l’heure ; chemin vert : $B$ puis $H$")

# nouveau-3 : test de dépistage sur 10 000 personnes
FIGURES["n175_test_10000"] = arbre_pondere([
    ("M", 200, [("T", 190, r"$190$ vrais positifs", True), (r"\overline{T}", 10, r"$10$ faux négatifs", False)], False),
    (r"\overline{M}", 9800, [("T", 980, r"$980$ faux positifs", True), (r"\overline{T}", 8820, r"$8\,820$ vrais négatifs", False)], False),
], titre=r"en vert, les $190 + 980 = 1\,170$ tests positifs :\\seuls $190$ concernent des malades, $P_T(M) = \frac{190}{1\,170} \approx 0{,}16$")

# nouveau-4 : urne, deux tirages sans remise (3 rouges, 2 bleues)
FIGURES["n175_arbre_urne"] = arbre_pondere([
    ("R_1", _F(3, 5), [("R_2", _F(1, 2), r"$\frac{3}{5} \times \frac{1}{2} = \frac{3}{10}$", True),
                       ("B_2", _F(1, 2), r"$\frac{3}{5} \times \frac{1}{2} = \frac{3}{10}$", False)], True),
    ("B_1", _F(2, 5), [("R_2", _F(3, 4), r"$\frac{2}{5} \times \frac{3}{4} = \frac{3}{10}$", False),
                       ("B_2", _F(1, 4), r"$\frac{2}{5} \times \frac{1}{4} = \frac{1}{10}$", True)], True),
], titre=r"chemins verts : deux boules de la même couleur,\\$\frac{3}{10} + \frac{1}{10} = \frac{2}{5}$")

# 1998 Q1 : tableau des 24 sommes (remplace un tableau de 7 colonnes, trop large pour un téléphone)
FIGURES["e1998_sommes"] = grille(DE4, DE6, lambda a, b: a + b, set(), r"dé à $4$ faces : $a$", r"dé à $6$ faces : $b$")

# nouveau-5 (QCM) : deux lancers d’une pièce, issue (P ; P) en vert
FIGURES["n175_deux_pieces"] = arbre(pieces(2, verts={"PP"}), L=2.0, dy=0.85, ecarts={1: 0.25},
                                    titres=[r"1\textsuperscript{er} lancer", r"2\textsuperscript{e} lancer"])
