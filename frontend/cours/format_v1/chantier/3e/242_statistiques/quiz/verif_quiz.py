# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Statistiques » (3e, notion 242).

Tous les calculs refaits en valeurs exactes (fractions) : effectifs, fréquences, effectifs cumulés, moyennes simples
et pondérées, médianes (rangs), étendues, angles des diagrammes circulaires, lectures d'histogramme, formules de
tableur (SOMMEPROD, SOMME, MOYENNE) et comparaisons ; chaque choix recalculé ; réponses refusées expliquées ;
nombres des figures relus ; figures d'énoncé sans vert ni réponse ; données absentes du cours, des exercices et de
la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!", "flV")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_237.txt", "exercices.txt", "fiche_157.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return Fr(str(v).replace(",", "."))


def moyenne(vals, eff=None):
    eff = eff or [1] * len(vals)
    return sum(R(v) * e for v, e in zip(vals, eff)) / sum(eff)


def serie(vals, eff):
    """Série développée et rangée."""
    return sorted(R(v) for v, e in zip(vals, eff) for _ in range(e))


def mediane(vals, eff=None):
    s = serie(vals, eff or [1] * len(vals))
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def cumul(eff):
    out, t = [], 0
    for e in eff:
        t += e
        out.append(t)
    return out


def etendue(vals):
    return max(R(v) for v in vals) - min(R(v) for v in vals)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:3], P[3:5]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_237.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
ENONCES = {"a4", "b3", "b4", "c2", "c3", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : pointures, livres lus (×2), histogramme, tableur, musée")
for i in sorted(ENONCES):
    code = FIG[Q[i]["figure"]]
    V.ok(not any(m in code for m in ("otGreen", "noteV", "noteO", "noteN", "moyenne", "médiane", "cumulé", "produit")),
         f"{i} : figure d'énoncé sans vert, sans calcul ni résultat")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")
V.ok(not any("ᵉ" in FIG[n] for n in FIG), "figures : rangs écrits $13^{\\text{e}}$ (aucun caractère ᵉ dans TikZ)")

V.titre("Données")
for mot in ("votants", r"7}{25}", "0{,}28", "$75$", "pointure", "viennoiserie", "$57$", "$150$", "12 ; 5", "10{,}5", "14 ; 5", "livre",
            "1{,}88", "$47$", "coureur", "$79$", "$336$", "$120$", "0{,}175", "63", "tomate", "plant", "$36$", "3{,}6", "Nora", "Sacha",
            "musée", "412", "436", "saut", "4{,}02", "4{,}38", "4{,}14", "124{,}2", "80{,}4", "4{,}04", "90^", "0{,}25", "4{,}4", "1{,}1"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("360^\\circ \\times 0{,}15 = 54^\\circ" in SOURCES and "54^" not in FIG["c1_corrige"] and "$54" not in Q["c1"]["explication"],
     "l'angle 54° (0,15) de l'exercice 2336 n'est pas repris : ici 21 sur 120, 63°")
V.ok("$12$ viennent à vélo" in SOURCES and "vélo" not in Q["c1"]["enonce"], "l'exemple du vélo (12 sur 30) n'est pas repris : ici la natation")

V.titre("Quiz 1 : effectifs et fréquences")
V.ok(Q["a1"]["choix"][Q["a1"]["bonne"]] == "Le nombre de frères et sœurs." and "25" in Q["a1"]["choix"][1],
     "a1 : caractère = ce que l'on observe ; population = les 25 élèves ; 25 = effectif total")
V.vf(Q["a2"], Fr(7, 25) == R("0.28") and Fr(7, 25) * 100 == 28)
V.ok(Fr(25, 7) > 3, "a2 : l'erreur 25 ÷ 7 ≈ 3,57 > 1 n'est pas une fréquence")
V.saisies(Q["a3"], R("0.48") * 75)
V.ok(R("0.48") * 75 == 36 and [R(r) for r in Q["a3"]["refusees"]] == [48, 75 - 48, Fr(75, R("0.48"))],
     "a3 : 36 ; refusées 48 (le pourcentage), 27 (75 − 48), 156,25 (75 ÷ 0,48)")
pt, ep = DN["pointures"]
N = sum(ep)
V.ok(pt == [36, 37, 38, 39] and ep == [3, 6, 7, 4] and N == 20 and "$20$ élèves" in Q["a4"]["enonce"], "a4 : tableau dessiné, N = 20")
vals_a4 = [ep[2], Fr(ep[1], N), cumul(ep)[2], Fr(ep[3], N) * 100]
V.ok(vals_a4 == [7, Fr(3, 10), 16, 20] and Q["a4"]["droite"] == [r"$7$", r"$0{,}3$", r"$16$", r"$20\,\%$"],
     "a4 : effectif de 38 = 7 ; fréquence de 37 = 0,3 ; cumul de 38 = 16 ; fréquence de 39 = 20 %")
V.ok(all(f"${v}$" in FIG["a4_enonce"] for v in (36, 37, 38, 39, 3, 6, 7, 4)) and all(f"${v}$" in FIG["a4_corrige"] for v in (3, 9, 16, 20))
     and r"$0{,}15$" in FIG["a4_corrige"] and r"$0{,}35$" in FIG["a4_corrige"] and Fr(3, 20) == R("0.15") and Fr(7, 20) == R("0.35"),
     "a4 : figures, effectifs, cumuls 3 ; 9 ; 16 ; 20 et fréquences 0,15 ; 0,3 ; 0,35 ; 0,2")
tot, cr, pa, au = DN["viennoiseries"]
V.ok((tot, cr, pa) == (150, 66, 57) and au == tot - cr - pa, "a5 : 150 − 66 − 57 = 27")
fc, fp, fa = Fr(cr, tot), Fr(pa, tot), Fr(au, tot)
V.cle(Q["a5"], [au == 27, fc == R("0.44"), fp == R("0.57"), fc + fp + fa == 1, fc > Fr(1, 2)])
V.ok(fp == R("0.38") and fa == R("0.18"), "a5 : fréquences 0,38 et 0,18 (figure)")

V.titre("Quiz 2 : moyenne, médiane, étendue")
s1 = [12, 5, 17, 8]
m1 = moyenne(s1)
V.cle(Q["b1"], [m1 == R("10.5"), m1 == 10, m1 == 12, m1 == 42])
V.ok(sum(s1) == 42 and mediane(s1) == 10 and etendue(s1) == 12, "b1 : les leurres sont la somme (42), la médiane (10) et l'étendue (12)")
s2 = [9, 2, 14, 5, 7]
V.vf(Q["b2"], mediane(s2) == 14)
V.ok(mediane(s2) == 7 and s2[2] == 14 and sorted(s2) == [2, 5, 7, 9, 14], "b2 : 14 est au milieu de la série non rangée ; médiane 7")
lv, el = DN["livres"]
V.ok(lv == [0, 1, 2, 3, 5] and el == [4, 6, 8, 5, 2] and sum(el) == 25, "b3-b4 : tableau dessiné, 25 élèves")
mb3 = moyenne(lv, el)
V.saisies(Q["b3"], mb3)
V.ok(mb3 == R("1.88") and sum(a * b for a, b in zip(lv, el)) == 47
     and [R(r) for r in Q["b3"]["refusees"]] == [moyenne(lv), Fr(47, 5), 47],
     "b3 : 47 ÷ 25 = 1,88 ; refusées 2,2 (moyenne sans effectifs), 9,4 (47 ÷ 5), 47 (la somme)")
V.ok(all(f"${a * b}$" in FIG["b3_corrige"] for a, b in zip(lv, el)) and "$47$" in FIG["b3_corrige"], "b3 : figure, produits et total 47")
cb = cumul(el)
e4 = Q["b4"]["etapes"]
V.ok(cb == [4, 10, 18, 23, 25] and mediane(lv, el) == 2 and cb[1] < 13 <= cb[2] and (25 + 1) // 2 == 13
     and "N = 25" in e4[0] and "= 13" in e4[1] and "$4$ ; $10$ ; $18$ ; $23$ ; $25$" in e4[2] and "$11$ à $18$" in e4[3] and "$2$ livres" in e4[4],
     "b4 : N = 25 → rang 13 → cumuls 4 ; 10 ; 18 ; 23 ; 25 → rangs 11 à 18 → médiane 2")
V.ok(all(f"${v}$" in FIG["b4_corrige"] for v in cb), "b4 : figure, effectifs cumulés")
tp = DN["temps"]
V.ok(tp == [38, 41, 42, 44, 45, 47, 79], "b5 : temps dessinés")
mt = moyenne(tp)
tp59 = tp[:-1] + [59]
V.cle(Q["b5"], [mediane(tp) == 44, mt == 48, sum(1 for t in tp if t > mt) > len(tp) / 2, mediane(tp59) == mediane(tp), etendue(tp) == 79])
V.ok(sum(tp) == 336 and etendue(tp) == 41 and sum(1 for t in tp if t > mt) == 1 and sum(tp59) == 316 and round(float(moyenne(tp59)), 1) == 45.1,
     "b5 : somme 336, étendue 41, un seul temps au-dessus de 48 ; avec 59 : 316 ÷ 7 ≈ 45,1")

V.titre("Quiz 3 : représenter, tableur, comparer")
ang = 360 * Fr(21, 120)
V.cle(Q["c1"], [ang == 63, ang == 21, ang == R("17.5"), ang == 3])
V.ok(Fr(21, 120) == R("0.175") and Fr(360, 120) == 3 and 21 * 3 == 63 and "63^" in FIG["c1_corrige"]
     and "start angle=90,end angle=27" in FIG["c1_corrige"] and 90 - 27 == 63, "c1 : 0,175 ; 3° par personne ; secteur dessiné de 63°")
cl, pl = DN["plants"]
V.ok(cl == [10, 20, 30, 40, 50] and pl == [6, 14, 12, 8] and sum(pl) == 40, "c2 : histogramme dessiné, 40 plants")
V.ok(all(e % 2 == 0 and e <= 14 for e in pl) and FIG["c2_enonce"].count("otRule") == 7 and "{14}" in FIG["c2_enonce"],
     "c2 : quadrillage de 2 en 2 jusqu'à 14 ; chaque effectif tombe sur une ligne")
V.vf(Q["c2"], pl[2] + pl[3] == 20)
V.ok(pl[1] + pl[2] + pl[3] == 34, "c2 : en comptant la classe [20 ; 30[, on trouverait 34 (erreur signalée)")
tb = DN["tableur"]
V.ok(tb == [(2, 6), (5, 3), (9, 1)] and all(f"${a}$" in FIG["c3_enonce"] and f"${b}$" in FIG["c3_enonce"] for a, b in tb), "c3 : feuille dessinée")
sp_ = sum(a * b for a, b in tb)
so = sum(b for a, b in tb)
V.saisies(Q["c3"], Fr(sp_, so))
V.ok(sp_ == 36 and so == 10 and Fr(sp_, so) == R("3.6")
     and [R(r) for r in Q["c3"]["refusees"]] == [round(Fr(16, 3), 2), sp_, tb[0][0] * tb[0][1]],
     "c3 : 36 ÷ 10 = 3,6 ; refusées 5,33 (moyenne des valeurs), 36 (SOMMEPROD seul), 12 (premier produit)")
V.ok(round(float(moyenne([a for a, b in tb])), 2) == 5.33 and tb[0][0] * tb[0][1] == 12, "c3 : 16 ÷ 3 ≈ 5,33 et 2 × 6 = 12")
no, sa = DN["tirs"]
e5 = Q["c4"]["etapes"]
V.ok(no == [7, 8, 8, 9, 8] and sa == [4, 10, 9, 10, 7] and moyenne(no) == 8 == moyenne(sa) and etendue(no) == 2 and etendue(sa) == 6
     and "$8$ points pour Nora, $8$ points pour Sacha" in e5[0] and "9 - 7 = 2" in e5[2] and "10 - 4 = 6" in e5[2] and "Nora" in e5[4],
     "c4 : moyennes 8 et 8 → égalité → étendues 2 et 6 → Nora plus régulière")
V.ok(all(f"{{{v}}}" in FIG["c4_corrige"] or f" {v}}}" in FIG["c4_corrige"] for v in ("étendue $2$", "étendue $6$")), "c4 : figure, étendues 2 et 6")
mu = dict(DN["musee"])
sam, dim = mu["samedi"], mu["dimanche"]
V.ok((sam, dim) == (412, 436), "c5 : nombres de visiteurs dessinés")
h_s, h_d = sam - 400, dim - 400
V.cle(Q["c5"], [Fr(h_d, h_s) == 3, Fr(dim, sam) == 3, dim - sam == 24, round(100 * (dim - sam) / sam) == 6,
                abs(Fr(dim, sam) - 1) > Fr(1, 2)])
V.ok("{$12$}" not in FIG["c5_enonce"] and "{$36$}" not in FIG["c5_enonce"] and "Stealth[length=1.6mm]}-" not in FIG["c5_enonce"]
     and "{400}" in FIG["c5_enonce"] and "{440}" in FIG["c5_enonce"],
     "c5 : l'énoncé ne montre ni les hauteurs 12 et 36 ni le rapport")

V.titre("Épreuve : le saut en longueur")
ls, es = DN["sauts"]
V.ok([R(v) for v in ls] == [R("3.5"), R("3.8"), R("4.0"), R("4.3"), R("4.6")] and es == [2, 5, 7, 4, 2], "tableau du contexte = données des figures")
V.ok(all(t in EXO["contexte"] for t in (r"$3{,}5$ | $3{,}8$ | $4{,}0$ | $4{,}3$ | $4{,}6$", "$2$ | $5$ | $7$ | $4$ | $2$")), "contexte : tableau relu")
Ns = sum(es)
f38 = Fr(es[1], Ns)
V.cle(Q["x1"], [f38 == Fr(1, 4), f38 == R("0.05"), f38 == R("0.05"), f38 == Fr(5, 4)])
angles = [360 * Fr(e, Ns) for e in es]
V.vf(Q["x2"], angles[1] == 25)
V.ok(angles == [36, 90, 126, 72, 36] and sum(angles) == 360 and all(f"{a}^" in FIG["x2_corrige"] for a in (36, 90, 126, 72)),
     "x2 : angles 36°, 90°, 126°, 72°, 36° (total 360°), dessinés")
ms = moyenne(ls, es)
V.saisies(Q["x3"], ms)
V.ok(sum(R(v) * e for v, e in zip(ls, es)) == R("80.4") and ms == R("4.02")
     and [R(r) for r in Q["x3"]["refusees"]] == [moyenne(ls), R("80.4") / 5, R("80.4")],
     "x3 : 80,4 ÷ 20 = 4,02 ; refusées 4,04 (sans effectifs), 16,08 (÷ 5), 80,4 (la somme)")
cs = cumul(es)
ser = serie(ls, es)
e4 = Q["x4"]["etapes"]
V.ok(cs == [2, 7, 14, 18, 20] and ser[9] == ser[10] == 4 and mediane(ls, es) == 4 and cs[1] < 10 and 11 <= cs[2]
     and "N = 20" in e4[0] and "$10$ et $11$" in e4[1] and "$2$ ; $7$ ; $14$ ; $18$ ; $20$" in e4[2] and "$8$ à $14$" in e4[3] and "4{,}0" in e4[4],
     "x4 : N = 20 → rangs 10 et 11 → cumuls → rangs 8 à 14 = 4,0 m → médiane 4,0 m")
et = etendue(ls)
V.cle(Q["x5"], [et == R("1.1"), et == 5, et == R("4.6"), et == R("8.1")])
V.ok(max(es) - min(es) == 5 and R("3.5") + R("4.6") == R("8.1"), "x5 : leurres 5 (effectifs 7 − 2), 4,6 (le maximum), 8,1 (la somme)")
s2c = 10 * R("4.38")
m30 = (R("80.4") + s2c) / 30
V.cle(Q["x6"], [m30 == R("4.2"), s2c == R("43.8"), m30 == R("4.14"), abs(m30 - ms) < abs(m30 - R("4.38")), False])
V.ok((ms + R("4.38")) / 2 == R("4.2") and m30 - ms == R("0.12") and R("4.38") - m30 == R("0.24"), "x6 : moyenne des moyennes 4,2 ; écarts 0,12 et 0,24")
V.saisies(Q["x7"], moyenne(ls))
V.ok(moyenne(ls) == R("4.04") and sum(R(v) for v in ls) == R("20.2")
     and [R(r) for r in Q["x7"]["refusees"]] == [ms, mediane(ls), sum(R(v) for v in ls)],
     "x7 : 20,2 ÷ 5 = 4,04 ; refusées 4,02 (la vraie moyenne), 4 (la médiane des cinq longueurs), 20,2 (la somme)")
# x8 : un second club possible (médiane 4,4, étendue 0,5) dont le meilleur saut ne dépasse pas 4,6 m
club2 = [R(v) for v in ("4.1", "4.2", "4.3", "4.4", "4.4", "4.4", "4.5", "4.5", "4.6", "4.6")]
V.ok(len(club2) == 10 and mediane(club2) == R("4.4") and etendue(club2) == R("0.5") and max(club2) == R("4.6") and moyenne(club2) == R("4.4"),
     "x8 : exemple d'un second club (médiane 4,4, étendue 0,5) dont le meilleur saut vaut 4,6 m")
V.cle(Q["x8"], [R("0.5") < et, True, mediane(ls, es) <= 4 and sum(e for v, e in zip(ls, es) if R(v) <= 4) >= Ns / 2,
                max(club2) > R("4.6"), False])
V.ok(sum(e for v, e in zip(ls, es) if R(v) <= 4) == 14, "x8 : 14 sauteurs sur 20 du premier club ont sauté 4,0 m ou moins")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
