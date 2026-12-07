# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Découvrir la symétrie » (CE2, notion 367).

chaque pli testé en repliant la figure par le calcul ; axes cherchés dans toutes les directions ; symétriques recalculés nœud par nœud ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- plis et symétriques recalculés
scan_relations(2)
FO = FM.FORMES
GR = FM.GRILLES


def sym(p, a, b):
    """Symétrique de p par rapport à (ab), recalculé indépendamment (projection orthogonale)."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    n2 = ux * ux + uy * uy
    k_ = ((p[0] - a[0]) * ux + (p[1] - a[1]) * uy) / n2
    return (2 * (a[0] + k_ * ux) - p[0], 2 * (a[1] + k_ * uy) - p[1])


def cles(P):
    n_ = len(P)
    return {frozenset(((round(P[i_][0], 5), round(P[i_][1], 5)), (round(P[(i_ + 1) % n_][0], 5), round(P[(i_ + 1) % n_][1], 5)))) for i_ in range(n_)}


def pli_ok(P, a, b):
    return cles(P) == cles([sym(p_, a, b) for p_ in P])


def nb_axes(P):
    g_ = (sum(p_[0] for p_ in P) / len(P), sum(p_[1] for p_ in P) / len(P))
    return sum(pli_ok(P, g_, (g_[0] + math.cos(math.radians(k_ / 8)), g_[1] + math.sin(math.radians(k_ / 8)))) for k_ in range(1440))


# ================================================================ quiz 1
V.titre("Quiz 1 : l'axe de symétrie")
q = Q["y1"]
F1 = FO["y1_enonce"]
bons1 = {k_: pli_ok(v_["P"], *v_["pli"]) for k_, v_ in F1.items()}
V.cle(q, [bons1[c_[-1]] for c_ in q["choix"]])
V.ok(sum(bons1.values()) == 1 and FO["y1_corrige"] == F1 and FIG["y1_corrige"].count("dash pattern=on 2pt off 1.5pt") == 3,
     f"y1 : chaque pli testé en repliant la figure : seul {[k_ for k_, v_ in bons1.items() if v_]} marche ; corrigé : les 3 figures repliées en orange")

q = Q["y2"]
P2 = FO["y2_enonce"]["P"]
V.vf(q, nb_axes(P2) == 2)
V.ok(all(pli_ok(P2, *a_) for a_ in FO["y2_corrige"]["axes"]) and len(FO["y2_corrige"]["axes"]) == nb_axes(P2),
     f"y2 : la lettre H, repliée dans 1 440 directions : {nb_axes(P2)} axes (vertical et horizontal), tous deux tracés")

q = Q["y3"]
F3 = FO["y3_enonce"]
NB = {"aucun axe": 0, "un axe": 1, "deux axes": 2, "trois axes": 3}
compte3 = {k_: nb_axes(v_["P"]) for k_, v_ in F3.items()}
app = [[compte3[g_[-1]] == NB[d3] for d3 in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"y3 : axes recherchés dans toutes les directions : {compte3} ; appariement unique")
V.ok(all(len(FO["y3_corrige"][k_]["traits"]) == compte3[k_] and all(pli_ok(F3[k_]["P"], *t_) for t_ in FO["y3_corrige"][k_]["traits"]) for k_ in F3),
     "y3 : corrigé : chaque axe tracé est un vrai pli, et ils y sont tous")

q = Q["y4"]
F4 = FO["y4_enonce"]
gau, dro = F4["gauche"], F4["droite"]
V.vf(q, pli_ok(F4["P"], *F4["pli"]))
rot = [(gau[0][0] + dro[0][0] - p_[0], gau[0][1] + dro[0][1] - p_[1]) for p_ in dro]
cx, cy = sum(p_[0] for p_ in F4["P"]) / 4, sum(p_[1] for p_ in F4["P"]) / 4
dem = [(2 * cx - p_[0], 2 * cy - p_[1]) for p_ in dro]
V.ok(cles(dem) == cles(gau) and not pli_ok(F4["P"], *F4["pli"]) and nb_axes(F4["P"]) == 0
     and all(egal_ for egal_ in [abs((F4["pli"][1][0] - F4["pli"][0][0]) * (cy - F4["pli"][0][1]) - (F4["pli"][1][1] - F4["pli"][0][1]) * (cx - F4["pli"][0][0])) < 1e-9]),
     "y4 : le trait passe par le centre ; les deux parties sont pareilles (un demi-tour les échange) mais le pli ne marche pas ; aucun axe")

q = Q["y5"]
F5 = FO["y5_enonce"]
bons5 = {k_: pli_ok(F5["P"], *t_) for k_, t_ in F5["traits"].items()}


def juste_y5(c_):
    if c_.startswith("Aucun"):
        return not any(bons5.values())
    return bons5[int(c_.split()[-1])]


V.cle(q, [juste_y5(c_) for c_ in q["choix"]])
P5 = F5["P"]
diag = {k_ for k_, (a_, b_) in F5["traits"].items() if any(abs((b_[0] - a_[0]) * (p_[1] - a_[1]) - (b_[1] - a_[1]) * (p_[0] - a_[0])) < 1e-9 for p_ in P5)}
mil = [((P5[i_][0] + P5[(i_ + 1) % 4][0]) / 2, (P5[i_][1] + P5[(i_ + 1) % 4][1]) / 2) for i_ in range(4)]
par_milieux = {k_ for k_, (a_, b_) in F5["traits"].items() if sum(abs((b_[0] - a_[0]) * (m_[1] - a_[1]) - (b_[1] - a_[1]) * (m_[0] - a_[0])) < 1e-9 for m_ in mil) == 2}
V.ok(diag == {k_ for k_, v_ in bons5.items() if v_} and par_milieux == {k_ for k_, v_ in bons5.items() if not v_} and nb_axes(P5) == 2
     and len({round(math.dist(P5[i_], P5[(i_ + 1) % 4]), 9) for i_ in range(4)}) == 1,
     "y5 : losange (4 côtés égaux) ; traits 2 et 3 sur les diagonales (axes), traits 1 et 4 par les milieux des côtés (pas des axes)")

# ================================================================ quiz 2
V.titre("Quiz 2 : compléter, vérifier et corriger")


def sym_g(nom, p):
    """Symétrique d'un nœud du quadrillage par rapport à l'axe de la grille."""
    sens, k_ = GR[nom]["axe"]
    return (2 * k_ - p[0], p[1]) if sens == "v" else (p[0], 2 * k_ - p[1])


def dist_axe(nom, p):
    sens, k_ = GR[nom]["axe"]
    return abs(p[0] - k_) if sens == "v" else abs(p[1] - k_)


def dans(nom, p):
    return 0 <= p[0] <= GR[nom]["nc"] and 0 <= p[1] <= GR[nom]["nl"]


q = Q["z1"]
g1 = GR["z1_enonce"]["points"]
V.vf(q, sym_g("z1_enonce", g1["G"]) == g1["G’"])
n1 = int(re.search(r"\$(\d+)\$ carreaux", q["explication"]).group(1))
V.ok(dist_axe("z1_enonce", g1["G"]) == n1 and [n_ for c_, n_, k_ in GR["z1_corrige"]["nombres"]] == list(range(1, n1 + 1)) * 2,
     f"z1 : G’ recalculé : {sym_g('z1_enonce', g1['G'])} ; {n1} carreaux de chaque côté, numérotés dans le corrigé")

q = Q["z2"]
J = GR["z2_enonce"]["points"]["J"]
Jp = sym_g("z2_enonce", J)
dJ = dist_axe("z2_enonce", J)


def place_z2(c_):
    n_ = nombres(c_)[0]
    k_ = GR["z2_enonce"]["axe"][1]
    col = J[0] + (1 if "plus à droite" in c_ else 0)
    return (col, k_ - n_) if "sous" in c_ else (col, k_ + n_)


V.cle(q, [place_z2(c_) == Jp for c_ in q["choix"]])
V.ok(GR["z2_corrige"]["points"]["J’"] == Jp and dans("z2_enonce", Jp) and len({place_z2(c_) for c_ in q["choix"]}) == 4 and dJ == 3,
     f"z2 : J {J} à {dJ} carreaux au-dessus de l'axe ; J’ recalculé {Jp} ; quatre places différentes proposées")

q = Q["z3"]
g3 = GR["z3_corrige"]["points"]
e3 = q["etapes"]
V.ok(all(g3[k_ + "’"] == sym_g("z3_corrige", g3[k_]) and dans("z3_corrige", g3[k_ + "’"]) for k_ in "GHI")
     and "G" in e3[0] and "G’" in e3[1] and "H’ et I’" in e3[2] and e3[3].startswith("Relier") and "même ordre" in e3[3]
     and all(dist_axe("z3_corrige", g3[k_]) > 0 for k_ in "GHI"),
     "z3 : G’, H’, I’ recalculés nœud par nœud, dans le quadrillage ; étapes : compter, reporter, placer les autres, relier dans l'ordre")

q = Q["z4"]
N = GR["z4_enonce"]["points"]["N"]
X4 = GR["z4_enonce"]["croix"][0]
Np = sym_g("z4_enonce", N)
V.vf(q, X4 == Np)
V.ok(X4[1] == N[1] and (X4[0] - GR["z4_enonce"]["axe"][1]) * (N[0] - GR["z4_enonce"]["axe"][1]) < 0 and dist_axe("z4_enonce", X4) - dist_axe("z4_enonce", N) == 1
     and GR["z4_corrige"]["points"]["N’"] == Np and dist_axe("z4_enonce", N) == 2,
     f"z4 : la croix {X4} est du bon côté, sur la bonne ligne, mais à {dist_axe('z4_enonce', X4)} carreaux au lieu de {dist_axe('z4_enonce', N)} ; N’ recalculé {Np}")

q = Q["z5"]
dT, dZ = nombres(q["enonce"])[:2]
T5 = GR["z5_enonce"]["points"]["T"]
X5 = GR["z5_enonce"]["croix"][0]
Tp = sym_g("z5_enonce", T5)
V.saisies(q, sp.Integer(Tp[0] - X5[0]))
V.ok(dist_axe("z5_enonce", T5) == dT and dist_axe("z5_enonce", X5) == dZ and X5[1] == T5[1] and X5[0] > GR["z5_enonce"]["axe"][1]
     and GR["z5_corrige"]["points"]["T’"] == Tp and dans("z5_enonce", Tp) and q["refusees"] == [str(dT), str(dT + dZ)],
     f"z5 : T à {dT} carreaux, croix de Zoé à {dZ} ; T’ recalculé {Tp} : déplacement {Tp[0] - X5[0]} ; refusées : la distance de T, l'écart T-croix")

# ================================================================ données
V.titre("Données")
DON = ["La lettre H dessinée ici a deux axes", "le parallélogramme en deux parties de même forme", "Quatre traits numérotés passent par le centre de ce losange",
       "Le point G’ est le symétrique du point G", "symétrique du point J", "le triangle GHI", "Malik", r"Le point T est à $5$ carreaux à gauche de l'axe", "Zoé"]
DEJA = ["La lettre T a un axe vertical", "Noé", "Lina", "papillon", "4 axes", "triangle PQR"]
controle_donnees(DON, DEJA, "6 données des sources : la lettre T, Noé, Lina, le papillon, les 4 axes du carré, le triangle PQR")
controle_nombres()
interdits_enonces({"y1_enonce": ["axe"], "y2_enonce": ["axe"], "y3_enonce": ["axe", "3", "2", "1", "0"], "y4_enonce": ["axe"], "y5_enonce": ["axe"],
                   "z1_enonce": ["4"], "z2_enonce": ["3", "J’"], "z3_enonce": ["G’"], "z4_enonce": ["N’", "2", "3"], "z5_enonce": ["2", "T’"]})

# ================================================================ figures
fin_figures()
V.fin()
