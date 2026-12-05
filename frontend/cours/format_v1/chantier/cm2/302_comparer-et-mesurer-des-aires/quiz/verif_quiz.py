# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer et mesurer des aires » (CM2, notion 302).

Chaque égalité est recalculée avec ses unités (longueurs et aires converties avant le calcul) ; aires des
figures recalculées par leurs sommets ; carreaux entiers et demi-carreaux recomptés ; encadrement du disque
recalculé ; appariement unique ; étapes d'ordre justes ; pièges expliqués ; données absentes des sources.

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

# ---------------------------------------------------------------- égalités avec unités (longueurs et aires) : chaque mesure est convertie
UNITES = {"mm": Fr(1, 1000), "cm": Fr(1, 100), "dm": Fr(1, 10), "m": Fr(1), "dam": Fr(10), "hm": Fr(100), "km": Fr(1000)}
UNITES.update({u_ + "²": f_ ** 2 for u_, f_ in list(UNITES.items())})
FAMILLE = {u_: ("aire" if u_.endswith("²") else "longueur") for u_ in UNITES}
U_RE = re.compile(r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)\\ \\text\{([^{}]*)\}(\^2)?")
_relation_sans_unite = relation


def cle_unite(m_):
    return m_[2] + ("²" if m_[3] else "")


def relation(e_):
    """Si une formule mélange plusieurs unités (d'une même grandeur), chaque mesure est convertie avant le calcul."""
    us = {cle_unite(m_) for m_ in U_RE.finditer(e_)}
    if len(us) > 1:
        if not us <= set(UNITES) or len({FAMILLE[u_] for u_ in us}) > 1:
            return False
        e_ = U_RE.sub(lambda m_: r"(%s \times \frac{%d}{%d})" % (m_[1], UNITES[cle_unite(m_)].numerator, UNITES[cle_unite(m_)].denominator), e_)
    return _relation_sans_unite(e_)


def mesure(t_):
    r"""« $5\ \text{dm}^2$ » -> valeur dans l'unité de base (m ou m²)."""
    m_ = U_RE.fullmatch(t_.strip().strip("$"))
    return valeur("$" + m_[1] + "$") * UNITES[cle_unite(m_)]


def aire_poly(P):
    return abs(sum(Fr(P[i][0]) * P[(i + 1) % len(P)][1] - Fr(P[(i + 1) % len(P)][0]) * P[i][1] for i in range(len(P)))) / 2


scan_relations(25)
V.ok(relation(r"2{,}3\ \text{dm}^2 = 230\ \text{cm}^2") and not relation(r"2{,}3\ \text{dm}^2 = 23\ \text{cm}^2") and relation(r"1{,}3\ \text{m} = 130\ \text{cm}"),
     "contrôle du contrôle : les égalités entre unités d'aire sont converties (2,3 dm² = 230 cm² juste, = 23 cm² faux)")

# ================================================================ quiz 1
V.titre("Quiz 1 : comparer et compter")
q = Q["c1"]
V.cle(q, [True, False, False, False])
V.ok("aire" in q["choix"][0].lower() and "périmètre" in q["choix"][1], "c1 : la moquette couvre une surface (aire) ; le périmètre ne mesure que le bord")

q = Q["c2"]
F2 = FM.FORMES["c2_corrige"]
a_carre, a_grand = aire_poly(F2["carre"]), aire_poly(F2["grand"])
V.vf(q, a_grand > a_carre)
V.ok(a_carre == a_grand == 9 and sum(aire_poly(p_) for p_ in F2["morceaux"]) == a_carre and sum(aire_poly(p_) for p_ in F2["morceaux_grand"]) == a_grand
     and FM.FORMES["c2_enonce"] == F2, "c2 : carré 3 × 3 = 9 carreaux, grand triangle (base 6, hauteur 3) = 9 carreaux, mêmes deux morceaux")
V.ok(all(aire_poly(t_) == Fr(9, 2) for t_ in F2["morceaux"] + F2["morceaux_grand"]), "c2 : chaque morceau est un demi-carré de 4,5 carreaux")

q = Q["c3"]
F3 = FM.FORMES["c3_corrige"]
P3 = F3["sommets"]
V.saisies(q, sp.Integer(int(aire_poly(P3))))
V.ok(len(F3["entiers"]) == 10 and len(F3["demis"]) == 4 and all(aire_poly(t_) == Fr(1, 2) for t_ in F3["demis"])
     and len(F3["entiers"]) + Fr(len(F3["demis"]), 2) == aire_poly(P3) == 12 and len(set(F3["entiers"])) == 10,
     "c3 : 10 carreaux entiers + 4 demis = 12 cm², égal à l'aire de la maison calculée par ses sommets")
V.ok([int(r_) for r_ in q["refusees"]] == [10 + 4, 10] and FM.FORMES["c3_enonce"] == F3, "c3 : refusées = demis comptés entiers (14), demis oubliés (10)")

q = Q["c4"]
F4 = FM.FORMES["c4_corrige"]
V.vf(q, len(F4["carreaux"]) * F4["petits"] == 28)
V.ok(len(set(F4["carreaux"])) == 7 == nombres(q["enonce"])[0] and F4["petits"] == 4 and textes(FIG["c4_corrige"]) != [],
     "c4 : 7 carreaux dessinés, chacun partagé en 4 petits carrés de 1 cm²")

q = Q["c5"]
F5 = FM.FORMES["c5_corrige"]
r5 = F5["rayon"]
inn, cov = F5["interieurs"], F5["recouvrement"]
aire5 = math.pi * r5 ** 2
V.ok(len(inn) == 12 and len(cov) == 32 and set(inn) <= set(cov) and nombres(q["enonce"])[1:3] == [12, 32],
     "c5 : 12 carreaux entièrement intérieurs et 32 carreaux qui touchent le disque, recomptés sur la figure")
V.ok(all(max(math.hypot(x_, y_) for x_ in (i, i + 1) for y_ in (j, j + 1)) < r5 for i, j in inn)
     and all(math.hypot(min(max(0, i), i + 1), min(max(0, j), j + 1)) < r5 for i, j in cov)
     and len(FM.carreaux_disque(r5 - .15)[0]) == 12 and len(FM.carreaux_disque(r5 + .15)[1]) == 32,
     "c5 : comptes stables si le rayon varie de 0,15 carreau (dessin sans ambiguïté)")
V.cle(q, [aire5 > 12, aire5 < 32, abs(aire5 - 22) < 1e-9, aire5 > 32, True])
V.ok(12 < aire5 < 32 and (12 + 32) / 2 == 22, f"c5 : aire réelle {aire5:.2f} u, bien entre 12 et 32, et différente de 22")

# ================================================================ quiz 2
V.titre("Quiz 2 : unités carrées, rectangle, aire et périmètre")
q = Q["d1"]
G1 = [mesure(g_) for g_ in q["gauche"]]
D1 = [mesure(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D1] for g_ in G1]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(G1)) == 4, "d1 : conversions recalculées, appariement unique")
T1_ = FM.TABLEAUX["d1_corrige"]
lu1 = [(valeur(l_[0].split("$")[1]) * UNITES[l_[0].split()[-1]], valeur(l_[1]), valeur(l_[2].split("$")[1]) * UNITES[l_[2].split()[-1]],
        valeur(l_[2].split("$")[1])) for l_ in T1_[1:]]
V.ok([a_ for a_, _, _, _ in lu1] == G1 and all(a_ == c_ and b_ == n_ for a_, b_, c_, n_ in lu1),
     "d1 : tableau relu (chaque calcul donne le nombre écrit dans la nouvelle unité)")

q = Q["d2"]
g2, d2 = [mesure(f_) for f_ in formules(q["enonce"])[0].split("=")]
V.vf(q, g2 == d2)
V.ok(FM.FORMES["d2_corrige"] == {"carres": 2, "rangees": 3} and 2 * 100 + 3 * 10 == 230 and g2 == Fr(230, 10 ** 4),
     "d2 : figure = 2 carrés de 100 cm² et 3 rangées de 10 cm², soit 230 cm²")

q = Q["d3"]
et = q["etapes"]
V.ok([sum(1 for f_ in formules(e_) if relation(f_)) for e_ in et] == [0, 1, 1, 0, 0] and all(relation(f_) is not False for e_ in et for f_ in formules(e_)),
     "d3 : les calculs des étapes sont justes (1,3 m = 130 cm ; 130 × 70 = 9 100)")
L3, l3 = FM.FORMES["d3_corrige"]["rectangle"]
V.ok(Fr(L3, 100) == mesure(formules(q["enonce"])[0]) and Fr(l3, 100) == mesure(formules(q["enonce"])[1]) and L3 * l3 == 9100 < 100 * 100,
     "d3 : affiche 130 cm sur 70 cm, 9 100 cm² ; un peu moins qu'un carré de 1 m de côté (10 000 cm²)")

q = Q["d4"]
(L4, l4), c4 = FM.FORMES["d4_corrige"]["rectangle"], FM.FORMES["d4_corrige"]["carre"]
V.vf(q, 2 * L4 + 2 * l4 == 4 * c4 and c4 * c4 > L4 * l4)
V.ok(nombres(q["enonce"]) == [L4, l4, c4] and 2 * L4 + 2 * l4 == 24 and L4 * l4 == 20 and c4 * c4 == 36, "d4 : périmètres 24 et 24, aires 20 et 36")

q = Q["d5"]
L5, l5 = FM.FORMES["d5_corrige"]["rectangle"]
a5_ = mesure(formules(q["enonce"])[0])
V.saisies(q, sp.Integer(int(2 * (a5_ / l5) + 2 * l5)))
V.ok(L5 * l5 == a5_ == 72 and l5 == mesure(formules(q["enonce"])[1]) and [int(r_) for r_ in q["refusees"]] == [L5, a5_, L5 + l5],
     "d5 : grille de 6 rangées de 12 carrés (72 m²) ; refusées = longueur seule (12), aire (72), demi-périmètre (18)")

interdits_enonces({"c2_enonce": ["9"], "c3_enonce": ["12", "10"]})

# ================================================================ données
V.titre("Données")
DON = [r"moquette", r"étang", r"$4\ \text{cm}^2$. L'aire", r"$0{,}6\ \text{m}^2$", r"$7\,000\ \text{cm}^2$", r"$2{,}3\ \text{dm}^2$", r"affiche",
       r"$72\ \text{m}^2$", r"$10\ \text{cm}$ sur $2\ \text{cm}$"]
DEJA = [r"timbre", r"dalle", r"tapis", r"terrasse", r"$3{,}2$ dm²", r"$450$ cm²", r"Maya"]
controle_donnees(DON, DEJA, "timbre, dalle, tapis, terrasse, 3,2 dm², 450 cm², Maya")
DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
