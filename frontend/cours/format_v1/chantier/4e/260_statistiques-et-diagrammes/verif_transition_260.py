# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_260.py :
# structure (méthode et erreur fréquente à chaque question, exercices retirés, images numérotées et présentes)
# et valeurs des figures et des lignes de calcul ajoutées, recalculées à partir des données de figures.py.
import importlib.util as _ilu
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path as _P

_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_255.txt').read_text(encoding='utf-8')
_FICHE = (_ICI / 'fiche_175.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_fig260', _ICI / 'figures' / 'figures.py')
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
D = FIG.DONNEES
_N = [0]


def ok(c, m):
    _N[0] += 1
    if not c:
        print('ÉCHEC : ' + m)
        sys.exit(1)


def dans(txt, m):
    # exercices retirés le 07/12 (10 au plus par chapitre) : leur texte n'est plus dans exercices.txt
    if m.split()[0] in (_ICI / 'exercices_retires.txt').read_text(encoding='utf-8'):
        return
    ok(txt in _EX, 'absent des exercices : ' + m + ' (' + txt + ')')


def r(x, n):
    return round(float(x) + 1e-12, n)


# ---------------------------------------------------------------- structure
blocs = [b for b in _EX.split("\n===\n") if "Énoncé:" in b]
ids = [int(re.search(r"^Id: (\d+)", b, re.M).group(1)) for b in blocs]
ok(len(blocs) == 10, "10 exercices (consigne du 07/12)")
for e in (2690, 2691, 2700):
    ok(e not in ids, f"{e} retiré")
    ok(re.search(rf"^{e}\b", (_ICI / 'exercices_retires.txt').read_text(encoding='utf-8'), re.M), f"{e} noté retiré")
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in blocs]
ordre = {"Découverte": 0, "Entraînement": 1, "Problème": 2, "Type": 3}
ok([ordre[t] for t in types] == sorted(ordre[t] for t in types), "types dans l'ordre")
corr = json.loads((_ICI / 'figures' / 'correspondance.json').read_text(encoding='utf-8'))
for b, e in zip(blocs, ids):
    et = b.split("Étapes:")[1].split("Solution:")[0]
    for s in re.split(r"^## ", et, flags=re.M)[1:]:
        if s.startswith("Question"):
            ok(all(k in s for k in ("::: methode", "::: etape", "::: resultat", "::: attention")),
               f"{e} {s.splitlines()[0]} : méthode, étape, résultat, erreur fréquente")
        ok(not s.startswith("Partie"), f"{e} : pas de titre de partie compté comme question")
    nums = [int(x) for x in re.findall(r"\[IMAGE_(\d+)\]", b)]
    vus = list(dict.fromkeys(nums))
    ok(vus == list(range(1, len(vus) + 1)), f"{e} : images numérotées dans l'ordre")
    ok(set(corr["exercices"][str(e)]) == {str(k) for k in vus}, f"{e} : correspondance = images du texte")
    for k, v in corr["exercices"][str(e)].items():
        ok((_ICI / 'figures' / 'images' / v["fichier"]).exists(), f"{e} : image {v['fichier']}")
        ok(len(v["alt"]) >= 15, f"{e} : texte alternatif {k}")
    ok(et.rstrip().endswith(":::") and "::: retenir" in et, f"{e} : « à retenir » dans le corrigé")
for cle, texte, num in (("cours", _COURS, "255"), ("fiches", _FICHE, "175")):
    nums = list(dict.fromkeys(int(x) for x in re.findall(r"\[IMAGE_(\d+)\]", texte)))
    ok(nums == list(range(1, len(nums) + 1)), f"{cle} : images dans l'ordre")
    ok(set(corr[cle][num]) == {str(k) for k in nums}, f"{cle} : correspondance")
    for v in corr[cle][num].values():
        ok((_ICI / 'figures' / 'images' / v["fichier"]).exists(), f"{cle} : {v['fichier']}")

# ---------------------------------------------------------------- 2684
sp = [e for _, e in D["2684"]]
ok([F(100 * e, 25) for e in sp] == [32, 20, 16, 24, 8], "2684 fréquences")
ok(sum(F(100 * e, 25) for e in sp) == 100, "2684 somme 100 %")
ok(r(F(800, 30), 1) == 26.7 and r(F(700, 30), 1) == 23.3, "2684 après")
dans(r"\dfrac{7}{30} \approx 23{,}3", "2684 tennis")
dans(r"\dfrac{8}{30} \approx 26{,}7", "2684 football")
# ---------------------------------------------------------------- 2685
v, e = D["2685"]
ok(F(sum(a * b for a, b in zip(v, e)), sum(e)) == F(8, 5), "2685 moyenne 1,6")
ok([a * b for a, b in zip(v, e)] == [0, 9, 14, 9, 8], "2685 produits")
# ---------------------------------------------------------------- 2686
ok(sum(FIG.NOTES_LEO) == 65 and sorted(FIG.NOTES_LEO) == D["2686"], "2686 notes")
ok(14 * 6 - 65 == 19 and 16 * 6 - 65 == 31 > 20, "2686 sommes nécessaires")
# ---------------------------------------------------------------- 2687
s = [5, 7, 9, 9, 11, 12, 15, 100]
ok(F(sum(s), 8) == 21 and F(s[3] + s[4], 2) == 10, "2687 valeur extrême")
# ---------------------------------------------------------------- 2688
ok(sum(n * c for _, n, c in FIG.SARAH) == 140 and sum(c for *_, c in FIG.SARAH) == 10, "2688 somme pondérée")
ok([n * c for _, n, c in FIG.SARAH] == [56, 36, 30, 18], "2688 produits")
ok(F(4, 10) == F(2, 5) and 150 - 84 == 66 and F(66, 4) == F(33, 2), "2688 effet d'un point et note visée")
# ---------------------------------------------------------------- 2689
t = D["2689"]
ok([p * 240 // 100 for _, p in t] == [72, 36, 96, 36], "2689 effectifs")
ok([F(p * 360, 100) for _, p in t] == [108, 54, 144, 54], "2689 angles")
ok(144 + 54 == 198 == F(55 * 360, 100), "2689 bus + vélo")
dans(r"0{,}30 \times 360^\circ = 108^\circ", "2689 angle")
# ---------------------------------------------------------------- 2692
n, e = D["2692"]
ok(sum(b for a, b in zip(n, e) if a >= 10) == 20, "2692 au moins 10")
pr = [a * b for a, b in zip(n, e)]
ok(pr == [12, 24, 50, 72, 56, 48, 36] and sum(pr[:4]) == 158 and sum(pr[4:]) == 140 and sum(pr) == 298, "2692 produits")
ok(F(298 + 25, 25) == F(1292, 100), "2692 +1 point")
dans(r"158 + 140 &= 298", "2692 somme")
# ---------------------------------------------------------------- 2693
vt = [x for _, x in FIG.VENTES]
ok(sum(vt) == 407 and vt[5] + vt[6] == 141 and r(F(141, 407), 3) == 0.346, "2693 week-end")
ok(max(vt) - min(vt) == 46 and vt.index(84) == 5 and vt.index(38) == 2, "2693 étendue")
# ---------------------------------------------------------------- 2694
ok(F(25, 2) * 24 + F(23, 2) * 26 == 599 and F(599, 50) == F(1198, 100), "2694 réunion")
ok(F(25, 2) * 25 + F(23, 2) * 25 == 600, "2694 classes égales")
dans(r"312{,}5 + 287{,}5 = 600", "2694 exemple")
# ---------------------------------------------------------------- 2695
sal = D["2695"]
m = F(sum(sal), 9)
ok(sum(sal) == 22300 and r(m, 2) == 2477.78 and sum(1 for x in sal if x < m) == 7, "2695 moyenne")
ok(6000 + 3600 == 9600 and 2100 + 2600 == 4700 and 9600 + 4700 == 14300 and 14300 + 8000 == 22300, "2695 sommes")
ok(max(sal) - min(sal) == 6500 and max(sal[:8]) - min(sal[:8]) == 1100, "2695 étendues")
dans(r"14\,300 + 8\,000 &= 22\,300", "2695 somme")
# ---------------------------------------------------------------- 2696
ok(11 * 5 - (8 + 11 + 14 + 9) == 13, "2696 x")
s6 = sorted([8, 11, 13, 14, 9, 17])
ok(F(s6[2] + s6[3], 2) == 12, "2696 médiane")
# ---------------------------------------------------------------- 2697
b, e = D["2697"]
ok(e[3] + e[4] == 33 and e[0] + e[1] == 37, "2697 classes")
pr = [F(2 * i + 1, 2) * x for i, x in enumerate(e)]
ok(pr == [6, F(75, 2), 75, 63, F(135, 2)] and sum(pr[:3]) == F(237, 2) and sum(pr[3:]) == F(261, 2) and sum(pr) == 249,
   "2697 produits")
dans(r"118{,}5 + 130{,}5 &= 249", "2697 somme")
# ---------------------------------------------------------------- 2698
ok(F(42 * 360, 100) == F(1512, 10), "2698 angle bus")
ok(F(54 + 45, 450 + 300) == F(132, 1000) and F(12 + 15, 2) == F(27, 2), "2698 vélo")
for a, b, c in ((117, 450, 26), (54, 450, 12), (189, 450, 42), (90, 450, 20), (96, 300, 32), (45, 300, 15), (63, 300, 21)):
    ok(F(100 * a, b) == c, f"2698 fréquence {a}/{b}")
# ---------------------------------------------------------------- 2699
ok(24 + 18 == 42 and 48 + 36 == 84 and F(42 * 200, 100) == 84, "2699 montagne ou campagne")
for _, t_, a, p, _e in D["2699"]:
    ok(F(str(a)) / 360 * 100 == p, f"2699 {p} %")
# ---------------------------------------------------------------- 2701
ok(106 - 102 == 4 and r(F(4, 102), 3) == 0.039, "2701 hausse")
# ---------------------------------------------------------------- 2702
mo, pl = D["2702"]
ok(max(pl) == 80 and pl.index(80) == 10 and min(pl) == 30 and pl.index(30) == 7, "2702 extrêmes")
ok(pl[8] + pl[9] + pl[10] == 205 and r(F(205, 653), 3) == 0.314, "2702 automne")
ok(sorted(pl)[:6] == [30, 35, 45, 48, 50, 52], "2702 six plus petites")
# ---------------------------------------------------------------- 2703
ia, ib = D["2703"]
ok(max(ia) - min(ia) == 2 and max(ib) - min(ib) == 22, "2703 étendues")
# ---------------------------------------------------------------- 2704
ag, ef = D["2704"]
pr = [a * b for a, b in zip(ag, ef)]
ok(pr == [60, 104, 140, 105, 96, 68] and sum(pr[:3]) == 304 and sum(pr[3:]) == 269, "2704 produits")
ok(ef[0] + ef[1] == 13, "2704 moins de 14 ans")
tout = sorted(sum(([a] * b for a, b in zip(ag + [18], ef + [5])), []))
ok(len(tout) == 45 and tout[22] == 14, "2704 médiane à 45 membres")
dans(r"304 + 269 &= 573", "2704 somme")
# ---------------------------------------------------------------- cours
lv, le = D["cours_livres"]
ok([F(100 * x, 25) for x in le] == [8, 24, 36, 20, 12], "cours fréquences")
ok(F(52 - 46, 48 - 46) == 3, "cours graphique trompeur : rapport visuel 3")
ok("[IMAGE_" in _COURS and len(re.findall(r"\[IMAGE_\d+\]", _COURS)) >= 9, "cours : 9 figures")

print(f'{_N[0]} contrôles de la transition')
