# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire les premières tables » (CE1, notion 379).

bonds recomptés sur les figures ; tables reconstruites par ajouts successifs ; doubles recalculés ; nombre manquant retrouvé par les bonds ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 379
scan_relations(30)
FO = FM.FORMES


def table(n_, jusqua=10):
    """Table de n construite par bonds égaux depuis 0 (chaque résultat = le précédent + n)."""
    t_ = [0]
    for _k in range(jusqua):
        t_.append(t_[-1] + n_)
    return t_


def valeur(t_):
    """« $2 \\times 9 + 9$ » -> 27 (calcul refait ici, sans eval)."""
    e_ = t_.strip("$").replace(r"\times", "*")
    assert re.fullmatch(r"[\d\s+*]+", e_), t_
    return sum(int(a_) * int(b_) if b_ else int(a_) for a_, b_ in re.findall(r"(\d+)\s*(?:\*\s*(\d+))?", e_))


def bonds_ok(nom, pas):
    b_ = FO[nom]["bonds"]
    return all(y_ - x_ == pas for x_, y_ in b_) and all(b_[i_][1] == b_[i_ + 1][0] for i_ in range(len(b_) - 1)) and b_[0][0] == 0


# ================================================================ quiz 1
V.titre("Quiz 1 : bonds égaux, table de 4, table de 3")
q = Q["v1"]
z1, n1, p1 = nombres(q["enonce"])
arrivee = table(p1)[n1]
V.cle(q, [nombres(c_)[0] == arrivee for c_ in q["choix"]])
V.ok(z1 == 0 and bonds_ok("v1_corrige", p1) and len(FO["v1_corrige"]["bonds"]) == n1 and FO["v1_corrige"]["bonds"][-1][1] == arrivee
     and [nombres(c_)[0] for c_ in q["choix"][1:]] == [n1 + p1, table(p1)[n1 + 1], table(p1)[n1 - 1]] and FO["v1_enonce"]["bonds"] == [(0, p1)],
     f"v1 : {n1} bonds de {p1} depuis 0 : {arrivee} ; pièges : {n1} + {p1}, un bond de trop, un bond de moins")

q = Q["v2"]
n2, apres, dit2 = nombres(q["enonce"])
t2 = table(n2)
V.vf(q, t2[t2.index(apres) + 1] == dit2)
V.ok(FO["v2_enonce"]["suite"] == t2[:t2.index(apres) + 1] and FO["v2_enonce"]["derniere"] == "?" and FO["v2_corrige"]["derniere"] == apres + n2 and dit2 == apres + 4,
     f"v2 : table de {n2} : après {apres} vient {apres + n2} (pas {dit2})")

q = Q["v3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
doubles = [2 * (2 * b_) for _a, b_ in g3]
app = [[d_ == db_ for d_ in d3] for db_ in doubles]
V.ok(all(a_ == 4 for a_, _b in g3) and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and FO["v3_corrige"]["lignes"] == [[b_, 2 * b_, 4 * b_] for _a, b_ in g3] and FO["v3_enonce"]["lignes"] == [[b_, "?", "?"] for _a, b_ in g3]
     and all(4 * b_ == db_ for (_a, b_), db_ in zip(g3, doubles)),
     f"v3 : fois 4 = double du double {dict(zip(q['gauche'], doubles))} ; appariement unique ; chaînes du corrigé recalculées")

q = Q["v4"]
a4, n4, n4b, r4 = nombres(q["enonce"])
V.vf(q, a4 * n4 == r4)
V.ok(a4 == 4 and n4b == n4 and r4 == 2 * n4 and FO["v4_enonce"]["chaine"] == [n4, 2 * n4] and FO["v4_corrige"]["chaine"] == [n4, 2 * n4, 4 * n4],
     f"v4 : un seul double de {n4} : {2 * n4} = 2 × {n4} ; deux doubles : {4 * n4} = 4 × {n4}")

q = Q["v5"]
L5, C5, a5, b5 = nombres(q["enonce"])
V.cle(q, [valeur(c_) == a5 * b5 for c_ in q["choix"]])
V.ok((L5, C5) == (a5, b5) and FO["v5_enonce"] == {"lignes": L5, "colonnes": C5, "points": L5 * C5} and FO["v5_corrige"]["points"] == L5 * C5
     and valeur(q["choix"][2]) == (L5 - 1) * C5 + L5,
     f"v5 : {L5} × {C5} = {L5 * C5} ; valeurs proposées {[valeur(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : tables de 5 et de 10, nombre caché, résultat oublié")
q = Q["w1"]
a6, b6, r6 = nombres(q["enonce"])
V.vf(q, a6 * b6 == r6)
V.ok(FO["w1_enonce"]["materiel"]["D"] == a6 and b6 == 10 and int(str(a6) + "0") == r6,
     f"w1 : {a6} barres de 10 recomptées : {a6} dizaines = {a6 * 10}")

q = Q["w2"]
n7 = nombres(q["enonce"])[0]
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ in table(n7) for c_ in c7])
V.ok(FO["w2_enonce"]["cartes"] == c7 and all((c_ % 10 in (0, 5)) == (c_ in table(n7)) for c_ in c7) and bonds_ok("w2_corrige", n7)
     and FO["w2_corrige"]["bonds"][-1][1] == 35,
     f"w2 : table de {n7} {table(n7)[:8]} ; un seul des nombres {c7} y est (unités 0 ou 5)")

q = Q["w3"]
p8, r8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
nb8 = table(p8).index(r8)
V.ok(e8 == [[0], [p8, p8, r8], [nb8], [nb8, p8, r8]] and bonds_ok("w3_corrige", p8) and len(FO["w3_corrige"]["bonds"]) == nb8,
     f"w3 : ? × {p8} = {r8} : {nb8} bonds de {p8} recomptés sur la droite")

q = Q["w4"]
a9, b9, c9, d9, e9, f9 = nombres(q["enonce"])
V.vf(q, d9 * e9 == f9 and a9 * b9 == c9)
V.ok(d9 == a9 + 1 and e9 == b9 and c9 + b9 == f9 and FO["w4_enonce"]["points"] == c9 and FO["w4_corrige"]["points"] == f9,
     f"w4 : {a9} × {b9} = {c9}, un groupe de {b9} de plus : {c9} + {b9} = {f9}")

q = Q["w5"]
r10, p10 = nombres(q["enonce"])
nb10 = table(p10).index(r10)
V.saisies(q, sp.Integer(nb10))
V.ok(q["refusees"] == [str(r10), str(nb10 - 1), str(r10 * p10)] and FO["w5_enonce"] == {"roues": r10, "par": p10}
     and FO["w5_corrige"]["groupes"] == [p10] * nb10,
     f"w5 : {r10} roues par groupes de {p10} : {nb10} tricycles ; groupes recomptés ; refusées : le total, un bond de moins, le produit")

# ================================================================ données
V.titre("Données")
DON = ["fait $7$ bonds de $2$", "juste après $12$ vient $16$", "en doublant deux fois", "Léa double $6$ une seule fois", "$3$ lignes de $9$ points",
       "$9 \\times 10 = 90$", "Lequel de ces nombres est dans la table", "dans $? \\times 3 = 24$", "Je sais que $5 \\times 5 = 25$", "Des tricycles ont en tout $27$ roues"]
DEJA = ["8, le double : 16, le double : 32", "2 × 3 = 6, puis 6 + 3 = 9", "7 × 10", "× 4 = 32", "5 × 2 = 10, donc 6 × 2 = 12", "Retrouve 4 × 9 en doublant",
        "Il y a 8 boîtes", "Il y a 6 plateaux"]
controle_donnees(DON, DEJA, "8 exemples des sources : 4 × 8 en doublant, 3 × 3, 7 × 10, … × 4 = 32, 6 × 2, 4 × 9, 8 boîtes de 5, 6 plateaux de 3")
controle_nombres()
interdits_enonces({"v1_enonce": ["14"], "v2_enonce": ["15"], "v3_enonce": ["12", "8", "40", "6", "20"], "v4_enonce": ["24"], "v5_enonce": ["27", "18"],
                   "w1_enonce": ["90"], "w2_enonce": ["table"], "w3_enonce": ["8"], "w4_enonce": ["30"], "w5_enonce": ["9"]})

# ================================================================ figures
fin_figures()
V.fin()
