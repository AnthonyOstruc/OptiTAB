# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Molécules organiques et spectroscopie infrarouge » (physique-chimie Première, notion 485).

Chaque formule semi-développée des énoncés est lue (groupes, ramifications entre parenthèses, groupes −OH, −CHO,
−CO−, −COOH) : la formule brute est recomptée, le squelette carboné reconstruit, la chaîne la plus longue cherchée
parmi tous les chemins, puis le nom reconstruit (plus petits numéros, préfixes di-, groupe caractéristique au plus petit
numéro). Les graphes des figures (POINTS["graphes"]) passent par le même calcul. Les spectres des figures sont relus
domaine par domaine avec le tableau du cours.

    python verif_quiz.py
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
PREF = {1: "méth", 2: "éth", 3: "prop", 4: "but", 5: "pent", 6: "hex", 7: "hept", 8: "oct", 9: "non"}
MULT = {1: "", 2: "di", 3: "tri"}


# ================================================================ formules brutes
def compter(s):
    """Atomes d'une formule semi-développée condensée, parenthèses et multiplicateurs compris."""
    s = s.replace("-", "").replace("=", "")
    i = 0

    def seq():
        nonlocal i
        c = Counter()
        while i < len(s) and s[i] != ")":
            if s[i] == "(":
                i += 1
                sous = seq()
                i += 1                                            # « ) »
                m = re.match(r"\d+", s[i:])
                k = int(m.group(0)) if m else 1
                i += len(m.group(0)) if m else 0
                for e, n in sous.items():
                    c[e] += n * k
            else:
                m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                c[m.group(1)] += int(m.group(2) or 1)
                i += len(m.group(0))
        return c
    return seq()


def brute(s):
    c = compter(s)
    return "".join(f"{e}{c[e] if c[e] > 1 else ''}" for e in ("C", "H", "O") if c[e])


def ce(t):
    return re.search(r"\\ce\{([^}]*)\}", t).group(1)


# ================================================================ squelette carboné
class Graphe:
    def __init__(self):
        self.adj, self.fonction = {}, {}

    def carbone(self):
        k = len(self.adj)
        self.adj[k] = set()
        return k

    def lier(self, a, b):
        self.adj[a].add(b)
        self.adj[b].add(a)


def decouper(s):
    morceaux, prof, cur = [], 0, ""
    for ch in s:
        if ch == "-" and prof == 0:
            morceaux.append(cur)
            cur = ""
            continue
        prof += (ch == "(") - (ch == ")")
        cur += ch
    return morceaux + [cur]


def chaine(s, g, attache=None):
    """Ajoute au graphe g la chaîne écrite s ; renvoie le premier carbone."""
    premier, prec = None, attache
    for m in decouper(s):
        if m == "OH":
            g.fonction[prec] = "alcool"
            continue
        r = re.fullmatch(r"\((CH2)\)(\d+)", m)
        if r:
            for _ in range(int(r.group(2))):
                k = g.carbone()
                if prec is not None:
                    g.lier(prec, k)
                premier = k if premier is None else premier
                prec = k
            continue
        k = g.carbone()
        if prec is not None:
            g.lier(prec, k)
        premier = k if premier is None else premier
        if m == "COOH":
            g.fonction[k] = "acide"
        elif m == "CHO":
            g.fonction[k] = "aldéhyde"
        elif m == "CO":
            g.fonction[k] = "cétone"
        for br, mult in re.findall(r"\(([^()]*)\)(\d*)", m):
            for _ in range(int(mult or 1)):
                if br == "OH":
                    g.fonction[k] = "alcool"
                else:
                    chaine(br, g, attache=k)
        prec = k
    return premier


def graphe_de(s):
    g = Graphe()
    chaine(s, g)
    return g


def graphe_figure(nom):
    d = POINTS["graphes"][nom]
    g = Graphe()
    ids = {k: g.carbone() for k, (t, c) in d["groupes"].items() if c}
    for k, (t, c) in d["groupes"].items():
        if t in ("CHO", "COOH"):
            g.fonction[ids[k]] = {"CHO": "aldéhyde", "COOH": "acide"}[t]
    for a, b, _n in d["liens"]:
        if a in ids and b in ids:
            g.lier(ids[a], ids[b])
    return g


def chemins_longs(g):
    """Tous les chemins les plus longs entre deux carbones (le squelette est un arbre)."""
    def chemin(a, b):
        pere, file = {a: None}, [a]
        while file:
            u = file.pop(0)
            for v in g.adj[u]:
                if v not in pere:
                    pere[v] = u
                    file.append(v)
        c = [b]
        while c[-1] != a:
            c.append(pere[c[-1]])
        return c[::-1]
    tous = [chemin(a, b) for a in g.adj for b in g.adj if a != b] or [[next(iter(g.adj))]]
    n = max(len(c) for c in tous)
    return [c for c in tous if len(c) == n]


def taille_branche(g, depart, interdit):
    vus, pile = {depart}, [depart]
    while pile:
        u = pile.pop()
        for v in g.adj[u]:
            if v not in vus and v not in interdit:
                vus.add(v)
                pile.append(v)
    return len(vus)


def nommer(g):
    fct = next(iter(g.fonction.items()), None)
    meilleurs = []
    candidats = chemins_longs(g)
    if fct:
        avec = [c for c in candidats if fct[0] in c]
        if not avec:                                              # chaîne la plus longue qui contient le groupe
            tous = [c for n in range(len(g.adj), 0, -1) for c in chemins_par_longueur(g, n) if fct[0] in c]
            avec = [c for c in tous if len(c) == len(tous[0])]
        candidats = avec
    for c in candidats:
        subs = []
        for i, k in enumerate(c, 1):
            for v in g.adj[k]:
                if v not in c:
                    subs.append((i, taille_branche(g, v, set(c))))
        locf = c.index(fct[0]) + 1 if fct else None
        meilleurs.append((-len(subs), locf or 0, sorted(i for i, _ in subs), c, subs, locf))
    meilleurs.sort(key=lambda t: (t[0], t[1], t[2]))
    _, _, _, c, subs, locf = meilleurs[0]
    noms = {}
    for i, t in subs:
        noms.setdefault({1: "méthyl", 2: "éthyl"}[t], []).append(i)
    prefixe = "-".join(f"{','.join(map(str, sorted(p)))}-{MULT[len(p)]}{n}" for n, p in sorted(noms.items()))
    racine = PREF[len(c)]
    if not fct:
        return prefixe + racine + "ane", c
    typ = fct[1]
    if typ == "alcool":
        return f"{prefixe}{racine}an-{locf}-ol", c
    if typ == "cétone":
        return f"{prefixe}{racine}an-{locf}-one", c
    if typ == "aldéhyde":
        return f"{prefixe}{racine}anal", c
    return f"acide {prefixe}{racine}anoïque", c


def chemins_par_longueur(g, n):
    res = []

    def dfs(c):
        if len(c) == n:
            res.append(list(c))
            return
        for v in g.adj[c[-1]]:
            if v not in c:
                dfs(c + [v])
    for a in g.adj:
        dfs([a])
    return res


def famille(s):
    g = graphe_de(s)
    return next(iter(g.fonction.values()), "alcane")


def nom(s):
    return nommer(graphe_de(s))[0]


def ramifie(g):
    return max(len(v) for v in g.adj.values()) >= 3


# ================================================================ spectres
TABLE = {}
for lig in re.findall(r"^\| (O–H d’un alcool|O–H d’un acide|C–H|C=O|C–O) \| \$(\d+)\$ à \$(\d+)\$ \|", Path(__file__).resolve()
                      .parents[1].joinpath("cours_487.txt").read_text(encoding="utf-8"), re.M):
    TABLE[lig[0]] = (int(lig[1]), int(lig[2]))
T = V.FIGM.transmittance


def present(bandes, domaine, seuil=55):
    a, b = TABLE[domaine]
    return min(T(bandes, s) for s in range(a, b + 1, 5)) < seuil


def o_h_acide(bandes):
    """Bande très large de l'O–H d'un acide : elle descend encore nettement à 2 600 cm⁻¹."""
    return T(bandes, 2600) < 85


def famille_spectre(bandes):
    co = present(bandes, "C=O")
    oh_acide = o_h_acide(bandes)
    oh_alcool = present(bandes, "O–H d’un alcool") and not oh_acide
    if co and oh_acide:
        return "acide carboxylique"
    if co:
        return "cétone ou aldéhyde"
    return "alcool" if oh_alcool else "alcane"


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_487.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_425.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours, "parties = titres du cours (I à IV)")
V.ok(len(TABLE) == 5, f"tableau infrarouge du cours relu ({len(TABLE)} lignes)")
for mot in ("2-méthylpropanoïque", "nonane", "2,2-diméthylbutane", "2,3-diméthylbutane", "2-méthylhexane", "3-méthylpentane",
            "hexan-3-one", "hexan-2-one", "hexanoïque", "3-méthylbutanal", "pentan-2-ol", "pentan-1-ol", "pentanal",
            "pentanoïque", "3-méthylbutanoïque", "3{,}45", "1\\,705", "1\\,720", "3\\,320"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a2_enonce", "a5_enonce", "c4_enonce", "c5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "num")), f"figure d'énoncé « {n} » sans vert ni numéros")
V.ok(not any(m in FIG["c4_enonce"] + FIG["c5_enonce"] + FIG["ex_enonce"] for m in ("O–H", "C=O", "alcool", "acide")),
     "spectres des énoncés : aucune bande nommée")

# ================================================================ quiz 1
V.titre("Quiz 1 : formules et alcanes")
f1 = ce(Q["a1"]["enonce"])
V.ok(nom(f1) == "acide 2-méthylpropanoïque", f"a1 : nom recalculé « {nom(f1)} »")
V.cle(Q["a1"], [ce(c) == brute(f1) for c in Q["a1"]["choix"]])
g2 = graphe_figure("a2")
V.ok(len(g2.adj) == 5 and nommer(g2)[0] == "pentane", f"a2 : figure = {nommer(g2)[0]}")
V.vf(Q["a2"], ramifie(g2))
V.saisies(Q["a3"], 2 * 9 + 2, tol=0)
V.ok(brute("CH3-(CH2)7-CH3") == "C9H20" and POINTS["a3"]["H"] == 20, "a3 : CH3-(CH2)7-CH3 = C9H20")
noms4 = [nom(ce(g)) for g in Q["a4"]["gauche"]]
V.ok(noms4 == Q["a4"]["droite"], f"a4 : noms recalculés {noms4}")
V.ok(all(brute(ce(g)) == "C6H14" for g in Q["a4"]["gauche"][:3]) and brute(ce(Q["a4"]["gauche"][3])) == "C7H16",
     "a4 : formules brutes C6H14 (×3) et C7H16")
V.ok([nommer(graphe_figure(k))[0] for k in ("a4a", "a4b", "a4c")] == ["2,2-diméthylbutane", "2,3-diméthylbutane", "2-méthylhexane"],
     "a4_corrige : les trois squelettes dessinés portent les noms affichés")
for k, t in (("a4a", "2,2-diméthylbutane"), ("a4b", "2,3-diméthylbutane"), ("a4c", "2-méthylhexane")):
    V.ok(t in FIG["a4_corrige"], f"a4_corrige : légende « {t} »")
g5 = graphe_figure("a5")
n5, c5 = nommer(g5)
h5 = sum({"CH$_3$": 3, "CH$_2$": 2, "CH": 1}[t] for t, c in POINTS["graphes"]["a5"]["groupes"].values() if c)
V.ok(len(c5) == 5 and n5 == "3-méthylpentane", f"a5 : chaîne de {len(c5)} carbones, nom {n5}")
V.cle(Q["a5"], [len(c5) == 5, n5 == "2-éthylbutane", n5 == "3-méthylpentane", (len(g5.adj), h5) == (6, 14), not ramifie(g5)])
V.ok(nommer(graphe_figure("a5c"))[0] == n5, "a5_corrige : même squelette que l'énoncé")

# ================================================================ quiz 2
V.titre("Quiz 2 : alcanes et familles")
f = ce(Q["b1"]["enonce"])
V.ok(nom(f) == "hexan-3-one", f"b1 : nom recalculé « {nom(f)} »")
V.cle(Q["b1"], [c == famille(f) for c in Q["b1"]["choix"]])
fa, fb = ce(Q["b2"]["enonce"]), "CH3-CH2-CH2-CH2-CH2-CH3"
V.ok(nom(fa) == "2,3-diméthylbutane" and nom(fb) == "hexane", "b2 : noms recalculés")
V.vf(Q["b2"], brute(fa) == brute(fb) and ramifie(graphe_de(fa)) != ramifie(graphe_de(fb)))
f = "CH3-CH2-CH2-CH2-CH2-COOH"
V.ok(nom(f) == "acide hexanoïque" and brute(f) == "C6H12O2", f"b3 : {nom(f)} = {brute(f)}")
V.saisies(Q["b3"], compter(f)["H"], tol=0)
f = ce(Q["b4"]["enonce"])
n4, c4 = nommer(graphe_de(f))
V.ok(n4 == "3-méthylbutanal" and len(c4) == 4, f"b4 : {n4}, chaîne de {len(c4)} carbones")
V.ok(Q["b4"]["etapes"][-1].endswith(n4) and "4 carbones" in Q["b4"]["etapes"][1] and "carbone 3" in Q["b4"]["etapes"][3],
     "b4 : étapes cohérentes avec le calcul")
f = ce(Q["b5"]["enonce"])
one, un_ol = ce(Q["b5"]["choix"][3]), ce(Q["b5"]["choix"][4])
V.ok(nom(f) == "pentan-2-ol" and nom(one) == "pentan-2-one" and nom(un_ol) == "pentan-1-ol", "b5 : noms recalculés")
V.cle(Q["b5"], [famille(f) == "alcool", nom(f) == "pentan-4-ol", ce(Q["b5"]["choix"][2]) == brute(f),
                brute(one) == brute(f), brute(un_ol) == brute(f) and nom(un_ol) != nom(f)])

# ================================================================ quiz 3
V.titre("Quiz 3 : familles et infrarouge")
a, b = TABLE["C=O"]
V.cle(Q["c1"], [f"{a // 1000}\\,{a % 1000:03d}" in c and f"{b // 1000}\\,{b % 1000:03d}" in c and "fine" in c for c in Q["c1"]["choix"]])
f = ce(Q["c2"]["enonce"])
V.ok(nom(f) == "hexan-2-one", f"c2 : nom recalculé « {nom(f)} »")
V.vf(Q["c2"], famille(f) == "aldéhyde")
sig = 1 / 3.45e-4
V.saisies(Q["c3"], sig, tol=Q["c3"]["tolerance"])
V.ok(TABLE["C–H"][0] <= sig <= TABLE["C–H"][1], f"c3 : {sig:.0f} cm⁻¹ dans le domaine C–H")
SP = POINTS["spectres"]
V.ok(famille_spectre(SP["c4"]) == "alcool", "c4 : spectre relu : alcool")
V.cle(Q["c4"], [c == famille_spectre(SP["c4"]) for c in Q["c4"]["choix"]])
A, B = SP["c5A"], SP["c5B"]
V.ok(famille_spectre(A) == "alcool" and famille_spectre(B) == "acide carboxylique", "c5 : A alcool, B acide carboxylique")
co_b = min(range(1650, 1751), key=lambda s: T(B, s))
V.cle(Q["c5"], [present(A, "O–H d’un alcool"), not (o_h_acide(B) or present(B, "O–H d’un alcool")),
                abs(co_b - 1720) <= 5, famille_spectre(B) == "acide carboxylique", False])

# ================================================================ épreuve
V.titre("Épreuve : du pentan-1-ol à l'acide pentanoïque")
ol = "CH3-CH2-CH2-CH2-CH2-OH"
V.ok(ce(EXO["contexte"]) == ol and nom(ol) == "pentan-1-ol", "contexte : formule du pentan-1-ol")
V.cle(Q["x1"], [ce(c) == brute(ol) for c in Q["x1"]["choix"]])
V.vf(Q["x2"], nom(ol).endswith("-1-ol"))
V.cle(Q["x3"], [nom(ce(c)) == "pentanal" for c in Q["x3"]["choix"]])
NOMS = {"pentan-1-ol": ol, "pentanal": "CH3-CH2-CH2-CH2-CHO", "pentan-3-one": "CH3-CH2-CO-CH2-CH3",
        "acide pentanoïque": "CH3-CH2-CH2-CH2-COOH"}
FAM = {"alcool": "alcool", "aldéhyde": "aldéhyde", "cétone": "cétone", "acide": "acide carboxylique"}
V.ok(all(nom(s) == n for n, s in NOMS.items()), "x4 : les quatre formules redonnent les quatre noms")
V.ok([FAM[famille(NOMS[g])] for g in Q["x4"]["gauche"]] == Q["x4"]["droite"], "x4 : familles recalculées")
P = SP["P"]
co_p = min(range(1650, 1751), key=lambda s: T(P, s))
V.ok(famille_spectre(P) == "acide carboxylique" and abs(co_p - 1705) <= 3, f"x5 : spectre de P : acide, C=O à {co_p} cm⁻¹")
V.cle(Q["x5"], [c == "l'acide pentanoïque" for c in Q["x5"]["choix"]])
lam = 1e4 / 1705
V.saisies(Q["x6"], lam, tol=Q["x6"]["tolerance"])
V.ok(abs(POINTS["x6"]["lambda_um"] - lam) < 1e-12 and lam > 0.8, f"x6 : λ = {lam:.3f} µm > 0,8 µm")
CO = {"alcool": False, "aldéhyde": True, "acide": True}
OH = {"alcool": True, "aldéhyde": False, "acide": True}
V.cle(Q["x7"], [not CO[famille(ol)], CO[famille(NOMS["pentanal"])], not OH[famille(NOMS["pentanal"])], False, False])
iso, ac = ce(Q["x8"]["enonce"]), "CH3-CH2-CH2-CH2-COOH"
V.ok(nom(iso) == "acide 3-méthylbutanoïque" and brute(iso) == brute(ac) == "C5H10O2", "x8 : isomères C5H10O2")
V.cle(Q["x8"], [brute(iso) == brute(ac) and ramifie(graphe_de(iso)) and not ramifie(graphe_de(ac)), nom(iso) == nom(ac),
                brute(iso) == "C4H8O2", famille(iso) == "cétone"])
V.ok(nommer(graphe_figure("x8"))[0] == "acide 3-méthylbutanoïque", "x8_corrige : squelette dessiné ramifié sur le carbone 3")

# ================================================================ figures
V.titre("Figures")
V.ok("2899" not in FIG["c3_corrige"] and "2\\,899" in FIG["c3_corrige"] and abs(POINTS["c3"]["sigma"] - sig) < 1e-9, "c3_corrige : 2 899 cm⁻¹")
V.ok("5{,}87" in FIG["x6_corrige"], "x6_corrige : 5,87 µm")
V.ok(nommer(graphe_figure("b4"))[0] == "3-méthylbutanal", "b4_corrige : méthyl sur le carbone 3 du squelette dessiné")
V.fin()
