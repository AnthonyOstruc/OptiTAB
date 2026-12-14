# -*- coding: utf-8 -*-
"""Figures de la page « Le circuit électrique : exercices corrigés (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/circuit-electrique-5e --planche --jobs 3

Chaque schéma électrique est décrit une seule fois, élément par élément, dans
SCHEMAS : (sorte, point de départ, point d'arrivée, nom). Le dessin en est tiré
(symboles normalisés, pile : trait long et fin = borne +, DEL passante du
départ vers l'arrivée) et l'état de chaque récepteur (lampe éteinte, éclat
faible ou normal, moteur en marche, DEL allumée) est calculé par etats() : le
courant ne passe que dans une boucle fermée qui va de la borne + à la borne −
de la pile, une DEL ne le laisse passer que dans son sens passant, un récepteur
dont les bornes sont reliées par un fil est court-circuité, et une pile dont
les bornes sont reliées par des fils seuls est en court-circuit. ../verifier.py
refait ce calcul d'une autre façon et relit chaque dessin.

Couleurs : courant en rouge, boucles et branches chacune de sa couleur,
générateur en bleu, récepteurs en orange, fil de cuivre nu couleur cuivre.

La page a 3 exercices : ex1_* (la lampe frontale), ex2_* (les deux lampes de la
maquette) et ex3_* (synthèse : la cabane du potager).
"""
import math

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
GRIS, COURANT, GEN, REC = "otMuted", "cCourant", "cGen", "cRec"

PREAMBULE_EXTRA = r"""
\definecolor{cCourant}{HTML}{C8323F}
\definecolor{cGen}{HTML}{2F6DB5}
\definecolor{cRec}{HTML}{D9822B}
\definecolor{cBoucleUn}{HTML}{2E9E5B}
\definecolor{cBoucleDeux}{HTML}{8E5BC2}
\definecolor{cPrincipale}{HTML}{3F7FBF}
\definecolor{cCuivre}{HTML}{B5651D}
\definecolor{cBoitier}{HTML}{4B5563}
\definecolor{cPile}{HTML}{F2B544}
\definecolor{cBandeau}{HTML}{E2574C}
\tikzset{
  fil/.style={otInk!85,line width=0.9pt},
  filnu/.style={cCuivre,line width=1.3pt},
  courant/.style={cCourant,line width=1.1pt,-{Stealth[length=2.4mm,width=2mm]}},
}
"""

TENSION_PILE = "4{,}5"          # tension de la pile plate, en V (écrite comme dans la page)


def f2(x):
    return f"{float(x):.3f}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


# ---------------------------------------------------------------------------
# Modèle électrique : quels récepteurs fonctionnent ?
# ---------------------------------------------------------------------------
RECEPTEURS = ("L", "M", "R", "DEL")
ZERO = ("fil", "nu", "Kf")                 # éléments sans récepteur : un fil, un fil nu, un interrupteur fermé


def cle(p):
    return (round(p[0], 3), round(p[1], 3))


def etats(elems):
    """État de chaque élément (indice -> état) et sens du courant dans chaque élément parcouru (indice -> {+1, -1}).
    +1 : du point de départ vers le point d'arrivée de l'élément."""
    piles = [i for i, e in enumerate(elems) if e[0] == "pile"]
    assert len(piles) == 1
    moins, plus = cle(elems[piles[0]][1]), cle(elems[piles[0]][2])
    voisins = {}
    for i, (k, p, q, _) in enumerate(elems):
        if k in ("pile", "K", "vide"):
            continue
        voisins.setdefault(cle(p), []).append((i, cle(q), +1))
        if k != "DEL":
            voisins.setdefault(cle(q), []).append((i, cle(p), -1))
        else:
            voisins.setdefault(cle(q), [])

    def relies(a, b):
        vus, pile_ = {a}, [a]
        while pile_:
            n = pile_.pop()
            for i, m, _ in voisins.get(n, []):
                if elems[i][0] in ZERO and m not in vus:
                    vus.add(m)
                    pile_.append(m)
        return b in vus

    etat, sens = {}, {}
    court = relies(plus, moins)
    chemins = []

    def explore(n, vus, chemin):
        if n == moins:
            chemins.append(list(chemin))
            return
        for i, m, s in voisins.get(n, []):
            if m not in vus:
                vus.add(m)
                chemin.append((i, s))
                explore(m, vus, chemin)
                chemin.pop()
                vus.discard(m)

    explore(plus, {plus}, [])
    actifs = {i for i, (k, p, q, _) in enumerate(elems) if k in RECEPTEURS and not relies(cle(p), cle(q))}
    # chemin parcouru par le courant : sans récepteur court-circuité ; avec au moins un récepteur, sauf si la pile est en court-circuit
    valides = []
    for c in chemins:
        recs = [j for j, _ in c if elems[j][0] in RECEPTEURS]
        if any(j not in actifs for j in recs):
            continue
        if (court and not recs) or (not court and recs):
            valides.append(c)
    for i, (k, p, q, _) in enumerate(elems):
        if k not in RECEPTEURS:
            continue
        passages = [c for c in valides if any(j == i for j, _ in c)]
        if court or not passages:
            etat[i] = "eteint"
        else:
            n_ = min(sum(1 for j, _ in c if elems[j][0] in RECEPTEURS) for c in passages)
            etat[i] = ("normal" if n_ == 1 else "faible") if k == "L" else "marche"
    for c in valides:
        for j, s in c:
            sens.setdefault(j, set()).add(s)
    return etat, sens, court


# ---------------------------------------------------------------------------
# Symboles normalisés
# ---------------------------------------------------------------------------
DEMI = {"pile": (0.08, 0.08), "R": (0.4, 0.4), "L": (0.25, 0.25), "M": (0.3, 0.3), "K": (0.3, 0.3), "Kf": (0.3, 0.3),
        "DEL": (0.18, 0.14), "vide": (0.3, 0.3)}
FOND_LAMPE = {"eteint": "white", "faible": "yellow!18", "normal": "yellow!45"}
RAYON_LAMPE = {"faible": 0.40, "normal": 0.50}


def corps(t, kind, etat, cote):
    c = cote
    if kind == "pile":
        t.append(r"\draw[otInk, line width=0.9pt] (0.08,-0.34) -- (0.08,0.34);")
        t.append(r"\draw[otInk, line width=2.6pt] (-0.08,-0.18) -- (-0.08,0.18);")
        t.append(rf"\node[text=cCourant, font={TXT}, inner sep=0pt] at (0.27,{0.4 * c:.2f}) {{$+$}};")
        t.append(rf"\node[text=cGen, font={TXT}, inner sep=0pt] at (-0.27,{0.4 * c:.2f}) {{$-$}};")
    elif kind == "R":
        t.append(r"\draw[fil, fill=white] (-0.4,-0.14) rectangle (0.4,0.14);")
    elif kind == "L":
        if etat in RAYON_LAMPE:
            for a in (45, 135, 225, 315):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                t.append(rf"\draw[otOrange, line width=0.9pt, line cap=round] ({0.32 * ca:.3f},{0.32 * sa:.3f}) -- ({RAYON_LAMPE[etat] * ca:.3f},{RAYON_LAMPE[etat] * sa:.3f});")
        t.append(rf"\draw[fil, fill={FOND_LAMPE[etat]}] (0,0) circle (0.25);")
        t.append(r"\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);")
    elif kind == "M":
        t.append(r"\draw[fil, fill=white] (0,0) circle (0.3);")
        t.append(rf"\node[text=otInk, font={TXT}, inner sep=0pt] at (0,0) {{M}};")
        if etat == "marche":
            t.append(rf"\draw[otOrange!85!black, line width=0.8pt, -{{Stealth[length=1.6mm]}}] (0.42,{0.05 * c:.2f}) arc[start angle={8 * c}, end angle={80 * c}, radius=0.42];")
    elif kind == "K":
        t.append(rf"\draw[fil, line cap=round] (-0.3,0) -- (0.22,{0.3 * c:.2f});")
        t.append(r"\fill[otInk] (-0.3,0) circle (0.05);")
        t.append(r"\draw[fil, fill=white] (0.3,0) circle (0.05);")
    elif kind == "Kf":
        t.append(r"\draw[fil] (-0.3,0) -- (0.3,0);")
        t.append(r"\fill[otInk] (-0.3,0) circle (0.05);")
        t.append(r"\fill[otInk] (0.3,0) circle (0.05);")
    elif kind == "DEL":
        if etat == "marche":
            t.append(r"\fill[yellow!50] (-0.02,0) circle (0.36);")
        t.append(r"\draw[fil, fill=white, line join=round] (-0.18,-0.2) -- (-0.18,0.2) -- (0.14,0) -- cycle;")
        t.append(r"\draw[fil] (0.14,-0.2) -- (0.14,0.2);")
        for dx in (-0.06, 0.08):
            t.append(rf"\draw[otOrange!85!black, line width=0.7pt, -{{Stealth[length=1.4mm]}}] ({dx:.2f},{0.25 * c:.2f}) -- ({dx + 0.17:.2f},{0.48 * c:.2f});")
    elif kind == "vide":
        t.append(r"\draw[fil, fill=white] (-0.3,0) circle (0.06);")
        t.append(r"\draw[fil, fill=white] (0.3,0) circle (0.06);")
    else:
        raise ValueError(kind)


def dessiner(t, elems, etat=None, cotes=None):
    """Dessine un schéma : fils, symboles, nœuds (points où se rejoignent au moins trois fils)."""
    etat = etat if etat is not None else etats(elems)[0]
    cotes = cotes or {}
    degre = {}
    for i, (k, p, q, _) in enumerate(elems):
        degre[cle(p)] = degre.get(cle(p), 0) + 1
        degre[cle(q)] = degre.get(cle(q), 0) + 1
        if k in ("fil", "nu"):
            t.append(rf"\draw[{'fil' if k == 'fil' else 'filnu'}] ({f2(p[0])},{f2(p[1])}) -- ({f2(q[0])},{f2(q[1])});")
            continue
        (x1, y1), (x2, y2) = p, q
        lg = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / lg, (y2 - y1) / lg
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        h1, h2 = DEMI[k]
        t.append(rf"\draw[fil] ({f2(x1)},{f2(y1)}) -- ({f2(cx - ux * h1)},{f2(cy - uy * h1)});")
        t.append(rf"\draw[fil] ({f2(cx + ux * h2)},{f2(cy + uy * h2)}) -- ({f2(x2)},{f2(y2)});")
        t.append(rf"\begin{{scope}}[shift={{({f2(cx)},{f2(cy)})}}, rotate={math.degrees(math.atan2(uy, ux)):.1f}]")
        corps(t, k, etat.get(i), cotes.get(i, 1))
        t.append(r"\end{scope}")
    for (x, y), d in sorted(degre.items()):
        if d >= 3:
            t.append(rf"\fill[otInk] ({f2(x)},{f2(y)}) circle (0.07);")


def fleche_courant(t, elems, sens, i, frac=0.5, lg=0.36):
    """Flèche du courant posée sur le fil i, dans le sens calculé par etats()."""
    k, p, q, _ = elems[i]
    assert k in ("fil", "nu") and len(sens.get(i, ())) == 1, (i, sens.get(i))
    s = next(iter(sens[i]))
    (x1, y1), (x2, y2) = (p, q) if s > 0 else (q, p)
    lgt = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / lgt, (y2 - y1) / lgt
    cx, cy = x1 + (x2 - x1) * frac, y1 + (y2 - y1) * frac
    t.append(rf"\draw[courant] ({f2(cx - ux * lg / 2)},{f2(cy - uy * lg / 2)}) -- ({f2(cx + ux * lg / 2)},{f2(cy + uy * lg / 2)});")


def surligne(t, pts, coul, epais=6, opacite=0.35, cycle=False):
    t.append(rf"\draw[{coul}, line width={epais}pt, opacity={opacite}, line join=round, line cap=round] "
             + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + (" -- cycle;" if cycle else ";"))


# ---------------------------------------------------------------------------
# Les schémas de la page
# ---------------------------------------------------------------------------
def frontale(x0=0.9, y0=0.4, W=3.2, H=2.2, k="Kf", pile_endroit=True):
    """Lampe frontale : pile, interrupteur, résistance de protection, DEL (passante de droite à gauche, en bas)."""
    xd, yh = x0 + W, y0 + H
    pile = ("pile", (x0, y0), (x0, yh), "pile") if pile_endroit else ("pile", (x0, yh), (x0, y0), "pile")
    return [pile,
            ("fil", (x0, yh), (x0 + 0.8, yh), ""), (k, (x0 + 0.8, yh), (x0 + 2.0, yh), "K"), ("fil", (x0 + 2.0, yh), (xd, yh), ""),
            ("fil", (xd, yh), (xd, yh - 0.5), ""), ("R", (xd, yh - 0.5), (xd, y0 + 0.5), "R"), ("fil", (xd, y0 + 0.5), (xd, y0), ""),
            ("fil", (xd, y0), (xd - 1.1, y0), ""), ("DEL", (xd - 1.1, y0), (xd - 2.3, y0), "DEL"), ("fil", (xd - 2.3, y0), (x0, y0), "")]


def serie(x0, y0=0.4, W=2.8, H=2.2, k="Kf", l1="L"):
    """Montage A : pile, interrupteur, L1 (à droite) et L2 (en bas) en série."""
    xd, yh = x0 + W, y0 + H
    return [("pile", (x0, y0), (x0, yh), "pile"),
            ("fil", (x0, yh), (x0 + 0.6, yh), ""), (k, (x0 + 0.6, yh), (x0 + 1.8, yh), "K"), ("fil", (x0 + 1.8, yh), (xd, yh), ""),
            ("fil", (xd, yh), (xd, yh - 0.4), ""), (l1, (xd, yh - 0.4), (xd, y0 + 0.7), "L1"), ("fil", (xd, y0 + 0.7), (xd, y0), ""),
            ("fil", (xd, y0), (xd - 0.6, y0), ""), ("L", (xd - 0.6, y0), (x0 + 0.6, y0), "L2"), ("fil", (x0 + 0.6, y0), (x0, y0), "")]


def derivation(x0, y0=0.4, H=2.2, k="Kf", l1="L", xa=1.8, xb=3.0):
    """Montage B : pile et interrupteur dans la branche principale ; L1 et L2 chacune dans sa branche."""
    yh = y0 + H
    return [("pile", (x0, y0), (x0, yh), "pile"),
            ("fil", (x0, yh), (x0 + 0.25, yh), ""), (k, (x0 + 0.25, yh), (x0 + 1.25, yh), "K"), ("fil", (x0 + 1.25, yh), (x0 + xa, yh), ""),
            ("fil", (x0 + xa, yh), (x0 + xb, yh), ""),
            ("fil", (x0 + xa, yh), (x0 + xa, yh - 0.45), ""), (l1, (x0 + xa, yh - 0.45), (x0 + xa, y0 + 0.65), "L1"), ("fil", (x0 + xa, y0 + 0.65), (x0 + xa, y0), ""),
            ("fil", (x0 + xb, yh), (x0 + xb, yh - 0.45), ""), ("L", (x0 + xb, yh - 0.45), (x0 + xb, y0 + 0.65), "L2"), ("fil", (x0 + xb, y0 + 0.65), (x0 + xb, y0), ""),
            ("fil", (x0 + xb, y0), (x0 + xa, y0), ""), ("fil", (x0 + xa, y0), (x0, y0), "")]


def cabane(x0=0.7, y0=0.4, H=2.4, k1="Kf", k2="Kf", fil_nu=False):
    """Cabane : pile et K1 dans la branche principale ; la lampe L dans une branche ; K2 et le moteur M dans l'autre."""
    yh, xl, xm = y0 + H, x0 + 2.2, x0 + 4.0
    e = [("pile", (x0, y0), (x0, yh), "pile"),
         ("fil", (x0, yh), (x0 + 0.3, yh), ""), (k1, (x0 + 0.3, yh), (x0 + 1.5, yh), "K1"), ("fil", (x0 + 1.5, yh), (xl, yh), ""),
         ("fil", (xl, yh), (xm, yh), ""),
         ("fil", (xl, yh), (xl, yh - 0.5), ""), ("L", (xl, yh - 0.5), (xl, y0 + 0.5), "L"), ("fil", (xl, y0 + 0.5), (xl, y0), ""),
         (k2, (xm, yh), (xm, yh - 1.0), "K2"), ("M", (xm, yh - 1.0), (xm, y0 + 0.5), "M"), ("fil", (xm, y0 + 0.5), (xm, y0), ""),
         ("fil", (xm, y0), (xl, y0), ""), ("fil", (xl, y0), (x0, y0), "")]
    if fil_nu:
        e += [("nu", (xl, yh - 0.5), (x0 + 1.5, yh - 0.5), ""), ("nu", (x0 + 1.5, yh - 0.5), (x0 + 1.5, y0 + 0.5), ""),
              ("nu", (x0 + 1.5, y0 + 0.5), (xl, y0 + 0.5), "")]
    return e


SCHEMAS = {}          # figure -> liste des schémas dessinés (relus par verifier.py)


def noms(t, elems, places):
    """Nom de chaque élément : places = {nom: (dx, dy, ancre)} par rapport au milieu de l'élément."""
    for k, p, q, nom in elems:
        if nom in places:
            dx, dy, ancre, texte = places[nom]
            etiq(t, (p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy, texte, ancre=ancre)


# ---------------------------------------------------------------------------
# Exercice 1 : la lampe frontale
# ---------------------------------------------------------------------------
# Bornes du montage réel (relues par verifier.py) : pile, interrupteur, résistance, DEL
P_PLUS, P_MOINS = (0.92, 1.80), (1.78, 2.02)
K_A, K_B = (2.45, 2.60), (3.05, 2.60)
R_A, R_B = (3.55, 2.60), (4.45, 2.60)
D_PLUS, D_MOINS = (4.55, 1.78), (4.70, 1.52)
FILS_MONTAGE = [[P_PLUS, (0.92, 2.60), K_A], [K_B, R_A], [R_B, (4.55, 2.60), D_PLUS],
                [D_MOINS, (4.70, 1.20), (3.00, 1.20), (3.00, 2.20), (1.78, 2.20), P_MOINS]]


def montage(t, roles):
    t.append(r"\draw[cBandeau!80!black, line width=0.8pt, fill=cBandeau!70] (-0.45,1.25) rectangle (0.25,2.05);")
    t.append(r"\draw[cBandeau!80!black, line width=0.8pt, fill=cBandeau!70] (5.55,1.25) rectangle (6.25,2.05);")
    t.append(r"\draw[cBoitier, line width=1pt, fill=cBoitier!10, rounded corners=6pt] (0.25,0.3) rectangle (5.55,3.05);")
    # pile plate : lamelle courte = borne +, lamelle longue = borne −
    t.append(r"\draw[otInk!75, line width=0.8pt, fill=cPile, rounded corners=2pt] (0.6,0.6) rectangle (2.1,1.55);")
    t.append(r"\draw[otInk!40, line width=0.4pt, fill=white, rounded corners=1pt] (0.98,0.92) rectangle (1.72,1.22);")
    etiq(t, 1.35, 1.07, rf"${TENSION_PILE}$ V", police=PETIT)
    t.append(r"\draw[otInk!70, line width=0.5pt, fill=yellow!60!brown!60] (0.85,1.55) rectangle (0.99,1.80);")
    t.append(r"\draw[otInk!70, line width=0.5pt, fill=yellow!60!brown!60] (1.71,1.55) rectangle (1.85,2.02);")
    etiq(t, 0.76, 1.70, r"$+$", ancre="east", coul=COURANT, police=PETIT)
    etiq(t, 1.62, 1.80, r"$-$", ancre="east", coul=GEN, police=PETIT)
    # interrupteur ouvert, sur son socle
    t.append(r"\draw[otInk!70, line width=0.6pt, fill=otInk!25] (2.35,2.47) rectangle (3.15,2.55);")
    t.append(r"\draw[otInk, line width=1.1pt, line cap=round] (2.45,2.60) -- (2.95,2.95);")
    t.append(r"\fill[otInk] (2.45,2.60) circle (0.05);")
    t.append(r"\draw[otInk, line width=0.7pt, fill=white] (3.05,2.60) circle (0.05);")
    # résistance de protection : corps à anneaux de couleur
    t.append(r"\draw[otInk, line width=0.7pt] (3.55,2.60) -- (3.70,2.60) (4.30,2.60) -- (4.45,2.60);")
    t.append(r"\draw[otInk!80, line width=0.6pt, fill=yellow!25!orange!20, rounded corners=1.5pt] (3.70,2.49) rectangle (4.30,2.71);")
    for x, coul in ((3.82, "brown"), (3.94, "black"), (4.06, "red!80!black"), (4.20, "yellow!70!orange")):
        t.append(rf"\fill[{coul}] ({f2(x - 0.025)},2.49) rectangle ({f2(x + 0.025)},2.71);")
    # DEL : pattes vers la gauche (la plus longue est la borne +), dôme tourné vers l'avant
    t.append(r"\draw[otInk!80, line width=0.7pt] (4.55,1.78) -- (4.95,1.78) (4.70,1.52) -- (4.95,1.52);")
    t.append(r"\draw[otInk!80, line width=0.7pt, fill=white!85!yellow] (4.95,1.40) -- (5.15,1.40) arc[start angle=-90, end angle=90, radius=0.25] -- (4.95,1.90) -- cycle;")
    for pts in FILS_MONTAGE:
        t.append(r"\draw[otInk!70, line width=1pt, line join=round] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + ";")
    # textes : rôle de chaque élément (corrigé) ou simple nom (énoncé)
    t.append(r"\draw[otMuted, line width=0.6pt] (2.66,2.77) -- (2.55,3.28);")
    t.append(r"\draw[otMuted, line width=0.6pt] (4.0,2.75) -- (4.15,3.28);")
    t.append(r"\draw[otMuted, line width=0.6pt] (0.95,0.6) -- (0.95,0.05);")
    t.append(r"\draw[otMuted, line width=0.6pt] (3.85,1.2) -- (3.85,0.05);")
    t.append(r"\draw[otMuted, line width=0.6pt] (5.3,1.4) -- (5.3,0.05);")
    if roles:
        etiq(t, 2.55, 3.32, r"interrupteur", ancre="south east", police=PETIT)
        etiq(t, 4.15, 3.32, r"récepteur : la résistance", ancre="south west", coul=REC, police=PETIT)
        etiq(t, 0.95, -0.02, r"générateur : la pile", ancre="north", coul=GEN, police=PETIT)
        etiq(t, 3.85, -0.02, r"fils de connexion", ancre="north", police=PETIT)
        etiq(t, 5.3, -0.02, r"récepteur : la DEL", ancre="north west", coul=REC, police=PETIT)
    else:
        etiq(t, 2.55, 3.32, r"interrupteur", ancre="south east", coul=GRIS, police=PETIT)
        etiq(t, 4.15, 3.32, r"résistance de protection", ancre="south west", coul=GRIS, police=PETIT)
        etiq(t, 0.95, -0.02, rf"pile de ${TENSION_PILE}$ V", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, 3.85, -0.02, r"fils de connexion", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, 5.3, -0.02, r"DEL", ancre="north", coul=GRIS, police=PETIT)


NOMS_FRONTALE = {"pile": (-0.55, 0.0, "east", r"pile"), "K": (0.0, 0.45, "south", r"interrupteur fermé"),
                 "R": (0.32, 0.2, "west", r"résistance"), "DEL": (0.0, -0.62, "north", r"DEL")}


def ex1(qn):
    t = debut()
    if qn in (0, 1):
        montage(t, roles=qn == 1)
        return fin(t)
    e = frontale(pile_endroit=qn != 4)
    SCHEMAS[qn] = [e]
    etat, sens, _ = etats(e)
    dessiner(t, e, etat, cotes={0: -1} if qn == 4 else None)
    noms(t, e, NOMS_FRONTALE)
    etiq(t, 4.1 + 0.32, 1.5 - 0.2, r"de protection", ancre="west")
    if qn == 3:
        for i in (1, 3, 4, 6, 7, 9):
            fleche_courant(t, e, sens, i)
        etiq(t, 2.5, -0.7, r"le courant va de la borne $+$ vers la borne $-$", ancre="north", coul=COURANT, police=PETIT)
        etiq(t, 2.5, -1.1, r"à l’extérieur de la pile", ancre="north", coul=COURANT, police=PETIT)
    elif qn == 4:
        etiq(t, 2.5, -0.7, r"DEL dans le sens bloquant : pas de courant,", ancre="north", coul=COURANT, police=PETIT)
        etiq(t, 2.5, -1.1, r"la DEL reste éteinte", ancre="north", coul=COURANT, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les deux lampes de la maquette
# ---------------------------------------------------------------------------
XA, XB = 0.55, 4.95                      # origines des montages A et B
NOMS_A = {"K": (0.0, 0.42, "south", r"$K$"), "L1": (0.42, 0.0, "west", r"$L_1$"), "L2": (0.0, -0.4, "north", r"$L_2$")}
NOMS_B = {"K": (0.0, 0.42, "south", r"$K$"), "L1": (0.4, 0.0, "west", r"$L_1$"), "L2": (0.4, 0.0, "west", r"$L_2$")}


def ex2(qn):
    t = debut()
    k = "K" if qn == 0 else "Kf"
    l1 = "vide" if qn == 3 else "L"
    if qn == 4:
        e = derivation(1.2, H=2.4, k=k, xa=2.2, xb=3.8)
        SCHEMAS[qn] = [e]
        x0, y0, yh, xa, xb = 1.2, 0.4, 2.8, 3.4, 5.0
        surligne(t, [(xa, y0), (x0, y0), (x0, yh), (xa, yh)], "cPrincipale")
        surligne(t, [(xa, yh), (xa, y0)], "cBoucleUn")
        surligne(t, [(xa, yh), (xb, yh), (xb, y0), (xa, y0)], "cBoucleDeux")
        dessiner(t, e)
        noms(t, e, {"K": (0.0, 0.42, "south", r"$K$"), "L1": (0.4, 0.0, "west", r"$L_1$"), "L2": (0.4, 0.0, "west", r"$L_2$")})
        etiq(t, xa, yh + 0.12, r"nœud", ancre="south west", police=PETIT)
        etiq(t, xa, y0 - 0.12, r"nœud", ancre="north west", police=PETIT)
        for x_, y_, texte, coul in ((x0 - 0.62, 1.8, r"branche", "cPrincipale"), (x0 - 0.62, 1.42, r"principale", "cPrincipale"),
                                    (xa + 0.15, 1.0, r"branche", "cBoucleUn"), (xa + 0.15, 0.68, r"de $L_1$", "cBoucleUn"),
                                    (xb + 0.15, 1.0, r"branche", "cBoucleDeux"), (xb + 0.15, 0.68, r"de $L_2$", "cBoucleDeux")):
            etiq(t, x_, y_, texte, ancre="east" if x_ < x0 else "west", coul=coul, police=PETIT)
        etiq(t, (x0 + xb) / 2, -0.35, r"$2$ nœuds et $3$ branches", ancre="north", police=TXT)
        return fin(t)
    a, b = serie(XA, k=k, l1=l1), derivation(XB, k=k, l1=l1)
    SCHEMAS[qn] = [a, b]
    if qn == 1:
        y0, yh = 0.4, 2.6
        surligne(t, [(XA, y0), (XA, yh), (XA + 2.8, yh), (XA + 2.8, y0)], "cBoucleUn", epais=7, cycle=True)
        surligne(t, [(XB, y0), (XB, yh), (XB + 1.8, yh), (XB + 1.8, y0)], "cBoucleUn", epais=7, cycle=True)
        surligne(t, [(XB, y0), (XB, yh), (XB + 3.0, yh), (XB + 3.0, y0)], "cBoucleDeux", epais=3.5, opacite=0.5, cycle=True)
    dessiner(t, a)
    dessiner(t, b)
    noms(t, a, {k_: v_ for k_, v_ in NOMS_A.items() if not (qn == 3 and k_ == "L1")})
    noms(t, b, {k_: v_ for k_, v_ in NOMS_B.items() if not (qn == 3 and k_ == "L1")})
    titres = {0: (r"montage A", r"montage B"), 1: (r"montage A : $1$ boucle", r"montage B : $2$ boucles"),
              2: (r"montage A", r"montage B"), 3: (r"montage A", r"montage B")}[qn]
    etiq(t, XA + 1.4, 3.55, titres[0], ancre="south", police=AFF)
    etiq(t, XB + 1.5, 3.55, titres[1], ancre="south", police=AFF)
    bas = {1: (r"en série", r"en dérivation"), 2: (r"éclat faible", r"éclat normal"), 3: (r"$L_2$ s’éteint", r"$L_2$ reste allumée")}
    if qn in bas:
        etiq(t, XA + 1.4, -0.55, bas[qn][0], ancre="north", police=TXT)
        etiq(t, XB + 1.5, -0.55, bas[qn][1], ancre="north", police=TXT)
    if qn == 3:
        for x_ in (XA + 2.8 - 0.25, XB + 1.8 - 0.25):
            etiq(t, x_, 1.66, r"$L_1$", ancre="east", coul=GRIS, police=PETIT)
            etiq(t, x_, 1.34, r"dévissée", ancre="east", coul=GRIS, police=PETIT)
    if qn == 2:
        t.append(r"\draw[fil, fill=yellow!45] (2.0,-1.5) circle (0.2);")
        etiq(t, 2.3, -1.5, r"éclat normal, comme une lampe seule", ancre="west", police=PETIT)
        t.append(r"\draw[fil, fill=yellow!18] (2.0,-2.0) circle (0.2);")
        etiq(t, 2.3, -2.0, r"éclat faible", ancre="west", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : synthèse, la cabane du potager
# ---------------------------------------------------------------------------
NOMS_CABANE = {"K1": (0.0, 0.42, "south", r"$K_1$"), "K2": (0.5, 0.0, "west", r"$K_2$"), "L": (0.4, 0.0, "west", r"$L$")}


def ex3(qn):
    t = debut()
    k1, k2 = {0: ("K", "K"), 1: ("Kf", "K"), 2: ("K", "Kf"), 3: ("Kf", "Kf"), 4: ("Kf", "Kf")}[qn]
    e = cabane(k1=k1, k2=k2, fil_nu=qn == 4)
    SCHEMAS[qn] = [e]
    etat, sens, court = etats(e)
    x0, y0, yh, xl, xm = 0.7, 0.4, 2.8, 2.9, 4.7
    if qn == 4:
        surligne(t, [(x0, yh), (xl, yh), (xl, yh - 0.5), (x0 + 1.5, yh - 0.5), (x0 + 1.5, y0 + 0.5), (xl, y0 + 0.5), (xl, y0), (x0, y0)],
                 "cCourant", epais=7, opacite=0.3)
    dessiner(t, e, etat)
    noms(t, e, NOMS_CABANE)
    if qn == 3:
        for i in (3, 4, 5, 7, 10, 11, 12):
            fleche_courant(t, e, sens, i)
    lignes = {1: [(r"$L$ : allumée", "otInk"), (r"$M$ : arrêté", "otInk")],
              2: [(r"$L$ : éteinte", "otInk"), (r"$M$ : arrêté", "otInk")],
              3: [(r"courant dans les trois branches", COURANT)],
              4: [(r"court-circuit de la pile : courant très intense,", COURANT), (r"la pile chauffe ; $L$ et $M$ s’arrêtent", COURANT)]}
    if qn == 4:
        etiq(t, x0 + 1.4, 1.65, r"fil nu", ancre="east", coul="cCuivre", police=PETIT)
    for j, (texte, coul) in enumerate(lignes.get(qn, [])):
        etiq(t, 2.7, -0.25 - 0.42 * j, texte, ancre="north", coul=coul, police=TXT if qn != 4 else PETIT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Le circuit électrique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La lampe frontale", r"Les deux lampes de la maquette", r"Synthèse : la cabane du potager"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    e = [("pile", (6.9, 3.85), (6.9, 4.95), "pile"), ("fil", (6.9, 4.95), (8.3, 4.95), ""), ("L", (8.3, 4.95), (8.3, 3.85), "L"),
         ("fil", (8.3, 3.85), (6.9, 3.85), "")]
    dessiner(t, e)
    return fin(t)


FIGURES = {
    "lampe-frontale-ouverte": ex1(0),
    "generateur-et-recepteurs": ex1(1),
    "schema-normalise-de-la-lampe-frontale": ex1(2),
    "sens-du-courant-dans-la-lampe-frontale": ex1(3),
    "pile-remise-a-l-envers": ex1(4),
}
SCHEMAS_PAR_FIGURE = {"schema-normalise-de-la-lampe-frontale": SCHEMAS[2], "sens-du-courant-dans-la-lampe-frontale": SCHEMAS[3],
                      "pile-remise-a-l-envers": SCHEMAS[4]}
for nom_, qn_ in (("deux-montages-de-la-maquette", 0), ("boucles-des-deux-montages", 1), ("eclat-des-lampes", 2), ("lampe-l1-devissee", 3),
                  ("noeuds-et-branches-du-montage-b", 4)):
    FIGURES[nom_] = ex2(qn_)
    SCHEMAS_PAR_FIGURE[nom_] = SCHEMAS[qn_]
for nom_, qn_ in (("circuit-de-la-cabane", 0), ("k1-ferme-k2-ouvert", 1), ("k1-ouvert-k2-ferme", 2), ("sens-du-courant-dans-la-cabane", 3),
                  ("court-circuit-de-la-pile", 4)):
    FIGURES[nom_] = ex3(qn_)
    SCHEMAS_PAR_FIGURE[nom_] = SCHEMAS[qn_]
FIGURES["carte-exercices-circuit-electrique"] = carte()
