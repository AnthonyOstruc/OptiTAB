# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Le tout, les parties et le départ » (CE1, notion 383).

schémas relus : tout = somme des parties ; nombre cherché recalculé ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 383
scan_relations(14)
FO = FM.FORMES


def schema_ok(f_, tout, parties, cache):
    return f_ == {"tout": tout, "parties": list(parties), "cache": cache} and tout == sum(parties)


def cherche(f_):
    """Nombre caché d'un schéma : le tout = somme des parties ; une partie = le tout moins l'autre partie."""
    if f_["cache"] == "tout":
        return sum(f_["parties"])
    return f_["tout"] - f_["parties"][1 - f_["cache"]]


def paire_ok(id_, tout, parties, cache):
    return schema_ok(FO[id_ + "_enonce"], tout, parties, cache) and FO[id_ + "_corrige"] == FO[id_ + "_enonce"]


def valeur(t_):
    e_ = t_.strip("$").replace(" ", "")
    assert re.fullmatch(r"\d+([+-]\d+)*", e_), t_
    tot_, sg_ = 0, 1
    for tok_ in re.findall(r"[+-]|\d+", e_):
        if tok_ in "+-":
            sg_ = 1 if tok_ == "+" else -1
        else:
            tot_ += sg_ * int(tok_)
    return tot_


# ================================================================ quiz 1
V.titre("Quiz 1 : le tout, les parties, le départ avant un retrait")
q = Q["j1"]
T1, P1 = nombres(q["enonce"])
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == T1 - P1 for c_ in c1])
V.ok(paire_ok("j1", T1, [P1, T1 - P1], 1) and cherche(FO["j1_enonce"]) == T1 - P1 and c1[1:] == [T1 + P1, P1, T1],
     f"j1 : tout {T1}, partie {P1} : l'autre partie {T1 - P1} ; pièges : la somme, les nombres donnés")

q = Q["j2"]
a2, b2, x2, y2 = nombres(q["enonce"])
V.vf(q, x2 - y2 == a2 + b2)
V.ok((x2, y2) == (a2, b2) and "-" in q["enonce"] and paire_ok("j2", a2 + b2, [a2, b2], "tout") and cherche(FO["j2_enonce"]) == a2 + b2,
     f"j2 : on cherche le tout : {a2} + {b2} = {a2 + b2}, pas {a2} − {b2} : l'affirmation est fausse")

q = Q["j3"]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
sch = FO["j3_enonce"]
caches = [cherche(sch[L_]) for L_ in "EFGH"]
app = [[d_ == c_ for d_ in d3] for c_ in caches]
V.ok(q["gauche"] == ["Schéma %s" % L_ for L_ in "EFGH"] and all(sch[L_]["tout"] == sum(sch[L_]["parties"]) for L_ in "EFGH")
     and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and FO["j3_corrige"] == sch
     and sorted(sch[L_]["cache"] == "tout" for L_ in "EFGH") == [False, False, True, True],
     f"j3 : nombres cachés {dict(zip('EFGH', caches))} (deux touts, deux parties) ; appariement unique")

q = Q["j4"]
don4, reste4, dit4 = nombres(q["enonce"])
V.vf(q, reste4 + don4 == dit4)
V.ok(dit4 == reste4 - don4 and paire_ok("j4", reste4 + don4, [reste4, don4], "tout"),
     f"j4 : départ = {reste4} + {don4} = {reste4 + don4} ; l'affirmation donne {reste4} − {don4} = {dit4}")

q = Q["j5"]
per5, reste5 = nombres(q["enonce"])
vals5 = [valeur(c_) for c_ in q["choix"]]
V.cle(q, [v_ == reste5 + per5 for v_ in vals5])
V.ok(paire_ok("j5", reste5 + per5, [reste5, per5], "tout") and sorted(set(vals5)) == [reste5 - per5, reste5 + per5],
     f"j5 : départ {reste5} + {per5} = {reste5 + per5} ; calculs proposés {vals5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : départ avant un ajout, ce qui a changé, vérifier")
q = Q["k1"]
rec6, main6, dit6 = nombres(q["enonce"])
V.vf(q, main6 - rec6 == dit6)
V.ok(paire_ok("k1", main6, [main6 - rec6, rec6], 0) and cherche(FO["k1_enonce"]) == main6 - rec6,
     f"k1 : départ = {main6} − {rec6} = {main6 - rec6}")

q = Q["k2"]
dep7, reste7 = nombres(q["enonce"])
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == dep7 - reste7 for c_ in c7])
V.ok(paire_ok("k2", dep7, [reste7, dep7 - reste7], 1) and c7[1:] == [dep7 + reste7, reste7, dep7],
     f"k2 : mangées = {dep7} − {reste7} = {dep7 - reste7} ; pièges : la somme, les nombres donnés")

q = Q["k3"]
d8, don8, r8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(d8 - don8 == r8 and e8 == [[d8, don8, r8], [r8, don8], [r8, don8, d8], []] and "inverse" in q["etapes"][1]
     and schema_ok(FO["k3_enonce"], d8, [r8, don8], None) and FO["k3_corrige"] == FO["k3_enonce"],
     f"k3 : {d8} − {don8} = {r8} vérifié par {r8} + {don8} = {d8}")

q = Q["k4"]
dep9, main9, rec9 = nombres(q["enonce"])
V.vf(q, dep9 + rec9 == main9)
V.ok(paire_ok("k4", main9, [dep9, main9 - dep9], 1) and cherche(FO["k4_enonce"]) == rec9,
     f"k4 : reçu = {main9} − {dep9} = {main9 - dep9}")

q = Q["k5"]
mont10, main10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(main10 - mont10))
V.ok(q["refusees"] == [str(main10 + mont10), str(main10), str(mont10)] and paire_ok("k5", main10, [main10 - mont10, mont10], 0),
     f"k5 : avant l'arrêt = {main10} − {mont10} = {main10 - mont10} ; refusées : la somme, les nombres donnés")

# ================================================================ données
V.titre("Données")
DON = ["jetons : $170$ sont rouges", "Un bac a $143$ cubes", "Associer chaque schéma à son nombre caché", "Léa a donné $30$ images", "Tom a perdu $25$ billes",
       "Sam a reçu $20$ billes", "Il y avait $96$ pommes", "J'avais $270$ cartes", "Zoé avait $82$ perles", "$15$ personnes montent"]
DEJA = ["dont 230 rouges", "Un bac a 156 cubes, l’autre 125", "J’ai perdu 40 billes et il m’en reste 75", "J’ai reçu 30 cartes et j’en ai 210",
        "J’avais 90 billes, il m’en reste 64", "75 + 40 = 115, et 115 − 40 = 75", "360 − 145", "238 + 174", "186 + 57", "302 − 48"]
controle_donnees(DON, DEJA, "10 exemples des sources : 480 perles, 156 + 125 cubes, 40 billes perdues, 30 cartes reçues, 90 − 64, la vérification 115 − 40, les calculs des exercices")
controle_nombres()
interdits_enonces({"j1_enonce": ["220"], "j2_enonce": ["267"], "j3_enonce": ["65", "87", "43", "69"], "j4_enonce": ["150", "90"], "j5_enonce": ["161"],
                   "k1_enonce": ["50"], "k2_enonce": ["25"], "k3_enonce": ["inverse"], "k4_enonce": ["18"], "k5_enonce": ["37"]})

# ================================================================ figures
fin_figures()
V.fin()
