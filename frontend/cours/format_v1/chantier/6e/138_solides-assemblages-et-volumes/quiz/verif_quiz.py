# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides, assemblages et volumes » (6e, notion 138).

Faces, arêtes et sommets recomptés sur les solides des figures (relation d'Euler) ; faces vues et arêtes cachées
recalculées indépendamment à partir de la direction de la perspective cavalière, et comparées aux pointillés
dessinés ; assemblages : nombres de cubes, étages, vues de dessus et de face recalculés, sommet de chaque pile
visible sur le dessin ; pavés quadrillés contrôlés ; volumes et contenances recalculés en fractions exactes à partir
des nombres et des unités écrits ; rangement strict ; appariements uniques ; données absentes du cours, des exercices
et de la fiche (unités ramenées à l'écriture des sources) ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
ML = {"L": 1000, "dL": 100, "cL": 10, "mL": 1}
C3 = .5 * math.cos(math.radians(45))
S3_ = .5 * math.sin(math.radians(45))


def nu(s_):
    r"""Unités ramenées à l'écriture des sources : \text{cm}^3 -> cm³, \text{L} -> L."""
    t_ = norm(s_)
    t_ = re.sub(BS + BS + r"text\{(\w+)\}\^3", r"\1³", t_)
    t_ = re.sub(BS + BS + r"text\{(\w+)\}\^2", r"\1²", t_)
    return re.sub(BS + BS + r"text\{(\w+)\}", r"\1", t_)


def nb(t_):
    return Fr(t_.replace(BS + ",", "").replace("{,}", "."))


def mesures(s_):
    r"""[(valeur, unité, exposant)] des formules « nombre\ \text{unité}^e »."""
    return [(nb(n_), u_, int(e_ or 1)) for n_, u_, e_ in
            re.findall(r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)\\ \\text\{(\w+)\}(?:\^(\d))?", s_.replace(NB, " "))]


def nombres(s_):
    return [nb(n_) for n_ in re.findall(r"\$(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)", s_.replace(NB, " "))]


def vues_cachees(S3, F):
    """Recalcul indépendant : faces vues (normale sortante opposée à la direction de projection), arêtes cachées."""
    g = [sum(p[k] for p in S3) / len(S3) for k in range(3)]
    v_ = (-C3, 1.0, -S3_)
    vis = []
    for f_ in F:
        a_, b_, c_ = (S3[f_[0]], S3[f_[1]], S3[f_[2]])
        u1 = [b_[k] - a_[k] for k in range(3)]
        u2 = [c_[k] - a_[k] for k in range(3)]
        n_ = [u1[1] * u2[2] - u1[2] * u2[1], u1[2] * u2[0] - u1[0] * u2[2], u1[0] * u2[1] - u1[1] * u2[0]]
        m_ = [sum(S3[i][k] for i in f_) / len(f_) - g[k] for k in range(3)]
        if sum(n_[k] * m_[k] for k in range(3)) < 0:
            n_ = [-x_ for x_ in n_]
        vis.append(sum(n_[k] * v_[k] for k in range(3)) < 0)
    ar = {}
    for i, f_ in enumerate(F):
        for j in range(len(f_)):
            ar.setdefault(tuple(sorted((f_[j], f_[(j + 1) % len(f_)]))), []).append(i)
    return vis, sorted(e for e, fs in ar.items() if not any(vis[i] for i in fs)), ar


def ok_solide(nom, fae):
    S3, F, vis, cach, vues = FM.SOLIDES[nom]
    vis2, cach2, ar = vues_cachees(S3, F)
    tirets = FIG[nom].count("otNavy,line width=.8pt,dash pattern=on 3pt off 2pt")
    euler = len(F) - len(ar) + len(S3) == 2
    return (len(F), len(ar), len(S3)) == fae and euler and vis == vis2 and cach == cach2 and tirets == len(cach) and all(len(fs) == 2 for fs in ar.values())


def sommets_visibles(H):
    """Le dessus de chaque pile reste visible : aucune pile plus en avant et pas plus à gauche n'est plus haute."""
    return all(H[r2][c2] <= H[r][c] for r in range(len(H)) for c in range(len(H[r])) if H[r][c]
               for r2 in range(r) for c2 in range(c, len(H[r2])))


def face(H):
    return [max(H[r][c] for r in range(len(H))) for c in range(len(H[0]))]


def etages(H):
    return [sum(h_ >= k for r_ in H for h_ in r_) for k in range(1, max(max(r_) for r_ in H) + 1)]


def ok_pave(nom, dims):
    a_, d_, n_ = FM.PAVES[nom]
    L_, l_, h_ = d_
    return d_ == dims and n_ == 2 * (L_ - 1) + 2 * (h_ - 1) + 2 * (l_ - 1) and ok_solide(nom, (6, 12, 8))


# --- données absentes des sources
DON = [r"une seule base, un hexagone", r"base pentagonale a $6$ faces, $10$ arêtes et $6$ sommets",
       r"$9\ \text{cm}$ de long, $2\ \text{cm}$ de large et $5\ \text{cm}$ de haut", r"$6\ \text{cm}$ d'arête",
       r"$6$ cubes en longueur, $4$ en largeur et $3$ en hauteur", r"$14\ \text{dL}$", r"$150\ \text{cL}$",
       r"$1\,550\ \text{mL}$", r"$1{,}6\ \text{L}$", r"$1\,700\ \text{mL}$",
       r"$10\ \text{cm}$ de long, $10\ \text{cm}$ de large et $25\ \text{cm}$ de haut", r"$75\ \text{cL}$",
       r"$3$ étages de $2 \times 2$ cubes", r"$6$ cubes de long sur $2$ cubes de haut", r"$3{,}5\ \text{L}$",
       r"$0{,}6\ \text{L}$", r"$45\ \text{cL}$", r"$2{,}4\ \text{dL}$",
       r"$7\ \text{cm}$ de long, $5\ \text{cm}$ de large et $3\ \text{cm}$ de haut", r"$1{,}5\ \text{L}$", r"$20\ \text{cL}$"]
DEJA = [r"$5$ cm de longueur, $3$ cm de largeur et $4$ cm de hauteur", r"$4 \times 4 \times 4 = 64$", r"$10 \times 5 \times 20 = 1\,000$",
        r"$50$ cm de longueur, $30$ cm de largeur et $40$ cm de hauteur", r"$8$ cm de longueur, $6$ cm de largeur et $4$ cm de hauteur",
        r"$5 \times 5 \times 5 = 125$", r"$3 + 3 = 6$ arêtes", r"$2 + 3 + 1 + 1 + 2 + 1 = 10$", r"une pointe sur une base carrée",
        r"deux triangles face à face", r"seau de $5$ L"]
controle_donnees(DON, DEJA, "pavé 5 × 3 × 4 ; cube 4 ; boîte d'1 L 10 × 5 × 20 ; aquarium 50 × 30 × 40 ; boîte 8 × 6 × 4 ; "
                 "cube 5 ; pyramide à base triangulaire ; assemblage de 10 cubes ; pyramide à base carrée et prisme "
                 "triangulaire des exercices ; seau de 5 L")
V.ok(not [d_ for d_ in DON if nu(d_) in nu(tout)] and not [d_ for d_ in DEJA if nu(d_) in nu(enonces)],
     "mêmes contrôles avec les unités écrites comme dans les sources (cm³, L) : aucune donnée reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides et assemblages")
S1, F1 = FM.SOLIDES["a1_corrige"][:2]
pyr = sum(len(f_) == 6 for f_ in F1) == 1 and sum(len(f_) == 3 for f_ in F1) == 6
V.cle(Q["a1"], [pyr, not pyr, False, False])
V.ok(ok_solide("a1_corrige", (7, 12, 7)) and pyr, "a1 : pyramide à base hexagonale dessinée : 7 faces, 12 arêtes, 7 sommets ; arêtes cachées recalculées = pointillés")
S2, F2 = FM.SOLIDES["a2_corrige"][:2]
_, _, ar2 = vues_cachees(S2, F2)
V.vf(Q["a2"], (len(F2), len(ar2), len(S2)) == tuple(nombres(Q["a2"]["enonce"])))
V.ok(ok_solide("a2_corrige", (7, 15, 10)) and sum(len(f_) == 5 for f_ in FM.SOLIDES["a2_corrige"][1]) == 2,
     "a2 : prisme à base pentagonale dessiné : 2 bases, 7 faces, 15 arêtes, 10 sommets (et non 6, 10, 6)")
H3 = FM.ASSEMBLAGES["a3_enonce"]
n3 = sum(map(sum, H3))
V.saisies(Q["a3"], sp.Integer(n3))
V.ok(n3 == 14 and etages(H3) == [8, 5, 1] and sommets_visibles(H3) and FM.ASSEMBLAGES["a3_corrige"] == H3
     and FM.VUES["a3_corrige"]["dessus"] == H3 and [Fr(r_) for r_ in Q["a3"]["refusees"][:3]] == [8, sum(H3[0]), sum(H3[1])],
     "a3 : 14 cubes = 8 + 5 + 1 par étages ; dessus de chaque pile visible ; vue codée = hauteurs ; refusées = piles, rangée avant, rangée arrière")


def fae(nom_):
    n_ = 5 if "pentagonale" in nom_ else 6
    return (n_ + 1, 2 * n_, n_ + 1) if "pyramide" in nom_ else (n_ + 2, 3 * n_, 2 * n_)


G = [fae(g_) for g_ in Q["a4"]["gauche"]]
D_ = [tuple(nombres(d_)) for d_ in Q["a4"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_ and all(f_ - a_ + s_ == 2 for f_, a_, s_ in G),
     "a4 : 6-10-6 ; 7-12-7 ; 8-18-12 ; 7-15-10 (Euler vérifié) ; un seul appariement")
H5 = FM.ASSEMBLAGES["a5_enonce"]
n5, d5, f5 = sum(map(sum, H5)), sum(h_ > 0 for r_ in H5 for h_ in r_), sum(face(H5))
V.cle(Q["a5"], [nombres(Q["a5"]["choix"][0])[0] == n5, nombres(Q["a5"]["choix"][1])[0] == d5, nombres(Q["a5"]["choix"][2])[0] == f5,
                nombres(Q["a5"]["choix"][3])[0] == f5, False])
V.ok((n5, d5, f5) == (10, 5, 7) and sommets_visibles(H5) and FM.VUES["a5_corrige"]["face"] == face(H5) == [3, 2, 2]
     and FM.VUES["a5_corrige"]["dessus"] == H5, "a5 : 10 cubes, dessus 5 carrés, face 3 + 2 + 2 ; vues dessinées recalculées")
AUTRE = [[min(h_, 1) for h_ in r_] for r_ in H5]
V.ok([[h_ > 0 for h_ in r_] for r_ in AUTRE] == [[h_ > 0 for h_ in r_] for r_ in H5] and sum(map(sum, AUTRE)) == 5 != n5,
     "a5 : un assemblage d'un seul étage a la même vue de dessus (non codée) avec 5 cubes : la vue de dessus seule ne suffit pas")

# ================================================================ quiz 2
V.titre("Quiz 2 : volumes et contenances")
V.cle(Q["b1"], [mesures(c_)[0] == (9 * 2 * 5, "cm", 3) for c_ in Q["b1"]["choix"]])
V.ok([m_[0][0] for m_ in map(mesures, Q["b1"]["choix"])][1:] == [9 + 2 + 5, 90, 9 * 5] and ok_pave("b1_corrige", (9, 2, 5)),
     "b1 : distracteurs = somme, cm², 9 × 5 ; pavé 9 × 2 × 5 quadrillé, 3 arêtes cachées")
V.vf(Q["b2"], 6 ** 3 == mesures(Q["b2"]["enonce"])[1][0])
V.ok(ok_pave("b2_corrige", (6, 6, 6)) and 6 * 6 == 36, "b2 : cube de 6 quadrillé ; 36 = aire d'une face")
V.saisies(Q["b3"], sp.Integer(6 * 4 * 3))
V.ok(ok_pave("b3_enonce", (6, 4, 3)) and ok_pave("b3_corrige", (6, 4, 3)) and [Fr(r_) for r_ in Q["b3"]["refusees"][:3]] == [6 + 4 + 3, 6 * 4, 6 * 3],
     "b3 : pavé 6 × 4 × 3 quadrillé ; refusées = somme, une couche, une face")
E4 = [mesures(e_)[0] for e_ in Q["b4"]["etapes"]]
M4 = [v_ * ML[u_] for v_, u_, x_ in E4]
V.ok(M4 == [1400, 1500, 1550, 1600, 1700] and M4 == sorted(M4) and len(set(M4)) == 5 and sorted(u_ for v_, u_, x_ in E4) == sorted(["dL", "cL", "mL", "L", "mL"]),
     "b4 : 1 400 < 1 500 < 1 550 < 1 600 < 1 700 mL (rangement strict)")
V.ok([t_ for t_ in textes(FIG["b4_corrige"]) if t_ in (r"$1\,400$", r"$1\,500$", r"$1\,550$", r"$1\,600$", r"$1\,700$")]
     == [r"$1\,400$", r"$1\,500$", r"$1\,550$", r"$1\,600$", r"$1\,700$"], "b4 : tableau rangé dans le même ordre")
V5 = 10 * 10 * 25
dims5 = [m_[0] for m_ in mesures(Q["b5"]["enonce"])[:3]]
V5 = dims5[0] * dims5[1] * dims5[2]                       # cm³ = mL
c5 = Q["b5"]["choix"]
V.cle(Q["b5"], [mesures(c5[0])[0] == (V5, "cm", 3), mesures(c5[1])[0][0] * ML[mesures(c5[1])[0][1]] == V5,
                nombres(c5[2])[0] * mesures(c5[2])[0][0] * ML[mesures(c5[2])[0][1]] <= V5,
                mesures(c5[3])[0][0] * ML[mesures(c5[3])[0][1]] == V5, mesures(c5[4])[0] == (V5, "cm", 3)])
V.ok(dims5 == [10, 10, 25] and FM.PAVES["b5_enonce"][1:] == ((10, 10, 25), 0) and ok_solide("b5_enonce", (6, 12, 8))
     and ok_solide("b5_corrige", (6, 12, 8)) and mesures(c5[4])[0][0] == sum(dims5) and mesures(c5[3])[0][0] == V5 / 100,
     "b5 : vase 10 × 10 × 25 (sans quadrillage), arêtes cachées en pointillés ; 45 = somme ; 25 L = 2 500 ÷ 100")
z5 = sorted(float(m_) for m_ in re.findall(r"otGreenDark,line width=\.8pt,dash pattern=on 3pt off 2pt\] \(0,([\d.]+)\)", FIG["b5_corrige"]))
V.ok([round(z_ / FM.PAVES["b5_corrige"][0], 6) for z_ in z5] == [10, 20], "b5 : repères des litres tracés à 10 cm et 20 cm de haut (1 L par tranche de 10 cm)")

# ================================================================ épreuve
V.titre("Épreuve : la maquette de la ville")
V.cle(EQ["x1"], [True, False, False, False])
c1 = FIG["x1_corrige"]
m1 = re.search(r"\\draw\[otNavy,line width=\.8pt,dash pattern=on 3pt off 2pt\] \(([\d.]+),0\) arc\[start angle=0,end angle=180,x radius=([\d.]+)", c1)
m2 = re.search(r"\\draw\[draw=otNavy,line width=1\.1pt\] \(([\d.]+),0\) arc\[start angle=0,end angle=-180,x radius=([\d.]+)", c1)
m3 = re.search(r"\(0,([\d.]+)\) ellipse\[x radius=([\d.]+)", c1)
R1 = float(m3.group(2)) if m3 else -1
V.ok(c1.count("ellipse") == 1 and m1 and m2 and float(m1.group(2)) == float(m2.group(2)) == R1
     and ("(%s,0) -- (%s," % (m1.group(1), m1.group(1))) in c1 and ("(-%s,0) -- (-%s," % (m1.group(1), m1.group(1))) in c1,
     "x1 : cylindre : base du haut entière, moitié arrière de la base du bas en pointillés, moitié avant en trait plein, "
     "génératrices tangentes aux ellipses (x = ± R)")
P_, Q_ = FM.ASSEMBLAGES["x2_corrige_P"], FM.ASSEMBLAGES["x2_corrige_Q"]
V.vf(EQ["x2"], sum(map(sum, P_)) == sum(map(sum, Q_)))
V.ok(sum(map(sum, P_)) == 3 * 2 * 2 == 12 and sum(map(sum, Q_)) == 6 * 2 and len(Q_) == 1, "x2 : tour 2 × 2 × 3 et mur 6 × 2 dessinés : 12 cubes chacun")
HX = FM.ASSEMBLAGES["x3_enonce"]
nX = sum(map(sum, HX))
V.saisies(EQ["x3"], sp.Integer(nX))
V.ok(nX == 15 and etages(HX) == [9, 5, 1] and sommets_visibles(HX) and FM.VUES["x3_corrige"]["dessus"] == HX
     and [Fr(r_) for r_ in EQ["x3"]["refusees"][:3]] == [9, sum(HX[0]), sum(HX[2])],
     "x3 : 15 cubes = 9 + 5 + 1 ; refusées = cases, rangée avant, rangée arrière")
fX = face(FM.ASSEMBLAGES["x4_enonce"])
V.cle(EQ["x4"], [nombres(c_)[1:] == fX for c_ in EQ["x4"]["choix"]])
V.ok(FM.ASSEMBLAGES["x4_enonce"] == HX and fX == [3, 2, 2] == FM.VUES["x4_corrige"]["face"]
     and nombres(EQ["x4"]["choix"][2])[1:] == [sum(HX[r][c] for r in range(3)) for c in range(3)],
     "x4 : même immeuble ; vue de face 3, 2, 2 ; distracteur 6, 5, 4 = sommes des colonnes")
G = [mesures(g_)[0] for g_ in EQ["x5"]["gauche"]]
D_ = [mesures(d_)[0] for d_ in EQ["x5"]["droite"]]
G = [v_ * ML[u_] for v_, u_, x_ in G]
D_ = [v_ * ML[u_] for v_, u_, x_ in D_]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "x5 : 3 500, 600, 450 et 240 mL ; un seul appariement")
L6, l6, h6 = [m_[0] for m_ in mesures(EQ["x6"]["enonce"])[:3]]
V.cle(EQ["x6"], [nombres(EQ["x6"]["choix"][0])[0] == L6 * l6, nombres(EQ["x6"]["choix"][1])[0] == h6,
                 mesures(EQ["x6"]["choix"][2])[0] == (L6 * l6 * h6, "cm", 3), mesures(EQ["x6"]["choix"][3])[0] == (L6 * l6 * h6, "cm", 3),
                 mesures(EQ["x6"]["choix"][4])[0] == (L6 * l6 * h6, "cm", 3)])
V.ok(ok_pave("x6_corrige", (7, 5, 3)) and L6 + l6 + h6 == 15, "x6 : pavé 7 × 5 × 3 quadrillé ; 15 = somme")
k7, seg7 = FM.BARRE_X7["x7_corrige"]
c7 = mesures(EQ["x7"]["enonce"])
tot7 = c7[0][0] * ML[c7[0][1]] // 10
V.saisies(EQ["x7"], sp.Integer(tot7 // c7[1][0]))
V.ok(tot7 == 150 and sum(seg7) == 150 and seg7.count(20) == 7 and seg7[-1] == 150 - 7 * 20 < 20
     and [Fr(r_.replace(",", ".")) for r_ in EQ["x7"]["refusees"]] == [Fr(150, 20), 8, 75, Fr("1.5") * 20],
     "x7 : 150 cL = 7 verres de 20 cL + 10 cL (barre dessinée) ; refusées = 7,5 ; 8 ; 75 ; 30")
HA, HB = FM.ASSEMBLAGES["x8_corrige_A"], FM.ASSEMBLAGES["x8_corrige_B"]
contre = face(HA) == face(HB) == FM.VUES["x8_corrige_A"]["face"] and sum(map(sum, HA)) != sum(map(sum, HB))
V.vf(EQ["x8"], not contre)
V.ok(contre and (sum(map(sum, HA)), sum(map(sum, HB))) == (3, 5) and sommets_visibles(HB), "x8 : contre-exemple dessiné : même vue de face, 3 et 5 cubes")

def dist_seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def ecart_min(nom):
    """Coïncidences de perspective : plus petite distance (cm) entre un sommet dessiné et une arête qui ne le
    contient pas, ou entre deux sommets dessinés."""
    S3, F = FM.SOLIDES[nom][:2]
    ar = vues_cachees(S3, F)[2]
    a_ = FM.PAVES[nom][0] if nom in FM.PAVES else 1.0
    P2 = [(a_ * (x_ + C3 * y_), a_ * (z_ + S3_ * y_)) for x_, y_, z_ in S3]
    d1 = min(dist_seg(P2[i], P2[e[0]], P2[e[1]]) for i in range(len(P2)) for e in ar if i not in e)
    d2 = min(math.dist(P2[i], P2[j]) for i in range(len(P2)) for j in range(i + 1, len(P2)))
    return min(d1, d2)


EC = {n_: ecart_min(n_) for n_ in FM.SOLIDES}
V.ok(min(EC.values()) >= .25, "solides : aucune coïncidence de perspective (chaque sommet à plus de 2,5 mm de toute arête qui ne "
     "le contient pas) : " + ", ".join("%s %.1f mm" % (n_.split("_")[0], 10 * d_) for n_, d_ in EC.items()))

fin_figures()
en_ =["a3_enonce", "a5_enonce", "b3_enonce", "b5_enonce", "x3_enonce", "x4_enonce"]
V.ok(all("otGreen" not in FIG[n_] for n_ in en_), "figures d'énoncé sans vert")
V.ok(all(not re.search(r"\d", " ".join(textes(FIG[n_]))) for n_ in ("a3_enonce", "a5_enonce", "x3_enonce", "x4_enonce", "b3_enonce"))
     and not [t_ for t_ in textes(FIG["b5_enonce"]) if "500" in t_ or "{,}5" in t_], "figures d'énoncé sans la réponse (aucun nombre sur les assemblages)")
V.fin()
