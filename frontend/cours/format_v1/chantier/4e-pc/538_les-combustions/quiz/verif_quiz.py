# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les combustions » (physique-chimie 4e, notion 538).

Chaque équation de l'énoncé est relue et recomptée sorte d'atome par sorte d'atome ; chaque masse est recalculée et
contrôlée par les masses molaires (H 1, C 12, O 16) : les données sont celles d'une vraie réaction. Structure,
parties, niveaux, vrai-faux, figures de contexte sans vert ni réponse, réponses non dévoilées avant leur question,
largeurs, données absentes du cours, des exercices et de la fiche, barres de masses à l'échelle.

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
COURS = (DOSSIER / "cours_540.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_540.txt", "exercices.txt", "fiche_478.txt")).replace(" ", " ")
MM = {"H": 1, "C": 12, "O": 16}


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


def formule(nom):
    c = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", nom):
        c[el] += int(n or 1)
    return c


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
        for el, k in formule(f).items():
            c[el] += n * k
    return c


def mm(f):
    return sum(MM[el] * k for el, k in formule(f).items())


def coef(cote, f):
    return dict((x, n) for n, x in cote)[f]


def texte(*ids):
    return "".join(Q[i]["explication"] + FIG[i + "_corrige"] for i in ids)


def num(x):
    """« 8,8 » tel qu'écrit dans les textes : 8{,}8."""
    return str(x).replace(".", "{,}")


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok(PP == ["Le triangle du feu", "La combustion du carbone", "La combustion du méthane", "Combustion complète ou incomplète",
            "Combustions, masse et climat"] and all(f"## {r}. {p}" in COURS for r, p in zip(("I", "II", "III", "IV", "V"), PP)),
     "parties = les cinq sections de contenu du cours (I à V), dans l'ordre")
V.ok("## VI. Les erreurs à éviter" in COURS, "la section VI récapitule les pièges, repris dans les erreurs fréquentes")
B = V.QUIZ["quiz"]
V.ok(B[0]["parties"] == PP[0:2] and B[1]["parties"] == PP[2:3] and B[2]["parties"] == PP[3:5], "découpage 5 parties : [0:2], [2:3], [3:5]")
NIV = {"Découverte": "D", "Entraînement": "E", "Approfondissement": "A"}
V.ok(["".join(NIV[q["niveau"]] for q in b["questions"]) for b in B[:3]] == ["DDEEA", "DEEEA", "DEEEA"], "niveaux : DDEEA, DEEEA, DEEEA")
V.ok("".join(NIV[q["niveau"]] for q in EXO["questions"]) == "DDEEEAAA" and EXO["duree"] == 25, "épreuve : 8 questions DDEEEAAA, 25 min")
rangs = [PP.index(q["partie"]) for q in EXO["questions"]]
V.ok(rangs == sorted(rangs) and set(rangs) == set(range(5)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({rangs})")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais (b3, c3), 2 faux (a2, x2)")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
    V.ok(re.search(r"^1\. \*\*.+\n2\. \*\*.+\n3\. \*\*.+\n\n::: resultat\n.+\n:::\n\n::: attention Erreur fréquente\n.+\n:::$",
                   q["explication"]) is not None, f"{q['id']} : correction 1-2-3, résultat, erreur fréquente")
    V.ok("(figure)" in q["explication"].split("\n")[0], f"{q['id']} : la première étape renvoie au schéma")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Rien n'est dévoilé avant d'être demandé")
V.ok("8{,}8" not in texte("a1", "a2", "a3"), "quiz 1 : 8,8 g (a4) absent des corrections précédentes")
V.ok("10{,}8" not in texte("b1", "b2", "b3"), "quiz 2 : 10,8 g (b4) absent des corrections précédentes")
V.ok(not re.search(r"(?<![\d.{,])20(?![\d.])", texte("x1", "x2", "x3", "x4")) and "3{,}3" not in texte("x1", "x2", "x3", "x4", "x5", "x6"),
     "épreuve : 20 molécules (x5) et 3,3 kg (x7) n'apparaissent pas avant leur question")
V.ok(not re.search(r"(?<![\d.{,])10(?![\d.])", texte("x1", "x2", "x3")), "épreuve : 10 atomes O (x4) absent de x1 à x3")
V.ok("otGreenDark" not in FIG["x_contexte"] and "propane" in FIG["x_contexte"], "contexte : sans vert, la bouteille de propane légendée")
V.ok("comburant" not in FIG["x_contexte"] and "combustible" not in FIG["x_contexte"], "contexte : ne nomme ni combustible ni comburant (x1, x2)")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px : {max(larg, key=larg.get)})")

V.titre("Données")
for mot in ("mégot", "débroussailler", "poubelle", "feuilles mortes", "brasero", "octane", "C_8H_{18}", "propane", "C_3H_8",
            "lampe à pétrole", "lampe à huile", "2{,}4", "6{,}4", "8{,}8", "4{,}8", "19{,}2", "13{,}2", "10{,}8", "24{,}0", "412{,}5",
            "409{,}7", "2{,}8", "10{,}6", "9{,}5", "1{,}1", "4{,}0", "1{,}8", "3{,}3", "5{,}1"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("méthane") and not absent("85{,}0") and not absent("bougie"), "contrôle du balayage : « méthane », « 85,0 », « bougie » sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : le triangle du feu et la combustion du carbone")
V.ok(dans_cours("un combustible (bois, charbon, gaz, cire, essence, papier…), un comburant (le dioxygène) et une source de chaleur"),
     "cours : les trois côtés du triangle du feu")
V.cle(Q["a1"], [c.startswith("Le dioxygène") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.ok(dans_cours("Il suffit de supprimer un des trois côtés du triangle", "priver le feu de dioxygène (couvercle, couverture anti-feu, sable)",
                "refroidir (arroser d’eau"), "cours : éteindre = supprimer un côté (combustible, dioxygène, chaleur)")
A3 = dict(zip(Q["a3"]["gauche"], Q["a3"]["droite"]))
V.ok(A3["Débroussailler autour d’une maison avant l’été"].startswith("On retire le combustible")
     and A3["Étouffer une poubelle en feu sous une couverture anti-feu"].startswith("On prive le feu de dioxygène")
     and A3["Arroser d’eau un tas de feuilles mortes qui brûle"].startswith("On refroidit")
     and A3["Ouvrir grand les fenêtres d’une pièce en feu"].startswith("On apporte du dioxygène"), "a3 : chaque geste et son côté du triangle")
mc, mo = Fr("2.4"), Fr("6.4")
V.ok(mc / MM["C"] == mo / mm("O2") == Fr(1, 5) and (mc / MM["C"]) * mm("CO2") == mc + mo,
     "a4 : 2,4 g de C (0,2 mol) + 6,4 g de O2 (0,2 mol) → 8,8 g de CO2 (C + O2 → CO2)")
V.saisies(Q["a4"], mc + mo)
V.ok(mo - mc == Fr("4.0") and {"2,4", "6,4", "4,0"} == set(Q["a4"]["refusees"]), "a4 : refusées 2,4, 6,4 (un seul réactif), 4,0 (différence)")
ga5, da5 = eq_tex(Q["a5"]["choix"][4])
V.ok(dans_cours("presque uniquement du carbone", "Le trouble de l’eau de chaux montre qu’il s’est formé du **dioxyde de carbone**"),
     "cours : charbon de bois = carbone ; eau de chaux = dioxyde de carbone")
V.cle(Q["a5"], [True, True, False, formule("C")["H"] > 0, atomes(ga5)["O"] == atomes(da5)["O"] == 2])

# ================================================================== quiz 2
V.titre("Quiz 2 : la combustion du méthane")
V.ok(dans_cours("méthane $+$ dioxygène $\\rightarrow$ dioxyde de carbone $+$ eau."), "cours : bilan de la combustion du méthane")
V.cle(Q["b1"], [c == "Du dioxyde de carbone et de l’eau." for c in Q["b1"]["choix"]])
E2 = Q["b2"]["etapes"]
V.ok(E2[0].startswith("Tenir un verre froid") and "sulfate de cuivre" in E2[1] and "eau de chaux" in E2[2] and E2[3].startswith("Écrire le bilan"),
     "b2 : verre froid, sulfate de cuivre, eau de chaux, bilan (méthode du cours)")
V.ok(dans_cours("1. Tenir un verre froid et sec retourné au-dessus de la flamme", "2. Verser de l’eau de chaux", "3. Écrire le bilan"),
     "cours : méthode « Identifier les produits d’une combustion »")
g3, d3 = eq_tex(Q["b3"]["enonce"])
V.ok(atomes(g3) == atomes(d3) == Counter({"C": 1, "H": 4, "O": 4}), "b3 : CH4 + 2 O2 → CO2 + 2 H2O ajustée")
V.vf(Q["b3"], 3 * coef(g3, "O2") == 6)
V.ok("$3\\,\\mathrm{CH_4}$" in FIG["b3_corrige"] and FIG["b3_corrige"].count("ball color=black!75") == 3
     and FIG["b3_corrige"].count("ball color=red!75!black") == 12, "b3 : schéma de 3 molécules de méthane et 6 de dioxygène (boules recomptées)")
mch4, mo2, mco2 = Fr("4.8"), Fr("19.2"), Fr("13.2")
n = mch4 / mm("CH4")
V.ok(n == Fr(3, 10) and mo2 == 2 * n * mm("O2") and mco2 == n * mm("CO2") and 2 * n * mm("H2O") == mch4 + mo2 - mco2,
     "b4 : 0,3 mol de méthane, 0,6 mol de dioxygène → 13,2 g de CO2 et 10,8 g d'eau (masses molaires)")
V.saisies(Q["b4"], mch4 + mo2 - mco2)
V.ok(mch4 + mo2 == Fr("24.0") and mo2 - mco2 == Fr("6.0") and mco2 - mch4 == Fr("8.4"), "b4 : refusées 24,0, 6,0, 8,4")
g5, d5 = eq_tex(Q["b5"]["enonce"])
V.ok(atomes(g5) == atomes(d5) == Counter({"C": 16, "H": 36, "O": 50}), "b5 : 2 C8H18 + 25 O2 → 16 CO2 + 18 H2O ajustée (16 C, 36 H, 50 O)")
V.cle(Q["b5"], [formule("O2")["C"] == 0, set(formule("O2")) == {"O"}, formule("O2")["H"] > 0, atomes(g5)["H"] == atomes(d5)["H"] == 36,
                formule("C8H18")["O"] > 0])

# ================================================================== quiz 3
V.titre("Quiz 3 : combustion incomplète, masse et climat")
V.ok(dans_cours("Quand le dioxygène manque, la combustion est **incomplète** : la flamme est jaune, elle fume et dépose de la **suie** (du carbone)"),
     "cours : signes de la combustion incomplète")
V.cle(Q["c1"], [c.startswith("Le dioxygène manque") for c in Q["c1"]["choix"]])
E5 = Q["c2"]["etapes"]
V.ok(E5[0].startswith("Ouvrir") and E5[1].startswith("Arrêter") and E5[2].startswith("Sortir") and E5[3].startswith("Appeler"),
     "c2 : aérer, arrêter les appareils, sortir, appeler (consignes officielles)")
V.ok(dans_cours("ouvrir, sortir et appeler le $18$ ou le $112$"), "cours : ouvrir, sortir, appeler le 18 ou le 112")
mav, map_ = Fr("412.5"), Fr("409.7")
V.ok(mav - map_ == Fr("2.8") and "2{,}8" in Q["c3"]["enonce"], "c3 : 412,5 − 409,7 = 2,8 g d'huile brûlée")
V.vf(Q["c3"], True)
V.ok(dans_cours("masse de cire brûlée $+$ masse de dioxygène consommé $=$ masse de dioxyde de carbone $+$ masse d’eau"),
     "cours : masse des produits = combustible + dioxygène")
V.ok(dans_cours("Le sol, chauffé par la lumière du Soleil, émet un rayonnement infrarouge ; ces gaz en renvoient une partie vers le sol"),
     "cours : effet de serre")
V.cle(Q["c4"], [c.startswith("Il renvoie vers le sol") for c in Q["c4"]["choix"]])
V.ok("snake" in FIG["c4_corrige"] and FIG["c4_corrige"].count("decorate") == 3 and "otGreenDark,line width=1.4pt,decorate" in FIG["c4_corrige"],
     "c4 : trois flèches infrarouges (montée, renvoyée vers le sol en vert, vers l'espace)")
g5c, d5c = eq_tex(Q["c5"]["enonce"])
V.ok(atomes(g5c) == atomes(d5c) == Counter({"C": 6, "H": 16, "O": 14}), "c5 : 2 C3H8 + 7 O2 → 6 CO + 8 H2O ajustée (6 C, 16 H, 14 O)")
V.ok(coef(g5c, "O2") < 2 * 5, "c5 : moins de dioxygène que pour la combustion complète (7 contre 10 pour 2 propanes)")
V.cle(Q["c5"], [formule("CO")["O"] == 2, atomes(g5c)["O"] == atomes(d5c)["O"] == 14, True, False, True])
V.ok(all(t in FIG["c5_corrige"] for t in ("$2 \\times 3 = 6$", "$8 \\times 2 = 16$", "$7 \\times 2 = 14$", "$6 + 8 = 14$")),
     "c5 : tableau de décompte = équation")

# ================================================================== épreuve
V.titre("Épreuve : le barbecue à gaz")
ge, de = eq_tex(EXO["contexte"])
V.ok(atomes(ge) == atomes(de) == Counter({"C": 3, "H": 8, "O": 10}), "équation du propane ajustée : 3 C, 8 H, 10 O")
V.cle(Q["x1"], [c == "Le propane." for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
V.cle(Q["x3"], [c.startswith("On verse de l’eau de chaux") for c in Q["x3"]["choix"]])
V.saisies(Q["x4"], Fr(atomes(de)["O"]))
V.ok(sum(n for n, _ in de) == 7 and coef(ge, "O2") == 5 and coef(de, "CO2") * 2 == 6, "x4 : refusées 7 (coefficients), 5, 6 (dioxyde de carbone seul)")
V.cle(Q["x5"], [c.startswith(f"${4 * coef(ge, 'O2')}$") for c in Q["x5"]["choix"]])
V.ok(4 + coef(ge, "O2") == 9 and 4 * coef(ge, "O2") * 2 == 40, "x5 : distracteurs 9 (somme), 40 (atomes), 5 (sans proportion)")
X6 = dict(zip(Q["x6"]["gauche"], Q["x6"]["droite"]))
V.ok(X6["La flamme devient jaune et fume."].startswith("Le dioxygène manque") and X6["Un dépôt noir couvre la grille."].startswith("C’est de la suie")
     and X6["Un gaz incolore et inodore se forme aussi."].startswith("C’est du monoxyde") and "complète" in X6["Après nettoyage, la flamme redevient bleue."],
     "x6 : chaque observation et son explication")
mav, map_, mo2e, meau = Fr("10.6"), Fr("9.5"), Fr("4.0"), Fr("1.8")
mp = mav - map_
np_ = mp * 1000 / mm("C3H8")
V.ok(mp == Fr("1.1") and np_ == 25 and mo2e * 1000 == 5 * np_ * mm("O2") and meau * 1000 == 4 * np_ * mm("H2O")
     and 3 * np_ * mm("CO2") == (mp + mo2e - meau) * 1000, "x7 : 25 mol de propane, 125 mol de dioxygène → 3,3 kg de CO2 et 1,8 kg d'eau")
V.saisies(Q["x7"], mp + mo2e - meau)
V.ok(mp + mo2e == Fr("5.1") and mo2e - meau == Fr("2.2"), "x7 : refusées 5,1 (tous les produits), 2,2, 1,1 (propane)")
V.cle(Q["x8"], [mp + mo2e - meau > mp, False, True, False, True])
mb = MF.MASSES_BARRES
V.ok({k: v[0] for k, v in mb.items()} == {"propane": 1.1, "dioxygène": 4.0, "dioxyde de carbone": 3.3, "eau": 1.8}
     and all(abs(v[1] - v[0] * MF.K) < 1e-9 for v in mb.values()), "x8 : barres des masses à l'échelle (1,05 cm par kg)")
V.ok(abs((mb["propane"][1] + mb["dioxygène"][1]) - (mb["dioxyde de carbone"][1] + mb["eau"][1])) < 1e-9, "x8 : les deux barres ont la même longueur")
V.fin()
