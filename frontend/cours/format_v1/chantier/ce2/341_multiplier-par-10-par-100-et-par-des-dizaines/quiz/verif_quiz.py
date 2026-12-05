# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier par 10, par 100 et par des dizaines » (CE2, notion 341).

chaque produit refait, rang d'arrivée de chaque chiffre recalculé, zéros intérieurs gardés, dizaines recomptées ;
pièges recalculés (ajouter au lieu de multiplier, zéro intérieur perdu, rang de trop).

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
# ---------------------------------------------------------------- outils propres au quiz 341
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES
RANG_MOT = {"unités": 0, "dizaines": 1, "centaines": 2, "milliers": 3}


def chiffre(n_, r_):
    return n_ // 10 ** r_ % 10


def produit(f_):
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


def glisse_ok(nom, n_, ks):
    g_ = FO[nom]["glisse"]
    vals = [n_]
    for k in ks:
        vals.append(vals[-1] * 10 ** k)
    fl = [(i, r, r + k) for i, k in enumerate(ks, start=1) for r in range(len(str(vals[i - 1])))]
    zs = [(i, r) for i, k in enumerate(ks, start=1) for r in range(k)]
    return (g_["lignes"] == vals and g_["fleches"] == fl and g_["zeros"] == zs
            and all(chiffre(vals[i], r + k) == chiffre(vals[i - 1], r) for i, k in enumerate(ks, start=1) for r in range(len(str(vals[i - 1])))))


noms_g = [n_ for n_, d_ in FO.items() if "glisse" in d_]
V.ok(len(noms_g) == 6 and all(glisse_ok(n_, FO[n_]["glisse"]["depart"], FO[n_]["glisse"]["decalages"]) for n_ in noms_g),
     f"les {len(noms_g)} tableaux de numération : chaque chiffre arrive un ou deux rangs plus à gauche (flèche par chiffre), zéros ajoutés aux rangs vidés")

# ================================================================ quiz 1
V.titre("Quiz 1 : par 10 et par 100")
q = Q["q1"]
n1, k1 = produit(formules(q["enonce"])[0])
C1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == n1 * k1 for c_ in C1])
V.ok(sorted(C1) == sorted([n1 * 10, n1 + 10, n1 * 100, int(str(n1)[0] + "0" + str(n1)[1:])]) and glisse_ok("q1_corrige", n1, [1]),
     f"q1 : {n1} × 10 = {n1 * 10} ; pièges {n1 + 10} (ajouter 10), {n1 * 100} (deux rangs), zéro mal placé")

q = Q["q2"]
f2 = formules(q["enonce"])[0]
n2, _k = produit(f2.split("=")[0])
V.vf(q, relation(f2) and chiffre(n2, 1) == 0 and chiffre(n2 * 10, 2) == 0)
V.ok(glisse_ok("q2_corrige", n2, [1]), f"q2 : {n2} × 10 = {n2 * 10} ; le zéro des dizaines passe aux centaines")

q = Q["q3"]
P3 = [produit(formules(g_)[0]) for g_ in q["gauche"]]
app = [[a_ * b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(b_ == 100 for _a, b_ in P3)
     and [entier(l_[1]) for l_ in TB["q3_corrige"][1:]] == [a_ * b_ for a_, b_ in P3]
     and all(l_[1].count("{\\color{otGreenDark}00}") == 1 for l_ in TB["q3_corrige"][1:]),
     f"q3 : produits {[a_ * b_ for a_, b_ in P3]} ; deux zéros ajoutés (en vert) ; appariement unique")

q = Q["q4"]
n4, k4 = produit(formules(q["enonce"])[0])
dit4 = entier(formules(q["enonce"])[1])
V.vf(q, n4 * k4 == dit4)
V.ok(dit4 == int(str(n4).replace("0", "")) * k4 and glisse_ok("q4_corrige", n4, [2]),
     f"q4 : {n4} × 100 = {n4 * 100} ; Nina perd le zéro intérieur : {dit4}")

q = Q["q5"]
n5, k5 = produit(formules(q["enonce"])[0])
c5 = q["choix"]


def rang_affirme(c_):
    d_ = nombres(c_)[0]
    mot = next(m_ for m_ in RANG_MOT if m_ in c_)
    r0 = str(n5)[::-1].index(str(d_))
    return r0 + 2 == RANG_MOT[mot]


f52 = formules(c5[2])
V.cle(q, [entier(c5[0]) == n5 * k5, rang_affirme(c5[1]), relation(f52[0]) and val(f52[1]) == n5 * k5,
          entier(c5[3]) == n5 * k5, rang_affirme(c5[4])])
V.ok(entier(c5[3]) == n5 + k5 and glisse_ok("q5_corrige", n5, [1, 1]), f"q5 : {n5} × 100 = {n5 * k5} en deux étapes ; piège {n5 + k5} (addition)")

# ================================================================ quiz 2
V.titre("Quiz 2 : dizaines, contrôle et problèmes")
q = Q["r1"]
f6 = formules(q["enonce"])[0]
a6, b6 = produit(f6.split("=")[0])
V.vf(q, relation(f6))
V.ok(FO["r1_corrige"]["barres"] == [b6 // 10] * a6 and b6 % 10 == 0, f"r1 : {a6} × {b6} = {a6 * b6} : {a6} groupes de {b6 // 10} barres de dix dessinés")

q = Q["r2"]
n7, k7 = produit(formules(q["enonce"])[0])
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == chiffre(n7 * k7, 1) for c_ in C7])
V.ok(sorted(C7) == sorted([chiffre(n7, 0), chiffre(n7, 1), chiffre(n7, 2), 0]) and glisse_ok("r2_corrige", n7, [1]),
     f"r2 : {n7} × 10 = {n7 * 10} : chiffre des dizaines {chiffre(n7 * 10, 1)} (ancien chiffre des unités)")

q = Q["r3"]
a8, b8 = produit(formules(q["enonce"])[0])
E8 = q["etapes"]
V.ok(nombres(E8[0]) == [b8, b8 // 10] and relation(formules(E8[1])[0]) and nombres(E8[1])[:3] == [a8, b8 // 10, a8 * b8 // 10]
     and nombres(E8[2]) == [a8 * b8 // 10, a8 * b8] and relation(formules(E8[3])[0]) and val(formules(E8[3])[0].split("=")[1]) == a8 * b8
     and FO["r3_corrige"]["barres"] == [b8 // 10] * a8,
     f"r3 : {a8} × {b8} : {b8 // 10} dizaines, table {a8} × {b8 // 10} = {a8 * b8 // 10}, soit {a8 * b8} ; étapes enchaînées")

q = Q["r4"]
f9 = formules(q["enonce"])
n9, k9 = produit(f9[0])
dit9 = entier(f9[2])
V.vf(q, n9 * k9 == dit9)
V.ok(dit9 == n9 + entier(f9[1]) and glisse_ok("r4_corrige", n9, [1]), f"r4 : {n9} × 10 = {n9 * 10} ; Malik : {n9} + 10 = {dit9}")

q = Q["r5"]
b10, c10, p10, d10 = nombres(q["enonce"])[:4]
V.saisies(q, sp.Integer(b10 * c10 + p10 * d10))
V.ok([int(r_) for r_ in q["refusees"]] == [b10 * c10 + p10 * d10 // 10, b10 + c10 + p10 + d10]
     and FO["r5_corrige"] == {"boites": [c10] * b10, "paquets": [d10] * p10},
     f"r5 : {b10} × {c10} + {p10} × {d10} = {b10 * c10 + p10 * d10} ; refusées : dizaines oubliées, tout additionné")

# ================================================================ données
V.titre("Données")
DON = [r"$736 \times 10$", r"$509 \times 10$", r"$27 \times 100$", r"$308 \times 100$", r"$64 \times 100$", r"$150 \times 100$",
       r"$802 \times 100$", r"$48 \times 100$", r"$7 \times 40$", r"$253 \times 10$", r"$8 \times 60$", r"$32 \times 10$",
       r"$7$ paquets de $30$ feutres"]
DEJA = ["724 × 10", "406 × 10", "34 × 100", "58 × 100", "805 × 10", "7 × 80", "45 × 100"]
controle_donnees(DON, DEJA, "724 × 10, 406 × 10, 34 × 100, 58 × 100, 805 × 10, 7 × 80, 45 × 100")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
