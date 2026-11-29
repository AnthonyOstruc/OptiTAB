# -*- coding: utf-8 -*-
r"""Vérification mathématique et structurelle de la notion 138 (6e : Solides, assemblages et volumes).

    python verif_138.py

1. Toutes les chaînes de calcul des textes (cours, fiche, énoncés, corrigés, solutions) sont relues :
   chaque « = », « < », « > »… est vérifié en rationnels exacts (sympy).
2. Les données des figures (figures/figures.py) sont relues et recalculées indépendamment :
   hauteurs des piles, vues de dessus / face / gauche / droite, nombres de cubes, étages,
   cubes cachés, plus petit et plus grand nombre de cubes compatibles avec des vues (recherche
   exhaustive), cube percé, faces / arêtes / sommets et arêtes cachées des solides dessinés.
3. Toutes les réponses des textes sont recalculées et comparées.
4. Structure : 10 exercices, Id, types et progression, questions énoncé = corrigé = solution,
   rubriques des corrigés, images appelées = déclarées, figures d'énoncé sans vert, exemples
   du cours différents des exercices, aucune mention du brevet.
Code de sortie 0 seulement si tout est bon.
"""
import importlib.util
import itertools
import json
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
R = sp.Rational
ok, ko = [0], []


def check(cond, msg):
    if cond:
        ok[0] += 1
    else:
        ko.append(msg)


def eq(a, b, msg):
    check(sp.nsimplify(a) == sp.nsimplify(b), f"{msg} : {a} ≠ {b}")


def lire(nom):
    """Texte du fichier, espaces insécables (nombre et unité collés) lus comme des espaces."""
    t = (ICI / nom).read_text(encoding="utf-8")
    check("\u0001" not in t, f"{nom} : caractère de contrôle parasite")
    return t.replace(" ", " ")


spec = importlib.util.spec_from_file_location("fig138", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

COURS, FICHE, EXOS = lire("cours_146.txt"), lire("fiche_216.txt"), lire("exercices.txt")

# ====================================================================== 1. chaînes de calcul
RELS = [r"\leqslant", r"\geqslant", r"\leq", r"\geq", r"\neq", r"\le", r"\ge", "=", "<", ">"]
REL_RE = re.compile("(" + "|".join(re.escape(r) for r in RELS) + ")")
UNITE_RE = re.compile(r"\\text\{\s*(mm|cm|dm|m|km|L|dL|cL|mL|cm²|cm³)\s*\}(\^3|\^2)?")


def expr(s):
    s = s.strip().strip("&").strip()
    s = s.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\!", "")
    s = s.replace("\\times", "*").replace("\\div", "/").replace("\\left(", "(").replace("\\right)", ")")
    s = s.replace("−", "-").replace("\\quad", " ").strip().rstrip(".,;").strip()
    if not s or not re.fullmatch(r"[0-9.+\-*/() ]+", s) or not re.search(r"\d", s):
        return None
    s = re.sub(r"(\d+\.\d+|\d+)", lambda m: "R('%s')" % m.group(1), s)
    try:
        return sp.nsimplify(eval(s, {"R": R}))
    except Exception:
        return None


def verifier_chaine(chaine, ou):
    morceaux = REL_RE.split(chaine)
    cotes, rels = morceaux[0::2], morceaux[1::2]
    vals = [expr(c) for c in cotes]
    n = 0
    for i, rel in enumerate(rels):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            continue
        n += 1
        t = f"{ou} : « {cotes[i].strip()} {rel} {cotes[i + 1].strip()} »"
        if rel == "=":
            check(sp.simplify(a - b) == 0, "égalité fausse " + t)
        elif rel == "<":
            check(a < b, "inégalité fausse " + t)
        elif rel == ">":
            check(a > b, "inégalité fausse " + t)
        elif rel in (r"\leqslant", r"\leq", r"\le"):
            check(a <= b, "inégalité fausse " + t)
        elif rel in (r"\geqslant", r"\geq", r"\ge"):
            check(a >= b, "inégalité fausse " + t)
        elif rel == r"\neq":
            check(a != b, "différence fausse " + t)
    return n


def formules(texte):
    out = [m.group(1) for m in re.finditer(r"\$\$(.+?)\$\$", texte, re.S)]
    reste = re.sub(r"\$\$(.+?)\$\$", " ", texte, flags=re.S)
    out += [m.group(1) for m in re.finditer(r"\$(.+?)\$", reste, re.S)]
    return out


def chaines(formule):
    f = formule.replace("\\begin{aligned}", "").replace("\\end{aligned}", "").replace("\\qquad", " ; ")
    if len(set(m.group(1) for m in UNITE_RE.finditer(f))) > 1:
        return []          # changement d'unité (1 L = 1 000 mL…) : contrôlé à part
    f = UNITE_RE.sub("", f)
    res = []
    for ligne in re.split(r"\\\\", f):
        l = ligne.strip()
        if not l:
            continue
        if res and REL_RE.match(l.lstrip("&").strip()):
            res[-1] += " " + l.replace("&", "")
        else:
            res.append(l.replace("&", ""))
    out = []
    for c in res:
        out += [x for x in c.split(";") if x.strip()]
    return out


n_rel = 0
for nom, t in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for fo in formules(t):
        for c in chaines(fo):
            n_rel += verifier_chaine(c, nom)
check(n_rel >= 100, f"trop peu de relations vérifiées automatiquement ({n_rel})")
# test du lecteur : une erreur volontaire doit être détectée
_avant = len(ko)
verifier_chaine("4 + 3 = 8", "test")
check(len(ko) == _avant + 1, "le lecteur de chaînes ne détecte pas une erreur volontaire")
if len(ko) == _avant + 1:
    ko.pop()

# conversions de contenance écrites dans le cours et la fiche
for t in (COURS, FICHE):
    check(("1 \\text{ L} = 10 \\text{ dL} = 100 \\text{ cL} = 1\\,000 \\text{ mL}" in t)
          or ("$1$ L $= 10$ dL $= 100$ cL $= 1\\,000$ mL" in t), "relation 1 L = 10 dL = 100 cL = 1 000 mL absente")
eq(10 * 10 * 10, 1000, "1 L = 1 000 cm³ (cube de 10 cm)")

# ====================================================================== 2. outils indépendants (assemblages)


def total(H):
    return sum(H.values())


def etages(H):
    hm = max(H.values())
    return [sum(1 for h in H.values() if h > k) for k in range(hm)]


def vues(H):
    nI = max(i for i, _ in H) + 1
    nJ = max(j for _, j in H) + 1
    face = tuple(max(H.get((i, j), 0) for j in range(nJ)) for i in range(nI))
    droite = tuple(max(H.get((i, j), 0) for i in range(nI)) for j in range(nJ))   # avant d'abord
    dessus = frozenset(c for c, h in H.items() if h > 0)
    return face, droite, tuple(reversed(droite)), dessus


def recherche(cases, face=None, droite=None, hmax=4):
    """Tous les plans de hauteurs (1..hmax sur chaque case occupée) compatibles avec les vues."""
    sols = []
    for hs in itertools.product(range(1, hmax + 1), repeat=len(cases)):
        H = dict(zip(cases, hs))
        f, d, _, _ = vues(H)
        if (face is None or f == face) and (droite is None or d == droite):
            sols.append(H)
    return sols


# cohérence des outils de figures.py avec les outils indépendants
for nom, H in (("cours", FIG.H_COURS), ("3546", FIG.H3546), ("3550", FIG.H3550), ("3560", FIG.H3560),
               *[("3562" + k, h) for k, h in FIG.H3562.items()]):
    f, d, g, _ = vues(H)
    check(tuple(FIG.v_face(H)) == f, f"{nom} : vue de face de la figure")
    check(tuple(FIG.v_droite(H)) == d, f"{nom} : vue de droite de la figure")
    check(tuple(FIG.v_gauche(H)) == g, f"{nom} : vue de gauche de la figure")
    check(len(FIG.piles(H)) == total(H), f"{nom} : nombre de cubes dessinés")
    # lisibilité : chaque pile arrière est au moins aussi haute que la pile avant (haut visible)
    nI = max(i for i, _ in H) + 1
    for i in range(nI):
        hb, hf = H.get((i, 1), 0), H.get((i, 0), 0)
        if hf and nom != "3560":
            check(hb >= hf, f"{nom} : la pile arrière {i} est cachée par la pile avant")

# --- cours
H = FIG.H_COURS
eq(total(H), 10, "cours : 10 cubes")
check(etages(H) == [6, 3, 1], "cours : étages 6, 3, 1")
f, d, g, dessus = vues(H)
check(f == (2, 3, 1) and d == (2, 3) and g == (3, 2) and len(dessus) == 6, "cours : vues")
check("$2 + 3 + 1 + 1 + 2 + 1 = 10$" in COURS and "$6 + 3 + 1 = 10$" in COURS, "cours : comptages écrits")
check("$1$, $2$, $1$ cubes dans la rangée avant et $2$, $3$, $1$ cubes dans la rangée arrière" in COURS,
      "cours : hauteurs écrites = figure")
eq(5 * 2, 10, "cours pavé couche"); eq(10 * 3, 30, "cours pavé"); eq(4 * 4 * 4, 64, "cours cube 4 cm")
eq(4 * 4, 16, "cours cube 4 cm couche"); eq(16 * 4, 64, "cours cube 4 cm couches")
eq(10 * 5 * 20, 1000, "cours boîte de 1 L")
check(len({c for c in [(0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 0, 0), (2, 0, 0), (2, 0, 1)]}) == 6, "cours Q : 6 cubes")
eq(5 * 5 * 5, 125, "fiche cube 5 cm")

# --- solides dessinés : faces, arêtes, sommets


def fas(S):
    return len(S.F), len(S.aretes), len(S.V)


v = FIG.Vue(1, (0, 0))
check(fas(FIG.pave(1, 1, 1, v)) == (6, 12, 8), "cube : 6, 12, 8")
check(fas(FIG.pave(1.7, 0.7, 0.6, v)) == (6, 12, 8), "pavé : 6, 12, 8")
check(fas(FIG.tente(0, 0, 1.2, 0.85, 1.2, v)) == (5, 9, 6), "prisme droit triangulaire : 5, 9, 6")
check(fas(FIG.pyramide(1.05, 1.25, v)) == (5, 8, 5), "pyramide à base carrée : 5, 8, 5")
for S, nom in ((FIG.pave(1.7, 0.7, 0.6, v), "pavé"), (FIG.pave(1, 1, 1, v), "cube")):
    c = S.cachees()
    check(len(c) == 3 and all("D" in e for e in c), f"{nom} : 3 arêtes cachées issues du sommet arrière gauche du bas")
for (fa, ar, so) in ((6, 12, 8), (5, 9, 6), (5, 8, 5), (4, 6, 4)):
    eq(fa + so - ar, 2, "relation d'Euler (contrôle des décomptes)")
eq(1 + 3, 4, "pyramide triangulaire faces"); eq(3 + 3, 6, "pyramide triangulaire arêtes")

# ====================================================================== 3. exercices
# --- 3545
for a, b in ((4 + 4 + 4, 12), (4 + 4, 8), (2 + 3, 5), (3 + 3 + 3, 9), (3 + 3, 6), (1 + 4, 5), (4 + 1, 5), (12 - 3, 9)):
    eq(a, b, "3545 décomptes")

# --- 3546
H = FIG.H3546
check(len(H) == 6, "3546 : 6 piles")
check([H[(i, 1)] for i in range(3)] == [2, 3, 3] and [H[(i, 0)] for i in range(3)] == [1, 1, 2], "3546 : hauteurs écrites = figure")
eq(total(H), 12, "3546 total"); check(etages(H) == [6, 4, 2], "3546 étages 6, 4, 2")
eq(3 * 2 * 3 - total(H), 6, "3546 complément")
manque = [3 - H[(i, 0)] for i in range(3)], [3 - H[(i, 1)] for i in range(3)]
check(manque == ([2, 2, 1], [1, 0, 0]), "3546 manques pile par pile")

# --- 3547
A, B, C = FIG.A3547, FIG.B3547, FIG.C3547
check((len(A), len(B), len(C)) == (6, 8, 8), "3547 : 6, 8, 8 cubes")


def caches(S):
    """Cubes dont les trois faces visibles (avant, dessus, droite) sont collées à un voisin."""
    return {(i, j, k) for (i, j, k) in S if (i, j - 1, k) in S and (i, j, k + 1) in S and (i + 1, j, k) in S}


check(caches(B) == {(0, 1, 0)}, "3547 : B a exactement un cube caché, l'arrière gauche du bas")
check(caches(A) == set() and caches(C) == set(), "3547 : A et C n'ont pas de cube caché")
eq(2 * 2 * 2, 8, "3547 arête 2 cm")

# --- 3550
H = FIG.H3550
f, d, g, dessus = vues(H)
check(f == (3, 1, 2), "3550 vue de face 3, 1, 2")
check(d == (2, 3) and g == (3, 2), "3550 vues de droite 2, 3 et de gauche 3, 2")
check(dessus == {(0, 1), (1, 1), (2, 1), (0, 0), (2, 0)}, "3550 vue de dessus (milieu avant vide)")
eq(total(H), 9, "3550 : 9 cubes"); eq(sum(f), 6, "3550 : 6 carrés de face")

# --- 3562
cases = [(i, j) for i in range(3) for j in range(2)]
B = FIG.H3562["B"]
fB, dB, _, desB = vues(B)
check(fB == (1, 3, 2) and dB == (1, 3) and len(desB) == 6, "3562 : vues données = vues de B")
fA, dA, _, desA = vues(FIG.H3562["A"])
check(fA == fB and dA == dB and desA != desB, "3562 : A ne diffère que par la vue de dessus")
fC, dC, _, desC = vues(FIG.H3562["C"])
check(fC == fB and desC == desB and dC != dB and dC == (2, 3), "3562 : C ne diffère que par la vue de droite")
eq(total(B), 9, "3562 : 9 cubes")
sols = recherche(cases, face=(1, 3, 2))
check(min(map(total, sols)) == 9 and max(map(total, sols)) == 12, "3562 : de 9 à 12 cubes avec deux vues")
sols3 = recherche(cases, face=(1, 3, 2), droite=(1, 3))
check(len(sols3) == 1 and sols3[0] == B, "3562 : avec la vue de droite, B est le seul assemblage possible")
eq(2 + 4 + 3, 9, "3562 min"); eq((1 + 3 + 2) * 2, 12, "3562 max")

# --- 3552
eq(5 * 3, 15, "3552 couche"); eq(15 * 4, 60, "3552 pavé"); eq(5 * 3 * 4, 60, "3552 produit")
eq(3 * 3 * 3, 27, "3552 cube"); eq(4 * 3 * 9, 108, "3552 A"); eq(6 * 5 * 4, 120, "3552 B")
check(4 * 3 * 9 < 6 * 5 * 4 and 9 > 4, "3552 : la plus haute n'est pas la plus grande")

# --- 3559
eq(R(8, 2), 4, "3559 longueur"); eq(R(6, 2), 3, "3559 largeur"); eq(R(4, 2), 2, "3559 hauteur")
eq(4 * 3 * 2, 24, "3559 cubes"); eq(2 ** 3, 8, "3559 cube de bois"); eq(24 * 8, 192, "3559 boîte")
eq(8 * 6 * 4, 192, "3559 vérification"); eq(R(192, 24), 8, "3559 rapport 8")
check(8 % 3 != 0, "3559 : 8 n'est pas un multiple de 3")

# --- 3560
H = FIG.H3560
check([H[(i, 0)] for i in range(4)] == [4, 3, 2, 1] and H == {(i, 1): H[(i, 0)] for i in range(4)} | {(i, 0): H[(i, 0)] for i in range(4)},
      "3560 : deux rangées identiques 4, 3, 2, 1")
eq(total(H), 20, "3560 total"); check(etages(H) == [8, 6, 4, 2], "3560 étages")
eq(4 * 2 * 4 - 20, 12, "3560 complément"); eq(sum(range(1, 7)) * 2, 42, "3560 six marches")

# --- 3561
P = FIG.PERCE
eq(len(P), 20, "3561 cubes restants")
check([sum(1 for c in P if c[2] == k) for k in (2, 1, 0)] == [8, 4, 8], "3561 étages 8, 4, 8")
t1 = {(1, j, 1) for j in range(3)}
t2 = {(i, 1, 1) for i in range(3)}
t3 = {(1, 1, k) for k in range(3)}
check((len(t1), len(t2 - t1), len(t3 - t1 - t2)) == (3, 2, 2), "3561 : 3, puis 2, puis 2 cubes retirés")
check(sorted(c for c in P if c[2] == 1) == [(0, 0, 1), (0, 2, 1), (2, 0, 1), (2, 2, 1)], "3561 : étage du milieu = les 4 coins")

# --- 3565
a, b, c = FIG.AQ
check((a, b, c) == (50, 30, 40), "3565 dimensions de la figure")
eq(R(a, 10) * R(b, 10) * R(c, 10), 60, "3565 contenance")
eq(R(a, 10) * R(b, 10) * 3, 45, "3565 eau 30 cm"); eq(R(45, 5), 9, "3565 seaux"); eq(60 - 45, 15, "3565 place libre")

# ====================================================================== 4. réponses écrites dans les solutions
SOL_ATTENDUES = {
    "3545": ["$12$ arêtes", "$5$, $9$, $6$", "$5$, $8$, $5$", "$3$ arêtes cachées"],
    "3546": ["$6$ piles", "$12$ cubes", "$12$ cm³", "$18 - 12 = 6$ cubes"],
    "3547": ["A : $6$ cm³ ; B : $8$ cm³ ; C : $8$ cm³", "$2 \\times 2 \\times 2 = 8$ cm³"],
    "3550": ["$3$, $1$ et $2$ carrés", "$9$ cubes", "$6$ carrés pour $9$ cubes"],
    "3562": ["1. B", "$9$ cubes", "De $9$ à $12$ cubes"],
    "3552": ["$15$ cubes par couche", "$60$ cm³", "= 27$ cm³", "$108$ cm³", "$120$ cm³"],
    "3559": ["= 24$ cubes", "= 192$ cm³", "$8$ fois plus"],
    "3560": ["$20$ cubes", "= 12$ cubes", "$42$ cubes"],
    "3561": ["$27$ cm³", "= 20$ cm³"],
    "3565": ["$5$ plaques", "= 60$ cubes", "$60$ L", "= 45$ L", "= 9$ seaux"],
}

# ====================================================================== 5. structure
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M) if b.strip()]
check(len(blocs) == 10, f"10 exercices attendus ({len(blocs)})")
types = []
corr = json.loads(lire("figures/correspondance.json"))
meta = json.loads(lire("source_en_ligne/meta.json"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
retires = {int(m.group(1)) for m in re.finditer(r"^(\d+)", lire("exercices_retires.txt"), re.M)}
gardes = set()
for b in blocs:
    titre = b.splitlines()[0].replace("===", "").strip()
    eid = re.search(r"^Id:\s*(\S+)", b, re.M).group(1)
    gardes.add(int(eid))
    types.append(titre.split(" - ")[0])
    en = b[b.index("Énoncé:"):b.index("Étapes:")]
    et = b[b.index("Étapes:"):b.index("Solution:")]
    so = b[b.index("Solution:"):]
    nq_en = len(re.findall(r"^\d+\. ", en, re.M))
    nq_et = len(re.findall(r"^## Question \d+ :", et, re.M))
    nq_so = len(re.findall(r"^\d+\. ", so, re.M))
    check(nq_en == nq_et == nq_so and nq_en >= 3, f"{eid} : questions énoncé {nq_en} / corrigé {nq_et} / solution {nq_so}")
    for q in re.split(r"^## Question \d+ :", et, flags=re.M)[1:]:
        check("::: methode" in q and "::: etape" in q and "::: resultat" in q, f"{eid} : question sans méthode, étape ou résultat")
    check("::: attention" in et or "::: retenir" in et, f"{eid} : ni erreur fréquente ni « À retenir »")
    appels = {int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", b)}
    decl = {int(k) for k in corr["exercices"].get(eid, {})}
    check(appels == decl and appels, f"{eid} : images appelées {sorted(appels)} ≠ déclarées {sorted(decl)}")
    # figures d'énoncé sans réponse (aucun vert)
    for n in re.findall(r"\[IMAGE_(\d+)\]", en):
        fich = corr["exercices"][eid][n]["fichier"].replace(".png", "")
        src = FIG.FIGURES[fich]
        check("otGreen" not in src and "vert" not in src.replace("vertical", ""), f"{eid} : la figure d'énoncé {fich} contient du vert")
    for attendu in SOL_ATTENDUES[eid]:
        check(attendu in so, f"{eid} : réponse « {attendu} » absente de la solution")
check(types == ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["Synthèse"], f"progression des types : {types}")
check(gardes == ids_en_ligne and not (gardes & retires) and not (retires & ids_en_ligne), "Id gardés = Id en ligne, aucun Id retiré encore en ligne")
check(len(retires) == 11, "11 exercices retirés")
for nom, t in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(not re.search(r"brevet", t, re.I), f"{nom} : mention du brevet")
# exemples du cours et de la fiche différents des exercices
for motif in ("5 \\times 2 = 10", "10 \\times 3 = 30", "4 \\times 4 \\times 4", "10 \\times 5 \\times 20", "5 \\times 5 \\times 5", "$64$"):
    check(motif not in EXOS, f"exemple du cours repris dans un exercice : {motif}")
for k, h in (("3546", FIG.H3546), ("3550", FIG.H3550)):
    check(h != FIG.H_COURS, f"{k} : même assemblage que le cours")
# images du cours et de la fiche
for genre, nom, t in (("cours", "146", COURS), ("fiches", "216", FICHE)):
    appels = {int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", t)}
    check(appels == {int(k) for k in corr[genre][nom]}, f"{genre} : images appelées ≠ déclarées")
    for k, v in corr[genre][nom].items():
        check((ICI / "figures" / "images" / v["fichier"]).exists(), f"{genre} : {v['fichier']} absent")

print(f"{ok[0]} contrôles justes, {len(ko)} échec(s) ; {n_rel} relations relues dans les textes.")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
