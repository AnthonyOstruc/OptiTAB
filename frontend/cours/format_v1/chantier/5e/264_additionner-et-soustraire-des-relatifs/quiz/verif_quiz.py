# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner et soustraire des relatifs » (5e, notion 264).

Sommes, différences, termes manquants, écritures simplifiées (règle des signes appliquée par le programme),
sommes algébriques, variations et écarts recalculés en fractions exactes ; toutes les égalités chiffrées des
corrigés et des étapes recalculées ; valeurs des figures relues (VALEURS) ; appariement unique ; données absentes du
cours, des exercices et de la fiche ; jamais « brevet » avant la 3e.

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
    for a_, b_ in ((BS + "times", "*"), (BS + "div", "/"), ("{,}", "."), (BS + ",", "")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formule(s_):
    return re.search(r"\$([^$]+)\$", s_).group(1)


def nombre(s_):
    return val(formule(s_))


def simplifiee(tex):
    r"""« $(+3) - (-8)$ » → « 3 + 8 » : un seul signe (pareils → +, différents → −), premier terme sans parenthèses."""
    m_ = re.fullmatch(r"\(([+-])(\d+)\) ([+-]) \(([+-])(\d+)\)", py(tex))
    s1, n1, op, s2, n2 = m_.groups()
    return ("" if s1 == "+" else "-") + n1 + (" + " if op == s2 else " - ") + n2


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
                     r"expression|phrase|valeur)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_259.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_179.txt").read_text(encoding="utf-8")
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
DONNEES = [r"$(-8) + (-5)$", r"$(+4{,}5) + (-7)$", r"$-6 - (-13)$", r"$3{,}2 - 8{,}5$", r"$\ldots + (-6) = 4$", r"$-9 - (-9)$",
           r"$0 - (-5{,}5)$", r"$\ldots - 7 = -2$", r"$-1{,}5 - 2{,}5$", r"$(+3) - (-8)$", r"$(-3) + (+8)$", "lac de barrage",
           r"$7 - (2 - 9) + (-4)$", r"$-13{,}5$", "Moscou", "spéléologue", r"$-45$", "ascenseur", "Yanis", r"$6 - 11 + 14 - 7$",
           "marches", r"$+14$"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace(BS + ",", "").replace("’", "'").replace("$", ""))  # noqa: E731
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"$(-6) + (-3) = -9$", r"$2 - (-3)$", r"$10 - (4 - 3)$", r"$12 - (-9)$", "mouette", "goéland", "sous-marin", "solde"]
V.ok(all(nrm(d).lower() in nrm(tout).lower() for d in deja) and not [d for d in deja if nrm(d).lower() in nrm(enonces).lower()],
     "exemples et contextes des sources (−6 + −3, 2 − (−3), 10 − (4 − 3), 12 − (−9), mouette, goéland, sous-marin, solde) : aucun n'est repris")

# --- toutes les égalités chiffrées des corrigés, des étapes et des choix justes
V.titre("Égalités des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in re.findall(r"\$([^$]+)\$", " ".join(textes)):
        if "=" in m_ and m_.strip() != "=" and not re.search(r"[a-zA-Z]", m_.replace(BS + "times", "").replace(BS + "div", "")):
            membres = [val(x_) for x_ in py(m_).split("=")]
            nb += 1
            if len(set(membres)) != 1:
                fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 40, f"les {nb} égalités chiffrées des corrigés sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : additionner et soustraire")
q = Q["a1"]
V.cle(q, [nombre(c_) == (-8) + (-5) for c_ in q["choix"]])
V.ok(FM.VALEURS["a1"] == (-8, -5, -13), "a1 : figure −8 → −13 (recul de 5)")
V.vf(Q["a2"], Fr("4.5") + (-7) == Fr("-2.5"))
V.ok(FM.VALEURS["a2"] == (Fr("4.5"), -7, Fr("-2.5")), "a2 : figure 4,5 → −2,5")
q = Q["a3"]
V.saisies(q, sp.Integer(-6 - (-13)))
V.ok(FM.VALEURS["a3"] == (-6, 13, 7) and -6 - 13 == -19, "a3 : −6 + 13 = 7 (figure) ; refusées −19 (−6 − 13), −7, 19")
q = Q["a4"]
V.ok(FM.VALEURS["a4"] == (Fr("3.2"), Fr("-8.5"), Fr("-5.3")) and Fr("-5.3") + Fr("8.5") == Fr("3.2"),
     "a4 : 3,2 + (−8,5) = −5,3 (figure) ; vérification −5,3 + 8,5 = 3,2")
q = Q["a5"]
V.cle(q, [10 + (-6) == 4, -9 - (-9) == -18, 0 - Fr("-5.5") == Fr("5.5"), -9 - 7 == -2, Fr("-1.5") - Fr("2.5") == -4])
V.ok(4 - (-6) == 10 and -2 + 7 == 5 and 5 - 7 == -2, "a5 : nombres manquants 10 et 5 (et non −9)")

# ================================================================ quiz 2
V.titre("Quiz 2 : sommes algébriques, variations et écarts")
q = Q["b1"]
V.ok([simplifiee(formule(g_)) for g_ in q["gauche"]] == [py(formule(d_)) for d_ in q["droite"]],
     "b1 : chaque écriture simplifiée suit la règle des signes")
G = [nombre(g_) for g_ in q["gauche"]]
D = [nombre(d_) for d_ in q["droite"]]
V.ok(G == D and len(set(D)) == 4 and sum(all(D[p_[i]] == G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1,
     "b1 : sommes et écritures simplifiées égales, un seul appariement possible")
V.ok(FM.VALEURS["b1"] == [(3, 8, 11), (-3, 8, 5), (-3, -8, -11), (3, -8, -5)] and [x_ + y_ for x_, y_, _ in FM.VALEURS["b1"]] == G,
     "b1 : valeurs du tableau (11, 5, −11, −5)")
V.vf(Q["b2"], -8 - (-3) == 5)
V.ok(FM.VALEURS["b2"] == (-3, -8) and -8 - (-3) == -5 and -3 - (-8) == 5, "b2 : variation −5 m (figure) ; l'erreur initiale − finale donne 5")
q = Q["b3"]
V.saisies(q, sp.Integer(7 - (2 - 9) + (-4)))
V.ok(FM.VALEURS["b3"] == 10 and 7 - 2 - 9 - 4 == -8 and 7 + (-7) + (-4) == -4 and 7 + 7 + 4 == 18,
     "b3 : A = 10 ; refusées −8 (parenthèse enlevée sans changer les signes), −4, 18")
q = Q["b4"]
(n1, t1), (n2, t2) = FM.VALEURS["b4"]
V.cle(q, [nombre(c_) == t2 - t1 for c_ in q["choix"]])
V.ok((n1, t1, n2, t2) == ("Moscou", Fr("-13.5"), "Lisbonne", Fr("2.5")) and Fr("13.5") - Fr("2.5") == 11, "b4 : écart 16 °C ; leurre 11 = 13,5 − 2,5")
q = Q["b5"]
a0, m1, m2 = FM.VALEURS["b5"]
alt = [a0, a0 + m1, a0 + m1 + m2]
V.cle(q, [alt[1] == -30, alt[2] == -70, alt[2] - alt[0] == 25, max(alt) - min(alt) == 100, m1 + m2 == -25 == alt[2] - alt[0]])
V.ok((a0, m1, m2) == (-45, 15, -40) and max(alt) - min(alt) == 40 and 30 + 70 == 100, "b5 : écart 40 m ; leurre 100 = 30 + 70")

# ================================================================ épreuve
V.titre("Épreuve : l'ascenseur de l'hôtel de Yanis")
N = {v_: k_ for k_, v_ in FM.VALEURS["niveaux"].items()}
V.ok(N == {"terrasse": 9, "chambre de Yanis": 6, "accueil": 0, "piscine": -3, "parking": -5}, "niveaux nommés de la figure de contexte")
q = EQ["x1"]
V.cle(q, [nombre(c_) == N["piscine"] + 9 for c_ in q["choix"]])
V.ok(N["piscine"] + 9 == N["chambre de Yanis"] and 3 + 9 == 12, "x1 : (−3) + (+9) = 6, la chambre ; leurre 12")
V.vf(EQ["x2"], N["chambre de Yanis"] + (-11) == N["parking"])
q = EQ["x3"]
V.saisies(q, sp.Integer(N["terrasse"] - N["piscine"]))
V.ok(N["piscine"] + 12 == N["terrasse"] and 9 - 3 == 6, "x3 : trajet +12 ; refusée 6 (9 − 3)")
V.vf(EQ["x4"], N["parking"] - N["piscine"] == -8)
V.ok(N["parking"] - N["piscine"] == -2 and -5 - 3 == -8, "x4 : (−5) − (−3) = −2 ; l'erreur −5 − 3 donne −8")
q = EQ["x5"]
T5 = FM.VALEURS["x5"]
pos = list(itertools.accumulate([N["accueil"]] + T5))
V.cle(q, [nombre(c_) == pos[-1] for c_ in q["choix"]])
V.ok(T5 == [6, -11, 14, -7] and pos == [0, 6, -5, 9, 2] and all(-5 <= p_ <= 9 for p_ in pos)
     and sum(abs(t_) for t_ in T5) == 38 and 6 + 11 + 14 - 7 == 24 and -6 + 11 - 14 + 7 == -2,
     "x5 : niveaux 0 → 6 → −5 → 9 → 2, tous dans l'hôtel ; leurres 38, 24, −2")
q = EQ["x6"]
cible = val(formule(q["enonce"]))
V.cle(q, [val(formule(c_)) == cible for c_ in q["choix"]])
V.ok(cible == 2 and [val(formule(q["choix"][i])) for i in (2, 4)] == [-26, 16], "x6 : valeurs du tableau (2, 2, −26, 2, 16)")
q = EQ["x7"]
d7, m7a, m7b = FM.VALEURS["x7"]
arr = d7 + m7a + m7b
V.saisies(q, sp.Integer(arr - d7))
V.ok((d7, arr) == (N["terrasse"], N["accueil"]) and arr - d7 == m7a + m7b == -9 and 13 + 4 == 17,
     "x7 : arrivée à l'accueil, variation −9 ; refusées 9, 0 (niveau atteint), 17")
q = EQ["x8"]
b8, h8, m8 = FM.VALEURS["x8"]
V.cle(q, [nombre(c_) == (h8 - b8) * m8 for c_ in q["choix"]])
V.ok((b8, h8) == (N["piscine"], N["chambre de Yanis"]) and (h8 - b8, (h8 - 3) * m8, h8 * m8, 10 * m8) == (9, 48, 96, 160),
     "x8 : 9 niveaux, 144 marches ; leurres 48 (6 − 3), 96 (6 niveaux), 160 (10 niveaux comptés)")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"]),
     f"{len(FIG)} figures : un corrigé par question et le contexte")
attendus = {"a1_corrige": [r"$(-8) + (-5) = -13$", r"arrivée : $-13$"], "a2_corrige": [r"arrivée : $-2{,}5$"],
            "a3_corrige": [r"arrivée : $7$"], "a4_corrige": [r"arrivée : $-5{,}3$", r"$-8{,}5$"],
            "b3_corrige": [r"$A = 10$"], "b4_corrige": [r"$= 16$ °C", r"$-13{,}5$"], "b5_corrige": [r"$-30$ m", r"$-70$ m", r"$40$ m"],
            "x1_corrige": [r"$+9$"], "x2_corrige": [r"$-11$"], "x3_corrige": [r"$+12$"], "x4_corrige": [r"$-2$"],
            "x5_corrige": [r"$+6$", r"$-11$", r"$+14$", r"$-7$", r"niveau $2$"], "x7_corrige": [r"$-13$", r"$+4$", r"$-9$"],
            "x8_corrige": [r"$9 \times 16 = 144$"], "x_contexte": ["terrasse", "chambre de Yanis", "accueil", "piscine", "parking"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")
V.ok("otGreen" not in FIG["x_contexte"] and "deplV" not in FIG["x_contexte"], "contexte : aucun trajet, pas de vert")

V.fin()
