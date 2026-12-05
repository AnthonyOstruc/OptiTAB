# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer avec les nombres décimaux » (CM2, notion 299).

Chaque calcul est refait en fractions exactes ; chaque tableau de rangs est relu chiffre par chiffre (retenues,
échanges qui gardent la même quantité, chiffres qui changent de rang), chaque partage refait jusqu'au reste nul ; les
pièges et les réponses refusées sont expliqués par l'erreur qu'ils représentent ; appariement et ordre uniques ;
décimaux et données absents du cours, des exercices et de la fiche ; jamais « brevet ».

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
OP = FM.OPS
DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"


def D(t_):
    return Fr(norm(t_).replace("{,}", ".").replace(",", "."))


def val_ligne(chiffres, nb_ent):
    """Ligne de rangs (chiffres, '' = vide, '14' après un échange) ; nb_ent colonnes avant la virgule."""
    return sum(int(c_) * Fr(10) ** (nb_ent - 1 - j_) for j_, c_ in enumerate(chiffres) if c_)


def lignes_op(nom):
    rangs, L, ne = OP[nom]
    return [val_ligne(c_, ne) for _, c_ in L], [c_ for _, c_ in L], ne


def partage_ok(nom, ent, decs):
    """Partage rang par rang : chaque ligne = diviseur × chiffre + reste ; on échange le reste (× 10) et on ajoute le
    chiffre suivant du dividende (0 au-delà)."""
    d_, L = FM.PARTAGES[nom]
    a_, total = ent, Fr(0)
    for k_, (_, a2, q2, r2) in enumerate(L):
        if a2 != a_ or d_ * q2 + r2 != a2 or not 0 <= r2 < d_:
            return None
        total += Fr(q2, 10 ** k_)
        a_ = 10 * r2 + (decs[k_] if k_ < len(decs) else 0)
    return total if L[-1][3] == 0 else None


# ================================================================ quiz 1
V.titre("Quiz 1 : poser les opérations")
q = Q["s1"]
V.cle(q, [valeur(c_) == D("23,6") + D("9,48") for c_ in q["choix"]])
V.ok([valeur(c_) for c_ in q["choix"][1:]] == [D("2,36") + D("9,48"), D("33,08") - 1, D("33,8")],
     "s1 : pièges = nombres collés à droite (2,36 + 9,48), retenue des unités oubliée (32,08), zéro des dixièmes perdu (33,8)")
v1, c1, _ = lignes_op("s1_corrige")
V.ok(v1[1:] == [D("23,6"), D("9,48"), D("33,08")] and c1[0] == ["1", "1", "", ""],
     "s1 : tableau relu (23,60 + 9,48 = 33,08) ; retenues aux unités (6 + 4 = 10) et aux dizaines (3 + 9 + 1 = 13)")

q = Q["s2"]
V.vf(q, 15 - D("6,37") == D("9,37"))
v2, c2, _ = lignes_op("s2_corrige")
V.ok(v2 == [15, 15, D("6,37"), D("8,63")] and all(int(e_) - int(b_ or 0) == int(r_ or 0) for e_, b_, r_ in zip(c2[1], c2[2], c2[3])),
     "s2 : échanges qui gardent 15, retrait possible dans chaque rang, reste 8,63")
V.ok(15 - 6 == 9 and D("8,63") + D("6,37") == 15, "s2 : le piège 9,37 retire seulement les unités ; contrôle 8,63 + 6,37 = 15")

q = Q["s3"]
V.saisies(q, sp.Rational(171, 10), tol=1e-9)
V.ok([D(r_) for r_ in q["refusees"]] == [285 * 6, D("2,85") + 6, 2 * 6 + D("0,85")],
     "s3 : refusées = centimes non reconvertis (1 710), addition (8,85), euros seuls multipliés (12,85)")
V.ok(FM.CHAINES["s3_corrige"] == (285, 6, 1710) and Fr(1710, 100) == 6 * D("2,85"), "s3 : chaîne 285 centimes × 6 = 1 710 centimes = 17,10 €")

q = Q["s4"]
V.vf(q, D("27,3") / 6 == D("4,55"))
V.ok(partage_ok("s4_corrige", 27, [3]) == D("4,55"), "s4 : partage relu (27 = 6 × 4 + 3 ; 33 dixièmes = 6 × 5 + 3 ; 30 centièmes = 6 × 5)")

q = Q["s5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = FM.TABLEAUX["s5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"] and all(relation(formules(l_[1])[0]) for l_ in T5[1:])
     and [ok_ for _, _, ok_ in FM.S5] == [bool(relation(c_.strip("$"))) for c_ in q["choix"]],
     "s5 : tableau relu (contrôles par l'opération inverse tous justes ; vert = juste, orange = faux, recalculés)")

# ================================================================ quiz 2
V.titre("Quiz 2 : rangs, calcul de tête et vérification")
q = Q["t1"]
V.vf(q, D("0,38") * 100 == D("0,3800"))
v6, _, _ = lignes_op("t1_corrige")
V.ok(v6 == [D("0,38"), 38] and D("0,3800") == D("0,38"), "t1 : 0,38 × 100 = 38 relu dans le tableau ; 0,3800 = 0,38")

q = Q["t2"]
G2 = [valeur(g_) for g_ in q["gauche"]]
D2 = [valeur(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D2] for g_ in G2]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "t2 : résultats recalculés, appariement unique")
v7, _, _ = lignes_op("t2_corrige")
V.ok(v7 == [D("6,05") * k_ for k_ in (1, 10, 100, 1000, Fr(1, 10))], "t2 : tableau relu (6,05 ; × 10 ; × 100 ; × 1 000 ; ÷ 10)")
V.ok(D("65") != D("6,05") * 10, "t2 : le piège 65 (zéro oublié) n'est pas 6,05 × 10")

q = Q["t3"]
v3 = [Fr(36, 8), Fr(15, 2), D("1,6") * 5, D("6,6") + D("1,7"), 2 * D("4,45")]
V.ok([formules(e_)[0].rstrip(".") for e_ in q["etapes"]] == [r"36 \div 8", "15", r"1{,}6 \times 5", r"6{,}6 + 1{,}7", r"4{,}45"],
     "t3 : étapes relues (36 ÷ 8, moitié de 15, 1,6 × 5, 6,6 + 1,7, double de 4,45)")
V.ok(all(a_ < b_ for a_, b_ in zip(v3, v3[1:])), "t3 : valeurs 4,5 < 7,5 < 8 < 8,3 < 8,9 : ordre croissant strict, donc unique")
T3 = FM.TABLEAUX["t3_corrige"]
V.ok([valeur(formules(l_[1])[0].split("=")[-1].split(BS + "to")[-1]) for l_ in T3[1:]] == [v3[0], v3[1], v3[2], 83, v3[4]]
     and Fr(83, 10) == v3[3], "t3 : tableau de tête relu (4,5 ; 7,5 ; 8 ; 83 dixièmes ; 8,9)")

q = Q["t4"]
V.vf(q, D("7,6") * 5 == 38)
V.ok(FM.CHAINES["t4_corrige"] == ("7,6", 10, 76, 2, 38) and D("7,6") * 10 == 76 and Fr(76, 2) == 38, "t4 : chaîne 7,6 → × 10 → 76 → moitié → 38")

q = Q["t5"]
V.saisies(q, sp.Rational(2565, 100), tol=1e-9)
V.ok([D(r_) for r_ in q["refusees"]] == [D("3,95") + D("6,9"), 3 * D("3,95") + D("6,9"), 2565],
     "t5 : refusées = un seul article de chaque (10,85), trousses non doublées (18,75), centimes (2 565)")
V.ok(abs(3 * D("3,95") + 2 * D("6,9") - (3 * 4 + 2 * 7)) < 1, "t5 : estimation 26 proche du total exact 25,65")

# ================================================================ données
V.titre("Données")
DON = [r"$23{,}6 + 9{,}48$", r"$15 - 6{,}37$", r"$2{,}85$", r"$27{,}3 \div 6$", r"$0{,}56 \div 8$", r"$11{,}2 \div 7$", r"$0{,}38 \times 100$",
       r"$6{,}05$", r"$1{,}6 \times 5$", r"$7{,}6 \times 5$", r"$3{,}95$"]
DEJA = [r"$14{,}68+5{,}7$", r"$3{,}48$", r"$18{,}6\div4$", r"$64{,}8$", r"$3{,}04\times100$", r"$140\div4$", r"$12{,}6$", r"gourdes"]
controle_donnees(DON, DEJA, "14,68 + 5,7, 3,48, 18,6 ÷ 4, 64,8, 3,04 × 100, 140 ÷ 4, 12,6, gourdes")
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.ok(not [n_ for n_ in FIG if n_.endswith("_enonce")], "pas de figure d'énoncé : les données sont toutes dans le texte")
V.fin()
