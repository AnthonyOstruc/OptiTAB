# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire et comparer des triangles » (4e, notion 282).

Tous les calculs refaits : inégalité triangulaire sur chaque triplet, angles des triangles particuliers, angles
recalculés à partir des coordonnées réelles des figures (loi des cosinus), hauteurs perpendiculaires et aires,
centre du cercle circonscrit (dedans ou dehors), correspondances de sommets et de côtés, coefficients des triangles
semblables ; chaque choix relu et comparé ; nombres dessinés relus ; figure du contexte sans vert ; données absentes
du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("noteV",)  # notes vertes des corrigés

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_277.txt", "exercices.txt", "fiche_197.txt"))
DN = MF.DONNEES


def d(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def angle(o, p, q):
    """Mesure en degrés de l'angle (o ; p, q)."""
    u, v = (p[0] - o[0], p[1] - o[1]), (q[0] - o[0], q[1] - o[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))


def proche(a, b, tol=1e-6):
    return abs(a - b) < tol


def existe(a, b, c):
    m = max(a, b, c)
    return m < a + b + c - m


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:7]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[1], P[2], P[3], P[4], P[5], P[6]],
     "épreuve : parties I, II, II, III, IV, V, VI, VII (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_277.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI", "VII"), P)) and len(P) == 7,
     "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(EXO.get("contexte_figure") == "x_contexte" and all(m not in FIG["x_contexte"] for m in ("otGreen", "rep", "compas", "constr")),
     "figure du contexte sans vert ni construction")
V.ok(not any(q.get("figure") for q in V.QUESTIONS), "aucune figure d'énoncé (seulement le contexte)")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")

V.titre("Données")
for mot in ("jardin", "JKL", "PQR", "massif", "affiche", "géomètre", "XYZ", "EFH", "STU", "LMN", "GHI", "MNP", "UVW",
            "$36", "$28", "$34", "$53", "$74", "$73", "$48", "$62", "22{,}5", "1{,}25", "12{,}5", "$5$ cm, $7$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le jardin partagé")
T = DN["jkl"]
J, K, L, M = T["J"], T["K"], T["L"], T["M"]
V.ok(proche(d(J, K), 10) and proche(d(J, L), 10) and proche(d(K, L), 12), "figures : JK = JL = 10 m, KL = 12 m")
V.ok(existe(10, 10, 12) and 12 < 10 + 10, "x1 : 12 < 10 + 10 = 20, le triangle existe")
V.cle(Q["x1"], [existe(10, 10, 12), False, False, False])  # « 10 < 10 + 12 » ne teste pas la plus grande longueur
angK, angL, angJ = angle(K, L, J), angle(L, J, K), angle(J, K, L)
V.vf(Q["x2"], proche(angK, angL))
V.ok(round(angK) == 53 and proche(angK + angL + angJ, 180) and round(angJ) == 74 and 180 - 2 * 53 == 74,
     f"x3 : angles à la base {angK:.2f}° ≈ 53°, sommet {angJ:.2f}° ≈ 74° = 180 − 2 × 53")
V.saisies(Q["x3"], 74)
pl = DN["plan"]
V.ok(Fr(12, 2) == 6 and Fr(10, 2) == 5 and proche(d(pl["K"], pl["L"]), 6) and proche(d(pl["K"], pl["J"]), 5)
     and proche(d(pl["L"], pl["J"]), 5), "x4 : plan à l'échelle 1 cm pour 2 m : 6 cm, 5 cm, 5 cm (construction relue)")
V.ok(Q["x4"]["etapes"][0].startswith(r"Tracer le segment $[KL]$ de $6$ cm") and "intersection" in Q["x4"]["etapes"][-1],
     "x4 : la base d'abord, l'intersection des arcs en dernier")
V.ok(M == ((K[0] + L[0]) / 2, (K[1] + L[1]) / 2) and proche(d(J, M), 8) and proche((J[0] - M[0]) * (L[0] - K[0]) + (J[1] - M[1]) * (L[1] - K[1]), 0),
     "x5 : M milieu de [KL], JM = 8 m, (JM) ⊥ (KL)")
V.ok(Fr(12 * 8, 2) == 48 and proche(math.sqrt(16 * 6 * 6 * 4), 48), "x5 : aire 12 × 8 ÷ 2 = 48 m² (Héron : √(16 × 6 × 6 × 4) = 48)")
V.saisies(Q["x5"], 48)
pq = DN["pqr"]
Pp, Qp, Rp = pq["P"], pq["Q"], pq["R"]
V.ok(proche(d(Pp, Qp), 12) and proche(d(Qp, Rp), 10) and proche(d(Pp, Rp), 10), "x6 : figure PQ = 12, QR = PR = 10")
egaux = sorted([12, 10, 10]) == sorted([d(J, K), d(J, L), d(K, L)])
sommet_R = proche(d(Rp, Pp), d(Rp, Qp))  # R entre les deux côtés de 10 m, comme J
V.cle(Q["x6"], [egaux, not sommet_R, False, egaux, proche(angle(Rp, Pp, Qp), angJ) and round(angle(Rp, Pp, Qp)) == 74])
af = DN["affiche"]
k = Fr(15, 12)
V.ok(k == Fr(5, 4) and 10 * k == Fr(25, 2) and proche(d(af["K'"], af["L'"]), 15) and proche(d(af["K'"], af["J'"]), 12.5)
     and proche(angle(af["J'"], af["K'"], af["L'"]), angJ), "x7 : coefficient 15/12 = 1,25 ; J'K' = 12,5 ; figure semblable (mêmes angles)")
V.saisies(Q["x7"], Fr(25, 2))
V.ok(proche(J[0], M[0]), "x8 : J est bien sur la médiatrice de [KL] (même abscisse que le milieu M)")
V.cle(Q["x8"], [True, False, False, False])  # seule la réciproque relie JK = JL à la médiatrice

# ====================================================================== quiz 1
V.titre("Quiz 1 : existence et angles")
trip = DN["triplets"]
V.ok(trip == [(5, 7, 10), (3, 5, 9), (2, 4, 6), (4, 6, 11)], "a1 : triplets dessinés = triplets proposés")
V.cle(Q["a1"], [existe(*t) for t in trip])
V.ok(max(trip[2]) == sum(trip[2]) - max(trip[2]), "a1 : 2, 4, 6 donne un triangle aplati")
V.vf(Q["a2"], any(a > 90 and b > 90 and a + b < 180 for a in range(91, 180) for b in range(91, 180)))
V.ok(Fr(180 - 36, 2) == 72 and 90 - 28 == 62 and 180 // 3 == 60 and Fr(90, 2) == 45, "a3 : 72°, 62°, 60°, 45°")
V.ok(Q["a3"]["droite"] == [r"$72°$", r"$62°$", r"$60°$", r"$45°$"], "a3 : paires dans l'ordre des calculs")
xyz = DN["xyz"]
aX = angle(xyz["X"], xyz["Y"], xyz["Z"])
V.ok(proche(angle(xyz["Y"], xyz["X"], xyz["Z"]), 34) and proche(aX, 73), "a4 : figure XYZ : 34° au sommet Y, 73° en X")
V.saisies(Q["a4"], Fr(180 - 34, 2))
V.cle(Q["a5"], [90 + 60 + 40 == 180, 6 + 8 == 14, 180 - 2 * 50 > 0, existe(3, 4, 9), 180 - 90 == 90])

# ====================================================================== quiz 2
V.titre("Quiz 2 : constructions, médiatrices et hauteurs")
b1 = DN["b1"]
V.ok(proche(d(b1["A"], b1["B"]), 5.5) and proche(d(b1["A"], b1["C"]), 4.5) and proche(d(b1["B"], b1["C"]), 3), "b1 : construction 5,5 ; 4,5 ; 3 cm relue")
V.cle(Q["b1"], [True, False, False, False])  # trois côtés : règle graduée + compas
b2 = DN["b2"]
A, B, C, O = b2["A"], b2["B"], b2["C"], b2["O"]


def dedans(p, a, b, c):
    def s(u, v, w):
        return (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])
    s1, s2, s3 = s(a, b, p), s(b, c, p), s(c, a, p)
    return (s1 > 0 and s2 > 0 and s3 > 0) or (s1 < 0 and s2 < 0 and s3 < 0)


V.ok(proche(d(O, A), d(O, B)) and proche(d(O, A), d(O, C)) and angle(C, A, B) > 90 and not dedans(O, A, B, C),
     f"b2 : triangle obtus en C ({angle(C, A, B):.1f}°), O équidistant des sommets et hors du triangle")
V.vf(Q["b2"], False)
lmn = DN["lmn"]
Lb, Mb, Nb, Hb = lmn["L"], lmn["M"], lmn["N"], lmn["H"]
V.ok(proche(d(Lb, Mb), 9) and proche(d(Nb, Hb), 6) and angle(Mb, Lb, Nb) > 90 and Hb[0] > Mb[0] and Hb[1] == Lb[1] == Mb[1]
     and proche((Nb[0] - Hb[0]) * (Mb[0] - Lb[0]) + (Nb[1] - Hb[1]) * (Mb[1] - Lb[1]), 0),
     "b3 : LM = 9, angle obtus en M, hauteur NH = 6 perpendiculaire, pied H sur le prolongement")
V.ok(Fr(9 * 6, 2) == 27, "b3 : aire 9 × 6 ÷ 2 = 27 cm²")
V.saisies(Q["b3"], 27)
u = DN["uvw"]
V.ok(proche(d(u["U"], u["V"]), 7) and proche(angle(u["U"], u["V"], u["W"]), 48) and proche(angle(u["V"], u["U"], u["W"]), 62)
     and proche(angle(u["W"], u["U"], u["V"]), 70) and 48 + 62 < 180, "b4 : UV = 7, 48° en U, 62° en V, 70° en W (construction relue)")
V.ok(Q["b4"]["etapes"][0].startswith("Vérifier") and Q["b4"]["etapes"][-1].startswith("Placer $W$"), "b4 : vérifier d'abord, placer W en dernier")
b5 = DN["b5"]
A, B, C, H, I = b5["A"], b5["B"], b5["C"], b5["H"], b5["I"]
V.ok(proche((A[0] - H[0]) * (C[0] - B[0]) + (A[1] - H[1]) * (C[1] - B[1]), 0) and I == ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
     and d(H, I) > .5 and not proche(d(A, B), d(A, C)), "b5 : (AH) ⊥ (BC), I milieu de [BC], H ≠ I car AB ≠ AC")
V.cle(Q["b5"], [True, False, True, False, True])

# ====================================================================== quiz 3
V.titre("Quiz 3 : triangles égaux, semblables et démonstration")
c1 = DN["c1"]
(Ec, Fc, Hc), (Sc, Tc, Uc) = c1["EFH"], c1["STU"]
V.ok(proche(d(Ec, Fc), d(Sc, Tc)) and proche(d(Fc, Hc), d(Tc, Uc)) and proche(d(Ec, Hc), d(Sc, Uc)), "c1 : figure EFH et STU égaux (E→S, F→T, H→U)")
corr = dict(zip("EFH", "STU"))


def egalite_sure(ch):
    g, dr = re.findall(r"\$([A-Z]{2}) = ([A-Z]{2})\$", ch)[0]
    return {corr[g[0]], corr[g[1]]} == set(dr)


V.cle(Q["c1"], [egalite_sure(ch) for ch in Q["c1"]["choix"]])
c2 = DN["c2"]
r = [d(c2["E"], c2["F"]) / d(c2["B"], c2["C"]), d(c2["D"], c2["E"]) / d(c2["A"], c2["B"]), d(c2["D"], c2["F"]) / d(c2["A"], c2["C"])]
V.ok(all(proche(x, 2) for x in r) and proche(angle(c2["A"], c2["B"], c2["C"]), angle(c2["D"], c2["E"], c2["F"])),
     "c2 : figure : mêmes angles, côtés × 2 (4/2 = 5/2,5 = 7/3,5 = 2)")
V.vf(Q["c2"], True)
V.ok(Q["c3"]["droite"] == [r"égaux : les trois côtés", r"égaux : deux côtés et l'angle compris",
                            r"égaux : un côté et les deux angles adjacents", r"semblables, pas forcément égaux"],
     "c3 : 3 côtés ; 2 côtés et l'angle compris (HGI entre GH et GI) ; 1 côté et ses angles adjacents ; 3 angles")
V.ok(r"\widehat{HGI}" in Q["c3"]["gauche"][1] and "GH" in Q["c3"]["gauche"][1] and "GI" in Q["c3"]["gauche"][1]
     and "HI" in Q["c3"]["gauche"][2] and r"\widehat{GHI}" in Q["c3"]["gauche"][2] and r"\widehat{GIH}" in Q["c3"]["gauche"][2],
     "c3 : l'angle compris est en G ; les angles adjacents à [HI] sont en H et en I")
kc = Fr(45, 2) / 9
V.ok(kc == Fr(5, 2) and 6 * kc == 15 and 8 * kc == 20, "c4 : coefficient 22,5 / 9 = 2,5 ; 6 → 15 ; 8 → 20")
V.saisies(Q["c4"], 8 * kc)
V.cle(Q["c5"], [True, True, False, True, False])

V.titre("Nombres dessinés")
V.ok(all(t in FIG["x_contexte"] for t in ("10 m", "12 m")), "contexte : 10 m, 10 m et 12 m")
V.ok(r"$74^{\circ}$" in FIG["x3_corrige"] and r"$53^{\circ}$" in FIG["x3_corrige"], "x3 : 53° et 74° dessinés")
V.ok("48" in FIG["x5_corrige"] and "8 m" in FIG["x5_corrige"], "x5 : 8 m et 48 m² dessinés")
V.ok("12,5 cm" in FIG["x7_corrige"] and "1{,}25" in FIG["x7_corrige"], "x7 : 12,5 cm et 1,25 dessinés")
V.ok(r"$73^{\circ}$" in FIG["a4_corrige"] and r"$34^{\circ}$" in FIG["a4_corrige"], "a4 : 34° et 73° dessinés")
V.ok("27" in FIG["b3_corrige"] and "6 cm" in FIG["b3_corrige"] and "9 cm" in FIG["b3_corrige"], "b3 : 9 cm, 6 cm et 27 cm² dessinés")
V.ok(r"$70^{\circ}$" in FIG["b4_corrige"] and "7 cm" in FIG["b4_corrige"], "b4 : 7 cm et 70° dessinés")
V.ok("$20$" in FIG["c4_corrige"] and "2{,}5" in FIG["c4_corrige"], "c4 : 20 et 2,5 dessinés")

V.fin()
