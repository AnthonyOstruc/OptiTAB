# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Repérer, comparer et arrondir » (6e, notion 130).

Lectures d'abscisses (valeur d'un intervalle relue dans les données des figures), comparaisons et rangements,
encadrements et intercalations, arrondis « au plus proche » (demi vers le haut) et troncatures, sommes exactes et
ordres de grandeur, tout en nombres décimaux exacts ; appariements uniques ; données absentes du cours, des
exercices et de la fiche ; jamais « brevet » avant la 3e.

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
from decimal import Decimal as Dc, ROUND_HALF_UP, ROUND_DOWN


def arrondi(v, pas):
    return Dc(v).quantize(Dc(pas), rounding=ROUND_HALF_UP)


def tronque(v, pas):
    return Dc(v).quantize(Dc(pas), rounding=ROUND_DOWN)


def dec(s_):
    """« $18{,}075$ » → Decimal('18.075')."""
    return Dc(norm(s_).replace("{,}", ".").replace(",", "."))


# --- données absentes des sources
controle_donnees([r"13{,}08", r"5{,}099", r"5{,}109", r"12{,}736", r"2{,}409", r"2{,}499", r"9{,}274", r"5{,}48", r"0{,}596",
                  r"47{,}352", r"4{,}95", r"11{,}2", r"7{,}89", r"24{,}04", r"18{,}07", r"18{,}075", r"17{,}96", r"18{,}69",
                  r"91{,}495", r"18{,}695"],
                 [r"15{,}382", r"8{,}463", r"23{,}186", r"6{,}25", r"2{,}64", r"3{,}98 + 12{,}3 + 5{,}15", r"31{,}45", r"4{,}738"],
                 "15,382, 8,463, 23,186, 6,25, 2,64, 3,98 + 12,3 + 5,15, 31,45, 4,738")

# ================================================================ quiz 1
V.titre("Quiz 1 : repérer, comparer, encadrer")
a, b, n_, xA = POINTS["a1"]
pas1 = Fr(b - a, n_)
V.cle(Q["a1"], [valeur(c_) == a + 3 * pas1 for c_ in Q["a1"]["choix"]])
V.ok(pas1 == Fr(1, 5) and abs(xA - float(a + 3 * pas1)) < 1e-12 and "pas=.2" not in "" and a + 3 * Fr(1, 10) == valeur(Q["a1"]["choix"][1]),
     "a1 : intervalle (3 − 2) ÷ 5 = 0,2 ; A à 3 intervalles de 2 : 2,6 (point de la figure) ; 2,3 = erreur « 0,1 par intervalle »")
V.vf(Q["a2"], Dc("13.08") < Dc("13.2"))
et = [dec(e_) for e_ in Q["a3"]["etapes"]]
V.ok(et == sorted(et) and len(set(et)) == 5, "a3 : étapes données dans l'ordre croissant (5,099 < 5,1 < 5,109 < 5,19 < 5,9), toutes différentes")
V.saisies(Q["a4"], sp.Rational(1274, 100))
V.ok(tronque("12.736", "0.01") == Dc("12.73") and tronque("12.736", "0.01") + Dc("0.01") == Dc("12.74") and Dc("12.73") < Dc("12.736") < Dc("12.74"),
     "a4 : 12,73 < 12,736 < 12,74")
V.cle(Q["a5"], [Dc("2.4") < dec(c_) < Dc("2.5") for c_ in Q["a5"]["choix"]])

# ================================================================ quiz 2
V.titre("Quiz 2 : arrondir et estimer")
V.cle(Q["b1"], [dec(c_) == arrondi("9.274", "0.1") for c_ in Q["b1"]["choix"]])
V.ok(tronque("9.274", "0.1") == Dc("9.2") and arrondi("9.274", "0.01") == Dc("9.27") and arrondi("9.274", "1") == 9,
     "b1 : 9,2 = troncature, 9,27 = arrondi au centième, 9 = arrondi à l'unité (leurres)")
V.vf(Q["b2"], arrondi("5.48", "1") == 6)
V.ok(arrondi("5.48", "1") == 5 and arrondi(arrondi("5.48", "0.1"), "1") == 6, "b2 : arrondi 5 ; arrondir en deux fois donnerait 6")
V.saisies(Q["b3"], sp.Rational(60, 100))
V.ok(arrondi("0.596", "0.01") == Dc("0.60"), "b3 : 0,596 ≈ 0,60 au centième (retenue)")
q = Q["b4"]
res = {"arrondi à l'unité": arrondi("47.352", "1"), "arrondi au dixième": arrondi("47.352", "0.1"),
       "arrondi au centième": arrondi("47.352", "0.01"), "tronqué au dixième": tronque("47.352", "0.1")}
G = [res[g_] for g_ in q["gauche"]]
D_ = [dec(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "b4 : 47 ; 47,4 ; 47,35 ; 47,3 ; un seul appariement")
prix = [Dc("4.95"), Dc("11.2"), Dc("7.89")]
tot = sum(prix)
og = sum(arrondi(p_, "1") for p_ in prix)
V.cle(Q["b5"], [og == 24, tot == Dc("24.04"), abs(Dc("240.4") - og) <= 3, tot <= 24, tot <= 30 and og + 3 <= 30])
V.ok(tot == Dc("24.04") and og == 24, "b5 : total exact 24,04 ; ordre de grandeur 5 + 11 + 8 = 24")

# ================================================================ épreuve
V.titre("Épreuve : le concours de lancer")
L = {"Noé": Dc("18.07"), "Maya": Dc("18.7"), "Sacha": Dc("17.96"), "Lou": Dc("18.075"), "Adam": Dc("18.69")}
V.ok(all(norm(f"{k_} ${str(v_).replace('.', '{,}')}$") in norm(EXO["contexte"]) for k_, v_ in L.items()), "contexte : les cinq lancers")
V.cle(EQ["x1"], [c_ == max(L, key=L.get) for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], L["Lou"] > L["Noé"])
a, b, n_, xP = POINTS["x3"]
V.saisies(EQ["x3"], sp.Rational(1804, 100))
V.ok(Fr(b - a).limit_denominator(1000) / n_ == Fr(1, 100) and abs(xP - 18.04) < 1e-12, "x3 : intervalle 0,01, P à 4 intervalles de 18 : 18,04")
q = EQ["x4"]
regle = {"au dixième": "0.1", "au centième": "0.01", "à l'unité": "1"}
G = []
for g_ in q["gauche"]:
    nom = g_.split(",")[0]
    r_ = [v_ for k_, v_ in regle.items() if g_.endswith(k_)][0]
    G.append(arrondi(L[nom], r_))
D_ = [dec(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "x4 : 18,0 ; 18,08 ; 19 ; 18,1 ; un seul appariement")
V.ok(tronque(L["Sacha"], "0.1") == Dc("17.9") and arrondi(L["Sacha"], "0.1") == Dc("18.0"), "x4 : 17,96 tronqué 17,9 mais arrondi 18,0")


def encadrement(c_):
    a_, m_, b_ = [dec(t_) for t_ in norm(c_).split("<")]
    return a_ < m_ < b_


V.cle(EQ["x5"], [encadrement(c_) for c_ in EQ["x5"]["choix"]])
og = sum(arrondi(v_, "1") for v_ in L.values())
V.saisies(EQ["x6"], sp.Integer(int(og)))
V.ok(og == 92 and sum(L.values()) == Dc("91.495"), "x6 : 18 + 19 + 18 + 18 + 19 = 92 ; somme exacte 91,495")
V.cle(EQ["x7"], [dec(c_) == sum(L.values()) for c_ in EQ["x7"]["choix"]])
V.ok(sorted(abs(dec(c_) - og) for c_ in EQ["x7"]["choix"])[0] < 1 and all(abs(dec(c_) - og) > 80 for c_ in EQ["x7"]["choix"][1:]),
     "x7 : seul 91,495 est proche de 92 ; les autres en sont loin (virgule déplacée)")
V.vf(EQ["x8"], arrondi(L["Noé"], "0.1") == arrondi(L["Lou"], "0.1") and L["Noé"] == L["Lou"])
V.ok(arrondi(L["Noé"], "0.1") == arrondi(L["Lou"], "0.1") == Dc("18.1") and L["Lou"] - L["Noé"] == Dc("0.005"),
     "x8 : arrondis égaux (18,1) mais valeurs exactes différentes de 0,005 m")

fin_figures()
V.ok("milieu $9{,}25$" in FIG["b1_corrige"] and "milieu $5{,}5$" in FIG["b2_corrige"] and "milieu $0{,}595$" in FIG["b3_corrige"],
     "b1, b2, b3 : le milieu de l'encadrement est marqué")
V.fin()
