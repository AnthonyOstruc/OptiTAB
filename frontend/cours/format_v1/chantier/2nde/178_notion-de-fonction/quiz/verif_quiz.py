# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Notion de fonction » (mathématiques Seconde, notion 178).

Chaque programme des énoncés est réellement exécuté (sorties de print capturées) ; les fonctions au hasard sont
testées avec des tirages imposés (randint remplacé par une suite connue), leurs probabilités sont dénombrées
exactement (fractions) et leurs fréquences simulées comparées ; les instructions fautives sont exécutées pour
constater l'erreur annoncée ; les programmes à remettre dans l'ordre sont reconstitués à partir des étapes, dans
l'ordre donné, puis exécutés ; valeurs des figures relues dans POINTS ; énoncés sans vert ni réponse ; lignes de
code de 38 caractères au plus (téléphone) ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import random
import re
import sys
from fractions import Fraction as Fr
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


def appel(f, *args):
    """Appelle une fonction en capturant ce qu'elle affiche : (valeur renvoyée, lignes affichées)."""
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        r = f(*args)
    return r, tampon.getvalue().split("\n")[:-1]


def erreur(code, env=None):
    """Nom de l'erreur provoquée par le code (compilation puis exécution), ou None."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code, "<q>", "exec"), dict(env or {}))
    except Exception as e:  # noqa: BLE001
        return type(e).__name__
    return None


def suite(valeurs):
    """randint de remplacement : renvoie les valeurs imposées, dans l'ordre, en vérifiant les bornes."""
    it = iter(valeurs)

    def tirage(a, b):
        v = next(it)
        assert a <= v <= b, (a, b, v)
        return v
    return tirage


def bq(t):
    m = re.fullmatch(r"`([^`]*)`", t.strip())
    return m.group(1) if m else None


def entiers(t):
    return [int(v) for v in re.findall(r"\$(\d+)\$", t)]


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
cours = (dossier / "cours_220.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_136.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P8[0:3], P8[3:5], P8[5:8]], "les trois quiz se partagent les huit parties (3 + 2 + 3)")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in QZ), "chaque partie d'un quiz a au moins une question")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "associer", "multi", "ordre"}, "les six types de question sont présents")
V.ok(EXO["parties"] == [P8[i] for i in (0, 1, 2, 3, 4, 5, 7)], "l'épreuve porte sur sept parties du cours (tout sauf l'approfondissement VII)")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")

codes = {q["id"]: programme(q["enonce"]) for q in V.QUESTIONS if programme(q["enonce"])}
codes["ex"] = programme(EXO["contexte"])
attendus = ["a1", "a2", "a3", "a4", "a5", "b2", "b3", "b5", "c1", "c2", "c3", "c4", "c5", "ex", "x3", "x4", "x6"]
V.ok(sorted(codes) == attendus, f"programmes affichés {sorted(codes)}")
_o, CTX = lancer(codes["ex"])
V.ok(codes["ex"] == FM.CONTEXTE, "épreuve : le programme du contexte est celui des figures")
prix, recette, duree = CTX["prix"], CTX["recette"], CTX["duree"]
for i, c in codes.items():
    longues = [ligne for ligne in c.splitlines() if len(ligne) > 38]
    V.ok(not longues, f"{i} : lignes de code de 38 caractères au plus (téléphone) {longues}")
    env = dict(CTX) if i.startswith("x") else {"randint": random.randint}
    V.ok(erreur(c, env) is None, f"{i} : le programme s'exécute sans erreur")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["5 * x - 3", "double_moins", "tarif_colis", "1.5 * (m - 2)", "carre_plus", "moy(8, 14)", "randint(2, 5)",
           "randint(1, 8) <= 3", "freq_grand", "$18$ fois", "freq_double", "x * x - 3 * x", "fact(4)", "x ** 3 - 20",
           "approche(10)", "2 * i + 1", "freq_un", "4 + 3 * (h - 1)", "recette(n, h)", "randint(1, 5)", "journee(1, 2, 4)",
           "range(2, 9, 2)", "prix(duree()) > 8", "heures_max"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("vélo", "colis", "jeton", "transporteur", "location"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figure d'énoncé : ni vert, ni orange, ni réponse
V.ok("otGreen" not in FIG["ex_enonce"] and "otOrange" not in FIG["ex_enonce"], "ex_enonce : énoncé sans vert ni orange")
tex = textes(FIG["ex_enonce"])
V.ok("$4$ €" in tex and sum(t == "$+" + BS + ",3$ €" for t in tex) == 4
     and not any(f"${v}$" in t for t in tex for v in (7, 10, 13, 16, 24)), "ex_enonce : 4 € puis + 3 € par heure ; aucun prix total")

# ================================================================ quiz 1
V.titre("Quiz 1 : définir, appeler, composer")
_o, e1 = lancer(codes["a1"])
r1 = e1["p"](4)
V.cle(Q["a1"], [bq(c) == repr(r1) for c in Q["a1"]["choix"]])
V.ok(r1 == 17 and 5 * (4 - 3) == 5 and 5 * 4 == 20 and POINTS["a1"]["p"] == 17, "a1 : p(4) = 17 ; distracteurs 5 × (4 − 3) = 5 et 5 × 4 = 20")

s2, e2 = lancer(codes["a2"])
V.vf(Q["a2"], e2["r"] == 11)
V.ok(s2 == ["11"] and e2["r"] is None and POINTS["a2"] == {"affiche": ["11"], "r": None}, "a2 : 11 est affiché, r vaut None")

_o, e3 = lancer(codes["a3"])
v3 = e3["tarif_colis"](6)
V.ok(v3 == 11.0 and isinstance(v3, float) and POINTS["a3"]["valeur"] == v3 and 5 + 1.5 * 6 == 14.0, f"a3 : tarif_colis(6) renvoie {v3} ; 14 (toute la masse) refusé")
V.saisies(Q["a3"], v3, 0)
V.ok([e3["tarif_colis"](m) for m in (1, 2, 10, 11)] == [5, 5, 17.0, 20], "a3 : contrôles aux bornes 2 et 10 (5, 5, 17, 20)")

_o, e4 = lancer(codes["a4"])
val4 = [eval(bq(g), e4) for g in Q["a4"]["gauche"]]
V.ok([repr(v) for v in val4] == [bq(d) for d in Q["a4"]["droite"]] == ["10", "20", "17", "2"] and POINTS["a4"] == val4,
     "a4 : appels 10, 20, 17, 2 associés dans l'ordre")

_o, e5 = lancer(codes["a5"])
moy = e5["moy"]
v5 = [e5["r"] == 11.0 and repr(e5["r"]) == "11.0", repr(moy(8, 14) + 1) == "12.0", e5["m"] == 11.0, moy(14, 8) == moy(8, 14),
      erreur("print(a)", {k: v for k, v in e5.items() if k != "__builtins__"}) is None]
V.cle(Q["a5"], v5)
V.ok(e5["m"] == 5 and erreur("print(a)", {"moy": moy, "m": 5, "r": e5["r"]}) == "NameError" and POINTS["a5"]["ok"] == v5,
     "a5 : le m du programme vaut toujours 5 ; print(a) provoque une NameError ; verdicts du schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : hasard et fréquence")
g = random.Random(178)
vus = {g.randint(2, 5) for _ in range(20000)}
V.cle(Q["b1"], [set(entiers(c)) == vus and "décimal" not in c for c in Q["b1"]["choix"]])
V.ok(vus == {2, 3, 4, 5} == set(POINTS["b1"]), "b1 : randint(2, 5) donne 2, 3, 4 et 5 (bornes incluses)")

_o, e6 = lancer(codes["b2"], {"randint": random.randint})
gagne = 0
for v in range(1, 9):
    e6["randint"] = suite([v])
    gagne += e6["jeton"]() == "gagné"
p6 = Fr(gagne, 8)
V.vf(Q["b2"], p6 == Fr(3, 8) and BS + "dfrac{3}{8}" in Q["b2"]["enonce"])
V.ok(p6 == Fr(3, 8) and POINTS["b2"] == {"favorables": [1, 2, 3], "total": 8}, "b2 : 3 tirages gagnants sur 8 équiprobables")

_o, e7 = lancer(codes["b3"], {"randint": random.randint})
tirs = [6, 5] * 9 + [1, 2, 3, 4] * 8
random.Random(3).shuffle(tirs)
e7["randint"] = suite(tirs)
f7 = e7["freq_grand"](50)
V.ok(len(tirs) == 50 and sum(t >= 5 for t in tirs) == 18 and f7 == 0.36, f"b3 : avec 18 résultats ≥ 5 sur 50 tirages imposés, l'appel renvoie {f7}")
V.saisies(Q["b3"], f7, 0)
V.ok(round(float(Fr(2, 6)), 2) == 0.33 and POINTS["b3"] == {"k": 18, "n": 50, "f": 0.36}, "b3 : 0,33 (la probabilité 2/6) est refusée")

et8 = Q["b4"]["etapes"]
niveaux = [[1], [1], [2, 2], [2, 3], [1]]
mots = {1: "une fois", 2: "deux fois", 3: "trois fois"}
V.ok(all(all(mots[n] in e for n in nv) for e, nv in zip(et8, niveaux)), "b4 : chaque étape annonce son indentation")
lignes8 = ["def freq_double(n):"]
for e, nv in zip(et8, niveaux):
    morceaux = re.findall(r"`([^`]*)`", e)
    V.ok(len(morceaux) == len(nv), f"b4 : « {e[:30]}… » contient {len(nv)} instruction(s)")
    lignes8 += ["    " * n + m for m, n in zip(morceaux, nv)]
prog8 = "\n".join(lignes8) + "\n"
V.ok(prog8 == codes["b5"], "b4 : le programme reconstitué dans l'ordre des étapes est celui affiché en b5")
_o, e8 = lancer(prog8, {"randint": random.randint})
e8["randint"] = suite([1, 1, 2, 3, 4, 4, 6, 5])
f8 = e8["freq_double"](4)
V.ok(f8 == 0.5, f"b4 : tirages imposés (1,1) (2,3) (4,4) (6,5) : 2 doubles sur 4, la fonction renvoie {f8}")
e8["randint"] = random.Random(8).randint
grand = e8["freq_double"](200000)
V.ok(abs(grand - 1 / 6) < 0.005, f"b4 : sur 200 000 lancers simulés, fréquence {grand:.4f} proche de 1/6")
mal8 = prog8.replace("    return k / n", "        return k / n")
_o, e8m = lancer(mal8, {"randint": random.Random(1).randint})
V.ok({e8m["freq_double"](50) for _ in range(200)} <= {0.0, 1 / 50}, "b4 : return sous le for → la fonction renvoie 0 ou 1/n (erreur fréquente)")

_o, e9 = lancer(codes["b5"], {"randint": random.Random(9).randint})
fd = e9["freq_double"]
deux = [fd(1000), fd(1000)]
six = [fd(6000) for _ in range(5)]
dans = codes["b5"].replace("    k = 0\n    for i in range(n):\n", "    for i in range(n):\n        k = 0\n")
_o, e9b = lancer(dans, {"randint": random.Random(10).randint})
res9b = {e9b["freq_double"](40) for _ in range(300)}
doubles = sum(1 for a in range(1, 7) for b in range(1, 7) if a == b)
v9 = [deux[0] != deux[1], all(x == 1 / 6 for x in six), abs(grand - 1 / 6) < 0.005, res9b == {0.0, 1 / 40}, False]
V.cle(Q["b5"], v9)
V.ok(dans != codes["b5"] and doubles == 6 and POINTS["b5"]["doubles"] == 6 and POINTS["b5"]["ok"] == v9
     and all(0 <= x <= 1 for x in six + deux), f"b5 : 6 doubles sur 36 couples ; fréquences {deux} ; verdicts du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : tableaux de valeurs, balayage, accumulateurs, erreurs")
s10, e10 = lancer(codes["c1"])
V.cle(Q["c1"], [bq(c) == s10[-1] for c in Q["c1"]["choix"]])
V.ok(s10 == ["0 0", "1 -2", "2 -2", "3 0"] and e10["v"](4) == 4 and POINTS["c1"] == s10, f"c1 : lignes affichées {s10} ; « 4 4 » serait un tour de trop")

_o, e11 = lancer(codes["c2"])
V.vf(Q["c2"], e11["fact"](4) == 24)
V.ok(e11["fact"](4) == 1 and POINTS["c2"] == {"faux": 1, "juste": 24}, "c2 : fact(4) renvoie 1 ; avec return après la boucle, 24")

_o, e12 = lancer(codes["c3"])
r12 = e12["approche"](10)
V.ok(r12 == 2.7 and 2.7 ** 3 < 20 < 2.8 ** 3 and POINTS["c3"]["r"] == 2.7, f"c3 : approche(10) renvoie {r12} (2,7³ < 20 < 2,8³)")
V.saisies(Q["c3"], r12, 0)
V.ok(POINTS["c3"]["cubes"] == [15.625, 17.576, 19.683, 21.952] and POINTS["c3"]["signes"] == [True, True, True, False], "c3_corrige : cubes et signes du schéma")

c13 = codes["c4"].replace("    return m, v", "    return s, s2, m, v")
_o, e13 = lancer(c13)
v13 = e13["stats"](4)
V.ok(c13 != codes["c4"] and [repr(v) for v in v13] == [bq(d) for d in Q["c4"]["droite"]] == ["16", "84", "4.0", "5.0"]
     and [bq(g) for g in Q["c4"]["gauche"]] == ["s", "s2", "m", "v"], f"c4 : à la fin de stats(4), s, s2, m, v valent {v13}")
V.ok(POINTS["c4"]["m"] == 4.0 and POINTS["c4"]["v"] == 5.0 and POINTS["c4"]["trace"][-1] == (3, 7, 16, 84), "c4_corrige : tableau de suivi du schéma")

_o, e14 = lancer(codes["c5"])
e14["randint"] = random.Random(14).randint
aff = set()
for _ in range(300):
    r, sortie = appel(e14["freq_un"], 100)
    aff.update(sortie)
corr = codes["c5"].replace("    for i in range(n):\n        k = 0\n", "    k = 0\n    for i in range(n):\n").replace("print(k / n)", "return k / n")
_o, e14c = lancer(corr)
e14c["randint"] = random.Random(15).randint
fc = e14c["freq_un"](100000)
v14 = ["        k = 0" in codes["c5"].split("for i in range(n):")[1], r is not None, "import randint" not in codes["c5"],
       aff == {"0.0", "0.01"}, abs(fc - 1 / 6) < 0.01]
V.cle(Q["c5"], v14)
V.ok(r is None and corr != codes["c5"] and POINTS["c5"] == v14, f"c5 : l'appel renvoie None et affiche {sorted(aff)} ; corrigée, fréquence {fc:.3f}")

# ================================================================ épreuve
V.titre("Épreuve : la location de vélos")
V.cle(Q["x1"], [bq(c) == repr(prix(3)) for c in Q["x1"]["choix"]])
V.ok(prix(3) == 10 and 4 + 3 * 3 == 13 and 4 * 3 == 12 and POINTS["x1"] == 10, "x1 : prix(3) = 10 ; 13 et 12 refusés")

V.vf(Q["x2"], recette(5, 2) == recette(2, 5))
V.ok((recette(5, 2), recette(2, 5)) == (35, 32) and POINTS["x2"] == {"r52": 35, "r25": 32}, "x2 : 35 et 32")

_o, e15 = lancer(codes["x3"], CTX)
r15 = e15["journee"](1, 2, 4)
V.ok(r15 == 24 and prix(7) == 22 and POINTS["x3"]["total"] == 24, f"x3 : journee(1, 2, 4) renvoie {r15} ; prix(7) = 22 refusé")
V.saisies(Q["x3"], r15, 0)

s16, _e = lancer(codes["x4"], CTX)
paires = [ligne.split() for ligne in s16]
V.ok([a for a, _b in paires] == [bq(g) for g in Q["x4"]["gauche"]] and [b for _a, b in paires] == [bq(d) for d in Q["x4"]["droite"]]
     and POINTS["x4"] == [7, 13, 19, 25], f"x4 : lignes affichées {s16}, associées dans l'ordre")

possibles = set()
for d in range(1, 6):
    CTX["randint"] = suite([d])
    possibles.add(prix(duree()))
CTX["randint"] = random.randint
V.cle(Q["x5"], [set(entiers(c)) == possibles for c in Q["x5"]["choix"]])
V.ok(possibles == {4, 7, 10, 13, 16} and set(POINTS["x5"].values()) == possibles, "x5 : prix possibles 4, 7, 10, 13, 16")

p17 = Fr(sum(prix(d) > 8 for d in range(1, 6)), 5)
_o, e17 = lancer(codes["x6"], CTX)
e17["randint"] = random.Random(17).randint
f17 = e17["freq"](200000)
V.ok(p17 == Fr(3, 5) and abs(f17 - 0.6) < 0.01 and POINTS["x6"]["p"] == 0.6, f"x6 : p = 3/5 ; fréquence simulée {f17:.4f}")
V.saisies(Q["x6"], p17, 0)

et18 = Q["x7"]["etapes"]
niv18 = [0, 1, 1, 2, 1]
V.ok("indenté" not in et18[0] and all(mots[n] in e for e, n in zip(et18[1:], niv18[1:])), "x7 : indentations annoncées")
prog18 = "\n".join("    " * n + re.search(r"`([^`]*)`", e).group(1) for e, n in zip(et18, niv18)) + "\n"
_o, e18 = lancer(prog18, CTX)
r18 = e18["heures_max"](30)
_o, e18b = lancer(prog18.replace("while prix(h + 1)", "while prix(h)"), CTX)
V.ok(r18 == 9 and prix(9) == 28 and prix(10) == 31 and e18b["heures_max"](30) == 10 and POINTS["x7"]["h"] == 9,
     "x7 : heures_max(30) renvoie 9 ; avec while prix(h), 10 (erreur fréquente)")

c19 = codes["ex"].replace("return 4\n", "print(4)\n").replace("return 4 + 3 * (h - 1)", "print(4 + 3 * (h - 1))")
_o, e19 = lancer(c19)
_o, e19j = lancer(codes["x3"], e19)
sans = codes["ex"].replace("from random import randint\n", "")
_o, e19s = lancer(sans)
e17["randint"] = random.Random(19).randint
v19 = [e17["freq"](1000) == e17["freq"](1000), erreur("journee(1, 2, 4)", e19j) == "TypeError",
       erreur("prix(2.5)", CTX) is not None, erreur("duree()", e19s) == "NameError", prix(0) == 4]
V.cle(Q["x8"], v19)
V.ok(c19.count("print(") == 2 and prix(2.5) == 8.5 and POINTS["x8"] == v19, "x8 : TypeError avec print, prix(2.5) = 8,5, NameError sans import ; verdicts du schéma")

V.fin()
