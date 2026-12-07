# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer et mesurer des aires » (6e, notion 137).

Aires, périmètres et conversions recalculés en fractions exactes à partir des nombres et des unités écrits dans les
énoncés ; morceaux découpés et recollés comparés ; pavages contrôlés (sans trou ni chevauchement) ; carreaux entiers
et demi-carreaux comptés à partir des sommets de la figure ; figures mesurées sur le dessin (côtés, aires, tapis
superposés) ; appariements uniques ; rangement strict ; données absentes du cours, des exercices et de la fiche, unités
ramenées à l'écriture des sources ; figures d'énoncé sans la réponse ; jamais « brevet » avant la 3e.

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
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_))],
     "étapes d'ordre : phrases terminées par un point dans la formule (pas de point seul en début de ligne) ; nombres seuls sans point")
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
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
NB = chr(0xa0)
FM = V.FIGM
LCM = {"cm": Fr(1), "dm": Fr(10), "m": Fr(100)}          # longueurs en cm
LM = {"cm": Fr(1, 100), "dm": Fr(1, 10), "m": Fr(1)}     # longueurs en m


def nu(s_):
    r"""Unités ramenées à l'écriture des sources : \text{cm}^2 -> cm², \text{m} -> m."""
    t_ = norm(s_)
    t_ = re.sub(BS + BS + r"text\{(\w+)\}\^2", r"\1²", t_)
    return re.sub(BS + BS + r"text\{(\w+)\}", r"\1", t_)


def mesures(s_):
    r"""[(valeur, unité, carré ?)] des formules « nombre\ \text{unité} » d'un texte."""
    return [(Fr(n_.replace("{,}", ".")), u_, bool(c_))
            for n_, u_, c_ in re.findall(r"(\d+(?:\{,\}\d+)?)" + BS + BS + " " + BS + BS + r"text\{(\w+)\}(\^2)?", s_.replace(NB, " "))]


def nombres(s_):
    return [Fr(n_.replace("{,}", ".")) for n_ in re.findall(r"\$(\d+(?:\{,\}\d+)?)", s_.replace(NB, " "))]


def aire_poly(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2


def cotes_mesurees(nom):
    s_, pts, ann = FM.POLYS[nom]
    mes = [math.dist(pts[i], pts[(i + 1) % len(pts)]) / s_ for i in range(len(pts))]
    return ann, all(abs(m_ - float(a_)) < 1e-6 for m_, a_ in zip(mes, ann)) and len(mes) == len(ann)


def ok_rects(nom):
    return all(abs((r_[2] - r_[0]) / s_ - float(L_)) < 1e-6 and abs((r_[3] - r_[1]) / s_ - float(l_)) < 1e-6
               for s_, r_, (L_, l_) in FM.RECTS[nom])


def inter(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def ok_pavage(nom):
    """Tuiles dans la région, sans chevauchement, aire totale = aire de la région, tuiles toutes de la taille annoncée."""
    s_, R_, T_, (L_, l_) = FM.PAVAGES[nom]
    dedans = all(R_[0] - 1e-9 <= t_[0] and t_[2] <= R_[2] + 1e-9 and R_[1] - 1e-9 <= t_[1] and t_[3] <= R_[3] + 1e-9 for t_ in T_)
    sans = all(inter(T_[i], T_[j]) < 1e-9 for i in range(len(T_)) for j in range(i + 1, len(T_)))
    plein = abs(sum((t_[2] - t_[0]) * (t_[3] - t_[1]) for t_ in T_) - (R_[2] - R_[0]) * (R_[3] - R_[1])) < 1e-9
    taille = all(abs((t_[2] - t_[0]) / s_ - L_) < 1e-6 and abs((t_[3] - t_[1]) / s_ - l_) < 1e-6 for t_ in T_)
    return dedans and sans and plein and taille, len(T_), (round((R_[2] - R_[0]) / s_, 6), round((R_[3] - R_[1]) / s_, 6))


# --- données absentes des sources
DON = [r"$18$ carreaux", r"barre de $3$ carreaux", r"$6{,}08\ \text{m}^2$", r"$0{,}2\ \text{m}^2$", r"$200\ \text{dm}^2$",
       r"$0{,}02\ \text{dm}^2$", r"$200\ \text{cm}^2$", r"$2\ \text{cm}$ de côté", r"$8\ \text{cm}$ sur $7\ \text{cm}$",
       r"côté $1{,}5\ \text{m}$", r"$9\ \text{m}$ sur $7\ \text{m}$", r"$4\ \text{m}$ sur $2{,}5\ \text{m}$",
       r"$9\ \text{cm}$ sur $4{,}5\ \text{cm}", r"côté $6{,}5\ \text{cm}", r"$0{,}46\ \text{dm}^2", r"$1\ \text{dm}$ sur $4{,}8\ \text{cm}",
       r"$0{,}5\ \text{dm}^2", r"$6\ \text{cm}$ sur $3\ \text{cm}$", r"$9\ \text{cm}$ sur $2\ \text{cm}$", r"côté $4{,}5\ \text{cm}$",
       r"$40\ \text{m}$ sur $20\ \text{m}$", r"$5{,}5\ \text{m}$ sur $3\ \text{m}$", r"$1{,}5\ \text{m}$ sur $80\ \text{cm}$",
       r"$1{,}4\ \text{m}$ de côté", r"$3\ \text{m}$ sur $30\ \text{cm}$", r"$2\ \text{m}$ sur $1{,}1\ \text{m}$",
       r"$20\ \text{m}$ sur $12\ \text{m}$", r"$4\ \text{m}$ sur $3\ \text{m}$", r"$1{,}2\ \text{m}$ sur $60\ \text{cm}$",
       r"$30\ \text{cm}$ sur $20\ \text{cm}$", r"$2{,}4\ \text{m}$ sur $1{,}5\ \text{m}$", r"$3\ \text{m}$ sur $1{,}2\ \text{m}$"]
DEJA = [r"$3{,}7\ \text{m}^2 = 370\ \text{dm}^2$", r"$5$ cm sur $3$ cm", r"$2{,}5$ m sur $1{,}2$ m", r"$7$ cm sur $5$ cm",
        r"coin de $4$ cm sur $3$ cm", r"aire de $32$ m²", r"$5\ \text{dm}^2 = 50\ \text{cm}^2$", r"$4$ m sur $3{,}5$ m",
        r"$1{,}5 \times 60 = 90$", r"$2$ m sur $40$ cm", r"$45$ cm²", r"$49$ cm²", r"$6$ carreaux entiers et $4$ demi-carreaux"]
controle_donnees(DON, DEJA, "rectangle 5 × 3 ; nappe 2,5 × 1,2 ; L 7 × 5 moins 4 × 3 ; 3,7 m² ; 32 m² et 8 m ; Yanis 5 dm² ; "
                 "pièce 4 × 3,5 ; étagère 2 m × 40 cm et 1,5 × 60 ; 45 et 49 cm² ; 6 entiers et 4 demis")
V.ok(not [d_ for d_ in DON if nu(d_) in nu(tout)] and not [d_ for d_ in DEJA if nu(d_) in nu(enonces)],
     "mêmes contrôles avec les unités écrites comme dans les sources (cm², m) : aucune donnée reprise")

# ================================================================ quiz 1
IDS_AD = ['a1']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : comparer, mesurer et convertir")
for n_ in ("a1_enonce", "a1_corrige"):
    u_, A_, B_ = FM.PIECES[n_]
    dims = [sorted((round((r_[2] - r_[0]) / u_, 6), round((r_[3] - r_[1]) / u_, 6)) for r_ in R_) for R_ in (A_, B_)]
    aA = sum(w_ * h_ for w_, h_ in dims[0])
    aB = sum(w_ * h_ for w_, h_ in dims[1])
    colles = (abs(A_[0][3] - A_[1][1]) < 1e-9 and abs(B_[0][2] - B_[1][0]) < 1e-9 and abs(B_[0][1] - B_[1][1]) < 1e-9)
    V.ok(dims[0] == dims[1] == [(4, 2), (4, 2)] and aA == aB == 16 and colles and inter(A_[0], A_[1]) < 1e-9 and inter(B_[0], B_[1]) < 1e-9,
         f"{n_} : mêmes morceaux 4 × 2 dans E et F, bord à bord, sans chevauchement ; 16 carreaux chacun")
V.cle(Q["a1"], [aA == aB, aB > aA, aA > aB, False])
V.vf(Q["a2"], Fr(18, 3) == 54)
ok2, n2, R2 = ok_pavage("a2_corrige")
V.ok(ok2 and n2 == Fr(18, 3) == 6 and R2[0] * R2[1] == 18 and 18 * 3 == 54, "a2 : 18 carreaux pavés par 6 barres de 3 carreaux, sans trou ni chevauchement")
V.saisies(Q["a3"], sp.Integer(Fr("6.08") * 100))
V.ok([Fr(r_.replace(",", ".")) for r_ in Q["a3"]["refusees"]] == [Fr("6.08") * 10, Fr("6.08") * 1000, Fr(68), Fr("6.08") / 100],
     "a3 : refusées = × 10, × 1 000, zéro oublié, ÷ 100")
G = [v_ * LCM[u_] ** 2 for g_ in Q["a4"]["gauche"] for v_, u_, c_ in mesures(g_) if c_]
D_ = [v_ * LCM[u_] ** 2 for d_ in Q["a4"]["droite"] for v_, u_, c_ in mesures(d_) if c_]
V.ok(len(G) == len(D_) == 4 and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_,
     "a4 : 200, 2 000, 2 et 20 000 cm² des deux côtés ; un seul appariement")
V.ok(all(t_ in FIG["a4_corrige"] for t_ in (r"$2 \times 100$", r"$0{,}2 \times 100$", r"$2 \div 100$", r"$200 \div 100$")), "a4 : tableau des calculs")
for n_ in ("a5_enonce", "a5_corrige"):
    c5, P5, (ox, oy), nx, ny = FM.GRILLES[n_]

    def dans(p):
        return all((P5[(k + 1) % 4][0] - P5[k][0]) * (p[1] - P5[k][1]) - (P5[(k + 1) % 4][1] - P5[k][1]) * (p[0] - P5[k][0]) >= -1e-9 for k in range(4))
    coins = [[sum(dans((ox + (i + a) * c5, oy + (j + b) * c5)) for a in (0, 1) for b in (0, 1)) for j in range(ny)] for i in range(nx)]
    ent5 = sum(k_ == 4 for col in coins for k_ in col)
    dem5 = sum(k_ == 3 for col in coins for k_ in col)
    A5 = Fr(round(aire_poly(P5) / c5 ** 2, 6))
    V.ok(ent5 == 9 and dem5 == 6 and A5 == ent5 + Fr(dem5, 2) == 12
         and all(ox <= x_ <= ox + nx * c5 and oy <= y_ <= oy + ny * c5 for x_, y_ in P5),
         f"{n_} : 9 carreaux entiers et 6 demi-carreaux comptés sur le dessin ; aire 12 carreaux ; figure dans le quadrillage")
V.ok(FM.demi_carreaux(P5, c5, ox, oy, nx, ny)[0].__len__() == 9, "a5 : carreaux verts du corrigé = 9 carreaux entiers")
k5 = 2 * 2
V.cle(Q["a5"], [nombres(Q["a5"]["choix"][0])[0] == A5, mesures(Q["a5"]["choix"][1])[0][0] == k5,
                mesures(Q["a5"]["choix"][2])[0][0] == A5 * k5, nombres(Q["a5"]["choix"][3])[0] == A5,
                mesures(Q["a5"]["choix"][4])[0][0] == A5 * k5])
V.ok(ent5 + dem5 == 15 and A5 * 2 == 24, "a5 : 15 = demi-carreaux comptés entiers ; 24 = carreau pris pour 2 cm²")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer des aires")
V.cle(Q["b1"], [mesures(c_)[0] == (8 * 7, "cm", True) for c_ in Q["b1"]["choix"]])
V.ok(ok_rects("b1_corrige") and FM.RECTS["b1_corrige"][0][2] == (8, 7) and [m_[0][0] for m_ in map(mesures, Q["b1"]["choix"])][1:3] == [2 * (8 + 7), 8 + 7],
     "b1 : rectangle 8 × 7 à l'échelle ; 30 = périmètre, 15 = somme")
V.vf(Q["b2"], Fr("1.5") ** 2 == Fr("2.25"))
s2, M2 = FM.MORCEAUX["b2_corrige"]
V.ok(cotes_mesurees("b2_corrige")[1] and all(abs((r_[2] - r_[0]) * (r_[3] - r_[1]) / s2 ** 2 - float(a_)) < 1e-9 for r_, a_ in M2)
     and sum(a_ for r_, a_ in M2) == Fr("2.25") and abs(sum((r_[2] - r_[0]) * (r_[3] - r_[1]) for r_, a_ in M2) - (1.5 * s2) ** 2) < 1e-9,
     "b2 : carré de 1,5 m à l'échelle découpé en 1 + 0,5 + 0,5 + 0,25 m² (morceaux mesurés, sans trou)")
for n_ in ("b3_enonce", "b3_corrige"):
    ann3, ok3 = cotes_mesurees(n_)
    s3, P3, _ = FM.POLYS[n_]
    V.ok(ok3 and abs(aire_poly(P3) / s3 ** 2 - 53) < 1e-9, f"{n_} : salle en L 9 × 7 moins 4 × 2,5 à l'échelle ; aire mesurée 53")
A3 = 9 * 7 - 4 * Fr("2.5")
V.saisies(Q["b3"], sp.Integer(A3))
V.ok(A3 == 5 * 7 + 4 * Fr("4.5") == 53 and [Fr(r_) for r_ in Q["b3"]["refusees"]] == [63, 63 + 10, 10, sum(ann3)],
     "b3 : découpage 35 + 18 ; refusées = grand rectangle, coin ajouté, coin seul, périmètre (32)")


def aire_etape(e_):
    m_ = mesures(e_)
    if e_.startswith("Rectangle"):
        (a_, u_, _), (b_, v_, _) = m_
        return a_ * LCM[u_] * b_ * LCM[v_]
    if e_.startswith("Carré"):
        return (m_[0][0] * LCM[m_[0][1]]) ** 2
    return m_[0][0] * LCM[m_[0][1]] ** 2


A4 = [aire_etape(e_) for e_ in Q["b4"]["etapes"]]
V.ok(A4 == [Fr("40.5"), Fr("42.25"), 46, 48, 50] and A4 == sorted(A4) and len(set(A4)) == 5,
     "b4 : 40,5 < 42,25 < 46 < 48 < 50 cm² (rangement strict)")
V.ok([t_ for t_ in textes(FIG["b4_corrige"]) if t_ in (r"$40{,}5$", r"$42{,}25$", r"$46$", r"$48$", r"$50$")]
     == [r"$40{,}5$", r"$42{,}25$", r"$46$", r"$48$", r"$50$"] and Fr("4.8") < Fr("40.5"), "b4 : tableau de la figure dans le même ordre ; 1 × 4,8 sans conversion = plus petite")
(sR, rR, dR), (sS, rS, dS) = FM.RECTS["b5_enonce"]
aR, aS, pR, pS = dR[0] * dR[1], dS[0] * dS[1], 2 * (dR[0] + dR[1]), 2 * (dS[0] + dS[1])
V.ok(ok_rects("b5_enonce") and ok_rects("b5_corrige") and (dR, dS) == ((6, 3), (9, 2)), "b5 : R 6 × 3 et S 9 × 2 dessinés sur le même quadrillage")
V.cle(Q["b5"], [aR == aS == 18, pS == 22 and pS > pR, 4 * Fr("4.5") == pR, pR == pS, aS > aR])
V.ok(Fr("4.5") ** 2 == Fr("20.25") and pR == 18, "b5 : carré de 4,5 cm : périmètre 18, aire 20,25")

# ================================================================ épreuve
V.titre("Épreuve : le gymnase")
(s1, B1, _), (_, A1, _) = FM.RECTS["x1_corrige"]
dedans1 = B1[0] < A1[0] and A1[2] < B1[2] and B1[1] < A1[1] and A1[3] < B1[3]
V.vf(EQ["x1"], dedans1 and (A1[2] - A1[0]) * (A1[3] - A1[1]) < (B1[2] - B1[0]) * (B1[3] - B1[1]))
V.ok(ok_rects("x1_corrige") and dedans1, "x1 : tapis A dessiné entièrement à l'intérieur de B, une bande de B visible tout autour")
V.cle(EQ["x2"], [norm(c_) == norm(r"$\text{m}^2$") for c_ in EQ["x2"]["choix"]])
V.ok(ok_rects("x2_corrige") and FM.RECTS["x2_corrige"][0][2] == (40, 20) and textes(FIG["x2_corrige"]).count(r"$100\ \text{m}^2$") == 8
     and 8 * 100 == 40 * 20 == 800, "x2 : terrain 40 × 20 à l'échelle, 8 cases de 10 m sur 10 m = 800 m²")
A3x = Fr("5.5") * 3
V.saisies(EQ["x3"], sp.Rational(A3x.numerator, A3x.denominator))
V.ok(ok_rects("x3_corrige") and [Fr(r_.replace(",", ".")) for r_ in EQ["x3"]["refusees"]] == [2 * (Fr("5.5") + 3), Fr("5.5") + 3, 15, 165],
     "x3 : estrade à l'échelle ; refusées = périmètre, somme, 5 × 3, virgule oubliée")
V.cle(EQ["x4"], [mesures(c_)[0] == (2 * (40 + 20), "m", False) for c_ in EQ["x4"]["choix"]])
V.ok(ok_rects("x4_corrige") and 40 * 20 == 800 and 40 + 20 == 60, "x4 : terrain à l'échelle ; 800 = aire, 60 = demi-tour")
G = []
for g_ in EQ["x5"]["gauche"]:
    m_ = mesures(g_)
    G.append((m_[0][0] * LM[m_[0][1]]) ** 2 if "carré" in g_ else m_[0][0] * LM[m_[0][1]] * m_[1][0] * LM[m_[1][1]])
D_ = [mesures(d_)[0][0] for d_ in EQ["x5"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_ and all(mesures(d_)[0][1:] == ("m", True) for d_ in EQ["x5"]["droite"]),
     "x5 : 1,2 ; 1,96 ; 0,9 ; 2,2 m² ; un seul appariement")
V.ok(all(t_ in FIG["x5_corrige"] for t_ in (r"$1{,}5 \times 0{,}8$", r"$1{,}4 \times 1{,}4$", r"$3 \times 0{,}3$", r"$2 \times 1{,}1$")), "x5 : tableau des calculs en mètres")
for n_ in ("x6_enonce", "x6_corrige"):
    ann6, ok6 = cotes_mesurees(n_)
    s6, P6, _ = FM.POLYS[n_]
    V.ok(ok6 and abs(aire_poly(P6) / s6 ** 2 - 228) < 1e-9 and ok_rects(n_), f"{n_} : salle 20 × 12 moins le local 4 × 3 à l'échelle ; aire mesurée 228")
A6, Pe6 = 20 * 12 - 4 * 3, sum(ann6)
V.cle(EQ["x6"], [A6 == 228, 16 * 12 + 4 * 9 == A6, Pe6 == 64 == 2 * (20 + 12), A6 == 240, Pe6 < 2 * (20 + 12)])
ok7, n7, R7 = ok_pavage("x7_corrige")
V.saisies(EQ["x7"], sp.Integer((120 // 30) * (60 // 20)))
V.ok(ok7 and n7 == 12 and R7 == (120, 60) and Fr(120 * 60, 30 * 20) == 12 and Fr("1.2") * 60 == 72,
     "x7 : panneau 120 × 60 cm pavé par 12 affiches de 30 × 20 cm (dessin contrôlé) ; 72 = unités mélangées")
V.vf(EQ["x8"], 2 * (Fr("2.4") + Fr("1.5")) == 2 * (3 + Fr("1.2")))
V.ok(ok_rects("x8_corrige") and Fr("2.4") * Fr("1.5") == 3 * Fr("1.2") == Fr("3.6") and 2 * (Fr("2.4") + Fr("1.5")) == Fr("7.8")
     and 2 * (3 + Fr("1.2")) == Fr("8.4"), "x8 : tapis à la même échelle ; même aire 3,6 m², périmètres 7,8 et 8,4 m")

fin_figures()
en_ = ["a1_enonce", "a5_enonce", "b3_enonce", "b5_enonce", "x6_enonce"]
V.ok(all("otGreen" not in FIG[n_] for n_ in en_), "figures d'énoncé sans vert")
V.ok("16" not in FIG["a1_enonce"] and not [t_ for t_ in textes(FIG["a5_enonce"]) if "48" in t_] and "12" not in " ".join(textes(FIG["a5_enonce"]))
     and "53" not in FIG["b3_enonce"] and "4{,}5" not in FIG["b3_enonce"] and r"$5\ " not in FIG["b3_enonce"]
     and not [t_ for t_ in textes(FIG["b5_enonce"]) if "18" in t_ or "22" in t_]
     and not [t_ for t_ in textes(FIG["x6_enonce"]) if "228" in t_ or "64" in t_ or r"$9\ " in t_ or "16" in t_],
     "figures d'énoncé sans la réponse")
V.fin()
