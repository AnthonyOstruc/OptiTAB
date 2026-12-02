# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), xy(), line(),
poly(), rect(), project(), placed(), box(), box_vertices(), BOX_*, PRISM_*, PYRAMID_*, polyhedron(), sphere(),
cylinder(), cone(), net_cells(), view_cells(), CUBE_NET, NETS, PAVE_NET, HEIGHTS du chapitre).
Patrons contrôlés par pliage simulé (roulement du cube), inventaires recomptés (TRX), recontrôlés dans
verif_transition_307.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"
_P = r"\small "


def plier(cellules):
    """Roule un cube sur le patron : renvoie la face posée sur chaque case (patron valide si 6 faces distinctes)."""
    cellules = list(cellules)
    depart = cellules[0]
    etat = {"bas": "1", "haut": "2", "gauche": "3", "droite": "4", "avant": "5", "arriere": "6"}
    vu, pile, face = {depart}, [(depart, etat)], {depart: etat["bas"]}
    while pile:
        (x, y), e = pile.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v = (x + dx, y + dy)
            if v in cellules and v not in vu:
                n = dict(e)
                if dx == 1:
                    n.update(bas=e["droite"], droite=e["haut"], haut=e["gauche"], gauche=e["bas"])
                elif dx == -1:
                    n.update(bas=e["gauche"], gauche=e["haut"], haut=e["droite"], droite=e["bas"])
                elif dy == 1:
                    n.update(bas=e["arriere"], arriere=e["haut"], haut=e["avant"], avant=e["bas"])
                else:
                    n.update(bas=e["avant"], avant=e["haut"], haut=e["arriere"], arriere=e["bas"])
                vu.add(v)
                face[v] = n["bas"]
                pile.append((v, n))
    return face


def patron_valide(cellules):
    f = plier(cellules)
    return len(cellules) == 6 and len(f) == 6 and len(set(f.values())) == 6


def _bloc(w, d, h, ox, oy, col, fill=True):
    """Pavé de petits cubes w × d × h, sans arêtes cachées, avec le quadrillage des trois faces visibles."""
    L = box(w, d, h, x=ox, y=oy, c=col, hidden=False) if fill else []
    P = lambda p: placed([project(p)], ox, oy)[0]
    for k in range(1, w):
        L += [line(P((k, 0, 0)), P((k, 0, h)), col), line(P((k, 0, h)), P((k, d, h)), col)]
    for k in range(1, h):
        L += [line(P((0, 0, k)), P((w, 0, k)), col), line(P((w, 0, k)), P((w, d, k)), col)]
    for k in range(1, d):
        L += [line(P((0, k, h)), P((w, k, h)), col), line(P((w, k, 0)), P((w, k, h)), col)]
    return L


# ====================================================================== COURS
FACES_COUL = {1: "otGreenDark!25", 3: "otGreenDark!25", 2: "otOrange!30", 4: "otOrange!30", 5: "otSky", 6: "otSky"}


def cours_paires_opposees():
    L, u = [], .65
    for k, (a, b) in CUBE_NET.items():
        L.append(rect(a * u, b * u + .2, u, u, BLUE, FACES_COUL[k]))
        L.append(node((a + .5) * u, (b + .5) * u + .2, f"${k}$", BLUE))
    ox, oy = 3.6, -.3
    V = placed([project(q) for q in box_vertices(2, 2, 2)], ox, oy)
    for face, num in [((0, 1, 2, 3), 2), ((1, 5, 6, 2), 3), ((3, 2, 6, 7), 5)]:
        L.append(poly([V[i] for i in face], BLUE, FACES_COUL[num]))
        cx = sum(V[i][0] for i in face) / 4
        cy = sum(V[i][1] for i in face) / 4
        L.append(node(cx, cy, f"${num}$", BLUE))
    L.append(node(2.2, -1.25, "même couleur : faces opposées (1 et 3, 2 et 4, 5 et 6)", _G, _P))
    f = plier(set(CUBE_NET.values()))
    opp = {"bas": "haut", "gauche": "droite", "avant": "arriere"}
    nom = {v: k for k, v in {"bas": "1", "haut": "2", "gauche": "3", "droite": "4", "avant": "5", "arriere": "6"}.items()}
    face_de = {k: nom[f[c]] for k, c in CUBE_NET.items()}
    paires = set()
    for a, b in opp.items():
        x = [k for k, v in face_de.items() if v in (a, b)]
        paires.add(tuple(sorted(x)))
    TRX["cours_paires_opposees"] = sorted(paires)
    return pic(L)


PATRONS_OK = [set(CUBE_NET.values()), {(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, -1)},
              {(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)}]


def cours_patrons_multiples():
    L, u = [], .55
    for k, cells in enumerate(PATRONS_OK):
        ox = k * 2.7
        mny = min(b for a, b in cells)
        for a, b in sorted(cells):
            L.append(rect(ox + a * u, (b - mny) * u, u, u, _G, _G + "!12"))
    L.append(node(3.4, -.5, "trois patrons différents du même cube", _G))
    TRX["cours_patrons_multiples"] = tuple(patron_valide(c) for c in PATRONS_OK)
    return pic(L)


def cours_etages():
    L = _bloc(3, 2, 1, 0, 2.0, BLUE) + _bloc(3, 2, 1, 0, 0, BLUE)
    L += [node(5.7, 2.7, "étage du haut : $6$", BLUE), node(5.7, .7, "étage du bas : $6$", BLUE)]
    L.append(node(2.8, -.55, "on compte par étages : $6+6=12$ cubes", _G))
    TRX["cours_etages"] = 3 * 2 + 3 * 2
    return pic(L)


def cours_plan_hauteurs():
    u = .8
    L = []
    for (x, y), h in sorted(HEIGHTS.items()):
        L.append(rect(x * u, y * u, u, u, _G, _G + "!12"))
        L.append(node((x + .5) * u, (y + .5) * u, f"${h}$", _G))
    L += [line((.8, -.75), (.8, -.2), BLUE, "->"), node(.8, -1.05, "Avant", BLUE)]
    L.append(node(4.5, 1.05, "vue de dessus :", BLUE))
    L.append(node(4.5, .55, "le nombre de cubes de chaque pile", BLUE))
    L.append(node(1.6, -1.65, "$2+1+1+1=5$ cubes", _G))
    TRX["cours_plan_hauteurs"] = sum(HEIGHTS.values())
    return pic(L)


# ================================================================== CORRIGÉS
def tr4179_q3_corrige():
    L = sphere(0, 0, _O) + cylinder(3.4, 0, _O) + cone(6.8, 0, _O)
    for x, t in [(1.3, "boule"), (4.7, "cylindre"), (8.1, "cône")]:
        L.append(node(x, 3.25, t, _O))
    L.append(node(4.7, -.75, "une surface courbe : pas des polyèdres", _O))
    L.append(node(4.7, -1.6, "A, B, F, G : seulement des faces planes", _G))
    TRX["4179_q3"] = 3
    return pic(L, .7)


def tr4182_q3_corrige():
    V = [project(q) for q in box_vertices(2, 2, 2)]
    L = [poly([V[i] for i in f], _G, _G + ["!7", "!15", "!4"][k]) for k, f in enumerate(BOX_FACES[:3])]
    vis = sorted(BOX_EDGES - BOX_HIDDEN)
    L += [line(V[a], V[b], _G, "line width=1.6pt") for a, b in vis]
    L += [line(V[a], V[b], _O, "dashed,line width=1.4pt") for a, b in sorted(BOX_HIDDEN)]
    L.append(node(1.5, -.55, "vertes : $9$ arêtes visibles", _G))
    L.append(node(1.5, -1.1, "orange, en pointillés : $3$ arêtes cachées", _O))
    L.append(node(1.5, -1.65, "$9+3=12$ : toutes sont de vraies arêtes", _G))
    TRX["4182_q3"] = (len(vis), len(BOX_HIDDEN))
    return pic(L)


def _numeros(verts, ox, cible):
    P = placed([project(q) for q in verts], ox, 0)
    cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
    L = []
    for k, (p, (dx, dy)) in enumerate(zip(P, cible), 1):
        L.append(rf"\fill[{_O}] {xy(p)} circle (1.8pt);")
        L.append(node(p[0] + dx, p[1] + dy, f"${k}$", _O, _P))
    return L


def tr4180_q3_corrige():
    L = polyhedron(PRISM_VERTS, PRISM_FACES, PRISM_EDGES, PRISM_HIDDEN, 0, 0, _G)
    L += _numeros(PRISM_VERTS, 0, [(-.25, -.2), (.25, -.22), (-.25, .15), (-.12, .25), (.28, -.05), (.15, .25)])
    L += polyhedron(PYRAMID_VERTS, PYRAMID_FACES, PYRAMID_EDGES, PYRAMID_HIDDEN, 4.4, 0, _G)
    L += _numeros(PYRAMID_VERTS, 4.4, [(-.25, -.2), (.25, -.22), (.28, .05), (-.25, .2), (0, .3)])
    L.append(node(1.4, -.6, "P : $5$ faces, $6$ sommets", _G))
    L.append(node(5.8, -.6, "Q : $5$ faces, $5$ sommets", _G))
    L.append(node(3.6, -1.2, "les sommets (ou les formes des faces) les distinguent", "otInk"))
    TRX["4180_q3"] = (len(PRISM_FACES), len(PRISM_VERTS), len(PYRAMID_FACES), len(PYRAMID_VERTS))
    return pic(L)


def tr4190_q2_corrige():
    u = .65
    L = []
    for k in range(6):
        L.append(rect(k * u, 0, u, u, BLUE, _O + "!25" if k >= 4 else BLUE + "!8"))
        L.append(node((k + .5) * u, .5 * u, f"${k + 1}$", BLUE))
    L.append(rf"\draw[{_O},line width=1pt,->] ({4.5 * u},{u + .05}) to[bend right=45] ({.5 * u},{u + .05});")
    L.append(rf"\draw[{_O},line width=1pt,->] ({5.5 * u},{u + .05}) to[bend right=35] ({1.5 * u},{u + .05});")
    L.append(node(3 * u, -.45, "$1$, $2$, $3$, $4$ font le tour ; $5$ et $6$ retombent sur $1$ et $2$", _O, _P))
    L.append(node(3 * u, -.95, "le dessus et le dessous restent ouverts", _G))
    f = plier({(k, 0) for k in range(6)})
    TRX["4190_q2"] = (len(set(f.values())), f[(4, 0)] == f[(0, 0)], f[(5, 0)] == f[(1, 0)])
    return pic(L)


def tr4190_q3_corrige():
    u = .7
    L = [rect(a * u, b * u, u, u, BLUE, BLUE + "!8") for a in range(3) for b in range(2)]
    for x in (1, 2):
        L.append(rf"\draw[{_O},line width=1.2pt] ({x * u},{u}) circle (.14);")
        L.append(rf"\fill[{_O}] ({x * u},{u}) circle (1.6pt);")
    L.append(node(.95, -.45, "$4$ carrés autour d'un point", _O))
    V = placed([project(q) for q in box_vertices(1.4, 1.4, 1.4)], 3.4, 0)
    for k, face in enumerate(BOX_FACES[:3]):
        L.append(poly([V[i] for i in face], _G, _G + ["!7", "!15", "!4"][k]))
    L.append(rf"\fill[{_G}] {xy(V[2])} circle (2pt);")
    L.append(node(4.85, -.45, "un sommet : $3$ faces", _G))
    L.append(node(2.7, -1.0, "plié, le rectangle ne ferme pas de cube", _G))
    TRX["4190_q3"] = (patron_valide(NETS[2]), patron_valide(NETS[0]))
    return pic(L)


def _languette(a, b, out):
    """Trapèze de collage sur le bord [ab], vers l'extérieur (vecteur out, longueur .18)."""
    t = (b[0] - a[0], b[1] - a[1])
    p1 = (a[0] + .18 * t[0] + out[0], a[1] + .18 * t[1] + out[1])
    p2 = (b[0] - .18 * t[0] + out[0], b[1] - .18 * t[1] + out[1])
    return rf"\draw[otMuted,fill=black!8,line width=.8pt] {xy(a)}--{xy(p1)}--{xy(p2)}--{xy(b)};"


def tr4183_q3_corrige():
    u = .7
    L = []
    for a, b in [((0, u), (u, u)), ((0, 0), (0, u))]:
        out = (0, .2) if a[1] == b[1] else (-.2, 0)
        L.append(_languette(a, b, out))
    for a, b in [((2 * u, u), (3 * u, u)), ((3 * u, u), (4 * u, u)), ((2 * u, 0), (3 * u, 0))]:
        out = (0, .2) if a[1] == u else (0, -.2)
        L.append(_languette(a, b, out))
    L += net_cells(CUBE_NET, c=_G, numbered=True, coloured=True)
    L.append(node(-.9, 1.25, "languette", "otMuted", _P))
    L.append(rf"\draw[otMuted,line width=.7pt,->] (-.55,1.1)--(.15,.85);")
    L.append(node(1.4, -1.3, "arêtes de $2$ cm ; les languettes servent à coller,", _G))
    L.append(node(1.4, -1.85, "ce ne sont pas des faces : toujours $6$ faces", _G))
    TRX["4183_q3"] = (len(CUBE_NET), patron_valide(set(CUBE_NET.values())))
    return pic(L)


def tr4184_q3_corrige():
    s = .42
    L = []
    for name, (x, y, w, h) in PAVE_NET.items():
        L.append(rect(x * s, y * s, w * s, h * s, BLUE, "white"))
        L.append(node((x + w / 2) * s, (y + h / 2) * s, name, BLUE, _P))
    S = lambda p: (p[0] * s, p[1] * s)
    paires = [(((4, 2), (4, 5)), ((4, 2), (7, 2)), _O), (((0, 2), (0, 5)), ((11, 2), (14, 2)), _O),
              (((0, 5), (4, 5)), ((7, 2), (11, 2)), _G)]
    for (a, b), (c, d), col in paires:
        L += [line(S(a), S(b), col, "line width=2.6pt"), line(S(c), S(d), col, "line width=2.6pt")]
    L.append(node(3.0, -1.75, "bords qui se rejoignent : même longueur", "otInk"))
    L.append(node(3.0, -2.3, "orange : $3$ cm avec $3$ cm ; vert : $4$ cm avec $4$ cm", _G))
    lg = lambda a, b: abs(b[0] - a[0]) + abs(b[1] - a[1])
    TRX["4184_q3"] = all(lg(a, b) == lg(c, d) for (a, b), (c, d), _ in paires)
    return pic(L)


def tr4198_q2_corrige():
    s = .4
    L = []
    for k, (nom, w, h, col, txt) in enumerate([("X", 4, 3, _G, "X : ferme"), ("Y", 3, 2, _O, "Y : trop petite"),
                                               ("Z", 4, 2, _O, "Z : trop étroite")]):
        ox = k * 2.3
        L.append(rect(ox, 0, 4 * s, 3 * s, "otMuted", "white", "dashed"))
        L.append(rect(ox, 0, w * s, h * s, col, col + "!20"))
        L.append(node(ox + w * s / 2, h * s / 2, nom, col))
        L.append(node(ox + .8, -.45, txt, col))
    L.append(node(2.9, 1.7, "ouverture : $4$ cm sur $3$ cm", "otInk"))
    TRX["4198_q2"] = [n for n, w, h in [("X", 4, 3), ("Y", 3, 2), ("Z", 4, 2)] if (w, h) == (4, 3)]
    return pic(L)


def tr4199_q3_corrige():
    L = _bloc(3, 2, 2, 0, 0, BLUE)
    P = lambda p: project(p)
    for face in ([(2, 0, 1), (3, 0, 1), (3, 0, 2), (2, 0, 2)], [(2, 0, 2), (3, 0, 2), (3, 1, 2), (2, 1, 2)],
                 [(3, 0, 1), (3, 1, 1), (3, 1, 2), (3, 0, 2)]):
        L.append(poly([P(p) for p in face], _O, _O + "!45"))
    u = .38
    vues = [("face", 4.6, 1.75, 3, 2, (2, 1)), ("dessus", 4.6, .05, 3, 2, (2, 0)), ("droite", 6.4, 1.75, 2, 2, (1, 1))]
    for nom, x, y, nc, nr, (oc, orow) in vues:
        for a in range(nc):
            for b in range(nr):
                L.append(rect(x + a * u, y + b * u, u, u, BLUE, _O + "!45" if (a, b) == (oc, orow) else BLUE + "!8"))
        L.append(node(x + nc * u / 2, y + nr * u + .25, nom, BLUE, _P))
    L.append(node(3.1, -.6, "le cube orange se voit dans trois vues : ne pas les additionner", _O, _P))
    L.append(node(3.1, -1.1, "compter par étages : $6+6=12$ cubes", _G))
    TRX["4199_q3"] = (3 * 2 * 2, 6 + 6 + 4 + 4)
    return pic(L)


def tr4196_q1_corrige():
    u = .7
    L = []
    for x in range(2):
        for y in range(2):
            L.append(rect(x * u, y * u, u, u, _G, _G + "!12"))
    L.append(node(u, 2 * u + .3, "vue de dessus", BLUE))
    L.append(node(u, -.45, "$4$ places occupées", _G))
    L += view_cells([2, 1], 3.7, 0, BLUE)
    L.append(node(3.7 + u, 2 * u + .3, "vue de face", BLUE))
    L.append(rf"\draw[{_O},line width=1.3pt] ({3.7 + u},0) rectangle ({3.7 + 2 * u},{u});")
    L.append(node(3.7 + u, -.45, "à droite : $1$ cube de haut", _O))
    L.append(node(2.5, -1.05, "les deux piles de droite ont une hauteur de $1$", _G))
    TRX["4196_q1"] = (len(HEIGHTS), max(h for (x, y), h in HEIGHTS.items() if x == 1))
    return pic(L)


for _nom in ("cours_paires_opposees", "cours_patrons_multiples", "cours_etages", "cours_plan_hauteurs",
             "tr4179_q3_corrige", "tr4182_q3_corrige", "tr4180_q3_corrige", "tr4190_q2_corrige", "tr4190_q3_corrige",
             "tr4183_q3_corrige", "tr4184_q3_corrige", "tr4198_q2_corrige", "tr4199_q3_corrige", "tr4196_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
