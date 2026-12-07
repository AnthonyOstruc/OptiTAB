# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire avec les instruments » (CE1, notion 397).

Déplacements recomptés en carreaux sur les sommets du quadrillage, carreaux et traits recomptés, longueurs, angles
droits et côtés opposés recalculés sur les coordonnées, erreurs des élèves (traits comptés au lieu des carreaux, sens
inversé, équerre au mauvais sommet, côtés égaux sans angle droit, ouverture prise sur le mauvais côté).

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
# ---------------------------------------------------------------- outils propres au quiz 397
scan_relations(0)
PT, GR, CH, IN, RG, RE, EQ, CE, BG, VG, CO, FO = (FM.PTS, FM.GRILLES, FM.CHEMINS, FM.INSTR, FM.REGLES, FM.RECTS, FM.EQUERRES,
                                                  FM.CERCLES, FM.BAGUETTES, FM.VIGNETTES, FM.CODES, FM.FORMES)


def lg(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


unit = FM.unit


def droit(S, P, R):
    return abs((P[0] - S[0]) * (R[0] - S[0]) + (P[1] - S[1]) * (R[1] - S[1])) < 1e-9


def angle(S, P, R):
    a = abs(math.degrees(math.atan2(P[1] - S[1], P[0] - S[0]) - math.atan2(R[1] - S[1], R[0] - S[0]))) % 360
    return min(a, 360 - a)


def cotes(pts, e):
    return [lg(pts[i], pts[(i + 1) % len(pts)]) / e for i in range(len(pts))]


def angles(pts):
    return [angle(pts[i], pts[i - 1], pts[(i + 1) % len(pts)]) for i in range(len(pts))]


DIRS = {"droite": (1, 0), "gauche": (-1, 0), "haut": (0, 1), "bas": (0, -1)}


def deplacement(t_):
    """« $1$ carreau à gauche et $3$ vers le bas » -> (-1, -3) : un nombre et une direction par morceau."""
    dx = dy = 0
    for m_ in t_.split(" et "):
        n_, mots = nombres(m_), [d_ for d_ in DIRS if d_ in m_]
        assert len(n_) == 1 and len(mots) == 1, m_
        dx, dy = dx + n_[0] * DIRS[mots[0]][0], dy + n_[0] * DIRS[mots[0]][1]
    return (dx, dy)


def vecteur(G_, X, Y):
    return (G_[Y][0] - G_[X][0], G_[Y][1] - G_[X][1])


def chemins_justes(nom, G_):
    """Chaque déplacement du corrigé suit les lignes du quadrillage, va d'un sommet à l'autre et porte ses nombres de carreaux."""
    err = []
    for cle_, c_ in CH[nom].items():
        p_ = c_["pts"]
        morceaux = [(b_[0] - a_[0], b_[1] - a_[1]) for a_, b_ in zip(p_, p_[1:])]
        if (p_[0] != G_[cle_[0]] or p_[-1] != G_[cle_[1]] or any(dx_ and dy_ for dx_, dy_ in morceaux)
                or [abs(dx_ + dy_) for dx_, dy_ in morceaux] != c_["nums"]):
            err.append(cle_)
    return err


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")

# ================================================================ quiz 1
V.titre("Quiz 1 : les instruments, reproduire sur quadrillage")
q = Q["o1"]
ROLE = {"équerre": "angle droit", "compas": "cercle", "règle": "trait et longueur", "quadrillage": "repère"}
V.cle(q, [ROLE[next(k_ for k_ in ROLE if k_ in c_)] == "angle droit" for c_ in q["choix"]])
V.ok(IN["o1_enonce"] == IN["o1_corrige"] == ["règle", "équerre", "compas"] and all(re.fullmatch(r"\$\d\$", t_) for t_ in textes(FIG["o1_enonce"]))
     and any("angles droits" in t_ for t_ in textes(FIG["o1_corrige"])) and CO["o1_corrige"][0][0] == EQ["o1_corrige"][0]["S"],
     "o1 : règle, équerre et compas dessinés sans nom à l'énoncé ; au corrigé, l'angle droit codé au coin de l'équerre")

q = Q["o2"]
R2, (A2, B2) = RG["o2_enonce"], FM.TRAITS_RG["o2_enonce"]
mes2 = (B2[0] - A2[0]) / R2["e"]
V.vf(q, abs(A2[1] - B2[1]) < 1e-9 and abs(A2[0] - R2["x0"]) < 1e-9 and abs(mes2 - round(mes2)) < 1e-9)
V.ok(round(mes2) == 5 and FM.TRAITS_RG["o2_corrige"] == (A2, B2) and any("$5$ cm" in t_ for t_ in textes(FIG["o2_corrige"])),
     f"o2 : trait parallèle au bord, du 0 au {mes2:.0f} de la règle à l'échelle ; le corrigé écrit 5 cm")

q = Q["o3"]
G3 = GR["o3_enonce"]
gv = [vecteur(G3, *re.findall(r"\$(\w)\$", g_)) for g_ in q["gauche"]]
dd = [deplacement(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dd] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and GR["o3_corrige"] == G3,
     f"o3 : déplacements recomptés sur les sommets {gv} ; appariement unique")
V.ok(not chemins_justes("o3_corrige", G3) and sorted(CH["o3_corrige"]) == ["EF", "FG", "GH", "HE"] and abs(gv[0][0]) + 1 == 5
     and "5" in q["explication"].split("::: attention")[1],
     f"o3 : flèches du corrigé le long des lignes, de sommet à sommet, avec leurs carreaux ; erreur : {abs(gv[0][0]) + 1} traits pour {abs(gv[0][0])} carreaux")

q = Q["o4"]
G4 = GR["o4_enonce"]
car4 = abs(vecteur(G4, "E", "F")[0])
n4 = nombres(q["enonce"])
V.vf(q, n4[1] == car4)
V.ok(vecteur(G4, "E", "F")[1] == 0 and n4[0] == car4 + 1 and FM.COMPTES["o4_corrige"] == {"traits": car4 + 1, "carreaux": car4} and GR["o4_corrige"] == G4,
     f"o4 : {car4} carreaux entre E et F, donc {car4 + 1} traits ; le corrigé numérote les uns et les autres")

q = Q["o5"]
G5 = GR["o5_enonce"]


def phrase_o5(c_):
    m_ = re.fullmatch(r"De \$(\w)\$ à \$(\w)\$ : (.*)\.", c_)
    return deplacement(m_[3]) == vecteur(G5, m_[1], m_[2])


V.cle(q, [phrase_o5(c_) for c_ in q["choix"]])
EF5, FG5 = vecteur(G5, "E", "F"), vecteur(G5, "F", "G")
V.ok(deplacement(q["choix"][3].split(" : ")[1]) == (EF5[0] + 1, 0) and deplacement(q["choix"][4].split(" : ")[1]) == (-FG5[0], FG5[1])
     and not chemins_justes("o5_corrige", G5) and sorted(CH["o5_corrige"]) == ["EF", "FG", "GE"],
     f"o5 : phrases {[phrase_o5(c_) for c_ in q['choix']]} ; pièges : les traits comptés ({EF5[0] + 1}), le sens inversé ; flèches du corrigé justes")

# ================================================================ quiz 2
V.titre("Quiz 2 : rectangle, triangle rectangle et cercle")
q = Q["p1"]
R1 = RE["p1_enonce"]
c1 = cotes(R1["pts"], R1["e"])
n1 = nombres(q["enonce"])
V.vf(q, all(abs(c_ - round(c_)) < 1e-9 for c_ in c1) and sorted(round(c_) for c_ in c1) == sorted([n1[2]] * 2 + [n1[3]] * 2))
V.ok(nombres(q["enonce"]) == [6, 3, 6, 3] and all(abs(a_ - 90) < 1e-9 for a_ in angles(R1["pts"])) and len(CO["p1_enonce"]) == 4,
     f"p1 : côtés recalculés à l'échelle {[round(c_) for c_ in c1]} ; quatre angles droits codés")

q = Q["p2"]
P2, S2 = PT["p2_corrige"], EQ["p2_corrige"][0]
dr2 = [L_ for L_ in "EFG" if droit(P2[L_], *[P2[M_] for M_ in "EFG" if M_ != L_])]
V.cle(q, [bool(re.search(r"point \$(\w)\$", c_)) and re.search(r"point \$(\w)\$", c_)[1] in dr2 for c_ in q["choix"]])
u2, v2 = unit(P2["E"], P2["F"]), unit(P2["E"], P2["G"])
E2 = EQ["p2_enonce"][0]
V.ok(dr2 == ["E"] and S2["S"] == P2["E"] and abs(math.degrees(math.atan2(u2[1], u2[0])) - S2["a"]) < 1e-9
     and abs(math.degrees(math.atan2(v2[1], v2[0])) - (S2["a"] + 90 * S2["sens"])) < 1e-9
     and min(lg(E2["S"], PT["p2_enonce"][L_]) for L_ in "EF") > .5 and "G" not in PT["p2_enonce"],
     "p2 : angle droit recalculé en E seulement ; coin de l'équerre sur E, bords le long de EF et de EG ; à l'énoncé, l'équerre est posée à l'écart")

q = Q["p3"]
R3 = RE["p3_enonce"]
c3 = cotes(R3["pts"], R3["e"])
vg3 = VG["p3_corrige"]
V.ok(nombres(q["enonce"]) == [7, 4] == [round(c3[0]), round(c3[1])] and [nombres(e_) for e_ in q["etapes"]] == [[7], [4], [], []]
     and [v_["cotes"] for v_ in vg3] == [1, 3, 4, 4] and [v_["codes"] for v_ in vg3] == [0, 0, 0, 4] and [v_["equerre"] for v_ in vg3] == [False, True, False, False]
     and "équerre" in q["etapes"][1] and "coder" in q["etapes"][3] and len(EQ["p3_corrige"]) == 1,
     "p3 : rectangle de 7 cm sur 4 cm à l'échelle ; vignettes : 1 côté, puis 3 avec l'équerre, puis 4, puis le codage seulement à la fin")
V.ok(all(not re.search(r"\$\.", e_) and e_.endswith(".") for e_ in q["etapes"]), "p3 : étapes terminées par un point, jamais « $. »")

q = Q["p4"]
F4 = FO["p4_corrige"]
l4 = [lg(b_["A"], b_["B"]) / b_["e"] for b_ in BG["p4_enonce"]]
cl4, al4 = cotes(F4["losange"], F4["e"]), angles(F4["losange"])
contre = all(abs(c_ - 4) < 1e-9 for c_ in cl4) and min(abs(a_ - 90) for a_ in al4) > 14
V.vf(q, not contre)
V.ok(len(l4) == 4 and all(abs(c_ - 4) < 1e-9 for c_ in l4) and nombres(q["enonce"]) == [4]
     and all(abs(c_ - 4) < 1e-9 for c_ in cotes(F4["carre"], F4["e"])) and all(abs(a_ - 90) < 1e-9 for a_ in angles(F4["carre"]))
     and EQ["p4_corrige"][0]["S"] == F4["losange"][0],
     f"p4 : quatre baguettes de 4 cm ; carré (angles de 90°) et figure penchée aux côtés de 4 cm (angles {sorted({round(a_) for a_ in al4})}°), équerre au sommet")

q = Q["p5"]
R5, P5 = RE["p5_enonce"], PT["p5_enonce"]
e5 = R5["e"]
EF5_, FG5_, EH5_ = lg(P5["E"], P5["F"]) / e5, lg(P5["F"], P5["G"]) / e5, lg(P5["E"], P5["H"]) / e5
V.saisies(q, sp.Integer(round(EH5_)))
C5 = CE["p5_corrige"][0]
V.ok(nombres(q["enonce"]) == [8, 3] == [round(EF5_), round(FG5_)] and abs(EH5_ - FG5_) < 1e-9 and all(abs(a_ - 90) < 1e-9 for a_ in angles(R5["pts"]))
     and C5["O"] == P5["E"] and abs(C5["r"] - lg(P5["E"], P5["H"])) < 1e-9 and "p5_enonce" not in CE
     and q["refusees"] == [str(round(EF5_)), str(round(EF5_ + FG5_)), str(round(EF5_ - FG5_))],
     f"p5 : EH = FG = {EH5_:.0f} cm (côtés opposés) ; cercle du corrigé de centre E passant par H ; pièges : EF, la somme, la différence")

# ================================================================ données
V.titre("Données")
DON = ["Pour vérifier qu'un angle est droit, quel instrument", "on peut tracer un trait droit et mesurer sa longueur",
       "Associer chaque côté du modèle à son déplacement", r"il y a $5$ traits entre $E$ et $F$",
       "Pour reproduire ce triangle sur le quadrillage en partant de", r"Un rectangle de $6$ cm sur $3$ cm a deux côtés",
       "Où pose-t-on le coin de l'équerre", r"un rectangle $EFGH$ de $7$ cm sur $4$ cm", r"Une figure a quatre côtés de $4$ cm",
       r"$EF$ mesure $8$ cm et $FG$ mesure $3$ cm"]
DEJA = ["La **règle** trace et mesure, l’**équerre** construit et vérifie les angles droits, le **compas** trace les cercles.",
        "Je pars du même point. Je compte les carreaux vers la droite, puis vers le haut ou le bas, comme sur le modèle.",
        "Je compte les **carreaux** traversés, pas les traits du quadrillage.",
        "Je trace un premier côté à la règle, à la bonne longueur.",
        "Je pose le coin de l’équerre au bout du côté. Je trace le deuxième côté le long de l’équerre et je le mesure.",
        "Je relie les deux derniers points à la règle pour fermer la figure : le rectangle a maintenant ses quatre côtés.",
        "À la fin, je **contrôle** : les longueurs à la règle, les angles droits à l’équerre. Ensuite seulement, je code.",
        "Rectangle en A : AB = 5 cm, puis l’équerre en A pour tracer AC = 2 cm, puis je relie B et C.",
        "Pour le cercle de centre A passant par D, la pointe va sur A et la mine sur D.",
        "Des côtés de bonne longueur ne suffisent pas : sans angles droits, ce n’est ni un carré ni un rectangle."]
controle_donnees(DON, DEJA, "10 phrases des sources : le rôle des instruments, partir du même point, les carreaux et non les traits, le premier côté, l'équerre au bout, fermer, contrôler puis coder, le triangle rectangle en A, le cercle passant par D, les angles qui comptent")
controle_nombres()
interdits_enonces({"o1_enonce": ["règle", "équerre", "compas", "droit"], "o2_enonce": ["cm", "droit", "mesure"], "o3_enonce": ["4", "3", "2", "carreau"],
                   "o4_enonce": ["5", "4", "trait", "carreau"], "o5_enonce": ["5", "3", "2", "6"], "p1_enonce": ["opposés", "même"],
                   "p2_enonce": ["G", "droit"], "p3_enonce": ["1", "2", "équerre", "règle"], "p4_enonce": ["carré", "droit", "penché"],
                   "p5_enonce": ["compas", "ouverture", "même"]})

# ================================================================ figures
fin_figures()
V.fin()
