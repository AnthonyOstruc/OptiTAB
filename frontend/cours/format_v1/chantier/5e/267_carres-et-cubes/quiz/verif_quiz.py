# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Carrés et cubes » (5e, notion 267).

Carrés, cubes, encadrements entre deux carrés parfaits, priorités, valeurs d'expressions, aires, volumes et
conversions recalculés en fractions exactes ; toutes les égalités et inégalités chiffrées des corrigés, des étapes,
des choix justes et des figures recalculées ; valeurs des figures relues (VALEURS) ; appariement unique ; données
absentes du cours, des exercices et de la fiche ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"), ("{,}", "."),
                   (BS + ",", ""), (BS + "neq", "!="), (BS + "ldots", ""), ("^", "**")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formule(s_):
    return re.search(r"\$([^$]+)\$", s_).group(1)


def nombre(s_):
    return val(formule(s_))


def relation(tex):
    """« a < b = c » : True si chaque relation de la chaîne est juste."""
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda x, y: x == y, "<": lambda x, y: x < y, ">": lambda x, y: x > y, "!=": lambda x, y: x != y}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def carre_parfait(n):
    return n >= 0 and isqrt(n) ** 2 == n


def chiffrees(texte):
    """Formules chiffrées qui contiennent une relation (les formules avec une lettre sont écartées)."""
    for m_ in re.findall(r"\$([^$]+)\$", texte):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|fraction|calcul)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_262.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_182.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P4[0:2], P4[2:4]],
     "5e : 2 quiz de cours (2 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
ordre_p = [P4.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(4)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les quatre parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    """Une donnée « $90$ » (nombre seul) se cherche avec ses dollars, pour ne pas la trouver dans « 900 »."""
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = [r"0{,}9^2", r"13^2", r"0{,}64", "$90$", "$196$", "$150$", r"1{,}1^2", r"(4 \times 5)^2", r"4 + 5^2", r"4^2 \times 5",
           r"(3 + 5)^2", r"4x^2 - 3", "aquarium", "caisse", "Mehdi", "coffre", "tapis", r"$1{,}69$", r"8^3 - 2 \times 4^3",
           r"x^3 = 3x^2", "chambre"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"0{,}7^2", r"7^3", r"(1 + 2)^2", r"x^3 = 4x", r"2x^2 + 3", r"(3x)^2 - 7", r"0{,}49", "terrasse", "cadenas"]
V.ok(all(dans(d, tout) for d in deja), "exemples et contextes des sources relevés")
V.ok(not [d for d in deja if dans(d, enonces)],
     "aucun n'est repris (0,7², 7³, (1 + 2)², x³ = 4x, 2x² + 3, (3x)² − 7, 0,49, terrasse, cadenas)")

# --- toutes les égalités et inégalités chiffrées des corrigés, des étapes, des choix justes et des figures
V.titre("Égalités et inégalités des corrigés et des figures")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes)):
        nb += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 60, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 30, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : carrés, cubes et nombres à connaître")
q = Q["a1"]
a1 = FM.VALEURS["a1"]
V.cle(q, [nombre(c_) == a1 ** 2 for c_ in q["choix"]])
V.ok(a1 == Fr(9, 10) and len({nombre(c_) for c_ in q["choix"]}) == 4 and 2 * a1 in [nombre(c_) for c_ in q["choix"]],
     "a1 : 0,9² = 0,81 ; leurres 1,8 (double), 8,1 et 0,18 (virgule mal placée)")
a, b = FM.VALEURS["a2"]
V.vf(Q["a2"], (a + b) ** 2 == 169)
V.ok((a, b) == (10, 3) and a * a + 2 * a * b + b * b == 169 and 13 * 2 == 26, "a2 : 13² = 100 + 30 + 30 + 9 = 169 (figure)")
q = Q["a3"]
a3 = FM.VALEURS["a3"]
V.saisies(q, sp.Rational(a3.numerator, a3.denominator))
V.ok(a3 == Fr(4, 5) and a3 ** 2 == Fr(64, 100) and Fr(64, 100) / 2 == Fr(32, 100) and Fr(8, 100) ** 2 != Fr(64, 100) and 8 ** 2 != Fr(64, 100),
     "a3 : 0,8² = 0,64 ; refusées 0,32 (moitié), 8 et 0,08 (virgule mal placée)")
q = Q["a4"]
n4, bas, haut = FM.VALEURS["a4"]
V.ok(len(q["etapes"]) == 4 and all(relation(formule(e_)) for e_ in q["etapes"][:3]), "a4 : les trois étapes chiffrées sont justes")
V.ok((n4, bas, haut) == (90, 81, 100) and isqrt(bas) ** 2 == bas and (isqrt(bas) + 1) ** 2 == haut and bas < n4 < haut
     and not carre_parfait(n4), "a4 : 9² = 81 < 90 < 100 = 10², 90 n'est pas un carré parfait")
q = Q["a5"]
juste5 = [carre_parfait(196), Fr("0.1") ** 3 == Fr("0.001"), carre_parfait(8), carre_parfait(150), Fr("1.1") ** 2 == Fr("1.21")]
V.ok([int(x_) for x_ in re.findall(r"\$(\d+)\$", " ".join(q["choix"]))] == [196, 8, 150], "a5 : les nombres testés sont 196, 8 et 150")
V.cle(q, juste5)
V.ok(FM.VALEURS["a5"] == juste5 and 2 ** 3 == 8, "a5 : le tableau de la figure donne la même réponse ; 8 = 2³ est un cube")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer, aires et volumes")
q = Q["b1"]
B1 = FM.VALEURS["b1"]
G = [val(formule(g_)) for g_ in q["gauche"]]
D = [nombre(d_) for d_ in q["droite"]]
V.ok([formule(g_) for g_ in q["gauche"]] == [e_ for e_, m_, r_ in B1] and [r_ for e_, m_, r_ in B1] == G
     and all(val(m_) == r_ for e_, m_, r_ in B1), "b1 : le tableau de la figure reprend les quatre expressions et leurs valeurs")
V.ok(G == D and len(set(D)) == 4 and sum(all(D[p_[i]] == G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1,
     "b1 : 100, 400, 80, 29, un seul appariement possible")
a, b = FM.VALEURS["b2"]
V.vf(Q["b2"], (a + b) ** 2 == a ** 2 + b ** 2)
V.ok((a + b) ** 2 - (a ** 2 + b ** 2) == 2 * a * b == 30, "b2 : il manque les deux rectangles de 15")
q = Q["b3"]
k, x, m = FM.VALEURS["b3"]
V.saisies(q, sp.Integer(k * x ** 2 - m))
V.ok((k, x, m) == (4, 6, 3) and k * x ** 2 - m == 141 and (k * x) ** 2 - m == 573 and k * 2 * x - m == 45 and k * x - m == 21,
     "b3 : 141 ; refusées 573 ((4 × 6)² − 3), 45 (6² lu 6 × 2), 21 (carré oublié)")
q = Q["b4"]
c4 = FM.VALEURS["b4"]
V.cle(q, [nombre(c_) == c4 ** 3 for c_ in q["choix"]])
V.ok(c4 == 9 and c4 ** 3 == 729 and 3 * c4 == 27 and c4 ** 2 == 81, "b4 : 9³ = 729 dm³ = 729 L ; leurres 27, 81, 729 000")
V.ok("otGreen" not in FIG["b4_enonce"] and "729" not in FIG["b4_enonce"], "b4 : la figure de l'énoncé ne donne pas la réponse")
q = Q["b5"]
c5 = FM.VALEURS["b5"]
dm = Fr(c5, 10)
V.cle(q, [c5 ** 3 == 64000, dm ** 3 == 640, dm ** 2 == 16, (2 * c5) ** 3 == 2 * c5 ** 3, dm ** 3 == 64])
V.ok(c5 == 40 and Fr(c5 ** 3, 1000) == 64 and (2 * dm) ** 3 == 8 * dm ** 3 == 512,
     "b5 : 64 000 cm³ = 64 dm³ = 64 L ; face 16 dm² ; arête doublée → volume × 8")
V.ok("otGreen" not in FIG["b5_enonce"] and "64" not in FIG["b5_enonce"], "b5 : la figure de l'énoncé ne donne pas la réponse")

# ================================================================ épreuve
V.titre("Épreuve : la chambre de Mehdi")
tap, cof, ch, boi = FM.VALEURS["tapis"], FM.VALEURS["coffre"], FM.VALEURS["chambre"], FM.VALEURS["boite"]
V.ok((tap, cof, ch, boi) == (Fr(13, 10), 8, 12, 4), "contexte : tapis de 1,3 m, coffre de 8 dm, chambre de 12 m², boîtes de 4 dm")
q = EQ["x1"]
V.cle(q, [nombre(c_) == cof ** 3 for c_ in q["choix"]])
V.ok(cof ** 3 == 512 and len({nombre(c_) for c_ in q["choix"]}) == 4, "x1 : 8³ = 512 cubes ; leurres 8 × 3, 3⁸, 8²")
V.vf(EQ["x2"], tap ** 2 == Fr("1.69"))
q = EQ["x3"]


def cle_x3(c_):
    n_ = [int(v_) for v_ in re.findall(r"\$(\d+)\$", c_)]
    return n_[0] ** 2 < ch < n_[1] ** 2 if c_.startswith("Entre") else n_[0] ** 2 == ch


V.cle(q, [cle_x3(c_) for c_ in q["choix"]])
V.ok(not carre_parfait(ch) and 3 ** 2 < ch < 4 ** 2 and Fr("3.5") ** 2 > ch and ch / 2 == 6,
     "x3 : 9 < 12 < 16, côté entre 3 m et 4 m, un peu moins de 3,5 m ; leurre 6 m (moitié)")
q = EQ["x4"]
V.saisies(q, sp.Integer(cof ** 3 - 2 * boi ** 3))
V.ok(cof ** 3 - 2 * boi ** 3 == 384 and 8 * 3 - 2 * 4 * 3 == 0 and cof ** 3 - 2 * boi ** 2 == 480 and (cof ** 3 - 2) * boi ** 3 == 32640,
     "x4 : 512 − 128 = 384 dm³ ; refusées 0 (exposant multiplié), 480 (carré des boîtes), 32 640 (priorités)")
X5 = FM.VALEURS["x5"]
V.vf(EQ["x5"], all(x_ ** 3 == 3 * x_ ** 2 for x_ in X5))
V.ok(X5 == [3, 1, 2] and 3 ** 3 == 3 * 3 ** 2 and 1 ** 3 != 3 * 1 ** 2, "x5 : vraie pour 3, contre-exemple 1 (figure : 3, 1, 2)")
q = EQ["x6"]
V.cle(q, [cof ** 3 == 512, (10 * cof) ** 3 == 512000, cof ** 2 == 64, cof ** 3 == 24, cof ** 2 * 100 == 640])
V.ok(cof * 3 == 24 and cof ** 2 * 100 == 6400 and cof ** 2 * 10 == 640, "x6 : leurres 24 (8 × 3) et 640 cm² (dm² multipliés par 10)")
q = EQ["x7"]
t7 = (2 * tap) ** 2
V.saisies(q, sp.Rational(t7.numerator, t7.denominator))
V.ok(t7 == Fr("6.76") == 4 * tap ** 2 and 2 * tap ** 2 == Fr("3.38") and 2 * tap == Fr("2.6") and 4 * tap == Fr("5.2"),
     "x7 : 2,6² = 6,76 = 4 × 1,69 ; refusées 3,38 (aire doublée), 2,6 (côté), 5,2 (périmètre)")
q = EQ["x8"]
V.cle(q, [nombre(c_) == Fr(cof ** 3, boi ** 3) for c_ in q["choix"]])
V.ok(Fr(cof ** 3, boi ** 3) == 8 == (cof // boi) ** 3 and cof ** 3 - boi ** 3 == 448 and cof // boi == 2 and cof - boi == 4,
     "x8 : 512 ÷ 64 = 8 = 2³ ; leurres 2 (arête), 4, 448 (différence)")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte", "b4_enonce", "b5_enonce"]),
     f"{len(FIG)} figures : un corrigé par question, deux figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == {"b4_enonce", "b5_enonce"}, "figures d'énoncé : b4 et b5")
V.ok("otGreen" not in FIG["x_contexte"] and "^" not in FIG["x_contexte"], "contexte : pas de vert, aucun calcul")
attendus = {"a1_corrige": [r"0{,}9^2 = 0{,}81"], "a2_corrige": [r"$= 169$", r"$= 100 + 30 + 30 + 9$"], "a3_corrige": [r"0{,}8^2 = 0{,}64"],
            "a4_corrige": [r"9^2 = 81 < 90 < 100 = 10^2"], "a5_corrige": [r"14 \times 14 = 196", r"1{,}1 \times 1{,}1 = 1{,}21"],
            "b1_corrige": ["$100$", "$400$", "$80$", "$29$"], "b2_corrige": [r"8^2 = 64", r"9 + 25 = 34"], "b3_corrige": ["144 - 3 = 141"],
            "b4_corrige": [r"9^3 = 729"], "b5_corrige": [r"64\,000"], "x1_corrige": [r"8 \times 8 \times 8 = 8^3"],
            "x2_corrige": [r"= 1{,}69"], "x3_corrige": [r"3^2 = 9 < 12 < 16 = 4^2"], "x4_corrige": ["512 - 128 = 384"],
            "x5_corrige": ["$x = 1$"], "x6_corrige": [r"512\,000", r"8^2 = 64"], "x7_corrige": [r"2{,}6^2 = 6{,}76"],
            "x8_corrige": [r"512 \div 64 = 8", r"2 \times 2 \times 2 = 8"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
