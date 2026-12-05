# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les fractions, du tout au nombre » (CM2, notion 293).

Chaque fraction lue sur une bande est recomptée, chaque décomposition et chaque encadrement recalculés, les pas des
graduations comptés, les mesures avec l'unité u refaites ; les distracteurs et les réponses refusées sont expliqués
par l'erreur qu'ils représentent ; ordre unique (chaque étape reprend la précédente), appariement unique ; bandes,
graduations et tableaux relus sur les figures ; données absentes du cours, des exercices et de la fiche ;
figures d'énoncé sans la réponse ; jamais « brevet ».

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

scan_relations(30)
BD = FM.BANDES


def colorees(b_):
    """(parts, parts colorées) d'une bande enregistrée."""
    return b_[0], len(b_[1])


def fr_choix(c_):
    r"""« $\dfrac{14}{5}\,u$ » -> Fraction(14, 5)."""
    m_ = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}(?:\\,u)?\$", c_)
    return Fr(int(m_.group(1)), int(m_.group(2)))


def encadrement_juste(c_):
    r"""« $a < \dfrac{p}{q} < b$ » ou « $a \leq … < b$ » : juste ET bornes consécutives."""
    m_ = re.fullmatch(r"\$(\d+) (<|\\leq) \\dfrac\{(\d+)\}\{(\d+)\} < (\d+)\$", c_)
    a_, op, f_, b_ = int(m_.group(1)), m_.group(2), Fr(int(m_.group(3)), int(m_.group(4))), int(m_.group(5))
    bas = a_ < f_ if op == "<" else a_ <= f_
    return b_ == a_ + 1 and bas and f_ < b_


# ================================================================ quiz 1
V.titre("Quiz 1 : lire, regrouper et encadrer")
q = Q["g1"]
n1, k1 = FM.G1
V.cle(q, [fr_choix(c_) == Fr(k1, n1) for c_ in q["choix"]])
V.ok([colorees(b_) for b_ in BD["g1_enonce"]] == [(n1, k1)] == [colorees(b_) for b_ in BD["g1_corrige"]]
     and sorted(BD["g1_enonce"][0][1]) == list(range(k1)), "g1 : bande de 10 parts égales, 7 colorées (énoncé = corrigé)")
V.ok([fr_choix(c_) for c_ in q["choix"][1:]] == [Fr(n1, k1), Fr(k1, n1 - k1), Fr(n1 - k1, n1)],
     "g1 : pièges = fraction renversée (10/7), colorées sur blanches (7/3), partie blanche (3/10)")

q = Q["g2"]
a2, b2 = FM.G2
V.vf(q, Fr(1, a2) > Fr(1, b2))
V.ok([colorees(b_) for b_ in BD["g2_corrige"]] == [(a2, 1), (b2, 1)] and BD["g2_corrige"][0][2] == BD["g2_corrige"][1][2]
     and nombres(q["enonce"])[:2] == [a2, b2], "g2 : deux bandes de même longueur (même unité), un neuvième et un quart colorés")

q = Q["g3"]
d3, e3 = FM.G3
V.saisies(q, sp.Integer(d3 * e3))
V.ok([int(r_) for r_ in q["refusees"]] == [e3 + d3, e3, (e3 - 1) * d3, (e3 + 1) * d3],
     "g3 : refusées = 13 (6 + 7), 6 (l'entier recopié), 35 (une unité de moins), 49 (une unité de trop)")
V.ok([colorees(b_) for b_ in BD["g3_corrige"]] == [(d3, d3)] * e3, "g3 : 6 bandes de 7 septièmes, toutes pleines")

q = Q["g4"]
n4, d4 = FM.G4
V.vf(q, divmod(n4, d4) == (4, 2))
V.ok([colorees(b_) for b_ in BD["g4_corrige"]] == [(d4, d4)] * (n4 // d4) + [(d4, n4 % d4)]
     and sum(len(b_[1]) for b_ in BD["g4_corrige"]) == n4, "g4 : 4 bandes pleines + 2 neuvièmes = 38 neuvièmes coloriés")
V.ok(3 * d4 + 11 == n4 and 11 > d4, "g4 : erreur fréquente : 3 + 11/9 laisse plus d'une unité")

q = Q["g5"]
V.cle(q, [encadrement_juste(c_) for c_ in q["choix"]])
T5 = FM.TABLEAUX["g5_corrige"]
V.ok([(entier(l_[0][:l_[0].index("}")]), int(re.search(r"\{(\d+)\}\$$", l_[0]).group(1))) for l_ in T5[1:]] == FM.G5
     and all(val(l_[1].strip("$")) == Fr(n_, d_) for l_, (n_, d_) in zip(T5[1:], FM.G5))
     and all(encadrement_juste(l_[2]) for l_ in T5[1:]), "g5 : tableau = 5 fractions, décompositions exactes, encadrements justes et consécutifs")
V.ok(Fr(27, 9) == 3 and 4 * 7 < 29 < 5 * 7 and Fr(40, 8) == 5, "g5 : pièges : 27/9 = 3 (égalité), 29/7 entre 4 et 5 ; 40/8 = 5 avec ≤")

# ================================================================ quiz 2
V.titre("Quiz 2 : graduer, mesurer et voir autrement")
q = Q["h1"]
d1, p1, u1 = FM.H1
DR = FM.DROITES
V.vf(q, Fr(p1, d1) == fr_choix(formules(q["enonce"])[-1].join("$$")))
V.ok(all(DR[n_]["den"] == d1 and DR[n_]["kmax"] == u1 * d1 and DR[n_]["points"] == [(p1, "$A$")]
         and DR[n_]["bas"] == {e_ * d1: "$%d$" % e_ for e_ in range(u1 + 1)} for n_ in ("h1_enonce", "h1_corrige")),
     "h1 : graduation 0 à 3 en tiers (3 intervalles, 4 traits par unité), A au 7e pas (énoncé = corrigé)")

q = Q["h2"]
d2, n2 = FM.H2
V.cle(q, [fr_choix(c_) == Fr(n2, d2) for c_ in q["choix"]])
V.ok([fr_choix(c_) for c_ in q["choix"][1:]] == [Fr(n2 % d2, d2), Fr(n2 // d2 + n2 % d2, d2), Fr(d2, n2)],
     "h2 : pièges = le reste seul (4/5), 2 + 4 parts (6/5), fraction renversée (5/14)")
V.ok(all([b_[0] for b_ in BD[n_]] == [d2, n2] and math.isclose(BD[n_][0][2] * n2, BD[n_][1][2] * d2) for n_ in ("h2_enonce", "h2_corrige"))
     and len(BD["h2_corrige"][1][1]) == n2, "h2 : unité u en 5 parts ; ruban AB de 14 parts de même taille (énoncé = corrigé)")

q = Q["h3"]
d3_, n3, a3, b3 = FM.H3
et = q["etapes"]
V.ok(divmod(n3, d3_) == (5, 2) and nombres(et[0])[:4] == [n3, d3_, n3 // d3_, n3 % d3_] and "5 + \\dfrac{2}{5}" in et[1]
     and "entre $5$ et $6" in et[1] and et[2].startswith("Entre $5$ et $6$") and "\\dfrac{1}{5}" in et[2] and "\\dfrac{1}{5}" in et[3]
     and "$2$ pas" in et[3] and "ce trait" in et[4], "h3 : chaque étape reprend le résultat de la précédente (ordre unique)")
PO = FM.PORTIONS
V.ok(PO["h3_enonce"] == {"den": d3_, "a": a3, "b": b3, "points": []} and PO["h3_corrige"]["points"] == [(n3 - a3 * d3_, "$P$")]
     and Fr(a3) + Fr(n3 - a3 * d3_, d3_) == Fr(n3, d3_), "h3 : portion de 4 à 7 en cinquièmes, sans zéro ; P au 7e pas après 4 = 27/5")

q = Q["h4"]
e4, r4, d4_ = FM.H4
V.vf(q, Fr(e4) + Fr(r4, d4_) == Fr(e4 + r4, d4_))
V.ok([colorees(b_) for b_ in BD["h4_corrige"]] == [(e4 * d4_ + r4, e4 * d4_ + r4)] and Fr(e4 + r4, d4_) < 1,
     "h4 : ruban de 29 neuvièmes ; 5/9 u est moins d'une unité")

q = Q["h5"]
vals = [Fr(2 * 7 + 5, 7), Fr(3 * 3 + 1, 3), Fr(1 * 5 + 3, 5), Fr(3 * 6 - 1, 6)]
V.ok([nombres(g_) for g_ in q["gauche"]] == [[2, 5], [3], [3, 1], [1, 3]], "h5 : descriptions relues (2 bandes + 5 septièmes, 3 u + un tiers, 3 pas après 1, 1 pas avant 3)")
app = [[fr_choix(d_) == v_ for d_ in q["droite"]] for v_ in vals]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "h5 : fractions recalculées, appariement unique")
T5b = FM.TABLEAUX["h5_corrige"]
V.ok([fr_choix(l_[2]) for l_ in T5b[1:]] == vals and all(relation(l_[1].strip("$")) for l_ in T5b[1:]),
     "h5 : tableau du corrigé = calculs justes et fractions de la réponse")
V.ok(Fr(3) + Fr(1, 6) == Fr(19, 6) != vals[3], "h5 : piège : avancer d'un pas donne 19/6, pas 17/6")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{7}{10}$", r"Comme $9 > 4$", r"dénominateur $7$ est égale au nombre entier $6$", r"$\dfrac{38}{9}$",
       r"$\dfrac{31}{7}$", r"$\dfrac{27}{9}$", r"$\dfrac{20}{3}$", r"$\dfrac{29}{7}$", r"$\dfrac{40}{8}$", r"$\dfrac{7}{3}$",
       r"$\dfrac{14}{5}\,u$", r"$\dfrac{27}{5}$", r"Yanis", r"$\dfrac{5}{9}\,u$", r"$\dfrac{19}{7}$", r"$\dfrac{10}{3}$",
       r"$\dfrac{8}{5}$", r"$\dfrac{17}{6}$"]
DEJA = [r"$\dfrac58$", r"\dfrac{13}{5}", r"\dfrac{26}{7}", r"\dfrac{22}{9}", r"\dfrac{17}{3}", r"\dfrac{19}{4}", r"\dfrac{11}{4}",
        r"\dfrac{29}{6}", r"\dfrac{23}{8}", r"\dfrac{119}{30}", r"mosaïque", r"balises", r"Inès", r"Lila"]
controle_donnees(DON, DEJA, "5/8, 13/5, 26/7, 22/9, 17/3, 19/4, 11/4, 29/6, 23/8, 119/30, mosaïque, balises, Inès, Lila")
controle_nombres()

# ================================================================ figures
fin_figures()
interdits_enonces({"g1_enonce": ["7", "10", "frac"], "h1_enonce": ["7", "frac"], "h2_enonce": ["14", "frac", "4"],
                   "h3_enonce": ["P", "frac", "27"]})
V.ok(not textes(FIG["g1_enonce"]), "g1 : figure d'énoncé sans aucun texte (la bande seule)")
V.fin()
