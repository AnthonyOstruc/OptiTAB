# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner, soustraire et multiplier des entiers » (CM2, notion 297).

Chaque opération est recalculée et chaque tableau de rangs relu chiffre par chiffre (retenues refaites, échanges
qui gardent la même quantité, produits partiels, grille de multiplication) ; les pièges et les réponses refusées
sont expliqués par l'erreur qu'ils représentent ; parenthèses recalculées et appariement unique ; étapes d'ordre
justes ; données absentes du cours, des exercices et de la fiche ; jamais « brevet ».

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
OP = FM.OPS


def v4(chiffres):
    """Ligne M | C | D | U (chiffres, '' = vide, '10' ou '12' après un échange) -> valeur."""
    return sum(int(c_) * 10 ** (3 - j_) for j_, c_ in enumerate(chiffres) if c_)


def retenues_add(a_, b_):
    """Rangs (0 = unités) qui reçoivent une retenue dans a + b."""
    r_, out = 0, []
    for k_ in range(5):
        s_ = (a_ // 10 ** k_) % 10 + (b_ // 10 ** k_) % 10 + r_
        r_ = s_ // 10
        if r_:
            out.append(k_ + 1)
    return out


def ligne_retenues(rangs_):
    return ["1" if (3 - j_) in rangs_ else "" for j_ in range(4)]


def verifie_addition(nom, a_, b_):
    L = OP[nom]
    V.ok(v4(L[1][1]) == a_ and v4(L[2][1]) == b_ and v4(L[3][1]) == a_ + b_ and L[0][1] == ligne_retenues(retenues_add(a_, b_)),
         f"{nom} : tableau relu ({a_} + {b_} = {a_ + b_}) et retenues recalculées rang par rang")


def verifie_soustraction(nom, a_, b_):
    L = OP[nom]
    haut, ech, bas, res = (l_[1] for l_ in L)
    V.ok(v4(haut) == a_ and v4(ech) == a_ and v4(bas) == b_ and v4(res) == a_ - b_
         and all(int(e_) - int(b2) == int(r2) and 0 <= int(e_) - int(b2) <= 9 for e_, b2, r2 in zip(ech, bas, res)),
         f"{nom} : échanges qui gardent la même quantité ({a_}), retrait possible dans chaque rang, reste {a_ - b_}")


# ================================================================ quiz 1
V.titre("Quiz 1 : choisir et poser")
q = Q["o1"]
n1, k1 = FM.O1
V.cle(q, [entier(c_) == n1 * k1 for c_ in q["choix"]])
V.ok([entier(c_) for c_ in q["choix"][1:]] == [n1 + k1, n1 * (k1 + 1), n1 - k1], "o1 : pièges = quatre de plus (242), total des deux jours (1 190), quatre de moins (234)")
V.ok(FM.BARRES["o1_corrige"] == [("samedi", [n1]), ("dimanche", [n1] * k1)], "o1 : une barre de 238 pour samedi, quatre pour dimanche")

q = Q["o2"]
V.vf(q, 2687 + 548 == 3235)
verifie_addition("o2_corrige", 2687, 548)
V.ok(retenues_add(2687, 548) == [1, 2, 3] and 2687 + 548 - 10 == 3225, "o2 : trois retenues ; sans celle des unités, on trouverait 3 225")

q = Q["o3"]
V.saisies(q, sp.Integer(6000 - 2374))
inv = int("".join(str(abs(int(a_) - int(b_))) for a_, b_ in zip("6000", "2374")))
dix_partout = (5 - 2) * 1000 + (10 - 3) * 100 + (10 - 7) * 10 + (10 - 4)
millier_garde = (6 - 2) * 1000 + (9 - 3) * 100 + (9 - 7) * 10 + (10 - 4)
V.ok([int(r_) for r_ in q["refusees"]] == [inv, dix_partout, millier_garde, 6000 + 2374],
     "o3 : refusées = chiffres retournés (4 374), échanges à 10 partout (3 736), millier non diminué (4 626), addition (8 374)")
verifie_soustraction("o3_corrige", 6000, 2374)

q = Q["o4"]
V.vf(q, 347 * 20 == 694)
L4 = OP["o4_corrige"]
V.ok([v4(l_[1]) for l_ in L4] == [347, 26, 347 * 6, 347 * 20, 347 * 26] and 347 * 6 + 347 * 20 == 347 * 26 and 347 * 2 == 694,
     "o4 : tableau relu (347 × 6 = 2 082, 347 × 20 = 6 940, total 9 022) ; 694 = 347 × 2, le piège")

q = Q["o5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = FM.TABLEAUX["o5_corrige"]
(a1, a2), (b1, b2) = FM.O5
V.ok(a1 + a2 == 214 and b1 + b2 == 23 and entier(T5[3][3]) == 214 * 23
     and all(entier(T5[i_][j_]) == entier(T5[0][j_]) * entier(T5[i_][0]) for i_ in (1, 2) for j_ in (1, 2))
     and all(entier(T5[i_][3]) == entier(T5[i_][1]) + entier(T5[i_][2]) for i_ in (1, 2, 3))
     and all(entier(T5[3][j_]) == entier(T5[1][j_]) + entier(T5[2][j_]) for j_ in (1, 2, 3)),
     "o5 : grille relue (quatre produits, totaux par lignes et par colonnes, 4 922)")

# ================================================================ quiz 2
V.titre("Quiz 2 : calcul de tête, parenthèses, vérification")
q = Q["p1"]
V.vf(q, 536 + 199 == 735)
c1 = FM.CHAINES["p1_corrige"]
V.ok(c1[0] + c1[1] == c1[2] and c1[2] + c1[3] == c1[4] == 536 + 199 and c1[1] + c1[3] == 199, "p1 : chaîne 536 → +200 → 736 → −1 → 735")

q = Q["p2"]
G2 = [valeur(g_) for g_ in q["gauche"]]
D2 = [entier(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D2] for g_ in G2]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(G2)) == 4,
     "p2 : résultats recalculés (groupe d'abord), quatre résultats différents, appariement unique")
V.ok(valeur(r"7 \times 8 + 3") != valeur(r"7 \times (8 + 3)"), "p2 : enlever les parenthèses change le résultat (59 au lieu de 77)")
V.ok([(valeur(l_[0]), relation(formules(l_[1])[0]), entier(l_[2])) for l_ in FM.TABLEAUX["p2_corrige"][1:]] == [(g_, True, g_) for g_ in G2],
     "p2 : tableau relu (groupe calculé d'abord, résultat)")

q = Q["p3"]
et = q["etapes"]
V.ok(all(relation(f_) for e_ in et for f_ in formules(e_) if relation(f_) is not None)
     and [sum(1 for f_ in formules(e_) if relation(f_)) for e_ in et] == [1, 0, 1, 0, 1],
     "p3 : les trois calculs des étapes sont justes (estimation, somme, opération inverse)")
V.ok(abs((4385 + 2917) - 7300) < 100 and 4400 == round(4385, -2) and 2900 == round(2917, -2),
     "p3 : estimation à la centaine (4 400 + 2 900) proche du résultat exact")
verifie_addition("p3_corrige", 4385, 2917)

q = Q["p4"]
V.vf(q, 3912 - 1895 == 2000)
verifie_soustraction("p4_corrige", 3912, 1895)
V.ok(round(3912, -2) - round(1895, -2) == 2000 != 3912 - 1895, "p4 : l'estimation 2 000 est proche mais différente de 2 017")

q = Q["p5"]
V.saisies(q, sp.Integer(47 * 99))
V.ok([int(r_) for r_ in q["refusees"]] == [4700 - 1, 4700, 4700 + 47], "p5 : refusées = rendre 1 au lieu de 47, oublier de compenser, compenser dans le mauvais sens")
c5 = FM.CHAINES["p5_corrige"]
V.ok(c5[0] * c5[1] == c5[2] and c5[2] + c5[3] == c5[4] == 47 * 99, "p5 : chaîne 47 × 100 = 4 700, puis 4 700 − 47 = 4 653")

# ================================================================ données
V.titre("Données")
DON = [r"$238$ spectateurs", r"quatre fois autant", r"$2\,687 + 548$", r"$6\,000 - 2\,374$", r"$347 \times 26$", r"$214 \times 23$",
       r"$536 + 199$", r"$7 \times (8 + 3)$", r"$4\,385 + 2\,917$", r"$3\,912 - 1\,895$", r"$47 \times 99$"]
DEJA = [r"$128$ photos", r"$1\,548+276$", r"$5\,000-1\,236$", r"$286\times34$", r"$623-99$", r"$5\times(12+8)$", r"$38\,476+7\,859$",
        r"$4\times37\times25$", r"$407\times26$"]
controle_donnees(DON, DEJA, "128 photos, 1 548 + 276, 5 000 − 1 236, 286 × 34, 623 − 99, 5 × (12 + 8), 38 476 + 7 859, 4 × 37 × 25, 407 × 26")
controle_nombres(inherents=("99",), libelle="99 admis : multiplier par 100 − 1 est la méthode demandée ; nombres ronds admis")

# ================================================================ figures
fin_figures()
V.ok(not [n_ for n_ in FIG if n_.endswith("_enonce")], "pas de figure d'énoncé : les données sont toutes dans le texte")
V.fin()
