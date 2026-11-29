# -*- coding: utf-8 -*-
"""Figures de la notion « Probabilités » (MPSI / MP2I).

Style des livres OptiTAB : objets en bleu marine, éléments de réponse en vert
(otGreenDark), pièges et zones écartées en orange.
Toutes les valeurs dessinées (probabilités des chemins, lois, tableaux) sont
calculées ici en Python avec des fractions exactes ; verif_474.py les relit.
Moteur d'arbres pondérés repris de la notion Première 183 (probabilités
conditionnelles), adapté : modes « cours » / « enonce » / « corrige ».
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!14}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otOrangeSoft}{otOrange!28}
\tikzset{
  evt/.style={font=\normalsize, text=otNavy, inner sep=2.4pt},
  branche/.style={otNavy!65, line width=0.8pt, line cap=round},
  brancheV/.style={otGreenDark, line width=1.6pt, line cap=round},
  poids/.style={font=\small, text=otInk, inner sep=1.7pt},
  poidsV/.style={poids, text=otGreenDark},
  issue/.style={font=\small, text=otMuted, anchor=west, inner sep=1.5pt},
  issueV/.style={issue, text=otGreenDark},
  racine/.style={fill=otNavy},
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]},shorten <=2pt,shorten >=2pt},
  flN/.style={otNavy,line width=0.75pt,-{Stealth[length=2.2mm]},shorten <=2pt,shorten >=2pt},
  flv/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]},shorten <=2pt,shorten >=2pt},
  flo/.style={otOrange!85!black,line width=1pt,-{Stealth[length=2.4mm]},shorten <=2pt,shorten >=2pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  titre/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,align=center},
  titreV/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otGreenDark,align=center},
  grad/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=1.2pt},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3.5pt,minimum height=7mm,text=otInk,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreen!16,inner sep=3.5pt,minimum height=7mm,text=otInk,align=center},
  boiteO/.style={draw=otOrange!85!black,line width=0.9pt,rounded corners=2pt,fill=otOrange!16,inner sep=3pt,minimum height=6mm,text=otInk,align=center},
  sommet/.style={circle,draw=otNavy,line width=0.8pt,fill=white,minimum size=7mm,inner sep=0pt},
  sommetV/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreen!22,minimum size=7mm,inner sep=0pt,text=otGreenDark},
  sommetO/.style={circle,draw=otOrange!85!black,line width=1pt,fill=otOrange!22,minimum size=7mm,inner sep=0pt},
  pt/.style={geoPoint,minimum size=4pt},
  ptV/.style={geoPoint,fill=otGreenDark,minimum size=4.6pt},
  ptG/.style={geoPoint,fill=otMuted!70,minimum size=3.6pt},
  tete/.style={font=\normalsize, text=otNavy, inner sep=1pt},
  case/.style={font=\normalsize, text=otInk, inner sep=1pt},
  caseV/.style={case, text=otGreenDark},
  caseG/.style={case, text=otMuted},
}
"""

V = "otGreenDark"
O = "otOrange!85!black"
FIGURES = {}


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# ================================================================ nombres
def frac(x, d=True):
    """Fraction LaTeX (\\dfrac si d, \\frac sinon) ; entier tel quel."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    f = r"\dfrac" if d else r"\frac"
    s = "-" if x < 0 else ""
    return rf"{s}{f}{{{abs(x.numerator)}}}{{{x.denominator}}}"


def dec(x, chiffres=None):
    """Écriture décimale (virgule LaTeX) ; exacte si chiffres est None."""
    if chiffres is None:
        x = Fr(x)
        q = x.denominator
        for f in (2, 5):
            while q % f == 0:
                q //= f
        assert q == 1, f"{x} n'est pas décimal"
        k = 0
        while (x * 10 ** k).denominator != 1:
            k += 1
        s = f"{float(x):.{k}f}"
    else:
        s = f"{float(x):.{chiffres}f}"
    return s.replace(".", "{,}")


# ================================================================ arbres pondérés
def N(nom, p, *enfants, donne=True, vert=False, droite=None, pos=0.5, ancre=None):
    """Nœud : nom (LaTeX sans $), p = probabilité de la branche qui y mène
    (Fraction, ou chaîne LaTeX) ; donne=False : valeur à trouver (« … » dans
    l'énoncé, verte dans le corrigé) ; droite : texte à droite d'une feuille."""
    return {"nom": nom, "p": p, "enfants": list(enfants), "donne": donne, "ancre": ancre,
            "vert": vert, "droite": droite, "pos": pos}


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


def arbre(enfants, mode="corrige", L=2.0, dy=0.9, ecarts=None, ecart_droite="4pt",
          fmt=lambda x: frac(x, False), feuille=lambda pr: "$" + frac(pr, False) + "$", note=None, fpoids=None):
    """Arbre pondéré horizontal. mode : "cours" | "enonce" | "corrige".
    En corrigé, chaque feuille reçoit la probabilité de son chemin (produit
    calculé ici), sauf texte « droite » explicite."""
    racine = {"nom": None, "p": None, "enfants": enfants, "droite": None, "vert": False,
              "donne": True, "pos": 0.5}
    _vert(racine)
    _placer(racine, 0, 0.0, dy, ecarts or {}, L)
    noeuds, aretes, poids, droites = [], [], [], []
    k = [0]
    chemins = []

    def texte_p(c):
        if isinstance(c["p"], str):
            return c["p"]
        if mode == "enonce" and not c["donne"]:
            return r"\ldots"
        return fmt(c["p"])

    def visiter(n, parent_ref, parent_y, prod):
        for c in n["enfants"]:
            k[0] += 1
            nom = f"n{k[0]}"
            noeuds.append(rf"\node[evt] ({nom}) at ({c['x']:.3f},{c['y']:.3f}) {{${c['nom']}$}};")
            st = "brancheV" if (mode in ("cours", "corrige") and c["vert"]) else "branche"
            aretes.append((st, rf"\draw[{st}] {parent_ref} -- ({nom}.west);"))
            ecart = c["y"] - parent_y
            anc = "south east" if ecart > 1e-6 else ("north east" if ecart < -1e-6 else "south")
            if c.get("ancre"):
                anc = c["ancre"]
            if mode == "cours":
                sp = "poidsV" if c["vert"] else "poids"
            elif mode == "corrige" and (not c["donne"] or c["vert"]):
                sp = "poidsV"
            else:
                sp = "poids"
            if texte_p(c) != "":
                fo = f",font={fpoids}" if fpoids else ""
                poids.append(rf"\path {parent_ref} -- ({nom}.west) node[{sp},pos={c['pos']},anchor={anc}{fo}] {{${texte_p(c)}$}};")
            pr = None if (prod is None or isinstance(c["p"], str)) else prod * c["p"]
            if not c["enfants"]:
                chemins.append(pr)
                txt = c["droite"]
                if txt is None and mode == "corrige" and pr is not None:
                    txt = feuille(pr)
                if txt and mode != "enonce":
                    si = "issueV" if (mode == "corrige" or c["vert"]) else "issue"
                    if mode == "corrige" and not c["vert"]:
                        si = "issue"
                    droites.append(rf"\node[{si}, font=\normalsize] at ([xshift={ecart_droite}]{nom}.east) {{{txt}}};")
            visiter(c, f"({nom}.east)", c["y"], pr)

    lignes = [rf"\coordinate (r) at (0,{racine['y']:.3f});"]
    visiter(racine, "(r)", racine["y"], Fr(1))
    lignes += noeuds
    lignes += [a for s, a in aretes if s == "branche"] + [a for s, a in aretes if s == "brancheV"]
    lignes.append(r"\fill[racine] (r) circle (1.9pt);")
    lignes += poids + droites
    if note:
        ymin = min(c for c in _ys(racine))
        lignes.append(rf"\node[noteF,anchor=north] at ({note[0]},{ymin - 0.45:.3f}) {{{note[1]}}};")
    return tikz("\n".join(lignes), "x=1cm,y=1cm"), chemins


def _ys(n):
    out = [n["y"]]
    for c in n["enfants"]:
        out += _ys(c)
    return out


# ================================================================ diagrammes en bâtons
def batons(loi, x0=0.0, y0=0.0, w=6.0, h=2.4, ymax=None, couleur=None, xticks=None,
           yticks=None, fmt_y=lambda t: dec(t), largeur=0.62, trait=False, axe_y=True):
    """loi : dict valeur -> probabilité (Fraction). Bâtons centrés sur les entiers.
    couleur(x) -> 'N' | 'V' | 'O' | 'G'. Renvoie une liste de lignes TikZ."""
    xs = sorted(loi)
    xmin, xmax = xs[0], xs[-1]
    dx = w / (xmax - xmin + 1)
    ymax = ymax or max(loi.values())
    X = lambda x: x0 + (x - xmin + 0.5) * dx
    Y = lambda p: y0 + float(p) / float(ymax) * h
    st = {"N": "fill=otNavy!55,draw=otNavy", "V": "fill=otGreen!75,draw=otGreenDark",
          "O": "fill=otOrange!75,draw=otOrange!85!black", "G": "fill=otMuted!35,draw=otMuted"}
    l = []
    for t in (yticks or []):
        l.append(rf"\draw[otRule,line width=0.4pt] ({x0:.3f},{Y(t):.3f}) -- ({x0 + w:.3f},{Y(t):.3f});")
        if axe_y:
            l.append(rf"\node[grad,anchor=east] at ({x0 - 0.08:.3f},{Y(t):.3f}) {{{fmt_y(t)}}};")
    for x in xs:
        if loi[x] == 0:
            continue
        c = (couleur or (lambda _: "N"))(x)
        if trait:
            col = {"N": "otNavy!80", "V": "otGreenDark", "O": "otOrange!85!black", "G": "otMuted"}[c]
            l.append(rf"\draw[{col},line width=0.9pt,line cap=butt] ({X(x):.3f},{y0:.3f}) -- ({X(x):.3f},{Y(loi[x]):.4f});")
        else:
            a = largeur * dx / 2
            l.append(rf"\fill[{st[c]},line width=0.5pt] ({X(x) - a:.3f},{y0:.3f}) rectangle ({X(x) + a:.3f},{Y(loi[x]):.4f});")
    l.append(rf"\draw[otMuted,line width=0.6pt] ({x0:.3f},{y0:.3f}) -- ({x0 + w + 0.1:.3f},{y0:.3f});")
    if axe_y:
        l.append(rf"\draw[otMuted,line width=0.6pt] ({x0:.3f},{y0:.3f}) -- ({x0:.3f},{y0 + h + 0.15:.3f});")
    for x in (xticks if xticks is not None else xs):
        lab = x[1] if isinstance(x, tuple) else (f"${x}$" if x < 0 else str(x))
        xv = x[0] if isinstance(x, tuple) else x
        l.append(rf"\draw[otMuted,line width=0.5pt] ({X(xv):.3f},{y0:.3f}) -- ({X(xv):.3f},{y0 - 0.06:.3f});")
        l.append(rf"\node[grad,anchor=north] at ({X(xv):.3f},{y0 - 0.08:.3f}) {{{lab}}};")
    return l, X, Y


def loi_binomiale(n, p):
    p = Fr(p)
    return {k: comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)}


# ================================================================ tableaux de lois
def tableau_loi(lignes_t, colonnes_t, cases, marges_l=None, marges_c=None, mode="corrige",
                coin=r"$x \backslash y$", l0=1.25, l=1.3, lm=1.55, h=0.82, titre_l=None, titre_c=None,
                gris=lambda v: False, vert_cases=False):
    """Tableau de loi conjointe : cases[i][j] (LaTeX sans $ ou None = vide),
    marges_l[i] (dernière colonne), marges_c[j] (dernière ligne), coin = total.
    mode "enonce" : cases et marges vides ; "corrige" : marges en vert."""
    nl, nc = len(lignes_t), len(colonnes_t)
    avec_m = marges_l is not None
    larg = l0 + nc * l + (lm if avec_m else 0)
    haut = (nl + 1 + (1 if avec_m else 0)) * h
    o = []
    if avec_m and mode == "corrige":
        xm = l0 + nc * l
        o.append(rf"\fill[otGreen!13] ({xm + 0.05:.3f},{h + 0.05:.3f}) rectangle ({larg - 0.05:.3f},{haut - h - 0.05:.3f});")
        o.append(rf"\fill[otGreen!13] ({l0 + 0.05:.3f},0.05) rectangle ({xm - 0.05:.3f},{h - 0.05:.3f});")
    o.append(rf"\fill[otSky] (0,{haut - h:.3f}) rectangle ({larg:.3f},{haut:.3f});")
    o.append(rf"\draw[otNavy,line width=0.9pt] (0,{haut:.3f}) -- ({larg:.3f},{haut:.3f});")
    o.append(rf"\draw[otNavy,line width=0.6pt] (0,{haut - h:.3f}) -- ({larg:.3f},{haut - h:.3f});")
    for i in range(1, nl):
        y = haut - (i + 1) * h
        o.append(rf"\draw[otRule,line width=0.5pt] (0,{y:.3f}) -- ({larg:.3f},{y:.3f});")
    if avec_m:
        o.append(rf"\draw[otMuted,line width=0.6pt] (0,{h:.3f}) -- ({larg:.3f},{h:.3f});")
    o.append(rf"\draw[otNavy,line width=0.9pt] (0,0) -- ({larg:.3f},0);")
    o.append(rf"\draw[otRule,line width=0.5pt] ({l0:.3f},0) -- ({l0:.3f},{haut:.3f});")
    if avec_m:
        o.append(rf"\draw[otMuted,line width=0.6pt] ({l0 + nc * l:.3f},0) -- ({l0 + nc * l:.3f},{haut:.3f});")
    o.append(rf"\node[tete] at ({l0 / 2:.3f},{haut - h / 2:.3f}) {{{coin}}};")
    for j, t in enumerate(colonnes_t):
        o.append(rf"\node[tete] at ({l0 + (j + 0.5) * l:.3f},{haut - h / 2:.3f}) {{${t}$}};")
    if avec_m:
        o.append(rf"\node[tete] at ({l0 + nc * l + lm / 2:.3f},{haut - h / 2:.3f}) {{{titre_l}}};")
        o.append(rf"\node[tete] at ({l0 / 2:.3f},{h / 2:.3f}) {{{titre_c}}};")
    for i, t in enumerate(lignes_t):
        yc = haut - (i + 1.5) * h
        o.append(rf"\node[tete] at ({l0 / 2:.3f},{yc:.3f}) {{${t}$}};")
        for j in range(nc):
            v = cases[i][j]
            if v is None or mode == "enonce":
                continue
            st = "caseG" if gris(v) else ("caseV" if vert_cases else "case")
            o.append(rf"\node[{st}] at ({l0 + (j + 0.5) * l:.3f},{yc:.3f}) {{${v}$}};")
        if avec_m and mode != "enonce":
            o.append(rf"\node[caseV] at ({l0 + nc * l + lm / 2:.3f},{yc:.3f}) {{${marges_l[i]}$}};")
    if avec_m and mode != "enonce":
        for j in range(nc):
            o.append(rf"\node[caseV] at ({l0 + (j + 0.5) * l:.3f},{h / 2:.3f}) {{${marges_c[j]}$}};")
        o.append(rf"\node[caseV] at ({l0 + nc * l + lm / 2:.3f},{h / 2:.3f}) {{$1$}};")
    return o, larg, haut


# =====================================================================
# COURS
# =====================================================================

# --- 1. La variable S (nombre de piles en trois lancers) : une application
ISSUES3 = ["PPP", "PPF", "PFP", "FPP", "PFF", "FPF", "FFP", "FFF"]
S3 = {w: w.count("P") for w in ISSUES3}


def _va():
    l = []
    pas = 0.5
    ys = [pas * (3.5 - k) for k in range(8)]
    yv = {3: 1.35, 2: 0.45, 1: -0.45, 0: -1.35}
    l.append(r"\draw[otNavy,line width=0.8pt] (0,0) ellipse (1.3 and 2.45);")
    l.append(r"\draw[otNavy,line width=0.8pt] (3.9,0) ellipse (0.45 and 1.9);")
    l.append(r"\node[text=otNavy,anchor=south] at (0,2.48) {$\Omega$};")
    l.append(r"\node[text=otNavy,anchor=south] at (3.9,1.93) {$\{0, 1, 2, 3\}$};")
    for w, y in zip(ISSUES3, ys):
        coul = V if S3[w] == 2 else "otInk"
        txt = "(" + ", ".join(w) + ")"
        l.append(rf"\node[text={coul},inner sep=1pt] (w{w}) at (0,{y:.2f}) {{${txt}$}};")
    for v, y in yv.items():
        coul = V if v == 2 else "otInk"
        l.append(rf"\node[text={coul},inner sep=2pt] (v{v}) at (3.9,{y:.2f}) {{${v}$}};")
    for w in ISSUES3:
        st = "flv" if S3[w] == 2 else "fl"
        l.append(rf"\draw[{st}] (w{w}.east) -- (v{S3[w]}.west);")
    l.append(r"\node[text=otNavy,anchor=south] at (2.35,2.05) {$S$};")
    l.append(r"\node[noteF,anchor=north] at (1.95,-2.6) {chaque issue a une image $S(\omega)$ ;\\en vert, l’événement $(S = 2)$ :\\les issues dont l’image est $2$};")
    return tikz("\n".join(l))


FIGURES["c_va"] = _va()


# --- 2. Probabilités composées : le concours en trois épreuves
def _composees():
    t = [N("E_1", Fr(8, 10),
           N("E_2", Fr(6, 10),
             N("E_3", Fr(9, 10), vert=True, droite=r"$0{,}432$"),
             N(r"\overline{E_3}", Fr(1, 10))),
           N(r"\overline{E_2}", Fr(4, 10))),
         N(r"\overline{E_1}", Fr(2, 10))]
    fig, chemins = arbre(t, "cours", L=1.6, dy=0.85, fmt=lambda x: dec(x),
                         note=(2.6, r"on multiplie le long du chemin vert :\\$0{,}8 \times 0{,}6 \times 0{,}9 = 0{,}432$"))
    return fig, chemins


FIGURES["c_composees"], CHEMINS_COMPOSEES = _composees()


# --- 3. Dépistage : probabilités totales et Bayes
DEP = {"pM": Fr(1, 100), "pT_M": Fr(99, 100), "pT_nM": Fr(2, 100)}


def _depistage():
    pM, a, b = DEP["pM"], DEP["pT_M"], DEP["pT_nM"]
    t = [N("M", pM,
           N("T", a, vert=True, droite=r"$" + dec(pM * a) + "$"),
           N(r"\overline{T}", 1 - a, droite=r"$" + dec(pM * (1 - a)) + "$")),
         N(r"\overline{M}", 1 - pM,
           N("T", b, vert=True, droite=r"$" + dec((1 - pM) * b) + "$"),
           N(r"\overline{T}", 1 - b, droite=r"$" + dec((1 - pM) * (1 - b)) + "$"))]
    return arbre(t, "cours", L=2.0, dy=0.9, ecarts={1: 0.35}, fmt=lambda x: dec(x),
                 note=(2.4, r"en vert, les deux chemins qui mènent à $T$ :\\$P(T) = 0{,}0099 + 0{,}0198 = 0{,}0297$"))


FIGURES["c_depistage"], CHEMINS_DEPISTAGE = _depistage()


# --- 4. Composées, totales ou Bayes ?
def _methode():
    l = []
    lignes = [
        (r"toutes les étapes\\d’un chemin", r"\textbf{composées}\\je multiplie\\le long du chemin"),
        (r"un résultat final,\\atteint par\\plusieurs chemins", r"\textbf{totales}\\j’additionne\\ces chemins"),
        (r"une étape passée,\\sachant le\\résultat observé", r"\textbf{Bayes}\\un chemin divisé\\par la somme\\des chemins"),
    ]
    f = r"\otRegular\fontsize{8.5}{11}\selectfont"
    l.append(r"\node[titre] at (0.0,1.25) {on demande…};")
    l.append(r"\node[titreV] at (3.4,1.25) {la formule};")
    for k, (g, d) in enumerate(lignes):
        y = 0.0 - 2.0 * k
        l.append(rf"\node[boite,text width=2.8cm,minimum height=1.75cm,font={f}] (g{k}) at (0.0,{y:.2f}) {{{g}}};")
        l.append(rf"\node[boiteV,text width=2.8cm,minimum height=1.75cm,font={f}] (d{k}) at (3.4,{y:.2f}) {{{d}}};")
        l.append(rf"\draw[flv] (g{k}.east) -- (d{k}.west);")
    return tikz("\n".join(l))


FIGURES["c_methode"] = _methode()


# --- 5. Lois binomiales
def _binomiales():
    l = []
    panneaux = [(Fr(1, 5), 3.75, r"$\mathcal{B}\left(10, \frac{1}{5}\right)$ : $np = 2$"),
                (Fr(1, 2), 0.0, r"$\mathcal{B}\left(10, \frac{1}{2}\right)$ : $np = 5$")]
    for p, y0, titre in panneaux:
        loi = loi_binomiale(10, p)
        mode = max(loi, key=loi.get)
        b, X, Y = batons(loi, 0, y0, w=5.6, h=2.2, ymax=Fr(32, 100),
                         couleur=lambda x, m=10 * p: "V" if x == m else "N",
                         yticks=[Fr(1, 10), Fr(2, 10), Fr(3, 10)])
        l += b
        l.append(rf"\node[titre,anchor=south west] at (0.1,{y0 + 2.45:.2f}) {{{titre}}};")
    l.append(r"\node[noteF,anchor=north] at (2.8,-0.55) {en vert, la valeur $k = np$,\\qui est l’espérance (partie VI)};")
    return tikz("\n".join(l))


FIGURES["c_binomiale"] = _binomiales()


# --- 6. Tableau de loi conjointe (deux lancers : X = nombre de piles, Y = même côté)
def loi_deux_lancers():
    loi = {}
    for w in ("PP", "PF", "FP", "FF"):
        x, y = w.count("P"), int(w[0] == w[1])
        loi[(x, y)] = loi.get((x, y), 0) + Fr(1, 4)
    return loi


CONJ = loi_deux_lancers()


def _conjointe():
    xs, ys = [0, 1, 2], [0, 1]
    cases = [[frac(CONJ.get((x, y), 0), False) for y in ys] for x in xs]
    ml = [frac(sum(CONJ.get((x, y), 0) for y in ys), False) for x in xs]
    mc = [frac(sum(CONJ.get((x, y), 0) for x in xs), False) for y in ys]
    o, larg, haut = tableau_loi(["X = 0", "X = 1", "X = 2"], ["Y = 0", "Y = 1"], cases, ml, mc,
                                coin="", l0=1.35, l=1.45, lm=1.75,
                                titre_l=r"$P(X = x)$", titre_c=r"$P(Y = y)$", gris=lambda v: v == "0")
    o.append(rf"\node[noteF,anchor=north] at ({larg / 2:.2f},-0.12) {{en vert, les lois marginales :\\on somme chaque ligne\\et chaque colonne}};")
    return tikz("\n".join(o))


FIGURES["c_conjointe"] = _conjointe()


# --- 7. Indépendance deux à deux, mais pas mutuelle
def _deux_a_deux():
    l = []
    evts = [("A", lambda a, b: a == "P", r"pile au 1\textsuperscript{er} lancer", 0.0, 3.5),
            ("B", lambda a, b: b == "P", r"pile au 2\textsuperscript{e} lancer", 3.2, 3.5),
            ("C", lambda a, b: a == b, r"même côté", 0.0, 0.0)]
    c = 1.12
    for nom, f, txt, x0, y0 in evts:
        for i, a in enumerate("PF"):      # colonnes : premier lancer
            for j, b in enumerate("PF"):  # lignes : second lancer
                xx, yy = x0 + i * c, y0 + (1 - j) * c
                if f(a, b):
                    fill = "otGreen!30" if (a, b) == ("P", "P") else "otNavy!16"
                    l.append(rf"\fill[{fill}] ({xx + 0.05:.3f},{yy + 0.05:.3f}) rectangle ({xx + c - 0.05:.3f},{yy + c - 0.05:.3f});")
                l.append(rf"\node[text=otInk] at ({xx + c / 2:.3f},{yy + c / 2:.3f}) {{$({a}, {b})$}};")
        for i in range(3):
            l.append(rf"\draw[otRule,line width=0.5pt] ({x0 + i * c:.3f},{y0:.3f}) -- ({x0 + i * c:.3f},{y0 + 2 * c:.3f});")
            l.append(rf"\draw[otRule,line width=0.5pt] ({x0:.3f},{y0 + i * c:.3f}) -- ({x0 + 2 * c:.3f},{y0 + i * c:.3f});")
        l.append(rf"\node[titre,anchor=south] at ({x0 + c:.3f},{y0 + 2 * c + 0.05:.3f}) {{${nom}$ : {txt}}};")
        l.append(rf"\node[grad,anchor=north] at ({x0 + c:.3f},{y0 - 0.06:.3f}) {{$P({nom}) = \frac{{1}}{{2}}$}};")
    l.append(r"\node[noteF,anchor=north west] at (2.7,2.15) {en vert, l’issue $(P, P)$ :\\c’est $A \cap B$, $A \cap C$,\\$B \cap C$ et $A \cap B \cap C$,\\de probabilité $\frac{1}{4}$,\\et non $\frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} = \frac{1}{8}$};")
    return tikz("\n".join(l))


FIGURES["c_deux_a_deux"] = _deux_a_deux()


# --- 8. Inégalité de Markov : a·1_{x ≥ a} ≤ x
def _markov():
    l = []
    a, xm = 2.0, 5.0
    s = 0.9
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- ({xm * s + 0.3:.2f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,0) -- (0,{4.3 * s:.2f});")
    l.append(rf"\draw[courbe] (0,0) -- ({4.3 * s:.2f},{4.3 * s:.2f});")
    l.append(rf"\draw[otGreenDark,line width=1.6pt] (0,0) -- ({a * s - 0.07:.2f},0);")
    l.append(rf"\draw[otGreenDark,line width=1.6pt] ({a * s:.2f},{a * s:.2f}) -- ({xm * s:.2f},{a * s:.2f});")
    l.append(rf"\draw[guide] ({a * s:.2f},0) -- ({a * s:.2f},{a * s:.2f});")
    l.append(rf"\draw[guide] (0,{a * s:.2f}) -- ({a * s:.2f},{a * s:.2f});")
    l.append(rf"\draw[otGreenDark,fill=white,line width=1pt] ({a * s:.2f},0) circle (2.3pt);")
    l.append(rf"\fill[otGreenDark] ({a * s:.2f},{a * s:.2f}) circle (2.3pt);")
    l.append(rf"\node[grad,anchor=north] at ({a * s:.2f},-0.08) {{$a$}};")
    l.append(rf"\node[grad,anchor=east] at (-0.08,{a * s:.2f}) {{$a$}};")
    l.append(rf"\node[grad,anchor=north east] at (-0.04,-0.04) {{$0$}};")
    l.append(rf"\node[grad,anchor=north west] at ({xm * s + 0.32:.2f},0.02) {{$x$}};")
    l.append(rf"\node[text=otNavy,anchor=south east] at ({3.6 * s:.2f},{3.75 * s:.2f}) {{$y = x$}};")
    l.append(rf"\node[text={V},anchor=north] at ({3.85 * s:.2f},{a * s - 0.1:.2f}) {{$y = a\,\mathbf{{1}}_{{[a, +\infty[}}(x)$}};")
    l.append(rf"\node[noteF,anchor=north] at (2.3,-0.55) {{pour $x \geq 0$, la fonction en escalier (vert)\\reste sous la droite $y = x$ ; appliquée à $X$ :\\$a\,\mathbf{{1}}_{{(X \geq a)}} \leq X$, puis on prend l’espérance}};")
    return tikz("\n".join(l))


FIGURES["c_markov"] = _markov()


# --- 9. Bienaymé-Tchebychev : B(20, 1/2)
BT20 = loi_binomiale(20, Fr(1, 2))
BT20_QUEUE = sum(p for k, p in BT20.items() if abs(k - 10) >= 5)


def _bt():
    l, X, Y = batons(BT20, 0, 0, w=5.6, h=2.6, ymax=Fr(18, 100),
                     couleur=lambda k: "O" if abs(k - 10) >= 5 else "N",
                     xticks=[0, 5, 10, 15, 20], yticks=[Fr(5, 100), Fr(10, 100), Fr(15, 100)])
    # intervalle |k - 10| < 5 en vert sous l'axe
    l.append(rf"\draw[otGreenDark,line width=2.4pt,line cap=butt] ({X(6) - 0.12:.3f},-0.62) -- ({X(14) + 0.12:.3f},-0.62);")
    l.append(rf"\node[noteV,anchor=north] at ({X(10):.3f},-0.7) {{$|X - 10| < 5$}};")
    l.append(rf"\node[titre,anchor=south west] at (0.1,2.75) {{$X \sim \mathcal{{B}}\left(20, \frac{{1}}{{2}}\right)$ : $\mathrm{{E}}(X) = 10$, $\mathrm{{V}}(X) = 5$}};")
    l.append(rf"\node[noteF,anchor=north] at (2.8,-1.2) {{en orange : $|X - 10| \geq 5$, de probabilité\\$\approx {dec(BT20_QUEUE, 3)}$ ; Bienaymé-Tchebychev\\la majore par $\frac{{5}}{{25}} = 0{{,}}2$}};")
    return tikz("\n".join(l))


FIGURES["c_bt"] = _bt()


# --- 10. Loi faible des grands nombres : loi de la fréquence F_n (pièce équilibrée)
def proba_bande(n):
    loi = loi_binomiale(n, Fr(1, 2))
    return sum(p for k, p in loi.items() if abs(Fr(k, n) - Fr(1, 2)) < Fr(1, 10))


LFGN = {n: proba_bande(n) for n in (10, 50, 250)}


def _lfgn():
    l = []
    w, h = 5.6, 1.25
    for k, n in enumerate((10, 50, 250)):
        y0 = -k * 2.45
        loi = loi_binomiale(n, Fr(1, 2))
        ym = max(loi.values())
        xa, xb = 0.4 * w, 0.6 * w
        l.append(rf"\fill[otGreen!12] ({xa:.3f},{y0:.3f}) rectangle ({xb:.3f},{y0 + h + 0.1:.3f});")
        for kk, p in loi.items():
            x = kk / n * w
            yy = y0 + float(p / ym) * h
            if yy - y0 < 0.012:
                continue
            dans = abs(Fr(kk, n) - Fr(1, 2)) < Fr(1, 10)
            col = "otGreenDark" if dans else "otNavy!75"
            lw = {10: 3.2, 50: 1.6, 250: 0.55}[n]
            l.append(rf"\draw[{col},line width={lw}pt,line cap=butt] ({x:.3f},{y0:.3f}) -- ({x:.3f},{yy:.4f});")
        l.append(rf"\draw[otMuted,line width=0.6pt] (0,{y0:.3f}) -- ({w + 0.1:.3f},{y0:.3f});")
        for t, lab in ((0, "0"), (0.4, "0,4"), (0.5, None), (0.6, "0,6"), (1, "1")):
            l.append(rf"\draw[otMuted,line width=0.5pt] ({t * w:.3f},{y0:.3f}) -- ({t * w:.3f},{y0 - 0.06:.3f});")
            if lab:
                l.append(rf"\node[grad,anchor=north] at ({t * w:.3f},{y0 - 0.08:.3f}) {{{lab}}};")
        l.append(rf"\node[titre,anchor=south west] at (0,{y0 + h + 0.12:.3f}) {{$n = {n}$ : $P(|F_n - 0{{,}}5| < 0{{,}}1) \approx {dec(LFGN[n], 3)}$}};")
    l.append(r"\node[noteF,anchor=north] at (2.8,-5.45) {loi de la fréquence $F_n$ des piles\\en $n$ lancers ; en vert, la bande $]0{,}4 \,;\, 0{,}6[$,\\qui capte presque tout quand $n$ grandit\\(chaque diagramme a sa propre échelle)};")
    return tikz("\n".join(l))


FIGURES["c_lfgn"] = _lfgn()


# =====================================================================
# EXERCICES
# =====================================================================

# ---------------------------------------------------------------- nouveau-1 : deux dés à quatre faces
OMEGA1 = [(a, b) for a in range(1, 5) for b in range(1, 5)]
EV1 = {
    "A": {w for w in OMEGA1 if w[0] + w[1] == 5},
    "B": {w for w in OMEGA1 if w[0] == w[1]},
    "C": {w for w in OMEGA1 if 4 in w},
}
LOI_S1 = {s: Fr(sum(1 for w in OMEGA1 if w[0] + w[1] == s), 16) for s in range(2, 9)}
LOI_D1 = {d: Fr(sum(1 for w in OMEGA1 if w[0] - w[1] == d), 16) for d in range(-3, 4)}


def _grille_des(mode):
    c = 0.95
    l = []
    for a in range(1, 5):
        for b in range(1, 5):
            x0, y0 = (a - 1) * c, (b - 1) * c
            if mode == "corrige":
                if (a, b) in EV1["A"]:
                    l.append(rf"\fill[otGreen!35] ({x0 + 0.05:.3f},{y0 + 0.05:.3f}) rectangle ({x0 + c - 0.05:.3f},{y0 + c - 0.05:.3f});")
                if (a, b) in EV1["B"]:
                    l.append(rf"\fill[otNavy!18] ({x0 + 0.05:.3f},{y0 + 0.05:.3f}) rectangle ({x0 + c - 0.05:.3f},{y0 + c - 0.05:.3f});")
                if (a, b) in EV1["C"]:
                    l.append(rf"\draw[otOrange!85!black,line width=1.3pt] ({x0 + 0.1:.3f},{y0 + 0.1:.3f}) rectangle ({x0 + c - 0.1:.3f},{y0 + c - 0.1:.3f});")
            l.append(rf"\node[font=\small,text=otInk] at ({x0 + c / 2:.3f},{y0 + c / 2:.3f}) {{$({a}, {b})$}};")
    for k in range(5):
        l.append(rf"\draw[otRule,line width=0.5pt] ({k * c:.3f},0) -- ({k * c:.3f},{4 * c:.3f});")
        l.append(rf"\draw[otRule,line width=0.5pt] (0,{k * c:.3f}) -- ({4 * c:.3f},{k * c:.3f});")
    for k in range(1, 5):
        l.append(rf"\node[grad,anchor=north] at ({(k - 0.5) * c:.3f},-0.08) {{${k}$}};")
        l.append(rf"\node[grad,anchor=east] at (-0.08,{(k - 0.5) * c:.3f}) {{${k}$}};")
    l.append(rf"\node[titre,anchor=north] at ({2 * c:.3f},-0.5) {{dé rouge : $X_1$}};")
    l.append(rf"\node[titre,anchor=south,rotate=90] at (-0.5,{2 * c:.3f}) {{dé bleu : $X_2$}};")
    if mode == "corrige":
        l.append(rf"\node[noteF,anchor=north] at ({2 * c:.3f},-1.0) {{en vert : $A = (S = 5)$ ; en bleu : $B = (X_1 = X_2)$ ;\\encadrées en orange : les $7$ issues de $C$}};")
    return tikz("\n".join(l))


FIGURES["n1_omega"] = _grille_des("enonce")
FIGURES["n1_evenements"] = _grille_des("corrige")


def _lois_n1():
    l = []
    w, h = 5.25, 1.7
    yt = [Fr(1, 16), Fr(2, 16), Fr(3, 16), Fr(4, 16)]
    b, X, Y = batons(LOI_S1, 0, 3.05, w=w, h=h, ymax=Fr(4, 16), couleur=lambda s: "V",
                     yticks=yt, fmt_y=lambda t: f"${int(t * 16)}$")
    l += b
    l.append(rf"\node[titre,anchor=south west] at (0.05,{3.05 + h + 0.18:.2f}) {{loi de $S$ (probabilités en seizièmes)}};")
    b2, X2, Y2 = batons(LOI_D1, 0, 0, w=w, h=h, ymax=Fr(4, 16), couleur=lambda d: "N",
                        yticks=yt, fmt_y=lambda t: f"${int(t * 16)}$")
    l += b2
    l.append(rf"\node[titre,anchor=south west] at (0.05,{h + 0.18:.2f}) {{loi de $D = X_1 - X_2$}};")
    xm = X(5)
    for y0 in (0, 3.05):
        l.append(rf"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] ({xm:.3f},{y0:.3f}) -- ({xm:.3f},{y0 + h + 0.05:.3f});")
    l.append(rf"\node[noteF,anchor=north] at ({w / 2:.2f},-0.6) {{même forme, décalée de $5$ : $D + 5 \sim S$ ;\\symétrie par rapport à $5$ : $10 - S \sim S$}};")
    return tikz("\n".join(l))


FIGURES["n1_lois"] = _lois_n1()


# ---------------------------------------------------------------- nouveau-2 : urne de Pólya
def polya_suite(couleurs):
    """Probabilité exacte d'une suite de tirages (chaîne 'RRB'…) par les probabilités composées."""
    r, b, pr = 1, 1, Fr(1)
    for c in couleurs:
        if c == "R":
            pr *= Fr(r, r + b)
            r += 1
        else:
            pr *= Fr(b, r + b)
            b += 1
    return pr


def _polya(mode):
    def noeud(prefixe, profondeur):
        r = 1 + prefixe.count("R")
        b = 1 + prefixe.count("B")
        enfants = []
        for c in "RB":
            p = Fr(r if c == "R" else b, r + b)
            nom = (r"R_{%d}" if c == "R" else r"B_{%d}") % (len(prefixe) + 1)
            suite = prefixe + c
            sous = noeud(suite, profondeur + 1) if profondeur < 2 else []
            vert = (len(suite) == 3 and suite.count("R") == 2)
            enfants.append(N(nom, p if mode != "enonce" else "", *sous, vert=vert, donne=False))
        return enfants

    if mode == "enonce":
        fig, _ = arbre(noeud("", 0), "enonce", L=1.75, dy=0.8)
        return fig
    fig, ch = arbre(noeud("", 0), "corrige", L=1.75, dy=1.12, ecarts={1: 0.25}, fmt=lambda x: frac(x, True),
                    feuille=lambda pr: "$" + frac(pr, True) + "$", fpoids=r"\normalsize",
                    note=(2.6, r"en vert, les trois suites à deux rouges :\\chacune a la probabilité $\frac{1}{12}$"))
    return fig


FIGURES["n2_arbre_enonce"] = _polya("enonce")
FIGURES["n2_arbre"] = _polya("corrige")


def _polya_compare():
    l = []
    n = 10
    uni = {k: Fr(1, n + 1) for k in range(n + 1)}
    bino = loi_binomiale(n, Fr(1, 2))
    yt = [Fr(1, 10), Fr(2, 10)]
    b, X, Y = batons(uni, 0, 3.1, w=5.3, h=1.9, ymax=Fr(25, 100), couleur=lambda k: "V", yticks=yt)
    l += b
    l.append(r"\node[titre,anchor=south west] at (0.05,5.15) {urne de Pólya : loi uniforme};")
    b, X, Y = batons(bino, 0, 0, w=5.3, h=1.9, ymax=Fr(25, 100), couleur=lambda k: "N", yticks=yt)
    l += b
    l.append(r"\node[titre,anchor=south west] at (0.05,2.05) {avec remise : loi $\mathcal{B}\left(10, \frac{1}{2}\right)$};")
    l.append(r"\node[noteF,anchor=north] at (2.65,-0.55) {loi de $N_{10}$ : même espérance $5$,\\mais la binomiale se concentre\\autour de $5$, pas la loi uniforme};")
    return tikz("\n".join(l))


FIGURES["n2_compare"] = _polya_compare()


# ---------------------------------------------------------------- nouveau-3 : les trois portes
def _portes():
    t = [N("V = 1", Fr(1, 3), N("H = 2", Fr(1, 2), donne=False), N("H = 3", Fr(1, 2), vert=True, donne=False), donne=False),
         N("V = 2", Fr(1, 3), N("H = 3", Fr(1), vert=True, donne=False), donne=False, ancre="south", pos=0.62),
         N("V = 3", Fr(1, 3), N("H = 2", Fr(1), donne=False), donne=False)]
    return arbre(t, "corrige", L=2.05, dy=1.05, ecarts={1: 0.3}, fmt=lambda x: frac(x, True),
                 feuille=lambda pr: "$" + frac(pr, True) + "$", fpoids=r"\normalsize",
                 note=(2.2, r"en vert, les chemins qui mènent à $(H = 3)$ :\\$P(H = 3) = \frac{1}{6} + \frac{1}{3} = \frac{1}{2}$"))


FIGURES["n3_arbre"], CHEMINS_PORTES = _portes()


def _portes_hasard():
    t = [N("V = 1", Fr(1, 3), N("H = 2", Fr(1, 2)), N("H = 3", Fr(1, 2), vert=True)),
         N("V = 2", Fr(1, 3), N("H = 2", Fr(1, 2)), N("H = 3", Fr(1, 2), vert=True)),
         N("V = 3", Fr(1, 3), N("H = 2", Fr(1, 2)),
           N("H = 3", Fr(1, 2), droite=r"\textcolor{otOrange!85!black}{$\dfrac{1}{6}$}"))]
    return arbre(t, "corrige", L=2.05, dy=0.95, ecarts={1: 0.3}, fmt=lambda x: frac(x, True),
                 feuille=lambda pr: "$" + frac(pr, True) + "$", fpoids=r"\normalsize",
                 note=(2.2, r"l’animateur ouvre au hasard ; on observe\\« porte $3$, chèvre » : seuls les deux\\chemins verts restent (en orange :\\la porte $3$ révèle la voiture)"))


FIGURES["n3_hasard"], CHEMINS_HASARD = _portes_hasard()


# ---------------------------------------------------------------- nouveau-4 : surréservation
LOI4 = loi_binomiale(52, Fr(9, 10))


def _surres():
    loi = {k: LOI4[k] for k in range(36, 53)}
    b, X, Y = batons(loi, 0, 0, w=5.3, h=2.5, ymax=Fr(20, 100),
                     couleur=lambda k: "V" if k == 47 else ("O" if k >= 51 else "N"),
                     xticks=[36, 40, 44, 47, 51], yticks=[Fr(5, 100), Fr(10, 100), Fr(15, 100)])
    l = b
    l.append(r"\node[titre,anchor=south west] at (0.05,2.7) {$X \sim \mathcal{B}(52\,;\,0{,}9)$, pour $k \geq 36$};")
    l.append(r"\node[noteF,anchor=north] at (2.65,-0.55) {en vert, la valeur la plus probable,\\$k = 47$ ; en orange, la surréservation\\$X \geq 51$};")
    return tikz("\n".join(l))


FIGURES["n4_loi"] = _surres()


# ---------------------------------------------------------------- nouveau-5 : fiabilité d'un réseau
def _lien(l, nom, x, y, txt, st="lien"):
    l.append(rf"\node[{st}] ({nom}) at ({x:.2f},{y:.2f}) {{${txt}$}};")


TIKZ_LIENS = r"""lien/.style={draw=otNavy,line width=0.8pt,fill=white,minimum width=8mm,minimum height=5.5mm,inner sep=1pt,font=\small,text=otInk},
lienV/.style={draw=otGreenDark,line width=1pt,fill=otGreen!18,minimum width=8mm,minimum height=5.5mm,inner sep=1pt,font=\small,text=otInk},
borne/.style={circle,draw=otNavy,fill=otNavy,minimum size=5pt,inner sep=0pt},
fil/.style={otNavy,line width=0.9pt},
filV/.style={otGreenDark,line width=1.1pt}"""


def _montages():
    l = [r"\tikzset{" + TIKZ_LIENS + "}"]
    # (a) série
    y = 0
    l.append(rf"\node[borne] (Ea) at (0,{y}) {{}};")
    l.append(rf"\node[borne] (Sa) at (4.4,{y}) {{}};")
    _lien(l, "a1", 1.45, y, "L_1")
    _lien(l, "a2", 2.95, y, "L_2")
    l.append(r"\draw[fil] (Ea) -- (a1) -- (a2) -- (Sa);")
    l.append(rf"\node[titre,anchor=east] at (-0.35,{y}) {{(a)}};")
    # (b) parallèle
    y = -1.55
    l.append(rf"\node[borne] (Eb) at (0,{y}) {{}};")
    l.append(rf"\node[borne] (Sb) at (4.4,{y}) {{}};")
    _lien(l, "b1", 2.2, y + 0.5, "L_1")
    _lien(l, "b2", 2.2, y - 0.5, "L_2")
    l.append(rf"\draw[fil] (Eb) |- (b1) -| (Sb);")
    l.append(rf"\draw[fil] (Eb) |- (b2) -| (Sb);")
    l.append(rf"\node[titre,anchor=east] at (-0.35,{y}) {{(b)}};")
    # (c) deux branches
    y = -3.55
    l.append(rf"\node[borne] (Ec) at (0,{y}) {{}};")
    l.append(rf"\node[borne] (Sc) at (4.4,{y}) {{}};")
    _lien(l, "c1", 1.45, y + 0.55, "L_1")
    _lien(l, "c2", 2.95, y + 0.55, "L_2")
    _lien(l, "c3", 1.45, y - 0.55, "L_3")
    _lien(l, "c4", 2.95, y - 0.55, "L_4")
    l.append(r"\draw[fil] (Ec) |- (c1) -- (c2) -| (Sc);")
    l.append(r"\draw[fil] (Ec) |- (c3) -- (c4) -| (Sc);")
    l.append(rf"\node[titre,anchor=east] at (-0.35,{y}) {{(c)}};")
    for E, S, y in (("Ea", "Sa", 0), ("Eb", "Sb", -1.55), ("Ec", "Sc", -3.55)):
        l.append(rf"\node[text=otNavy,anchor=south east] at ({E}.north west) {{$E$}};")
        l.append(rf"\node[text=otNavy,anchor=south west] at ({S}.north east) {{$S$}};")
    return tikz("\n".join(l))


FIGURES["n5_montages"] = _montages()


def _pont(corrige=False):
    l = [r"\tikzset{" + TIKZ_LIENS + "}"]
    l.append(r"\node[borne] (E) at (0,0) {};")
    l.append(r"\node[borne] (S) at (5,0) {};")
    l.append(r"\node[borne] (M1) at (2.5,1.3) {};")
    l.append(r"\node[borne] (M2) at (2.5,-1.3) {};")
    _lien(l, "l1", 1.25, 0.65 + 0.0, "L_1")
    _lien(l, "l2", 3.75, 0.65, "L_2")
    _lien(l, "l3", 1.25, -0.65, "L_3")
    _lien(l, "l4", 3.75, -0.65, "L_4")
    _lien(l, "l5", 2.5, 0, "L_5")
    l.append(r"\draw[fil] (E) -- (l1) -- (M1) -- (l2) -- (S);")
    l.append(r"\draw[fil] (E) -- (l3) -- (M2) -- (l4) -- (S);")
    l.append(r"\draw[fil] (M1) -- (l5) -- (M2);")
    l.append(r"\node[text=otNavy,anchor=east] at ([xshift=-2pt]E.west) {$E$};")
    l.append(r"\node[text=otNavy,anchor=west] at ([xshift=2pt]S.east) {$S$};")
    l.append(r"\node[text=otNavy,anchor=south] at ([yshift=2pt]M1.north) {$M_1$};")
    l.append(r"\node[text=otNavy,anchor=north] at ([yshift=-2pt]M2.south) {$M_2$};")
    l.append(r"\node[noteF,anchor=north] at (2.5,-1.95) {(d) le pont : la liaison $L_5$ relie\\les milieux $M_1$ et $M_2$ des deux branches};")
    return tikz("\n".join(l))


FIGURES["n5_pont"] = _pont()


def _pont_cas():
    l = [r"\tikzset{" + TIKZ_LIENS + "}"]
    # cas 1 : L5 fonctionne → (L1 ∥ L3) puis (L2 ∥ L4)
    y = 0
    l.append(rf"\node[borne] (E1) at (0,{y}) {{}};")
    l.append(rf"\node[borne] (M) at (2.4,{y}) {{}};")
    l.append(rf"\node[borne] (S1) at (4.8,{y}) {{}};")
    _lien(l, "a1", 1.2, y + 0.5, "L_1", "lienV")
    _lien(l, "a3", 1.2, y - 0.5, "L_3", "lienV")
    _lien(l, "a2", 3.6, y + 0.5, "L_2", "lienV")
    _lien(l, "a4", 3.6, y - 0.5, "L_4", "lienV")
    l.append(r"\draw[filV] (E1) |- (a1) -| (M);")
    l.append(r"\draw[filV] (E1) |- (a3) -| (M);")
    l.append(r"\draw[filV] (M) |- (a2) -| (S1);")
    l.append(r"\draw[filV] (M) |- (a4) -| (S1);")
    l.append(rf"\node[titreV,anchor=south] at (2.4,{y + 0.9:.2f}) {{si $L_5$ fonctionne : $M_1$ et $M_2$ reliés}};")
    l.append(rf"\node[noteV,anchor=north] at (2.4,{y - 0.85:.2f}) {{probabilité $(2p - p^2)^2$}};")
    # cas 2 : L5 en panne → montage (c)
    y = -3.0
    l.append(rf"\node[borne] (E2) at (0,{y}) {{}};")
    l.append(rf"\node[borne] (S2) at (4.8,{y}) {{}};")
    _lien(l, "b1", 1.6, y + 0.5, "L_1", "lienV")
    _lien(l, "b2", 3.2, y + 0.5, "L_2", "lienV")
    _lien(l, "b3", 1.6, y - 0.5, "L_3", "lienV")
    _lien(l, "b4", 3.2, y - 0.5, "L_4", "lienV")
    l.append(r"\draw[filV] (E2) |- (b1) -- (b2) -| (S2);")
    l.append(r"\draw[filV] (E2) |- (b3) -- (b4) -| (S2);")
    l.append(rf"\node[titreV,anchor=south] at (2.4,{y + 0.9:.2f}) {{si $L_5$ est en panne : montage (c)}};")
    l.append(rf"\node[noteV,anchor=north] at (2.4,{y - 0.85:.2f}) {{probabilité $2p^2 - p^4$}};")
    return tikz("\n".join(l))


FIGURES["n5_pont_cas"] = _pont_cas()


# ---------------------------------------------------------------- nouveau-6 : couple (X, Y ≤ X)
CONJ6 = {(i, j): (Fr(1, 4 * i) if j <= i else Fr(0)) for i in range(1, 5) for j in range(1, 5)}
LOI_Y6 = {j: sum(CONJ6[(i, j)] for i in range(1, 5)) for j in range(1, 5)}


def _tableau6(mode, marges):
    cases = [[frac(CONJ6[(i, j)], False) for j in range(1, 5)] for i in range(1, 5)]
    lt = [f"X = {i}" for i in range(1, 5)]
    ct = [f"Y = {j}" for j in range(1, 5)]
    if marges:
        ml = [frac(Fr(1, 4), False)] * 4
        mc = [frac(LOI_Y6[j], False) for j in range(1, 5)]
        o, larg, haut = tableau_loi(lt, ct, cases, ml, mc, mode=mode, coin="", l0=1.12, l=1.0, lm=1.28,
                                    titre_l=r"$P(X = i)$", titre_c=r"$P(Y = j)$", gris=lambda v: v == "0")
        o.append(rf"\node[noteF,anchor=north] at ({larg / 2:.2f},-0.12) {{en vert, les lois marginales ; la loi de $Y$\\s’obtient en sommant chaque colonne}};")
    else:
        o, larg, haut = tableau_loi(lt, ct, cases, None, None, mode=mode, coin="", l0=1.3, l=1.25,
                                    gris=lambda v: v == "0", vert_cases=(mode == "corrige"))
        if mode == "corrige":
            o.append(rf"\node[noteF,anchor=north] at ({larg / 2:.2f},-0.12) {{$P(X = i, Y = j) = \frac{{1}}{{4i}}$ si $j \leq i$, $0$ sinon}};")
    return tikz("\n".join(o))


FIGURES["n6_tableau_enonce"] = _tableau6("enonce", False)
FIGURES["n6_tableau"] = _tableau6("corrige", False)
FIGURES["n6_marges"] = _tableau6("corrige", True)


# ---------------------------------------------------------------- nouveau-7 : urnes d'Ehrenfest (N = 4)
N7 = 4


def ehrenfest_lois(N, x0, n_max):
    """Lois exactes de X_0, …, X_n_max (formule des probabilités totales)."""
    lois = [{k: Fr(int(k == x0)) for k in range(N + 1)}]
    for _ in range(n_max):
        a = lois[-1]
        b = {}
        for k in range(N + 1):
            v = Fr(0)
            if k - 1 >= 0:
                v += Fr(N - k + 1, N) * a[k - 1]
            if k + 1 <= N:
                v += Fr(k + 1, N) * a[k + 1]
            b[k] = v
        lois.append(b)
    return lois


LOIS7 = ehrenfest_lois(N7, 0, 4)


def _graphe7(corrige):
    l = []
    dx = 1.3
    for k in range(N7 + 1):
        l.append(rf"\node[sommet] (s{k}) at ({k * dx:.2f},0) {{${k}$}};")
    for k in range(N7):
        st = "flv" if corrige else "flN"
        l.append(rf"\draw[{st}] (s{k}) to[bend left=38] (s{k + 1});")
        l.append(rf"\draw[{st}] (s{k + 1}) to[bend left=38] (s{k});")
        if corrige:
            up = Fr(N7 - k, N7)
            down = Fr(k + 1, N7)
            l.append(rf"\node[text={V},anchor=south] at ({(k + 0.5) * dx:.2f},0.62) {{${frac(up, True)}$}};")
            l.append(rf"\node[text={V},anchor=north] at ({(k + 0.5) * dx:.2f},-0.62) {{${frac(down, True)}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({2 * dx:.2f},-1.75) {{état $k$ : nombre de boules dans $A$ ($N = 4$) ;\\en haut, une boule de $B$ passe dans $A$}};")
    return tikz("\n".join(l))


FIGURES["n7_graphe_enonce"] = _graphe7(False)
FIGURES["n7_graphe"] = _graphe7(True)


def _lois7():
    l = []
    w, h = 2.55, 1.35
    pos = {1: (0, 2.55), 2: (3.25, 2.55), 3: (0, 0), 4: (3.25, 0)}
    for n, (x0, y0) in pos.items():
        loi = LOIS7[n]
        b, X, Y = batons(loi, x0, y0, w=w, h=h, ymax=Fr(1), couleur=lambda k: "V",
                         yticks=[Fr(1, 2), Fr(1)] if n in (1, 3) else [Fr(1, 2), Fr(1)],
                         fmt_y=lambda t: "1" if t == 1 else r"$\frac{1}{2}$", axe_y=(n in (1, 3)))
        l += b
        l.append(rf"\node[titre,anchor=south] at ({x0 + w / 2:.2f},{y0 + h + 0.12:.2f}) {{loi de $X_{n}$}};")
    l.append(r"\node[noteF,anchor=north] at (2.9,-0.55) {départ $X_0 = 0$ : la parité de $X_n$ alterne,\\les lois ne se stabilisent pas};")
    return tikz("\n".join(l))


FIGURES["n7_lois"] = _lois7()


# ---------------------------------------------------------------- nouveau-8 : bornes de Markov et Tchebychev
LOI8 = loi_binomiale(100, Fr(1, 5))
EXACT8 = {
    "P(X>=50)": sum(p for k, p in LOI8.items() if k >= 50),
    "P(|X-20|>=10)": sum(p for k, p in LOI8.items() if abs(k - 20) >= 10),
    "P(X>=24)": sum(p for k, p in LOI8.items() if k >= 24),
}


def _n8():
    loi = {k: LOI8[k] for k in range(0, 41)}
    b, X, Y = batons(loi, 0, 0, w=5.3, h=2.4, ymax=Fr(11, 100),
                     couleur=lambda k: "O" if abs(k - 20) >= 10 else "N",
                     xticks=[0, 10, 20, 30, 40], yticks=[Fr(5, 100), Fr(10, 100)])
    l = b
    l.append(rf"\draw[otGreenDark,line width=2.4pt,line cap=butt] ({X(11) - 0.06:.3f},-0.62) -- ({X(29) + 0.06:.3f},-0.62);")
    l.append(rf"\node[noteV,anchor=north] at ({X(20):.3f},-0.7) {{$10 < X < 30$}};")
    l.append(r"\node[titre,anchor=south west] at (0.05,2.6) {$X \sim \mathcal{B}\left(100, \frac{1}{5}\right)$, $\mathrm{V}(X) = 16$};")
    l.append(rf"\node[noteF,anchor=north] at (2.65,-1.2) {{en orange : $|X - 20| \geq 10$,\\de probabilité $\approx {dec(EXACT8['P(|X-20|>=10)'], 4)}$,\\bien moins que la borne $0{{,}}16$}};")
    return tikz("\n".join(l))


FIGURES["n8_binomiale"] = _n8()


# ---------------------------------------------------------------- nouveau-9 : records d'une permutation
SIGMA9 = (3, 1, 5, 4, 7, 2, 8, 6)


def records(s):
    m, out = 0, []
    for k, v in enumerate(s, start=1):
        if v > m:
            out.append(k)
            m = v
    return out


def _perm9(corrige):
    l = []
    w = 0.62
    rec = records(SIGMA9)
    for k, v in enumerate(SIGMA9, start=1):
        x = (k - 1) * 0.78
        st = "fill=otGreen!75,draw=otGreenDark" if (corrige and k in rec) else "fill=otNavy!45,draw=otNavy"
        l.append(rf"\fill[{st},line width=0.5pt] ({x:.2f},0) rectangle ({x + w:.2f},{v * 0.36:.2f});")
        l.append(rf"\node[grad,anchor=north] at ({x + w / 2:.2f},-0.06) {{${k}$}};")
        col = V if (corrige and k in rec) else "otInk"
        l.append(rf"\node[font=\small,text={col},anchor=south] at ({x + w / 2:.2f},{v * 0.36 + 0.02:.2f}) {{${v}$}};")
    l.append(r"\draw[otMuted,line width=0.6pt] (-0.1,0) -- (6.2,0);")
    l.append(r"\node[titre,anchor=north] at (3.05,-0.45) {rang $k$ dans la file ; au-dessus : $\sigma(k)$};")
    if corrige:
        l.append(r"\node[noteV,anchor=north] at (3.05,-0.95) {records (en vert) aux rangs $1$, $3$, $5$, $7$};")
    return tikz("\n".join(l))


FIGURES["n9_perm_enonce"] = _perm9(False)
FIGURES["n9_perm"] = _perm9(True)


# ---------------------------------------------------------------- nouveau-10 : Monte-Carlo
N10 = 10


def _grille10():
    l = []
    c = 0.52
    D = [(i, j) for i in range(1, N10 + 1) for j in range(1, N10 + 1) if i * i + j * j <= N10 * N10]
    l.append(rf"\draw[otGreen!60,line width=1.2pt] ({N10 * c:.3f},0) arc (0:90:{N10 * c:.3f});")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({(N10 + 0.8) * c:.3f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{(N10 + 0.8) * c:.3f});")
    for i in range(1, N10 + 1):
        for j in range(1, N10 + 1):
            st = "ptV" if (i, j) in D else "ptG"
            l.append(rf"\node[{st}] at ({i * c:.3f},{j * c:.3f}) {{}};")
    for t in (1, 5, 10):
        l.append(rf"\node[grad,anchor=north] at ({t * c:.3f},-0.06) {{${t}$}};")
        l.append(rf"\node[grad,anchor=east] at (-0.06,{t * c:.3f}) {{${t}$}};")
    l.append(rf"\node[grad,anchor=north east] at (-0.04,-0.04) {{$0$}};")
    l.append(rf"\node[noteF,anchor=north] at ({N10 * c / 2:.2f},-0.5) {{$N = 10$ : en vert, les ${len(D)}$ points de $D$,\\sous l’arc de cercle de rayon $N$ ; $p = {dec(Fr(len(D), N10 ** 2))}$}};")
    return tikz("\n".join(l)), len(D)


FIGURES["n10_grille"], CARD_D10 = _grille10()


# ---------------------------------------------------------------- nouveau-11 : marche aléatoire
PAS11 = (1, 1, -1, -1, -1, 1, 1, 1, -1, -1, -1, -1, 1, -1, 1, 1, 1, 1, -1, -1)
POS11 = [0]
for _e in PAS11:
    POS11.append(POS11[-1] + _e)
RETOURS11 = [k for k in range(1, len(POS11)) if POS11[k] == 0]


def _marche(corrige):
    l = []
    sx, sy = 0.265, 0.42
    n = len(PAS11)
    for y in range(-3, 4):
        if y:
            l.append(rf"\draw[otRule,line width=0.4pt] (0,{y * sy:.3f}) -- ({n * sx:.3f},{y * sy:.3f});")
    for k in range(2, n + 1, 2):
        l.append(rf"\draw[otRule,line width=0.4pt] ({k * sx:.3f},{-3 * sy:.3f}) -- ({k * sx:.3f},{3 * sy:.3f});")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({(n + 1.2) * sx:.3f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,{-3.4 * sy:.3f}) -- (0,{3.6 * sy:.3f});")
    pts = " -- ".join(f"({k * sx:.3f},{s * sy:.3f})" for k, s in enumerate(POS11))
    l.append(rf"\draw[otNavy,line width=1.2pt,line join=round] {pts};")
    for k, s in enumerate(POS11):
        if corrige and k in RETOURS11:
            l.append(rf"\node[ptV,minimum size=6pt] at ({k * sx:.3f},{s * sy:.3f}) {{}};")
        else:
            l.append(rf"\node[pt,minimum size=3.2pt] at ({k * sx:.3f},{s * sy:.3f}) {{}};")
    for k in (4, 8, 12, 16, 20):
        l.append(rf"\node[grad,anchor=north] at ({k * sx:.3f},{-3 * sy - 0.05:.3f}) {{${k}$}};")
    for y in (-3, -2, -1, 1, 2, 3):
        l.append(rf"\node[grad,anchor=east] at (-0.06,{y * sy:.3f}) {{${y}$}};")
    l.append(rf"\node[grad,anchor=north west] at ({(n + 1.25) * sx:.3f},0.02) {{$k$}};")
    l.append(rf"\node[grad,anchor=south west] at (0.05,{3.6 * sy:.3f}) {{$S_k$}};")
    if corrige:
        r = ", ".join(f"${k}$" for k in RETOURS11)
        l.append(rf"\node[noteV,anchor=north] at ({n * sx / 2:.2f},{-3 * sy - 0.5:.3f}) {{retours en $0$ aux instants {r}}};")
    else:
        l.append(rf"\node[noteF,anchor=north] at ({n * sx / 2:.2f},{-3 * sy - 0.5:.3f}) {{une trajectoire de $20$ pas}};")
    return tikz("\n".join(l))


FIGURES["n11_marche_enonce"] = _marche(False)
FIGURES["n11_marche"] = _marche(True)


# ---------------------------------------------------------------- nouveau-12 : graphe aléatoire
import math as _m

POS12 = {k: (1.75 * _m.cos(_m.pi / 2 + 2 * _m.pi * (k - 1) / 7), 1.75 * _m.sin(_m.pi / 2 + 2 * _m.pi * (k - 1) / 7)) for k in range(1, 8)}
ARETES12 = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 6), (3, 6), (5, 6), (6, 7), (1, 7), (2, 5)]


def triangles(aretes, n):
    E = {frozenset(e) for e in aretes}
    return [t for t in combinations(range(1, n + 1), 3)
            if all(frozenset(p) in E for p in combinations(t, 2))]


TRIANGLES12 = triangles(ARETES12, 7)


def _graphe12(corrige):
    l = []
    tri_aretes = {frozenset(p) for t in TRIANGLES12 for p in combinations(t, 2)}
    for k, (x, y) in POS12.items():
        st = "sommetV" if (corrige and any(k in t for t in TRIANGLES12)) else "sommet"
        l.append(rf"\node[{st},minimum size=6.5mm] (v{k}) at ({x:.3f},{y:.3f}) {{${k}$}};")
    for a, b in ARETES12:
        st = "otGreenDark,line width=1.6pt" if (corrige and frozenset((a, b)) in tri_aretes) else "otNavy,line width=0.9pt"
        l.append(rf"\draw[{st}] (v{a}) -- (v{b});")
    if corrige:
        tt = " et ".join(r"$\{" + ", ".join(map(str, t)) + r"\}$" for t in TRIANGLES12)
        l.append(rf"\node[noteV,anchor=north] at (0,-2.15) {{triangles : {tt}, donc $T = {len(TRIANGLES12)}$}};")
    else:
        l.append(r"\node[noteF,anchor=north] at (0,-2.15) {un graphe possible pour $n = 7$};")
    return tikz("\n".join(l))


FIGURES["n12_graphe_enonce"] = _graphe12(False)
FIGURES["n12_graphe"] = _graphe12(True)


def _paires12():
    l = []
    # deux triangles avec une arête commune
    P = {"i": (0.9, 1.6), "j": (0.9, 0.0), "k": (0.0, 0.8), "l": (1.8, 0.8)}
    for s, (x, y) in P.items():
        l.append(rf"\node[sommet,minimum size=6mm] ({s}) at ({x},{y}) {{${s}$}};")
    l.append(r"\draw[otGreenDark,line width=1.3pt] (i) -- (k) -- (j);")
    l.append(r"\draw[otGreenDark,line width=1.3pt] (i) -- (l) -- (j);")
    l.append(r"\draw[otOrange!85!black,line width=2pt] (i) -- (j);")
    l.append(r"\node[noteF,anchor=north] at (0.9,-0.5) {une arête\\commune : $5$ arêtes,\\probabilité $p^5$};")
    # deux triangles avec un seul sommet commun
    dx = 3.3
    Q = {"a": (dx + 0.9, 0.8), "b": (dx, 1.6), "c": (dx, 0.0), "d": (dx + 1.8, 1.6), "e": (dx + 1.8, 0.0)}
    for s, (x, y) in Q.items():
        l.append(rf"\node[sommet,minimum size=6mm] ({s}) at ({x},{y}) {{${s}$}};")
    l.append(r"\draw[otNavy,line width=1.2pt] (a) -- (b) -- (c) -- (a);")
    l.append(r"\draw[otNavy,line width=1.2pt] (a) -- (d) -- (e) -- (a);")
    l.append(rf"\node[noteF,anchor=north] at ({dx + 0.9},-0.5) {{un sommet\\commun : aucune\\arête commune}};")
    return tikz("\n".join(l))


FIGURES["n12_paires"] = _paires12()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _barres_equilibre(valeurs, ux, k, xmin, xmax, oy=0.0, esp=0.0, lab_esp="", larg=.32, fmt=None):
    # style du chapitre (graduations « grad », légendes « note ») ; largeur ≤ 656 px (19/11)
    s = []
    s.append(r"\draw[otMuted,line width=.6pt] (%.3f,%.2f) -- (%.3f,%.2f);" % (xmin * ux, oy, xmax * ux, oy))
    for x, p, ptex in valeurs:
        X = x * ux
        s.append(r"\filldraw[fill=otNavy!35,draw=otNavy,line width=.6pt] (%.3f,%.2f) rectangle (%.3f,%.3f);" % (X - larg / 2, oy, X + larg / 2, oy + p * k))
        s.append(r"\node[anchor=south,text=otNavy,inner sep=1.5pt] at (%.3f,%.3f) {%s};" % (X, oy + p * k + .03, ptex))
        if x != esp:
            s.append(r"\node[grad,anchor=north] at (%.3f,%.2f) {$%s$};" % (X, oy - .06, (fmt or str)(x).replace("-", "−")))
    E = esp * ux
    # pivot étroit et haut : il ne touche pas les graduations voisines
    s.append(r"\fill[otOrange!85!black] (%.3f,%.2f) -- (%.3f,%.2f) -- (%.3f,%.2f) -- cycle;" % (E, oy - .02, E - .1, oy - .47, E + .1, oy - .47))
    s.append(r"\node[noteO,anchor=north] at (%.3f,%.2f) {%s};" % (E, oy - .55, lab_esp))
    return s


def esperance_equilibre():
    s = [r"\begin{tikzpicture}[line cap=round]"]
    ux = .24
    s += _barres_equilibre([(-2, .85, r"$\frac{17}{20}$"), (3, .1, r"$\frac{1}{10}$"), (18, .05, r"$\frac{1}{20}$")],
                           ux, 2.6, -4, 20, esp=-.5, lab_esp=r"$\mathrm{E}(G) = -0{,}5$")
    s.append(r"\node[noteF,anchor=north] at (%.2f,-1.1) {loi du gain net $G$, en euros ;\\l’espérance est le point d’équilibre\\si les probabilités sont des masses};" % (8 * ux))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def variance_deux_jeux():
    s = [r"\begin{tikzpicture}[line cap=round]"]
    ux = .022
    s.append(r"\node[titre,anchor=south] at (0,1.85) {jeu A : gain $0$ à coup sûr, $\mathrm{V} = 0$};")
    s += _barres_equilibre([(0, 1, r"$1$")], ux, 1.3, -125, 125, oy=0, esp=0, lab_esp=r"$\mathrm{E} = 0$", larg=.3)
    s.append(r"\node[titre,anchor=south] at (0,-1.9) {jeu B : $\mathrm{V} = 100^2 = 10\,000$, $\sigma = 100$};")
    s += _barres_equilibre([(-100, .5, r"$\frac{1}{2}$"), (100, .5, r"$\frac{1}{2}$")], ux, 1.3, -125, 125, oy=-3.4, esp=0,
                           lab_esp=r"$\mathrm{E} = 0$", larg=.3)
    s.append(r"\node[noteF,anchor=north] at (0,-4.45) {même espérance,\\dispersions très différentes};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_esperance_equilibre"] = esperance_equilibre()
FIGURES["cours_variance_deux_jeux"] = variance_deux_jeux()
