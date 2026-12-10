# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de multiplication : CE2 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/multiplication-ce2 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
pommiers du verger sont tous dessinés (7 rangées de 26), au même pas dans
l'énoncé et dans le corrigé ; les multiplications posées viennent du module
commun contenu/operations/poser.py (résultats et retenues calculés) ; le
schéma en barres de la course est à l'échelle. ../verifier.py relit ces
données et les compare à la page.

La page a 2 exercices : ex1_* (le verger : décomposer, multiplier par des
dizaines, poser par deux chiffres) et ex2_* (synthèse : la course solidaire).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "operations"))
from poser import PREAMBULE_EXTRA, multiplication  # noqa: E402,F401

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_RANGEES, EX1_PAR_RANGEE, EX1_VOISIN = 7, 26, 30      # premier verger, pommiers par rangée, rangées du verger voisin
EX2_TOUR, EX2_ROMANE, EX2_MILO, EX2_DON = 385, 8, 6, 4    # mètres d'un tour, tours de Romane, de Milo, euros par tour

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
PX, PY, R = 0.25, 0.3, 0.095                 # pas des pommiers (cm) et rayon d'un pommier
DIZ = EX1_PAR_RANGEE // 10 * 10              # 20 : les dizaines de 26
UNI = EX1_PAR_RANGEE % 10                    # 6
P1 = EX1_RANGEES * EX1_PAR_RANGEE            # 182
TROIS = EX1_VOISIN // 10                     # 3
P3 = TROIS * EX1_PAR_RANGEE                  # 78
P2 = EX1_VOISIN * EX1_PAR_RANGEE             # 780
TOUT = (EX1_RANGEES + EX1_VOISIN) * EX1_PAR_RANGEE
S = 0.0022                                   # exercice 2 : 1 m = 0,0022 cm (schéma en barres)
D_ROMANE = EX2_ROMANE * EX2_TOUR
D_MILO = EX2_MILO * EX2_TOUR
TOURS = EX2_ROMANE + EX2_MILO


def f2(x):
    return f"{float(x):.3f}"


def lx(n):
    """Entier en LaTeX : 3\\,080 (espace fine dès 4 chiffres)."""
    s = str(n)
    return r"\,".join([s[max(0, i - 3):i] for i in range(len(s), 0, -3)][::-1]) if len(s) >= 4 else s


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def barre(t, xa, xb, y, h, fond, bord="otInk", style=""):
    """Morceau de barre d'un schéma en barres, de xa à xb (longueur = quantité × échelle)."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt{style}] ({f2(xa)},{f2(y)}) rectangle ({f2(xb)},{f2(y + h)});")


def accolade_haut(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_gauche(t, x, ya, yb, texte, coul="otInk", police=PETIT):
    """Accolade verticale (de ya en bas à yb en haut), pointe vers la gauche."""
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")
    etiq(t, x - 0.2, (ya + yb) / 2, texte, ancre="east", coul=coul, police=police)


def guide(t, x, ya, yb):
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")


# ---------------------------------------------------------------------------
# Exercice 1 : le verger
# ---------------------------------------------------------------------------
def pommiers(t, x0, y0, couleur=lambda col: ("otGreenDark!45", VERT)):
    """Les 7 rangées de 26 pommiers, rangée 0 en haut ; renvoie (x gauche, x droit, y bas, y haut) des centres."""
    for rg in range(EX1_RANGEES):
        for col in range(EX1_PAR_RANGEE):
            fond, bord = couleur(col)
            x, y = x0 + col * PX, y0 + (EX1_RANGEES - 1 - rg) * PY
            t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.5pt] ({f2(x)},{f2(y)}) circle ({f2(R)});")
    return x0, x0 + (EX1_PAR_RANGEE - 1) * PX, y0, y0 + (EX1_RANGEES - 1) * PY


def ex1_enonce():
    t = debut()
    xg, xd, yb, yh = pommiers(t, 1.6, 1.1)
    accolade_haut(t, xg - R, xd + R, yh + R + 0.08, f"${EX1_PAR_RANGEE}$ pommiers par rangée", police=TXT)
    accolade_gauche(t, xg - R - 0.08, yb - R, yh + R, f"${EX1_RANGEES}$ rangées", police=TXT)
    t.append(rf"\filldraw[fill=otNavy!6, draw=otNavy!50, line width=0.8pt, rounded corners=4pt] ({f2(xg - R)},{f2(-0.15)}) rectangle ({f2(xd + R)},{f2(0.75)});")
    etiq(t, (xg + xd) / 2, 0.3, deux_lignes("le verger voisin :", f"${EX1_VOISIN}$ rangées de ${EX1_PAR_RANGEE}$ pommiers"), coul=NAVY)
    return fin(t)


def ex1_q1():
    t = debut()
    xg, xd, yb, yh = pommiers(t, 1.6, 1.3, lambda col: ("otNavy!30", NAVY) if col < DIZ else ("otGreenDark!45", VERT))
    xs = xg + (DIZ - 0.5) * PX                                  # entre la 20e et la 21e colonne
    guide(t, xs, yb - R - 0.05, yh + R + 0.05)
    accolade_haut(t, xg - R, xg + (DIZ - 1) * PX + R, yh + R + 0.08, f"${DIZ}$", coul=NAVY, police=TXT)
    accolade_haut(t, xg + DIZ * PX - R, xd + R, yh + R + 0.08, f"${UNI}$", coul=VERT, police=TXT)
    accolade_gauche(t, xg - R - 0.08, yb - R, yh + R, f"${EX1_RANGEES}$", police=TXT)
    accolade_bas(t, xg - R, xg + (DIZ - 1) * PX + R, yb - R - 0.08, rf"${EX1_RANGEES} \times {DIZ} = {EX1_RANGEES * DIZ}$", coul=NAVY, police=TXT)
    accolade_bas(t, xg + DIZ * PX - R, xd + R, yb - R - 0.08, rf"${EX1_RANGEES} \times {UNI} = {EX1_RANGEES * UNI}$", coul=VERT, police=TXT)
    etiq(t, (xg + xd) / 2, 0.15, rf"${EX1_RANGEES * DIZ} + {EX1_RANGEES * UNI} = {P1}$ pommiers", coul="otInk", police=TXT)
    return fin(t)


def ex1_q2():
    """Tableau de numération : 78, puis 78 × 10 = 780 (chaque chiffre avance d'un rang)."""
    t = debut()
    lc, hc, x0 = 0.8, 0.62, 4.1
    rangs = ["c", "d", "u"]
    xc = [x0 + k * lc for k in range(3)]                       # bord gauche des colonnes c, d, u
    for k, r_ in enumerate(rangs):
        etiq(t, xc[k] + lc / 2, 2.55, r_, coul="otMuted", police=GRAS)
    lignes = ((1.65, f"{P3:03d}"[-2:].rjust(3), rf"${TROIS} \times {EX1_PAR_RANGEE} = {P3}$"),
              (0.25, f"{P2:03d}", rf"${P3} \times 10 = {P2}$"))
    for y, chiffres, texte in lignes:
        for k in range(3):
            t.append(rf"\filldraw[fill=white, draw=otMuted!70, line width=0.6pt] ({f2(xc[k])},{f2(y)}) rectangle ({f2(xc[k] + lc)},{f2(y + hc)});")
            c = chiffres[k]
            if c != " ":
                nouveau = y < 1 and k == 2
                etiq(t, xc[k] + lc / 2, y + hc / 2, f"${c}$", coul=VERT if nouveau else NAVY, police=GROS)
        etiq(t, x0 - 0.2, y + hc / 2, texte, ancre="east", coul="otInk", police=TXT)
    # chaque chiffre de 78 avance d'un rang : flèche de sa case à la case de gauche, ligne du dessous
    for k in (1, 2):
        t.append(rf"\draw[{ORANGE}, line width=1.0pt, {FLECHE}] ({f2(xc[k] + lc / 2)},{f2(1.65 - 0.06)}) -- ({f2(xc[k - 1] + lc / 2 + 0.05)},{f2(0.25 + hc + 0.06)});")
    etiq(t, xc[2] + lc + 0.2, 1.3, r"$\times 10$", ancre="west", coul=ORANGE, police=GRAS)
    return fin(t)


def ex1_q3():
    code, res = multiplication(str(EX1_PAR_RANGEE), str(EX1_RANGEES + EX1_VOISIN))
    assert int(res) == TOUT
    for a, b in ((rf"{{${EX1_PAR_RANGEE} \times {EX1_RANGEES}$}}", rf"{{${EX1_PAR_RANGEE} \times {EX1_RANGEES}$ : le premier verger}}"),
                 (rf"{{${EX1_PAR_RANGEE} \times {EX1_VOISIN}$}}", rf"{{${EX1_PAR_RANGEE} \times {EX1_VOISIN}$ : le verger voisin}}")):
        assert code.count(a) == 1, a
        code = code.replace(a, b)
    return code


# ---------------------------------------------------------------------------
# Exercice 2 : la course solidaire
# ---------------------------------------------------------------------------
def badge(t, x, y, larg, texte, fond, bord, coul):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt, rounded corners=4pt] ({f2(x)},{f2(y - 0.28)}) rectangle ({f2(x + larg)},{f2(y + 0.28)});")
    etiq(t, x + larg / 2, y, texte, coul=coul, police=TXT)


def ex2_enonce():
    t = debut()
    # le parc vu de dessus : une boucle (le chemin du tour), une ligne de départ, des arbres
    t.append(r"\filldraw[fill=otGreenDark!12, draw=otGreenDark!50, line width=0.8pt, rounded corners=0.85cm] (0.3,0.2) rectangle (5.1,2.8);")
    t.append(r"\draw[otOrange!45, line width=5pt, rounded corners=0.6cm] (0.65,0.55) rectangle (4.75,2.45);")
    t.append(rf"\draw[otInk, line width=1.2pt] ({f2(2.7)},{f2(0.32)}) -- ({f2(2.7)},{f2(0.78)});")
    etiq(t, 2.7, 0.88, "départ", ancre="south", coul="otInk", police=PETIT)
    etiq(t, 2.7, 1.75, f"1 tour : ${EX2_TOUR}$ m", coul="otInk", police=GRAS)
    badge(t, 5.6, 2.3, 3.3, f"Romane : ${EX2_ROMANE}$ tours", "otNavy!12", NAVY, NAVY)
    badge(t, 5.6, 1.5, 3.3, f"Milo : ${EX2_MILO}$ tours", "otOrange!15", ORANGE, ORANGE)
    badge(t, 5.6, 0.7, 3.3, f"${EX2_DON}$ € par tour", "otGreenDark!12", VERT, VERT)
    return fin(t)


def ex2_q1():
    code, res = multiplication(str(EX2_TOUR), str(EX2_ROMANE), retenues=True)
    assert int(res) == D_ROMANE
    return code


def ex2_q2():
    t = debut()
    h, x0, yr, ym = 0.55, 1.75, 1.75, 0.65
    X = lambda v: x0 + v * S  # noqa: E731
    etiq(t, x0 - 0.15, yr + h / 2, "Romane", ancre="east", coul="otInk", police=GRAS)
    etiq(t, x0 - 0.15, ym + h / 2, "Milo", ancre="east", coul="otInk", police=GRAS)
    for k in range(EX2_ROMANE):
        de_plus = k >= EX2_MILO
        barre(t, X(k * EX2_TOUR), X((k + 1) * EX2_TOUR), yr, h, "otGreenDark!22" if de_plus else "otNavy!22")
        etiq(t, X((k + 0.5) * EX2_TOUR), yr + h / 2, f"${EX2_TOUR}$", coul=VERT if de_plus else NAVY, police=PETIT)
    for k in range(EX2_MILO):
        barre(t, X(k * EX2_TOUR), X((k + 1) * EX2_TOUR), ym, h, "otOrange!30")
        etiq(t, X((k + 0.5) * EX2_TOUR), ym + h / 2, f"${EX2_TOUR}$", coul=ORANGE, police=PETIT)
    guide(t, X(D_MILO), ym + h, yr)
    accolade_haut(t, X(D_MILO), X(D_ROMANE), yr + h + 0.08,
                  deux_lignes(f"${EX2_ROMANE - EX2_MILO}$ tours de plus :", rf"${EX2_ROMANE - EX2_MILO} \times {EX2_TOUR} = {D_ROMANE - D_MILO}$ m"), coul=VERT, police=TXT)
    etiq(t, 0.2, 0.05, rf"${lx(D_ROMANE)} - {lx(D_MILO)} = {D_ROMANE - D_MILO}$", ancre="west", coul=VERT, police=TXT)
    return fin(t)


def ex2_q3():
    t = debut()
    lc, hc, x0, y = 0.52, 0.5, 0.9, 1.2
    for k in range(TOURS):
        romane = k < EX2_ROMANE
        t.append(rf"\filldraw[fill={'otNavy!22' if romane else 'otOrange!30'}, draw=otInk, line width=0.8pt] ({f2(x0 + k * lc)},{f2(y)}) rectangle ({f2(x0 + (k + 1) * lc)},{f2(y + hc)});")
        etiq(t, x0 + (k + 0.5) * lc, y + hc / 2, f"${EX2_DON}$", coul=NAVY if romane else ORANGE, police=PETIT)
    accolade_haut(t, x0, x0 + EX2_ROMANE * lc, y + hc + 0.08, f"Romane : ${EX2_ROMANE}$ tours", coul=NAVY, police=TXT)
    accolade_haut(t, x0 + EX2_ROMANE * lc, x0 + TOURS * lc, y + hc + 0.08, f"Milo : ${EX2_MILO}$ tours", coul=ORANGE, police=TXT)
    accolade_bas(t, x0, x0 + TOURS * lc, y - 0.08,
                 deux_lignes(rf"${TOURS}$ cases de ${EX2_DON}$ € : ${TOURS} \times 2 = {TOURS * 2}$,", rf"puis ${TOURS * 2} \times 2 = {TOURS * EX2_DON}$ €"), police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Multiplication};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Décomposer, multiplier par 10, poser", "Synthèse : la course solidaire"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit verger : 3 rangées de 8, séparées en 6 et 2 colonnes
    for rg in range(3):
        for col in range(8):
            fond, bord = ("otNavy!30", NAVY) if col < 6 else ("otGreenDark!45", VERT)
            t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.5pt] ({f2(5.6 + col * 0.36)},{f2(0.55 + rg * 0.36)}) circle (0.12);")
    guide(t, 5.6 + 5.5 * 0.36, 0.38, 1.44)
    return fin(t)


FIGURES = {
    "verger-7-rangees-de-26-pommiers": ex1_enonce(),
    "7-fois-26-egal-140-plus-42": ex1_q1(),
    "26-fois-30-egal-78-fois-10": ex1_q2(),
    "multiplication-posee-26-fois-37-egal-962": ex1_q3(),
    "course-solidaire-tour-du-parc-385-m": ex2_enonce(),
    "multiplication-posee-385-fois-8-egal-3080": ex2_q1(),
    "8-tours-et-6-tours-ecart-770-m": ex2_q2(),
    "14-tours-fois-4-euros-egal-56": ex2_q3(),
    "carte-exercices-multiplication-ce2": carte(),
}
