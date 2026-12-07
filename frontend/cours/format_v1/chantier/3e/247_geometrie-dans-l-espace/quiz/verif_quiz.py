# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Géométrie dans l'espace » (3e, notion 247).

Tous les calculs refaits en valeurs exactes (fractions, π gardé à part) : faces, arêtes et sommets du prisme ; hauteur
du cône par Pythagore ; périmètre du patron ; pliage des cinq patrons (dé que l'on fait rouler, méthode indépendante de
celle des figures) ; conversions ; volumes du cône, de l'abri, de la boule ; section ADGF ; coefficients k, k², k³ ;
coordonnées dans le pavé ; latitude et longitude ; section de la sphère (bouche). Chaque choix recalculé, réponses
refusées expliquées ; rigueur des figures (génératrices tangentes, contacts avec le contour, faces non aplaties) ;
figures d'énoncé sans vert ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("rep", "repc", "noteV", "guide", "otGreen")   # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_242.txt", "exercices.txt", "fiche_162.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
PI = math.pi


def R(v):
    return Fr(str(v).replace(",", ".").replace(" ", ""))


def absent(tok):
    """Donnée absente des sources, sans la confondre avec un morceau d'un autre nombre (466{,}56 contient 6{,}5)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[4], PP[4], PP[5]],
     "épreuve : les six parties, dans l'ordre (deux questions pour les volumes, deux pour l'agrandissement)")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_ballon", "épreuve : 30 minutes au plus, montgolfière en figure de contexte")
cours = (DOSSIER / "cours_242.txt").read_text(encoding="utf-8")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(ROM, PP)) and len(PP) == 6, "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a1", "a2", "a5", "b3", "b5", "c4"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : prisme, cône, patrons, abri, pavé coupé, repère")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
INTERDITS = {"a1_enonce": ("donnee", "faces"), "a2_enonce": ("7{,}7", "repc", "hauteur"), "a5_enonce": ("patron", "superpos", "otOrange"),
             "b3_enonce": ("44{,}8", "35{,}2", "9{,}6"), "b5_enonce": ("$13$", "$52$", "[rep]"),
             "c4_enonce": ("4\\ ;", "guide"), "x_ballon": ("2{,}5", "$M$", "6{,}25")}
for nom, motifs in INTERDITS.items():
    code = FIG[nom]
    V.ok(not any(m in code for m in ("otGreen", "noteV") + motifs), f"{nom} : figure d'énoncé sans vert ni réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("3{,}6", "8{,}5", "7{,}7", "3{,}5", "0{,}45", "2{,}2", "1{,}8", "44{,}8", "640", "72^\\circ", "6{,}5", "2{,}5", "47^\\circ",
            "0{,}4", "0{,}3", "1{,}2", "675", "1{,}728", "243{,}36", "nichoir", "montgolf", "cuve", "abri de jardin", "pentagon",
            "AB = 12", "\\dfrac{3}{4}", "(4\\ ;\\ 0", "(2\\ ;\\ 1"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("rayon $4$ cm et de hauteur $9$ cm" in SOURCES and "$R = 5$ cm coupée à $d = 3$ cm" in SOURCES and "$30$ L" in SOURCES,
     "le cours prend un cône 4-9, une sphère 5-3, un aquarium de 30 L : le quiz prend 5-6, 6,5-6 et le rapport 4")
V.ok("cylindrique de rayon $2$ cm et de hauteur $5$ cm" in SOURCES.replace("\u00a0", " ")
     and not any("rayon $2$ cm" in q["enonce"] or "4\\pi" in q["enonce"] for q in V.QUESTIONS),
     "boîte 2-5 des exercices non reprise (le quiz prend 2,5-4 et 3,5-9)")

IDS_AD = ['c4']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : solides, perspective, patrons")
n = len(DN["prisme"]["pentagone"])
faces, aretes, sommets = 2 + n, 3 * n, 2 * n
nb = [tuple(int(x) for x in re.findall(r"\$(\d+)\$", c)) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [t == (faces, aretes, sommets) for t in nb])
V.ok((faces, aretes, sommets) == (7, 15, 10) and nb[1] == (6, 12, 8) and nb[2] == (faces, 2 * n, sommets) and nb[3] == (n, aretes, sommets),
     "a1 : 7-15-10 ; pièges : le pavé 6-12-8, les arêtes latérales oubliées (10), les bases oubliées (5 faces)")
Vt, F = MF.prisme_VF()
vis, vues, cachees = MF.aretes(Vt, F)


def aire_proj(fa):
    pts = [MF.pr(Vt[k]) for k in fa]
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2


V.ok(len(vues) + len(cachees) == aretes and len(Vt) == sommets and len(F) == faces, "a1 : le solide dessiné a bien 7 faces, 15 arêtes, 10 sommets")
V.ok(min(aire_proj(fa) for fa in F) > .8, f"a1 : aucune face aplatie par la perspective (plus petite aire dessinée {min(aire_proj(fa) for fa in F):.2f})")
V.ok(sum(vis) == 3 and len(cachees) == 5, "a1 : 3 faces vues (avant, mur de droite, pan de droite), 5 arêtes cachées en pointillés")
C2 = DN["cone_a2"]
r2, g2, h2 = R(C2["r"]), R(C2["g"]), R(C2["h"])
V.ok(h2 ** 2 + r2 ** 2 == g2 ** 2 and h2 ** 2 == R("59.29"), "a2 : 7,7² + 3,6² = 8,5² (59,29 + 12,96 = 72,25)")
V.vf(Q["a2"], h2 == g2)
V.ok("3{,}6$ cm" in Q["a2"]["enonce"] and "$8{,}5$ cm" in Q["a2"]["enonce"] and "7{,}7" in Q["a2"]["explication"], "a2 : données de l'énoncé = celles de la figure")
a, b, H, tx, ty, t0 = MF.cone_geo(C2["r"], C2["h"], .42)
V.ok(abs((tx / a) ** 2 + (ty / b) ** 2 - 1) < 1e-9 and abs(ty * H / b ** 2 - 1) < 1e-9,
     "cônes : les génératrices du contour touchent l'ellipse de base en un point de tangence (A est ce point)")
P3 = DN["patron_a3"]
Lp = 2 * PI * P3["r"]
V.saisies(Q["a3"], Fr(str(round(Lp, 1))))
V.ok([R(x) for x in Q["a3"]["refusees"]] == [R(round(PI * P3["r"], 1)), R(round(PI * P3["r"], 0)), R(round(PI * P3["r"] ** 2, 1)),
                                             R(round(2 * PI * 2 * P3["r"], 1)), R(round(2 * PI * 2 * P3["r"], 0))],
     f"a3 : L = 7π ≈ {Lp:.3f} ; refusées π r (11,0), π r² (38,5), 2π d (44,0)")
e = Q["a4"]["etapes"]
V.ok("face avant" in e[0] and "vraie grandeur" in e[0] and "fuyantes" in e[1] and "parallèles" in e[1] and "face arrière" in e[2]
     and "pointillés" in e[3] and "$5$ cm sur $2$ cm" in e[0], "a4 : face avant (5 × 2) → fuyantes → face arrière → pointillés")
V.ok(DN["pave_a4"] == (5, 4, 2) and "$4$ cm de profondeur" in Q["a4"]["enonce"], "a4 : figure du pavé 5 × 4 × 2 de l'énoncé")


# pliage indépendant : un dé que l'on fait rouler sur le patron (bas, haut, nord, sud, est, ouest)
def rouler(de, sens):
    b, h, n_, s, e_, o = de
    return {"E": (e_, o, n_, s, h, b), "O": (o, e_, n_, s, b, h), "N": (n_, s, h, b, e_, o), "S": (s, n_, b, h, e_, o)}[sens]


def faces_patron(cells):
    vu = {cells[0]: ("b", "h", "n", "s", "e", "o")}
    pile = [cells[0]]
    if (1, 1) in cells and (0, 0) in cells and (1, 0) in cells and (0, 1) in cells:
        # dessin 2 (bloc 2 × 3, pas un arbre) : on enroule la rangée du bas, puis on relève chaque carré du haut
        for x in (1, 2):
            vu[(x, 0)] = rouler(vu[(x - 1, 0)], "E")
        for x in (0, 1, 2):
            vu[(x, 1)] = rouler(vu[(x, 0)], "N")
        return {c: de[0] for c, de in vu.items()}
    while pile:
        c = pile.pop()
        for sens, (dx, dy) in (("E", (1, 0)), ("O", (-1, 0)), ("N", (0, 1)), ("S", (0, -1))):
            d = (c[0] + dx, c[1] + dy)
            if d in cells and d not in vu:
                vu[d] = rouler(vu[c], sens)
                pile.append(d)
    return {c: de[0] for c, de in vu.items()}


PAT = DN["patrons"]
valide = {k: len(set(faces_patron(c).values())) == 6 and len(faces_patron(c)) == 6 for k, c in PAT.items()}
V.cle(Q["a5"], [valide[k] for k in (1, 2, 3, 4, 5)])
V.ok(all(len(c) == 6 and len(set(c)) == 6 for c in PAT.values()), "a5 : cinq dessins de six carrés distincts")
f2, f4 = faces_patron(PAT[2]), faces_patron(PAT[4])
haut2 = [c for c in PAT[2] if c[1] == 1]
V.ok(len({f2[c] for c in haut2}) == 1 and len(set(f2.values())) == 4, "a5 : dessin 2, les trois carrés du haut tombent sur la même face ; deux faces restent ouvertes")
haut4 = [c for c in PAT[4] if c[1] == 1]
V.ok(len(haut4) == 2 and f4[haut4[0]] == f4[haut4[1]] and len(set(f4.values())) == 5, "a5 : dessin 4, les deux carrés du haut tombent sur la même face")
V.ok(all(set(MF.superposes(c)) == {d for d in c if sum(1 for x in c if faces_patron(c)[x] == faces_patron(c)[d]) > 1} for c in PAT.values()),
     "a5 : la figure colore exactement les carrés superposés (deux méthodes de pliage d'accord)")
V.ok("trois carrés de la rangée du haut" in Q["a5"]["explication"] and "les deux carrés du haut se replient sur une même face" in Q["a5"]["explication"],
     "a5 : la correction décrit le bon défaut de chaque dessin")

V.titre("Quiz 2 : volumes, aires, sections")
cuve = R(DN["cuve"])
V.cle(Q["b1"], [cuve * 1000 == R(re.search(r"\$([\d\\,{}]+)", c).group(1).replace("\\,", "").replace("{,}", ",")) for c in Q["b1"]["choix"]])
C5 = DN["cone_b2"]
V.vf(Q["b2"], Fr(C5["r"]) ** 2 * C5["h"] / 3 == 50)
V.ok(round(50 * PI, 1) == 157.1 and "$5$ cm et de hauteur $6$ cm" in Q["b2"]["enonce"], "b2 : 50π ≈ 157,1 cm³ ; le cylindre ferait 150π")
AB = DN["abri"]
c_, hp, hy = R(AB["c"]), R(AB["h_pave"]), R(AB["h_pyr"])
Vpave, Vpyr = c_ * c_ * hp, c_ * c_ * hy / 3
V.saisies(Q["b3"], Vpave + Vpyr)
V.ok(Vpave == R("35.2") and Vpyr == R("9.6") and [R(x) for x in Q["b3"]["refusees"]] == [Vpave + c_ * c_ * hy, Vpave, Vpyr],
     "b3 : 35,2 + 9,6 = 44,8 ; refusées 64 (sans le ÷ 3), 35,2 (pavé seul), 9,6 (pyramide seule)")
Vt3, F3 = MF.abri_VF()
V.ok(Vt3[8] == (2, 2, 4.0) and len(F3) == 9, "b3 : sommet de la pyramide au-dessus du centre du carré, à 2,2 + 1,8 = 4 m")
g = Q["b4"]["gauche"]
d = Q["b4"]["droite"]
V.ok("pavé" in g[0] and "identique" in d[0] and "cylindre" in g[1] and "même rayon" in d[1] and "cône" in g[2] and "plus petit" in d[2]
     and "sphère" in g[3] and d[3] == "un cercle", "b4 : pavé ↔ rectangle identique, cylindre ↔ même rayon, cône ↔ plus petit, sphère ↔ cercle")
Lx, W, H5 = DN["pave_b5"]
AF = math.isqrt(Lx * Lx + W * W)
V.ok(AF * AF == Lx * Lx + W * W == 169, "b5 : AF² = 12² + 5² = 169, AF = 13 (entier)")
V.cle(Q["b5"], [True, AF == 17, AF * H5 == 52, AF == H5, AF == 13])
V.ok(Lx + W == 17, "b5 : le piège 17 = 12 + 5")
VtB, FB = MF.pave_VF(Lx, W, H5)
visB, vuesB, cachB = MF.aretes(VtB, FB)
V.ok(visB[3] and not visB[2] and set(cachB) == {(0, 4), (4, 5), (4, 7)},
     "b5 : [DG] sur la face du dessus (vue), [AF] sur la base (cachée) ; arêtes cachées issues de E seulement")

V.titre("Quiz 3 : agrandir, réduire, se repérer")
k1 = DN["k_c1"]
V.cle(Q["c1"], [k1 ** 3 == int(re.search(r"\d+", c).group()) for c in Q["c1"]["choix"]])
V.ok([int(re.search(r"\d+", c).group()) for c in Q["c1"]["choix"][1:]] == [k1 ** 2, 3 * k1, k1], "c1 : pièges k² = 16, 3k = 12, k = 4")
lat, lon = DN["K"]
V.vf(Q["c2"], lat == 0)
V.ok("0^\\circ\\ ;\\ 72^\\circ" in Q["c2"]["enonce"] and lon == 72, "c2 : K(0° ; 72° E) : latitude 0, longitude 72° E")
C3 = DN["cone_c3"]
k3 = Fr(*C3["k"])
V.saisies(Q["c3"], C3["V"] * k3 ** 3)
V.ok([R(x) for x in Q["c3"]["refusees"]] == [C3["V"] * k3, C3["V"] * k3 ** 2] and C3["V"] * k3 ** 3 == 270, "c3 : 270 ; refusées 480 (× k), 360 (× k²)")
L4, W4, H4 = DN["pave_c4"]
pts = DN["points_c4"]
V.ok(pts["E"] == (L4, 0, 0) and pts["F"] == (0, W4, H4) and pts["G"] == (L4, W4, H4) and pts["I"] == (L4 / 2, W4 / 2, H4),
     "c4 : E sur l'axe des abscisses, F en haut au fond, G opposé à O, I centre de la face du dessus")
V.ok([re.sub(r"\D+", " ", t).split() for t in Q["c4"]["droite"]] == [[str(int(c)) for c in pts[k]] for k in "EFGI"]
     and Q["c4"]["gauche"] == ["$E$", "$F$", "$G$", "$I$"], "c4 : chaque point associé à ses coordonnées")
V.ok(len({tuple(p) for p in pts.values()}) == 4, "c4 : quatre triplets distincts")
C5c = DN["cyl_c5"]
r5, h5, k5 = R(C5c["r"]), R(C5c["h"]), R(C5c["k"])
V0 = r5 ** 2 * h5
V.ok(V0 == 25, "c5 : volume π × 2,5² × 4 = 25π")
V.cle(Q["c5"], [k5 * r5 == R("7.5"), k5 * h5 == 12, V0 * k5 ** 3 == 75, k5 ** 2 == 3, V0 * k5 ** 3 == 675])
V.ok(V0 * k5 == 75 and (k5 * r5) ** 2 * (k5 * h5) == 675, "c5 : 75π = piège (× 3) ; contrôle π × 7,5² × 12 = 675π")

V.titre("Épreuve : la montgolfière")
B = DN["ballon"]
Rb, db, kb = R(B["R"]), R(B["d"]), R(B["k"])
rb2 = Rb ** 2 - db ** 2
V.ok(rb2 == R("6.25"), "bouche : 6,5² − 6² = 6,25, rayon 2,5 m")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
Vb = 4 / 3 * PI * 6.5 ** 3
V.saisies(Q["x3"], Fr(round(Vb)))
V.ok([int(x) for x in Q["x3"]["refusees"]] == [round(PI * 6.5 ** 3), round(4 * PI * 6.5 ** 3), round(4 * PI * 6.5 ** 2)] and round(Vb, 1) == 1150.3,
     f"x3 : V ≈ {Vb:.2f} m³ ; refusées π r³, 4π r³, 4π r²")
A0 = 4 * Rb ** 2
e = Q["x4"]["etapes"]
V.ok(A0 == 169 and round(169 * PI) == 531 and "4\\pi r^2" in e[0] and "42{,}25" in e[1] and "169\\pi" in e[2] and "531" in e[3],
     "x4 : 4 × 6,5² = 169 → 169π ≈ 531 m² ; étapes dans l'ordre")
V.ok(round(4 * PI * 13 ** 2) == 2124, "x4 : piège du diamètre, 676π ≈ 2 124 m²")
V.saisies(Q["x5"], Fr(5, 2))
V.ok([R(x) for x in Q["x5"]["refusees"]] == [rb2, Rb - db, R(round(math.sqrt(6.5 ** 2 + 36), 1))], "x5 : refusées 6,25 (sans racine), 0,5 (R − d), 8,8 (somme des carrés)")
V.cle(Q["x6"], [Rb * kb == R("7.8"), 3 * kb == kb ** 3, kb ** 2 == R("1.44"), kb ** 3 == R("1.728"), 2 * kb == kb ** 2])
A7 = 169 * float(kb ** 2) * PI
V.cle(Q["x7"], [round(A7) == int(re.sub(r"\D", "", c)) for c in Q["x7"]["choix"]])
V.ok([int(re.sub(r"\D", "", c)) for c in Q["x7"]["choix"][1:]] == [round(169 * PI * 1.2), round(169 * PI * 1.728), round(169 * PI * 2)]
     and abs(4 * PI * 7.8 ** 2 - A7) < 1e-9, f"x7 : 243,36π ≈ {A7:.2f} ; pièges × k, × k³, × 2 ; contrôle 4π × 7,8²")
(laD, loD), (laA, loA) = DN["vol"]["D"], DN["vol"]["A"]
ecart = abs(R(loD) - R(loA))
V.cle(Q["x8"], [laD == laA, loD == loA, loD * loA < 0, ecart == R("0.7"), ecart == R("0.1")])
V.ok("0{,}4^\\circ\\ \\text{O}" in Q["x8"]["enonce"] and "0{,}3^\\circ\\ \\text{E}" in Q["x8"]["enonce"], "x8 : D à l'Ouest, A à l'Est de Greenwich")
r_, yh, bb, phia = MF.ballon_geo(6.5, 6)
Xa, Ya = r_ * math.cos(math.asin(-(6 / r_) * MF.SB / MF.CB)), r_ * (-(6 / r_) * MF.SB / MF.CB) * MF.SB + yh
V.ok(abs(math.hypot(Xa, Ya) - 6.5) < 1e-9 and abs(r_ - 2.5) < 1e-12,
     "figure : la bouche touche le contour de la sphère en ses deux points de contact (vue d'en dessous)")
th = math.radians(B["thetaM"])
M = (r_ * math.cos(th), yh + r_ * math.sin(th) * MF.SB)
V.ok(math.hypot(M[0], M[1]) < 6.5 - .3, "x5 : M (avant de la bouche) dessiné loin du contour, étiquette dégagée")
# sections de sphère (b4) : l'arc vu s'arrête exactement sur le contour
Rs, dd = .55, .45
rho = math.sqrt(1 - dd * dd) * Rs
t1 = math.asin(dd * Rs / rho * MF.SE / MF.CE)
X, Y = rho * math.cos(t1), dd * Rs * MF.CE + rho * math.sin(t1) * MF.SE
ok_contact = abs(math.hypot(X, Y) - Rs) < 1e-9
ok_dedans = all(math.hypot(rho * math.cos(t), dd * Rs * MF.CE + rho * math.sin(t) * MF.SE) <= Rs + 1e-9 for t in [i * .01 for i in range(629)])
V.ok(ok_contact and ok_dedans, "b4 : la section de la sphère reste dans le contour et le touche là où elle passe derrière")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
