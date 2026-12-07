# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mesurer avec des fractions d’unité » (CE2, notion 354).

chaque ruban relu sur sa règle (unités entières, parts de l'unité suivante, fin entre deux traits) ;
intervalles comptés ; pliages recalculés ; pièges recalculés : traits comptés au lieu des intervalles, unités entières
oubliées ou unité commencée comptée, trait le plus proche pris pour la mesure.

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
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, \div, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


def colle(t_):
    r"""Grands nombres recollés : « 24\,306\,081 » -> « 24306081 » (pour relever les nombres entiers)."""
    return re.sub(r"(?<=\d)\\,(?=\d{3})", "", t_)


NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"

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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_)
                                                                                         or (e_.endswith(".") and not e_.endswith("$.")))],
     "étapes d'ordre : phrases terminées par un point, dans la formule si elle finit la phrase (jamais de point seul en début de ligne)")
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
QZ = V.QUIZ["quiz"]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"]
     and not any(bl.get("exercice") for bl in QZ), f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, "
                                                     "dans l'ordre du cours), sans épreuve de synthèse (CM2 → CE1)")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and types.count("vf") >= 1 and len(set(types)) >= 4, f"« {bl['titre']} » : 5 questions de 4 types au moins, dont un vrai-faux")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, f"vrai-faux : {vfs.count(True)} vrais et {vfs.count(False)} faux (2 et 2 au moins)")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS)


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def controle_nombres(inherents=(), libelle=""):
    """Les entiers des énoncés au-delà de 45 (grands nombres recollés) sont absents du cours, des exercices et de la fiche."""
    src = set(re.findall(NUM, colle(tout)))
    nq = {n_ for n_ in set(re.findall(NUM, colle(enonces))) if "{" not in n_ and int(n_) > 45}
    inh = {n_ for n_ in nq if re.fullmatch(r"[1-9]0*", n_)} | set(inherents)
    pris = sorted(nq - inh & src, key=int)
    V.ok(not pris, f"les {len(nq)} entiers au-delà de 45 des énoncés sont absents des sources {pris}"
                   + (f" ({libelle})" if libelle else " (nombres ronds à un seul chiffre non nul admis)"))


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
    ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
    V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
         f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
    V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")


# ================================================================ outils de calcul des vérifications (école)
FM = V.FIGM
REL = r"(=|<|>|\\neq)"


def val(e_):
    return valeur("$" + re.sub(r"\\ \\text\{[^{}]*\}", "", e_).rstrip(". ") + "$")


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, e_.rstrip(". "))
    if len(morceaux) < 3:
        return None
    try:
        vs = [val(m_) for m_ in morceaux[0::2]]
    except Exception:
        return None
    test = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, BS + "neq": lambda a, b: a != b}
    return all(test[o_](a, b) for o_, a, b in zip(morceaux[1::2], vs, vs[1:]))


def formules(t_):
    return re.findall(r"\$([^$]+)\$", t_)


def guillemets(t_):
    return re.findall(r"« ([^»]+) »", t_)


def entier(t_):
    r"""« $58\,213\,964$ » ou « 58 213 » -> 58213964."""
    return int(re.sub(r"[^\d]", "", norm(t_)))


def nombres(t_):
    """Entiers d'un texte, grands nombres recollés, dans l'ordre."""
    return [int(n_) for n_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", colle(t_))]


def diviseurs(n_):
    return [d_ for d_ in range(1, n_ + 1) if n_ % d_ == 0]


def scan_relations(minimum=20):
    """Chaque égalité ou inégalité des corrigés (hors erreur fréquente), des étapes et des schémas est recalculée."""
    V.titre("Égalités et inégalités écrites")
    fausses, n_rel = [], 0
    affirmations = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
    for q_ in V.QUESTIONS:
        for e_ in formules(q_["explication"].split("::: attention")[0]) + [f_ for s_ in q_.get("etapes", []) for f_ in formules(s_)]:
            r_ = relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((q_["id"], e_))
    for nom_, code_ in FIG.items():
        for t_ in textes(code_):
            for e_ in formules(t_):
                r_ = None if e_ in affirmations else relation(e_)
                if r_ is not None:
                    n_rel += 1
                    if not r_:
                        fausses.append((nom_, e_))
    V.ok(not fausses and n_rel >= minimum, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")


def interdits_enonces(interdits):
    """Aucun résultat demandé écrit dans les figures d'énoncé (nombres comparés en entier, mots en sous-chaîne)."""
    def present(code, i_):
        tx = " ".join(textes(code))
        if re.fullmatch(r"\d+", i_):
            return int(i_) in nombres(tx)
        return i_ in tx
    trouves = [(n_, i_) for n_, l_ in interdits.items() for i_ in l_ if present(FIG[n_], i_)]
    V.ok(not trouves and sorted(interdits) == sorted(n_ for n_ in FIG if n_.endswith("_enonce")),
         f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
# ---------------------------------------------------------------- outils propres au quiz 354
scan_relations(4)
BD = FM.BANDES
DR = FM.DROITES
RU = FM.RUBANS


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def longueur(t_):
    r"""« $2u+\dfrac{5}{8}u$ » -> Fraction(21, 8) ; « $\dfrac{3}{8}u$ » -> Fraction(3, 8)."""
    m_ = re.search(r"(?:(\d+)u\+)?\\dfrac\{(\d+)\}\{(\d+)\}u", t_)
    return Fr(int(m_.group(1) or 0)) + Fr(int(m_.group(2)), int(m_.group(3)))


def ecrit(lg, den):
    """Écriture « unités entières, puis fraction de l'unité suivante » d'une longueur, en parts de « den »."""
    e_, r_ = divmod(lg * den, den)
    assert r_.denominator == 1
    return int(e_), int(r_)


# ================================================================ quiz 1
# ---------------------------------------------------------------- aucun objet nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf)\b", " ", t_.replace("$", " ")))


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + [q_["enonce"], q_["explication"]]),
     "qcm et associer : aucun objet nommé A, B, C ou D, ni dans les choix ni dans l'énoncé ou le corrigé (le site donne déjà ces lettres aux boutons)")
_NOMS_FIG = [n_ for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer") for n_ in (q_.get("figure"), q_.get("figure_corrige")) if n_]
V.ok(not any(_lettres_ad(t_) for n_ in _NOMS_FIG for t_ in textes(FIG[n_])),
     f"qcm et associer : aucune lettre A, B, C ou D écrite dans les figures ({len(_NOMS_FIG)} figures relues)")

V.titre("Quiz 1 : fabriquer une règle et lire")
q = Q["y1"]
(n1, d1), = fr2(q["enonce"])
NOMS1 = {4: "quarts", 5: "cinquièmes", 8: "huitièmes", 10: "dixièmes"}
V.cle(q, [c_ == "Cinq %s d'unité" % NOMS1[d1] for c_ in q["choix"]])
V.ok(n1 == 5 and [(b_[0], len(b_[1])) for b_ in BD["y1_corrige"]] == [(d1, n1)] and "huit cinquièmes" in " ".join(q["choix"]).lower()
     and any("centimètre" in c_ for c_ in q["choix"]),
     f"y1 : {n1}/{d1} u = cinq huitièmes d'unité ; pièges : fraction renversée, unités et parts, centimètre")

q = Q["y2"]
plis = q["enonce"].count("en deux")
V.vf(q, 2 ** plis == 8 and "huitièmes" in q["enonce"])
V.ok([b_[0] for b_ in BD["y2_corrige"]] == [2 ** k_ for k_ in range(1, plis + 1)] and len({b_[2] for b_ in BD["y2_corrige"]}) == 1,
     f"y2 : {plis} plis en deux -> 2, 4, 8 parts égales (bandes de même longueur)")

q = Q["y3"]
R3 = RU["y3_enonce"]
app = [[longueur(d_) == lg for d_ in q["droite"]] for _l, lg in R3]
V.ok([l_ for l_, _g in R3] == [re.search(r"([E-H])$", g_).group(1) for g_ in q["gauche"]] and all(app[i_][i_] for i_ in range(4))
     and appariements(app) == 1 and R3 == RU["y3_corrige"] and DR["y3_enonce_regle"]["den"] == 8
     and all((lg * 8).denominator == 1 and 0 < lg < 2 for _l, lg in R3)
     and [ecrit(lg, 8) for _l, lg in R3] == [(1, 7), (1, 1), (0, 7), (0, 3)],
     f"y3 : rubans relus sur la règle en huitièmes : {[(l_, ecrit(lg, 8)) for l_, lg in R3]} ; appariement unique")
V.ok(sorted((lg for _l, lg in R3), reverse=True) == [lg for _l, lg in R3],
     "y3 : rubans rangés du plus long (en haut) au plus court : aucun trait de lecture ne traverse un autre ruban")

q = Q["y4"]
traits = nombres(q["enonce"])[2]
(a4, b4), = fr2(q["enonce"])
V.vf(q, Fr(a4, b4) == Fr(1, traits - 1))
V.ok(b4 == traits and FM.INTERVALLES["y4_corrige"] == traits - 1 and DR["y4_corrige"]["den"] == traits - 1 and DR["y4_corrige"]["kmax"] == traits - 1,
     f"y4 : {traits} traits -> {traits - 1} intervalles ; chaque part = 1/{traits - 1} u, pas 1/{traits}")

q = Q["y5"]
rep5 = nombres(q["enonce"])[0]
lg5 = rep5 + Fr(1, 4)


def juste5(c_):
    if c_.startswith("Sa longueur est"):
        return longueur(c_) == lg5
    if "plus de" in c_:
        a_, b_ = nombres(c_)[:2]
        return a_ < lg5 < b_
    if "quarts" in c_:
        return Fr(nombres(c_)[0], 4) == lg5
    raise ValueError(c_)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(RU["y5_corrige"] == [("", lg5)] and DR["y5_corrige_regle"]["den"] == 4 and DR["y5_corrige_regle"]["kmax"] == 16
     and sorted(longueur(c_) for c_ in q["choix"] if c_.startswith("Sa")) == [Fr(1, 4), lg5, lg5 + 1],
     f"y5 : {rep5}u + 1/4 u = {lg5 * 4} quarts ; pièges : unité commencée comptée ({lg5 + 1}), unités oubliées (1/4)")

# ================================================================ quiz 2
V.titre("Quiz 2 : tracer et encadrer")
q = Q["z1"]
(a1, b1), = fr2(q["enonce"])
pas1 = nombres(q["enonce"])[-1]
V.vf(q, "trait $0$" in q["enonce"] and "cinquièmes" in q["enonce"] and Fr(pas1, 5) == Fr(a1, b1))
V.ok(RU["z1_corrige"] == [("", Fr(a1, b1))] and DR["z1_corrige"]["den"] == 5, f"z1 : du trait 0, {pas1} cinquièmes = {a1}/{b1} u")

q = Q["z2"]
lg2 = longueur(q["enonce"])
e2, r2 = ecrit(lg2, 8)
ORD = {"premier": 1, "deuxième": 2, "troisième": 3, "quatrième": 4, "cinquième": 5, "sixième": 6, "septième": 7}


def arrivee(c_):
    m_ = re.match(r"Au (\w+) petit trait après le repère \$(\d)\$", c_)
    return int(m_.group(2)) + Fr(ORD[m_.group(1)], 8)


V.cle(q, [arrivee(c_) == lg2 for c_ in q["choix"]])
V.ok(RU["z2_corrige"] == [("", lg2)] and (e2, r2) == (2, 5) and sorted(arrivee(c_) for c_ in q["choix"]) == [lg2 - 2, lg2 - 1, lg2, lg2 + 1],
     f"z2 : {e2}u + {r2}/8 u ; pièges : unités oubliées, une unité de moins, une unité de trop")

q = Q["z3"]
E3 = q["etapes"]
lg3 = longueur(q["enonce"])
car = nombres(q["enonce"])[-1]
r3 = ecrit(lg3, 10)[1]
V.ok(car == 10 and nombres(E3[0]) == [car] and nombres(E3[2]) == [car] and nombres(E3[3])[0] == r3,
     f"z3 : unité = {car} carreaux ; une unité puis {r3} carreaux")
V.ok(RU["z3_corrige"] == [("", lg3)] and "trait $0$" in E3[1] and fr2(E3[3]) == [(ecrit(lg3, 10)[1], 10)],
     f"z3 : {10 * lg3} carreaux depuis le trait 0 ; étapes : unité, départ, unité entière, fraction")

q = Q["z4"]
(a4, b4), (c4, d4) = fr2(q["enonce"])[:2]
(p4, q4), = fr2(q["enonce"])[2:]
lg4 = RU["z4_corrige"][0][1]
V.vf(q, lg4 == Fr(p4, q4))
V.ok(Fr(a4, b4) < lg4 < Fr(c4, d4) and abs(lg4 - Fr(c4, d4)) < abs(lg4 - Fr(a4, b4)) and (p4, q4) == (c4, d4)
     and DR["z4_corrige_regle"]["den"] == 4 and [k_ for k_, _t in DR["z4_corrige_regle"]["points"]] == [a4, c4],
     f"z4 : la fin ({float(lg4)} u) tombe entre {a4}/4 et {c4}/4, plus près de {c4}/4 : Paul prend le trait le plus proche")

q = Q["z5"]
lg5 = RU["z5_enonce"][0][1]
e5, a5 = divmod(int(lg5 * 10), 10)
V.saisies(q, sp.Integer(a5))
V.ok(RU["z5_corrige"] == RU["z5_enonce"] and e5 == 1 and (lg5 * 10).denominator != 1 and lg5 * 10 - int(lg5 * 10) > Fr(1, 2)
     and [int(r_) for r_ in q["refusees"]] == [a5 + 1, 10 * e5 + a5] and DR["z5_enonce_regle"]["den"] == 10
     and [k_ for k_, _t in DR["z5_corrige_regle"]["points"]] == [10 * e5 + a5, 10 * e5 + a5 + 1] and DR["z5_enonce_regle"]["points"] == [],
     f"z5 : fin à {float(lg5)} u : 1u + {a5}/10 u < longueur < 1u + {a5 + 1}/10 u ; refusées : trait le plus proche ({a5 + 1}), dixièmes depuis 0 ({10 + a5})")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{5}{8}u$", r"plie en deux, puis encore en deux, puis encore en deux", r"$1u+\dfrac{7}{8}u$", r"$1u+\dfrac{1}{8}u$",
       r"compte $6$ traits", r"$3u+\dfrac{1}{4}u$", r"$\dfrac{4}{5}u$", r"$2u+\dfrac{5}{8}u$", r"$1u+\dfrac{7}{10}u$",
       r"sans atteindre le trait $\dfrac{2}{4}u$"]
DEJA = [r"1u+\dfrac{3}{4}u", r"1u+\dfrac{1}{4}u", r"1u+\dfrac{2}{4}u", r"2u+\dfrac{2}{4}u", r"1u+\dfrac{3}{8}u", r"2u+\dfrac{3}{4}u",
        r"1u+\dfrac{3}{10}u", r"2u+\dfrac{2}{10}u", r"2u+\dfrac{1}{5}u", r"2u+\dfrac{1}{4}u", r"1u+\dfrac{3}{5}u", r"1u+\dfrac{6}{10}u",
        r"1u+\dfrac{5}{10}u"]
controle_donnees(DON, DEJA, "13 longueurs des sources : 1u + 3/4 u, 2u + 3/4 u, 1u + 3/8 u, 2u + 1/5 u…")
controle_nombres()
interdits_enonces({"y3_enonce": ["dfrac", "u+"], "z5_enonce": ["dfrac", "8", "9"]})

# ================================================================ figures
fin_figures()
V.fin()
