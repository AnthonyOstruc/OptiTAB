# -*- coding: utf-8 -*-
"""Figures de la notion 131 (6e : calculer avec les décimaux), style des livres.

Compilées par outils/figures_livre.py.
- Opérations posées : additions et soustractions (virgules alignées, zéros
  ajoutés en gris, retenues en orange), multiplications (nombres alignés à
  droite, nombre de chiffres après la virgule), divisions d'un décimal par un
  entier. Les résultats sont en vert foncé (otGreenDark).
- Tableaux de numération « glisse-nombre » : ×10, ×100, ÷10, ÷100, ×0,01.
- Carré unité quadrillé et rectangle décomposé (sens du produit), plan du
  jardin, schémas en barres des problèmes.
Toutes les valeurs écrites sont recalculées dans verif_131.py (contrôle croisé).
"""
from fractions import Fraction as Fr

PREAMBULE_EXTRA = r"""
\tikzset{
  chiffre/.style={anchor=base,inner sep=0pt,text=otInk},
  ret/.style={inner sep=0pt,text=otOrange!90!black,font=\fontsize{8.5}{9}\selectfont},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  note/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  entete/.style={font=\otRegular\fontsize{7.8}{9}\selectfont,text=otNavy,inner sep=1pt},
  fl/.style={otGreenDark,line width=.75pt,-{Stealth[length=2mm]}},
  accol/.style={line width=.7pt,decorate,decoration={brace,amplitude=4.5pt}},
  coteL/.style={otMuted,line width=.55pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  seg/.style={draw=otNavy,line width=.8pt},
}
"""

VERT = "otGreenDark"
NAVY = "otNavy"
INK = "otInk"
ORANGE = "otOrange!90!black"
MUET = "otMuted!75"

FIGURES = {}


def f(v):
    return ("%.4f" % float(v)).rstrip("0").rstrip(".")


# ===================================================================== opérations posées
CW = .37      # largeur d'une colonne de chiffres (cm)
RH = .62      # hauteur d'une ligne (cm)


def chiffres(s):
    """'34,8o' -> [(rang, chiffre, muet)], a_virgule ; 'o' = zéro ajouté (écrit en gris)."""
    ent, dec = (s.split(",") + [""])[:2] if "," in s else (s, "")
    out = []
    for i, ch in enumerate(ent):
        out.append((len(ent) - 1 - i, "0" if ch == "o" else ch, ch == "o"))
    for j, ch in enumerate(dec):
        out.append((-(j + 1), "0" if ch == "o" else ch, ch == "o"))
    return out, "," in s


def nb_dec(s):
    return len(s.split(",")[1]) if "," in s else 0


class Pose:
    """Placement des chiffres : rang r décalé de « shift » -> abscisse X ; gap = espace pour la virgule."""

    def __init__(self, gap=0.0):
        self.gap = gap

    def X(self, r, shift=0):
        p = r + shift
        x = -p * CW
        if self.gap and r < 0:
            x += self.gap
        return x

    def nombre(self, s, y, coul=INK, shift=0):
        lst, virg = chiffres(s)
        out = []
        for r, ch, muet in lst:
            out.append(r"\node[chiffre,text=%s] at (%s,%s) {$%s$};" % (MUET if muet else coul, f(self.X(r, shift)), f(y), ch))
        if virg:
            xv = (self.X(0, shift) + self.X(-1, shift)) / 2
            out.append(r"\node[chiffre,text=%s] at (%s,%s) {$,$};" % (coul, f(xv), f(y)))
        rangs = [r for r, _, _ in lst]
        return out, max(rangs), min(rangs)


def addition(termes, resultat, retenues=(), titre=None):
    """Addition posée, virgules alignées. retenues : rangs qui reçoivent une retenue (petit 1 orange au-dessus)."""
    P = Pose(gap=.12)
    s = [r"\begin{tikzpicture}"]
    hauts, bas = [], []
    for i, t in enumerate(termes):
        c, h, b = P.nombre(t, -i * RH)
        s += c
        hauts.append(h)
        bas.append(b)
    rmax, rmin = max(hauts), min(bas)
    n = len(termes)
    xs = P.X(rmax + 1) - .02
    s.append(r"\node[chiffre] at (%s,%s) {$+$};" % (f(xs), f(-(n - 1) * RH)))
    yl = -(n - 1) * RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xs - .2), f(yl), f(P.X(rmin) + .22), f(yl)))
    c, _, _ = P.nombre(resultat, -n * RH - .08, VERT)
    s += c
    for r in retenues:
        s.append(r"\node[ret] at (%s,%s) {1};" % (f(P.X(r)), f(.42)))
    if titre:
        s.append(r"\node[note,text=otMuted,anchor=south] at (%s,%s) {%s};" % (f((P.X(rmax + 1) + P.X(rmin)) / 2), f(.62), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def soustraction(a, b, resultat, retenues=(), titre=None):
    """Soustraction posée (méthode des retenues par compensation).

    retenues : rangs r où le chiffre du haut reçoit 10 (petit 1 avant lui) ;
    le chiffre du bas au rang r + 1 reçoit 1 (petit 1 en bas à gauche).
    """
    P = Pose(gap=.12)
    s = [r"\begin{tikzpicture}"]
    c, h1, b1 = P.nombre(a, 0)
    s += c
    c, h2, b2 = P.nombre(b, -RH)
    s += c
    rmax, rmin = max(h1, h2), min(b1, b2)
    xs = P.X(rmax + 1) - .02
    s.append(r"\node[chiffre] at (%s,%s) {$-$};" % (f(xs), f(-RH)))
    yl = -RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xs - .2), f(yl), f(P.X(rmin) + .22), f(yl)))
    c, _, _ = P.nombre(resultat, -2 * RH - .08, VERT)
    s += c
    for r in retenues:
        s.append(r"\node[ret,anchor=base east] at (%s,%s) {1};" % (f(P.X(r) - .085), f(.13)))
        s.append(r"\node[ret,anchor=base east] at (%s,%s) {1};" % (f(P.X(r + 1) - .085), f(-RH - .06)))
    if titre:
        s.append(r"\node[note,text=otMuted,anchor=south] at (%s,%s) {%s};" % (f((P.X(rmax + 1) + P.X(rmin)) / 2), f(.45), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def deux(*figs, ecart=1.6):
    """Met côte à côte des tikzpicture (chacune dans un scope décalé)."""
    s = [r"\begin{tikzpicture}"]
    x = 0.0
    for code, largeur in figs:
        corps = code.replace(r"\begin{tikzpicture}", "").replace(r"\end{tikzpicture}", "")
        s.append(r"\begin{scope}[xshift=%scm]" % f(x))
        s.append(corps)
        s.append(r"\end{scope}")
        x += largeur + ecart
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def multiplication(a, b, partiels, resultat, note_res, notes=True):
    """Multiplication posée : nombres alignés à droite (pas les virgules)."""
    P = Pose()
    s = [r"\begin{tikzpicture}"]
    da, db = nb_dec(a), nb_dec(b)
    c, ha, _ = P.nombre(a, 0, INK, shift=da)
    s += c
    c, hb, _ = P.nombre(b, -RH, INK, shift=db)
    s += c
    lignes = [a, b] + partiels + [resultat]
    largeur = max(len(x.replace(",", "")) for x in lignes)
    xs = -largeur * CW - .05
    s.append(r"\node[chiffre] at (%s,%s) {$\times$};" % (f(xs), f(-RH)))
    xg, xd = xs - .2, .22
    y = -RH - .2
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xg), f(y), f(xd), f(y)))
    k = 2
    for pp in partiels:
        c, _, _ = P.nombre(pp, -k * RH, INK, shift=0)
        s += c
        k += 1
    if len(partiels) > 1:
        y = -(k - 1) * RH - .2
        s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xg), f(y), f(xd), f(y)))
        yr = -k * RH - .08
    else:
        yr = -(k - 1) * RH  # un seul produit partiel : c'est le résultat
    c, _, _ = P.nombre(resultat, yr, VERT, shift=nb_dec(resultat))
    s += c
    if notes:
        xn = .75
        s.append(r"\node[note,anchor=base west,text=otMuted] at (%s,%s) {%s};" % (f(xn), f(0), "%d chiffre%s après la virgule" % (da, "s" if da > 1 else "")))
        s.append(r"\node[note,anchor=base west,text=otMuted] at (%s,%s) {%s};" % (f(xn), f(-RH), "%d chiffre%s après la virgule" % (db, "s" if db > 1 else "")))
        s.append(r"\node[note,anchor=base west,text=%s] at (%s,%s) {%s};" % (VERT, f(xn), f(yr), note_res))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def division(dividende, diviseur, quotient, lignes):
    """Division posée d'un décimal par un entier. lignes : (texte, p_fin, soustraction ?).

    Le dernier chiffre du dividende (zéros ajoutés compris) est en p = 0 ; p croît vers la gauche.
    """
    P = Pose()
    s = [r"\begin{tikzpicture}"]
    sh = nb_dec(dividende)
    c, hmax, _ = P.nombre(dividende, 0, INK, shift=sh)
    s += c
    for i, (txt, pf, moins) in enumerate(lignes, start=1):
        y = -i * RH
        n = len(txt)
        for k, ch in enumerate(txt):
            p = pf + (n - 1 - k)
            s.append(r"\node[chiffre] at (%s,%s) {$%s$};" % (f(-p * CW), f(y), ch))
        if moins:
            pg = pf + n
            s.append(r"\node[chiffre] at (%s,%s) {$-$};" % (f(-pg * CW + .02), f(y)))
            s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(-pg * CW - .17), f(y - .2), f(-pf * CW + .17), f(y - .2)))
    xb = .5 * CW + .12
    nl = len(lignes)
    s.append(r"\draw[otNavy,line width=.9pt] (%s,.45) -- (%s,%s);" % (f(xb), f(xb), f(-nl * RH - .22)))
    s.append(r"\draw[otNavy,line width=.9pt] (%s,-.2) -- (%s,-.2);" % (f(xb), f(xb + 1.6)))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=otInk] at (%s,0) {$%s$};" % (f(xb + .22), diviseur))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=%s] at (%s,%s) {$%s$};" % (VERT, f(xb + .22), f(-RH), quotient.replace(",", "{,}")))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ===================================================================== glisse-nombre
NOMS_RANGS = {3: "milliers", 2: "centaines", 1: "dizaines", 0: "unités",
              -1: "dixièmes", -2: "centièmes", -3: "millièmes"}


def glisse(rangs, lignes, fleches=None, notes=(), dessous=None, wl=1.95, w=.7, rh=.66, hh=1.55, espace=1.0):
    """Tableau de numération.

    rangs : rangs affichés (décroissants). lignes : (étiquette LaTeX, nombre ou None, couleur).
    fleches : (i, j, k, couleur) -> flèches du chiffre de rang r (ligne i) au rang r + k (ligne j),
    avec un espace sans quadrillage entre les lignes i et j (j = i + 1).
    notes : (i, texte, couleur) écrits à droite de la ligne i. dessous : texte sous le tableau.
    """
    nc = len(rangs)
    W = wl + nc * w
    xcol = {r: wl + (k + .5) * w for k, r in enumerate(rangs)}
    s = [r"\begin{tikzpicture}"]
    # ordonnées des lignes (de haut en bas)
    ys = []
    y = 0.0
    for i in range(len(lignes)):
        if fleches and i == fleches[1]:
            y -= espace
        ys.append(y - rh / 2)
        y -= rh
    ybas = y
    ytop = hh
    # en-tête
    s.append(r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(wl), f(W), f(hh)))
    for r in rangs:
        s.append(r"\node[entete,rotate=90] at (%s,%s) {%s};" % (f(xcol[r]), f(hh / 2), NOMS_RANGS[r]))
    # blocs de lignes (séparés par l'espace des flèches)
    blocs = []
    if fleches:
        i0 = fleches[1]
        blocs = [(0, i0), (i0, len(lignes))]
    else:
        blocs = [(0, len(lignes))]
    for (a, b) in blocs:
        yh = ys[a] + rh / 2
        yb = ys[b - 1] - rh / 2
        if a == 0:
            yh = ytop
        # traits horizontaux
        for i in range(a, b):
            yy = ys[i] + rh / 2
            s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(yy), f(W), f(yy)))
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(yb), f(W), f(yb)))
        # traits verticaux
        for k in range(nc + 1):
            x = wl + k * w
            if k in (0, nc):
                st = "otNavy,line width=.9pt"
            elif rangs[k - 1] == 0:
                st = "otNavy,line width=1.4pt"
            else:
                st = "otNavy!35,line width=.4pt"
            s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x), f(yb), f(x), f(yh)))
        s.append(r"\draw[otNavy,line width=.9pt] (0,%s) -- (0,%s);" % (f(yb), f(ys[a] + rh / 2)))
        if a == 0:
            s.append(r"\draw[otNavy,line width=.9pt] (%s,%s) -- (%s,%s);" % (f(wl), f(ytop), f(W), f(ytop)))
    # contenu
    for i, (lab, nombre, coul) in enumerate(lignes):
        s.append(r"\node[text=otInk,inner sep=1pt,font=\small] at (%s,%s) {%s};" % (f(wl / 2), f(ys[i]), lab))
        if nombre:
            lst, virg = chiffres(nombre)
            for r, ch, muet in lst:
                s.append(r"\node[text=%s,inner sep=1pt] (c%d_%d) at (%s,%s) {$%s$};" % (coul, i, r + 10, f(xcol[r]), f(ys[i]), ch))
            if virg and any(r < 0 for r, _, _ in lst):
                s.append(r"\node[text=%s,inner sep=0pt,anchor=base west] at ([xshift=-.5pt]c%d_%d.base east) {$,$};" % (coul, i, 10))
    if fleches:
        i, j, k, coul = fleches
        lst, _ = chiffres(lignes[i][1])
        for r, ch, muet in lst:
            x1, x2 = xcol[r], xcol[r + k]
            s.append(r"\draw[fl,draw=%s] (%s,%s) -- (%s,%s);" % (coul, f(x1), f(ys[i] - .24), f(x2), f(ys[j] + .26)))
    for i, txt, coul in notes:
        s.append(r"\node[note,anchor=west,text=%s] at (%s,%s) {%s};" % (coul, f(W + .15), f(ys[i]), txt))
    if dessous:
        txt, coul = dessous
        s.append(r"\node[anchor=north,text=%s,align=center,inner sep=1pt] at (%s,%s) {%s};" % (coul, f(W / 2), f(ybas - .15), txt))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ===================================================================== carré unité et rectangle
def carre(nc, nl, cx, cy, corrige, cell=.38, notes_corrige=None):
    """Carré de 1 dm partagé en 100 ; rectangle coloré de nc colonnes et nl lignes (en bas à gauche)."""
    L = 10 * cell
    s = [r"\begin{tikzpicture}"]
    s.append(r"\fill[otNavy!16] (0,0) rectangle (%s,%s);" % (f(nc * cell), f(nl * cell)))
    for k in range(1, 10):
        s.append(r"\draw[otNavy!30,line width=.35pt] (%s,0) -- (%s,%s);" % (f(k * cell), f(k * cell), f(L)))
        s.append(r"\draw[otNavy!30,line width=.35pt] (0,%s) -- (%s,%s);" % (f(k * cell), f(L), f(k * cell)))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(nc * cell), f(nl * cell)))
    s.append(r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(L), f(L)))
    # cotes
    s.append(r"\draw[coteL] (0,%s) -- (%s,%s);" % (f(L + .3), f(L), f(L + .3)))
    s.append(r"\node[anchor=south,text=otInk,inner sep=2pt] at (%s,%s) {$1$ dm};" % (f(L / 2), f(L + .33)))
    s.append(r"\draw[coteL] (0,-.3) -- (%s,-.3);" % f(nc * cell))
    s.append(r"\node[anchor=north,text=otInk,inner sep=2pt] at (%s,-.33) {%s};" % (f(nc * cell / 2), cx))
    s.append(r"\draw[coteL] (-.3,0) -- (-.3,%s);" % f(nl * cell))
    s.append(r"\node[anchor=east,text=otInk,inner sep=2pt] at (-.33,%s) {%s};" % (f(nl * cell / 2), cy))
    if corrige and notes_corrige:
        for k, (txt, coul) in enumerate(notes_corrige):
            s.append(r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f(L / 2), f(-1.0 - k * .55), txt))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def rectangle_decompose(corrige):
    """Rectangle de 2,4 cm sur 1,3 cm, découpé en 2 + 0,4 et 1 + 0,3 (exercice 3232)."""
    U = 2.1
    a, b = 2 * U, .4 * U        # largeurs
    c, d = 1 * U, .3 * U        # hauteurs (1 en bas, 0,3 en haut)
    s = [r"\begin{tikzpicture}"]
    s.append(r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(a), f(c)))
    s.append(r"\fill[otGreen!14] (%s,0) rectangle (%s,%s);" % (f(a), f(a + b), f(c)))
    s.append(r"\fill[otOrange!16] (0,%s) rectangle (%s,%s);" % (f(c), f(a), f(c + d)))
    s.append(r"\fill[otNavy!14] (%s,%s) rectangle (%s,%s);" % (f(a), f(c), f(a + b), f(c + d)))
    s.append(r"\draw[otNavy!70,line width=.6pt] (%s,0) -- (%s,%s);" % (f(a), f(a), f(c + d)))
    s.append(r"\draw[otNavy!70,line width=.6pt] (0,%s) -- (%s,%s);" % (f(c), f(a + b), f(c)))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(a + b), f(c + d)))
    # cotes en bas (longueur) et à gauche (largeur)
    yb = -.3
    s.append(r"\draw[coteL] (0,%s) -- (%s,%s);" % (f(yb), f(a), f(yb)))
    s.append(r"\draw[coteL] (%s,%s) -- (%s,%s);" % (f(a), f(yb), f(a + b), f(yb)))
    s.append(r"\node[anchor=north,inner sep=2pt] at (%s,%s) {$2$ cm};" % (f(a / 2), f(yb - .04)))
    s.append(r"\node[anchor=north,inner sep=2pt] at (%s,%s) {$0{,}4$ cm};" % (f(a + b / 2), f(yb - .04)))
    xg = -.3
    s.append(r"\draw[coteL] (%s,0) -- (%s,%s);" % (f(xg), f(xg), f(c)))
    s.append(r"\draw[coteL] (%s,%s) -- (%s,%s);" % (f(xg), f(c), f(xg), f(c + d)))
    s.append(r"\node[anchor=east,inner sep=2pt] at (%s,%s) {$1$ cm};" % (f(xg - .04), f(c / 2)))
    s.append(r"\node[anchor=east,inner sep=2pt] at (%s,%s) {$0{,}3$ cm};" % (f(xg - .04), f(c + d / 2)))
    if corrige:
        s.append(r"\node[text=%s,align=center] at (%s,%s) {$A$ : $2 \times 1 = 2$};" % (VERT, f(a / 2), f(c / 2)))
        s.append(r"\node[text=%s,align=center] at (%s,%s) {$B$\\$0{,}4$};" % (VERT, f(a + b / 2), f(c / 2)))
        s.append(r"\node[text=%s] at (%s,%s) {$C$ : $2 \times 0{,}3 = 0{,}6$};" % (VERT, f(a / 2), f(c + d / 2)))
        s.append(r"\node[text=%s,font=\small] at (%s,%s) {$0{,}12$};" % (VERT, f(a + b / 2), f(c + d / 2)))
        s.append(r"\node[anchor=west,text=%s,font=\small,inner sep=1pt] at (%s,%s) {$D$};" % (VERT, f(a + b + .12), f(c + d / 2)))
        s.append(r"\node[anchor=north,text=%s,inner sep=1pt,align=center] at (%s,%s) {aire totale (en cm$^2$) :\\$2 + 0{,}4 + 0{,}6 + 0{,}12 = 3{,}12$};" % (VERT, f((a + b) / 2), f(yb - .62)))
    else:
        for nom, x, y in (("A", a / 2, c / 2), ("B", a + b / 2, c / 2), ("C", a / 2, c + d / 2), ("D", a + b / 2, c + d / 2)):
            s.append(r"\node[text=otNavy] at (%s,%s) {$%s$};" % (f(x), f(y), nom))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


# ===================================================================== schémas en barres
def barre(segments, y=0.0, h=.8, x0=0.0):
    """segments : (largeur, texte, remplissage, couleur du texte). Renvoie (code, x_fin)."""
    s = []
    x = x0
    for w, t, rem, ct in segments:
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (rem, f(x), f(y), f(x + w), f(y + h)))
        s.append(r"\draw[seg] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + h)))
        if t:
            s.append(r"\node[text=%s,align=center,inner sep=1pt] at (%s,%s) {%s};" % (ct, f(x + w / 2), f(y + h / 2), t))
        x += w
    return "\n".join(s), x


def accolade_haut(x1, x2, y, texte, coul="otInk"):
    return (r"\draw[accol,otMuted] (%s,%s) -- (%s,%s);" % (f(x1), f(y), f(x2), f(y))
            + "\n" + r"\node[anchor=south,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y + .2), texte))


def accolade_bas(x1, x2, y, texte, coul=VERT):
    return (r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (coul, f(x2), f(y), f(x1), f(y))
            + "\n" + r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y - .2), texte))


# ===================================================================== COURS
FIGURES["cours_addition"] = deux(
    (addition(["15,8o", "7,46"], "23,26", retenues=[0, 1], titre="addition"), 2.6),
    (soustraction("30,oo", "12,45", "17,55", retenues=[-2, -1, 0], titre="soustraction"), 2.6),
    ecart=1.5)

FIGURES["cours_glisse_mult"] = glisse(
    [2, 1, 0, -1, -2],
    [(r"$2{,}54$", "2,54", NAVY), (r"$2{,}54 \times 100$", "254", VERT)],
    fleches=(0, 1, 2, VERT),
    dessous=(r"$\times 100$ : chaque chiffre avance\\de $2$ rangs vers la gauche", VERT))

FIGURES["cours_glisse_div"] = glisse(
    [1, 0, -1, -2],
    [(r"$38{,}6$", "38,6", NAVY), (r"$38{,}6 \div 10$", "3,86", VERT)],
    fleches=(0, 1, -1, VERT),
    dessous=(r"$\div 10$ : chaque chiffre recule\\de $1$ rang vers la droite", VERT))

FIGURES["cours_carre"] = carre(7, 4, r"$0{,}7$ dm", r"$0{,}4$ dm", True, notes_corrige=[
    (r"$1$ petit carré : $0{,}01$ dm$^2$", "otInk"),
    (r"$7 \times 4 = 28$ petits carrés", "otInk"),
    (r"aire : $0{,}28$ dm$^2$", VERT),
    (r"donc $0{,}7 \times 0{,}4 = 0{,}28$", VERT)])

FIGURES["cours_multiplication"] = multiplication(
    "4,25", "3,6", ["2550", "1275o"], "15,300",
    r"$2 + 1 = 3$ chiffres")

FIGURES["cours_division"] = division(
    "9,45", "7", "1,35",
    [("7", 2, True), ("24", 1, False), ("21", 1, True), ("35", 0, False), ("35", 0, True), ("0", 0, False)])


def cours_probleme():
    k = .6
    seg = [(4.5 * k, r"poires\\$4{,}50$ €", "otSky", "otInk"),
           (3.2 * k, r"melon\\$3{,}20$ €", "otOrange!16", "otInk"),
           (2.3 * k, r"$2{,}30$ €", "otGreen!14", VERT)]
    code, xf = barre(seg)
    s = [r"\begin{tikzpicture}", code]
    s.append(accolade_haut(0, xf, .95, r"billet de $10$ €"))
    s.append(accolade_bas(7.7 * k, xf, -.12, "monnaie"))
    s.append(accolade_bas(0, 7.7 * k, -.12, r"dépense : $7{,}70$ €", "otNavy"))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_probleme"] = cours_probleme()


# ===================================================================== EXERCICES
# 3230 : additions et soustractions posées
FIGURES["ex3230_additions_corrige"] = deux(
    (addition(["34,8o", "7,56"], "42,36", retenues=[0, 1], titre="a)"), 2.6),
    (addition(["5,307", "12,9oo", "0,64o"], "18,847", retenues=[0], titre="b)"), 3.0),
    ecart=1.5)
FIGURES["ex3230_soustractions_corrige"] = deux(
    (soustraction("52,6o", "18,35", "34,25", retenues=[-2, 0], titre="a)"), 2.6),
    (soustraction("40,oo", "7,28", "32,72", retenues=[-2, -1, 0], titre="b)"), 2.6),
    ecart=1.5)


def lina():
    """La pose fausse de Lina (chiffres alignés à droite) et la bonne pose (virgules alignées)."""
    P = Pose()
    s = [r"\begin{tikzpicture}"]
    c, _, _ = P.nombre("8,4", 0, INK, shift=1)
    s += c
    c, _, _ = P.nombre("2,35", -RH, INK, shift=2)
    s += c
    s.append(r"\node[chiffre] at (%s,%s) {$+$};" % (f(-3 * CW - .02), f(-RH)))
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(-3 * CW - .22), f(-RH - .2), f(.22), f(-RH - .2)))
    c, _, _ = P.nombre("3,19", -2 * RH - .08, ORANGE, shift=2)
    s += c
    s.append(r"\node[note,text=%s,anchor=south] at (%s,.45) {pose de Lina : fausse};" % (ORANGE, f(-1.2 * CW)))
    corps = addition(["8,4o", "2,35"], "10,75", retenues=[1], titre="bonne pose")
    corps = corps.replace(r"\begin{tikzpicture}", "").replace(r"\end{tikzpicture}", "")
    corps = corps.replace("text=otMuted,anchor=south", "text=%s,anchor=south" % VERT)
    s.append(r"\begin{scope}[xshift=3.7cm]")
    s.append(corps)
    s.append(r"\end{scope}")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3230_lina_corrige"] = lina()

# 3231 : × 10, 100, 1 000 et ÷ 10, 100
L3231 = [r"$3{,}07$", r"$3{,}07 \times 10$", r"$3{,}07 \times 100$", r"$3{,}07 \times 1\,000$"]
FIGURES["ex3231_enonce"] = glisse(
    [3, 2, 1, 0, -1, -2],
    [(L3231[0], "3,07", NAVY), (L3231[1], None, VERT), (L3231[2], None, VERT), (L3231[3], None, VERT)],
    wl=2.2)
FIGURES["ex3231_corrige"] = glisse(
    [3, 2, 1, 0, -1, -2],
    [(L3231[0], "3,07", NAVY), (L3231[1], "30,7", VERT), (L3231[2], "307", VERT), (L3231[3], "3070", VERT)],
    dessous=(r"les chiffres avancent de $1$, puis $2$, puis $3$ rangs\\vers la gauche ; on écrit $0$ aux unités pour $3\,070$", VERT),
    wl=2.2)
FIGURES["ex3231_division_corrige"] = glisse(
    [1, 0, -1, -2, -3],
    [(r"$45{,}2$", "45,2", NAVY), (r"$45{,}2 \div 100$", "0,452", VERT)],
    fleches=(0, 1, -2, VERT),
    dessous=(r"$\div 100$ : chaque chiffre recule de $2$ rangs ;\\on écrit $0$ unité", VERT))

# 3232 : sens du produit
FIGURES["ex3232_carre_enonce"] = carre(3, 6, r"$0{,}3$ dm", r"$0{,}6$ dm", False)
FIGURES["ex3232_carre_corrige"] = carre(3, 6, r"$0{,}3$ dm", r"$0{,}6$ dm", True, notes_corrige=[
    (r"$1$ petit carré : $0{,}01$ dm$^2$", "otInk"),
    (r"$3 \times 6 = 18$ petits carrés", VERT),
    (r"aire : $0{,}18$ dm$^2$", VERT)])
FIGURES["ex3232_rect_enonce"] = rectangle_decompose(False)
FIGURES["ex3232_rect_corrige"] = rectangle_decompose(True)

# 3238 : multiplier par 0,01
FIGURES["ex3238_corrige"] = glisse(
    [0, -1, -2, -3],
    [(r"$3{,}8$", "3,8", NAVY), (r"$3{,}8 \times 0{,}01$", "0,038", VERT)],
    fleches=(0, 1, -2, VERT),
    dessous=(r"$\times 0{,}01$, c'est $\div 100$ :\\chaque chiffre recule de $2$ rangs", VERT))

# 3239 : multiplications posées
FIGURES["ex3239_pose1_corrige"] = multiplication(
    "6,8", "4,5", ["340", "272o"], "30,60", r"$1 + 1 = 2$ chiffres")
FIGURES["ex3239_pose2_corrige"] = multiplication(
    "12,4", "0,35", ["620", "372o"], "4,340", r"$1 + 2 = 3$ chiffres")


# 3240 : ajouter 9,9 sur une droite des nombres (sans échelle)
def sauts():
    s = [r"\begin{tikzpicture}"]
    xa, xb, xc = 0.0, 5.2, 4.4
    s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2.2mm]}] (-.4,0) -- (6.1,0);")
    for x in (xa, xb, xc):
        s.append(r"\draw[otMuted,line width=.8pt] (%s,-.1) -- (%s,.1);" % (f(x), f(x)))
    s.append(r"\node[anchor=north,inner sep=2pt] at (%s,-.14) {$15{,}6$};" % f(xa))
    s.append(r"\node[anchor=north west,inner sep=2pt] at (%s,-.14) {$25{,}6$};" % f(xb - .05))
    s.append(r"\node[anchor=north east,inner sep=2pt,text=%s] at (%s,-.14) {$25{,}5$};" % (VERT, f(xc + .05)))
    s.append(r"\draw[otNavy,line width=.9pt,-{Stealth[length=2.2mm]}] (%s,.18) to[out=60,in=120] (%s,.18);" % (f(xa), f(xb)))
    s.append(r"\node[anchor=south,text=otNavy,inner sep=1pt] at (%s,1.68) {$+\,10$};" % f((xa + xb) / 2))
    s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (%s,.18) to[out=110,in=70] (%s,.18);" % (VERT, f(xb), f(xc)))
    s.append(r"\node[anchor=south west,text=%s,inner sep=1pt] at (%s,.3) {$-\,0{,}1$};" % (VERT, f(xb + .14)))
    s.append(r"\node[anchor=north,note,text=otMuted] at (2.6,-.75) {(schéma sans échelle)};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3240_corrige"] = sauts()

# 3241 : divisions décimales
FIGURES["ex3241_div1_corrige"] = division(
    "8,46", "3", "2,82",
    [("6", 2, True), ("24", 1, False), ("24", 1, True), ("06", 0, False), ("6", 0, True), ("0", 0, False)])
FIGURES["ex3241_div2_corrige"] = division(
    "7,5oo", "4", "1,875",
    [("4", 3, True), ("35", 2, False), ("32", 2, True), ("30", 1, False), ("28", 1, True),
     ("20", 0, False), ("20", 0, True), ("0", 0, False)])


# 3250 : monnaie rendue
def marche():
    k = .2
    seg = [(21.36 * k, r"achats : $21{,}36$ €", "otSky", "otInk"),
           (8.64 * k, r"$8{,}64$ €", "otGreen!14", VERT)]
    code, xf = barre(seg)
    s = [r"\begin{tikzpicture}", code]
    s.append(accolade_haut(0, xf, .95, r"somme donnée : $20 + 10 = 30$ €"))
    s.append(accolade_bas(21.36 * k, xf, -.12, "monnaie rendue"))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3250_corrige"] = marche()


# 3249 : plan du jardin
def jardin(corrige):
    k = .68
    L, H = 8.5 * k, 6.4 * k
    pl, ph = 4.5 * k, 3.2 * k
    g1, g2 = 5.0 * k, 6.2 * k     # portail sur le côté du bas
    s = [r"\begin{tikzpicture}"]
    s.append(r"\fill[otGreen!9] (0,0) rectangle (%s,%s);" % (f(L), f(H)))
    s.append(r"\fill[otOrange!16] (0,%s) rectangle (%s,%s);" % (f(H - ph), f(pl), f(H)))
    s.append(r"\draw[otOrange!80!black,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(H - ph), f(pl), f(H)))
    # clôture (avec l'ouverture du portail)
    s.append(r"\draw[otNavy,line width=1.1pt] (%s,0) -- (0,0) -- (0,%s) -- (%s,%s) -- (%s,0) -- (%s,0);" % (f(g1), f(H), f(L), f(H), f(L), f(g2)))
    s.append(r"\draw[otNavy,line width=.7pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,0);" % (f(g1), f(g2)))
    s.append(r"\fill[otNavy] (%s,0) circle (1.6pt) (%s,0) circle (1.6pt);" % (f(g1), f(g2)))
    s.append(r"\node[anchor=south,note,text=otNavy] at (%s,.08) {portail};" % f((g1 + g2) / 2))
    # cotes du jardin
    s.append(r"\draw[coteL] (0,-.35) -- (%s,-.35);" % f(L))
    s.append(r"\node[anchor=north,inner sep=2pt] at (%s,-.38) {$8{,}5$ m};" % f(L / 2))
    s.append(r"\draw[coteL] (%s,0) -- (%s,%s);" % (f(L + .35), f(L + .35), f(H)))
    s.append(r"\node[anchor=west,inner sep=2pt] at (%s,%s) {$6{,}4$ m};" % (f(L + .38), f(H / 2)))
    # cotes du potager (à l'intérieur du gazon)
    yp = H - ph - .32
    s.append(r"\draw[coteL] (0,%s) -- (%s,%s);" % (f(yp), f(pl), f(yp)))
    s.append(r"\node[anchor=north,inner sep=2pt] at (%s,%s) {$4{,}5$ m};" % (f(pl / 2), f(yp - .03)))
    xp = pl + .32
    s.append(r"\draw[coteL] (%s,%s) -- (%s,%s);" % (f(xp), f(H - ph), f(xp), f(H)))
    s.append(r"\node[anchor=west,inner sep=2pt] at (%s,%s) {$3{,}2$ m};" % (f(xp + .03), f(H - ph / 2)))
    if corrige:
        s.append(r"\node[align=center,text=otInk] at (%s,%s) {potager\\\textcolor{%s}{$14{,}4$ m$^2$}};" % (f(pl / 2), f(H - ph / 2), VERT))
        s.append(r"\node[align=center,text=otInk] at (%s,%s) {gazon\\\textcolor{%s}{$54{,}4 - 14{,}4 = 40$ m$^2$}};" % (f(L * .62), f(H * .26), VERT))
        s.append(r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,-1.0) {grillage : $29{,}8 - 1{,}2 = 28{,}6$ m};" % (VERT, f(L / 2)))
    else:
        s.append(r"\node[text=otInk] at (%s,%s) {potager};" % (f(pl / 2), f(H - ph / 2)))
        s.append(r"\node[text=otInk] at (%s,%s) {gazon};" % (f(L * .62), f(H * .3)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3249_enonce"] = jardin(False)
FIGURES["ex3249_corrige"] = jardin(True)


# 3244 : recettes, dépenses, bénéfice et partage
def kermesse():
    k = .064
    dep, ben = 25.83 * k, 70.17 * k
    code, xf = barre([(dep, r"$25{,}83$ €", "otOrange!16", "otInk"),
                      (ben, r"bénéfice : $70{,}17$ €", "otGreen!14", VERT)])
    s = [r"\begin{tikzpicture}", code]
    s.append(accolade_haut(0, xf, .95, r"recettes : $120 \times 0{,}80 = 96$ €"))
    s.append(r"\node[anchor=north,note,text=otInk] at (%s,-.08) {dépenses};" % f(dep / 2))
    # partage du bénéfice en 3 parts égales
    y2 = -1.55
    part = ben / 3
    code2, _ = barre([(part, r"\small $23{,}39$ €", "otGreen!14", VERT)] * 3, y=y2, h=.7, x0=dep)
    s.append(code2)
    s.append(r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,%s);" % (f(dep), f(dep), f(y2 + .7)))
    s.append(r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,%s);" % (f(xf), f(xf), f(y2 + .7)))
    s.append(r"\node[anchor=north,note,text=otInk] at (%s,%s) {une part pour chacune des $3$ associations};" % (f((dep + xf) / 2), f(y2 - .08)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3244_corrige"] = kermesse()


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["cours_glisse_01"] = glisse(
    [1, 0, -1],
    [(r"$52$", "52", NAVY), (r"$52 \times 0{,}1$", "5,2", VERT)],
    fleches=(0, 1, -1, VERT),
    dessous=(r"$\times 0{,}1$, c'est $\div 10$ : chaque chiffre\\recule d'un rang vers la droite", VERT))


def cours_regrouper():
    u = .8
    code, xf = barre([(1.7 * u, r"$1{,}7$", "otNavy!10", NAVY), (.3 * u + .25, r"$0{,}3$", "otGreen!25", VERT), (5.6 * u, r"$5{,}6$", "otNavy!10", NAVY)])
    s = [r"\begin{tikzpicture}", code]
    s.append(accolade_bas(0, 1.7 * u + .3 * u + .25, -.1, r"$1{,}7 + 0{,}3 = 2$", VERT))
    s.append(r"\node[anchor=north,text=otGreenDark,inner sep=1pt] at (%s,-1.05) {$2 + 5{,}6 = 7{,}6$};" % f(xf / 2))
    s.append(r"\node[anchor=south,text=otInk,inner sep=1pt] at (%s,1.0) {$1{,}7 + 5{,}6 + 0{,}3$ : regrouper ce qui fait un entier};" % f(xf / 2))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_regrouper"] = cours_regrouper()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3241_q3():
    t = division("0,72", "8", "0,09", [("0", 2, True), ("7", 1, False), ("0", 1, True),
                                       ("72", 0, False), ("72", 0, True), ("0", 0, False)])
    xb = .5 * CW + .12
    note = (r"\node[anchor=north west,text=otGreenDark,align=left,inner sep=1pt] at (%s,%s) "
            r"{$7$ dixièmes : moins de $8$,\\on écrit $0$ aux dixièmes ;\\$72$ centièmes $\div 8 = 9$ centièmes};" % (f(xb + 1.9), f(.35)))
    return t.replace(r"\end{tikzpicture}", note + "\n" + r"\end{tikzpicture}")


FIGURES["ex3241_q3_corrige"] = ex3241_q3()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
