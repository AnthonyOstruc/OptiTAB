# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Longueurs et périmètres » (6e, notion 135).

Conversions recalculées en fractions exactes (toutes les longueurs ramenées au centimètre) ; valeurs écrites sous
les chaînes d'unités relues (même longueur dans chaque unité) ; graduations de la règle et du mètre relues ;
triangles, rectangles et polygones dessinés à l'échelle (longueur de chaque côté mesurée sur le dessin, convexité
du pentagone) ; côtés reportés au compas (arcs centrés sur la marque précédente, de rayon le côté) ; rangement et
appariements uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ;
jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG = V.Q, V.FIG
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q_["explication"] or "figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|fraction|"
                     r"expression|justification|forme|quantité|valeur|phrase|figure|étiquette|case)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_))],
     "étapes d'ordre : phrases terminées par un point dans la formule (pas de point seul en début de ligne) ; nombres seuls sans point")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
          if BS + "frac{" in c_], "fractions des choix en \\dfrac (lisibles sur téléphone)")
dossier = Path(__file__).resolve().parents[1]
cours = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("cours_*.txt")))
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("fiche_*.txt")))
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
PP = V.QUIZ["parties"]
V.ok(all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, PP)) and f"## {romains[len(PP)]}." not in cours,
     f"parties = titres du cours (I à {romains[len(PP) - 1]})")
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
NB = chr(0xa0)
FM = V.FIGM

# --- données absentes des sources
controle_donnees([r"$5$ m $7$ cm", r"$83$ mm", r"$1{,}04$", r"$1\,120\ \text{mm}$", r"$11{,}3\ \text{dm}$", r"$0{,}0012\ \text{km}$",
                  r"$5{,}2$ cm", r"$38$ mm", r"$0{,}7$ dm", r"$4{,}6$ cm", r"$13{,}8$ cm", r"$1{,}7$ m", r"$5{,}5$ m",
                  r"$64$ m", r"$10{,}5$ m", r"$1\,200$ cm", r"$0{,}011$ km", r"$0{,}4$ hm", r"$4$ m $5$ cm",
                  r"$29{,}7$ cm", r"$0{,}26$ km", r"$26$ dm", r"$26$ mm", r"$2{,}6$ dam", r"$7{,}5$ m", r"$1{,}1$ m",
                  r"$690$ mm"],
                 [r"$4{,}2$ km", r"$1{,}3$ m", r"$58$ cm", r"$3$ m $6$ cm", r"$5{,}8$", r"$98$ cm", r"KLMN", r"$3{,}42$ m",
                  r"$13{,}5$", r"$2{,}4$ m"],
                 "4,2 km, 1,3 m, 58 cm, 3 m 6 cm, MN 5,8, 98 cm, KLMN, saut 3,42 m, enclos 13,5, 2,4 m")

U = {"km": Fr(100000), "hm": Fr(10000), "dam": Fr(1000), "m": Fr(100), "dm": Fr(10), "cm": Fr(1), "mm": Fr(1, 10)}
UN = "km|hm|dam|dm|cm|mm|m"


def cm(c_):
    r"""« $1{,}04$ m », « $PQ = 62$ mm », « $1{,}04\ \text{m}$ » -> longueur en centimètres (fraction exacte)."""
    c_ = c_.replace(NB, " ")
    m_ = re.fullmatch(r"\$(.+)\\ \\text\{(%s)\}\$" % UN, c_)
    if m_:
        return valeur("$" + m_[1] + "$") * U[m_[2]]
    m_ = re.search(r"\$(?:[A-Z]+ = )?([^$]+)\$ (%s)\b" % UN, c_)
    return valeur("$" + m_[1] + "$") * U[m_[2]]


def RA(f_):
    return sp.Rational(f_.numerator, f_.denominator)


def nombres(c_):
    return [valeur("$" + v_ + "$") for v_ in re.findall(r"\$([^$]+)\$", c_.replace(NB, " "))]


def rangee_ok(nom, longueur_cm):
    unites, vals = FM.RANGEES[nom]
    return all(valeur(v_) * U[unites[i]] == longueur_cm for i, v_ in vals.items())


def cotes_dessin(nom):
    s_, pts, ann = FM.POLYS[nom]
    n_ = len(pts)
    mes = [math.dist(tuple(map(float, pts[i])), tuple(map(float, pts[(i + 1) % n_]))) / s_ for i in range(n_)]
    return mes, ann


def a_l_echelle(nom, facteur=1):
    mes, ann = cotes_dessin(nom)
    return all(abs(m_ * facteur - float(a_)) < 1e-6 for m_, a_ in zip(mes, ann))


def convexe(pts):
    n_ = len(pts)
    cr = [(pts[(i + 1) % n_][0] - pts[i][0]) * (pts[(i + 2) % n_][1] - pts[(i + 1) % n_][1])
          - (pts[(i + 1) % n_][1] - pts[i][1]) * (pts[(i + 2) % n_][0] - pts[(i + 1) % n_][0]) for i in range(n_)]
    return all(c_ > 0 for c_ in cr)


def reports_ok(nom, cotes):
    s_, c_, marques, arcs = FM.REPORTS[nom]
    cumul = [sum(c_[:k + 1]) for k in range(len(c_))]
    return (c_ == [Fr(v_) for v_ in cotes] and marques == cumul
            and all(ctr + r_ == m_ and ctr == (marques[k - 1] if k else 0) for k, ((ctr, r_), m_) in enumerate(zip(arcs, marques))))


# ================================================================ quiz 1
V.titre("Quiz 1 : unités, conversions, mesures")
V.cle(Q["a1"], [nombres(c_)[0] * U["cm"] == U["dam"] for c_ in Q["a1"]["choix"]])
V.ok(rangee_ok("a1_corrige", U["dam"]) and FM.RANGEES["a1_corrige"][0] == ["km", "hm", "dam", "m", "dm", "cm", "mm"],
     "a1 : chaîne km → mm ; sous dam, m, dm, cm : 1, 10, 100, 1 000 (toujours 1 dam)")
V.vf(Q["a2"], 5 * U["m"] + 7 * U["cm"] == Fr("5.7") * U["m"])
s_, o_, mq = FM.MARQUES["a2_corrige"]
V.ok(o_ == 5 and [v_ for v_, c_ in mq] == [Fr(507, 100), Fr(57, 10)] and (5 * U["m"] + 7 * U["cm"]) / U["m"] == Fr(507, 100),
     "a2 : mètre de 5 à 6 m ; point vert à 5,07 (5 m 7 cm), point orange à 5,7 (5 m 70 cm)")
V.saisies(Q["a3"], RA(83 * U["mm"] / U["m"]))
V.ok(rangee_ok("a3_corrige", 83 * U["mm"]), "a3 : 83 mm = 8,3 cm = 0,83 dm = 0,083 m (chaîne relue)")
L4 = [cm(e_) for e_ in Q["a4"]["etapes"]]
V.ok(L4 == sorted(L4) and len(set(L4)) == 5 and L4 == [104, 110, 112, 113, 120], "a4 : 104 < 110 < 112 < 113 < 120 cm (étapes dans l'ordre)")
V.ok([(cm(g_), cm(d_)) for g_, d_ in FM.FLECHES["a4_corrige"]] == [(v_, v_) for v_ in L4]
     and [g_.replace(NB, " ") for g_, d_ in FM.FLECHES["a4_corrige"]] == [cm_ for cm_ in
     ["$1{,}04$ m", "$110$ cm", r"$1\,120$ mm", "$11{,}3$ dm", "$0{,}0012$ km"]],
     "a4 : chaque longueur et sa conversion en cm (figure), dans l'ordre du rangement")
s_, P_, Q_ = FM.REGLES["a5_enonce"]
V.ok(FM.REGLES["a5_corrige"] == FM.REGLES["a5_enonce"] and (P_, Q_) == (Fr("1.4"), Fr("7.6")), "a5 : P en face de 1,4, Q en face de 7,6 (énoncé et corrigé)")
V.cle(Q["a5"], [cm(c_) == Q_ - P_ for c_ in Q["a5"]["choix"]])
V.ok(Q_ == Fr("7.6") and P_ + Q_ == 9, "a5 : distracteurs 7,6 cm (graduation de Q seule) et 9 cm (somme des graduations)")

# ================================================================ quiz 2
V.titre("Quiz 2 : périmètres, compas, problèmes")
V.cle(Q["b1"], [cm(c_) == Fr("5.2") + 38 * U["mm"] + Fr("0.7") * U["dm"] for c_ in Q["b1"]["choix"]])
V.ok(a_l_echelle("b1_enonce") and a_l_echelle("b1_corrige") and 38 * U["mm"] == Fr("3.8") and Fr("0.7") * U["dm"] == 7
     and Fr("5.2") + Fr("3.8") > 7, "b1 : triangle DEF dessiné à l'échelle (7 ; 3,8 ; 5,2 cm), constructible")
V.vf(Q["b2"], 3 * Fr("4.6") == Fr("13.8"))
V.ok(a_l_echelle("b2_corrige") and FIG["b2_corrige"].count("$4{,}6$ cm") == 3, "b2 : triangle aux trois côtés de 4,6 cm, codés")
V.saisies(Q["b3"], RA(sum(Fr(v_) for v_ in ("2.5", "3", "4"))))
V.ok(reports_ok("b3_enonce", ["2.5", "3", "4"]) and reports_ok("b3_corrige", ["2.5", "3", "4"]),
     "b3 : arcs à 2,5 ; 5,5 ; 9,5, chacun centré sur la marque précédente, de rayon le côté")
V.ok([round(v_, 6) for v_ in cotes_dessin("b3_enonce")[0]] == [4, 3, 2.5] == [round(v_, 6) for v_ in cotes_dessin("b3_corrige")[0]],
     "b3 : triangle dessiné à la même échelle (CA = 4, BC = 3, AB = 2,5 cm)")
V.ok(Fr("2.5") + Fr("5.5") + Fr("9.5") == Fr("17.5"), "b3 : refusée 17,5 = somme des graduations des arcs")
G = [nombres(g_) for g_ in Q["b4"]["gauche"]]
perim = [4 * G[0][0], 3 * G[1][0], 6 * G[2][0], 2 * (G[3][0] + G[3][1])]
D_ = [cm(d_) / 100 for d_ in Q["b4"]["droite"]]
V.ok(appariements([[p_ == d_ for d_ in D_] for p_ in perim]) == 1 and perim == D_,
     "b4 : carré 10 m, triangle 12 m, hexagone 10,2 m, rectangle 15 m ; un seul appariement")
FO = dict(FM.FORMES["b4_corrige"])
V.ok(FO["carré"] == [Fr("2.5")] * 4 and FO["triangle"] == [Fr(4)] * 3 and FO["hexagone"] == [Fr("1.7")] * 6
     and FO["rectangle"] == [Fr("5.5"), Fr(2), Fr("5.5"), Fr(2)] and [sum(FO[k]) for k in ("carré", "triangle", "hexagone", "rectangle")] == D_,
     "b4 : figures à la même échelle ; somme des côtés mesurés = périmètre associé")
cotes5 = [Fr(14), Fr("10.5"), 1200 * U["cm"] / U["m"], Fr("0.011") * U["km"] / U["m"]]
cinq = 64 - sum(cotes5)
V.cle(Q["b5"], [cinq == Fr("16.5"), 1200 * U["cm"] == 12 * U["m"], 64 - 2 == 62, Fr("0.011") * U["km"] == 110 * U["m"], cinq == Fr("47.5")])
mes5, ann5 = cotes_dessin("b5_corrige")
V.ok(ann5 == [cinq, Fr(14), Fr("10.5"), Fr(12), Fr(11)] and a_l_echelle("b5_corrige") and convexe(FM.POLYS["b5_corrige"][1])
     and sum(ann5) == 64, "b5 : pentagone convexe dessiné à l'échelle (16,5 ; 14 ; 10,5 ; 12 ; 11 m), périmètre 64 m")

# ================================================================ épreuve
V.titre("Épreuve : l'exposition de fin d'année")
V.vf(EQ["x1"], Fr("0.4") * U["hm"] == 40 * U["m"])
V.ok(rangee_ok("x1_corrige", Fr("0.4") * U["hm"]), "x1 : 0,4 hm = 4 dam = 40 m (chaîne relue)")
V.cle(EQ["x2"], [10 <= cm(c_) <= 100 for c_ in EQ["x2"]["choix"]])
V.ok(sorted(cm(c_) for c_ in EQ["x2"]["choix"]) == [Fr("4.2"), 42, 4200, 4200000], "x2 : 42 mm, 42 cm, 42 m, 42 km (seul 42 cm entre 10 cm et 1 m)")
V.saisies(EQ["x3"], sp.Integer(4 * U["m"] + 5 * U["cm"]))
V.ok(rangee_ok("x3_corrige", 4 * U["m"]), "x3 : 4 m = 40 dm = 400 cm (chaîne relue)")
V.cle(EQ["x4"], [cm(c_) == 2 * (42 + Fr("29.7")) for c_ in EQ["x4"]["choix"]])
V.ok(a_l_echelle("x4_corrige") and 42 + Fr("29.7") == Fr("71.7") and 42 * Fr("29.7") == Fr("1247.4"),
     "x4 : cadre dessiné à l'échelle ; distracteurs 71,7 (deux côtés) et 1 247,4 (produit)")
G = [cm(g_) for g_ in EQ["x5"]["gauche"]]
D_ = [cm(d_) for d_ in EQ["x5"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "x5 : longueurs égales deux à deux ; un seul appariement")
V.ok([(g_.replace(NB, " "), d_.replace(NB, " ")) for g_, d_ in FM.FLECHES["x5_corrige"]]
     == [(g_.replace(NB, " "), d_.replace(NB, " ")) for g_, d_ in zip(EQ["x5"]["gauche"], EQ["x5"]["droite"])],
     "x5 : mêmes correspondances dans la figure")
V.ok(26 * U["dm"] != 26 * U["m"], "x5 : 26 dm n'est pas 26 m (erreur fréquente)")
s6, c6, m6, a6 = FM.REPORTS["x6_enonce"]
cotes6 = [m6[0]] + [m6[k] - m6[k - 1] for k in range(1, 4)]
V.cle(EQ["x6"], [m6[-1] == 12, cotes6[0] == Fr("3.5"), cotes6[2] == Fr("3.5"), cotes6[1] == 6, cotes6[3] == 12])
V.ok(reports_ok("x6_enonce", ["3.5", "2.5", "3.5", "2.5"]) and FM.REPORTS["x6_corrige"] == FM.REPORTS["x6_enonce"]
     and m6 == [Fr("3.5"), 6, Fr("9.5"), 12], "x6 : arcs à 3,5 ; 6 ; 9,5 ; 12, chacun centré sur la marque précédente")
V.ok(a_l_echelle("x6_enonce") and cotes_dessin("x6_enonce")[1] == cotes6, "x6 : cadre ABCD dessiné à la même échelle (3,5 cm sur 2,5 cm)")
V.saisies(EQ["x7"], RA(2 * (Fr("7.5") + 5) - Fr("1.1")))
s7, Lr, lr, porte, xp = FM.SALLE["x7_corrige"]
V.ok((Lr, lr, porte) == (Fr("7.5"), 5, Fr("1.1")) and xp + porte < Lr and 2 * (Lr + lr) + porte == Fr("26.1"),
     "x7 : salle 7,5 m sur 5 m, porte de 1,1 m sur un grand côté ; refusée 26,1 = périmètre + porte")
V.vf(EQ["x8"], 690 * U["mm"] > Fr("0.7") * U["m"])
k8, bx = FM.BARRES["x8_corrige"]
V.ok(bx == [("Tom", 700), ("Léa", 690)] and Fr("0.7") * U["m"] == 700 * U["mm"] and (700 - 690) * U["mm"] == 1,
     "x8 : barres à l'échelle 700 mm et 690 mm ; écart 10 mm = 1 cm")

fin_figures()
en_ = ["a5_enonce", "b1_enonce", "b3_enonce", "x6_enonce"]
V.ok(all("otGreen" not in FIG[n_] for n_ in en_), "figures d'énoncé sans vert")
V.ok("6{,}2" not in FIG["a5_enonce"] and "$16$" not in FIG["b1_enonce"] and "3{,}8" not in FIG["b1_enonce"]
     and "9{,}5" not in FIG["b3_enonce"] and "périmètre" not in FIG["b3_enonce"] + FIG["x6_enonce"]
     and not [t_ for t_ in textes(FIG["x6_enonce"]) + textes(FIG["b3_enonce"]) if " cm" in t_ and "$" in t_],
     "figures d'énoncé sans la réponse (ni longueur reportée, ni périmètre)")
V.fin()
