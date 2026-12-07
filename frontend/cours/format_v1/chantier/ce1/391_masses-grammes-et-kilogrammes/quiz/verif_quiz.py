# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Masses : grammes et kilogrammes » (CE1, notion 391).

balances relues (masses marquées, plateau le plus bas, équilibre), sommes, différences et conversions kg → g recalculées, barres proportionnelles, pièges retrouvés (masse oubliée, gros pris pour lourd, 1 kg pris pour 100 g, unité mal lue, récipient compté, farine utilisée prise pour le reste)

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
# ---------------------------------------------------------------- outils propres au quiz 391
scan_relations(0)
FO = FM.FORMES
MOTS = {"deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6}


def grammes(t_):
    """Masses écrites « $n$ g » ou « $n$ kg » d'un texte, en grammes, dans l'ordre."""
    return [int(colle(n_)) * (1000 if u_ == "kg" else 1) for n_, u_ in re.findall(r"\$([\d\\,]+)\$ (kg|g)\b", t_)]


def lourd(nom):
    """Objet du plateau le plus bas (None si équilibre)."""
    yl, yr = FO[nom]["plateaux"]
    return None if yl == yr else FO[nom]["objets"][0 if yl < yr else 1]


def barres_ok(nom, lignes, L):
    return len(FO[nom]) == len(lignes) and all(b_["morceaux"] == list(l_) and b_["L"] == L and abs(b_["x_fin"] - sum(l_) * L / 1000) < 1e-3
                                               for b_, l_ in zip(FO[nom], lignes))


# ================================================================ quiz 1
V.titre("Quiz 1 : balance à plateaux, kilogramme et gramme")
q = Q["c1"]
m1 = FO["c1_enonce"]["masses"]
t1 = sum(m1)
c1 = [grammes(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == t1 for c_ in c1])
p1 = FO["c1_enonce"]["plateaux"]
V.ok(p1[0] == p1[1] and FO["c1_corrige"] == FO["c1_enonce"] and c1[1:] == [max(m1), t1 - m1[1], len(m1)],
     f"c1 : équilibre, masses marquées {m1} : {t1} g ; pièges : la plus grande seule, 50 g oubliés, nombre de masses")

q = Q["c2"]
V.vf(q, lourd("c2_enonce") == "coussin")
V.ok(lourd("c2_enonce") == lourd("c2_corrige") == "caillou" and FO["c2_enonce"]["objets"] == ["coussin", "caillou"],
     f"c2 : plateaux {FO['c2_enonce']['plateaux']} : le plateau du caillou est le plus bas, le caillou est le plus lourd")

q = Q["c3"]
g3 = [re.fullmatch(r"(\w+) paquets de \$(\d+)\$ g", g_).groups() for g_ in q["gauche"]]
g3 = [(MOTS[k_], int(m_)) for k_, m_ in g3]
d3 = [grammes(d_)[0] for d_ in q["droite"]]
app = [[k_ * m_ == d_ for d_ in d3] for k_, m_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and g3 == FM.C3 and FO["c3_enonce"] == FO["c3_corrige"] == {"rangees": g3}
     and q["droite"][0] == "$1$ kg",
     f"c3 : {[k_ * m_ for k_, m_ in g3]} g ; 1 000 g reconnu comme 1 kg ; appariement unique")

q = Q["c4"]
g4 = grammes(q["enonce"])
V.vf(q, g4[0] > g4[1])
V.ok(g4 == [1000, 800] and FO["c4_enonce"]["sacs"] == ["1 kg", "800 g"], f"c4 : {g4[0]} g contre {g4[1]} g")

q = Q["c5"]


def phrase_c5(t_):
    n_ = nombres(t_)
    if "c'est" in t_:
        return 1000 * n_[0] == n_[1]
    if "font" in t_:
        return n_[0] + n_[1] == 1000 * n_[2]
    raise ValueError(t_)


V.cle(q, [phrase_c5(c_) for c_ in q["choix"]])
lignes5 = [tuple(nombres(c_)[:2]) for c_ in q["choix"] if "font" in c_]
V.ok(barres_ok("c5_corrige", lignes5, 4.4) and lignes5 == FM.C5 and lourd("c5_enonce") is None,
     f"c5 : sommes {[a_ + b_ for a_, b_ in lignes5]} g ; barres de 1 000 g proportionnelles ; 1 kg vaut 1 000 g, pas 100 g")

# ================================================================ quiz 2
V.titre("Quiz 2 : balance numérique et calculs")
q = Q["d1"]
u6 = re.findall(r"\$(\d+)\$ (kg|g)\b", q["enonce"])
V.vf(q, u6[0] == u6[1])
V.ok(u6[0][0] == u6[1][0] and u6[0][1] != u6[1][1] and FO["d1_enonce"] == FO["d1_corrige"] == {"ecran": "$%s$ %s" % u6[0]},
     f"d1 : l'écran affiche {u6[0][0]} {u6[0][1]} ; l'affirmation change l'unité en {u6[1][1]}")

q = Q["d2"]
b7, t7 = nombres(q["enonce"])
c7 = [grammes(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == t7 - b7 for c_ in c7])
V.ok(c7[1:] == [t7, t7 + b7, b7] and FO["d2_enonce"] == FO["d2_corrige"] == {"ecran": "$%d$ g" % t7, "bol": b7},
     f"d2 : {t7} − {b7} = {t7 - b7} g de riz ; pièges : bol compté, bol ajouté, le bol seul")

q = Q["d3"]
a8, k8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(e8 == [[k8, 1000 * k8], [1000 * k8, a8, 1000 * k8 - a8], [a8, 1000 * k8 - a8, 1000 * k8], [1000 * k8 - a8]]
     and q["etapes"][3].startswith("Conclure") and barres_ok("d3_enonce", [(a8,)], 5.0) and barres_ok("d3_corrige", [(a8,)], 5.0),
     f"d3 : {1000 * k8} − {a8} = {1000 * k8 - a8} g ; étapes enchaînées ; barre à l'échelle")

q = Q["d4"]
a9, b9, k9 = nombres(q["enonce"])
V.vf(q, a9 + b9 == 1000 * k9)
V.ok(sorted(FO["d4_enonce"]["objets"]) == sorted([a9, b9]) == sorted(FO["d4_corrige"]["objets"])
     and FO["d4_corrige"]["plateaux"][0] == FO["d4_corrige"]["plateaux"][1],
     f"d4 : {a9} + {b9} = {a9 + b9} g = {k9} kg : balance en équilibre au corrigé")

q = Q["d5"]
k10, a10, b10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(1000 * k10 - a10 - b10))
V.ok(q["refusees"] == [str(a10 + b10), str(1000 * k10 - a10), str(1000 * k10 - b10)] and q["unite"] == "g"
     and barres_ok("d5_enonce", [(a10, b10)], 5.0) and barres_ok("d5_corrige", [(a10, b10)], 5.0),
     f"d5 : {1000 * k10} − {a10} − {b10} = {1000 * k10 - a10 - b10} g ; pièges : farine utilisée, une seule soustraction")

# ================================================================ données
V.titre("Données")
DON = ["Quelle est la masse du pot de miel", "Le coussin est plus gros que le caillou", "Associer chaque groupe de paquets à sa masse",
       r"Un sac de $1$ kg est plus lourd qu'un sac de $800$ g", r"On veut peser $1$ kg de pommes", r"L'écran de la balance affiche « $430$ g »",
       r"Un bol vide pèse $60$ g", r"ce qui manque à $600$ g", r"Une boîte de $460$ g", r"On en utilise $200$ g, puis $330$ g"]
DEJA = ["Ici : 300 + 100 + 50 = 450 g.", "Le plateau **le plus bas** porte l’objet **le plus lourd**.",
        "Un ballon et un livre : si le plateau du livre descend, le livre est plus lourd", "Dix paquets de 100 g pèsent 1 kg.",
        "2 kg, c’est 2 fois 1 000 g : **2 000 g**.", "Pour comparer 900 g et 1 kg, j’écris tout en grammes : 900 g est plus léger que 1 000 g.",
        "Je pose d’abord le bol vide et j’appuie sur « tare » : l’écran affiche 0 g.", "Je lis « 380 g » : le nombre 380 et l’unité g.",
        "300 g et encore 150 g : 300 + 150 = **450 g**.", "Pour atteindre 1 kg avec 700 g, il manque 300 g, car 700 + 300 = 1 000."]
controle_donnees(DON, DEJA, "10 exemples des sources : l'équilibre à 450 g, le plateau bas, le ballon et le livre, dix paquets de 100 g, 2 kg, 900 g et 1 kg, la tare du bol, 380 g, 300 g et 150 g, 700 g pour 1 kg")
controle_nombres()
interdits_enonces({"c1_enonce": ["260"], "c2_enonce": ["lourd", "léger"], "c3_enonce": ["1000", "900", "400", "kg"],
                   "c4_enonce": ["1000", "plus lourd"], "c5_enonce": ["1000", "600"], "d1_enonce": ["kg"], "d2_enonce": ["180"],
                   "d3_enonce": ["400", "1000"], "d4_enonce": ["1000", "kg"], "d5_enonce": ["470", "1000"]})

# ================================================================ figures
fin_figures()
V.fin()
