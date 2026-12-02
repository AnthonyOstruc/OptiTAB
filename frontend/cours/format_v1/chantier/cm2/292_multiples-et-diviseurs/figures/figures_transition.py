# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), f(), jetons(),
sachets(), bonds(), venn(), rectangle() du chapitre). Toutes les listes, tous les restes et tous les « oui / non »
dessinés sont recalculés ici et recontrôlés dans verif_transition_292.py (TRX)."""
TRX = {}
JAUNE, JAUNE_BORD = "yellow!70!orange", "otOrange!85!black"


def _diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def _sep(n):
    """Écriture française avec espace fine entre les classes."""
    return f"{n:,}".replace(",", r"\,")


def _carte(L, x, y, txt, w=1.6, h=.6, fond="otSky", bord="otNavy", tc="otNavy", police=r"\large"):
    L.append(rf"\filldraw[fill={fond},draw={bord},line width=.8pt,rounded corners=3pt] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});")
    L.append(rf"\node[text={tc},font={police}] at ({f(x + w / 2)},{f(y + h / 2)}) {{{txt}}};")


def table_criteres(nombres, diviseurs, corrige):
    """Tableau « divisible par … ? » ; corrigé : oui (vert) / non (orange) et chiffre des unités en orange."""
    L, c0, c, h = [], 2.3, 1.35, .62
    larg = c0 + c * len(diviseurs)
    haut = h * (len(nombres) + 1)
    L.append(rf"\fill[otSky] (0,0) rectangle ({f(larg)},{f(-h)});")
    for j, d in enumerate(diviseurs):
        L.append(rf"\node[lab] at ({f(c0 + c * j + c / 2)},{f(-h / 2)}) {{par ${d}$}};")
    L.append(rf"\node[lab] at ({f(c0 / 2)},{f(-h / 2)}) {{nombre}};")
    grille = []
    for i, n in enumerate(nombres):
        y = -h * (i + 1) - h / 2
        s = _sep(n)
        if corrige:
            txt = rf"${s[:-1]}$\textcolor{{otOrange!85!black}}{{$\mathbf{{{s[-1]}}}$}}"
        else:
            txt = rf"${s}$"
        L.append(rf"\node[text=otInk,font=\large] at ({f(c0 / 2)},{f(y)}) {{{txt}}};")
        ligne = []
        for j, d in enumerate(diviseurs):
            oui = n % d == 0
            ligne.append(oui)
            if corrige:
                L.append(rf"\node[lab,text={'otGreenDark' if oui else 'otOrange!85!black'}] at ({f(c0 + c * j + c / 2)},{f(y)}) {{{'oui' if oui else 'non'}}};")
        grille.append(tuple(ligne))
    for i in range(len(nombres) + 2):
        L.append(rf"\draw[otNavy,line width={'.8' if i in (0, 1, len(nombres) + 1) else '.5'}pt] (0,{f(-h * i)})--({f(larg)},{f(-h * i)});")
    for x in [0, c0] + [c0 + c * (j + 1) for j in range(len(diviseurs))]:
        L.append(rf"\draw[otNavy,line width=.8pt] ({f(x)},0)--({f(x)},{f(-haut)});")
    return L, grille, larg, haut


def arc_paires(n, marques=(), titre=None):
    """Diviseurs de n rangés sur une ligne ; chaque paire d × n/d reliée par un arc vert ; carré parfait : boucle."""
    L = []
    dv = _diviseurs(n)
    e = .9
    pos = {d: i * e for i, d in enumerate(dv)}
    paires = [(d, n // d) for d in dv if d < n // d]
    for k, (a, b) in enumerate(reversed(paires)):          # de l'intérieur vers l'extérieur
        hh = 1.05 + .42 * k
        xa, xb = pos[a], pos[b]
        L.append(rf"\draw[otGreenDark,line width=.8pt] ({f(xa)},.3) .. controls ({f(xa)},{f(hh)}) and ({f(xb)},{f(hh)}) .. ({f(xb)},.3);")
    carre = [d for d in dv if d * d == n]
    for d in carre:
        L.append(rf"\draw[otGreenDark,line width=.8pt] ({f(pos[d])},.52) circle (.2);")
    for d in dv:
        coul = "otGreenDark" if d in marques else "otNavy"
        L.append(rf"\node[text={coul},font=\large] at ({f(pos[d])},0) {{${d}$}};")
        if d in marques:
            L.append(rf"\draw[otGreenDark,line width=.7pt] ({f(pos[d])},0) circle (.3);")
    xm = pos[dv[-1]] / 2
    txt = titre or (r"paires : " + " ; ".join(rf"${a}\times{b}$" for a, b in paires)
                    + ("".join(rf" ; ${d}\times{d}$" for d in carre)))
    L.append(rf"\node[lab,text=otGreenDark,anchor=north] at ({f(xm)},-.4) {{{txt}}};")
    return L, dv, paires + [(d, d) for d in carre]


def ruban(L, x, y, col, bord, h=.5, w=.13):
    L.append(rf"\filldraw[fill={col},draw={bord},line width=.5pt] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});")


# ====================================================================== COURS
def cours_test7():
    L = []
    bonds(L, 0, 7, 84, .085, "otNavy", etiquette=r"bonds de $7$ : on tombe juste sur $84$")
    x86 = 86 * .085
    L += [rf"\draw[otOrange!85!black,line width=1.1pt] ({f(x86)},-.16)--({f(x86)},.16);",
          rf"\node[petit,text=otOrange!85!black,anchor=south] at ({f(x86)},.2) {{$86$}};",
          r"\node[lab,text=otGreenDark,anchor=north west] at (0,-.6) {$84=7\times12$ : $7$ divise $84$};",
          r"\node[lab,text=otOrange!85!black,anchor=north west] at (0,-1.1) {$86=7\times12+2$ : reste $2$, $7$ ne divise pas $86$};"]
    TRX["cours_test7"] = (84 % 7, divmod(86, 7))
    return tikz(L)


def cours_criteres():
    L, g, larg, haut = table_criteres([2350, 1275, 408], (2, 5, 10), True)
    L.append(rf"\node[lab,anchor=north west] at (0,{f(-haut - .15)}) {{le chiffre des unités (en orange) suffit}};")
    TRX["cours_criteres"] = g
    return tikz(L)


def cours_paires36():
    L, dv, p = arc_paires(36)
    L.append(r"\node[lab,text=otGreenDark,anchor=north] at (3.6,-.95) {$6\times6$ : on écrit $6$ une seule fois ; neuf diviseurs};")
    TRX["cours_paires36"] = (dv, sorted(p))
    return tikz(L)


def cours_trousses():
    L = []
    sachets(L, 8, 2, 3, col="otNavy", style="sachetV", par_ligne=4, second=(3, "otRed", "carre"))
    L += [r"\fill[otNavy] (0,-2.55) circle (.09);", r"\node[petit,text=otInk,anchor=west] at (.15,-2.55) {crayon bleu};",
          r"\fill[otRed] (2.6,-2.64) rectangle (2.78,-2.46);",
          r"\node[petit,text=otInk,anchor=west] at (2.85,-2.55) {crayon rouge};",
          r"\node[lab,text=otGreenDark,anchor=north west] at (0,-2.8) {$8$ trousses : $8\times2=16$ bleus et $8\times3=24$ rouges};"]
    TRX["cours_trousses"] = (16 // 8, 24 // 8, 8 * 2, 8 * 3)
    return tikz(L)


def cours_bus():
    L = []
    bonds(L, 1.6, 10, 60, .12, "otNavy", communs=(30, 60), etiquette=r"bus : toutes les $10$ min")
    bonds(L, 0, 15, 60, .12, "otOrange!85!black", communs=(30, 60), etiquette=r"tramway : toutes les $15$ min")
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-.85) {ensemble après $30$ min, puis après $60$ min};")
    TRX["cours_bus"] = [m for m in range(1, 61) if m % 10 == 0 and m % 15 == 0]
    return tikz(L)


for _nom in ("cours_test7", "cours_criteres", "cours_paires36", "cours_trousses", "cours_bus"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr3865_enonce():
    L, g, larg, haut = table_criteres([120, 132, 145], (2, 5, 10), False)
    TRX["3865_enonce"] = 3
    return tikz(L)


def tr3871_enonce():
    L = []
    for i, (n, q) in enumerate([(96, r"boîtes de $8$ ?"), (93, r"boîtes de $7$ ?"), (60, r"boîtes de $6$ ? de $9$ ?")]):
        x = i * 2.9
        _carte(L, x, 0, rf"${n}$ objets", w=2.5, h=.7)
        L.append(rf"\node[lab,anchor=north] at ({f(x + 1.25)},-.12) {{{q}}};")
    TRX["3871_enonce"] = (96, 93, 60)
    return tikz(L)


def tr3873_enonce():
    L = [r"\node[lab,anchor=south west] at (0,.75) {la liste de Noé pour les diviseurs de $24$ :};"]
    liste = [1, 2, 3, 4, 6, 24]
    for i, d in enumerate(liste):
        _carte(L, i * .9, 0, rf"${d}$", w=.72, h=.6, fond="white", bord="otNavy", tc="otInk")
    TRX["3873_enonce"] = liste
    return tikz(L)


def tr3879_enonce():
    L = []
    for i, n in enumerate([1240, 1375, 2418]):
        x = i * 2.9
        L += [rf"\filldraw[fill=otOrange!14,draw=otOrange!85!black,line width=.8pt] ({f(x)},0) rectangle ({f(x + 2.5)},1.0);",
              rf"\draw[otOrange!85!black,line width=.6pt] ({f(x)},.78)--({f(x + 2.5)},.78);",
              rf"\node[text=otInk,font=\large] at ({f(x + 1.25)},.38) {{${_sep(n)}$}};",
              rf"\node[lab,anchor=north] at ({f(x + 1.25)},-.12) {{commande {i + 1}}};"]
    TRX["3879_enonce"] = (1240, 1375, 2418)
    return tikz(L)


def tr3884_enonce():
    L = []
    for k in range(12):
        ruban(L, k * .22, 0, "otNavy!70", "otNavy")
    L.append(r"\node[lab,anchor=north] at (1.25,-.1) {$12$ rubans bleus};")
    for k in range(20):
        ruban(L, 3.2 + k * .22, 0, JAUNE, JAUNE_BORD)
    L.append(r"\node[lab,anchor=north,text=otOrange!85!black] at (5.3,-.1) {$20$ rubans jaunes};")
    for i, (nom, s) in enumerate([("A", 9), ("B", 12)]):
        x = .4 + i * 4.7
        L += [rf"\filldraw[fill=otOrange!25,draw=otOrange!85!black,line width=.8pt] ({f(x)},-1.35) circle (.28);",
              rf"\node[lab,anchor=west] at ({f(x + .42)},-1.35) {{lampe {nom} : toutes les ${s}$ s}};"]
    _carte(L, .12, -2.65, r"$3\,450$", w=1.6, h=.6, fond="white", tc="otInk")
    L.append(r"\node[lab,anchor=west] at (1.9,-2.35) {numéro du billet};")
    TRX["3884_enonce"] = (12, 20, 9, 12, 3450)
    return tikz(L)


for _nom in ("tr3865_enonce", "tr3871_enonce", "tr3873_enonce", "tr3879_enonce", "tr3884_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3864_q3_corrige():
    L = []
    w, h = sachets(L, 4, 6, 3, col="otGreenDark", style="sachetV", par_ligne=4)
    jetons(L, 4 * (w + .35) + .25, -.27, 1, 1, "otOrange!85!black", r=.1)
    L += [rf"\node[petit,text=otOrange!85!black,anchor=north] at ({f(4 * (w + .35) + .25)},-.5) {{reste $1$}};",
          r"\node[lab,text=otGreenDark,anchor=north west] at (0,-1.1) {$25=4\times6+1$ : un jeton reste seul};"]
    TRX["3864_q3"] = divmod(25, 6)
    return tikz(L)


def tr3865_q1_corrige():
    L, g, larg, haut = table_criteres([120, 132, 145], (2, 5, 10), True)
    TRX["3865_q1"] = g
    return tikz(L)


def tr3866_q3_corrige():
    L = []
    rectangle(L, 0, 0, 19, 1, "carreV", .28)
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-.38) {$1\times19$ : le seul rectangle};")
    rectangle(L, 0, -1.05, 9, 2, "carre", .28)
    L.append(r"\filldraw[fill=otOrange!30,draw=otOrange!85!black,line width=.5pt] (2.66,-1.05) rectangle (2.94,-1.33);")
    L.append(r"\node[lab,text=otOrange!85!black,anchor=west] at (3.3,-1.33) {$19=2\times9+1$ : un carré de trop};")
    TRX["3866_q3"] = (_diviseurs(19), divmod(19, 2))
    return tikz(L)


def tr3871_q1_corrige():
    L = []
    rectangle(L, 0, 0, 12, 8, "carreV", .2)
    L.append(r"\node[lab,text=otGreenDark,anchor=west] at (2.65,-.8) {$8$ rangées de $12$ :};")
    L.append(r"\node[lab,text=otGreenDark,anchor=west] at (2.65,-1.3) {$8\times12=96$, pas de reste};")
    TRX["3871_q1"] = (8 * 12, 96 % 8)
    return tikz(L)


def tr3871_q2_corrige():
    L = []
    rectangle(L, 0, 0, 13, 7, "carre", .2)
    for k in range(2):
        L.append(rf"\filldraw[fill=otOrange!30,draw=otOrange!85!black,line width=.5pt] ({f(k * .2)},-1.45) rectangle ({f(k * .2 + .2)},-1.65);")
    L.append(r"\node[lab,text=otGreenDark,anchor=west] at (2.85,-.6) {$7$ rangées de $13$ :};")
    L.append(r"\node[lab,text=otGreenDark,anchor=west] at (2.85,-1.1) {$93=7\times13+2$, reste $2$};")
    TRX["3871_q2"] = divmod(93, 7)
    return tikz(L)


def tr3873_q1_corrige():
    L, dv, p = arc_paires(24, marques=(8, 12))
    L.append(r"\node[lab,text=otGreenDark,anchor=north] at (3.15,-.95) {Noé avait oublié $8$ et $12$ (entourés)};")
    TRX["3873_q1"] = (dv, sorted(p))
    return tikz(L)


def tr3873_q3_corrige():
    L, dv, p = arc_paires(40)
    TRX["3873_q3"] = (dv, sorted(p))
    return tikz(L)


def tr3879_q1_corrige():
    L, g, larg, haut = table_criteres([1240, 1375, 2418], (10, 5, 2), True)
    TRX["3879_q1"] = g
    return tikz(L)


def tr3879_q2_corrige():
    L = []
    par5 = [u for u in range(10) if (1370 + u) % 5 == 0]
    par10 = [u for u in range(10) if (1370 + u) % 10 == 0]
    for r, (titre, bons) in enumerate([(r"par $5$", par5), (r"par $10$", par10)]):
        y = -r * .85
        L.append(rf"\node[lab,anchor=east] at (-.15,{f(y + .25)}) {{{titre}}};")
        for u in range(10):
            x = u * .6
            st = "fill=otGreen!15,draw=otGreenDark" if u in bons else "fill=white,draw=otRule"
            tc = "otGreenDark" if u in bons else "otMuted"
            L += [rf"\filldraw[{st},line width=.7pt,rounded corners=2pt] ({f(x)},{f(y)}) rectangle ({f(x + .48)},{f(y + .5)});",
                  rf"\node[text={tc},font=\large] at ({f(x + .24)},{f(y + .25)}) {{${u}$}};"]
    L.append(r"\node[lab,anchor=south west] at (0,.62) {chiffre des unités de $1\,37\ldots$};")
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-.98) {par $5$ : $1\,370$ ou $1\,375$ ; par $10$ : $1\,370$};")
    TRX["3879_q2"] = (par5, par10)
    return tikz(L)


def tr3881_q3_corrige():
    L = []
    sachets(L, 3, 6, 4, col="otNavy", style="sachetV", par_ligne=3, second=(8, "otOrange!85!black", "carre"))
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-1.7) {$3$ sachets : $6$ ronds et $8$ carrés dans chacun};")
    TRX["3881_q3"] = (18 // 3, 24 // 3, 18 % 3, 24 % 3)
    return tikz(L)


def tr3882_q3_corrige():
    L = []
    bonds(L, 1.6, 6, 36, .2, "otNavy", communs=(18, 36), etiquette=r"baguettes de $6$ cm")
    bonds(L, 0, 9, 36, .2, "otOrange!85!black", communs=(18, 36), etiquette=r"baguettes de $9$ cm")
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-.85) {la plus courte longueur commune : $18$ cm};")
    TRX["3882_q3"] = min(m for m in range(1, 100) if m % 6 == 0 and m % 9 == 0)
    return tikz(L)


def tr3884_q1_corrige():
    L = []
    d12, d20 = _diviseurs(12), _diviseurs(20)
    com = [d for d in d12 if d in d20]
    venn(L, r"diviseurs de $12$", r"diviseurs de $20$", [d for d in d12 if d not in com], com, [d for d in d20 if d not in com])
    TRX["3884_q1"] = com
    return tikz(L)


def tr3884_q2_corrige():
    L = []
    w = 4 * .32 + .22
    for s in range(4):
        x = s * (w + .35)
        L.append(rf"\filldraw[sachetV] ({f(x)},0) rectangle ({f(x + w)},-1.25);")
        for k in range(3):
            ruban(L, x + .17 + k * .25, -.62, "otNavy!70", "otNavy")
        for k in range(5):
            ruban(L, x + .17 + k * .25, -1.15, JAUNE, JAUNE_BORD, h=.45)
    L.append(r"\node[lab,text=otGreenDark,anchor=north west] at (0,-1.4) {$4$ lots : $3$ bleus et $5$ jaunes ; $4\times3=12$ et $4\times5=20$};")
    TRX["3884_q2"] = (12 // 4, 20 // 4)
    return tikz(L)


for _nom in ("tr3864_q3_corrige", "tr3865_q1_corrige", "tr3866_q3_corrige", "tr3871_q1_corrige", "tr3871_q2_corrige",
             "tr3873_q1_corrige", "tr3873_q3_corrige", "tr3879_q1_corrige", "tr3879_q2_corrige", "tr3881_q3_corrige",
             "tr3882_q3_corrige", "tr3884_q1_corrige", "tr3884_q2_corrige"):
    FIGURES[_nom] = globals()[_nom]()
