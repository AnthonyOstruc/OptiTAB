# -*- coding: utf-8 -*-
r"""Vérification mathématique et structurelle de la notion 142 (6e : Triangles et cercle circonscrit).

    python verif_142.py

1. Toutes les égalités et inégalités numériques des textes (formules $…$ et blocs aligned) sont
   recalculées en rationnels exacts avec sympy (les degrés et unités sont retirés) ; test de mutation.
2. Les mesures annoncées (« ≈ 4,6 cm »…) sont recalculées exactement (loi des cosinus / des sinus
   avec sympy) et arrondies au millimètre ; les angles annoncés sont recalculés.
3. Les figures (DONNEES de figures/figures.py) sont relues : longueurs et angles des constructions
   égaux aux données des énoncés, centres des cercles circonscrits équidistants des sommets,
   points E, F, I alignés (ou non) comme annoncé, centre de l'assiette sur le quadrillage.
4. Structure : 10 exercices + 11 retirés = les 21 Id en ligne, progression, rubriques complètes,
   une partie de corrigé et une réponse courte par question, aucun « brevet », énoncés sans réponse.
Code de sortie 0 seulement si tout est bon.
"""
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
ECHECS = []
N = [0]


def ok(cond, msg):
    N[0] += 1
    if not cond:
        ECHECS.append(msg)


def lire(nom):
    return (ICI / nom).read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")


COURS, FICHE, EXOS = lire("cours_283.txt"), lire("fiche_214.txt"), lire("exercices.txt")

# ---------------------------------------------------------------- 1. calculs des textes
NUM = r"[0-9{},.\s+\-×÷()\\timesdiv]+"


def nettoyer(expr):
    e = expr
    for a, b in ((r"^\circ", ""), (r"^{\circ}", ""), ("{,}", "."), (r"\times", "*"), (r"\div", "/"),
                 (r"\,", ""), (r"\left", ""), (r"\right", ""), (" ", " "), (r"\text{cm}", ""),
                 (r"\ ", " ")):
        e = e.replace(a, b)
    e = e.replace("{", "(").replace("}", ")")
    return e.strip()


def evaluer(e):
    e = nettoyer(e)
    if not e or not re.fullmatch(r"[0-9.\s+\-*/()]+", e) or not re.search(r"[0-9]", e):
        return None
    try:
        return sp.nsimplify(sp.sympify(e.replace(" ", ""), rational=True), rational=True)
    except Exception:
        return None


def relations(texte):
    """Formules en ligne et blocs aligned → listes de membres reliés par =, <, >."""
    out = []
    blocs = re.findall(r"\$\$(.*?)\$\$", texte, flags=re.S)
    for b in blocs:
        b = b.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "").replace("&", "")
        lignes = [l.strip() for l in b.split(r"\\") if l.strip()]
        out.append(" ".join(lignes))
    sans = re.sub(r"\$\$(.*?)\$\$", " ", texte, flags=re.S)
    out += re.findall(r"\$([^$\n]+)\$", sans)
    return out


def verifier_relations(texte, nom):
    n = 0
    for f in relations(texte):
        parts = re.split(r"(=|<|>)", f)
        membres, ops = parts[0::2], parts[1::2]
        vals = [evaluer(m) for m in membres]
        for i, op in enumerate(ops):
            a, b = vals[i], vals[i + 1]
            if a is None or b is None:
                continue
            n += 1
            bon = {"=": a == b, "<": a < b, ">": a > b}[op]
            ok(bon, f"{nom} : relation fausse « {f.strip()} » ({a} {op} {b})")
    return n


n_rel = sum(verifier_relations(t, nom) for t, nom in ((COURS, "cours"), (FICHE, "fiche"), (EXOS, "exercices")))
ok(n_rel >= 70,f"trop peu de relations contrôlées ({n_rel})")
# test de mutation : une égalité fausse doit être détectée
avant = len(ECHECS)
verifier_relations(r"$180^\circ - (48^\circ + 77^\circ) = 56^\circ$ et $3 + 4 > 8$", "mutation")
ok(len(ECHECS) - avant == 2, "le test de mutation n'a pas détecté les deux relations fausses")
del ECHECS[avant:avant + 2]

# ---------------------------------------------------------------- 2. mesures annoncées
d = sp.pi / 180


def cosinus(b, c, angle_deg):
    return sp.sqrt(b ** 2 + c ** 2 - 2 * b * c * sp.cos(angle_deg * d))


def arrondi_mm(x):
    return round(float(x) * 10) / 10


# 3505 : EF ≈ 4,6 ; BC isocèle (4, 4, 30°) ≈ 2,1 et angles 75° ; ST = √34 ≈ 5,8
EF = cosinus(6, 4, 50)
ok(arrondi_mm(EF) == 4.6, f"3505 : EF = {float(EF)}")
ok(sp.sqrt(34).equals(cosinus(5, 3, 90)) and arrondi_mm(sp.sqrt(34)) == 5.8, "3505 : ST")
ok((180 - 30) / 2 == 75, "3505 : angles à la base")
ok(r"EF \approx 4{,}6" in EXOS and r"ST \approx 5{,}8" in EXOS, "3505 : valeurs absentes du corrigé")
# 3512 : GI = 6 sin65 / sin75, HI = 6 sin40 / sin75
GI = 6 * sp.sin(65 * d) / sp.sin(75 * d)
HI = 6 * sp.sin(40 * d) / sp.sin(75 * d)
ok(arrondi_mm(GI) == 5.6 and abs(float(HI) - 4) < 0.05, f"3512 : GI = {float(GI)}, HI = {float(HI)}")
ok(180 - (40 + 65) == 75 and 180 - (60 + 60) == 60 and 100 + 85 > 180, "3512 : angles")
# 3515
ok(180 - (48 + 77) == 55 and 180 - (90 + 34) == 56 and (180 - 50) / 2 == 65 and 180 - 70 == 110, "3515")


def rayon(a, b, c):
    s = sp.Rational(a + b + c, 2)
    aire = sp.sqrt(s * (s - a) * (s - b) * (s - c))
    return sp.nsimplify(a * b * c) / (4 * aire)


# 3518 : R(6, 5, 4) ≈ 3 ; DEF (7, 5, 3) : angle F = 120°, R = 7/√3 ≈ 4
R1 = rayon(6, 5, 4)
ok(abs(float(R1) - 3) < 0.05, f"3518 : R = {float(R1)}")
cosF = sp.Rational(5 ** 2 + 3 ** 2 - 7 ** 2, 2 * 5 * 3)
ok(cosF == sp.Rational(-1, 2), "3518 : angle F ≠ 120°")
R2 = rayon(7, 5, 3)
ok(sp.simplify(R2 - 7 / sp.sqrt(3)) == 0 and abs(float(R2) - 4) < 0.05, f"3518 : R(DEF) = {float(R2)}")
# 3520 : RS = 2,5 / cos 65° ≈ 5,9 ; rayon = 5 / (2 sin 50°) ≈ 3,3
RS = sp.Rational(5, 2) / sp.cos(65 * d)
Rc = 5 / (2 * sp.sin(50 * d))
ok(arrondi_mm(RS) == 5.9 and arrondi_mm(Rc) == 3.3, f"3520 : RS = {float(RS)}, R = {float(Rc)}")
# 3521 : centre (5 ; 6), points du quadrillage, rayon 5 carreaux = 10 cm, diamètre 20 cm
O, A, B, C = sp.Point(5, 6), sp.Point(1, 3), sp.Point(5, 1), sp.Point(9, 3)
ok(O.distance(A) == O.distance(B) == O.distance(C) == 5, "3521 : centre non équidistant")
ok(sp.Triangle(A, B, C).circumcenter == O, "3521 : centre du cercle circonscrit")
ok(5 * 2 == 10 and 2 * 10 == 20, "3521 : rayon et diamètre")
# 3517 : 60 + 120 = 180 ; 60 + 110 = 170
ok(180 - 2 * 30 == 120 and 60 + 120 == 180 and 180 - 2 * 35 == 110 and 60 + 110 == 170, "3517")
# 3506 / cours : existence des triangles
def statut(a, b, c):
    m = max(a, b, c)
    s = a + b + c - m
    return "ok" if m < s else ("plat" if m == s else "non")


attendus = {(5, 6, 7): "ok", (2, 3, 6): "non", (4, 4, 9): "non", (3, 5, 8): "plat", (6, 6, 6): "ok",
            (3, 7, 3): "non", (3, 7, 5): "ok", (3, 7, 9): "ok", (3, 7, 10): "plat", (3, 7, 11): "non",
            (3, 4, 8): "non", (7, 4, 5): "ok", (7, 3, 4): "plat", (7, sp.Rational(5, 2), 3): "non",
            (7, sp.Rational(9, 2), 5): "ok", (6, sp.Rational(7, 2), sp.Rational(9, 2)): "ok", (6, 5, 4): "ok",
            (7, 5, 3): "ok", (4, 6, 6): "ok"}
for t, s in attendus.items():
    ok(statut(*t) == s, f"existence {t} : {statut(*t)} au lieu de {s}")
# cours : exemples
ok(180 - (52 + 71) == 57 and 90 - 28 == 62 and (180 - 36) / 2 == 72 and 180 - 2 * 40 == 100, "cours : angles")
ok((180 - 80) / 2 == 50 and 180 - 2 * 25 == 130, "fiche : angles")

# ---------------------------------------------------------------- 3. figures
spec = importlib.util.spec_from_file_location("fig142", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES
EPS = 1e-9


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def ang(o, p, q):
    a = math.degrees(math.atan2(p[1] - o[1], p[0] - o[0]) - math.atan2(q[1] - o[1], q[0] - o[0])) % 360
    return 360 - a if a > 180 else a


def proche(a, b, eps=1e-6):
    return abs(a - b) < eps


def longueurs(dd, triplets):
    for (p, q, L) in triplets:
        ok(proche(dist(dd[p], dd[q]), L), f"figure : {p}{q} = {dist(dd[p], dd[q])} au lieu de {L}")


longueurs(D["cours_ccc"], [("P", "Q", 6), ("P", "R", 3.5), ("Q", "R", 4.5)])
longueurs(D["cours_cac"], [("U", "V", 5), ("U", "W", 3.5)])
ok(proche(ang(D["cours_cac"]["U"], D["cours_cac"]["V"], D["cours_cac"]["W"]), 45), "cours_cac : angle")
c = D["cours_aca"]
ok(proche(dist(c["K"], c["L"]), 5.5) and proche(ang(c["K"], c["L"], c["J"]), 50) and proche(ang(c["L"], c["K"], c["J"]), 35),
   "cours_aca")
c = D["cours_somme"]
ok(proche(ang(c["B"], c["C"], c["A"]), 50) and proche(ang(c["C"], c["A"], c["B"]), 60) and proche(ang(c["A"], c["B"], c["C"]), 70),
   "cours_somme : angles 50/60/70 (secteurs dessinés 0-50, 50-120, 120-180)")
c = D["cours_mediatrice"]
ok(proche(dist(c["M"], c["A"]), dist(c["M"], c["B"])) and proche(dist(c["P1"], c["A"]), dist(c["P1"], c["B"])), "cours_mediatrice")
c = D["cours_cercle"]
ok(proche(dist(c["O"], c["A"]), dist(c["O"], c["B"])) and proche(dist(c["O"], c["B"]), dist(c["O"], c["C"])), "cours_cercle")
for i, c in D["cours_position"].items():
    ok(proche(dist(c["O"], c["A"]), dist(c["O"], c["C"])) and proche(dist(c["O"], c["B"]), dist(c["O"], c["C"])),
       f"cours_position {i}")
    angles = [ang(c["A"], c["B"], c["C"]), ang(c["B"], c["A"], c["C"]), ang(c["C"], c["A"], c["B"])]
    ok(proche(sum(angles), 180), f"cours_position {i} : somme")
    if i == 0:
        ok(max(angles) < 90, "cours_position : cas aigu")
    if i == 1:
        ok(proche(max(angles), 90) and proche(c["O"][0], (c["A"][0] + c["B"][0]) / 2) and proche(c["O"][1], c["A"][1]),
           "cours_position : cas rectangle")
    if i == 2:
        ok(max(angles) > 90 and c["O"][1] < c["A"][1], "cours_position : cas obtus (centre sous [AB])")
# exercices
x = D["ex3509"]
A_, B_, C_ = x["ABC"]
ok(proche(dist(A_, B_), dist(A_, C_)), "3509 : ABC isocèle en A")
D_, E_, F_ = x["DEF"]
ok(proche(dist(D_, E_), dist(E_, F_)) and proche(dist(E_, F_), dist(F_, D_)), "3509 : DEF équilatéral")
G_, H_, I_ = x["GHI"]
ok(proche(ang(H_, G_, I_), 90), "3509 : GHI rectangle en H")
J_, K_, L_ = x["JKL"]
ok(proche(ang(J_, K_, L_), 90) and proche(dist(J_, K_), dist(J_, L_)), "3509 : JKL rectangle isocèle")
longueurs(D["ex3503"], [("K", "L", 7), ("K", "M", 4.5), ("L", "M", 5), ("K", "M'", 4.5), ("L", "M'", 5)])
longueurs(D["ex3503_EFG"], [("E", "F", 4.5), ("E", "G", 4.5), ("F", "G", 4.5)])
longueurs(D["ex3503_RST"], [("S", "T", 4), ("R", "S", 6), ("R", "T", 6)])
c = D["ex3505_DEF"]
longueurs(c, [("D", "E", 6), ("D", "F", 4)])
ok(proche(ang(c["D"], c["E"], c["F"]), 50) and arrondi_mm(dist(c["E"], c["F"])) == 4.6, "3505 : figure DEF")
c = D["ex3505_ABC"]
longueurs(c, [("A", "B", 4), ("A", "C", 4)])
ok(proche(ang(c["A"], c["B"], c["C"]), 30) and proche(ang(c["B"], c["A"], c["C"]), 75) and proche(ang(c["C"], c["A"], c["B"]), 75),
   "3505 : figure ABC")
c = D["ex3505_RST"]
longueurs(c, [("R", "S", 5), ("R", "T", 3)])
ok(proche(ang(c["R"], c["S"], c["T"]), 90) and arrondi_mm(dist(c["S"], c["T"])) == 5.8, "3505 : figure RST")
c = D["ex3512_GHI"]
ok(proche(dist(c["G"], c["H"]), 6) and proche(ang(c["G"], c["H"], c["I"]), 40) and proche(ang(c["H"], c["G"], c["I"]), 65)
   and proche(ang(c["I"], c["G"], c["H"]), 75) and arrondi_mm(dist(c["G"], c["I"])) == 5.6
   and abs(dist(c["H"], c["I"]) - 4) < 0.05, "3512 : figure GHI")
c = D["ex3512_MNP"]
longueurs(c, [("M", "N", 5), ("M", "P", 5), ("N", "P", 5)])
c = D["ex3512_imp"]
ok(proche(ang(c["U"], c["V"], c["dU"]), 100) and proche(ang(c["V"], c["U"], c["dV"]), 85), "3512 : demi-droites")
ok(dist(c["dU"], c["dV"]) > dist(c["U"], c["V"]), "3512 : les demi-droites doivent s'écarter")
r = D["ex3515"]
for k_, (tri, att) in {"a": (r["a"], (48, 77, 55)), "b": (r["b"], (34, 90, 56)), "c": (r["c"], (50, 65, 65)),
                       "d": (r["d"], (110, 35, 35))}.items():
    P0, P1, P2 = tri
    mes = (ang(P0, P1, P2), ang(P1, P0, P2), ang(P2, P0, P1))
    ok(all(proche(m, a) for m, a in zip(mes, att)), f"3515 {k_} : angles {mes} au lieu de {att}")
for cle, (a, b, cc) in (("ex3518_ABC", (6, 5, 4)), ("ex3518_DEF", (7, 5, 3))):
    c = D[cle]
    n1, n2, n3 = list(c)[:3]
    longueurs(c, [(n1, n2, a), (n1, n3, b), (n2, n3, cc)])
    ok(proche(dist(c["O"], c[n1]), c["R"]) and proche(dist(c["O"], c[n2]), c["R"]) and proche(dist(c["O"], c[n3]), c["R"]),
       f"{cle} : centre")
ok(abs(D["ex3518_ABC"]["R"] - float(R1)) < 1e-9 and abs(D["ex3518_DEF"]["R"] - float(R2)) < 1e-9, "3518 : rayons")
ok(D["ex3518_DEF"]["O"][1] < 0 < D["ex3518_DEF"]["F"][1], "3518 : centre de DEF de l'autre côté de [DE]")
c = D["ex3521"]
ok(tuple(c["O"]) == (5.0, 6.0) and all(proche(dist(c["O"], c[p]), 5) for p in "ABC"), "3521 : figure")
for base, tot in ((30, 180), (35, 170)):
    c = D["ex3517_%d" % base]
    longueurs(c, [("E", "F", 4), ("F", "G", 4), ("E", "G", 4), ("F", "I", 4)])
    ok(proche(ang(c["G"], c["F"], c["I"]), base) and proche(ang(c["F"], c["E"], c["I"]), tot if tot < 180 else 180),
       f"3517 : figure {base}°")
c = D["ex3520"]
ok(proche(dist(c["S"], c["T"]), 5) and proche(ang(c["S"], c["T"], c["R"]), 65) and proche(ang(c["T"], c["S"], c["R"]), 65)
   and proche(dist(c["R"], c["S"]), dist(c["R"], c["T"])) and arrondi_mm(dist(c["R"], c["S"])) == 5.9
   and arrondi_mm(c["Rc"]) == 3.3 and all(proche(dist(c["O"], c[p]), c["Rc"]) for p in "RST"), "3520 : figure")

# textes des figures = données
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
for t in (r'"6 cm", "4 cm"', r'$\approx 4{,}6$ cm', r'$\approx 5{,}8$ cm', r'$\approx 5{,}6$ cm', r'$\approx 4$ cm'):
    ok(t in src, f"figures : texte « {t} » absent")

# ---------------------------------------------------------------- 4. structure
meta = json.loads(lire("source_en_ligne/meta.json"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M) if b.strip()]
ids, titres, types = [], [], []
for b in blocs:
    ids.append(int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1)))
    titre = b.splitlines()[0].replace("===", "").strip()
    titres.append(titre)
    types.append(titre.split(" - ")[0])
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    ok(nq >= 4, f"{ids[-1]} : seulement {nq} questions")
    ok(len(re.findall(r"^## Question \d+", et, re.M)) == nq, f"{ids[-1]} : corrigé ≠ nombre de questions")
    ok(len(re.findall(r"^\d+\. ", so, re.M)) == nq, f"{ids[-1]} : solution ≠ nombre de questions")
    ok(et.count("::: resultat") >= nq, f"{ids[-1]} : résultat manquant")
    ok("::: methode" in et and ("::: attention" in et) and ("::: retenir" in et), f"{ids[-1]} : méthode, erreur ou à retenir manquant")
    ok(" - " in titre and len(titre.split(" - ")) == 2, f"{ids[-1]} : titre « Type - Sujet »")
retires = [int(l.split("#")[0]) for l in lire("exercices_retires.txt").splitlines() if l.strip() and not l.startswith("#")]
ok(len(ids) == 10 and len(set(ids)) == 10, "10 exercices distincts")
ok(set(ids) == ids_en_ligne and not set(ids) & set(retires) and not set(retires) & ids_en_ligne, "Id gardés = Id en ligne, aucun Id retiré encore en ligne")
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
ok(len(set(titres)) == 10, "titres uniques")
ok("brevet" not in (COURS + FICHE + EXOS).lower(), "mention du brevet")
ok("nouveau-" not in EXOS, "aucun nouveau-N attendu")
# énoncés sans la réponse
def enonce(i):
    b = blocs[ids.index(i)]
    return b.split("Énoncé:")[1].split("Étapes:")[0]


for i, interdit in ((3515, ["55^", "56^", "65^", "110^"]), (3505, ["4{,}6", "5{,}8", "75^"]), (3512, ["5{,}6", "75^"]),
                    (3518, ["approx 3", "120^"]), (3521, ["20", "10"]), (3517, ["120^", "180^"]), (3520, ["50^", "5{,}9", "3{,}3"])):
    for t in interdit:
        ok(t not in enonce(i), f"{i} : l'énoncé contient la réponse « {t} »")
# exemples du cours différents des exercices
for t in ("KL = 7", "DE = 6", "GH = 6", "AB = 6", "ST = 5"):
    ok(t not in COURS, f"cours : exemple identique à un exercice ({t})")
# images appelées = correspondance
corr = json.loads(lire("figures/correspondance.json"))
for b, i in zip(blocs, ids):
    n_img = len(set(re.findall(r"\[IMAGE_(\d+)\]", b)))
    ok(n_img == len(corr["exercices"][str(i)]), f"{i} : {n_img} images appelées / {len(corr['exercices'][str(i)])} déclarées")
    for v in corr["exercices"][str(i)].values():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{i} : image {v['fichier']} absente")

print(f"{N[0]} contrôles ({n_rel} relations des textes recalculées), {len(ECHECS)} échec(s)")
for e in ECHECS:
    print("  ✗", e)
sys.exit(1 if ECHECS else 0)
