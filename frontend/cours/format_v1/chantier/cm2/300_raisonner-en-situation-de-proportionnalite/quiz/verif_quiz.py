# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Raisonner en situation de proportionnalité » (CM2, notion 300).

Chaque situation est recalculée : modèles relus dans les choix (rapport constant ou non), flèches « × k » et
« ÷ k » de chaque tableau vérifiées sur les deux lignes, assemblage de deux quantités, prix d'un ticket et
appariement unique, étapes d'ordre justes, sachets entiers ; pièges et réponses refusées expliqués ; données
absentes du cours, des exercices et de la fiche ; jamais « brevet ».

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
PR = FM.PROP
DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"
OPF = re.compile(r"\$\\(times|div) (\d+)\$")


def applique(v_, t_):
    m_ = OPF.fullmatch(t_)
    k_ = int(m_[2])
    return v_ * k_ if m_[1] == "times" else v_ / k_


def fleches_ok(nom, lignes=(0, 1)):
    """Chaque flèche « × k » ou « ÷ k » est vraie sur les lignes demandées du tableau."""
    P = PR[nom]
    vals = [(valeur(a_), valeur(b_)) for a_, b_ in P["cols"]]
    return all(applique(vals[i_][r_], t_) == vals[j_][r_] for i_, j_, t_ in P["haut"] + P["bas"] for r_ in lignes)


def ratios(points):
    return {Fr(y_) / Fr(x_) for x_, y_ in points}


# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître et transformer")
q = Q["u1"]
modeles = [[(n_, Fr(6, 5) * n_) for n_ in (1, 2, 5)], [(d_, 3 + 2 * d_) for d_ in (1, 2)], [(n_, 30) for n_ in (1, 4)], [(1, Fr(3, 5)), (4, 2)]]
V.cle(q, [len(ratios(p_)) == 1 for p_ in modeles])
V.ok(nombres(q["choix"][1])[:2] == [3, 2] and nombres(q["choix"][2])[:1] == [30] and nombres(q["choix"][3]) == [1, 4, 2],
     "u1 : modèles relus dans les choix (taxi 3 € + 2 €/km, abonnement 30 €, promotion 1 yaourt / 4 yaourts à 2 €)")
V.ok(fleches_ok("u1_corrige") and PR["u1_corrige"]["cols"][0][1] == r"$1{,}20$", "u1 : tableau des baguettes relu, flèches × 2 et × 5 justes sur les deux lignes")
V.ok(fleches_ok("u1_taxi", (0,)) and not fleches_ok("u1_taxi", (1,)), "u1 : taxi, × 2 sur les kilomètres mais pas sur le prix (7 ≠ 10)")

q = Q["u2"]
V.vf(q, 3 * 3 == 8)
V.ok(fleches_ok("u2_corrige", (0,)) and not fleches_ok("u2_corrige", (1,)), "u2 : × 3 sur les melons, pas sur le prix (8 au lieu de 9)")

q = Q["u3"]
V.saisies(q, sp.Integer(350 * 3))
V.ok([int(r_) for r_ in q["refusees"]] == [350 + 10, 350 * 2, 350 * 10], "u3 : refusées = « + 10 » (360), × 2 (700), × 10 (3 500)")
V.ok(fleches_ok("u3_corrige") and valeur(PR["u3_corrige"]["cols"][1][1]) == 1050, "u3 : tableau relu, × 3 sur les deux lignes")

q = Q["u4"]
V.vf(q, Fr(9, 3) == 3 and Fr(12, 3) == 4)
V.ok(fleches_ok("u4_corrige") and 9 - 8 == 1, "u4 : tableau relu, ÷ 3 sur les deux lignes ; le piège « − 8 » donnerait 1 €")

q = Q["u5"]
lus = [nombres(c_)[:2] for c_ in q["choix"]]
V.ok(lus == [[3, 4], [12, 16], [10, 12], [9, 12], [1, 2]], "u5 : couples (minutes, bouteilles) relus dans les affirmations")
V.cle(q, [Fr(8, 6) * t_ == b_ for t_, b_ in lus])
V.ok(fleches_ok("u5_corrige") and [valeur(c_[0]) for c_ in PR["u5_corrige"]["cols"]] == [6, 3, 12, 9]
     and all(Fr(8, 6) * valeur(a_) == valeur(b_) for a_, b_ in PR["u5_corrige"]["cols"]) and 6 + 4 == 10 and Fr(8, 6) * 10 != 12,
     "u5 : tableau relu (÷ 2, × 2, 9 = 6 + 3) ; le piège « + 4 » ne donne pas 12 bouteilles en 10 minutes")

# ================================================================ quiz 2
V.titre("Quiz 2 : assembler, passer par l'unité, résoudre")
q = Q["v1"]
(l1, p1), (l2, p2) = FM.V1
V.vf(q, Fr(p1, l1) == Fr(p2, l2) and p1 + p2 == 28 and l1 + l2 == 7)
V.ok(FM.BARRES["v1_corrige"] == [(3, 12), (4, 16)] and Fr(28, 7) == 4, "v1 : morceaux 3 m (12 €) et 4 m (16 €) assemblés : 7 m, 28 € ; 4 € le mètre")

q = Q["v2"]
n2, p2_ = FM.V2
G2 = [nombres(g_)[0] for g_ in q["gauche"]]
D2 = [valeur(d_.replace(r"\ \text{€}", "")) for d_ in q["droite"]]
app = [[Fr(p2_, n2) * g_ == d_ for d_ in D2] for g_ in G2]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "v2 : prix recalculés (16 € pour 5 tickets), appariement unique")
V.ok(all(valeur(b_) == Fr(p2_, n2) * a_ and (c_ == "donné" or valeur(c_) == valeur(b_)) for a_, b_, c_ in FM.CHAINES["v2_corrige"]),
     "v2 : tableau relu (prix et calcul de chaque ligne)")

q = Q["v3"]
et = q["etapes"]
V.ok(all(relation(f_) for e_ in et for f_ in formules(e_) if relation(f_) is not None)
     and [sum(1 for f_ in formules(e_) if relation(f_)) for e_ in et] == [0, 0, 1, 1, 0],
     "v3 : les deux calculs des étapes sont justes (10 ÷ 4 = 2,5 ; 2,5 × 7 = 17,5)")
V.ok(fleches_ok("v3_corrige") and valeur(PR["v3_corrige"]["cols"][2][1]) == Fr(10, 4) * 7 and Fr(10, 4) * 8 == 20,
     "v3 : tableau relu (÷ 4 puis × 7 sur les deux lignes) ; contrôle 8 pots = 20 kg")

q = Q["v4"]
V.vf(q, Fr(3, 20) * 30 == 4)
V.ok(fleches_ok("v4_corrige") and Fr(3, 20) * 30 == Fr(9, 2) and valeur(PR["v4_corrige"]["cols"][2][1]) == Fr(9, 2),
     "v4 : tableau relu (÷ 2 ; 30 = 20 + 10 donc 3 + 1,5 = 4,5 cm)")

q = Q["v5"]
b5, e5, n5, t5 = FM.V5
besoin = b5 * n5 // e5
V.saisies(q, sp.Integer(-(-besoin // t5)))
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [besoin, besoin // t5, Fr(besoin, t5)] and n5 % e5 == 0,
     "v5 : refusées = ballons au lieu de sachets (39), sachets insuffisants (3), division décimale (3,9)")
V.ok(FM.CHAINES["v5_corrige"] == (26, 2, 13, 39, 4) and 4 * t5 >= besoin > 3 * t5, "v5 : besoin 39 ballons ; 3 sachets (30) trop peu, 4 sachets (40) suffisent")

# ================================================================ données
V.titre("Données")
DON = [r"$1{,}20$", r"melon", r"bocaux de confiture", r"brioches", r"$8$ bouteilles en $6$ minutes", r"tissu", r"tickets de bus",
       r"pots de peinture", r"pièces identiques", r"ballons"]
DEJA = [r"$180$ g", r"croissants", r"$21$ mm", r"$120$ feuilles", r"$240$ g", r"cahiers", r"robinet", r"colis"]
controle_donnees(DON, DEJA, "180 g, croissants, 21 mm, 120 feuilles, 240 g, cahiers, robinet, colis")
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.ok(not [n_ for n_ in FIG if n_.endswith("_enonce")], "pas de figure d'énoncé : les données sont toutes dans le texte")
V.fin()
