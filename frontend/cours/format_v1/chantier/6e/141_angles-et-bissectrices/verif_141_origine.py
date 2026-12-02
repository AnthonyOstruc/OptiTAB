# -*- coding: utf-8 -*-
"""Vérification mathématique et structurelle de la notion 141 (6e : angles et bissectrices).

    python verif_141.py

1. Figures : chaque arc qui porte une mesure (enregistré par figures/figures.py dans
   DONNEES) est recalculé avec sympy à partir des points réellement dessinés ;
   alignements, angles codés égaux, bissectrice au compas, horloges, angle droit.
2. Rapporteur : chaque nombre écrit sur une graduation est à la bonne place
   (extérieure : t, intérieure : 180 - t) ; chaque lecture verte part du bon zéro
   et donne la mesure annoncée ; le piège (autre graduation) = 180° - mesure.
3. Réponses : calculs des exercices, du cours et de la fiche, en valeurs exactes,
   recalculés à partir des directions des demi-droites des figures.
4. Contrôle automatique : toute égalité numérique écrite entre $…$ est recalculée ;
   toute mesure nommée $\\widehat{XYZ} = … = N°$ est comparée à la figure.
5. Structure : 10 exercices + 11 retirés = 21 Id, progression D/E/P/S, corrigés
   complets, solutions numérotées, images déclarées, énoncés sans vert, pas de
   « brevet », pas d'angles complémentaires (5e), exemples du cours ≠ exercices.
"""
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
ok, ko = 0, []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


spec = importlib.util.spec_from_file_location("fig141", ICI / "figures" / "figures.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


# ===================================================================== 1. figures
def mesure(o, p, q):
    """Angle (en degrés, sympy) de [op) à [oq) dans le sens direct."""
    o, p, q = [tuple(sp.Float(c, 30) for c in v) for v in (o, p, q)]
    a1 = sp.atan2(p[1] - o[1], p[0] - o[0])
    a2 = sp.atan2(q[1] - o[1], q[0] - o[0])
    return sp.N((a2 - a1) * 180 / sp.pi, 25) % 360


def egal(a, b, eps=1e-6):
    return abs(float(a) - float(b)) < eps


n_arcs = n_eg_fig = n_al = 0
for nom, d in F.DONNEES.items():
    for (o, p, q, val) in d["angles"]:
        m = mesure(o, p, q)
        n_arcs += 1
        check(egal(m, val), f"{nom} : arc annoncé {val}°, dessiné {float(m):.4f}°")
    for pts in d["alignes"]:
        (x1, y1), (x2, y2), (x3, y3) = [tuple(sp.Float(c, 30) for c in P) for P in pts]
        n_al += 1
        check(abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) < 1e-9, f"{nom} : points non alignés {pts}")
        # le point du milieu est entre les deux autres (angle plat)
        check(egal(mesure(pts[1], pts[0], pts[2]) % 360, 180), f"{nom} : angle plat attendu")
    for groupe in d["egaux"]:
        ms = [mesure(*t) for t in groupe]
        n_eg_fig += 1
        check(all(egal(m, ms[0]) for m in ms), f"{nom} : angles codés égaux de mesures {[float(m) for m in ms]}")
check(n_arcs >= 80, f"trop peu d'arcs contrôlés ({n_arcs})")
check(n_eg_fig >= 15, f"trop peu de codages contrôlés ({n_eg_fig})")

# bissectrice au compas : OA = OB = r1, AM = BM = r2, [OM) bissectrice
O, A, B, M, r1, r2 = F.DONNEES["cours_compas"]["compas"]
dist = lambda P, Q: sp.sqrt((sp.Float(P[0], 30) - Q[0]) ** 2 + (sp.Float(P[1], 30) - Q[1]) ** 2)
check(egal(dist(O, A), r1) and egal(dist(O, B), r1), "compas : OA = OB")
check(egal(dist(A, M), r2) and egal(dist(B, M), r2), "compas : AM = BM (M sur les deux arcs)")
check(egal(mesure(O, A, M), mesure(O, M, B)), "compas : [OM) bissectrice")

# horloges : angle des aiguilles = 30° × écart (plus petit des deux)
for nom, d in F.DONNEES.items():
    for (c, h, Hr, Mn) in d.get("horloges", []):
        m = mesure(c, Hr, Mn)
        m = min(m, 360 - m)
        check(egal(m, min(30 * h, 360 - 30 * h)), f"{nom} : horloge à {h} h, angle {float(m)}")
check(30 * 4 == 120 and 2 * 30 == 60 and 150 / 30 == 5 and 12 - 5 == 7, "horloge : calculs")
check([min(30 * h, 360 - 30 * h) for h in range(12)].count(150) == 2
      and [h for h in range(12) if min(30 * h, 360 - 30 * h) == 150] == [5, 7], "horloge : 150° à 5 h et 7 h seulement")
check(360 / 2 == 180 and 360 / 4 == 90 and 360 / 12 == 30 and 3 * 30 == 90 and 6 * 30 == 180, "horloge : fractions de tour")

# synthèse : angle droit uOt
Ou, U, T = F.DONNEES["ex3502_fig2"]["droit"]
check(egal(mesure(Ou, U, T), 90), "3502 : uOt = 90° sur la figure")

# ===================================================================== 2. rapporteur
R = F.R_RAP
n_grad = 0
for nom, code in F.FIGURES.items():
    for mm in re.finditer(r"\\node\[grad[^\]]*\] at \((-?[\d.]+),(-?[\d.]+)\) \{(\d+)\};", code):
        x, y, v = float(mm.group(1)), float(mm.group(2)), int(mm.group(3))
        if abs(y - 0.2) < 1e-9:      # graduations 0 / 180 posées sur la ligne du zéro
            t = 0 if x > 0 else 180
            rr = abs(x)
        else:
            t = math.degrees(math.atan2(y, x))
            rr = math.hypot(x, y)
        n_grad += 1
        if abs(rr - (R - 0.5)) < 1e-3:
            check(round(t) == v, f"{nom} : graduation extérieure {v} placée à {t:.2f}°")
        elif abs(rr - (R - 0.95)) < 1e-3:
            check(round(180 - t) == v, f"{nom} : graduation intérieure {v} placée à {t:.2f}°")
        else:
            check(False, f"{nom} : graduation {v} hors des deux échelles (r = {rr:.3f})")
check(n_grad == 14 * 20, f"trop peu de graduations contrôlées ({n_grad})")

LECTURES = {   # figure : (zéro, direction du côté lu, mesure lue, lecture piège sur l'autre graduation)
    "cours_rapporteur": (180, 28, 152, 28),
    "cours_construire": (0, 70, 70, 110),
    "ex3485_fig1_corrige": (0, 30, 30, 150),
    "ex3485_fig2_corrige": (180, 70, 110, 70),
    "ex3488_klm_corrige": (0, 72, 72, 108),
    "ex3488_efg_corrige": (180, 48, 132, 48),
    "ex3489_q1_corrige": (0, 50, 50, 130),
    "ex3489_q2_corrige": (180, 50, 130, 50),
}
for nom, (z, t, v, piege) in LECTURES.items():
    lus = F.DONNEES[nom]["lectures"]
    check((z, t, v) in lus, f"{nom} : lecture {v} non trouvée ({lus})")
    check(v == (t if z == 0 else 180 - t) and piege == 180 - v, f"{nom} : lecture / piège")
# bissectrice au rapporteur (3491) : lecture de 67 depuis le zéro de droite
check((0, 67, 67) in F.DONNEES["ex3491_corrige"]["lectures"], "3491 : lecture 67")
# chaque rayon lu est loin des nombres (6° au moins d'un multiple de 20, sauf 0/180)
for nom, d in F.DONNEES.items():
    for (z, t, v) in d["lectures"]:
        ecart = min(t % 20, 20 - t % 20)
        check(ecart >= 6, f"{nom} : rayon à {t}°, trop près d'un nombre")

# ===================================================================== 3. réponses (directions des figures)
def ang(dirs, a, b):
    """Mesure de l'angle (≤ 180) entre deux demi-droites de directions dirs[a], dirs[b]."""
    m = (dirs[b] - dirs[a]) % 360
    return min(m, 360 - m)


d82 = F.DONNEES["ex3482_enonce"]["mesures"]
nat = lambda m: "aigu" if 0 < m < 90 else ("droit" if m == 90 else ("obtus" if 90 < m < 180 else ("plat" if m == 180 else "?")))
NAT_3482 = {("A", "B"): "aigu", ("A", "C"): "droit", ("A", "D"): "obtus", ("A", "E"): "plat", ("C", "D"): "aigu", ("C", "E"): "droit"}
for (a, b), n in NAT_3482.items():
    check(nat(ang(d82, a, b)) == n, f"3482 : {a}O{b} {n}")
check(d82["B"] < d82["C"] and d82["C"] < d82["D"] < d82["E"], "3482 : B dans AOC, D dans COE")

# 3483 : A = C < B < D, natures
D3 = F.D3483
check(D3["A"][2] == D3["C"][2] and D3["A"][2] < D3["B"][2] < 90 < D3["D"][2] < 180, "3483 : A = C < B < D")
check(D3["A"][3] > max(D3["B"][3], D3["C"][3], D3["D"][3]), "3483 : A a les côtés les plus longs")
check(D3["D"][3] < D3["A"][3], "3483 : D a des côtés plus courts que A")

# 3488
D8 = F.D3488
mes8 = {"RST": D8["RST"][2], "KLM": D8["KLM"][2], "EFG": D8["GFE"][2], "UVW": D8["UVW"][2]}
check(mes8 == {"RST": 32, "KLM": 72, "EFG": 132, "UVW": 166}, f"3488 : mesures {mes8}")
check(sorted(mes8, key=mes8.get) == ["RST", "KLM", "EFG", "UVW"], "3488 : rangement")
check(mes8["RST"] < 45 < mes8["KLM"] < 90 < mes8["EFG"] < 135 < mes8["UVW"], "3488 : repères d'estimation")
# les angles tournés sur le rapporteur gardent le même ordre des côtés (rotation, pas symétrie)
check((0 - D8["KLM"][1]) % 360 == (72 - (D8["KLM"][1] + 72)) % 360, "3488 : KLM tourné")
# GFE : G en 20°, E en 152° ; sur le rapporteur E en 180°, G en 48° : même rotation de +28°
check((180 - (D8["GFE"][1] + 132)) % 360 == (48 - D8["GFE"][1]) % 360, "3488 : EFG tourné (même sens)")

# 3489, 3491
check(180 - 130 == 50 and 50 + 130 == 180, "3489 : erreur de Chloé")
check(134 / 2 == 67 and 67 + 67 == 134 and 60 + 74 == 134 and 60 != 74 and 67 - 60 == 7, "3491 : calculs")
# 3494
d94 = {"A": 0, "B": 42, "C": 105, "E": 180}
check(ang(d94, "A", "B") == 42 and ang(d94, "B", "C") == 63, "3494 : données")
check(ang(d94, "A", "C") == 42 + 63 == 105 and ang(d94, "C", "E") == 180 - 105 == 75, "3494 : AOC, COE")
check(ang(d94, "B", "E") == 180 - 42 == 63 + 75 == 138, "3494 : BOE de deux façons")
check(180 / 6 == 30 and 90 / 30 == 3, "3494 : pliage")
# 3497
d97 = {"A": 180, "B": 0, "C": 132, "D": 312, "x": 156, "y": 336}
check(ang(d97, "A", "C") == 48 and ang(d97, "B", "D") == 48, "3497 : opposés 48")
check(ang(d97, "C", "B") == 132 and ang(d97, "A", "D") == 132 and 180 - 48 == 132, "3497 : 132")
check(48 + 132 + 48 + 132 == 360, "3497 : angle plein")
check(ang(d97, "C", "x") == 24 and ang(d97, "x", "A") == 24 and ang(d97, "D", "y") == 24 and ang(d97, "y", "B") == 24,
      "3497 : bissectrices")
check(ang(d97, "x", "y") == 180 and 24 + 132 + 24 == 180, "3497 : x, O, y alignés")
check(360 / 4 == 90, "3497 : quatre angles égaux")
# 3502
d02 = {"x": 0, "z": 64, "u": 32, "t": 122, "y": 180, "z'": 244}
check(ang(d02, "z", "y") == 116 == 180 - 64, "3502 : zOy")
check(ang(d02, "z", "t") == ang(d02, "t", "y") == 58 == 116 / 2, "3502 : bissectrice Ot")
check(ang(d02, "x", "u") == ang(d02, "u", "z") == 32 == 64 / 2, "3502 : bissectrice Ou")
check(ang(d02, "u", "t") == 90 == 32 + 58, "3502 : uOt droit")
check(ang(d02, "y", "z'") == 64 and ang(d02, "z", "z'") == 180, "3502 : opposé par le sommet")
# cours
check(180 - 152 == 28 and 65 + 115 == 180 and 180 - 50 == 130 and 2 * 40 == 80 and 106 / 2 == 53
      and 106 - 53 == 53 and 360 / 4 == 90, "cours : calculs")

# ===================================================================== 4. égalités écrites
FICHIERS = [ICI / "cours_149.txt", ICI / "fiche_213.txt", ICI / "exercices.txt"]


def num_expr(s):
    s = s.replace(r"^\circ", "").replace(r"^{\circ}", "").replace("°", "").replace(r"\,", "")
    s = s.replace(r"\times", "*").replace(r"\div", "/").replace("{,}", ".").replace(" ", "")
    if not s or not re.fullmatch(r"[0-9.+\-*/()]+", s) or not re.search(r"\d", s):
        return None
    try:
        return sp.nsimplify(s)
    except Exception:
        return None


n_eg = 0
for fch in FICHIERS:
    texte = fch.read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
    for m in re.finditer(r"\$\$(.+?)\$\$|\$(.+?)\$", texte, re.S):
        f_ = m.group(1) or m.group(2)
        for morceau in re.split(r"\\\\", f_):
            morceau = morceau.replace("&", "")
            if r"\neq" in morceau:
                g, d = morceau.split(r"\neq", 1)
                vg, vd = num_expr(g), num_expr(d)
                if vg is not None and vd is not None:
                    n_eg += 1
                    check(vg != vd, f"{fch.name} : « {morceau.strip()} » est une égalité")
                continue
            if "<" in morceau and "=" not in morceau:
                vals = [num_expr(p) for p in morceau.split("<")]
                if all(v is not None for v in vals):
                    n_eg += 1
                    check(all(a < b for a, b in zip(vals, vals[1:])), f"{fch.name} : « {morceau.strip()} » faux")
                continue
            parts = morceau.split("=")
            if len(parts) < 2:
                continue
            nums = [v for v in (num_expr(p) for p in parts) if v is not None]
            if len(nums) >= 2:
                n_eg += 1
                check(len(set(nums)) == 1, f"{fch.name} : « {morceau.strip()} » faux ({nums})")
check(n_eg >= 40, f"trop peu d'égalités numériques contrôlées ({n_eg})")

# ===================================================================== 5. mesures nommées
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b for b in re.split(r"^===\s*$", ex, flags=re.M) if b.strip()]
ids = [int(re.search(r"^Id: (\d+)", b, re.M).group(1)) for b in blocs]

VALEURS = {
    3482: {"AOC": 90, "AOE": 180, "COE": 90},
    3485: {"xOy": 30, "uSv": 110},
    3488: {"RST": 32, "KLM": 72, "EFG": 132, "UVW": 166},
    3489: {"xOy": 50, "ABC": 130, "ABC'": 50},
    3491: {"xOy": 134, "xOz": 67, "zOy": 67, "xOt": 60, "tOy": 74},
    3494: {"AOB": 42, "BOC": 63, "AOC": 105, "COE": 75, "BOE": 138, "AOE": 180},
    3497: {"AOC": 48, "BOD": 48, "COB": 132, "AOD": 132, "COx": 24, "yOB": 24, "xOy": 180},
    3502: {"xOz": 64, "zOy": 116, "zOt": 58, "tOy": 58, "uOz": 32, "uOt": 90, "yOz'": 64},
}
# cohérence des tables avec les figures
check(VALEURS[3494] == {k: ang(d94, k[0], k[2]) for k in VALEURS[3494]}, "3494 : table ≠ figure")
check(all(ang(d97, k[0], k[2]) == v for k, v in VALEURS[3497].items()), "3497 : table ≠ figure")
check(all(ang(d02, k[0], k[-1] if not k.endswith("'") else "z'") == v for k, v in VALEURS[3502].items()), "3502 : table ≠ figure")


def cle(n):
    n = n.replace("'", "’")
    lettres = re.findall(r"\w’?", n)
    return lettres[1] + "".join(sorted([lettres[0], lettres[2]])) if len(lettres) == 3 else n


n_noms = 0
for b, i in zip(blocs, ids):
    if i not in VALEURS:
        continue
    table = {cle(k): v for k, v in VALEURS[i].items()}
    for m in re.finditer(r"\$\$(.+?)\$\$|\$(.+?)\$", b, re.S):
        f_ = m.group(1) or m.group(2)
        if "=" not in f_:
            continue
        parts = [p.replace("&", "").strip() for p in re.split(r"=|\\\\", f_)]
        nums = [v for v in (num_expr(p) for p in parts) if v is not None]
        if not nums:
            continue
        val = nums[-1]
        for p in parts:
            mm = re.fullmatch(r"\\widehat\{([^}]+)\}", p)
            if mm:
                n_noms += 1
                k = cle(mm.group(1))
                check(table.get(k) == val, f"{i} : $\\widehat{{{mm.group(1)}}}$ écrit {val}, attendu {table.get(k)}")
check(n_noms >= 40, f"trop peu de mesures nommées contrôlées ({n_noms})")

# ===================================================================== 6. structure
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {v["fichier"] for sec in corr.values() for doc in sec.values() for v in doc.values()}
check(utilisees == {n + ".png" for n in F.FIGURES}, "figures définies ≠ figures utilisées : %s"
      % (utilisees ^ {n + ".png" for n in F.FIGURES}))
for fch in utilisees:
    check((ICI / "figures" / "images" / fch).exists(), f"image absente : {fch}")
for sec in corr.values():
    for doc in sec.values():
        for v in doc.values():
            check(len(v["alt"]) >= 15, f"alt trop court : {v}")

GARDES = [3482, 3483, 3485, 3488, 3489, 3491, 3494, 3497, 3500, 3502]
check(ids == GARDES, f"Id des exercices : {ids}")
retires = [int(l.split("#")[0]) for l in (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ").splitlines()
           if l.strip() and not l.startswith("#")]
src = (ICI / "source_en_ligne" / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
ids_src = [int(x) for x in re.findall(r"^Id: (\d+)", src, re.M)]
check(sorted(ids) == sorted(ids_src) and not set(ids) & set(retires) and not set(retires) & set(ids_src),
      "Id gardés = Id en ligne, aucun Id retiré encore en ligne")
check("nouveau-" not in ex, "aucun nouveau-N attendu")
types = [re.search(r"^=== (\w+)", b.strip(), re.M).group(1) for b in blocs]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["Synthèse"], f"progression : {types}")
titres = [re.search(r"^=== (.+)$", b.strip(), re.M).group(1) for b in blocs]
check(len(set(titres)) == 10 and all(" - " in t for t in titres), "titres")
diff = {"Découverte": "easy", "Entraînement": "medium", "Problème": "hard", "Synthèse": "hard"}
enonce_figs = set()
for b, t, i in zip(blocs, types, ids):
    check(re.search(r"^Difficulté: (\w+)", b, re.M).group(1) == diff[t], f"{i} : difficulté")
    enonce = b.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = b.split("Étapes:")[1].split("Solution:")[0]
    solution = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    qs = re.split(r"^## Question \d+", etapes, flags=re.M)[1:]
    check(nq >= 3 and len(qs) == nq, f"{i} : {nq} questions, {len(qs)} corrigées")
    for k, q in enumerate(qs, 1):
        check(q.count("::: resultat") == 1, f"{i} Q{k} : un résultat")
        check("::: etape" in q and "::: methode" in q, f"{i} Q{k} : méthode et étape")
    check("::: attention" in etapes, f"{i} : erreur fréquente")
    check(len(re.findall(r"^\d+\. ", solution, re.M)) == nq, f"{i} : solution incomplète")
    imgs = set(re.findall(r"\[IMAGE_(\d+)\]", b))
    decl = set(corr["exercices"].get(str(i), {}).keys())
    check(imgs == decl and imgs, f"{i} : images {imgs} / déclarées {decl}")
    check(etapes.count("[IMAGE_") >= 1, f"{i} : figure dans le corrigé")
    if i != 3502:   # la synthèse est un programme de construction : la figure est à faire
        check(enonce.count("[IMAGE_") >= 1, f"{i} : figure dans l'énoncé")
    for n in re.findall(r"\[IMAGE_(\d+)\]", enonce):
        enonce_figs.add(corr["exercices"][str(i)][n]["fichier"][:-4])
for n in enonce_figs:
    code = F.FIGURES[n]
    check("otGreenDark" not in code and "otGreen" not in code and "rep]" not in code, f"énoncé {n} : contient du vert")
for nomf, cle_, idd in (("cours_149.txt", "cours", "149"), ("fiche_213.txt", "fiches", "213")):
    t = (ICI / nomf).read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
    check(sorted(set(re.findall(r"\[IMAGE_(\d+)\]", t)), key=int) == sorted(corr[cle_][idd].keys(), key=int),
          f"{nomf} : images")
for fch in FICHIERS:
    t = fch.read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ").lower()
    check("brevet" not in t, f"{fch.name} : mention du brevet")
    check("complémentaire" not in t, f"{fch.name} : angles complémentaires (programme de 5e)")
    check("alterne" not in t and "correspondant" not in t, f"{fch.name} : notions de 5e")
# exemples du cours et de la fiche différents des exercices (mesures)
mes_cours = {152, 28, 70, 65, 115, 50, 130, 40, 80, 106, 53}
mes_ex = set(v for d in VALEURS.values() for v in d.values()) | set(mes8.values())
commun = (mes_cours & mes_ex) - {50, 130}
check(not commun, f"mesures communes cours / exercices : {commun}")
# 50 et 130 : cours = angles opposés ; exercice 3489 = construction (situation différente)
check("Construire $\\widehat{xOy} = 70^\\circ$" in (ICI / "cours_149.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "),
      "cours : construction de 70°")

print(f"verif_141 : {ok} contrôles OK, {len(ko)} erreur(s) ; {n_arcs} arcs de figures, {n_grad} graduations, "
      f"{n_eg_fig} codages d'angles égaux, {n_al} alignements, {n_eg} égalités écrites, {n_noms} mesures nommées.")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
