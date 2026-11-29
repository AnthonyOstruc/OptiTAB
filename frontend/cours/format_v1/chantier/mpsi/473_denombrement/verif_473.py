# -*- coding: utf-8 -*-
"""Vérifications de la notion 473 « Dénombrement » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé
ou une figure. Méthode : dénombrement EXHAUSTIF sur de petites valeurs (itertools : product,
permutations, combinations), calcul exact (entiers, fractions) et sympy pour les identités ;
théorèmes du cours testés sur toutes les applications entre petits ensembles ; programmes Python
extraits des fichiers, exécutés, sortie comparée au bloc « console » ; valeurs des figures relues
dans figures/figures.py ; forme du texte (12 exercices, progression, méthode et résultat dans
chaque question, lignes de code courtes, aucun < ou > nu, aucun « aligned » qui commence par « [ »).

Exécution : python verif_473.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, perm
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def executer(code):
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        exec(code, {})
    return tampon.getvalue().strip()


COURS = (ICI / "cours_474.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_412.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# depuis l'import, les Id sont définitifs (5706 à 5717) : on les renumérote ici en nouveau-1 … nouveau-12
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig473", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(473)


# ---------------------------------------------------------------- outils exhaustifs
def applications(E, F):
    E = list(E)
    for images in product(list(F), repeat=len(E)):
        yield dict(zip(E, images))


def est_injective(f):
    return len(set(f.values())) == len(f)


def est_surjective(f, F):
    return set(f.values()) == set(F)


def parties(E):
    E = list(E)
    return [frozenset(c) for k in range(len(E) + 1) for c in combinations(E, k)]


def derangements(n):
    return [s for s in permutations(range(1, n + 1)) if all(s[i] != i + 1 for i in range(n))]


# ======================================================================
# COURS — I. Ensembles finis et cardinal
# ======================================================================
check("cours I.1 : pages 12 à 47 incluses = 36 pages", len(range(12, 48)) == 36 == 47 - 12 + 1)
check("cours I.1 : |{a, …, b}| = b − a + 1 (tous a ≤ b ≤ 30)",
      all(len(range(a, b + 1)) == b - a + 1 for a in range(-5, 30) for b in range(a, 30)))
check("cours I.1 : clôture de 10 m, un piquet par mètre → 11 piquets", len(range(0, 11)) == 11)
check("cours I.2 : 999 pages → 9×1 + 90×2 + 900×3 = 2889 chiffres",
      sum(len(str(k)) for k in range(1, 1000)) == 2889 == 9 * 1 + 90 * 2 + 900 * 3
      and (len(range(1, 10)), len(range(10, 100)), len(range(100, 1000))) == (9, 90, 900))
ok = True
for E in (set(range(5)), set(range(6))):
    for A in parties(E):
        ok &= len(E - A) == len(E) - len(A) and len(A) <= len(E) and ((len(A) == len(E)) == (A == frozenset(E)))
check("cours I.3 : parties de {0..4} et {0..5} : complémentaire, |A| ≤ |E|, cas d’égalité (exhaustif)", ok)
ok = True
U = range(5)
for A in parties(U):
    for B in parties(U):
        ok &= len(A - B) == len(A) - len(A & B)
        ok &= len(A | B) == len(A) + len(B) - len(A & B)
        if not (A & B):
            ok &= len(A | B) == len(A) + len(B)
        ok &= len(set(product(A, B))) == len(A) * len(B)
check("cours I.3-5 : différence, réunion, réunion disjointe, produit sur toutes les paires de parties de {0..4}", ok)
check("cours I.3 : contre-exemple A = {1, 2}, B = {2, 3, 4} : A ∖ B = {1}", {1, 2} - {2, 3, 4} == {1} and 2 - 3 == -1)
check("cours I.4 : classe : 28 + 17 − 9 = 36 et 45 − 36 = 9", 28 + 17 - 9 == 36 and 45 - 36 == 9)
check("cours I.5 : |E1 × E2 × E3| = produit (exhaustif sur petits ensembles)",
      all(len(list(product(range(a), range(b), range(c)))) == a * b * c for a in range(4) for b in range(4) for c in range(4)))
check("cours I.5 : arbre des menus : 2 × 3 = 6 feuilles distinctes", len(FIG.MENUS) == 6 == len(set(FIG.MENUS)))
check("cours I.5 : codes 2 lettres puis 3 chiffres = 676 000", 26 ** 2 * 10 ** 3 == 676000)

# ======================================================================
# COURS — II. Applications et parties
# ======================================================================
ok_lemme = ok_berger = ok_comp = ok_meme = True
for p in range(0, 5):
    for n in range(0, 5):
        E, F = range(p), range(n)
        for f in applications(E, F):
            im = set(f.values())
            ok_lemme &= len(im) <= p and ((len(im) == p) == est_injective(f))
            if est_injective(f):
                ok_comp &= p <= n
            if est_surjective(f, F):
                ok_comp &= p >= n
            fibres = [sum(1 for x in E if f[x] == y) for y in F]
            if fibres and len(set(fibres)) == 1 and fibres[0] >= 1:
                ok_berger &= p == fibres[0] * n
            if p == n:
                inj, sur = est_injective(f), est_surjective(f, F)
                ok_meme &= inj == sur == (inj and sur)
            if p > n:
                ok_comp &= not est_injective(f)
check("cours II.1 : |f(E)| ≤ |E|, égalité ⇔ injective (toutes les applications, |E|, |F| ≤ 4)", ok_lemme)
check("cours II.1 : principe des bergers (toutes les applications à fibres de même taille)", ok_berger)
check("cours II.1 : injective ⇒ |E| ≤ |F|, surjective ⇒ |E| ≥ |F|, tiroirs (exhaustif)", ok_comp)
check("cours II.1 : même cardinal : injective ⇔ surjective ⇔ bijective (exhaustif, n ≤ 4)", ok_meme)
check("cours II.1 : berger : 96 pattes → 24 moutons", 96 // 4 == 24 and 24 * 4 == 96)
check("cours II.1 : {1, 2} → {1, 2, 3}, x ↦ x injective non surjective", len({1, 2}) < len({1, 2, 3}))
# anneau intègre fini : Z/pZ, x ↦ ax bijective pour a ≠ 0
check("cours II.1 : dans ℤ/pℤ (p premier ≤ 31), x ↦ ax est injective donc surjective : a inversible",
      all(len({a * x % q for x in range(q)}) == q and any(a * x % q == 1 for x in range(q))
          for q in (2, 3, 5, 7, 11, 13, 31) for a in range(1, q)))
check("cours II.2 : 3 amis, 4 films : 4³ = 64 applications", len(list(applications(range(3), range(4)))) == 64)
check("cours II.2 : |F^E| = n^p (exhaustif, n, p ≤ 4)",
      all(len(list(applications(range(p), range(n)))) == n ** p for p in range(5) for n in range(5)))
check("cours II.3 : arbre des parties de {a, b, c} : 8 feuilles distinctes = 𝒫({a, b, c})",
      len(FIG.PARTIES_ABC) == 8 and {frozenset(x) for x in FIG.PARTIES_ABC} == set(parties("abc"))
      and FIG.PARTIES_ABC[0] == ("a", "b", "c") and FIG.PARTIES_ABC[-1] == ())
check("cours II.3 : |𝒫(E)| = 2^n et A ↦ 𝟏_A bijection sur {0,1}^E (n ≤ 7)",
      all(len(parties(range(n))) == 2 ** n
          and len({tuple(int(x in A) for x in range(n)) for A in parties(range(n))}) == 2 ** n for n in range(8)))

# ======================================================================
# COURS — III. Listes et combinaisons
# ======================================================================
check("cours III.1 : QCM 10 questions à 4 réponses : 4^10 = 1 048 576", 4 ** 10 == 1048576)
check("cours III.2 : podium parmi 8 : 8 × 7 × 6 = 336 (exhaustif)", len(list(permutations(range(8), 3))) == 336 == perm(8, 3))
check("cours III.2 : p-listes d’éléments distincts = n!/(n − p)! ; 0 si p > n (exhaustif n ≤ 6)",
      all(len(list(permutations(range(n), p))) == (factorial(n) // factorial(n - p) if p <= n else 0)
          for n in range(7) for p in range(9)))
check("cours III.3 : injections = n!/(n − p)! (exhaustif n, p ≤ 4)",
      all(sum(1 for f in applications(range(p), range(n)) if est_injective(f)) == (perm(n, p) if p <= n else 0)
          for p in range(5) for n in range(5)))
check("cours III.3 : 3 stagiaires, 5 bureaux : 60", perm(5, 3) == 60 == 5 * 4 * 3)
check("cours III.4 : bijections entre ensembles à n éléments : n! (exhaustif n ≤ 5)",
      all(sum(1 for f in applications(range(n), range(n)) if est_injective(f) and est_surjective(f, range(n))) == factorial(n)
          for n in range(6)))
check("cours III.4 : file de 6 personnes : 6! = 720", factorial(6) == 720 == len(list(permutations(range(6)))))
check("cours III.5 : équipes de 2 parmi a, b, c, d : 6 parties, 12 listes, 2 listes par partie (figure)",
      len(FIG.PAIRES_ABCD) == 6 and len(list(permutations("abcd", 2))) == 12
      and all(sum(1 for L in permutations("abcd", 2) if set(L) == set(P)) == 2 for P in FIG.PAIRES_ABCD))
ok = True
for n in range(8):
    for p in range(n + 2):
        k_parties = [A for A in parties(range(n)) if len(A) == p]
        ok &= len(k_parties) == comb(n, p)
        if p <= n:
            ok &= len(k_parties) == factorial(n) // (factorial(p) * factorial(n - p))
            L = list(permutations(range(n), p))
            ok &= all(sum(1 for x in L if frozenset(x) == A) == factorial(p) for A in k_parties)
check("cours III.5 : parties à p éléments = C(n,p) ; chaque partie a p! listes (bergers) (n ≤ 7)", ok)
check("cours III.5 : poignées de main : C(10, 2) = 45", comb(10, 2) == 45 == 10 * 9 // 2)
check("cours III.6 : symétrie par le complémentaire, A ↦ E ∖ A bijection (exhaustif n ≤ 7)",
      all({frozenset(range(n)) - A for A in parties(range(n)) if len(A) == p} ==
          {B for B in parties(range(n)) if len(B) == n - p} for n in range(8) for p in range(n + 1))
      and all(comb(n, p) == comb(n, n - p) for n in range(30) for p in range(n + 1)))
ok = True
for n in range(1, 8):
    for p in range(1, n + 1):
        P = [A for A in parties(range(n)) if len(A) == p]
        avec = [A for A in P if 0 in A]
        ok &= len(avec) == comb(n - 1, p - 1) and len(P) - len(avec) == comb(n - 1, p)
        ok &= len({A - {0} for A in avec}) == len(avec)
check("cours III.6 : Pascal par l’élément distingué (exhaustif n ≤ 7)", ok)
check("figure c_pascal_comb : 6 parties avec a, 4 sans, de taille 3",
      len(FIG.PASCAL_AVEC) == 6 == comb(4, 2) and len(FIG.PASCAL_SANS) == 4 == comb(4, 3)
      and all("a" in p and len(p) == 3 for p in FIG.PASCAL_AVEC) and all("a" not in p for p in FIG.PASCAL_SANS))
a_, b_ = sp.symbols("a b")
check("cours III.6 : binôme (sympy, n ≤ 12)",
      all(sp.expand((a_ + b_) ** n - sum(comb(n, k) * a_ ** k * b_ ** (n - k) for k in range(n + 1))) == 0 for n in range(13)))
check("cours III.6 : mots en a/b : 2^n mots, C(n,k) avec k lettres a (n ≤ 10)",
      all(len(list(product("ab", repeat=n))) == 2 ** n and
          all(sum(1 for w in product("ab", repeat=n) if w.count("a") == k) == comb(n, k) for k in range(n + 1)) for n in range(11)))
check("figure c_binome : groupes 1, 3, 3, 1 de (a + b)³",
      [len(FIG.BINOME_GROUPES[k]) for k in (3, 2, 1, 0)] == [1, 3, 3, 1])
check("cours III.6 : Σ C(n, k) = 2^n (n ≤ 30)", all(sum(comb(n, k) for k in range(n + 1)) == 2 ** n for n in range(31)))

# ======================================================================
# COURS — IV. Méthodes
# ======================================================================
check("cours IV.1 : croissants, 3 parmi 5 sortes avec répétitions : 5 + 20 + 10 = 35 (exhaustif)",
      len(list(combinations_with_replacement(range(5), 3))) == 35 == 5 + 5 * 4 + comb(5, 3))
check("cours IV.2 : entiers de 1 à 999 à chiffres distincts : 9 + 81 + 648 = 738 (exhaustif)",
      sum(1 for k in range(1, 1000) if len(set(str(k))) == len(str(k))) == 738 == 9 + 9 * 9 + 9 * 9 * 8)
check("cours IV.3 : codes 0000-9999 avec au moins un 0 : 3439 (exhaustif)",
      sum(1 for c in product("0123456789", repeat=4) if "0" in c) == 3439 == 10 ** 4 - 9 ** 4 and 9 ** 4 == 6561)
livres = list(range(10))   # 0..3 romans, 4..9 BD
rom = set(range(4))
emprunts = list(combinations(livres, 3))
bons = [e for e in emprunts if rom & set(e)]
check("cours IV.4 : emprunts de 3 livres avec au moins un roman : 120 − 20 = 100 (exhaustif)",
      len(bons) == 100 == comb(10, 3) - comb(6, 3) and comb(6, 3) == 20)
procede = [(r, frozenset(rest) | {r}) for r in rom for rest in combinations([x for x in livres if x != r], 2)]
check("cours IV.4 : procédé faux 4 × C(9, 2) = 144 ; chaque emprunt à k romans obtenu k fois",
      len(procede) == 144 == 4 * comb(9, 2)
      and all(sum(1 for _, e in procede if e == frozenset(x)) == len(rom & set(x)) for x in bons))
check("cours IV.4 : diagonales d’un n-gone convexe : n(n − 3)/2 (exhaustif n ≤ 12) ; hexagone 9 (figure)",
      all(sum(1 for i, j in combinations(range(n), 2) if (j - i) % n not in (1, n - 1)) == n * (n - 3) // 2 for n in range(4, 13))
      and FIG.NB_DIAG_HEXA == 9)
check("cours IV.5 : crosse de hockey Σ_{k=p}^{n} C(k,p) = C(n+1,p+1) (n ≤ 25)",
      all(sum(comb(k, p) for k in range(p, n + 1)) == comb(n + 1, p + 1) for n in range(26) for p in range(n + 1)))
ok = True
for n in range(0, 8):
    for p in range(0, n + 1):
        P = [c for c in combinations(range(1, n + 2), p + 1)]
        ok &= len(P) == comb(n + 1, p + 1)
        ok &= all(sum(1 for c in P if max(c) == k + 1) == comb(k, p) for k in range(p, n + 1))
check("cours IV.5 : crosse de hockey par le plus grand élément (exhaustif n ≤ 7)", ok)
check("figure c_crosse : 1 + 3 + 6 + 10 = 20 = C(6, 3)",
      sum(comb(k, 2) for k in range(2, 6)) == 20 == comb(6, 3) and FIG.CROSSE == {"p": 2, "n": 5})
codes = re.findall(r"```python\n(.*?)```", COURS, re.S)
cons = re.findall(r"```console\n(.*?)```", COURS, re.S)
check("cours IV.6 : un programme, une sortie", len(codes) == 1 and len(cons) == 1)
check("cours IV.6 : programme itertools exécuté, sortie = bloc console",
      executer(codes[0]) == cons[0].strip() == "125 125\n60 60\n10 10")

# ======================================================================
# FICHE
# ======================================================================
check("fiche : titre, formules et pièges présents",
      FICHE.startswith("Titre: Dénombrement") and "b - a + 1" in FICHE and "2^n" in FICHE
      and "\\dfrac{n!}{(n - p)!}" in FICHE and "hors programme" in FICHE)

# ======================================================================
# EXERCICE 1
# ======================================================================
E1 = set(range(1, 1001))
A1 = {x for x in E1 if x % 6 == 0}
B1 = {x for x in E1 if x % 10 == 0}
check("n1 Q1 : nombre de multiples de d dans {1..N} = ⌊N/d⌋ (N ≤ 200, d ≤ 25)",
      all(sum(1 for x in range(1, N + 1) if x % d == 0) == N // d for N in range(1, 201) for d in range(1, 26)))
check("n1 Q1 : |A| = 166, |B| = 100 ; dernier multiple de 6 = 996 ; (996 − 6)/6 + 1 = 166",
      len(A1) == 166 and len(B1) == 100 and max(A1) == 996 == 6 * 166 and (996 - 6) // 6 == 165)
check("n1 Q2 : A ∩ B = multiples de 30 ; 33 ; |A ∪ B| = 233 ; PPCM(6, 10) = 30",
      A1 & B1 == {x for x in E1 if x % 30 == 0} and len(A1 & B1) == 33 and len(A1 | B1) == 233
      and math.lcm(6, 10) == 30 and {x for x in E1 if x % 60 == 0} != A1 & B1)
check("n1 Q3 : 767, 133, 67, 200",
      len(E1 - (A1 | B1)) == 767 and len(A1 - B1) == 133 and len(B1 - A1) == 67 and len(A1 ^ B1) == 200)
check("figure n1_venn_corrige : zones 133, 33, 67, 767 (somme 1000)",
      FIG.ZONES1 == {"A-B": 133, "AB": 33, "B-A": 67, "hors": 767} and sum(FIG.ZONES1.values()) == 1000)
nC = sum(1 for x in E1 for y in E1 if x in A1 or y in B1)
check("n1 Q4 : |A × B| = 16 600 ; « x ∈ A ou y ∈ B » : 249 400 (exhaustif, 10⁶ couples) ; 834 × 900 = 750 600",
      len(A1) * len(B1) == 16600 and nC == 249400 == 166000 + 100000 - 16600 == 10 ** 6 - 834 * 900 and 834 * 900 == 750600)

# ======================================================================
# EXERCICE 2
# ======================================================================
E2, F2 = [1, 2, 3], list("abcde")
apps = list(applications(E2, F2))
check("n2 Q1 : 125 applications, 60 injectives, 0 surjective",
      len(apps) == 125 and sum(map(est_injective, apps)) == 60 and not any(est_surjective(f, F2) for f in apps))
apps2 = list(applications(F2, E2))
check("n2 Q2 : 243 applications de F dans E, aucune injective", len(apps2) == 243 and not any(map(est_injective, apps2)))
apps3 = list(applications(range(1, 6), F2))
check("n2 Q3 : 120 injectives = 120 surjectives = 120 bijectives (mêmes applications)",
      sum(map(est_injective, apps3)) == 120 == sum(est_surjective(f, F2) for f in apps3)
      and all(est_injective(f) == est_surjective(f, F2) for f in apps3))
check("n2 Q4 : tables φ3 = 0,3,6,1,4,7,2,5 et φ6 = 0,6,4,2,0,6,4,2 (figure)",
      FIG.phi(3) == [0, 3, 6, 1, 4, 7, 2, 5] and FIG.phi(6) == [0, 6, 4, 2, 0, 6, 4, 2])
ant6 = {v: sorted(k for k in range(8) if FIG.phi(6)[k] == v) for v in set(FIG.phi(6))}
check("n2 Q4 : image de φ6 = {0, 2, 4, 6}, antécédents {0,4}, {3,7}, {2,6}, {1,5} ; 8 = 2 × 4",
      ant6 == {0: [0, 4], 2: [3, 7], 4: [2, 6], 6: [1, 5]} and 3 * 5 == 15 == 8 + 7 and 6 * 5 == 30 == 3 * 8 + 6)
ok = True
for n in range(2, 40):
    for a in range(-20, 41):
        bij = len({a * k % n for k in range(n)}) == n
        ok &= bij == (math.gcd(a, n) == 1)
        if math.gcd(a, n) == 1:
            ok &= any(a * u % n == 1 for u in range(n))
check("n2 Q5 : k ↦ ak mod n bijective ⇔ a ∧ n = 1, et alors au ≡ 1 [n] a une solution (n < 40)", ok)
check("n2 Q5 : exemple 3 × 3 = 9 ≡ 1 [8]", 3 * 3 % 8 == 1)

# ======================================================================
# EXERCICE 3
# ======================================================================
U3 = range(1, 11)
L1 = list(product(U3, repeat=3))
check("n3 Q1 : 1000 résultats, 720 distincts, 280 avec répétition ; 270 + 10",
      len(L1) == 1000 and sum(1 for t in L1 if len(set(t)) == 3) == 720
      and sum(1 for t in L1 if len(set(t)) < 3) == 280 and sum(1 for t in L1 if len(set(t)) == 2) == 270 == 3 * 10 * 9
      and sum(1 for t in L1 if len(set(t)) == 1) == 10)
L2 = list(permutations(U3, 3))
check("n3 Q2 : 720 tirages sans remise, 120 croissants = C(10,3) = 720/6",
      len(L2) == 720 and sum(1 for t in L2 if t[0] < t[1] < t[2]) == 120 == comb(10, 3) == 720 // 6)
L3 = list(combinations(U3, 3))
check("n3 Q3 : 120 tirages simultanés ; exactement un pair 50 ; au moins un pair 110 ; aucun pair 10",
      len(L3) == 120 and sum(1 for t in L3 if sum(x % 2 == 0 for x in t) == 1) == 50 == 5 * comb(5, 2)
      and sum(1 for t in L3 if any(x % 2 == 0 for x in t)) == 110 and comb(5, 3) == 10)
check("n3 Q4 : tous ≤ k : k³ ; max = 7 : 127 ; Σ (k³ − (k−1)³) = 1000",
      all(sum(1 for t in L1 if max(t) <= k) == k ** 3 for k in U3)
      and sum(1 for t in L1 if max(t) == 7) == 127 == 343 - 216
      and sum(k ** 3 - (k - 1) ** 3 for k in U3) == 1000)
check("figure n3_equerre_corrige : 13 couples de max 7 = 7² − 6², 36 couples ≤ 6",
      FIG.EQUERRE_NB == 13 == sum(1 for t in product(U3, repeat=2) if max(t) == 7) and 6 ** 2 == 36)

# ======================================================================
# EXERCICE 4
# ======================================================================
anag = {"".join(p) for p in permutations("ENSEMBLE")}
check("n4 Q1 : 6720 anagrammes = C(8,3) × 5! = 8!/3!",
      len(anag) == 6720 == comb(8, 3) * factorial(5) == factorial(8) // factorial(3) and comb(8, 3) == 56)
check("n4 Q1 : chaque anagramme vient de 3! = 6 mots indicés",
      len(list(permutations(range(8)))) == 40320 and 40320 // 6 == 6720)
check("n4 Q2 : trois E côte à côte : 720 = 6!", sum(1 for w in anag if "EEE" in w) == 720 == factorial(6))
check("n4 Q3 : jamais deux E côte à côte : 2400 = 5! × C(6,3) ; au moins deux voisins : 4320",
      sum(1 for w in anag if "EE" not in w) == 2400 == factorial(5) * comb(6, 3)
      and sum(1 for w in anag if "EE" in w) == 4320)
check("n4 Q4 : ANANAS : 60 = 6!/(3!2!1!) = C(6,3) × C(3,2)",
      len({"".join(p) for p in permutations("ANANAS")}) == 60 == factorial(6) // (6 * 2) == comb(6, 3) * comb(3, 2))
for mot in ("BINOME", "MISSISSIPPI"[:8], "COMBINAT", "AABBBC", "PREPA"):
    k = [mot.count(c) for c in set(mot)]
    attendu = factorial(len(mot))
    for x in k:
        attendu //= factorial(x)
    check(f"n4 Q4 : formule multinomiale sur « {mot} »", len({"".join(p) for p in permutations(mot)}) == attendu)
check("figure n4 : ENSEMBLE a ses E en 1, 4, 8 et n’a pas deux E voisins",
      [i + 1 for i, c in enumerate("ENSEMBLE") if c == "E"] == [1, 4, 8] and "EE" not in "ENSEMBLE")

# ======================================================================
# EXERCICE 5
# ======================================================================
def tous_chemins(p, q):
    return ["".join(w) for w in product("DH", repeat=p + q) if w.count("D") == p]


check("n5 Q1 : N(p, q) = C(p+q, p) (exhaustif p, q ≤ 6) ; N(6, 4) = 210",
      all(len(tous_chemins(p, q)) == comb(p + q, p) for p in range(7) for q in range(7)) and len(tous_chemins(6, 4)) == 210)
C5 = tous_chemins(6, 4)
par_A = [w for w in C5 if (2, 2) in FIG.chemin_points(w)]
check("n5 Q2 : 6 × 15 = 90 chemins par A, 120 l’évitent", len(par_A) == 90 == comb(4, 2) * comb(6, 2) and 210 - 90 == 120)


def utilise_rue(w):
    pts = FIG.chemin_points(w)
    return any((pts[i], pts[i + 1]) == ((3, 2), (4, 2)) for i in range(len(pts) - 1))


check("n5 Q3 : 60 chemins empruntent la rue (10 × 1 × 6), 150 l’évitent ; remplissage de la grille → 150",
      sum(map(utilise_rue, C5)) == 60 == comb(5, 2) * comb(4, 2) and 210 - 60 == 150 == FIG.chemins_rue_barree()
      and sum(1 for w in C5 if (3, 2) in FIG.chemin_points(w)) > 60)
check("n5 Q4 : N(p,q) = N(p−1,q) + N(p,q−1) ; N(6,3) = 84, N(5,4) = 126",
      all(comb(p + q, p) == comb(p + q - 1, p - 1) + comb(p + q - 1, p) for p in range(1, 10) for q in range(1, 10))
      and comb(9, 6) == 84 and comb(9, 5) == 126 and 84 + 126 == 210)
pts5 = FIG.chemin_points(FIG.CHEMIN5)
check("figure n5_chemin_corrige : DHDHHDDDHD a 6 D, 4 H, passe par A, évite la rue, arrive en B",
      FIG.CHEMIN5 == "DHDHHDDDHD" and FIG.CHEMIN5.count("D") == 6 and (2, 2) in pts5
      and not utilise_rue(FIG.CHEMIN5) and pts5[-1] == (6, 4))

# ======================================================================
# EXERCICE 6
# ======================================================================
JEU = [(v, c) for c in range(4) for v in range(8)]   # v = 7 : as ; c = 1 : cœur
mains = list(combinations(JEU, 5))
nas = [sum(1 for v, c in m if v == 7) for m in mains]
ncoeur = [sum(1 for v, c in m if c == 1) for m in mains]
check("n6 Q1 : 201 376 mains ; exactement 2 as : 19 656 = 6 × 3276",
      len(mains) == 201376 and nas.count(2) == 19656 == comb(4, 2) * comb(28, 3) and comb(28, 3) == 3276)
check("n6 Q2 : exactement 2 as et 2 cœurs : 5733 = 4410 + 1323 (exhaustif)",
      sum(1 for a, h in zip(nas, ncoeur) if a == 2 and h == 2) == 5733 == 4410 + 1323
      and 3 * 7 * comb(21, 2) == 4410 and comb(3, 2) * comb(7, 2) * 21 == 1323 and comb(21, 2) == 210)
check("figure n6_jeu_corrige : paquets 1, 3, 7, 21", FIG.CATS6 == {"AsC": 1, "As": 3, "C": 7, "autre": 21})
Nk = [nas.count(k) for k in range(5)]
check("n6 Q3 : au moins un as : 103 096 ; sans as : 98 280 ; N1..N4 = 81 900, 19 656, 1512, 28",
      sum(Nk[1:]) == 103096 == 201376 - 98280 and Nk[0] == 98280 == comb(28, 5) and Nk[1:] == [81900, 19656, 1512, 28])
check("n6 Q3 : procédé de l’étudiant : 4 C(31,4) = 125 860 = Σ k N_k ; C(31,4) = 31 465",
      4 * comb(31, 4) == 125860 == sum(k * Nk[k] for k in range(5)) and comb(31, 4) == 31465)
def est_paire(m):
    vals = sorted([v for v, c in m])
    cnt = sorted([vals.count(x) for x in set(vals)])
    return cnt == [1, 1, 1, 2]


check("n6 Q4 : une paire : 107 520 (exhaustif) = 8 × 6 × 35 × 64 ; ordonné : 645 120 = 6 ×",
      sum(map(est_paire, mains)) == 107520 == 8 * 6 * 35 * 64 and comb(7, 3) == 35 and 7 * 6 * 5 == 210
      and 8 * 6 * 210 * 64 == 645120 == 6 * 107520)

# ======================================================================
# EXERCICE 7
# ======================================================================
def nb_surj(n, p):
    return sum(1 for f in product(range(p), repeat=n) if len(set(f)) == p)


check("n7 Q1 : surjections sur 2 éléments : 2^n − 2 (n ≤ 10)", all(nb_surj(n, 2) == 2 ** n - 2 for n in range(1, 11)))
check("n7 Q2 : s_n = 3^n − 3·2^n + 3 (exhaustif n ≤ 9) ; s3 = 6 = 3!, s4 = 36",
      all(nb_surj(n, 3) == 3 ** n - 3 * 2 ** n + 3 for n in range(1, 10)) and nb_surj(3, 3) == 6 == factorial(3) and nb_surj(4, 3) == 36)
check("n7 Q2 : partition par la taille de l’image : 3^n = 3 + 3(2^n − 2) + s_n (n ≤ 8)",
      all(FIG.nb_par_taille_image(n, 3) == {k: v for k, v in {1: 3, 2: 3 * (2 ** n - 2), 3: 3 ** n - 3 * 2 ** n + 3}.items() if v}
          for n in range(1, 9)))
check("figure n7_image_corrige : n = 4 : 3 + 42 + 36 = 81", FIG.IMAGE7 == {1: 3, 2: 42, 3: 36} and sum(FIG.IMAGE7.values()) == 81)
check("n7 Q2 : l’erreur 3^n − 3·2^n retire deux fois les constantes", all(3 ** n - 3 * 2 ** n == nb_surj(n, 3) - 3 for n in range(1, 9)))
ok = True
for n in range(1, 7):
    S = [f for f in product(range(n), repeat=n + 1) if len(set(f)) == n]
    ok &= len(S) == n * factorial(n + 1) // 2 == comb(n + 1, 2) * factorial(n)
    ok &= all(sorted(f.count(y) for y in range(n)) == [1] * (n - 1) + [2] for f in S)
check("n7 Q3 : surjections de E_{n+1} sur E_n : n(n+1)!/2, une seule valeur à 2 antécédents (n ≤ 6)", ok)
check("n7 Q3 : n = 3 : 3 × 4!/2 = 36 = s4 = 81 − 48 + 3", 3 * factorial(4) // 2 == 36 == 81 - 48 + 3)
check("figure n7_surj_corrige : surjection de {1..5} sur {1..4}, paire {2, 5} → 1",
      set(FIG.SURJ7.values()) == {1, 2, 3, 4} and FIG.PAIRE7 == [2, 5] and FIG.SURJ7[2] == FIG.SURJ7[5] == 1)
codes7 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-7"], re.S)
cons7 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-7"], re.S)
check("n7 Q4 : programme exécuté, sortie = bloc console",
      len(codes7) == 1 and len(cons7) == 1 and executer(codes7[0]) == cons7[0].strip() == "3 6 6\n4 36 36\n5 150 150\n6 540 540\n240")
check("n7 Q4 : s5 = 150, s6 = 540, 4 × 5!/2 = 240 ; 3^20 ≈ 3,5·10⁹",
      243 - 96 + 3 == 150 and 729 - 192 + 3 == 540 and 4 * factorial(5) // 2 == 240 and abs(3 ** 20 / 3.5e9 - 1) < 0.01)

# ======================================================================
# EXERCICE 8
# ======================================================================
G8 = [("F", i) for i in range(6)] + [("H", i) for i in range(5)]
com8 = list(combinations(G8, 4))
par_k = [sum(1 for c in com8 if sum(1 for s, _ in c if s == "F") == k) for k in range(5)]
check("n8 Q1 : 330 comités ; 5, 60, 150, 100, 15 (exhaustif) ; figure",
      len(com8) == 330 == comb(11, 4) and par_k == [5, 60, 150, 100, 15] == FIG.COMITES8
      and [comb(6, k) for k in range(5)] == [1, 6, 15, 20, 15] and [comb(5, 4 - k) for k in range(5)] == [5, 10, 10, 5, 1])
check("n8 Q2 : Vandermonde (p, q ≤ 9, n ≤ p + q + 1)",
      all(sum(comb(p, k) * comb(q, n - k) for k in range(n + 1)) == comb(p + q, n)
          for p in range(10) for q in range(10) for n in range(p + q + 2)))
ok = True
for p in range(5):
    for q in range(5):
        G = [("F", i) for i in range(p)] + [("H", i) for i in range(q)]
        for n in range(p + q + 1):
            C = list(combinations(G, n))
            ok &= all(sum(1 for c in C if sum(s == "F" for s, _ in c) == k) == comb(p, k) * comb(q, n - k) for k in range(n + 1))
check("n8 Q2 : classement des comités selon le nombre de femmes (exhaustif p, q ≤ 4)", ok)
check("n8 Q3 : Σ C(n,k)² = C(2n,n) et Σ C(n,k)C(n,k+1) = C(2n,n+1) (n ≤ 30)",
      all(sum(comb(n, k) ** 2 for k in range(n + 1)) == comb(2 * n, n) for n in range(31))
      and all(sum(comb(n, k) * comb(n, k + 1) for k in range(n)) == comb(2 * n, n + 1) == comb(2 * n, n - 1) for n in range(1, 31)))
check("n8 Q3 : n = 4 : 1 + 16 + 36 + 16 + 1 = 70 ; 4 + 24 + 24 + 4 = 56",
      [comb(4, k) ** 2 for k in range(5)] == [1, 16, 36, 16, 1] and comb(8, 4) == 70
      and [comb(4, k) * comb(4, k + 1) for k in range(4)] == [4, 24, 24, 4] and comb(8, 5) == 56)
X = sp.symbols("X")
check("n8 Q4 : coefficient de X^n dans (1+X)^p(1+X)^q (sympy, p, q ≤ 7)",
      all(sp.Poly(sp.expand((1 + X) ** p * (1 + X) ** q), X).coeff_monomial(X ** n) == sum(comb(p, i) * comb(q, n - i) for i in range(n + 1))
          for p in range(8) for q in range(8) for n in range(p + q + 1)))

# ======================================================================
# EXERCICE 9
# ======================================================================
ok1 = ok2 = ok3 = ok4 = True
for n in range(1, 8):
    P = parties(range(1, n + 1))
    omega1 = [(A, x) for A in P for x in A]
    ok1 &= len(omega1) == sum(k * comb(n, k) for k in range(n + 1)) == n * 2 ** (n - 1)
    if n >= 2:
        omega2 = [(A, x, y) for A in P for x in A for y in A if x != y]
        ok2 &= len(omega2) == sum(k * (k - 1) * comb(n, k) for k in range(n + 1)) == n * (n - 1) * 2 ** (n - 2)
    tau = {A: (A - {1}) if 1 in A else (A | {1}) for A in P}
    P0 = [A for A in P if len(A) % 2 == 0]
    P1 = [A for A in P if len(A) % 2 == 1]
    ok3 &= all(tau[tau[A]] == A for A in P) and sorted(map(sorted, (tau[A] for A in P0))) == sorted(map(sorted, P1))
    ok3 &= len(P0) == len(P1) == 2 ** (n - 1) == sum(comb(n, k) for k in range(0, n + 1, 2))
    if n <= 6:
        emb = [(A, B) for A in P for B in P if A <= B]
        disj = [(A, B) for A in P for B in P if not (A & B)]
        ok4 &= len(emb) == 3 ** n == sum(comb(n, k) * 2 ** k for k in range(n + 1)) == len(disj)
check("n9 Q1 : parties pointées : Σ k C(n,k) = n 2^(n−1) (exhaustif n ≤ 7)", ok1)
check("n9 Q2 : Σ k(k−1) C(n,k) = n(n−1) 2^(n−2) (exhaustif n ≤ 7)", ok2)
check("n9 Q2 : Σ k² C(n,k) = n(n+1) 2^(n−2) (n de 1 à 30, exact)",
      all(Fraction(sum(k * k * comb(n, k) for k in range(n + 1))) == Fraction(n * (n + 1)) * Fraction(2) ** (n - 2) for n in range(1, 31)))
check("n9 Q3 : τ involution, échange parités, |𝒫0| = 2^(n−1) (exhaustif n ≤ 7)", ok3)
check("n9 Q4 : couples A ⊂ B et couples disjoints : 3^n = Σ C(n,k) 2^k (exhaustif n ≤ 6)", ok4)
lignes9 = [len(p) for p in FIG.PARTIES9]
check("figure n9_tableau : 8 parties de {1,2,3}, lignes 0,1,1,1,2,2,2,3 ; colonnes 4,4,4 ; total 12",
      len(FIG.PARTIES9) == 8 and lignes9 == [0, 1, 1, 1, 2, 2, 2, 3] and sum(lignes9) == 12
      and [sum(1 for p in FIG.PARTIES9 if j in p) for j in (1, 2, 3)] == [4, 4, 4])
Z = FIG.ZONES9
check("figure n9_zones_corrige : A = {2} ⊂ B = {1, 2, 4}, E ∖ B = {3, 5}, n = 5",
      set(Z["A"]) == {2} and set(Z["A"]) | set(Z["B-A"]) == {1, 2, 4} and set(Z["E-B"]) == {3, 5}
      and sorted(Z["A"] + Z["B-A"] + Z["E-B"]) == [1, 2, 3, 4, 5])

# ======================================================================
# EXERCICE 10
# ======================================================================
def relations(n):
    cases = [(x, y) for x in range(n) for y in range(n)]
    for bits in product((0, 1), repeat=n * n):
        yield {c for c, b in zip(cases, bits) if b}


def refl(R, n):
    return all((x, x) in R for x in range(n))


def sym(R):
    return all((y, x) in R for (x, y) in R)


def antisym(R):
    return all(not ((y, x) in R and x != y) for (x, y) in R)


def trans(R):
    return all((x, z) in R for (x, y) in R for (y2, z) in R if y == y2)


def total(R, n):
    return all((x, y) in R or (y, x) in R for x in range(n) for y in range(n))


for n in (1, 2, 3, 4):
    Rs = list(relations(n)) if n <= 3 else None
    if n <= 3:
        c = dict(tout=len(Rs), refl=sum(refl(R, n) for R in Rs), sym=sum(sym(R) for R in Rs),
                 rs=sum(refl(R, n) and sym(R) for R in Rs), anti=sum(antisym(R) for R in Rs),
                 tot=sum(refl(R, n) and antisym(R) and trans(R) and total(R, n) for R in Rs),
                 eq=sum(refl(R, n) and sym(R) and trans(R) for R in Rs))
    else:
        c = dict(tout=0, refl=0, sym=0, rs=0, anti=0, tot=0, eq=0)
        for R in relations(4):
            c["tout"] += 1
            r, s, a = refl(R, 4), sym(R), antisym(R)
            c["refl"] += r
            c["sym"] += s
            c["rs"] += r and s
            c["anti"] += a
            if r and (s or a) and trans(R):
                c["eq"] += s
                c["tot"] += a and total(R, 4)
    attendu = dict(tout=2 ** (n * n), refl=2 ** (n * n - n), sym=2 ** (n * (n + 1) // 2), rs=2 ** (n * (n - 1) // 2),
                   anti=2 ** n * 3 ** (n * (n - 1) // 2), tot=factorial(n), eq=[1, 2, 5, 15][n - 1])
    check(f"n10 : relations sur {n} élément(s) : toutes, réflexives, symétriques, réfl.+sym., antisymétriques, ordres totaux, équivalences (exhaustif)",
          c == attendu)
check("n10 : n = 4 : 65 536 relations ; 11 664 antisymétriques = 16 × 729 ; 24 ordres totaux",
      2 ** 16 == 65536 and 2 ** 4 * 3 ** 6 == 11664 == 16 * 729 and factorial(4) == 24)


def partitions_ensemble(elts):
    if not elts:
        yield []
        return
    premier, reste = elts[0], elts[1:]
    for p in partitions_ensemble(reste):
        for i in range(len(p)):
            yield p[:i] + [[premier] + p[i]] + p[i + 1:]
        yield [[premier]] + p


types10 = {}
for p in partitions_ensemble([1, 2, 3, 4]):
    t = tuple(sorted((len(b) for b in p), reverse=True))
    types10[t] = types10.get(t, 0) + 1
check("n10 Q5 : partitions de {1,2,3,4} par type : 1, 4, 3, 6, 1 (total 15) ; 3 = 6/2",
      types10 == {(4,): 1, (3, 1): 4, (2, 2): 3, (2, 1, 1): 6, (1, 1, 1, 1): 1} and sum(types10.values()) == 15
      and comb(4, 2) // 2 == 3)
check("n10 Q5 : nombres de Bell 1, 2, 5, 15, 52 (exhaustif n ≤ 5)",
      [sum(1 for _ in partitions_ensemble(list(range(n)))) for n in range(1, 6)] == [1, 2, 5, 15, 52])

# ======================================================================
# EXERCICE 11
# ======================================================================
Dbrut = [1] + [len(derangements(n)) for n in range(1, 9)]
check("n11 Q1 : D1..D4 = 0, 1, 2, 9 ; dérangements de {1,2,3} : (2,3,1), (3,1,2)",
      Dbrut[1:5] == [0, 1, 2, 9] and derangements(3) == [(2, 3, 1), (3, 1, 2)])
check("n11 Q2 : n! = Σ C(n,k) D_{n−k} (n ≤ 8) ; permutations à k points fixes = C(n,k) D_{n−k} (exhaustif n ≤ 7)",
      all(factorial(n) == sum(comb(n, k) * Dbrut[n - k] for k in range(n + 1)) for n in range(9))
      and all(sum(1 for s in permutations(range(n)) if sum(s[i] == i for i in range(n)) == k) == comb(n, k) * Dbrut[n - k]
              for n in range(8) for k in range(n + 1))
      and 24 == 9 + 4 * 2 + 6 * 1 + 4 * 0 + 1)
ok = True
for n in range(2, 8):
    Dn = derangements(n)
    Dn1 = set(derangements(n - 1))
    for j in range(1, n):
        Dj = [s for s in Dn if s[n - 1] == j]
        ca = [s for s in Dj if s[j - 1] == n]
        cb = [s for s in Dj if s[j - 1] != n]
        ok &= len(ca) == Dbrut[n - 2] and len(cb) == Dbrut[n - 1] and len(Dj) == Dbrut[n - 1] + Dbrut[n - 2]
        images = []
        for s in cb:
            i = s.index(n) + 1
            sp_ = tuple(j if x == i else s[x - 1] for x in range(1, n))
            images.append(sp_)
        ok &= set(images) == Dn1 and len(set(images)) == len(images)
    ok &= len(Dn) == (n - 1) * (Dbrut[n - 1] + Dbrut[n - 2])
check("n11 Q3 : cas a) D_{n−2}, cas b) bijection de court-circuit sur les dérangements de n − 1 ; récurrence (exhaustif n ≤ 7)", ok)
check("n11 Q3 : D4 = 3 × 3 = 9, D5 = 4 × 11 = 44 (figure) ; récurrence = énumération (n ≤ 8)",
      FIG.D11[:9] == Dbrut and FIG.D11[4] == 9 and FIG.D11[5] == 44)
D = FIG.D11
check("n11 Q4 : D_n − n D_{n−1} = (−1)^n (n ≤ 10) ; formule n! Σ (−1)^k/k! (exact)",
      all(D[n] - n * D[n - 1] == (-1) ** n for n in range(1, 11))
      and all(D[n] == factorial(n) * sum(Fraction((-1) ** k, factorial(k)) for k in range(n + 1)) for n in range(11)))
ok = True
for n in range(1, 30):
    Dn = factorial(n) * sum(Fraction((-1) ** k, factorial(k)) for k in range(n + 1))
    ecart = abs(sp.factorial(n) / sp.E - sp.Integer(int(Dn)))
    ok &= bool(ecart <= sp.Rational(1, n + 1)) and int(Dn) == int(sp.floor(sp.factorial(n) / sp.E + sp.Rational(1, 2)))
    ok &= bool(abs(1 / sp.E - sp.Rational(int(Dn), factorial(n))) <= sp.Rational(1, factorial(n + 1)))
check("n11 Q5 : |n!/e − D_n| ≤ 1/(n+1), D_n = entier le plus proche de n!/e (n ≤ 29, sympy)", ok)
check("n11 Q5 : 1/e ≈ 0,368 ; 1/e ≈ 0,37 a pour entier le plus proche 0 = D1",
      round(1 / math.e, 3) == 0.368 and round(1 / math.e) == 0 == D[1])
check("figure n11_limite_corrige : quotients D_n/n! pour n = 1..8 → 1/e",
      [round(D[n] / factorial(n), 4) for n in range(1, 9)] == [0.0, 0.5, 0.3333, 0.375, 0.3667, 0.3681, 0.3679, 0.3679])
codes11 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-11"], re.S)
cons11 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-11"], re.S)
check("n11 Q6 : programme exécuté, sortie = bloc console",
      len(codes11) == 1 and len(cons11) == 1 and executer(codes11[0]) == cons11[0].strip()
      == "\n".join(f"{n} {D[n]} {D[n]} {D[n]}" for n in range(1, 8)))
check("n11 Q6 : D5 = 4 × (9 + 2), D6 = 5 × (44 + 9), D7 = 6 × (265 + 44) ; 7! = 5040 ; 15! ≈ 1,3·10¹²",
      D[5] == 4 * 11 and D[6] == 5 * 53 == 265 and D[7] == 6 * 309 == 1854 and factorial(7) == 5040
      and abs(factorial(15) / 1.3e12 - 1) < 0.01)
check("n11 Q5 : environ 37 % dès n ≥ 4", all(abs(D[n] / factorial(n) - 0.37) < 0.01 for n in range(4, 11)))

# ======================================================================
# EXERCICE 12
# ======================================================================
ok = True
for _ in range(20000):
    pts = [(random.uniform(0, 2), random.uniform(0, 2)) for _ in range(5)]
    ok &= any(math.dist(p, q) <= math.sqrt(2) + 1e-12 for p, q in combinations(pts, 2))
coins = [(0, 0), (2, 0), (0, 2), (2, 2)]
check("n12 Q1 : 5 points dans [0,2]² : une paire à distance ≤ √2 (20 000 tirages) ; 4 sommets : distances ≥ 2",
      ok and min(math.dist(p, q) for p, q in combinations(coins, 2)) == 2 > math.sqrt(2))
P12, M12 = FIG.POINTS12, FIG.MEME12
check("figure n12_carre_corrige : 5 points, exactement deux dans le même petit carré, à distance ≤ √2",
      len(P12) == 5 and len(M12) == 2 and math.dist(P12[M12[0]], P12[M12[1]]) <= math.sqrt(2)
      and len({(int(x >= 1), int(y >= 1)) for x, y in P12}) == 4)
ok = True
for n in range(1, 8):
    for S in combinations(range(1, 2 * n + 1), n + 1):
        ok &= any(y % x == 0 for x, y in combinations(S, 2))
    S = list(range(n + 1, 2 * n + 1))
    ok &= not any(y % x == 0 for x, y in combinations(S, 2))
check("n12 Q2 : n + 1 entiers de {1..2n} : l’un divise l’autre (exhaustif n ≤ 7) ; {n+1..2n} contre-exemple", ok)
check("figure n12_chaines_corrige : 1,2,4,8 ; 3,6 ; 5,10 ; 7 ; 9",
      FIG.CHAINES12 == {1: [1, 2, 4, 8], 3: [3, 6], 5: [5, 10], 7: [7], 9: [9]})
ok = True
for n in range(2, 7):
    aretes = list(combinations(range(n), 2))
    for bits in product((0, 1), repeat=len(aretes)):
        deg = [0] * n
        for (u, v), b in zip(aretes, bits):
            if b:
                deg[u] += 1
                deg[v] += 1
        ok &= len(set(deg)) < n and not (0 in deg and n - 1 in deg)
check("n12 Q3 : tout graphe à n sommets (2 ≤ n ≤ 6) a deux sommets de même degré ; 0 et n − 1 incompatibles (exhaustif)", ok)
S12 = FIG.SUITE12
c12, d12 = FIG.etiquettes_cd(S12)
lignes = re.findall(r"^\| \$(\d+)\$ \| \$(\d+)\$ \| \$\((\d), (\d)\)\$ \|$", BLOCS["nouveau-12"], re.M)
check("n12 Q4a : tableau du corrigé = calcul des (c_k, d_k)",
      len(lignes) == 10 and all(int(k) == i + 1 and int(x) == S12[i] and (int(c), int(d)) == (c12[i], d12[i])
                                for i, (k, x, c, d) in enumerate(lignes)))


def plus_longues(x):
    n = len(x)
    best_c = max(len(s) for r in range(1, n + 1) for s in combinations(range(n), r) if all(x[s[i]] < x[s[i + 1]] for i in range(len(s) - 1)))
    best_d = max(len(s) for r in range(1, n + 1) for s in combinations(range(n), r) if all(x[s[i]] > x[s[i + 1]] for i in range(len(s) - 1)))
    return best_c, best_d


check("n12 Q4a : couples distincts, c2 = 4, sous-suite (2, 4, 8, 10) aux rangs 2, 4, 6, 8 ; maxima 4 et 3",
      len(set(zip(c12, d12))) == 10 and c12[1] == 4 and [S12[k - 1] for k in FIG.SOUS_SUITE12] == [2, 4, 8, 10]
      and FIG.C12 == c12 and plus_longues(S12) == (4, 3) and S12 == (6, 2, 9, 4, 1, 8, 3, 10, 5, 7))
ok = True
for _ in range(3000):
    x = random.sample(range(100), 10)
    c, d = FIG.etiquettes_cd(x)
    ok &= len(set(zip(c, d))) == 10 and (max(c) >= 4 or max(d) >= 4)
for s in permutations(range(5)):
    c, d = FIG.etiquettes_cd(s)
    ok &= max(c) >= 3 or max(d) >= 3
check("n12 Q4b-c : étiquettes toujours distinctes, sous-suite monotone de longueur n + 1 (n = 2 exhaustif, n = 3 sur 3000 tirages)", ok)
sans4 = sum(1 for s in permutations(range(4)) if max(FIG.etiquettes_cd(s)[0]) <= 2 and max(FIG.etiquettes_cd(s)[1]) <= 2)
check("n12 Q4d : (3,2,1,6,5,4,9,8,7) : plus longues sous-suites monotones de longueur 3 ; pour n = 2, 4 permutations de 4 termes sans sous-suite de longueur 3",
      plus_longues((3, 2, 1, 6, 5, 4, 9, 8, 7)) == (3, 3) and sans4 == 4)

# ======================================================================
# FORME (téléphone, format, programme)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    blocs = re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S)
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", all(len(l) <= 35 for c in blocs for l in c.splitlines()))
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun « aligned » qui commence par « [ »",
          not re.search(r"\\begin\{aligned\}\s*\[", tx))
    check(f"forme : {nom}, pas de formule du crible à trois ensembles", "A \\cup B \\cup C" not in tx)
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Dénombrement\n") and FICHE.startswith("Titre: Dénombrement\n"))
check("forme : aucune probabilité calculée (le mot n’apparaît que comme renvoi dans l’introduction du cours)",
      "probabilit" not in EXOS.lower() and "probabilit" not in FICHE.lower() and COURS.lower().count("probabilit") == 1)
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet »", len(set(titres)) == len(titres) == 12 and all(" - " in tt for tt in titres))
for eid, b in BLOCS.items():
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", re.sub(r"```.*?```", "", en, flags=re.S), re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution",
          len(questions) == nq == nsol)
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    imgs = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b)})
    check(f"forme : {eid}, images numérotées 1…n sans trou", imgs == list(range(1, len(imgs) + 1)))

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
