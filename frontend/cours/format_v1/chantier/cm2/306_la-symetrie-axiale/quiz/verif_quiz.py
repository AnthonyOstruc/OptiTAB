# -*- coding: utf-8 -*-
r"""Vérifications du quiz « La symétrie axiale » (CM2, notion 306).

Symétriques recalculés par la formule de réflexion ; distances à l'axe ; milieux sur l'axe ; axes des
figures comptés par réflexion de leurs tracés ; ordre des étapes ; données absentes des sources.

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

# ---------------------------------------------------------------- réflexions recalculées
def refl(p, a, b):
    """Symétrique de p par rapport à la droite (ab)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    h = (a[0] + t * dx, a[1] + t * dy)
    return (2 * h[0] - p[0], 2 * h[1] - p[1])


def proche(p, q, eps=1e-6):
    return abs(p[0] - q[0]) < eps and abs(p[1] - q[1]) < eps


def segs(traits):
    return [(tr[i], tr[i + 1]) for tr in traits for i in range(len(tr) - 1)]


def cle_seg(s_):
    a, b = sorted([(round(s_[0][0], 4), round(s_[0][1], 4)), (round(s_[1][0], 4), round(s_[1][1], 4))])
    return (a, b)


def nb_axes(traits, ctr):
    """Axes comptés par réflexion de tous les traits, pour 360 directions passant par le centre."""
    ref = {cle_seg(s_) for s_ in segs(traits)}
    axes = []
    for k_ in range(360):
        a_ = math.radians(k_ / 2)
        b_ = (ctr[0] + math.cos(a_), ctr[1] + math.sin(a_))
        if {cle_seg((refl(p_, ctr, b_), refl(q_, ctr, b_))) for p_, q_ in segs(traits)} == ref:
            axes.append(k_ / 2)
    return axes


def mots_dep(t_):
    """« 2 intervalles à gauche et 3 vers le bas » -> (dx, dy)."""
    n_ = nombres(t_)
    d_ = re.findall(r"gauche|droite|haut|bas", t_)
    v_ = {"gauche": (-1, 0), "droite": (1, 0), "haut": (0, 1), "bas": (0, -1)}
    x_ = sum(k_ * v_[m_][0] for k_, m_ in zip(n_, d_))
    y_ = sum(k_ * v_[m_][1] for k_, m_ in zip(n_, d_))
    return (x_, y_)


FO = FM.FORMES
scan_relations(4)

# ================================================================ quiz 1
IDS_AD = ['k2']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + textes(FIG[_id + "_enonce"]) + textes(FIG[_id + "_corrige"])),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : pliage, axe vertical, axe horizontal")
q = Q["k1"]
F1 = FO["k1_corrige"]
a1, b1 = F1["axe"]
V.vf(q, proche(refl(F1["P"], a1, b1), F1["P"]))
V.ok(proche(refl(F1["A"], a1, b1), F1["A'"]) and not proche(F1["A"], F1["A'"]), "k1 : A' recalculé de l'autre côté de l'axe ; P, sur l'axe, est fixe")

q = Q["k2"]
K = FO["k2_enonce"]
image = (2 * K["axe"] - K["M"][0], K["M"][1])
V.cle(q, [proche(image, K[c_.strip("$")]) for c_ in q["choix"]])
V.ok(K["axe"] - K["M"][0] == 3 and K["R"][0] - K["axe"] == 4 and K["S"][1] != K["M"][1] and K["largeur"] - K["T"][0] == K["M"][0]
     and FO["k2_corrige"] == K, "k2 : M à 3 intervalles de l'axe ; R à 4 ; S sur une autre ligne ; T à la même distance du bord que M (piège)")
V.ok(len({K[n_] for n_ in "MNRST"}) == 5, "k2 : cinq points distincts")

q = Q["k3"]
d3 = nombres(q["enonce"])[0]
V.saisies(q, sp.Integer(2 * d3))
F3 = FO["k3_corrige"]
V.ok(F3["axe"] - F3["F"][0] == d3 and F3["F'"][0] - F3["axe"] == d3 and [int(r_) for r_ in q["refusees"]] == [d3],
     "k3 : F et F' à 7 intervalles de l'axe ; refusée = la seule distance à l'axe (7)")

q = Q["k4"]
F4 = FO["k4_corrige"]
b4 = F4["axe"]
G4p, H4p = (F4["G"][0], 2 * b4 - F4["G"][1]), (F4["H"][0], 2 * b4 - F4["H"][1])
V.vf(q, abs(G4p[1] - b4) < abs(H4p[1] - b4))
V.ok(G4p == F4["G'"] and H4p == F4["H'"] and F4["G"][1] - b4 == 3 and F4["H"][1] - b4 == 1 and F4["G"][0] == F4["H"][0],
     "k4 : G (3 au-dessus) et H (1 au-dessus) sur une colonne ; images recalculées : H' reste le plus proche")

q = Q["k5"]
K5_ = FO["k5_enonce"]
b5 = K5_["axe"]
im = {n_: (K5_[n_][0], 2 * b5 - K5_[n_][1]) for n_ in "ABC"}
gl = {n_: (K5_[n_][0], K5_[n_][1] - 3) for n_ in "ABC"}
V.cle(q, [im["A"][0] == K5_["A"][0], b5 - im["A"][1] == 3, im["C"] != K5_["C"], abs(im["B"][1] - b5) < abs(im["A"][1] - b5), gl == im])
V.ok(K5_["C"][1] == b5 and K5_["A"][1] - b5 == 3 and FO["k5_corrige"] == K5_, "k5 : C sur l'axe, A à 3 intervalles au-dessus ; images recalculées")

# ================================================================ quiz 2
V.titre("Quiz 2 : diagonales, figure entière, axes")
q = Q["l1"]
F_1 = FO["l1_corrige"]
compte = {n_: nb_axes(tr_, ctr_) for n_, (tr_, ctr_, _) in F_1.items()}
V.ok(all(compte[n_] == ax_ for n_, (_, _, ax_) in F_1.items()), f"l1 : axes recomptés par réflexion des tracés {compte}")
NB = {"Un seul axe": 1, "Aucun axe": 0, "Deux axes": 2, "Quatre axes": 4}
G_ = [len(compte[n_]) for n_ in ("triangle", "Z", "sens", "plus")]
app = [[g_ == NB[d_] for d_ in q["droite"]] for g_ in G_]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "l1 : appariement unique (1, 0, 2, 4 axes)")

q = Q["l2"]
F_2 = FO["l2_corrige"]
O2 = F_2["O"]
dep = mots_dep(q["enonce"].split("Alors")[0].split("Depuis $O$,")[1])
dep_im = mots_dep(q["enonce"].split("Alors")[1])
A2 = (O2[0] + dep[0], O2[1] + dep[1])
A2p = refl(A2, O2, (O2[0] + 1, O2[1] + 1))
V.vf(q, proche(A2p, (O2[0] + dep_im[0], O2[1] + dep_im[1])))
V.ok(dep == (4, 1) and A2 == F_2["A"] and proche(A2p, F_2["A'"]) and proche(((A2[0] + A2p[0]) / 2, (A2[1] + A2p[1]) / 2), (2.5, 2.5)),
     "l2 : A' recalculé par réflexion sur la diagonale ; milieu de [AA'] sur l'axe")

q = Q["l3"]
F_3 = FO["l3_corrige"]
V.ok(all(F_3[n_ + "'"] == (2 * F_3["axe"] - F_3[n_][0], F_3[n_][1]) for n_ in "RST"),
     "l3 : R', S', T' recalculés (même ligne, même distance à l'axe)")
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Reproduire", "Construire", "Construire", "Relier", "Contrôler"] and "de la même façon" in q["etapes"][2]
     and "$R'$" in q["etapes"][1], "l3 : reproduire, R' d'abord, puis S' et T' « de la même façon », relier, contrôler : ordre unique")

q = Q["l4"]
F_4 = FO["l4_enonce"]
vrai = [(2 * F_4["axe"] - x_, y_) for x_, y_ in F_4["gauche"]]
V.vf(q, sorted(vrai) == sorted(F_4["glissee"]))
V.ok(sorted(vrai) == sorted(F_4["image"]) and F_4["axe"] - min(x_ for x_, _ in F_4["gauche"]) == 5 and max(x_ for x_, _ in vrai) - F_4["axe"] == 5
     and FO["l4_corrige"] == F_4 and max(x_ for x_, _ in F_4["glissee"]) <= 10, "l4 : la copie proposée est une translation ; le vrai symétrique pointe à droite (pointe à 5 intervalles)")

q = Q["l5"]
F_5 = FO["l5_enonce"]
O5 = F_5["O"]
Bp = refl(F_5["B"], O5, (O5[0] + 1, O5[1] - 1))
V.cle(q, [proche(Bp, (O5[0] + mots_dep(c_)[0], O5[1] + mots_dep(c_)[1])) for c_ in q["choix"]])
V.ok(proche(Bp, F_5["B'"]) and mots_dep(q["enonce"].split("Où")[0].split("Depuis $O$,")[1]) == F_5["B"]
     and proche(refl(F_5["B"], O5, (O5[0] + 1, O5[1] + 1)), (2, 3)), "l5 : B' = (-2, -3) recalculé ; le piège « diagonale qui monte » donne (2, 3)")

interdits_enonces({"k2_enonce": ["$B'$", "$A'$"], "k5_enonce": ["$A'$", "$B'$", "$C'$"], "l4_enonce": ["5"], "l5_enonce": ["$B'$"]})

# ================================================================ données
V.titre("Données")
DON = [r"$7$ intervalles", r"$4$ intervalles à droite et $1$ vers le haut", r"$3$ intervalles à droite et $2$ vers le haut", r"flèche", r"sens interdit",
       r"La lettre Z", r"$RST$"]
DEJA = [r"tache", r"drapeau", r"maison", r"$5$ intervalles", r"$K$ est $2$"]
controle_donnees(DON, DEJA, "tache, drapeau, maison, 5 intervalles, K est 2")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
