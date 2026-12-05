# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Programmes de construction » (CM2, notion 305).

Dépendances des instructions ; milieux, angles droits, parallèles et distances au compas recalculés par
les coordonnées ; intervalles comptés ; calculs refaits ; données absentes des sources.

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

# ---------------------------------------------------------------- géométrie recalculée par les coordonnées
def ouv(o, p, q):
    a = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]) - math.atan2(p[1] - o[1], p[0] - o[0])) % 360
    return min(a, 360 - a)


def egal(a, b, eps=1e-6):
    return abs(a - b) < eps


def para(p, q, r, s):
    return abs((q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])) < 1e-6


def mesure_cm(t_):
    r"""« $8\ \text{cm}$ » -> Fraction."""
    return valeur("$" + re.sub(r"\\ \\text\{cm\}", "", t_.strip().strip("$")) + "$")


def sur_droite(p, a, b):
    return para(a, b, a, p)


FO = FM.FORMES
GE = FM.GEO
scan_relations(8)

# ================================================================ quiz 1
V.titre("Quiz 1 : lire, tracer, reporter")
q = Q["i1"]
crees = {0: {"K", "L", "[KL]"}, 1: {"J"}, 2: {"d"}, 3: {"N"}, 4: {"[NK]", "[NL]"}}
besoins = {0: set(), 1: {"[KL]"}, 2: {"J", "[KL]"}, 3: {"d", "J"}, 4: {"N", "K", "L"}}
deps = [(a_, b_) for b_ in besoins for a_ in crees if besoins[b_] & crees[a_]]
V.ok(all(a_ < b_ for a_, b_ in deps) and all((i_, i_ + 1) in deps for i_ in range(4)),
     "i1 : chaque instruction utilise un objet créé par la précédente : un seul ordre possible")
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Tracer", "Placer", "Tracer", "Placer", "Relier"] and "milieu $J$" in q["etapes"][1]
     and "passant par $J" in q["etapes"][2] and "sur $d$" in q["etapes"][3], "i1 : les étapes citent bien les objets dont elles dépendent")
F1 = FO["i1_corrige"]
k1 = F1["echelle"]
V.ok(egal(math.dist(F1["K"], F1["L"]), 8 * k1) and egal(math.dist(F1["K"], F1["J"]), math.dist(F1["J"], F1["L"]))
     and egal(ouv(F1["J"], F1["L"], F1["N"]), 90) and egal(math.dist(F1["J"], F1["N"]), 3 * k1) and sur_droite(F1["N"], *F1["d"]) and F1["N"][1] > 0,
     "i1 : figure à l'échelle : KL = 8 cm, J milieu, d perpendiculaire en J, N sur d à 3 cm au-dessus")

q = Q["i2"]
F2 = FO["i2_corrige"]
rs = math.dist(F2["R"], F2["S"])
U_, r_, a0_, a1_ = F2["arc"]
V.vf(q, egal(math.dist(F2["U"], F2["V"]), rs))
V.ok(egal(r_, rs) and U_ == F2["U"] and a0_ < FM.direc(F2["U"], F2["V"]) < a1_, "i2 : arc de centre U et de rayon RS ; V sur l'arc, donc UV = RS")

q = Q["i3"]
F3 = FO["i3_corrige"]
(d0, d1), (p0, p1) = F3["d"], F3["parallele"]
(V1, A1, B1), (V2, A2, B2) = F3["equerres"]
glisse = (V2[0] - V1[0], V2[1] - V1[1])
V.cle(q, [True, False, False, False])
V.ok(para(d0, d1, p0, p1) and not sur_droite(p0, d0, d1) and sur_droite(F3["P"], p0, p1) and egal(ouv(V1, A1, B1), 90)
     and egal(A2[0] - A1[0], glisse[0]) and egal(B2[1] - B1[1], glisse[1]) and egal(ouv(V1, A1, (V1[0] + glisse[0], V1[1] + glisse[1])), 90),
     "i3 : l'équerre est translatée le long de la règle (perpendiculaire à d), sans rotation ; la droite tracée par P est parallèle à d")
V.ok("autre bord de l'angle droit" in q["choix"][1] and "tourner" in q["choix"][3] and "l'air" in q["choix"][2],
     "i3 : pièges = perpendiculaire, tracé à l'œil, équerre tournée")

q = Q["i4"]
diam = mesure_cm(formules(q["enonce"])[1])
V.vf(q, mesure_cm(formules(q["enonce"])[2]) == diam / 2)
F4 = FO["i4_corrige"]
V.ok(diam / 2 == Fr(9, 2) and egal(F4["r"], float(diam / 2) * F4["echelle"]) and egal(math.dist(*F4["rayon"]), F4["r"])
     and egal(math.dist(*F4["diametre"]), 2 * F4["r"]), "i4 : rayon 4,5 cm = écartement ; diamètre 9 cm à l'échelle")

q = Q["i5"]
gh = mesure_cm(formules(q["enonce"])[1])
V.saisies(q, sp.Integer(int(gh + gh / 2)))
F5 = FO["i5_corrige"]
k5 = F5["echelle"]
V.ok(egal(math.dist(F5["G"], F5["M"]), math.dist(F5["M"], F5["H"])) and egal(math.dist(F5["H"], F5["T"]), math.dist(F5["G"], F5["M"]))
     and egal(math.dist(F5["G"], F5["T"]), 15 * k5) and egal(F5["arc"][1], math.dist(F5["G"], F5["M"])) and F5["T"][0] > F5["H"][0],
     "i5 : M milieu, HT = GM reporté au compas au-delà de H ; GT = 15 cm à l'échelle")
V.ok([int(r_) for r_ in q["refusees"]] == [int(gh), int(2 * gh)], "i5 : refusées = report oublié (10), GH reporté en entier (20)")

# ================================================================ quiz 2
V.titre("Quiz 2 : figures, supports et programmes précis")
q = Q["j1"]
G1 = [nombres(g_)[0] for g_ in q["gauche"]]
D1 = [mesure_cm(d_) for d_ in q["droite"]]
app = [[g_ - 1 == d_ for d_ in D1] for g_ in G1]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "j1 : longueur = lignes - 1, appariement unique")
F_1 = FO["j1_corrige"]
V.ok(len(F_1["lignes"]) == 6 and F_1["lignes"][-1] - F_1["lignes"][0] == 5, "j1 : la figure montre 6 lignes touchées et 5 intervalles")

q = Q["j2"]
F_2 = FO["j2_corrige"]
R_, S_, T_, U_ = (F_2[c_] for c_ in "RSTU")
angs = [ouv(R_, S_, U_), ouv(S_, R_, T_), ouv(T_, S_, U_), ouv(U_, T_, R_)]
V.vf(q, all(egal(a_, 90) for a_ in angs) and egal(math.dist(R_, S_), 7 * F_2["echelle"]) and egal(math.dist(R_, U_), 3 * F_2["echelle"]))
V.ok((U_[1] - R_[1]) * (T_[1] - S_[1]) > 0 and egal(math.dist(U_, T_), math.dist(R_, S_)), "j2 : U et T du même côté de (RS) ; UT = RS ; quatre angles droits recalculés")

q = Q["j3"]
lg = {k_: int(v_) for k_, v_ in re.findall(r"\$(\w\w) = (\d+)" + BS * 2 + r" " + BS * 2 + r"text\{cm\}\$", q["enonce"])}
V.vf(q, lg["DF"] + lg["EF"] > lg["DE"])
F_3 = FO["j3_corrige"]
V.ok(lg == {"DE": 9, "DF": 4, "EF": 3} and egal(F_3["rD"] + F_3["rE"] + 2 * F_3["echelle"], math.dist(F_3["D"], F_3["E"])),
     "j3 : 4 + 3 = 7 < 9 ; sur la figure, il reste 2 cm entre les arcs")

q = Q["j4"]
uniques = [False, True, False, True, True]
V.cle(q, uniques)
F_4 = FO["j4_corrige"]
V.ok(all(egal(math.dist(F_4["A"], c_), F_4["rC"]) for c_ in F_4["C"]) and len({(round(c_[0], 6), round(c_[1], 6)) for c_ in F_4["C"]}) == 4
     and egal(F_4["rC"], 4 * F_4["echelle"]) and abs(math.dist(F_4["A"], F_4["I"]) - F_4["rC"]) > .2,
     "j4 : quatre positions différentes de C, toutes à 4 cm de A ; I n'est pas sur ce cercle (pas de coïncidence)")
V.ok("de $6" in q["choix"][0] and "rayon" not in q["choix"][0] and "rayon" in q["choix"][1], "j4 : piège « un cercle de 6 cm » (rayon ou diamètre ?)")

q = Q["j5"]
P5 = FO["j5_corrige"]["points"]
AB = (P5["B"][0] - P5["A"][0], P5["B"][1] - P5["A"][1])
DEP = {0: (-1, 3), 1: (-3, 1), 2: (1, 3), 3: (0, 3)}
ok5 = [AB[0] * v_[0] + AB[1] * v_[1] == 0 and v_[0] ** 2 + v_[1] ** 2 == AB[0] ** 2 + AB[1] ** 2 and v_[1] > 0 for v_ in DEP.values()]
V.cle(q, ok5)
V.ok(AB == (3, 1) and (P5["D"][0] - P5["A"][0], P5["D"][1] - P5["A"][1]) == DEP[0] and P5["C"] == (P5["B"][0] - 1, P5["B"][1] + 3)
     and FO["j5_enonce"]["points"] == P5, "j5 : AD ⟂ AB et AD = AB (produit scalaire nul, mêmes carrés) ; C = B + (-1, 3)")
V.ok([tuple(nombres(c_)) for c_ in q["choix"][:3]] == [(1, 3), (3, 1), (1, 3)] and "gauche" in q["choix"][0] and "droite" in q["choix"][2],
     "j5 : déplacements des choix relus (gauche, droite, haut)")

interdits_enonces({"j5_enonce": ["$C$", "$D$", "carré"]})

# ================================================================ données
V.titre("Données")
DON = [r"$[KL]$ de $8\ \text{cm}", r"$[GH]$ de $10\ \text{cm}$", r"diamètre $9\ \text{cm}$", r"$RSTU$", r"$DE = 9\ \text{cm}$", r"$3$ lignes",
       r"$3$ carreaux vers la droite"]
DEJA = [r"badge", r"$[EF]$ de $5$", r"$AB=6$", r"$2{,}5$", r"$AC=2$"]
controle_donnees(DON, DEJA, "badge, [EF] de 5, AB = 6, 2,5, AC = 2")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
