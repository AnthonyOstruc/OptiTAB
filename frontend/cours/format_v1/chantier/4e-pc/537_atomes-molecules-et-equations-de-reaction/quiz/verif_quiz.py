# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Atomes, molécules et équations de réaction » (physique-chimie 4e, notion 537).

Chaque formule de l'énoncé est relue (symboles, indices, coefficients) et chaque équation recomptée sorte d'atome
par sorte d'atome ; chaque modèle dessiné est recompté boule par boule d'après sa formule ; chaque équation dessinée
conserve les atomes. Masses recalculées et contrôlées par les masses molaires (H 1, C 12, O 16, Mg 24, S 32).
Structure, parties, niveaux, vrai-faux, figures d'énoncé et de contexte sans vert ni réponse, réponses non dévoilées
avant leur question, largeurs, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from collections import Counter
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_539.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_539.txt", "exercices.txt", "fiche_477.txt")).replace(" ", " ")
MM = {"H": 1, "C": 12, "O": 16, "N": 14, "S": 32, "Mg": 24, "Fe": 56}


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    elif tok[0].isalpha():
        motif = r"(?<!\w)" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    elif tok[-1].isalpha():
        motif += r"(?!\w)"
    return re.search(motif, SOURCES, re.I) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


def eq_tex(texte):
    """Lit la première équation $\\mathrm{…}$ d'un texte : listes (coefficient, formule) à gauche et à droite."""
    m = re.search(r"\\mathrm\{([^$]*\\rightarrow[^$]*)\}\$", texte)
    g, d = m.group(1).split("\\rightarrow")

    def cote(t):
        out = []
        for terme in t.split("+"):
            terme = terme.replace("\\,", " ").strip()
            mm = re.match(r"(\d+)?\s*(.+)", terme)
            out.append((int(mm.group(1) or 1), mm.group(2).replace("_", "").replace("{", "").replace("}", "").strip()))
        return out
    return cote(g), cote(d)


def atomes(cote):
    c = Counter()
    for n, f in cote:
        for el, k in MF.formule(f).items():
            c[el] += n * k
    return c


def masse_molaire(f):
    return sum(MM[el] * k for el, k in MF.formule(f).items())


def texte(*ids):
    return "".join(Q[i]["explication"] + FIG[i + "_corrige"] for i in ids)


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:4]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[1], PP[2], PP[2], PP[2], PP[2], PP[3]],
     "épreuve : les quatre parties dans l'ordre")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 minutes, chalumeau en figure de contexte")
ROM = ("I", "II", "III", "IV")
V.ok(len(PP) == 4 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des quatre sections de contenu du cours")
V.ok("## V. Les erreurs à éviter" in COURS, "section V = récapitulatif des pièges, repris dans les erreurs fréquentes")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         and "::: resultat\n" in q["explication"] for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"x3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES and Q["x3"]["figure"] == "x3_enonce", "figure d'énoncé : x3 seulement")
V.ok("(figure" in Q["x3"]["enonce"] and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"], "contexte : renvoie au chalumeau, dessin sans vert")
V.ok("otGreen" not in FIG["x3_enonce"] and "mathrm" not in FIG["x3_enonce"], "x3 : figure d'énoncé sans vert et sans formule (la réponse)")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais (b2, x2), 2 faux (a2, c3)")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Rien n'est dévoilé avant d'être demandé")
V.ok("shade" not in FIG["x2_corrige"] + FIG["x1_corrige"],
     "x1, x2 : pas de modèle de l'acétylène (réponse de x3)")
V.ok(not re.search(r"(?<![\d.{,])25(?![\d.])", texte("x4", "x5", "x6")) and "17{,}6" not in texte("x4", "x5", "x6", "x7") and "21{,}2" not in texte("x5", "x6", "x7"),
     "épreuve : 25 molécules (x7) et 17,6 g (x8) n'apparaissent pas avant leur question")
V.ok("9{,}6" not in texte("c1") and "7{,}4" not in texte("c1", "c2", "c3"), "c1-c3 : ne donnent pas les réponses de c2, c4")

V.titre("Modèles dessinés")
for nom, geo in MF.GEO.items():
    V.ok(MF.dessinees(nom) == MF.formule(nom), f"modèle {nom} : boules = formule ({dict(MF.formule(nom))})")
for nom, (g, d, ag, ad) in MF.EQS.items():
    V.ok(ag == ad == atomes(g) == atomes(d), f"{nom} : équation dessinée, mêmes atomes des deux côtés ({dict(ag)})")
V.ok(MF.EQS["b1_corrige"][:2] == ([(1, "N2"), (2, "O2")], [(2, "NO2")]) and MF.EQS["b4_corrige"][:2] == eq_tex(Q["b4"]["enonce"])
     and MF.EQS["b5_corrige"][:2] == eq_tex(Q["b5"]["enonce"]) and MF.EQS["c1_corrige"][:2] == eq_tex(Q["c2"]["enonce"])
     and MF.EQS["c3_corrige"][:2] == eq_tex(Q["c3"]["enonce"]) and MF.EQS["c5_corrige"][:2] == eq_tex(Q["c5"]["enonce"])
     and MF.EQS["x6_corrige"][:2] == eq_tex(EXO["contexte"]), "équations dessinées = équations des énoncés")
dist = []
for nom, geo in MF.GEO.items():
    for i, (e1, x1, y1) in enumerate(geo):
        for e2, x2, y2 in geo[i + 1:]:
            d = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            dist.append((d / (MF.RAY[e1] + MF.RAY[e2]), nom))
V.ok(all(0.68 < r for r, _ in dist), f"modèles : atomes liés qui se recouvrent sans se confondre (rapport min {min(dist)[0]:.2f})")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("magnésium", "Mg", "C_4H_{10}", "butane", "H_2O_2", "NO_2", "N_2O_4", "C_2H_4", "C_3H_6O", "acétone", "Fe_2O_3", "SO_2", "soufre",
            "acétylène", "C_2H_2", "chalumeau", "plombier", "4{,}8", "9{,}6", "2{,}4", "1{,}6", "4{,}0", "2{,}0", "2{,}7", "7{,}4",
            "5{,}2", "16{,}0", "3{,}6", "17{,}6", "21{,}2", "25", "14"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Emma") and not absent("propane") and not absent("ammoniac"), "contrôle du balayage : « Emma », « propane », « ammoniac » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : atomes, molécules et formules")
V.ok(dans_cours("une lettre majuscule, parfois suivie d’une minuscule"), "cours : écriture des symboles")
V.cle(Q["a1"], [re.fullmatch(r"[A-Z][a-z]?", c) is not None for c in Q["a1"]["choix"]])
V.ok(dans_cours("Les atomes ne sont ni des boules ni colorés", "des couleurs conventionnelles"), "cours : couleurs conventionnelles")
V.vf(Q["a2"], False)
n3 = MF.formule("C4H10")
V.saisies(Q["a3"], Fr(sum(n3.values())))
V.ok("C_4H_{10}" in Q["a3"]["enonce"] and len(n3) == 2 and n3["C"] * n3["H"] == 40, "a3 : refusées 2 (sortes), 40 (produit), 4 (carbone)")
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    f = re.search(r"\\mathrm\{(.*)\}", g).group(1).replace("_", "")
    attendu = MF.formule(f)
    sym = {"hydrogène": "H", "oxygène": "O", "azote": "N", "carbone": "C"}
    lu = Counter({sym[nom]: int(n) for n, nom in re.findall(r"\$(\d+)\$ atomes? (?:d’|de )(\w+)", d)})
    V.ok(lu == attendu, f"a4 : {f} = {d}")
V.ok([m for m, _ in MF.A4] == [re.search(r"\\mathrm\{(.*)\}", g).group(1).replace("_", "") for g in Q["a4"]["gauche"]], "a4 : schéma dans l'ordre de l'énoncé")
ac = MF.formule("C3H6O")
V.cle(Q["a5"], [len(ac) == 3, sum(ac.values()) == 3, sum(ac.values()) == 10, ac["O"] == 6, ac["H"] == 2 * ac["C"]])

# ================================================================== quiz 2
V.titre("Quiz 2 : les atomes se conservent")
V.ok(dans_cours("**Les atomes ne disparaissent pas et n’apparaissent pas** : ils se conservent, en nature et en nombre."), "cours : conservation des atomes")
V.cle(Q["b1"], [c.startswith("Ils se réassemblent autrement") for c in Q["b1"]["choix"]])
b2 = atomes([(3, "CO2")])
V.vf(Q["b2"], b2 == Counter({"C": 3, "O": 6}))
g3, d3 = eq_tex(Q["b3"]["enonce"])
V.ok(atomes(g3) == atomes(d3), "b3 : 4 Fe + 3 O2 → 2 Fe2O3 ajustée (4 Fe, 6 O)")
V.saisies(Q["b3"], Fr(atomes(d3)["O"]))
g4, d4 = eq_tex(Q["b4"]["enonce"])
V.ok(atomes(g4) == atomes(d4) == Counter({"C": 2, "O": 4}), "b4 : 2 CO + O2 → 2 CO2 ajustée (2 C, 4 O)")
E4 = Q["b4"]["etapes"]
V.ok(E4[0].startswith("Compter les atomes de chaque molécule à gauche") and E4[1].startswith("Faire le total à gauche")
     and E4[2].startswith("Compter à droite") and E4[3].startswith("Comparer"), "b4 : gauche, total, droite, comparer (méthode du cours)")
V.ok(dans_cours("1. Compter les atomes de chaque sorte à gauche de la flèche", "2. Faire de même à droite."), "cours : méthode de vérification")
g5, d5 = eq_tex(Q["b5"]["enonce"])
ag5, ad5 = atomes(g5), atomes(d5)
V.cle(Q["b5"], [ag5 == ad5, ag5["O"] == 2, ag5["H"] == ad5["H"] == 4, sum(n for n, _ in g5) == 2 and sum(n for n, _ in d5) == 3,
                sum(n for n, _ in g5) == sum(n for n, _ in d5)])

# ================================================================== quiz 3
V.titre("Quiz 3 : pourquoi la masse se conserve")
V.ok(dans_cours("Chaque atome a une masse qui ne change pas. Puisque les atomes se conservent"), "cours : explication par les atomes")
V.cle(Q["c1"], [c.startswith("Parce que les atomes se conservent") for c in Q["c1"]["choix"]])
g2, d2 = eq_tex(Q["c2"]["enonce"])
V.ok(atomes(g2) == atomes(d2) and masse_molaire("S") == masse_molaire("O2") == 32 and masse_molaire("SO2") == 64,
     "c2 : S + O2 → SO2 ajustée ; masses égales de S et O2 (32 et 32 g/mol) : cohérent")
V.saisies(Q["c2"], Fr("4.8") + Fr("4.8"))
V.ok(Fr("4.8") * Fr("4.8") == Fr("23.04") and "23,04" in Q["c2"]["refusees"], "c2 : refusées 4,8, 0 et 23,04 (produit)")
g3c, d3c = eq_tex(Q["c3"]["enonce"])
V.ok(atomes(g3c) == atomes(d3c) and sum(n for n, _ in g3c) == 3 and sum(n for n, _ in d3c) == 2, "c3 : 2 C + O2 → 2 CO : 3 particules → 2, mêmes atomes")
V.vf(Q["c3"], atomes(g3c) != atomes(d3c))
mC, mO = Fr("2.0"), Fr("2.7")
V.ok(MF.MASSES == {"C": 2.0, "O": 2.7} and abs(float(mO / mC) - 16 / 12) < 0.02, "c4 : masses d'atomes réalistes (rapport O/C ≈ 16/12)")
V.cle(Q["c4"], [c.startswith(f"${MF.fr(float(mC + 2 * mO))}") for c in Q["c4"]["choix"]])
V.ok(mC + mO == Fr("4.7") and 2 * mC + 2 * mO == Fr("9.4") and 2 * mO == Fr("5.4"), "c4 : distracteurs 4,7 (un seul O), 9,4 (2 C), 5,4 (sans C)")
g5c, d5c = eq_tex(Q["c5"]["enonce"])
mg, o2 = Fr("2.4"), Fr("1.6")
V.ok(mg / MM["Mg"] == 2 * (o2 / masse_molaire("O2")) and (mg / MM["Mg"]) * masse_molaire("MgO") == mg + o2,
     "c5 : 2,4 g de Mg (0,1 mol) et 1,6 g de O2 (0,05 mol) → 4,0 g de MgO")
V.cle(Q["c5"], [False, atomes(g5c) == atomes(d5c) == Counter({"Mg": 2, "O": 2}), mg + o2 == Fr("4.0"), mg + o2 == mg, True])

# ================================================================== épreuve
V.titre("Épreuve : le chalumeau du plombier")
ge, de = eq_tex(EXO["contexte"])
V.ok(atomes(ge) == atomes(de) == Counter({"C": 4, "H": 4, "O": 10}), "équation du chalumeau ajustée : 4 C, 4 H, 10 O")
V.ok(all(eq_tex(Q[i]["enonce"]) == (ge, de) for i in ("x4", "x5", "x6")), "x4, x5, x6 : même équation que le contexte")
V.cle(Q["x1"], [c.startswith("Des atomes de carbone, d’hydrogène et d’oxygène") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], sum(MF.formule("C2H2").values()) == 4)
V.cle(Q["x3"], [c == f"Le modèle {MF.X3.index('C2H2') + 1}." for c in Q["x3"]["choix"]])
V.ok(sorted(MF.formule(m)["C"] for m in MF.X3) == [0, 2, 2, 2], "x3 : trois modèles à 2 C, un avec de l'oxygène")
V.saisies(Q["x4"], Fr(atomes(ge)["O"]))
V.cle(Q["x5"], [c.startswith("Oui") for c in Q["x5"]["choix"]])
V.ok(atomes([(4, "CO2")])["O"] == 8 and "$8$ à droite" in Q["x5"]["choix"][2], "x5 : distracteur 8 O à droite (eau oubliée)")
V.cle(Q["x6"], [sum(n for n, _ in ge) == 7 and sum(n for n, _ in de) == 6, sum(n for n, _ in ge) == sum(n for n, _ in de),
                atomes([(1, "C2H2"), (1, "O2")]) == atomes([(1, "CO2"), (1, "H2O")]), True, True])
o_par_c = Fr(dict((f, n) for n, f in ge)["O2"], dict((f, n) for n, f in ge)["C2H2"])
V.saisies(Q["x7"], 10 * o_par_c)
m_ac, m_o2, m_eau = Fr("5.2"), Fr("16.0"), Fr("3.6")
n_ac = m_ac / masse_molaire("C2H2")
V.ok(n_ac == Fr(1, 5) and m_o2 == n_ac * Fr(5, 2) * 32 and m_eau == n_ac * 18 and n_ac * 2 * 44 == m_ac + m_o2 - m_eau,
     "x8 : 0,2 mol d'acétylène, 0,5 mol de dioxygène → 17,6 g de CO2 et 3,6 g d'eau (masses molaires)")
V.saisies(Q["x8"], m_ac + m_o2 - m_eau)
V.ok(m_ac + m_o2 == Fr("21.2") and m_ac + m_o2 + m_eau == Fr("24.8") and m_o2 - m_eau == Fr("12.4"), "x8 : refusées 21,2, 24,8, 12,4")
V.fin()
