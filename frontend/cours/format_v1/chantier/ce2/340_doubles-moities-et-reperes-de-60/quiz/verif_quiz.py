# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Doubles, moitiés et repères de 60 » (CE2, notion 340).

doubles et moitiés refaits, parties recomposées, bonds de 25 et paquets recomptés,
pièges recalculés (ajouter deux, partie oubliée, double au lieu de moitié, paire de 60 inexistante)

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
# ---------------------------------------------------------------- outils propres au quiz 340
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def bandes(nom):
    return [b_["parts"] for b_ in FO[nom]["bandes"]]


V.ok(all(len({b_["u"] for b_ in d_["bandes"]}) == 1 for d_ in FO.values() if "bandes" in d_),
     "bandes : une seule échelle par figure (les parts sont proportionnelles aux nombres)")

# ================================================================ quiz 1
V.titre("Quiz 1 : doubler et partager")
q = Q["o1"]
n1 = nombres(q["enonce"])[0]
C1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == 2 * n1 for c_ in C1])
V.ok(sorted(C1) == sorted([2 * n1, n1 + 2, n1 // 2, 3 * n1]) and bandes("o1_corrige") == [[n1, n1]],
     f"o1 : double de {n1} = {2 * n1} ; pièges {n1 + 2} (ajouter deux), {n1 // 2} (moitié), {3 * n1} (triple) ; bande de deux parts de {n1}")

q = Q["o2"]
n2, m2 = nombres(q["enonce"])
V.vf(q, 2 * m2 == n2)
V.ok(bandes("o2_corrige") == [[n2], [m2, m2]], f"o2 : {m2} + {m2} = {n2} ; bande de {n2} et deux parts égales de {m2} à la même échelle")

q = Q["o3"]


def calcule(g_):
    n_ = nombres(g_)[0]
    return 2 * n_ if "double" in g_ else Fr(n_, 2)


R3 = [calcule(g_) for g_ in q["gauche"]]
app = [[r_ == entier(d_) for d_ in q["droite"]] for r_ in R3]
lig = TB["o3_corrige"][1:]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(nombres(l_[0]) == nombres(g_) and sum(nombres(l_[1])[:2]) == nombres(g_)[0]
             and nombres(l_[1])[2:] == [(2 * p_ if "double" in g_ else Fr(p_, 2)) for p_ in nombres(l_[1])[:2]]
             and sum(nombres(l_[1])[2:]) == entier(l_[2]) == R3[i_] for i_, (l_, g_) in enumerate(zip(lig, q["gauche"]))),
     f"o3 : résultats {[int(r_) for r_ in R3]} ; parties recomposées, doublées ou partagées une à une ; appariement unique")

q = Q["o4"]
f4 = formules(q["enonce"])
n4, a4, b4 = [entier(x_) for x_ in f4[:3]]
dit4 = entier(f4[3].split("=")[1])
V.vf(q, 2 * dit4 == n4)
V.ok(a4 + b4 == n4 and nombres(f4[3])[:2] == [a4 // 2, b4] and dit4 == a4 // 2 + b4
     and FO["o4_corrige"]["arbres"] == [{"nombre": n4, "parties": [a4, b4], "op": 2, "images": [a4 // 2, b4 // 2]}],
     f"o4 : moitié de {n4} = {a4 // 2} + {b4 // 2} = {n4 // 2} ; Tom garde {b4} entier : {dit4}")

q = Q["o5"]
n5 = nombres(q["enonce"])[0]
c5 = q["choix"]


def decoupage(c_):
    f_ = formules(c_)
    p_ = [entier(x_) for x_ in f_[0].split("=")[1].split("+")]
    m_ = [entier(x_) for x_ in f_[1].split("=")[0].split("+")]
    return relation(f_[0]) and relation(f_[1]) and m_ == [x_ // 2 for x_ in p_] and all(x_ % 2 == 0 for x_ in p_)


V.cle(q, [decoupage(c5[0]), decoupage(c5[1]), relation(formules(c5[2])[0]) and nombres(c5[2])[:2] == [n5 // 2] * 2,
          decoupage(c5[3]), nombres(c5[4])[1] == n5 // 2])
V.ok(entier(formules(c5[3])[1].split("=")[1]) == 200 + 30 and nombres(c5[4])[1] == 2 * n5
     and FO["o5_corrige"]["arbres"][0]["images"] == [200, 15],
     f"o5 : moitié de {n5} = {n5 // 2} par deux découpages ; pièges : partie 30 non partagée, double {2 * n5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : doubles, 25 et 60")
q = Q["p1"]
a6, d6, m6, r6 = nombres(q["enonce"])
V.vf(q, 2 * a6 == d6 and m6 == d6 and r6 == a6)
V.ok(FO["p1_corrige"]["double"] == (a6, d6) and a6 in range(1, 21), f"p1 : {a6} + {a6} = {d6} : fait du tableau, lu dans les deux sens")

q = Q["p2"]
g7, n7 = nombres(q["enonce"])
V.cle(q, [entier(c_) * g7 == n7 for c_ in q["choix"]])
V.ok(sorted(entier(c_) for c_ in q["choix"]) == sorted([n7 // g7, n7 // g7 - 1, n7 // g7 + 1, 2 * g7])
     and FO["p2_corrige"] == {"pas": 25, "bonds": n7 // g7, "etiquettes": list(range(0, n7 + 1, 25))},
     f"p2 : {n7} = {n7 // g7} × {g7} ; droite de 25 en 25 jusqu'à {n7}, {n7 // g7} bonds")

q = Q["p3"]
tot8, pots = nombres(q["enonce"])
E8 = q["etapes"]
V.ok(nombres(E8[1])[:2] == [tot8, tot8 // 2] and nombres(E8[2])[:2] == [tot8 // 2, tot8 // 4] and relation(formules(E8[3])[0])
     and nombres(E8[3])[:3] == [pots, tot8 // pots, tot8] and pots == 4 and tot8 % 4 == 0
     and bandes("p3_corrige") == [[tot8], [tot8 // 2] * 2, [tot8 // 4] * 4],
     f"p3 : {tot8} en {pots} : moitié {tot8 // 2}, puis moitié de la moitié {tot8 // 4} ; bandes à la même échelle")

q = Q["p4"]
j9, k9 = nombres(q["enonce"])
V.vf(q, j9 % k9 == 0)
V.ok(FO["p4_corrige"]["paquets"] == [j9 // k9] * k9 and FO["p4_corrige"]["reste"] == j9 % k9 == 4 and k9 * (j9 // k9 + 1) == 64,
     f"p4 : {k9} × {j9 // k9} = {k9 * (j9 // k9)}, reste {j9 % k9} ; {k9} × {j9 // k9 + 1} = {k9 * (j9 // k9 + 1)}")
paires = [(a_, 60 // a_) for a_ in range(1, 8) if 60 % a_ == 0 and a_ <= 60 // a_]
V.ok(paires == [(1, 60), (2, 30), (3, 20), (4, 15), (5, 12), (6, 10)], f"les six paires de 60 recalculées : {paires}")

q = Q["p5"]
g10, b10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(g10 * b10))
V.ok([int(r_) for r_ in q["refusees"]] == [g10 * (b10 - 1), g10 * (b10 + 1), g10 + b10]
     and FO["p5_corrige"] == {"pas": 25, "bonds": b10, "etiquettes": list(range(0, g10 * b10 + 1, 25))},
     f"p5 : {b10} × {g10} = 4 × 25 + 3 × 25 = {g10 * b10} ; refusées : un groupe de moins, un de plus, addition")

# ================================================================ données
V.titre("Données")
DON = [r"double de $34$", r"moitié de $58$", r"double de $38$", r"moitié de $96$", r"double de $135$", r"moitié de $520$",
       r"moitié de $680$", r"moitié de $430$", r"$125$", r"$60$ crayons", r"$8$ paquets égaux", r"$25$ perles"]
DEJA = ["doubles de 35, de 60 et de 75", "moitiés de 90, 120 et 150", "Pour doubler 250", "moitié de $900$", "parts de $25$ faut-il pour faire $200$"]
controle_donnees(DON, DEJA, "doubles de 35, 60, 75 ; moitiés de 90, 120, 150 ; doubler 250 ; moitié de 900 ; 200 en parts de 25")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
