# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire les autres tables » (CE1, notion 380).

points recomptés ; morceaux recalculés ; doubles ; bonds ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 380
scan_relations(20)
FO = FM.FORMES


def valeur(t_):
    """« $5 \\times 2 + 2 \\times 2$ » -> 14 (calcul refait ici, sans eval)."""
    e_ = t_.strip("$").replace(r"\times", "*")
    assert re.fullmatch(r"[\d\s+*]+", e_), t_
    return sum(int(a_) * int(b_) if b_ else int(a_) for a_, b_ in re.findall(r"(\d+)\s*(?:\*\s*(\d+))?", e_))


def coupe_ok(nom, L, C, corr):
    f_ = FO[nom]
    ok_ = f_["lignes"] == L and f_["colonnes"] == C and f_["points"] == L * C and f_["coupe"] == 5
    return ok_ and (not corr or f_["morceaux"] == [5 * C, (L - 5) * C])


# ================================================================ quiz 1
V.titre("Quiz 1 : fois 6, fois 7, fois 8")
q = Q["x1"]
L1, C1 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == L1 * C1 for c_ in q["choix"]])
V.ok(L1 == 6 and coupe_ok("x1_enonce", L1, C1, False) and coupe_ok("x1_corrige", L1, C1, True)
     and [nombres(c_)[0] for c_ in q["choix"][1:]] == [5 * C1, L1 + C1, (L1 + 1) * C1],
     f"x1 : {L1} lignes de {C1} = 5 × {C1} + {C1} = {L1 * C1} ; pièges : fois 5 seul, {L1} + {C1}, une ligne de trop")

q = Q["x2"]
a2, b2, c2, d2, p2, p2b, aj2, r2 = nombres(q["enonce"])
V.vf(q, a2 * b2 == r2)
V.ok(a2 == 7 and c2 == 5 and d2 == b2 and p2 == 5 * b2 and p2b == p2 and aj2 == a2 - 5 and r2 == p2 + (a2 - 5)
     and coupe_ok("x2_enonce", a2, b2, False) and coupe_ok("x2_corrige", a2, b2, True),
     f"x2 : {a2} × {b2} = {5 * b2} + {(a2 - 5) * b2} = {a2 * b2} ; Léo ajoute {a2 - 5} au lieu de {a2 - 5} lignes de {b2} : {r2}")

q = Q["x3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
doubles = [2 * (4 * b_) for _a, b_ in g3]
app = [[d_ == db_ for d_ in d3] for db_ in doubles]
V.ok(all(a_ == 8 for a_, _b in g3) and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and FO["x3_corrige"]["lignes"] == [[b_, 4 * b_, 8 * b_] for _a, b_ in g3] and FO["x3_enonce"]["lignes"] == [[b_, "?"] for _a, b_ in g3]
     and all(8 * b_ == db_ for (_a, b_), db_ in zip(g3, doubles)),
     f"x3 : fois 8 = double de fois 4 {dict(zip(q['gauche'], doubles))} ; appariement unique ; chaînes du corrigé recalculées")

q = Q["x4"]
a4, b4, c4, d4, p4, aj4, r4 = nombres(q["enonce"])
V.vf(q, a4 * b4 == r4)
V.ok(a4 == 6 and c4 == 5 and d4 == b4 and p4 == 5 * b4 and aj4 == b4 and r4 == p4 + aj4
     and coupe_ok("x4_enonce", a4, b4, False) and coupe_ok("x4_corrige", a4, b4, True),
     f"x4 : {a4} × {b4} = {p4} + {b4} = {a4 * b4} (une ligne de plus)")

q = Q["x5"]
L5, C5, a5, b5 = nombres(q["enonce"])
V.cle(q, [valeur(c_) == a5 * b5 for c_ in q["choix"]])
V.ok((L5, C5) == (a5, b5) and coupe_ok("x5_enonce", L5, C5, False) and coupe_ok("x5_corrige", L5, C5, True)
     and valeur(q["choix"][2]) == 5 * C5 + (L5 - 5),
     f"x5 : {L5} × {C5} = {L5 * C5} ; valeurs proposées {[valeur(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : fois 9, carrés, nombre manquant, ligne graduée")
q = Q["y1"]
L6, C6 = nombres(q["enonce"])
V.vf(q, L6 == C6)
V.ok(FO["y1_enonce"] == {"lignes": L6, "colonnes": C6} and FO["y1_corrige"]["carre"] == L6
     and (FO["y1_corrige"]["lignes"], FO["y1_corrige"]["colonnes"]) == (L6, C6),
     f"y1 : {L6} lignes de {C6} points : pas autant de lignes que de colonnes ; le carré montré a {L6} lignes de {L6}")

q = Q["y2"]
z7, p7, p7b = nombres(q["enonce"])
c7 = [nombres(c_)[0] for c_ in q["choix"]]
qu7 = FO["y2_enonce"]["question"]
V.cle(q, [c_ == qu7 for c_ in c7])
b7 = FO["y2_corrige"]["bonds"]
V.ok(z7 == 0 and p7 == p7b and FO["y2_enonce"]["bonds"] == [(0, p7), (p7, 2 * p7)] and all(y_ - x_ == p7 for x_, y_ in b7)
     and b7[0][0] == 0 and all(b7[i_][1] == b7[i_ + 1][0] for i_ in range(len(b7) - 1)) and b7[-1][1] == qu7
     and sorted(c7) == [qu7 - 2 * p7, qu7 - p7, qu7, qu7 + p7],
     f"y2 : {len(b7)} bonds de {p7} depuis 0 : {qu7} ; pièges : des nombres voisins de la table")

q = Q["y3"]
p8, r8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
nb8 = r8 // p8
V.ok(r8 % p8 == 0 and e8 == [[p8], [p8, r8], [nb8], [nb8, p8, r8]] and FO["y3_enonce"] == {"colonnes": p8, "total": r8}
     and FO["y3_corrige"]["cumuls"] == [p8 * (k_ + 1) for k_ in range(nb8)] and FO["y3_corrige"]["lignes"] == nb8,
     f"y3 : ? × {p8} = {r8} : {nb8} lignes de {p8} ; totaux recalculés {FO['y3_corrige']['cumuls']}")

q = Q["y4"]
a9, b9, c9, d9, p9, p9b, ret9, r9 = nombres(q["enonce"])
V.vf(q, a9 * b9 == r9)
V.ok(a9 == 9 and c9 == 10 and d9 == b9 and p9 == 10 * b9 and p9b == p9 and ret9 == b9 and r9 == p9 - ret9
     and FO["y4_enonce"] == {"groupes": [b9] * 10, "retires": 0} and FO["y4_corrige"] == {"groupes": [b9] * 10, "retires": 1},
     f"y4 : {a9} × {b9} = {p9} − {b9} = {a9 * b9} (un groupe entier retiré)")

q = Q["y5"]
L10, C10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(L10 * C10))
V.ok(q["refusees"] == [str(L10 + C10), str((L10 - 1) * C10), str(L10 * C10 * 10)] and FO["y5_enonce"] == {"lignes": L10, "colonnes": C10}
     and FO["y5_corrige"]["points"] == L10 * C10 and FO["y5_corrige"]["dizaines"] == L10,
     f"y5 : {L10} lignes de {C10} : {L10} dizaines = {L10 * C10} ; refusées : la somme, une ligne de moins, un zéro de trop")

# ================================================================ données
V.titre("Données")
DON = ["$6$ lignes de $3$ points", "Léo calcule $7 \\times 3$", "en doublant le résultat de fois", "Inès fait $5 \\times 10 = 50$", "$7$ lignes de $2$ points",
       "$4$ lignes de $6$ points forment", "Un jeton part de $0$", "dans $? \\times 8 = 40$", "Tom calcule $9 \\times 2$", "$10$ lignes de $10$ points"]
DEJA = ["5 × 4 = 20 et 1 × 4 = 4", "4 × 4 = 16, et 16 + 16 = 32", "30 − 3 = 27", "Retrouve 9 × 7", "Il y a 8 sacs de 6 points", "56 enfants",
        "Calcule ces trois carrés", "on avance de 7 en 7"]
controle_donnees(DON, DEJA, "8 exemples des sources : 6 × 4, 8 × 4 en doublant, 9 × 3, 9 × 7, 8 sacs de 6, 56 enfants, trois carrés, la table de 7")
controle_nombres()
interdits_enonces({"x1_enonce": ["18", "15"], "x2_enonce": ["21", "6"], "x3_enonce": ["16", "24", "80", "12", "40"], "x4_enonce": ["60", "50"],
                   "x5_enonce": ["14", "10"], "y1_enonce": ["carré", "24"], "y2_enonce": ["30"], "y3_enonce": ["5"], "y4_enonce": ["18", "9"],
                   "y5_enonce": ["100"]})

# ================================================================ figures
fin_figures()
V.fin()
