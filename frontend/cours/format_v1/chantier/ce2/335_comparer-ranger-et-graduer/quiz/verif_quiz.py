# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer, ranger et graduer » (CE2, notion 335).

Vérifications : comparaisons et premier rang différent recalculés, rangement décroissant, pas des graduations tirés
des étiquettes dessinées, points lus, entiers intercalés.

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
# ---------------------------------------------------------------- outils propres au quiz 335
scan_relations(14)
TB = FM.TABLEAUX
FO = FM.FORMES
RANGS_N = ("milliers", "centaines", "dizaines", "unités")


def premier_diff(a_, b_):
    """Indice (0 = milliers … 3 = unités) du premier rang différent de deux nombres à 4 chiffres."""
    return next(i_ for i_, (x_, y_) in enumerate(zip("%04d" % a_, "%04d" % b_)) if x_ != y_)


def lignes_ok(nom, nombres_):
    return [[entier(l_[0])] + [int(c_.strip("$")) for c_ in l_[1:]] for l_ in TB[nom][1:]] == \
        [[n_] + [int(c_) for c_ in "%04d" % n_] for n_ in nombres_]


def grad_val(nom):
    """Pas et valeur de chaque trait d'une graduation, à partir de deux étiquettes."""
    g_ = FO[nom]["grad"]
    (k1, t1), (k2, t2) = sorted(g_["bas"].items())[:2]
    pas = Fr(entier(t2) - entier(t1), k2 - k1)
    return pas, (lambda k: entier(t1) + (k - k1) * pas)


# ================================================================ quiz 1
V.titre("Quiz 1 : comparer et ranger")
q = Q["e1"]
n1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [v_ == max(n1) for v_ in n1])
V.ok(lignes_ok("e1_corrige", n1) and len({str(v_)[0] for v_ in n1}) == 1 and sorted(n1)[-2] == 8109 and premier_diff(8190, 8109) == 2,
     f"e1 : {n1} : milliers égaux, centaines puis dizaines décident : {max(n1)} ; tableau recalculé")

q = Q["e2"]
a2, b2 = [entier(m_) for m_ in re.split(r"<", formules(q["enonce"])[0])]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok(FO["e2_corrige"] == {"paire": (a2, b2), "rang": premier_diff(a2, b2) + 1} and lignes_ok("e2_corrige", [a2, b2])
     and premier_diff(a2, b2) == 2, f"e2 : {a2} et {b2} : premier rang différent = dizaines (0 < 2)")

q = Q["e3"]
P3 = [nombres(g_) for g_ in q["gauche"]]
app = [[RANGS_N[premier_diff(a_, b_)] == d_.replace("les ", "") for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1,
     f"e3 : premier rang différent de chaque paire {[RANGS_N[premier_diff(a_, b_)] for a_, b_ in P3]} ; appariement unique")
V.ok([(nombres(l_[0]), l_[1]) for l_ in TB["e3_corrige"][1:]] == [(p_, RANGS_N[premier_diff(*p_)]) for p_ in P3]
     and all(relation(formules(l_[2])[0]) for l_ in TB["e3_corrige"][1:]), "e3 : tableau du corrigé (rang, signe) recalculé")

q = Q["e4"]
a4, b4 = [entier(f_) for f_ in formules(q["enonce"])[:2]]
V.vf(q, a4 > b4)
V.ok(FO["e4_corrige"] == {"paire": (a4, b4), "rang": 1} and premier_diff(a4, b4) == 0 and str(a4).count("9") > str(b4).count("9")
     and lignes_ok("e4_corrige", [a4, b4]), f"e4 : {a4} < {b4} (milliers) malgré plus de 9")

q = Q["e5"]
n5 = [entier(f_) for f_ in formules(q["enonce"])]
dec = sorted(n5, reverse=True)


def affirme(c_):
    v_ = [entier(f_) for f_ in formules(c_)]
    if "commence par" in c_:
        return dec[0] == v_[0]
    if "finit par" in c_:
        return dec[-1] == v_[0]
    if "juste après" in c_:
        return dec.index(v_[0]) == dec.index(v_[1]) + 1
    if "avant" in c_:
        return dec.index(v_[0]) < dec.index(v_[1])
    raise ValueError(c_)


V.cle(q, [affirme(c_) for c_ in q["choix"]])
V.ok(FO["e5_corrige"]["rangement"] == dec and [entier(l_[1]) for l_ in TB["e5_corrige"][1:]] == dec
     and [entier(l_[2]) for l_ in TB["e5_corrige"][1:]] == [d_ // 100 % 10 for d_ in dec] and "décroissant" in q["enonce"] and len(set(n5)) == 5,
     f"e5 : ordre décroissant {dec} ; affirmations recalculées")

# ================================================================ quiz 2
V.titre("Quiz 2 : encadrer et graduer")
q = Q["f1"]
f1 = formules(q["enonce"])[0]
a1, m1, b1 = [entier(x_) for x_ in f1.split("<")]
V.vf(q, relation(f1) and a1 % 10 == 0 and b1 == a1 + 10)
pas1, val1 = grad_val("f1_corrige")
V.ok(pas1 == 1 and val1(FO["f1_corrige"]["points"][r"$5\,836$"]) == m1 and val1(0) == a1 and val1(10) == b1,
     f"f1 : {a1} < {m1} < {b1} : dizaines consécutives ; point placé au trait {m1 - a1} d'une graduation de pas 1")

q = Q["f2"]
pas2, val2 = grad_val("f2_enonce")
n2 = FO["f2_enonce"]["grad"]["n"]
V.cle(q, [entier(c_) == pas2 for c_ in q["choix"]])
V.ok(pas2 == 50 and sorted(entier(c_) for c_ in q["choix"]) == sorted([pas2, (val2(n2) - val2(0)) // (n2 + 1), 100, val2(n2) - val2(0)])
     and all(entier(t_) == val2(k) for k, t_ in FO["f2_corrige"]["grad"]["bas"].items()),
     f"f2 : {val2(n2) - val2(0)} sur {n2} intervalles : pas {pas2} ; piège {(val2(n2) - val2(0)) // (n2 + 1)} (traits) ; étiquettes du corrigé recalculées")

q = Q["f3"]
bo3 = [entier(f_) for f_ in formules(q["enonce"])]
V.ok([entier(e_) for e_ in q["etapes"]] == list(range(bo3[0] + 1, bo3[1])) and 4000 in range(bo3[0] + 1, bo3[1])
     and {k: entier(t_) for k, t_ in FO["f3_corrige"]["grad"]["bas"].items()} == {k: bo3[0] + k for k in range(7)},
     f"f3 : entiers strictement entre {bo3[0]} et {bo3[1]} : {list(range(bo3[0] + 1, bo3[1]))} (passage du millier)")

q = Q["f4"]
pas4, val4 = grad_val("f4_enonce")
kA = FO["f4_enonce"]["points"]["A"]
dit4 = entier(formules(q["enonce"])[-1])
V.vf(q, val4(kA) == dit4)
V.ok(pas4 == 100 and val4(kA) == 8300 and dit4 == val4(kA + 1) and FO["f4_corrige"]["points"]["A"] == kA,
     f"f4 : pas {pas4}, A au trait {kA} : {val4(kA)} ; {dit4} = un trait compté en trop")

q = Q["f5"]
pas5, val5 = grad_val("f5_enonce")
kM = FO["f5_enonce"]["points"]["M"]
V.saisies(q, sp.Integer(val5(kM)))
V.ok(val5(0) == 0 and pas5 == nombres(q["enonce"])[1] == 500 and [int(r_) for r_ in q["refusees"]] == [kM, val5(kM - 1), val5(kM + 1)]
     and FO["f5_corrige"]["points"]["M"] == kM, f"f5 : M au trait {kM} depuis l'origine, pas {pas5} : {val5(kM)} unités")

interdits_enonces({"f2_enonce": ["50", "1250", "1300", "1350"], "f4_enonce": ["8300", "8400", "100"], "f5_enonce": ["3500", "7"]})

# ================================================================ données
V.titre("Données")
DON = [r"$8\,190$", r"$3\,502$", r"$5\,384$", r"$2\,989$", r"$7\,610$", r"$5\,836$", r"$3\,996$", r"$8\,400$", r"représente $500$ unités"]
DEJA = [r"$6\,909$", r"$4\,099$", r"$6\,473$", r"$4\,098$", r"$6\,243$", r"$3\,786$", r"$2\,405$", r"$4\,087$"]
controle_donnees(DON, DEJA, "6 909, 4 099, 6 473, 4 098, 6 243, 3 786, 2 405, 4 087")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
