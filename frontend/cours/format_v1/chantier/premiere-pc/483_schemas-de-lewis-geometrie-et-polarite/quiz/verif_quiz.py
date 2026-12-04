# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Schémas de Lewis, géométrie et polarité » (physique-chimie Première, notion 483).

Chaque schéma de Lewis des figures (LEWIS) est recontrôlé atome par atome : total des doublets = (électrons de valence
− charge) / 2, duet pour H, octet pour les autres, charge portée par l'atome dont le décompte (1 électron par doublet
liant, 2 par doublet non liant) diffère de l'atome isolé. Les géométries sont déduites du nombre de directions autour
de l'atome central ; les polarités, de la somme vectorielle des liaisons polarisées (Δχ ≥ 0,4) dans l'espace
(tétraèdre, molécule coudée, H2O2 en « livre ouvert »). Le programme Python de l'énoncé est exécuté.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
LEWIS = POINTS["lewis"]
VAL = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Si": 4, "S": 6, "Cl": 7}
CHI = {"H": 2.20, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "S": 2.58, "Si": 1.90, "Cl": 3.16}


def liaisons_de(nom, k):
    at, li, _q = LEWIS[nom]
    return [(b if a == k else a, n) for a, b, n, *_ in li if k in (a, b)]


def bilan_lewis(nom):
    """(total de doublets, doublets liants, doublets non liants, {atome: (électrons autour, charge formelle)})."""
    at, li, q = LEWIS[nom]
    liants = sum(n for _a, _b, n, *_ in li)
    nl = sum(len(v.get("d", [])) for v in at.values())
    info = {}
    for k, v in at.items():
        ordres = sum(n for _x, n in liaisons_de(nom, k))
        autour = 2 * (len(v.get("d", [])) + ordres)
        formel = VAL[v["s"]] - (2 * len(v.get("d", [])) + ordres)
        info[k] = (autour, formel)
    return liants + nl, liants, nl, info


def directions(nom, k):
    return len(liaisons_de(nom, k)) + len(LEWIS[nom][0][k].get("d", []))


def geometrie(nom, k):
    n_at = len(liaisons_de(nom, k))
    dirs = directions(nom, k)
    if dirs == 2:
        return "linéaire"
    return {4: "tétraédrique", 3: "pyramidale", 2: "coudée"}[n_at] if dirs == 4 else None


def norme(v):
    return math.sqrt(sum(c * c for c in v))


def dipole(atomes, liens):
    """Somme des liaisons polarisées (Δχ ≥ 0,4), orientées vers l'atome δ−, pondérées par Δχ."""
    s = [0.0, 0.0, 0.0]
    for a, b in liens:
        (sa, pa), (sb, pb) = atomes[a], atomes[b]
        d = CHI[sb] - CHI[sa]
        if abs(d) >= 0.4:
            u = [pb[i] - pa[i] for i in range(3)]
            n = norme(u)
            s = [s[i] + d * u[i] / n for i in range(3)]
    return norme(s)


T = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]          # sommets d'un tétraèdre régulier


def tetra(centre, autres):
    at = {"c": (centre, (0, 0, 0))}
    for i, s in enumerate(autres):
        at[f"a{i}"] = (s, T[i])
    return at, [("c", f"a{i}") for i in range(len(autres))]


def h2o2(diedre):
    """H2O2 : O–O de 1,47, O–H de 0,97, angle O–O–H de 100°, angle dièdre donné (degrés)."""
    a, phi = math.radians(100), math.radians(diedre)
    o1, o2 = (-0.735, 0, 0), (0.735, 0, 0)
    u1 = (math.cos(a), math.sin(a), 0)                           # O1→H1 fait 100° avec O1→O2 = (1, 0, 0)
    u2 = (-u1[0], math.sin(a) * math.cos(phi), math.sin(a) * math.sin(phi))
    h1 = tuple(o1[i] + 0.97 * u1[i] for i in range(3))
    h2 = tuple(o2[i] + 0.97 * u2[i] for i in range(3))
    return {"o1": ("O", o1), "o2": ("O", o2), "h1": ("H", h1), "h2": ("H", h2)}, [("o1", "o2"), ("o1", "h1"), ("o2", "h2")]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def code_de(texte):
    return re.search(r"```python\n(.*?)```", texte, re.S).group(1)


def nombre(t):
    return Fr(re.search(r"\d+(?:\{,\}\d+)?", t).group(0).replace("{,}", "."))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_485.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_423.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours, "parties = titres du cours (I à IV)")
for mot in (r"\ce{HF}", "SiH4", "silane", "N2H4", "hydrazine", "C2H2", "éthyne", "CS2", "OF2", "NCl3", "NH2-", "amidure", "NF3",
            "COCl2", "phosgène", "HOCl", "hypochloreux", "CH3NH2", "méthylamine", "CF4", "CHF3", r"\ce{F2}", "H2O2", "oxygénée",
            "peroxyde", "HO2", "S–H", "S-H"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"espèce « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a1_enonce", "c4_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("delta" not in FIG["c4_enonce"] and "polaire" not in FIG["c4_enonce"], "c4_enonce : ne donne ni charges partielles ni polarité")
V.ok("delta" not in FIG["ex_enonce"] and "G_" not in FIG["ex_enonce"], "ex_enonce : ne donne ni charges partielles ni barycentres")
textes = [EXO["contexte"]]
for q in V.QUESTIONS:
    textes += [q["enonce"], q["explication"]] + q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

# ================================================================ schémas de Lewis
V.titre("Schémas de Lewis (atome par atome)")
for nom, (at, li, q) in LEWIS.items():
    tot, liants, nl, info = bilan_lewis(nom)
    val = sum(VAL[v["s"]] for v in at.values()) - q
    regles = all(e == (2 if at[k]["s"] == "H" else 8) for k, (e, _f) in info.items())
    charges = {k: f for k, (_e, f) in info.items() if f}
    signes = {k: at[k]["q"][0] for k in at if "q" in at[k]}
    ok_q = sum(charges.values()) == q and {k: ("+" if f > 0 else "-") for k, f in charges.items()} == signes
    V.ok(2 * tot == val and regles and ok_q,
         f"{nom} : {val} électrons = {tot} doublets ({liants} liants, {nl} non liants) ; duet/octet ; charges {signes or 'aucune'}")

# ================================================================ quiz 1
V.titre("Quiz 1 : valence et schémas de Lewis")
nl_F = len(LEWIS["HF"][0]["f"]["d"])
nb_F = len(liaisons_de("HF", "f"))
V.ok(VAL["F"] == VAL["Cl"] and 8 - VAL["F"] == nb_F, "a1 : F (colonne 17) : 7 électrons de valence, 1 liaison")
V.cle(Q["a1"], [c == f"forme {nb_F} liaison et porte {nl_F} doublets non liants" for c in Q["a1"]["choix"]])
_t, _l, _n, info = bilan_lewis("SiH4")
V.vf(Q["a2"], info["si"][0] == 8 and all(info[h][0] == 2 for h in ("h1", "h2", "h3", "h4")))
tot = bilan_lewis("N2H4")[0]
V.saisies(Q["a3"], tot, tol=0)
V.ok(bilan_lewis("N2H4")[1:3] == (5, 2), "a3 : 5 liants et 2 non liants")
par = {
    "triple": any(n == 3 for _a, _b, n, *_ in LEWIS["C2H2"][1]),
    "deux doubles": [n for _a, _b, n, *_ in LEWIS["CS2"][1]] == [2, 2],
    "2 nl sur O": len(LEWIS["OF2"][0]["o"]["d"]) == 2,
    "1 nl sur N": len(LEWIS["NCl3"][0]["n"]["d"]) == 1,
}
dr = Q["a4"]["droite"]
V.ok(all(par.values()) and "triple" in dr[0] and "deux doubles" in dr[1] and dr[2].startswith("deux doublets non liants")
     and dr[3].startswith("un seul doublet"), f"a4 : particularités recalculées {par}")
tot, liants, nl, info = bilan_lewis("NH2-")
ch = Q["a5"]["choix"]
V.cle(Q["a5"], [nombre(ch[0]) == 2 * tot, len(LEWIS["NH2-"][0]["n"]["d"]) == 1, (tot, liants) == (4, 2), info["n"][1] == -1,
                info["n"][0] < 8])

# ================================================================ quiz 2
V.titre("Quiz 2 : du schéma de Lewis à la géométrie")
g = geometrie("NF3", "n")
V.ok(g == "pyramidale", f"b1 : NF3 : {g}")
V.cle(Q["b1"], [c == g for c in Q["b1"]["choix"]])
gc = [geometrie("C2H2", c) for c in ("c1", "c2")]
V.ok(gc == ["linéaire", "linéaire"], f"b2 : directions autour des C : {[directions('C2H2', c) for c in ('c1', 'c2')]} → linéaire")
V.vf(Q["b2"], "coudée" in gc)
tot, liants, nl, _i = bilan_lewis("COCl2")
V.ok((tot, liants, nl) == (12, 4, 8), "b3 : 24 électrons, 12 doublets, 4 liants, 8 non liants")
V.saisies(Q["b3"], nl, tol=0)
et = Q["b4"]["etapes"]
tot, liants, nl, _i = bilan_lewis("HOCl")
V.ok(tot == 7 and "14" in et[0] and len(LEWIS["HOCl"][0]["o"]["d"]) == 2 and len(LEWIS["HOCl"][0]["cl"]["d"]) == 3
     and directions("HOCl", "o") == 4 and geometrie("HOCl", "o") == "coudée" and et[4].endswith("coudée"),
     "b4 : 14 électrons, 7 doublets, 2 + 3 non liants, 4 directions, coudée")
ch = Q["b5"]["choix"]
V.cle(Q["b5"], [len(LEWIS["CH3NH2"][0]["n"]["d"]) == 0, directions("CH3NH2", "c") == 4, geometrie("CH3NH2", "n") == "pyramidale",
                False, geometrie("CH3NH2", "c") == "tétraédrique"])

# ================================================================ quiz 3
V.titre("Quiz 3 : géométrie, électronégativité, polarité")
d = round(CHI["F"] - CHI["H"], 2)
V.ok(d == 1.78 and d >= 0.4, f"c1 : Δχ(H–F) = {d} : polarisée, δ− sur F")
V.cle(Q["c1"], [c.startswith("polarisée") and "fluor" in c for c in Q["c1"]["choix"]])
d = round(abs(CHI["S"] - CHI["H"]), 2)
V.saisies(Q["c2"], Fr(str(d)), tol=Q["c2"]["tolerance"])
V.ok(d < 0.4, "c2 : 0,38 < 0,4 : non polarisée")
at = {"o": ("O", (0, 0, 0)), "f1": ("F", T[0]), "f2": ("F", T[1])}
p_of2 = dipole(at, [("o", "f1"), ("o", "f2")])
V.ok(geometrie("OF2", "o") == "coudée" and p_of2 > 0.1, f"c3 : OF2 coudée, somme des liaisons polarisées = {p_of2:.2f} ≠ 0 : polaire")
V.vf(Q["c3"], p_of2 < 1e-9)
pol = {"CF4": dipole(*tetra("C", ["F"] * 4)), "CHF3": dipole(*tetra("C", ["H", "F", "F", "F"])),
       "HF": dipole({"a": ("H", (0, 0, 0)), "b": ("F", (1, 0, 0))}, [("a", "b")]),
       "F2": dipole({"a": ("F", (0, 0, 0)), "b": ("F", (1, 0, 0))}, [("a", "b")])}
attendu = ["apolaire" if pol[m] < 1e-9 else "polaire" for m in ("CF4", "CHF3", "HF", "F2")]
V.ok(attendu == ["apolaire", "polaire", "polaire", "apolaire"], f"c4 : polarités recalculées {attendu}")
V.ok([r.split(" :")[0] for r in Q["c4"]["droite"]] == attendu, "c4 : appariements conformes au calcul")
code = code_de(Q["c5"]["enonce"])
V.ok(all(len(l) <= 34 for l in code.splitlines()), "c5 : lignes de code de 34 caractères au plus (téléphone)")
aff = executer(code).splitlines()
V.ok(aff == ["Si-H -0.3", "S-H 0.38", "H-F -1.78"], f"c5 : le programme affiche {aff}")
vals = [float(l.split()[1]) for l in aff]
ch = Q["c5"]["choix"]
V.cle(Q["c5"], [f"`{aff[0]}`" in ch[0], CHI["H"] > CHI["Si"] and vals[0] < 0, "if" in code,
                [abs(v) >= 0.4 for v in vals] == [False, False, True], abs(vals[1]) >= 0.4])

# ================================================================ épreuve
V.titre("Épreuve : l'eau oxygénée")
tot, liants, nl, info = bilan_lewis("H2O2")
V.saisies(Q["x1"], 2 * tot, tol=0)
V.ok(2 * tot == 2 * VAL["H"] + 2 * VAL["O"] == 14, "x1 : 2 × 1 + 2 × 6 = 14")
V.vf(Q["x2"], VAL["O"] == len(liaisons_de("H2O2", "o1")))
V.cle(Q["x3"], [c == str(len(LEWIS["H2O2"][0]["o1"]["d"])) for c in Q["x3"]["choix"]])
V.vf(Q["x4"], all(info[k][0] == (2 if k.startswith("h") else 8) for k in info))
V.cle(Q["x5"], [c == geometrie("H2O2", "o1") == geometrie("H2O2", "o2") for c in Q["x5"]["choix"]])
pol_OH, pol_OO = abs(CHI["O"] - CHI["H"]) >= 0.4, abs(CHI["O"] - CHI["O"]) >= 0.4
V.ok(pol_OH and not pol_OO, "x6 : O–H polarisée (1,24), O–O non (0)")
V.cle(Q["x6"], [c == "les deux liaisons O–H seulement" for c in Q["x6"]["choix"]])
p_reel, p_plan = dipole(*h2o2(111)), dipole(*h2o2(180))
V.ok(p_reel > 0.5 and p_plan < 1e-9, f"x7 : dièdre 111° → {p_reel:.2f} (polaire) ; s'il était plan « en Z » → {p_plan:.1e} : la figure compte")
V.cle(Q["x7"], [c.startswith("polaire : $G_+$") for c in Q["x7"]["choix"]])
tot, liants, nl, info = bilan_lewis("HO2-")
ch = Q["x8"]["choix"]
V.cle(Q["x8"], [info["o1"][1] == -1, 2 * tot == nombre(ch[1]) == 14, (tot, liants) == (7, 2), False,
                len(LEWIS["HO2-"][0]["o2"]["d"]) == 3 and info["o2"][1] == -1])

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(P["c2"]["d"] == 0.38 and "0{,}38" in FIG["c2_corrige"], "c2_corrige : 0,38 sous le seuil")
V.ok(P["c4"] == {"CF": 1.43, "CH": 0.35, "HF": 1.78} and all(t in FIG["c4_corrige"] for t in ("1{,}43", "0{,}35", "1{,}78")),
     "c4_corrige : Δχ C–F, C–H, H–F")
V.ok(P["c5"]["affiche"] == aff, "c5_corrige : même affichage que le programme")
gp, gm = P["x7"]["Gp"], P["x7"]["Gm"]
cram = V.FIGM.H2O2_CRAM[0]
mil_h = ((cram["h1"]["p"][0] + cram["h2"]["p"][0]) / 2 + 1.0, (cram["h1"]["p"][1] + cram["h2"]["p"][1]) / 2)
mil_o = ((cram["o1"]["p"][0] + cram["o2"]["p"][0]) / 2 + 1.0, (cram["o1"]["p"][1] + cram["o2"]["p"][1]) / 2)
V.ok(abs(gp[0] - mil_h[0]) < 1e-9 and abs(gp[1] - mil_h[1]) < 1e-9 and abs(gm[0] - mil_o[0]) < 1e-9 and abs(gm[1] - mil_o[1]) < 1e-9
     and gp != gm, "x7_corrige : G+ au milieu des H, G− au milieu de O–O, distincts")
V.ok(cram["h1"]["p"][1] > 0 and cram["h2"]["p"][1] > 0 and "coin" in str(V.FIGM.H2O2_CRAM[1]) and "hach" in str(V.FIGM.H2O2_CRAM[1]),
     "ex_enonce : les deux H du même côté de O–O, un vers l'avant, un vers l'arrière (livre ouvert)")

V.fin()
