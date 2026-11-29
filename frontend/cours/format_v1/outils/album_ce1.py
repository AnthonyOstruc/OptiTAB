# -*- coding: utf-8 -*-
"""Dessins « album » communs aux petites classes (CE1 d’abord, réutilisables en CP et CE2).

Demande du propriétaire (23/11) : moins de texte, beaucoup plus d’images, propres, professionnelles, épurées, sans
chevauchement. Principes :
- un code couleur CONSTANT sur tout le niveau : centaines en orange, dizaines en bleu, unités en vert ;
- gros caractères (13 pt pour les mots, 24 pt pour les nombres) et figures étroites (≤ 8 cm) pour le téléphone ;
- les nombres sont écrits en texte (même police que les mots), jamais en mode mathématique ;
- matériel de numération à l’échelle : 1 plaque = 10 barres = 100 cubes.

Usage dans figures/figures.py d’un chapitre :
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
    from album_ce1 import *
    PREAMBULE_EXTRA = PREAMBULE_ALBUM
"""
import math

PREAMBULE_ALBUM = r"""
\colorlet{colC}{otOrange!92!black}
\definecolor{colD}{HTML}{2C6BC9}
\colorlet{colU}{otGreenDark}
\definecolor{colG}{HTML}{7A3FC0}
\tikzset{
  a/.style={font=\otRegular\fontsize{13}{15.5}\selectfont,text=otInk,inner sep=1.5pt,align=center},
  aG/.style={a,text=otMuted},
  aC/.style={a,text=colC!80!black},
  aD/.style={a,text=colD},
  aU/.style={a,text=colU},
  aR/.style={a,text=red!70!black},
  aV/.style={a,text=otGreenDark},
  aN/.style={a,text=otNavy},
  big/.style={font=\otRegular\fontsize{24}{27}\selectfont,text=otInk,inner sep=1pt},
  bigC/.style={big,text=colC!80!black},
  bigD/.style={big,text=colD},
  bigU/.style={big,text=colU},
  bigR/.style={big,text=red!70!black},
  moy/.style={font=\otRegular\fontsize{16}{19}\selectfont,text=otInk,inner sep=1pt},
  bigV/.style={big,text=otGreenDark},
  petit/.style={font=\otRegular\fontsize{10.5}{12.5}\selectfont,text=otMuted,inner sep=1pt,align=center},
  chip/.style={a,rounded corners=4pt,inner xsep=5pt,inner ysep=5pt,line width=0.8pt},
  chipC/.style={chip,fill=colC!14,draw=colC,text=colC!80!black},
  chipD/.style={chip,fill=colD!12,draw=colD,text=colD},
  chipU/.style={chip,fill=colU!14,draw=colU,text=colU},
  chipN/.style={chip,fill=otSky,draw=otNavy,text=otNavy},
  chipR/.style={chip,fill=red!7,draw=red!70!black,text=red!70!black},
  chipV/.style={chip,fill=otGreenDark!10,draw=otGreenDark,text=otGreenDark},
  aGr/.style={a,text=colG},
  moyG/.style={moy,text=colG},
  moyN/.style={moy,text=otNavy},
  trait/.style={a,text=otMuted,inner xsep=1.5pt},
  fl/.style={otNavy,line width=1.1pt,-{Stealth[length=2.6mm]}},
  flG/.style={otMuted,line width=0.9pt,-{Stealth[length=2.3mm]}},
}
"""

COUL = {"C": "colC", "D": "colD", "U": "colU"}
NOMS = {"C": ("centaine", "centaines"), "D": ("dizaine", "dizaines"), "U": ("unité", "unités")}


def t(x, y, texte, st="a", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def nb(n):
    """Nombre écrit à la française : 1 000 avec une espace fine."""
    s = f"{n:,}".replace(",", "\\,")
    return s


def tikz(corps, echelle=None):
    opt = f"[scale={echelle}]" if echelle else ""
    return f"\\begin{{tikzpicture}}{opt}\n" + corps + "\\end{tikzpicture}"


# ====================================================================== matériel de numération
S = 0.13      # côté d’un petit cube (cm)


def plaque(x, y, s=S, col="colC"):
    L = 10 * s
    o = f"\\fill[{col}!20] ({x:.3f},{y:.3f}) rectangle ({x + L:.3f},{y + L:.3f});\n"
    for i in range(1, 10):
        o += f"\\draw[{col}!55,line width=0.25pt] ({x + i * s:.3f},{y:.3f}) -- ({x + i * s:.3f},{y + L:.3f});\n"
        o += f"\\draw[{col}!55,line width=0.25pt] ({x:.3f},{y + i * s:.3f}) -- ({x + L:.3f},{y + i * s:.3f});\n"
    return o + f"\\draw[{col},line width=0.9pt] ({x:.3f},{y:.3f}) rectangle ({x + L:.3f},{y + L:.3f});\n"


def barre(x, y, s=S, col="colD"):
    L = 10 * s
    o = f"\\fill[{col}!18] ({x:.3f},{y:.3f}) rectangle ({x + s:.3f},{y + L:.3f});\n"
    for i in range(1, 10):
        o += f"\\draw[{col}!55,line width=0.25pt] ({x:.3f},{y + i * s:.3f}) -- ({x + s:.3f},{y + i * s:.3f});\n"
    return o + f"\\draw[{col},line width=0.9pt] ({x:.3f},{y:.3f}) rectangle ({x + s:.3f},{y + L:.3f});\n"


def cube(x, y, s=S, col="colU"):
    return f"\\filldraw[fill={col}!28,draw={col},line width=0.9pt] ({x:.3f},{y:.3f}) rectangle ({x + s:.3f},{y + s:.3f});\n"


def vide(x, y, w, h):
    return f"\\draw[otMuted!70,line width=0.8pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});\n"


def groupe_plaques(n, x, y, s=S, par_ligne=5, gap=0.18):
    L = 10 * s
    o = ""
    for k in range(n):
        i, j = k % par_ligne, k // par_ligne
        o += plaque(x + i * (L + gap), y - j * (L + gap), s)
    cols = min(n, par_ligne)
    return o, cols * L + (cols - 1) * gap


def groupe_barres(n, x, y, s=S, gap=0.1):
    o = "".join(barre(x + k * (s + gap), y, s) for k in range(n))
    return o, n * s + (n - 1) * gap if n else 0


def groupe_cubes(n, x, y, s=S, par_col=5, gap=0.07):
    """Cubes rangés en colonnes de 5, posés en bas (y = base)."""
    o = ""
    for k in range(n):
        i, j = k // par_col, k % par_col
        o += cube(x + i * (s + gap), y + j * (s + gap), s)
    ncol = math.ceil(n / par_col) if n else 0
    return o, ncol * s + (ncol - 1) * gap if n else 0


def collection(c, d, u, x=0.0, y=0.0, s=S, etiquettes=False, ecart=0.55, vides=True, nouveaux_d=0):
    """Plaques, barres, cubes de gauche à droite, posés sur la ligne y. Un rang vide (0) est montré en pointillé
    si vides=True. nouveaux_d : les dernières barres sont entourées (ajout). Renvoie (tikz, largeur)."""
    L = 10 * s
    o, xc = "", x
    morceaux = []
    larg_prec = None
    for rang, n in (("C", c), ("D", d), ("U", u)):
        if etiquettes and (n or vides):
            mot = NOMS[rang][0] if n <= 1 else NOMS[rang][1]
            lw = 0.27 * len(mot)
            if larg_prec is not None:
                w_est = 0.55 if n == 0 else {"C": min(n, 5) * 10 * s + (min(n, 5) - 1) * 0.18,
                                             "D": n * s + (n - 1) * 0.1, "U": math.ceil(n / 5) * (s + 0.07)}[rang]
                besoin = (larg_prec[1] + lw) / 2 + 0.45 - (larg_prec[0] + w_est) / 2
                xc += max(0.0, besoin - ecart)
        if n == 0:
            if vides:
                w = 0.55
                o += vide(xc, y, w, L)
                morceaux.append((rang, n, xc, w))
                if etiquettes:
                    larg_prec = (w, lw)
                xc += w + ecart
            continue
        if rang == "C":
            g, w = groupe_plaques(n, xc, y, s)
        elif rang == "D":
            g, w = groupe_barres(n, xc, y, s)
            if nouveaux_d:
                x0 = xc + (n - nouveaux_d) * (s + 0.1) - 0.07
                o += f"\\draw[otGreenDark,line width=1.1pt,rounded corners=3pt] ({x0:.3f},{y - 0.08:.3f}) rectangle ({xc + w + 0.07:.3f},{y + L + 0.08:.3f});\n"
        else:
            g, w = groupe_cubes(n, xc, y, s)
        o += g
        morceaux.append((rang, n, xc, w))
        if etiquettes:
            larg_prec = (w, lw)
        xc += w + ecart
    if etiquettes:
        for rang, n, x0, w in morceaux:
            mot = NOMS[rang][0] if n <= 1 else NOMS[rang][1]
            o += t(x0 + w / 2, y - 0.2, f"{n}\\\\{mot}", "a" + rang, "north")
    return o, xc - ecart - x


# ====================================================================== tableau des rangs
def tableau(x, y, chiffres, w=2.0, h=1.15, entete=True, surligne=(), couleur_chiffres=True, mots=True):
    """Tableau C | D | U ; chiffres = (c, d, u) en texte ("?" ou "" possibles). (x, y) = coin haut gauche."""
    o = ""
    rangs = ("C", "D", "U")
    hh = 0.55 if entete else 0
    for k, r in enumerate(rangs):
        x0 = x + k * w
        col = COUL[r]
        if entete:
            o += f"\\filldraw[fill={col}!18,draw={col},line width=0.8pt] ({x0:.3f},{y - hh:.3f}) rectangle ({x0 + w:.3f},{y:.3f});\n"
            o += t(x0 + w / 2, y - hh / 2, NOMS[r][1] if mots else r, "petit,text=" + col + "!80!black")
        lw = 2.0 if k in surligne else 0.8
        o += f"\\draw[{col},line width={lw}pt] ({x0:.3f},{y - hh - h:.3f}) rectangle ({x0 + w:.3f},{y - hh:.3f});\n"
        ch = chiffres[k]
        if ch == "?":
            o += t(x0 + w / 2, y - hh - h / 2, "?", "big,text=otMuted")
        elif ch != "":
            o += t(x0 + w / 2, y - hh - h / 2, ch, ("big" + r) if couleur_chiffres else "big")
    return o


def nombre_colore(x, y, n, ancre="center"):
    """Nombre de trois chiffres, chaque chiffre dans la couleur de son rang (texte)."""
    s = f"{n:03d}" if n < 1000 else str(n)
    if n >= 1000:
        return t(x, y, nb(n), "big", ancre)
    parts = list(s.lstrip("0")) if n >= 100 else list(s.lstrip("0") or "0")
    rangs = ("C", "D", "U")[-len(parts):]
    txt = "".join(f"\\textcolor{{{COUL[r]}!80!black}}{{{ch}}}" if r == "C" else f"\\textcolor{{{COUL[r]}}}{{{ch}}}" for r, ch in zip(rangs, parts))
    return t(x, y, txt, "big", ancre)


# ====================================================================== mots des nombres
def mots(morceaux, x=0.0, y=0.0, nom="m"):
    """morceaux = [("trois-cent", "C"), ("soixante", "D"), ("huit", "U")] : étiquettes colorées reliées par des traits
    d’union, la première commence en (x, y) (ancre west)."""
    o = ""
    for k, (m, r) in enumerate(morceaux):
        st = "chip" + (r if r in "CDU" else "N")
        if k == 0:
            o += f"\\node[{st},anchor=west] ({nom}{k}) at ({x:.3f},{y:.3f}) {{{m}}};\n"
        else:
            o += f"\\node[trait,right=0pt of {nom}{k - 1}] ({nom}t{k}) {{-}};\n"
            o += f"\\node[{st},right=0pt of {nom}t{k}] ({nom}{k}) {{{m}}};\n"
    return o


# ====================================================================== cartes, bulles, bandes
def carte(x, y, texte, w=1.9, h=1.1, col="otNavy", st="big", fond=10, tirets=False, epais=0.9):
    d = ",dash pattern=on 3pt off 2pt" if tirets else ""
    o = f"\\filldraw[fill={col}!{fond},draw={col},line width={epais}pt,rounded corners=5pt{d}] ({x - w / 2:.3f},{y - h / 2:.3f}) rectangle ({x + w / 2:.3f},{y + h / 2:.3f});\n"
    return o + (t(x, y, texte, st) if texte != "" else "")


def bulle(x, y, texte, w=3.4, h=0.95, col="otNavy"):
    o = f"\\filldraw[fill={col}!8,draw={col},line width=0.9pt,rounded corners=8pt] ({x - w / 2:.3f},{y - h / 2:.3f}) rectangle ({x + w / 2:.3f},{y + h / 2:.3f});\n"
    o += f"\\filldraw[fill={col}!8,draw={col},line width=0.9pt,line join=round] ({x - w / 2 + 0.35:.3f},{y - h / 2 + 0.02:.3f}) -- ({x - w / 2 + 0.25:.3f},{y - h / 2 - 0.32:.3f}) -- ({x - w / 2 + 0.75:.3f},{y - h / 2 + 0.02:.3f});\n"
    o += f"\\fill[{col}!8] ({x - w / 2 + 0.3:.3f},{y - h / 2 + 0.03:.3f}) rectangle ({x - w / 2 + 0.8:.3f},{y - h / 2 + 0.09:.3f});\n"
    return o + t(x, y, texte, "a")


def bande(nombres, x=0.0, y=0.0, w=1.65, h=0.95, ecart=0.15, sauts=None, trouves=(), surligne=(), police="moy"):
    """Cases d’une suite : un élément "?" = case vide en pointillé. sauts = texte des flèches (« +1 », « +100 »)
    tracées au-dessus entre deux cases voisines. trouves = indices des cases complétées (en vert)."""
    o = ""
    for k, v in enumerate(nombres):
        cx = x + k * (w + ecart) + w / 2
        if v == "?":
            o += carte(cx, y, "?", w, h, "otMuted", police + ",text=otMuted", fond=4, tirets=True)
        elif k in trouves:
            o += carte(cx, y, v, w, h, "otGreenDark", police + ",text=otGreenDark", fond=12, epais=1.3)
        elif k in surligne:
            o += carte(cx, y, v, w, h, "colC", police + ",text=colC!80!black", fond=14, epais=1.3)
        else:
            o += carte(cx, y, v, w, h, "otNavy", police + ",text=otNavy", fond=7)
        if sauts and k < len(nombres) - 1:
            x1, x2 = cx + 0.12, cx + w + ecart - 0.12
            o += f"\\draw[flG] ({x1:.3f},{y + h / 2 + 0.06:.3f}) to[bend left=55] ({x2:.3f},{y + h / 2 + 0.06:.3f});\n"
            o += t((x1 + x2) / 2, y + h / 2 + 0.14 + 0.25 * (x2 - x1), sauts, "a,text=otNavy", "south")
    return o


def coche(x, y, k=1.0, col="otGreenDark"):
    return f"\\draw[{col},line width={2.2 * k:.1f}pt,line cap=round,line join=round] ({x - 0.2 * k:.3f},{y:.3f}) -- ({x - 0.05 * k:.3f},{y - 0.15 * k:.3f}) -- ({x + 0.22 * k:.3f},{y + 0.18 * k:.3f});\n"


def croix(x, y, k=1.0, col="red!70!black"):
    d = 0.16 * k
    return f"\\draw[{col},line width={2.2 * k:.1f}pt,line cap=round] ({x - d:.3f},{y - d:.3f}) -- ({x + d:.3f},{y + d:.3f}) ({x - d:.3f},{y + d:.3f}) -- ({x + d:.3f},{y - d:.3f});\n"


def faux_vrai(faux, vrai, x=0.0, y=0.0, w=2.6, h=1.25, ecart=1.1, legende_f="", legende_v=""):
    """Deux cartes : à gauche l’erreur (rouge, croix), à droite la bonne réponse (vert, coche)."""
    xf, xv = x + w / 2, x + w + ecart + w / 2
    o = carte(xf, y, faux, w, h, "red!70!black", "bigR", fond=7)
    o += carte(xv, y, vrai, w, h, "otGreenDark", "bigV", fond=10, epais=1.3)
    o += croix(xf, y + h / 2 + 0.42, 0.9) + coche(xv, y + h / 2 + 0.42, 0.9)
    if legende_f:
        o += t(xf, y - h / 2 - 0.15, legende_f, "petit,text=red!70!black", "north")
    if legende_v:
        o += t(xv, y - h / 2 - 0.15, legende_v, "petit,text=otGreenDark", "north")
    return o


def egal(x, y, texte="=", st="big,text=otMuted"):
    return t(x, y, texte, st)


def fleche(x1, y1, x2, y2, st="fl"):
    return f"\\draw[{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


# ====================================================================== compteurs et échanges (chapitres « décomposer et échanger »)
def icone(rang, x, y, k=0.07):
    """Petite pièce posée avec son coin bas gauche en (x, y)."""
    if rang == "C":
        return plaque(x, y, k)
    if rang == "D":
        return barre(x, y, k)
    return cube(x, y, 2 * k)


def compteur(x, y, rang, n, w=2.1, h=1.45, mot=True, alerte=False):
    """Carte centrée en (x, y) : une pièce et le nombre de pièces ; le nom du rang dessous."""
    col = COUL[rang]
    bord = "red!70!black" if alerte else col
    o = (f"\\filldraw[fill={col}!8,draw={bord},line width={1.6 if alerte else 0.9}pt,rounded corners=5pt] "
         f"({x - w / 2:.3f},{y - h / 2:.3f}) rectangle ({x + w / 2:.3f},{y + h / 2:.3f});\n")
    ix = x - w / 2 + 0.25
    o += icone(rang, ix, y - 0.35 if rang != "U" else y - 0.14)
    o += t(x + 0.35, y, str(n), "big" + rang)
    if mot:
        o += t(x, y - h / 2 - 0.12, NOMS[rang][0] if n <= 1 else NOMS[rang][1],
               "petit,text=" + col + ("!80!black" if rang == "C" else ""), "north")
    return o


def rangement(c, d, u, x=0.0, y=0.0, ecart=2.4, alerte=(), mots=True):
    """Trois compteurs côte à côte (centaines, dizaines, unités) ; alerte = rangs à 10 ou plus (bord rouge)."""
    o = ""
    for k, (r, n) in enumerate((("C", c), ("D", d), ("U", u))):
        o += compteur(x + k * ecart, y, r, n, alerte=(r in alerte), mot=mots)
    return o


def echange10(petit, x=0.0, y=0.0, sens="=", texte=True):
    """10 pièces d’un rang = 1 pièce du rang au-dessus. petit = "U" ou "D"."""
    grand = "D" if petit == "U" else "C"
    o = ""
    if petit == "U":
        o += "".join(cube(x + k * 0.19, y + 0.58, S) for k in range(10))
    else:
        o += "".join(barre(x + k * 0.19, y, S) for k in range(10))
    xe = x + 10 * 0.19 + 0.35
    o += t(xe, 0.65 + y, sens, "big,text=otMuted")
    xg = xe + 0.45
    o += barre(xg, y) if grand == "D" else plaque(xg, y)
    if texte:
        larg = S if grand == "D" else 10 * S
        o += t(x + 0.95, y - 0.2, "10 " + NOMS[petit][1], "a" + petit, "north")
        o += t(xg + larg + 0.25, y + 0.65, "1 " + NOMS[grand][0], "a" + grand, "west")
    return o


# ====================================================================== lignes graduées et comparaisons
def ligne(debut, fin, pas, x0=0.0, y0=0.0, unite=0.75, etiquettes=None, inconnues=(), points=None, sauts=None,
          trouves=(), etiq_pas=None, pastilles=None):
    """Ligne graduée régulière de debut à fin (pas = écart entre deux traits), unite = cm entre deux traits.
    etiquettes : valeurs écrites sous les traits (par défaut : toutes) ; inconnues : valeurs remplacées par une case « ? » ;
    trouves : valeurs écrites en vert dans une case (réponse) ; points : {valeur: "A"} lettres posées au-dessus du trait ;
    sauts : liste de (valeur départ, valeur arrivée, texte) dessinés en arc au-dessus ; pastilles : {valeur: couleur}."""
    n = round((fin - debut) / pas)
    L = n * unite
    o = f"\\draw[otInk!80,line width=1.0pt,-{{Stealth[length=2.4mm]}}] ({x0 - 0.2:.3f},{y0:.3f}) -- ({x0 + L + 0.45:.3f},{y0:.3f});\n"
    vals = [debut + k * pas for k in range(n + 1)]
    if etiquettes is None:
        etiquettes = vals
    for k, v in enumerate(vals):
        x = x0 + k * unite
        o += f"\\draw[otInk!80,line width=1.0pt] ({x:.3f},{y0 - 0.14:.3f}) -- ({x:.3f},{y0 + 0.14:.3f});\n"
        if v in inconnues:
            o += carte(x, y0 - 0.62, "?", 0.95, 0.55, "otMuted", "a,text=otMuted", fond=4, tirets=True)
        elif v in trouves:
            o += carte(x, y0 - 0.62, nb(v), 0.05 + 0.24 * len(str(v)) + 0.3, 0.55, "otGreenDark", "a,text=otGreenDark", fond=12, epais=1.2)
        elif v in etiquettes:
            o += t(x, y0 - 0.25, nb(v), "a", "north")
    if pastilles:
        for v, col in pastilles.items():
            k = round((v - debut) / pas)
            o += f"\\fill[{col}] ({x0 + k * unite:.3f},{y0:.3f}) circle (0.1);\n"
    if points:
        for v, nom in points.items():
            k = (v - debut) / pas
            x = x0 + k * unite
            o += f"\\fill[colC] ({x:.3f},{y0:.3f}) circle (0.1);\n" + t(x, y0 + 0.22, nom, "a,text=colC!80!black", "south")
    if sauts:
        for v1, v2, txt in sauts:
            xa, xb = x0 + (v1 - debut) / pas * unite, x0 + (v2 - debut) / pas * unite
            haut = 0.12 + 0.27 * abs(xb - xa)
            o += f"\\draw[flG] ({xa:.3f},{y0 + 0.2:.3f}) to[out=60,in=120] ({xb:.3f},{y0 + 0.2:.3f});\n"
            o += t((xa + xb) / 2, y0 + 0.2 + haut, txt, "a,text=otNavy", "south")
    return o


def compare(a, signe, b, x=0.0, y=0.0, w=2.1, h=1.15, juste=None):
    """Deux cartes et le signe entre elles ; juste=True/False ajoute une coche ou une croix au-dessus du signe."""
    o = carte(x + w / 2, y, a, w, h, "otNavy", "moy,text=otNavy", 7)
    o += carte(x + w + 0.9 + w / 2, y, b, w, h, "otNavy", "moy,text=otNavy", 7)
    sig = {"<": "$<$", ">": "$>$", "=": "$=$", "?": "?"}[signe]
    o += t(x + w + 0.45, y, sig, "big,text=colC!80!black" if signe != "?" else "big,text=otMuted")
    if juste is True:
        o += coche(x + w + 0.45, y + h / 2 + 0.35, 0.8)
    elif juste is False:
        o += croix(x + w + 0.45, y + h / 2 + 0.35, 0.8)
    return o


# ====================================================================== motifs, rangs et files
FORME = {"A": "colC", "B": "colD", "C": "colU"}


def jeton(x, y, lettre, r=0.32, pale=False):
    """A : disque orange, B : carré bleu, C : triangle vert ; la lettre au centre."""
    col = FORME.get(lettre, "otNavy")
    f = 8 if pale else 22
    if lettre == "A":
        o = f"\\filldraw[fill={col}!{f},draw={col},line width=1.0pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    elif lettre == "B":
        o = f"\\filldraw[fill={col}!{f},draw={col},line width=1.0pt,rounded corners=2pt] ({x - r * 0.9:.3f},{y - r * 0.9:.3f}) rectangle ({x + r * 0.9:.3f},{y + r * 0.9:.3f});\n"
    else:
        o = (f"\\filldraw[fill={col}!{f},draw={col},line width=1.0pt,line join=round] ({x - r:.3f},{y - r * 0.8:.3f}) -- "
             f"({x + r:.3f},{y - r * 0.8:.3f}) -- ({x:.3f},{y + r:.3f}) -- cycle;\n")
    st = "petit,text=" + col + ("!80!black" if col == "colC" else "")
    return o + t(x, y - (0.12 if lettre == "C" else 0), lettre, st)


def frise(lettres, x=0.0, y=0.0, pas=0.82, numeros=None, surligne=(), groupes=0, vides=(), pale=(), r=0.32):
    """Suite de jetons ; numeros = premier rang à écrire dessous (None : pas de numéro) ; surligne = indices entourés ;
    groupes = taille du motif (accolades au-dessus) ; vides = indices remplacés par « ? »."""
    o = ""
    for k, l in enumerate(lettres):
        cx = x + k * pas
        if k in vides:
            o += carte(cx, y, "?", 0.64, 0.64, "otMuted", "a,text=otMuted", fond=4, tirets=True)
        elif l == "…":
            o += t(cx, y, "…", "big,text=otMuted")
        else:
            o += jeton(cx, y, l, r=r, pale=(k in pale))
        if k in surligne:
            o += f"\\draw[red!70!black,line width=1.4pt] ({cx:.3f},{y:.3f}) circle (0.46);\n"
        if numeros is not None and l != "…":
            o += t(cx, y - 0.5, str(numeros + k), "petit", "north")
    if groupes:
        n = len(lettres) // groupes
        for g in range(n):
            x1 = x + g * groupes * pas - 0.3
            x2 = x + (g * groupes + groupes - 1) * pas + 0.3
            o += f"\\draw[otMuted,line width=0.8pt,decorate,decoration={{brace,amplitude=4pt}}] ({x1:.3f},{y + 0.5:.3f}) -- ({x2:.3f},{y + 0.5:.3f});\n"
    return o


def bonhomme(x, y, col="otNavy", k=1.0, epais=0.9):
    """Personnage stylisé (tête et corps arrondi), pieds en (x, y)."""
    o = f"\\filldraw[fill={col}!18,draw={col},line width={epais}pt] ({x:.3f},{y + 0.78 * k:.3f}) circle ({0.17 * k:.3f});\n"
    o += (f"\\filldraw[fill={col}!18,draw={col},line width={epais}pt,rounded corners={4 * k:.1f}pt] "
          f"({x - 0.22 * k:.3f},{y:.3f}) rectangle ({x + 0.22 * k:.3f},{y + 0.56 * k:.3f});\n")
    return o


def file_personnes(n_avant, n_apres, rang=None, x=0.0, y=0.0, pas=0.62, max_cote=4, legendes=True, sens=True,
                   cotes=("devant", "derriere")):
    """Une file vue de côté : la tête de file à gauche. On dessine au plus max_cote personnes de chaque côté de « toi »
    (sinon « … »). rang = rang de « toi » écrit dessous ; legendes : accolades « devant » / « derrière »."""
    o = ""
    xc = x
    vus_avant = min(n_avant, max_cote)
    if n_avant > max_cote:
        o += bonhomme(xc, y) + t(xc, y - 0.2, "1\\textsuperscript{er}", "petit", "north")
        xc += pas
        o += t(xc, y + 0.45, "…", "big,text=otMuted")
        xc += pas
        vus_avant = max_cote - 1
    x_dev0 = x
    for k in range(vus_avant):
        o += bonhomme(xc, y)
        xc += pas
    x_dev1 = xc - pas
    xt = xc
    o += bonhomme(xt, y, "colC", 1.15, 1.3) + t(xt, y + 1.25, "toi", "aC", "south")
    if rang:
        o += t(xt, y - 0.2, rang, "a,text=colC!80!black", "north")
    xc += pas
    x_der0 = xc
    vus_apres = min(n_apres, max_cote)
    for k in range(vus_apres if n_apres <= max_cote else max_cote - 1):
        o += bonhomme(xc, y)
        xc += pas
    if n_apres > max_cote:
        o += t(xc, y + 0.45, "…", "big,text=otMuted")
        xc += pas
        o += bonhomme(xc, y)
        xc += pas
    x_der1 = xc - pas
    if sens:
        o += f"\\draw[flG] ({x - 0.3:.3f},{y + 1.75:.3f}) -- ({x - 0.3 + 1.2:.3f},{y + 1.75:.3f});\n"
        o += t(x - 0.3, y + 1.95, "tête de la file", "petit", "south west")
    if legendes and n_avant and "devant" in cotes:
        o += (f"\\draw[otNavy,line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] ({x_dev0 - 0.25:.3f},{y - 0.75:.3f}) -- ({x_dev1 + 0.25:.3f},{y - 0.75:.3f});\n"
              + t((x_dev0 + x_dev1) / 2, y - 1.05, f"{n_avant} devant", "aN", "north"))
    if legendes and n_apres and "derriere" in cotes:
        o += (f"\\draw[otGreenDark,line width=0.9pt,decorate,decoration={{brace,mirror,amplitude=5pt}}] ({x_der0 - 0.25:.3f},{y - 0.75:.3f}) -- ({x_der1 + 0.25:.3f},{y - 0.75:.3f});\n"
              + t((x_der0 + x_der1) / 2, y - 1.05, f"{n_apres} derrière", "aV", "north"))
    return o


# ====================================================================== droite vide et sauts (calcul mental)
def droite_sauts(valeurs, sauts, largeur=7.0, y=0.0, vmin=None, vmax=None, montrer=None, cachees=(), vertes=(), mini=1.3):
    """Droite sans graduation régulière. valeurs : nombres placés (proportionnellement) ; sauts : (de, à, texte) —
    au-dessus si à > de (on ajoute), en dessous si à < de (on retire). cachees : valeurs remplacées par « ? » ;
    vertes : valeurs écrites en vert (le résultat). mini : écart minimal (cm) entre deux points voisins."""
    vs = sorted(set(valeurs))
    a = vmin if vmin is not None else vs[0]
    b = vmax if vmax is not None else vs[-1]
    k = largeur / (b - a) if b > a else 1
    pos = {}
    xprec = None
    for v in vs:
        x = (v - a) * k
        if xprec is not None and x - xprec < mini:
            x = xprec + mini
        pos[v] = x
        xprec = x
    L = max(pos.values())
    o = f"\\draw[otInk!80,line width=1.0pt] (-0.4,{y:.3f}) -- ({L + 0.4:.3f},{y:.3f});\n"
    for v in vs:
        x = pos[v]
        o += f"\\draw[otInk!80,line width=1.0pt] ({x:.3f},{y - 0.12:.3f}) -- ({x:.3f},{y + 0.12:.3f});\n"
        if montrer is None or v in montrer:
            if v in cachees:
                o += carte(x, y - 0.6, "?", 0.95, 0.55, "otMuted", "a,text=otMuted", fond=4, tirets=True)
            elif v in vertes:
                o += carte(x, y - 0.6, nb(v), 0.65 + 0.27 * len(str(v)), 0.55, "otGreenDark", "a,text=otGreenDark", fond=12, epais=1.2)
            else:
                o += t(x, y - 0.25, nb(v), "a", "north")
    for de, a_, txt in sauts:
        x1, x2 = pos[de], pos[a_]
        h = 0.25 + 0.16 * abs(x2 - x1)
        if a_ >= de:
            o += f"\\draw[fl,draw=otNavy] ({x1:.3f},{y + 0.18:.3f}) .. controls ({x1:.3f},{y + 0.18 + h:.3f}) and ({x2:.3f},{y + 0.18 + h:.3f}) .. ({x2:.3f},{y + 0.18:.3f});\n"
            o += t((x1 + x2) / 2, y + 0.18 + 0.75 * h + 0.12, txt, "a,text=otNavy", "south")
        else:
            yb = y - 1.0
            o += f"\\draw[fl,draw=red!70!black] ({x1:.3f},{yb:.3f}) .. controls ({x1:.3f},{yb - h:.3f}) and ({x2:.3f},{yb - h:.3f}) .. ({x2:.3f},{yb:.3f});\n"
            o += t((x1 + x2) / 2, yb - 0.75 * h - 0.12, txt, "a,text=red!70!black", "north")
    return o


# ====================================================================== opérations posées (addition, soustraction)
def addition_posee(ops, x=0.0, y=0.0, w=0.95, h=0.78, montre=None, colonne=None, vide=False, decale=None, signe="+",
                   resultat=None, retenues=None, ncol=None, entetes=True):
    """Addition posée dans une grille : colonnes colorées (U vert, D bleu, C orange), retenues dans de petits ronds rouges,
    résultat en vert. montre = nombre de colonnes déjà calculées depuis la droite (None : toutes) ; colonne = indice
    (0 = unités) de la colonne entourée ; vide = grille sans chiffres (pour poser soi-même) ; decale = (indice de l’opérande,
    décalage vers la gauche) pour montrer une erreur d’alignement ; resultat / retenues : imposés (sinon calculés).
    (x, y) = coin haut gauche de la grille."""
    total = sum(ops) if resultat is None else resultat
    if ncol is None:
        ncol = max(3, len(str(total)), max(len(str(v)) for v in ops))
    if montre is None:
        montre = ncol
    # retenues calculées colonne par colonne
    if retenues is None:
        retenues = {}
        r = 0
        for k in range(ncol):
            s = r + sum((v // 10 ** k) % 10 for v in ops)
            r = s // 10
            if r and k + 1 < ncol:
                retenues[k + 1] = r
    rangs = {0: "U", 1: "D", 2: "C"}
    yh = y            # ligne des en-têtes
    yr = y - 0.62     # ligne des retenues
    y0 = y - 1.1      # haut de la première opérande
    nl = len(ops)
    ybas = y0 - nl * h - 0.12 - h
    o = ""
    for k in range(ncol):
        cx = x + (ncol - 1 - k) * w
        col = COUL.get(rangs.get(k, ""), "otMuted")
        o += f"\\fill[{col}!9] ({cx:.3f},{ybas:.3f}) rectangle ({cx + w:.3f},{yr + 0.32:.3f});\n"
        if entetes and k in rangs:
            o += t(cx + w / 2, yh, rangs[k], "a,text=" + col + ("!80!black" if k == 2 else ""))
    # opérandes
    for i, v in enumerate(ops):
        s = str(v)
        dec = decale[1] if decale and decale[0] == i else 0
        yy = y0 - i * h - h / 2
        if not vide:
            for j, ch in enumerate(reversed(s)):
                k = j + dec
                cx = x + (ncol - 1 - k) * w + w / 2
                st = "moy,text=red!70!black" if dec else "moy"
                o += t(cx, yy, ch, st)
        if i == nl - 1:
            o += t(x - 0.35, yy, signe, "moy,text=otMuted")
    yl = y0 - nl * h - 0.06
    o += f"\\draw[otInk,line width=1.3pt] ({x - 0.6:.3f},{yl:.3f}) -- ({x + ncol * w:.3f},{yl:.3f});\n"
    # résultat
    ys = yl - 0.06 - h / 2
    st_tot = str(total)
    if not vide:
        for j, ch in enumerate(reversed(st_tot)):
            if j < montre:
                cx = x + (ncol - 1 - j) * w + w / 2
                o += t(cx, ys, ch, "moy,text=otGreenDark")
        for k, r in retenues.items():
            if k <= montre:
                cx = x + (ncol - 1 - k) * w + w / 2
                o += f"\\filldraw[fill=red!8,draw=red!70!black,line width=0.8pt] ({cx:.3f},{yr:.3f}) circle (0.2);\n"
                o += t(cx, yr, str(r), "petit,text=red!70!black")
    if colonne is not None:
        cx = x + (ncol - 1 - colonne) * w
        o += f"\\draw[otNavy,line width=1.6pt,rounded corners=4pt] ({cx + 0.04:.3f},{ybas + 0.02:.3f}) rectangle ({cx + w - 0.04:.3f},{yr + 0.3:.3f});\n"
    return o


def etapes_soustraction(a, b, montre=None):
    """Simule la soustraction posée par échanges (cassage). Renvoie (nouveaux, resultat, ncol) : nouveaux = {colonne: valeur
    du haut après échange} pour les colonnes modifiées pendant les étapes déjà faites ; resultat = chiffres calculés."""
    ncol = max(3, len(str(a)))
    if montre is None:
        montre = ncol
    cur = [(a // 10 ** k) % 10 for k in range(ncol)]
    bas = [(b // 10 ** k) % 10 for k in range(ncol)]
    change, res = set(), []
    for k in range(min(montre, ncol)):
        if cur[k] < bas[k]:
            j = k + 1
            while cur[j] == 0:
                j += 1
            cur[j] -= 1
            change.add(j)
            for i in range(j - 1, k, -1):
                cur[i] = 9
                change.add(i)
            cur[k] += 10
            change.add(k)
        res.append(cur[k] - bas[k])
    return {c: cur[c] for c in change}, res, ncol


def chiffre_barre(ch):
    """Chiffre barré d’un trait rouge en biais ; le trait fait partie du texte (le détecteur de chevauchements l’ignore)."""
    return (r"\ooalign{" + ch + r"\cr\hidewidth\textcolor{red!70!black}{\rotatebox[origin=c]{-35}{\rule[-0.12em]{0.075em}{1.0em}}}"
            r"\hidewidth\cr}")


def soustraction_posee(a, b, x=0.0, y=0.0, w=0.95, h=0.78, montre=None, colonne=None, vide=False):
    """Soustraction posée par échanges : chiffre du haut barré, nouvelle valeur écrite au-dessus en rouge, résultat en vert."""
    nouveaux, res, ncol = etapes_soustraction(a, b, montre)
    rangs = {0: "U", 1: "D", 2: "C"}
    yr, y0 = y - 0.62, y - 1.1
    ybas = y0 - 2 * h - 0.12 - h
    o = ""
    for k in range(ncol):
        cx = x + (ncol - 1 - k) * w
        col = COUL.get(rangs.get(k, ""), "otMuted")
        o += f"\\fill[{col}!9] ({cx:.3f},{ybas:.3f}) rectangle ({cx + w:.3f},{yr + 0.32:.3f});\n"
        if k in rangs:
            o += t(cx + w / 2, y, rangs[k], "a,text=" + col + ("!80!black" if k == 2 else ""))
    for i, v in enumerate((a, b)):
        yy = y0 - i * h - h / 2
        if not vide:
            for k, ch in enumerate(reversed(str(v))):
                cx = x + (ncol - 1 - k) * w + w / 2
                if i == 0 and k in nouveaux:
                    o += t(cx, yy, chiffre_barre(ch), "moy")
                    o += t(cx, yr, str(nouveaux[k]), "a,text=red!70!black")
                else:
                    o += t(cx, yy, ch, "moy")
        if i == 1:
            o += t(x - 0.35, yy, "−", "moy,text=otMuted")
    yl = y0 - 2 * h - 0.06
    o += f"\\draw[otInk,line width=1.3pt] ({x - 0.6:.3f},{yl:.3f}) -- ({x + ncol * w:.3f},{yl:.3f});\n"
    ys = yl - 0.06 - h / 2
    long_res = len(str(a - b))
    if not vide:
        for k, r in enumerate(res):
            if k < long_res:
                cx = x + (ncol - 1 - k) * w + w / 2
                o += t(cx, ys, str(r), "moy,text=otGreenDark")
    if colonne is not None:
        cx = x + (ncol - 1 - colonne) * w
        o += f"\\draw[otNavy,line width=1.6pt,rounded corners=4pt] ({cx + 0.04:.3f},{ybas + 0.02:.3f}) rectangle ({cx + w - 0.04:.3f},{yr + 0.3:.3f});\n"
    return o


# ====================================================================== multiplication et paires (chapitre 378)
# Code couleur : le NOMBRE DE GROUPES en violet (colG), la TAILLE d’un groupe en bleu nuit, le résultat en vert.
# Un groupe ajouté est vert ; un groupe retiré est en pointillé gris.
def objet(x, y, motif="point", etat="", r=0.13):
    """Un objet centré en (x, y). motif : point, cube, anneau (bracelet). etat : "", "neuf" (vert), "pale" (retiré)."""
    if etat == "pale":
        d = "otMuted!70,line width=0.8pt,dash pattern=on 1.6pt off 1.2pt"
        if motif == "cube":
            return f"\\draw[{d},rounded corners=1pt] ({x - r:.3f},{y - r:.3f}) rectangle ({x + r:.3f},{y + r:.3f});\n"
        return f"\\draw[{d}] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    col = "otGreenDark" if etat == "neuf" else "otNavy"
    if motif == "cube":
        return f"\\filldraw[fill={col}!35,draw={col},line width=0.9pt,rounded corners=1pt] ({x - r:.3f},{y - r:.3f}) rectangle ({x + r:.3f},{y + r:.3f});\n"
    if motif == "anneau":
        return f"\\draw[{col},line width=2.2pt] ({x:.3f},{y:.3f}) circle ({r * 0.85:.3f});\n"
    return f"\\filldraw[fill={col}!45,draw={col},line width=0.8pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"


def ecriture(a, b, res=None, x=0.0, y=0.0, st="big", ancre="center", inconnu=None, vert=None):
    """« a × b = res » : a (nombre de groupes) en violet, b (taille d’un groupe) en bleu nuit, res en vert.
    inconnu = "a", "b" ou "res" : remplacé par « ? » gris. vert = "a" ou "b" : ce facteur (la réponse) écrit en vert."""
    def part(v, nom, col):
        if inconnu == nom:
            return "\\textcolor{otMuted}{?}"
        return f"\\textcolor{{{'otGreenDark' if vert == nom else col}}}{{{v}}}"
    txt = part(a, "a", "colG") + " × " + part(b, "b", "otNavy")
    if res is not None:
        txt += " = " + part(res, "res", "otGreenDark")
    return t(x, y, txt, st, ancre)


def bande_groupe(x1, y1, x2, y2, etat=""):
    """Bande arrondie qui entoure un groupe (violet ; vert si ajouté ; pointillé gris si retiré)."""
    if etat == "pale":
        st = "draw=otMuted!70,line width=0.8pt,dash pattern=on 3pt off 2pt"
    elif etat == "neuf":
        st = "fill=otGreenDark!9,draw=otGreenDark,line width=1.0pt"
    else:
        st = "fill=colG!8,draw=colG!75,line width=0.8pt"
    return f"\\path[{st},rounded corners=5pt] ({x1:.3f},{y1:.3f}) rectangle ({x2:.3f},{y2:.3f});\n"


def cote(x1, y1, x2, y2, texte, st, cote_texte):
    """Trait de mesure (avec petits bouts) de (x1, y1) à (x2, y2) ; texte posé du côté cote_texte (north, south, east, west)."""
    o = f"\\draw[otMuted,line width=0.7pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    if y1 == y2:
        o += "".join(f"\\draw[otMuted,line width=0.7pt] ({xx:.3f},{y1 - 0.08:.3f}) -- ({xx:.3f},{y1 + 0.08:.3f});\n" for xx in (x1, x2))
    else:
        o += "".join(f"\\draw[otMuted,line width=0.7pt] ({x1 - 0.08:.3f},{yy:.3f}) -- ({x1 + 0.08:.3f},{yy:.3f});\n" for yy in (y1, y2))
    ancre = {"north": "south", "south": "north", "east": "west", "west": "east"}[cote_texte]
    dx = {"east": 0.12, "west": -0.12}.get(cote_texte, 0)
    dy = {"north": 0.08, "south": -0.08}.get(cote_texte, 0)
    return o + t((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, texte, st, ancre)


def rectangle_points(lignes, colonnes, x=0.0, y=0.0, pas=0.46, r=0.13, par="lignes", ajout=0, retire=0, cotes=True,
                     numeros=False, motif="point"):
    """Objets en `lignes` lignes et `colonnes` colonnes ; (x, y) = centre de l’objet en haut à gauche.
    par = "lignes" ou "colonnes" : chaque groupe est entouré ; None : rien d’entouré.
    ajout : groupes ajoutés (verts) après les autres ; retire : les derniers groupes passent en pointillé.
    cotes : nombre de groupes (violet) et taille d’un groupe (bleu nuit) écrits sur les côtés ;
    numeros : chaque groupe est numéroté (violet) à la place de la cote du nombre de groupes."""
    R = lignes + (ajout if par == "lignes" else 0)
    C = colonnes + (ajout if par == "colonnes" else 0)
    n_g = lignes if par == "lignes" else colonnes
    h = pas / 2 - 0.05

    def etat(g):
        if par is None:
            return ""
        return "neuf" if g >= n_g else ("pale" if g >= n_g - retire else "")

    o = ""
    if par == "lignes":
        for i in range(R):
            o += bande_groupe(x - h, y - i * pas - h, x + (C - 1) * pas + h, y - i * pas + h, etat(i))
    elif par == "colonnes":
        for j in range(C):
            o += bande_groupe(x + j * pas - h, y - (R - 1) * pas - h, x + j * pas + h, y + h, etat(j))
    for i in range(R):
        for j in range(C):
            g = i if par == "lignes" else j
            o += objet(x + j * pas, y - i * pas, motif, etat(g) if par else "", r)
    xg, xd, yh, yb = x - pas / 2, x + (C - 1) * pas + pas / 2, y + pas / 2, y - (R - 1) * pas - pas / 2
    actifs = R - retire if par == "lignes" else C - retire
    if par == "lignes":
        if numeros:
            o += "".join(t(xg - 0.12, y - i * pas, str(i + 1), "aGr" if i < actifs else "aG", "east") for i in range(R))
        elif cotes:
            o += cote(xg - 0.14, y - (actifs - 1) * pas - h, xg - 0.14, yh - 0.05, str(actifs), "moyG", "west")
        if cotes or numeros:
            o += cote(xg + 0.05, yh + 0.14, xd - 0.05, yh + 0.14, str(C), "moyN", "north")
    elif par == "colonnes":
        if numeros:
            o += "".join(t(x + j * pas, yh + 0.08, str(j + 1), "aGr" if j < actifs else "aG", "south") for j in range(C))
        elif cotes:
            o += cote(xg + 0.05, yh + 0.14, x + (actifs - 1) * pas + h, yh + 0.14, str(actifs), "moyG", "north")
        if cotes or numeros:
            o += cote(xg - 0.14, yb + 0.05, xg - 0.14, yh - 0.05, str(R), "moyN", "west")
    return o


def sac(cx, cy, n, w, h, etat="", motif="point", pas=0.4, r=0.13, vide=False):
    """Un groupe (sac) centré en (cx, cy) : n objets sur 1 rangée (n ≤ 4) ou 2 rangées."""
    if etat == "pale":
        st = "draw=otMuted!70,line width=0.9pt,dash pattern=on 3pt off 2pt"
    elif etat == "neuf":
        st = "fill=otGreenDark!8,draw=otGreenDark,line width=1.2pt"
    elif vide:
        st = "fill=colG!4,draw=colG!75,line width=0.9pt,dash pattern=on 3pt off 2pt"
    else:
        st = "fill=colG!6,draw=colG,line width=1.0pt"
    o = f"\\path[{st},rounded corners=9pt] ({cx - w / 2:.3f},{cy - h / 2:.3f}) rectangle ({cx + w / 2:.3f},{cy + h / 2:.3f});\n"
    if vide or n == 0:
        return o
    rangs = [n] if n <= 4 else [math.ceil(n / 2), n // 2]
    for i, k in enumerate(rangs):
        yy = cy + (len(rangs) - 1) * pas / 2 - i * pas
        for j in range(k):
            o += objet(cx + (j - (k - 1) / 2) * pas, yy, motif, etat, r)
    return o


def taille_sac(taille, pas=0.4):
    if taille == 0:
        return 1.0, 0.75
    cols = taille if taille <= 4 else math.ceil(taille / 2)
    return cols * pas + 0.32, (1 if taille <= 4 else 2) * pas + 0.32


def groupes(n, taille, x=0.0, y=0.0, par_ligne=4, ajout=0, retire=0, motif="point", numeros=False, vides=False,
            ecart=0.3, pas=0.4):
    """n sacs de `taille` objets ; (x, y) = coin haut gauche. ajout : sacs verts en plus ; retire : derniers sacs en
    pointillé ; numeros : numéro (violet) au-dessus de chaque sac ; vides : sacs à remplir (pointillés violets)."""
    w, h = taille_sac(taille, pas)
    dy = h + ecart + (0.45 if numeros else 0)
    o = ""
    for k in range(n + ajout):
        i, j = k % par_ligne, k // par_ligne
        cx = x + i * (w + ecart) + w / 2
        cy = y - (0.45 if numeros else 0) - j * dy - h / 2
        et = "neuf" if k >= n else ("pale" if k >= n - retire else "")
        o += sac(cx, cy, taille, w, h, et, motif, pas, vide=vides)
        if numeros:
            o += t(cx, cy + h / 2 + 0.06, str(k + 1), "aGr" if et != "pale" else "aG", "south")
    return o


def table_enfants(cx, cy, etat=""):
    """Une table vue de dessus et ses 4 enfants (2 de chaque côté)."""
    if etat == "pale":
        o = f"\\draw[otMuted!70,line width=0.9pt,dash pattern=on 3pt off 2pt,rounded corners=4pt] ({cx - 0.55:.3f},{cy - 0.3:.3f}) rectangle ({cx + 0.55:.3f},{cy + 0.3:.3f});\n"
    else:
        bord = "otGreenDark" if etat == "neuf" else "brown!65!black"
        o = f"\\filldraw[fill=brown!18,draw={bord},line width={1.3 if etat == 'neuf' else 0.9}pt,rounded corners=4pt] ({cx - 0.55:.3f},{cy - 0.3:.3f}) rectangle ({cx + 0.55:.3f},{cy + 0.3:.3f});\n"
    for dx in (-0.27, 0.27):
        for dy in (-0.55, 0.55):
            o += objet(cx + dx, cy + dy, "point", etat, 0.17)
    return o


def tables(n, x=0.0, y=0.0, par_ligne=3, ajout=0, retire=0, numeros=False, ecart_x=1.65, ecart_y=1.85):
    """n tables de 4 enfants ; (x, y) = coin haut gauche. ajout / retire / numeros comme pour groupes()."""
    o = ""
    for k in range(n + ajout):
        i, j = k % par_ligne, k // par_ligne
        cx, cy = x + 0.6 + i * ecart_x, y - 0.75 - j * ecart_y
        et = "neuf" if k >= n else ("pale" if k >= n - retire else "")
        o += table_enfants(cx, cy, et)
        if numeros:
            o += t(cx, cy, str(k + 1), "aGr" if et != "pale" else "aG")
    return o


def paires(n, x=0.0, y=0.0, s=0.34, ajout=0, retire=0, motif="cube", entourer=True, legendes=True, pas=0.62):
    """n objets rangés en paires (colonnes de 2), le dernier seul si n est impair ; (x, y) = bas gauche.
    ajout : les `ajout` derniers objets (comptés dans n) sont verts ; retire : objets retirés dessinés en pointillé
    après (non comptés) ; legendes : « 8 paires » (violet) et « seul » (rouge) autour de la figure."""
    o = ""
    p = n // 2
    for k in range(n):
        col, lig = k // 2, k % 2
        cx, cy = x + col * pas + s / 2, y + s / 2 + lig * (s + 0.1)
        o += objet(cx, cy, motif, "neuf" if k >= n - ajout else "", s / 2)
    m = 0.08
    if entourer:
        for k in range(p):
            x1 = x + k * pas - m
            o += f"\\draw[colG,line width=1.1pt,rounded corners=4pt] ({x1:.3f},{y - m:.3f}) rectangle ({x1 + s + 2 * m:.3f},{y + 2 * s + 0.1 + m:.3f});\n"
        if n % 2:
            x1 = x + p * pas - m
            o += f"\\draw[red!70!black,line width=1.1pt,dash pattern=on 3pt off 2pt,rounded corners=4pt] ({x1:.3f},{y - m:.3f}) rectangle ({x1 + s + 2 * m:.3f},{y + s + m:.3f});\n"
    col0 = math.ceil(n / 2)
    for k in range(retire):
        o += objet(x + (col0 + k) * pas + s / 2, y + s / 2, motif, "pale", s / 2)
    if legendes:
        if p:
            o += t(x + ((p - 1) * pas + s) / 2, y - 0.22, f"{p} paire{'s' if p > 1 else ''}", "aGr", "north")
        if n % 2:
            o += t(x + p * pas + s / 2, y - 0.22, "seul", "a,text=red!70!black", "north")
        if retire:
            o += t(x + (col0 + (retire - 1) / 2) * pas + s / 2, y - 0.22, "retiré" + ("s" if retire > 1 else ""), "aG", "north")
    return o


def tas(n, x=0.0, y=0.0, s=0.34, par_ligne=9, pas=0.55, motif="cube"):
    """n objets alignés en rangées (sans regroupement) ; (x, y) = haut gauche."""
    return "".join(objet(x + (k % par_ligne) * pas + s / 2, y - (k // par_ligne) * pas - s / 2, motif, "", s / 2) for k in range(n))


def parite_txt(n, montre=True):
    s = str(n)
    col = "otNavy" if not montre else ("otGreenDark" if n % 2 == 0 else "red!70!black")
    return s[:-1] + f"\\textcolor{{{col}}}{{\\underline{{{s[-1]}}}}}"


def carte_parite(n, x=0.0, y=0.0, h=1.0, montre=True, w=None):
    """Carte du nombre, chiffre des unités souligné (vert si pair, rouge si impair) ; étiquette pair / impair dessous."""
    w = w or 0.5 + 0.42 * len(str(n))
    o = carte(x, y, "", w, h, "otNavy", fond=6) + t(x, y, parite_txt(n, montre), "moy")
    if montre:
        o += t(x, y - h / 2 - 0.14, "pair" if n % 2 == 0 else "impair", "chipV" if n % 2 == 0 else "chipR", "north")
    return o


def chiffres_parite(x=0.0, y=0.0, pas=0.72, r=0.29):
    """Deux rangées de jetons : 0 2 4 6 8 (pairs, vert) et 1 3 5 7 9 (impairs, rouge), titres à gauche."""
    o = ""
    for i, (titre, col, chiffres) in enumerate((("pairs", "otGreenDark", (0, 2, 4, 6, 8)), ("impairs", "red!70!black", (1, 3, 5, 7, 9)))):
        yy = y - i * 0.85
        o += t(x, yy, titre, f"a,text={col}", "west")
        for k, c in enumerate(chiffres):
            cx = x + 2.4 + k * pas
            o += f"\\filldraw[fill={col}!10,draw={col},line width=1.0pt] ({cx:.3f},{yy:.3f}) circle ({r:.3f});\n" + t(cx, yy, str(c), f"a,text={col}")
    return o


def moitie(parts, x=0.0, y=0.0, w=1.5, ecart=0.55, seul=0, total=None):
    """Décomposer un nombre pour le ranger en paires : parts = [(100, 50), (20, 10), (4, 2)] → carte du morceau,
    flèche, « 50 paires » dessous (violet). seul = 1 : une carte rouge « 1 » → « seul ». total : texte vert final."""
    o = ""
    elems = list(parts) + ([("1", None)] if seul else [])
    for k, (v, p) in enumerate(elems):
        cx = x + w / 2 + k * (w + ecart)
        rouge = p is None
        o += carte(cx, y, str(v), w, 0.85, "red!70!black" if rouge else "otNavy", "moy,text=" + ("red!70!black" if rouge else "otNavy"), 7)
        o += fleche(cx, y - 0.5, cx, y - 1.0, "flG")
        o += t(cx, y - 1.08, "seul" if rouge else f"{p}\\\\paires", "a,text=red!70!black" if rouge else "aGr", "north")
        if k:
            o += t(cx - w / 2 - ecart / 2, y, "+", "moy,text=otMuted")
    if total:
        larg = len(elems) * w + (len(elems) - 1) * ecart
        o += t(x + larg / 2, y - 2.5, total, "moy,text=otGreenDark", "north")
    return o


# ====================================================================== tables de multiplication (chapitre 379)
def feutre(cx, cy, etat="", h=0.9):
    """Un feutre debout centré en (cx, cy) : corps et capuchon."""
    if etat == "pale":
        return f"\\draw[otMuted!70,line width=0.7pt,dash pattern=on 1.6pt off 1.2pt,rounded corners=1pt] ({cx - 0.07:.3f},{cy - h / 2:.3f}) rectangle ({cx + 0.07:.3f},{cy + h / 2:.3f});\n"
    col = "otGreenDark" if etat == "neuf" else "otNavy"
    o = f"\\filldraw[fill={col}!25,draw={col},line width=0.7pt,rounded corners=1pt] ({cx - 0.07:.3f},{cy - h / 2:.3f}) rectangle ({cx + 0.07:.3f},{cy + h / 2 - 0.25:.3f});\n"
    return o + f"\\filldraw[fill={col}!70,draw={col},line width=0.7pt,rounded corners=1pt] ({cx - 0.08:.3f},{cy + h / 2 - 0.25:.3f}) rectangle ({cx + 0.08:.3f},{cy + h / 2:.3f});\n"


def boite_feutres(cx, cy, n=5, etat=""):
    """Une boîte (vue de face) contenant n feutres debout."""
    w, h = 0.3 * n + 0.25, 1.15
    if etat == "pale":
        o = f"\\draw[otMuted!70,line width=0.9pt,dash pattern=on 3pt off 2pt,rounded corners=4pt] ({cx - w / 2:.3f},{cy - h / 2:.3f}) rectangle ({cx + w / 2:.3f},{cy + h / 2:.3f});\n"
    else:
        bord = "otGreenDark" if etat == "neuf" else "colG"
        o = f"\\filldraw[fill={bord}!6,draw={bord},line width={1.2 if etat == 'neuf' else 1.0}pt,rounded corners=4pt] ({cx - w / 2:.3f},{cy - h / 2:.3f}) rectangle ({cx + w / 2:.3f},{cy + h / 2:.3f});\n"
    return o + "".join(feutre(cx + (k - (n - 1) / 2) * 0.3, cy, etat) for k in range(n))


def boites(n, x=0.0, y=0.0, par_ligne=3, ajout=0, retire=0, numeros=False, taille=5, ecart=0.3):
    """n boîtes de `taille` feutres ; (x, y) = coin haut gauche ; ajout / retire / numeros comme pour groupes()."""
    w, h = 0.3 * taille + 0.25, 1.15
    dy = h + ecart + (0.45 if numeros else 0)
    o = ""
    for k in range(n + ajout):
        i, j = k % par_ligne, k // par_ligne
        cx, cy = x + i * (w + ecart) + w / 2, y - (0.45 if numeros else 0) - j * dy - h / 2
        et = "neuf" if k >= n else ("pale" if k >= n - retire else "")
        o += boite_feutres(cx, cy, taille, et)
        if numeros:
            o += t(cx, cy + h / 2 + 0.06, str(k + 1), "aGr" if et != "pale" else "aG", "south")
    return o


def verre(cx, cy, etat=""):
    """Un verre (gobelet) posé en (cx, cy) = milieu du fond."""
    pts = f"({cx - 0.13:.3f},{cy:.3f}) -- ({cx + 0.13:.3f},{cy:.3f}) -- ({cx + 0.18:.3f},{cy + 0.5:.3f}) -- ({cx - 0.18:.3f},{cy + 0.5:.3f}) -- cycle"
    if etat == "pale":
        return f"\\draw[otMuted!70,line width=0.7pt,dash pattern=on 1.6pt off 1.2pt] {pts};\n"
    col = "otGreenDark" if etat == "neuf" else "otNavy"
    return f"\\filldraw[fill={col}!18,draw={col},line width=0.9pt,line join=round] {pts};\n"


def plateau(cx, cy, n=3, etat=""):
    """Un plateau (vu de face) portant n verres ; (cx, cy) = centre du plateau."""
    w = 0.5 * n + 0.3
    if etat == "pale":
        o = f"\\draw[otMuted!70,line width=0.9pt,dash pattern=on 3pt off 2pt,rounded corners=2pt] ({cx - w / 2:.3f},{cy - 0.08:.3f}) rectangle ({cx + w / 2:.3f},{cy + 0.08:.3f});\n"
    else:
        bord = "otGreenDark" if etat == "neuf" else "brown!65!black"
        o = f"\\filldraw[fill=brown!25,draw={bord},line width=0.9pt,rounded corners=2pt] ({cx - w / 2:.3f},{cy - 0.08:.3f}) rectangle ({cx + w / 2:.3f},{cy + 0.08:.3f});\n"
    return o + "".join(verre(cx + (k - (n - 1) / 2) * 0.5, cy + 0.09, etat) for k in range(n))


def plateaux(n, x=0.0, y=0.0, par_ligne=3, ajout=0, retire=0, numeros=False, taille=3, ecart=0.4):
    """n plateaux de `taille` verres ; (x, y) = coin haut gauche."""
    w, h = 0.5 * taille + 0.3, 0.75
    dy = h + ecart + (0.45 if numeros else 0)
    o = ""
    for k in range(n + ajout):
        i, j = k % par_ligne, k // par_ligne
        cx, cy = x + i * (w + ecart) + w / 2, y - (0.45 if numeros else 0) - j * dy - h
        et = "neuf" if k >= n else ("pale" if k >= n - retire else "")
        o += plateau(cx, cy, taille, et)
        if numeros:
            o += t(cx, cy + h + 0.06, str(k + 1), "aGr" if et != "pale" else "aG", "south")
    return o


def chaine(valeurs, fleches, x=0.0, y=0.0, w=1.45, ecart=1.35, h=0.95, derniere_verte=True):
    """Cartes en ligne reliées par des flèches légendées : chaine(["7", "14", "28"], ["double", "double"]).
    La dernière carte est verte (le résultat)."""
    o = ""
    for k, v in enumerate(valeurs):
        cx = x + w / 2 + k * (w + ecart)
        if derniere_verte and k == len(valeurs) - 1:
            o += carte(cx, y, v, w, h, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
        else:
            o += carte(cx, y, v, w, h, "otNavy", "moy,text=otNavy", 7)
        if k < len(fleches):
            x1, x2 = cx + w / 2 + 0.1, cx + w / 2 + ecart - 0.1
            o += fleche(x1, y, x2, y) + t((x1 + x2) / 2, y + 0.12, fleches[k], "petit,text=otNavy", "south")
    return o


# ====================================================================== séries d’images pour la multiplication (379 et suivants)
# Chaque fonction rend une figure complète (tikz) : dessin, écriture « a × b = c » dessous, calcul d’appui éventuel.
PAS_R = 0.46


def eq_bas(a, b, res, x, y, **kw):
    return ecriture(a, b, res, x, y, "big", "north", **kw)


def calc_bas(x, y, texte, col="otMuted"):
    return t(x, y, texte, f"moy,text={col}", "north")


def _bas_rect(lignes):
    return -(lignes - 1) * PAS_R - PAS_R / 2


def _mil_rect(colonnes):
    return (colonnes - 1) * PAS_R / 2


def R_lignes(L, C, deux=False, vert=None):
    """L lignes de C : L × C (et C × L dessous si deux)."""
    o = rectangle_points(L, C)
    y = _bas_rect(L) - 0.35
    o += eq_bas(L, C, L * C, _mil_rect(C), y, vert=vert)
    if deux:
        o += eq_bas(C, L, L * C, _mil_rect(C), y - 1.05)
    return tikz(o)


def R_colonnes(L, C, legende=None):
    """Les mêmes points comptés par colonnes : C × L."""
    o = rectangle_points(L, C, par="colonnes") + eq_bas(C, L, L * C, _mil_rect(C), _bas_rect(L) - 0.35)
    if legende:
        o += calc_bas(_mil_rect(C), _bas_rect(L) - 1.4, legende, "otGreenDark")
    return tikz(o)


def R_ajout(L, C):
    o = rectangle_points(L, C, ajout=1)
    o += t((C - 1) * PAS_R + PAS_R / 2 + 0.15, -L * PAS_R, f"+ {C}", "moy,text=otGreenDark", "west")
    y = _bas_rect(L + 1) - 0.35
    o += eq_bas(L + 1, C, (L + 1) * C, _mil_rect(C), y)
    return tikz(o + calc_bas(_mil_rect(C), y - 1.05, f"{L * C} + {C} = {(L + 1) * C}"))


def R_numeros(L, C):
    return tikz(rectangle_points(L, C, numeros=True) + eq_bas(L, C, L * C, _mil_rect(C), _bas_rect(L) - 0.35, vert="a"))


def R_retire(L, C):
    o = rectangle_points(L, C, retire=1)
    o += t((C - 1) * PAS_R + PAS_R / 2 + 0.15, -(L - 1) * PAS_R, f"− {C}", "moy,text=red!70!black", "west")
    y = _bas_rect(L) - 0.35
    o += eq_bas(L - 1, C, (L - 1) * C, _mil_rect(C), y)
    return tikz(o + calc_bas(_mil_rect(C), y - 1.05, f"{L * C} − {C} = {(L - 1) * C}"))


def _sous(o, xm, y, kw):
    """Ajoute sous un dessin l’écriture kw["eq"] = (a, b, res, options) puis le calcul kw["calc"]."""
    if "eq" in kw:
        a, b, r, opt = kw["eq"]
        o += eq_bas(a, b, r, xm, y, **opt)
        y -= 1.05
    if "calc" in kw:
        o += calc_bas(xm, y, kw["calc"], kw.get("calc_col", "otMuted"))
    return tikz(o)


def G_sacs(n, taille, pl, motif="point", **kw):
    """Sacs (groupes()) + écriture ; kw : ajout, retire, numeros, vides, eq=(a, b, res, options), calc, calc_col."""
    ajout, retire, numeros = kw.get("ajout", 0), kw.get("retire", 0), kw.get("numeros", False)
    o = groupes(n, taille, 0, 0, pl, ajout, retire, motif, numeros, kw.get("vides", False))
    w, h = taille_sac(taille)
    tot = n + ajout
    k = min(tot, pl)
    rangs = -(-tot // pl)
    haut = (0.45 if numeros else 0) + rangs * h + (rangs - 1) * (0.3 + (0.45 if numeros else 0))
    return _sous(o, (k * w + (k - 1) * 0.3) / 2, -haut - 0.4, kw)


def G_boites(n, pl=3, taille=5, **kw):
    ajout, retire, numeros = kw.get("ajout", 0), kw.get("retire", 0), kw.get("numeros", False)
    o = boites(n, 0, 0, pl, ajout, retire, numeros, taille)
    w, h = 0.3 * taille + 0.25, 1.15
    tot = n + ajout
    k, rangs = min(tot, pl), -(-tot // pl)
    haut = (0.45 if numeros else 0) + rangs * h + (rangs - 1) * (0.3 + (0.45 if numeros else 0))
    return _sous(o, (k * w + (k - 1) * 0.3) / 2, -haut - 0.4, kw)


def G_plateaux(n, pl=3, taille=3, **kw):
    ajout, retire, numeros = kw.get("ajout", 0), kw.get("retire", 0), kw.get("numeros", False)
    o = plateaux(n, 0, 0, pl, ajout, retire, numeros, taille)
    w, h = 0.5 * taille + 0.3, 0.75
    tot = n + ajout
    k, rangs = min(tot, pl), -(-tot // pl)
    haut = (0.45 if numeros else 0) + rangs * h + (rangs - 1) * (0.4 + (0.45 if numeros else 0)) + 0.1
    return _sous(o, (k * w + (k - 1) * 0.4) / 2, -haut - 0.4, kw)


def table_sauts(b, n=10, unite=None, etiquettes=None, debut=0):
    """La table de b sur une ligne graduée : bonds de b de debut à n × b ; seul le premier bond porte « +b »."""
    unite = unite or (0.82 if n * b >= 100 else 0.7)
    sauts = [(k * b, (k + 1) * b, f"+{b}" if k == debut else "") for k in range(debut, n)]
    return ligne(debut * b, n * b, b, unite=unite, sauts=sauts, etiquettes=etiquettes)


def cartes_calcul(*calc, w=3.2, st="big"):
    """Cartes de calcul sur deux colonnes."""
    o = ""
    for k, c in enumerate(calc):
        o += carte(w / 2 + (k % 2) * (w + 0.3), -(k // 2) * 1.35, c, w, 1.0, "otNavy", st + ",text=otNavy", 7)
    return tikz(o)


# ====================================================================== doubles et moitiés (chapitre 382)
def bande_deux(total, a, b=None, x=0.0, y=0.0, w=5.2, h=0.8, vert="", st="moy"):
    """Une bande coupée en deux parts ÉGALES (même longueur) ; (x, y) = coin haut gauche de la bande.
    total : écrit au-dessus (trait de mesure) ; a, b : écrits dans les parts (b = a par défaut).
    vert : "total" ou "parts" — ce qui est écrit en vert (la réponse). « ? » s’écrit en gris."""
    b = a if b is None else b
    o = ""
    for k, v in enumerate((a, b)):
        x0 = x + k * w / 2
        o += f"\\filldraw[fill=otSky,draw=otNavy,line width=1.0pt] ({x0:.3f},{y - h:.3f}) rectangle ({x0 + w / 2:.3f},{y:.3f});\n"
        col = "otMuted" if str(v) == "?" else ("otGreenDark" if vert == "parts" else "otNavy")
        o += t(x0 + w / 4, y - h / 2, str(v), f"{st},text={col}")
    colt = "otMuted" if str(total) == "?" else ("otGreenDark" if vert == "total" else "otNavy")
    return o + cote(x + 0.03, y + 0.18, x + w - 0.03, y + 0.18, str(total), f"{st},text={colt}", "north")


def mini_bandes(lignes, w=3.2, h=0.65, colonnes=2, ecart_x=0.5, ecart_y=1.55, vert="parts"):
    """Petites bandes en grille : lignes = [(total, part)] ; « ? » possible."""
    o = ""
    for k, (tot, part) in enumerate(lignes):
        o += bande_deux(tot, part, None, (k % colonnes) * (w + ecart_x), -(k // colonnes) * ecart_y, w, h, vert, "a")
    return o


def morceaux(parts, fleche_txt, x=0.0, y=0.0, w=1.45, ecart=0.85, total=None, inconnu=False):
    """Décomposer pour doubler ou partager : parts = [(600, 300), (120, 60), (18, 9)] → carte du haut, flèche
    légendée (« moitié », « double »), carte du bas (verte). total : texte vert final. inconnu : cartes du bas « ? »."""
    o = ""
    for k, (v, r) in enumerate(parts):
        cx = x + w / 2 + k * (w + ecart)
        o += carte(cx, y, str(v), w, 0.85, "otNavy", "moy,text=otNavy", 7)
        o += fleche(cx, y - 0.5, cx, y - 1.25, "flG") + t(cx + 0.08, y - 0.87, fleche_txt, "petit,text=otNavy", "west")
        if inconnu:
            o += carte(cx, y - 1.75, "?", w, 0.85, "otMuted", "moy,text=otMuted", 4, tirets=True)
        else:
            o += carte(cx, y - 1.75, str(r), w, 0.85, "otGreenDark", "moy,text=otGreenDark", 10, epais=1.2)
        if k:
            o += t(cx - w / 2 - ecart / 2, y, "+", "moy,text=otMuted") + t(cx - w / 2 - ecart / 2, y - 1.75, "+", "moy,text=otMuted")
    if total:
        larg = len(parts) * w + (len(parts) - 1) * ecart
        o += t(x + larg / 2, y - 2.45, total, "moy,text=otGreenDark", "north")
    return o


# ====================================================================== schémas en barres : le tout et les parties (chapitre 383)
def _larg_parts(vals, w, mini=1.45):
    """Largeurs proportionnelles aux valeurs, avec un minimum lisible ; somme = w."""
    tot = sum(vals)
    larg = [max(mini, w * v / tot) for v in vals]
    exces = sum(larg) - w
    if exces > 1e-9:
        grands = [k for k, l in enumerate(larg) if l > mini]
        reste = sum(larg[k] for k in grands)
        for k in grands:
            larg[k] -= exces * larg[k] / reste
    return larg


def _case(x0, x1, y0, y1, txt, etat):
    """Un rectangle de barre : etat = "" (bleu), "cache" (« ? » en pointillé), "vert" (réponse)."""
    if etat == "cache":
        o = f"\\filldraw[fill=otMuted!6,draw=otMuted,line width=1.0pt,dash pattern=on 3pt off 2pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
        return o + t((x0 + x1) / 2, (y0 + y1) / 2, "?", "moy,text=otMuted")
    if etat == "vert":
        o = f"\\filldraw[fill=otGreenDark!10,draw=otGreenDark,line width=1.3pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
        return o + t((x0 + x1) / 2, (y0 + y1) / 2, txt, "moy,text=otGreenDark")
    o = f"\\filldraw[fill=otSky,draw=otNavy,line width=1.0pt] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});\n"
    return o + t((x0 + x1) / 2, (y0 + y1) / 2, txt, "moy,text=otNavy")


def schema_barres(tout, parts, noms=None, cache=None, vert=None, tout_nom="", w=6.4, h=0.8, x=0.0, y=0.0):
    """Le tout (barre du haut) et ses parties (barre du bas, longueurs proportionnelles).
    cache / vert : "tout" ou l’indice d’une partie → « ? » en pointillé / valeur en vert. noms : mots sous les parties."""
    def etat(cle):
        return "cache" if cache == cle else ("vert" if vert == cle else "")
    o = _case(x, x + w, y - h, y, f"{nb(tout)}" + (f" {tout_nom}" if tout_nom else ""), etat("tout"))
    xs = x
    yb = y - h - 0.22
    for k, (v, l) in enumerate(zip(parts, _larg_parts(parts, w))):
        o += _case(xs, xs + l, yb - h, yb, nb(v), etat(k))
        if noms:
            o += t(xs + l / 2, yb - h - 0.1, noms[k], "petit,text=otNavy", "north")
        xs += l
    return o


def comparer_barres(a, b, nom_a, nom_b, w=6.4, h=0.75, cache_ecart=False, vert_ecart=False):
    """Deux barres alignées à gauche (a > b) ; l’écart a − b est marqué au bout de la plus courte."""
    lb = min(w * b / a, w - 1.2)
    o = _case(0, w, -h, 0, nb(a), "") + t(-0.12, -h / 2, nom_a, "petit,text=otNavy", "east")
    o += _case(0, lb, -2 * h - 0.25, -h - 0.25, nb(b), "") + t(-0.12, -1.5 * h - 0.25, nom_b, "petit,text=otNavy", "east")
    et = "cache" if cache_ecart else ("vert" if vert_ecart else "")
    if et:
        o += _case(lb, w, -2 * h - 0.25, -h - 0.25, nb(a - b), et)
    else:
        o += f"\\draw[otMuted,line width=0.9pt,dash pattern=on 3pt off 2pt] ({lb:.3f},{-2 * h - 0.25:.3f}) rectangle ({w:.3f},{-h - 0.25:.3f});\n"
    return o


# ====================================================================== fractions (chapitres 387 à 389)
# Le tout est contourné en bleu nuit ; les parts choisies sont coloriées en violet (colG) ; un partage faux en rouge.
NOMS_FRAC = {2: ("un demi", "demis"), 3: ("un tiers", "tiers"), 4: ("un quart", "quarts"), 5: ("un cinquième", "cinquièmes"),
             6: ("un sixième", "sixièmes"), 8: ("un huitième", "huitièmes"), 10: ("un dixième", "dixièmes")}


def frac_txt(k, n, st="big", col="otNavy"):
    """Écriture d’une fraction (nombres en texte, barre de fraction)."""
    return f"\\textcolor{{{col}}}{{$\\displaystyle\\frac{{\\text{{{k}}}}}{{\\text{{{n}}}}}$}}"


def frac(x, y, k, n, st="big", col="otNavy", ancre="center"):
    return t(x, y, frac_txt(k, n, st, col), st, ancre)


def bande_frac(n, colories=(), x=0.0, y=0.0, w=6.0, h=0.9, largeurs=None, numeros=False, divisee=True, col="colG", faux=False):
    """Bande (le tout) partagée en n parts égales (ou selon `largeurs`, liste de proportions) ; colories : indices
    des parts coloriées ; numeros : numéro sous chaque part ; divisee=False : la bande entière, sans traits."""
    o = ""
    props = largeurs or [1] * n
    tot = sum(props)
    xs = [x]
    for p in props:
        xs.append(xs[-1] + w * p / tot)
    for k in range(len(props)):
        if k in colories:
            o += f"\\fill[{col}!38] ({xs[k]:.3f},{y - h:.3f}) rectangle ({xs[k + 1]:.3f},{y:.3f});\n"
        if numeros:
            o += t((xs[k] + xs[k + 1]) / 2, y - h - 0.08, str(k + 1), "petit,text=otNavy", "north")
    bord = "red!70!black" if faux else "otNavy"
    if divisee:
        for xx in xs[1:-1]:
            o += f"\\draw[{bord},line width=1.0pt] ({xx:.3f},{y - h:.3f}) -- ({xx:.3f},{y:.3f});\n"
    return o + f"\\draw[{bord},line width=1.4pt] ({x:.3f},{y - h:.3f}) rectangle ({x + w:.3f},{y:.3f});\n"


def disque_frac(n, colories=(), cx=0.0, cy=0.0, r=1.3, numeros=False, col="colG", depart=90):
    """Disque (le tout) partagé en n secteurs égaux ; colories : indices coloriés."""
    o = ""
    for k in range(n):
        a1, a2 = depart - k * 360 / n, depart - (k + 1) * 360 / n
        if k in colories:
            o += f"\\fill[{col}!38] ({cx:.3f},{cy:.3f}) -- ({cx + r * math.cos(math.radians(a1)):.3f},{cy + r * math.sin(math.radians(a1)):.3f}) arc ({a1:.2f}:{a2:.2f}:{r:.3f}) -- cycle;\n"
        if numeros:
            am = math.radians((a1 + a2) / 2)
            o += t(cx + 0.62 * r * math.cos(am), cy + 0.62 * r * math.sin(am), str(k + 1), "a,text=otNavy")
    for k in range(n):
        a = math.radians(depart - k * 360 / n)
        o += f"\\draw[otNavy,line width=1.0pt] ({cx:.3f},{cy:.3f}) -- ({cx + r * math.cos(a):.3f},{cy + r * math.sin(a):.3f});\n"
    return o + f"\\draw[otNavy,line width=1.4pt] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"


def verre_liquide(cx, cy, niveau, w=0.9, h=1.4, vide=False):
    """Un verre droit (bas centré en (cx, cy)) rempli jusqu’à `niveau` (0 à 1)."""
    o = ""
    if niveau > 0 and not vide:
        o += f"\\fill[colD!30] ({cx - w / 2:.3f},{cy:.3f}) rectangle ({cx + w / 2:.3f},{cy + h * niveau:.3f});\n"
    return o + (f"\\draw[otNavy,line width=1.2pt,line join=round] ({cx - w / 2:.3f},{cy + h:.3f}) -- ({cx - w / 2:.3f},{cy:.3f}) -- "
                f"({cx + w / 2:.3f},{cy:.3f}) -- ({cx + w / 2:.3f},{cy + h:.3f});\n")


def bouteille(cx, cy, niveau=1.0, w=1.1, h=2.4):
    """Une bouteille (bas centré en (cx, cy)) remplie jusqu’à `niveau`."""
    o = ""
    if niveau > 0:
        o += f"\\fill[colD!30] ({cx - w / 2:.3f},{cy:.3f}) rectangle ({cx + w / 2:.3f},{cy + 0.7 * h * niveau:.3f});\n"
    return o + (f"\\draw[otNavy,line width=1.2pt,line join=round,rounded corners=3pt] ({cx - 0.18:.3f},{cy + h:.3f}) -- ({cx - 0.18:.3f},{cy + 0.85 * h:.3f}) -- "
                f"({cx - w / 2:.3f},{cy + 0.7 * h:.3f}) -- ({cx - w / 2:.3f},{cy:.3f}) -- ({cx + w / 2:.3f},{cy:.3f}) -- "
                f"({cx + w / 2:.3f},{cy + 0.7 * h:.3f}) -- ({cx + 0.18:.3f},{cy + 0.85 * h:.3f}) -- ({cx + 0.18:.3f},{cy + h:.3f});\n")


# ====================================================================== mesures : règle, trajets (chapitres 390 et suivants)
def regle(nmax=10, x0=0.0, y0=0.0, u=0.68, seg=None, points=None, unite="cm", surligne=None, demi=True):
    """Règle graduée de 0 à nmax (u cm par graduation) ; (x0, y0) = coin haut gauche de la règle.
    seg = (a, b) : segment tracé au-dessus de la règle ; points = {valeur: "A"} : points nommés sur le segment ;
    surligne = (a, b) : graduations de a à b comptées (cases numérotées 1, 2, 3… au-dessus de la règle)."""
    L = nmax * u + 0.4
    o = f"\\filldraw[fill=otOrange!8,draw=otMuted,line width=0.8pt,rounded corners=2pt] ({x0 - 0.2:.3f},{y0 - 1.3:.3f}) rectangle ({x0 + L - 0.2:.3f},{y0:.3f});\n"
    for k in range(nmax + 1):
        x = x0 + k * u
        o += f"\\draw[otInk,line width=0.9pt] ({x:.3f},{y0:.3f}) -- ({x:.3f},{y0 - 0.38:.3f});\n"
        o += t(x, y0 - 0.42, str(k), "petit,text=otInk", "north")
        if demi and k < nmax:
            o += f"\\draw[otInk,line width=0.6pt] ({x + u / 2:.3f},{y0:.3f}) -- ({x + u / 2:.3f},{y0 - 0.22:.3f});\n"
    o += t(x0 + L - 0.3, y0 - 1.25, unite, "petit,text=otMuted", "south east")
    if surligne:
        a, b = surligne
        for j, k in enumerate(range(a, b)):
            xa, xb = x0 + k * u, x0 + (k + 1) * u
            o += f"\\fill[otGreenDark!18] ({xa + 0.03:.3f},{y0 - 0.36:.3f}) rectangle ({xb - 0.03:.3f},{y0 - 0.02:.3f});\n"
    if seg:
        a, b = seg
        ys = y0 + 0.35
        o += f"\\draw[otNavy,line width=2.2pt] ({x0 + a * u:.3f},{ys:.3f}) -- ({x0 + b * u:.3f},{ys:.3f});\n"
        for v in (a, b):
            o += f"\\draw[otNavy,line width=1.0pt] ({x0 + v * u:.3f},{ys - 0.12:.3f}) -- ({x0 + v * u:.3f},{ys + 0.12:.3f});\n"
            o += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({x0 + v * u:.3f},{ys:.3f}) -- ({x0 + v * u:.3f},{y0:.3f});\n"
    if points:
        for v, nom in points.items():
            x = x0 + v * u
            o += f"\\fill[colC] ({x:.3f},{y0 + 0.35:.3f}) circle (0.09);\n" + t(x, y0 + 0.5, nom, "a,text=colC!80!black", "south")
    return o


def trajet(etapes, distances, x0=0.0, y0=0.0, pas=3.0, montre=None, vert=()):
    """Lieux (cercles nommés) reliés par des routes ; distances écrites au-dessus de chaque route.
    montre : indices des routes à afficher en couleur (None = toutes) ; vert : indices des distances en vert."""
    o = ""
    for k in range(len(etapes) - 1):
        x1, x2 = x0 + k * pas, x0 + (k + 1) * pas
        col = "otNavy" if montre is None or k in montre else "otMuted!60"
        o += f"\\draw[{col},line width=2.0pt,line cap=round] ({x1 + 0.3:.3f},{y0:.3f}) -- ({x2 - 0.3:.3f},{y0:.3f});\n"
        o += t((x1 + x2) / 2, y0 + 0.15, distances[k], "a,text=" + ("otGreenDark" if k in vert else "otNavy"), "south")
    for k, nom in enumerate(etapes):
        x = x0 + k * pas
        o += f"\\filldraw[fill=colG!12,draw=colG,line width=1.2pt] ({x:.3f},{y0:.3f}) circle (0.28);\n"
        o += t(x, y0 - 0.38, nom, "a,text=otNavy", "north")
    return o


# ====================================================================== masses : balances (chapitre 391)
def masse_marquee(cx, by, texte, w=1.45):
    """Masse marquée posée (bas centré en (cx, by)) : forme de cloche grise avec son étiquette (petit texte, qui tient dedans)."""
    h = 0.62
    o = (f"\\filldraw[fill=otMuted!25,draw=otInk!70,line width=0.9pt,rounded corners=2pt] ({cx - w / 2:.3f},{by:.3f}) -- ({cx + w / 2:.3f},{by:.3f}) -- "
         f"({cx + w / 2 - 0.08:.3f},{by + h:.3f}) -- ({cx - w / 2 + 0.08:.3f},{by + h:.3f}) -- cycle;\n")
    o += f"\\draw[otInk!70,line width=0.9pt] ({cx:.3f},{by + h:.3f}) -- ({cx:.3f},{by + h + 0.1:.3f});\n"
    return o + t(cx, by + h / 2, texte, "petit,text=otInk")


def boite_obj(cx, by, texte="", w=1.1, h=0.8, col="colC"):
    o = f"\\filldraw[fill={col}!18,draw={col},line width=1.0pt,rounded corners=2pt] ({cx - w / 2:.3f},{by:.3f}) rectangle ({cx + w / 2:.3f},{by + h:.3f});\n"
    return o + (t(cx, by + h / 2, texte, "petit,text=otInk") if texte else "")


def _larg_obj(ob):
    return 1.45 if ob[0] == "masse" else (ob[2] if len(ob) > 2 else 1.1)


def _haut_obj(ob):
    return 0.72 if ob[0] == "masse" else (ob[3] if len(ob) > 3 else 0.8)


def _rangees(objets):
    """Au plus deux objets par rangée ; les rangées s’empilent (la première est posée sur le plateau)."""
    return [list(objets[k:k + 2]) for k in range(0, len(objets), 2)]


def _demi_plateau(objets):
    if not objets:
        return 1.0
    return max(1.0, max(sum(_larg_obj(ob) for ob in r) + 0.08 * (len(r) - 1) for r in _rangees(objets)) / 2 + 0.12)


def _plateau(cx, y, objets, demi=None):
    """Un plateau centré en cx à la hauteur y ; objets = liste de ("masse", "500 g") ou ("boite", "texte", largeur, hauteur, couleur).
    Les objets sont rangés par deux, les rangées suivantes posées sur la précédente."""
    demi = demi or _demi_plateau(objets)
    o = f"\\draw[otInk,line width=1.4pt,line cap=round] ({cx - demi:.3f},{y:.3f}) -- ({cx + demi:.3f},{y:.3f});\n"
    yb = y + 0.04
    for r in _rangees(objets):
        tot = sum(_larg_obj(ob) for ob in r) + 0.08 * (len(r) - 1)
        x = cx - tot / 2
        for ob in r:
            l = _larg_obj(ob)
            if ob[0] == "masse":
                o += masse_marquee(x + l / 2, yb, ob[1], l)
            else:
                o += boite_obj(x + l / 2, yb, ob[1], l, _haut_obj(ob), ob[4] if len(ob) > 4 else "colC")
            x += l + 0.08
        yb += max(_haut_obj(ob) for ob in r) + 0.04
    return o


def balance(gauche, droite, penche=0, x=0.0, y=0.0):
    """Balance de Roberval : socle, colonne, fléau ; chaque plateau est posé au-dessus d’une tige au bout du fléau,
    donc rien ne traverse les objets. penche = 0 (équilibre), -1 (gauche plus bas, plus lourd), +1 (droite plus bas)."""
    dg, dd = _demi_plateau(gauche), _demi_plateau(droite)
    A = max(2.0, max(dg, dd) + 0.4)          # demi-longueur du fléau : les plateaux ne touchent pas la colonne
    d = 0.3 * penche
    yp = y + 1.0
    o = f"\\filldraw[fill=otMuted!30,draw=otInk,line width=1.0pt] ({x - 0.9:.3f},{y - 0.25:.3f}) rectangle ({x + 0.9:.3f},{y:.3f});\n"
    o += f"\\draw[otInk,line width=1.6pt] ({x:.3f},{y:.3f}) -- ({x:.3f},{yp:.3f});\n"
    o += f"\\draw[otInk,line width=1.6pt,line cap=round] ({x - A:.3f},{yp + d:.3f}) -- ({x + A:.3f},{yp - d:.3f});\n"
    o += f"\\fill[otInk] ({x:.3f},{yp:.3f}) circle (0.09);\n"
    o += f"\\draw[otInk,line width=1.2pt] ({x - A:.3f},{yp + d:.3f}) -- ({x - A:.3f},{yp + d + 0.45:.3f}) ({x + A:.3f},{yp - d:.3f}) -- ({x + A:.3f},{yp - d + 0.45:.3f});\n"
    o += _plateau(x - A, yp + d + 0.45, gauche, dg) + _plateau(x + A, yp - d + 0.45, droite, dd)
    return o


def balance_num(x, y, affiche, objets=(), w=3.2):
    """Balance numérique (haut du plateau en y) : écran qui affiche `affiche` ; objets posés comme pour balance()."""
    o = f"\\filldraw[fill=otMuted!18,draw=otInk,line width=1.0pt,rounded corners=4pt] ({x - w / 2:.3f},{y - 1.1:.3f}) rectangle ({x + w / 2:.3f},{y - 0.1:.3f});\n"
    o += f"\\draw[otInk,line width=1.4pt,line cap=round] ({x - w / 2 + 0.2:.3f},{y:.3f}) -- ({x + w / 2 - 0.2:.3f},{y:.3f});\n"
    o += f"\\filldraw[fill=otGreenDark!8,draw=otGreenDark,line width=1.0pt,rounded corners=2pt] ({x - 0.95:.3f},{y - 0.95:.3f}) rectangle ({x + 0.95:.3f},{y - 0.3:.3f});\n"
    o += t(x, y - 0.625, affiche, "moy,text=otGreenDark")
    if objets:
        o += _plateau(x, y, list(objets), 1.15).replace(f"\\draw[otInk,line width=1.4pt,line cap=round] ({x - 1.15:.3f},{y:.3f}) -- ({x + 1.15:.3f},{y:.3f});\n", "")
    return o


# ====================================================================== heures (393, 394) : petite aiguille ORANGE (heures), grande BLEUE (minutes)
def _pol(cx, cy, ang, rr):
    return cx + rr * math.cos(math.radians(ang)), cy + rr * math.sin(math.radians(ang))


def ang_min(m):
    return 90 - 6 * m


def ang_h(h, m=0):
    return 90 - 30 * ((h % 12) + m / 60)


def secteur(cx, cy, r, m0, m1, col="colD", fond=16):
    """Part du cadran balayée par la grande aiguille de m0 à m1 minutes (sens des aiguilles d’une montre)."""
    a0, a1 = ang_min(m0), ang_min(m1)
    x0, y0 = _pol(cx, cy, a0, r)
    return f"\\fill[{col}!{fond}] ({cx:.3f},{cy:.3f}) -- ({x0:.3f},{y0:.3f}) arc[start angle={a0},end angle={a1},radius={r:.3f}] -- cycle;\n"


def aiguille(cx, cy, ang, rr, col, ep, tirets=False):
    x, y = _pol(cx, cy, ang, rr)
    d = ",dash pattern=on 3pt off 2.5pt" if tirets else ""
    return f"\\draw[{col},line width={ep}pt,line cap=round{d}] ({cx:.3f},{cy:.3f}) -- ({x:.3f},{y:.3f});\n"


def horloge(h=None, m=0, cx=0.0, cy=0.0, r=1.6, petite=True, grande=True, secteurs=(), minutes=False, fantome=None,
            vert=False, nombres=True, surligne=()):
    """Cadran à 12 nombres. h = None : cadran vide (sans aiguilles). secteurs = [(m0, m1, couleur)] ;
    minutes = True : 5, 10, … 55 écrits autour ; fantome = heure où la petite aiguille est FAUSSEMENT posée (tirets rouges) ;
    surligne = nombres du cadran entourés en orange (repères de la petite aiguille)."""
    bord = "otGreenDark" if vert else "otNavy"
    o = f"\\filldraw[fill=white,draw={bord},line width={1.8 if vert else 1.4}pt] ({cx:.3f},{cy:.3f}) circle ({r:.3f});\n"
    for s in secteurs:
        o += secteur(cx, cy, r - 0.04, *s)
    for k in range(60):
        a = 90 - 6 * k
        if k % 5:
            x0, y0 = _pol(cx, cy, a, r * 0.95)
            x1, y1 = _pol(cx, cy, a, r - 0.02)
            o += f"\\draw[otMuted!70,line width=0.5pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
        else:
            x0, y0 = _pol(cx, cy, a, r * 0.9)
            x1, y1 = _pol(cx, cy, a, r - 0.02)
            o += f"\\draw[otNavy,line width=1.1pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
    st = "a,text=otNavy" if r >= 1.35 else "petit,text=otNavy"
    if nombres:
        for n in range(1, 13):
            x, y = _pol(cx, cy, 90 - 30 * n, r * 0.73)
            if n in surligne:
                o += f"\\fill[colC!22] ({x:.3f},{y:.3f}) circle ({0.21 if r >= 1.35 else 0.16:.2f});\n"
            o += t(x, y, str(n), st + (",text=colC!80!black" if n in surligne else ""))
    if minutes:
        for k in range(1, 12):
            x, y = _pol(cx, cy, 90 - 30 * k, r + 0.32)
            o += t(x, y, str(5 * k), "petit,text=colD")
    if h is not None:
        if fantome is not None:
            o += aiguille(cx, cy, ang_h(fantome), r * 0.37, "red!70!black", 2.2, tirets=True)
        if petite:
            o += aiguille(cx, cy, ang_h(h, m), r * 0.37, "colC", 3.4)
        if grande:
            o += aiguille(cx, cy, ang_min(m), r * 0.57, "colD", 2.2)
    o += f"\\fill[otInk] ({cx:.3f},{cy:.3f}) circle (0.075);\n"
    return o


def fleche_arc(cx, cy, r, m0, m1, col="otGreenDark", texte="", st="aV", ecart=0.28):
    """Flèche courbe à l’extérieur du cadran, de m0 à m1 minutes ; texte placé au milieu, à l’extérieur."""
    a0, a1 = ang_min(m0), ang_min(m1)
    rr = r + ecart
    x0, y0 = _pol(cx, cy, a0, rr)
    o = (f"\\draw[{col},line width=1.4pt,-{{Stealth[length=2.6mm]}}] ({x0:.3f},{y0:.3f}) "
         f"arc[start angle={a0},end angle={a1},radius={rr:.3f}];\n")
    if texte:
        am = (a0 + a1) / 2
        x, y = _pol(cx, cy, am, rr + 0.45)
        anc = "west" if math.cos(math.radians(am)) > 0.3 else ("east" if math.cos(math.radians(am)) < -0.3 else ("south" if math.sin(math.radians(am)) > 0 else "north"))
        o += t(x, y, texte, st, anc)
    return o


def ecran(x, y, texte, w=2.5, h=1.0):
    """Affichage numérique (cadre bleu nuit, chiffres bleu nuit)."""
    o = f"\\filldraw[fill=otNavy!7,draw=otNavy,line width=1.4pt,rounded corners=4pt] ({x - w / 2:.3f},{y - h / 2:.3f}) rectangle ({x + w / 2:.3f},{y + h / 2:.3f});\n"
    return o + t(x, y, texte, "big,text=otNavy")


def soleil(x, y, s=0.3):
    o = f"\\fill[otOrange!75] ({x:.3f},{y:.3f}) circle ({s:.3f});\n"
    for k in range(8):
        a = 45 * k
        x0, y0 = _pol(x, y, a, s * 1.35)
        x1, y1 = _pol(x, y, a, s * 1.8)
        o += f"\\draw[otOrange!75,line width=1.3pt,line cap=round] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
    return o


def lune(x, y, s=0.38):
    return (f"\\fill[otNavy!80] ({x:.3f},{y:.3f}) circle ({s:.3f});\n"
            f"\\fill[white] ({x + s * 0.45:.3f},{y + s * 0.3:.3f}) circle ({s * 0.85:.3f});\n")


# ====================================================================== géométrie (395 à 397) : traits bleu nuit, angle droit codé
# par un petit carré VERT (vérifié), arcs d’angle violets, marques de longueurs égales bleues, équerre orange.
def _f(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def vec(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1.0
    return dx / n, dy / n


def pol(c, ang, r):
    return c[0] + r * math.cos(math.radians(ang)), c[1] + r * math.sin(math.radians(ang))


def seg(a, b, col="otNavy", ep=1.5, tirets=False):
    d = ",dash pattern=on 3pt off 2pt" if tirets else ""
    return f"\\draw[{col},line width={ep}pt,line cap=round{d}] {_f(a)} -- {_f(b)};\n"


def poly(pts, col="otNavy", fond=None, ep=1.5):
    f = f"fill={fond}," if fond else ""
    return f"\\filldraw[{f}draw={col},line width={ep}pt,line join=round] " + " -- ".join(_f(q) for q in pts) + " -- cycle;\n"


def code_droit(S, A, B, s=0.3, col="otGreenDark"):
    """Petit carré dans l’angle ASB (droit)."""
    u, v = vec(S, A), vec(S, B)
    p1 = (S[0] + s * u[0], S[1] + s * u[1])
    p3 = (S[0] + s * v[0], S[1] + s * v[1])
    p2 = (p1[0] + s * v[0], p1[1] + s * v[1])
    return f"\\draw[{col},line width=1.3pt] {_f(p1)} -- {_f(p2)} -- {_f(p3)};\n"


def arc_angle(S, A, B, r=0.5, col="colG", fond=None):
    """Arc (le plus petit des deux) entre les demi-droites [SA) et [SB)."""
    a1 = math.degrees(math.atan2(A[1] - S[1], A[0] - S[0]))
    a2 = math.degrees(math.atan2(B[1] - S[1], B[0] - S[0]))
    while a2 - a1 > 180:
        a2 -= 360
    while a1 - a2 > 180:
        a2 += 360
    p = pol(S, a1, r)
    o = ""
    if fond:
        o += f"\\fill[{fond}] {_f(S)} -- {_f(p)} arc[start angle={a1:.2f},end angle={a2:.2f},radius={r:.3f}] -- cycle;\n"
    return o + f"\\draw[{col},line width=1.2pt] {_f(p)} arc[start angle={a1:.2f},end angle={a2:.2f},radius={r:.3f}];\n"


def tiret(a, b, n=1, col="colD", L=0.2):
    """n petits traits au milieu de [ab] : même nombre de traits = même longueur."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    u = vec(a, b)
    w = (-u[1], u[0])
    o = ""
    for k in range(n):
        d = (k - (n - 1) / 2) * 0.12
        c = (m[0] + d * u[0], m[1] + d * u[1])
        o += f"\\draw[{col},line width=1.3pt] ({c[0] - L / 2 * w[0]:.3f},{c[1] - L / 2 * w[1]:.3f}) -- ({c[0] + L / 2 * w[0]:.3f},{c[1] + L / 2 * w[1]:.3f});\n"
    return o


def point(p, nom="", ang=135, d=0.32, col="otNavy", st="a", r=0.07):
    o = f"\\fill[{col}] {_f(p)} circle ({r:.3f});\n"
    if nom:
        q = pol(p, ang, d)
        o += t(q[0], q[1], nom, f"{st},text={col}")
    return o


def equerre(S, ang=0.0, L1=2.4, L2=1.6, col="colC"):
    """Équerre (triangle rectangle orange translucide) : coin droit en S, un bord dans la direction ang, l’autre à ang + 90."""
    A = pol(S, ang, L1)
    B = pol(S, ang + 90, L2)
    o = f"\\filldraw[fill={col}!14,fill opacity=0.75,draw={col},line width=1.1pt,line join=round] {_f(S)} -- {_f(A)} -- {_f(B)} -- cycle;\n"
    G = ((S[0] + A[0] + B[0]) / 3, (S[1] + A[1] + B[1]) / 3)
    i1, i2, i3 = [(G[0] + 0.42 * (P[0] - G[0]), G[1] + 0.42 * (P[1] - G[1])) for P in (S, A, B)]   # évidement : même triangle, réduit
    return o + f"\\draw[{col},line width=0.8pt,line join=round] ({i1[0]:.3f},{i1[1]:.3f}) -- ({i2[0]:.3f},{i2[1]:.3f}) -- ({i3[0]:.3f},{i3[1]:.3f}) -- cycle;\n"


def gabarit(S, ang=0.0, L=1.3, col="colC"):
    """Coin droit d’un gabarit (deux bords en tirets orange) posé en S."""
    return seg(S, pol(S, ang, L), col, 1.4, True) + seg(S, pol(S, ang + 90, L), col, 1.4, True)


def angle_fig(S, a1, a2, L=1.9, col="otNavy", ep=1.6):
    """Deux demi-droites issues de S, dans les directions a1 et a2 (degrés)."""
    return seg(S, pol(S, a1, L), col, ep) + seg(S, pol(S, a2, L), col, ep) + point(S, "", col=col)


def tourne(pts, c, ang):
    """Rotation des points autour de c (degrés)."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]


def rect_pts(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def codes_poly(pts, col="otGreenDark", s=0.28):
    """Code d’angle droit à chaque sommet du polygone (rectangle, carré)."""
    n = len(pts)
    return "".join(code_droit(pts[k], pts[k - 1], pts[(k + 1) % n], s, col) for k in range(n))


def centre(pts):
    return sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)


def numeros_sommets(pts, col="colG", d=0.38):
    """Sommets marqués et numérotés 1, 2, 3… (à l’extérieur de la figure)."""
    c = centre(pts)
    o = ""
    for k, q in enumerate(pts):
        u = vec(c, q)
        o += f"\\fill[{col}] {_f(q)} circle (0.09);\n" + t(q[0] + d * u[0], q[1] + d * u[1], str(k + 1), f"a,text={col}")
    return o


def numeros_cotes(pts, col="colD", d=0.34, couleurs=None):
    """Côtés numérotés 1, 2, 3… (numéro à l’extérieur, au milieu de chaque côté)."""
    c = centre(pts)
    n = len(pts)
    o = ""
    for k in range(n):
        a, b = pts[k], pts[(k + 1) % n]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        u = vec(c, m)
        cl = couleurs[k % len(couleurs)] if couleurs else col
        if couleurs:
            o += seg(a, b, cl, 2.4)
        o += t(m[0] + d * u[0], m[1] + d * u[1], str(k + 1), f"a,text={cl}")
    return o



def compas(O, A, h=1.7, col="otInk!75"):
    """Compas : pointe (aiguille grise) sur O, mine (orange) sur A, charnière au-dessus du milieu."""
    m = ((O[0] + A[0]) / 2, (O[1] + A[1]) / 2)
    u = vec(O, A)
    w = (-u[1], u[0])
    if w[1] < 0:
        w = (-w[0], -w[1])
    H = (m[0] + h * w[0], m[1] + h * w[1])
    o = f"\\draw[{col},line width=2.4pt,line cap=round] {_f(H)} -- {_f(O)};\n"
    o += f"\\draw[{col},line width=2.4pt,line cap=round] {_f(H)} -- ({A[0] + 0.25 * (H[0] - A[0]) / math.dist(H, A):.3f},{A[1] + 0.25 * (H[1] - A[1]) / math.dist(H, A):.3f});\n"
    o += f"\\draw[colC,line width=2.6pt,line cap=round] ({A[0] + 0.25 * (H[0] - A[0]) / math.dist(H, A):.3f},{A[1] + 0.25 * (H[1] - A[1]) / math.dist(H, A):.3f}) -- {_f(A)};\n"
    o += f"\\filldraw[fill=otMuted!40,draw={col},line width=1pt] {_f(H)} circle (0.13);\n"
    o += f"\\draw[{col},line width=1.4pt] ({H[0]:.3f},{H[1] + 0.13:.3f}) -- ({H[0]:.3f},{H[1] + 0.42:.3f});\n"
    return o


def regle_bord(A, C, ext=0.9, larg=0.55, cote=-1, col="otMuted"):
    """Règle posée : son bord passe par A et C (dépasse de ext de chaque côté) ; cote = -1 : règle sous le trait."""
    u = vec(A, C)
    w = (-u[1] * cote, u[0] * cote)
    p1 = (A[0] - ext * u[0], A[1] - ext * u[1])
    p2 = (C[0] + ext * u[0], C[1] + ext * u[1])
    p3 = (p2[0] + larg * w[0], p2[1] + larg * w[1])
    p4 = (p1[0] + larg * w[0], p1[1] + larg * w[1])
    o = f"\\filldraw[fill=otOrange!10,fill opacity=0.85,draw={col},line width=0.9pt] {_f(p1)} -- {_f(p2)} -- {_f(p3)} -- {_f(p4)} -- cycle;\n"
    L = math.dist(p1, p2)
    k = 0
    while k * 0.5 + 0.15 < L - 0.1:
        a = (p1[0] + (k * 0.5 + 0.15) * u[0], p1[1] + (k * 0.5 + 0.15) * u[1])
        b = (a[0] + (0.2 if k % 2 == 0 else 0.12) * w[0], a[1] + (0.2 if k % 2 == 0 else 0.12) * w[1])
        o += f"\\draw[otInk!70,line width=0.6pt] {_f(a)} -- {_f(b)};\n"
        k += 1
    return o
