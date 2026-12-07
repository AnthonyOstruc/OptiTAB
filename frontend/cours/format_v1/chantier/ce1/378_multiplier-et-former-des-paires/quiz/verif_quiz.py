# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier et former des paires » (CE1, notion 378).

objets dessinés recomptés ; groupes égaux ; produits recalculés ; parité par les paires et par le chiffre des unités ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 378
scan_relations(40)
FO = FM.FORMES


def produit(t_):
    """« $4 \\times 5$ » -> 20 ; « $4 \\times 8 + 8$ » -> 40 ; « $5 + 8$ » -> 13 (calcul refait ici)."""
    e_ = t_.strip("$").replace(r"\times", "*")
    assert re.fullmatch(r"[\d\s+*]+", e_), t_
    return sum(int(a_) * int(b_) if b_ else int(a_) for a_, b_ in re.findall(r"(\d+)\s*(?:\*\s*(\d+))?", e_))


def pair(n_):
    return n_ % 2 == 0


def parite_paires(n_):
    """Parité trouvée en formant des paires : (paires, seuls)."""
    p_, r_ = 0, n_
    while r_ >= 2:
        r_ -= 2
        p_ += 1
    return p_, r_


# ================================================================ quiz 1
V.titre("Quiz 1 : groupes égaux, addition, lignes et colonnes")
q = Q["t1"]
g1 = FO["t1_enonce"]["groupes"]
V.cle(q, [c_ == r"$%d \times %d$" % (len(g1), g1[0]) for c_ in q["choix"]])
V.ok(len(set(g1)) == 1 and FO["t1_corrige"]["groupes"] == g1 and sum(g1) == produit(q["choix"][0]) == 20
     and produit(q["choix"][1]) == len(g1) + g1[0],
     f"t1 : {len(g1)} assiettes de {g1[0]} cerises recomptées sur la figure : {len(g1)} × {g1[0]} = {sum(g1)}")

q = Q["t2"]
g2 = FO["t2_enonce"]["groupes"]
n2, _n2, k2 = nombres(q["enonce"])
V.vf(q, len(set(g2)) == 1 and len(g2) == n2 and g2[0] == k2)
V.ok(len(g2) == n2 and sorted(g2) == [3, 3, 3, 4] and sum(g2) == 13 and r"$3 + 3 + 4 + 3 = 13$" in q["explication"],
     f"t2 : billes recomptées {g2} : groupes inégaux, total {sum(g2)} ≠ {n2 * k2}")

q = Q["t3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_) for d_ in q["droite"]]
app = [[d_ == [len(a_), a_[0]] for d_ in d3] for a_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(len(set(a_)) == 1 for a_ in g3)
     and len({sum(a_) for a_ in g3}) == 4 and [l_["addition"] for l_ in FO["t3_enonce"]["lignes"]] == g3
     and all(l_["groupes"] == l_["addition"] for l_ in FO["t3_corrige"]["lignes"]),
     f"t3 : chaque addition = (nombre de termes) × (terme) ; totaux tous différents {[sum(a_) for a_ in g3]} ; groupes de points recomptés")

q = Q["t4"]
L4, C4, C4b, L4b, a4, b4, c4, d4 = nombres(q["enonce"])
V.vf(q, a4 * b4 == c4 * d4 and (a4, b4) == (C4, L4))
V.ok(FO["t4_enonce"] == {"lignes": L4, "colonnes": C4, "points": L4 * C4} and (C4b, L4b) == (C4, L4) and FO["t4_corrige"]["points"] == 21,
     f"t4 : {L4} lignes de {C4} = {C4} colonnes de {L4} = {L4 * C4} points")

q = Q["t5"]
L5, C5 = nombres(q["enonce"])
V.cle(q, [produit(c_) == L5 * C5 for c_ in q["choix"]])
V.ok(FO["t5_enonce"] == {"lignes": L5, "colonnes": C5, "points": L5 * C5} and produit(q["choix"][3]) == (L5 - 1) * C5 + C5
     and produit(q["choix"][2]) == L5 + C5,
     f"t5 : {L5} × {C5} = {L5 * C5} ; valeurs des calculs proposés {[produit(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : fois 1, fois 0, paires, pair ou impair")
q = Q["u1"]
n6, _n6, z6, r6 = nombres(q["enonce"])
V.vf(q, n6 * z6 == r6)
V.ok(FO["u1_enonce"]["groupes"] == [0] * n6 and z6 == 0 and sum(FO["u1_corrige"]["groupes"]) == 0,
     f"u1 : {n6} boîtes vides : {n6} × 0 = 0, pas {r6}")

q = Q["u2"]
a7, b7 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == a7 * b7 for c_ in q["choix"]])
V.ok(FO["u2_enonce"]["groupes"] == [b7] and a7 == 1 and [nombres(c_)[0] for c_ in q["choix"][1:]] == [a7, a7 + b7, 0],
     f"u2 : 1 boîte de {b7} crayons : 1 × {b7} = {b7} ; pièges 1, {a7 + b7}, 0")

q = Q["u3"]
n8 = nombres(q["enonce"])[0]
e8 = [nombres(e_) for e_ in q["etapes"]]
p8, s8 = parite_paires(n8)
V.ok(e8 == [[n8, 2, 2], [p8], [s8], [n8]] and q["etapes"][3].endswith("impair.") == (s8 == 1) and not pair(n8)
     and FO["u3_enonce"]["jetons"] == n8 and FO["u3_corrige"] == {"jetons": n8, "paires": p8, "seuls": s8},
     f"u3 : {n8} jetons : {p8} paires et {s8} seul : impair")

q = Q["u4"]
n9 = nombres(q["enonce"])[0]
V.vf(q, not pair(n9) if "impair" in q["enonce"] else pair(n9))
V.ok(FO["u4_enonce"]["unites"] == n9 % 10 and pair(int(str(n9)[0])) and n9 % 10 not in (0, 2, 4, 6, 8) and parite_paires(n9)[1] == 1,
     f"u4 : {n9} se termine par {n9 % 10} : impair (le premier chiffre {str(n9)[0]} est pair : piège)")

q = Q["u5"]
n10 = nombres(q["enonce"])[0]
p10, s10 = parite_paires(n10)
V.saisies(q, sp.Integer(p10))
V.ok(q["refusees"] == [str(p10 + 1), str(2 * n10), str(n10)] and FO["u5_enonce"]["chaussettes"] == n10
     and {k_: v_ for k_, v_ in FO["u5_corrige"].items() if k_ != "couleurs"} == {"chaussettes": n10, "paires": p10, "seules": s10} and s10 == 1
     and FO["u5_corrige"]["couleurs"] == FO["u5_enonce"]["couleurs"] and sum(FO["u5_enonce"]["couleurs"].count(c_) % 2 for c_ in range(6)) == 1,
     f"u5 : {n10} chaussettes : {p10} paires et {s10} seule ; refusées : paire de trop, double, total")

# ================================================================ données
V.titre("Données")
DON = ["ces assiettes de cerises", "Pour ces $4$ sacs de billes", "$6 + 6 + 6 + 6 + 6$", "$3$ lignes de $7$ points", "$5$ lignes de $8$ points",
       "Il y a $4$ boîtes vides", "Combien font $1 \\times 7$", "si $15$ est pair ou impair", "Le nombre $841$ est impair", "Lou a $23$ chaussettes"]
DEJA = ["2 groupes de 9", "9 + 9 = 18", "2 × 9 = 9 × 2 = 18", "18 + 9 = 27", "1 × 9 = 9", "3 × 0 = 0", "13 = 6 paires et 1 seul",
        "256 se termine par 6", "Écris 7 + 7 + 7 + 7", "Léo a 17 cubes"]
controle_donnees(DON, DEJA, "10 exemples des sources : 2 × 9, 9 + 9, 18 + 9, 1 × 9, 3 × 0, 13 et 14, 256 et 347, 7 + 7 + 7 + 7, 17 cubes")
controle_nombres()
interdits_enonces({"t1_enonce": ["20", "times"], "t2_enonce": ["13"], "t3_enonce": ["times", "30", "36", "14", "12"], "t4_enonce": ["21"], "t5_enonce": ["40"],
                   "u1_enonce": ["0"], "u2_enonce": ["7"], "u3_enonce": ["impair", "7"], "u4_enonce": ["impair"], "u5_enonce": ["11"]})

# ================================================================ figures
fin_figures()
V.fin()
