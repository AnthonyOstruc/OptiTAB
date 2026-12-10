# -*- coding: utf-8 -*-
"""Vérification de la page « Problèmes de maths corrigés : CE1 ».

    python -X utf8 -B contenu/exercices-corriges/problemes-ce1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont relus dans le TikZ : schémas en barres à l'échelle (chaque
   morceau a la longueur de sa quantité, la même échelle dans les trois
   schémas de l'exercice 1, accolades au bon endroit), droite graduée du
   complément à son échelle et sauts d'une graduation à l'autre, dominos
   debout sur le sol, barques avec leurs places DANS la coque, sur le lac,
   sans se toucher, groupes de la question 3 ; les schémas des énoncés ne
   donnent pas les réponses.
4. Référencement et forme de la page (CE1 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, nombres jusqu'à 1 000, tables jusqu'à 10).
5. Les contextes et les calculs de la page ne viennent pas des chapitres de
   problèmes de CE1 de la plateforme ni des pages liées.

PCE1_TEXTE et PCE1_FIGURES (variables d'environnement) : autre formulaire.md,
ou autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import math
import os
import re
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("PCE1_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/problemes-ce1"
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


COUVERT = []


def arret_si(cond, quoi):
    """Données de l’énoncé illisibles : la suite n’aurait pas de sens, on s’arrête proprement."""
    if cond:
        print(f"{controles} contrôles : {quoi}, vérification arrêtée ; {len(erreurs)} erreur(s)")
        for e_ in erreurs[:40]:
            print("  ✗", e_)
        sys.exit(1)


def ecrit(fragment, quoi):
    """Le fragment doit être dans la page ; chaque endroit où il se trouve est « couvert »."""
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")
    i = CORPS.find(fragment)
    while i >= 0 and fragment:
        COUVERT.append((i, i + len(fragment)))
        i = CORPS.find(fragment, i + 1)


def lire(motif, quoi):
    m_ = re.search(motif, CORPS)
    ok(m_ is not None, f"donnée illisible dans la page : {quoi}")
    if m_ is None:
        return None
    COUVERT.append(m_.span())
    return m_.groups()


sys.path.insert(0, os.environ.get("PCE1_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"


def d(n):
    """Entier en LaTeX : 1\\,186 (espace fine dès 4 chiffres)."""
    s = str(n)
    return re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", s) if len(s) >= 4 else s


def entier(s):
    return int(s.replace(r"\,", ""))


def accolade_fin(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def valeur(s):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("\\times", "*")
    if re.search(r"[A-Za-z\\_'\[\];:€]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d+)", r"F('\1')", s)
    try:
        return F(eval(s, {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def somme(n, fois):
    return " + ".join([str(n)] * fois)


# ======================================================================= Exercice 1 : la ligne de dominos
g = lire(r"Ambre aligne \$(\d+)\$ dominos debout, les uns derrière les autres\. Timéo en aligne \$(\d+)\$ de moins qu’Ambre\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
A, M = int(g[0]), int(g[1])
lire(r"1\. Combien de dominos Timéo a-t-il alignés \?", "Ex1 Q1")
lire(r"2\. Ils mettent leurs deux lignes bout à bout\. Combien de dominos y a-t-il dans la grande ligne \?", "Ex1 Q2")
g = lire(r"3\. Ambre pousse le premier domino : \$(\d+)\$ dominos tombent, puis la chaîne s’arrête\. Combien de dominos restent debout \?", "Ex1 Q3")
arret_si(g is None, "question 3 de l’exercice 1 illisible")
TB = int(g[0])
ok((FIG.EX1_AMBRE, FIG.EX1_DE_MOINS, FIG.EX1_TOMBES) == (A, M, TB), "schémas : données de l’exercice 1")
T = A - M
L = A + T
DB = L - TB
C = (TB // 100 + 1) * 100
US, TS = A % 10 + T % 10, A // 10 + T // 10 + 1
OUBLI = (A // 10 + T // 10) * 10 + US % 10
ok(10 < M < 100 and M % 10 and A % 10 < M % 10 and 10 < T < A < 100 and US >= 10 and L == TS * 10 + US - 10 and L > 100 and OUBLI != L
   and TB < C < L and TB % 10 and 0 < DB < 100,
   "Ex1 : données cohérentes (soustraction avec retenue, addition qui passe la centaine, complément par la centaine)")
for phrase, quoi in (
        (rf"« ${M}$ de moins qu’Ambre » : Timéo a aligné moins de dominos qu’Ambre. On enlève ${M}$ à ${A}$.", "Ex1 Q1 méthode"),
        (rf"La barre de Timéo est celle d’Ambre, sans un morceau de ${M}$.", "Ex1 Q1 étape 1"),
        (rf"${A} - {M // 10 * 10} = {A - M // 10 * 10}$, puis ${A - M // 10 * 10} - {M % 10} = {T}$.", "Ex1 Q1 étape 2"),
        (rf"Timéo a aligné ${T}$ dominos.", "Ex1 Q1 résultat"),
        (rf"Ajouter parce que l’on voit le nombre ${M}$, et répondre « ${A + M}$ ». Timéo en a **moins** qu’Ambre : ${A} - {M} = {T}$, et ${T} < {A}$.", "Ex1 Q1 erreur"),
        (r"On réunit les deux lignes : c’est une addition.", "Ex1 Q2 méthode"),
        (rf"${A} + {T // 10 * 10} = {A + T // 10 * 10}$, puis ${A + T // 10 * 10} + {T % 10} = {L}$.", "Ex1 Q2 étape 1"),
        (rf"${L} - {T} = {A}$ : on retrouve les dominos d’Ambre.", "Ex1 Q2 étape 2"),
        (rf"La grande ligne compte ${L}$ dominos.", "Ex1 Q2 résultat"),
        (rf"Oublier la retenue en posant l’addition, et répondre « ${OUBLI}$ ». ${A % 10} + {T % 10} = {US}$ unités : on écrit ${US - 10}$ et on retient $1$ dizaine ; "
         rf"puis ${A // 10} + {T // 10} + 1 = {TS}$ dizaines, donc ${A} + {T} = {L}$.", "Ex1 Q2 erreur"),
        (rf"Les dominos tombés et les dominos debout forment, ensemble, la grande ligne de ${L}$ dominos : on cherche ce qu’il faut ajouter à ${TB}$ pour arriver à ${L}$.",
         "Ex1 Q3 méthode"),
        (rf"${TB} + {C - TB} = {C}$, puis ${C} + {L - C} = {L}$ : on a ajouté ${C - TB} + {L - C} = {DB}$.", "Ex1 Q3 étape 1"),
        (rf"${L} - {TB} = {DB}$, et ${TB} + {DB} = {L}$.", "Ex1 Q3 étape 2"),
        (rf"${DB}$ dominos restent debout.", "Ex1 Q3 résultat"),
        (rf"Additionner les deux nombres et répondre « ${L + TB}$ ». Les dominos tombés font partie de la grande ligne : on les enlève, ${L} - {TB} = {DB}$, "
         rf"et ${DB} < {L}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : les barques du lac
g = lire(r"Au lac du parc, on loue \$(\d+)\$ barques\. Dans chaque barque, il y a \$(\d+)\$ places\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
B, P = int(g[0]), int(g[1])
lire(r"1\. Combien de places y a-t-il en tout dans les barques \?", "Ex2 Q1")
g = lire(r"2\. Dimanche matin, les barques font \$(\d+)\$ promenades, et elles sont pleines à chaque promenade\. Combien de promeneurs sont montés dans les barques \?",
         "Ex2 Q2")
arret_si(g is None, "question 2 de l’exercice 2 illisible")
R = int(g[0])
g = lire(r"3\. Une classe de \$(\d+)\$ enfants arrive au lac\. Les enfants montent \$(\d+)\$ par barque\. Combien de barques prennent-ils \? Combien de barques restent "
         r"au ponton \?", "Ex2 Q3")
arret_si(g is None, "question 3 de l’exercice 2 illisible")
E, P3 = int(g[0]), int(g[1])
ok(P3 == P, "Ex2 Q3 : autant d’enfants par barque que de places")
ok((FIG.EX2_BARQUES, FIG.EX2_PLACES, FIG.EX2_PROMENADES, FIG.EX2_ENFANTS) == (B, P, R, E), "schémas : données de l’exercice 2")
PL = B * P
PAS = R * PL
PR = E // P
RS = B - PR
DZ, UN = PL // 10 * 10, PL % 10
ok(B % 2 == 0 and 2 <= P <= 5 and B <= 10 and E % P == 0 and 0 < PR < B and E - P > B and 1 < R < 10 and PAS < 1000 and UN and UN * R < 10 and DZ * R < 100
   and PL + R != PAS and B + P != PL,
   "Ex2 : données cohérentes (tables jusqu’à 10, barques par paires, groupes exacts, calcul de dizaines sans retenue)")
reste = f"${RS}$ barque reste" if RS == 1 else f"${RS}$ barques restent"
for phrase, quoi in (
        (rf"Il y a ${B}$ barques de ${P}$ places : on ajoute ${B}$ fois ${P}$, c’est ${B} \times {P}$.", "Ex2 Q1 méthode"),
        (rf"Deux barques ont ${P} + {P} = {2 * P}$ places ; avec ${B}$ barques, on fait ${B // 2}$ paires de barques.", "Ex2 Q1 étape 1"),
        (rf"${somme(2 * P, B // 2)} = {PL}$, donc ${B} \times {P} = {PL}$.", "Ex2 Q1 étape 2"),
        (rf"Il y a ${PL}$ places dans les barques.", "Ex2 Q1 résultat"),
        (rf"Additionner les deux nombres et répondre « ${B + P}$ ». Il y a ${B}$ groupes de ${P}$ places : ${B} + {P} = {B + P}$, alors que ${B} \times {P} = {PL}$.",
         "Ex2 Q1 erreur"),
        (rf"À chaque promenade, les ${PL}$ places sont prises : on ajoute ${R}$ fois ${PL}$.", "Ex2 Q2 méthode"),
        (rf"Une barre de ${PL}$ pour chaque promenade : ${somme(PL, R)} = {R} \times {PL}$.", "Ex2 Q2 étape 1"),
        (rf"${somme(DZ, R)} = {DZ * R}$ et ${somme(UN, R)} = {UN * R}$, donc ${somme(PL, R)} = {PAS}$.", "Ex2 Q2 étape 2"),
        (rf"Dimanche matin, ${PAS}$ promeneurs sont montés dans les barques.", "Ex2 Q2 résultat"),
        (rf"Ajouter ${R}$ au lieu de compter ${R}$ fois ${PL}$, et répondre « ${PL + R}$ ». Les ${PL}$ places servent ${R}$ fois : ${PL} + {R} = {PL + R}$, "
         rf"alors que ${R} \times {PL} = {PAS}$.", "Ex2 Q2 erreur"),
        (rf"On fait des groupes de ${P}$ enfants, un groupe par barque : on cherche dans la table de ${P}$ combien de groupes font ${E}$.", "Ex2 Q3 méthode"),
        (rf"${PR} \times {P} = {E}$ : les ${E}$ enfants remplissent ${PR}$ barques.", "Ex2 Q3 étape 1"),
        (rf"${B} - {PR} = {RS}$.", "Ex2 Q3 étape 2"),
        (rf"La classe prend ${PR}$ barques, et {reste} au ponton.", "Ex2 Q3 résultat"),
        (rf"Enlever ${P}$ à ${E}$ et répondre « ${E - P}$ barques ». Il n’y a que ${B}$ barques, et ${E - P} > {B}$ : on cherche combien de groupes de ${P}$ font ${E}$, "
         rf"${PR} \times {P} = {E}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# titres des questions et des étapes (les nombres des titres viennent des données)
QTITRES = [["Les dominos de Timéo", "La grande ligne", "Les dominos debout"], ["Les places", "Les promenades", "Les barques de la classe"]]
ETITRES = [["Le schéma en barres", "Le calcul", "Additionner", "Vérifier", "Compléter", "Vérifier"],
           ["Les barques deux par deux", "Le calcul", "Le schéma en barres", "Le calcul", f"La table de {P}", "Les barques qui restent"]]
SOUS_TITRES = ["« De moins que », réunir, ce qui reste · Facile · 15 minutes", "Multiplication, deux étapes, groupes égaux · Synthèse · 20 minutes"]
ok(re.findall(r"^\*([^*\n]+)\*$", CORPS, re.M) == SOUS_TITRES, f"sous-titres des exercices {re.findall(r'^[*]([^*\n]+)[*]$', CORPS, re.M)}")
parties_ex = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)[1:]
ok(len(parties_ex) == 2, "deux exercices")
for k, (txt, qt_, et_) in enumerate(zip(parties_ex, QTITRES, ETITRES)):
    lus = re.findall(r"^#### Question (\d) : (.+)$", txt, re.M)
    ok(lus == [(str(i + 1), t_) for i, t_ in enumerate(qt_)], f"Ex{k + 1} : titres des questions {lus}")
    ok(re.findall(r"^::: etape (.+)$", txt, re.M) == et_, f"Ex{k + 1} : titres des étapes {re.findall(r'^::: etape (.+)$', txt, re.M)}")

# ======================================================================= 1. Chaque relation
OPS = r"(=|<|>)"
stats = {"egalites": 0, "comparaisons": 0}


def enonces(txt):
    sortie = []
    for r_ in re.findall(r"\$([^$]+)\$", txt):
        for morceau in re.split(r"\\qquad|\\quad", r_):
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = [x.strip() for x in morceaux[0::2]], morceaux[1::2]
    if not all(membres):
        ok(False, f"{ou} : relation incomplète « {brut} »")
        return
    for i, op in enumerate(ops):
        a_, b_ = membres[i], membres[i + 1]
        va, vb = valeur(a_), valeur(b_)
        if va is None or vb is None:
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(va == vb, f"{ou} : égalité fausse « {brut} » ({a_} ≠ {b_})")
        else:
            stats["comparaisons"] += 1
            ok({"<": va < vb, ">": va > vb}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 32 and stats["comparaisons"] >= 3, f"relations lues : {stats}")

NBT = r"[+\u2212]?(?:\d{1,3}(?:\u00a0\d{3})+|\d+)"
MEMBRE = rf"{NBT}(?: [+\u2212×] {NBT})*"
CHAINE = rf"(?<![\w,./\u00a0])(?<![\w)] [+\u2212×] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/\u00a0])(?!,\d)(?! [+\u2212×] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(NBSP, "").replace(MOINS, "-").replace("×", "*")
    if not re.fullmatch(r"[\d()+\-* ]+", e):
        return None
    try:
        return F(eval(re.sub(r"(\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def relations_texte(txt, ou, cle):
    for m_ in re.finditer(CHAINE, txt):
        brut = m_.group(0)
        morceaux = re.split(r" (=|<|>) ", brut)
        vals = [calcul_texte(x) for x in morceaux[0::2]]
        for k, op in enumerate(morceaux[1::2]):
            a_, b_ = vals[k], vals[k + 1]
            if a_ is None or b_ is None:
                ok(False, f"{ou} : calcul illisible « {brut} »")
                continue
            texte_stats[cle] += 1
            ok({"=": a_ == b_, "<": a_ < b_, ">": a_ > b_}[op], f"{ou} : calcul faux « {brut} »")


# ======================================================================= 3. Les schémas
N_ = list(FIG.FIGURES)
fig = dict(FIG.FIGURES)
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"
FL = r"-\{Stealth\[length=2\.2mm\]\}"


def textes(code_):
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade_fin(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


def memes_textes(code_, attendus, quoi):
    lus = Counter(textes(code_))
    att = Counter(attendus)
    ok(lus == att, f"{quoi} : textes en trop {list((lus - att).elements())}, manquants {list((att - lus).elements())}")


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def textes_dans(code_, rect):
    x1, y1, x2, y2 = rect[-4:]
    return [t_ for o, x, y, t_ in noeuds(code_) if x1 < x < x2 and y1 < y < y2]


def rects(motif, code_):
    """Rectangles d'un style donné : (groupes du style…, x1, y1, x2, y2)."""
    res = []
    for m_ in re.finditer(motif + " " + P2 + " rectangle " + P2 + ";", code_):
        gr = m_.groups()
        res.append(gr[:-4] + tuple(float(v) for v in gr[-4:]))
    return res


def segments(motif, code_):
    return [tuple(float(v) for v in m_.groups()[-4:]) for m_ in re.finditer(motif + " " + P2 + " -- " + P2 + ";", code_)]


def barres(code_):
    """Morceaux de barre : (fond, bord, style, x1, y1, x2, y2), de haut en bas puis de gauche à droite."""
    res = rects(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.8pt((?:, dash pattern=[^\]]*)?)\]", code_)
    return sorted(res, key=lambda z: (-z[4], z[3]))


def accolades(code_):
    """Accolades : (couleur, x1, x2, y, en dessous ?, texte de l'étiquette)."""
    res = []
    for c_, mir, x1, y1, x2, y2 in re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_):
        x1, x2, y = float(x1), float(x2), float(y1)
        dy = -0.2 if mir else 0.2
        lab = [t_ for o, x, yy, t_ in noeuds(code_) if proche(x, (x1 + x2) / 2) and proche(yy, y + dy)]
        res.append((c_, x1, x2, y, bool(mir), lab[0] if len(lab) == 1 else None))
    return res


def arcs(code_):
    """Flèches en arc : (couleur, x départ, y départ, x arrivée, y arrivée, hauteur des points de contrôle)."""
    return [(c_, float(xa), float(ya), float(xb), float(yb), float(yc)) for c_, xa, ya, _, yc, _, _, xb, yb in
            re.findall(r"\\draw\[([^,\]]+), line width=1\.0pt, " + FL + r"\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";", code_)]


def guides(code_):
    return segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code_)


def chiffres_de(x):
    return re.findall(r"\d+", x.replace(r"\,", ""))


def sans_reponse(code_, reponses, quoi):
    lus = [n for t_ in textes(code_) for n in chiffres_de(t_)]
    for rep in reponses:
        ok(str(rep) not in lus, f"{quoi} : le schéma donne la réponse {rep}")


dl = FIG.deux_lignes
ECH = {1: [], 2: []}


def echelle(ex, b_, v, quoi):
    ECH[ex].append(((b_[5] - b_[3]) / v, quoi))


def nom_devant(code_, b_):
    """Nom écrit devant une barre (à gauche, à sa hauteur)."""
    return [t_ for o, x, y, t_ in noeuds(code_) if "anchor=east" in o and proche(y, (b_[4] + b_[6]) / 2, 0.002) and x < b_[3]]


def bout_a_bout(bs):
    return all(proche(bs[k][5], bs[k + 1][3]) and proche(bs[k][4], bs[k + 1][4]) and proche(bs[k][6], bs[k + 1][6]) for k in range(len(bs) - 1))


def couleur_de(code_, texte_):
    return [re.search(r"text=([^,\]]+)", o).group(1) for o, x, y, t_ in noeuds(code_) if t_ == texte_]


# --- Exercice 1, énoncé : la ligne de dominos et les deux panneaux
code = fig[N_[0]]
memes_textes(code, ["Ambre", f"${A}$ dominos", "Timéo", f"${M}$ de moins qu’Ambre"], "énoncé Ex1")
sol = segments(r"\\draw\[otMuted, line width=0\.9pt\]", code)
dominos = sorted(rects(r"\\filldraw\[fill=white, draw=([^,\]]+), line width=0\.8pt, rounded corners=1\.5pt\]", code), key=lambda z: z[1])
ok(len(sol) == 1 and proche(sol[0][1], sol[0][3]), "énoncé Ex1 : un sol horizontal")
ok(len(dominos) >= 8 and all(dm[0] == FIG.NAVY for dm in dominos), f"énoncé Ex1 : au moins 8 dominos de la même couleur ({len(dominos)})")
pips = [(float(x), float(y)) for x, y in re.findall(r"\\fill\[otNavy\] " + P2 + r" circle \(0\.042\);", code)]
milieux = segments(r"\\draw\[otNavy, line width=0\.6pt\]", code)
if sol and dominos:
    ys, xs_sol = sol[0][1], sorted((sol[0][0], sol[0][2]))
    w0, h0 = dominos[0][3] - dominos[0][1], dominos[0][4] - dominos[0][2]
    ok(all(proche(dm[2], ys) and proche(dm[3] - dm[1], w0) and proche(dm[4] - dm[2], h0) for dm in dominos) and h0 > w0,
       "énoncé Ex1 : dominos debout, tous pareils, posés sur le sol")
    ok(all(dominos[k + 1][1] - dominos[k][3] >= 0.15 for k in range(len(dominos) - 1)) and xs_sol[0] < dominos[0][1] and dominos[-1][3] < xs_sol[1],
       "énoncé Ex1 : dominos séparés, dans la longueur du sol")
    ok(len(milieux) == len(dominos) and all(any(proche(s_[1], (dm[2] + dm[4]) / 2) and dm[1] < s_[0] < s_[2] < dm[3] for s_ in milieux) for dm in dominos),
       "énoncé Ex1 : le trait du milieu de chaque domino")
    for k_, dm in enumerate(dominos):
        ym = (dm[2] + dm[4]) / 2
        haut = [p_ for p_ in pips if dm[1] < p_[0] < dm[3] and ym + 0.06 < p_[1] < dm[4] - 0.06]
        bas = [p_ for p_ in pips if dm[1] < p_[0] < dm[3] and dm[2] + 0.06 < p_[1] < ym - 0.06]
        ok(1 <= len(haut) <= 3 and 1 <= len(bas) <= 3, f"énoncé Ex1 : points du domino {k_ + 1} dans ses deux moitiés")
    ok(sum(1 for p_ in pips if any(dm[1] < p_[0] < dm[3] and dm[2] < p_[1] < dm[4] for dm in dominos)) == len(pips), "énoncé Ex1 : aucun point hors d’un domino")
pan = sorted(rects(r"\\filldraw\[fill=otNavy!6, draw=otNavy!50, line width=0\.8pt, rounded corners=4pt\]", code), key=lambda z: z[0])
ok(len(pan) == 2 and [textes_dans(code, p_) for p_ in pan] == [["Ambre", f"${A}$ dominos"], ["Timéo", f"${M}$ de moins qu’Ambre"]],
   "énoncé Ex1 : panneau d’Ambre à gauche, de Timéo à droite, avec leurs textes")
if len(pan) == 2 and sol:
    ok(pan[0][2] + 0.2 < pan[1][0] and max(p_[3] for p_ in pan) + 0.3 < sol[0][1], "énoncé Ex1 : panneaux séparés, sous la ligne de dominos")
ok(couleur_de(code, "Ambre") == couleur_de(code, f"${A}$ dominos") == [FIG.NAVY] and couleur_de(code, "Timéo") == couleur_de(code, f"${M}$ de moins qu’Ambre") == [FIG.ORANGE],
   "énoncé Ex1 : Ambre en bleu, Timéo en orange, comme dans les schémas")
sans_reponse(code, (T, L, DB), "énoncé Ex1")

# --- Ex1 Q1 : Ambre, puis Timéo = Ambre sans un morceau de 18
code = fig[N_[1]]
b1 = barres(code)
ok([b_[0] for b_ in b1] == ["otNavy!22", "otOrange!30", "white"] and len(b1) == 3 and b1[2][1] == "otRed" and b1[2][2].startswith(", dash pattern"),
   "Ex1 Q1 : barre d’Ambre, puis Timéo et le morceau en moins en pointillés rouges")
if len(b1) == 3:
    ok(proche(b1[0][3], b1[1][3]) and bout_a_bout(b1[1:]) and proche(b1[2][5], b1[0][5]) and b1[0][4] > b1[1][4],
       "Ex1 Q1 : barres alignées à gauche, le morceau en moins finit au bout de la barre d’Ambre")
    ok(nom_devant(code, b1[0]) == ["Ambre"] and nom_devant(code, b1[1]) == ["Timéo"], "Ex1 Q1 : le prénom devant chaque barre")
    for b_, v in zip(b1, (A, T, M)):
        echelle(1, b_, v, "Ex1 Q1")
    ok([textes_dans(code, b_) for b_ in b1] == [[f"${A}$"], [f"${T}$"], []], "Ex1 Q1 : nombres dans les barres")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b1[2][3]) and proche(acc[0][2], b1[2][5]) and acc[0][5] == f"${M}$ de moins" and acc[0][0] == "otRed",
       "Ex1 Q1 : accolade « de moins » sous le morceau en pointillés")
    ok(any(proche(x1, b1[0][5]) and proche(x2, b1[0][5]) and proche(max(y1, y2), b1[0][4]) and proche(min(y1, y2), b1[1][6]) for x1, y1, x2, y2 in guides(code)),
       "Ex1 Q1 : pointillés du bout de la barre d’Ambre à celle de Timéo")
memes_textes(code, ["Ambre", "Timéo", f"${A}$", f"${T}$", f"${M}$ de moins", rf"Timéo : ${A} - {M} = {T}$"], "Ex1 Q1")

# --- Ex1 Q2 : les deux lignes bout à bout
code = fig[N_[2]]
b2 = barres(code)
ok([b_[0] for b_ in b2] == ["otNavy!22", "otOrange!30"], "Ex1 Q2 : Ambre puis Timéo")
if len(b2) == 2:
    ok(bout_a_bout(b2), "Ex1 Q2 : les deux lignes bout à bout")
    for b_, v in zip(b2, (A, T)):
        echelle(1, b_, v, "Ex1 Q2")
    ok([textes_dans(code, b_) for b_ in b2] == [[f"Ambre : ${A}$"], [f"Timéo : ${T}$"]], "Ex1 Q2 : texte dans chaque barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b2[0][3]) and proche(acc[0][2], b2[1][5]) and acc[0][5] == rf"${A} + {T} = {L}$ dominos",
       "Ex1 Q2 : accolade sous les deux lignes")
memes_textes(code, [f"Ambre : ${A}$", f"Timéo : ${T}$", rf"${A} + {T} = {L}$ dominos"], "Ex1 Q2")

# --- Ex1 Q3 : la grande ligne, les dominos tombés et debout, la droite du complément
code = fig[N_[3]]
b3 = barres(code)
ok([b_[0] for b_ in b3] == ["otNavy!22", "otGreenDark!22"], "Ex1 Q3 : les dominos tombés puis les dominos debout")
if len(b3) == 2:
    ok(bout_a_bout(b3), "Ex1 Q3 : tombés et debout bout à bout")
    for b_, v in zip(b3, (TB, DB)):
        echelle(1, b_, v, "Ex1 Q3")
    ok([textes_dans(code, b_) for b_ in b3] == [[f"${TB}$ dominos tombés"], [f"${DB}$"]], "Ex1 Q3 : texte dans chaque barre")
    acc = accolades(code)
    att = [(False, b3[0][3], b3[1][5], f"la grande ligne : ${L}$ dominos", "otInk"), (True, b3[1][3], b3[1][5], dl(f"${DB}$ restent", "debout"), "otGreenDark")]
    ok(len(acc) == 2 and all(any(a_[4] == m and proche(a_[1], x1) and proche(a_[2], x2) and a_[5] == lab and a_[0] == c_ for a_ in acc) for m, x1, x2, lab, c_ in att),
       "Ex1 Q3 : accolades de la grande ligne et des dominos debout")
axe = segments(r"\\draw\[otInk, line width=0\.9pt, " + FL + r"\]", code)
gr = sorted([s_ for s_ in segments(r"\\draw\[otInk, line width=0\.9pt\]", code) if proche(s_[0], s_[2])], key=lambda z: z[0])
ok(len(axe) == 1 and len(gr) == 3, "Ex1 Q3 : une droite et trois graduations")
if len(axe) == 1 and len(gr) == 3:
    ya = axe[0][1]
    ok(proche(axe[0][1], axe[0][3]) and axe[0][0] < gr[0][0] and axe[0][2] > gr[-1][0] and all(min(s_[1], s_[3]) < ya < max(s_[1], s_[3]) for s_ in gr),
       "Ex1 Q3 : graduations sur la droite")
    if b3:
        ok(ya < min(b_[4] for b_ in b3) - 1.0, "Ex1 Q3 : la droite sous le schéma en barres")
    xs = [s_[0] for s_ in gr]
    ok(abs(((xs[1] - xs[0]) / (C - TB)) / ((xs[2] - xs[1]) / (L - C)) - 1) < 0.01, "Ex1 Q3 : droite graduée à l’échelle")
    for x_, v in zip(xs, (TB, C, L)):
        lab = [t_ for o, x, y, t_ in noeuds(code) if proche(x, x_) and y < ya and "anchor=north" in o]
        ok(lab == [f"${v}$"], f"Ex1 Q3 : {v} sous sa graduation")
    ar = sorted(arcs(code), key=lambda z: z[1])
    ok(len(ar) == 2, "Ex1 Q3 : deux sauts")
    if len(ar) == 2:
        for (c_, xa, y1, xb, y2, yc), x0, x1, saut_ in zip(ar, xs, xs[1:], (C - TB, L - C)):
            ok(c_ == "otGreenDark" and proche(xa, x0) and 0 < x1 - xb <= 0.04 and proche(y1, y2) and y1 > ya, f"Ex1 Q3 : saut de {saut_} d’une graduation à la suivante")
            sommet = y1 + 0.75 * (yc - y1)
            lab = [(y, t_) for o, x, y, t_ in noeuds(code) if proche(x, (xa + xb) / 2) and y > y1]
            ok([t_ for _, t_ in lab] == [f"$+{saut_}$"] and all(y >= sommet + 0.05 for y, _ in lab), f"Ex1 Q3 : « +{saut_} » au-dessus de son saut, sans le toucher")
memes_textes(code, [f"${TB}$ dominos tombés", f"${DB}$", f"la grande ligne : ${L}$ dominos", dl(f"${DB}$ restent", "debout"), f"${TB}$", f"${C}$", f"${L}$",
                    f"$+{C - TB}$", f"$+{L - C}$", rf"${C - TB} + {L - C} = {DB}$, et ${TB} + {DB} = {L}$"], "Ex1 Q3")
ok(len(ECH[1]) == 7 and all(abs(e_ / ECH[1][0][0] - 1) < 0.004 for e_, _ in ECH[1]), f"exercice 1 : même échelle dans les trois schémas {[round(e_ * 1000, 4) for e_, _ in ECH[1]]}")

# --- les barques : coque en trapèze et places en ronds
COQUE = (r"\\filldraw\[fill=otOrange!25, draw=otOrange!80!black, line width=0\.8pt\] " + P2 + " -- " + P2 + " -- " + P2 + " -- " + P2 + " -- cycle;")
STYLES = {"vide": r"fill=white, draw=otNavy", "place": r"fill=otNavy, draw=otNavy", "enfant": r"fill=otRed, draw=otRed!70!black"}


def barques(code_):
    """Barques : (x bas gauche, x bas droit, y bas, x haut gauche, x haut droit, y haut, [(style, x, y, r)…]), de haut en bas puis de gauche à droite."""
    ronds = []
    for nom_, st_ in STYLES.items():
        for x, y, r in re.findall(r"\\filldraw\[" + re.escape(st_).replace(r"\ ", " ") + r", line width=0\.6pt\] " + P2 + r" circle \((\d+\.\d{3})\);", code_):
            ronds.append((nom_, float(x), float(y), float(r)))
    res = []
    for m_ in re.findall(COQUE, code_):
        v = [float(z) for z in m_]
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = (v[0], v[1]), (v[2], v[3]), (v[4], v[5]), (v[6], v[7])
        ok(proche(y1, y2) and proche(y3, y4) and y3 > y1 and x1 < x2 and x4 < x1 and x3 > x2 and proche(x1 + x2, x3 + x4), "barque : coque en trapèze symétrique, bord haut plus large")
        dedans = [z for z in ronds if x1 < z[1] - z[3] and z[1] + z[3] < x2 and y1 < z[2] - z[3] and z[2] + z[3] < y3]
        res.append((x1, x2, y1, x4, x3, y3, sorted(dedans, key=lambda z: z[1])))
    ok(sum(len(b_[6]) for b_ in res) == len(ronds), "barques : chaque place est dans une coque")
    for b_ in res:
        pl = b_[6]
        ok(all(pl[k + 1][1] - pl[k][1] > pl[k][3] + pl[k + 1][3] + 0.02 for k in range(len(pl) - 1)) and len({round(z[2], 3) for z in pl}) <= 1,
           "barque : places alignées, sans se toucher")
    return sorted(res, key=lambda z: (-z[2], z[0]))


def se_touchent(b1_, b2_, marge=0.08):
    return not (b1_[4] + marge < b2_[3] or b2_[4] + marge < b1_[3] or b1_[5] + marge < b2_[2] or b2_[5] + marge < b1_[2])


def styles(b_):
    return [z[0] for z in b_[6]]


# --- Exercice 2, énoncé : le lac, les barques, le ponton, la légende
code = fig[N_[4]]
memes_textes(code, ["le ponton", f"une barque : ${P}$ places"], "énoncé Ex2")
lac = re.findall(r"\\filldraw\[fill=otLac, draw=otNavy!40, line width=0\.8pt\] " + P2 + r" ellipse \(" + NUM + " and " + NUM + r"\);", code)
bq = barques(code)
ok(len(lac) == 1 and len(bq) == B + 1, f"énoncé Ex2 : un lac, {B} barques et la barque de la légende")
if len(lac) == 1 and len(bq) == B + 1:
    cx, cy, rx, ry = (float(v) for v in lac[0])

    def dans_lac(x, y, marge=0.12):
        return ((x - cx) / (rx - marge)) ** 2 + ((y - cy) / (ry - marge)) ** 2 < 1

    sur_lac = [b_ for b_ in bq if dans_lac((b_[0] + b_[1]) / 2, b_[2])]
    legende = [b_ for b_ in bq if b_ not in sur_lac]
    ok(len(sur_lac) == B and all(dans_lac(x, y) for b_ in sur_lac for x, y in ((b_[0], b_[2]), (b_[1], b_[2]), (b_[3], b_[5]), (b_[4], b_[5]))),
       f"énoncé Ex2 : les {B} barques entières sur le lac")
    ok(all(styles(b_) == ["vide"] * P for b_ in bq), f"énoncé Ex2 : {P} places vides dans chaque barque")
    ok(all(not se_touchent(sur_lac[i_], sur_lac[j_]) for i_ in range(len(sur_lac)) for j_ in range(i_ + 1, len(sur_lac))), "énoncé Ex2 : les barques ne se touchent pas")
    pont = rects(r"\\filldraw\[fill=otOrange!55, draw=otOrange!80!black, line width=0\.8pt\]", code)
    ok(len(pont) == 1, "énoncé Ex2 : un ponton")
    if pont:
        _, px1, py1, px2, py2 = pont[0][-5:] if len(pont[0]) == 5 else (None, *pont[0][-4:])
        ok(((px1 - cx) / rx) ** 2 + ((py1 + py2) / 2 - cy) ** 2 / ry ** 2 < 1 < ((px2 - cx) / rx) ** 2 + ((py1 + py2) / 2 - cy) ** 2 / ry ** 2,
           "énoncé Ex2 : le ponton part du bord du lac")
        ok(all(b_[4] + 0.15 < px1 or b_[5] + 0.15 < py1 or py2 + 0.15 < b_[2] for b_ in sur_lac), "énoncé Ex2 : aucune barque ne touche le ponton")
        lab = [(x, y) for o, x, y, t_ in noeuds(code) if t_ == "le ponton"]
        ok(len(lab) == 1 and px1 < lab[0][0] < px2 and lab[0][1] > py2, "énoncé Ex2 : « le ponton » au-dessus du ponton")
    if len(legende) == 1:
        lg = legende[0]
        ok(lg[5] < cy - ry, "énoncé Ex2 : la barque de la légende sous le lac")
        lab = [(o, x, y) for o, x, y, t_ in noeuds(code) if t_ == f"une barque : ${P}$ places"]
        ok(len(lab) == 1 and "anchor=west" in lab[0][0] and lab[0][1] > lg[4] + 0.1 and lg[2] < lab[0][2] < lg[5], "énoncé Ex2 : la légende à droite de sa barque")
sans_reponse(code, (PL, PAS, PR, RS), "énoncé Ex2")

# --- Ex2 Q1 : les barques deux par deux
code = fig[N_[5]]
bq = barques(code)
ok(len(bq) == B and all(styles(b_) == ["place"] * P for b_ in bq), f"Ex2 Q1 : {B} barques de {P} places")
colonnes = sorted({round((b_[0] + b_[1]) / 2, 3) for b_ in bq})
ok(len(colonnes) == B // 2 and all(sum(1 for b_ in bq if proche((b_[0] + b_[1]) / 2, xc)) == 2 for xc in colonnes), "Ex2 Q1 : les barques rangées deux par deux")
ok(all(not se_touchent(bq[i_], bq[j_]) for i_ in range(len(bq)) for j_ in range(i_ + 1, len(bq))), "Ex2 Q1 : les barques ne se touchent pas")
acc = sorted(accolades(code), key=lambda z: z[1])
ok(len(acc) == B // 2, "Ex2 Q1 : une accolade par paire")
if len(acc) == B // 2 and len(colonnes) == B // 2:
    bas = min(b_[2] for b_ in bq)
    for a_, xc in zip(acc, colonnes):
        paire = [b_ for b_ in bq if proche((b_[0] + b_[1]) / 2, xc)]
        ok(a_[4] and a_[0] == "otNavy" and a_[5] == f"${2 * P}$" and a_[1] <= min(b_[3] for b_ in paire) and a_[2] >= max(b_[4] for b_ in paire) and a_[3] < bas
           and proche((a_[1] + a_[2]) / 2, xc), f"Ex2 Q1 : accolade « {2 * P} » sous la paire")
memes_textes(code, [f"${2 * P}$"] * (B // 2) + [rf"${somme(2 * P, B // 2)} = {PL}$, donc ${B} \times {P} = {PL}$"], "Ex2 Q1")

# --- Ex2 Q2 : trois promenades de 32
code = fig[N_[6]]
b6 = barres(code)
ok([b_[0] for b_ in b6] == ["otNavy!22"] * R, f"Ex2 Q2 : {R} barres, une par promenade")
if len(b6) == R:
    ok(bout_a_bout(b6), "Ex2 Q2 : barres bout à bout")
    for b_ in b6:
        echelle(2, b_, PL, "Ex2 Q2")
    ok([textes_dans(code, b_) for b_ in b6] == [[f"${PL}$"]] * R, "Ex2 Q2 : nombre de places dans chaque barre")
    for k_, b_ in enumerate(b6):
        lab = [t_ for o, x, y, t_ in noeuds(code) if proche(x, (b_[3] + b_[5]) / 2) and y > b_[6] and "anchor=south" in o]
        ok(lab == [f"promenade {k_ + 1}"], f"Ex2 Q2 : « promenade {k_ + 1} » au-dessus de sa barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b6[0][3]) and proche(acc[0][2], b6[-1][5]) and acc[0][5] == rf"${somme(PL, R)} = {PAS}$ promeneurs",
       "Ex2 Q2 : accolade sous les promenades")
ok(len(ECH[2]) == R and all(abs(e_ / ECH[2][0][0] - 1) < 0.004 for e_, _ in ECH[2]), "Ex2 Q2 : les promenades ont la même longueur")
memes_textes(code, [f"${PL}$"] * R + [f"promenade {k_ + 1}" for k_ in range(R)] + [rf"${somme(PL, R)} = {PAS}$ promeneurs"], "Ex2 Q2")

# --- Ex2 Q3 : 7 barques pleines, 1 au ponton
code = fig[N_[7]]
bq = sorted(barques(code), key=lambda z: z[0])
ok(len(bq) == B and len({round(b_[2], 3) for b_ in bq}) == 1, f"Ex2 Q3 : les {B} barques sur une ligne")
ok([styles(b_) for b_ in bq] == [["enfant"] * P] * PR + [["vide"] * P] * RS, f"Ex2 Q3 : {PR} barques de {P} enfants, puis {RS} vide(s)")
ok(all(bq[k + 1][3] - bq[k][4] >= 0.05 for k in range(len(bq) - 1)), "Ex2 Q3 : les barques ne se touchent pas")
acc = accolades(code)
ok(len(acc) == 1, "Ex2 Q3 : une accolade")
if len(acc) == 1 and len(bq) == B:
    a_ = acc[0]
    ok(a_[4] and a_[0] == "otRed" and a_[5] == rf"${PR} \times {P} = {E}$ enfants" and a_[1] <= bq[0][3] + 0.1 and bq[PR - 1][4] - 0.1 <= a_[2] < bq[PR][0] - 0.1
       and a_[3] < bq[0][2], "Ex2 Q3 : accolade sous les barques pleines, et pas sous la barque vide")
pont = rects(r"\\filldraw\[fill=otOrange!55, draw=otOrange!80!black, line width=0\.8pt\]", code)
ok(len(pont) == RS, "Ex2 Q3 : un ponton sous chaque barque qui reste")
for p_, b_ in zip(sorted(pont, key=lambda z: z[-4]), bq[PR:]):
    ok(p_[-1] <= b_[2] and p_[-4] < (b_[0] + b_[1]) / 2 < p_[-2] and (not acc or p_[-4] > acc[0][2] + 0.1), "Ex2 Q3 : le ponton sous la barque vide, après l’accolade")
lab = [(x, y) for o, x, y, t_ in noeuds(code) if t_ == "au ponton"]
ok(len(lab) == 1 and len(bq) == B and bq[-1][3] < lab[0][0] < bq[-1][4] and lab[0][1] >= bq[-1][5] + 0.1, "Ex2 Q3 : « au ponton » au-dessus de la barque vide")
memes_textes(code, [rf"${PR} \times {P} = {E}$ enfants", "au ponton", rf"${B} - {PR} = {RS}$ : ${RS}$ barque reste au ponton"], "Ex2 Q3")

# --- carte
code = fig[N_[8]]
memes_textes(code, ["Problèmes", "Exercices corrigés · CE1", "De moins que, réunir, ce qui reste", "Synthèse : multiplier et grouper"], "carte")
bc = barres(code)
ok([b_[0] for b_ in bc] == ["otNavy!22", "otOrange!30", "white"], "carte : une barre, puis une plus courte et ce qui manque")
if len(bc) == 3:
    ok(proche(bc[0][3], bc[1][3]) and bout_a_bout(bc[1:]) and proche(bc[2][5], bc[0][5]) and abs((bc[1][5] - bc[1][3]) / (bc[0][5] - bc[0][3]) - T / A) < 0.01,
       "carte : les barres d’Ambre et de Timéo à l’échelle")

fig_rel = 0
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 9, f"relations des schémas lues : {fig_rel}")
for nom in (N_[0], N_[4]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Ambre aligne {A} dominos ; Timéo en aligne {M} de moins qu’Ambre",
    f"Schéma en barres à l’échelle : Ambre {A}, Timéo {A} {MOINS} {M} = {T}",
    f"Les deux lignes bout à bout, à la même échelle : {A} + {T} = {L} dominos",
    f"La grande ligne de {L} dominos : {TB} tombés et {DB} debout ; droite graduée : {TB} + {C - TB} = {C}, {C} + {L - C} = {L}, donc {C - TB} + {L - C} = {DB}",
    f"Le lac du parc : {B} barques de {P} places et le ponton",
    f"Les {B} barques deux par deux : {somme(2 * P, B // 2)} = {PL}, donc {B} × {P} = {PL} places",
    f"Schéma en barres : {R} promenades de {PL} promeneurs, {somme(PL, R)} = {PAS}",
    f"Les {E} enfants, {P} par barque : {PR} × {P} = {E}, {PR} barques pleines et {B} {MOINS} {PR} = {RS} barque au ponton",
    "Aperçu : exercices corrigés de problèmes en CE1, de moins que, réunir, ce qui reste, multiplier et grouper",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 10, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b2 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "ce1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 1, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["ce1/le-tout-les-parties-et-le-depart", "ce1/comparer-deux-quantites", "ce1/resoudre-en-deux-etapes", "ce1/grouper-et-partager"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 2, "2 exercices (consigne CE1)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("12"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
ok("\\div" not in TEXTE and "÷" not in TEXTE, "CE1 : les groupes se font avec les tables, sans signe de division")
LIEN_CE2 = r"vont plus loin, avec des nombres jusqu’à $10\,000$ et « fois plus »."
ecrit(LIEN_CE2, "lien vers les problèmes de CE2")
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS.replace(LIEN_CE2, "")) for n in re.findall(r"\d+(?:\\,\d{3})*", f_) if entier(n) > 1000]
grands += [n for _, r_ in INFO["faq"] for n in re.findall(r"\d+(?:\u00a0\d{3})*", r_) if int(n.replace(NBSP, "")) > 1000]
ok(not grands, f"CE1 : nombres au-delà de 1 000 {grands}")
tables = [(int(a_), int(b_)) for f_ in re.findall(r"\$([^$]+)\$", CORPS) for a_, b_ in re.findall(r"(\d+) \\times (\d+)", f_)]
tables += [(int(a_), int(b_)) for _, r_ in INFO["faq"] for a_, b_ in re.findall(r"(\d+) × (\d+)", r_)]
ok(tables and all(min(a_, b_) <= 10 for a_, b_ in tables), f"CE1 : multiplications par un nombre d’un chiffre ou par 10 seulement {tables}")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
DOSSIER_IMG = ICI / "figures" / "images"
for f_ in figs:
    png = DOSSIER_IMG / (f_["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in DOSSIER_IMG.glob("*.png")}
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop : {pngs - {f_['nom'] for f_ in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co_ = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co_, re.M))
    ok(posees == corrigees == 3, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co_.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") == 2, f"Ex{k} « {qq.splitlines()[0]} » : deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        for cite in re.findall(r"« ([^»]*)»", attention):
            ok(not re.search(r"\$[^$]*(=|<|>)[^$]*\$", cite), f"Ex{k} : relation fausse citée entre guillemets « {cite} »")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 1") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 2"), "abonnement entre les deux exercices")
PUBLIC = {"fiches": "fiches-a-imprimer"}        # dossier de contenu/ → dossier de l’adresse publique (scripts/ressources/formulaires.mjs)


def url_publique(chemin):
    dossier, _, page = chemin.partition("/")
    return f"/ressources-gratuites/{PUBLIC.get(dossier, dossier)}/{page}/"


def dossier_de(lien):
    dossier, _, page = lien.removeprefix("/ressources-gratuites/").strip("/").partition("/")
    if dossier in PUBLIC:                        # /ressources-gratuites/fiches/… n’existe pas en ligne
        return "adresse-non-publique"
    return f"{ {v_: k_ for k_, v_ in PUBLIC.items()}.get(dossier, dossier)}/{page}"


for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok(SLUG in retour.get("liees", []), f"lien retour absent : {chemin}")
        ok(url_publique(SLUG) in fichier.read_text(encoding="utf-8").split("<!-- optitab:1 -->", 1)[-1], f"lien retour absent du texte : {chemin}")
    ok(url_publique(chemin) in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / dossier_de(lien) / "formulaire.md").exists(), f"lien mort : {lien}")
# les fiches de CE1 sont écrites par generer_fiches.py : le lien retour doit y être, sinon une nouvelle génération l’effacerait
GEN = (FRONT / "contenu" / "fiches" / "generer_fiches.py").read_text(encoding="utf-8")
for chemin in INFO["liees"]:
    if chemin.startswith("fiches/"):
        ok(re.search(r'"' + re.escape(chemin.split("/")[1]) + r'": \[[^\]]*"' + re.escape(SLUG) + '"', GEN) is not None,
           f"lien retour absent de generer_fiches.py : {chemin}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 80, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d{4}", f_), f"nombre de 4 chiffres sans espace fine : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.findall(r"\$[A-Za-z]\$", CORPS), "pas de lettre seule en formule")
for f_ in figs:
    ok(not re.search(r"(?<!\w)\d{1,3} \d{3}(?!\d)", f_["alt"]), f"alt de {f_['nom']} : espace ordinaire dans un nombre (insécable attendue)")
    ok(not re.search(r"[A-Za-z]\u00a0\d", f_["alt"]), f"alt de {f_['nom']} : espace insécable après un mot")

# FAQ : exemples justes, fixés, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"On lit l’histoire, on cherche la question, puis on fait un schéma pour choisir le calcul\. Pour (\d+) noisettes et (\d+) noisettes de plus : \1 \+ \2 = (\d+) noisettes\.",
    rf"On additionne quand on réunit ou quand on ajoute ; on soustrait quand on enlève ou quand on cherche ce qui reste\. Si un carnet a (\d+) pages et que l’on en a "
    rf"colorié (\d+), il en reste \1 {MOINS} \2 = (\d+)\.",
    rf"« (\d+) de moins que (\d+) » : on enlève \1 à \2, \2 {MOINS} \1 = (\d+)\. Il ne faut pas ajouter : \2 \+ \1 = (\d+), c’est « \1 de plus que \2 »\.",
    r"On avance du plus petit nombre jusqu’au plus grand\. De (\d+) à (\d+) : \1 \+ (\d+) = (\d+), puis \4 \+ (\d+) = \2, donc l’écart est \3 \+ \5 = (\d+)\.",
    r"On répète le même nombre et on cherche dans les tables\. Pour ranger (\d+) bougies par paquets de (\d+) : (\d+) × \2 = \1, il faut \3 paquets\.",
    rf"On refait le calcul dans l’autre sens, puis on regarde si la réponse est raisonnable\. Si (\d+) {MOINS} (\d+) = (\d+), alors \3 \+ \2 = \1\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["35", "12", "47"], ["52", "30", "22"], ["6", "25", "19", "31"], ["38", "50", "2", "40", "10", "12"], ["15", "5", "3"], ["83", "26", "57"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    g4 = [int(x) for x in lu[3].groups()]
    ok(g4[3] == (g4[0] // 10 + 1) * 10, "FAQ 4 : le premier saut va à la dizaine suivante")
    for deja in ("35 + 12", "52 - 30", "25 - 6", "38 + 2", r"3 \times 5", "83 - 26"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")

# ======================================================================= 5. Contextes et calculs nouveaux
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("383_le-tout-les-parties-et-le-depart", "384_comparer-deux-quantites", "385_resoudre-en-deux-etapes", "386_grouper-et-partager"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CE1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))

PROPRES = ["domino", "Ambre", "Timéo", "barque", "lac", "ponton", "promeneur", "noisette", "carnet", "bougie"]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not re.search(r"\b" + re.escape(propre) + r"(?:s|x)?\b", autre, re.I), f"contexte déjà présent dans {chemin} : {propre}")


def plat(t_):
    t_ = t_.replace("\\times", "×").replace("\\,", "").replace("\u202f", "").replace(NBSP, "").replace(MOINS, "-").replace("$", "")
    return re.sub(r"\s+", "", t_)


def propre_au_calcul(a_, b_):
    """Calcul qui porte la marque de la page : un nombre d’au moins 11 qui n’est pas une dizaine entière (les faits des tables et les calculs de dizaines sont permis)."""
    return any(n_ >= 11 and n_ % 10 for n_ in (a_, b_))


CALCULS = set()
for source_ in (CORPS, faq):
    for chaine_ in re.findall(r"\d+(?:[+\-×]\d+)*(?:[<>=]\d+(?:[+\-×]\d+)*)+", plat(source_)):
        for m_ in re.finditer(r"(?=(?<![\d+\-×])(\d+)([+\-×<>])(\d+)(?![\d×]))", chaine_):
            a_, op_, b_ = int(m_.group(1)), m_.group(2), int(m_.group(3))
            if propre_au_calcul(a_, b_):
                CALCULS.add((a_, op_, b_))
ok(len(CALCULS) >= 20, f"calculs propres relevés : {len(CALCULS)}")
for chemin, autre in autres:
    pa = plat(autre).replace("x", "×").replace("*", "×")
    for a_, op_, b_ in sorted(CALCULS):
        formes = [f"{a_}{op_}{b_}"] + ([f"{b_}{op_}{a_}"] if op_ in "+×" else []) + ([f"{b_}{ {'<': '>', '>': '<'}[op_]}{a_}"] if op_ in "<>" else [])
        for fo in formes:
            ok(not re.search(r"(?<![\d])" + re.escape(fo) + r"(?![\d])", pa), f"calcul {fo} déjà fait dans {chemin}")

# phrases du rappel (exemples de cours, sans donnée d'exercice)
ecrit(r"si le tout vaut $50$ et une partie $20$, l’autre partie vaut $50 - 20 = 30$.", "rappel : le tout et les parties")
ecrit(r"« De plus que » se calcule par une addition, « de moins que » par une soustraction : $5$ de plus que $40$, c’est $40 + 5 = 45$ ; $5$ de moins que $40$, "
      r"c’est $40 - 5 = 35$.", "rappel : de plus, de moins")
ecrit(r"**Des groupes égaux** se comptent avec une multiplication : $5$ groupes de $3$, c’est $3 + 3 + 3 + 3 + 3 = 5 \times 3 = 15$.", "rappel : groupes égaux")
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, dont {fig_rel} relations dans les schémas ; "
      f"{sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
