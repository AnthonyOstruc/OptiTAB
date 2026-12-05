# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer des fractions » (CE2, notion 353).

chaque comparaison recalculée en fractions exactes ; même dénominateur, même numérateur ou recoupage
reconnus pour chaque paire ; chaque bande et chaque point relus ; pièges recalculés : grand dénominateur pris pour
de grandes parts, numérateurs comparés sur des parts différentes, moitié prise pour « moins que la moitié ».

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
# ---------------------------------------------------------------- outils propres au quiz 353
scan_relations(40)
BD = FM.BANDES
GR = FM.GROUPES
TB = FM.TABLEAUX
DR = FM.DROITES


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def lue(b_):
    """(parts coloriées, parts) d'une bande ; les parts coloriées sont les premières."""
    n_, cs, _L = b_
    assert sorted(cs) == list(range(len(cs))), "parts coloriées non contiguës"
    return len(cs), n_


def bandes(nom):
    assert len({b_[2] for b_ in BD[nom]}) == 1, f"{nom} : bandes de longueurs différentes"
    return [lue(b_) for b_ in BD[nom]]


def signe(p_, q_):
    return ">" if Fr(*p_) > Fr(*q_) else ("<" if Fr(*p_) < Fr(*q_) else "=")


def cas(p_, q_):
    """Le cas de comparaison d'une paire : même dénominateur, même numérateur ou recoupage."""
    return "den" if p_[1] == q_[1] else ("num" if p_[0] == q_[0] else "recoupe")


# ================================================================ quiz 1
V.titre("Quiz 1 : signes, mêmes parts, même numérateur")
q = Q["w1"]
p1, q1 = fr2(q["enonce"])
S1 = re.search(r"([<>=])", q["enonce"]).group(1)


def sens1(c_):
    if "côté ouvert" in c_:
        return Fr(*fr2(c_)[0]) == max(Fr(*p1), Fr(*q1))
    lu = ">" if "plus grand" in c_ else ("<" if "plus petit" in c_ else "=")
    return fr2(c_) == [p1, q1] and lu == S1


V.cle(q, [sens1(c_) for c_ in q["choix"]])
V.ok(signe(p1, q1) == S1 and cas(p1, q1) == "den" and bandes("w1_corrige") == [p1, q1],
     f"w1 : {p1[0]}/{p1[1]} {S1} {q1[0]}/{q1[1]} est juste ; pièges : sens inversé, égalité, côté ouvert vers le plus petit")

q = Q["w2"]
f2 = formules(q["enonce"])[0]
p2, q2 = fr2(f2)
V.vf(q, bool(relation(f2)) and cas(p2, q2) == "den" and nombres(q["enonce"])[-2:] == [p2[0], q2[0]])
V.ok(bandes("w2_corrige") == [p2, q2] and "huitièmes" in q["enonce"] and p2[1] == 8, f"w2 : {p2[0]}/8 < {q2[0]}/8, mêmes parts, {p2[0]} < {q2[0]}")

q = Q["w3"]
G3 = [tuple(fr2(t_)) for t_ in q["gauche"]]


def raison(c_):
    sg = re.match(r"\$([<>])\$", c_).group(1)
    if "même taille" in c_:
        return sg, "den"
    return sg, "num+" if "plus grandes" in c_ else "num-"


def attendu(p_, q_):
    c_ = cas(p_, q_)
    if c_ == "num":
        c_ = "num+" if p_[1] < q_[1] else "num-"
    return signe(p_, q_), c_


R3 = [raison(c_) for c_ in q["droite"]]
app = [[attendu(p_, q_) == r_ for r_ in R3] for p_, q_ in G3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(cas(p_, q_) != "recoupe" for p_, q_ in G3)
     and len(set(R3)) == 4,
     f"w3 : {[(f'{p_[0]}/{p_[1]}', signe(p_, q_), f'{q_[0]}/{q_[1]}') for p_, q_ in G3]} ; signe et raison recalculés ; appariement unique")
lig3 = TB["w3_corrige"][1:]
V.ok([tuple(fr2(l_[0])) for l_ in lig3] == G3 and all(relation(l_[0].strip("$")) for l_ in lig3)
     and all(("même taille" in l_[1]) == (cas(p_, q_) == "den") for l_, (p_, q_) in zip(lig3, G3))
     and all(("plus grands" in l_[1]) == (attendu(p_, q_)[1] == "num+") for l_, (p_, q_) in zip(lig3, G3)),
     "w3 : tableau du corrigé recalculé (comparaison juste, taille des parts)")

q = Q["w4"]
p4, q4 = fr2(q["enonce"])
V.vf(q, Fr(*p4) > Fr(*q4))
V.ok(cas(p4, q4) == "num" and p4[1] > q4[1] and nombres(q["enonce"])[-2:] == [p4[1], q4[1]] and bandes("w4_corrige") == [q4, p4],
     f"w4 : même numérateur {p4[0]} ; {p4[0]}/{p4[1]} < {q4[0]}/{q4[1]} ; Tom compare les dénominateurs")

q = Q["w5"]
F5 = [formules(c_)[0] for c_ in q["choix"]]
V.cle(q, [bool(relation(f_)) for f_ in F5])
C5 = [cas(*fr2(f_)) for f_ in F5]
lig5 = TB["w5_corrige"][1:]
V.ok("recoupe" not in C5 and C5.count("den") >= 2 and C5.count("num") >= 2 and [l_[0].strip("$") for l_ in lig5] == F5
     and all((l_[1] == "juste") == bool(relation(f_)) for l_, f_ in zip(lig5, F5))
     and all(relation(formules(l_[1])[0]) for l_ in lig5 if l_[1] != "juste"),
     f"w5 : {sum(bool(relation(f_)) for f_ in F5)} comparaisons justes ; même dénominateur ou même numérateur ; tableau du corrigé recalculé")

# ================================================================ quiz 2
V.titre("Quiz 2 : recouper, graduer, la moitié et l'unité")
q = Q["x1"]
fx1 = formules(q["enonce"])[-1]
d1 = fr2(q["enonce"])
V.vf(q, bool(relation(fx1)) and Fr(*d1[0]) > Fr(*d1[1]))
D1 = DR["x1_corrige"]
V.ok(D1["den"] == 5 and D1["kmax"] == 5 and sorted(k_ for k_, _t in D1["points"]) == sorted([d1[0][0], d1[1][0]])
     and all(fr2(t_)[0] == (k_, 5) for k_, t_ in D1["points"]) and "cinquièmes" in q["enonce"],
     f"x1 : {d1[1][0]}/5 à gauche de {d1[0][0]}/5 sur la règle en cinquièmes ; points placés à leur graduation")

q = Q["x2"]
V.cle(q, [bool(relation(c_.strip("$"))) for c_ in q["choix"]])
V.ok(bandes("x2_corrige") == [(5, 6), (6, 6)] and sum(bool(relation(c_.strip("$"))) for c_ in q["choix"]) == 1,
     "x2 : une seule comparaison juste (5/6 < 1) ; pièges : sens inversé, égalité, 6/6 < 1")

q = Q["x3"]
E3 = q["etapes"]
a3, b3 = fr2(q["enonce"])
V.ok(cas(a3, b3) == "recoupe" and fr2(E3[1]) == [a3, (a3[0] * 2, a3[1] * 2)] and nombres(E3[1])[0] == 2 and a3[1] * 2 == b3[1]
     and all(relation(formules(e_)[-1]) for e_ in E3[1:]) and fr2(E3[3]) == [a3, b3] and fr2(E3[2]) == [(a3[0] * 2, b3[1]), b3]
     and bandes("x3_corrige") == [a3, (a3[0] * 2, a3[1] * 2), b3] and GR["x3_corrige"] == [(b3[1], 2)],
     f"x3 : tiers recoupés en sixièmes ; {a3[0]}/{a3[1]} = {2 * a3[0]}/{b3[1]} < {b3[0]}/{b3[1]}")

q = Q["x4"]
c4 = formules(q["enonce"])[-1]
a4, b4 = fr2(c4)
V.vf(q, bool(relation(c4)))
V.ok(cas(a4, b4) == "recoupe" and a4[0] > b4[0] and Fr(*a4) < Fr(*b4) and b4[1] * 3 == a4[1]
     and bandes("x4_corrige") == [b4, (b4[0] * 3, a4[1]), a4] and GR["x4_corrige"] == [(a4[1], 3)],
     f"x4 : {b4[0]}/{b4[1]} = {3 * b4[0]}/{a4[1]} > {a4[0]}/{a4[1]} ; Nina compare les numérateurs de parts différentes")

q = Q["x5"]
n5 = nombres(q["enonce"])[0]
rep5 = max(k_ for k_ in range(n5 + 1) if Fr(k_, n5) < Fr(1, 2))
V.saisies(q, sp.Integer(rep5))
V.ok([int(r_) for r_ in q["refusees"]] == [n5 // 2, n5 - 1] and Fr(n5 // 2, n5) == Fr(1, 2) and bandes("x5_corrige") == [(rep5, n5)],
     f"x5 : {rep5}/{n5} < 1/2 ; refusées : {n5 // 2} (exactement la moitié), {n5 - 1} (moins que l'unité)")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{6}{7} > \dfrac{3}{7}$", r"$\dfrac{5}{8} < \dfrac{7}{8}$", r"$\dfrac{2}{5} \;\ldots\; \dfrac{2}{8}$",
       r"$\dfrac{4}{9} \;\ldots\; \dfrac{4}{6}$", r"$\dfrac{5}{10}$ est plus grand que $\dfrac{5}{6}$", r"$\dfrac{7}{12} < \dfrac{7}{8}$",
       r"$\dfrac{4}{7} > \dfrac{4}{5}$", r"le point placé à $\dfrac{4}{5}$", r"$\dfrac{5}{6} < 1$", r"$\dfrac{2}{3}$ et $\dfrac{5}{6}$",
       r"$\dfrac{4}{9}$ et $\dfrac{2}{3}$"]
DEJA = [r"\dfrac{2}{7}<\dfrac{5}{7}", r"\dfrac{3}{10}<\dfrac{3}{5}", r"\dfrac{2}{6}<\dfrac{2}{4}<\dfrac{2}{3}", r"\dfrac{1}{4}=\dfrac{3}{12}",
        r"\dfrac{3}{12}<\dfrac{5}{12}", r"\dfrac{1}{3}<\dfrac{2}{3}", r"\dfrac{1}{8}<\dfrac{3}{8}<\dfrac{6}{8}", r"\dfrac{3}{8}<\dfrac{1}{2}<\dfrac{4}{6}",
        r"\dfrac{4}{5}<\dfrac{5}{5}", r"\dfrac{2}{6}<\dfrac{5}{6}", r"\dfrac{5}{12}<\dfrac{8}{12}", r"\dfrac{7}{10}>\dfrac{3}{10}",
        r"\dfrac{2}{9}<\dfrac{4}{9}<\dfrac{7}{9}", r"\dfrac{2}{3}>\dfrac{2}{9}", r"\dfrac{5}{8}>\dfrac{5}{12}", r"\dfrac{4}{10}<\dfrac{4}{8}<\dfrac{4}{5}",
        r"\dfrac{4}{10}<\dfrac{5}{10}", r"\dfrac{4}{5}>\dfrac{7}{10}", r"\dfrac{2}{3}<\dfrac{3}{4}", r"\dfrac{4}{12}<\dfrac{4}{6}",
        r"\dfrac{3}{12}<\dfrac{1}{3}", r"\dfrac{5}{8}<\dfrac{3}{4}"]
controle_donnees(DON, DEJA, "2/7 < 5/7, 3/10 < 3/5, 2/6 < 2/4 < 2/3, 4/10 < 5/10… : 22 comparaisons des sources")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
