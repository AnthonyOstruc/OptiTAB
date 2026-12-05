# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Droites, cercles et constructions » (CM1, notion 326).

Notations relues sur les figures, milieu et longueurs recalculés, relations entre droites recalculées d'après
leurs directions, angles droits contrôlés, distances au centre recalculées, données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 326
scan_relations(8)
OB = FM.OBJ
DR = FM.DROITES
CE = FM.CERCLES
GE = FM.GEO


def dec(t_):
    return [val(x_) for x_ in re.findall(r"\d+(?:\{,\}\d+)?", t_)]


def nature(ec):
    """Écriture -> objet désigné."""
    ec = ec.strip("$")
    if re.fullmatch(r"\[\w\w\]", ec):
        return "segment"
    if re.fullmatch(r"\(\w\w\)", ec):
        return "droite"
    if re.fullmatch(r"\[\w\w\)", ec):
        return "demi-droite"
    if re.fullmatch(r"\w\w", ec):
        return "longueur"


def relation_dr(a1, a2):
    d_ = (a1 - a2) % 180
    return "parallèles" if abs(d_) < 1e-9 else ("perpendiculaires" if abs(d_ - 90) < 1e-9 else "sécantes")


# ================================================================ quiz 1
V.titre("Quiz 1 : nommer, coder, comparer des droites")
q = Q["d1"]
O1 = OB["d1_enonce"]
o_, p_ = O1["noms"]
juste = "[%s%s)" % (o_, p_)
V.cle(q, [c_ == juste for c_ in q["choix"]])
V.ok(O1["fin"] == "fleche" and OB["d1_corrige"]["noms"] == O1["noms"] and sorted(nature(c_) for c_ in q["choix"]) == ["demi-droite", "demi-droite", "droite", "segment"]
     and "[%s%s)" % (p_, o_) in q["choix"],
     "d1 : tracé d'origine R, passant par V, prolongé par une flèche : [RV) ; pièges : segment, droite, origine inversée")

q = Q["d2"]
m2, l2 = dec(q["enonce"])
O2 = OB["d2_corrige"]
V.vf(q, 2 * m2 == l2)
V.ok(O2["M"] == FM.milieu(O2["J"], O2["K"]) and len(GE["d2_corrige"]["ticks"]) == 2, "d2 : M est sur [JK] à égale distance de J et K (deux codes identiques)")

q = Q["d3"]
gv = [nature(g_) for g_ in q["gauche"]]
mots = {"segment": "le segment", "droite": "la droite", "demi-droite": "la demi-droite", "longueur": "la longueur"}
app = [[d_.startswith(mots[g_]) for d_ in q["droite"]] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and sorted(gv) == sorted(mots),
     f"d3 : écritures relues {gv}, appariement unique")
V.ok([e_ for e_, k_ in OB["d3_corrige"]] == [g_.strip("$") for g_ in q["gauche"]] and [k_ for e_, k_ in OB["d3_corrige"]] == gv,
     "d3 : les quatre dessins du corrigé dans le même ordre que les écritures")

q = Q["d4"]
O4 = OB["d4_enonce"]
L_, Q_, N_ = O4["L"], O4["Q"], O4["N"]
dl, dq = FM.dist(N_, L_), FM.dist(N_, Q_)
sur = abs((Q_[0] - L_[0]) * (N_[1] - L_[1]) - (Q_[1] - L_[1]) * (N_[0] - L_[0])) < 1e-9
V.vf(q, abs(dl - dq) < 1e-9 and sur)
V.ok(abs(dl - float(dec(q["enonce"])[0])) < 1e-9 and abs(dl - dq) < 1e-9 and not sur and OB["d4_corrige"] == O4,
     f"d4 : NL = NQ = {dl:.2f} (à l'échelle), N à {N_[1]:.2f} au-dessus de [LQ] ; le milieu I est sur le segment")

q = Q["d5"]
D5_ = DR["d5_enonce"]
rel = lambda x_, y_: relation_dr(D5_[x_][1], D5_[y_][1])
V.cle(q, [rel("a", "b") == "parallèles", rel("a", "c") == "perpendiculaires", rel("s", "a") != "parallèles",
          rel("s", "a") == "perpendiculaires", rel("b", "c") == "parallèles"])
V.ok(len(GE["d5_enonce"]["droits"]) == 2 and rel("b", "c") == "perpendiculaires" and abs((D5_["a"][1] - D5_["s"][1]) % 180 - 90) >= 30
     and DR["d5_corrige"] == D5_,
     "d5 : angles droits codés entre (a), (b) et (c) ; (s) coupe (a) à 60°, loin d'un angle droit")

# ================================================================ quiz 2
V.titre("Quiz 2 : construire")
q = Q["e1"]
d1_, r1_ = dec(q["enonce"])
V.vf(q, d1_ / 2 == r1_)
V.ok(CE["e1_corrige"] == {"diametre": d1_, "rayon": r1_}, "e1 : diamètre 11 cm, rayon 5,5 cm (corrigé)")

q = Q["e2"]
O_e2 = OB["e2_corrige"]
H_, ar = O_e2["r"]
V.cle(q, [True, False, False, False])
V.ok(abs(FM.direc(H_, O_e2["K"]) - (ar + 90)) < 1e-9 and len(GE["e2_corrige"]["droits"]) == 1,
     "e2 : la droite tracée passe par K et fait un angle droit avec (r) (coin de l'équerre sur (r))")

q = Q["e3"]
O3 = OB["e3_corrige"]
(P0, at), J_, (H3, aa), (J3, ap) = O3["t"], O3["J"], O3["aux"], O3["par"]
V.ok(relation_dr(at, aa) == "perpendiculaires" and relation_dr(aa, ap) == "perpendiculaires" and relation_dr(at, ap) == "parallèles"
     and J3 == J_ and abs((FM.direc(H3, J_) - aa) % 180) < 1e-9 and len(GE["e3_corrige"]["droits"]) == 2,
     "e3 : auxiliaire perpendiculaire à (t) passant par J ; verte perpendiculaire à l'auxiliaire en J, donc parallèle à (t)")
V.ok(q["etapes"][0].startswith("Poser l'équerre sur (t)") and "auxiliaire" in q["etapes"][1] and q["etapes"][-1].startswith("Conclure"),
     "e3 : ordre logique : première perpendiculaire, auxiliaire, équerre sur l'auxiliaire, seconde perpendiculaire, conclusion")

q = Q["e4"]
r4, d4_ = dec(q["enonce"])
C4 = CE["e4_corrige"]
V.vf(q, d4_ == r4)
V.ok(C4["rayon"] == r4 and C4["OZ"] == d4_ and abs(FM.dist((0, 0), C4["Z"]) - float(d4_) * C4["echelle"]) < 1e-9 and d4_ < r4,
     "e4 : Z dessiné à 2,2 cm de O à l'échelle du cercle de rayon 3 cm : à l'intérieur (disque)")

q = Q["e5"]
wx, xy = dec(q["enonce"])
r5 = wx / 2
V.saisies(q, sp.Integer(int(2 * r5)))
C5 = CE["e5_corrige"]
V.ok(C5["WX"] == wx and C5["XY"] == xy and abs(C5["rayon_dessin"] - float(r5) * C5["echelle"]) < 1e-9
     and q["refusees"] == ["4,5", str(int(xy)), str(int(2 * wx))],
     "e5 : rayon WM = 4,5 cm dessiné à l'échelle ; refusées = rayon (4,5), largeur XY (5), double de WX (18)")

interdits_enonces({"d1_enonce": ["[RV)", "demi-droite"], "d4_enonce": ["2,7", "milieu", "I"], "d5_enonce": ["parallèles", "sécantes"]})

# ================================================================ données
V.titre("Données")
DON = [r"[RV)", r"$3{,}6$ cm", r"$7{,}2$ cm", r"(UW)", r"$2{,}7$ cm", r"(s)", r"$11$ cm", r"$5{,}5$ cm", r"(r)", r"(t)",
       r"$2{,}2$ cm", r"$WXYZ$"]
DEJA = [r"6{,}4", r"3{,}2", r"7{,}6", r"3{,}8", r"(GH)", r"[KL]", r"[MN)", r"EFGH", r"ABCD"]
controle_donnees(DON, DEJA, "6,4, 3,2, 7,6, 3,8, (GH), [KL], [MN), EFGH, ABCD")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
