# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Théorème de Thalès (triangles emboîtés) » (4e, notion 286).

Tous les calculs refaits en fractions exactes : quatrièmes proportionnelles, côtés entiers reconstitués,
coefficients de réduction et d'agrandissement, ombres, plan à l'échelle ; égalités de rapports testées sur une
configuration numérique ; chaque choix relu ; configurations dessinées relues (points sur les côtés, droites
parallèles, rapports de l'énoncé) ; figures d'énoncé et du contexte sans vert ; données absentes du cours, des
exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen")  # notes, traits et teintes verts des corrigés

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_285.txt", "exercices.txt", "fiche_220.txt"))
DN = MF.DONNEES


def D(x):
    return Fr(str(x))


def q4(a, b, c):
    """Quatrième proportionnelle exacte : x tel que a / b = c / x, soit x = b × c / a."""
    return D(b) * D(c) / D(a)


def dec(x):
    """Écriture française d'un nombre décimal exact (« 0,75 »)."""
    x = Fr(x)
    assert (x * 10000).denominator == 1, x
    t = f"{float(x):.4f}".rstrip("0").rstrip(".")
    return t.replace(".", ",")


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[4], P[4], P[5]],
     "épreuve : parties I, II, III, III, IV, V, V, VI (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_285.txt").read_text(encoding="utf-8")
V.ok(len(P) == 6 and all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)),
     "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("a1", "a1")]
     and EXO.get("contexte_figure") == "x_contexte"
     and all(m not in FIG[n] for n in ("a1", "x_contexte") for m in ("otGreen", "geoReponse")),
     "figures d'énoncé (a1, contexte) sans vert")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 5, "les cinq questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")

V.titre("Données")
for mot in ("voile", "voilier", "bôme", "latte", "lampadaire", "perche", "mât", "lac", "SBC", "SMN", "EKL", "EFG", "PQR",
            "XYZ", "DEF", "JKL", "CDE", "HKM", "RUV", "0{,}75", "6{,}4", "2{,}8", "2{,}6", "10{,}5", "5{,}4", "3{,}84",
            "1{,}2", r"\frac{6}{8}", r"\frac{2}{8}", r"\frac{20}{50}", r"\frac{2}{7}", r"\frac{1{,}6}{12}"):
    absent = re.search(r"(?<![A-Za-zÀ-ÿ0-9{,])" + re.escape(mot) + r"(?![A-Za-zÀ-ÿ0-9])", SOURCES.replace(r"\dfrac", r"\frac")) is None
    V.ok(absent, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la grand-voile")
V.ok(DN["voile"]["SB"] == 8 and DN["voile"]["BC"] == 3, "contexte : SB = 8 m, BC = 3 m")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
mn = q4(8, 3, 2)          # SM/SB = MN/BC
V.ok(mn == Fr(3, 4) and abs(DN["x3"]["MN"] - float(mn)) < 1e-12, "x3 : MN = 3 × 2 / 8 = 0,75 m")
V.saisies(Q["x3"], mn)
V.ok(q4(2, 3, 8) == 12 and q4(6, 3, 2) == 1 and q4(8, 3, 6) == Fr(9, 4), "x3 : leurres 12 (inversé), 1 (morceau MB), 2,25 (SB − SM)")
sk = 8 - D("1.6")
kl = q4(8, 3, sk)
V.ok(sk == D("6.4") and kl == D("2.4") and abs(DN["x4"]["KL"] - float(kl)) < 1e-12, "x4 : SK = 6,4 m, KL = 3 × 6,4 / 8 = 2,4 m")
V.saisies(Q["x4"], kl)
V.ok(q4(8, 3, D("1.6")) == D("0.6") and q4(sk, 3, 8) == D("3.75"), "x4 : leurres 0,6 (morceau KB) et 3,75 (inversé)")
k = Fr(2, 8)
V.cle(Q["x5"], [ch == f"${dec(k).replace(',', '{,}')}$" for ch in Q["x5"]["choix"]])
se = D(8) * D("1.5") / 3
V.ok(se == 4 and DN["x6"]["SE"] == 4, "x6 : SE = 8 × 1,5 / 3 = 4 m")
V.ok(Q["x6"]["etapes"][0].startswith(r"$(EF)$ et $(BC)$ sont perpendiculaires") and "4" in Q["x6"]["etapes"][-1],
     "x6 : le parallélisme d'abord, le calcul et la conclusion en dernier")
V.cle(Q["x7"], [Fr(300, 50) == 6, True, False, False, True])  # périmètre × 6/8 ; angles conservés ; latte plus longue en bas ; MN ⊥ SB
V.ok(Fr(6, 8) == D("0.75") and DN["x7"]["plan_cm"] == 6, "x7 : coefficient 6/8 = 0,75 ; plan 300 cm / 50 = 6 cm")
V.ok(all(q4(8, 3, a) < q4(8, 3, b) for a, b in ((2, 4), (4, 6), (6, D("6.4")))), "x7 : plus la latte est basse (SM grand), plus elle est longue")
V.ok(Q["x8"]["droite"] == ["un morceau au lieu du côté entier", r"$[KL]$ associé au mauvais côté",
                           "petit et grand triangles mélangés", "parallélisme non justifié"], "x8 : chaque rédaction avec son erreur")

# ====================================================================== égalités de rapports (configuration numérique)
V.titre("Quiz 1 : configuration et théorème")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)
# configuration XYZ : XU/XY = 2/5 ; longueurs XY = 10, XZ = 12, YZ = 9
L = {"XY": D(10), "XZ": D(12), "YZ": D(9)}
r_ = Fr(2, 5)
L.update(XU=L["XY"] * r_, XV=L["XZ"] * r_, UV=L["YZ"] * r_)


def rapport(t):
    a, b = re.findall(r"\\dfrac\{(\w+)\}\{(\w+)\}", t)[0], re.findall(r"\\dfrac\{(\w+)\}\{(\w+)\}", t)[1]
    return L[a[0]] / L[a[1]] == L[b[0]] / L[b[1]]


V.cle(Q["a4"], [rapport(ch) for ch in Q["a4"]["choix"]])
# a3 : PQR, PT/PQ = 3/8 ; PQ = 8, PR = 10, QR = 7
L.update(PQ=D(8), PR=D(10), QR=D(7))
L.update(PT=L["PQ"] * Fr(3, 8), PW=L["PR"] * Fr(3, 8), TW=L["QR"] * Fr(3, 8))
for g, d in zip(Q["a3"]["gauche"], Q["a3"]["droite"]):
    num, den = re.findall(r"\\dfrac\{(\w+)\}\{(\w+)\}", g)[0]
    autre = re.findall(r"\\dfrac\{(\w+)\}\{\\dots\}", g)[0]
    lon = d.strip("$")
    V.ok(L[num] / L[den] == L[autre] / L[lon]
         and sum(1 for x in ("PQ", "PR", "QR", "PT", "PW", "TW") if L[num] / L[den] == L[autre] / L[x]) == 1,
         f"a3 : {num}/{den} = {autre}/{lon}, seule longueur possible")
V.cle(Q["a5"], [True, False, True, False, False])
V.ok("EK = EL" in Q["a5"]["choix"][1].replace("$", ""), "a5 : EK = EL sans EF = EG ne donne pas le parallélisme")

V.titre("Quiz 2 : calculer, agrandir, réduire")
dh = q4(8, 6, 12)
V.ok(dh == 9 and DN["b1"]["DH"] == 9, "b1 : DH = 12 × 6 / 8 = 9 cm")
V.cle(Q["b1"], [ch == f"${dec(dh)}$ cm" for ch in Q["b1"]["choix"]])
V.ok(q4(6, 12, 8) == 16, "b1 : leurre 16 (rapport inversé)")
pq = q4(2 + 3, 7, 2)
V.ok(pq == D("2.8") and abs(DN["b2"]["PQ"] - 2.8) < 1e-12, "b2 : JK = 5, PQ = 7 × 2 / 5 = 2,8 cm")
V.vf(Q["b2"], pq == D("2.8"))
cd = D(6) * (4 + 6) / 4
V.ok(cd == 15 and DN["b3"]["CD"] == 15, "b3 : CE = 10, CD = 6 × 10 / 4 = 15 cm")
V.saisies(Q["b3"], cd)
V.ok(D(6) * 6 / 4 == 9 and D(6) * 4 / 10 == D("2.4"), "b3 : leurres 9 (morceau GE) et 2,4 (inversé)")
V.cle(Q["b4"], [ch == f"${dec(D(9) * D('0.6')).replace(',', '{,}')}$ cm" for ch in Q["b4"]["choix"]])
V.ok(D(9) / D("0.6") == 15, "b4 : leurre 15 = 9 ÷ 0,6")
V.cle(Q["b5"], [True, False, False, 1 / D("0.4") == D("2.5"), D(4) / D(10) == D("2.5")])

V.titre("Quiz 3 : vie courante, rédaction")
h1 = q4(D("1.6"), 12, 2)
V.ok(h1 == 15 and DN["c1"]["h"] == 15, "c1 : h = 12 × 2 / 1,6 = 15 m")
V.ok(Q["c1"]["choix"][0] == r"$\dfrac{1{,}6}{12} = \dfrac{2}{h}$" and D("1.6") / 12 == 2 / h1, "c1 : la bonne égalité donne 15 m")
for ch, juste in zip(Q["c1"]["choix"][1:], (D("1.6") / 2 == h1 / 12, 12 / D("1.6") == 2 / h1, Fr(2, 12) == D("1.6") / h1)):
    V.ok(not juste, f"c1 : « {ch} » est fausse avec h = 15")
V.cle(Q["c1"], [True, False, False, False])
h2 = q4(D("1.2"), D("4.8"), D("1.5"))
V.ok(h2 == 6 and DN["c2"]["h"] == 6 and q4(D("1.5"), D("4.8"), D("1.2")) == D("3.84"), "c2 : h = 6 m ; 3,84 m vient du rapport inversé")
V.vf(Q["c2"], h2 == D("3.84"))
lac = q4(20, 20 + 30, 18)
V.ok(lac == 45 and DN["c3"]["PQ"] == 45, "c3 : OP = 50, PQ = 50 × 18 / 20 = 45 m")
V.saisies(Q["c3"], lac)
V.ok(q4(20, 30, 18) == 27 and q4(50, 18, 20) == D("7.2"), "c3 : leurres 27 (morceau DP) et 7,2 (inversé)")
eg = q4(4, D("6.5"), 10)
V.ok(D("6.5") * 4 / 10 == D("2.6") and DN["c4"]["EG"] == 2.6, "c4 : EG = 6,5 × 4 / 10 = 2,6 cm")
V.ok(Q["c4"]["etapes"][0].startswith("Dans le triangle") and Q["c4"]["etapes"][1].startswith("D'après")
     and Q["c4"]["etapes"][-1].startswith(r"$EG = "), "c4 : données, théorème, remplacement, calcul")
ef = D("10.5") * 2 / 7
V.ok(ef == 3 and DN["c5"]["EF"] == 3, "c5 : EF = 10,5 × 2 / 7 = 3")
V.cle(Q["c5"], [True, False, ef == 3, ef < D("10.5"), False])

V.titre("Configurations dessinées")
for nom in ("a1", "a1_corrige", "a3_corrige", "a4_corrige", "b1_corrige", "b2_corrige", "b3_corrige", "b4_corrige",
            "c3_corrige", "c4_corrige", "c5_corrige"):
    A, B, C, M, N, info = MF.CONTROLES[nom]
    r = info["r"]
    sur_ab = abs(math.dist(A, M) + math.dist(M, B) - math.dist(A, B)) < 1e-9
    sur_ac = abs(math.dist(A, N) + math.dist(N, C) - math.dist(A, C)) < 1e-9
    par = abs((N[0] - M[0]) * (C[1] - B[1]) - (N[1] - M[1]) * (C[0] - B[0])) < 1e-9
    V.ok(sur_ab and sur_ac and par and abs(math.dist(A, M) / math.dist(A, B) - r) < 1e-9, f"{nom} : points sur les côtés, (MN) // (BC), rapport {r:.3f}")
rapports = {"b1_corrige": 6 / 8, "b2_corrige": 2 / 5, "b3_corrige": 4 / 10, "b4_corrige": .6, "c3_corrige": 20 / 50,
            "c4_corrige": 4 / 10, "c5_corrige": 2 / 7}
V.ok(all(abs(MF.CONTROLES[n][5]["r"] - v) < 1e-12 for n, v in rapports.items()), "rapports dessinés = rapports des énoncés")
for nom, (sm, attendu) in {"x3": (2, Fr(3, 4)), "x4": (6.4, D("2.4")), "x6": (4, D("1.5")), "x7": (6, D("2.25"))}.items():
    M_, N_ = MF.latte(sm)
    V.ok(abs((N_[0] - M_[0]) / MF.UV - float(attendu)) < 1e-9 and abs(M_[1] - (8 - sm) * MF.UV) < 1e-12,
         f"{nom} : latte dessinée à {sm} m du sommet, longue de {float(attendu)} m (échelle)")
for n, t in (("x3_corrige", "0{,}75"), ("x4_corrige", "2{,}4"), ("x5_corrige", "0{,}25"), ("x6_corrige", "4 m"),
             ("x7_corrige", "0{,}75"), ("b1_corrige", "9 cm"), ("b2_corrige", "2,8 cm"), ("b3_corrige", "15 cm"),
             ("b4_corrige", "5,4 cm"), ("c1_corrige", "15"), ("c2_corrige", "6"), ("c3_corrige", "45 m"),
             ("c4_corrige", "2{,}6"), ("c5_corrige", "3 cm")):
    V.ok(t in FIG[n], f"{n} : « {t} » dessiné")

V.fin()
