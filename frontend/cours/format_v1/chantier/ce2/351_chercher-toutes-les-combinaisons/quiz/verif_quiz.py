# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Chercher toutes les combinaisons » (CE2, notion 351).

chaque liste de codes reconstruite, doublons et oublis cherchés, chaque comptage refait par multiplication ;
pièges recalculés : additionner les options, chemin trop court, code écrit dans l'autre ordre, doublon qui cache un oubli.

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
# ---------------------------------------------------------------- outils propres au quiz 351
scan_relations(20)
TB = FM.TABLEAUX
FO = FM.FORMES
TR = "‑"


def options(t_):
    """Options entre parenthèses : « (fine F ou épaisse E) » -> ['F', 'E'] ; chiffres compris."""
    return [re.findall(r"(?<![\w‑])([A-Z]|\d)(?![\w‑])", g_) for g_ in re.findall(r"\(([^)]*)\)", t_)]


def tableau_ok(nom, L_, C_, sep="-"):
    d_ = FO[nom]
    cases = d_["cases"]
    return (d_["lignes"] == list(L_) and d_["colonnes"] == list(C_) and len(cases) == len(set(cases)) == len(L_) * len(C_)
            and sorted(cases) == sorted("%s%s%s" % (a_, sep, b_) for a_ in L_ for b_ in C_))


def arbre_ok(nom, n1, n2, n3, premier):
    d_ = FO[nom]
    f_ = d_["feuilles"]
    return d_["niveaux"] == [n1, n2, n3] and len(f_) == len(set(f_)) == n2 * n3 and all(x_.startswith(premier + "-") for x_ in f_)


# ================================================================ quiz 1
V.titre("Quiz 1 : choix complets et tableau")
q = Q["s1"]
B1, G1 = ["L", "J"], ["C", "M", "B"]
V.ok(all(re.search(r"\b%s\b" % x_, q["enonce"]) for x_ in B1 + G1), "s1 : boissons L, J et gâteaux C, M, B lus dans l'énoncé")


def complet(c_):
    p_ = c_.split(TR)
    return len(p_) == 2 and p_[0] in B1 and p_[1] in G1


V.cle(q, [complet(c_) for c_ in q["choix"]])
V.ok(tableau_ok("s1_corrige", B1, G1) and sum(complet(c_) for c_ in q["choix"]) == 1,
     "s1 : un seul code complet (une boisson puis un gâteau) ; pièges : deux boissons, deux gâteaux, code incomplet")

q = Q["s2"]
a2, b2, n2 = nombres(q["enonce"])[:3]
V.vf(q, a2 * b2 == n2)
V.ok(tableau_ok("s2_corrige", ["A", "B", "C"][:a2], [str(k_) for k_ in range(1, b2 + 1)]), f"s2 : {a2} × {b2} = {a2 * b2} cases toutes différentes")

q = Q["s3"]
P3 = [nombres(g_)[:2] for g_ in q["gauche"]]
R3 = [a_ * b_ for a_, b_ in P3]
app = [[r_ == entier(d_) for d_ in q["droite"]] for r_ in R3]
lig = TB["s3_corrige"][1:]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and not set(a_ + b_ for a_, b_ in P3) & set(R3)
     and all(nombres(l_[0]) == p_ and relation(l_[1].strip("$")) and val(l_[1].strip("$").split("=")[0]) == r_
             for l_, p_, r_ in zip(lig, P3, R3)),
     f"s3 : {R3} ; aucune somme d'options parmi les réponses ; tableau recalculé ; appariement unique")

q = Q["s4"]
a4, b4 = nombres(q["enonce"])[:2]
dit4 = nombres(q["enonce"])[-1]
V.vf(q, dit4 == a4 * b4)
V.ok(dit4 == a4 + b4 and tableau_ok("s4_corrige", [str(k_) for k_ in range(1, a4 + 1)], ["a", "b", "c"][:b4]),
     f"s4 : {a4} × {b4} = {a4 * b4} glaces ; Tom additionne ({dit4})")

q = Q["s5"]
L5, D5 = ["P", "Q", "R"], ["2", "4", "6", "8"]
codes5 = {l_ + d_ for l_ in L5 for d_ in D5}
V.ok(all(re.search(r"\b%s\b" % x_, q["enonce"]) for x_ in L5 + D5), "s5 : lettres P, Q, R et chiffres 2, 4, 6, 8 lus dans l'énoncé")


def juste5(c_):
    f_ = formules(c_)
    if f_:
        return bool(relation(f_[0])) and val(f_[0].split("=")[1]) == len(codes5)
    inv = re.findall(r"\b(\d)([PQR])\b", c_)
    if inv:
        return not any(l_ + d_ in codes5 for d_, l_ in inv)
    vus = re.findall(r"\b[PQR][2468]\b", c_)
    if c_.startswith("Avec la lettre"):
        l_ = re.search(r"lettre ([PQR])", c_).group(1)
        return sorted(vus) == sorted(x_ for x_ in codes5 if x_[0] == l_)
    return bool(vus) and all(x_ in codes5 for x_ in vus)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(tableau_ok("s5_corrige", L5, D5, sep=""), f"s5 : {len(codes5)} codes lettre-chiffre ; 6R n'est pas un nouveau code")

# ================================================================ quiz 2
V.titre("Quiz 2 : ajouter, l'arbre et vérifier")
q = Q["t1"]
j6, t6, n6, k6, s6 = nombres(q["enonce"])[:5]
V.vf(q, n6 == j6 * t6 and k6 == j6 and s6 == j6 * (t6 + 1))
V.ok(tableau_ok("t1_corrige", ["1", "2", "3"], ["a", "b", "c"]) and n6 + k6 == s6,
     f"t1 : {j6} × {t6} = {n6} ; une colonne de plus : {k6} tenues nouvelles ; {n6} + {k6} = {s6} = {j6} × {t6 + 1}")

q = Q["t2"]
O7 = options(q["enonce"])
n7 = [len(o_) for o_ in O7]
N7 = n7[0] * n7[1] * n7[2]
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == N7 for c_ in C7])
V.ok(len(O7) == 3 and sorted(C7) == sorted([N7, sum(n7), n7[0] * n7[1], n7[1] * n7[2]]) and arbre_ok("t2_corrige", *n7, O7[0][0]),
     f"t2 : {n7[0]} × {n7[1]} × {n7[2]} = {N7} ; pièges : somme ({sum(n7)}), chemin trop court ({n7[0] * n7[1]}), pâte oubliée ({n7[1] * n7[2]})")

q = Q["t3"]
E8 = q["etapes"]
L8, D8 = ["X", "Y"], ["3", "5", "7", "9"]
f82 = formules(E8[2])[0]
V.ok(re.findall(r"\b[XY]\d\b", E8[0]) == ["X" + d_ for d_ in D8] and re.findall(r"\b[XY]\d\b", E8[1]) == ["Y" + d_ for d_ in D8]
     and relation(f82) and val(f82.split("=")[1]) == len(L8) * len(D8) and tableau_ok("t3_corrige", L8, D8, sep=""),
     "t3 : X avec tous les chiffres, puis Y ; 2 × 4 = 8 codes ; vérification")

q = Q["t4"]
F9, S9 = ["J", "V"], ["S", "C", "F"]
liste9 = re.findall(r"\b([JV])‑([SCF])\b", q["enonce"])
tous9 = {(a_, b_) for a_ in F9 for b_ in S9}
V.vf(q, set(liste9) == tous9)
V.ok(len(liste9) == len(tous9) == 6 and len(liste9) - len(set(liste9)) == 1 and tous9 - set(liste9) == {("V", "F")}
     and tableau_ok("t4_corrige", F9, S9) and TB["t4_corrige"][2][3] == "V-F",
     f"t4 : {len(liste9)} codes écrits, {len(set(liste9))} différents ; doublon V‑S, oubli V‑F (case en orange)")

q = Q["t5"]
O10 = options(q["enonce"])
n10 = [len(o_) for o_ in O10]
N10 = n10[0] * n10[1] * n10[2]
V.saisies(q, sp.Integer(N10))
V.ok(len(O10) == 3 and [int(r_) for r_ in q["refusees"]] == [sum(n10), n10[0] * n10[1]] and arbre_ok("t5_corrige", *n10, O10[0][0]),
     f"t5 : {n10[0]} × {n10[1]} × {n10[2]} = {N10} ; refusées : somme ({sum(n10)}), couleur oubliée ({n10[0] * n10[1]})")

V.ok(sum(q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2
     and sum(not q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2, "vrai-faux : 2 vrais et 2 faux")

# ================================================================ données
V.titre("Données")
DON = [r"lait L ou jus J", r"$3$ bonnets et $5$ écharpes", r"$2$ boissons et $7$ gâteaux", r"$4$ parfums et $3$ coulis",
       r"P, Q ou R", r"$3$ jupes et $2$ tee-shirts", r"fine F ou épaisse E", r"X ou Y", r"jaune J ou vert V", r"rouge R ou vert V"]
DEJA = ["2 × 3 = 6", "2 + 3 = 5", "3 × 3 = 9", "4 × 2 = 8", "2 × 2 = 4", "4 + 2 = 6"]
controle_donnees(DON, DEJA, "2 × 3, 2 + 3, 3 × 3, 4 × 2, 2 × 2, 4 + 2")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
