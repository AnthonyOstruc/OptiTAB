# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Triangles et quadrilatères » (CM1, notion 327).

Vérifications : diagonales recalculées d'après le contour, nom du pentagone relu comme un parcours du contour,
nature des triangles relue sur les codes et contrôlée sur les longueurs et les angles réels, bords droits ou courbes,
construction au compas recalculée (rayons, angles à la base, périmètre), angles et côtés des quadrilatères recalculés,
contour de l'assemblage recalculé à l'échelle.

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
# ---------------------------------------------------------------- outils propres au quiz 327
scan_relations(4)
OB = FM.OBJ
GE = FM.GEO
EPS = 1e-9


def ang(o, p, q):
    """Angle géométrique de sommet o entre [op) et [oq), en degrés (0 à 180)."""
    a_ = (FM.direc(o, q) - FM.direc(o, p)) % 360
    return min(a_, 360 - a_)


def dec(t_):
    return [val(x_) for x_ in re.findall(r"\d+(?:\{,\}\d+)?", t_)]


def convexe(P):
    sg = []
    for k_ in range(len(P)):
        a_, b_, c_ = P[k_], P[(k_ + 1) % len(P)], P[(k_ + 2) % len(P)]
        sg.append((b_[0] - a_[0]) * (c_[1] - b_[1]) - (b_[1] - a_[1]) * (c_[0] - b_[0]) > 0)
    return all(sg) or not any(sg)


def paires(t_):
    return {frozenset(m_) for m_ in re.findall(r"\[(\w)(\w)\]", t_)}


# ================================================================ quiz 1
V.titre("Quiz 1 : polygones et triangles")
q = Q["f1"]
O1 = OB["f1_enonce"]
nom1 = O1["ordre"]
P1 = [O1["pts"][c_] for c_ in nom1]
cotes1 = {frozenset((nom1[k_], nom1[(k_ + 1) % 4])) for k_ in range(4)}
diag1 = {frozenset((nom1[0], nom1[2])), frozenset((nom1[1], nom1[3]))}
V.cle(q, [paires(c_) == diag1 for c_ in q["choix"]])
V.ok(convexe(P1) and nom1 in q["enonce"] and OB["f1_corrige"] == O1 and all(paires(c_) <= cotes1 | diag1 for c_ in q["choix"])
     and sum(paires(c_) <= cotes1 for c_ in q["choix"]) == 3,
     "f1 : PRST convexe, dans l'ordre du contour ; diagonales [PS] et [RT] ; les trois pièges sont des paires de côtés")

q = Q["f2"]
O2 = OB["f2_enonce"]
ct = O2["contour"]
nm = re.search(r"\$([A-Z]{5})\$", q["enonce"]).group(1)
parcours = {ct[k_:] + ct[:k_] for k_ in range(5)} | {(ct[::-1])[k_:] + (ct[::-1])[:k_] for k_ in range(5)}
V.vf(q, nm in parcours)
V.ok(convexe(O2["pts"]) and sorted(nm) == sorted(ct) and nm != ct and OB["f2_corrige"] == O2,
     f"f2 : pentagone convexe de contour {ct} ; {nm} = même contour lu à partir de G")

q = Q["f3"]
T3 = OB["f3_enonce"]


def nature_tri(T):
    P = T["pts"]
    L_ = {frozenset((i_, j_)): FM.dist(P[i_], P[j_]) for i_ in range(3) for j_ in range(i_ + 1, 3)}
    codes = {frozenset(e_) for e_ in T["egaux"]}
    # les côtés codés égaux le sont vraiment, les autres non (codes complets)
    ok_l = all(abs(L_[a_] - L_[b_]) < 1e-9 for a_ in codes for b_ in codes) and \
        all(abs(L_[a_] - L_[b_]) > .1 for a_ in L_ for b_ in L_ if a_ != b_ and not (a_ in codes and b_ in codes))
    angs = [ang(P[k_], P[(k_ + 1) % 3], P[(k_ + 2) % 3]) for k_ in range(3)]
    ok_a = all((abs(a_ - 90) < 1e-9) == (k_ == T["droit"]) for k_, a_ in enumerate(angs)) and \
        all(abs(a_ - 90) > 8 for k_, a_ in enumerate(angs) if k_ != T["droit"])
    n_eg = len(codes) if len(codes) == 3 else (2 if len(codes) == 2 else 0)
    if n_eg == 3:
        nat = "équilatéral"
    elif T["droit"] is not None:
        nat = "rectangle et isocèle" if n_eg == 2 else "rectangle, sans côtés égaux"
    else:
        nat = "isocèle, sans angle droit" if n_eg == 2 else "quelconque"
    return nat, ok_l and ok_a


nats = [nature_tri(T) for T in T3]
app = [[nats[i_][0] == d_ for d_ in q["droite"]] for i_ in range(4)]
V.ok(all(n_[1] for n_ in nats) and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and q["gauche"] == [r"le triangle $%d$" % (k_ + 1) for k_ in range(4)],
     f"f3 : natures relues sur les codes {[n_[0] for n_ in nats]}, codes conformes aux longueurs et aux angles réels ; appariement unique")
V.ok([(T["egaux"], T["droit"]) for T in OB["f3_corrige"]] == [(T["egaux"], T["droit"]) for T in T3]
     and len(GE["f3_enonce"]["ticks"]) == 7 and len(GE["f3_enonce"]["droits"]) == 2,
     "f3 : 7 traits de codage et 2 angles droits codés, les mêmes dans le corrigé")

q = Q["f4"]
O4 = OB["f4_enonce"]
V.vf(q, len(O4["bords"]) == 4 and all(b_ == "segment" for b_ in O4["bords"]))
V.ok(O4["bords"].count("arc") == 1 and O4["fleche"] >= .5 and "quatre bords" in q["enonce"],
     "f4 : quatre bords dont un arc nettement courbé (flèche de 0,6 unité) : pas un polygone")

q = Q["f5"]
O5 = OB["f5_corrige"]
ub, bs = dec(q["enonce"])[:2]
us = ub
B5, S5, U5, k5 = O5["B"], O5["S"], O5["U"], O5["echelle"]
V.ok(ub == us and abs(FM.dist(U5, B5) - float(ub) * k5) < EPS and abs(FM.dist(U5, S5) - float(us) * k5) < EPS
     and abs(FM.dist(B5, S5) - float(bs) * k5) < EPS and abs(O5["rayon"] - float(ub) * k5) < EPS,
     "f5 : triangle construit à l'échelle : BS = 5,5 cm, arcs de rayon 4,5 cm se coupant en U")
aB, aS, aU = ang(B5, S5, U5), ang(S5, B5, U5), ang(U5, B5, S5)
choix5 = q["choix"]
V.cle(q, [choix5[0].count("[BS]") == 1 and dec(choix5[0]) == [bs],
          abs(float(dec(choix5[1])[0]) - O5["rayon"] / k5) < EPS,
          abs(aB - aS) < EPS, abs(aU - aB) < EPS,
          dec(choix5[4])[0] == ub + us + bs])
V.ok(abs(aU - aB) > 10 and abs(aU - 90) > 10 and len(GE["f5_corrige"]["ticks"]) == 2,
     f"f5 : angles à la base {aB:.1f}° et {aS:.1f}°, angle au sommet {aU:.1f}° ; périmètre {float(ub + us + bs)} cm")

# ================================================================ quiz 2
V.titre("Quiz 2 : quadrilatères et constructions")
q = Q["g1"]
P_g1 = OB["g1_enonce"]["pts"]
cot = [FM.dist(P_g1[k_], P_g1[(k_ + 1) % 4]) for k_ in range(4)]
an = [ang(P_g1[k_], P_g1[k_ - 1], P_g1[(k_ + 1) % 4]) for k_ in range(4)]
codes_ok = len(GE["g1_enonce"]["ticks"]) == 4 and len(GE["g1_enonce"]["droits"]) == 4
V.vf(q, codes_ok and max(cot) - min(cot) < EPS and all(abs(a_ - 90) < EPS for a_ in an))
V.ok(abs(FM.direc(P_g1[0], P_g1[1]) % 90 - 45) < EPS and len(GE["g1_corrige"]["droits"]) == 8,
     "g1 : carré tourné de 45° (posé sur une pointe), 4 côtés et 4 angles droits codés ; le corrigé le montre aussi redressé")

q = Q["g2"]
L2 = OB["g2_enonce"]["pts"]
aL, aU2 = ang(L2["L"], L2["U"], L2["E"]), ang(L2["U"], L2["L"], L2["N"])
aN, aE = ang(L2["N"], L2["U"], L2["E"]), ang(L2["E"], L2["N"], L2["L"])
cot2 = [FM.dist(L2[a_], L2[b_]) for a_, b_ in ("LU", "UN", "NE", "EL")]
dLU, dNE = FM.direc(L2["L"], L2["U"]), FM.direc(L2["N"], L2["E"])
V.cle(q, [abs(aL - aN) < EPS, abs(aL - aU2) < EPS, all(abs(a_ - 90) < EPS for a_ in (aL, aU2, aN, aE)),
          abs((dLU - dNE) % 180 - 90) < EPS])
V.ok(max(cot2) - min(cot2) < EPS and abs((dLU - dNE) % 180) < EPS and len(GE["g2_enonce"]["ticks"]) == 4,
     f"g2 : losange LUNE (4 côtés égaux codés) ; angles {aL:.0f}°, {aU2:.0f}°, {aN:.0f}°, {aE:.0f}° ; [LU] // [NE]")

q = Q["g3"]
O3 = OB["g3_corrige"]
R3, k3 = O3["pts"], O3["echelle"]
lg, lr = dec(q["enonce"])
V.ok(abs(FM.dist(R3["M"], R3["I"]) - float(lg) * k3) < EPS and abs(FM.dist(R3["I"], R3["E"]) - float(lr) * k3) < EPS
     and abs(FM.dist(R3["M"], R3["L"]) - float(lr) * k3) < EPS
     and all(abs(ang(R3[b_], R3[a_], R3[c_]) - 90) < EPS for a_, b_, c_ in ("LMI", "MIE", "IEL", "ELM")),
     "g3 : rectangle MIEL de 9 cm sur 2,5 cm à l'échelle, quatre angles droits")
adj = {frozenset(p_) for p_ in ("MI", "IE", "EL", "LM")}
pl = re.findall(r"\$(\w)\$ à \$2\{,\}5\$ cm de \$(\w)", q["etapes"][2])
V.ok(len(pl) == 2 and all(frozenset(p_) in adj for p_ in pl) and "[MI]" in q["etapes"][0] and "$9$" in q["etapes"][0]
     and "[EL]" in q["etapes"][3] and q["etapes"][-1].startswith("Contrôler") and "même côté" in q["etapes"][2],
     f"g3 : E et L placés à côté de leurs voisins dans le contour MIEL {pl} ; ordre : côté, perpendiculaires, report, fermeture, contrôle")

q = Q["g4"]
P4 = OB["g4_enonce"]["pts"]
cot4 = [FM.dist(P4[k_], P4[(k_ + 1) % 4]) for k_ in range(4)]
an4 = [ang(P4[k_], P4[k_ - 1], P4[(k_ + 1) % 4]) for k_ in range(4)]
V.vf(q, max(cot4) - min(cot4) < EPS and all(abs(a_ - 90) < EPS for a_ in an4))
V.ok(len(GE["g4_enonce"]["ticks"]) == 4 and not GE["g4_enonce"]["droits"] and min(abs(a_ - 90) for a_ in an4) >= 10,
     f"g4 : losange aux angles {sorted(round(a_) for a_ in an4)} : aucun angle droit codé ni réel")

q = Q["g5"]
O5b = OB["g5_enonce"]
Lr, lr5 = dec(q["enonce"])[:2]
k5b = O5b["echelle"]
A5, B5b, C5, D5 = O5b["rect"]
T5 = O5b["T"]
V.ok(abs(FM.dist(A5, B5b) - float(Lr) * k5b) < EPS and abs(FM.dist(B5b, C5) - float(lr5) * k5b) < EPS
     and abs(FM.dist(D5, T5) - FM.dist(D5, C5)) < EPS and abs(FM.dist(C5, T5) - FM.dist(D5, C5)) < EPS and T5[1] > C5[1],
     "g5 : rectangle 5 cm sur 3,5 cm, triangle équilatéral sur [DC] (5 cm) à l'extérieur")
cont = O5b["contour"]
per = sum(FM.dist(cont[k_], cont[(k_ + 1) % 5]) for k_ in range(5)) / k5b
V.saisies(q, sp.Integer(round(per)))
V.ok(abs(per - round(per)) < 1e-9 and q["refusees"] == [str(int(2 * (Lr + lr5))), str(int(2 * (Lr + lr5) + 2 * Lr)), str(int(2 * (Lr + lr5) + 3 * Lr))],
     f"g5 : contour recalculé = {per:.6f} cm ; refusées : rectangle seul (17), sans retirer le côté commun (27), deux périmètres (32)")

interdits_enonces({"f1_enonce": ["[PS]", "[RT]", "diagonale"], "f2_enonce": ["GUEVA", "départ"],
                   "f3_enonce": ["isocèle", "rectangle", "équilatéral"], "f4_enonce": ["courbe", "polygone"],
                   "g1_enonce": ["carré"], "g2_enonce": ["opposés", "égaux"], "g4_enonce": ["losange", "équerre"],
                   "g5_enonce": ["22", "contour", "commun"]})

# ================================================================ données
V.titre("Données")
DON = [r"$PRST$", r"$GUEVA$", r"$BUS$", r"$4{,}5$ cm", r"$5{,}5$ cm", r"$14{,}5$ cm", r"$LUNE$", r"$MIEL$", r"$9$ cm",
       r"$2{,}5$ cm", r"$3{,}5$ cm"]
DEJA = [r"ABCD", r"EFGH", r"KLMN", r"MNP", r"KLM", r"UVW", r"$6$ cm", r"$4$ cm"]
controle_donnees(DON, DEJA, "ABCD, EFGH, KLMN, MNP, KLM, UVW, 6 cm, 4 cm")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
