# -*- coding: utf-8 -*-
r"""Vérification mathématique et structurelle de la notion 139 (6e : Horaires et durées).

    python verif_139.py

1. Chaînes de calcul : chaque relation (=, <, >) de chaque formule des textes (cours, fiche,
   énoncés, corrigés, solutions) est recalculée en rationnels exacts (sympy), dans deux
   lectures : nombres seuls, ou durées converties en secondes (« 3 h 85 min », « 8 h 34 »).
2. Réponses : chaque horaire, durée et conversion des exercices et des exemples du cours
   est recalculé en Python (arithmétique des horaires en secondes, modulo 24 h) et doit
   figurer dans le texte (corrigé et solution).
3. Figures : frises (étapes contiguës, somme = total, libellés recalculés et présents dans
   les corrigés), horloges (angles des aiguilles ↔ lecture), énoncés sans la réponse.
4. Structure : 10 exercices + 11 retirés = 21 Id en ligne, types et progression,
   rubriques, une partie de corrigé par question, erreur fréquente ou « À retenir »
   partout, aucune mention du brevet, tableaux de fiches horaires cohérents.
Code de sortie 0 seulement si tout est bon.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
R = sp.Rational
ok, ko = [0], []


def check(cond, msg):
    if cond:
        ok[0] += 1
    else:
        ko.append(msg)


def lire(nom):
    # espaces insécables (finir_textes.py, 01/12) lus comme des espaces : « 1 h 28 min » reste trouvé
    return (ICI / nom).read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")


COURS, FICHE, EXOS = lire("cours_147.txt"), lire("fiche_210.txt"), lire("exercices.txt")
META = json.loads(lire("source_en_ligne/meta.json"))


def blocs(texte):
    out = {}
    for b in re.split(r"^===[ \t]*$", texte, flags=re.M):
        b = b.strip()
        if not b:
            continue
        titre = b.splitlines()[0].replace("===", "", 1).strip()
        eid = re.search(r"^Id:\s*(\S+)", b, re.M).group(1)
        out[int(eid) if eid.isdigit() else eid] = (titre, b)
    return out


EX = blocs(EXOS)


def partie(b, rub):
    """Rubrique Énoncé / Étapes / Solution d'un bloc."""
    noms = ["Énoncé:", "Étapes:", "Solution:"]
    i = b.index(rub)
    fin = [b.index(n) for n in noms if n in b and b.index(n) > i]
    return b[i + len(rub): min(fin) if fin else len(b)]


# ====================================================================== 1. chaînes de calcul
FACT = {"h": 3600, "min": 60, "s": 1}
RELS_RE = re.compile(r"(\\leqslant|\\geqslant|\\neq|=|<|>)")


def nettoyer(s):
    s = s.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\!", "")
    s = s.replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    s = s.replace("&", " ").replace("\\quad", " ")
    s = re.sub(r"\\text\{([^{}]*)\}", r" \1 ", s)
    return " ".join(s.split()).strip().rstrip(".,;").strip()


def evaluer(s, mode):
    """mode 'nb' : nombres seuls ; mode 'sec' : durées en secondes (unités obligatoires)."""
    if mode == "nb":
        if re.search(r"[a-zA-Zé]", s):
            return None
        t = s
    else:
        if not re.search(r"\d\s*(h|min|s)\b", s):
            return None
        t = re.sub(r"(\d+)\s*h\s+(\d+)(?!\s*(?:min|s)\b)(?![\d.])", r"\1 h \2 min", s)

        def bloc(m):  # « 13 h 65 min » → (13*3600+65*60), une seule durée entre parenthèses
            paires = re.findall(r"(\d+(?:\.\d+)?)\s*(h|min|s)\b", m.group(0))
            return "(" + "+".join("%s*%d" % (v, FACT[u]) for v, u in paires) + ")"

        t = re.sub(r"(?:\d+(?:\.\d+)?\s*(?:h|min|s)\b\s*)+", bloc, t)
        if re.search(r"[a-zA-Zé]", t):
            return None
    if not re.fullmatch(r"[0-9.+\-*/() ]+", t) or not re.search(r"\d", t):
        return None
    t = re.sub(r"(\d+\.\d+|\d+)", lambda m: "R('%s')" % m.group(1), t)
    try:
        return sp.nsimplify(eval(t, {"R": R}))
    except Exception:
        return None


def relation(a, rel, b):
    return {"=": a == b, "<": a < b, ">": a > b, "\\neq": a != b,
            "\\leqslant": a <= b, "\\geqslant": a >= b}[rel]


def verifier_formule(f, ou):
    lignes = re.split(r"\\\\", f)
    n = 0
    prec = None  # côté gauche implicite des lignes « &= … » d'un aligned
    for ligne in lignes:
        ligne = re.sub(r"\\(begin|end)\{aligned\}", "", ligne)
        morceaux = RELS_RE.split(ligne)
        cotes, rels = morceaux[0::2], morceaux[1::2]
        if not rels:
            continue
        cotes = [nettoyer(c) for c in cotes]
        if cotes[0] == "" and prec is not None:
            cotes[0] = prec
        for i, rel in enumerate(rels):
            a, b = cotes[i], cotes[i + 1]
            bon = None
            for mode in ("nb", "sec"):
                va, vb = evaluer(a, mode), evaluer(b, mode)
                if va is not None and vb is not None:
                    bon = relation(va, rel, vb)
                    if bon:
                        break
            if bon is None:
                # nombre seul d'un côté, durée de l'autre (« 45 + 80 = 125 min ») : on ôte les unités
                a2, b2 = re.sub(r"\b(h|min|s)\b", "", a), re.sub(r"\b(h|min|s)\b", "", b)
                if not re.search(r"\d\s+\d", a2 + "|" + b2):
                    va, vb = evaluer(" ".join(a2.split()), "nb"), evaluer(" ".join(b2.split()), "nb")
                    if va is not None and vb is not None:
                        bon = relation(va, rel, vb)
            if bon is None:
                continue
            n += 1
            check(bon, f"{ou} : relation fausse « {a} {rel} {b} »")
        prec = cotes[-1] if cotes[-1] else prec
    return n


def formules(texte):
    out = re.findall(r"\$\$(.+?)\$\$", texte, flags=re.S)
    reste = re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)
    out += re.findall(r"\$([^$]+)\$", reste)
    return out


NB_REL = 0
for nom, texte in [("cours", COURS), ("fiche", FICHE)] + [(f"exercice {k}", v[1]) for k, v in EX.items()]:
    for fo in formules(texte):
        NB_REL += verifier_formule(fo, nom)
check(NB_REL >= 120, f"trop peu de relations vérifiées ({NB_REL})")

# tests de mutation : une égalité fausse doit être détectée
_avant = len(ko)
for faux in [r"3 \text{ h } 85 \text{ min} = 4 \text{ h } 15 \text{ min}", r"45 + 80 = 135 \text{ min}",
             r"10\,000 = 166 \times 60 + 30", r"0{,}3 \times 60 = 30"]:
    verifier_formule(faux, "mutation")
_detectees = len(ko) - _avant
del ko[_avant:]
check(_detectees == 4, f"tests de mutation : {_detectees} égalité(s) fausse(s) détectée(s) sur 4")


# ====================================================================== 2. réponses recalculées
def t(h, m=0, s=0):
    return 3600 * h + 60 * m + s


def hor(x, secondes=False):
    """Horaire (secondes depuis minuit, modulo 24 h) → « 8 h 34 », « 16 h 05 min 30 s »."""
    x %= 86400
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    if secondes:
        return "%d h %02d min %02d s" % (h, m, s)
    return "%d h" % h if m == 0 else "%d h %02d" % (h, m)


def dur(x):
    """Durée en secondes → « 1 h 45 min », « 1 min 25 s », « 40 min »."""
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    morceaux = []
    if h:
        morceaux.append("%d h" % h)
    if m or (h and s):
        morceaux.append(("%02d min" if h and m < 10 else "%d min") % m)
    if s:
        morceaux.append("%d s" % s)
    return " ".join(morceaux)


def a_plat(texte):
    """Texte sans balisage des formules : « 1 \\text{ h } 25 \\text{ min} » → « 1 h 25 min »."""
    s = re.sub(r"\\text\{([^{}]*)\}", r" \1 ", texte).replace("\\,", " ").replace("{,}", ",")
    return " ".join(s.split())


def present(chaine, texte, ou):
    check(chaine in texte or chaine in a_plat(texte), f"{ou} : « {chaine} » absent")


def sol(eid):
    return partie(EX[eid][1], "Solution:")


def etapes(eid):
    return partie(EX[eid][1], "Étapes:")


def enonce(eid):
    return partie(EX[eid][1], "Énoncé:")


# --- 3421 : horloges
H = {"A": (7, 20, 45), "B": (10, 55, 10), "C": (4, 5, 30)}
for k, (h, m, s) in H.items():
    present(hor(t(h, m, s), True), sol(3421), "3421 q1")
    present(hor(t(h, m, s), True), etapes(3421), "3421 q1 étapes")
present(hor(t(4 + 12, 5, 30), True), sol(3421), "3421 q2")
present("16:05:30", sol(3421), "3421 q2 digital")
check(45 == 9 * 5, "3421 q4 : 45 min = 9 × 5")
check(R(45, 60) == R(3, 4), "3421 q4 : trois quarts d'heure")

# --- 3419 : unités
for v in ["60 min ; 60 s ; 24 h ; 7 jours", "30 min ; 15 min ; 45 min", "100 ans ; 1 000 ans"]:
    present(v, etapes(3419), "3419 q2")
check(2028 % 4 == 0 and 2028 % 100 != 0, "3419 q4 : 2028 bissextile")
present("366 jours ; 29 jours", sol(3419), "3419 q4")
# programme de la sortie : cohérence des horaires (départ + car + visite avant le pique-nique)
check(t(8, 15) + t(1, 10) + t(2, 30) <= t(12, 30), "3419 : programme de la sortie incohérent")

# --- 3423 : durées
present(dur(t(14, 20) - t(13, 35)), sol(3423), "3423 q1")
present(dur(t(11, 25) - t(9, 40)), sol(3423), "3423 q2")
check(dur(t(11, 25) - t(9, 40)) == "1 h 45 min", "3423 q2 valeur")
check(t(1, 25) == t(2, 25) - t(1, 0) and dur(t(1) + 85 * 60) == "2 h 25 min", "3423 q3 : 1 h 85 min = 2 h 25 min")
present("2 h 25 min", etapes(3423), "3423 q3")
d4 = t(11, 1, 5) - t(10, 59, 40)
present(dur(d4), sol(3423), "3423 q4")
present("%d s" % d4, sol(3423), "3423 q4 en s")

# --- 3428 : fin / début
present(hor(t(20, 35) + 135 * 60), sol(3428), "3428 q1")
check(135 == 2 * 60 + 15, "3428 q1 conversion")
present(hor(t(11, 12) - t(2, 38)), sol(3428), "3428 q2")
fin3 = t(21, 50) + t(3, 25)
check(fin3 >= 86400, "3428 q3 : passage de minuit")
present(hor(fin3) + ", le lendemain", sol(3428), "3428 q3")
present(hor(t(16, 30) - 45 * 60 - t(1, 20)), sol(3428), "3428 q4")
check(t(14, 25) + 45 * 60 == t(15, 10) and t(15, 10) + t(1, 20) == t(16, 30), "3428 q4 vérification")

# --- 3429 : additions et soustractions
e = [t(1, 48), t(2, 37), t(1, 55)]
present(dur(e[0] + e[1]), sol(3429), "3429 q1")
present(dur(sum(e)), sol(3429), "3429 q2")
present(dur(t(7) - sum(e)), sol(3429), "3429 q3")
n = [t(0, 1, 12), t(0, 1, 25), 58, t(0, 1, 39)]
present(dur(sum(n)), sol(3429), "3429 q4")
check(12 + 25 + 58 + 39 == 134, "3429 q4 secondes")
check(sum(n) > t(0, 4, 57), "3429 q5 : record non battu")
present(dur(sum(n) - t(0, 4, 57)), sol(3429), "3429 q5")

# --- 3432 : conversions
for v, attendu in [(3 * 60 + 15, "195 min"), (5 * 60, "300 min"), (24 * 60, "1 440 min"),
                   (7 * 60 + 20, "440 s"), (65 * 60, "3 900 s")]:
    check(attendu.startswith(f"{v:,}".replace(",", " ")), f"3432 : {attendu} ≠ {v}")
    present(attendu, sol(3432), "3432 q1-2")
present(dur(250 * 60), sol(3432), "3432 q3a")
present(dur(1000 * 60), sol(3432), "3432 q3b")
present(dur(10000), sol(3432), "3432 q4")
j, hres = divmod(500, 24)
sem, jr = divmod(j, 7)
present(f"{sem} semaines {jr} jours {hres} heures", sol(3432), "3432 q5")
check(3 * 12 == 36 and 40 - 36 == 4, "3432 q6")

# --- 3426 : écriture décimale
for dec, mins in [("0.5", 30), ("0.25", 15), ("0.75", 45), ("0.1", 6)]:
    check(R(dec) * 60 == mins, f"3426 q1 {dec}")
for dec, attendu in [("1.5", "1 h 30 min"), ("2.25", "2 h 15 min"), ("3.4", "3 h 24 min"), ("0.8", "48 min")]:
    check(dur(int(R(dec) * 3600)) == attendu, f"3426 q2 {dec} → {attendu}")
    present(attendu, sol(3426), "3426 q2")
for secs, attendu in [(t(2, 45), "2,75 h"), (t(1, 12), "1,2 h"), (t(0, 36), "0,6 h")]:
    check(str(R(secs, 3600)).replace("/", "") and float(R(secs, 3600)) == float(attendu[:-2].replace(",", ".")),
          f"3426 q3 {attendu}")
    present(attendu, sol(3426), "3426 q3")
check(dur(int(R("1.3") * 3600)) == "1 h 18 min", "3426 q4")
present("1 h 18 min", sol(3426), "3426 q4")
check(R("1.4") * 60 < 85 < 90, "3426 q5")

# --- 3433 : fiche horaire (le tableau de l'énoncé est relu)
TAB = {}
for ligne in enonce(3433).splitlines():
    cases = [c.strip().replace(" ", " ") for c in ligne.strip().strip("|").split("|")]
    if len(cases) == 4 and cases[0] in ("Tours", "Amboise", "Blois", "Orléans"):
        TAB[cases[0]] = cases[1:]


def lit(c):
    m = re.fullmatch(r"(\d+) h (\d+)", c)
    return None if not m else t(int(m.group(1)), int(m.group(2)))


check(len(TAB) == 4, "3433 : tableau illisible")
for k in range(3):  # chaque train avance dans le temps
    hs = [lit(TAB[g][k]) for g in ("Tours", "Amboise", "Blois", "Orléans") if lit(TAB[g][k]) is not None]
    check(all(a < b for a, b in zip(hs, hs[1:])), f"3433 : horaires du TER {k + 1} non croissants")
check(TAB["Blois"][1] == "—", "3433 : TER 2 direct")
present(TAB["Blois"][2], sol(3433), "3433 q1")
d1 = lit(TAB["Orléans"][0]) - lit(TAB["Tours"][0])
d2 = lit(TAB["Orléans"][1]) - lit(TAB["Tours"][1])
present("TER 1 : " + dur(d1), sol(3433), "3433 q2")
present("TER 2 : " + dur(d2), sol(3433), "3433 q2")
present("%d min" % ((d1 - d2) // 60), sol(3433), "3433 q2 écart")
avant10 = [k for k in range(3) if lit(TAB["Orléans"][k]) < t(10)]
k3 = max(avant10, key=lambda k: lit(TAB["Amboise"][k]))
check(k3 == 1, "3433 q3 : TER 2")
present(dur(lit(TAB["Orléans"][1]) - lit(TAB["Amboise"][1])), sol(3433), "3433 q3")
quai = lit(TAB["Orléans"][1]) + 9 * 60 + 6 * 60
check(quai > t(9, 35), "3433 q4a : car manqué")
present(hor(quai), sol(3433), "3433 q4a")
retard_max = (t(9, 35) - 6 * 60 - lit(TAB["Orléans"][1])) // 60
present("%d minutes" % retard_max, sol(3433), "3433 q4b")

# --- 3436 : emploi du temps (le tableau de l'énoncé est relu)
CRENEAUX = []
for ligne in enonce(3436).splitlines():
    m = re.match(r"\|\s*(\d+) h (\d+) – (\d+) h (\d+)\s*\|\s*([^|]+?)\s*\|", ligne)
    if m:
        a, b = t(int(m.group(1)), int(m.group(2))), t(int(m.group(3)), int(m.group(4)))
        CRENEAUX.append((a, b, m.group(5)))
check(len(CRENEAUX) == 9, "3436 : tableau illisible")
check(all(x[1] == y[0] for x, y in zip(CRENEAUX, CRENEAUX[1:])), "3436 : créneaux non contigus")
cours_ = [c for c in CRENEAUX if c[2] not in ("Récréation", "Pause déjeuner")]
check(all(b - a == 55 * 60 for a, b, _ in cours_), "3436 : un cours ne dure pas 55 min")
check(len(cours_) == 7, "3436 : 7 cours")
pauses = {c[2]: c[1] - c[0] for c in CRENEAUX if c[2] in ("Récréation", "Pause déjeuner")}
present("récréation : " + dur(pauses["Récréation"]), sol(3436), "3436 q1")
present("déjeuner : " + dur(pauses["Pause déjeuner"]), sol(3436), "3436 q1")
present(dur(7 * 55 * 60), sol(3436), "3436 q2")
present(dur(CRENEAUX[-1][1] - CRENEAUX[0][0]), sol(3436), "3436 q3")
check(7 * 55 + 15 + 90 == (CRENEAUX[-1][1] - CRENEAUX[0][0]) // 60, "3436 q3 vérification")
present(dur(26 * 55 * 60), sol(3436), "3436 q4")
present(dur(t(26) - 26 * 55 * 60) + " de moins", sol(3436), "3436 q4 écart")

# --- 3439 : fiche horaire du bus
BUS = {"Mairie": [], "Musée": []}
NUM = []
for ligne in enonce(3439).splitlines():
    cases = [c.strip().replace(" ", " ") for c in ligne.strip().strip("|").split("|")]
    if len(cases) == 3 and cases[0].startswith("n° 70"):
        NUM.append(cases[0][3:])
        BUS["Mairie"].append(lit(cases[1]))
        BUS["Musée"].append(lit(cases[2]))
check(NUM == ["701", "703", "705", "707"] and None not in BUS["Mairie"] + BUS["Musée"], "3439 : tableau illisible")
check(all(b - a == 15 * 60 for a, b in zip(BUS["Mairie"], BUS["Mairie"][1:])), "3439 : un bus toutes les 15 min")
check(len(set(b - a for a, b in zip(BUS["Mairie"], BUS["Musée"]))) == 1, "3439 : trajets de durées différentes")
maint = t(13, 48)
k1 = min(k for k in range(4) if BUS["Mairie"][k] >= maint)
present(f"n° {NUM[k1]} ; il passe dans {(BUS['Mairie'][k1] - maint) // 60} min", sol(3439), "3439 q1")
noe = maint + 12 * 60
k2 = min(k for k in range(4) if BUS["Mairie"][k] >= noe)
check(k2 == 2, "3439 q2")
present(f"n° {NUM[k2]} de {hor(BUS['Mairie'][k2])}", sol(3439), "3439 q2")
present(dur(BUS["Musée"][k2] - BUS["Mairie"][k2]), sol(3439), "3439 q3")
fin_visite = BUS["Musée"][k2] + 10 * 60 + int(R("1.75") * 3600)
present(hor(fin_visite), sol(3439), "3439 q4")
abs_ = t(17, 12) - maint
present(dur(abs_), sol(3439), "3439 q5")
check(R(abs_, 3600) == R("3.4"), "3439 q5 décimal")
present("3,4 h", sol(3439), "3439 q5")

# --- exemples du cours et de la fiche
for chaine in ["1 h 28 min", "21 h 15", "11 h 45", "2 h 35 min", "4 h 16 min 25 s", "1 h 25 min",
               "6 h 50 min", "1 h 23 min 20 s", "4 jours 4 h", "2 h 12 min", "1 h 18 min"]:
    present(chaine, COURS, "cours")
check(dur(t(11, 15) - t(9, 47)) == "1 h 28 min", "cours : 9 h 47 → 11 h 15")
check(hor(t(18, 35) + t(2, 40)) == "21 h 15", "cours : spectacle")
check(hor(t(14, 5) - t(2, 20)) == "11 h 45", "cours : car")
check(dur(t(25, 15) - t(22, 40)) == "2 h 35 min", "cours : minuit")
check(dur(t(1, 47, 35) + t(2, 28, 50)) == "4 h 16 min 25 s", "cours : addition")
check(dur(t(3, 10) - t(1, 45)) == "1 h 25 min", "cours : soustraction")
check(dur(410 * 60) == "6 h 50 min" and dur(5000) == "1 h 23 min 20 s" and divmod(100, 24) == (4, 4), "cours : conversions")
check(dur(int(R("2.2") * 3600)) == "2 h 12 min" and R(54, 60) == R("0.9"), "cours : décimal")
check(dur(t(8, 21) - t(7, 50)) == "31 min" and dur(t(8, 51) - t(8, 20)) == "31 min" and t(8, 21) < t(8, 30) < t(8, 51),
      "cours : fiche horaire de la ligne 4")
check(R("0.4") * 60 == 24 and 3 * 60 + 20 == 200 and divmod(200, 60) == (3, 20), "fiche : exemples")
check(dur(t(11, 15) - t(9, 47)) == "1 h 28 min" and "1 h 28 min" in FICHE, "fiche : frise")
# exemples du cours différents des exercices
for chaine in ["9 h 47", "22 h 40", "18 h 35", "14 h 05", "410", "5 000", "2,2 h"]:
    check(chaine not in EXOS, f"exemple du cours « {chaine} » repris dans un exercice")

# ====================================================================== 3. figures
spec = importlib.util.spec_from_file_location("fig139", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
CORR = json.loads(lire("figures/correspondance.json"))
UTILISE = {}
for genre, d in CORR.items():
    for oid, pos in d.items():
        for p, v in pos.items():
            UTILISE.setdefault(v["fichier"][:-4], []).append((genre, oid, int(p)))

for nom, d in FIG.FRISES.items():
    pts = sorted(p[0] for p in d["points"])
    et = d.get("etapes", ())
    vertes = [e for e in et if e[2] in ("V", "Vg")]
    if vertes:
        bornes = sorted({e[0] for e in vertes} | {e[1] for e in vertes})
        check(all(any(e[0] == a and e[1] == b for e in vertes) for a, b in zip(bornes, bornes[1:]))
              or nom == "ex3433_correspondance", f"{nom} : étapes non contiguës")
    if d.get("total"):
        a, b = d["total"][0], d["total"][1]
        somme = sum(e[1] - e[0] for e in vertes)
        check(somme == b - a, f"{nom} : somme des étapes ≠ total")
        lib = FIG.duree(b - a)
        # le total figure dans le texte qui appelle la figure (corrigé ou cours)
        for genre, oid, p in UTILISE.get(nom, []):
            texte = COURS if genre == "cours" else FICHE if genre == "fiches" else EX[int(oid)][1]
            check(lib in texte or (nom == "ex3428_train" and "2 h 38 min" in texte), f"{nom} : total « {lib} » absent du texte ({oid})")
    for e in vertes:
        check(FIG.duree(e[1] - e[0]) in (e[3] if len(e) > 3 else FIG.duree(e[1] - e[0])), f"{nom} : libellé d'étape")
    check(nom in UTILISE, f"{nom} : figure jamais utilisée")
# libellés écrits dans les frises = horaires / durées recalculés
check(FIG.horaire(FIG.hm(24)) == "minuit" and FIG.horaire(FIG.hm(25, 15)) == "1 h 15", "frises : passage de minuit")
check(FIG.duree(FIG.hm(11, 25) - FIG.hm(9, 40)) == "1 h 45 min", "frises : durée")
# correspondance 3433 : 9 h 22 + 9 min = 9 h 31 ; + 6 min = 9 h 37 > 9 h 35
c = FIG.FRISES["ex3433_correspondance"]
check([p[0] for p in c["points"]] == [FIG.hm(9, 22), FIG.hm(9, 31), FIG.hm(9, 35), FIG.hm(9, 37)]
      and FIG.hm(9, 22) + 9 == FIG.hm(9, 31) and FIG.hm(9, 31) + 6 == FIG.hm(9, 37), "ex3433_correspondance")

# horloges : la lecture faite à partir des angles redonne l'heure
def relire(a_h, a_m, a_s):
    sec = round(((90 - a_s) % 360) / 6) % 60
    mi = ((90 - a_m) % 360) / 6
    he = ((90 - a_h) % 360) / 30
    return int(he), int(mi), sec


for nom, hms in list(FIG.HORLOGES["ex3421"].items()) + [("cours", FIG.HORLOGES["cours"])]:
    h, m, s = hms
    check(relire(*FIG.angles(h, m, s)) == (h % 12, m, s), f"horloge {nom} : aiguilles mal placées")
    check(H.get(nom, (h, m, s)) == (h, m, s), f"horloge {nom} : figure ≠ texte")
h, m, _ = FIG.HORLOGES["ex3421_placer"]
a_h, a_m, _ = FIG.angles(h, m, 0)
check(abs(((90 - a_m) % 360) - 270) < 1e-9, "horloge D : grande aiguille sur le 9")
check(abs(((90 - a_h) % 360) / 30 - 4.75) < 1e-9, "horloge D : petite aiguille aux trois quarts entre 4 et 5")
check(FIG.lecture(4, 38, 15) in FIG.FIGURES["cours_horloge"] and "4 h 38 min 15 s" in COURS, "horloge du cours")
# énoncés sans la réponse
check("min" not in FIG.FIGURES["ex3421_enonce"].replace("hMinute", ""), "ex3421_enonce donne la lecture")
check("1 h 45" not in FIG.FIGURES["ex3423_enonce"] and "total" not in FIG.FIGURES["ex3423_enonce"], "ex3423_enonce donne la réponse")
check(FIG.BANDES["ex3426_bande"] * 6 == 24, "bande 3426 : 0,4 h = 24 min")

# ====================================================================== 4. structure
ids_meta = {e["id"] for e in META["exercices"]}
retires = {int(m.group(1)) for m in re.finditer(r"^(\d+)", lire("exercices_retires.txt"), re.M)}
gardes = set(k for k in EX if isinstance(k, int))
check(len(EX) == 10 and gardes == set(EX), "10 exercices, sans nouveau-N")
check(gardes == ids_meta and not gardes & retires and not retires & ids_meta and len(retires) == 11,
      "les 10 gardés sont en ligne ; les 11 retirés n'y sont plus")
types = [EX[k][0].split(" - ")[0] for k in EX]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
diff = {"Découverte": "easy", "Entraînement": "medium", "Problème": "hard", "Synthèse": "hard"}
titres = set()
for k, (titre, b) in EX.items():
    check(re.search(r"^Difficulté:\s*%s\s*$" % diff[titre.split(" - ")[0]], b, re.M), f"{k} : difficulté")
    check(titre not in titres, f"{k} : titre en double")
    titres.add(titre)
    nq = len(re.findall(r"^\d+\. ", enonce(k), re.M))
    check(nq == len(re.findall(r"^## Question \d+", etapes(k), re.M)), f"{k} : questions ≠ parties du corrigé")
    check(nq == len(re.findall(r"^\d+\. ", sol(k), re.M)), f"{k} : questions ≠ réponses courtes")
    check(etapes(k).count("::: resultat") >= nq, f"{k} : résultat encadré manquant")
    check(etapes(k).count("::: methode") >= nq, f"{k} : méthode manquante")
    check("::: attention" in b and "::: retenir" in b, f"{k} : erreur fréquente / à retenir")
for nom, texte in [("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)]:
    check("brevet" not in texte.lower(), f"{nom} : mention du brevet")
    check("*" not in re.sub(r"\*\*[^*]+\*\*", "", texte), f"{nom} : étoile seule (italique involontaire)")
check(COURS.startswith("Titre: Horaires et durées") and FICHE.startswith("Titre: Résumé : Horaires et durées"), "titres")
# capacités du programme (BO n° 16 du 17 avril 2025) : chacune travaillée par au moins un exercice
CAPACITES = {
    "lire l'heure (aiguilles, digital, secondes)": [3421],
    "placer les aiguilles": [3421],
    "horaire / durée": [3419],
    "unités, année bissextile, siècle, millénaire, fractions d'heure": [3419, 3432],
    "durée entre deux horaires": [3423, 3433, 3436, 3439],
    "horaire de fin / de début, minuit": [3428, 3439],
    "additionner / soustraire des durées": [3429],
    "conversions (division euclidienne)": [3432, 3436],
    "écriture décimale ↔ heures-minutes": [3426, 3439],
    "fiches horaires de transport": [3433, 3439],
    "emploi du temps": [3436],
}
for cap, ids in CAPACITES.items():
    check(all(i in EX for i in ids), f"capacité non couverte : {cap}")

print(f"verif_139 : {ok[0]} contrôles OK, {len(ko)} échec(s) ; {NB_REL} relations de calcul relues")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
