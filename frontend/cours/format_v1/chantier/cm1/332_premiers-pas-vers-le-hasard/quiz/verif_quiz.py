# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Premiers pas vers le hasard » (CM1, notion 332).

Vérifications : issues relistées sans doublon, évènements classés par leurs issues, jetons et secteurs recomptés
dans les schémas, comparaisons pour / contre recalculées, zones de la roue mesurées, données différentes des sources.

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
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
PP = V.QUIZ["parties"]
V.ok(all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, PP)) and f"## {romains[len(PP)]}." not in cours,
     f"parties = titres du cours (I à {romains[len(PP) - 1]})")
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
# ---------------------------------------------------------------- outils propres au quiz 332
scan_relations(8)
TB = FM.TABLEAUX
FO = FM.FORMES


def issues(liste):
    """Liste sans doublon, dans l'ordre d'apparition."""
    vu = []
    for x_ in liste:
        if x_ not in vu:
            vu.append(x_)
    return vu


def jetons_dessines(nom, coul):
    return len(re.findall(r"\\filldraw\[fill=%s,draw=otNavy,line width=\.7pt\] \([-0-9.]+,[-0-9.]+\) circle" % re.escape(coul), FIG[nom]))


# ================================================================ quiz 1
IDS_AD = ['r1', 's2']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : issues et évènements")
q = Q["r1"]
roue1 = FO["r1_enonce"]["roue"]
iss1 = issues(roue1)
V.cle(q, [[x_.strip() for x_ in c_.split(",")] == sorted(iss1) for c_ in q["choix"]])
V.ok(len(roue1) == 5 and roue1.count("F") == 2 and iss1 == ["E", "F", "G", "H"] and FO["r1_corrige"]["roue"] == roue1
     and len(re.findall(r"\\fill\[white\]", FIG["r1_enonce"])) == 5,
     f"r1 : roue de {len(roue1)} secteurs égaux {roue1} ; issues sans doublon {iss1} ; pièges : doublon F, oubli de H, I absent")

q = Q["r2"]
sac2 = FO["r2_corrige"]["sacs"][0]
V.vf(q, len(issues(sac2)) >= 2 and "sans regarder" in q["enonce"])
V.ok(sac2 == ["rouge", "bleu", "jaune"] and all(c_ in q["enonce"] for c_ in ("rouge", "bleue", "jaune")),
     "r2 : sac du corrigé = les trois billes de l'énoncé (trois issues, aucune prévisible)")

q = Q["r3"]
boules = FO["r3_enonce"]["boules"]
tests = [lambda k: k % 2 == 1, lambda k: k == 4, lambda k: k < 10, lambda k: k % 2 == 0]
real = [[k for k in boules if f_(k)] for f_ in tests]


def decrit(d_, r_):
    if d_.startswith("impossible"):
        return not r_
    if d_.startswith("certain"):
        return r_ == boules
    return nombres(d_) == r_ and r_ != boules


app = [[decrit(d_, r_) for d_ in q["droite"]] for r_ in real]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1,
     f"r3 : issues réalisant chaque évènement {real} parmi {boules} ; appariement unique")
L3 = TB["r3_corrige"]
V.ok([nombres(l_[1]) for l_ in L3[1:]] == real and [l_[2] for l_ in L3[1:]] == ["possible", "impossible", "certain", "possible"]
     and len(re.findall(r"circle", FIG["r3_enonce"])) == len(boules) == 5,
     "r3 : tableau du corrigé (issues et verdicts) recalculé ; 5 boules dessinées")

q = Q["r4"]
sac4 = FO["r4_enonce"]["sacs"][0]
V.vf(q, all(c_ == "bleu" for c_ in sac4))
V.ok(sac4.count("bleu") == nombres(q["enonce"])[0] == 9 and sac4.count("jaune") == 1 and jetons_dessines("r4_enonce", FM.BLEU) == 9
     and jetons_dessines("r4_enonce", FM.JAUNE) == 1, "r4 : 9 jetons bleus et 1 jaune dessinés : bleu possible, pas certain")

q = Q["r5"]
faces = FO["r5_enonce"]["faces"]
iss5 = sorted(set(faces))
V.cle(q, [nombres(q["choix"][0]) == iss5, 3 not in faces, all(f_ < 6 for f_ in faces), 5 not in faces, len(iss5) == 6])
V.ok(len(faces) == 6 and faces.count(5) == 1 and len(re.findall(r"rounded corners=4pt", FIG["r5_enonce"])) == 6
     and len(re.findall(r"rounded corners=4pt", FIG["r5_corrige"])) == 6,
     f"r5 : 6 faces {faces} dessinées ; issues {iss5} ; une seule face 5 : possible")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer les chances")
q = Q["s1"]
sac1 = FO["s1_enonce"]["sacs"][0]
V.vf(q, sac1.count("jaune") == sac1.count("bleu"))
V.ok(sorted(sac1) == sorted(FO["s1_corrige"]["sacs"][0]) and sac1.count("jaune") == nombres(q["enonce"])[0] == 6
     and jetons_dessines("s1_enonce", FM.JAUNE) == jetons_dessines("s1_enonce", FM.BLEU) == 6,
     "s1 : 6 billes jaunes et 6 bleues dessinées : 6 = 6, une chance sur deux")

q = Q["s2"]
P2 = FO["s2_enonce"]["points"]
n2, borne = nombres(q["enonce"])[0], nombres(q["enonce"])[-1]
certain = all(k < borne for k in range(1, n2 + 1))
pos = 1.0 if certain else None
V.cle(q, [P2[c_.split()[-1]] == pos for c_ in q["choix"]])
V.ok(P2 == {"E": 0.0, "F": .25, "G": .5, "H": 1.0} and certain and FO["s2_corrige"]["points"] == P2,
     f"s2 : numéros 1 à {n2} tous plus petits que {borne} : certain, tout à droite (H) ; G au milieu, E à gauche")

q = Q["s3"]
tot3, j3 = nombres(q["enonce"])[:2]
E3 = q["etapes"]
V.ok(E3[0].startswith("Vérifier") and nombres(E3[1]) == [j3] and val(formules(E3[2])[0].split(" = ")[-1]) == tot3 - j3
     and relation(formules(E3[3])[0]) and j3 < tot3 - j3 and "moins d'une chance sur deux" in E3[4],
     f"s3 : {j3} pour, {tot3 - j3} contre ; {j3} < {tot3 - j3} : moins d'une chance sur deux ; étapes dans l'ordre")
S3 = FO["s3_corrige"]["sacs"]
V.ok(S3 == [["jaune"] * j3, ["rouge"] * (tot3 - j3)] and jetons_dessines("s3_corrige", FM.ROUGE) == tot3 - j3,
     "s3 : groupes « pour » (3 jaunes) et « contre » (7 rouges) dessinés")

q = Q["s4"]
Z = FO["s4_enonce"]["zones"]
V.vf(q, Z["jaune"] == Z["violet"])
V.ok(Z == {"jaune": 90, "violet": 270} and FO["s4_corrige"]["zones"] == Z and Z["violet"] == 3 * Z["jaune"],
     "s4 : zones mesurées : jaune 90°, violet 270° (trois fois plus grande) : pas une chance sur deux")

q = Q["s5"]
j5 = nombres(q["enonce"])[0]
maxi = max(b_ for b_ in range(1, 20) if j5 > b_)
V.saisies(q, sp.Integer(maxi))
V.ok(FO["s5_corrige"]["essais"] == [(j5, maxi), (j5, j5)] and [int(r_) for r_ in q["refusees"]] == [j5, j5 + 1, 2 * j5],
     f"s5 : plus de jaunes que de bleus : au plus {maxi} bleus ; refusées : {j5} (égalité), {j5 + 1}, {2 * j5}")

interdits_enonces({"r1_enonce": [], "r3_enonce": ["impossible", "certain"], "r4_enonce": ["certain"], "r5_enonce": ["issue"],
                   "s1_enonce": ["chance"], "s2_enonce": ["certain", "impossible"], "s4_enonce": ["quart"]})

# ================================================================ données
V.titre("Données")
DON = [r"bille rouge", r"$9$ jetons bleus", r"$6$ billes jaunes", r"$10$ cartes numérotées", r"plus petit que $11$", r"zone violette",
       r"$4$ jetons jaunes", r"plus petit que $10$", r"dé spécial", r"lettre désignée"]
DEJA = [r"4 blancs et 4 noirs", r"32 cartes", r"tombola", r"pièce truquée", r"2 jaunes et 4 violets", r"peluche", r"1 jeton rouge et 3 bleus"]
controle_donnees(DON, DEJA, "4 blancs et 4 noirs, 32 cartes, tombola, pièce truquée, 2 jaunes et 4 violets, peluche, 1 rouge et 3 bleus")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
