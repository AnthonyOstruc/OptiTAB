# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Poser les calculs en euros » (CE2, notion 361).

chaque opération posée refaite colonne par colonne et en centimes, retenues et échanges recalculés ; chaque montant relu ; 
 pièges recalculés : zéro des centimes oublié, centimes pris pour des euros, retenue oubliée à la virgule, chiffres soustraits à l'envers, vérification qui ne redonne pas le départ.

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
# ---------------------------------------------------------------- outils propres au quiz 361
scan_relations(20)
PO = FM.POSES
retenues_add, echanges_sub = FM.retenues_add, FM.echanges_sub


def cents(t_):
    r"""Montants d'un texte, en centimes : « $14{,}20$ € » -> 1420 ; « $0{,}6$ € » -> 60 ; « $3$ € » -> 300 ; « $45$ c » -> 45."""
    t_ = re.sub(r"(\d)\\,(\d)", r"\1\2", t_).replace("$", "")
    return [int(m_.group(1)) * (100 if m_.group(3) == "€" else 1) + (int(m_.group(2).ljust(2, "0")) if m_.group(2) else 0)
            for m_ in re.finditer(r"(\d+)(?:\{,\}(\d{1,2}))? (€|c)(?![\w'])", t_)]


def colonnes(termes, signe):
    """Opération refaite colonne par colonne, de droite à gauche (retenues ou échanges), sans passer par les centimes entiers."""
    if signe == "+":
        out, ret, r_ = 0, 0, 0
        while r_ < 6:
            t_ = sum(v_ // 10 ** r_ % 10 for v_ in termes) + ret
            out += t_ % 10 * 10 ** r_
            ret = t_ // 10
            r_ += 1
        return out
    a_, b_ = termes
    ch = [a_ // 10 ** r_ % 10 for r_ in range(6)]
    out = 0
    for r_ in range(6):
        if ch[r_] < b_ // 10 ** r_ % 10:
            k_ = r_ + 1
            while ch[k_] == 0:
                k_ += 1
            ch[k_] -= 1
            for j_ in range(k_ - 1, r_, -1):
                ch[j_] += 9
            ch[r_] += 10
        out += (ch[r_] - b_ // 10 ** r_ % 10) * 10 ** r_
    return out


V.ok(cents(r"$14{,}20$ € $+$ $3$ €, $0{,}6$ €, $45$ c, $1\,840$ c") == [1420, 300, 60, 45, 1840] and colonnes([875, 250], "+") == 1125
     and colonnes([3000, 745], "-") == 2255, "lecteur de montants et calcul en colonnes (retenues, échanges à travers les zéros)")
corr = [p_ for n_, l_ in PO.items() if n_.endswith("_corrige") for p_ in l_]
V.ok(all(p_["resultat"] == colonnes(p_["termes"], p_["signe"]) == (sum(p_["termes"]) if p_["signe"] == "+" else p_["termes"][0] - p_["termes"][1])
         for p_ in corr), f"les {len(corr)} opérations posées des corrigés : résultat refait en colonnes = calcul en centimes")
V.ok(all(p_["retenues"] == retenues_add(p_["termes"]) for p_ in corr if p_["signe"] == "+")
     and all(p_["echanges"] == echanges_sub(*p_["termes"]) for p_ in corr if p_["signe"] == "-"),
     "retenues et échanges écrits en orange = ceux du calcul")

# ================================================================ quiz 1
V.titre("Quiz 1 : préparer et additionner")
q = Q["m1"]
v1 = cents(q["enonce"])[0]
V.cle(q, [cents(c_)[0] == v1 for c_ in q["choix"]])
V.ok({10 * v1, 100 * v1} <= {cents(c_)[0] for c_ in q["choix"]}, f"m1 : {v1} c = 0,06 € ; pièges : {10 * v1} c (0,60 € et 0,6 €), {100 * v1} c (6,00 €)")

q = Q["m2"]
a2, b2, b2a, b2bis = cents(q["enonce"])
V.vf(q, b2 == b2a == b2bis and "virgules" in q["enonce"])
V.ok(PO["m2_corrige"][0]["termes"] == [a2, b2] and PO["m2_corrige"][0]["resultat"] == a2 + b2, f"m2 : 3 € = 3,00 € = {b2} c ; {a2} + {b2} = {a2 + b2} c")

q = Q["m3"]
s3 = [sum(cents(g_)) for g_ in q["gauche"]]
app = [[s_ == cents(d_)[0] for d_ in q["droite"]] for s_ in s3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"m3 : totaux {s3} c ; appariement unique")
ret3 = [retenues_add(cents(g_)) for g_ in q["gauche"]]
T3 = FM.TABLEAUX["m3_corrige"][1:]
V.ok(len({str(r_) for r_ in ret3}) == 4 and [relation(formules(l_[1])[0]) for l_ in T3] == [True] * 4
     and [nombres(l_[1])[-1] for l_ in T3] == s3,
     f"m3 : quatre additions aux retenues différentes {ret3} ; tableau en centimes relu")

q = Q["m4"]
a4, b4, dit4 = cents(q["enonce"])
V.vf(q, a4 + b4 == dit4)
V.ok(dit4 == a4 + b4 - 100 and PO["m4_enonce"][0]["resultat"] == dit4 and PO["m4_corrige"][0]["termes"] == [a4, b4] and 2 in retenues_add([a4, b4]),
     f"m4 : {a4} + {b4} = {a4 + b4} c ; Léa : {dit4} c, la retenue d'un euro oubliée")

q = Q["m5"]
m5 = cents(q["enonce"])
tot5 = sum(m5)


def juste5(c_):
    v_ = cents(c_)
    return v_[0] == v_[1] if len(v_) == 2 else v_[0] == tot5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(m5[0] + m5[1] + 100 * m5[2] in [cents(c_)[0] for c_ in q["choix"]] and PO["m5_corrige"][0]["termes"] == m5,
     f"m5 : {' + '.join(map(str, m5))} = {tot5} c ; piège : 45 c pris pour 45 € ({m5[0] + m5[1] + 100 * m5[2]} c)")

# ================================================================ quiz 2
V.titre("Quiz 2 : soustraire et vérifier")
q = Q["n1"]
a1, b1, r1 = cents(q["enonce"])
V.vf(q, a1 - b1 == r1)
V.ok(PO["n1_corrige"][0]["echanges"] == {} and PO["n1_corrige"][0]["termes"] == [a1, b1], f"n1 : {a1} - {b1} = {a1 - b1} c, sans échange")

q = Q["n2"]
a2, b2 = cents(q["enonce"])
V.cle(q, [cents(c_)[0] == a2 - b2 for c_ in q["choix"]])
inv2 = sum(abs(a2 // 10 ** r_ % 10 - b2 // 10 ** r_ % 10) * 10 ** r_ for r_ in range(4))
V.ok({inv2, a2 + b2} <= {cents(c_)[0] for c_ in q["choix"]} and PO["n2_corrige"][0]["echanges"] == {0: 10, 1: 4},
     f"n2 : {a2} - {b2} = {a2 - b2} c ; pièges : chiffres retirés à l'envers ({inv2}), addition ({a2 + b2}) ; un échange")

q = Q["n3"]
e3 = q["etapes"]
a3, b3 = cents(e3[0])
n3m = nombres(e3[1])
V.ok(n3m[0] * 100 + n3m[1] * 10 + n3m[2] == a3 and cents(e3[3])[-1] == a3 - b3 and cents(e3[2])[0] == (a3 - b3) % 100
     and PO["n3_corrige"][0]["echanges"] == {0: 10, 1: 9, 2: 9, 3: 2} and nombres(e3[3])[:3] == [29, b3 // 100, (a3 - b3) // 100],
     f"n3 : 29 € + 9 dizaines de c + 10 c = {a3} c ; {a3} - {b3} = {a3 - b3} c ; étapes : poser, échanger, centimes, euros")

q = Q["n4"]
a4, b4, dit4, d4, b4bis, dep4 = cents(q["enonce"])
V.vf(q, d4 + b4bis == dep4)
V.ok(d4 == dit4 and b4bis == b4 and dep4 == a4 and a4 - b4 == 730 and PO["n4_enonce"][0]["resultat"] == dit4
     and PO["n4_corrige"][0]["resultat"] == dit4 + b4 == a4 + 100,
     f"n4 : {dit4} + {b4} = {dit4 + b4} c ≠ {a4} c ; bon résultat {a4 - b4} c")

q = Q["n5"]
tot5, l5, f5 = cents(q["enonce"])
V.saisies(q, sp.Rational(tot5 - l5 - f5, 100))
V.ok([cents("$" + r_.replace(",", "{,}") + "$ €")[0] for r_ in q["refusees"]] == [l5 + f5, tot5 + l5 + f5] and PO["n5_corrige"][0]["termes"] == [tot5, l5 + f5],
     f"n5 : {tot5} - ({l5} + {f5}) = {tot5 - l5 - f5} c ; refusées : les achats ({l5 + f5}), tout additionné ({tot5 + l5 + f5})")
V.ok(cents(" ".join(textes(FIG["n5_enonce"]))) == [tot5, l5, f5], "n5 : la tirelire et les étiquettes du schéma portent les montants de l'énoncé")

# ================================================================ données
V.titre("Données")
DON = [r"comment écrire $6$ c", r"Léa a posé", r"Malo a posé", r"Sami a $18{,}40$ €", r"On veut calculer $23$ €"]
DEJA = ["12,75 €", "18,65 €", "635 + 365 = 1 000", "15,50 €", "4,56 €", "74,36 €", "18,75 €", "23,45 €", "37 c", "6,80 €"]
controle_donnees(DON, DEJA, "10 montants des sources : 12,75 €, 18,65 €, 635 + 365 = 1 000, 23,45 €, 37 c…")
dec_q = sorted({m_.replace("{,}", ",") for m_ in re.findall(r"\d+\{,\}\d+", enonces)})
src_n = re.sub(r"(?<=\d)[\s  ](?=\d{3})", "", tout)
V.ok(not [d_ for d_ in dec_q if re.search(r"(?<![\d,])" + re.escape(d_) + r"(?!\d)", src_n)],
     f"les {len(dec_q)} montants à virgule des énoncés sont absents des sources {dec_q}")
controle_nombres()
interdits_enonces({"m4_enonce": ["11"], "n4_enonce": ["13"], "n5_enonce": ["915", "925"]})

# ================================================================ figures
fin_figures()
V.fin()
