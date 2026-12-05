# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fractions décimales et écriture à virgule » (CM1, notion 319).

Cases recomptées ; échanges dixièmes-centièmes ; fractions et écritures à virgule recalculées ; valeur des chiffres
relue dans les rangs ; étapes enchaînées ; graduations et compteur recalculés ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 319
scan_relations(40)
BD = FM.BANDES
TB = FM.TABLEAUX
GR = FM.GRILLES
RG = FM.RANGS


def cases(g_):
    """Nombre de cases coloriées d'une grille enregistrée."""
    return len(g_[2])


def dec(t_):
    r"""« $7{,}04$ euros » -> Fraction(704, 100)."""
    return val(formules(t_)[0])


def nombre_rangs(tetes, chiffres):
    """Valeur d'une ligne d'un tableau de rangs (D, U, d, c)."""
    poids = {"D": Fr(10), "U": Fr(1), "d": Fr(1, 10), "c": Fr(1, 100)}
    return sum(poids[t_] * int(c_) for t_, c_ in zip(tetes, chiffres) if c_ != "")


# ================================================================ quiz 1
V.titre("Quiz 1 : dixièmes, centièmes, rangs")
q = Q["k1"]
n1 = FM.K1
c1 = [dec(c_) for c_ in q["choix"]]
V.cle(q, [c_ == Fr(n1, 100) for c_ in c1])
V.ok(c1[1:] == [Fr(n1, 10), Fr(n1), Fr(int(str(n1)[::-1]), 100)], "k1 : pièges = dixièmes (7,3), entier (73), chiffres inversés (0,37)")
V.ok([cases(g_) for g_ in GR["k1_enonce"]] == [n1] == [cases(g_) for g_ in GR["k1_corrige"]]
     and all(g_[0] == g_[1] == 10 for g_ in GR["k1_enonce"] + GR["k1_corrige"])
     and sorted(GR["k1_enonce"][0][2]) == sorted((k_ // 10, k_ % 10) for k_ in range(n1)),
     "k1 : grille 10 × 10, 73 cases coloriées (7 colonnes + 3 cases), énoncé = corrigé")

q = Q["k2"]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok([colorees for colorees in [(b_[0], len(b_[1])) for b_ in BD["k2_corrige"]]] == [(10, FM.K2)]
     and [cases(g_) for g_ in GR["k2_corrige"]] == [10 * FM.K2] and math.isclose(BD["k2_corrige"][0][2], GR["k2_corrige"][0][3]),
     "k2 : bande de 10 dixièmes (8 colorés) au-dessus d'une grille de même largeur (80 cases)")

q = Q["k3"]
gv = [val(formules(g_)[0]) for g_ in q["gauche"]]
dv = [val(formules(d_)[0]) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "k3 : écritures à virgule recalculées, appariement unique")
V.ok(all(val(l_[0].strip("$")) == val(l_[1].strip("$")) == val(l_[2].strip("$")) for l_ in TB["k3_corrige"][1:])
     and [l_[2] for l_ in TB["k3_corrige"][1:]] == q["droite"], "k3 : tableau du corrigé (unités et reste) conforme")

q = Q["k4"]
f4 = formules(q["enonce"])
nb4 = val(f4[0])
V.vf(q, nb4 == Fr(5284, 100) and str(entier(f4[1])) == "8" and (nb4 * 100) % 10 == 8)
L4r = RG["k4_corrige"]
V.ok(L4r["tetes"] == ["D", "U", "d", "c"] and nombre_rangs(L4r["tetes"], L4r["lignes"][0]) == nb4 and L4r["lignes"][0][2] == "8",
     "k4 : tableau de rangs D U | d c de 52,84 ; le 8 est au rang des dixièmes")

q = Q["k5"]
cible = val(formules(q["enonce"])[0])
V.cle(q, [val(c_.strip("$")) == cible for c_ in q["choix"]])
V.ok([l_[0] for l_ in TB["k5_corrige"][1:]] == q["choix"]
     and all(val(l_[0].strip("$")) == val(l_[1].strip("$")) for l_ in TB["k5_corrige"][1:])
     and [l_[2] == "oui" for l_ in TB["k5_corrige"][1:]] == [val(c_.strip("$")) == cible for c_ in q["choix"]],
     "k5 : tableau du corrigé = valeur à virgule de chaque écriture et verdict")

# ================================================================ quiz 2
V.titre("Quiz 2 : changer d'écriture, repérer, compter")
q = Q["l1"]
V.vf(q, relation(formules(q["enonce"])[0]))
L1r = RG["l1_corrige"]
V.ok([nombre_rangs(L1r["tetes"], l_) for l_ in L1r["lignes"]] == [Fr(53, 10), Fr(53, 100)], "l1 : rangs de 5,3 et de 53/100 = 0,53")

q = Q["l2"]
e2, c2_ = FM.L2
c2 = [dec(c_) for c_ in q["choix"]]
V.cle(q, [c_ == e2 + Fr(c2_, 100) for c_ in c2])
V.ok(c2[1:] == [e2 + Fr(c2_, 10), e2 + Fr(c2_ * 10, 100), Fr(e2 * 10 + c2_, 100)] and nombres(q["enonce"]) == [e2, c2_],
     "l2 : pièges = 4 dixièmes (7,4), 40 centimes (7,40), chiffres accolés (0,74)")
V.ok(nombre_rangs(RG["l2_corrige"]["tetes"], RG["l2_corrige"]["lignes"][0]) == Fr(704, 100), "l2 : tableau de rangs 7 | 0 4")

q = Q["l3"]
et = q["etapes"]
V.ok(all(relation(f_) for e_ in et for f_ in formules(e_)) and all(e_.endswith(".$") for e_ in et), "l3 : chaque étape est juste et finit par un point")
V.ok("200 + 40 + 7" in et[0] and "dfrac{200}{100} + " in et[1] and "dfrac{200}{100} = 2" in et[2] and "2 + " in et[3]
     and "dfrac{4}{10}" in et[2] and "dfrac{4}{10}" in et[3] and "2{,}47" in et[4] and "2 + " not in et[2],
     "l3 : chaque étape reprend le résultat de la précédente (ordre unique)")
V.ok([cases(g_) for g_ in GR["l3_corrige"]] == [100, 100, 47], "l3 : deux grilles pleines et 47 cases")

q = Q["l4"]
a4, n4, k4 = FM.L4
G4 = FM.GRADUEES
V.vf(q, Fr(a4, 10) + k4 * Fr(1, 10 * n4) == val(formules(q["enonce"])[-1]))
V.ok(all(G4[n_]["n"] == n4 and G4[n_]["points"] == {k4: "$M$"} and G4[n_]["bas"] == {0: r"$4{,}3$", n4: r"$4{,}4$"} for n_ in ("l4_enonce", "l4_corrige")),
     "l4 : zoom de 4,3 à 4,4 en 10 intervalles, M au 7e pas (énoncé = corrigé)")

q = Q["l5"]
a5, p5 = FM.L5
V.saisies(q, sp.Rational(a5 + p5, 100), tol=1e-9)
V.ok(dec(q["enonce"]) == Fr(a5, 100) and [entier(l_[0]) for l_ in TB["l5_corrige"][1:]] == list(range(p5 + 1))
     and [val(l_[1].strip("$")) for l_ in TB["l5_corrige"][1:]] == [Fr(a5 + k_, 100) for k_ in range(p5 + 1)],
     "l5 : tableau du compteur 8,97 → 9,02, un centième par pas")

interdits_enonces({"k1_enonce": ["73", "frac", "0{,}"], "l4_enonce": ["37", "0{,}01"]})
V.ok(not textes(FIG["k1_enonce"]), "k1 : figure d'énoncé sans aucun texte (la grille seule)")

# ================================================================ données
V.titre("Données")
DON = [r"$0{,}73$", r"$\dfrac{8}{10} = \dfrac{80}{100}$", r"$\dfrac{48}{10}$", r"$\dfrac{152}{100}$", r"$\dfrac{409}{100}$",
       r"$\dfrac{490}{100}$", r"$52{,}84$", r"$7{,}06$", r"$\dfrac{706}{100}$", r"$5{,}3 = \dfrac{53}{100}$",
       r"$7$ euros et $4$ centimes", r"$\dfrac{247}{100}$", r"$4{,}37$", r"$8{,}97$"]
DEJA = [r"\dfrac{146}{100}", r"58{,}36", r"\dfrac{583}{10}", r"6{,}09", r"\dfrac{307}{100}", r"4{,}17", r"2{,}75", r"45{,}9",
        r"3{,}16", r"Sara", r"Milo"]
controle_donnees(DON, DEJA, "146/100, 58,36, 583/10, 6,09, 307/100, 4,17, 2,75, 45,9, 3,16, Sara, Milo")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
