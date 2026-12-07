# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Découvrir les nombres relatifs » (5e, notion 263).

Abscisses relues dans les figures (POINTS) et recalculées à partir de la valeur d'un intervalle, distances à zéro,
opposés, coordonnées et signes, comparaisons et rangements recalculés en fractions exactes ; égalités chiffrées des
corrigés recalculées ; appariement unique ; données absentes du cours, des exercices et de la fiche ; jamais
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
    s_ = tex.replace("$", "").replace("−", "-").replace("°C", "")
    for a_, b_ in ((BS + "times", "*"), (BS + "div", "/"), ("{,}", "."), (BS + ",", "")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def nombre(s_):
    """Premier nombre relatif écrit en LaTeX dans s_ (« $-1{,}4$ » → -7/5)."""
    m_ = re.search(r"(-?\d+(?:\{,\}\d+)?)", s_.replace("−", "-"))
    return Fr(m_.group(1).replace("{,}", "."))


def couple(s_):
    r"""« $A(-5\,;\,1)$ » → (-5, 1)."""
    m_ = re.search(r"\((-?\d+(?:\{,\}\d+)?)\\,;\\,(-?\d+(?:\{,\}\d+)?)\)", s_)
    return Fr(m_.group(1).replace("{,}", ".")), Fr(m_.group(2).replace("{,}", "."))


def chaine(s_):
    """« $a < b < c$ » → [a, b, c] (et vérifie que toutes les inégalités sont des « < »)."""
    t_ = py(re.search(r"\$([^$]+)\$", s_).group(1))
    assert ">" not in t_
    return [Fr(x_.strip()) for x_ in t_.split("<")]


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
cours = (dossier / "cours_258.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_178.txt").read_text(encoding="utf-8")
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
DONNEES = ["congélateur", r"$18$ degrés", r"$-1{,}7$", r"$-1{,}4$", r"$-3{,}8$", r"$8{,}3$", r"$-0{,}4$", r"$-11 > -6$",
           r"$E(-5\,;\,1)$", r"$-2{,}05$", "jeu de piste", "Maël", r"$-7{,}5$", r"$-1{,}5$", r"$(-2\,;\,3)$",
           r"$(-3\,;\,-5)$", "Violette", "carte joker"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace(BS + ",", "").replace("’", "'"))  # noqa: E731
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces + " ".join(str(q_.get("enonce")) for q_ in EXO["questions"]))]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
# repères des figures d'énoncé (aucun mot dans l'énoncé) : abscisses et coordonnées absentes des sources
fig_src = [r"$-1{,}25$", r"$0{,}6$", r"$(1\,;\,-4)$", r"$(3\,;\,-1)$", r"$(0\,;\,-2)$", r"$(-5\,;\,-3)$"]
V.ok(not [d for d in fig_src if nrm(d) in nrm(tout)], f"abscisses et coordonnées des figures d'énoncé absentes des sources {fig_src}")

# --- toutes les égalités chiffrées des corrigés
V.titre("Égalités et inégalités des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    for m_ in re.findall(r"\$([^$]+)\$", q_["explication"] + " ".join(q_.get("etapes", [])) + " ".join(q_.get("choix", []))):
        if re.search(r"[a-zA-Z(]", m_.replace(BS + "times", "").replace(BS + "div", "")):
            continue
        t_ = py(m_)
        if "=" in t_:
            membres = [val(x_) for x_ in t_.split("=")]
            nb += 1
            if len(set(membres)) != 1:
                fausses.append((q_["id"], m_))
        elif "<" in t_ and q_["type"] != "multi" and q_["id"] != "b2":
            # chaînes « a < b < c » des corrigés et des choix justes (les leurres sont contrôlés plus bas)
            if q_["type"] == "qcm" and m_ in [c_.strip("$") for c_ in q_["choix"]] and q_["choix"].index("$" + m_ + "$") != q_["bonne"]:
                continue
            ch_ = [val(x_) for x_ in t_.split("<")]
            nb += 1
            if any(a_ >= b_ for a_, b_ in zip(ch_, ch_[1:])):
                fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 12, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")

# ================================================================ quiz 1
IDS_AD = ['b4']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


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

V.titre("Quiz 1 : nombres relatifs et droite graduée")
q = Q["a1"]
V.cle(q, [nombre(c_) == -18 for c_ in q["choix"]])
V.vf(Q["a2"], 0 >= 0 and 0 <= 0)
q = Q["a3"]
pas3 = Fr(1, 4)
V.saisies(q, sp.Rational(-5, 4))
V.ok(FM.POINTS["a3"] == {"K": -1.25} and -5 * pas3 == Fr(-5, 4) and r"pas=.25" not in FIG["a3_enonce"],
     "a3 : K à 5 intervalles de 0,25 à gauche de l'origine (figure) ; refusées 1,25 (signe), −5 (intervalles), −1,2")
q = Q["a4"]
V.ok(FM.POINTS["a4"] == {"T": -1.7} and Fr("1.7") / Fr("0.1") == 17, "a4 : 1,7 ÷ 0,1 = 17 intervalles à gauche (figure)")
q = Q["a5"]
P = {k_: Fr(str(v_)) for k_, v_ in FM.POINTS["a5"].items()}
pas5 = Fr(1, 5)
V.cle(q, [pas5 == Fr("0.2"), P["A"] == Fr("-1.4"), P["B"] == 3, P["C"] == Fr("0.2"), abs(P["C"]) < abs(P["B"])])
V.ok(P == {"A": Fr("-1.4"), "B": Fr("0.6"), "C": Fr("-0.2")} and all((v_ / pas5).denominator == 1 for v_ in P.values()),
     "a5 : A(−1,4), B(0,6), C(−0,2) tombent sur des graduations de 0,2 (figure)")

# ================================================================ quiz 2
V.titre("Quiz 2 : opposés, repère, comparaison")
q = Q["b1"]
G = [nombre(g_) for g_ in q["gauche"]]
D = [nombre(d_) for d_ in q["droite"]]
V.ok(all(d_ == -g_ for g_, d_ in zip(G, D)), "b1 : chaque nombre est associé à son opposé")
V.ok(sum(all(D[p_[i]] == -G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1, "b1 : un seul appariement possible")
V.vf(Q["b2"], -11 > -6)
q = Q["b3"]
V.saisies(q, sp.Integer(FM.POINTS["b3"]["K"][1]))
V.ok(FM.POINTS["b3"] == {"K": (1, -4)}, "b3 : K(1 ; −4) dans la figure ; refusées 4 (signe), 1 (abscisse), −1")
q = Q["b4"]
C4 = [couple(c_) for c_ in q["choix"]]
V.cle(q, [x_ < 0 and y_ > 0 for x_, y_ in C4])
V.ok({k_: (Fr(x_), Fr(y_)) for k_, (x_, y_) in FM.POINTS["b4"].items()} == dict(zip("EFGH", C4)), "b4 : points de la figure = choix")
q = Q["b5"]
N5 = [nombre(x_) for x_ in re.findall(r"\$[^$]+\$", q["enonce"])]
V.cle(q, [Fr("-2.05") < Fr("-2.5"), min(N5) == -3, chaine(q["choix"][2]) == sorted(N5), abs(Fr("-2.5")) < abs(Fr("-2.05")),
          max(N5, key=abs) == -3])
V.ok(N5 == [Fr("-2.5"), 1, Fr("-2.05"), -3, Fr("0.5")] and [Fr(str(v_)) for v_ in FM.POINTS["b5"]] == sorted(N5),
     "b5 : nombres de l'énoncé = points de la figure, rangés")

# ================================================================ épreuve
V.titre("Épreuve : le jeu de piste de Maël")
SC = {k_: Fr(str(v_)) for k_, v_ in FM.POINTS["scores"].items()}
V.ok(SC == {"Rouge": -3, "Bleue": Fr("2.5"), "Verte": Fr("-7.5"), "Jaune": Fr("-0.5"), "Orange": Fr("-1.5")},
     "scores du tableau de contexte")
equipe = lambda c_: re.search(r"équipe (\w+)", c_).group(1)  # noqa: E731
q = EQ["x1"]
V.cle(q, [SC[equipe(c_)] > 0 for c_ in q["choix"]])
V.vf(EQ["x2"], SC["Verte"] < SC["Rouge"])
V.vf(EQ["x3"], max(SC, key=lambda k_: abs(SC[k_])) == "Bleue")
V.ok(max(SC, key=lambda k_: abs(SC[k_])) == "Verte" and max(SC, key=SC.get) == "Bleue", "x3 : plus grande distance à zéro : Verte ; plus grand score : Bleue")
q = EQ["x4"]
V.saisies(q, sp.Rational(3, 2))
V.ok(-SC["Orange"] == Fr("1.5"), "x4 : opposé de −1,5 = 1,5 ; refusées −1,5, 0, 15")
CA = {k_: (Fr(x_), Fr(y_)) for k_, (x_, y_) in FM.POINTS["carte"].items()}
V.ok(CA == {"T": (-2, 3), "C": (3, -1), "P": (0, -2), "D": (-5, -3)}, "carte : T(−2 ; 3), C(3 ; −1), P(0 ; −2), D(−5 ; −3)")
q = EQ["x5"]
V.cle(q, [couple(c_) == CA["T"] for c_ in q["choix"]])
q = EQ["x6"]
V.cle(q, [CA["P"][0] == 0, CA["C"][0] < 0, CA["D"][0] < 0 and CA["D"][1] < 0, CA["D"] == (-3, -5), CA["C"][1] == -1])
q = EQ["x7"]
V.cle(q, [chaine(c_) == sorted(SC.values()) for c_ in q["choix"]])
V.ok(all(sorted(chaine(c_)) == sorted(SC.values()) for c_ in q["choix"]), "x7 : chaque choix range bien les cinq scores")
q = EQ["x8"]
ent = [k_ for k_ in range(-10, 10) if SC["Rouge"] < k_ < SC["Orange"]]
V.saisies(q, sp.Integer(ent[0]))
V.ok(ent == [-2] and not (SC["Rouge"] < -1 < SC["Orange"]) and not (SC["Rouge"] < -3 < SC["Orange"]),
     "x8 : seul entier strictement entre −3 et −1,5 : −2 ; refusées 2, −1, −3")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte", "x_carte", "a3_enonce", "a5_enonce", "b3_enonce"]),
     f"{len(FIG)} figures : un corrigé par question, le contexte, la carte et trois énoncés")
V.ok(all(q_.get("figure") in (None, "x_carte", "a3_enonce", "a5_enonce", "b3_enonce") for q_ in V.QUESTIONS)
     and [q_["id"] for q_ in V.QUESTIONS if q_.get("figure")] == ["a3", "a5", "b3", "x5", "x6"], "figures d'énoncé : a3, a5, b3 et la carte (x5, x6)")
attendus = {"a3_corrige": [r"$K(-1{,}25)$", r"$1{,}25$"], "a4_corrige": [r"$T(-1{,}7)$", r"$17$"],
            "a5_corrige": [r"$A(-1{,}4)$", r"$B(0{,}6)$", r"$C(-0{,}2)$"], "b3_corrige": [r"$K(1\,;\,-4)$"],
            "x5_corrige": [r"$T(-2\,;\,3)$"], "x6_corrige": [r"$P(0\,;\,-2)$", r"$D(-5\,;\,-3)$", r"$C(3\,;\,-1)$"],
            "x7_corrige": [r"$-7{,}5 < -3 < -1{,}5 < -0{,}5 < 2{,}5$"], "x_contexte": ["$-3$", "$2{,}5$", "$-7{,}5$", "$-0{,}5$", "$-1{,}5$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")
for n_ in ("x_contexte", "x_carte", "a3_enonce", "a5_enonce", "b3_enonce"):
    V.ok("otGreenDark" not in FIG[n_] and "otGreen" not in FIG[n_].replace("green!45!black!70", ""), f"{n_} : pas de vert (aucune réponse)")
V.ok(not re.search(r"\$[A-Z]\(", FIG["x_carte"] + FIG["a3_enonce"] + FIG["a5_enonce"] + FIG["b3_enonce"]),
     "figures d'énoncé : noms des points seuls, sans coordonnées")

V.fin()
