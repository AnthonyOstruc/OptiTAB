# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Alignements, milieux et cercles » (CE1, notion 396).

Alignements recalculés sur les coordonnées, milieux et moitiés recalculés à l'échelle, points du cercle à la même
distance du centre, erreurs des élèves (alignement à l'œil, faux milieu, centre sur le cercle, ouverture doublée).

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
# ---------------------------------------------------------------- outils propres au quiz 396
scan_relations(0)
PT, RG, SG, CE, RO = FM.PTS, FM.REGLES, FM.SEGS, FM.CERCLES, FM.RONDS


def lg(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def ecart(p, a, b):
    """Distance du point p à la droite (ab), recalculée."""
    return abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) / lg(a, b)


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")
err = [(n_, s_["cm"]) for n_, L_ in SG.items() for s_ in L_ if abs(lg(s_["A"], s_["B"]) - s_["cm"] * s_["e"]) > 1e-9]
V.ok(not err and len(SG) == 8, f"les segments sont dessinés à l'échelle (longueur du dessin = longueur × échelle) {err}")

# ================================================================ quiz 1
V.titre("Quiz 1 : points alignés et milieu d'un segment")
q = Q["m1"]
P1 = PT["m1_enonce"]
e1 = {L_: ecart(p_, P1["E"], P1["H"]) for L_, p_ in P1.items()}
V.cle(q, [e1[re.search(r"\$(\w)\$", c_)[1]] > .25 for c_ in q["choix"]])
V.ok(e1["F"] < 1e-9 and e1["E"] < 1e-9 and e1["H"] < 1e-9 and .25 < e1["G"] < .5 and RG["m1_corrige"] == [(P1["E"], P1["H"])] and PT["m1_corrige"] == P1,
     f"m1 : F sur la droite (EH) ; G à {e1['G']:.2f} cm du bord, visible mais trompeur ; règle du corrigé posée contre E et H")

q = Q["m2"]
P2 = PT["m2_enonce"]
V.vf(q, ecart(P2["F"], P2["E"], P2["G"]) < 1e-9)
V.ok(RG["m2_enonce"] == RG["m2_corrige"] == [(P2["E"], P2["G"])] and min(lg(P2["F"], P2["E"]), lg(P2["F"], P2["G"])) > 1.5,
     "m2 : règle contre E et G ; F recalculé sur le bord, loin des deux autres")

q = Q["m3"]
g3 = [nombres(g_)[0] for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[2 * d_ == g_ for d_ in d3] for g_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and [s_["cm"] for s_ in SG["m3_enonce"]] == g3 == FM.M3
     and all(g_ - 2 not in d3 for g_ in g3[2:]),
     f"m3 : moitiés {d3} de {g3} ; appariement unique ; segments du dessin à l'échelle")

q = Q["m4"]
P4, S4 = PT["m4_enonce"], SG["m4_enonce"][0]
am4, mb4 = lg(P4["A"], P4["M"]) / S4["e"], lg(P4["M"], P4["B"]) / S4["e"]
V.vf(q, abs(am4 - mb4) < 1e-9)
V.ok(round(am4) == nombres(q["enonce"])[0] and round(am4 + mb4) == S4["cm"] == nombres(q["enonce"])[1] and abs(P4["M"][1]) < 1e-9,
     f"m4 : AM = {am4:.0f} cm, MB = {mb4:.0f} cm sur le dessin à l'échelle ; le milieu serait à {S4['cm'] // 2} cm")

q = Q["m5"]
P5, S5 = PT["m5_enonce"], SG["m5_enonce"][0]
am5, mb5 = lg(P5["A"], P5["M"]) / S5["e"], lg(P5["M"], P5["B"]) / S5["e"]


def phrase_m5(t_):
    n_ = nombres(t_)
    if re.search(r"cm de \$A\$", t_):
        return abs(n_[0] - am5) < 1e-9
    if re.search(r"cm de \$B\$", t_):
        return abs(n_[0] - mb5) < 1e-9
    if "sont égales" in t_:
        return abs(am5 - mb5) < 1e-9
    if "n'importe quel point" in t_:
        return False
    raise ValueError(t_)


V.cle(q, [phrase_m5(c_) for c_ in q["choix"]])
V.ok(S5["cm"] == nombres(q["enonce"])[0] and abs(am5 - mb5) < 1e-9, f"m5 : M milieu recalculé ({am5:.0f} cm + {mb5:.0f} cm) ; phrases {[phrase_m5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : cercle au compas, cercle ou disque")
q = Q["n1"]
C6, P6 = CE["n1_enonce"][0], PT["n1_enonce"]
dist6 = [lg(C6["O"], P6[L_]) for L_ in "PQR"]
V.vf(q, max(dist6) - min(dist6) < 1e-9)
V.ok(P6["O"] == C6["O"] and abs(dist6[0] - C6["r"]) < 1e-9 and CE["n1_corrige"] == CE["n1_enonce"],
     f"n1 : P, Q, R sur le cercle de centre O, tous à {dist6[0]:.1f} (dessin) du centre")

q = Q["n2"]
r7 = RO["n2_enonce"]
disque7 = [L_ for L_, k_ in r7.items() if k_["rond"] and k_["rempli"] and not k_["trou"]]
V.cle(q, [re.search(r"\$(\w)\$", c_)[1] in disque7 for c_ in q["choix"]])
V.ok(disque7 == ["F"] and RO["n2_corrige"] == r7 and [L_ for L_, k_ in r7.items() if k_["rond"] and not k_["rempli"]] == ["E"],
     f"n2 : disque {disque7} ; E contour seul, G troué, H pas rond")

q = Q["n3"]
P8, C8 = PT["n3_corrige"], CE["n3_corrige"][0]
V.ok(C8["O"] == P8["O"] and abs(lg(P8["O"], P8["K"]) - C8["r"]) < 1e-9 and "n3_enonce" not in CE and PT["n3_enonce"] == P8
     and [re.findall(r"\$(\w)\$", e_) for e_ in q["etapes"]] == [["O"], ["K"], [], ["K"]],
     "n3 : cercle du corrigé de centre O passant par K (rayon = OK) ; pointe sur O puis ouverture jusqu'à K ; énoncé sans cercle")

q = Q["n4"]
C9, P9 = CE["n4_enonce"][0], PT["n4_enonce"]
V.vf(q, abs(lg(C9["O"], P9["O"]) - C9["r"]) < 1e-9)
V.ok(lg(C9["O"], P9["O"]) < 1e-9 and C9["r"] > 1, "n4 : O est le centre (distance 0), à l'intérieur du disque, loin du contour")

q = Q["n5"]
P10, S10 = PT["n5_enonce"], SG["n5_enonce"][0]
ouv10 = lg(P10["M"], P10["A"]) / S10["e"]
V.saisies(q, sp.Integer(round(ouv10)))
C10 = CE["n5_corrige"][0]
V.ok(S10["cm"] == nombres(q["enonce"])[0] and abs(lg(P10["M"], P10["B"]) / S10["e"] - ouv10) < 1e-9 and C10["O"] == P10["M"]
     and abs(C10["r"] - lg(P10["M"], P10["A"])) < 1e-9 and q["refusees"] == [str(S10["cm"]), str(2 * S10["cm"]), str(S10["cm"] // 4)],
     f"n5 : ouverture MA = {ouv10:.0f} cm, la moitié de {S10['cm']} cm ; le cercle passe aussi par B ; pièges : toute la longueur, le double, la moitié de la moitié")

# ================================================================ données
V.titre("Données")
DON = ["Quel point n'est pas aligné avec les autres", "touche le bord de la règle posée contre", "Associer chaque segment à la distance entre une extrémité et son milieu",
       r"sur un segment $AB$ de $12$ cm", r"d'un segment $AB$ de $16$ cm", r"Tous les points de ce cercle sont à la même distance du centre $O$",
       "Quelle figure est un disque", r"le cercle de centre $O$ passant par $K$", "puisqu'il est dans le disque", r"Un segment $AB$ mesure $20$ cm"]
DEJA = ["Je pose le bord de la règle contre deux points. Si tous les autres points touchent ce bord, les points sont **alignés**.",
        "Un point peut sembler sur le trait sans y être. Je vérifie toujours avec la règle.",
        "Le **milieu** M partage le segment en deux longueurs égales : AM = MB.",
        "Je plie la bande pour poser A exactement sur B : le pli coupe le segment en son milieu.",
        "AB mesure 4 cm. La moitié de 4 cm, c’est 2 cm : je place M à **2 cm** de A.",
        "Je pose la **pointe** sur le centre O, j’ouvre le compas, puis je tourne en tenant le compas par le haut.",
        "Tous les points du cercle sont à la **même distance** du centre.",
        "Pour tracer le cercle de centre O passant par A, j’ouvre le compas de O jusqu’à A.",
        "Le **cercle** est le contour. Le **disque** est le contour avec tout l’intérieur : le centre est dans le disque, pas sur le cercle.",
        "Si la pointe glisse, le centre change et le tracé n’est plus un cercle."]
controle_donnees(DON, DEJA, "10 phrases des sources : la règle contre deux points, l'œil qui se trompe, AM = MB, le pliage, le milieu de 4 cm, le compas, la même distance, le cercle passant par A, cercle et disque, la pointe qui glisse")
controle_nombres()
interdits_enonces({"m1_enonce": ["aligné", "règle"], "m2_enonce": ["aligné", "alignés"], "m3_enonce": ["6", "7", "9", "10", "milieu"],
                   "m4_enonce": ["7", "6", "milieu"], "m5_enonce": ["8", "égales"], "n1_enonce": ["même", "cm"], "n2_enonce": ["disque", "cercle"],
                   "n3_enonce": ["compas", "cercle"], "n4_enonce": ["cercle", "disque"], "n5_enonce": ["10", "compas"]})

# ================================================================ figures
fin_figures()
V.fin()
