# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les angles (5e) ».

    python -X utf8 contenu/exercices-corriges/angles-5e/verifier.py

1. Remesure chaque angle sur les coordonnées des schémas (figures/figures.py) :
   les figures sont exactes, et chaque mesure écrite dans l'énoncé, le corrigé
   et les schémas est celle que l'on mesure sur la figure.
2. Classe chaque paire d'angles par sa POSITION (sommet, côté de la sécante,
   entre les droites ou non) : alternes-internes, correspondants et opposés
   par le sommet sont recalculés, pas recopiés.
3. Recalcule chaque égalité numérique de la page (« 180° − (47° + 68°) = … »),
   avec la valeur mesurée de chaque angle nommé \\widehat{…}.
4. Compare l'outil « Calculer les angles d'un triangle »
   (scripts/ressources/outils/angles-triangle.js, exécuté par Node) à un
   calcul indépendant sur des milliers de saisies, et remesure les angles du
   triangle qu'il dessine.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, aucun « brevet » en 5e).
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from math import acos, atan2, cos, degrees, hypot, radians, sin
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


def proche(a, b, tol=1e-6):
    return abs(a - b) < tol


def angle(S, P, Q):
    """Mesure (en degrés, entre 0 et 180) de l'angle de sommet S formé par [SP) et [SQ)."""
    u = (P[0] - S[0], P[1] - S[1])
    v = (Q[0] - S[0], Q[1] - S[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v))
    return degrees(acos(max(-1.0, min(1.0, c))))


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def vec(p, q):
    return (q[0] - p[0], q[1] - p[1])


def aligne(p, q, r):
    return abs(cross(vec(p, q), vec(p, r))) < 1e-9


def bissectrice(S, P, Q):
    u, v = vec(S, P), vec(S, Q)
    u = (u[0] / hypot(*u), u[1] / hypot(*u))
    v = (v[0] / hypot(*v), v[1] / hypot(*v))
    return (u[0] + v[0], u[1] + v[1])


def position(Q, nom, sec):
    """Position de l'angle \\widehat{nom} : (sommet, côté de la sécante, interne ?).
    sec = (E, F) : les deux points d'intersection ; la droite de E contient
    l'autre droite… on décide « interne » si la bissectrice pointe vers l'autre
    point d'intersection, par rapport à la droite qui porte le sommet."""
    p, s, q = nom
    S = Q[s]
    b = bissectrice(S, Q[p], Q[q])
    E, F = sec
    d = vec(Q[E], Q[F])
    cote = 1 if cross(d, b) > 0 else -1
    autre = F if s == E else E
    # la droite qui porte le sommet : celle des deux côtés qui n'est pas sur la sécante
    porteur = p if not aligne(Q[E], Q[F], Q[p]) else q
    dl = vec(S, Q[porteur])
    interne = (cross(dl, b) > 0) == (cross(dl, vec(S, Q[autre])) > 0)
    return s, cote, interne


def alternes_internes(Q, n1, n2, sec):
    s1, c1, i1 = position(Q, n1, sec)
    s2, c2, i2 = position(Q, n2, sec)
    return s1 != s2 and c1 != c2 and i1 and i2


def correspondants(Q, n1, n2, sec):
    """Même côté de la sécante, sommets différents, et même position par rapport à
    sa droite : l'un interne, l'autre externe (un « F »)."""
    s1, c1, i1 = position(Q, n1, sec)
    s2, c2, i2 = position(Q, n2, sec)
    return s1 != s2 and c1 == c2 and i1 != i2


def opposes(Q, n1, n2):
    """Même sommet et côtés deux à deux opposés (dans le prolongement, de sens contraire)."""
    if n1[1] != n2[1]:
        return False
    S = Q[n1[1]]

    def contraire(P, R):
        u, v = vec(S, Q[P]), vec(S, Q[R])
        return abs(cross(u, v)) < 1e-9 and u[0] * v[0] + u[1] * v[1] < 0
    return (contraire(n1[0], n2[0]) and contraire(n1[2], n2[2])) or (contraire(n1[0], n2[2]) and contraire(n1[2], n2[0]))


def mesure(Q, nom):
    return angle(Q[nom[1]], Q[nom[0]], Q[nom[2]])


def cle(nom):
    return nom if len(nom) == 1 else nom[1] + "".join(sorted(nom[0] + nom[2]))


# ---------------------------------------------------------------- Exercice 1
O = (0.0, 0.0)
Q1 = {"O": O, **{k: FIG.add(O, a, 2.0) for k, a in FIG.EX1.items()}}
M1 = {n: mesure(Q1, n) for n in ("xOy", "yOz", "xOz", "zOt")}
ok(aligne(Q1["x"], O, Q1["t"]) and proche(angle(O, Q1["x"], Q1["t"]), 180), "Ex1 : x, O, t alignés")
M1.update({"yOt": 180 - M1["xOy"], "xOt": 180.0})
ok(proche(angle(O, Q1["y"], Q1["t"]), M1["yOt"]), "Ex1 : yOt mesuré")
attendu1 = {"xOy": 35, "yOz": 55, "xOz": 90, "zOt": 90, "yOt": 145}
for k, v in attendu1.items():
    ok(proche(M1[k], v), f"Ex1 : {k} mesure {M1[k]:.4f} au lieu de {v}")
ok(cross(vec(O, Q1["x"]), vec(O, Q1["y"])) > 0 and cross(vec(O, Q1["y"]), vec(O, Q1["z"])) > 0,
   "Ex1 : [Ox) et [Oz) de part et d'autre de [Oy) (adjacents)")
ok(cross(vec(O, Q1["x"]), vec(O, Q1["y"])) > 0 and cross(vec(O, Q1["x"]), vec(O, Q1["z"])) > 0,
   "Ex1 : [Oy) et [Oz) du même côté de [Ox) (non adjacents)")
ok(90 - 72 == 18 and 180 - 72 == 108 and 180 - 110 == 70, "Ex1 Q5")

# ---------------------------------------------------------------- Exercice 2
Q2 = {"O": O, **{k: FIG.add(O, a, 2.0) for k, a in FIG.EX2.items()}}
M2 = {n: mesure(Q2, n) for n in ("AOC", "BOD", "AOD", "BOC")}
M2["COD"] = 180.0
ok(aligne(Q2["A"], O, Q2["B"]) and aligne(Q2["C"], O, Q2["D"]), "Ex2 : droites (AB) et (CD) passant par O")
for k, v in {"AOC": 47, "BOD": 47, "AOD": 133, "BOC": 133}.items():
    ok(proche(M2[k], v), f"Ex2 : {k} mesure {M2[k]:.4f} au lieu de {v}")
ok(opposes(Q2, "AOC", "BOD") and opposes(Q2, "AOD", "BOC") and not opposes(Q2, "AOC", "BOC"), "Ex2 : angles opposés")

# ---------------------------------------------------------------- Exercice 3 (positions)
Q3 = FIG.ex3_points()
S3 = ("E", "F")
ok(FIG.EX3_D1 != FIG.EX3_D2, "Ex3 : (d1) et (d2) ne doivent pas être parallèles")
ok(aligne(Q3["A"], Q3["E"], Q3["B"]) and aligne(Q3["C"], Q3["F"], Q3["D"]) and aligne(Q3["G"], Q3["E"], Q3["F"])
   and aligne(Q3["E"], Q3["F"], Q3["H"]), "Ex3 : alignements")
ok(alternes_internes(Q3, "AEF", "EFD", S3), "Ex3 Q1 : AEF et EFD alternes-internes")
ok(alternes_internes(Q3, "BEF", "EFC", S3), "Ex3 Q2 : BEF et EFC alternes-internes")
ok(correspondants(Q3, "GEB", "EFD", S3), "Ex3 Q3 : GEB et EFD correspondants")
ok(correspondants(Q3, "AEG", "CFE", S3), "Ex3 Q3 : AEG et CFE correspondants")
ok(not correspondants(Q3, "GEB", "DFH", S3) and position(Q3, "GEB", S3)[1] == position(Q3, "DFH", S3)[1],
   "Ex3 Q3 : DFH du même côté que GEB mais pas correspondant")
ok(opposes(Q3, "GEB", "AEF") and not correspondants(Q3, "GEB", "AEF", S3), "Ex3 Q4 : GEB et AEF opposés")
ok(not alternes_internes(Q3, "GEB", "EFC", S3), "Ex3 : GEB est externe")
ok(abs(mesure(Q3, "GEB") - mesure(Q3, "EFD")) > 5, "Ex3 Q5 : GEB et EFD visiblement différents")
for a, b in (("AEF", "EFD"), ("BEF", "EFC"), ("GEB", "EFD"), ("AEG", "CFE")):
    ok(a in FIG.ex3("z") + FIG.ex3("f") and b in FIG.ex3("z") + FIG.ex3("f"), f"Ex3 schémas : légende {a}, {b}")

# ---------------------------------------------------------------- Exercice 4
Q4 = FIG.ex4_points()
M4 = {n: mesure(Q4, n) for n in ("GEB", "EFD", "AEF", "BEF", "CFE")}
for k, v in {"GEB": 63, "EFD": 63, "AEF": 63, "BEF": 117, "CFE": 117}.items():
    ok(proche(M4[k], v), f"Ex4 : {k} mesure {M4[k]:.4f} au lieu de {v}")
ok(correspondants(Q4, "GEB", "EFD", S3), "Ex4 Q1 : correspondants")
ok(opposes(Q4, "AEF", "GEB"), "Ex4 Q2 : opposés par le sommet")
ok(alternes_internes(Q4, "AEF", "EFD", S3), "Ex4 Q2 : vérification alternes-internes")
ok(alternes_internes(Q4, "BEF", "CFE", S3), "Ex4 Q4 : alternes-internes")
ok(not correspondants(Q4, "CFE", "GEB", S3) and not alternes_internes(Q4, "CFE", "GEB", S3), "Ex4 Q4 : erreur fréquente")
ok(proche(cross(vec(Q4["A"], Q4["B"]), vec(Q4["C"], Q4["D"])), 0), "Ex4 : (d1) // (d2)")
f4 = FIG.ex4(True)
ok(f4.count("$63^{\\circ}$") == 3 and f4.count("$117^{\\circ}$") == 2, "Ex4 schéma corrigé : étiquettes")

# ---------------------------------------------------------------- Exercice 5
for k, (haut_attendu, bas_attendu, paralleles) in {1: (64, 64, True), 2: (81, 79, False), 3: (115, 65, True)}.items():
    s = FIG.SITUATIONS[k]
    H, B = FIG.situation_points(k)
    nh, nb = s["noms"]
    Q = {nh: H, nb: B,
         "g1": FIG.add(H, s["haut"] + 180, 1), "d1": FIG.add(H, s["haut"], 1),
         "g2": FIG.add(B, s["bas"] + 180, 1), "d2": FIG.add(B, s["bas"], 1),
         "h": FIG.add(H, s["phi"], 1), "b": FIG.add(B, s["phi"] + 180, 1)}
    sec = (nh, nb)
    if k == 1:      # en M : sous (d1), à gauche ; en N : au-dessus de (d2), à droite
        a1, a2 = ("g1", nh, nb), ("d2", nb, nh)
        ok(alternes_internes(Q, a1, a2, sec), "Ex5 S1 : alternes-internes")
    elif k == 2:    # en P : au-dessus de (d3), à droite ; en Q : au-dessus de (d4), à droite
        a1, a2 = ("d1", nh, "h"), ("d2", nb, nh)
        ok(correspondants(Q, a1, a2, sec), "Ex5 S2 : correspondants")
    else:           # en R : au-dessus de (d5), à gauche ; en S : au-dessus de (d6), à droite
        a1, a2 = ("g1", nh, "h"), ("d2", nb, nh)
        a3 = ("g1", nh, nb)
        ok(proche(mesure(Q, a3), 180 - haut_attendu), "Ex5 S3 : angle calculé en R")
        ok(alternes_internes(Q, a3, a2, sec), "Ex5 S3 : alternes-internes après calcul")
        ok(not alternes_internes(Q, a1, a2, sec) and not correspondants(Q, a1, a2, sec), "Ex5 S3 : données non comparables")
        ok(position(Q, a1, sec)[2] is False and position(Q, a1, sec)[1] != position(Q, a2, sec)[1],
           "Ex5 S3 : 115° au-dessus de (d5) et de l'autre côté de la sécante")
    ok(proche(mesure(Q, a1), haut_attendu), f"Ex5 S{k} : angle en {nh} {mesure(Q, a1):.4f} au lieu de {haut_attendu}")
    ok(proche(mesure(Q, a2), bas_attendu), f"Ex5 S{k} : angle en {nb} {mesure(Q, a2):.4f} au lieu de {bas_attendu}")
    ok((s["haut"] == s["bas"]) == paralleles, f"Ex5 S{k} : parallélisme")
# S2 : les droites se coupent à droite, loin de la figure
s2 = FIG.SITUATIONS[2]
H2, B2 = FIG.situation_points(2)
t = (H2[1] - B2[1]) / sin(radians(s2["bas"]))  # sur (d4), distance jusqu'à la hauteur de (d3)
ok(t > 20 and cos(radians(s2["bas"])) > 0, "Ex5 S2 : intersection à droite, hors figure")

# ---------------------------------------------------------------- Exercice 6
T6 = {**FIG.tri_abc(), **FIG.tri_def(), **FIG.tri_ghi(), **FIG.tri_pqr()}
tri = lambda V, a, b, c: angle(V[a], V[b], V[c])
abc, dfe, ghi, pqr = FIG.tri_abc(), FIG.tri_def(), FIG.tri_ghi(), FIG.tri_pqr()
M6 = {"A": tri(abc, "A", "B", "C"), "B": tri(abc, "B", "A", "C"), "C": tri(abc, "C", "A", "B"),
      "D": tri(dfe, "D", "E", "F"), "E": tri(dfe, "E", "D", "F"), "F": tri(dfe, "F", "D", "E"),
      "G": tri(ghi, "G", "H", "I"), "H": tri(ghi, "H", "G", "I"), "I": tri(ghi, "I", "G", "H"),
      "P": tri(pqr, "P", "Q", "R"), "Q": tri(pqr, "Q", "P", "R"), "R": tri(pqr, "R", "P", "Q"),
      "K": 95.0, "L": 90.0}
for k, v in {"A": 47, "B": 68, "C": 65, "D": 90, "E": 34, "F": 56, "G": 40, "H": 70, "I": 70, "P": 36, "Q": 72, "R": 72}.items():
    ok(proche(M6[k], v), f"Ex6 : angle {k} mesure {M6[k]:.4f} au lieu de {v}")
ok(proche(hypot(*vec(ghi["G"], ghi["H"])), hypot(*vec(ghi["G"], ghi["I"]))), "Ex6 : GH = GI")
ok(proche(hypot(*vec(pqr["P"], pqr["Q"])), hypot(*vec(pqr["P"], pqr["R"]))), "Ex6 : PQ = PR")
big = FIG.tri_abc(3.6)
ok(all(proche(tri(big, *o), v) for o, v in ((("A", "B", "C"), 47), (("B", "A", "C"), 68), (("C", "A", "B"), 65))),
   "Ex6 : triangle de la parallèle")
fq, fc = FIG.quatre_triangles(False), FIG.quatre_triangles(True)
ok(fq.count("$?$") == 6, "Ex6 schéma : 6 angles à calculer")
for v, nb in ((65, 1), (56, 1), (70, 2), (72, 2), (36, 1), (47, 1), (68, 1), (34, 1), (40, 1)):
    ok(fc.count(f"${v}^{{\\circ}}$") == nb, f"Ex6 schéma corrigé : {v}° × {nb}")
ok(95 + 90 > 180, "Ex6 Q5")

# ---------------------------------------------------------------- Exercice 7
Q7 = FIG.toit_points()
M7 = {n: mesure(Q7, n) for n in ("BAC", "ABC", "ACB", "AMN", "BMN", "ANM", "MAN")}
for k, v in {"BAC": 104, "ABC": 38, "ACB": 38, "AMN": 38, "BMN": 142, "ANM": 38, "MAN": 104}.items():
    ok(proche(M7[k], v), f"Ex7 : {k} mesure {M7[k]:.4f} au lieu de {v}")
ok(aligne(Q7["A"], Q7["M"], Q7["B"]) and aligne(Q7["A"], Q7["N"], Q7["C"]), "Ex7 : M sur [AB], N sur [AC]")
ok(proche(Q7["M"][1], Q7["N"][1]) and proche(Q7["B"][1], Q7["C"][1]), "Ex7 : (MN) // (BC)")
ok(correspondants(Q7, "AMN", "ABC", ("M", "B")), "Ex7 Q2 : AMN et ABC correspondants (sécante (AB))")
ok(correspondants(Q7, "ANM", "ACB", ("N", "C")), "Ex7 Q4 : ANM et ACB correspondants (sécante (AC))")
ok(proche(hypot(*vec(Q7["A"], Q7["M"])), hypot(*vec(Q7["A"], Q7["N"]))), "Ex7 : AM = AN")
ok(abs(FIG.TOIT_T - 0.5) > 0.1, "Ex7 : M n'est pas le milieu de [AB]")

# ---------------------------------------------------------------- Exercice 8
Q8 = FIG.rectangle_points()
M8 = {n: mesure(Q8, n) for n in ("DAE", "EBC", "DEA", "EAB", "DAB", "CEB", "AEB", "ABE", "ABC")}
M8["BEC"] = M8["CEB"]
for k, v in {"DAE": 28, "EBC": 34, "DEA": 62, "EAB": 62, "DAB": 90, "CEB": 56, "AEB": 62, "ABE": 56, "ABC": 90}.items():
    ok(proche(M8[k], v), f"Ex8 : {k} mesure {M8[k]:.4f} au lieu de {v}")
A8, B8, C8, D8, E8 = (Q8[k] for k in "ABCDE")
ok(aligne(D8, E8, C8) and D8[0] < E8[0] < C8[0], "Ex8 : E sur [DC]")
ok(proche(angle(D8, A8, C8), 90) and proche(angle(C8, D8, B8), 90), "Ex8 : rectangle")
ok(alternes_internes(Q8, "DEA", "EAB", ("E", "A")), "Ex8 Q2 : DEA et EAB alternes-internes (sécante (AE))")
ok(proche(hypot(*vec(B8, A8)), hypot(*vec(B8, E8))), "Ex8 Q6 : BA = BE")
ok(proche(M8["EAB"] + M8["AEB"] + M8["ABE"], 180), "Ex8 Q5 : somme du triangle ABE")

# ---------------------------------------------------------------- Égalités de la page
VALEURS = {1: M1, 2: M2, 4: M4, 6: M6, 7: M7, 8: M8}
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
nb_egalites = 0
for i in range(1, len(exos), 2):
    k, txt = int(exos[i]), exos[i + 1]
    table = {cle(n): v for n, v in VALEURS.get(k, {}).items()}
    # calculs sur plusieurs lignes ($$ \begin{aligned} … $$) : une seule chaîne d'égalités chacun
    blocs = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    ok(all(b.count("=") >= 2 for b in blocs), f"Ex{k} : bloc de calcul sans égalité")
    for seg in blocs + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S)):
        if "=" not in seg:
            continue
        parties, valeurs = seg.split("="), []

        def sub(m):
            c = cle(m.group(1))
            if c not in table:
                raise KeyError(m.group(1))
            return f"({table[c]})"
        for p in parties:
            e = p.strip()
            try:
                e2 = re.sub(r"\\widehat\{([A-Za-z]+)\}", sub, e)
            except KeyError as err:
                ok(False, f"Ex{k} : angle {err} inconnu dans « {seg} »")
                valeurs = None
                break
            e2 = e2.replace("°", "").replace("\\times", "*").replace("\\div", "/").replace("−", "-").replace("{,}", ".")
            if re.fullmatch(r"[\d.\s+\-*/()]+", e2):
                valeurs.append(eval(e2))
            else:
                valeurs.append(None)
        if not valeurs:
            continue
        nums = [v for v in valeurs if v is not None]
        if len(nums) >= 2:
            nb_egalites += 1
            ok(all(proche(v, nums[0], 1e-6) for v in nums), f"Ex{k} : égalité fausse « {seg} » → {nums}")
ok(nb_egalites >= 60, f"seulement {nb_egalites} égalités contrôlées")

# phrases-réponses : la valeur annoncée est bien la valeur mesurée
REPONSES = {
    1: [("yOz", 55), ("yOt", 145)], 2: [("BOD", 47), ("AOD", 133), ("BOC", 133)],
    4: [("EFD", 63), ("AEF", 63), ("BEF", 117), ("CFE", 117)],
    7: [("ABC", 38), ("AMN", 38), ("BMN", 142)], 8: [("DEA", 62), ("EAB", 62), ("CEB", 56), ("AEB", 62), ("ABE", 56)],
}
for k, lst in REPONSES.items():
    bloc = exos[2 * list(map(int, exos[1::2])).index(k) + 2]
    for nom, v in lst:
        ok(re.search(r"::: resultat\n[^:]*\\widehat\{" + nom + r"\}[^:]*?" + str(v) + "°", bloc) is not None,
           f"Ex{k} : résultat {nom} = {v}° absent")

# FAQ (exemples différents de ceux des exercices)
faq = " ".join(r for _, r in INFO["faq"])
for frag, ok_ in (("180° − (50° + 75°) = 55°", 180 - (50 + 75) == 55), ("(180° − 50°) ÷ 2 = 65°", (180 - 50) / 2 == 65),
                  ("180° − 2 × 75° = 30°", 180 - 2 * 75 == 30), ("25° mesure 65°", 90 - 25 == 65),
                  ("supplémentaire 155°", 180 - 25 == 155), ("70° et 73°", True)):
    ok(frag in faq and ok_, f"FAQ : {frag}")
for v in ("47°", "68°", "40°", "72°", "34°"):
    ok(v not in faq, f"FAQ : {v} donnerait une réponse d'exercice")

# ---------------------------------------------------------------- L'outil, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const T = bac.window.OTAngles
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map(([mode, v]) => {
  const r = T.calculer(mode, v)
  if (!r.angles) return r
  const svg = T.dessin(r)
  const m = svg.match(/<polygon class="at__tri" points="([^"]+)"/)
  return { angles: r.angles, donnes: r.donnes, nature: r.nature, etapes: r.etapes,
           poly: m ? m[1] : '', txt: T.resultatTxt(r), html: T.resultatHtml(r) }
})
process.stdout.write(JSON.stringify({ out, depart: T.DEPART }))
"""


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(FRONT / "scripts" / "ressources" / "outils" / "angles-triangle.js")],
                       input=json.dumps(cas, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def attendu(mode, v):
    """Calcul indépendant : (A, B, C) ou None si le triangle n'existe pas."""
    lire = lambda s: float(s.replace(",", "."))
    a = lire(v["a"])
    if mode == "deux":
        b = lire(v["b"])
        return (a, b, 180 - a - b) if a > 0 and b > 0 and a + b < 180 else None
    if mode == "rectangle":
        return (90.0, a, 90 - a) if 0 < a < 90 else None
    if v["quoi"] == "sommet":
        return (a, (180 - a) / 2, (180 - a) / 2) if 0 < a < 180 else None
    return (180 - 2 * a, a, a) if 0 < a < 90 else None


def ecrire(x):
    s = f"{x:.1f}" if random.random() < 0.3 else f"{round(x)}"
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return s.replace(".", ",")


random.seed(5)
cas = []
for _ in range(1500):
    cas.append(["deux", {"a": ecrire(random.uniform(0.5, 170)), "b": ecrire(random.uniform(0.5, 170))}])
for _ in range(600):
    cas.append(["isocele", {"quoi": "sommet", "a": ecrire(random.uniform(0.5, 185))}])
    cas.append(["isocele", {"quoi": "base", "a": ecrire(random.uniform(0.5, 100))}])
    cas.append(["rectangle", {"a": ecrire(random.uniform(0.5, 100))}])
# les cas de la page et les cas limites
cas += [["deux", {"a": "47", "b": "68"}], ["deux", {"a": "95", "b": "90"}], ["deux", {"a": "60", "b": "60"}],
        ["deux", {"a": "90", "b": "90"}], ["deux", {"a": "100", "b": "80"}], ["rectangle", {"a": "34"}],
        ["rectangle", {"a": "45"}], ["rectangle", {"a": "90"}], ["isocele", {"quoi": "sommet", "a": "40"}],
        ["isocele", {"quoi": "base", "a": "72"}], ["isocele", {"quoi": "base", "a": "90"}],
        ["isocele", {"quoi": "sommet", "a": "180"}], ["isocele", {"quoi": "sommet", "a": "60"}]]
res = outil(cas)
for (mode, v), r in zip(cas, res["out"]):
    att = attendu(mode, v)
    if att is None:
        ok("erreur" in r, f"outil : {mode} {v} devrait être refusé")
        continue
    if "angles" not in r:
        ok(False, f"outil : {mode} {v} refusé à tort ({r})")
        continue
    ok(all(abs(x - y) < 1e-9 for x, y in zip(r["angles"], att)), f"outil : {mode} {v} → {r['angles']} au lieu de {att}")
    ok(abs(sum(r["angles"]) - 180) < 1e-9, f"outil : somme ≠ 180 pour {mode} {v}")
    # le triangle dessiné a bien ces angles (coordonnées arrondies au dixième de pixel)
    pts = [tuple(map(float, p.split(","))) for p in r["poly"].split()]
    ok(len(pts) == 3, f"outil : polygone {r['poly']}")
    if len(pts) == 3 and min(att) > 3:
        des = [angle(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]) for i in range(3)]
        ok(all(abs(x - y) < 0.6 for x, y in zip(des, att)), f"outil : dessin {des} au lieu de {att} ({mode} {v})")
    calcules = [x for x, d in zip(r["angles"], r["donnes"]) if not d]
    ok(len(calcules) >= 1, f"outil : aucun angle calculé pour {mode} {v}")
    nat = r["nature"]
    if max(att) > 90 + 1e-9:
        ok("obtus" in nat, f"outil : nature « {nat} » pour {att}")
    elif abs(max(att) - 90) < 1e-9:
        ok("rectangle" in nat, f"outil : nature « {nat} » pour {att}")
    else:
        ok("aigu" in nat or "équilatéral" in nat, f"outil : nature « {nat} » pour {att}")
    if all(abs(x - 60) < 1e-9 for x in att):
        ok("équilatéral" in nat, "outil : triangle équilatéral")
    elif len({round(x, 9) for x in att}) == 2:
        ok("isocèle" in nat, f"outil : isocèle non signalé pour {att}")
    ok("NaN" not in r["html"] and "undefined" not in r["html"], f"outil : HTML {mode} {v}")
for mode, v in (("deux", {"a": "", "b": "3"}), ("deux", {"a": "abc", "b": "3"}), ("rectangle", {"a": "-4"}),
                ("isocele", {"quoi": "base", "a": ""})):
    r = outil([[mode, v]])["out"][0]
    ok("vide" in r or "erreur" in r, f"outil : saisie {v} acceptée")
# valeurs de départ de l'outil : ne donnent aucune réponse de l'exercice 6
dep = res["depart"]
depart = [attendu("deux", dep["deux"]), attendu("isocele", dep["isocele"]), attendu("rectangle", dep["rectangle"])]
reponses6 = {47, 68, 65, 34, 56, 40, 70, 72, 36}
for t in depart:
    ok(t is not None and not ({round(x, 6) for x in t} - {90.0} <= reponses6), f"outil : départ {t} trop proche de l'exercice 6")
    ok(not ({round(x, 6) for x in t} & {65.0, 56.0, 70.0, 36.0}), f"outil : départ {t} donne une réponse de l'exercice 6")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'angles-triangle'" in mjs, "outil déclaré dans outils.mjs")

# ---------------------------------------------------------------- Référencement et forme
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
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 5e")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 8, "8 exercices")
ok(re.search(r"## Exercice 8 :.*\n\n\*[^*]*· Synthèse ·", CORPS) is not None, "le dernier exercice doit être une « Synthèse »")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
# autant de questions corrigées que de questions posées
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

print(f"{controles} contrôles ({nq} questions, {nb_egalites} égalités recalculées), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
