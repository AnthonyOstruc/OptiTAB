# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Réunir et enlever des fractions » (CE1, notion 389).

bandes relues (parts égales, parts de chaque couleur, parts barrées), sommes, différences et compléments recalculés en fractions exactes, pièges retrouvés (dénominateurs ajoutés, parts barrées prises pour le reste, une seule soustraction)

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
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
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
# ---------------------------------------------------------------- outils propres au quiz 389
from fractions import Fraction as Fr_

scan_relations(0)
FO = FM.FORMES
BD, DQ, GRL = FM.BANDES, FM.DISQUES, FM.GRILLES
C1, C2, V1, V2, GRIS = FM.C1, FM.C2, FM.V1, FM.V2, FM.GRIS
CH = {"un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10}
DEN = {"quart": 4, "cinquième": 5, "sixième": 6, "huitième": 8, "dixième": 10}
PLUR = {v_: k_ + "s" for k_, v_ in DEN.items()}


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def lus(t_):
    """Fractions écrites en lettres, dans l'ordre : « un cinquième » → (1, 5)."""
    return [(CH[a_], DEN[b_[:-1] if b_.endswith("s") else b_])
            for a_, b_ in re.findall(r"\b(un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix) (quarts?|cinquièmes?|sixièmes?|huitièmes?|dixièmes?)\b", t_.lower())]


def F(f_):
    return Fr_(*f_)


def morceaux(b_, c1, c2):
    """(n, a, b) d'une bande : a parts de couleur c1 puis b parts de couleur c2, contiguës depuis la gauche."""
    n_, cs, _L = b_
    a_ = sorted(i_ for i_, c_ in cs.items() if c_ == c1)
    b2 = sorted(i_ for i_, c_ in cs.items() if c_ == c2)
    assert a_ == list(range(len(a_))) and b2 == list(range(len(a_), len(a_) + len(b2))) and len(cs) == len(a_) + len(b2), cs
    return n_, len(a_), len(b2)


def reunion_ok(id_, n_, a_, b_):
    e_, c_ = BD[id_ + "_enonce"], BD[id_ + "_corrige"]
    return (len(e_) == len(c_) == 1 and morceaux(e_[0], C1, C2) == (n_, a_, b_) and morceaux(c_[0], V1, V2) == (n_, a_, b_)
            and FO[id_ + "_enonce"] == FO[id_ + "_corrige"] == {"n": n_, "morceaux": [a_, b_]})


def enlever_ok(id_, n_, a_, k_):
    (ne, ce, _), = BD[id_ + "_enonce"]
    (nc, cc, _), = BD[id_ + "_corrige"]
    return (ne == nc == n_ and ce == {i_: C1 for i_ in range(a_)} and cc == {**{i_: V1 for i_ in range(a_ - k_)}, **{i_: GRIS for i_ in range(a_ - k_, a_)}}
            and FO[id_ + "_corrige"]["barrees"] == list(range(a_ - k_, a_)) and FO[id_ + "_enonce"]["barrees"] == []
            and sum(c_ == V1 for c_ in cc.values()) == a_ - k_)


# ================================================================ quiz 1
V.titre("Quiz 1 : réunir des parts")
q = Q["m1"]
f1a, f1b = fr2(q["enonce"])
c1_ = [fr2(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == (f1a[0] + f1b[0], f1a[1]) for c_ in c1_])
V.ok(f1a[1] == f1b[1] and F(c1_[0]) == F(f1a) + F(f1b) and c1_[1:] == [(f1a[0] + f1b[0], 2 * f1a[1]), (f1b[0] - f1a[0], f1a[1]), (f1a[1], f1a[0] + f1b[0])]
     and reunion_ok("m1", f1a[1], f1a[0], f1b[0]),
     f"m1 : {f1a} + {f1b} = {c1_[0]} ; pièges : dénominateurs ajoutés, différence, fraction retournée ; bande {f1a[0]} + {f1b[0]} parts")

q = Q["m2"]
l2 = lus(q["enonce"])
V.vf(q, F(l2[0]) + F(l2[1]) == F(l2[2]))
V.ok(len(l2) == 3 and l2[2] == (l2[0][0] + l2[1][0], l2[0][1] + l2[1][1]) and reunion_ok("m2", l2[0][1], l2[0][0], l2[1][0]),
     f"m2 : {l2[0]} + {l2[1]} = {F(l2[0]) + F(l2[1])}, et non {l2[2]} (dénominateurs ajoutés)")

q = Q["m3"]
g3 = [fr2(g_) for g_ in q["gauche"]]
d3 = [fr2(d_)[0] for d_ in q["droite"]]
app = [[a_[1] == d_[1] and F(a_) + F(b_) == F(d_) for d_ in d3] for a_, b_ in g3]
lignes3 = [{"n": a_[1], "morceaux": [a_[0], b_[0]]} for a_, b_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(a_[1] == b_[1] for a_, b_ in g3)
     and FO["m3_enonce"] == FO["m3_corrige"] == {"lignes": lignes3}
     and [morceaux(BD["m3_enonce_%d" % i_][0], C1, C2) for i_ in range(4)] == [(a_[1], a_[0], b_[0]) for a_, b_ in g3]
     and [morceaux(BD["m3_corrige_%d" % i_][0], V1, V2) for i_ in range(4)] == [(a_[1], a_[0], b_[0]) for a_, b_ in g3],
     f"m3 : sommes recalculées {[str(F(a_) + F(b_)) for a_, b_ in g3]} ; appariement unique ; bandes conformes aux calculs")

q = Q["m4"]
l4 = lus(q["enonce"])
V.vf(q, F(l4[0]) + F(l4[1]) == F(l4[2]))
V.ok(len(l4) == 3 and reunion_ok("m4", l4[0][1], l4[0][0], l4[1][0]), f"m4 : {l4[0]} + {l4[1]} = {l4[2]}")

q = Q["m5"]
f5a, f5b = fr2(q["enonce"])


def phrase_m5(c_):
    if c_.startswith("On ajoute les numérateurs"):
        a_, b_, s_ = nombres(c_)
        return (a_, b_) == (f5a[0], f5b[0]) and s_ == a_ + b_
    m_ = re.fullmatch(r"Le dénominateur reste \$(\d+)\$\.", c_)
    if m_:
        return int(m_[1]) == f5a[1] == f5b[1]
    if c_.startswith("On obtient"):
        r_ = fr2(c_)[0]
        return F(r_) == F(f5a) + F(f5b) and r_[1] == f5a[1]
    if c_ == "Les parts deviennent plus petites.":
        return False
    raise ValueError(c_)


V.cle(q, [phrase_m5(c_) for c_ in q["choix"]])
V.ok(reunion_ok("m5", f5a[1], f5a[0], f5b[0]) and fr2(q["choix"][3])[0] == (f5a[0] + f5b[0], 2 * f5a[1]),
     f"m5 : {f5a} + {f5b} = {F(f5a) + F(f5b)} ; phrases recalculées {[phrase_m5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : enlever des parts, compléter jusqu'au tout")
q = Q["n1"]
l6 = lus(q["enonce"])
V.vf(q, F(l6[0]) - F(l6[1]) == F(l6[2]))
V.ok(len(l6) == 3 and enlever_ok("n1", l6[0][1], l6[0][0], l6[1][0]), f"n1 : {l6[0]} − {l6[1]} = {F(l6[0]) - F(l6[1])} ; {l6[1][0]} parts barrées")

q = Q["n2"]
f7a, f7b = fr2(q["enonce"])
c7 = [fr2(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == (f7a[0] - f7b[0], f7a[1]) for c_ in c7])
V.ok(F(c7[0]) == F(f7a) - F(f7b) and c7[1:] == [(f7a[0] + f7b[0], f7a[1]), f7b, f7a] and enlever_ok("n2", f7a[1], f7a[0], f7b[0]),
     f"n2 : {f7a} − {f7b} = {c7[0]} ; pièges : somme, parts barrées, départ")

q = Q["n3"]
(a8, n8), = fr2(q["enonce"])
e8 = q["etapes"]
V.ok(nombres(e8[0]) == [n8, a8, n8 - a8] and fr2(e8[1]) == [(n8 - a8, n8)]
     and fr2(e8[2]) == [(a8, n8), (n8 - a8, n8), (n8, n8)] and F((a8, n8)) + F((n8 - a8, n8)) == 1
     and e8[3].startswith("Conclure") and "entière" in e8[3]
     and BD["n3_enonce"] == [(n8, {i_: C1 for i_ in range(a8)}, FM.LB)]
     and BD["n3_corrige"] == [(n8, {**{i_: C1 for i_ in range(a8)}, **{i_: V2 for i_ in range(a8, n8)}}, FM.LB)]
     and FO["n3_corrige"]["manque"] == n8 - a8,
     f"n3 : {n8} − {a8} = {n8 - a8} : il manque {n8 - a8}/{n8} ; vérification {a8}/{n8} + {n8 - a8}/{n8} = 1 ; étapes enchaînées")

q = Q["n4"]
(a9, n9), = fr2(q["enonce"])
(k9, d9), = lus(q["enonce"])
V.vf(q, F((a9, n9)) + F((k9, d9)) == 1)
V.ok(d9 == n9 and GRL["n4_enonce"] == [(n9, 1, {(i_, 0): C1 for i_ in range(a9)}, 4.0, 1.2)]
     and GRL["n4_corrige"] == [(n9, 1, {**{(i_, 0): C1 for i_ in range(a9)}, **{(i_, 0): V2 for i_ in range(a9, n9)}}, 4.0, 1.2)]
     and FO["n4_corrige"]["manque"] == n9 - a9 != k9,
     f"n4 : il manque {n9 - a9}/{n9} à {a9}/{n9}, pas {k9}/{n9} ({a9}/{n9} + {k9}/{n9} = {F((a9, n9)) + F((k9, d9))})")

q = Q["n5"]
n10, a10, b10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(n10 - a10 - b10))
et10 = FO["n5_corrige"]["etat"]
V.ok(q["refusees"] == [str(a10 + b10), str(n10), str(n10 - b10)] and q["unite"] == PLUR[n10]
     and DQ["n5_enonce"] == [(n10, 0)] and FO["n5_enonce"]["etat"] is None
     and [et10.count(e_) for e_ in ("mange1", "mange2", "reste")] == [a10, b10, n10 - a10 - b10],
     f"n5 : {n10} − {a10} − {b10} = {n10 - a10 - b10} huitièmes ; pièges : parts mangées, le tout, une seule soustraction")

# ================================================================ données
V.titre("Données")
DON = [r"Combien font $\dfrac{3}{10}", "Un cinquième plus deux cinquièmes", "Associer chaque calcul à son résultat",
       "Un huitième et encore six huitièmes", r"On réunit $\dfrac{2}{10}$", "Cinq huitièmes moins deux huitièmes",
       r"j'en barre $\dfrac{5}{8}$", "Ranger les étapes pour trouver ce qui manque", "Il manque un quart", "On mange $3$ parts"]
DEJA = ["1 tiers + 1 tiers = **2 tiers**.", "Un tiers plus un tiers ne fait pas deux sixièmes", "Deux cinquièmes et encore un cinquième : 2 + 1 = 3.",
        "J’ai 4 cinquièmes, j’en enlève 2 : je barre 2 parts.", "Quatre cinquièmes moins deux cinquièmes égale **deux cinquièmes**.",
        "Deux tiers sont coloriés : il manque **un tiers** pour faire le tout.", "Avec 3 parts en tout et 2 coloriées : 3 − 2 = 1 part manque.",
        "« Un quart plus deux quarts font trois huitièmes. »", "Maël a marqué sept huitièmes d’un ruban.",
        "Une bande contient 10 parts égales. 4 sont bleues et 3 autres sont vertes."]
controle_donnees(DON, DEJA, "10 exemples des sources : les tiers réunis, deux cinquièmes et un cinquième, quatre cinquièmes moins deux, deux tiers et le tiers qui manque, l'erreur des huitièmes, les exercices")
controle_nombres()
interdits_enonces({"m1_enonce": ["{8}"], "m2_enonce": ["{3}", "dixième"], "m3_enonce": ["{4}{5}", "{6}{8}", "{5}{6}", "{9}{10}"],
                   "m4_enonce": ["{7}"], "m5_enonce": ["{7}"], "n1_enonce": ["{3}", "barr"], "n2_enonce": ["{1}", "barr"],
                   "n3_enonce": ["{6}", "manque"], "n4_enonce": ["dfrac", "manque"], "n5_enonce": ["3", "5"]})

# ================================================================ figures
fin_figures()
V.fin()
