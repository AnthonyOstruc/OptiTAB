# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer et calculer avec des fractions » (CM2, notion 294).

Chaque égalité de fractions, chaque comparaison, chaque somme et chaque différence est recalculée en fractions
exactes ; les bandes repartagées sont recomptées ; les distracteurs et les réponses refusées sont expliqués
par l'erreur qu'ils représentent ; ordre unique (chaque étape reprend la précédente), appariement unique ; bandes,
traits de moitié et tableaux relus sur les figures ; données absentes du cours, des exercices et de la fiche ;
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

scan_relations(40)
BD = FM.BANDES


def colorees(b_):
    return b_[0], len(b_[1])


def fr_choix(c_):
    r"""« $\dfrac{9}{21}$ » -> Fraction(9, 21) (sans simplifier l'écriture : on compare des valeurs)."""
    m_ = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", c_)
    return Fr(int(m_.group(1)), int(m_.group(2)))


def FRACS(t_):
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"dfrac.(\d+).{2}(\d+)", t_)]


def couleurs(b_, fill):
    return sorted(j_ for j_, c_ in b_[1].items() if c_ == fill)


# ================================================================ quiz 1
V.titre("Quiz 1 : écrire autrement et comparer")
q = Q["i1"]
a1, b1, m1 = FM.I1
V.cle(q, [fr_choix(c_) == Fr(a1, b1) for c_ in q["choix"]])
V.ok([fr_choix(c_) for c_ in q["choix"][1:]] == [Fr(a1 + 3, b1 + 3), Fr(a1 * m1, b1), Fr(a1, b1 * m1)]
     and q["choix"][1] == r"$\dfrac{6}{10}$", "i1 : pièges = 3 ajouté en haut et en bas (6/10), numérateur seul ×3 (9/7), dénominateur seul ×3 (3/21)")
V.ok([colorees(b_) for b_ in BD["i1_enonce"]] == [(b1, a1)] and [colorees(b_) for b_ in BD["i1_corrige"]] == [(b1, a1), (b1 * m1, a1 * m1)]
     and FM.SEPS["i1_corrige"] == [m1] and BD["i1_corrige"][0][2] == BD["i1_corrige"][1][2],
     "i1 : bande de 7 (3 colorées) ; même longueur coupée en 21 (9 colorées), anciens septièmes en traits épais")

q = Q["i2"]
a2, b2 = FM.I2
V.vf(q, Fr(a2, b2) > Fr(1, 2))
V.ok([colorees(b_) for b_ in BD["i2_corrige"]] == [(b2, a2)] and FM.MOITIES["i2_corrige"] == b2 / 2 == 7.5 and a2 < b2 / 2,
     "i2 : bande de 15 (7 colorées), moitié tracée à 7,5 parts : 7 < 7,5")

q = Q["i3"]
a3, b3, n3 = FM.I3
V.saisies(q, sp.Integer(a3 * n3 // b3))
V.ok([int(r_) for r_ in q["refusees"]] == [a3 + (n3 - b3), a3, a3 * n3, n3 - b3],
     "i3 : refusées = 31 (27 ajouté en haut), 4 (numérateur inchangé), 144 (4 × 36), 27 (36 − 9)")
V.ok([colorees(b_) for b_ in BD["i3_corrige"]] == [(b3, a3), (n3, a3 * n3 // b3)] and FM.SEPS["i3_corrige"] == [n3 // b3],
     "i3 : bandes 4/9 et 16/36 de même longueur, neuvièmes en traits épais")

q = Q["i4"]
(a4, b4), (c4, d4) = FM.I4
V.vf(q, Fr(a4, b4) > Fr(c4, d4))
V.ok([colorees(b_) for b_ in BD["i4_corrige"]] == [(b4 * d4, a4 * d4), (b4 * d4, c4 * b4)] and FM.SEPS["i4_corrige"] == [d4, b4]
     and b4 * d4 == 35 and "trente-cinquièmes" in q["enonce"], "i4 : deux bandes de 35 parts : 30 (septièmes marqués) et 28 (cinquièmes marqués)")

q = Q["i5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = FM.TABLEAUX["i5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"] and [l_[2] == "oui" for l_ in T5[1:]] == [relation(c_.strip("$")) for c_ in q["choix"]] == FM.I5_JUSTES,
     "i5 : tableau = les cinq comparaisons, verdicts recalculés")
meth = [l_[1].replace(BS + BS, " ") for l_ in T5[1:]]
V.ok(all((m_ == "mêmes parts") == (fr_choix(c_.split(" ")[0] + "$").denominator == fr_choix("$" + c_.split(" ")[-1]).denominator and "1}{2" not in c_)
         for m_, c_ in zip(meth, q["choix"])) and meth.count("autant de parts") == 2 and "repère" in meth[2] and "repère" in meth[3],
     "i5 : méthodes justes (même dénominateur, même numérateur, repère 1, repère un demi)")

# ================================================================ quiz 2
V.titre("Quiz 2 : ajouter, retirer et résoudre")
q = Q["j1"]
a5, b5, d5 = FM.J1
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok([colorees(b_) for b_ in BD["j1_corrige"]] == [(d5, a5 + b5)] and FRACS(q["enonce"]) == [(a5, d5), (b5, d5), (a5 + b5, 2 * d5)],
     "j1 : bande de 11 parts, 2 + 7 parts colorées ; le piège 9/22 additionne les dénominateurs")

q = Q["j2"]
app = [[val(g_.strip("$")) == fr_choix(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "j2 : calculs refaits en fractions exactes, appariement unique")
T2 = FM.TABLEAUX["j2_corrige"]
V.ok([l_[0] for l_ in T2[1:]] == q["gauche"] and [l_[2] for l_ in T2[1:]] == q["droite"]
     and all(val(l_[1].strip("$")) == val(l_[0].strip("$")) for l_ in T2[1:])
     and all(len({int(x_) for x_ in re.findall(r"\}\{(\d+)\}", l_[1])}) == 1 for l_ in T2[1:]),
     "j2 : tableau = mêmes calculs, avec un seul dénominateur dans la colonne « même partage »")
V.ok(Fr(3 + 2, 14) != Fr(7, 14), "j2 : piège 3/14 + 2/7 ≠ 5/14 (un septième vaut deux quatorzièmes)")

q = Q["j3"]
a6, b6, c6, d6 = FM.J3
et = q["etapes"]
V.ok("soustraction" in et[0] and r"\dfrac{%d}{%d} - \dfrac{%d}{%d}" % (a6, b6, c6, d6) in et[0]
     and relation(formules(et[1])[0]) and "retire $6$" in et[2] and formules(et[2])[1].startswith(r"\dfrac{13}{14} - \dfrac{6}{14}")
     and r"\dfrac{7}{14} = \dfrac{1}{2}" in et[3] and "demi-mètre" in et[3] and "demi-mètre" in et[4] and et[4].startswith("Contrôle"),
     "j3 : chaque étape reprend la précédente (soustraction, 6/14, retirer 6, un demi-mètre, contrôle)")
V.ok(Fr(a6, b6) - Fr(c6, d6) == Fr(1, 2) and Fr(a6 - c6, b6 - d6) > 1, "j3 : il reste 1/2 m ; le piège (13 − 3)/(14 − 7) = 10/7 dépasse 1 m")
B3 = BD["j3_corrige"][0]
V.ok([colorees(b_) for b_ in BD["j3_enonce"]] == [(b6, a6)] and colorees(B3) == (b6, a6)
     and couleurs(B3, FM.FILL_N) == list(range(6)) and couleurs(B3, FM.FILL_V) == list(range(6, 13)) and FM.SEPS["j3_corrige"] == [2],
     "j3 : mètre en 14 ; ruban de 13 parts ; 6 parts coupées, 7 restantes ; septièmes en traits épais")

q = Q["j4"]
a7, b7, c7, d7 = FM.J4
V.vf(q, Fr(a7, b7) - Fr(c7, d7) > Fr(1, 2))
B4 = BD["j4_corrige"][0]
V.ok(colorees(B4) == (d7, a7 * 2) and couleurs(B4, FM.FILL_V) == list(range(11)) and couleurs(B4, FM.FILL_N) == list(range(11, 16))
     and FM.MOITIES["j4_corrige"] == 9, "j4 : 18 parts : 11 restantes, 5 retirées, moitié à 9 parts")
V.ok(Fr(a7 - c7, b7) != Fr(a7, b7) - Fr(c7, d7), "j4 : piège 8 − 5 = 3 neuvièmes (partages différents)")

q = Q["j5"]
a8, b8, c8, d8 = FM.J5
rep8 = Fr(a8, b8) - Fr(c8, d8)
V.saisies(q, sp.Rational(rep8.numerator, rep8.denominator))
V.ok([r_ for r_ in q["refusees"]] == ["%d/%d" % (int(rep8 * d8), b8), "%d/%d" % (c8 - a8, d8 - b8), "%d" % int(rep8 * d8), "%d/%d" % (a8 * 3, d8)],
     "j5 : refusées = 2/7 (écart en septièmes), 8/14 (numérateurs et dénominateurs soustraits), 2 (le nombre de parts), 15/21 (l'avancée de Nina)")
V.ok([colorees(b_) for b_ in BD["j5_corrige"]] == [(d8, a8 * 3), (d8, c8)] and FM.SEPS["j5_corrige"] == [3],
     "j5 : deux bandes de 21 parts : Nina 15 (septièmes marqués), Théo 13")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{3}{7}$", r"$\dfrac{7}{15}$", r"$\dfrac{4}{9} = \dfrac{\ldots}{36}$", r"trente-cinquièmes", r"$\dfrac{6}{7}$",
       r"$\dfrac{8}{11}$", r"$\dfrac{8}{15}$", r"$\dfrac{11}{9}$", r"$\dfrac{5}{14}$", r"$\dfrac{2}{11}$", r"$\dfrac{3}{14}$",
       r"$\dfrac{11}{15}$", r"$\dfrac{5}{18}$", r"$\dfrac{13}{14}$", r"Mia", r"bassine", r"$\dfrac{13}{21}$", r"Nina", r"Théo"]
DEJA = [r"\frac23=\frac46", r"\frac{15}{20}", r"\frac56", r"\frac79", r"Adam", r"Mehdi", r"atelier", r"gourde", r"club de lecture",
        r"promenade"]
controle_donnees(DON, DEJA, "2/3 = 4/6, 15/20, 5/6, 7/9, Adam, Mehdi, atelier, gourde, club de lecture, promenade")
pris = [(n_, d_) for n_, d_ in {(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", enonces)}
        if re.search(r"\\[dt]?frac\s*(?:\{%d\}|%s)\s*(?:\{%d\}|%s)(?!\d)" % (n_, n_ if n_ < 10 else "@", d_, d_ if d_ < 10 else "@"), tout)
        and (n_, d_) != (1, 2)]
V.ok(not pris, f"aucune fraction des énoncés n'est écrite dans le cours, les exercices ou la fiche (repère 1/2 admis) {sorted(pris)}")
controle_nombres()

# ================================================================ figures
fin_figures()
interdits_enonces({"i1_enonce": ["9", "21", "frac"], "j3_enonce": ["7", "frac", "reste"]})
V.ok(not textes(FIG["i1_enonce"]), "i1 : figure d'énoncé sans aucun texte (la bande seule)")
V.fin()
