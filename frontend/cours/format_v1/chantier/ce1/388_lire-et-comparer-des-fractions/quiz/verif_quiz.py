# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire et comparer des fractions » (CE1, notion 388).

bandes relues (parts égales, coloriées, même longueur) ; fractions, noms et comparaisons recalculés ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 388
from fractions import Fraction as Fr_

scan_relations(0)
FO = FM.FORMES
BD, DQ = FM.BANDES, FM.DISQUES
FN, FV_ = FM.FILL_N, FM.FILL_V
NOMS = {2: "demi", 3: "tiers", 4: "quart", 5: "cinquième", 6: "sixième", 8: "huitième", 10: "dixième"}
CHIFFRES = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix"}


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def lue(b_):
    """(parts coloriées, parts égales) d'une bande ; les parts coloriées sont les premières."""
    n_, cs, _L = b_
    assert sorted(cs) == list(range(len(cs))), "parts coloriées non contiguës"
    return len(cs), n_


def lire(a_, b_):
    """Fraction lue en toutes lettres : « trois cinquièmes »."""
    nom_ = NOMS[b_] if (a_ == 1 or NOMS[b_].endswith("s")) else NOMS[b_] + "s"
    return "%s %s" % (CHIFFRES[a_], nom_)


def bandes_ok(id_, fracs):
    e_, c_ = BD[id_ + "_enonce"], BD[id_ + "_corrige"]
    return ([lue(b_) for b_ in e_] == fracs and [lue(b_) for b_ in c_] == fracs and len({b_[2] for b_ in e_ + c_}) == 1
            and all(set(b_[1].values()) <= {FN} for b_ in e_) and all(set(b_[1].values()) <= {FV_} for b_ in c_))


def phrase_h5(c_, f1, f2):
    if c_ == "Les parts ont la même taille.":
        return f1[1] == f2[1]
    if c_ == "On compare les dénominateurs.":
        return f1[1] != f2[1]
    m_ = re.fullmatch(r"On compare les numérateurs \$(\d+)\$ et \$(\d+)\$\.", c_)
    if m_:
        return f1[1] == f2[1] and {int(m_[1]), int(m_[2])} == {f1[0], f2[0]}
    fs = fr2(c_)
    if len(fs) == 2 and "est plus grand que" in c_:
        return Fr_(*fs[0]) > Fr_(*fs[1])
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

V.titre("Quiz 1 : lire, comparer avec le même dénominateur")
q = Q["h1"]
p1, n1 = nombres(q["enonce"])
V.cle(q, [c_ == lire(n1, p1) for c_ in q["choix"]])
V.ok(bandes_ok("h1", [(n1, p1)]) and q["choix"][1:] == [lire(p1, n1), lire(p1 - n1, p1), lire(n1, n1 + p1)],
     f"h1 : {n1} parts coloriées sur {p1} : « {lire(n1, p1)} » ; pièges : inversée, parts blanches, somme")

q = Q["h2"]
(a2, b2), = fr2(q["enonce"])
dit2 = nombres(q["enonce"].split("numérateur")[1])[0]
V.vf(q, dit2 == a2)
V.ok(dit2 == b2 and lue(BD["h2_enonce"][0]) == (a2, b2) and lue(BD["h2_corrige"][0]) == (a2, b2),
     f"h2 : dans {a2}/{b2}, le numérateur est {a2} ; l'affirmation donne le dénominateur {b2}")

q = Q["h3"]
d3 = [fr2(d_)[0] for d_ in q["droite"]]
l3 = [lue(b_) for b_ in BD["h3_enonce"]]
app = [[d_ == l_ for d_ in d3] for l_ in l3]
V.ok(q["gauche"] == ["Bande %s" % L_ for L_ in "EFGH"] and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and bandes_ok("h3", l3),
     f"h3 : bandes lues {l3} ; appariement unique")

q = Q["h4"]
f4a, f4b = fr2(q["enonce"])
V.vf(q, Fr_(*f4a) < Fr_(*f4b))
V.ok(f4a[1] == f4b[1] and bandes_ok("h4", [f4a, f4b]), f"h4 : même dénominateur {f4a[1]} : {f4a[0]} < {f4b[0]}")

q = Q["h5"]
f5a, f5b = fr2(q["enonce"])
V.cle(q, [phrase_h5(c_, f5a, f5b) for c_ in q["choix"]])
V.ok(f5a[1] == f5b[1] and bandes_ok("h5", [f5a, f5b]), f"h5 : {f5a} et {f5b} ; phrases recalculées {[phrase_h5(c_, f5a, f5b) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : une seule part, le tout, le même tout")
q = Q["k1"]
noms6 = re.findall(r"un (\w+)", q["enonce"])
den6 = [[k_ for k_, v_ in NOMS.items() if v_ == n_][0] for n_ in noms6]
V.vf(q, Fr_(1, den6[0]) > Fr_(1, den6[1]))
V.ok(bandes_ok("k1", [(1, d_) for d_ in den6]), f"k1 : 1/{den6[0]} et 1/{den6[1]} sur des bandes de même longueur")

q = Q["k2"]
n7 = nombres(q["enonce"])[0]
c7 = [fr2(c_)[0] for c_ in q["choix"]]
V.cle(q, [Fr_(*c_) == 1 for c_ in c7])
V.ok(c7[0] == (n7, n7) and all(c_[1] == n7 for c_ in c7) and bandes_ok("k2", [(n7, n7)]), f"k2 : {n7}/{n7} : toute la bande, la fraction vaut 1")

q = Q["k3"]
d8 = nombres(q["enonce"])[0]
e8 = [fr2(e_)[0] if fr2(e_) else (d8, d8) for e_ in q["etapes"]]
t8 = [Fr_(*f_) for f_ in e8]
V.ok(all(f_[1] == d8 for f_ in e8) and all(t8[i_] < t8[i_ + 1] for i_ in range(3)) and t8[-1] == 1
     and q["etapes"][-1].startswith("Six sixièmes") and sorted(FO["k3_enonce"]["ordre"]) == [f_[0] for f_ in e8] == FO["k3_corrige"]["ordre"]
     and [lue(b_) for b_ in BD["k3_enonce"]] == [(a_, d8) for a_ in FO["k3_enonce"]["ordre"]]
     and all(q["etapes"][i_].lower().startswith(lire(*e8[i_])) for i_ in range(4)),
     f"k3 : {[str(t_) for t_ in t8]} rangées ; le dernier est le tout")

q = Q["k4"]
r9 = FO["k4_enonce"]["rayons"]
V.vf(q, r9[0] == r9[1])
V.ok(DQ["k4_enonce"] == [(3, 1), (3, 1)] and FO["k4_corrige"] == FO["k4_enonce"] and r9[0] > r9[1],
     f"k4 : même fraction 1/3, rayons {r9} : touts différents, le tiers de la grande est plus gros")

q = Q["k5"]
(a10, b10), = fr2(q["enonce"])
V.saisies(q, sp.Integer(b10 - a10))
V.ok(q["refusees"] == [str(a10), str(b10), str(a10 + b10)] and lue(BD["k5_enonce"][0]) == (a10, b10) and BD["k5_corrige"][0][0] == b10
     and len(BD["k5_corrige"][0][1]) == b10, f"k5 : {b10} − {a10} = {b10 - a10} huitièmes manquants")

# ================================================================ données
V.titre("Données")
DON = [r"en $5$ parts égales ; $3$ sont coloriées", r"le numérateur est $8$", r"Associer chaque bande à sa fraction coloriée",
       r"$\dfrac{2}{8}$ est plus petit que $\dfrac{6}{8}$", r"Deux bandes identiques montrent $\dfrac{6}{10}$", r"un cinquième est plus grand qu'un huitième",
       r"en $10$ parts égales ; toutes sont coloriées", r"Ranger les fractions coloriées", r"Un tiers d'une grande pizza", r"On a colorié $\dfrac{5}{8}$"]
DEJA = ["La bande est partagée en 5 parts égales, 2 sont coloriées : on lit « deux cinquièmes ».", "Trois sixièmes est plus petit que cinq sixièmes.",
        "Un tiers est plus grand qu’un quart", "Un dixième est plus petit qu’un cinquième", "six sixièmes, c’est le tout",
        "Sept huitièmes est plus petit que 1 : il manque une part.", "La moitié d’une petite bande est plus petite que la moitié d’une grande bande",
        "Deux quarts recouvrent une moitié", "Lina colorie sept dixièmes d’une bande.", "Une petite bande et une grande bande sont chacune partagées en 2 parts égales."]
controle_donnees(DON, DEJA, "10 exemples des sources : deux cinquièmes, trois et cinq sixièmes, tiers et quart, dixième et cinquième, six sixièmes, sept huitièmes, les moitiés de bandes différentes, deux quarts, les exercices")
controle_nombres()
interdits_enonces({"h1_enonce": ["trois", "cinquième"], "h2_enonce": ["numérateur", "dénominateur"], "h3_enonce": ["dfrac"],
                   "h4_enonce": ["plus petit", "dfrac"], "h5_enonce": ["plus grand", "dfrac"], "k1_enonce": ["plus", "dfrac"],
                   "k2_enonce": ["10"], "k3_enonce": ["dfrac"], "k4_enonce": ["même", "plus gros"], "k5_enonce": ["3"]})

# ================================================================ figures
fin_figures()
V.fin()
