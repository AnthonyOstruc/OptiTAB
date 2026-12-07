# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés d'arithmétique (3e) ».

    python -X utf8 contenu/exercices-corriges/arithmetique-3e/verifier.py

1. Recalcule chaque relation numérique écrite dans la page (égalités, « < »,
   « ⩽ », fractions, puissances) en nombres exacts.
2. Refait chaque réponse par un calcul indépendant : division euclidienne,
   diviseurs, critères de divisibilité, nombres premiers et crible,
   décompositions en facteurs premiers, fractions irréductibles, plus grand
   diviseur commun, plus petit multiple commun, heures, paquets et prix.
3. Contrôle les schémas sur leur source (figures/figures.py) : ce qu'ils
   dessinent est ce que dit la page (72 photos, 17 nombres premiers, chaîne
   de divisions, 12 boîtes de 13 + 10 macarons, frise, quadrillage de 14 × 9).
4. Compare l'outil « Diviseurs communs de deux nombres »
   (scripts/ressources/outils/diviseurs-communs.js, exécuté par Node) à un
   calcul indépendant sur des milliers de saisies ; l'exemple écrit dans
   outils.mjs est exactement ce que l'outil affiche, et ses valeurs de départ
   ne donnent aucune réponse de la page.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, exercice type brevet en dernier).
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, isqrt
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


# ---------------------------------------------------------------- arithmétique indépendante
def est_premier(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


@lru_cache(maxsize=None)
def _decomp(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return tuple(out.items())


def decomp(n):
    """{p: exposant}, par essais successifs (n ⩽ 10⁹ seulement)."""
    assert n <= 10 ** 9 + 1
    return dict(_decomp(n))


def decomp_ppcm(a, b):
    da, db = decomp(a), decomp(b)
    return {p: max(da.get(p, 0), db.get(p, 0)) for p in sorted(set(da) | set(db))}


def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def tex(n):
    """Écriture de la page : 1\\,650 ; 756."""
    s = str(n)
    if len(s) <= 3:
        return s
    return s[:-3] + "\\," + s[-3:]


def dec_tex(n):
    return " \\times ".join(f"{p}^{k}" if k > 1 else f"{p}" for p, k in sorted(decomp(n).items()))


def exo(k):
    blocs = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
    return blocs[2 * list(map(int, blocs[1::2])).index(k) + 2]


def question(k, q):
    corr = exo(k).split("[CORRECTION]")[1]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split(":::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


def entiers(txt):
    """Les nombres écrits $…$ dans un passage, dans l'ordre."""
    return [int(x.replace("\\,", "")) for x in re.findall(r"\$(\d+(?:\\,\d{3})*)\$", txt)]


# ---------------------------------------------------------------- 1. Relations numériques de la page
OPS = r"(\\leqslant|\\geqslant|<|>|=)"


def evalue(e):
    e = e.strip()
    # \dfrac{A}{B} → ((A)/(B)), accolades équilibrées
    while "\\dfrac" in e:
        i = e.index("\\dfrac")
        args, j = [], i + len("\\dfrac")
        for _ in range(2):
            if j >= len(e) or e[j] != "{":
                return None
            prof, k = 0, j
            while True:
                prof += {"{": 1, "}": -1}.get(e[k], 0)
                if prof == 0:
                    break
                k += 1
            args.append(e[j + 1:k])
            j = k + 1
        e = e[:i] + f"(({args[0]})/({args[1]}))" + e[j:]
    e = e.replace("\\,", "").replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    if not e or not re.fullmatch(r"[\d.\s+\-*/()]+", e):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", e), {"F": F})
    except (SyntaxError, ZeroDivisionError):
        return None


VERIF = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b,
         "\\leqslant": lambda a, b: a <= b, "\\geqslant": lambda a, b: a >= b}
nb_relations = 0
blocs_page = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b) for b in re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)]
ok(all(b.count("=") >= 2 for b in blocs_page), "bloc de calcul sans égalité")
segments = blocs_page + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
for seg in segments:
    morceaux = re.split(OPS, seg)
    if len(morceaux) < 3:
        continue
    valeurs = [evalue(m) for m in morceaux[0::2]]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        nb_relations += 1
        ok(VERIF[op](a, b), f"relation fausse dans « {seg.strip()} » : {a} {op} {b}")
ok(nb_relations >= 110, f"seulement {nb_relations} relations recalculées")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1
q, r = divmod(1000, 37)
ok((q, r) == (27, 1), "Ex1 Q1 : division euclidienne")
ecrit(f"$1\\,000 = 37 \\times {q} + {r}$ : le quotient est ${q}$ et le reste est ${r}$", resultat(1, 1), "Ex1 Q1")
ok(37 * 26 + 38 == 1000 and 38 > 37, "Ex1 Q1 : erreur fréquente (reste trop grand)")
vf = ["Vrai" if 999 % 37 == 0 else "Faux", "vrai" if 1000 % 37 == 0 else "faux", "vrai" if 999 % 27 == 0 else "faux"]
ecrit(", ".join(vf) + ".", resultat(1, 2), "Ex1 Q2")
d72 = diviseurs(72)
ok(entiers(resultat(1, 3).split(":")[0]) == d72, f"Ex1 Q3 : diviseurs de 72 {entiers(resultat(1, 3))}")
ecrit(f"$72$ a ${len(d72)}$ diviseurs", resultat(1, 3), "Ex1 Q3")
ok(FIG.ALBUM[0] * FIG.ALBUM[1] == 72 and FIG.ALBUM[0] in d72, "Ex1 : l'album montre 72 photos")
ecrit(f"${FIG.ALBUM[0]}$ rangées de ${FIG.ALBUM[1]}$ photos", exo(1), "Ex1 énoncé")
paires = [(d, 72 // d) for d in d72 if d * d < 72]
ok(" = ".join(f"{a} \\times {b}" for a, b in paires) in re.sub(r"\s*\\\\\s*&", " ", question(1, 3)).replace("&", ""),
   "Ex1 Q3 : la chaîne des paires")
ok(all(72 % d for d in (5, 7)), "Ex1 Q3 : 5 et 7 ne divisent pas 72")
fp = FIG.paires_72()
ok(all(f"${a}$" in fp and f"${b}$" in fp for a, b in paires) and fp.count("minimum width=0.85cm") == 2 * len(paires),
   "Ex1 schéma : les paires")

# Exercice 2
NOMBRES2 = [2340, 4125, 7218, 1035]
DIV2 = [2, 3, 5, 9, 10]
ok(entiers(exo(2).split("[CORRECTION]")[0]) [:4] == NOMBRES2, "Ex2 : nombres du tableau")
tab = resultat(2, 1)
for n in NOMBRES2:
    ligne = next((l for l in tab.splitlines() if l.startswith(f"| ${tex(n)}$")), "")
    cellules = [c.strip() for c in ligne.split("|")[2:-1]]
    ok(cellules == ["oui" if n % d == 0 else "non" for d in DIV2], f"Ex2 Q1 : ligne de {n} : {cellules}")
    s = sum(map(int, str(n)))
    ecrit(f"${tex(n)}$ : ${' + '.join(str(n))} = {s}$", question(2, 1), "Ex2 Q1 somme")
    # le critère dit la même chose que la division
    ok((s % 3 == 0) == (n % 3 == 0) and (s % 9 == 0) == (n % 9 == 0), f"Ex2 : critère pour {n}")
ok(7218 == 7 * 999 + 2 * 99 + 1 * 9 + (7 + 2 + 1 + 8) and 18 % 9 == 0, "Ex2 schéma : 7 218 décomposé")
ok("7 \\times 999 + 2 \\times 99 + 1 \\times 9" in FIG.somme_chiffres() and "7 + 2 + 1 + 8" in FIG.somme_chiffres(), "Ex2 schéma")
c2 = [c for c in range(10) if int(f"4{c}8") % 9 == 0]
ok(c2 == [6], f"Ex2 Q2 : chiffres possibles {c2}")
ecrit("Le chiffre manquant est $6$ : le nombre est $468$", resultat(2, 2), "Ex2 Q2")
ok(12 + 15 == 27 and 15 > 9, "Ex2 Q2 : erreur fréquente")
c3 = [int(f"57{c}") for c in range(10) if int(f"57{c}") % 15 == 0]
ok(c3 == [570], f"Ex2 Q3 : {c3}")
ecrit("Un seul nombre convient : $570$", resultat(2, 3), "Ex2 Q3")
ok(12 % 3 == 0 and 12 % 9 and all(n % 3 == 0 for n in range(0, 1000, 9)), "Ex2 Q4")
ok(7218 % 10 == 8 and 7218 % 9 == 0, "Ex2 : erreur fréquente (7 218)")

# Exercice 3
ok(len(diviseurs(1)) == 1, "Ex3 Q1")
for n, att in ((51, "$51 = 3 \\times 17$"), (91, "$91 = 7 \\times 13$"), (143, "$143 = 11 \\times 13$")):
    ok(not est_premier(n) and att in resultat(3, 2), f"Ex3 Q2 : {n}")
for n in (89, 97):
    ok(est_premier(n) and all(n % p for p in (2, 3, 5, 7)) and 11 * 11 > n, f"Ex3 Q2 : {n} premier")
ecrit("$89$ et $97$ sont premiers", resultat(3, 2), "Ex3 Q2")
premiers60 = [n for n in range(1, FIG.CRIBLE_MAX + 1) if est_premier(n)]
ok(entiers(resultat(3, 3).split(":")[1]) == premiers60, "Ex3 Q3 : liste des nombres premiers")
ecrit(f"Il y a ${len(premiers60)}$ nombres premiers inférieurs à ${FIG.CRIBLE_MAX}$", resultat(3, 3), "Ex3 Q3")
etape3 = question(3, 3)


def ecartes_par(p):
    """Les nombres que l'on écarte quand on passe à p : multiples de p non encore écartés."""
    return [n for n in range(2 * p, FIG.CRIBLE_MAX + 1, p) if all(n % q for q in range(2, p))]


ligne3 = next(l for l in etape3.splitlines() if l.startswith("- Multiples de $3$"))
ok(entiers(ligne3)[1:] == ecartes_par(3), f"Ex3 Q3 : multiples de 3 écartés {entiers(ligne3)}")
ligne5 = next(l for l in etape3.splitlines() if l.startswith("- Multiples de $5$"))
ok(entiers(ligne5)[1:] == ecartes_par(5), f"Ex3 Q3 : multiples de 5 écartés {entiers(ligne5)}")
ligne7 = next(l for l in etape3.splitlines() if l.startswith("- Multiple de $7$"))
ok(entiers(ligne7)[1:] == ecartes_par(7) == [49], f"Ex3 Q3 : multiples de 7 écartés {entiers(ligne7)}")
ok(11 * 11 > FIG.CRIBLE_MAX, "Ex3 Q3 : on s'arrête après 7")
g_cor, g_enon = FIG.grille(True), FIG.grille(False)
ok(g_cor.count("otGreen!22") == len(premiers60) and f"les {len(premiers60)} nombres premiers" in g_cor, "Ex3 schéma : crible")
ok("otGreen" not in g_enon and g_enon.count("rectangle") == FIG.CRIBLE_MAX, "Ex3 schéma : grille vierge")
ok(est_premier(2) and 2 % 2 == 0 and all(not est_premier(n) for n in range(4, 200, 2)), "Ex3 Q4")

# Exercice 4
DEC = {756: "2^2 \\times 3^3 \\times 7", 1650: "2 \\times 3 \\times 5^2 \\times 11", 2205: "3^2 \\times 5 \\times 7^2",
       156: "2^2 \\times 3 \\times 13", 120: "2^3 \\times 3 \\times 5", 18: "2 \\times 3^2", 24: "2^3 \\times 3",
       336: "2^4 \\times 3 \\times 7", 216: "2^3 \\times 3^3"}
for n, d in DEC.items():
    ok(dec_tex(n) == d, f"décomposition de {n} : {dec_tex(n)} au lieu de {d}")
    ok(f"{tex(n)} = {d}" in CORPS or f"{tex(n)} &= " in CORPS, f"décomposition de {n} absente de la page")
chaine = FIG.chaine(FIG.ARBRE_N)
ok(chaine == [(756, 2, 378), (378, 2, 189), (189, 3, 63), (63, 3, 21), (21, 3, 7)], f"Ex4 : chaîne {chaine}")
ecrit(", puis ".join(f"${n} = {p} \\times {q}$" for n, p, q in chaine), question(4, 1), "Ex4 Q1 étape")
ecrit("756 = 2^{2} \\times 3^{3} \\times 7", FIG.arbre(True), "Ex4 schéma corrigé")
ok(FIG.arbre(False).count("dashed") == 2 * (len(chaine) - 1), "Ex4 schéma énoncé : cases vides")
ech = FIG.echelle()
n, suite = 1650, []
while n > 1:
    p = min(decomp(n))
    suite.append((n, p))
    n //= p
ok([p for _, p in suite] == [2, 3, 5, 5, 11], f"Ex4 Q2 : diviseurs successifs {suite}")
for n, p in suite:
    ecrit(f"{tex(n)} \\div {p} = {tex(n // p)}", ech, "Ex4 schéma 1 650")
ok(825 % 3 == 0 and 8 + 2 + 5 == 15 and 2 * 25 * 11 == 550, "Ex4 Q2 étapes")
for n, p in ((2205, 5), (441, 3), (147, 3), (49, 7)):
    ecrit(f"${tex(n)} = {p} \\times {n // p}$", question(4, 3), f"Ex4 Q3 : {n}")
ok(441 == 21 ** 2, "Ex4 Q3 : 441 = 21²")
for d, oui in ((12, True), (27, True), (49, False)):
    ok((756 % d == 0) == oui and all(decomp(756).get(p, 0) >= k for p, k in decomp(d).items()) == oui, f"Ex4 Q4 : {d}")
ecrit("$756 = 12 \\times 63$", question(4, 4), "Ex4 Q4")
ecrit("$756 = 27 \\times 28$", question(4, 4), "Ex4 Q4")

# Exercice 5
for a, b in ((756, 1650), (2205, 756), (143, 91)):
    g = gcd(a, b)
    ok(gcd(a // g, b // g) == 1, f"Ex5 : {a}/{b}")
    ok(f"\\dfrac{{{tex(a)}}}{{{tex(b)}}} = \\dfrac{{{a // g}}}{{{b // g}}}" in CORPS, f"Ex5 : {a}/{b} = {a // g}/{b // g} absent")
ok(gcd(756, 1650) == 2 * 3 and gcd(2205, 756) == 3 ** 2 * 7 == 63, "Ex5 : facteurs communs")
ok(gcd(89, 97) == 1, "Ex5 Q3 : 89/97")
ok(gcd(378, 825) == 3, "Ex5 Q1 : erreur fréquente (378/825 se simplifie encore par 3)")
ok(decomp(2205)[3] == 2 < decomp(756)[3], "Ex5 Q2 : erreur fréquente (3² et non 3³)")
fb = FIG.facteurs_barres()
ok(fb.count("circle (0.2)") == 2 * sum(min(decomp(756).get(p, 0), decomp(1650).get(p, 0)) for p in decomp(756)),
   "Ex5 schéma : facteurs entourés")
ok("\\dfrac{126}{275}" in fb and "= 6" in fb, "Ex5 schéma : résultat")

# Exercice 6
A6, B6 = FIG.MACARONS
ok((A6, B6) == (156, 120) and "$156$ macarons au chocolat et $120$ macarons à la framboise" in exo(6), "Ex6 énoncé")
ok(A6 % 8 and B6 % 8 == 0 and F(A6, 8) == F(39, 2), "Ex6 Q1")
ok(A6 % 6 == 0 and B6 % 6 == 0 and (A6 // 6, B6 // 6) == (26, 20), "Ex6 Q2")
ecrit("$6$ boîtes, chacune avec $26$ macarons au chocolat et $20$ macarons à la framboise", resultat(6, 2), "Ex6 Q2")
g6 = gcd(A6, B6)
ecrit(f"au plus ${g6}$ boîtes, chacune avec ${A6 // g6}$ macarons au chocolat et ${B6 // g6}$ macarons à la framboise",
      resultat(6, 4), "Ex6 Q4")
ok(A6 % 24 and 24 == 2 ** 3 * 3, "Ex6 Q4 : erreur fréquente (24 ne divise pas 156)")
bx = FIG.boites()
ok(bx.count("circle (0.1)") == A6 + B6 and bx.count("rounded corners=3pt") == g6, "Ex6 schéma : 12 boîtes, 276 macarons")
ok(f"{g6} boîtes, chacune avec\\\\{A6 // g6} macarons au chocolat et {B6 // g6} à la framboise" in bx, "Ex6 schéma : légende")
me = FIG.macarons_enonce()
ok("\\times\\,156" in me and "\\times\\,120" in me and me.count("circle (0.36)") == 2, "Ex6 schéma énoncé")

# Exercice 7
a7, b7 = FIG.PHARES
m7 = lcm(a7, b7)
ok((a7, b7, m7) == (18, 24, 72), "Ex7 : 18, 24, 72")
q1 = question(7, 1)
l18 = next(l for l in q1.splitlines() if l.startswith("- Multiples de $18$"))
l24 = next(l for l in q1.splitlines() if l.startswith("- Multiples de $24$"))
ok(entiers(l18)[1:] == list(range(0, 151, 18)), f"Ex7 Q1 : multiples de 18 {entiers(l18)}")
ok(entiers(l24)[1:] == list(range(0, 151, 24)), f"Ex7 Q1 : multiples de 24 {entiers(l24)}")
communs7 = sorted(set(range(0, 151, 18)) & set(range(0, 151, 24)))
ok(entiers(resultat(7, 1)) == communs7 == [0, 72, 144], f"Ex7 Q1 : multiples communs {communs7}")
ok(diviseurs(18) == [1, 2, 3, 6, 9, 18] and entiers(question(7, 1).split("Erreur fréquente")[1])[1:7] == [1, 2, 3, 6, 9, 18],
   "Ex7 Q1 : erreur fréquente (diviseurs de 18)")
h, mn, s = 21, m7 // 60, m7 % 60
ecrit(f"${h}$ h ${mn:02d}$ min ${s}$ s", resultat(7, 2), "Ex7 Q2")
ok(m7 == 60 + 12 and 18 * 24 == 432 and 432 % m7 == 0 and 432 > m7, "Ex7 Q2")
ok(gcd(18, 24) == 6 and 2 ** 3 * 3 ** 2 == m7, "Ex7 Q3")
duree = 30 * 60
ok(duree % m7 == 0 and duree // m7 == 25 and len(range(0, duree + 1, m7)) == 26, "Ex7 Q4")
ecrit("ensemble $26$ fois", resultat(7, 4), "Ex7 Q4")
fr = FIG.frise()
ok(fr.count("circle (2.2pt)") == len(range(0, FIG.FRISE_MAX + 1, 18)) + len(range(0, FIG.FRISE_MAX + 1, 24)), "Ex7 schéma : points")
ok(fr.count("otGreen!18") == len(communs7) and f"toutes les {m7} s" in fr, "Ex7 schéma : coïncidences")
ok(FIG.FRISE_MAX == 150 and "jusqu’à $150$" in exo(7), "Ex7 : frise jusqu'à 150")
ph = FIG.phares_enonce()
ok("toutes les $18$ s" in ph and "toutes les $24$ s" in ph, "Ex7 schéma énoncé")

# Exercice 8
L8, H8 = FIG.PIECE
ok((L8, H8) == (336, 216) and "$3{,}36$ m sur $2{,}16$ m" in exo(8), "Ex8 : dimensions")
ok(L8 % 16 == 0 and H8 % 16 and F(H8, 16) == F(27, 2), "Ex8 Q1")
ok(L8 % 12 == 0 and H8 % 12 == 0 and (L8 // 12) * (H8 // 12) == 504, "Ex8 Q2")
ecrit("il faut $504$ dalles", resultat(8, 2), "Ex8 Q2")
ok(F(L8 * H8, 256) == F(567, 2), "Ex8 Q2 : erreur fréquente (283,5)")
g8 = gcd(L8, H8)
n8 = (L8 // g8) * (H8 // g8)
ok((g8, L8 // g8, H8 // g8, n8) == (24, 14, 9, 126), "Ex8 Q4")
ecrit(f"Le côté le plus grand possible est ${g8}$ cm, et il faut ${n8}$ dalles", resultat(8, 4), "Ex8 Q4")
for x in (2 ** 4 * 3 ** 3, 2 ** 4 * 3):
    ok(L8 % x or H8 % x, f"Ex8 Q4 : erreur fréquente ({x} ne divise pas les deux)")
paquets = -(-n8 // 10)
prix = paquets * F("32.90")
ok((paquets, prix, paquets * 10 - n8) == (13, F("427.70"), 4), "Ex8 Q5")
ecrit("Le carrelage coûte $427{,}70$ €, pour $13$ paquets ; il restera $4$ dalles", resultat(8, 5), "Ex8 Q5")
pc, pe = FIG.piece(True), FIG.piece(False)
ok(pc.count("otNavy!45") == (L8 // g8 + 1) + (H8 // g8 + 1), "Ex8 schéma : quadrillage")
ok(f"{L8 // g8} dalles" in pc and f"{H8 // g8} dalles" in pc and f"${g8}$ cm" in pc, "Ex8 schéma : cotes")
ok("$3{,}36$ m" in pe and "$2{,}16$ m" in pe and "otNavy!45" not in pe, "Ex8 schéma énoncé : sans la réponse")
ok(abs(L8 * FIG.ECH / (H8 * FIG.ECH) - L8 / H8) < 1e-12, "Ex8 schéma : à l'échelle")

# FAQ : exemples justes et différents des exercices
faq = " ".join(r for _, r in INFO["faq"])
ok(est_premier(113) and all(113 % p for p in (2, 3, 5, 7)) and 11 ** 2 == 121 > 113, "FAQ : 113")
ok(decomp(300) == {2: 2, 3: 1, 5: 2} and decomp(210) == {2: 1, 3: 1, 5: 1, 7: 1} and gcd(300, 210) == 30, "FAQ : 300 et 210")
ok((300 // 30, 210 // 30) == (10, 7) and F(210, 300) == F(7, 10), "FAQ : partage et fraction")
ok(4518 % 2 == 0 and 4518 % 9 == 0 and 4 + 5 + 1 + 8 == 18, "FAQ : 4 518")
for frag in ("300 = 2² × 3 × 5²", "2 × 3 × 5 = 30", "10 billes rouges et 7 billes bleues", "= 7/10", "4 + 5 + 1 + 8 = 18",
             "11² = 121"):
    ecrit(frag, faq, "FAQ")
for v in ("756", "156", "120", "336", "216", "1 650", "72"):
    ok(v not in faq, f"FAQ : {v} donnerait une réponse d'exercice")

# ---------------------------------------------------------------- 4. L'outil, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), bac)
const C = bac.window.OTC, D = bac.window.OTDivCom
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map(([mode, v]) => {
  const w = {}
  for (const k in v) w[k] = C.lire(v[k])
  const r = D[mode](w)
  return r === null ? { vide: true } : r
})
process.stdout.write(JSON.stringify(out))
"""
OUTILS = FRONT / "scripts" / "ressources" / "outils"


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(OUTILS / "commun.js"), str(OUTILS / "diviseurs-communs.js")],
                       input=json.dumps(cas, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def nb(s):
    return int(re.sub(r"[\s\u202f\u00a0]", "", s))


SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def lit_produit(s):
    """« 2 × 3² × 5 » → {2: 1, 3: 2, 5: 1}"""
    out = {}
    for t in s.split(" × "):
        m = re.fullmatch(r"([\d\s\u202f]+)([⁰¹²³⁴⁵⁶⁷⁸⁹]*)", t.strip())
        if not m:
            return None
        out[nb(m.group(1))] = int(m.group(2).translate(SUP) or 1)
    return out


def ligne_dec(n, txt):
    if n == 1:
        return txt == "1 n’a aucun facteur premier"
    d = decomp(n)
    if len(d) == 1 and list(d.values()) == [1]:
        return nb(txt.split(" est ")[0]) == n and txt.endswith(" est un nombre premier")
    g, _, dr = txt.partition(" = ")
    return nb(g) == n and lit_produit(dr) == d


random.seed(3)
cas = []
for _ in range(2500):
    taille = random.choice((50, 1000, 100000, 10 ** 9))
    a, b = random.randint(1, taille), random.randint(1, taille)
    if random.random() < 0.3:                       # beaucoup de facteurs communs
        k = random.randint(2, 300)
        a, b = k * random.randint(1, 200), k * random.randint(1, 200)
    cas.append(["deux", {"a": str(a), "b": str(b)}])
for n in list(range(1, 400)) + [random.randint(1, 10 ** 9) for _ in range(400)] + [999999937, 10 ** 9, 2 ** 29]:
    cas.append(["nombre", {"n": str(n)}])
PAGE = [(90, 150), (156, 120), (336, 216), (18, 24), (756, 1650), (2205, 756), (89, 97), (143, 91), (1, 1), (1, 7), (7, 7),
        (999999937, 999999929), (10 ** 9, 999999999)]
cas += [["deux", {"a": str(a), "b": str(b)}] for a, b in PAGE]
res = outil(cas)
for (mode, v), r in zip(cas, res):
    if "erreur" in r or "vide" in r:
        ok(False, f"outil : {mode} {v} refusé à tort ({r})")
        continue
    texte = r["res"] + "\n" + "\n".join(r["calc"])
    ok("NaN" not in texte and "undefined" not in texte and "Infinity" not in texte, f"outil : texte {mode} {v}")
    if mode == "deux":
        a, b = int(v["a"]), int(v["b"])
        g, m = gcd(a, b), lcm(a, b)
        ok(r["pgcd"] == g and nb(r["res"].split(" : ")[1]) == g, f"outil : PGCD {a}, {b} → {r['res']} au lieu de {g}")
        ok(ligne_dec(a, r["calc"][0]) and ligne_dec(b, r["calc"][1]), f"outil : décompositions {a}, {b} : {r['calc'][:2]}")
        if g == 1:
            ok(r["calc"][2].startswith("Aucun facteur premier commun") and "déjà irréductible" in r["calc"][4],
               f"outil : {a}, {b} premiers entre eux")
        else:
            fc = r["calc"][2].split(" : ")[1].split(" = ")
            ok(lit_produit(fc[0]) == decomp(g) and (len(fc) == 1 or nb(fc[1]) == g), f"outil : facteurs communs {a}, {b}")
            nd, _, lst = r["calc"][3].partition(" diviseurs communs : ")
            dg = [d for d in range(1, isqrt(g) + 1) if g % d == 0]
            dg = sorted(set(dg + [g // d for d in dg]))
            ok(int(nd) == len(dg), f"outil : nombre de diviseurs communs {a}, {b}")
            if len(dg) <= 200:
                ok([nb(x) for x in lst.split(" ; ")] == dg, f"outil : diviseurs communs {a}, {b}")
            ok(re.search(r"au plus (.+) lots, avec (.+) et (.+) dans chaque lot\.$", r["calc"][4]) is not None
               and [nb(x) for x in re.search(r"au plus (.+) lots, avec (.+) et (.+) dans", r["calc"][4]).groups()] == [g, a // g, b // g],
               f"outil : partage {a}, {b}")
            fr5 = re.search(r"= (.+)/(.+)$", r["calc"][5])
            ok(fr5 is not None and (nb(fr5.group(1)), nb(fr5.group(2))) == (a // g, b // g), f"outil : fraction {a}, {b}")
        derniere = r["calc"][-1]
        ok(r["ppcm"] == m if m <= 2 ** 53 - 1 else True, f"outil : PPCM {a}, {b}")
        if m <= 2 ** 53 - 1:
            ok(nb(derniere.split(" = ")[-1].split(" : ")[-1]) == m, f"outil : PPCM écrit {a}, {b} : {derniere}")
        else:
            ok("trop grand" in derniere and lit_produit(derniere.split(" : ")[1].split(" (")[0]) == decomp_ppcm(a, b),
               f"outil : PPCM trop grand {a}, {b}")
    else:
        n = int(v["n"])
        s = sum(map(int, str(n)))
        for d, ligne in zip((2, 3, 5, 9, 10), r["calc"][:5]):
            ok(ligne.startswith("✓" if n % d == 0 else "✗"), f"outil : {n} divisible par {d} ? {ligne}")
            ok(((s % d == 0) == (n % d == 0)) if d in (3, 9) else True, f"outil : critère {d} pour {n}")
        p = est_premier(n) if n < 10 ** 7 else len(decomp(n)) == 1 and list(decomp(n).values()) == [1]
        ok(r["res"].endswith(" est premier") == p and (n != 1 or r["res"] == "1 n’est pas premier"), f"outil : {n} premier ? {r['res']}")
        nd = int(r["calc"][5].split(" diviseur")[0])
        dn = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
        dn = sorted(set(dn + [n // d for d in dn]))
        ok(nd == len(dn), f"outil : nombre de diviseurs de {n}")
        if len(dn) <= 200:
            ok([nb(x) for x in r["calc"][5].split(" : ")[1].split(" ; ")] == dn, f"outil : diviseurs de {n}")
        if n > 1 and not p:
            ok(ligne_dec(n, r["calc"][6].split(" : ")[1]), f"outil : décomposition de {n}")
for mode, v in (("deux", {"a": "", "b": "3"}), ("deux", {"a": "12,5", "b": "3"}), ("deux", {"a": "0", "b": "3"}),
                ("deux", {"a": "-4", "b": "6"}), ("deux", {"a": "1000000001", "b": "6"}), ("deux", {"a": "abc", "b": "6"}),
                ("nombre", {"n": "0"}), ("nombre", {"n": "2,5"}), ("nombre", {"n": ""})):
    r = outil([[mode, v]])[0]
    ok("vide" in r or "erreur" in r, f"outil : saisie {v} acceptée")
ok(outil([["deux", {"a": "1 650", "b": "756"}]])[0].get("pgcd") == 6, "outil : espace des milliers accepté")

# l'exemple d'outils.mjs est exactement ce que l'outil affiche
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
bloc = mjs.split("'diviseurs-communs': {", 1)[1].split("\n  },\n", 1)[0]
vals = dict(re.findall(r"\{ k: '(\w+)', aria: '[^']*', val: '([^']*)'", bloc))
ex = re.search(r"exemple: \{\s*res: '([^']*)',\s*calc: '([^']*)'", bloc)
ok(ex is not None, "outils.mjs : exemple introuvable")
r0 = outil([["deux", {"a": vals["a"], "b": vals["b"]}]])[0]
ok(ex and r0["res"] == ex.group(1) and "\n".join(r0["calc"]) == ex.group(2).replace("\\n", "\n"),
   f"outils.mjs : l'exemple diffère de l'outil\n{r0}")
# valeurs de départ : aucune réponse ni donnée de la page
REPONSES = {6, 12, 13, 10, 24, 14, 9, 126, 72, 63, 26, 20, 504}
DONNEES = {156, 120, 336, 216, 18, 24, 756, 1650, 2205, 89, 97, 143, 91, 72, 300, 210}
a0, b0, n0 = int(vals["a"]), int(vals["b"]), int(vals["n"])
ok(not {a0, b0, n0} & DONNEES, "outil : valeurs de départ prises dans la page")
ok(gcd(a0, b0) not in REPONSES and lcm(a0, b0) not in REPONSES, "outil : le départ donne une réponse de la page")
ok("'diviseurs-communs'" in mjs and INFO["outil"] == "diviseurs-communs", "outil déclaré")

# ---------------------------------------------------------------- 5. Référencement et forme
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok([f["nom"] for f in figs] == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
    ok(f'"{f["nom"]}":' in src, f"figure absente de figures.py : {f['nom']}")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 8, "8 exercices")
ok(re.search(r"## Exercice 8 : Type brevet – .*\n\n\*[^*]*· Type brevet ·", CORPS) is not None, "le dernier exercice doit être type brevet")
ok(CORPS.count("Type brevet") == 3, "« Type brevet » : titre, niveau, tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok(len(niveaux) == 8, "tableau des exercices")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    enonce = txt.split("[CORRECTION]")[0]
    posees = len(re.findall(r"^\d+\. ", enonce, re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("[OUTIL]") > CORPS.index("## Exercice 6") and CORPS.index("[OUTIL]") < CORPS.index("## Exercice 7"), "outil après l'exercice 6")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok("’" in TEXTE and "'" not in CORPS.replace("[IMAGE", ""), "apostrophes typographiques")
ok("PGCD" not in CORPS.replace("souvent appelé PGCD", "").replace("formulaire PGCD et PPCM", ""),
   "« PGCD » seulement comme nom usuel : la page dit « plus grand diviseur commun »")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
