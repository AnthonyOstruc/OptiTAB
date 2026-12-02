# -*- coding: utf-8 -*-
"""Figures de la notion 133 (6e : diviser et interpréter un partage), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
- Divisions posées (euclidiennes et décimales) GÉNÉRÉES PAR CALCUL : chaque
  ligne (produits, restes partiels, chiffres abaissés) vient de l'algorithme
  `etapes()` ; le quotient et le reste sont contrôlés (assert) et recontrôlés
  dans verif_133.py. Zéros ajoutés après la virgule en gris.
- Paquets et groupements (jetons, billes, tables, pages d'album, cars,
  rangs de salades), schémas en barres (partage / groupes, verres, tours).
Convention : énoncé = données seules ; cours = bleu marine ; corrigé = éléments
de réponse en vert (otGreenDark), reste en orange.
Modèles : 5e 262 (potence annotée, paquets) et 6e 131 (division décimale, barres).
"""
from fractions import Fraction as Fr

PREAMBULE_EXTRA = r"""
\tikzset{
  chiffre/.style={anchor=base,inner sep=0pt,text=otInk,font=\fontsize{12}{14}\selectfont},
  note/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  accol/.style={line width=.7pt,decorate,decoration={brace,amplitude=4.5pt}},
  part/.style={draw=otNavy,line width=.8pt},
  fleche/.style={line width=.6pt,-{Stealth[length=1.6mm]}},
}
"""

VERT = "otGreenDark"
NAVY = "otNavy"
INK = "otInk"
ORANGE = "otOrange!85!black"
MUET = "otMuted!75"

FIGURES = {}


def f(v):
    return ("%.4f" % float(v)).rstrip("0").rstrip(".")


def tikz(lignes):
    return "\\begin{tikzpicture}\n" + "\n".join(lignes) + "\n\\end{tikzpicture}"


# ===================================================================== division posée
CW = .36      # largeur d'une colonne de chiffres (cm)
RH = .62      # hauteur d'une ligne (cm)
GAP = .12     # place de la virgule


def etapes(chiffres, b):
    """Algorithme de la division posée sur la suite de chiffres (entiers).

    Renvoie [(e, partiel, qd, reste)] : e = indice du dernier chiffre utilisé
    par le nombre partiel ; qd = chiffre du quotient obtenu à cette étape.
    """
    n = len(chiffres)
    e, partiel = 0, chiffres[0]
    while partiel < b and e < n - 1:
        e += 1
        partiel = partiel * 10 + chiffres[e]
    out = []
    while True:
        qd, r = divmod(partiel, b)
        out.append((e, partiel, qd, r))
        if e == n - 1:
            break
        e += 1
        partiel = r * 10 + chiffres[e]
    return out


def analyse(dividende, b, zeros=0):
    """dividende : '917', '1,8'… ; zeros : zéros ajoutés après la virgule.

    Renvoie (chiffres, k, nb_ajoutes, etapes, quotient (Fraction), chaine du quotient, reste (Fraction)).
    """
    ent, dec = (dividende.split(",") + [""])[:2]
    k = len(ent)
    ch = [int(c) for c in ent + dec] + [0] * zeros
    n = len(ch)
    et = etapes(ch, b)
    rangs = {k - 1 - e: qd for (e, _, qd, _) in et}
    haut = max(max(rangs), 0)
    bas = min(k - 1 - (n - 1), 0)
    q = sum(Fr(rangs.get(r, 0)) * Fr(10) ** r for r in range(bas, haut + 1))
    s_ent = "".join(str(rangs.get(r, 0)) for r in range(haut, -1, -1))
    s_dec = "".join(str(rangs.get(r, 0)) for r in range(-1, bas - 1, -1))
    texte = s_ent + ("{,}" + s_dec if s_dec else "")
    reste = Fr(et[-1][3]) * Fr(10) ** (k - 1 - (n - 1))
    valeur = Fr(int(ent + dec), 10 ** len(dec))
    assert q * b + reste == valeur, (dividende, b, q, reste)
    assert 0 <= et[-1][3] < b
    return ch, k, zeros, et, q, texte, reste


def division(dividende, b, mode="corrige", zeros=0, suite=False, egalite=None, noms=False):
    """Division posée de `dividende` (chaîne) par l'entier b.

    mode : 'cours' (quotient et reste en bleu), 'corrige' (quotient et reste en vert).
    noms : noms des termes (dividende, diviseur, quotient, reste) avec des flèches.
    suite : division qui ne s'arrête pas (« … » au quotient, restes répétés en orange).
    egalite : texte écrit sous la potence (par défaut, l'égalité euclidienne).
    """
    ch, k, nz, et, q, qtxt, reste = analyse(dividende, b, zeros)
    n = len(ch)
    virgule = ("," in dividende) or zeros > 0
    cr = VERT if mode == "corrige" else NAVY
    L = []

    def X(i):
        return i * CW + (GAP if (virgule and i >= k) else 0)

    def nombre(valeur, fin, y, coul, gras=False):
        s = str(valeur)
        g = r",font=\fontsize{12}{14}\selectfont\bfseries" if gras else ""
        for j, c in enumerate(s):
            i = fin - (len(s) - 1) + j
            L.append(r"\node[chiffre,text=%s%s] at (%s,%s) {$%s$};" % (coul, g, f(X(i)), f(y), c))
        return fin - (len(s) - 1)

    # dividende (zéros ajoutés en gris)
    for i, c in enumerate(ch):
        coul = MUET if i >= n - nz else INK
        L.append(r"\node[chiffre,text=%s] at (%s,0) {$%d$};" % (coul, f(X(i)), c))
    if virgule:
        L.append(r"\node[chiffre] at (%s,0) {$,$};" % f(X(k - 1) + CW / 2 + GAP / 2 - .02))
    row = 0
    vus = set()
    for j, (e, partiel, qd, r) in enumerate(et):
        visible = qd > 0
        if j > 0 and visible:
            row += 1
            coul = ORANGE if (suite and partiel in vus) else INK
            nombre(partiel, e, -row * RH, coul)
            vus.add(partiel)
        elif j == 0:
            vus.add(partiel)
        if visible:
            row += 1
            debut = nombre(qd * b, e, -row * RH, INK)
            y = -row * RH
            L.append(r"\node[chiffre] at (%s,%s) {$-$};" % (f(X(debut) - CW * .95), f(y)))
            L.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (
                f(X(debut) - CW * 1.45), f(y - .2), f(X(e) + CW * .45), f(y - .2)))
    row += 1
    yr = -row * RH
    xr = nombre(et[-1][3], et[-1][0], yr, ORANGE if suite else cr, gras=True)
    # potence
    xb = X(n - 1) + CW * .5 + .2
    L.append(r"\draw[otNavy,line width=.9pt] (%s,.45) -- (%s,%s);" % (f(xb), f(xb), f(yr - .25)))
    larg = max(len(str(b)) * .25, len(qtxt.replace("{,}", ",")) * .235 + (.35 if suite else 0)) + .5
    L.append(r"\draw[otNavy,line width=.9pt] (%s,-.22) -- (%s,-.22);" % (f(xb), f(xb + larg)))
    L.append(r"\node[chiffre] (dv) at (%s,0) [anchor=base west] {$%d$};" % (f(xb + .22), b))
    qaff = qtxt + (r"\ldots" if suite else "")
    L.append(r"\node[chiffre,text=%s,font=\fontsize{12}{14}\selectfont\bfseries,anchor=base west] (qt) at (%s,%s) {$%s$};" % (
        cr, f(xb + .22), f(-RH), qaff))
    if noms:
        cl = VERT if mode == "corrige" else NAVY
        fl = r"fleche,%s" % cl
        L.append(r"\node[anchor=east,text=%s] (ld) at (%s,.1) {dividende};" % (cl, f(X(0) - .75)))
        L.append(r"\draw[%s] (ld.east) -- (%s,.1);" % (fl, f(X(0) - .2)))
        L.append(r"\node[anchor=east,text=%s] (lr) at (%s,%s) {reste};" % (cl, f(X(0) - .75), f(yr + .1)))
        L.append(r"\draw[%s] (lr.east) -- (%s,%s);" % (fl, f(X(xr) - .2), f(yr + .1)))
        xd = xb + larg + .45
        L.append(r"\node[anchor=west,text=%s] (lb) at (%s,.1) {diviseur};" % (cl, f(xd)))
        L.append(r"\draw[%s] (lb.west) -- ([xshift=1.5mm]dv.east);" % fl)
        L.append(r"\node[anchor=west,text=%s] (lq) at (%s,%s) {quotient};" % (cl, f(xd), f(-RH + .1)))
        L.append(r"\draw[%s] (lq.west) -- ([xshift=1.5mm]qt.east);" % fl)
    if egalite is None and not suite:
        r_ = int(reste) if reste.denominator == 1 else None
        egalite = r"$%s = %d \times %s + %s$ \quad avec \quad $%s < %d$" % (
            grand(dividende), b, grand(qtxt), r_, r_, b)
    if egalite:
        L.append(r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (
            cr, f((X(0) + xb + larg) / 2), f(yr - .5), egalite))
    return tikz(L)


def grand(s):
    """Espace des milliers dans un entier écrit en LaTeX : '1432' -> '1\\,432'."""
    if "," in s or len(s) <= 3:
        return s
    out = ""
    for i, c in enumerate(s):
        if i and (len(s) - i) % 3 == 0:
            out += r"\,"
        out += c
    return out


# ===================================================================== paquets de jetons
def jeton(x, y, coul, r=3.6):
    return r"\fill[%s] (%s,%s) circle (%spt);" % (coul, f(x), f(y), f(r))


def paquets(total, taille, mode="cours", egalite=True, legende=("paquets", "jetons"), e=.32):
    """total objets rangés par `taille` : paquets verticaux + reste en orange."""
    q, r = divmod(total, taille)
    coul = NAVY if mode == "cours" else VERT
    fond = "otSky" if mode == "cours" else "otGreen!12"
    L = []
    w = e + .28
    pas = w + .26
    H = taille * e + .2
    for s in range(q):
        x0 = s * pas
        L.append(r"\draw[%s,line width=.8pt,rounded corners=4pt,fill=%s] (%s,0) rectangle (%s,%s);" % (coul, fond, f(x0), f(x0 + w), f(H)))
        for i in range(taille):
            L.append(jeton(x0 + w / 2, .26 + i * e, NAVY))
    x0 = q * pas + .25
    for i in range(r):
        L.append(jeton(x0 + w / 2, .26 + i * e, "otOrange"))
    br = r"accol,decoration={brace,amplitude=5pt,raise=3pt,mirror}"
    L.append(r"\draw[%s,%s] (0,0) -- (%s,0);" % (coul, br, f(q * pas - .26)))
    L.append(r"\node[anchor=north,text=%s,align=center] at (%s,-.32) {$%d$ %s de $%d$\\$= %d$ %s};" % (
        coul, f((q * pas - .26) / 2), q, legende[0], taille, q * taille, legende[1]))
    if r:
        L.append(r"\node[anchor=north,text=%s,align=center] at (%s,-.32) {reste\\$%d$};" % (ORANGE, f(x0 + w / 2), r))
    if egalite:
        L.append(r"\node[anchor=south west,text=%s] at (0,%s) {$%d = %d \times %d + %d$};" % (
            INK if mode == "cours" else VERT, f(H + .18), total, taille, q, r))
    return tikz(L)


def billes_enonce():
    """47 billes en vrac (rangées de 10) et un sachet vide de 6 places."""
    e = .34
    L = []
    for i in range(47):
        rr, kk = divmod(i, 10)
        L.append(jeton(.2 + kk * e, -.2 - rr * e, NAVY, 4))
    L.append(r"\node[anchor=north,text=otInk] at (%s,%s) {$47$ billes};" % (f(.2 + 4.5 * e), f(-.2 - 4 * e - .3)))
    x0 = 10 * e + .9
    w, H = .6, 6 * .32 + .2
    L.append(r"\draw[otNavy,line width=.8pt,rounded corners=4pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (
        f(x0), f(-H - .05), f(x0 + w), f(-.05)))
    for i in range(6):
        L.append(r"\draw[otNavy!45,line width=.5pt,fill=white] (%s,%s) circle (3.6pt);" % (f(x0 + w / 2), f(-.05 - H + .26 + i * .32)))
    L.append(r"\node[anchor=west,text=otInk,align=left] at (%s,%s) {un sachet :\\$6$ billes};" % (f(x0 + w + .2), f(-.05 - H / 2)))
    return tikz(L)


# ===================================================================== schémas en barres
def barre(parts, y=0.0, h=.7, x0=0.0, fond="otSky", trait=NAVY):
    """parts : [(largeur, texte, couleur du texte)] ; renvoie (lignes, x_fin)."""
    L, x = [], x0
    for (w, txt, ct) in parts:
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, trait, f(x), f(y), f(x + w), f(y + h)))
        if txt:
            L.append(r"\node[text=%s] at (%s,%s) {%s};" % (ct, f(x + w / 2), f(y + h / 2), txt))
        x += w
    return L, x


def accolade(x1, x2, y, texte, coul, dessus=True, decal=.12):
    if dessus:
        return [r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (coul, f(x1), f(y + decal), f(x2), f(y + decal)),
                r"\node[anchor=south,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y + decal + .2), texte)]
    return [r"\draw[accol,%s,decoration={mirror}] (%s,%s) -- (%s,%s);" % (coul, f(x1), f(y - decal), f(x2), f(y - decal)),
            r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y - decal - .2), texte)]


def titre(x, y, texte):
    return r"\node[anchor=south west,text=otNavy,inner sep=0pt] at (%s,%s) {%s};" % (f(x), f(y), texte)


def deux_sens():
    """Cours : 35 billes partagées entre 5 enfants / rangées par sachets de 5."""
    L = []
    h = .7
    # partager
    L.append(titre(0, 2.05, r"\textbf{Partager} entre $5$ enfants"))
    c, xf = barre([(1.1, "?", NAVY)] * 5, y=0, h=h)
    L += c
    L += accolade(0, xf, h, r"$35$ billes", INK)
    L += accolade(0, xf, 0, r"$5$ parts égales : combien dans chacune ?", NAVY, dessus=False)
    # faire des groupes
    y2 = -3.5
    L.append(titre(0, y2 + 2.05, r"\textbf{Faire des sachets} de $5$ billes"))
    c, xf = barre([(1.1, "$5$", INK), (1.1, "$5$", INK), (2.2, r"$\ldots$", INK), (1.1, "$5$", INK)], y=y2, h=h)
    L += c
    L += accolade(0, xf, y2 + h, r"$35$ billes", INK)
    L += accolade(0, xf, y2, r"combien de sachets ?", NAVY, dessus=False)
    return tikz(L)


def crayons_corrige():
    """3251 : a) 48 crayons sur 6 tables ; b) 48 crayons par boîtes de 6."""
    L = []
    h = .7
    L.append(titre(0, 2.05, r"a) $48$ crayons sur $6$ tables"))
    c, xf = barre([(.92, r"$\mathbf{8}$", VERT)] * 6, y=0, h=h, fond="otGreen!12", trait=VERT)
    L += c
    L += accolade(0, xf, h, r"$48$ crayons", INK)
    L += accolade(0, .92, 0, r"une table", VERT, dessus=False)
    y2 = -3.5
    L.append(titre(0, y2 + 2.05, r"b) $48$ crayons par boîtes de $6$"))
    c, xf = barre([(.69, "$6$", INK)] * 8, y=y2, h=h)
    L += c
    L += accolade(0, xf, y2 + h, r"$48$ crayons", INK)
    L += accolade(0, xf, y2, r"$8$ boîtes", VERT, dessus=False)
    return tikz(L)


def verres_corrige():
    """3261 : 180 cL = 7 verres de 25 cL + 5 cL."""
    u = .031
    L = []
    c, xf = barre([(25 * u, "$25$", INK)] * 7, y=0, h=.7, fond="otGreen!12", trait=VERT)
    L += c
    L.append(r"\filldraw[fill=otOrange!25,draw=otOrange!85!black,line width=.8pt] (%s,0) rectangle (%s,.7);" % (f(xf), f(xf + 5 * u)))
    L += accolade(0, xf + 5 * u, .7, r"$1{,}8$ L $= 180$ cL", INK)
    L += accolade(0, xf, 0, r"$7$ verres pleins : $175$ cL", VERT, dessus=False)
    L.append(r"\node[anchor=west,text=%s,align=left] at (%s,.35) {reste\\$5$ cL};" % (ORANGE, f(xf + 5 * u + .2)))
    return tikz(L)


def tours_corrige():
    """3271 : 5 000 m = 12 tours de 400 m + 200 m."""
    u = .00105
    L = []
    parts = [(400 * u, "", INK)] * 12
    c, xf = barre(parts, y=0, h=.6, fond="otGreen!12", trait=VERT)
    L += c
    L.append(r"\filldraw[fill=otOrange!25,draw=otOrange!85!black,line width=.8pt] (%s,0) rectangle (%s,.6);" % (f(xf), f(xf + 200 * u)))
    L += accolade(0, xf + 200 * u, .6, r"course : $5\,000$ m", INK)
    L += accolade(0, xf, 0, r"$12$ tours complets : $4\,800$ m", VERT, dessus=False)
    L.append(r"\node[anchor=west,text=%s,align=left] at (%s,.3) {$200$ m :\\un demi-tour};" % (ORANGE, f(xf + 200 * u + .2)))
    L.append(r"\node[anchor=north west,text=otMuted] at (0,-1.0) {un rectangle vert : un tour de $400$ m};")
    return tikz(L)


# ===================================================================== tables, pages, cars
def table(x, y, occupes, coul_occ, total=8, w=.92, hgt=.36):
    """Une table vue de dessus : 4 places en haut, 4 en bas."""
    L = [r"\draw[otNavy,line width=.7pt,rounded corners=2pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + hgt))]
    for i in range(total):
        col, haut = i % 4, i < 4
        cx = x + w * (col + .5) / 4
        cy = y + hgt + .16 if haut else y - .16
        if i < occupes:
            L.append(r"\fill[%s] (%s,%s) circle (2.9pt);" % (coul_occ, f(cx), f(cy)))
        else:
            L.append(r"\draw[otMuted,line width=.6pt,fill=white] (%s,%s) circle (2.6pt);" % (f(cx), f(cy)))
    return L


def tables_cours():
    """102 personnes, tables de 8 : 12 tables pleines + 1 table de 6 personnes."""
    L = []
    px, py = 1.32, 1.2
    for t in range(13):
        rr, kk = divmod(t, 4)
        x, y = kk * px, -rr * py
        if t < 12:
            L += table(x, y, 8, NAVY)
        else:
            L += table(x, y, 6, "otOrange")
    xl = px + .05
    L.append(r"\node[anchor=west,text=%s,align=left] at (%s,%s) {13\textsuperscript{e} table : $6$ personnes,\\$2$ places libres};" % (
        ORANGE, f(xl), f(-3 * py + .18)))
    L.append(r"\node[anchor=south west,text=otInk] at (0,.75) {$102 = 8 \times 12 + 6$};")
    return tikz(L)


def page(x, y, pleines, coul):
    """Page d'album : 12 emplacements (4 colonnes, 3 lignes)."""
    c = .15
    L = [r"\draw[otMuted,line width=.6pt,fill=white] (%s,%s) rectangle (%s,%s);" % (f(x - .06), f(y - .06), f(x + 4 * c + .06), f(y + 3 * c + .06))]
    for i in range(12):
        rr, kk = divmod(i, 4)
        x1, y1 = x + kk * c + .015, y + (2 - rr) * c + .015
        if i < pleines:
            L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul, f(x1), f(y1), f(x1 + c - .03), f(y1 + c - .03)))
        else:
            L.append(r"\draw[otMuted,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (f(x1), f(y1), f(x1 + c - .03), f(y1 + c - .03)))
    return L


def album_corrige():
    """3260 : 250 photos, pages de 12 : 20 pages complètes + 1 page de 10 photos."""
    L = []
    px, py = .92, .8
    for p in range(21):
        rr, kk = divmod(p, 7)
        if p < 20:
            L += page(kk * px, -rr * py, 12, "otGreen!70")
        else:
            L += page(kk * px, -rr * py, 10, "otOrange")
    L.append(r"\node[anchor=south west,text=%s] at (-.06,.62) {$250 = 12 \times 20 + 10$};" % VERT)
    L.append(r"\node[anchor=north west,text=%s,align=left] at (-.06,%s) {$20$ pages complètes ($240$ photos)\\et une 21\textsuperscript{e} page : $10$ photos, $2$ places libres};" % (
        VERT, f(-2 * py - .25)))
    return tikz(L)


def cars_corrige():
    """3267 : 232 personnes, cars de 56 places : 4 cars pleins + 8 personnes."""
    u = .1
    L = []
    for i in range(5):
        y = -i * .72
        L.append(r"\node[anchor=east,text=otInk] at (-.15,%s) {car %d};" % (f(y + .25), i + 1))
        if i < 4:
            L.append(r"\filldraw[fill=otGreen!12,draw=%s,line width=.8pt] (0,%s) rectangle (%s,%s);" % (VERT, f(y), f(56 * u), f(y + .5)))
            L.append(r"\node[text=%s] at (%s,%s) {$56$ personnes};" % (VERT, f(28 * u), f(y + .25)))
        else:
            L.append(r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y), f(56 * u), f(y + .5)))
            L.append(r"\filldraw[fill=otOrange!30,draw=otOrange!85!black,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y), f(8 * u), f(y + .5)))
            L.append(r"\node[text=%s] at (%s,%s) {$8$};" % (ORANGE, f(4 * u), f(y + .25)))
            L.append(r"\node[text=otMuted] at (%s,%s) {$48$ places libres};" % (f(32 * u), f(y + .25)))
    L.append(r"\node[anchor=north west,text=%s] at (-1.1,%s) {$232 = 56 \times 4 + 8$ : il faut $5$ cars};" % (VERT, f(-4 * .72 - .2)))
    return tikz(L)


# ===================================================================== rectangles de diviseurs (modèle 262)
def rectangles(n, formes, u=.2):
    """Rangements de n carreaux en rectangles l × h (corrigé, en vert)."""
    L = []
    y = 0.0
    for (l, h) in formes:
        y -= h * u
        x1, y1 = l * u, y + h * u
        L.append(r"\fill[otGreen!14] (0,%s) rectangle (%s,%s);" % (f(y), f(x1), f(y1)))
        for i in range(1, l):
            L.append(r"\draw[otGreenDark!35,line width=.3pt] (%s,%s) -- (%s,%s);" % (f(i * u), f(y), f(i * u), f(y1)))
        for j in range(1, h):
            L.append(r"\draw[otGreenDark!35,line width=.3pt] (0,%s) -- (%s,%s);" % (f(y + j * u), f(x1), f(y + j * u)))
        L.append(r"\draw[%s,line width=.75pt] (0,%s) rectangle (%s,%s);" % (VERT, f(y), f(x1), f(y1)))
        L.append(r"\node[anchor=west,text=otInk] at (%s,%s) {$%d = %d \times %d$};" % (f(x1 + .18), f(y + h * u / 2), n, l, h))
        y -= .3
    divs = sorted({d for (l, h) in formes for d in (l, h)})
    txt = " ; ".join("$%d$" % d for d in divs)
    L.append(r"\node[anchor=north west,text=%s,inner sep=0pt,align=left] at (0,%s) {Diviseurs de $%d$ : %s};" % (VERT, f(y - .05), n, txt))
    return tikz(L)


# ===================================================================== rangs de salades
def salades_corrige():
    """3268 : 84 salades en 14 rangs de 6 ou en 12 rangs de 7 (un rang = une colonne)."""
    e, ec = .27, .37
    L = []
    for bloc, (rangs, par_rang) in enumerate([(14, 6), (12, 7)]):
        y0 = -bloc * 3.15
        L.append(r"\node[anchor=south west,text=%s] at (-.2,%s) {$%d$ rangs de $%d$ salades : $%d \times %d = 84$};" % (
            VERT, f(y0 + .08), rangs, par_rang, rangs, par_rang))
        for c in range(rangs):
            x = c * ec
            L.append(r"\draw[otGreenDark!70,line width=.5pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (
                f(x - .16), f(y0), f(x + .16), f(y0 - .3 - (par_rang - 1) * e)))
            for s in range(par_rang):
                L.append(r"\draw[otGreenDark,line width=.5pt,fill=otGreen!35] (%s,%s) circle (3.3pt);" % (f(x), f(y0 - .15 - s * e)))
        L.append(r"\node[anchor=west,text=otMuted,align=left] at (%s,%s) {un cadre :\\un rang};" % (
            f((rangs - 1) * ec + .3), f(y0 - .15 - (par_rang - 1) * e / 2)))
    return tikz(L)


# ===================================================================== FIGURES
# ---- cours et fiche
FIGURES["cours_deux_sens"] = deux_sens()
FIGURES["cours_paquets"] = paquets(29, 6, "cours")
FIGURES["cours_division_annotee"] = division("853", 4, "cours", noms=True)
FIGURES["cours_division_23"] = division("875", 23, "cours")
FIGURES["cours_tables"] = tables_cours()
FIGURES["cours_division_decimale"] = division(
    "25", 6, "cours", zeros=4, suite=True,
    egalite=r"le reste $4$ revient sans fin : $25 \div 6 = 4{,}1666\ldots$")

# ---- exercices
FIGURES["ex3251_corrige"] = crayons_corrige()
FIGURES["ex3253_enonce"] = billes_enonce()
FIGURES["ex3253_corrige"] = paquets(47, 6, "corrige", legende=("sachets", "billes"))
FIGURES["ex3256_a_corrige"] = division("917", 4)
FIGURES["ex3256_b_corrige"] = division("1432", 7)
FIGURES["ex3256_c_corrige"] = division("6048", 8)
FIGURES["ex3258_a_corrige"] = division("1000", 24)
FIGURES["ex3258_b_corrige"] = division("3785", 37)
FIGURES["ex3260_corrige"] = album_corrige()
FIGURES["ex3262_corrige"] = rectangles(28, [(28, 1), (14, 2), (7, 4)], u=.19)
FIGURES["ex3261_jus_corrige"] = division("1,8", 8, zeros=2, egalite=r"$1{,}8 \div 8 = 0{,}225$")
FIGURES["ex3261_verres_corrige"] = verres_corrige()
FIGURES["ex3261_ruban_corrige"] = division(
    "10", 3, zeros=3, suite=True, egalite=r"le reste $1$ revient sans fin : $10 \div 3 = 3{,}333\ldots$")
FIGURES["ex3267_division_corrige"] = division("232", 56)
FIGURES["ex3267_cars_corrige"] = cars_corrige()
FIGURES["ex3268_corrige"] = salades_corrige()
FIGURES["ex3271_dossards_corrige"] = division("347", 25)
FIGURES["ex3271_tours_corrige"] = tours_corrige()
FIGURES["ex3271_dons_corrige"] = division("2082", 4, zeros=1, egalite=r"$2\,082 \div 4 = 520{,}5$")


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["cours_diviseurs_18"] = rectangles(18, [(18, 1), (9, 2), (6, 3)], u=.22)


def cours_cahiers():
    w = .48
    L = [titre(0, 1.0, r"$150$ cahiers, paquets de $12$")]
    parts = [(w, r"\footnotesize $12$", NAVY) for _ in range(12)]
    B, x = barre(parts, y=0, h=.6)
    L += B
    L.append(r"\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.8pt] (%s,0) rectangle (%s,.6);" % (f(x), f(x + w / 2)))
    L.append(r"\node[text=otGreenDark] at (%s,.3) {\footnotesize $6$};" % f(x + w / 4))
    L.append(r"\draw[%s,line width=.8pt,dash pattern=on 2pt off 1.5pt] (%s,0) rectangle (%s,.6);" % (ORANGE, f(x + w / 2), f(x + w)))
    L += accolade(0, x, 0, r"$12$ paquets complets : $12 \times 12 = 144$", VERT, dessus=False)
    L.append(r"\node[anchor=west,text=%s] at (%s,.3) {il manque $6$};" % (ORANGE, f(x + w + .12)))
    L.append(r"\node[anchor=north,text=otGreenDark] at (%s,-1.2) {$150 = 12 \times 12 + 6$ ; reste $6 < 12$};" % f(x / 2))
    return tikz(L)


FIGURES["cours_cahiers"] = cours_cahiers()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
