# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mesurer des contenances » (CE2, notion 359).

chaque lecture de graduation refaite (pas, intervalles, quantité) ; volumes du transvasement recalculés ; chaque échange et chaque calcul refaits en centilitres ; 
 pièges recalculés : nombre de verres sans leur taille, intervalle compté pour 1 cL, quantité prise pour la contenance, unités non échangées.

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
# ---------------------------------------------------------------- outils propres au quiz 359
scan_relations(20)
GR = FM.GRAD
FACT = {"L": 100, "dL": 10, "cL": 1}


def cl(t_):
    r"""Contenances d'un texte, en centilitres : « $3$ L et $40$ cL » -> [340] ; « $7$ dL » -> [70] ; « $3\,040$ cL » -> [3040]."""
    t_ = re.sub(r"(\d)\\,(\d)", r"\1\2", t_)
    t_ = re.sub(r"\$(\d+)\$ (L|dL|cL)\b", r"\1 \2", t_)
    out, suite = [], False
    for m_ in re.finditer(r"(\d+) (L|dL|cL)\b( et (?=\d))?", t_):
        v_ = int(m_.group(1)) * FACT[m_.group(2)]
        if suite:
            out[-1] += v_
        else:
            out.append(v_)
        suite = bool(m_.group(3))
    return out


def lu(r_):
    """Quantité lue sur un récipient gradué : nombre d'intervalles sous la surface × pas."""
    return r_["niveau"] * r_["pas"]


V.ok(cl(r"$3$ L et $40$ cL, puis $7$ dL, puis $3\,040$ cL, puis $4$ L") == [340, 70, 3040, 400], "lecteur de contenances : « 3 L et 40 cL » = 340 cL")
V.ok(all(r_["ecrits"] == {i: i * r_["pas"] for i in range(0, r_["n"] + 1, r_["chaque"])} and 0 < r_["niveau"] <= r_["n"]
         for l_ in GR.values() for r_ in l_),
     f"les {sum(map(len, GR.values()))} récipients gradués : nombres écrits réguliers (rang du trait × pas), eau arrêtée sur un trait")
V.ok(all(GR[n_.replace("enonce", "corrige")] == GR[n_] for n_ in GR if n_.endswith("_enonce")), "chaque récipient gradué du corrigé est celui de l'énoncé")

# ================================================================ quiz 1
V.titre("Quiz 1 : comparer et lire")
q = Q["i1"]
T1 = FM.TRANSV["i1_enonce"]
vc, vs_plein, vs_eau = FM.v_carafe(), FM.v_saladier(FM.SAL["h"]), FM.v_saladier(T1["ye"])
V.cle(q, [c_ == "Le saladier" for c_ in q["choix"]])
V.ok(abs(vs_eau - vc) < 1e-6 and vs_plein > vc and T1["ye"] < FM.SAL["h"] and FM.CAR["H"] > FM.SAL["h"] and FM.TRANSV["i1_corrige"] == T1,
     f"i1 : l'eau de la carafe ({vc:.3f}) monte à {T1['ye']:.2f} dans le saladier (bord à {FM.SAL['h']}), volumes de révolution recalculés ; "
     f"saladier plein : {vs_plein:.3f} > carafe ; piège : la carafe est plus haute")

q = Q["i2"]
S2 = GR["i2_enonce"][0]
V.vf(q, lu(S2) == nombres(q["enonce"])[0])
V.ok(S2["pas"] == 1 and S2["niveau"] not in S2["ecrits"], f"i2 : un intervalle = {S2['pas']} L ; l'eau au trait {S2['niveau']}, entre deux nombres écrits : {lu(S2)} L")

q = Q["i3"]
R3 = {r_["lettre"]: lu(r_) for r_ in GR["i3_enonce"]}
app = [[R3[g_[-1]] == cl(d_)[0] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"i3 : lectures {R3} cL ; appariement unique")
niv3 = [r_["niveau"] for r_ in GR["i3_enonce"]]
V.ok(len({r_["pas"] for r_ in GR["i3_enonce"]}) == 4 and niv3.count(3) == 3 and all(r_["niveau"] not in r_["ecrits"] for r_ in GR["i3_enonce"])
     and [r_["lettre"] for r_ in GR["i3_enonce"]] == ["K", "L", "M", "N"],
     "i3 : quatre pas différents ; K, L et M à la même hauteur d'eau ; chaque niveau tombe entre deux nombres écrits ; lettres K à N")
lect3 = [t_ for t_ in textes(FIG["i3_corrige"]) if t_.endswith("cL") and t_ != "cL"]
V.ok([cl(t_)[0] for t_ in lect3] == [R3[l_] for l_ in "KLMN"], f"i3 : lectures écrites sous les récipients du corrigé {lect3}")

q = Q["i4"]
(n1, v1), (n2, v2) = [(int(a_), int(b_)) for a_, b_ in re.findall(r"\$(\d+)\$ verres de \$(\d+)\$ cL", q["enonce"])]
V.vf(q, n1 * v1 > n2 * v2)
B4 = FM.BANDES["i4_corrige"]
V.ok(n1 > n2 and [b_[0] for b_ in B4] == [n1, n2] and abs(B4[0][2] / B4[1][2] - n1 * v1 / (n2 * v2)) < .01,
     f"i4 : {n1} × {v1} = {n1 * v1} cL < {n2} × {v2} = {n2 * v2} cL ; piège : {n1} > {n2} verres ; barres à l'échelle")

q = Q["i5"]
R5 = GR["i5_enonce"][0]
cap5, eau5 = nombres(q["enonce"])[0], lu(R5)


def juste5(c_):
    v_ = cl(c_)[0]
    if "contenance" in c_:
        return v_ == cap5
    if "encore" in c_:
        return v_ == cap5 - eau5
    return v_ == eau5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
dessous = max(i_ for i_ in R5["ecrits"] if i_ <= R5["niveau"])
piege1 = R5["ecrits"][dessous] + (R5["niveau"] - dessous)
V.ok(R5["ecrits"][R5["n"]] == cap5 and R5["niveau"] not in R5["ecrits"] and {piege1, R5["niveau"]} <= {cl(c_)[0] for c_ in q["choix"]},
     f"i5 : dernier trait = {cap5} cL ; eau : {eau5} cL ; place : {cap5 - eau5} cL ; pièges : intervalles comptés pour 1 cL ({piege1}, {R5['niveau']})")

# ================================================================ quiz 2
V.titre("Quiz 2 : unités et calculs")
q = Q["j1"]
a1, b1 = cl(q["enonce"])
V.vf(q, a1 == b1)
V.ok(FM.BANDES["j1_corrige"][0][0] == a1 // 100 == 4, f"j1 : 4 L = 4 × 100 cL = {a1} cL ; quatre parts de 100 cL dans le corrigé")

q = Q["j2"]
v2 = cl(q["enonce"])[0]
V.cle(q, [cl(c_)[0] == v2 for c_ in q["choix"]])
l2, c2 = [int(x_) for x_ in re.findall(r"\$(\d+)\$ L et \$(\d+)\$ cL", q["enonce"])[0]]
pieges2 = {l2 + c2, l2 * 10 + c2}
V.ok(pieges2 <= {cl(c_)[0] for c_ in q["choix"]} and sum(FM.BARRES["j2_corrige"]) == v2 == 100 * l2 + c2,
     f"j2 : {l2} L et {c2} cL = {v2} cL ; pièges : {sorted(pieges2)} (sans échange, 10 cL par litre) ; barre du corrigé = {v2}")

q = Q["j3"]
v3 = [cl(e_)[0] for e_ in q["etapes"]]
T3 = FM.TABLEAUX["j3_corrige"][1:]
brut3 = [nombres(e_)[0] for e_ in q["etapes"]]
V.ok(v3 == sorted(v3) and len(set(v3)) == 4 and [cl(l_[2])[0] for l_ in T3] == v3 and [cl(l_[1])[0] for l_ in T3] == v3 and brut3 != sorted(brut3),
     f"j3 : {v3} cL, rangés ; piège : les nombres seuls {brut3} ne sont pas dans cet ordre ; tableau du corrigé relu")

q = Q["j4"]
a4, b4 = cl(q["enonce"])
V.vf(q, a4 < b4)
V.ok(FM.BARRES["j4_corrige"] == [a4, b4] and FM.BANDES["j4_corrige"][0][0] == a4 // 10,
     f"j4 : {a4} cL > {b4} cL ; piège : 7 < 65 sans échanger ; barre de {a4 // 10} cases de 10 cL")

q = Q["j5"]
tot5, tasse5 = cl(q["enonce"])
n5 = int(re.search(r"\$(\d+)\$ tasses", q["enonce"]).group(1))
V.saisies(q, sp.Integer(tot5 - n5 * tasse5))
V.ok([int(r_) for r_ in q["refusees"]] == [tot5 - n5 * tasse5 // 10, tot5 + n5 * tasse5]
     and FM.BARRES["j5_enonce"] == [tasse5] * n5 + [tot5 - n5 * tasse5] == FM.BARRES["j5_corrige"],
     f"j5 : {tot5} - {n5} × {tasse5} = {tot5 - n5 * tasse5} cL ; refusées : décilitres non échangés ({tot5 - n5 * tasse5 // 10}), addition ({tot5 + n5 * tasse5})")

# ================================================================ données
V.titre("Données")
DON = [r"toute son eau dans le saladier vide", r"$6$ verres de $15$ cL", r"$4$ verres de $30$ cL", r"Il contient $5$ L d'eau",
       r"Plein jusqu'au dernier trait", r"$4$ L font $400$ cL", r"$3$ L et $40$ cL", r"Un bol de $27$ cL", r"Une gourde de $7$ dL",
       r"une cruche de $65$ cL", r"$4$ tasses de $3$ dL", r"Un bidon contient $2$ L d'eau"]
DEJA = ["200 − 60 = 140", "6 × 50 = 300", "20 + 20 + 20 + 20 + 20 = 100", "2 L font 200 cL", "5 dL font 50 cL", "520 cL", "780 cL",
        "125 cL", "verres étalons de 25 cL", "repère 80"]
controle_donnees(DON, DEJA, "10 contenances des sources : 200 − 60 = 140, 6 × 50 = 300, 2 L font 200 cL, 520 cL…")
controle_nombres()
interdits_enonces({"i1_enonce": ["place libre", "plus grande", "contenance"], "i2_enonce": ["5"], "i3_enonce": ["15", "50"],
                   "i5_enonce": ["70", "30"], "j5_enonce": ["80", "120"]})

# ================================================================ figures
fin_figures()
V.fin()
