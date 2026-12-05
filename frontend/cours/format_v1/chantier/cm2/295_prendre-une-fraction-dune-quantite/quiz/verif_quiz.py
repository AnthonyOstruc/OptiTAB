# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Prendre une fraction d'une quantité » (CM2, notion 295).

Chaque fraction d'une quantité est recalculée (division par le dénominateur, puis multiplication par le
numérateur), chaque tout retrouvé et chaque reste refait ; les distracteurs et les réponses refusées sont expliqués
par l'erreur qu'ils représentent ; ordre unique (chaque étape reprend la précédente), appariement unique ; barres,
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
BA = FM.BARRES


def fraction_de(a_, b_, t_):
    """Les a/b de t : partage en b, puis a parts (exige un partage exact)."""
    assert t_ % b_ == 0
    return t_ // b_ * a_


# ================================================================ quiz 1
V.titre("Quiz 1 : une fraction d'une quantité")
q = Q["k1"]
a1, b1, t1 = FM.K1
V.cle(q, [entier(c_) == fraction_de(a1, b1, t1) for c_ in q["choix"]])
V.ok([entier(c_) for c_ in q["choix"][1:]] == [t1 // b1, a1, t1 - a1], "k1 : pièges = une seule part (6), le numérateur (4), 42 − 4 (38)")
V.ok(BA["k1_corrige"] == [(b1, t1 // b1, a1)], "k1 : barre de 7 parts de 6 perles, 4 parts prises")

q = Q["k2"]
a2, b2, t2 = FM.K2
V.vf(q, fraction_de(a2, b2, t2) == 30)
V.ok(fraction_de(a2, b2, t2) == 18 and BA["k2_corrige"] == [(b2, t2 // b2, a2)], "k2 : 60 min en 10 parts de 6 min ; 3 parts = 18 min")

q = Q["k3"]
a3, b3, t3 = FM.K3
V.saisies(q, sp.Integer(fraction_de(a3, b3, t3)))
V.ok([int(r_) for r_ in q["refusees"]] == [2 * a3, t3 // b3, fraction_de(b3 - a3, b3, t3), fraction_de(a3, b3, t3) // 10],
     "k3 : refusées = 14 (sans changer d'unité), 200 (un dixième), 600 (la partie restante), 140 (division par 100)")
V.ok(BA["k3_corrige"] == [(b3, t3 // b3, a3)] and t3 == 2 * 1000, "k3 : 2 kg = 2 000 g en 10 parts de 200 g, 7 parts prises")

q = Q["k4"]
m4, a4, b4 = FM.K4
V.vf(q, m4 * Fr(a4, b4) == Fr(8, 7))
V.ok(BA["k4_corrige"] == [(2 * b4, None, m4 * a4)] and len(FM.BANDES["k4_corrige"][0][1]) == m4 * a4 and Fr(m4 * a4, b4 * m4) == Fr(a4, b4),
     "k4 : 4 morceaux de 2 septièmes = 8 parts sur une barre de 2 m ; le piège 8/28 = 2/7 ne vaut qu'une seule planchette")

q = Q["k5"]
ver5 = [fraction_de(5, 9, 45) == 25, fraction_de(4, 9, 27) == 4, fraction_de(7, 4, 24) == 42, 3 * Fr(4, 11) == Fr(12, 33), fraction_de(5, 6, 60) == 50]
V.cle(q, ver5)
V.ok([nombres(c_) for c_ in q["choix"]] == [[45, 25], [27, 4], [24, 42], [3], [50]], "k5 : données relues dans les affirmations")
T5 = FM.TABLEAUX["k5_corrige"]
V.ok([l_[2] == "oui" for l_ in T5[1:]] == ver5 and all(relation(formules(l_[1])[0]) for l_ in T5[1:]),
     "k5 : tableau = calculs justes et verdicts recalculés")

# ================================================================ quiz 2
V.titre("Quiz 2 : restes, touts et problèmes")
q = Q["l1"]
V.vf(q, Fr(FM.L1, 2) == 8)
V.ok(Fr(FM.L1, 2) == 8 + Fr(1, 2) and FM.MOITIES["l1_corrige"] == 8.5 and BA["l1_corrige"] == [(17, 1, 8)],
     "l1 : barre de 17 m, moitié à 8,5 m (8 parts pleines et une demi-part)")

q = Q["l2"]
vals = [Fr(28, 4), Fr(19, 2), Fr(130, 10), Fr(28 * 3, 4)]
V.ok([nombres(g_) for g_ in q["gauche"]] == [[28], [19], [130], [28]], "l2 : calculs relus (quart de 28, moitié de 19, dixième de 130, trois quarts de 28)")
app = [[val(d_.strip("$")) == v_ for d_ in q["droite"]] for v_ in vals]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "l2 : résultats recalculés, appariement unique")
T2 = FM.TABLEAUX["l2_corrige"]
V.ok([val(formules(l_[1])[-1].split("=")[-1]) for l_ in T2[1:]] == vals
     and all(relation(f_) is not False for l_ in T2[1:] for f_ in formules(l_[1]))
     and sum(bool(relation(formules(l_[1])[0])) for l_ in T2[1:]) == 3,
     "l2 : tableau = calculs justes (division par 4, division par 10, moitié + quart) et moitié de 19 = 9 + 1/2")

q = Q["l3"]
t3_, a3_, b3_, c3_ = FM.L3
p3 = t3_ // b3_
r3 = t3_ - a3_ * p3
et = q["etapes"]
V.ok(nombres(et[0]) == [t3_, t3_, b3_, p3] and nombres(et[1]) == [p3, a3_, a3_ * p3] and nombres(et[2]) == [t3_, a3_ * p3, r3]
     and nombres(et[3]) == [r3, c3_, r3 // c3_] and nombres(et[4])[:3] == [r3, r3 // c3_, r3 - r3 // c3_]
     and all(relation(f_) for e_ in et for f_ in formules(e_) if relation(f_) is not None),
     "l3 : chaque étape reprend le résultat de la précédente (12, 60, 36, 12, 24) et tous les calculs sont justes")
V.ok(BA["l3_corrige"] == [(b3_, p3, a3_), (c3_, r3 // c3_, 1)] and t3_ // 3 == 32 != r3 // c3_,
     "l3 : barre de 8 parts de 12 kg, puis barre du reste en 3 parts de 12 kg ; piège : tiers des 96 kg = 32 kg")

q = Q["l4"]
a4_, b4_, r4_ = FM.L4
V.vf(q, r4_ // a4_ * b4_ == 36 and r4_ % a4_ == 0)
V.ok(BA["l4_corrige"] == [(b4_, r4_ // a4_, a4_)], "l4 : barre de 9 parts de 4 billes, 7 parts rouges")

q = Q["l5"]
a5_, b5_, t5_ = FM.L5
V.saisies(q, sp.Integer(fraction_de(b5_ - a5_, b5_, t5_)))
V.ok([int(r_) for r_ in q["refusees"]] == [fraction_de(a5_, b5_, t5_), t5_ // b5_, t5_ - a5_, b5_ - a5_],
     "l5 : refusées = 40 (déjà rempli), 8 (une part), 51 (56 − 5), 2 (le nombre de parts vides)")
V.ok(BA["l5_corrige"] == [(b5_, t5_ // b5_, a5_)], "l5 : barre de 7 parts de 8 L, 5 remplies, 2 à ajouter")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{4}{7}$ de $42$ perles", r"$\dfrac{3}{10}$ d'une heure", r"$\dfrac{7}{10}$ de $2\ \text{kg}$", r"planchettes", r"$\dfrac{5}{9}$ de $45$",
       r"$\dfrac{4}{9}$ de $27$", r"$\dfrac{7}{4}$ de $24$", r"$\dfrac{4}{11}$", r"$\dfrac{5}{6}$ d'une heure", r"moitié de $17$",
       r"moitié de $19$", r"dixième de $130$", r"$96\ \text{kg}$ de tomates", r"$\dfrac{7}{9}$ des billes", r"réservoir de $56\ \text{L}$"]
DEJA = [r"jetons", r"chorale", r"$35$ €", r"$1\,000\div8=125$", r"$\dfrac54$ de $20$", r"$18$ L", r"$36$ €", r"$90$ kg", r"Nora", r"cuve",
        r"livres", r"Éva", r"$120$ feuilles"]
controle_donnees(DON, DEJA, "jetons, chorale, 35 €, 3/8 de kg, 5/4 de 20 m, 18 L, 36 €, 90 kg, Nora, cuve, livres, Éva, feuilles")
pris = [(n_, d_) for n_, d_ in {(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", enonces)}
        if re.search(r"\\[dt]?frac\s*(?:\{%d\}|%s)\s*(?:\{%d\}|%s)(?!\d)" % (n_, n_ if n_ < 10 else "@", d_, d_ if d_ < 10 else "@"), tout)
        and (n_, d_) != (1, 2)]
V.ok(not pris, f"aucune fraction des énoncés n'est écrite dans le cours, les exercices ou la fiche (repère 1/2 admis) {sorted(pris)}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.ok(not [n_ for n_ in FIG if n_.endswith("_enonce")], "pas de figure d'énoncé : les données sont toutes dans le texte (les barres sont la méthode)")
V.fin()
