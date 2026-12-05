# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Polygones et figures usuelles » (CM2, notion 304).

Côtés comptés sur la figure ; angles droits, parallèles et longueurs recalculés par les coordonnées ;
codes relus ; distances au centre comparées au rayon ; étapes de construction ; calculs refaits ; données
absentes des sources.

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
    """Ouverture (degrés) de l'angle de sommet o, de [op) à [oq)."""
    a = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]) - math.atan2(p[1] - o[1], p[0] - o[0])) % 360
    return min(a, 360 - a)


def egal(a, b, eps=1e-6):
    return abs(a - b) < eps


def para(p, q, r, s):
    """[pq] et [rs] parallèles (produit vectoriel nul)."""
    return abs((q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])) < 1e-6


def mesure_cm(t_):
    r"""« $8\ \text{cm}$ » -> Fraction."""
    return valeur("$" + re.sub(r"\\ \\text\{cm\}", "", t_.strip().strip("$")) + "$")


def angles_poly(P):
    n = len(P)
    return [ouv(P[i], P[i - 1], P[(i + 1) % n]) for i in range(n)]


def croisent(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


GE = FM.GEO
FO = FM.FORMES
scan_relations(8)

# ================================================================ quiz 1
V.titre("Quiz 1 : polygones, codes et triangles")
q = Q["g1"]
P1 = FO["g1_corrige"]["sommets"]
n1 = len(P1)
simple = not any(croisent(P1[i], P1[(i + 1) % n1], P1[j], P1[(j + 1) % n1]) for i in range(n1) for j in range(i + 2, n1) if (j + 1) % n1 != i)
aire2 = sum(P1[i][0] * P1[(i + 1) % n1][1] - P1[(i + 1) % n1][0] * P1[i][1] for i in range(n1))
rentrants = [i for i in range(n1) if ((P1[i][0] - P1[i - 1][0]) * (P1[(i + 1) % n1][1] - P1[i][1]) - (P1[i][1] - P1[i - 1][1]) * (P1[(i + 1) % n1][0] - P1[i][0])) * aire2 < 0]
V.cle(q, [n1 == 5, n1 == 4, n1 == 6, not simple])
V.ok(simple and len(rentrants) == 1 and FO["g1_enonce"] == FO["g1_corrige"] and all(not egal(P1[i][1], P1[(i + 1) % n1][1]) for i in range(n1)),
     "g1 : contour fermé de 5 segments, sans croisement, un seul sommet rentrant (le creux), aucun côté horizontal (figure tournée)")
V.ok(len([t_ for t_ in textes(FIG["g1_corrige"]) if re.fullmatch(r"\$\d\$", t_)]) == n1, "g1 : les 5 côtés sont numérotés sur le corrigé")

q = Q["g2"]
F2 = FO["g2_corrige"]
(v0, v1), (u0, u1), (w0, w1) = F2["v"], F2["u"], F2["w"]
perp_u = egal(ouv((u0[0], 0), v1, u1), 90)
perp_w = egal(ouv((w0[0], 0), v1, w1), 90)
V.vf(q, perp_u and perp_w and para(u0, u1, w0, w1))
V.ok(perp_u and perp_w and not para(u0, u1, v0, v1) and len(GE["g2_corrige"]["droits"]) == 2, "g2 : u et w coupent v à angle droit (recalculé) ; u // w")

q = Q["g3"]
POUVOIR = {"L'équerre": {"angle droit"}, "La règle et l'équerre que l'on fait glisser": {"parallèles"},
           "Le compas": {"comparer"}, "La règle graduée": {"mesurer", "comparer avec mesure"}}
BESOIN = ["angle droit", "parallèles", "comparer", "mesurer"]
app = [[b_ in POUVOIR[d_] for d_ in q["droite"]] for b_ in BESOIN]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "g3 : chaque contrôle n'a qu'un instrument qui convient (appariement unique)")
T3 = FM.TABLEAUX["g3_corrige"]
V.ok([l_[1] for l_ in T3[1:]] == ["équerre", "règle et équerre", "compas", "règle graduée"]
     and all(d_.lower().endswith(l_[1]) for d_, l_ in zip(q["droite"], T3[1:]) if l_[1] != "règle et équerre"),
     "g3 : le tableau du corrigé reprend les quatre instruments dans l'ordre des contrôles")

q = Q["g4"]
lg4 = dict(re.findall(r"\$(\w\w) = (\d+)" + BS * 2 + r" " + BS * 2 + r"text\{cm\}\$", q["enonce"]))
lg4 = {k_: int(v_) for k_, v_ in lg4.items()}
egaux = [k_ for k_ in lg4 if list(lg4.values()).count(lg4[k_]) == 2]
commun = set(egaux[0]) & set(egaux[1])
V.vf(q, commun == {q["enonce"].rstrip(".$").split("$")[-1]})
F4 = FO["g4_corrige"]
k4 = F4["echelle"]
V.ok(lg4 == {"UV": 8, "VW": 8, "UW": 11} and commun == {"V"} and egal(math.dist(F4["U"], F4["V"]), 8 * k4) and egal(math.dist(F4["V"], F4["W"]), 8 * k4)
     and egal(math.dist(F4["U"], F4["W"]), 11 * k4), "g4 : UV = VW = 8 cm (sommet commun V), UW = 11 cm ; triangle dessiné à l'échelle")

q = Q["g5"]
G_, H_, I_ = FO["g5_corrige"]["G"], FO["g5_corrige"]["H"], FO["g5_corrige"]["I"]
aH, aG, aI = ouv(H_, G_, I_), ouv(G_, H_, I_), ouv(I_, G_, H_)
iso = egal(math.dist(H_, G_), math.dist(H_, I_))
V.cle(q, [egal(aH, 90), iso, egal(math.dist(G_, I_), math.dist(H_, G_)), egal(aG, aI), para(G_, H_, H_, I_)])
V.ok(FO["g5_enonce"] == FO["g5_corrige"] and GE["g5_enonce"]["droits"] == [(G_, H_, I_)] and len(GE["g5_enonce"]["ticks"]) == 2
     and not egal(FM.direc(G_, H_) % 90, 0), "g5 : codes de l'énoncé = angle droit en H et deux côtés égaux ; triangle tourné")

# ================================================================ quiz 2
V.titre("Quiz 2 : quadrilatères, cercle et constructions")
q = Q["h1"]
K_, L_, M_, N_ = (FO["h1_corrige"][c_] for c_ in "KLMN")
A1 = angles_poly([K_, L_, M_, N_])
droits = sum(egal(a_, 90) for a_ in A1)
cotes = [math.dist(K_, L_), math.dist(L_, M_), math.dist(M_, N_), math.dist(N_, K_)]
trap = para(K_, L_, N_, M_) != para(L_, M_, K_, N_)
V.cle(q, [trap and droits == 2, droits == 4, len({round(c_, 6) for c_ in cotes}) == 1, droits == 4 and len({round(c_, 6) for c_ in cotes}) == 1])
V.ok(trap and [egal(a_, 90) for a_ in A1] == [True, False, False, True] and FO["h1_enonce"] == FO["h1_corrige"]
     and len(GE["h1_enonce"]["droits"]) == 2 and "Stealth" not in FIG["h1_enonce"],
     "h1 : une seule paire de côtés parallèles (KL et NM), angles droits en K et en N seulement (recalculés)")

q = Q["h2"]
F2_ = FO["h2_corrige"]
rayon2 = mesure_cm(formules(q["enonce"])[1])
dist2 = mesure_cm(formules(q["enonce"])[3])
V.vf(q, dist2 == rayon2 and dist2 <= rayon2)
V.ok(egal(math.dist(F2_["E"], F2_["F"]), F2_["r"]) and egal(F2_["r"], rayon2 * F2_["echelle"]), "h2 : F dessiné sur le cercle, rayon de 5 cm à l'échelle")

q = Q["h3"]
F3 = FO["h3_corrige"]
X_, Y_, Z_ = F3["X"], F3["Y"], F3["Z"]
V.ok(egal(math.dist(X_, Z_), math.dist(X_, Y_)) and egal(math.dist(Y_, Z_), math.dist(X_, Y_)) and egal(math.dist(X_, Y_), 7 * F3["echelle"])
     and all(lo_ < FM.direc(c_, Z_) < hi_ and egal(r_, math.dist(c_, Z_)) for c_, r_, lo_, hi_ in F3["arcs"]),
     "h3 : Z est sur les deux arcs (même écartement XY) ; XZ = YZ = XY = 7 cm à l'échelle")
V.ok([" ".join(e_.split()[:2]) for e_ in q["etapes"]] == ["Tracer le", "Écarter le", "Tracer un", "Nommer $Z$", "Tracer $[XZ]$"]
     and "longueur $XY" in q["etapes"][1], "h3 : l'écartement se prend sur [XY], donc après son tracé ; Z après les arcs ; ordre unique")

q = Q["h4"]
diam4 = mesure_cm(formules(q["enonce"])[0])
d4 = mesure_cm(formules(q["enonce"])[1])
V.vf(q, d4 <= diam4 / 2)
F4_ = FO["h4_corrige"]
V.ok(diam4 / 2 == 9 and d4 > 9 and d4 < diam4 and egal(F4_["r"], 9 * F4_["echelle"]) and egal(math.dist(F4_["centre"], F4_["point"]), 11 * F4_["echelle"]),
     "h4 : rayon 9 cm ; le point à 11 cm est dessiné hors du disque (piège : 11 < 18)")

q = Q["h5"]
r5 = valeur("$" + formules(q["enonce"])[0].split(BS)[0] + "$")
V.saisies(q, sp.Integer(int(3 * 2 * r5)))
F5 = FO["h5_corrige"]
Lb, lb = F5["boite"]
C5 = F5["centres"]
V.ok(egal(C5[0][0], F5["r"]) and egal(Lb - C5[-1][0], F5["r"]) and all(egal(math.dist(a_, b_), 2 * F5["r"]) for a_, b_ in zip(C5, C5[1:]))
     and egal(lb, 2 * F5["r"]) and egal(Lb, 21 * F5["echelle"]) and FO["h5_enonce"] == F5,
     "h5 : jetons tangents entre eux et aux bords, boîte de 21 cm à l'échelle")
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [3 * r5, 2 * r5], "h5 : refusées = trois rayons (10,5), un seul diamètre (7)")

interdits_enonces({"g1_enonce": ["5", "pentagone"], "g5_enonce": ["rectangle", "isocèle"], "h1_enonce": ["trapèze", "rectangle"],
                   "h5_enonce": ["21", "7"]})

# ================================================================ données
V.titre("Données")
DON = [r"$UV = 8\ \text{cm}$", r"$UW = 11\ \text{cm}$", r"$18\ \text{cm}$", r"$11\ \text{cm}$", r"$3{,}5\ \text{cm}$", r"jetons", r"$XYZ$",
       r"$KLMN$", r"$GHI$", r"$u$ et $w$"]
DEJA = [r"Sami", r"EFGH", r"$RS=4$", r"cahier", r"$ST=6$"]
controle_donnees(DON, DEJA, "Sami, EFGH, RS = 4, cahier, ST = 6")
DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
