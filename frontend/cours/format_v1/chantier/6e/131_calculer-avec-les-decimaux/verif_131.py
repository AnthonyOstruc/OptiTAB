# -*- coding: utf-8 -*-
"""Vérification de la notion 131 (6e : calculer avec les décimaux).

1. Toutes les égalités numériques écrites dans le cours, la fiche et les exercices
   (formules $…$ et $$…$$, chaînes aligned) sont recalculées en rationnels exacts (sympy).
2. Les réponses des exercices (liste explicite) sont recalculées.
3. Les opérations posées des figures (additions, soustractions, multiplications,
   divisions) sont refaites chiffre par chiffre : résultats, retenues, produits
   partiels, lignes des divisions. Les tableaux de numération sont contrôlés.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, chaque corrigé complet, aucune mention
   du brevet, énoncés sans la réponse.

    python verif_131.py
"""
import ast
import json
import re
import sys
from pathlib import Path

from sympy import Rational

ICI = Path(__file__).resolve().parent
ok, ko = 0, []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


def R(s):
    """'34,8' ou '1\\,504' -> Rational exact."""
    s = s.replace("{,}", ".").replace(",", ".").replace("\\,", "").replace(" ", "")
    return Rational(s)


# ------------------------------------------------------------------ 1. égalités du texte
def latex_vers_python(expr):
    e = expr
    e = e.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\ ", "")
    e = e.replace("\\times", "*").replace("\\div", "/").replace("\\left", "").replace("\\right", "")
    e = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("{", "(").replace("}", ")")
    e = e.replace("&", "").strip()
    return e


# erreurs d'élèves citées volontairement (elles doivent être fausses)
ERREURS_VOULUES = {
    r"0{,}3 \times 0{,}2 = 0{,}6", r"7{,}2 \times 0{,}1 = 72", r"340 \times 0{,}001 = 0{,}034",
    r"0{,}4 \times 0{,}2 = 0{,}8",
}
SUR = re.compile(r"^[0-9.+\-*/() ]+$")


def eval_exacte(e):
    e = re.sub(r"(\d+(?:\.\d+)?)", r"Rational('\1')", e)
    return eval(e, {"Rational": Rational})


def egalites(texte, ou):
    n = 0
    blocs = re.findall(r"\$\$(.*?)\$\$", texte, flags=re.S)
    reste = re.sub(r"\$\$.*?\$\$", " ", texte, flags=re.S)
    blocs += re.findall(r"\$([^$]+)\$", reste)
    for b in blocs:
        b = b.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
        b = b.replace("\\\\", " ")
        if "=" not in b or "\\ldots" in b or "\\neq" in b or "\\approx" in b:
            continue
        if b.strip() in ERREURS_VOULUES:
            n += 1
            vals = [eval_exacte(latex_vers_python(m)) for m in b.split("=")]
            check(vals[0] != vals[1], f"{ou} : l'erreur citée « {b.strip()} » est en fait juste")
            continue
        morceaux = [latex_vers_python(m) for m in b.split("=")]
        if any(not m or not SUR.match(m) or m.lstrip()[0] in "*/" for m in morceaux):
            continue
        try:
            vals = [eval_exacte(m) for m in morceaux]
        except Exception as exc:  # noqa: BLE001
            ko.append(f"{ou} : formule illisible « {b.strip()} » ({exc})")
            continue
        n += 1
        check(all(v == vals[0] for v in vals), f"{ou} : égalité fausse « {b.strip()} » -> {vals}")
    return n


cours = (ICI / "cours_134.txt").read_text(encoding="utf-8")
fiche = (ICI / "fiche_201.txt").read_text(encoding="utf-8")
exos = (ICI / "exercices.txt").read_text(encoding="utf-8")
n_eg = egalites(cours, "cours") + egalites(fiche, "fiche") + egalites(exos, "exercices")
check(n_eg >= 120, f"trop peu d'égalités contrôlées ({n_eg})")
print(f"égalités recalculées dans les textes : {n_eg}")

# ------------------------------------------------------------------ 2. réponses (liste explicite)
REP = [
    # cours
    ("15,8 + 7,46", "23,26"), ("30 - 12,45", "17,55"), ("0,65 + 0,35", "1"), ("4,7 + 2,3", "7"), ("5,8 - 0,3", "5,5"),
    ("2,54 * 100", "254"), ("38,6 / 10", "3,86"), ("5,1 * 10", "51"), ("0,63 * 1000", "630"), ("7 / 100", "0,07"),
    ("125 / 1000", "0,125"), ("52 * 0,1", "5,2"), ("6,4 * 0,01", "0,064"), ("1500 * 0,001", "1,5"), ("46 * 0,01", "0,46"),
    ("0,7 * 0,4", "0,28"), ("3,6 * 1,5", "5,4"), ("36 * 15", "540"), ("4,25 * 3,6", "15,3"), ("425 * 36", "15300"),
    ("0,3 * 0,2", "0,06"), ("9,45 / 7", "1,35"), ("6,3 / 4", "1,575"), ("1,7 + 5,6 + 0,3", "7,6"), ("2,5 * 3,9 * 4", "39"),
    ("8,2 * 5", "41"), ("8,2 * 0,5", "4,1"), ("12 * 0,25", "3"), ("26,3 + 9,9", "36,2"), ("14,5 - 2,9", "11,6"),
    ("7,4 * 9", "66,6"), ("5,3 * 11", "58,3"), ("1,8 * 2,5", "4,5"), ("4,5 + 3,2", "7,7"), ("10 - 7,7", "2,3"),
    # 3230
    ("34,8 + 7,56", "42,36"), ("5,307 + 12,9 + 0,64", "18,847"), ("52,6 - 18,35", "34,25"), ("40 - 7,28", "32,72"),
    ("6,5 + 3,5", "10"), ("9,99 + 0,01", "10"), ("10 - 0,4", "9,6"), ("7,25 - 2,05", "5,2"), ("8,4 + 2,35", "10,75"),
    ("84 + 235", "319"), ("32,72 + 7,28", "40"),
    # 3231
    ("3,07 * 10", "30,7"), ("3,07 * 100", "307"), ("3,07 * 1000", "3070"), ("0,07 * 100", "7"), ("45,2 / 10", "4,52"),
    ("45,2 / 100", "0,452"), ("6 / 1000", "0,006"), ("0,8 * 1000", "800"), ("120 / 100", "1,2"), ("2,5 * 100", "250"),
    ("0,91 * 10", "9,1"), ("63 / 1000", "0,063"), ("48 / 100", "0,48"), ("12 * 10", "120"), ("1,5 * 10", "15"),
    # 3232
    ("0,3 * 0,6", "0,18"), ("3 * 6 * 0,01", "0,18"), ("2 * 1", "2"), ("0,4 * 1", "0,4"), ("2 * 0,3", "0,6"), ("0,4 * 0,3", "0,12"),
    ("2 + 0,4 + 0,6 + 0,12", "3,12"), ("2,4 * 1,3", "3,12"), ("24 * 13", "312"), ("312 / 100", "3,12"), ("312 * 0,01", "3,12"),
    # 3238
    ("45 * 0,1", "4,5"), ("9,6 * 0,1", "0,96"), ("380 * 0,01", "3,8"), ("3,8 * 0,01", "0,038"), ("2500 * 0,001", "2,5"),
    ("16,4 * 0,001", "0,0164"), ("7,2 * 0,1", "0,72"), ("0,5 * 0,01", "0,005"), ("340 * 0,001", "0,34"), ("56 * 0,1", "5,6"),
    ("0,9 * 10", "9"), ("4,3 * 0,01", "0,043"), ("12 * 100", "1200"), ("85 * 0,01", "0,85"), ("75 * 0,01", "0,75"), ("350 * 0,001", "0,35"),
    # 3239
    ("47 * 32", "1504"), ("4,7 * 32", "150,4"), ("4,7 * 3,2", "15,04"), ("0,47 * 3,2", "1,504"), ("0,47 * 0,32", "0,1504"),
    ("6,8 * 4,5", "30,6"), ("68 * 5", "340"), ("68 * 40", "2720"), ("12,4 * 0,35", "4,34"), ("124 * 5", "620"), ("124 * 30", "3720"),
    ("52 * 43", "2236"), ("86 * 26", "2236"), ("5,2 * 4,3", "22,36"), ("0,86 * 2,6", "2,236"), ("8 * 0,5", "4"), ("0,4 * 0,2", "0,08"),
    ("7 * 5", "35"), ("12 * 0,4", "4,8"),
    # 3240
    ("3,7 + 8,4 + 6,3", "18,4"), ("12,5 + 4,8 + 7,5 + 0,2", "25"), ("2,5 * 7,3 * 4", "73"), ("0,5 * 19,6 * 2", "19,6"),
    ("6,4 * 5", "32"), ("6,4 * 0,5", "3,2"), ("4,8 * 50", "240"), ("18 * 0,25", "4,5"), ("15,6 + 9,9", "25,5"),
    ("23,4 - 1,9", "21,5"), ("7,35 + 0,99", "8,34"), ("3,2 * 11", "35,2"), ("4,5 * 9", "40,5"), ("15,6 + 10 + 0,1", "25,7"),
    # 3241
    ("8,46 / 3", "2,82"), ("25,2 / 6", "4,2"), ("7,5 / 4", "1,875"), ("2,82 * 3", "8,46"), ("4,2 * 6", "25,2"), ("1,875 * 4", "7,5"),
    ("0,9 * 8", "7,2"), ("0,72 / 8", "0,09"), ("9,8 / 4", "2,45"), ("2,45 * 4", "9,8"), ("1875 * 4", "7500"),
    # 3250
    ("1,5 * 3,4", "5,1"), ("2,25 * 2,8", "6,3"), ("0,35 * 18,6", "6,51"), ("3 * 1,15", "3,45"), ("15 * 34", "510"),
    ("225 * 28", "6300"), ("35 * 186", "6510"), ("1860 * 35", "65100"), ("5,1 + 6,3 + 6,51 + 3,45", "21,36"),
    ("5,1 + 6,3", "11,4"), ("6,51 + 3,45", "9,96"), ("30 - 21,36", "8,64"), ("18,6 / 2", "9,3"), ("1,5 * 3", "4,5"),
    ("0,35 * 20", "7"), ("5 + 6 + 7 + 3", "21"),
    # 3249
    ("2 * (8,5 + 6,4)", "29,8"), ("120 * 0,01", "1,2"), ("29,8 - 1,2", "28,6"), ("28,6 * 2,35", "67,21"), ("286 * 235", "67210"),
    ("8,5 * 6,4", "54,4"), ("85 * 64", "5440"), ("4,5 * 3,2", "14,4"), ("45 * 32", "1440"), ("54,4 - 14,4", "40"),
    ("14,4 * 2,5", "36"), ("144 * 25", "3600"), ("36 * 0,85", "30,6"), ("36 * 85", "3060"), ("40 * 0,035", "1,4"),
    # 3244
    ("4 * 0,95", "3,8"), ("6 * 1,08", "6,48"), ("3 * 2,15", "6,45"), ("0,75 * 1,6", "1,2"), ("75 * 16", "1200"),
    ("3,8 + 6,48 + 6,45 + 1,2 + 7,9", "25,83"), ("3,8 + 6,48", "10,28"), ("6,45 + 1,2", "7,65"), ("4 + 6 + 6 + 1 + 8", "25"),
    ("120 * 0,8", "96"), ("96 - 25,83", "70,17"), ("70,17 / 3", "23,39"), ("23,39 * 3", "70,17"), ("0,045 * 100", "4,5"),
    ("0,045 * 20", "0,9"), ("0,045 * 120", "5,4"), ("6 - 5,4", "0,6"),
]
for expr, res in REP:
    e = re.sub(r"(\d+(?:,\d+)?)", lambda m: "Rational('%s')" % m.group(1).replace(",", "."), expr)
    v = eval(e, {"Rational": Rational})
    check(v == R(res), f"réponse fausse : {expr} = {res} (calcul : {v})")
# chaque réponse annoncée figure bien dans le texte
for expr, res in REP:
    tex = "$" + res.replace(",", "{,}") + "$"
    tex2 = res.replace(",", "{,}")
    if len(res.replace(",", "")) >= 4 and "," not in res:
        tex2 = "{:,}".format(int(res)).replace(",", "\\,")
    check(tex2 in cours + fiche + exos, f"valeur {res} absente des textes ({expr})")
# 3249 : 67,21 n'est pas un nombre « rond » ; ordre de grandeur cohérent
check(abs(R("67,21") - 30 * 2) < 10, "3249 : ordre de grandeur du grillage incohérent")
# 3250 : le fromage coûte moins que la moitié du prix au kilo
check(R("6,51") < R("18,6") / 2 < R("65,1"), "3250 : contrôle du fromage")
# 3244 : le lait suffit
check(R("0,045") * 120 <= 6, "3244 : lait insuffisant")
print(f"réponses recalculées : {len(REP)}")

# ------------------------------------------------------------------ 3. figures : opérations posées
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
arbre = ast.parse(src)
appels = {"addition": [], "soustraction": [], "multiplication": [], "division": [], "glisse": []}
for nd in ast.walk(arbre):
    if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id in appels:
        try:
            args = [ast.literal_eval(a) for a in nd.args]
            kw = {k.arg: ast.literal_eval(k.value) for k in nd.keywords if k.arg in ("retenues",)}
        except ValueError:
            continue
        appels[nd.func.id].append((args, kw))


def val(s):
    return R(s.replace("o", "0"))


def colonnes(s, rmin, rmax):
    """Chiffres de s (avec 'o') par rang, de rmin à rmax (0 si absent)."""
    ent, dec = (s.split(",") + [""])[:2] if "," in s else (s, "")
    d = {}
    for i, ch in enumerate(ent):
        d[len(ent) - 1 - i] = int(ch.replace("o", "0"))
    for j, ch in enumerate(dec):
        d[-(j + 1)] = int(ch.replace("o", "0"))
    return [d.get(r, 0) for r in range(rmin, rmax + 1)]


def rangs(s):
    ent, dec = (s.split(",") + [""])[:2] if "," in s else (s, "")
    return -len(dec), len(ent) - 1


def zeros_ajoutes_ok(s):
    """Les 'o' (zéros gris) ne peuvent être qu'en fin de partie décimale."""
    if "o" not in s:
        return True
    if "," not in s:
        return False
    dec = s.split(",")[1]
    return re.fullmatch(r"\d*o+", dec) is not None


for args, kw in appels["addition"]:
    termes, res = args[0], args[1]
    ret = sorted(kw.get("retenues", []))
    check(sum(val(t) for t in termes) == val(res), f"figure addition {termes} = {res} fausse")
    check(all(zeros_ajoutes_ok(t) for t in termes), f"figure addition {termes} : zéro gris mal placé")
    rmin = min(rangs(t)[0] for t in termes)
    rmax = max(rangs(t)[1] for t in termes)
    cols = [colonnes(t, rmin, rmax + 2) for t in termes]
    carry, vraies = 0, []
    for k, r in enumerate(range(rmin, rmax + 2)):
        tot = sum(c[k] for c in cols) + carry
        carry = tot // 10
        if carry:
            vraies.append(r + 1)
    check(sorted(vraies) == ret, f"figure addition {termes} : retenues {ret} au lieu de {vraies}")
    # même nombre de chiffres après la virgule pour tous les termes (zéros ajoutés)
    check(len({rangs(t)[0] for t in termes}) == 1, f"figure addition {termes} : zéros non complétés")

for args, kw in appels["soustraction"]:
    a, b, res = args[0], args[1], args[2]
    ret = sorted(kw.get("retenues", []))
    check(val(a) - val(b) == val(res), f"figure soustraction {a} - {b} = {res} fausse")
    rmin = min(rangs(a)[0], rangs(b)[0])
    rmax = rangs(a)[1]
    ca, cb = colonnes(a, rmin, rmax), colonnes(b, rmin, rmax)
    carry, vraies, chiffres_res = 0, [], []
    for k, r in enumerate(range(rmin, rmax + 1)):
        bas = cb[k] + carry
        if ca[k] < bas:
            vraies.append(r)
            chiffres_res.append(ca[k] + 10 - bas)
            carry = 1
        else:
            chiffres_res.append(ca[k] - bas)
            carry = 0
    check(sorted(vraies) == ret, f"figure soustraction {a} - {b} : retenues {ret} au lieu de {vraies}")

for args, kw in appels["multiplication"]:
    a, b, partiels, res = args[0], args[1], args[2], args[3]
    note = args[4]
    ia, ib = int(a.replace(",", "")), int(b.replace(",", ""))
    chif_b = [int(c) for c in reversed(b.replace(",", "")) ]
    attendus = []
    for k, c in enumerate(chif_b):
        if c == 0 and k == len(chif_b) - 1:
            continue  # chiffre 0 de tête (0,35)
        attendus.append(ia * c * 10 ** k)
    check([int(p.replace("o", "0")) for p in partiels] == attendus, f"figure multiplication {a} × {b} : produits partiels {partiels} au lieu de {attendus}")
    check(sum(attendus) == ia * ib, f"figure multiplication {a} × {b} : somme des partiels")
    nd = (len(a.split(",")[1]) if "," in a else 0) + (len(b.split(",")[1]) if "," in b else 0)
    check(R(res) == val(a) * val(b), f"figure multiplication {a} × {b} = {res} fausse")
    check(len(res.split(",")[1]) == nd, f"figure multiplication {a} × {b} : {nd} chiffres après la virgule attendus")
    check(f"{nd}$ chiffres" in note, f"figure multiplication {a} × {b} : note « {note} »")
    # les zéros gris des partiels sont les zéros de décalage
    for k, p in enumerate(partiels):
        check(p.endswith("o" * k) and "o" not in p[:len(p) - k], f"figure multiplication {a} × {b} : décalage du partiel {p}")


for args, kw in appels["division"]:
    dividende, diviseur, quotient, lignes = args
    d = int(diviseur)
    check(val(dividende) / d == R(quotient), f"figure division {dividende} ÷ {d} = {quotient} fausse")
    # reconstitution des lignes : chaque soustraction = multiple du diviseur, restes < diviseur
    reste = None
    chif = dividende.replace(",", "").replace("o", "0")
    for k, (txt, pf, moins) in enumerate(lignes):
        if moins:
            check(int(txt) % d == 0, f"figure division {dividende} ÷ {d} : {txt} n'est pas un multiple de {d}")
    # dernière ligne = reste nul
    check(lignes[-1][0] == "0", f"figure division {dividende} ÷ {d} : reste final non nul")
    # simulation pas à pas
    att = []
    courant = int(chif[0])
    i = 1
    p = len(chif) - 1
    while True:
        prod = (courant // d) * d
        att.append((prod, p))
        r = courant - prod
        if i >= len(chif):
            break
        courant = r * 10 + int(chif[i])
        att.append((courant, p - 1))
        i += 1
        p -= 1
    att.append((0, 0))
    lu = []
    for txt, pf, moins in lignes:
        lu.append((int(txt), pf))
    # on compare en ignorant les lignes « 0 » de tête si la figure ne les montre pas
    # (dans 8,46 ÷ 3 la ligne « 06 » est écrite)
    check([x for x in lu] == [x for x in att if not (x[0] == 0 and x != (0, 0))] or lu == att,
          f"figure division {dividende} ÷ {d} : lignes {lu} au lieu de {att}")

print("figures : %d additions, %d soustractions, %d multiplications, %d divisions contrôlées" % (
    len(appels["addition"]), len(appels["soustraction"]), len(appels["multiplication"]), len(appels["division"])))

# tableaux de numération : (nombre de départ, opération, résultat) dans les glisse(...)
GL = {"cours_glisse_mult": ("2,54", 100, "254"), "cours_glisse_div": ("38,6", Rational(1, 10), "3,86"),
      "ex3231_division_corrige": ("45,2", Rational(1, 100), "0,452"), "ex3238_corrige": ("3,8", Rational(1, 100), "0,038")}
for args, kw in appels["glisse"]:
    rg, lignes = args[0], args[1]
    nombres = [l[1] for l in lignes if l[1]]
    if len(nombres) == 2:
        a, b = nombres
        trouve = [k for k, v in GL.items() if v[0] == a and v[2] == b]
        check(len(trouve) == 1, f"tableau {a} -> {b} inconnu")
        if trouve:
            x, m, y = GL[trouve[0]]
            check(R(x) * m == R(y), f"tableau {x} × {m} = {y} faux")
    elif len(nombres) == 4:
        check([R(n) for n in nombres] == [R("3,07") * m for m in (1, 10, 100, 1000)], "tableau 3231 corrigé faux")
    elif len(nombres) == 1:
        check(nombres == ["3,07"], "tableau 3231 énoncé : il ne doit contenir que 3,07")
    for l in lignes:
        if l[1]:
            for r in range(rangs(l[1])[0], rangs(l[1])[1] + 1):
                check(r in rg, f"tableau : le rang {r} de {l[1]} n'a pas de colonne")

# figures de l'énoncé : sans la réponse
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

INTERDIT = {
    "ex3231_enonce": ["30{,}7", "307", "3070"],
    "ex3232_carre_enonce": ["18", "0{,}18"],
    "ex3232_rect_enonce": ["3{,}12", "0{,}12", "0{,}6"],
    "ex3249_enonce": ["14{,}4", "40", "28{,}6", "54{,}4"],
}
for nom, mots in INTERDIT.items():
    code = FIG.FIGURES[nom]
    textes = " ".join(re.findall(r"\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\};", code))
    for m in mots:
        check(not re.search(r"(?<![\d{])" + re.escape(m) + r"(?![\d}])", textes), f"{nom} : l'énoncé montre la réponse {m}")
# figures corrigées : les valeurs attendues y sont
ATTENDU = {
    "ex3232_carre_corrige": ["18", "0{,}18"],
    "ex3232_rect_corrige": ["3{,}12", "0{,}12", "0{,}6", "0{,}4"],
    "ex3249_corrige": ["14{,}4", "40", "28{,}6", "54{,}4"],
    "ex3250_corrige": ["21{,}36", "8{,}64", "30"],
    "ex3244_corrige": ["25{,}83", "70{,}17", "23{,}39", "96"],
    "cours_probleme": ["4{,}50", "3{,}20", "2{,}30", "7{,}70"],
    "cours_carre": ["28", "0{,}28"],
}
for nom, mots in ATTENDU.items():
    for m in mots:
        check(m in FIG.FIGURES[nom], f"{nom} : valeur {m} absente")
# barres proportionnelles
check(abs((21.36 + 8.64) - 30) < 1e-9 and abs(25.83 + 70.17 - 96) < 1e-9 and abs(4.5 + 3.2 + 2.3 - 10) < 1e-9, "barres")

# ------------------------------------------------------------------ 4. structure
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", exos, flags=re.M) if b.strip()]
ids_gardes = [int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1)) for b in blocs]
retires = [int(m.group(1)) for m in re.finditer(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8"), re.M)]
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
check(len(retires) == 11, f"{len(retires)} retirés au lieu de 11")
check(set(ids_gardes) == ids_en_ligne and not set(ids_gardes) & set(retires) and not set(retires) & ids_en_ligne,
      "les 10 gardés doivent être en ligne et les 11 retirés n'y être plus")
types = [b.splitlines()[0].replace("===", "").strip().split(" - ")[0] for b in blocs]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
titres = [b.splitlines()[0] for b in blocs]
check(len(set(titres)) == 10, "titres en double")
for b in blocs:
    t = b.splitlines()[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    nq_enonce = len(re.findall(r"^\d+\. ", b.split("Énoncé:")[1].split("Étapes:")[0], re.M))
    nq_etapes = len(re.findall(r"^## Question \d+", et, re.M))
    check(nq_enonce == nq_etapes, f"{t} : {nq_enonce} questions, {nq_etapes} corrigées")
    check(et.count("::: methode") >= nq_etapes and et.count("::: resultat") >= nq_etapes, f"{t} : méthode / résultat manquant")
    check("::: etape" in et, f"{t} : pas d'étape")
    check("::: attention" in et or "::: retenir" in et, f"{t} : ni erreur fréquente ni « À retenir »")
    sol = b.split("Solution:")[1]
    check(len(re.findall(r"^\d+\. ", sol, re.M)) == nq_enonce, f"{t} : solution incomplète")
    check(re.search(r"^Difficulté: (easy|medium|hard)$", b, re.M) is not None, f"{t} : difficulté")
tout = (cours + fiche + exos).lower()
check("brevet" not in tout, "mention du brevet")
check("\t" not in cours + fiche + exos, "tabulation dans un texte")
check(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", cours + fiche + exos), "caractère de contrôle")
check(cours.startswith("Titre: Calculer avec les décimaux\n"), "titre du cours")
check(fiche.startswith("Titre: Résumé : Calculer avec les décimaux\n"), "titre de la fiche")
# exemples du cours différents des exercices
for ex in ("15{,}8 + 7{,}46", "4{,}25 \\times 3{,}6", "9{,}45 \\div 7", "0{,}7 \\times 0{,}4", "2{,}54 \\times 100", "38{,}6 \\div 10"):
    check(ex not in exos, f"exemple du cours repris dans un exercice : {ex}")

print(f"\n{ok} contrôles réussis, {len(ko)} échec(s)")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
