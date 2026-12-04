# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Utiliser les variables et les instructions élémentaires » (mathématiques Seconde, notion 177).

Chaque programme des énoncés est réellement exécuté (sorties de print capturées) ; les expressions des choix
sont évaluées ; les instructions fautives sont compilées ou exécutées pour vérifier le message d'erreur annoncé ;
les programmes à remettre dans l'ordre sont reconstitués à partir des étapes, dans l'ordre donné, puis exécutés ;
valeurs des figures relues dans POINTS ; énoncés sans vert ni réponse ; lignes de code de 38 caractères au plus
(téléphone) ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
BS = chr(92)


def programme(enonce):
    m = re.search(r"```python\n(.*?)```", enonce, re.S)
    return m.group(1) if m else None


def lancer(code, env=None):
    """Exécute un programme et renvoie (sorties affichées, variables)."""
    env = dict(env or {})
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(code, env)
    return tampon.getvalue().split("\n")[:-1], env


def erreur(code, env=None):
    """Nom de l'erreur provoquée par le code (compilation puis exécution), ou None."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code, "<q>", "exec"), dict(env or {}))
    except Exception as e:  # noqa: BLE001
        return type(e).__name__
    return None


def bq(t):
    """« `25` » → « 25 » (texte entre accents graves)."""
    m = re.fullmatch(r"`([^`]*)`", t.strip())
    return m.group(1) if m else None


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_221.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_137.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
P9 = V.QUIZ["parties"]
V.ok(len(P9) == 9 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P9)) and "## X." not in cours,
     "parties = titres du cours (I à IX)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P9[0:3], P9[3:6], P9[6:9]], "les trois quiz se partagent les neuf parties (3 + 3 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(EXO["parties"] == [P9[i] for i in (0, 3, 4, 5, 6, 7, 8)], "l'épreuve porte sur sept parties du cours (types, if, for, while, and/or/not, listes, méthodes)")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")

codes = {q["id"]: programme(q["enonce"]) for q in V.QUESTIONS if programme(q["enonce"])}
codes["ex"] = programme(EXO["contexte"])
V.ok(sorted(codes) == ["a2", "a3", "b1", "b3", "b5", "c3", "ex", "x3", "x5", "x6"], f"programmes affichés {sorted(codes)}")
_out, envx = lancer(codes["ex"])
PLUIE = envx["pluie"]
for i, c in codes.items():
    longues = [ligne for ligne in c.splitlines() if len(ligne) > 38]
    V.ok(not longues, f"{i} : lignes de code de 38 caractères au plus (téléphone) {longues}")
    V.ok(erreur(c, {"pluie": PLUIE}) is None, f"{i} : le programme s'exécute sans erreur")
V.ok(PLUIE == FM.PLUIE == POINTS["ex"]["pluie"] == [0, 12, 3, 0, 25, 8, 0, 17, 4, 31] and sum(PLUIE) == 100 == POINTS["ex"]["total"],
     "épreuve : la liste du contexte est celle des figures (10 relevés, total 100 mm)")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["`9 / 3`", "a = 9", "b = a * 3", "z = x", "`a = 23`", "(2 * a + 3 * b) / 5", "t = 31", "range(3, 12, 4)",
           "p = p * 2 + k", "$800$ bactéries", "u <= 10000", "n = 30", "n = n - 7", "`x = 14`", "[8, 3, 11, 6]",
           "[14, 9, 20, 5, 17, 12]", "`if n = 4:`", '"20" - 5', "[4, 7, 1]", "[6, 1, 9]", "range(0, 10, 2)",
           "pluie = [0, 12, 3, 0, 25,", "range(4, 8)", "c <= 50", "pluie[8]", "`h < 5 or h > 20`", "pluie.append(6)"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("bactérie", "canicule", "météo", "relevé", "coefficient"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figure d'énoncé : ni vert, ni orange, ni réponse
V.ok("otGreen" not in FIG["ex_enonce"] and "otOrange" not in FIG["ex_enonce"], "ex_enonce : énoncé sans vert ni orange")
tex = textes(FIG["ex_enonce"])
V.ok(all(f"${v}$" in tex for v in set(PLUIE)) and not any("indice" in t or "50" in t or "100" in t for t in tex),
     "ex_enonce : les dix hauteurs, numérotées par jour ; ni indice, ni cumul, ni total")

# ================================================================ quiz 1
V.titre("Quiz 1 : variables, affectations, formules")
v1 = eval("9 / 3")
V.cle(Q["a1"], [bq(c) == type(v1).__name__ for c in Q["a1"]["choix"]])
V.ok(v1 == 3.0 and isinstance(v1, float) and isinstance(9 // 3, int) and POINTS["a1"] == {"valeur": 3.0, "type": "float"},
     "a1 : 9 / 3 vaut 3.0 (float) ; 9 // 3 vaut 3 (int)")

_o, e2 = lancer(codes["a2"])
V.vf(Q["a2"], e2["b"] == 30)
V.ok((e2["a"], e2["b"]) == (10, 27) and POINTS["a2"] == {"a": 10, "b": 27} and FM.A2 == codes["a2"].strip().splitlines(),
     "a2 : b vaut 27 (calculé avec a = 9) ; 30 = 10 × 3 serait un recalcul ; figure = programme")

_o, e3 = lancer(codes["a3"])
V.ok((e3["x"], e3["y"], e3["z"]) == (7, 2, 2) and POINTS["a3"] == {"x": 7, "y": 2, "z": 2} and FM.A3 == codes["a3"].strip().splitlines(),
     "a3 : x = 7, y = 2, z = 2 ; figure = programme")
V.saisies(Q["a3"], e3["y"], 0)
V.ok(lancer(codes["a3"].replace("y = x - y", "y = 2 - y"))[1]["y"] == -3, "a3 : −3 (ancienne valeur de x reprise) est refusée")

env4 = {"a": 23, "b": 4}
val4 = [eval(bq(g), {}, env4) for g in Q["a4"]["gauche"]]
V.ok([repr(v) for v in val4] == [bq(d) for d in Q["a4"]["droite"]] == ["5", "3", "5.75", "39"] and POINTS["a4"] == val4,
     "a4 : 23 // 4 = 5, 23 % 4 = 3, 23 / 4 = 5.75, 4 ** 2 + 23 = 39 associés dans l'ordre")


def formule_juste(instr):
    if erreur(instr, {"a": 1, "b": 1}) == "SyntaxError":
        return False
    for a, b in ((12, 15), (7, 19), (20, 3), (0, 10)):
        env = {"a": a, "b": b}
        exec(instr, env)
        if abs(env["M"] - (2 * a + 3 * b) / 5) > 1e-12:
            return False
    return True


ok5 = [formule_juste(bq(c)) for c in Q["a5"]["choix"]]
V.cle(Q["a5"], ok5)
V.ok(ok5 == POINTS["a5"]["ok"] == [True, False, True, False, True] and erreur(bq(Q["a5"]["choix"][3])) == "SyntaxError"
     and abs(POINTS["a5"]["M"] - (2 * 12 + 3 * 15) / 5) < 1e-12 and (2 * 12 + 3 * 15) / 5 == 13.8,
     "a5 : trois instructions justes ; (2a + 3b) / 5 : SyntaxError ; M = 13,8 pour a = 12 et b = 15")

# ================================================================ quiz 2
V.titre("Quiz 2 : if, for, while")
s1, _e = lancer(codes["b1"])
V.ok(s1 == ["chaud"], f"b1 : le programme affiche {s1}")
V.cle(Q["b1"], [bq(c) == s1[0] for c in Q["b1"]["choix"]])
V.ok(POINTS["b1"] == {"t": 31, "tests": [31 >= 35, 31 >= 25]}, "b1_corrige : tests du schéma")

r2 = list(range(3, 12, 4))
V.vf(Q["b2"], r2 == [3, 7, 11])
V.ok(POINTS["b2"] == r2 and 15 >= 12, "b2_corrige : 3, 7, 11 ; 15 dépasse la borne")

s3, _e = lancer(codes["b3"])
V.ok(s3 == ["42"], f"b3 : le programme affiche {s3}")
V.saisies(Q["b3"], int(s3[0]), 0)
V.ok(lancer(codes["b3"].replace("range(1, 5)", "range(1, 6)"))[0] == ["89"] and lancer(codes["b3"].replace("range(1, 5)", "range(1, 4)"))[0] == ["19"]
     and POINTS["b3"][-1] == (4, 42), "b3 : un tour de trop donne 89, un de moins 19 (refusés) ; tableau du schéma")

et4 = Q["b4"]["etapes"]
morceaux = [re.findall(r"`([^`]*)`", e) for e in et4]
prog4 = "\n".join(["n = 0", "u = 800", "while u <= 10000:", "    u = 2 * u", "    n = n + 1", "print(n)"])
V.ok(morceaux[:4] == [["n = 0", "u = 800"], ["while u <= 10000:"], ["u = 2 * u", "n = n + 1"], ["print(n)"]],
     "b4 : les étapes donnent, dans l'ordre, initialisation, test, corps, affichage")
s4, e4 = lancer(prog4)
V.ok(s4 == ["4"] and e4["u"] == 12800 and 6400 <= 10000 < 12800 and "$4$" in et4[4] and "6" + BS + ",400" in et4[4] and "12" + BS + ",800" in et4[4],
     f"b4 : le programme reconstitué affiche {s4} (6 400 ≤ 10 000 < 12 800)")
V.ok(lancer(prog4.replace("while u <= 10000:", "while u > 10000:"))[0] == ["0"], "b4 : avec while u > 10000, aucun tour (erreur fréquente)")
V.ok([(n, u) for n, u, _t in POINTS["b4"]] == [(0, 800), (1, 1600), (2, 3200), (3, 6400), (4, 12800)], "b4_corrige : tableau du schéma")

s5, e5 = lancer(codes["b5"])
s5b, _e = lancer(codes["b5"].replace("n = 30", "n = 0"))
sans = codes["b5"].replace("    n = n - 7\n", "    if c > 1000:\n        break\n")
s5c, e5c = lancer(sans)
V.cle(Q["b5"], [s5 == ["5"], e5["n"] == 2, s5b == ["0"], e5c["c"] > 1000, int(s5[0]) == 30 % 7])
V.ok(e5["n"] == -5 and 30 % 7 == 2 and [n for _t, n, _b in POINTS["b5"]] == [30, 23, 16, 9, 2, -5], "b5 : n finit à −5 ; 30 % 7 = 2 ; tableau du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : conditions composées, listes, erreurs")
x = 14
v6 = eval("x > 5 and x % 5 == 0", {}, {"x": x})
V.cle(Q["c1"], [bq(c) == repr(v6) for c in Q["c1"]["choix"]])
V.ok(v6 is False and 14 % 5 == 4 and "`x = 14`" in Q["c1"]["enonce"] and POINTS["c1"] == [True, False, False], "c1 : 14 > 5 vrai, 14 % 5 = 4, donc False")

L2 = eval(re.search(r"`L = (\[.*?\])`", Q["c2"]["enonce"]).group(1))
V.vf(Q["c2"], L2[2] == 3)
V.ok(L2[2] == 11 and L2[1] == 3 and POINTS["c2"] == 11 and FM.C2 == L2, "c2 : L[2] vaut 11 ; 3 est L[1]")

s7, _e = lancer(codes["c3"])
V.ok(s7 == ["3"], f"c3 : le programme affiche {s7}")
V.saisies(Q["c3"], int(s7[0]), 0)
V.ok(lancer(codes["c3"].replace(" and v % 2 == 0", ""))[0] == ["4"] and POINTS["c3"] == 3, "c3 : sans la parité on trouve 4 (refusé)")

c4 = ["if n = 4:\n    pass", "total = prix + 2", "L = [4, 7, 1]\nprint(L[3])", 'r = "20" - 5']
err4 = [erreur(c) for c in c4]
V.ok(err4 == [bq(d) for d in Q["c4"]["droite"]] == POINTS["c4"], f"c4 : erreurs constatées {err4}, dans l'ordre des associations")
V.ok(bq(Q["c4"]["gauche"][0]) == "if n = 4:" and "`L = [4, 7, 1]`" in Q["c4"]["gauche"][2] and Q["c4"]["gauche"][3] == '`r = "20" - 5`',
     "c4 : instructions de l'énoncé = instructions testées")

essais = [k / 2 for k in range(-20, 30)]
neg = all((not (x > 3 and x < 8)) == (x <= 3 or x >= 8) for x in essais)
ou = all(bool(x == 2 or 5) == (x in (2, 5)) for x in essais)
L5 = [6, 1, 9]
V.cle(Q["c5"], [neg, ou, len(L5) == 3 and len(L5) - 1 == 2, 10 in range(0, 10, 2), True])
V.ok(POINTS["c5"] == [True, False, True, False, True] and (3 == 2 or 5) == 5, "c5 : verdicts du tableau ; x == 2 or 5 vaut 5 si x ≠ 2")

# ================================================================ épreuve
V.titre("Épreuve : les relevés de pluie")
V.cle(Q["x1"], [bq(c) == repr(PLUIE[4]) for c in Q["x1"]["choix"]])
V.ok(PLUIE[4] == 25 == POINTS["x1"] and PLUIE[3] == 0, "x1 : pluie[4] = 25 ; pluie[3] = 0 (erreur d'un rang)")

v8 = 100 / len(PLUIE)
V.vf(Q["x2"], isinstance(v8, int))
V.ok(v8 == 10.0 and POINTS["x2"] == {"v": 10.0, "t": "float", "t2": "int"}, "x2 : 100 / 10 vaut 10.0 (float)")

s9, _e = lancer(codes["x3"], {"pluie": PLUIE})
V.ok(s9 == ["50"], f"x3 : le programme affiche {s9}")
V.saisies(Q["x3"], int(s9[0]), 0)
V.ok(sum(PLUIE[4:9]) == 54 and sum(PLUIE[3:7]) == 33 and POINTS["x3"][-1] == (7, 17, 50), "x3 : 54 (indice 8 inclus) et 33 (décalage) refusés")

conds = [bq(g) for g in Q["x4"]["gauche"]]
nb4 = [sum(eval(c, {}, {"h": h}) for h in PLUIE) for c in conds]
V.ok([str(n) for n in nb4] == [d.strip("$") for d in Q["x4"]["droite"]] == ["3", "2", "5", "7"] and FM.X4 == conds
     and [sum(r) for r in POINTS["x4"]] == nb4, f"x4 : nombres de jours {nb4}, dans l'ordre des associations")

s10, _e = lancer(codes["x5"], {"pluie": PLUIE})
V.ok(s10 == ["faible"], f"x5 : le programme affiche {s10}")
V.cle(Q["x5"], [bq(c) == s10[0] for c in Q["x5"]["choix"]])
V.ok(POINTS["x5"] == {"h": 4, "tests": [False, False, True]}, "x5_corrige : tests du schéma")

s11, e11 = lancer(codes["x6"], {"pluie": PLUIE})
V.ok(s11 == ["8"] and e11["c"] == 65, f"x6 : le programme affiche {s11}, avec c = 65")
V.saisies(Q["x6"], int(s11[0]), 0)
V.ok([c for _j, c, _t in POINTS["x6"]] == [0, 0, 12, 15, 15, 40, 48, 48, 65], "x6_corrige : cumuls du schéma")

et12 = Q["x7"]["etapes"]
retraits = [0, 0, 1, 2, 0]
V.ok(["indenté une fois" in et12[2], "indenté deux fois" in et12[3], "sans indentation" in et12[4]] == [True] * 3, "x7 : indentations indiquées")
prog12 = "\n".join("    " * r + re.search(r"`([^`]*)`", e).group(1) for r, e in zip(retraits, et12))
s12, _e = lancer(prog12, {"pluie": PLUIE})
V.ok(s12 == ["31"] and max(PLUIE) == 31 and POINTS["x7"][-1] == 31, f"x7 : le programme reconstitué affiche {s12}")
V.ok(lancer(prog12.replace("print(m)", "    print(m)"), {"pluie": PLUIE})[0] != ["31"], "x7 : print dans la boucle affiche des maxima provisoires")

p13 = list(PLUIE)
p13.append(6)
v13 = [erreur("pluie[10]", {"pluie": PLUIE}) == "IndexError", list(range(1, 10)) == list(range(len(PLUIE))),
       sum(PLUIE) / len(PLUIE) == 10, erreur("if h = 0:\n    pass") is None, len(p13) == 11]
V.cle(Q["x8"], v13)
V.ok(POINTS["x8"] == v13 and erreur("if h = 0:\n    pass") == "SyntaxError", "x8_corrige : verdicts du tableau")

V.fin()
