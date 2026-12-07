# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fractions, quotients et comparaisons » (5e, notion 265).

Fractions lues, quotients, fractions égales, comparaisons, rangements, abscisses et fractions de quantités recalculés
en fractions exactes ; toutes les égalités et inégalités chiffrées des corrigés et des étapes recalculées ; valeurs des
figures relues (VALEURS) ; appariement unique ; données absentes du cours, des exercices et de la fiche ; jamais
« brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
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
                   (BS + ",", ""), (BS + "neq", "!="), (BS + "ldots", "")):
        s_ = s_.replace(a_, b_)
    while re.search(r"\\[dt]?frac", s_):
        s_ = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s_)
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
                     r"expression|phrase|valeur|fraction)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_260.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_180.txt").read_text(encoding="utf-8")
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

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [r"$\dfrac{5}{7}$", r"$6 \times \dfrac{5}{6} = 5$", r"$11 \times x = 6$", r"$\dfrac{5}{12} = \dfrac{\ldots}{60}$",
           r"$\dfrac{14}{18}$", r"$\dfrac{35}{45}$", r"$\dfrac{49}{81}$", r"$\dfrac{70}{90}$", r"$\dfrac{3}{4}$ de $28$",
           r"$\dfrac{2}{9}$ de $45$", r"$\dfrac{5}{6}$ de $42$", r"$\dfrac{4}{7}$ de $49$", r"$\dfrac{1}{9} > \dfrac{1}{5}$",
           r"$\dfrac{11}{16}$", "adhérents", "judo", "potager", "Zoé", "tomates", "piquet", "tuteur", r"$\dfrac{6}{24}$",
           r"$\dfrac{9}{24}$", r"$\dfrac{10}{25}$", r"$\dfrac{1}{12}$", r"$\dfrac{14}{3}$", r"$\dfrac{8}{3}$", r"$\dfrac{13}{3}$",
           r"$96$ m²", r"$60$ kg", r"$\dfrac{5}{12}$ à ses voisins"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace(BS + ",", "").replace("’", "'").replace("$", "")  # noqa: E731
                        .replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac"))
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"$9 \times x = 2$", r"$\dfrac{7}{3}$", r"$\dfrac{5}{3}$", r"$\dfrac{4}{9}$", r"$\dfrac{36}{48}$", r"$\dfrac{11}{4}$",
        r"$\dfrac{13}{6}$"]
V.ok(all(nrm(d).lower() in nrm(tout).lower() for d in deja[:-1]),
     "exemples des sources relevés (9 × x = 2, 7/3, 5/3, 4/9, 36/48, 11/4)")
V.ok(not [d for d in deja[:-1] if nrm(d).lower() in nrm(enonces).lower()], "aucun de ces exemples n'est repris dans les énoncés")
V.ok(nrm(deja[-1]) in nrm(tout) and nrm(deja[-1]) not in nrm(enonces),
     "13/6 (comparé à 11/6 dans un exercice) : réponse de b3 seulement, jamais écrit dans un énoncé")

# --- toutes les égalités et inégalités chiffrées des corrigés, des étapes et des choix justes
V.titre("Égalités et inégalités des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in re.findall(r"\$([^$]+)\$", " ".join(textes)):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and m_.strip() not in ("=", "<", ">") and not re.search(r"[a-zA-Z]", nu):
            nb += 1
            if not relation(m_):
                fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 40, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : fraction, quotient, fractions égales")
q = Q["a1"]
n1, d1 = FM.VALEURS["a1"]
V.cle(q, [nombre(c_) == Fr(n1, d1) for c_ in q["choix"]])
V.ok((n1, d1) == (5, 7) and len({nombre(c_) for c_ in q["choix"]}) == 4, "a1 : 5 parts coloriées sur 7 (figure) ; quatre choix distincts")
V.ok(nombre(q["choix"][3]) == Fr(n1, n1 + d1), "a1 : le leurre 5/12 additionne parts coloriées et total")
V.vf(Q["a2"], 6 * Fr(5, 6) == 5)
q = Q["a3"]
V.saisies(q, sp.Rational(6, 11))
V.ok(FM.VALEURS["a3"] == Fr(6, 11) and 11 * Fr(6, 11) == 6 and Fr(12, 22) == Fr(6, 11) and Fr(11, 6) != Fr(6, 11),
     "a3 : x = 6/11 (12/22 acceptée) ; refusées 11/6, 66, 5, 0,55 (valeur approchée)")
q = Q["a4"]
V.ok(len(q["etapes"]) == 4 and all(relation(formule(e_)) for e_ in q["etapes"]),
     "a4 : les quatre étapes sont justes (12 × 5 = 60, 5 × 5 = 25, 5/12 = 25/60, retour à 5/12)")
V.ok(Fr(5, 12) == Fr(25, 60) and 60 // 12 == 5, "a4 : 5/12 = 25/60")
q = Q["a5"]
V.cle(q, [nombre(c_) == Fr(7, 9) for c_ in q["choix"]])
V.ok(FM.VALEURS["a5"] == [tuple(int(x_) for x_ in re.findall(r"\d+", c_)) for c_ in q["choix"]],
     "a5 : le tableau reprend les cinq fractions proposées")
V.ok(Fr(8, 10) != Fr(7, 9) and Fr(49, 81) != Fr(7, 9), "a5 : 8/10 (on a ajouté 1) et 49/81 (multiplicateurs différents) ne sont pas égales à 7/9")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer, placer, prendre une fraction")
q = Q["b1"]
B1 = FM.VALEURS["b1"]
G = [Fr(a_, b_) * n_ for a_, b_, n_ in B1]
D = [nombre(d_) for d_ in q["droite"]]
V.ok([tuple(int(x_) for x_ in re.findall(r"\d+", g_)) for g_ in q["gauche"]] == B1, "b1 : le tableau reprend les quatre calculs")
V.ok(all(n_ % b_ == 0 for _, b_, n_ in B1), "b1 : chaque quantité se partage exactement")
V.ok(G == D and len(set(D)) == 4 and sum(all(D[p_[i]] == G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1,
     f"b1 : résultats {[int(g_) for g_ in G]}, un seul appariement possible")
V.vf(Q["b2"], Fr(1, 9) > Fr(1, 5))
q = Q["b3"]
V.saisies(q, sp.Rational(13, 6))
V.ok(FM.VALEURS["b3"] == Fr(13, 6) and Fr(26, 12) == Fr(13, 6), "b3 : M(13/6) sur la droite graduée en sixièmes ; 26/12 acceptée")
V.ok(Fr(14, 6) != Fr(13, 6) and Fr(12, 6) == 2, "b3 : refusées 13, 6/13, 14/6 (traits comptés), 12/6 (= 2, un intervalle oublié)")
q = Q["b4"]
V.cle(q, [Fr(5, 8) < nombre(c_) < Fr(3, 4) for c_ in q["choix"]])
V.ok(Fr(5, 8) == Fr(10, 16) and Fr(3, 4) == Fr(12, 16), "b4 : 5/8 = 10/16 et 3/4 = 12/16")
q = Q["b5"]
n5, fj, fn = FM.VALEURS["b5"]
j5, na5 = n5 * fj, n5 * fn
t5 = n5 - j5 - na5
V.ok((n5, j5, na5, t5) == (45, 18, 15, 12), "b5 : 45 adhérents : judo 18, natation 15, tennis 12")
V.cle(q, [na5 == 9, j5 == 18, t5 == 12, j5 > Fr(n5, 2), j5 > na5])

# ================================================================ épreuve
V.titre("Épreuve : le potager de Zoé")
PT = FM.VALEURS["potager"]
tot = sum(PT.values())
V.ok(PT == {"tomates": 9, "salades": 6, "fraises": 4, "herbes": 2, "allée": 3} and tot == 24 == 6 * 4,
     "potager de 6 × 4 = 24 carrés : tomates 9, salades 6, fraises 4, herbes 2, allée 3")
cases = [c_ for _, cs in FM.ZONES.values() for c_ in cs]
V.ok(len(cases) == len(set(cases)) == 24 and set(cases) == {(c_, r_) for c_ in range(6) for r_ in range(4)},
     "les cinq zones pavent le rectangle sans chevauchement")
q = EQ["x1"]
V.cle(q, [nombre(c_) == Fr(PT["salades"], tot) and formule(c_) == r"\dfrac{6}{24}" for c_ in q["choix"]])
V.ok(tot - PT["salades"] == 18 and Fr(1, 6) != Fr(6, 24), "x1 : leurres 6/18 (dénominateur sans les salades), 24/6, 1/6")
V.vf(EQ["x2"], Fr(PT["tomates"], tot) == Fr(10, 25))
V.ok(Fr(9, 24) == Fr(3, 8) and Fr(10, 25) == Fr(2, 5), "x2 : 9/24 = 3/8 et 10/25 = 2/5")
V.vf(EQ["x3"], Fr(PT["fraises"], tot) > Fr(PT["allée"], tot))
V.ok(Fr(PT["fraises"], tot) == Fr(1, 6) and Fr(PT["allée"], tot) == Fr(1, 8), "x3 : fraises 4/24 = 1/6, allée 3/24 = 1/8")
q = EQ["x4"]
X4 = FM.VALEURS["x4"]
V.ok([f_ for _, f_ in X4] == [Fr(PT[k_], tot) for k_, _ in X4], "x4 : fractions des cultures lues sur le potager")
V.cle(q, [[nombre("$" + m_ + "$") for m_ in py(formule(c_)).split("<")] == sorted(f_ for _, f_ in X4)
          and relation(formule(c_)) for c_ in q["choix"]])
q = EQ["x5"]
V.ok(FM.VALEURS["x5"] == Fr(14, 3) and 4 < Fr(14, 3) < 5, "x5 : 14/3 entre 4 et 5")
V.cle(q, [[int(x_) for x_ in re.findall(r"\d+", c_)] == [4, 5] for c_ in q["choix"]])
q = EQ["x6"]
A = FM.VALEURS["allee"]
V.ok(A == {"R": Fr(1, 3), "S": Fr(8, 3), "T": Fr(13, 3)}, "x6 : R(1/3), S(8/3), T(13/3) sur la figure")
V.cle(q, [A["S"] == Fr(8, 3), A["R"] == 1, A["T"] == Fr(13, 3), (A["T"] - A["R"]) * 3 == 12, A["S"] < Fr(14, 3) < A["T"]])
V.ok("$R$" in FIG["x_allee"] and "otGreen" not in FIG["x_allee"] and "frac" not in FIG["x_allee"],
     "x6 : la figure de l'énoncé ne donne ni abscisse ni vert")
q = EQ["x7"]
V.saisies(q, sp.Integer(96) * sp.Rational(3, 8))
V.ok(Fr(PT["tomates"], tot) == Fr(3, 8) and 96 // 8 == 12 and 96 // 3 == 32 and 96 * 8 // 3 == 256,
     "x7 : 36 m² ; refusées 12 (une part), 32 (÷ 3), 256 (× 8 ÷ 3)")
q = EQ["x8"]
n8, fd, fv = FM.VALEURS["x8"]
reste = n8 - n8 * fd - n8 * fv
V.cle(q, [nombre(c_) == reste for c_ in q["choix"]])
V.ok((n8, n8 * fd, n8 * fv, reste) == (60, 25, 20, 15) and n8 - n8 * fd == 35 and n8 - n8 * fv == 40 and n8 / 12 == 5,
     "x8 : reste 15 kg ; leurres 35 (vente oubliée), 40 (don oublié), 5 (une part de 12)")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte", "a1_enonce", "b3_enonce", "x_allee"]),
     f"{len(FIG)} figures : un corrigé par question, trois figures d'énoncé et le contexte")
enonce_fig = {q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")}
V.ok(enonce_fig == {"a1_enonce", "b3_enonce", "x_allee"}, "figures d'énoncé : a1, b3, x6")
V.ok(not [n_ for n_ in list(enonce_fig) + ["x_contexte"] if "otGreen" in FIG[n_]], "énoncés et contexte : aucun vert (aucune réponse)")
V.ok("frac" not in FIG["b3_enonce"] and "frac" not in FIG["a1_enonce"], "b3 et a1 : l'énoncé ne contient aucune fraction écrite")
attendus = {"a2_corrige": [r"\dfrac{30}{6}"], "a3_corrige": [r"\dfrac{6}{11}"], "a4_corrige": [r"\dfrac{25}{60}"],
            "b1_corrige": ["21", "10", "35", "28"], "b2_corrige": [r"\dfrac{1}{9} < \dfrac{1}{5}"], "b3_corrige": [r"\dfrac{13}{6}"],
            "b4_corrige": [r"\dfrac{11}{16}"], "b5_corrige": ["judo : $18$", "natation : $15$", "tennis : $12$"],
            "x1_corrige": [r"\dfrac{6}{24}"], "x2_corrige": [r"\dfrac{3}{8}", r"\dfrac{2}{5}"], "x3_corrige": [r"\dfrac{4}{24}", r"\dfrac{3}{24}"],
            "x5_corrige": [r"4 + \dfrac{2}{3}"], "x6_corrige": [r"\frac{8}{3}", r"\frac{13}{3}", r"$13 - 1 = 12$"],
            "x7_corrige": [r"$3 \times 12 = 36$"], "x8_corrige": ["15"],
            "x_contexte": ["tomates", "salades", "fraises", "herbes", "allée"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
