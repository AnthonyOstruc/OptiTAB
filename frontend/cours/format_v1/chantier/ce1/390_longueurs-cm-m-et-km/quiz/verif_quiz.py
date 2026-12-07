# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Longueurs : cm, m et km » (CE1, notion 390).

règle relue (départ, arrivée, points tracés), conversions m → cm et km → m recalculées, barres et trajet proportionnels, comparaison et reste recalculés, pièges retrouvés (fin seule, 7 cm pris pour 70 cm, 1 km pris pour 100 m, addition au lieu de soustraction)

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
# ---------------------------------------------------------------- outils propres au quiz 390
scan_relations(0)
FO = FM.FORMES
EN_CM = {"cm": 1, "m": 100, "km": 100000}


def m_cm(t_):
    """« $1$ m et $60$ cm » → (1, 60) ; « $3$ m » → (3, 0)."""
    m_ = re.fullmatch(r"\$(\d+)\$ m(?: et \$(\d+)\$ cm)?", t_)
    return int(m_[1]), int(m_[2] or 0)


def blocs_ok(nom, attendus):
    """Blocs dessinés : (nombre de blocs, centimètres en plus) et longueur proportionnelle."""
    return all(b_[:2] == a_ and abs(b_[2] - (a_[0] + a_[1] / 100) * b_[3]) < 1e-3 for b_, a_ in zip(FO[nom], attendus)) and len(FO[nom]) == len(attendus)


# ================================================================ quiz 1
V.titre("Quiz 1 : la règle, le mètre et le centimètre")
q = Q["a1"]
d1, f1 = nombres(q["enonce"])
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == f1 - d1 for c_ in c1])
V.ok(c1[1:] == [f1, f1 + d1, d1] and FO["a1_enonce"] == FO["a1_corrige"] == {"seg": (d1, f1)} and all(c_.endswith(" cm") for c_ in q["choix"]),
     f"a1 : de {d1} à {f1} : {f1 - d1} cm ; pièges : la fin seule, la somme, le départ")

q = Q["a2"]
L2, p2a, p2b = nombres(q["enonce"])
V.vf(q, p2a == 0 and p2b - p2a == L2)
V.ok(FO["a2_enonce"] == {"points": [p2a, p2b]} and FO["a2_corrige"] == {"points": [0, L2]} and p2b - p2a == L2 - 1,
     f"a2 : points en face du {p2a} et du {p2b} : {p2b - p2a} cm et non {L2} ; il faut partir du 0")

q = Q["a3"]
g3 = [m_cm(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[100 * m_ + c_ == d_ for d_ in d3] for m_, c_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(d_.endswith(" cm") for d_ in q["droite"])
     and g3 == FM.A3 and blocs_ok("a3_enonce", g3) and blocs_ok("a3_corrige", g3) and (1, 6) in g3 and (1, 60) in g3,
     f"a3 : {[100 * m_ + c_ for m_, c_ in g3]} cm recalculés ; appariement unique ; piège 1 m et 6 cm / 1 m et 60 cm")

q = Q["a4"]
m4, c4 = nombres(q["enonce"])
V.vf(q, 100 * m4 == c4)
V.ok(blocs_ok("a4_enonce", [(m4, 0)]) and blocs_ok("a4_corrige", [(m4, 0)]), f"a4 : {m4} fois 100 cm = {100 * m4} cm")

q = Q["a5"]
m5, c5 = nombres(q["enonce"])
L5 = 100 * m5 + c5


def phrase_a5(t_):
    r_ = re.fullmatch(r"\$(\d+)\$ m, c'est \$(\d+)\$ cm\.", t_)
    if r_:
        return 100 * int(r_[1]) == int(r_[2])
    r_ = re.fullmatch(r"La corde mesure \$(\d+)\$ cm\.", t_)
    if r_:
        return int(r_[1]) == L5
    r_ = re.fullmatch(r"La corde est plus longue que \$(\d+)\$ m\.", t_)
    if r_:
        return L5 > 100 * int(r_[1])
    raise ValueError(t_)


V.cle(q, [phrase_a5(c_) for c_ in q["choix"]])
faux5 = sorted(nombres(c_)[0] for c_ in q["choix"] if c_.startswith("La corde mesure") and not phrase_a5(c_))
V.ok(faux5 == sorted([10 * m5 + c5, 100 * m5 + 10 * c5]) and blocs_ok("a5_enonce", [(m5, c5)]) and blocs_ok("a5_corrige", [(m5, c5)]),
     f"a5 : {m5} m et {c5} cm = {L5} cm ; pièges {faux5} (7 pris pour 70, mètres oubliés)")

# ================================================================ quiz 2
V.titre("Quiz 2 : le kilomètre, choisir, comparer")
q = Q["b1"]
k6, m6 = nombres(q["enonce"])
V.vf(q, 1000 * k6 == m6)
V.ok(m6 == 100 * k6 and blocs_ok("b1_enonce", [(k6, 0)]) and blocs_ok("b1_corrige", [(k6, 0)]),
     f"b1 : {k6} km = {1000 * k6} m ; {m6} m serait {k6} fois 100 m")

q = Q["b2"]
lg7 = [int(n_) * EN_CM[u_] for n_, u_ in (re.fullmatch(r"\$(\d+)\$ (cm|m|km)", c_).groups() for c_ in q["choix"])]
V.cle(q, [150 <= l_ <= 250 for l_ in lg7])
V.ok(sum(150 <= l_ <= 250 for l_ in lg7) == 1 and len({nombres(c_)[0] for c_ in q["choix"]} - {2, 20}) == 0 and FO["b2_enonce"]["objet"] == "lit",
     f"b2 : longueurs proposées en cm {lg7} ; seule {lg7[q['bonne']]} cm convient à un lit (entre 150 et 250 cm)")

q = Q["b3"]
m8, c8, l8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
a8 = 100 * m8 + c8
V.ok(e8 == [[m8, 100 * m8], [100 * m8, c8, a8], [a8, l8], [max(a8, l8)]] and ("plus court" in q["etapes"][2]) == (a8 < l8)
     and q["etapes"][3].startswith("Conclure") and "plus grande" in q["etapes"][3]
     and [b_[:2] for b_ in FO["b3_enonce"]] == [(m8, c8), (0, l8)] and FO["b3_enonce"] == FO["b3_corrige"]
     and abs(FO["b3_enonce"][0][2] / FO["b3_enonce"][1][2] - a8 / l8) < 1e-3,
     f"b3 : {m8} m et {c8} cm = {a8} cm < {l8} cm ; étapes enchaînées ; barres proportionnelles")

q = Q["b4"]
d9a, d9b, k9 = nombres(q["enonce"])
V.vf(q, d9a + d9b == 1000 * k9)
x9 = FO["b4_enonce"]["x"]
V.ok(FO["b4_enonce"] == FO["b4_corrige"] and FO["b4_enonce"]["etapes"] == [d9a, d9b] and abs(x9[1] / x9[2] - d9a / (d9a + d9b)) < 1e-6,
     f"b4 : {d9a} + {d9b} = {d9a + d9b} m = {k9} km ; étapes à l'échelle")

q = Q["b5"]
m10, c10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(100 * m10 - c10))
f10 = FO["b5_enonce"]
V.ok(q["refusees"] == [str(100 * m10 + c10), str(100 - c10), str(c10)] and q["unite"] == "cm" and f10 == FO["b5_corrige"]
     and f10["total_cm"] == 100 * m10 and f10["coupe_cm"] == c10 and abs(f10["coupe"] / f10["L"] - c10 / (100 * m10)) < 1e-6,
     f"b5 : {100 * m10} − {c10} = {100 * m10 - c10} cm ; pièges : addition, un seul mètre, le morceau coupé")

# ================================================================ données
V.titre("Données")
DON = [r"finit à la graduation $11$", r"en face du $1$", "Associer chaque longueur à son écriture en centimètres", r"Une ficelle mesure $5$ m",
       r"Une corde mesure $2$ m et $7$ cm", r"Un chemin mesure $3$ km", "convient pour un lit", r"comparer $1$ m et $9$ cm avec $112$ cm",
       r"On marche $720$ m", r"On en coupe $65$ cm"]
DEJA = ["Si le segment commence à 2 et finit à 8, je compte les centimètres entre les deux : 8 − 2 = 6 cm.",
        "Pour tracer 5 cm : je marque un point en face du 0, un autre en face du 5", "4 m, c’est 4 fois 100 cm : **400 cm**.",
        "1 m et 30 cm : 100 + 30 = **130 cm**.", "2 km, c’est 2 fois 1 000 m : 2 000 m.", "Une gomme mesure quelques centimètres, pas quelques mètres",
        "Pour comparer 1 m et 30 cm avec 95 cm, j’écris tout en cm : 130 cm est plus long que 95 cm.",
        "j’ajoute les distances, 250 m + 350 m = 600 m.", "Écrire 1 m 5 cm = 150 cm au lieu de 105 cm.",
        "La bande A mesure 1 m et 8 cm ; la bande B mesure 98 cm."]
controle_donnees(DON, DEJA, "10 exemples des sources : la règle décalée, tracer 5 cm, 4 m, 1 m et 30 cm, 2 km, la gomme, 130 cm contre 95 cm, le trajet de 600 m, le piège 105 cm, les bandes A et B")
controle_nombres()
interdits_enonces({"a1_enonce": ["$7$ cm", "11 - 4"], "a2_enonce": ["$5$ cm", "il n'y a"], "a3_enonce": ["300", "160", "106", "240"],
                   "a4_enonce": ["500", "100"], "a5_enonce": ["207", "200"], "b1_enonce": ["3000", "1000"], "b2_enonce": ["2", "environ"],
                   "b3_enonce": ["109", "100"], "b4_enonce": ["1000", "km"], "b5_enonce": ["135", "200"]})

# ================================================================ figures
fin_figures()
V.fin()
