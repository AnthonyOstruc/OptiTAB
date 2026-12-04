# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Proportionnalité et échelles » (6e, notion 134).

Coefficients, « fois plus, fois moins », additions et retours à l'unité recalculés en fractions exactes ; tableaux des
figures relus colonne par colonne (même coefficient partout, sauf le tableau non proportionnel) ; règles des
situations testées sur dix valeurs ; prix au kilogramme et rangement ; échelles et conversions d'unités ;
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
controle_donnees([r"$12$ L", r"$360$ g", r"$18$ pages", r"$1{,}85$", r"$120$ km/h", r"$15$ € par mois", r"$1{,}70$", r"$8$ cahiers",
                  r"$40$ m", r"$280$ m", r"$6$ L", r"$350$ km", r"9{,}20", r"4{,}90", r"1{,}25", r"26\ \text{€}", r"0{,}70", r"$3$ km",
                  r"10{,}5", r"$27$ km", r"$750$ g", r"0{,}85", r"4{,}20", r"$1{,}4$ kg", r"$240$ g", r"$180$ g", r"$25$ cm",
                  r"$7{,}6$ cm", r"$3{,}5$ kg", r"$2{,}75$ m", r"5{,}70", r"6{,}70"],
                 [r"$2{,}40$ €", r"$300$ g de fromage", r"$4{,}50$ €", r"$2{,}70$ €", r"$72$ €", r"\dfrac{1}{200}", r"$3{,}20$ €", r"$5{,}60$ €",
                  r"$13{,}50$ €"],
                 "2,40 €/kg, 300 g de fromage, 4,50 €, 2,70 €, 72 €, 1/200, 3,20 €, 5,60 €, 13,50 €")
V.ok(not [v_ for v_ in (r"4{,}60", r"6{,}90") if norm(v_) in norm(tout)] and all(l_ in FM.TABLES["a2_enonce"][1] for l_ in ("4,60", "6,90", "11")),
     "a2 : les prix du tableau de l'énoncé (4,60 ; 6,90 ; 11) sont absents des sources")


def nombre(c_):
    """Premier nombre écrit en formule dans un texte (unités ignorées)."""
    return valeur("$" + re.search(r"\$([^$]+)\$", c_.replace(NB, " "))[1] + "$")


def tfr(s_):
    return Fr(s_.replace(",", "."))


def table_prop(nom, coef=None):
    haut, bas = [[tfr(v_) for v_ in l_] for l_ in FM.TABLES[nom][:2]]
    k_ = {b_ / h_ for h_, b_ in zip(haut, bas)}
    return len(k_) == 1 and (coef is None or k_ == {Fr(coef)})


def proportionnel(f):
    return all(f(k) == k * f(1) for k in range(2, 11))


GR = {"g": 1, "kg": 1000, "cm": 1, "m": 100, "km": 100000}


def mesure(c_):
    """« $1{,}2$ kg » -> 1 200 (grammes) ; « $1{,}90$ m » -> 190 (centimètres)."""
    c_ = c_.replace(NB, " ")
    m_ = re.match(r"\$([^$]+)\$ (kg|g|km|m|cm)\b", c_)
    return valeur("$" + m_[1] + "$") * GR[m_[2]]


# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître et représenter")
V.cle(Q["a1"], [nombre(c_) == 12 * 5 for c_ in Q["a1"]["choix"]])
V.ok(table_prop("a1_corrige", 12) and FM.TABLES["a1_corrige"] == [["1", "5"], ["12", "60"]], "a1 : tableau 1 → 12, 5 → 60 (coefficient 12)")
lig = [[tfr(v_) for v_ in l_] for l_ in FM.TABLES["a2_enonce"]]
prix_un = [p_ / n_ for n_, p_ in zip(*lig)]
V.vf(Q["a2"], len(set(prix_un)) == 1)
V.ok(FM.TABLES["a2_corrige"][2] == ["1,15", "1,15", "1,10"] and prix_un == [Fr("1.15"), Fr("1.15"), Fr("1.10")] and 10 * Fr("1.15") == Fr("11.5"),
     "a2 : prix d'un carnet 1,15 ; 1,15 ; 1,10 (lu dans le tableau de l'énoncé) ; il faudrait 11,50 €")
V.saisies(Q["a3"], sp.Integer(360 // 4 * 12))
V.ok(table_prop("a3_corrige") and 12 == 3 * 4 and FM.TABLES["a3_corrige"][1] == ["360", "1080"], "a3 : 4 → 360, 12 → 1 080 (× 3)")
G = [nombre(g_) for g_ in Q["a4"]["gauche"]]
D_ = [nombre(d_) for d_ in Q["a4"]["droite"]]
V.ok(appariements([[18 * g_ == d_ for d_ in D_] for g_ in G]) == 1 and FM.FLECHES["a4_corrige"] == [(g_.replace(NB, " "), d_.replace(NB, " ")) for g_, d_ in zip(Q["a4"]["gauche"], Q["a4"]["droite"])],
     "a4 : 2, 5, 0,5, 10 min → 36, 90, 9, 180 pages ; un seul appariement ; mêmes flèches dans la figure")
regles = [lambda x: Fr("1.85") * x, lambda c: 4 * c, lambda t: 120 * t, lambda n: 15 + 2 * n,
          lambda n: Fr(14) if n == 10 else Fr("1.70") * n]
V.cle(Q["a5"], [proportionnel(f) for f in regles])
V.ok(15 + 2 * 1 == 17 and 15 + 2 * 2 == 19 and 10 * Fr("1.70") == 17, "a5 : abonnement 17 € puis 19 € (pas 34 €) ; 10 tickets à l'unité 17 € contre 14 €")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer, échelles, problèmes")
V.cle(Q["b1"], [nombre(c_) == Fr(14, 8) * 4 for c_ in Q["b1"]["choix"]])
V.ok(table_prop("b1_corrige") and FM.TABLES["b1_corrige"][1] == ["14", "7"], "b1 : 8 → 14, 4 → 7 (÷ 2)")
V.vf(Q["b2"], 7 * 40 == 280)
V.ok(r"$7 \times 40 = 280$" in FIG["b2_corrige"] and FIG["b2_corrige"].count("(%d,0) -- (%d,.32)") == 0
     and all(r"{$%d$}" % (40 * k) in FIG["b2_corrige"] for k in range(8)), "b2 : allée de 7 cm graduée tous les centimètres (0 à 280 m)")
V.saisies(Q["b3"], sp.Integer(6 * 350 // 100))
V.ok(table_prop("b3_corrige", Fr(6, 100)) and FM.TABLES["b3_corrige"][0] == ["300", "100", "50", "350"] and 300 + 50 == 350,
     "b3 : tableau 300, 100, 50, 350 km → 18, 6, 3, 21 L (même coefficient 0,06)")
off = []
for e_ in Q["b4"]["etapes"]:
    m_ = re.fullmatch(r"\$([\d{},]+)\\ \\text\{(kg|g)\} \\longrightarrow ([\d{},]+)\\ \\text\{€\}\$", e_)
    off.append(valeur("$" + m_[3] + "$") / (valeur("$" + m_[1] + "$") * GR[m_[2]]) * 1000)
V.ok(off == sorted(off) and len(set(off)) == 5 and off == [Fr("2.30"), Fr("2.45"), Fr("2.50"), Fr("2.60"), Fr("2.80")],
     "b4 : prix au kilogramme 2,30 < 2,45 < 2,50 < 2,60 < 2,80 (étapes dans l'ordre)")
V.ok([l_[1].split("= ")[1].split("$")[0] for l_ in FM.TABLES["b4_corrige"][1:]] == ["2{,}30", "2{,}45", "2{,}50", "2{,}60", "2{,}80"],
     "b4 : tableau de la figure dans le même ordre")
V.cle(Q["b5"], [Fr("3.5") * 3 == Fr("10.5"), Fr(27, 3) == 9, 3 * 100000 == 300000, 3 == 1, 5 * 3 == 8])
V.ok("(3.5,0) circle" in FIG["b5_corrige"] and all(r"{$%d$ km}" % (3 * k) in FIG["b5_corrige"] for k in range(1, 5)),
     "b5 : échelle graphique graduée 3, 6, 9, 12 km ; point à 3,5 cm")

# ================================================================ épreuve
V.titre("Épreuve : l'atelier confiture")
ctx = EXO["contexte"].replace(NB, " ")
V.ok(all(t_ in ctx for t_ in (r"$1$ kg de fraises", r"$750$ g de sucre", r"$4$ pots")), "contexte : 1 kg de fraises, 750 g de sucre, 4 pots")
V.vf(EQ["x1"], 2 * 750 == 1500)
V.ok(table_prop("x1_corrige", 750), "x1 : tableau 1 → 750, 2 → 1 500 (coefficient 750)")
V.cle(EQ["x2"], [6 * Fr("0.85") == Fr("5.10") and Fr("5.10") != Fr("4.20"), False, False, False])
V.ok(Fr("4.20") / 6 == Fr("0.70") and Fr("4.20") / 6 != Fr("0.85"), "x2 : le lot revient à 0,70 € le pot, pas 0,85 € : pas proportionnel")
V.saisies(EQ["x3"], sp.Integer(Fr("1.4") * 750))
V.ok(table_prop("x3_corrige", 750) and Fr("0.4") * 750 == 300, "x3 : 1 → 750, 0,4 → 300, 1,4 → 1 050")
G = [mesure(g_) for g_ in EQ["x4"]["gauche"]]
D_ = [mesure(d_) for d_ in EQ["x4"]["droite"]]
V.ok(appariements([[g_ * Fr(3, 4) == d_ for d_ in D_] for g_ in G]) == 1, "x4 : 240 g → 180 g ; 2 kg → 1,5 kg ; 1,2 kg → 900 g ; 6 kg → 4,5 kg ; un seul appariement")
V.ok([(mesure(g_), mesure(d_)) for g_, d_ in FM.FLECHES["x4_corrige"]] == list(zip(G, D_)) and Fr(750, 1000) == Fr("0.75"),
     "x4 : flèches de la figure (× 0,75)")
V.cle(EQ["x5"], [mesure(c_) == Fr("7.6") * 25 for c_ in EQ["x5"]["choix"]])
V.ok(table_prop("x5_corrige", 25), "x5 : 1 → 25, 7,6 → 190 (× 25)")
V.cle(EQ["x6"], [4 * Fr("3.5") == 14, 750 * Fr("3.5") == 2625, 750 * Fr("3.5") > 2500, 4 * Fr("3.5") == Fr("7.5"), 750 * Fr("3.5") == Fr("753.5")])
lig = [[tfr(v_) for v_ in l_] for l_ in FM.TABLES["x6_corrige"]]
V.ok(all(l_[1] == Fr("3.5") * l_[0] for l_ in lig), "x6 : tableau à trois lignes (fraises, sucre, pots), tout multiplié par 3,5")
V.saisies(EQ["x7"], sp.Integer(275 // 25))
V.ok(table_prop("x7_corrige", 25) and mesure(r"$2{,}75$ m") == 275, "x7 : 2,75 m = 275 cm ; 275 ÷ 25 = 11")
V.vf(EQ["x8"], Fr("5.70") / Fr("1.5") * Fr("2.5") == Fr("6.70"))
V.ok(table_prop("x8_corrige") and Fr("5.70") / 3 == Fr("1.90") and 5 * Fr("1.90") == Fr("9.50") and Fr("5.70") / Fr("1.5") == Fr("3.80"),
     "x8 : 0,5 kg → 1,90 € ; 2,5 kg → 9,50 € ; 1 kg → 3,80 €")

fin_figures()
V.ok("otGreen" not in FIG["a2_enonce"] and "1{,}15" not in FIG["a2_enonce"] and "1,15" not in FIG["a2_enonce"],
     "figure d'énoncé : sans vert et sans le prix d'un carnet")
V.fin()
