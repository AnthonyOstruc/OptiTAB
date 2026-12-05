# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Égalités, inconnues et régularités » (CM1, notion 316).

Côtés des égalités recalculés ; nombres cachés cherchés par essais ; programmes exécutés et remontés ; suites et
motifs prolongés ; allumettes comptées sur le dessin ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 316
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(40)

SYMB = [BS + "triangle", BS + "square", BS + "diamond", BS + "circ"]


def resoudre(f_):
    """Valeur entière du symbole qui rend l'égalité vraie (recherche exhaustive de 0 à 2 000)."""
    sym = [s_ for s_ in SYMB if s_ in f_]
    assert len(sym) == 1
    sols = [x_ for x_ in range(0, 2001) if relation(f_.replace(sym[0], "(%d)" % x_))]
    return sols


def programme(x_, ops):
    for o_, k_ in ops:
        x_ = {"+": x_ + k_, "-": x_ - k_, "*": x_ * k_}[o_]
    return x_


# ================================================================ quiz 1
V.titre("Quiz 1 : le signe égal, un nombre caché")
q = Q["e1"]
f1 = formules(q["enonce"])[0]
V.vf(q, relation(f1))
g1, d1 = [val(m_) for m_ in f1.split("=")]
V.ok(FO["e1_corrige"] == {"gauche": g1, "droite": d1}, "e1 : valeurs des deux plateaux de la balance")

q = Q["e2"]
f2 = formules(q["enonce"])[0]
s2 = resoudre(f2)
c2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [s2 == [c_] for c_ in c2])
V.ok(c2[1:] == [112 - 7, 112 * 7, 112 + 7] and FO["e2_corrige"] == {"parts": 7, "total": 112},
     "e2 : pièges = mauvaises opérations contraires ; 7 parts de 16 dans le schéma")

q = Q["e3"]
sols = [resoudre(formules(g_)[0]) for g_ in q["gauche"]]
dr = [entier(d_) for d_ in q["droite"]]
app = [[s_ == [v_] for v_ in dr] for s_ in sols]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"e3 : symboles recalculés {sols}, appariement unique")
V.ok([entier(l_[2]) for l_ in TB["e3_corrige"][1:]] == dr and [val(formules(l_[1])[0]) for l_ in TB["e3_corrige"][1:]] == dr,
     "e3 : tableau du corrigé (opérations contraires) conforme")

q = Q["e4"]
f4 = formules(q["enonce"])
chaine4 = f4[-1]
V.vf(q, relation(chaine4))
m4 = [val(m_) for m_ in chaine4.split("=")]
V.ok(m4[0] - 8 == m4[2] and m4[0] != m4[1] and entier(f4[1]) == 8, "e4 : le calcul final est juste (55) mais le premier signe égal est faux")

q = Q["e5"]
fixe, par = 15, 6
prix = {n_: fixe + n_ * par for n_ in range(1, 30)}
V.ok(nombres(q["enonce"])[:2] == [fixe, par], "e5 : inscription 15 €, 6 € par séance")
V.cle(q, [prix[5] == 45, prix[10] == 2 * prix[5], prix[8] == 63 and [n_ for n_ in prix if prix[n_] == 63] == [8],
          all(prix[n_] == n_ * (fixe + par) for n_ in prix), all(prix[n_ + 1] - prix[n_] == par for n_ in range(1, 29))])
V.ok([entier(l_[2]) for l_ in TB["e5_corrige"][1:]] == [prix[5], prix[8], prix[10]], "e5 : tableau des prix conforme")

# ================================================================ quiz 2
V.titre("Quiz 2 : programmes, suites et motifs")
q = Q["f1"]
n1 = nombres(q["enonce"])
V.vf(q, programme(n1[2], [("*", n1[0]), ("+", n1[1])]) == n1[3])
V.ok(FO["f1_corrige"]["chaines"][0][0] == [8, 32, 41], "f1 : étapes 8 → 32 → 41 dans le schéma")

q = Q["f2"]
a2, m2, r2 = nombres(q["enonce"])
ops2 = [("+", a2), ("*", m2)]
c2f = [entier(c_) for c_ in q["choix"]]
V.cle(q, [programme(c_, ops2) == r2 for c_ in c2f])
V.ok(c2f[1:] == [(r2 - a2) // m2, r2 // m2 + a2, r2 * m2 - a2] and FO["f2_corrige"]["chaines"][1][0] == [r2, r2 // m2, r2 // m2 - a2],
     "f2 : pièges = ordre des étapes, mauvais contraire, programme refait à l'envers ; remontée dans le schéma")

q = Q["f3"]
dep, plus, moins = nombres(q["enonce"])
suite = [dep]
for k_ in range(4):
    suite.append(suite[-1] + (plus if k_ % 2 == 0 else -moins))
V.ok([entier(e_) for e_ in q["etapes"]] == suite and sorted(suite) != suite and FO["f3_corrige"]["chaines"][0][0] == suite,
     f"f3 : suite recalculée {suite} ; l'ordre croissant serait faux")

q = Q["f4"]
n4, a4 = nombres(q["enonce"])
V.vf(q, FO["f4_corrige"]["allumettes"] == [a4] and n4 == 9)
V.ok(FO["f4_enonce"]["allumettes"] == [3, 5, 7] and FO["f4_corrige"]["allumettes"] == [3 + 8 * 2] == [19],
     "f4 : allumettes comptées sur les dessins : 3, 5, 7 puis 19 pour 9 triangles")

q = Q["f5"]
tot = [1]
for k_ in range(2, 8):
    tot.append(tot[-1] + (tot[-1] - tot[-2] + 2 if k_ > 2 else 3))
V.saisies(q, sp.Integer(tot[6]))
V.ok(tot[:3] == FO["f5_enonce"]["carreaux"] == [1, 4, 9] and tot[6] == 49 and [int(x_) for x_ in q["refusees"]] == [13, 9 + 4 * 7]
     and [entier(l_[2]) for l_ in TB["f5_corrige"][1:]] == tot,
     "f5 : carreaux 1, 4, 9 dessinés ; ajouts 3, 5, 7… ; étape 7 : 49 ; refusées = dernier ajout, ajout constant")

interdits_enonces({"f4_enonce": ["19", "27"], "f5_enonce": ["49", "16"]})

# ================================================================ données
V.titre("Données")
DON = [r"$34 + 19 = 40 + 13$", r"$112$", r"$3 \times \square = 51$", r"$36 + 27$", r"$63$", r"On obtient $57$", r"$23$. On ajoute $8$", r"$9$ triangles"]
DEJA = [r"$25+17$", r"$128+\square=350$", r"$102$", r"$46$", r"$(N\times9)+5$", r"$70+5=75$"]
controle_donnees(DON, DEJA, "25 + 17, 128, 102, 46, (N × 9) + 5, 70 + 5 = 75")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
