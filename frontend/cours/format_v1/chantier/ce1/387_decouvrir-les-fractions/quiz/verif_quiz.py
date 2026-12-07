# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Découvrir les fractions » (CE1, notion 387).

parts relues dans les figures (égales ou non, nombre, coloriées) ; fraction et nom recalculés ; rangement recalculé ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 387
from fractions import Fraction as Fr_

scan_relations(0)
FO = FM.FORMES
BD, DQ, GRL = FM.BANDES, FM.DISQUES, FM.GRILLES
FN, FV_ = FM.FILL_N, FM.FILL_V
NOM1 = {2: "un demi", 3: "un tiers", 4: "un quart", 5: "un cinquième", 6: "un sixième", 8: "un huitième", 10: "un dixième"}
PLUR = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 8: "huitièmes", 10: "dixièmes"}


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def phrase_f5(c_, n_):
    """Vérité d'une phrase du f5 (partage équitable entre n_ amis), recalculée."""
    if c_ == "Les $%d$ parts doivent être égales." % n_:
        return True
    if c_.endswith("même si une part est plus grosse."):
        return False
    m_ = re.fullmatch(r"Chaque ami a un (\w+) de la tarte\.", c_)
    if m_:
        return "un " + m_[1] == NOM1[n_]
    m_ = re.fullmatch(r"\$(\d+)\$ (\w+) font la tarte entière\.", c_)
    if m_:
        return int(m_[1]) == n_ and m_[2] == PLUR[n_]
    f_ = fr2(c_)
    if f_ and c_.startswith("Chaque ami a $"):
        return f_[0] == (1, n_)
    raise ValueError(c_)


# ================================================================ quiz 1
# ---------------------------------------------------------------- aucun objet nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf)\b", " ", t_.replace("$", " ")))


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + [q_["enonce"], q_["explication"]]),
     "qcm et associer : aucun objet nommé A, B, C ou D, ni dans les choix ni dans l'énoncé ou le corrigé (le site donne déjà ces lettres aux boutons)")
_NOMS_FIG = [n_ for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer") for n_ in (q_.get("figure"), q_.get("figure_corrige")) if n_]
V.ok(not any(_lettres_ad(t_) for n_ in _NOMS_FIG for t_ in textes(FIG[n_])),
     f"qcm et associer : aucune lettre A, B, C ou D écrite dans les figures ({len(_NOMS_FIG)} figures relues)")

V.titre("Quiz 1 : des parts égales et leurs noms")
q = Q["f1"]
n1, _c1, L1 = BD["f1_enonce"][0]
V.cle(q, [c_ == NOM1[n1] for c_ in q["choix"]])
V.ok(nombres(q["enonce"]) == [n1] and BD["f1_enonce"] == [(3, {0: FN}, 3.0)] and BD["f1_corrige"] == [(3, {0: FV_}, 3.0)]
     and set(q["choix"]) <= set(NOM1.values()), f"f1 : drapeau en {n1} parts égales, 1 coloriée : {NOM1[n1]}")

q = Q["f2"]
a2 = FO["f2_enonce"]["angles"]
V.vf(q, len(a2) == 4 and len(set(a2)) == 1)
V.ok(sum(a2) == 360 and FO["f2_corrige"] == FO["f2_enonce"] and max(a2) > 90,
     f"f2 : morceaux de {a2} degrés : inégaux (le colorié fait {a2[0]}°, un quart en ferait 90)")

q = Q["f3"]
nA = DQ["f3_enonce"][0]
(nB, cB, _), (nD, cD, _) = BD["f3_enonce"]
gC = GRL["f3_enonce"][0]
ns3 = [nA[0], nB, gC[0] * gC[1], nD]
app = [[d_ == NOM1[n_] for d_ in q["droite"]] for n_ in ns3]
V.ok(nA == (2, 1) and len(cB) == 1 and len(cD) == 1 and len(gC[2]) == 1 and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and [d_ for d_ in DQ["f3_corrige"]] == [nA] and [b_[0] for b_ in BD["f3_corrige"]] == [nB, nD],
     f"f3 : parts égales {dict(zip('EFGH', ns3))}, une coloriée chacune ; appariement unique")

q = Q["f4"]
ai4 = FO["f4_enonce"]["aires"]
V.vf(q, len(ai4) == 4 and max(ai4) - min(ai4) < 1e-9 and abs(sum(ai4) - FO["f4_enonce"]["carre"]) < 1e-9)
V.ok(FO["f4_corrige"] == FO["f4_enonce"], f"f4 : aires des 4 triangles {ai4}, carré {FO['f4_enonce']['carre']} : 4 parts égales")

q = Q["f5"]
n5 = nombres(q["enonce"])[0]
V.cle(q, [phrase_f5(c_, n5) for c_ in q["choix"]])
V.ok(DQ["f5_enonce"] == [(n5, 1)] and DQ["f5_corrige"] == [(n5, 1)],
     f"f5 : tarte en {n5} parts égales ; phrases recalculées {[phrase_f5(c_, n5) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : lire une fraction, refaire le tout")
q = Q["g1"]
(h6, b6), = fr2(q["enonce"])
n6, c6, _ = BD["g1_enonce"][0]
V.vf(q, b6 == len(c6))
V.ok((h6, b6) == (len(c6), n6) and nombres(q["enonce"].split("$,")[-1]) == [b6], f"g1 : {h6}/{b6} : {b6} parts égales, {h6} prise")

q = Q["g2"]
nc7, nl7, cel7, _, _ = GRL["g2_enonce"][0]
n7, p7 = nc7 * nl7, len(cel7)
f7_ = [fr2(c_)[0] for c_ in q["choix"]]
V.cle(q, [f_ == (p7, n7) for f_ in f7_])
V.ok(nombres(q["enonce"])[0] == n7 and f7_[1:] == [(n7, p7), (p7, n7 - p7), (n7 - p7, n7)] and GRL["g2_corrige"][0][:2] == (nc7, nl7),
     f"g2 : {n7} carreaux, {p7} colorié : {p7}/{n7} ; pièges : inversée, carreaux blancs comptés")

q = Q["g3"]
d8 = nombres(q["enonce"])
e8 = [fr2(e_)[0] for e_ in q["etapes"]]
tailles = [Fr_(a_, b_) for a_, b_ in e8]
V.ok(d8 == FO["g3_enonce"]["ordre"] and sorted(b_ for _, b_ in e8) == sorted(d8) and all(a_ == 1 for a_, _ in e8)
     and all(tailles[i_] < tailles[i_ + 1] for i_ in range(3)) and FO["g3_corrige"]["ordre"] == [b_ for _, b_ in e8]
     and len({b_[2] for b_ in BD["g3_enonce"]}) == 1 and [NOM1[b_].split()[1] for _, b_ in e8] == [e_.split()[1] for e_ in q["etapes"]],
     f"g3 : rubans de même longueur ; du plus petit au plus grand : {[str(t_) for t_ in tailles]}")

q = Q["g4"]
n9, k9 = nombres(q["enonce"])
V.vf(q, k9 == n9)
V.ok(DQ["g4_enonce"] == [(n9, 1)] and DQ["g4_corrige"] == [(n9, n9)] and "tiers" in q["enonce"] and PLUR[n9] == "tiers",
     f"g4 : galette en {n9} parts égales : {n9} tiers refont le tout")

q = Q["g5"]
n10 = nombres(q["enonce"])[0]
V.saisies(q, sp.Integer(n10))
V.ok(q["refusees"] == ["1", str(n10 - 1)] and BD["g5_enonce"] == [(n10, {0: FN}, 6.0)] and BD["g5_corrige"][0][0] == n10
     and len(BD["g5_corrige"][0][1]) == n10, f"g5 : {n10} parts égales : {n10} dixièmes ; refusées : une part, les {n10 - 1} traits")

# ================================================================ données
V.titre("Données")
DON = ["drapeau est partagé en $3$ bandes", "Une crêpe est coupée en $4$ morceaux", "Associer chaque figure à sa fraction coloriée",
       "coupé par ses deux diagonales", "une tarte entre $5$ amis", "le $6$ du bas", "La tablette a $8$ carreaux", "Quatre rubans pareils",
       "Une galette est partagée", "Combien de dixièmes faut-il"]
DEJA = ["Si les 4 parts sont égales, chacun a **un quart** de la pizza.", "Le carré est partagé en 2 parts égales. Une part colorée, c’est **un demi**.",
        "Le carré est partagé en 4 parts égales. Une part colorée, c’est **un quart**.", "Le disque est partagé en 3 parts égales. Une part colorée, c’est **un tiers**.",
        "On dit « un huitième » : le tout est partagé en 8 parts égales, et on en prend 1.", "4 quarts mis ensemble refont la bande entière",
        "Lina découpe une bande en 4 morceaux de tailles différentes.", "On partage tout le contenu d’une bouteille entre 4 verres identiques.",
        "La bande est partagée en 8 parts égales.", "4 secteurs identiques le recouvrent exactement."]
controle_donnees(DON, DEJA, "10 exemples des sources : la pizza des 4 amis, le carré en 2 et en 4, le disque en 3, un huitième, 4 quarts, les exercices (morceaux inégaux, bouteille, bande en 8, disque en 4)")
controle_nombres()
interdits_enonces({"f1_enonce": ["tiers", "demi", "quart"], "f2_enonce": ["quart"], "f3_enonce": ["demi", "tiers", "quart", "sixième"],
                   "f4_enonce": ["quart"], "f5_enonce": ["cinquième"], "g1_enonce": ["sixième", "prise"], "g2_enonce": ["huitième", "8"],
                   "g3_enonce": ["huitième", "quart", "tiers", "demi"], "g4_enonce": ["tiers"], "g5_enonce": ["10", "dixième"]})

# ================================================================ figures
fin_figures()
V.fin()
