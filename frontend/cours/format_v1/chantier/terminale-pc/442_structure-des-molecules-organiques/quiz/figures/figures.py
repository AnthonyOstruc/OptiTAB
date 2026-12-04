# -*- coding: utf-8 -*-
r"""Figures du quiz « Structure des molécules organiques » (physique-chimie Terminale, notion 442).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : grille(), VB, \G{}). Énoncés : formules sans réponse ; corrigés : groupes
caractéristiques, numérotation, hydrogènes et motifs en vert. Chaque molécule dessinée est aussi écrite en code
chemfig dans POINTS, relu par verif_quiz.py (formule brute, famille, nom, isomérie) avec outils/quiz_chemfig.py.
"""
import importlib.util
import math
import re
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig442_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  atome/.style={font=\fontsize{11.5}{13}\selectfont,text=otInk,inner sep=1.2pt},
  atomeV/.style={atome,text=otGreenDark},
  liaison/.style={otInk,line width=0.9pt,line cap=round},
  liaisonV/.style={otGreenDark,line width=1.3pt,line cap=round},
  numero/.style={font=\otMedium\fontsize{9.5}{11}\selectfont,text=otGreenDark,inner sep=1pt},
}
"""
FIGURES = {}
POINTS = {}
grille, VB = _c.grille, _c.VB
V = "otGreenDark"


# ====================================================================== chaîne en zigzag numérotée (TikZ)
DX, DY = 1.05, 0.6


def zz(chaine, branches=None, nums=None, ordres=None, vert_at=(), vert_li=(), haut=False, legende=None,
       legende_couleur="otInk"):
    """Chaîne en zigzag dessinée en TikZ, avec son code chemfig (pour la vérification).
    chaine : textes des atomes ('' = carbone) ; branches : {k: [(texte, ordre)]} ; nums : {k: numéro} ;
    ordres : {k: ordre de la liaison k–k+1} ; vert_at / vert_li : atomes, liaisons (k ou (k, 'b', j)) en vert ;
    haut : le premier sommet est en haut. Retourne (tikz, chemfig)."""
    branches, nums, ordres = branches or {}, nums or {}, ordres or {}
    n = len(chaine)
    pos = [(k * DX, DY if (k % 2 == 1) != haut else 0.0) for k in range(n)]
    est_haut = [y > 0 for _, y in pos]
    lignes = [r"\begin{tikzpicture}"]
    for k, (x, y) in enumerate(pos):
        t = chaine[k]
        if t:
            sty = "atomeV" if k in vert_at else "atome"
            lignes.append(rf"\node[{sty}] (a{k}) at ({x:.3f},{y:.3f}) {{{t}}};")
        else:
            lignes.append(rf"\coordinate (a{k}) at ({x:.3f},{y:.3f});")

    def trait(a, b, o, v):
        sty = "liaisonV" if v else "liaison"
        if o == 1:
            return rf"\draw[{sty}] ({a}) -- ({b});"
        coul = "otGreenDark" if v else "otInk"
        return (rf"\draw[{coul},line width={'1.1' if v else '0.8'}pt,double=white,double distance=2.3pt] ({a}) -- ({b});")

    for k in range(n - 1):
        lignes.append(trait(f"a{k}", f"a{k + 1}", ordres.get(k, 1), k in vert_li))
    code = ""
    for k in range(n):
        if k:
            o = ordres.get(k - 1, 1)
            code += {1: "-", 2: "=", 3: "~"}[o] + ("[:30]" if est_haut[k] else "[:-30]")
        code += chaine[k]
        bs = branches.get(k, [])
        x, y = pos[k]
        sens = 1 if est_haut[k] else -1
        angles = [90] if len(bs) == 1 else [60, 120]
        for j, (t, o) in enumerate(bs):
            ang = angles[j] * sens
            L = 0.85 if not t else 0.95
            bx, by = x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang))
            nom = f"b{k}{j}"
            if t:
                sty = "atomeV" if (k, "b", j) in vert_at else "atome"
                lignes.append(rf"\node[{sty}] ({nom}) at ({bx:.3f},{by:.3f}) {{{t}}};")
            else:
                lignes.append(rf"\coordinate ({nom}) at ({bx:.3f},{by:.3f});")
            lignes.append(trait(f"a{k}", nom, o, (k, "b", j) in vert_li))
            code += "(" + {1: "-", 2: "=", 3: "~"}[o] + f"[:{ang}]" + t + ")"
    for k, lab in nums.items():
        x, y = pos[k]
        if est_haut[k]:
            lignes.append(rf"\node[numero,anchor=north] at ({x:.3f},{y - 0.13:.3f}) {{{lab}}};")
        else:
            lignes.append(rf"\node[numero,anchor=south] at ({x:.3f},{y + 0.13:.3f}) {{{lab}}};")
    if legende:
        xm = (n - 1) * DX / 2
        bas = min([y for _, y in pos] + [-0.95 for k in branches if not est_haut[k]])
        lignes.append(rf"\node[leg,text={legende_couleur},anchor=north,align=center] at ({xm:.3f},{bas - 0.35:.3f}) {{{legende}}};")
    lignes.append(r"\end{tikzpicture}")
    return "\n".join(lignes), code


# ====================================================================== quiz 1
# a1 : 4-méthylpentan-2-one (solvant), formule topologique -> formule brute
A1 = "-[:30](=[:90]O)-[:-30]-[:30](-[:90])-[:-30]"
A1_SD = r"\G{H_3C}-[:30]C(=[:90]O)-[:-30]\G{CH_2}-[:30]\G{CH}(-[:90]\G{CH_3})-[:-30]\G{CH_3}"
POINTS["a1"] = dict(topo=A1, semi=A1_SD)
FIGURES["a1_enonce"] = grille([(A1, "")], cols=1)
FIGURES["a1_corrige"] = grille([(A1_SD, r"6 C ; $3 + 0 + 2 + 1 + 3 + 3 = 12$ H ; 1 O\\formule brute : \cm{C6H12O}")],
                               cols=1, vert=True)

# a2 : dans une formule topologique, le H du groupe OH est écrit (propan-2-ol)
A2 = "-[:30](-[:90" + VB + r"]\G{OH})-[:-30]"
POINTS["a2"] = A2
FIGURES["a2_corrige"] = grille([(A2, r"propan-2-ol : le H du groupe \cm{OH} est écrit,\\ceux des carbones sont sous-entendus")],
                               cols=1, vert=True)

# a3 : quatre molécules -> familles
A3 = [
    ("-[:30]-[:-30]-[:30]-[:-30](=[:-90]O)-[:30]NH_2", "amide"),
    ("-[:30](-[:90]NH_2)-[:-30]-[:30]", "amine"),
    ("-[:30]-[:-30]O-[:30](=[:90]O)-[:-30]-[:30]", "ester"),
    ("-[:30](-[:90]Cl)-[:-30]-[:30]-[:-30]", "halogénoalcane"),
]
A3_V = [
    ("-[:30]-[:-30]-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{NH_2}", r"A : \textbf{amide}\\(C=O et N sur le même C)"),
    ("-[:30](-[:90" + VB + r"]\G{NH_2})-[:-30]-[:30]", r"B : \textbf{amine}\\(N sans C=O voisin)"),
    ("-[:30]-[:-30]\\G{O}-[:30" + VB + "](=[:90" + VB + r"]\G{O})-[:-30]-[:30]", r"C : \textbf{ester}\\(C=O et O lié à un C)"),
    ("-[:30](-[:90" + VB + r"]\G{Cl})-[:-30]-[:30]-[:-30]", r"D : \textbf{halogénoalcane}\\(Cl sur un C tétragonal)"),
]
POINTS["a3"] = dict(enonce=A3, corrige=A3_V)
FIGURES["a3_enonce"] = grille([(c, L) for (c, _), L in zip(A3, "ABCD")], dy=2.6)
FIGURES["a3_corrige"] = grille(A3_V, dy=2.6, vert=True)

# a4 : GABA, acide 4-aminobutanoïque
A4 = "H_2N-[:30]-[:-30]-[:30]-[:-30](=[:-90]O)-[:30]OH"
A4_V = (r"\G{H_2N}-[:30" + VB + "]-[:-30]-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{OH}")
POINTS["a4"] = dict(enonce=A4, corrige=A4_V)
FIGURES["a4_enonce"] = grille([(A4, r"GABA (acide 4-aminobutanoïque)")], cols=1)
FIGURES["a4_corrige"] = grille([(A4_V, r"à gauche, groupe amino : \textbf{amine}\\(l'azote n'est lié à aucun C=O)\\"
                                       r"à droite, groupe carboxyle :\\\textbf{acide carboxylique}\\"
                                       r"formule brute : \cm{C4H9NO2}")], cols=1, vert=True)

# a5 : cyclohex-2-én-1-one, compter les hydrogènes
A5 = "O=*6(-=----)"
A5_V = r"O=C*6(-\G{CH}=\G{CH}-\G{CH_2}-\G{CH_2}-\G{CH_2}-)"
POINTS["a5"] = dict(enonce=A5, corrige=A5_V)
FIGURES["a5_enonce"] = grille([(A5, "")], cols=1)
FIGURES["a5_corrige"] = (r"{\setchemfig{atom sep=3.4em}" + grille([(A5_V, r"alcane \cm{C6H14} : $14$ H\\"
                                       r"un cycle, une liaison \cm{C=C} et une liaison \cm{C=O}\\retirent chacun $2$ H\\"
                                       r"$14 - 3 \times 2 = 8$ H : \cm{C6H8O}")], cols=1, vert=True) + "}")

# ====================================================================== quiz 2
# b1 : pentan-2-ol, numérotation depuis l'extrémité la plus proche de OH
B1_T, B1 = zz(["", "", "", "", ""], branches={1: [("OH", 1)]}, nums={0: 1, 1: 2, 2: 3, 3: 4, 4: 5},
              vert_at={(1, "b", 0)}, vert_li={(1, "b", 0)},
              legende=r"chaîne de $5$ C : « pentan »\\numérotée depuis l'extrémité\\la plus proche de \cm{OH}\\\textbf{pentan-2-ol}",
              legende_couleur="otGreenDark")
POINTS["b1"] = B1
FIGURES["b1_corrige"] = B1_T

# b2 : nom d'un ester, éthanoate de propyle
B2 = "-[:30](=[:90" + VB + r"]\G{O})-[:-30]O-[:30]-[:-30]-[:30]"
POINTS["b2"] = B2
FIGURES["b2_corrige"] = (r"""\newsavebox{\molE}\sbox{\molE}{\chemfig{\G{H_3C}-[:30VBX]\G{C}(=[:90VBX]\G{O})-[:-30]O-[:30]CH_2-[:-30]CH_2-[:30]CH_3}}
\begin{tikzpicture}
\node[inner sep=1pt,anchor=south west] (m) at (0,0) {\usebox{\molE}};
\node[legV,anchor=north,align=center] at (1.0,-0.2) {« éthanoate » :\\$2$ C, dont celui\\du C=O};
\node[legG,anchor=north,align=center] at ($(m.south east)+(-1.3,-0.2)$) {« propyle » :\\$3$ C liés\\à l'oxygène};
\node[leg,anchor=north] at ($(m.south)+(0,-1.55)$) {\textbf{éthanoate de propyle}};
\end{tikzpicture}""").replace("VBX", VB)

# b3 : formules semi-développées -> noms
B3 = [
    (r"-[:30](-[:90" + VB + r"]\G{NH_2})-[:-30]", "propan-2-amine", r"CH3-CH(NH2)-CH3"),
    (r"-[:30](-[:90])-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{NH_2}", "2-méthylpropanamide", r"CH3-CH(CH3)-CO-NH2"),
    (r"-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{O}-[:-30]-[:30]-[:-30]", "propanoate de propyle",
     r"CH3-CH2-COO-CH2-CH2-CH3"),
    (r"\G{Br}-[:-30" + VB + "]-[:30](-[:90])-[:-30]", "1-bromo-2-méthylpropane", r"CH2Br-CH(CH3)-CH3"),
]
POINTS["b3"] = B3
FIGURES["b3_corrige"] = grille([(c, n) for c, n, _ in B3], dy=2.6, vert=True)

# b4 : 3-méthylpentan-2-one
B4_E, B4 = zz(["", "", "", "", ""], branches={1: [("O", 2)], 2: [("", 1)]})
B4_T, B4b = zz(["", "", "", "", ""], branches={1: [("O", 2)], 2: [("", 1)]}, nums={0: 1, 1: 2, 2: 3, 3: 4, 4: 5},
               vert_at={(1, "b", 0)}, vert_li={(1, "b", 0), (2, "b", 0)},
               legende=r"cétone : chaîne de $5$ C\\numérotée pour que C=O ait le plus petit\\numéro (2) ; méthyle en 3\\\textbf{3-méthylpentan-2-one}",
               legende_couleur="otGreenDark")
assert B4 == B4b
POINTS["b4"] = B4
FIGURES["b4_enonce"] = B4_E
FIGURES["b4_corrige"] = B4_T

# b5 : isomères de C4H8O (et un intrus C4H10O)
B5 = [
    ("-[:30]-[:-30]-[:30]=[:-30]O", "butanal"),
    ("-[:30](=[:90]O)-[:-30]-[:30]", "butanone"),
    ("-[:30](-[:90])-[:-30]=[:30]O", "2-méthylpropanal"),
    ("-[:30](-[:90]OH)-[:-30]-[:30]", "butan-2-ol"),
]
B5_V = [
    ("-[:30]-[:-30]-[:30]=[:-30" + VB + r"]\G{O}", r"butanal\\\G{\cm{C4H8O}}, aldéhyde"),
    ("-[:30](=[:90" + VB + r"]\G{O})-[:-30]-[:30]", r"butanone\\\G{\cm{C4H8O}}, cétone"),
    ("-[:30](-[:90])-[:-30]=[:30" + VB + r"]\G{O}", r"2-méthylpropanal\\\G{\cm{C4H8O}}, aldéhyde"),
    ("-[:30](-[:90" + VB + r"]\G{OH})-[:-30]-[:30]", r"butan-2-ol\\\textcolor{otOrange!80!black}{\cm{C4H10O}} : pas isomère"),
]
POINTS["b5"] = dict(enonce=B5, corrige=B5_V)
FIGURES["b5_enonce"] = grille(B5, dy=2.6)
FIGURES["b5_corrige"] = grille(B5_V, dy=2.6)


# ====================================================================== quiz 3
def pib(nm, vertes=False):
    """Portion de chaîne de polyisobutène (nm motifs), en TikZ ; et son code chemfig."""
    dx, dy, lb = 1.0, 0.55, 0.65
    pts = [((k + 1) * dx, dy if k % 2 else 0.0) for k in range(2 * nm)]
    l = [r"\begin{tikzpicture}"]
    xs = [0.0] + [x for x, _ in pts] + [(2 * nm + 1) * dx]
    ys = [dy] + [y for _, y in pts] + [0.0]
    l.append(r"\draw[liaison,line join=round] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in zip(xs, ys)) + ";")
    l.append(rf"\node[leg,anchor=east] at ({xs[0] - 0.02:.3f},{ys[0]:.3f}) {{$\cdots$}};")
    l.append(rf"\node[leg,anchor=west] at ({xs[-1] + 0.02:.3f},{ys[-1]:.3f}) {{$\cdots$}};")
    code = r"\cdots"
    for k, (x, y) in enumerate(pts):
        code += "-[:30]" if y > 0 else "-[:-30]"
        if y > 0:
            for a in (60, 120):
                l.append(rf"\draw[liaison] ({x:.3f},{y:.3f}) -- ++({a}:{lb});")
            code += "(-[:60])(-[:120])"
    code += r"-[:-30]\cdots"
    if vertes:
        x1, x2 = pts[2][0] - dx / 2, pts[3][0] + dx / 2
        l.append(rf"\draw[liaisonV,line join=round] ({x1:.3f},{dy / 2:.3f}) -- ({pts[2][0]:.3f},0) -- ({pts[3][0]:.3f},{dy:.3f}) -- ({x2:.3f},{dy / 2:.3f});")
        for a in (60, 120):
            l.append(rf"\draw[liaisonV] ({pts[3][0]:.3f},{dy:.3f}) -- ++({a}:{lb});")
        l.append(rf"\draw[otGreenDark,line width=0.8pt,rounded corners=3pt,dash pattern=on 3pt off 2pt] ({x1 - 0.05:.3f},-0.28) rectangle ({x2 + 0.05:.3f},{dy + lb * 0.866 + 0.2:.3f});")
        l.append(rf"\node[legV,anchor=north] at ({(x1 + x2) / 2:.3f},-0.36) {{motif \cm{{-CH2-C(CH3)2-}}}};")
        l.append(rf"\node[leg,anchor=north] at ({xs[-1] / 2:.3f},-0.95) {{on remet une double liaison\\entre les deux carbones du motif :\\"
                 r"\textcolor{otGreenDark}{\cm{CH2=C(CH3)2}, le 2-méthylpropène}};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l), code


C1_E, C1 = pib(3)
C1_V, _ = pib(3, vertes=True)
POINTS["c1"] = dict(chaine=C1, motifs=3, monomere="=[:30](-[:90])-[:-30]")
FIGURES["c1_enonce"] = C1_E
FIGURES["c1_corrige"] = C1_V

# c3 : degré de polymérisation d'une chaîne de polyisobutène, M = 8,4 x 10^4 g/mol
POINTS["c3"] = dict(M=8.4e4)
FIGURES["c3_corrige"] = r"""\begin{tikzpicture}
\foreach \i in {0,1,2}{
  \draw[otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreen!10] (\i*1.55,0) rectangle ++(1.35,0.62);
  \node[leg,text=otGreenDark] at (\i*1.55+0.675,0.31) {\cm{C4H8}};
}
\node[leg] at (5.05,0.31) {$\cdots$};
\draw[otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreen!10] (5.6,0) rectangle ++(1.35,0.62);
\node[leg,text=otGreenDark] at (6.275,0.31) {\cm{C4H8}};
\draw[otGreenDark,line width=0.8pt,decorate,decoration={brace,amplitude=5pt,mirror}] (0,-0.12) -- (6.95,-0.12);
\node[legV,anchor=north] at (3.475,-0.35) {$n$ motifs de $M_{\text{motif}} = 4 \times 12{,}0 + 8 \times 1{,}0 = 56{,}0\ \mathrm{g\cdot mol^{-1}}$};
\node[leg,anchor=north] at (3.475,-0.95) {$n = \dfrac{8{,}4 \times 10^{4}}{56{,}0} = 1\,500$};
\end{tikzpicture}"""

# c4 : ranger des chaînes par degré de polymérisation
C4 = [  # (nom, formule brute du motif, M de la chaîne)
    ("polyéthylène", "C2H4", 5.6e4),
    ("polypropylène", "C3H6", 6.3e4),
    ("poly(acétate de vinyle)", "C4H6O2", 8.6e4),
    ("polyisobutylène", "C4H8", 1.4e5),
]
POINTS["c4"] = C4


def _c4_figure():
    M = {"C": 12.0, "H": 1.0, "O": 16.0}
    vals = []
    for nom, f, Mc in C4:
        mm = sum(M[e] * (int(k) if k else 1) for e, k in re.findall(r"([A-Z])(\d*)", f))
        vals.append((nom, f, Mc, mm, Mc / mm))
    vals.sort(key=lambda v: v[4])
    l = [r"\begin{tikzpicture}"]
    for i, (nom, f, Mc, mm, n) in enumerate(vals):
        y = -i * 0.72
        L = n / 2500 * 2.6
        l.append(rf"\node[leg,anchor=east] at (-0.12,{y:.2f}) {{{nom}}};")
        l.append(rf"\fill[otGreen!35] (0,{y - 0.2:.2f}) rectangle ({L:.3f},{y + 0.2:.2f});")
        l.append(rf"\draw[otGreenDark,line width=0.7pt] (0,{y - 0.2:.2f}) rectangle ({L:.3f},{y + 0.2:.2f});")
        nn = f"{int(round(n)):,}".replace(",", r"\,")
        l.append(rf"\node[legV,anchor=west] at ({L + 0.1:.3f},{y:.2f}) {{$n = {nn}$}};")
    l.append(r"\draw[otInk,line width=0.8pt] (0,0.35) -- (0,-2.5);")
    l.append(r"\node[leg,anchor=north] at (0.6,-2.62) {$n = \dfrac{M_{\text{chaîne}}}{M_{\text{motif}}}$ ; du plus petit au plus grand};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l), vals


FIGURES["c4_corrige"], POINTS["c4_tri"] = _c4_figure()

# c5 : PHB, polyester de l'acide 3-hydroxybutanoïque
C5 = "-[:30](-[:90]OH)-[:-30]-[:30](=[:90]O)-[:-30]OH"
C5_CH = (r"\cdots-[:30]O-[:-30](-[:-90])-[:30]-[:-30](=[:-90]O)-[:30]O-[:-30](-[:-90])-[:30]-[:-30](=[:-90]O)"
         r"-[:30]\cdots")
C5_V = (r"\cdots-[:30]O-[:-30](-[:-90])-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{O}-[:-30" + VB
        + r"](-[:-90])-[:30]-[:-30](=[:-90]O)-[:30]\cdots")
POINTS["c5"] = dict(monomere=C5, chaine=C5_CH, chaine_v=C5_V, motifs=2)
FIGURES["c5_enonce"] = grille([(C5, r"acide 3-hydroxybutanoïque")], cols=1)
FIGURES["c5_corrige"] = grille([(C5_V, r"en vert, le groupe \textbf{ester} qui relie deux motifs\\"
                                       r"motif \cm{C4H6O2} : $86\ \mathrm{g\cdot mol^{-1}}$\\"
                                       r"monomère \cm{C4H8O3} : $104\ \mathrm{g\cdot mol^{-1}}$\\"
                                       r"$104 - 86 = 18$ : une molécule d'eau\\éliminée par liaison formée")],
                               cols=1, vert=True)

# ====================================================================== épreuve : le plexiglas (PMMA)
MMA = "=[:30](-[:90])-[:-30](=[:-90]O)-[:30]O-[:-30]"
MMA_V = ("=[:30" + VB + "](-[:90])-[:-30" + VB + "](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{O}-[:-30]")
POINTS["ex"] = dict(mma=MMA, mma_v=MMA_V, M_chaine=1.2e5)
FIGURES["ex_enonce"] = grille([(MMA, r"méthacrylate de méthyle (MMA)")], cols=1)
FIGURES["x1_corrige"] = grille([(MMA_V, r"liaison \cm{C=C} (à gauche) et groupe \textbf{ester} (à droite) :\\"
                                        r"C=O et O lié à un carbone, sur le même carbone")], cols=1, vert=True)

# x4 : chaîne de PMMA, un motif encadré
FIGURES["x4_corrige"] = r"""\begin{tikzpicture}
\node[leg] (d0) at (0,0) {$\cdots$};
\node[atome] (m1) at (1.3,0) {\cm{CH2}};
\node[atome] (q1) at (2.9,0) {C};
\node[atome] (m2) at (4.6,0) {\cm{CH2}};
\node[atome] (q2) at (6.2,0) {C};
\node[leg] (d1) at (7.6,0) {$\cdots$};
\node[atome] (h1) at (2.9,0.95) {\cm{CH3}};
\node[atome] (e1) at (2.9,-0.95) {\cm{COO-CH3}};
\node[atome] (h2) at (6.2,0.95) {\cm{CH3}};
\node[atome] (e2) at (6.2,-0.95) {\cm{COO-CH3}};
\draw[liaison] (d0) -- (m1); \draw[liaisonV] (m1) -- (q1); \draw[liaison] (q1) -- (m2); \draw[liaison] (m2) -- (q2); \draw[liaison] (q2) -- (d1);
\draw[liaisonV] (q1) -- (h1); \draw[liaisonV] (q1) -- (e1); \draw[liaison] (q2) -- (h2); \draw[liaison] (q2) -- (e2);
\draw[otGreenDark,line width=0.8pt,rounded corners=3pt,dash pattern=on 3pt off 2pt] (0.62,-1.38) rectangle (3.95,1.38);
\node[legV,anchor=north] at (2.28,-1.48) {un motif : \cm{C5H8O2}, comme le monomère};
\node[leg,anchor=north] at (3.8,-2.05) {la double liaison \cm{C=C} du MMA s'est ouverte pour relier les motifs};
\end{tikzpicture}"""
POINTS["x4"] = dict(motif=r"-CH2-C(CH3)(COO-CH3)-")

# x6 : isomères du MMA ?
X6 = [
    ("=[:30]-[:-30](=[:-90]O)-[:30]O-[:-30]-[:30]", "A"),
    ("-[:30]-[:-30]-[:30](=[:90]O)-[:-30]O-[:30]", "B"),
    ("-[:30]=[:-30](-[:-90])-[:30](=[:90]O)-[:-30]OH", "C"),
    ("=[:30](-[:90])-[:-30](=[:-90]O)-[:30]O-[:-30]-[:30]", "D"),
]
X6_V = [
    (X6[0][0], r"A : \textcolor{otGreenDark}{\cm{C5H8O2}}\\\textcolor{otGreenDark}{isomère (ester)}"),
    (X6[1][0], r"B : \cm{C5H10O2}\\pas isomère"),
    (X6[2][0], r"C : \textcolor{otGreenDark}{\cm{C5H8O2}}\\\textcolor{otGreenDark}{isomère (acide)}"),
    (X6[3][0], r"D : \cm{C6H10O2}\\pas isomère"),
]
POINTS["x6"] = X6
FIGURES["x6_enonce"] = grille(X6, dy=2.6)
FIGURES["x6_corrige"] = grille(X6_V, dy=2.6)
