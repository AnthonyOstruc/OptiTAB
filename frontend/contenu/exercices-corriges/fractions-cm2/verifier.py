# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fractions : CM2 ».

    python -X utf8 -B contenu/exercices-corriges/fractions-cm2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons, avec des fractions \\dfrac et des nombres décimaux) est
   recalculée en nombres exacts.
2. Les données sont lues dans les énoncés et, quand seul le schéma les donne,
   sur le dessin (points du sentier mesurés sur la droite graduée, pots de
   confiture comptés) ; chaque réponse est recalculée à partir d'elles seules ;
   chaque phrase de méthode, d'étape, de résultat et d'erreur fréquente est
   refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : droites graduées régulières et
   points à l'échelle, accolades sur les bonnes parts, tableau de numération,
   pots comptés, bandes de douzièmes ; les schémas des énoncés ne donnent pas
   les réponses.
4. Référencement et forme de la page (CM2 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet »).

FCM2_TEXTE et FCM2_FIGURES (variables d'environnement) : autre formulaire.md,
ou autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("FCM2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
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


sys.path.insert(0, os.environ.get("FCM2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


# ---------------------------------------------------------------- Écriture des nombres
def dec(q):
    q = F(q)
    e, r_ = divmod(q.numerator, q.denominator)
    s = ""
    while r_:
        r_ *= 10
        c, r_ = divmod(r_, q.denominator)
        s += str(c)
        if len(s) > 6:
            return "?"
    return str(e) + ("," + s if s else "")


def d(q):
    return dec(q).replace(",", "{,}")


def d2(q):
    """Deux chiffres après la virgule : 21{,}40."""
    c = int(F(q) * 100)
    return f"{c // 100}{{,}}{c % 100:02d}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def nb(s):
    return F(s.replace("{,}", ".").replace(",", "."))


def valeur(s):
    """Valeur exacte d'une expression LaTeX sans lettre (fractions \\dfrac, décimaux, + − × ÷), ou None."""
    s = s.strip()
    s = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\,", "").replace(" ", "")
    if not re.fullmatch(r"[0-9.+\-*/()]+", s):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


# ---------------------------------------------------------------- Lecture des schémas
N_ = list(FIG.FIGURES)
fig = dict(FIG.FIGURES)
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"


def accolade_fin(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def textes(code_):
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade_fin(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def traits(code_):
    return [(o, float(a), float(b), float(c), float(e)) for o, a, b, c, e in
            re.findall(r"^\\draw\[([^\]]*(?:\[[^\]]*\][^\]]*)*)\] " + P2 + " -- " + P2 + ";$", code_, re.M)]


def rectangles(code_):
    """(fond, bord, x1, y1, x2, y2) des rectangles remplis (coins rangés)."""
    res = []
    for f_, b_, x1, y1, x2, y2 in re.findall(r"^\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=[\d.]+pt(?:, rounded corners=[\d.]+pt)?\] " + P2 + " rectangle " + P2 + ";$", code_, re.M):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        res.append((f_, b_, min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))
    return res


def points(code_):
    return [(c, float(x), float(y)) for c, x, y in re.findall(r"^\\fill\[([^\]]+)\] " + P2 + r" circle \(0\.075\);$", code_, re.M)]


def accolades(code_):
    """(couleur, en bas ?, x1, x2, y) des accolades."""
    return [(c, bool(mi), float(x1), float(x2), float(y1)) for c, mi, x1, y1, x2, y2 in
            re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_)]


def graduations(code_, y):
    """Abscisses des graduations (traits verticaux centrés sur la hauteur y), grandes et petites."""
    gr, pe = [], []
    for o, x1, y1, x2, y2 in traits(code_):
        if o.startswith("otInk, line width=") and proche(x1, x2) and proche((y1 + y2) / 2, y):
            (gr if abs(y2 - y1) > 0.2 else pe).append(x1)
    return sorted(gr), sorted(pe)


def axe(code_):
    """Hauteur et début de l'axe fléché (le plus long trait horizontal fléché)."""
    fl = [(x2 - x1, y1, x1, x2) for o, x1, y1, x2, y2 in traits(code_) if "Stealth" in o and proche(y1, y2) and o.startswith("otInk")]
    return max(fl) if fl else None


def dans(x, y, r_):
    _, _, x1, y1, x2, y2 = r_
    return x1 < x < x2 and y1 < y < y2


def texte_dans(code_, r_):
    return [t_ for o, x, y, t_ in noeuds(code_) if dans(x, y, r_)]


def pl(n, mot):
    return f"{n} {mot}" + ("s" if n > 1 else "")


# ======================================================================= Exercice 1 : le sentier
g = lire(r"Le sentier de la randonnée de la classe mesure \$(\d+)\$ km\. Sur la carte du guide, chaque kilomètre est partagé en \$(\d+)\$ parts égales\. "
         r"Le pont \$P\$, la cabane \$C\$ et la cascade \$K\$ sont repérés sur le sentier, à partir du départ \$0\$\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
KM, DEN = int(g[0]), int(g[1])
code = fig[N_[0]]
ax = axe(code)
arret_si(ax is None, "droite graduée de l’énoncé illisible")
_, Y1, XA, _ = ax
gr, pe = graduations(code, Y1)
ok(len(gr) == KM + 1 and len(pe) == KM * (DEN - 1), f"énoncé Ex1 : {KM} km de {DEN} parts ({len(gr)} grandes et {len(pe)} petites graduations)")
arret_si(len(gr) < 2, "graduations de l’énoncé illisibles")
U = (gr[-1] - gr[0]) / KM
toutes = sorted(gr + pe)
ok(all(proche(toutes[k + 1] - toutes[k], U / DEN) for k in range(len(toutes) - 1)), "énoncé Ex1 : graduations régulières")
ok([t_ for o, x, y, t_ in noeuds(code) if re.fullmatch(r"\$\d\$", t_) and proche(y, Y1 - 0.19)] == [f"${k}$" for k in range(KM + 1)]
   and all(any(proche(x, g_) for g_ in gr) for o, x, y, t_ in noeuds(code) if re.fullmatch(r"\$\d\$", t_)), "énoncé Ex1 : kilomètres numérotés sous les grandes graduations")
PTS = {}
for c, x, y in points(code):
    n = (x - gr[0]) / (U / DEN)
    lettre = [t_ for o, xx, yy, t_ in noeuds(code) if proche(xx, x) and yy > y and re.fullmatch(r"\$[A-Z]\$", t_)]
    ok(proche(n, round(n), 0.01) and len(lettre) == 1, f"énoncé Ex1 : point sur une graduation, avec sa lettre ({n:.3f}, {lettre})")
    if lettre:
        PTS[lettre[0].strip("$")] = round(n)
arret_si(sorted(PTS) != ["C", "K", "P"], f"points de l’énoncé illisibles {PTS}")
nP, nC, nK = PTS["P"], PTS["C"], PTS["K"]
ok(0 < nP < DEN < nC < 2 * DEN < nK < KM * DEN, "Ex1 : pont dans le 1er km, cabane dans le 2e, cascade dans le 3e (forme des phrases)")
ok([t_ for o, x, y, t_ in noeuds(code) if "\\quad" in t_] == [r"$P$ : le pont \quad $C$ : la cabane \quad $K$ : la cascade"], "énoncé Ex1 : légende des lettres")
lire(r"1\. À quelle distance du départ se trouve le pont \$P\$ \? Écrire cette fraction de kilomètre en chiffres, puis en lettres\.", "Ex1 Q1")
lire(r"2\. À quelle distance du départ se trouvent la cabane \$C\$ et la cascade \$K\$ \?", "Ex1 Q2")
g = lire(r"3\. Écrire \$\\dfrac\{(\d+)\}\{(\d+)\}\$ comme la somme d’un nombre entier et d’une fraction inférieure à \$1\$\. Entre quels kilomètres se trouve la cascade \?", "Ex1 Q3")
ok(g and (int(g[0]), int(g[1])) == (nK, DEN), "Ex1 Q3 : fraction de la cascade")
LETTRES_N = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf"}
ORD = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 7: "septièmes", 8: "huitièmes", 9: "neuvièmes", 10: "dixièmes", 12: "douzièmes"}
kK = nK // DEN
rK = nK - kK * DEN
for phrase, quoi in (
        (rf"Chaque kilomètre est partagé en ${DEN}$ parts égales : une part vaut $\dfrac{{1}}{{{DEN}}}$ de kilomètre, un sixième. On compte les parts depuis le départ $0$.", "Ex1 Q1 méthode"),
        (rf"Le pont est à ${nP}$ parts du départ, et ces parts sont des {ORD[DEN]} : ${nP}$ {ORD[DEN]} de kilomètre.", "Ex1 Q1 étape 1"),
        (rf"${nP}$ {ORD[DEN]} s’écrit ${fr(nP, DEN)}$ : le numérateur ${nP}$ compte les parts, le dénominateur ${DEN}$ dit en combien de parts on a partagé un kilomètre.", "Ex1 Q1 étape 2"),
        (rf"Le pont est à ${fr(nP, DEN)}$ km du départ : {LETTRES_N[nP]} {ORD[DEN]} de kilomètre.", "Ex1 Q1 résultat"),
        (rf"Compter les parts de tout le sentier et écrire « ${fr(nP, KM * DEN)}$ ». Le sentier a bien ${KM} \times {DEN} = {KM * DEN}$ parts, mais l’unité est le kilomètre, partagé en ${DEN}$ parts : "
         rf"le pont est à ${fr(nP, DEN)}$ km.", "Ex1 Q1 erreur"),
        (rf"On continue à compter les {ORD[DEN]} après le premier kilomètre : un kilomètre entier, ce sont ${DEN}$ {ORD[DEN]}, ${fr(DEN, DEN)} = 1$.", "Ex1 Q2 méthode"),
        (rf"La cabane est ${nC - DEN}$ parts après le premier kilomètre : ${DEN} + {nC - DEN} = {nC}$ {ORD[DEN]}, soit ${fr(nC, DEN)}$ km.", "Ex1 Q2 étape 1"),
        (rf"La cascade est ${nK - 2 * DEN}$ parts après le deuxième kilomètre : ${DEN} + {DEN} + {nK - 2 * DEN} = {nK}$ {ORD[DEN]}, soit ${fr(nK, DEN)}$ km.", "Ex1 Q2 étape 2"),
        (rf"La cabane est à ${fr(nC, DEN)}$ km du départ et la cascade à ${fr(nK, DEN)}$ km.", "Ex1 Q2 résultat"),
        (rf"Compter les parts à partir du dernier kilomètre et écrire « ${fr(nC - DEN, DEN)}$ » pour la cabane. On compte toujours depuis le départ : "
         rf"${fr(DEN, DEN)} + {fr(nC - DEN, DEN)} = {fr(nC, DEN)}$.", "Ex1 Q2 erreur"),
        (rf"On cherche combien de kilomètres entiers, c’est-à-dire combien de fois ${DEN}$ {ORD[DEN]}, il y a dans ${fr(nK, DEN)}$ : on cherche le plus grand multiple de ${DEN}$ qui ne dépasse pas ${nK}$.", "Ex1 Q3 méthode"),
        (rf"${DEN} \times {kK} = {DEN * kK}$ et ${DEN} \times {kK + 1} = {DEN * (kK + 1)}$, donc ${DEN * kK} < {nK} < {DEN * (kK + 1)}$. Il y a ${kK}$ kilomètres entiers, "
         rf"et il reste ${nK} - {DEN * kK} = {rK}$ {ORD[DEN]}.", "Ex1 Q3 étape 1"),
        (rf"${fr(nK, DEN)} = {fr(DEN * kK, DEN)} + {fr(rK, DEN)} = {kK} + {fr(rK, DEN)}$, et ${fr(rK, DEN)} < 1$.", "Ex1 Q3 étape 2"),
        (rf"${fr(nK, DEN)} = {kK} + {fr(rK, DEN)}$ : la cascade est entre ${kK}$ km et ${kK + 1}$ km du départ, car ${kK} < {fr(nK, DEN)} < {kK + 1}$.", "Ex1 Q3 résultat"),
        (rf"Écrire « ${kK + 1} + {fr(1, DEN)}$ » en prenant ${kK + 1}$ kilomètres entiers. Or ${DEN} \times {kK + 1} = {DEN * (kK + 1)}$ et ${DEN * (kK + 1)} > {nK}$ : "
         rf"il n’y a que ${kK}$ kilomètres entiers dans ${fr(nK, DEN)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)
ok(rK > 0 and DEN * (kK + 1) - nK == DEN - rK and (kK + 1) * DEN + 1 > nK, "Ex1 Q3 : forme de l’erreur fréquente")
ok(FIG.EX1_KM == KM and FIG.EX1_DEN == DEN and tuple(n for _, _, n in FIG.EX1_POINTS) == (nP, nC, nK), "schémas : données du sentier")

# ======================================================================= Exercice 2 : le lancer de vortex
ELEVES = []
for mm in re.finditer(r"^- (\w+) : \$([^$]+)\$ m(?: ;|\.)$", CORPS, re.M):
    nom, expr_ = mm.groups()
    termes = []
    for morceau in expr_.split(" + "):
        mf = re.fullmatch(r"\\dfrac\{(\d+)\}\{(\d+)\}", morceau)
        termes.append((int(mf.group(1)), int(mf.group(2))) if mf else (int(morceau), 1) if morceau.isdigit() else (0, 0))
    ok((0, 0) not in termes, f"Ex2 : résultat illisible {expr_}")
    ELEVES.append((nom, tuple(t_ for t_ in termes if t_ != (0, 0))))
    COUVERT.append(mm.span())
arret_si([n for n, _ in ELEVES] != ["Noah", "Léna", "Hugo"], f"élèves de l’exercice 2 illisibles {ELEVES}")
ecrit("Au lancer de vortex, l’enseignant note les résultats dans son carnet, en mètres, avec des fractions décimales :", "Ex2 énoncé")
V = {n: sum(F(a, b) for a, b in t_) for n, t_ in ELEVES}
T = dict(ELEVES)
ok(all(b in (1, 10, 100) for _, t_ in ELEVES for a, b in t_), "Ex2 : fractions décimales (dénominateurs 10 et 100)")
# tableau du carnet (schéma de l'énoncé) = texte
code = fig[N_[4]]
cel = sorted(((round(r_[3], 3), r_[2], texte_dans(code, r_)) for r_ in rectangles(code)), key=lambda z: (-z[0], z[1]))
lignes = {}
for y, x, t_ in cel:
    lignes.setdefault(y, []).append(t_[0] if len(t_) == 1 else None)
lu = [lignes[y] for y in sorted(lignes, reverse=True)]
attendu = [["élève", "résultat (en mètres)"]] + [[n, "$" + " + ".join(str(a) if b == 1 else fr(a, b) for a, b in t_) + "$"] for n, t_ in ELEVES]
ok(lu == attendu, f"énoncé Ex2 : carnet = liste du texte {lu}")
lire(r"1\. Écrire chaque résultat avec un nombre décimal\.", "Ex2 Q1")
lire(r"2\. Ranger les trois lancers du plus long au plus court\.", "Ex2 Q2")
g = lire(r"3\. De combien de mètres le lancer de (\w+) dépasse-t-il celui de (\w+) \? Donner la réponse avec un nombre décimal, puis avec une fraction décimale\.", "Ex2 Q3")
arret_si(g is None or g[0] not in V or g[1] not in V, "élèves de la question 3 illisibles")
GD, PT = g
ok((GD, PT) == FIG.EX2_ECART, "Ex2 Q3 : mêmes élèves que le schéma")
(n1, t1), (n2, t2), (n3, t3) = ELEVES
ok(len(t1) == 3 and t1[0][1] == 1 and t1[1][1] == 10 and t1[2][1] == 100, "Ex2 : Noah en unités + dixièmes + centièmes")
ok(len(t2) == 1 and t2[0][1] == 10, "Ex2 : Léna en dixièmes")
ok(len(t3) == 2 and t3[0][1] == 1 and t3[1][1] == 100 and t3[1][0] >= 10, "Ex2 : Hugo en unités + centièmes")
E1, E3 = t1[0][0], t3[0][0]
ok(E1 == E3 and t2[0][0] // 10 == E1, "Ex2 : même partie entière pour les trois lancers")
cH = t3[1][0]
for phrase, quoi in (
        (rf"Noah : ${E1} + {fr(t1[1][0], 10)} + {fr(t1[2][0], 100)} = {d(V[n1])}$, avec ${t1[1][0]}$ dixièmes et ${t1[2][0]}$ centièmes. "
         rf"Hugo : ${E3} + {fr(cH, 100)} = {d(V[n3])}$, car ${cH}$ centièmes, ce sont ${cH // 10}$ dixièmes et ${cH % 10}$ centièmes.", "Ex2 Q1 étape 1"),
        (rf"${fr(t2[0][0], 10)}$, ce sont ${t2[0][0]}$ dixièmes. Or ${t2[0][0] // 10} \times 10 = {t2[0][0] // 10 * 10}$ : ${t2[0][0]}$ dixièmes, ce sont ${t2[0][0] // 10}$ unités "
         rf"et ${t2[0][0] % 10}$ dixièmes, donc ${fr(t2[0][0], 10)} = {d(V[n2])}$.", "Ex2 Q1 étape 2"),
        (rf"Noah : ${d(V[n1])}$ m ; Léna : ${d(V[n2])}$ m ; Hugo : ${d(V[n3])}$ m.", "Ex2 Q1 résultat"),
        (rf"Écrire « ${d(V[n2] / 10)}$ » pour Léna, en plaçant la virgule au hasard. Or ${fr(t2[0][0] // 10 * 10, 10)} = {t2[0][0] // 10}$ : ${t2[0][0]}$ dixièmes dépassent "
         rf"${t2[0][0] // 10}$ unités, et ${fr(t2[0][0], 10)} = {d(V[n2])}$.", "Ex2 Q1 erreur")):
    ecrit(phrase, quoi)
ok(t1[2][0] != 0 and cH % 10 != 0 and t2[0][0] % 10 != 0, "Ex2 Q1 : formes supposées par les phrases")
ordre = sorted(ELEVES, key=lambda z: -V[z[0]])
noms = [n for n, _ in ordre]
dix = [int(V[n] * 10) % 10 for n in noms]
ok(len(set(dix)) == 3 and V[noms[0]] * 100 % 10 == 0, "Ex2 Q2 : dixièmes différents, le premier sans centièmes")
for phrase, quoi in (
        (rf"On peut écrire ${d(V[noms[0]])} = {d2(V[noms[0]])}$ pour avoir autant de chiffres après la virgule.", "Ex2 Q2 méthode"),
        (rf"Les trois lancers ont la même partie entière, ${E1}$ : on regarde les dixièmes.", "Ex2 Q2 étape 1"),
        (rf"{noms[0]} a ${dix[0]}$ dixièmes, {noms[1]} ${dix[1]}$ et {noms[2]} ${dix[2]}$, et ${dix[0]} > {dix[1]} > {dix[2]}$.", "Ex2 Q2 étape 2"),
        (rf"${d(V[noms[0]])} > {d(V[noms[1]])} > {d(V[noms[2]])}$ : {noms[0]} a lancé le plus loin, puis {noms[1]}, puis {noms[2]}.", "Ex2 Q2 résultat"),
        (rf"Classer {noms[2]} devant {noms[0]} parce que « ${int(V[noms[2]] * 100) % 100}$ » est plus grand que « ${dix[0]}$ ». On ne compare pas les chiffres après la virgule comme des nombres entiers : "
         rf"${d(V[noms[0]])} = {d2(V[noms[0]])}$ et ${int(V[noms[0]] * 100) % 100} > {int(V[noms[2]] * 100) % 100}$.", "Ex2 Q2 erreur")):
    ecrit(phrase, quoi)
ok(int(V[noms[2]] * 100) % 100 > dix[0], "Ex2 Q2 : le piège existe (39 > 5)")
g_, p_ = V[GD], V[PT]
rond = F(-(-p_ * 10 // 1), 10)
ecart = g_ - p_
faux = F(abs(int(g_ * 100) % 10 - int(p_ * 100) % 10), 100) + F(abs(int(g_ * 10) % 10 - int(p_ * 10) % 10), 10)
for phrase, quoi in (
        (rf"On calcule la différence ${d2(g_)} - {d2(p_)}$. Sur la droite graduée, on avance de ${d2(p_)}$ jusqu’à ${d2(g_)}$ en passant par ${d2(rond)}$.", "Ex2 Q3 méthode"),
        (rf"De ${d2(p_)}$ à ${d2(rond)}$ : ${d2(rond - p_)}$. De ${d2(rond)}$ à ${d2(g_)}$ : ${d2(g_ - rond)}$. En tout, ${d2(rond - p_)} + {d2(g_ - rond)} = {d2(ecart)}$.", "Ex2 Q3 étape 1"),
        (rf"${d2(p_)} + {d2(ecart)} = {d2(g_)}$ : on retrouve le lancer de {GD}.", "Ex2 Q3 étape 2"),
        (rf"Le lancer de {GD} dépasse celui de {PT} de ${d2(ecart)}$ m, soit ${fr(int(ecart * 100), 100)}$ m : {LETTRES_N[int(ecart * 100)]} centièmes de mètre.", "Ex2 Q3 résultat"),
        (rf"Soustraire le petit chiffre du grand dans chaque colonne, ${int(p_ * 100) % 10} - {int(g_ * 100) % 10}$ et ${int(g_ * 10) % 10} - {int(p_ * 10) % 10}$, et trouver « ${d2(faux)}$ ». "
         rf"On vérifie : ${d2(p_)} + {d2(faux)} = {d(p_ + faux)}$, pas ${d2(g_)}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)
ok(int(g_ * 100) % 10 < int(p_ * 100) % 10 and faux != ecart and ecart < F(1, 10), "Ex2 Q3 : retenue nécessaire (forme de l’erreur fréquente)")
ok(tuple((n, tuple(t_)) for n, t_ in FIG.EX2) == tuple(ELEVES), "schémas : données de l’exercice 2")

# ======================================================================= Exercice 3 : le marché de Noël
g = lire(r"Pour le marché de Noël de l’école, les élèves ont préparé \$(\d+)\$ pots de confiture\. Ils en vendent \$\\dfrac\{(\d+)\}\{(\d+)\}\$ le matin et "
         r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$ l’après-midi\.", "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
POTS, MA, DE, AP, DE2 = (int(x) for x in g)
ok(DE == DE2 and POTS % DE == 0, "Ex3 : même dénominateur, partage exact")
lire(r"1\. Combien de pots sont vendus le matin \?", "Ex3 Q1")
lire(r"2\. Quelle fraction des pots est vendue dans la journée \? Combien de pots cela fait-il \?", "Ex3 Q2")
lire(r"3\. La directrice affirme : « Nous avons vendu plus de la moitié des pots\. » A-t-elle raison \? Combien de pots reste-t-il \?", "Ex3 Q3")
# pots comptés sur le schéma de l'énoncé
corps = [r_ for r_ in rectangles(fig[N_[8]]) if r_[0] == "otRed!55"]
couv = [r_ for r_ in rectangles(fig[N_[8]]) if r_[0] == "otOrange!70"]
ok(len(corps) == POTS and len(couv) == POTS, f"énoncé Ex3 : {len(corps)} pots dessinés pour {POTS}")
ok(all(any(proche(c_[3], p_[5]) and c_[2] < p_[2] < p_[4] < c_[4] for c_ in couv) for p_ in corps), "énoncé Ex3 : un couvercle sur chaque pot")
UN = POTS // DE
TOT = MA + AP
H = DE // 2
VEND, RESTE = TOT * UN, POTS - TOT * UN
for phrase, quoi in (
        (rf"Pour prendre ${fr(MA, DE)}$ des ${POTS}$ pots, on partage les pots en ${DE}$ parts égales, puis on prend ${MA}$ parts.", "Ex3 Q1 méthode"),
        (rf"${POTS} \div {DE} = {UN}$ : un douzième des pots, ce sont ${UN}$ pots.", "Ex3 Q1 étape 1"),
        (rf"${MA} \times {UN} = {MA * UN}$ : {LETTRES_N[MA]} douzièmes des pots, ce sont ${MA * UN}$ pots.", "Ex3 Q1 étape 2"),
        (rf"${MA * UN}$ pots sont vendus le matin.", "Ex3 Q1 résultat"),
        (rf"Diviser ${POTS}$ par le numérateur ${MA}$ au lieu du dénominateur ${DE}$. On partage en autant de parts que le dénominateur : ${POTS} \div {DE} = {UN}$, puis ${MA} \times {UN} = {MA * UN}$.", "Ex3 Q1 erreur"),
        (rf"Les deux fractions ont le même dénominateur, ${DE}$ : on additionne les numérateurs et on garde le dénominateur, car on additionne des douzièmes.", "Ex3 Q2 méthode"),
        (rf"${fr(MA, DE)} + {fr(AP, DE)} = {fr(TOT, DE)}$ : ${MA}$ douzièmes et ${AP}$ douzièmes font ${TOT}$ douzièmes.", "Ex3 Q2 étape 1"),
        (rf"Un douzième, ce sont ${UN}$ pots : ${TOT} \times {UN} = {VEND}$ pots. On vérifie avec l’après-midi : ${AP} \times {UN} = {AP * UN}$ pots, et ${MA * UN} + {AP * UN} = {VEND}$.", "Ex3 Q2 étape 2"),
        (rf"${fr(TOT, DE)}$ des pots sont vendus dans la journée, soit ${VEND}$ pots.", "Ex3 Q2 résultat"),
        (rf"Additionner aussi les dénominateurs et écrire « ${fr(TOT, 2 * DE)}$ ». Les parts restent des douzièmes : ${MA} + {AP} = {TOT}$ douzièmes. D’ailleurs, ${fr(TOT, 2 * DE)}$ des pots "
         rf"ne feraient que ${POTS} \div {2 * DE} \times {TOT} = {POTS // (2 * DE) * TOT}$ pots, moins que les ${MA * UN}$ pots du matin.", "Ex3 Q2 erreur"),
        (rf"La moitié, c’est ${fr(1, 2)}$, et ${fr(1, 2)} = {fr(H, DE)}$ : on compare ${fr(TOT, DE)}$ et ${fr(H, DE)}$, qui ont le même dénominateur.", "Ex3 Q3 méthode"),
        (rf"${TOT} > {H}$, donc ${fr(TOT, DE)} > {fr(H, DE)}$. Avec les pots : la moitié de ${POTS}$ est ${POTS} \div 2 = {POTS // 2}$, et ${VEND} > {POTS // 2}$.", "Ex3 Q3 étape 1"),
        (rf"${POTS} - {VEND} = {RESTE}$ pots. C’est aussi ${fr(DE, DE)} - {fr(TOT, DE)} = {fr(DE - TOT, DE)}$ des pots, et ${DE - TOT} \times {UN} = {RESTE}$.", "Ex3 Q3 étape 2"),
        (rf"La directrice a raison : ${fr(TOT, DE)} > {fr(1, 2)}$, plus de la moitié des pots est vendue. Il reste ${RESTE}$ pots.", "Ex3 Q3 résultat"),
        (rf"Répondre « ${DE - TOT}$ pots » en lisant la fraction restante ${fr(DE - TOT, DE)}$. Il reste ${DE - TOT}$ douzièmes des pots, et un douzième, ce sont ${UN}$ pots : "
         rf"${DE - TOT} \times {UN} = {RESTE}$ pots.", "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)
ok(TOT > H and POTS // (2 * DE) * TOT < MA * UN and POTS % MA != 0, "Ex3 : formes des phrases (plus de la moitié, erreurs fréquentes)")
ok((FIG.EX3_POTS, FIG.EX3_DEN, FIG.EX3_MATIN, FIG.EX3_APM) == (POTS, DE, MA, AP), "schémas : données de l’exercice 3")

# ======================================================================= 1. Chaque relation
OPS = r"(=|<|>|\\neq)"
stats = {"egalites": 0, "comparaisons": 0, "affectations": 0}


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
        if op == "=" and re.fullmatch(r"[A-Z]", a_) and valeur(b_) is not None:
            stats["affectations"] += 1
            continue
        va, vb = valeur(a_), valeur(b_)
        if va is None or vb is None:
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(va == vb, f"{ou} : égalité fausse « {brut} » ({a_} ≠ {b_})")
        else:
            stats["comparaisons"] += 1
            ok({"<": va < vb, ">": va > vb, "\\neq": va != vb}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 40 and stats["comparaisons"] >= 15, f"relations lues : {stats}")

# calculs en texte simple (FAQ, textes des images) : « 56 ÷ 7 = 8 », « 7/4 = 1 + 3/4 »
NBT = r"[+\u2212]?\d+(?:,\d+)?(?:/\d+)?"
MEMBRE = rf"{NBT}(?: [+\u2212×÷] {NBT})*"
CHAINE = rf"(?<![\w,./])(?<![\w)] [+\u2212×÷] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/])(?! [+\u2212×÷] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(MOINS, "-").replace("×", "*").replace("÷", "/")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if not re.fullmatch(r"[\d.()+\-*/ ]+", e):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))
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
fig_rel = 0
# --- Ex1 Q1 : le premier kilomètre
code = fig[N_[1]]
ax = axe(code)
gr1, pe1 = graduations(code, ax[1]) if ax else ([], [])
ok(len(gr1) == 2 and len(pe1) == DEN - 1, f"Ex1 Q1 : un kilomètre en {DEN} parts")
if len(gr1) == 2:
    u1 = (gr1[1] - gr1[0]) / DEN
    xs = sorted(gr1 + pe1)
    ok(all(proche(xs[k + 1] - xs[k], u1) for k in range(DEN)), "Ex1 Q1 : parts égales")
    hl = [(x1, x2) for o, x1, y1, x2, y2 in traits(code) if o.startswith("otNavy!55, line width=3pt")]
    ok(len(hl) == 1 and proche(hl[0][0], gr1[0]) and proche(hl[0][1], gr1[0] + nP * u1), f"Ex1 Q1 : {nP} parts surlignées depuis le départ")
    num = sorted((x, t_, re.search(r"text=([^,]+)", o).group(1)) for o, x, y, t_ in noeuds(code) if re.fullmatch(r"\$\d\$", t_) and y > ax[1])
    ok([t_ for _, t_, _ in num] == [f"${k}$" for k in range(1, DEN + 1)] and all(proche(x, gr1[0] + (k + 0.5) * u1) for k, (x, _, _) in enumerate(num)), "Ex1 Q1 : parts numérotées de 1 à 6")
    ok([c_ for _, _, c_ in num] == ["otNavy"] * nP + ["otMuted"] * (DEN - nP), f"Ex1 Q1 : seuls les {nP} premiers numéros de parts en couleur")
    pp = [x for c, x, y in points(code)]
    ok(len(pp) == 1 and proche(pp[0], gr1[0] + nP * u1), "Ex1 Q1 : le pont à 5 sixièmes")
    ok(any(proche(x, pp[0] if pp else -9) and t_ == f"$P = {fr(nP, DEN)}$" for o, x, y, t_ in noeuds(code)), "Ex1 Q1 : P = 5/6 écrit sous le point")
    acc = accolades(code)
    ok(len(acc) == 1 and proche(acc[0][2], gr1[0]) and proche(acc[0][3], gr1[0] + nP * u1), "Ex1 Q1 : accolade sur les 5 parts")
# --- Ex1 Q2 et Q3 : braces sur le sentier
for k_, attendu in ((2, [(0, nC), (0, nK)]), (3, [(0, kK * DEN), (kK * DEN, nK)])):
    code = fig[N_[k_]]
    ax = axe(code)
    gr2, pe2 = graduations(code, ax[1]) if ax else ([], [])
    ok(len(gr2) == KM + 1 and len(pe2) == KM * (DEN - 1), f"Ex1 figure {k_} : même sentier gradué")
    if len(gr2) == KM + 1:
        u2 = (gr2[1] - gr2[0]) / DEN
        X = lambda n: gr2[0] + n * u2  # noqa: E731
        acc = sorted((round((x1 - gr2[0]) / u2, 2), round((x2 - gr2[0]) / u2, 2)) for c, b_, x1, x2, y in accolades(code))
        ok(acc == sorted((float(a_), float(b_)) for a_, b_ in attendu), f"Ex1 figure {k_} : accolades {acc} au lieu de {attendu}")
        pts_ = sorted(round((x - gr2[0]) / u2, 2) for c, x, y in points(code))
        ok(pts_ == ([float(nC), float(nK)] if k_ == 2 else [float(nK)]), f"Ex1 figure {k_} : points {pts_}")
# --- Ex2 Q1 : tableau de numération
code = fig[N_[5]]
cel = sorted(((round(r_[3], 3), r_[2], texte_dans(code, r_)) for r_ in rectangles(code)), key=lambda z: (-z[0], z[1]))
lignes = {}
for y, x, t_ in cel:
    lignes.setdefault(y, []).append(t_[0] if len(t_) == 1 else "")
lu = [lignes[y] for y in sorted(lignes, reverse=True)]


def chiffres(q):
    c = int(q * 100)
    ch = [c // 1000, c // 100 % 10, c // 10 % 10, c % 10]
    return [f"${v}$" for v in ch[:3]] + ([f"${ch[3]}$"] if ch[3] else [""])


ok(lu == [["", "dizaines", "unités", "dixièmes", "centièmes", "nombre"]] + [[n] + chiffres(V[n]) + [f"${d(V[n])}$"] for n, _ in ELEVES], f"Ex2 Q1 : tableau de numération recalculé {lu}")
vir = [x1 for o, x1, y1, x2, y2 in traits(code) if o.startswith("otRed, line width=1.8pt") and proche(x1, x2)]
ent = [r_ for r_ in rectangles(code) if texte_dans(code, r_) == ["unités"]]
ok(len(vir) == 1 and len(ent) == 1 and proche(vir[0], ent[0][4]), "Ex2 Q1 : la virgule entre les unités et les dixièmes")
# --- Ex2 Q2 : droite graduée en centièmes
code = fig[N_[6]]
ax = axe(code)
gr3, pe3 = graduations(code, ax[1]) if ax else ([], [])
labs = sorted((x, t_) for o, x, y, t_ in noeuds(code) if re.fullmatch(r"\$\d+\{,\}\d\$", t_))
ok(len(gr3) == 4 and len(pe3) == 27 and [x for x, _ in labs] and all(proche(x, g3) for (x, _), g3 in zip(labs, gr3)), "Ex2 Q2 : droite de 3 dixièmes en centièmes, dixièmes numérotés")
if len(gr3) == 4 and len(labs) == 4:
    a0 = nb(labs[0][1].strip("$"))
    uc = (gr3[1] - gr3[0]) / 10
    ok([nb(t_.strip("$")) for _, t_ in labs] == [a0 + F(k, 10) for k in range(4)], "Ex2 Q2 : graduations de 0,1 en 0,1")
    Xc = lambda v: gr3[0] + float((v - a0) * 100) * uc  # noqa: E731
    pts_ = sorted(x for c, x, y in points(code))
    ok(len(pts_) == 3 and all(proche(x, Xc(v)) for x, v in zip(pts_, sorted(V.values()))), "Ex2 Q2 : lancers placés à l’échelle")
    for n, v in V.items():
        ok(any(t_ == f"{n} ${d(v)}$" and proche(x, Xc(v)) for o, x, y, t_ in noeuds(code)), f"Ex2 Q2 : nom et valeur de {n} au-dessus de son point")
# --- Ex2 Q3 : les sauts
code = fig[N_[7]]
tic = sorted(x1 for o, x1, y1, x2, y2 in traits(code) if o == "otInk, line width=0.5pt" and proche(x1, x2))
ok(len(tic) >= 3 and all(proche(tic[k + 1] - tic[k], tic[1] - tic[0]) for k in range(len(tic) - 1)), "Ex2 Q3 : graduations régulières")
if len(tic) >= 3:
    uq = tic[1] - tic[0]
    pts_ = sorted(x for c, x, y in points(code))
    ok(len(pts_) == 2 and proche((pts_[1] - pts_[0]) / uq, float(ecart * 100), 0.01), f"Ex2 Q3 : {int(ecart * 100)} centièmes entre les deux points")
    arcs = re.findall(r"^\\draw\[otGreenDark, line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";$", code, re.M)
    sauts = sorted((round((float(a_[0]) - pts_[0]) / uq, 3), round((float(a_[6]) - pts_[0]) / uq, 3)) for a_ in arcs) if len(pts_) == 2 else []
    ok(sauts == [(0.0, float((rond - p_) * 100)), (float((rond - p_) * 100), float(ecart * 100))], f"Ex2 Q3 : sauts {sauts}")
# --- Ex3 : pots, bandes
code = fig[N_[9]]
vendus = [r_ for r_ in rectangles(code) if r_[0] == "otNavy!45"]
restes = [r_ for r_ in rectangles(code) if r_[0] == "otRed!55"]
ok(len(vendus) == MA * UN and len(vendus) + len(restes) == POTS, f"Ex3 Q1 : {len(vendus)} pots colorés sur {len(vendus) + len(restes)}")
cols = sorted({round(r_[2], 3) for r_ in vendus + restes})
ok(len(cols) == DE and all(len([r_ for r_ in vendus + restes if proche(r_[2], c_)]) == UN for c_ in cols), f"Ex3 Q1 : {DE} colonnes de {UN} pots")
ok(all(r_[2] < cols[MA] - 0.01 for r_ in vendus), "Ex3 Q1 : les pots vendus sont les 5 premières colonnes")
cadres = re.findall(r"dash pattern=on 1\.5pt off 1\.5pt\] " + P2 + " rectangle " + P2, code)
ok(len(cadres) == DE, "Ex3 Q1 : une colonne encadrée par douzième")
acc = accolades(code)
haut = [a_ for a_ in acc if not a_[1]]
bas = [a_ for a_ in acc if a_[1]]
ok(len(haut) == 1 and sum(1 for c_ in cols if haut[0][2] < c_ + 0.2 < haut[0][3]) == MA, "Ex3 Q1 : accolade sur les colonnes vendues")
ok(len(bas) == 1 and sum(1 for c_ in cols if bas[0][2] < c_ + 0.2 < bas[0][3]) == 1, "Ex3 Q1 : accolade sur un douzième")


def bandes(code_):
    """Bandes de parts égales : {y: [fond de chaque part, de gauche à droite]}."""
    res = {}
    for r_ in rectangles(code_):
        if r_[1] == "otInk!55":
            res.setdefault(round(r_[3], 3), []).append((r_[2], r_[4], r_[0]))
    out = {}
    for y, v in res.items():
        v.sort()
        ok(all(proche(b_ - a_, v[0][1] - v[0][0]) for a_, b_, _ in v) and all(proche(v[k][1], v[k + 1][0]) for k in range(len(v) - 1)), f"bande y={y} : parts égales et accolées")
        out[y] = [f_ for _, _, f_ in v]
    return out


b2 = bandes(fig[N_[10]])
ok(list(b2.values()) == [["otNavy!45"] * MA + ["otOrange!60"] * AP + ["white"] * (DE - TOT)], f"Ex3 Q2 : bande {b2}")
xs2 = sorted({round(r_[2], 3) for r_ in rectangles(fig[N_[10]]) if r_[1] == "otInk!55"})
if len(xs2) == DE:
    l2_ = xs2[1] - xs2[0]
    acc = sorted((b_, round((x1 - xs2[0]) / l2_, 2), round((x2 - xs2[0]) / l2_, 2)) for c, b_, x1, x2, y in accolades(fig[N_[10]]))
    ok(acc == [(False, 0.0, float(MA)), (False, float(MA), float(TOT)), (True, 0.0, float(TOT))], f"Ex3 Q2 : accolades matin, après-midi et total {acc}")
b3 = bandes(fig[N_[11]])
ok([b3[y] for y in sorted(b3, reverse=True)] == [["otGreen!55"] * TOT + ["white"] * (DE - TOT), ["otMuted!35"] * H + ["white"] * (DE - H)], "Ex3 Q3 : bandes vendus et moitié")
mil = [x1 for o, x1, y1, x2, y2 in traits(fig[N_[11]]) if o.startswith("otRed") and proche(x1, x2)]
xs3 = sorted({round(r_[2], 3) for r_ in rectangles(fig[N_[11]]) if r_[1] == "otInk!55"})
ok(len(mil) == 1 and len(xs3) == DE and proche(mil[0], xs3[H]), "Ex3 Q3 : trait rouge au milieu des bandes")
acc = accolades(fig[N_[11]])
ok(len(acc) == 1 and proche(acc[0][2], xs3[TOT] if len(xs3) == DE else -9) and proche(acc[0][3], xs3[0] + DE * (xs3[1] - xs3[0]) if len(xs3) > 1 else -9), "Ex3 Q3 : accolade sur la part restante")
# --- carte : la bande et la droite montrent toutes deux le pont, nP / DEN
code = fig[N_[12]]
bc = [r_[0] for r_ in sorted(rectangles(code), key=lambda r_: r_[2]) if r_[1] == "otInk!55"]
ok(bc == ["otNavy!45"] * nP + ["white"] * (DEN - nP), f"carte : bande de {nP} parts colorées sur {DEN} ({bc})")
ax = axe(code)
grc, pec = graduations(code, ax[1]) if ax else ([], [])
ptc = [x for c, x, y in points(code)]
ok(len(grc) == 2 and len(pec) == DEN - 1 and len(ptc) == 1 and proche(ptc[0], grc[0] + nP * (grc[1] - grc[0]) / DEN),
   f"carte : point à {nP}/{DEN} sur la droite partagée en {DEN}")

LEGENDES = {
    N_[0]: ["départ", "km"] + [f"${k}$" for k in range(KM + 1)] + [f"${x}$" for x in ("P", "C", "K")],
    N_[1]: ["$0$", "$1$ km", f"$P = {fr(nP, DEN)}$", rf"${nP}$ parts sur ${DEN}$ : ${nP}$ {ORD[DEN]}"],
    N_[2]: [rf"${DEN} + {nC - DEN} = {nC}$ {ORD[DEN]} : ${fr(nC, DEN)}$ km", rf"${DEN} + {DEN} + {nK - 2 * DEN} = {nK}$ {ORD[DEN]} : ${fr(nK, DEN)}$ km"],
    N_[3]: [rf"${kK} = {fr(kK * DEN, DEN)}$", rf"${fr(rK, DEN)}$", rf"${fr(nK, DEN)} = {kK} + {fr(rK, DEN)}$ \quad donc \quad ${kK} < {fr(nK, DEN)} < {kK + 1}$"],
    N_[4]: ["Carnet de l’enseignant · lancer de vortex", "élève", "résultat (en mètres)"],
    N_[5]: ["virgule", "nombre"],
    N_[6]: ["$" + " > ".join(d(V[n]) for n in noms) + "$"],
    N_[7]: [f"${d2(p_)}$", f"${d2(rond)}$", f"${d2(g_)}$", GD, PT, f"$+{d2(rond - p_)}$", f"$+{d2(g_ - rond)}$",
            rf"${d2(rond - p_)} + {d2(g_ - rond)} = {d2(ecart)}$ \quad ${d2(p_)} + {d2(ecart)} = {d2(g_)}$"],
    N_[8]: [rf"Stand du marché de Noël : ${POTS}$ pots de confiture"],
    N_[9]: [rf"${fr(MA, DE)}$ des pots : ${MA} \times {UN} = {MA * UN}$", rf"${fr(1, DE)}$ : ${POTS} \div {DE} = {UN}$ pots"],
    N_[10]: [rf"matin : ${fr(MA, DE)}$", rf"après-midi : ${fr(AP, DE)}$", rf"${fr(MA, DE)} + {fr(AP, DE)} = {fr(TOT, DE)}$",
             rf"${TOT} \times {UN} = {VEND}$ pots \quad ${MA * UN} + {AP * UN} = {VEND}$"],
    N_[11]: ["vendus", "moitié", rf"il reste ${fr(DE - TOT, DE)}$ : ${DE - TOT} \times {UN} = {RESTE}$ pots", rf"${fr(TOT, DE)} > {fr(H, DE)}$ \quad et \quad ${fr(1, 2)} = {fr(H, DE)}$"],
    N_[12]: ["Fractions", "Exercices corrigés · CM2", "Lire et placer des fractions", "Fractions décimales", "Synthèse : le marché de Noël"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(fig[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 15, f"relations des schémas lues : {fig_rel}")

# schémas des énoncés : aucune réponse
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")
ok(not any(re.search(r"\\dfrac|\{,\}", t_) for t_ in textes(fig[N_[0]])), "énoncé Ex1 : pas de fraction sur le sentier")
ok(not any(re.search(r"\{,\}", t_) for t_ in textes(fig[N_[4]])), "énoncé Ex2 : pas de nombre décimal dans le carnet")
ok(not any(str(MA * UN) in t_ or str(VEND) in t_ or str(RESTE) in t_ for t_ in textes(fig[N_[8]])), "énoncé Ex3 : pas de nombre de pots vendus")

# textes alternatifs, refaits avec les données
tf = lambda n, t_: " + ".join(str(a_) if b_ == 1 else f"{a_}/{b_}" for a_, b_ in t_)  # noqa: E731
ALTS = [
    f"Sentier de {KM} km sur une droite graduée de 0 à {KM}, chaque kilomètre partagé en {DEN} parts égales, avec le pont P, la cabane C et la cascade K",
    f"Premier kilomètre partagé en {DEN} {ORD[DEN]} : le pont P est à {nP} parts du départ, soit {nP}/{DEN} km",
    f"Cabane à {DEN} + {nC - DEN} = {nC} {ORD[DEN]} et cascade à {DEN} + {DEN} + {nK - 2 * DEN} = {nK} {ORD[DEN]} du départ : {nC}/{DEN} km et {nK}/{DEN} km",
    f"{nK}/{DEN} = {kK} + {rK}/{DEN} : deux kilomètres entiers et {rK} {ORD[DEN]}, la cascade est entre {kK} km et {kK + 1} km",
    "Carnet de l’enseignant : " + ", ".join(f"{n} {tf(n, t_)} m" for n, t_ in ELEVES),
    "Tableau de numération en dizaines, unités, dixièmes et centièmes : " + ", ".join(f"{n} {dec(V[n])}" for n, _ in ELEVES[:-1]) + f" et {ELEVES[-1][0]} {dec(V[ELEVES[-1][0]])}",
    f"Droite graduée de {dec(nb(labs[0][1].strip('$')) if labs else 0)} à {dec(nb(labs[-1][1].strip('$')) if labs else 0)} en centièmes : "
    + ", ".join(f"{n} {dec(V[n])}" for n in noms[::-1][:-1]) + f" et {noms[0]} {dec(V[noms[0]])} ; " + " > ".join(dec(V[n]) for n in noms),
    f"Sauts sur la droite graduée : de {d2(p_).replace('{,}', ',')} à {d2(rond).replace('{,}', ',')}, {d2(rond - p_).replace('{,}', ',')}, puis de {d2(rond).replace('{,}', ',')} "
    f"à {d2(g_).replace('{,}', ',')}, {d2(g_ - rond).replace('{,}', ',')} ; {d2(rond - p_).replace('{,}', ',')} + {d2(g_ - rond).replace('{,}', ',')} = {d2(ecart).replace('{,}', ',')}",
    f"{POTS} pots de confiture du marché de Noël, rangés en {UN} rangées de {DE} pots",
    f"{POTS} pots partagés en {DE} colonnes de {UN} : {POTS} ÷ {DE} = {UN}, {MA} colonnes vendues le matin, {MA} × {UN} = {MA * UN} pots",
    f"Bande de {DE} douzièmes : {MA} le matin et {AP} l’après-midi, {MA}/{DE} + {AP}/{DE} = {TOT}/{DE}, soit {TOT} × {UN} = {VEND} pots",
    f"{TOT}/{DE} comparé à la moitié, {H}/{DE} : {TOT}/{DE} > {H}/{DE} ; il reste {DE - TOT}/{DE} des pots, soit {DE - TOT} × {UN} = {RESTE} pots",
    "Aperçu : exercices corrigés sur les fractions en CM2, droite graduée, fractions décimales, fraction d’une quantité",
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
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 1, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm2/les-fractions-du-tout-au-nombre", "cm2/comparer-et-calculer-avec-des-fractions", "cm2/prendre-une-fraction-d-une-quantite"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM2)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("123"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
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
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok("exercices-corriges/fractions-cm2" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/{chemin}/" in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 150, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule décimale sans accolades : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok("\\frac{" not in f_, f"\\frac au lieu de \\dfrac : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")

# lettres seules ($P$, $C$, $K$) : celles de l'exercice 1 seulement
morceaux_l = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)
ok(set(re.findall(r"\$([A-Za-z])\$", morceaux_l[1])) == {"P", "C", "K"} and not re.findall(r"\$([A-Za-z])\$", "".join(morceaux_l[2:])), "lettres seules : P, C, K dans l’exercice 1")
for lettre, nom in (("P", "pont"), ("C", "cabane"), ("K", "cascade")):
    ok(not re.search(rf"\b(?:le|la) (?!{nom}\b)\w+ \${lettre}\$", morceaux_l[1]), f"Ex1 : la lettre {lettre} est toujours {nom}")

# FAQ : exemples justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 6, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Le dénominateur, en bas, dit en combien de parts égales on partage l’unité ; le numérateur, en haut, dit combien de parts on prend\. (\d+)/(\d+) se lit « (\w+) (\w+) » : "
    r"l’unité est partagée en \2 parts égales et on en prend \1\.",
    r"On partage chaque unité en autant de parts égales que le dénominateur, puis on compte les parts depuis 0\. Pour placer (\d+)/(\d+), on partage chaque unité en \2 et on compte \1 quarts : "
    r"le point est (\d+) quarts après le (\d+), car \1/\2 = \4 \+ \3/\2\.",
    r"On regarde le dénominateur : 10 donne des dixièmes, 100 des centièmes et 1 000 des millièmes\. (\d+)/100, c’est \1 centièmes, soit (\d+) unités et (\d+) centièmes : \1/100 = (\d+),(\d+)\.",
    r"On compare les numérateurs : les parts ont la même taille, donc la plus grande fraction est celle qui en prend le plus\. (\d+)/(\d+) > (\d+)/\2, car \1 > \3\. "
    r"Pour comparer une fraction à 1, on compare le numérateur au dénominateur : (\d+)/(\d+) > 1, car \4 > \5\.",
    r"On divise la quantité par le dénominateur, puis on multiplie le résultat par le numérateur\. Les (\d+)/(\d+) de (\d+) billes : \3 ÷ \2 = (\d+), puis \1 × \4 = (\d+) billes\.",
    r"On additionne les numérateurs et on garde le dénominateur, car on additionne des parts de même taille : (\d+)/(\d+) \+ (\d+)/\2 = (\d+)/\2\. On n’additionne jamais les dénominateurs\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    a_, b_, mot_a, mot_b = lu[0].groups()
    ok(LETTRES_N.get(int(a_)) == mot_a and ORD.get(int(b_)) == mot_b and int(a_) < int(b_), "FAQ 1 : lecture de la fraction")
    a_, b_, r_, k_ = (int(x) for x in lu[1].groups())
    ok(b_ == 4 and F(a_, b_) == k_ + F(r_, b_) and r_ < b_, "FAQ 2 : placement")
    n_, e_, c_, e2, c2 = (int(x) for x in lu[2].groups())
    ok(F(n_, 100) == e_ + F(c_, 100) and e2 == e_ and c2 == c_, "FAQ 3 : fraction décimale")
    a_, b_, c_, n_, d_ = (int(x) for x in lu[3].groups())
    ok(a_ > c_ and n_ > d_, "FAQ 4 : comparaisons")
    a_, b_, q_, u_, r_ = (int(x) for x in lu[4].groups())
    ok(q_ % b_ == 0 and q_ // b_ == u_ and a_ * u_ == r_, "FAQ 5 : fraction d’une quantité")
    a_, b_, c_, s_ = (int(x) for x in lu[5].groups())
    ok(a_ + c_ == s_, "FAQ 6 : addition")
    for deja in (f"{{{lu[0].group(1)}}}{{{lu[0].group(2)}}}", f"{{{lu[1].group(1)}}}{{{lu[1].group(2)}}}", f"{{{lu[2].group(1)}}}{{100}}", f"{{{lu[4].group(1)}}}{{{lu[4].group(2)}}}",
                 f"{{{lu[5].group(1)}}}{{{lu[5].group(2)}}}"):
        ok("\\dfrac" + deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("293_les-fractions-du-tout-au-nombre", "294_comparer-et-calculer-avec-des-fractions", "295_prendre-une-fraction-dune-quantite", "296_les-nombres-decimaux-jusquaux-milliemes"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM2 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["randonnée", "sentier", "cascade", "cabane", "vortex", "marché de Noël", "confiture", fr(nK, DEN), fr(nC, DEN), fr(t2[0][0], 10), fr(cH, 100), d(V[n1]), d(V[n3])]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(propre not in autre, f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent des données ou du cours
for phrase, quoi in (
        (r"Dans la fraction $\dfrac{a}{b}$, on partage l’unité en $b$ parts égales et on en prend $a$. Une fraction peut être plus grande que $1$ : "
         r"$\dfrac{9}{4} = \dfrac{8}{4} + \dfrac{1}{4} = 2 + \dfrac{1}{4}$.", "rappel : fraction"),
        (r"**Fractions décimales** : $\dfrac{1}{10} = 0{,}1$ (un dixième), $\dfrac{1}{100} = 0{,}01$ (un centième) et $\dfrac{1}{1\,000} = 0{,}001$ (un millième).", "rappel : fractions décimales"),
        (r"$\dfrac{1}{10}$ est un dixième : c’est le premier chiffre après la virgule. $\dfrac{1}{100}$ est un centième : c’est le deuxième chiffre après la virgule.", "Ex2 Q1 méthode")):
    ecrit(phrase, quoi)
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
