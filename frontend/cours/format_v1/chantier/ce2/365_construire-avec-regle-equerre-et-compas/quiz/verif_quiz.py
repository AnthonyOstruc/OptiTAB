# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire avec règle, équerre et compas » (CE2, notion 365).

coin de l'équerre au point et bords perpendiculaires ; milieux à égale distance ; distances au centre ; déplacements recomptés ; sommet mal placé retrouvé ; rectangle et cercle passant par un sommet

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
scan_relations(4)
GE = FM.GEO
FO = FM.FORMES


def ouv(o, p, q):
    """Ouverture (degrés) de l'angle de sommet o, entre [op) et [oq)."""
    a = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]) - math.atan2(p[1] - o[1], p[0] - o[0])) % 360
    return min(a, 360 - a)


def egal(a, b, eps=1e-6):
    return abs(a - b) < eps


def d_(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def sur_segment(p, a, b):
    return egal(d_(a, p) + d_(p, b), d_(a, b))


def equerre_ok(tri, point, vers):
    """Coin droit de l'équerre exactement sur le point, un bord le long de [point vers)."""
    o_, e1, e2 = tri
    return egal(d_(o_, point), 0) and egal(ouv(o_, e1, e2), 90) and ouv(o_, e1, vers) < 1e-6


def trace_ok(F, vers):
    """Trait tracé le long de l'autre bord de l'équerre : même direction, plus long que le bord, perpendiculaire."""
    p_, t_ = F["trace"]
    o_, e1, e2 = F["equerre"]
    return egal(d_(p_, o_), 0) and ouv(p_, e2, t_) < 1e-6 and d_(p_, t_) > d_(o_, e2) and egal(ouv(p_, vers, t_), 90)


V.ok(GE and all(egal(ouv(b_, a_, c_), 90) for g_ in GE.values() for a_, b_, c_ in g_["droits"]),
     "chaque petit carré code un angle vraiment droit (recalculé)")

# ================================================================ quiz 1
V.titre("Quiz 1 : instruments, milieu et cercle")
q = Q["u1"]
V.cle(q, ["coin de l'équerre" in c_ for c_ in q["choix"]])
F1 = FO["u1_corrige"]
s0, s1 = F1["segment"]
V.ok(sur_segment(F1["point"], s0, s1) and 0 < d_(s0, F1["point"]) < d_(s0, s1) and equerre_ok(F1["equerre"], F1["point"], s1) and trace_ok(F1, s1),
     "u1 : coin de l'équerre sur un point du segment, un bord le long du segment ; trait vert le long de l'autre bord, perpendiculaire")

q = Q["u2"]
F2 = FO["u2_enonce"]
E_, F_ = F2["segment"]
d0, d1 = F2["droite"]
points2 = [(float(x_), float(y_)) for x_, y_ in re.findall(r"\\fill\[otNavy\] \(([-\d.]+),([-\d.]+)\) circle", FIG["u2_enonce"])]
bouts_segment = sorted(points2) == sorted([E_, F_])
bouts_droite = [p_ for p_ in points2 if egal(d_(p_, d0), 0, 1e-3) or egal(d_(p_, d1), 0, 1e-3)]
V.vf(q, bouts_segment and not bouts_droite)
V.ok(d0[0] < E_[0] and d1[0] > F_[0] and "(d)" in "".join(textes(FIG["u2_enonce"])) and FIG["u2_corrige"].count("Stealth") >= 4,
     "u2 : E et F marqués aux bouts du segment ; la droite (d), sans bout marqué, dépasse des deux côtés ; corrigé : elle continue (flèches)")

q = Q["u3"]
L3 = [nombres(g_)[0] for g_ in q["gauche"]]
M3 = [nombres(t_)[0] for t_ in q["droite"]]
app = [[2 * m_ == l_ for m_ in M3] for l_ in L3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(L3)) == 4,
     f"u3 : moitiés recalculées {[l_ // 2 for l_ in L3]} ; appariement unique")
F3 = FO["u3_corrige"]
noms3 = [re.search(r"\[(\w\w)\]", g_).group(1) for g_ in q["gauche"]]
t3 = textes(FIG["u3_corrige"])
V.ok([s_[0] for s_ in F3["segments"]] == noms3
     and all(egal(d_(p_, q_), l_ * F3["echelle"]) and egal(d_(p_, m_), d_(m_, q_)) and sur_segment(m_, p_, q_)
             and t3.count(f"${l_ // 2}$ cm") == 2 * L3.count(l_) for (n_, p_, q_, m_), l_ in zip(F3["segments"], L3)),
     "u3 : segments à l'échelle, milieu à égale distance des deux bouts, chaque moitié cotée")

q = Q["u4"]
D4, E4 = nombres(q["enonce"])
V.vf(q, E4 == D4 / 2)
F4 = FO["u4_corrige"]
V.ok(egal(d_(F4["pointe"], F4["centre"]), 0) and egal(d_(F4["mine"], F4["centre"]), F4["r"]) and egal(F4["r"] / F4["echelle"], D4 / 2)
     and f"${D4 // 2}$ cm" in textes(FIG["u4_corrige"]),
     f"u4 : compas : pointe sèche au centre, mine sur le cercle ; écart = rayon = {D4 // 2} cm, à l'échelle")

q = Q["u5"]
R5, Y5, Z5 = nombres(q["enonce"])[:3]


def juste_u5(c_):
    n_ = nombres(c_)
    if "[TW]" in c_:
        return n_[0] == R5
    if "point Y" in c_:
        return (Y5 < R5) == ("intérieur" in c_)
    if "point Z" in c_:
        return (Z5 > R5) == ("extérieur" in c_)
    if "diamètre" in c_:
        return n_[0] == 2 * R5
    if "compas" in c_:
        return n_[0] == R5
    raise ValueError(c_)


V.cle(q, [juste_u5(c_) for c_ in q["choix"]])
F5 = FO["u5_corrige"]
T5, e5 = F5["centre"], F5["echelle"]
V.ok(egal(F5["r"], R5 * e5) and egal(d_(T5, F5["W"]), R5 * e5) and egal(d_(T5, F5["Y"]), Y5 * e5) and egal(d_(T5, F5["Z"]), Z5 * e5),
     f"u5 : à l'échelle, W sur le cercle, Y à {Y5} cm (dedans), Z à {Z5} cm (dehors) du centre T")

# ================================================================ quiz 2
V.titre("Quiz 2 : construire et reproduire")
q = Q["v1"]
G1 = FO["v1_enonce"]
V.vf(q, equerre_ok(G1["equerre"], G1["K"], G1["L"]))
G1c = FO["v1_corrige"]
V.ok(G1c["equerre"] == G1["equerre"] and trace_ok(G1c, G1c["L"]) and GE["v1_corrige"]["droits"] == [(G1c["L"], G1c["K"], G1c["trace"][1])],
     "v1 : coin de l'équerre en K, un bord sur [KL] ; corrigé : trait le long de l'autre bord, angle droit codé en K")

q = Q["v2"]
G2 = FO["v2_enonce"]
DX2, DY2 = G2["T"][0] - G2["S"][0], G2["T"][1] - G2["S"][1]


def deplacement(c_):
    m_ = re.fullmatch(r"\$(\d+)\$ carreaux vers la (droite|gauche)(?:, puis \$(\d+)\$ vers le (haut|bas))?", c_)
    x_ = int(m_[1]) * (1 if m_[2] == "droite" else -1)
    y_ = int(m_[3] or 0) * (1 if m_[4] == "haut" else -1)
    return x_, y_


V.cle(q, [deplacement(c_) == (DX2, DY2) for c_ in q["choix"]])
V.ok(all(isinstance(v_, int) for v_ in G2["S"] + G2["T"]) and 0 < G2["S"][0] < G2["T"][0] < FM.NC2 and 0 < G2["S"][1] < G2["T"][1] < FM.NL2
     and len({deplacement(c_) for c_ in q["choix"]}) == 4,
     f"v2 : S et T sur des nœuds du quadrillage ; déplacement recompté : {DX2} à droite, {DY2} vers le haut ; choix tous différents")
nums2 = [int(t_[1]) for t_ in textes(FIG["v2_corrige"]) if re.fullmatch(r"\$\d\$", t_)]
V.ok(nums2 == list(range(1, DX2 + 1)) + list(range(1, DY2 + 1)), f"v2 : corrigé : les {DX2} + {DY2} carreaux sont numérotés un à un")

q = Q["v3"]
L_, l_ = nombres(q["enonce"])
P3 = FO["v3_corrige"]["sommets"]
e3 = q["etapes"]
V.ok(all(egal(ouv(P3[i_], P3[i_ - 1], P3[(i_ + 1) % 4]), 90) for i_ in range(4)) and egal(d_(P3[0], P3[1]), L_ * FO["v3_corrige"]["echelle"])
     and egal(d_(P3[0], P3[3]), l_ * FO["v3_corrige"]["echelle"]) and len(GE["v3_corrige"]["droits"]) == 4,
     f"v3 : rectangle UVWX construit (4 angles droits recalculés), {L_} cm sur {l_} cm à l'échelle")
V.ok(f"[UV]$ de ${L_}$ cm" in e3[0] and "angle droit en $U$" in e3[1] and "$V$" in e3[1] and f"${l_}$ cm" in e3[2] and "$X$ et $W$" in e3[2]
     and e3[3].startswith("Relier") and "contrôler" in e3[3],
     "v3 : étapes : [UV], angles droits en U et V, report de la largeur (X au-dessus de U, W au-dessus de V), relier et contrôler")

q = Q["v4"]
G4 = FO["v4_enonce"]


def bonds(P):
    return [(P[i_ + 1][0] - P[i_][0], P[i_ + 1][1] - P[i_][1]) for i_ in range(len(P) - 1)]


MOD, COP = G4["modele"], G4["copie"]
V.vf(q, bonds(MOD) == bonds(COP) and len(MOD) == len(COP))
faux = [i_ for i_ in range(4) if MOD[i_] != COP[i_]]
ex4 = q["explication"]


def lus(t_):
    """Déplacements écrits dans le corrigé : « a carreaux à droite et b vers le haut ; puis c à gauche et d vers le haut… »."""
    out = []
    for a_, sx, b_, sy in re.findall(r"\$(\d+)\$ (?:carreaux )?à (droite|gauche) et \$(\d+)\$ vers le (haut|bas)", t_):
        out.append((int(a_) * (1 if sx == "droite" else -1), int(b_) * (1 if sy == "haut" else -1)))
    return out


V.ok(faux == [2] and COP[2][1] - MOD[2][1] == -1 and COP[2][0] == MOD[2][0] and lus(ex4.split("\n")[0]) == bonds(MOD)
     and bonds(COP)[1] == (-1, 2) and "troisième sommet" in ex4 and "un carreau trop bas" in ex4,
     f"v4 : déplacements du modèle {bonds(MOD)} relus dans le corrigé ; seul le troisième sommet de la copie diffère, un carreau trop bas")

q = Q["v5"]
L5, l5 = nombres(q["enonce"])[:2]
G5 = FO["v5_enonce"]
U5, V5, W5, X5 = G5["sommets"]
V.saisies(q, sp.Integer(2 * l5))
V.ok(all(egal(ouv(G5["sommets"][i_], G5["sommets"][i_ - 1], G5["sommets"][(i_ + 1) % 4]), 90) for i_ in range(4))
     and egal(d_(U5, V5), L5 * G5["echelle"]) and egal(d_(U5, X5), l5 * G5["echelle"]) and egal(G5["r"], d_(U5, X5)) and G5["centre"] == U5
     and q["refusees"] == [str(l5), str(2 * L5)],
     f"v5 : rectangle {L5} × {l5} à l'échelle ; cercle de centre U passant par X : rayon {l5} ; refusées : le rayon, deux longueurs")
B5, X5c = FO["v5_corrige"]["diametre"]
V.ok(egal(d_(B5, X5c), 2 * G5["r"]) and sur_segment(U5, B5, X5c), "v5 : le diamètre du corrigé passe par le centre U et vaut deux rayons")

# ================================================================ données
V.titre("Données")
DON = [r"segment $[EF]$, mais pas la droite $(d)$", r"$[GH]$ de $12$ cm", r"$[JK]$ de $16$ cm", r"$[LN]$ de $14$ cm", r"$[RS]$ de $18$ cm",
       r"cercle de diamètre $14$ cm", r"Le cercle de centre T a un rayon de $6$ cm", r"sur le segment $[KL]$", r"du point S au point T",
       r"rectangle UVWX de $9$ cm sur $4$ cm", r"Lina a reproduit le modèle", r"cercle de centre U qui passe par X"]
DEJA = ["carré ABCD de côté 6 cm", "rectangle ABCD de longueur 7 cm", "rectangle EFGH de 4 carreaux", "rayon de 4 cm", "rayon 3 cm", "rayon 5 cm"]
controle_donnees(DON, DEJA, "6 données des sources : carré ABCD de côté 6 cm, rectangle EFGH de 4 carreaux, rayon de 4 cm…")
controle_nombres()
interdits_enonces({"u2_enonce": ["mesur", "continue", "fin"], "v1_enonce": ["droit", "bien"], "v2_enonce": ["3", "2", "droite", "haut"],
                   "v4_enonce": ["juste", "faux", "erreur", "bas"], "v5_enonce": ["8", "diamètre", "rayon"]})

# ================================================================ figures
fin_figures()
V.fin()
