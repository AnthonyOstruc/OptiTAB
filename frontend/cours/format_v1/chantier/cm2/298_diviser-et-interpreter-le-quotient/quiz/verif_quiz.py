# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Diviser et interpréter le quotient » (CM2, notion 298).

Chaque division euclidienne est recalculée (égalité et reste plus petit que le diviseur), la potence relue rang
par rang, chaque partage exact refait aux dixièmes et aux centièmes ; les pièges et les réponses refusées sont
expliqués par l'erreur qu'ils représentent ; appariement unique ; étapes d'ordre enchaînées ; données absentes du
cours, des exercices et de la fiche ; jamais « brevet ».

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

scan_relations(40)
EUC = re.compile(r"\$(\d+) = (\d+) \\times (\d+) ([+-]) (\d+)\$")
CTL = re.compile(r"\$([\d\\,]+) \\div (\d+)\$ : quotient \$(\d+)\$, reste \$(\d+)\$")


def euclide(c_, a0, d0):
    """« $a = d × q + r$ » est-elle LA division euclidienne de a0 par d0 ?"""
    m_ = EUC.fullmatch(c_)
    if not m_:
        return False
    a_, d_, q_, s_, r_ = int(m_[1]), int(m_[2]), int(m_[3]), m_[4], int(m_[5])
    return s_ == "+" and (a_, d_) == (a0, d0) and d_ * q_ + r_ == a_ and 0 <= r_ < d_


def partage_ok(nom, a0):
    """Partage rang par rang : chaque ligne = diviseur × chiffre + reste ; le reste suivant est échangé (× 10)."""
    d_, L = FM.PARTAGES[nom]
    a_ = a0
    total = Fr(0)
    for k_, (_, a2, q2, r2) in enumerate(L):
        if a2 != a_ or d_ * q2 + r2 != a2 or not 0 <= r2 < d_:
            return None
        total += Fr(q2, 10 ** k_)
        a_ = 10 * r2
    return total if L[-1][3] == 0 else None


DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"

# ================================================================ quiz 1
V.titre("Quiz 1 : division euclidienne et potence")
q = Q["q1"]
a1, d1 = FM.Q1
V.cle(q, [euclide(c_, a1, d1) for c_ in q["choix"]])
V.ok(relation(q["choix"][1].strip("$")) and not euclide(q["choix"][1], a1, d1) and relation(q["choix"][2].strip("$"))
     and not relation(q["choix"][3].strip("$")),
     "q1 : pièges = égalité juste mais reste 8 > 6, égalité juste mais avec un retrait, égalité fausse (6 × 7 + 3 = 45)")
V.ok(FM.BOITES["q1_corrige"] == {"pleines": a1 // d1, "derniere": 0, "hors": a1 % d1, "par": d1}, "q1 : 7 boîtes pleines de 6 et 2 œufs à part")

q = Q["q2"]
V.vf(q, euclide("$50 = 7 \\times 6 + 8$", 50, 7))
V.ok(7 * 6 + 8 == 50 and divmod(50, 7) == (7, 1), "q2 : l'égalité est juste mais le reste 8 dépasse 7 ; division euclidienne : 50 = 7 × 7 + 1")
T2 = FM.TABLEAUX["q2_corrige"]
V.ok([entier(c_) for c_ in T2[1][1:]] == [7 * entier(c_) for c_ in T2[0][1:]] and [entier(c_) for c_ in T2[2][1:3]] == [50 - 42, 50 - 49]
     and relation(formules(T2[2][3])[0]), "q2 : tableau relu (6, 7, 8 groupes de 7 ; restes 8 et 1 ; 56 > 50)")

q = Q["q3"]
V.saisies(q, sp.Integer(2742 // 9))
V.ok(divmod(2742, 9) == (304, 6) and [int(r_) for r_ in q["refusees"]] == [34, 305, 340],
     "q3 : 2 742 = 9 × 304 + 6 ; refusées = zéro oublié (34), un de trop (305), zéro mal placé (340)")
P3 = FM.POTENCES["q3_corrige"]
L3 = [int(t_) for t_, _ in P3["lignes"]]
V.ok(P3["diviseur"] * P3["quotient"] + P3["reste"] == P3["dividende"] == 2742 and P3["reste"] < P3["diviseur"]
     and L3 == [27, 9 * 3, 10 * (27 - 27) * 10 + 42, 9 * 4, 42 - 36] and 4 < 9,
     "q3 : potence relue (27 − 27 = 0 ; on abaisse 4 : 4 < 9, zéro au quotient ; on abaisse 2 : 42 − 36 = 6)")

q = Q["q4"]
V.vf(q, len(str(3744 // 8)) == 3)
V.ok(8 * 100 <= 3744 < 8 * 1000 and 3744 == 8 * 468 and 3 < 8, "q4 : 800 ≤ 3 744 < 8 000 ; 3 744 ÷ 8 = 468 ; on commence par 37 centaines (3 < 8)")

q = Q["q5"]
lus = []
for c_ in q["choix"]:
    m_ = CTL.fullmatch(c_)
    lus.append(tuple(int(norm(x_)) for x_ in m_.groups()) if m_ else None)
V.ok(lus == [tuple(t_) for t_ in FM.Q5], "q5 : les cinq divisions de la figure sont celles de l'énoncé")
V.cle(q, [d_ * q_ + r_ == a_ and r_ < d_ for a_, d_, q_, r_ in lus])
V.ok(2105 // 5 == 421 and 6 * 120 + 10 == 730 and divmod(730, 6) == (121, 4), "q5 : pièges = zéro oublié (421, pas 41) et reste 10 > 6 (121 reste 4)")
T5 = FM.TABLEAUX["q5_corrige"]
V.ok([l_[2] == "oui" for l_ in T5[1:]] == [d_ * q_ + r_ == a_ and r_ < d_ for a_, d_, q_, r_ in lus]
     and all(relation(f_) for l_ in T5[1:] for f_ in formules(l_[1]) if relation(f_) is not None),
     "q5 : tableau de contrôle relu (calculs justes, verdicts recalculés)")

# ================================================================ quiz 2
V.titre("Quiz 2 : partage exact et sens du reste")
q = Q["r1"]
V.vf(q, Fr(29, 4) == Fr("7.1"))
V.ok(partage_ok("r1_corrige", 29) == Fr(29, 4) == Fr("7.25"), "r1 : partage rang par rang relu (7 reste 1 ; 10 dixièmes : 2 reste 2 ; 20 centièmes : 5) = 7,25")

q = Q["r2"]
n2, d2 = FM.R2
q2_, r2_ = divmod(n2, d2)
D2 = [entier(d_) for d_ in q["droite"]]
vals = [q2_, q2_ + 1, r2_, d2 - r2_]
app = [[v_ == d_ for d_ in D2] for v_ in vals]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "r2 : 58 = 6 × 9 + 4 ; réponses recalculées (9, 10, 4, 2), appariement unique")
V.ok(FM.BOITES["r2_corrige"] == {"pleines": q2_, "derniere": r2_, "hors": 0, "par": d2}, "r2 : 9 boîtes pleines, une dixième avec 4 crayons et 2 places vides")

q = Q["r3"]
et = q["etapes"]
V.ok(all(relation(f_) for e_ in et for f_ in formules(e_) if relation(f_) is not None)
     and [nombres(e_)[:2] for e_ in et] == [[34, 8], [2, 20], [20, 8], [4, 40], [40, 8]],
     "r3 : chaque étape reprend le reste ou l'échange de la précédente (34, 2 → 20, 20, 4 → 40, 40) ; calculs justes")
V.ok(partage_ok("r3_corrige", 34) == Fr(34, 8) == Fr("4.25"), "r3 : partage relu sur la figure : 4,25 kg par sac")

q = Q["r4"]
V.vf(q, Fr(71, 4) == Fr("17.75"))
V.ok(FM.BARRES["r4_corrige"] == (71, 4, Fr("17.75")) and divmod(71, 4) == (17, 3), "r4 : barre de 71 € en 4 parts de 17,75 € ; 71 = 4 × 17 + 3")

q = Q["r5"]
n5, d5 = FM.R5
V.saisies(q, sp.Integer(-(-n5 // d5)))
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [n5 // d5, n5 % d5, n5 // d5 + Fr(n5 % d5, 10)],
     "r5 : refusées = tables complètes (23), reste (7), reste écrit après la virgule (23,7)")
V.ok(FM.CHAINES["r5_corrige"] == (214, 9, 23, 7, 24), "r5 : chaîne 9 × 23 = 207, reste 7, donc 23 + 1 = 24 tables")

# ================================================================ données
V.titre("Données")
DON = [r"$44$ œufs", r"$50 = 7 \times 6 + 8$", r"$2\,742$", r"$3\,744 \div 8$", r"$1\,563 \div 7$", r"$4\,851 \div 9$", r"$29 = 4 \times 7 + 1$",
       r"$58$ crayons", r"$34\ \text{kg}$ de farine", r"$71\ \text{€}$", r"$214$ invités"]
DEJA = [r"$37$ jetons", r"$1\,258$", r"$816\div4$", r"$23\div4=5{,}75$", r"$45$ élèves", r"$1\,350$ bouteilles", r"$47$ m", r"$75$ €",
        r"$3\,618$", r"$12\,345$"]
controle_donnees(DON, DEJA, "37 jetons, 1 258, 816 ÷ 4, 23 ÷ 4 = 5,75, 45 élèves, 1 350 bouteilles, 47 m, 75 €, 3 618, 12 345")
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.ok(not [n_ for n_ in FIG if n_.endswith("_enonce")], "pas de figure d'énoncé : les données sont toutes dans le texte")
V.fin()
