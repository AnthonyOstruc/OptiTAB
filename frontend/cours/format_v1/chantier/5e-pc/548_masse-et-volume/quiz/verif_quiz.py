# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Masse et volume » (physique-chimie 5e, notion 548).

Les figures gardent leurs données (D) et ce qu'elles dessinent (GEOM) : conversions recalculées ; lectures
d'éprouvette relues sur les graduations dessinées (niveau du bas du ménisque, écart entre deux traits) ; V2 − V1 ;
surface des objets immergés ≈ montée du niveau × largeur intérieure ; cubes dessinés identiques ; masses des cubes
(côté³ × masse de 1 cm³) ; proportionnalité ; tare. Toutes les égalités chiffrées des énoncés, choix, corrigés et
figures sont recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
question à boutons lettrés ; jamais « brevet » avant la 3e.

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
UNITES = {"t": ("m", 10 ** 6), "kg": ("m", 1000), "g": ("m", 1), "mg": ("m", Fr(1, 1000)),
          "L": ("v", 1000), "cL": ("v", 10), "mL": ("v", 1), "cm$^3$": ("v", 1), "dm$^3$": ("v", 1000)}


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def num(tex):
    """Nombre écrit en LaTeX ($1~350$, $0{,}25$, $7{,}5$) → fraction exacte."""
    t_ = tex.replace("$", "").replace("{,}", ".").replace("~", "").replace(BS + ",", "").strip()
    return Fr(t_)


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


def grandeur(t_):
    """« $0{,}4$ L de lait » → (nature, valeur dans l'unité de base : g ou mL)."""
    m_ = re.match(r"\s*(\$[^$]+\$)\s*(cm\$\^3\$|dm\$\^3\$|mg|kg|cL|mL|g|L|t)(?!\w)", t_)
    nat, f_ = UNITES[m_.group(2)]
    return nat, num(m_.group(1)) * f_


def aire(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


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
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_550.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_488.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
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
    if re.fullmatch(r"[^\W\d_]+( [^\W\d_]+)*", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Yanis", "Chloé", "Adam", "Emma", "Maëlle", "Léna", "Inaya", "Tom", "Lina", "Rayan", "melon", "gourde", "figurine",
           "crêpes", "aluminium", "cuivre", "lait", "savon", "karité", "étoile", "$1{,}35$", "$75$", "$78$", "$0{,}4$",
           "$103$", "$31{,}6$", "$106$", "$148$", "$54$", "$72$", "$480$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Hugo", "Inès", "Lou", "Nathan", "Sacha", "caillou", "billes", "gouttes", "pâte à modeler", "plumes", "perle", "miel"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (caillou, billes, gouttes…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 40 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : la masse, le volume et leur mesure")
q = Q["a1"]
g1 = Fr(str(D["a1"])) * 1000
V.cle(q, [num(c_.replace(" g", "")) == g1 for c_ in q["choix"]])
V.ok(f"${FM.fr(D['a1'], 2)}$ kg" in FIG["a1_enonce"] and f"${FM.fr(D['a1'], 2)}$ kg" in q["enonce"] and g1 == 1350,
     "a1 : 1,35 kg affiché (énoncé = figure) ; 1,35 × 1 000 = 1 350 g")
q = Q["a2"]
dit2 = num(formules(q["enonce"])[1])
V.vf(q, D["a2"] * 10 == dit2)
V.ok(f"${D['a2']}$ cL" in q["enonce"] and f"${D['a2']}$ cL" in FIG["a2_enonce"], "a2 : 75 cL = 750 mL = 750 cm³ (1 cL = 10 mL)")
q = Q["a3"]
g3 = GEOM["a3_enonce"]
lu3 = g3["vmin"] + round(g3["niveau"] / g3["k"], 6)
pas3 = (g3["nombres"][1] - g3["nombres"][0]) / (len([t_ for t_ in g3["traits"] if g3["nombres"][0] <= t_ <= g3["nombres"][1]]) - 1)
V.saisies(q, sp.Integer(round(lu3)))
V.ok(lu3 == D["a3"]["v"] == 38 and pas3 == 2 and g3 == GEOM["a3_corrige"] and "38" not in " ".join(textes_fig("a3_enonce")),
     f"a3 : bas du ménisque dessiné à {lu3} mL ; {pas3} mL entre deux traits ; énoncé sans la valeur")
V.ok("34" in q["refusees"] and (lu3 - 30) / 2 == 4, "a3 : piège « 1 mL par trait » (30 + 4 = 34) refusé")
q = Q["a4"]
v1, v2 = D["a4"]
V.cle(q, [v2 - v1 == 16, True, v2 - v1 == 78, False, True])
s4 = sum(aire(p_) for p_ in GEOM["a4"])
attendu4 = (v2 - v1) * FM.K * 2 * FM.DEMI
V.ok(abs(s4 / attendu4 - 1) < 0.1 and max(y_ for p_ in GEOM["a4"] for _, y_ in p_) < v1 * FM.K,
     f"a4 : figurine de surface {s4:.3f} cm² ≈ montée {v2 - v1} mL × {FM.K} × {2 * FM.DEMI} = {attendu4:.3f} cm², entièrement immergée")
V.ok(f"$V_1 = {v1}$" in FIG["a4_enonce"] and f"$V_2 = {v2}$" in FIG["a4_enonce"] and f"{v2 - v1}$ cm" not in FIG["a4_enonce"],
     "a4 : V1 et V2 lus sur la figure ; le volume de la figurine n'y est pas")
q = Q["a5"]
G5, D5 = [grandeur(g_) for g_ in q["gauche"]], [grandeur(d_) for d_ in q["droite"]]
app5 = [[g_ == d_ for d_ in D5] for g_ in G5]
V.ok(all(app5[i][i] for i in range(4)) and sum(map(sum, app5)) == 4, f"a5 : conversions recalculées, appariement unique {G5}")
V.ok(all(q_ in FIG["a5_enonce"] for _, q_, _ in D["a5"]) and [g_.split("$")[1] for g_ in q["gauche"]] == [q_.split("$")[1] for _, q_, _ in D["a5"]],
     "a5 : quantités de l'énoncé = carte de la recette")
V.ok({n_ for n_, _ in G5} == {"m", "v"} and all(G5[i][0] == D5[i][0] for i in range(4)), "a5 : masses avec masses, volumes avec volumes")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer la masse et le volume")
q = Q["b1"]
c1 = D["b1"]["cote"]
vol1 = c1 ** 3
m1 = [round(vol1 * r_, 1) for _, r_ in D["b1"]["cubes"]]
V.cle(q, [len(set(GEOM["b1"])) == 1 and len(set(m1)) == 3, len(set(m1)) == 1, False, False])
V.ok(vol1 == 8 and m1 == [5.6, 21.6, 71.7] and all(f"${FM.fr(m_)}$ g" in FIG["b1_enonce"] for m_ in m1) and len(set(GEOM["b1"])) == 1,
     f"b1 : trois cubes dessinés identiques, 2³ = 8 cm³ ; masses 8 × 0,7 ; 8 × 2,7 ; 8 × 8,96 = {m1}")
q = Q["b2"]
V.vf(q, False)
V.ok(FIG["b2_enonce"].count(f"${D['b2']}$ g") == 1 and FIG["b2_corrige"].count(f"${D['b2']}$ g") >= 3 and "?" in FIG["b2_enonce"],
     "b2 : même masse avant et après (12 g deux fois dans le corrigé) ; énoncé sans la masse de la boule")
q = Q["b3"]
v0, m0, vb = D["b3"]
V.saisies(q, sp.Rational(m0 * vb, v0))
V.ok(Fr(m0 * vb, v0) == Fr(515, 2) and "257{,}5" not in FIG["b3_enonce"], "b3 : 103 × 250 ÷ 100 = 257,5 g ; énoncé sans la réponse")
q = Q["b4"]
d4 = D["b4"]
m100 = Fr(str(d4["m"])) * 100 / d4["v"]
nom4 = [n_ for n_, m_ in d4["table"] if m_ == m100]
V.ok(m100 == 79 and nom4 == ["éthanol"] and f"${d4['v']}$ mL" in q["etapes"][0] and "{,}".join(str(d4["m"]).split(".")) in q["etapes"][1]
     and "79" in q["etapes"][2] and nom4[0] in q["etapes"][3], f"b4 : 31,6 × 100 ÷ 40 = {m100} g → {nom4} (seule valeur du tableau)")
V.ok(all(f"${m_}$ g" in FIG["b4_enonce"] for _, m_ in d4["table"]) and "éthanol" in q["enonce"],
     "b4 : tableau de la figure = liquides de l'énoncé")
q = Q["b5"]
d5 = D["b5"]
h5 = d5["total"] - d5["becher"]
V.cle(q, [True, h5 == d5["total"], h5 == 46, Fr(D["huile"] * d5["v"], 100) == d5["v"], True])
V.ok(h5 == 46 == Fr(D["huile"] * d5["v"], 100), "b5 : 106 − 60 = 46 g = 50 mL × 92 g / 100 mL (huile)")

# ================================================================ épreuve
V.titre("Épreuve : l'atelier savon de Lina")
X = D["x"]
q = EQ["x1"]
V.cle(q, [True, X["beurre"] - X["bol"] == X["beurre"], False, False])
V.ok(f"${X['bol']}$ g" in FIG["x_contexte"] and X["beurre"] - X["bol"] == 2, "x1 : bol 148 g sur la figure ; sans la tare, 150 − 148 = 2 g de beurre")
q = EQ["x2"]
V.vf(q, Fr(str(X["recette"])) * 1000 == 200)
q = EQ["x3"]
g3 = GEOM["x_contexte"]
lu = g3["vmin"] + round(g3["niveau"] / g3["k"], 6)
V.saisies(q, sp.Integer(round(lu)))
V.ok(lu == 186 == D["x3"]["v"] and g3 == GEOM["x3_corrige"] and g3["nombres"] == [160, 170, 180, 190, 200]
     and len(g3["traits"]) == 21 and "186" not in " ".join(textes_fig("x_contexte")),
     "x3 : bas du ménisque à 186 mL, traits tous les 2 mL, nombres tous les 10 ; contexte sans la valeur")
V.ok("183" in q["refusees"] and 200 - lu == 14, "x3 : piège « 1 mL par trait » refusé ; il manque 14 mL")
q = EQ["x4"]
w1, w2, n4 = D["x4"]
V.saisies(q, sp.Integer((w2 - w1) // n4))
s4 = sum(aire(p_) for p_ in GEOM["x4"])
att4 = (w2 - w1) * FM.K * 2 * FM.DEMI
V.ok((w2 - w1) % n4 == 0 and abs(s4 / att4 - 1) < 0.1 and len(GEOM["x4"]) == n4 and max(y_ for p_ in GEOM["x4"] for _, y_ in p_) < w2 * FM.K,
     f"x4 : (72 − 54) ÷ 3 = 6 ; {n4} étoiles de surface totale {s4:.3f} cm² ≈ {att4:.3f} cm², sous l'eau")
q = EQ["x5"]
V.cle(q, [num(c_.replace(" g", "")) == X["pain"] if c_.startswith("$") and c_.endswith(" g") else False for c_ in q["choix"]])
V.ok(X["pain"] // X["savons"] == 80 and X["pain"] * X["savons"] == 2880, "x5 : pièges 480 ÷ 6 = 80 g (un savon) et 480 × 6 = 2 880 g")
q = EQ["x6"]
m6 = Fr(D["huile"], 100) * X["fois"] * Fr(str(X["recette"])) * 1000
V.saisies(q, sp.Integer(m6))
V.ok(m6 == 552, "x6 : 3 × 0,2 L = 600 mL ; 600 × 92 ÷ 100 = 552 g")
q = EQ["x7"]
m7 = Fr(D["huile"], 100) * 200
V.vf(q, m7 == 200)
V.ok(m7 == 184 and f"${int(m7)}$ g" in FIG["x7_corrige"], "x7 : 200 mL d'huile = 184 g, pas 200 g")
q = EQ["x8"]
pas8 = (g3["nombres"][1] - g3["nombres"][0]) / 5
V.cle(q, [True, pas8 == 1, True, True, False])
V.ok(pas8 == 2, "x8 : sur l'éprouvette dessinée, deux traits voisins sont séparés de 2 mL")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok("1~350" not in FIG["a1_enonce"] and "750" not in FIG["a2_enonce"] and "16$" not in FIG["a4_enonce"] and "400" not in FIG["a5_enonce"]
     and "8$ cm" not in FIG["b1_enonce"] and "46" not in FIG["b5_enonce"],
     "les figures des énoncés ne donnent pas la réponse")

V.fin()
