# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Dissolution, solubilité et miscibilité » (physique-chimie 5e, notion 552).

Les figures gardent leurs données (D) : pesées identiques avant et après une dissolution, masse du soluté = différence
des pesées, masse maximale = solubilité × volume et reste au fond (sel 360 g/L, sucre 2 000 g/L), dépôt dessiné dans le
seul bécher saturé, masse d'un volume d'huile (0,92 g/mL), huile d'olive (0,91 g/mL) moins « lourde » que la saumure
(1,05 g/mL, cohérent avec 120 g de sel dans 1 500 g d'eau), sirop d'érable au fond avant agitation. Toutes les égalités
chiffrées des énoncés, choix, corrigés et figures sont recalculées. Données absentes du cours, des exercices et de la
fiche ; aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
D, GEOM = FM.D, FM.GEOM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def calc(tex):
    """Valeur d'une expression purement chiffrée (+, −, ×, ÷, parenthèses), sinon None."""
    t_ = tex.replace("{,}", ".").replace("~", "").replace(BS + ",", "").replace(BS + "times", "*").replace(BS + "div", "/")
    t_ = t_.replace("−", "-").strip()
    if not t_ or not re.fullmatch(r"[\d.\s+\-*/()]+", t_):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", t_), {"Fr": Fr})


def egalites(texte):
    """Formules à au moins deux membres chiffrés : (formule, tous égaux ?)."""
    for m_ in formules(texte):
        if "=" in m_:
            vals = [v_ for v_ in (calc(p_) for p_ in m_.split("=")) if v_ is not None]
            if len(vals) >= 2:
                yield m_, all(v_ == vals[0] for v_ in vals)


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


def rat(v_):
    f_ = Fr(str(v_))
    return sp.Rational(f_.numerator, f_.denominator)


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
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


lettres = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = [q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
        t_ += textes_fig(q_.get("figure") or "") + textes_fig(q_["figure_corrige"])
        if any(lettres_ad(x_) for x_ in t_):
            lettres.append(q_["id"])
V.ok(not lettres, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {lettres}")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
V.ok({q_["type"] for q_ in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions sont présents")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_554.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_492.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P7[0:3], P7[3:7]],
     "5e : 2 quiz de cours (3 + 4 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties")
ordre_p = [P7.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(7)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les sept parties {ordre_p}")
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
    if re.fullmatch(r"[^\W\d_]+([ '’-][^\W\d_]+)*", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Nour", "engrais", "arrosoir", "Margaux", "Ilyes", "carafe", "Elio", "Joseph", "abeilles", "Tiago", "bonhomme de neige",
           "bougie", "gouttière", "Alice", "citronnade", "Kenza", "tournesol", "Hana", "érable", "Rose", "tisane", "Mathis", "saumure",
           "olives", "jatte", "$268$", "$480$", "$517$", "$1{,}2$", "$6$", "$75$", "$1~500$", "$120$", "$600$", "$1{,}05$", "$0{,}91$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Hugo", "Lou", "Tom", "Zoé", "pâtes", "aquarium", "vinaigrette", "café", "pétrole", "menthe", "soupe", "beurre",
        "chocolat", "glaçon", "$250$", "$35$", "$230$", "$96$"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (pâtes, aquarium, vinaigrette…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 12 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : soluté, solvant, masse et solubilité")
q = Q["a1"]
V.cle(q, [True, False, False, False])
V.ok(not any(t_ in FIG["a1_enonce"] for t_ in ("solvant", "soluté", "solution")) and
     all(t_ in FIG["a1_corrige"] for t_ in ("solvant", "soluté", "solution")), "a1 : énoncé sans les mots attendus, corrigé avec")
q = Q["a2"]
V.vf(q, False)
m2 = D["a2"]["m"]
V.ok(FIG["a2_enonce"].count(f"${m2}$ g") == 1 and "? g" in FIG["a2_enonce"] and FIG["a2_corrige"].count(f"${m2}$ g") == 2,
     "a2 : énoncé avec la seule pesée d'avant ; corrigé : même masse avant et après (conservation)")
q = Q["a3"]
d3 = D["a3"]
V.saisies(q, rat(d3["sol"] - d3["eau"]))
V.ok(d3["sol"] - d3["eau"] == 37 == GEOM["a3"] and all(t_ in q["refusees"] for t_ in ("517", str(d3["sol"] + d3["eau"]), "480")),
     "a3 : 517 − 480 = 37 g ; pièges « eau sucrée », « somme » et « eau seule » refusés")
q = Q["a4"]
d4 = D["a4"]
mmax4 = Fr(FM.SOLU["sel"] * d4["v"], 1000)
cles4 = [("disparu", "non saturée"), ("au-dessus", "saturée"), ("restés au fond", "en trop"), ("sable", "insoluble")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles4, q["gauche"], q["droite"])) and "non" not in q["droite"][1],
     "a4 : tout dissous → non saturée, liquide au-dessus du dépôt → saturée, grains au fond → soluté en trop, sable → insoluble")
V.ok(d4["peu"] < mmax4 < d4["beaucoup"] and GEOM["a4"] == d4["beaucoup"] - mmax4,
     f"a4 : {d4['peu']} g < {mmax4} g (tout se dissout) < {d4['beaucoup']} g ({d4['beaucoup'] - mmax4} g au fond)")
V.ok(FIG["a4_enonce"].count(BS + "fill[otInk!8]") == 1, "a4 : un dépôt de sel dans le seul bécher saturé")
V.ok(not any(t_ in FIG["a4_enonce"] for t_ in ("saturée", "insoluble", "en trop")), "a4 : énoncé sans les noms")
q = Q["a5"]
d5 = D["a5"]
mx5 = Fr(str(d5["s"])) * Fr(str(d5["v"]))
V.cle(q, [mx5 == 2400, d5["m"] <= mx5, d5["m"] - mx5 == 600, True, not d5["m"] > mx5])
V.ok(GEOM["a5"] == (2400, 600) and d5["s"] == 2000, "a5 : 2 000 × 1,2 = 2 400 g au plus ; 3 000 − 2 400 = 600 g au fond (sucre à 20 °C)")
V.ok("$2~400$" not in FIG["a5_enonce"] and "$600$" not in FIG["a5_enonce"], "a5 : énoncé sans la réponse")

# ================================================================ quiz 2
V.titre("Quiz 2 : dissoudre plus vite, fondre, mélanger deux liquides")
q = Q["b1"]
V.cle(q, [True, False, False, False])
V.ok(not any(t_ in FIG["b1_enonce"] for t_ in ("dissolution", "fusion")) and FIG["b1_corrige"].count("fusion") == 3
     and FIG["b1_corrige"].count("dissolution") == 1, "b1 : énoncé sans la réponse ; corrigé : une dissolution et trois fusions")
q = Q["b2"]
V.vf(q, True)
V.ok(FIG["b2_enonce"].count(f"${D['b2']['m']}$ g") == 2, "b2 : même masse de sucre dans les deux verres")
q = Q["b3"]
d3b = D["b3"]
m3b = Fr(d3b["v"]) * Fr(str(d3b["k"]))
V.saisies(q, rat(m3b))
V.ok(m3b == 69 == GEOM["b3"] and d3b["k"] == FM._c.M_ML["huile"] and all(t_ in q["refusees"] for t_ in ("75", "81,5", "0,92")),
     "b3 : 75 × 0,92 = 69 g ; pièges « 1 g par mL », « 75 ÷ 0,92 » et « 0,92 » refusés")
V.ok("? g" in FIG["b3_enonce"] and "$69$" not in FIG["b3_enonce"], "b3 : énoncé sans la réponse")
q = Q["b4"]
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Verser", "Boucher", "Agiter", "Laisser"], "b4 : verser, boucher, agiter, laisser reposer")
c4 = FIG["b4_corrige"]
V.ok(c4.find(BS + "fill[" + FM.SIROP_E + "]") < c4.find(BS + "fill[" + FM.EAU + "]") and FIG["b4_enonce"].count("otGreen") == 0,
     "b4 : avant d'agiter, le sirop d'érable (plus « lourd ») est au fond du tube ; énoncé sans l'ordre")
q = Q["b5"]
V.cle(q, [False, True, False, True, False])
V.ok("au-dessus" not in FIG["b5_enonce"] and "au-dessus" in FIG["b5_corrige"], "b5 : énoncé sans la réponse")

# ================================================================ épreuve
V.titre("Épreuve : les olives en saumure")
X = D["x"]
q = EQ["x1"]
V.cle(q, [True, False, False, False])
q = EQ["x2"]
V.saisies(q, rat(X["eau"] + X["sel"]))
V.ok(GEOM["x2"] == 1620 and X["eau"] == 1000 * X["v"] and all(t_ in q["refusees"] for t_ in ("1500", "120", "1380")),
     "x2 : 1,5 L d'eau = 1 500 g ; 1 500 + 120 = 1 620 g ; pièges 1 500, 120 et 1 500 − 120 refusés")
q = EQ["x3"]
mx = Fr(str(X["s"])) * Fr(str(X["v"]))
V.saisies(q, rat(X["recette"] - mx))
V.ok(mx == 540 and GEOM["x3"] == (540, 60) and X["sel"] < mx < X["recette"] and all(t_ in q["refusees"] for t_ in ("540", "240", "0")),
     "x3 : 360 × 1,5 = 540 g ; 120 g se dissolvent, 600 − 540 = 60 g au fond ; pièges refusés")
q = EQ["x4"]
V.cle(q, [True, True, True, False, False])
q = EQ["x5"]
V.vf(q, True)
q = EQ["x6"]
V.cle(q, [X["olive"] < X["saumure"], X["olive"] > X["saumure"], False, False])
w = Fr(X["sel"], X["eau"] + X["sel"])
V.ok(abs(1 + 0.7 * float(w) - X["saumure"]) < 0.01 and GEOM["x6"],
     f"x6 : saumure à {float(w) * 100:.1f} % de sel ≈ {1 + 0.7 * float(w):.3f} g/mL, huile d'olive 0,91 g/mL : l'huile au-dessus")
V.ok(FIG["x_contexte"].count(BS + "fill[" + FM.HUILE + "]") == 1, "contexte : le bocal est encore vide (la place de l'huile n'est pas montrée)")
q = EQ["x7"]
cles7 = [("disparu", "évaporer"), ("fond", "dissolution"), ("tiède", "Chauffer"), ("huile", "au-dessus")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles7, q["gauche"], q["droite"])),
     "x7 : disparu → évaporation, « fond » → dissolution, eau tiède → plus vite, huile → au-dessus")
q = EQ["x8"]
V.vf(q, not X["recette"] > mx)

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")

V.fin()
