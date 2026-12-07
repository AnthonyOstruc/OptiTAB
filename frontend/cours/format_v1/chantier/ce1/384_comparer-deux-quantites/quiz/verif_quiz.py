# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer deux quantités » (CE1, notion 384).

barres relues : grande = petite + écart ; quantité cherchée recalculée ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 384
scan_relations(14)
FO = FM.FORMES


def barres(nom):
    f_ = FO[nom]
    return f_["haut"], f_["bas"], f_["ecart"], f_["cache"]


def paire_ok(id_, haut, bas, cache, ecart_enonce=True):
    e_, c_ = FO[id_ + "_enonce"], FO[id_ + "_corrige"]
    ok_ = c_ == {"haut": list(haut), "bas": list(bas), "ecart": haut[1] - bas[1], "cache": cache} and haut[1] >= bas[1]
    return ok_ and e_ == {**c_, "ecart": c_["ecart"] if ecart_enonce else None}


def phrase(t_, haut, bas):
    """Vérité d'une phrase de comparaison, recalculée à partir des barres (haut = la grande quantité)."""
    (nh, vh), (nb, vb) = haut, bas
    n_ = nombres(t_)
    if t_.startswith(nh + " a plus"):
        return vh > vb
    if t_.startswith(nb + " a ") and "de moins que " + nh in t_:
        return n_[0] == vh - vb
    if t_.startswith(nh + " a "):
        return n_[0] == vh
    if t_.startswith("L'écart"):
        return n_[0] == vh - vb
    raise ValueError(t_)


# ================================================================ quiz 1
V.titre("Quiz 1 : deux barres, l'écart, « de plus »")
q = Q["a1"]
v1a, v1b = nombres(q["enonce"])
noms1 = re.findall(r"^(\w+) a .*?, (\w+) en a", q["enonce"])[0]
plus1 = noms1[0] if v1a > v1b else (noms1[1] if v1b > v1a else None)
V.cle(q, [c_ == plus1 for c_ in q["choix"]])
V.ok(paire_ok("a1", (noms1[0], v1a), (noms1[1], v1b), None, ecart_enonce=False) and set(q["choix"][:2]) == set(noms1),
     f"a1 : {noms1[0]} {v1a}, {noms1[1]} {v1b} : la plus longue barre est celle de {plus1} (écart {abs(v1a - v1b)})")

q = Q["a2"]
v2a, v2b, e2 = nombres(q["enonce"])
V.vf(q, v2a - v2b == e2)
V.ok(paire_ok("a2", ("Lou", v2a), ("Rémi", v2b), "ecart"), f"a2 : écart {v2a} − {v2b} = {v2a - v2b}")

q = Q["a3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[d_ == a_ - b_ for d_ in d3] for a_, b_ in g3]
p3 = FO["a3_enonce"]["paires"]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and [[f_["haut"][1], f_["bas"][1]] for f_ in p3] == g3
     and all(f_["ecart"] == f_["haut"][1] - f_["bas"][1] and f_["cache"] == "ecart" for f_ in p3) and FO["a3_corrige"] == FO["a3_enonce"],
     f"a3 : écarts {[a_ - b_ for a_, b_ in g3]} ; appariement unique ; barres relues")

q = Q["a4"]
p4, e4, dit4 = nombres(q["enonce"])
V.vf(q, p4 + e4 == dit4)
V.ok(dit4 == p4 - e4 and paire_ok("a4", ("Chloé", p4 + e4), ("Inès", p4), "haut"),
     f"a4 : Chloé = {p4} + {e4} = {p4 + e4} ; l'affirmation donne {p4} − {e4} = {dit4}")

q = Q["a5"]
p5, e5 = nombres(q["enonce"])
H5, B5 = ("Tim", p5 + e5), ("Hugo", p5)
V.cle(q, [phrase(c_, H5, B5) for c_ in q["choix"]])
V.ok(paire_ok("a5", H5, B5, "haut") and nombres(q["choix"][3])[0] == p5 - e5,
     f"a5 : Tim = {p5} + {e5} = {p5 + e5} ; phrases recalculées {[phrase(c_, H5, B5) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : « de moins », autant, vérifier et faire varier")
q = Q["b1"]
v6, e6 = nombres(q["enonce"])
V.vf(q, v6 - v6 == e6)
V.ok(FO["b1_enonce"] == FO["b1_corrige"] == {"haut": ["Lily", v6], "bas": ["Noa", v6], "ecart": 0, "cache": None},
     f"b1 : {v6} et {v6} : barres de même longueur, écart 0")

q = Q["b2"]
g7, e7 = nombres(q["enonce"])
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == g7 - e7 for c_ in c7])
V.ok(paire_ok("b2", ("Léo", g7), ("Sacha", g7 - e7), "bas") and c7[1:] == [g7 + e7, e7, g7],
     f"b2 : Sacha = {g7} − {e7} = {g7 - e7} ; pièges : la somme, les nombres donnés")

q = Q["b3"]
g8, p8, e8 = nombres(q["enonce"])
et8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(g8 - p8 == e8 and et8 == [[p8], [p8, e8], [p8, e8, g8], []] and paire_ok("b3", ("Mia", g8), ("Malik", p8), None),
     f"b3 : {p8} + {e8} = {g8} : l'écart {e8} est vérifié")

q = Q["b4"]
g9, p9, r9, av9, ap9 = nombres(q["enonce"])
V.vf(q, g9 - p9 == av9 and g9 - (p9 + r9) == ap9)
V.ok(FO["b4_enonce"] == {"haut": g9, "bas": p9, "recu": r9, "ecart": g9 - p9} and FO["b4_corrige"] == {"haut": g9, "bas": p9 + r9, "recu": r9, "ecart": g9 - p9 - r9},
     f"b4 : écart {g9} − {p9} = {g9 - p9}, puis {g9} − {p9 + r9} = {g9 - p9 - r9}")

q = Q["b5"]
g10, e10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(g10 - e10))
V.ok(q["refusees"] == [str(g10 + e10), str(e10), str(g10)] and paire_ok("b5", ("Nour", g10), ("Jules", g10 - e10), "bas"),
     f"b5 : Jules = {g10} − {e10} = {g10 - e10} ; refusées : la somme, les nombres donnés")

# ================================================================ données
V.titre("Données")
DON = ["Nina a $84$ billes", "Lou a $92$ cartes", "Associer chaque paire de nombres à son écart", "Inès a $37$ perles", "Hugo a $68$ billes",
       "Lily et Noa ont chacun", "Léo a $82$ billes", "Mia a $93$ cartes", "Adam a $70$ billes", "Nour a $85$ timbres"]
DEJA = ["Tom a 150 billes, Léa en a 120", "150 − 120 = **30**", "Eva a 75 billes. Ali en a 15 de plus", "Ali a 90 billes. Eva en a 15 de moins",
        "Max et Ana ont chacun 64 cartes", "120 + 30 = 150", "l’écart passe de 30 à 25", "238 − 196", "175 + 46", "304 − 78"]
controle_donnees(DON, DEJA, "10 exemples des sources : Tom et Léa, 150 − 120, Eva et Ali, Max et Ana, 120 + 30, l'écart qui change, les calculs des exercices")
controle_nombres()
interdits_enonces({"a1_enonce": ["15", "plus"], "a2_enonce": ["35"], "a3_enonce": ["17", "22", "14", "29"], "a4_enonce": ["55", "19"], "a5_enonce": ["92"],
                   "b1_enonce": ["0"], "b2_enonce": ["57", "107"], "b3_enonce": ["inverse"], "b4_enonce": ["15", "55"], "b5_enonce": ["59", "111"]})

# ================================================================ figures
fin_figures()
V.fin()
