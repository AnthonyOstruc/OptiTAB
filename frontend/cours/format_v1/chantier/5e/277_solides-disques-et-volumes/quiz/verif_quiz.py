# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides, disques et volumes » (5e, notion 277).

Les figures gardent les données réelles des solides (DONNEES et constantes de figures/figures.py) : faces,
arêtes et sommets comptés sur les solides construits, perspective cavalière recalculée (face avant en vraie
grandeur, fuyantes parallèles et raccourcies), cubes et vues d'un empilement, patron de cube testé par pliage,
aires, volumes et conversions recalculés (π avec sympy). Les égalités chiffrées des corrigés et des figures sont
recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une question
à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
D = FM.DONNEES
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-").replace("{,}", ".")
    s_ = FRAC.sub(r"((\1)/(\2))", s_)
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"),
                   (BS + ",", ""), (BS + "neq", "!="), ("^", "**")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def nombre(s_, k=0):
    return val(formules(s_)[k])


def relation(tex):
    try:
        morceaux = re.split(r"(!=|<|>|=)", py(tex))
        v_ = [val(m_) for m_ in morceaux[0::2]]
    except SyntaxError:
        return False
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def dec(s_):
    return float(s_.replace(",", ".").replace(" ", ""))


def lettres(m_):
    return re.search(r"[a-zA-Z]", re.sub(r"\\(d?frac|times|div|left|right|neq)", "", m_))


def chiffrees(texte):
    """Égalités chiffrées ; une tête littérale (« V = », « \\mathcal{B} = », « V = B × h = ») est retirée."""
    for m_ in formules(texte):
        if not re.search(r"(=|<|>|neq)", m_) or py(m_)[:1] in ("=", "<", ">", "*", "/"):
            continue
        parts = re.split(r"(?<![<>!])=", m_)
        while parts and lettres(parts[0]):
            parts.pop(0)
        if len(parts) >= 2 and not any(lettres(p_) for p_ in parts):
            yield "=".join(parts)


def dist(p, q_):
    return math.hypot(q_[0] - p[0], q_[1] - p[1])


def proche(u, w, eps=1e-6):
    return abs(u - w) < eps


def aire(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2)


def paral(a_, b_, c_, d_):
    return abs((b_[0] - a_[0]) * (d_[1] - c_[1]) - (b_[1] - a_[1]) * (d_[0] - c_[0])) < 1e-9


def patron_cube(cases):
    """Pliage simulé : chaque carré reçoit la normale de la face qu'il couvre ; patron ⇔ 6 normales différentes."""
    cases = set(cases)
    if len(cases) != 6:
        return False
    neg = lambda w: tuple(-c_ for c_ in w)  # noqa: E731
    dep = min(cases)
    etat = {dep: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}  # normale, sens +x du dessin, sens +y du dessin
    pile = [dep]
    while pile:
        c_ = pile.pop()
        n_, u_, v_ = etat[c_]
        for (dx, dy), nouveau in (((1, 0), (u_, neg(n_), v_)), ((-1, 0), (neg(u_), n_, v_)),
                                   ((0, 1), (v_, u_, neg(n_))), ((0, -1), (neg(v_), u_, n_))):
            k_ = (c_[0] + dx, c_[1] + dy)
            if k_ in cases and k_ not in etat:
                etat[k_] = nouveau
                pile.append(k_)
    return len(etat) == 6 and len({e_[0] for e_ in etat.values()}) == 6


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all("on obtient" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape|information)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if re.search(r"(?<!d)\\frac", q_["explication"] + q_["enonce"])], "fractions en \\dfrac")


def lettres_ad(texte):
    """Lettre A, B, C ou D seule (point, objet), avec ou sans $ : elle se confondrait avec les boutons lettrés."""
    t_ = texte.replace(BS + "mathcal{B}", "")
    maths = " ".join(re.sub(r"\\[a-zA-Z]+", "", m_) for m_ in formules(t_))
    hors = re.sub(r"\$[^$]+\$", " ", t_)
    return re.search(r"[A-D]", maths) or re.search(r"(?<![A-Za-zÀ-ÿ'’])[A-D](?![A-Za-zÀ-ÿ'’])", hors)


ad = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []))
        t_ += " ".join(re.findall(r"\{(\$[^{}]*\$)\}", FIG.get(q_.get("figure") or "", "") + FIG[q_["figure_corrige"]]))
        if lettres_ad(t_):
            ad.append(q_["id"])
V.ok(not ad, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {ad}")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_272.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_192.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P5[0:2], P5[2:5]],
     "5e : 2 quiz de cours (2 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
ordre_p = [P5.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(5)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les cinq parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+([ -][^\W\d_]+)?", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") or d_.endswith("$")
    # pas de chiffre juste avant : « 2,8 cm » n'est pas pris dans « 12,8 cm »
    return re.search(r"(?<![0-9{},])" + re.escape(nrm(d_, dol)), nrm(texte, dol)) is not None


DONNEES = ["Malo", "Jules", "Sami", "Yanis", "Rania", "octogones", "hérissons", "citerne", "copeaux", "chaussures",
           "$2{,}8$ cm", "$13$ cm", "$0{,}6$ m", "$1{,}5$ m", "$32$ cm", "$18$ cm", "$12{,}5$ cm", "$9$ cm",
           "$72$ cm", "$39$ cm", "$50$ cm", "$20$ L"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Léa", "Tom", "aquarium", "brique", "carton", "$2{,}5$ cm", "$15{,}7$"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (prénoms, aquarium, brique, rayon 2,5 cm…)")
corriges_txt = " ".join(q_["explication"] for q_ in V.QUESTIONS)
V.ok(not dans("$15{,}7$", corriges_txt) and not dans("$2{,}5$ cm", corriges_txt), "le cylindre des exercices (rayon 2,5 cm, 15,7 cm) n'est pas repris")

# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître et représenter des solides")
b = FM.A1["base"]
larg_bas, larg_haut = dist(b[0], b[1]), dist(b[3], b[2])
V.ok(D["a1_corrige"]["faces"] == 6 and D["a1_corrige"]["n"] == 4, "a1 : prisme à base de 4 côtés : 6 faces construites")
V.ok(paral(b[0], b[1], b[3], b[2]) and not proche(larg_bas, larg_haut) and not paral(b[0], b[3], b[1], b[2]),
     f"a1 : bases en trapèze ; dessous ({larg_bas:g}) et dessus ({larg_haut:g}) parallèles mais pas superposables ; faces penchées non parallèles")
V.cle(Q["a1"], [True, proche(larg_bas, larg_haut), paral(b[0], b[3], b[1], b[2]), False])

d2 = D["a2_corrige"]
V.ok(d2["n"] == 8 and len(FM.A2["base"]) == 8, "a2 : base octogonale (8 côtés)")
V.vf(Q["a2"], (d2["faces"], d2["aretes"], d2["sommets"]) == (10, 24, 16))
V.ok((d2["faces"], d2["aretes"], d2["sommets"]) == (8 + 2, 3 * 8, 2 * 8), "a2 : faces, arêtes et sommets comptés sur le solide construit (n + 2, 3n, 2n)")

piles = FM.A3
V.ok(len(piles) == 6 and all(h_ >= 1 for h_ in piles.values()), "a3 : six piles sans trou")
q = Q["a3"]
V.saisies(q, sp.Integer(sum(piles.values())))
V.ok(sorted(int(x_) for x_ in q["refusees"]) == sorted([len(piles), 3 * len(piles), sum(piles.values()) - 1]),
     "a3 : refusées = nombre de cases, 3 × cases, un cube oublié")
V.ok(D["a3_corrige"]["piles"] == piles, "a3 : la vue de dessus du corrigé reprend les piles dessinées")

s4 = 0.55
v4 = FM.Vue(s4, (0, 0))
pv = FM.pave(6, 4, 3, v4)
P = pv.p
avant_vg = proche(dist(P("A"), P("B")), 6 * s4) and proche(dist(P("A"), P("E")), 3 * s4) and \
    proche((P("B")[0] - P("A")[0]) * (P("E")[0] - P("A")[0]) + (P("B")[1] - P("A")[1]) * (P("E")[1] - P("A")[1]), 0)
fuy = [(P("B"), P("C")), (P("A"), P("D")), (P("F"), P("G")), (P("E"), P("H"))]
fuy_par = all(paral(fuy[0][0], fuy[0][1], p_, q_) for p_, q_ in fuy[1:])
fuy_vg = proche(dist(P("B"), P("C")), 4 * s4)
cachees = FIG["a4_enonce"].count(r"\draw[cache]")
dessus = (P("E"), P("F"), P("G"), P("H"))
dessus_rect = proche((dessus[1][0] - dessus[0][0]) * (dessus[3][0] - dessus[0][0]) + (dessus[1][1] - dessus[0][1]) * (dessus[3][1] - dessus[0][1]), 0)
V.ok(avant_vg and fuy_par and not fuy_vg and cachees >= 1 and not dessus_rect,
     f"a4 : face avant en vraie grandeur, fuyantes parallèles raccourcies (× {dist(P('B'), P('C')) / (4 * s4):.1f}), {cachees} tracé(s) caché(s), dessus non rectangle")
V.cle(Q["a4"], [avant_vg, cachees >= 1, fuy_vg, fuy_par, dessus_rect])

grille = FM.A5
face = [max(grille[0][i], grille[1][i]) for i in range(3)]
droite = [max(grille[1]), max(grille[0])]
total = sum(map(sum, grille))
nums = [[int(x_) for x_ in re.findall(r"\$(\d+)\$", d_)] for d_ in Q["a5"]["droite"]]
V.ok(nums == [face, droite, [total], [max(map(max, grille))]] and D["a5_corrige"]["face"] == face and D["a5_corrige"]["droite"] == droite,
     f"a5 : vue de face {face}, vue de droite {droite} (devant puis fond), {total} cubes, plus haute pile {max(map(max, grille))}")
V.ok(Q["a5"]["gauche"] == ["La vue de face", "La vue de droite", "Le nombre total de cubes", "La plus haute pile"],
     "a5 : chaque élément associé à sa description (même ordre, mélangé à l'affichage)")

# ================================================================ quiz 2
V.titre("Quiz 2 : patrons, volumes, contenances")
r1, h1 = sp.Rational(str(FM.B1["r"])), FM.B1["h"]
long1 = 2 * sp.pi * r1
q = Q["b1"]
V.ok(r1 == sp.Rational(14, 5) and h1 == 13 and round(float(long1), 1) == 17.6, "b1 : rayon 2,8 cm ; 2 × π × 2,8 ≈ 17,6 cm")
V.cle(q, [abs(float(long1) - float(nombre(ch))) < 0.05 for ch in q["choix"]])
V.ok([float(nombre(ch)) for ch in q["choix"][1:]] == [round(float(sp.pi * r1), 1), h1, round(float(sp.pi * r1 ** 2), 1)],
     "b1 : leurres = π × r, la hauteur, l'aire du disque")

V.ok(not patron_cube(FM.B2) and FM.bloc22(FM.B2), "b2 : l'assemblage de Jules contient un bloc de 2 × 2 ; le pliage échoue")
V.ok(patron_cube(FM.B2_OK) and not FM.bloc22(FM.B2_OK), "b2 : le patron du corrigé se plie bien en cube")
V.ok(patron_cube([(0, 1), (1, 1), (2, 1), (3, 1), (0, 0), (0, 2)]) and not patron_cube([(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)]),
     "b2 : le test de pliage reconnaît un patron (1-4-1) et refuse une bande de six carrés")
V.vf(Q["b2"], patron_cube(FM.B2))

B3 = aire(FM.TRI_B3)
V3 = B3 * FM.B3["h"]
q = Q["b3"]
V.ok(proche(B3, 9 * 5 / 2) and FM.TRI_B3[1][0] - FM.TRI_B3[0][0] == 9 and FM.TRI_B3[2][1] == 5, "b3 : triangle de côté 9 cm et de hauteur 5 cm : 22,5 cm²")
V.saisies(q, sp.Integer(round(V3)))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([2 * V3, B3, 9 + 5 + 12]), "b3 : refusées = triangle non divisé par 2, aire de la base, somme des données")

r4, h4 = sp.Rational(3, 5), sp.Rational(3, 2)
V4 = sp.pi * r4 ** 2 * h4
V.ok((FM.B4["r"], FM.B4["h"]) == (0.6, 1.5) and r4 ** 2 == sp.Rational(36, 100) and r4 ** 2 * h4 == sp.Rational(54, 100)
     and abs(float(V4) - 1.696) < 0.0005 and int(float(V4) * 1000) == 1696, f"b4 : V = 0,54π ≈ {float(V4):.5f} m³ ≈ 1 696 dm³ = 1 696 L")
V.ok([e_.split(" ")[0] for e_ in Q["b4"]["etapes"]] == ["Calculer", "Multiplier", "Convertir", "Conclure"],
     "b4 : aire de la base, volume, conversion, contenance (ordre unique)")

L5, l5, h5 = FM.B5["L"], FM.B5["l"], FM.B5["h"]
V5 = sp.Rational(str(L5)) * l5 * sp.Rational(str(h5))
V.ok(V5 == 7200, "b5 : 32 × 18 × 12,5 = 7 200 cm³")
V.cle(Q["b5"], [V5 == 7200, V5 / 1000 == 72, V5 / 1000 == sp.Rational(72, 10), V5 / 10 == 720, V5 / 1000 >= 8])

# ================================================================ épreuve
V.titre("Épreuve : l'abri à hérissons")
X, M = FM.X, FM.MAISON
pans = [dist(M[2], M[3]), dist(M[3], M[4])]
V.ok(M[1][0] == X["l"] == 72 and M[2][1] == X["mur"] == 30 and M[3][1] - M[2][1] == X["toit_h"] == 15 and M[3][0] == 36
     and all(proche(p_, X["pan"]) for p_ in pans) and X["pan"] == 39 and X["L"] == 50,
     "maison : 72 cm × 30 cm, toit de 15 cm, pans de 39 cm (36² + 15² = 39²), longueur 50 cm")
# rigueur du dessin : pas de coïncidence de perspective
fx, fy = FM._c.K * math.cos(FM._c.ALPHA), FM._c.K * math.sin(FM._c.ALPHA)
pente_fuy, pente_toit = fy / fx, (M[3][1] - M[2][1]) / (M[2][0] - M[3][0])
V.ok(abs(math.degrees(math.atan(pente_fuy) - math.atan(pente_toit))) > 8 and abs(X["L"] * fx - M[3][0]) * FM.SX > 0.3,
     "dessin de l'abri : pans du toit non alignés avec les fuyantes ; arête cachée du fond loin de la hauteur du toit")
q = EQ["x1"]
faces = D["x1_corrige"]["faces"]
V.ok(faces == len(M) + 2 == 7, "x1 : 7 faces comptées sur le solide construit")
V.cle(q, [nombre(ch) == faces for ch in q["choix"]])
V.ok([int(nombre(ch)) for ch in q["choix"][1:]] == [len(M), 2 * len(M), len(M) + 1], "x1 : leurres = faces latérales, sommets, n + 1")
V.vf(EQ["x2"], len(M) == 4)
d3 = D["x3_corrige"]
V.ok(proche(d3["fuyante"], X["L"] * FM._c.K * FM.SX) and proche(d3["mur"], X["mur"] * FM.SX) and proche(d3["fuyante"], d3["mur"])
     and proche(d3["avant"], X["l"] * FM.SX), "x3 : la fuyante de 50 cm est dessinée aussi longue que le mur de 30 cm")
V.vf(EQ["x3"], not proche(d3["fuyante"], X["L"] * FM.SX))
per = sum(dist(M[i], M[(i + 1) % 5]) for i in range(5))
q = EQ["x4"]
V.ok(proche(per, 210) and D["x4_corrige"]["largeurs"] == [72, 30, 39, 39, 30], "x4 : bande = périmètre de la base = 210 cm")
V.saisies(q, sp.Integer(round(per)))
V.ok(sorted(int(x_) for x_ in q["refusees"]) == sorted([2 * (72 + 30), round(per) - 39, 50]), "x4 : refusées = périmètre du rectangle, un pan oublié, la longueur")
Bx = aire(M)
q = EQ["x5"]
V.ok(proche(Bx, 72 * 30 + 72 * 15 / 2), "x5 : aire de la base = 2 160 + 540 = 2 700 cm² (formule des aires sur les sommets)")
V.saisies(q, sp.Integer(round(Bx)))
V.ok(sorted(int(x_) for x_ in q["refusees"]) == sorted([2160 + 1080, 2160, 540]), "x5 : refusées = triangle non divisé par 2, rectangle seul, triangle seul")
Vx = round(Bx) * X["L"]
q = EQ["x6"]
V.cle(q, [nombre(ch) == Vx for ch in q["choix"]])
V.ok([int(nombre(ch)) for ch in q["choix"][1:]] == [3240 * 50, 2160 * 50, round(Bx) + 50], "x6 : leurres = sans ÷ 2, rectangle seul, addition")
q = EQ["x7"]
V.saisies(q, sp.Rational(Vx, 1000))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([Vx / 100, Vx / 10000, Vx / 10]), "x7 : refusées = conversions par 100, 10 000 et 10")
q = EQ["x8"]
litres = Fr(Vx, 1000)
sacs = math.ceil(litres / 20)
V.ok(sacs == 7 and 6 * 20 < litres <= 7 * 20 and litres - 6 * 20 == 15, "x8 : 135 L ÷ 20 L = 6,75 : il faut 7 sacs (6 sacs : il manque 15 L)")
V.cle(q, [Fr(Vx, 1000) == 135, sacs >= 7 and (sacs - 1) * 20 < litres, 6 * 20 >= litres, Fr(Vx, 10 ** 6) == Fr(135, 100),
          Fr(Vx, 10 ** 6) == Fr(135, 1000)])

# ================================================================ égalités des corrigés et des figures
V.titre("Égalités des corrigés et des figures")
fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes)):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 15, f"les {nb_} égalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 12, f"les {nf} égalités chiffrées des figures sont justes {fausses_f}")
approx = [(float(sp.pi * r1), "8{,}8", 0.05, "b1"), (float(sp.pi * r1 ** 2), "24{,}6", 0.05, "b1"),
          (float(long1), "17{,}6", 0.05, "b1"), (float(V4), "1{,}696", 0.0005, "b4")]
V.ok(all(abs(v_ - dec(t_.replace("{,}", ","))) < tol and t_ in Q[k_]["explication"] for v_, t_, tol, k_ in approx),
     f"valeurs approchées avec π recalculées {[t_ for _, t_, _, _ in approx]}")
V.ok(r"5{,}6\pi" in Q["b1"]["explication"] and 2 * r1 == sp.Rational(28, 5) and r"0{,}54\pi" in Q["b4"]["explication"],
     "facteurs de π des corrigés : 2 × 2,8 = 5,6 et 0,36 × 1,5 = 0,54")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
verts_styles = re.compile(r"\\draw\[(rep|repc|vert|vertc)[,\]]")
V.ok(all("otGreen" not in FIG[k_] and not verts_styles.search(FIG[k_]) for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok("base" not in FIG["a1_enonce"] and "faces" not in FIG["a2_enonce"] and "12" not in FIG["a3_enonce"]
     and "grandeur" not in FIG["a4_enonce"] and "10" not in FIG["a5_enonce"] and "17" not in FIG["b1_enonce"]
     and "patron" not in FIG["b2_enonce"] and "270" not in FIG["b3_enonce"] and "22{,}5" not in FIG["b3_enonce"]
     and "696" not in FIG["b4_enonce"] and "200" not in FIG["b5_enonce"] and "210" not in FIG["x_contexte"]
     and "700" not in FIG["x_contexte"] and "135" not in FIG["x_contexte"], "les figures des énoncés et du contexte ne donnent pas la réponse")

V.fin()
