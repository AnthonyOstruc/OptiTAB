# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de fractions : CE2 ».

    python -X utf8 -B contenu/exercices-corriges/fractions-ce2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons, fractions comprises) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page
   (les mots « deux douzièmes », « un sixième »… viennent aussi des données).
3. Les schémas sont relus dans le TikZ : gommettes comptées une à une (2
   rangées de 6, même pas, même taille ; la colonne de Capucine, la rangée
   d'Elio), groupes égaux, fontaine droite à 8 graduations de même écart,
   niveaux de citronnade, bandes de même unité, accolades et leurs étiquettes ;
   les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CE2 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, dénominateurs jusqu'à 12).

FCE2_TEXTE et FCE2_FIGURES (variables d'environnement) : autre formulaire.md,
ou autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import os
import re
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("FCE2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/fractions-ce2"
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


sys.path.insert(0, os.environ.get("FCE2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"
MOT = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix", 11: "onze", 12: "douze"}
ORD1 = {3: "tiers", 4: "quart", 5: "cinquième", 6: "sixième", 7: "septième", 8: "huitième", 9: "neuvième", 10: "dixième", 12: "douzième"}
ORD_PL = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 7: "septièmes", 8: "huitièmes", 9: "neuvièmes", 10: "dixièmes", 12: "douzièmes"}
UNE = {2: "une moitié", 3: "un tiers", 4: "un quart"}


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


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
    s = re.sub(r"\\dfrac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", s)
    s = s.replace("\\times", "*")
    if re.search(r"[A-Za-z\\_'\[\];:€]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d+)", r"F('\1')", s)
    try:
        return F(eval(s, {"F": F, "__builtins__": {}}))
    except Exception:
        return None


# ======================================================================= Exercice 1 : la feuille de gommettes
g = lire(r"Capucine et Elio ont chacun une feuille de gommettes identique : \$(\d+)\$ gommettes carrées de même taille, en \$(\d+)\$ rangées de \$(\d+)\$\. "
         r"Capucine utilise les \$(\d+)\$ gommettes d’une colonne de sa feuille ; Elio utilise les \$(\d+)\$ gommettes d’une rangée de la sienne\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
TOT, RG, PR, CAP, EL = (int(x) for x in g)
lire(r"1\. Quelle fraction de sa feuille Capucine a-t-elle utilisée \?", "Ex1 Q1")
g = lire(r"2\. Capucine dit : « J’ai utilisé un (\w+) de ma feuille\. » A-t-elle raison \?", "Ex1 Q2")
lire(r"3\. Quelle fraction de sa feuille Elio a-t-il utilisée \? Qui a utilisé la plus grande part de sa feuille \?", "Ex1 Q3")
ok(g is not None and g[0] == ORD1.get(PR), "Ex1 Q2 : la part annoncée par Capucine est une colonne sur le nombre de colonnes")
ok((FIG.EX1_RANGEES, FIG.EX1_PAR_RANGEE) == (RG, PR), "schémas : données de l’exercice 1")
ok(TOT == RG * PR and CAP == RG and EL == PR and EL > CAP and TOT <= 12 and CAP + 1 != RG, "Ex1 : 12 = 2 × 6, une colonne = 2 gommettes, une rangée = 6")
ok(F(CAP, TOT) == F(1, PR) and F(EL, TOT) == F(1, RG) and F(1, CAP) != F(1, PR) and F(TOT, CAP) != F(CAP, TOT), "Ex1 : fractions égales et erreurs distinctes")
for phrase, quoi in (
        (r"Le dénominateur compte les parts égales de la feuille : ici, les gommettes, qui ont toutes la même taille. Le numérateur compte les parts utilisées.", "Ex1 Q1 méthode"),
        (rf"${RG}$ rangées de ${PR}$ : ${RG} \times {PR} = {TOT}$ gommettes. Le dénominateur est ${TOT}$.", "Ex1 Q1 étape 1"),
        (rf"Une colonne contient ${CAP}$ gommettes, une par rangée. Le numérateur est ${CAP}$.", "Ex1 Q1 étape 2"),
        (rf"Capucine a utilisé ${fr(CAP, TOT)}$ de sa feuille : {MOT[CAP]} {ORD_PL[TOT]}.", "Ex1 Q1 résultat"),
        (rf"Écrire les deux nombres à l’envers et répondre « ${fr(TOT, CAP)}$ ». Le nombre du haut compte les gommettes utilisées, celui du bas toutes les gommettes de "
         rf"la feuille : ${CAP} < {TOT}$, car Capucine n’a pas tout utilisé.", "Ex1 Q1 erreur"),
        (r"Pour écrire la même part avec de plus grandes parts, on regroupe les gommettes en groupes égaux, sans oublier celles qui ne sont pas utilisées.", "Ex1 Q2 méthode"),
        (rf"Chaque colonne contient ${RG}$ gommettes : les ${TOT}$ gommettes forment ${PR}$ colonnes égales, car ${PR} \times {RG} = {TOT}$.", "Ex1 Q2 étape 1"),
        (rf"Capucine a utilisé $1$ colonne sur ${PR}$ : ${fr(CAP, TOT)} = {fr(1, PR)}$.", "Ex1 Q2 étape 2"),
        (rf"Oui, Capucine a raison : ${fr(CAP, TOT)} = {fr(1, PR)}$, elle a utilisé un {ORD1[PR]} de sa feuille.", "Ex1 Q2 résultat"),
        (rf"Penser que ${CAP}$ gommettes font {UNE[CAP]} et répondre « ${fr(1, CAP)}$ ». On compte les groupes égaux de la feuille, pas les gommettes utilisées : "
         rf"il y a ${PR}$ colonnes, donc ${fr(CAP, TOT)} = {fr(1, PR)}$.", "Ex1 Q2 erreur"),
        (r"Les deux feuilles sont identiques : on peut comparer les deux parts. On les écrit avec des parts de même taille, les " + ORD_PL[TOT]
         + r", puis on compare les numérateurs.", "Ex1 Q3 méthode"),
        (rf"Une rangée, c’est ${EL}$ gommettes sur ${TOT}$ : ${fr(EL, TOT)}$. La feuille a ${RG}$ rangées égales, donc ${fr(EL, TOT)} = {fr(1, RG)}$.", "Ex1 Q3 étape 1"),
        (rf"${fr(CAP, TOT)} < {fr(EL, TOT)}$, car ${CAP} < {EL}$ : donc ${fr(1, PR)} < {fr(1, RG)}$.", "Ex1 Q3 étape 2"),
        (rf"Elio a utilisé ${fr(EL, TOT)}$, c’est-à-dire ${fr(1, RG)}$ de sa feuille : c’est lui qui a utilisé la plus grande part.", "Ex1 Q3 résultat"),
        (rf"Croire que ${fr(1, PR)}$ est plus grand que ${fr(1, RG)}$ parce que ${PR}$ est plus grand que ${RG}$, et répondre « Capucine ». Plus il y a de parts égales, "
         rf"plus chaque part est petite : ${fr(1, PR)} < {fr(1, RG)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : la citronnade de la kermesse
g = lire(r"À la kermesse de l’école, la citronnade est servie dans une grande fontaine à robinet, graduée en \$(\d+)\$ parts égales\. Le matin, la fontaine est pleine\. "
         r"On sert \$\\dfrac\{(\d+)\}\{(\d+)\}\$ de la fontaine le matin, puis \$\\dfrac\{1\}\{(\d+)\}\$ de la fontaine l’après-midi\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
P, M, P2, AM = (int(x) for x in g)
lire(r"1\. Quelle fraction de la fontaine a-t-on servie dans la journée \?", "Ex2 Q1")
lire(r"2\. Quelle fraction de la fontaine reste-t-il le soir \?", "Ex2 Q2")
lire(r"3\. Pour le lendemain, il y aura moins de monde : la fontaine doit être remplie à moitié\. Quelle fraction de la fontaine faut-il ajouter à ce qui reste \?", "Ex2 Q3")
ok((FIG.EX2_PARTS, FIG.EX2_MATIN, FIG.EX2_APRES_MIDI, FIG.EX2_LENDEMAIN) == (P, M, AM, 2), "schémas : données de l’exercice 2")
AM8 = P // AM
S = M + AM8
R = P - S
C = P // 2
A = C - R
D = P + AM                                       # dénominateur de l’erreur « on additionne aussi les dénominateurs »
ok(P2 == P and P % AM == 0 and AM == 2 and P % 2 == 0 and 0 < M < P and 0 < R < C and A > 0 and D % 2 == 0 and M + 1 < D // 2 and P <= 12,
   "Ex2 : huitièmes partout, la moitié = 4/8, il reste moins que la moitié")
ok(F(M + 1, D) < F(1, AM) and F(R + C, P) > F(1, 2) and F(R, P) + F(A, P) == F(1, 2), "Ex2 : erreurs repérables par l’ordre de grandeur")
for phrase, quoi in (
        (rf"On réunit deux parts de la même fontaine : on les additionne. Pour additionner, il faut des parts de même taille : on écrit la moitié en {ORD_PL[P]}.", "Ex2 Q1 méthode"),
        (rf"La moitié de la fontaine, ce sont ${AM8}$ parts sur ${P}$ : ${fr(1, AM)} = {fr(AM8, P)}$.", "Ex2 Q1 étape 1"),
        (rf"${fr(M, P)} + {fr(AM8, P)} = {fr(S, P)}$, car ${M} + {AM8} = {S}$ ; le dénominateur ne change pas.", "Ex2 Q1 étape 2"),
        (rf"On a servi ${fr(S, P)}$ de la fontaine dans la journée.", "Ex2 Q1 résultat"),
        (rf"Additionner aussi les dénominateurs et répondre « ${fr(M + 1, D)}$ » : ce serait moins que la moitié servie l’après-midi seule, car "
         rf"la moitié de ${D}$ parts, c’est ${D // 2}$ parts, et ${M + 1} < {D // 2}$. On recoupe d’abord, puis ${fr(M, P)} + {fr(AM8, P)} = {fr(S, P)}$.", "Ex2 Q1 erreur"),
        (r"La fontaine pleine, ce sont toutes les parts. On retire la part servie : c’est une soustraction.", "Ex2 Q2 méthode"),
        (rf"Le matin, la fontaine est pleine : ${fr(P, P)} = 1$, les ${P}$ parts.", "Ex2 Q2 étape 1"),
        (rf"${fr(P, P)} - {fr(S, P)} = {fr(R, P)}$, car ${P} - {S} = {R}$.", "Ex2 Q2 étape 2"),
        (rf"Le soir, il reste ${fr(R, P)}$ de la fontaine.", "Ex2 Q2 résultat"),
        (rf"Répondre « ${fr(S, P)}$ » : c’est la part servie, pas ce qui reste. On vérifie en réunissant les deux : ${fr(R, P)} + {fr(S, P)} = {fr(P, P)}$, la fontaine "
         r"pleine.", "Ex2 Q2 erreur"),
        (rf"On cherche ce qu’il faut ajouter à ${fr(R, P)}$ pour arriver à la moitié : c’est une soustraction. On écrit la moitié en {ORD_PL[P]}, comme à la question 1.",
         "Ex2 Q3 méthode"),
        (rf"${fr(1, 2)} = {fr(C, P)}$ : la moitié de la fontaine, ce sont ${C}$ parts sur ${P}$.", "Ex2 Q3 étape 1"),
        (rf"${fr(C, P)} - {fr(R, P)} = {fr(A, P)}$, car ${C} - {R} = {A}$.", "Ex2 Q3 étape 2"),
        (rf"Il faut ajouter ${fr(A, P)}$ de la fontaine à ce qui reste : autant que ce qu’on a servi le matin, car l’après-midi a vidé une moitié.", "Ex2 Q3 résultat"),
        (rf"Oublier ce qui reste au fond et répondre « ${fr(1, 2)}$ » : la fontaine dépasserait la moitié, car ${fr(R, P)} + {fr(C, P)} = {fr(R + C, P)}$. On vérifie la "
         rf"bonne réponse : ${fr(R, P)} + {fr(A, P)} = {fr(C, P)} = {fr(1, 2)}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# titres des questions et des étapes
QTITRES = [["La part de Capucine", f"Un {ORD1[PR]} de la feuille", "La plus grande part"], ["La citronnade servie", "Ce qui reste", "Pour le lendemain"]]
ETITRES = [["Compter toutes les gommettes", "Compter les gommettes utilisées", "Regrouper par colonnes", "Lire la nouvelle fraction", "La part d’Elio", "Comparer"],
           ["Recouper la moitié", "Additionner", "La fontaine pleine", "Retirer", f"La moitié en {ORD_PL[P]}", "Ce qu’il faut ajouter"]]
SOUS_TITRES = ["Lire une fraction, fractions égales, comparer · Facile · 15 minutes", "Fractions égales, addition, soustraction · Synthèse · 20 minutes"]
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
ok(stats["egalites"] >= 22 and stats["comparaisons"] >= 8, f"relations lues : {stats}")

NBT = r"(?:\d+/\d+|[+\u2212]?\d+)"
MEMBRE = rf"{NBT}(?: [+\u2212×] {NBT})*"
CHAINE = rf"(?<![\w,./\u00a0])(?<![\w)] [+\u2212×] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/\u00a0])(?!,\d)(?! [+\u2212×] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(NBSP, "").replace(MOINS, "-").replace("×", "*")
    if not re.fullmatch(r"[\d()+\-*/ ]+", e):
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
P2_ = rf"\({NUM},{NUM}\)"
dl = FIG.deux_lignes
HP = FIG.HP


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
    """(options, x, y, texte) de chaque \\node placé (coordonnées à 3 décimales)."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2_ + r" \{(.*)\};$", code_, re.M)]


def noeud(code_, texte):
    res = [(o, x, y) for o, x, y, t_ in noeuds(code_) if t_ == texte]
    return res[0] if len(res) == 1 else None


def rects(motif, code_):
    """Rectangles d'un style donné : (groupes du style…, x1, y1, x2, y2)."""
    res = []
    for m_ in re.finditer(motif + " " + P2_ + " rectangle " + P2_ + ";", code_):
        gr = m_.groups()
        res.append(gr[:-4] + tuple(float(v) for v in gr[-4:]))
    return res


def segments(motif, code_):
    return [tuple(float(v) for v in m_.groups()[-4:]) for m_ in re.finditer(motif + " " + P2_ + " -- " + P2_ + ";", code_)]


def accolades(code_):
    """Accolades : (couleur, xa, ya, xb, yb, texte de l'étiquette). L'étiquette est du côté de la pointe (à gauche du sens de parcours), à 0,2 du milieu."""
    res = []
    for c_, xa, ya, xb, yb in re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt\}\] " + P2_ + " -- " + P2_ + ";", code_):
        xa, ya, xb, yb = float(xa), float(ya), float(xb), float(yb)
        if proche(ya, yb):
            dy, dx, ancre = (0.2, 0, "south") if xb > xa else (-0.2, 0, "north")
        else:
            dx, dy, ancre = (-0.2, 0, "east") if yb > ya else (0.2, 0, "west")
        lab = [t_ for o, x, y, t_ in noeuds(code_) if proche(x, (xa + xb) / 2 + dx) and proche(y, (ya + yb) / 2 + dy) and f"anchor={ancre}" in o]
        res.append((c_, xa, ya, xb, yb, lab[0] if len(lab) == 1 else None))
    return res


def accolade_de(code_, texte):
    res = [a_ for a_ in accolades(code_) if a_[5] == texte]
    return res[0] if len(res) == 1 else None


def guides(code_):
    return segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code_)


def sans_reponse(code_, reponses, quoi):
    ecrits = " ".join(textes(code_))
    for r_ in reponses:
        ok(r_ not in ecrits, f"{quoi} : le schéma donne la réponse {r_}")


def gommettes(code_):
    """(fond, bord, pointillés ?, x centre, y centre, largeur, hauteur) de chaque gommette."""
    res = []
    for fo, bo, da, x1, y1, x2, y2 in re.findall(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.6pt, rounded corners=1\.5pt((?:, dash pattern=[^\]]*)?)\] "
                                                 + P2_ + " rectangle " + P2_ + ";", code_):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        res.append((fo, bo, bool(da), round((x1 + x2) / 2, 3), round((y1 + y2) / 2, 3), round(x2 - x1, 3), round(y2 - y1, 3)))
    return res


def feuilles(code_):
    """Chaque feuille (x1, y1, x2, y2) et ses gommettes, de haut en bas."""
    fs = sorted(rects(r"\\filldraw\[fill=white, draw=otMuted, line width=0\.8pt, rounded corners=3pt\]", code_), key=lambda z: -z[1])
    gs = gommettes(code_)
    return [(f_, [g_ for g_ in gs if f_[0] < g_[3] < f_[2] and f_[1] < g_[4] < f_[3]]) for f_ in fs], len(gs)


def grille(f_, gs, quoi):
    """Les gommettes d'une feuille : RG rangées de PR, au pas constant, carrées et de même taille, à l'intérieur de la feuille."""
    xs = sorted({g_[3] for g_ in gs})
    ys = sorted({g_[4] for g_ in gs})
    ok(len(gs) == TOT and len(xs) == PR and len(ys) == RG, f"{quoi} : {len(ys)} rangées de {len(xs)} gommettes ({len(gs)}) au lieu de {RG} × {PR}")
    px = {round(b - a, 3) for a, b in zip(xs, xs[1:])}
    py = {round(b - a, 3) for a, b in zip(ys, ys[1:])}
    ok(len(px) <= 1 and len(py) <= 1 and px == py, f"{quoi} : gommettes au même pas")
    ok(len({(g_[5], g_[6]) for g_ in gs}) == 1 and all(g_[5] == g_[6] for g_ in gs), f"{quoi} : gommettes carrées, toutes de même taille")
    ok(len({(g_[3], g_[4]) for g_ in gs}) == len(gs), f"{quoi} : deux gommettes au même endroit")
    ok(all(f_[0] + 0.05 < g_[3] - g_[5] / 2 and g_[3] + g_[5] / 2 < f_[2] - 0.05 and f_[1] + 0.05 < g_[4] - g_[6] / 2 and g_[4] + g_[6] / 2 < f_[3] - 0.05 for g_ in gs),
       f"{quoi} : gommettes à l’intérieur de la feuille")
    return xs, ys, (px or {0}).pop()


def une_colonne(sel, xs, quoi):
    ok(len(sel) == RG and len({g_[3] for g_ in sel}) == 1, f"{quoi} : une colonne entière ({RG} gommettes)")
    return sel[0][3] if sel else None


def une_rangee(sel, ys, quoi):
    ok(len(sel) == PR and len({g_[4] for g_ in sel}) == 1, f"{quoi} : une rangée entière ({PR} gommettes)")
    return sel[0][4] if sel else None


def a_cote(code_, texte, f_, cote, quoi):
    """L'étiquette est à gauche (ou à droite) de la feuille, à sa hauteur."""
    n_ = noeud(code_, texte)
    ok(n_ is not None and proche(n_[2], (f_[1] + f_[3]) / 2) and (n_[1] < f_[0] if cote == "gauche" else n_[1] > f_[2]), f"{quoi} : « {texte} » {cote} de sa feuille")


# --- Exercice 1, énoncé : deux feuilles, une colonne vide chez Capucine, une rangée vide chez Elio
code = fig[N_[0]]
memes_textes(code, ["Capucine", "Elio"], "énoncé Ex1")
fe, ng = feuilles(code)
ok(len(fe) == 2 and ng == 2 * TOT, "énoncé Ex1 : deux feuilles, toutes les gommettes dessinées")
if len(fe) == 2:
    for (f_, gs), nom in zip(fe, ("Capucine", "Elio")):
        xs, ys, _ = grille(f_, gs, f"énoncé Ex1, feuille de {nom}")
        a_cote(code, nom, f_, "gauche", "énoncé Ex1")
        vides = [g_ for g_ in gs if g_[2] and g_[0] == "white"]
        ok(all(g_[0] == "otSky!55" and not g_[2] for g_ in gs if g_ not in vides), f"énoncé Ex1 : gommettes restantes de {nom} pareilles")
        (une_colonne if nom == "Capucine" else une_rangee)(vides, xs if nom == "Capucine" else ys, f"énoncé Ex1 : place vide chez {nom}")
    ok(proche(fe[0][0][0], fe[1][0][0]) and proche(fe[0][0][2] - fe[0][0][0], fe[1][0][2] - fe[1][0][0]) and fe[1][0][3] + 0.15 < fe[0][0][1],
       "énoncé Ex1 : feuilles identiques, l’une sous l’autre, sans se toucher")
sans_reponse(code, ["=", "<", ">", "dfrac"], "énoncé Ex1")

# --- Ex1 Q1 : 2 × 6 = 12, la colonne de Capucine en orange
code = fig[N_[1]]
memes_textes(code, [f"${PR}$ gommettes par rangée", f"${RG}$ rangées", f"${CAP}$ utilisées", rf"${RG} \times {PR} = {TOT}$ gommettes en tout",
                    rf"Capucine a utilisé ${fr(CAP, TOT)}$ de la feuille"], "Ex1 Q1")
fe, ng = feuilles(code)
ok(len(fe) == 1 and ng == TOT, "Ex1 Q1 : une feuille")
if len(fe) == 1:
    f_, gs = fe[0]
    xs, ys, pas = grille(f_, gs, "Ex1 Q1")
    util = [g_ for g_ in gs if g_[0] == "otOrange!45"]
    xc = une_colonne(util, xs, "Ex1 Q1 : gommettes utilisées")
    ok(all(g_[0] == "otSky!55" for g_ in gs if g_ not in util), "Ex1 Q1 : les autres gommettes pareilles")
    c_ = gs[0][5] / 2
    a1 = accolade_de(code, f"${PR}$ gommettes par rangée")
    ok(a1 is not None and a1[1] <= xs[0] - c_ + 0.001 and a1[3] >= xs[-1] + c_ - 0.001
       and a1[1] > f_[0] - 0.001 and a1[3] < f_[2] + 0.001 and a1[2] > f_[3], "Ex1 Q1 : accolade au-dessus d’une rangée entière")
    a2 = accolade_de(code, f"${RG}$ rangées")
    ok(a2 is not None and a2[1] < f_[0] and a2[2] <= ys[0] - c_ + 0.001 and a2[4] >= ys[-1] + c_ - 0.001, "Ex1 Q1 : accolade le long des rangées, à gauche")
    a3 = accolade_de(code, f"${CAP}$ utilisées")
    ok(a3 is not None and a3[0] == FIG.ORANGE and a3[1] > f_[2] and xc is not None and abs(xc - xs[-1]) < 0.001
       and min(a3[2], a3[4]) <= ys[0] - c_ + 0.001 and max(a3[2], a3[4]) >= ys[-1] + c_ - 0.001, "Ex1 Q1 : accolade des gommettes utilisées, à côté de leur colonne")
    for texte in (rf"${RG} \times {PR} = {TOT}$ gommettes en tout", rf"Capucine a utilisé ${fr(CAP, TOT)}$ de la feuille"):
        n_ = noeud(code, texte)
        ok(n_ is not None and n_[2] < f_[1] - 0.2 and proche(n_[1], (f_[0] + f_[2]) / 2), f"Ex1 Q1 : « {texte[:30]}… » sous la feuille")

# --- Ex1 Q2 : 6 colonnes de 2, une sur 6
code = fig[N_[2]]
memes_textes(code, [f"${k + 1}$" for k in range(PR)] + [f"${PR}$ colonnes égales de ${RG}$ gommettes", rf"${fr(CAP, TOT)} = {fr(1, PR)}$"], "Ex1 Q2")
fe, ng = feuilles(code)
ok(len(fe) == 1 and ng == TOT, "Ex1 Q2 : une feuille")
if len(fe) == 1:
    f_, gs = fe[0]
    xs, ys, pas = grille(f_, gs, "Ex1 Q2")
    util = [g_ for g_ in gs if g_[0] == "otOrange!45"]
    une_colonne(util, xs, "Ex1 Q2 : gommettes utilisées")
    grp = sorted(rects(r"\\draw\[([^,\]]+), line width=1\.1pt, rounded corners=2pt\]", code), key=lambda z: z[1])
    ok(len(grp) == PR, f"Ex1 Q2 : {len(grp)} groupes au lieu de {PR}")
    contenus = [[g_ for g_ in gs if r_[1] < g_[3] < r_[3] and r_[2] < g_[4] < r_[4]] for r_ in grp]
    ok(all(len(c2) == RG and len({g_[3] for g_ in c2}) == 1 for c2 in contenus) and sum(len(c2) for c2 in contenus) == TOT, "Ex1 Q2 : chaque groupe est une colonne de 2")
    ok(all(a_[3] < b_[1] for a_, b_ in zip(grp, grp[1:])), "Ex1 Q2 : groupes séparés")
    ok(all((r_[0] == FIG.ORANGE) == any(g_ in util for g_ in c2) for r_, c2 in zip(grp, contenus)), "Ex1 Q2 : le groupe utilisé en orange, les autres en bleu")
    nums = [noeud(code, f"${k + 1}$") for k in range(PR)]
    ok(all(n_ is not None and proche(n_[1], (r_[1] + r_[3]) / 2) and n_[2] < f_[1] for n_, r_ in zip(nums, grp)), "Ex1 Q2 : les colonnes numérotées de 1 à 6 sous la feuille")
    a1 = accolade_de(code, f"${PR}$ colonnes égales de ${RG}$ gommettes")
    ok(a1 is not None and a1[1] > a1[3] and min(a1[1], a1[3]) <= grp[0][1] + 0.1 and max(a1[1], a1[3]) >= grp[-1][3] - 0.1 and all(a1[2] < n_[2] for n_ in nums if n_),
       "Ex1 Q2 : accolade sous les 6 colonnes")
    n_ = noeud(code, rf"${fr(CAP, TOT)} = {fr(1, PR)}$")
    ok(n_ is not None and n_[1] > f_[2], "Ex1 Q2 : l’égalité à droite de la feuille")

# --- Ex1 Q3 : les deux feuilles, la colonne de Capucine et la rangée d'Elio
code = fig[N_[3]]
memes_textes(code, ["Capucine", "Elio", rf"${fr(CAP, TOT)} = {fr(1, PR)}$", rf"${fr(EL, TOT)} = {fr(1, RG)}$", rf"${fr(CAP, TOT)} < {fr(EL, TOT)}$"], "Ex1 Q3")
fe, ng = feuilles(code)
ok(len(fe) == 2 and ng == 2 * TOT, "Ex1 Q3 : deux feuilles")
if len(fe) == 2:
    for (f_, gs), nom, fond, texte in zip(fe, ("Capucine", "Elio"), ("otOrange!45", "otNavy!30"),
                                         (rf"${fr(CAP, TOT)} = {fr(1, PR)}$", rf"${fr(EL, TOT)} = {fr(1, RG)}$")):
        xs, ys, _ = grille(f_, gs, f"Ex1 Q3, feuille de {nom}")
        a_cote(code, nom, f_, "gauche", "Ex1 Q3")
        a_cote(code, texte, f_, "droite", "Ex1 Q3")
        util = [g_ for g_ in gs if g_[0] == fond]
        (une_colonne if nom == "Capucine" else une_rangee)(util, xs if nom == "Capucine" else ys, f"Ex1 Q3 : gommettes de {nom}")
        ok(all(g_[0] == "otSky!55" for g_ in gs if g_ not in util), f"Ex1 Q3 : autres gommettes de {nom} pareilles")
    ok(proche(fe[0][0][0], fe[1][0][0]) and fe[1][0][3] + 0.15 < fe[0][0][1], "Ex1 Q3 : feuilles l’une sous l’autre, sans se toucher")
    n_ = noeud(code, rf"${fr(CAP, TOT)} < {fr(EL, TOT)}$")
    ok(n_ is not None and n_[2] < fe[1][0][1] - 0.3, "Ex1 Q3 : la comparaison sous les feuilles")


# --- Exercice 2 : la fontaine
def fontaine(code_, quoi):
    """Corps (x gauche, x droit, fond, haut), niveaux remplis [(fond, bas, haut)] en parts, et contrôles communs."""
    m_ = re.search(r"\\draw\[otInk, line width=1\.0pt\] " + P2_ + " -- " + P2_ + " -- " + P2_ + " -- " + P2_ + ";", code_)
    ok(m_ is not None, f"{quoi} : corps de la fontaine")
    if m_ is None:
        return None
    v = [float(x) for x in m_.groups()]
    xg, haut, xg2, bas, xd, bas2, xd2, haut2 = v
    ok(proche(xg, xg2) and proche(xd, xd2) and proche(bas, bas2) and proche(haut, haut2) and xd > xg and haut > bas, f"{quoi} : parois droites (cylindre)")
    hp = (haut - bas) / P
    ok(proche(hp, HP), f"{quoi} : {P} parts de même hauteur")
    tr = sorted(segments(r"\\draw\[otInk, line width=0\.7pt\]", code_), key=lambda z: z[1])
    ok(len(tr) == P - 1 and all(proche(s_[1], bas + (k + 1) * hp) and proche(s_[3], s_[1]) and proche(s_[2], xd) and xg < s_[0] < xd for k, s_ in enumerate(tr)),
       f"{quoi} : {P - 1} graduations à égale distance, contre la paroi")
    niv = []
    for fo, x1, y1, x2, y2 in re.findall(r"\\fill\[([^\]]+)\] " + P2_ + " rectangle " + P2_ + ";", code_):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        ok(proche(x1, xg) and proche(x2, xd), f"{quoi} : la citronnade remplit toute la largeur")
        niv.append((fo, round((y1 - bas) / hp, 3), round((y2 - bas) / hp, 3)))
    rob = rects(r"\\filldraw\[fill=otMuted!35, draw=otInk, line width=0\.8pt\]", code_)
    pieds = [r_ for r_ in rob if proche(r_[3], bas) and xg <= r_[0] and r_[2] <= xd]
    tuyau = [r_ for r_ in rob if proche(r_[2], xg) and bas <= r_[1] and r_[3] <= bas + hp / 2]
    ok(len(rob) == 4 and len(pieds) == 2 and len(tuyau) == 1, f"{quoi} : deux pieds sous la fontaine, robinet au ras du fond")
    return xg, xd, bas, haut, hp, sorted(niv, key=lambda z: z[1])


code = fig[N_[4]]
memes_textes(code, [dl(f"${P}$ parts", "égales"), rf"le matin : ${fr(M, P)}$", rf"l’après-midi : ${fr(1, AM)}$"], "énoncé Ex2")
fo_ = fontaine(code, "énoncé Ex2")
if fo_:
    xg, xd, bas, haut, hp, niv = fo_
    ok(niv == [("otCitron!80", 0, P)], f"énoncé Ex2 : fontaine pleine {niv}")
    a1 = accolade_de(code, dl(f"${P}$ parts", "égales"))
    ok(a1 is not None and a1[1] > xd and proche(a1[2], haut) and proche(a1[4], bas), "énoncé Ex2 : accolade sur toute la hauteur, à droite")
    bad = sorted(rects(r"\\filldraw\[fill=[^,\]]+, draw=[^,\]]+, line width=0\.8pt, rounded corners=4pt\]", code), key=lambda z: -z[1])
    dedans = [[t_ for o, x, y, t_ in noeuds(code) if b_[0] < x < b_[2] and b_[1] < y < b_[3]] for b_ in bad]
    ok(len(bad) == 2 and dedans == [[rf"le matin : ${fr(M, P)}$"], [rf"l’après-midi : ${fr(1, AM)}$"]] and all(b_[0] > a1[1] + 1.4 for b_ in bad if a1),
       "énoncé Ex2 : deux étiquettes avec leur texte, loin de l’accolade")
# la part à rajouter (3/8) est forcément celle du matin : l’après-midi a vidé une moitié ; le corrigé le fait remarquer
ok(A == M, "Ex2 Q3 : remettre jusqu’à la moitié, c’est remettre ce que le matin a pris")
sans_reponse(code, [fr(S, P), fr(R, P), fr(AM8, P), "="], "énoncé Ex2")

# --- Ex2 Q1 : 1/2 = 4/8, puis 3/8 + 4/8 = 7/8 (bandes de même unité)
code = fig[N_[5]]
memes_textes(code, [f"${fr(1, AM)}$", f"${fr(AM8, P)}$", rf"matin : ${fr(M, P)}$", rf"après-midi : ${fr(AM8, P)}$", rf"${fr(M, P)} + {fr(AM8, P)} = {fr(S, P)}$"], "Ex2 Q1")
cases = rects(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.8pt\]", code)
rangs = sorted({round(c_[3], 3) for c_ in cases}, reverse=True)
ok(len(rangs) == 3, "Ex2 Q1 : trois bandes")
if len(rangs) == 3:
    bA, bB, bC = ([c_ for c_ in sorted(cases, key=lambda z: z[2]) if proche(c_[3], y_)] for y_ in rangs)
    x0, x1 = bA[0][2], bA[-1][4]
    U = x1 - x0
    for b_, n, pleines, fond, nom in ((bA, AM, 1, "otGreenDark!22", "la moitié"), (bB, P, AM8, "otGreenDark!22", "les huitièmes")):
        ok(len(b_) == n and all(proche(c_[4] - c_[2], U / n) for c_ in b_) and all(proche(a_[4], c_[2]) for a_, c_ in zip(b_, b_[1:])), f"Ex2 Q1 : bande de {nom} en {n} parts égales")
        ok([c_[0] for c_ in b_] == [fond] * pleines + ["white"] * (n - pleines), f"Ex2 Q1 : parts coloriées de la bande de {nom}")
    ok(len(bC) == P and all(proche(c_[4] - c_[2], U / P) for c_ in bC) and [c_[0] for c_ in bC] == ["otOrange!30"] * M + ["otGreenDark!22"] * AM8 + ["white"] * R,
       "Ex2 Q1 : la bande du total : 3 huitièmes du matin, 4 de l’après-midi")
    ok(all(proche(b_[0][2], x0) and proche(b_[-1][4], x1) for b_ in (bA, bB, bC)), "Ex2 Q1 : les trois bandes ont la même unité, alignées")
    X = lambda k: x0 + k * U / P  # noqa: E731
    gd = guides(code)
    ok(len(gd) == 1 and proche(gd[0][0], X(AM8)) and proche(gd[0][2], X(AM8)) and proche(gd[0][1], bB[0][5]) and proche(gd[0][3], bA[0][3]),
       "Ex2 Q1 : pointillés : la moitié tombe sur le 4e huitième")
    for texte, xa, xb, dessus in ((rf"matin : ${fr(M, P)}$", X(0), X(M), True), (rf"après-midi : ${fr(AM8, P)}$", X(M), X(S), True),
                                  (rf"${fr(M, P)} + {fr(AM8, P)} = {fr(S, P)}$", X(S), X(0), False)):
        a_ = accolade_de(code, texte)
        ok(a_ is not None and proche(a_[1], xa) and proche(a_[3], xb) and ((a_[2] > bC[0][5] and a_[2] < bB[0][3] - 0.6) if dessus else a_[2] < bC[0][3]),
           f"Ex2 Q1 : accolade « {texte[:24]}… »")
    for texte, b_ in ((f"${fr(1, AM)}$", bA), (f"${fr(AM8, P)}$", bB)):
        n_ = noeud(code, texte)
        ok(n_ is not None and n_[1] < x0 and proche(n_[2], (b_[0][3] + b_[0][5]) / 2), f"Ex2 Q1 : « {texte} » devant sa bande")

# --- Ex2 Q2 : il reste 1/8
code = fig[N_[6]]
memes_textes(code, [rf"servi : ${fr(S, P)}$", rf"reste : ${fr(R, P)}$", rf"${fr(P, P)} - {fr(S, P)} = {fr(R, P)}$"], "Ex2 Q2")
fo_ = fontaine(code, "Ex2 Q2")
if fo_:
    xg, xd, bas, haut, hp, niv = fo_
    ok(niv == [("otCitron!80", 0, R)], f"Ex2 Q2 : il reste {R} huitième au fond {niv}")
    a1 = accolade_de(code, rf"servi : ${fr(S, P)}$")
    a2 = accolade_de(code, rf"reste : ${fr(R, P)}$")
    ok(a1 is not None and a1[1] > xd and proche(a1[2], haut) and proche(a1[4], bas + R * hp), "Ex2 Q2 : accolade de la part servie")
    ok(a2 is not None and a2[1] > xd and proche(a2[2], bas + R * hp) and proche(a2[4], bas), "Ex2 Q2 : accolade de ce qui reste")
    n_ = noeud(code, rf"${fr(P, P)} - {fr(S, P)} = {fr(R, P)}$")
    ok(n_ is not None and n_[1] > xd + 2.5 and n_[2] > bas + (R + S / 2) * hp + 0.6, "Ex2 Q2 : le calcul loin des accolades")

# --- Ex2 Q3 : jusqu'à la moitié
code = fig[N_[7]]
memes_textes(code, [rf"moitié : ${fr(1, 2)} = {fr(C, P)}$", rf"à ajouter : ${fr(A, P)}$", rf"reste : ${fr(R, P)}$", rf"${fr(C, P)} - {fr(R, P)} = {fr(A, P)}$"], "Ex2 Q3")
fo_ = fontaine(code, "Ex2 Q3")
if fo_:
    xg, xd, bas, haut, hp, niv = fo_
    ok(niv == [("otCitron!80", 0, R), ("otCitron!35", R, C)], f"Ex2 Q3 : ce qui reste, puis ce qu’on ajoute jusqu’à la moitié {niv}")
    sep = segments(r"\\draw\[otInk, line width=0\.6pt, dash pattern=on 2pt off 1\.5pt\]", code)
    ok(len(sep) == 1 and proche(sep[0][1], bas + R * hp) and proche(sep[0][3], sep[0][1]) and proche(sep[0][0], xg) and proche(sep[0][2], xd),
       "Ex2 Q3 : pointillés au niveau de ce qui reste")
    rg_ = segments(r"\\draw\[otRed, line width=1\.0pt\]", code)
    ok(len(rg_) == 1 and proche(rg_[0][1], bas + C * hp) and proche(rg_[0][3], rg_[0][1]) and rg_[0][0] < xg and proche(rg_[0][2], xd), "Ex2 Q3 : trait rouge à la moitié")
    n_ = noeud(code, rf"moitié : ${fr(1, 2)} = {fr(C, P)}$")
    ok(n_ is not None and proche(n_[2], bas + C * hp) and rg_ and n_[1] < rg_[0][0] and "anchor=east" in n_[0], "Ex2 Q3 : « moitié » au bout du trait rouge")
    a1 = accolade_de(code, rf"à ajouter : ${fr(A, P)}$")
    a2 = accolade_de(code, rf"reste : ${fr(R, P)}$")
    ok(a1 is not None and a1[1] > xd and proche(a1[2], bas + C * hp) and proche(a1[4], bas + R * hp), "Ex2 Q3 : accolade de ce qu’on ajoute")
    ok(a2 is not None and a2[1] > xd and proche(a2[2], bas + R * hp) and proche(a2[4], bas), "Ex2 Q3 : accolade de ce qui reste")
    n_ = noeud(code, rf"${fr(C, P)} - {fr(R, P)} = {fr(A, P)}$")
    ok(n_ is not None and n_[1] - 1.5 > xd + 0.08 and n_[2] > bas + C * hp + 0.6, "Ex2 Q3 : le calcul à l’écart de la fontaine et des accolades")

# --- carte
code = fig[N_[8]]
memes_textes(code, ["Fractions", "Exercices corrigés · CE2", "Lire, fractions égales, comparer", "Synthèse : la citronnade"], "carte")
bc = sorted(rects(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.8pt\]", code), key=lambda z: z[2])
ok(len(bc) == P and [c_[0] for c_ in bc] == ["otOrange!30"] * M + ["otGreenDark!22"] * AM8 + ["white"] * R
   and len({round(c_[4] - c_[2], 3) for c_ in bc}) == 1 and all(proche(a_[4], b_[2]) for a_, b_ in zip(bc, bc[1:])), "carte : bande de 8 huitièmes, 3 + 4 coloriés")

fig_rel = 0
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 9, f"relations des schémas lues : {fig_rel}")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Deux feuilles identiques de {TOT} gommettes en {RG} rangées de {PR} : Capucine a utilisé une colonne, Elio une rangée",
    f"La feuille de Capucine : {RG} rangées de {PR}, {RG} × {PR} = {TOT} gommettes, les {CAP} d’une colonne utilisées, soit {CAP}/{TOT} de la feuille",
    f"Les {TOT} gommettes regroupées en {PR} colonnes de {RG} : Capucine a utilisé 1 colonne sur {PR}, donc {CAP}/{TOT} = 1/{PR}",
    f"Les deux feuilles : {CAP}/{TOT} = 1/{PR} pour Capucine, {EL}/{TOT} = 1/{RG} pour Elio, et {CAP}/{TOT} < {EL}/{TOT}",
    f"La fontaine de citronnade pleine, graduée en {P} parts égales : on sert {M}/{P} le matin et 1/{AM} l’après-midi",
    f"Bandes de même longueur : 1/{AM} = {AM8}/{P}, puis {M}/{P} + {AM8}/{P} = {S}/{P} de la fontaine servis",
    f"La fontaine le soir : {S}/{P} servis, il reste {R}/{P} au fond, {P}/{P} − {S}/{P} = {R}/{P}",
    f"La fontaine pour le lendemain : il reste {R}/{P}, la moitié vaut {C}/{P}, il faut ajouter {C}/{P} − {R}/{P} = {A}/{P}",
    "Aperçu : exercices corrigés de fractions en CE2, lire, comparer, additionner et soustraire",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 9, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b2 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "ce2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["ce2/reconnaitre-des-fractions-egales", "ce2/comparer-des-fractions", "ce2/mesurer-avec-des-fractions-d-unite",
                            "ce2/additionner-et-soustraire-des-fractions"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 2, "2 exercices (consigne CE2)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("12"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
ok("\\div" not in TEXTE and "÷" not in TEXTE, "CE2 : pas de signe de division")
denoms = [int(b_) for b_ in re.findall(r"\\dfrac\{\d+\}\{(\d+)\}", CORPS)] + [int(b_) for _, r_ in INFO["faq"] for b_ in re.findall(r"\d+/(\d+)", r_)]
ok(denoms and max(denoms) <= 12, f"CE2 : dénominateurs jusqu’à 12 ({max(denoms) if denoms else None})")
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS) for n in re.findall(r"\d+", f_) if int(n) > 10_000]
ok(not grands, f"CE2 : nombres au-delà de 10 000 {grands}")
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
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok(SLUG in retour.get("liees", []), f"lien retour absent : {chemin}")
        ok(f"/ressources-gratuites/{SLUG}/" in fichier.read_text(encoding="utf-8").split("<!-- optitab:1 -->", 1)[-1], f"lien retour absent du texte : {chemin}")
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
ok(len(formules) >= 75, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d{4}", f_), f"nombre de 4 chiffres sans espace fine : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok(not re.search(r"\\frac\b", f_), f"\\frac au lieu de \\dfrac : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.findall(r"\$[A-Za-z]\$", CORPS), "pas de lettre seule en formule")
for f_ in figs:
    ok(not re.search(r"(?<!\w)\d{1,3} \d{3}(?!\d)", f_["alt"]), f"alt de {f_['nom']} : espace ordinaire dans un nombre (insécable attendue)")

# FAQ : exemples justes, fixés, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 7, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Le nombre du bas, le dénominateur, dit en combien de parts égales on partage l’unité ; le nombre du haut, le numérateur, dit combien de parts on prend\. "
    r"Par exemple, (\d+)/(\d+) se lit (\w+) (\w+)\.",
    r"On coupe ou on regroupe toutes les parts de la même façon : si la quantité prise ne change pas, les fractions sont égales\. Par exemple, (\d+)/(\d+) = (\d+)/(\d+) : "
    r"chaque (\w+) coupé en (\w+) donne (\w+) (\w+)\.",
    r"Avec le même dénominateur, on compare les numérateurs : (\d+)/(\d+) < (\d+)/(\d+)\. Avec le même numérateur, la plus petite fraction est celle qui a le plus grand "
    r"dénominateur : (\d+)/(\d+) < (\d+)/(\d+)\.",
    r"Quand les parts ont la même taille, on additionne les numérateurs et on garde le dénominateur : (\d+)/(\d+) \+ (\d+)/(\d+) = (\d+)/(\d+)\. Si les parts n’ont pas "
    r"la même taille, on recoupe d’abord les plus grandes\.",
    r"Le dénominateur donne la taille des parts : réunir des (\w+) donne encore des \1\. Par exemple, (\d+)/(\d+) \+ (\d+)/(\d+) = (\d+)/(\d+), et pas (\d+)/(\d+)\.",
    r"Elle vaut 1 : on a pris toutes les parts de l’unité\. Par exemple, (\d+)/(\d+) = 1 et (\d+)/(\d+) = 1\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    EXEMPLES_FAQ = [["3", "5", "trois", "cinquièmes"], ["1", "4", "3", "12", "quart", "trois", "trois", "douzièmes"], ["4", "10", "9", "10", "1", "9", "1", "4"],
                    ["1", "7", "4", "7", "5", "7"], ["cinquièmes", "1", "5", "2", "5", "3", "5", "3", "10"], ["4", "4", "7", "7"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    a_, b_, mot_n, mot_d = lu[0].groups()
    ok(MOT[int(a_)] == mot_n and ORD_PL[int(b_)] == mot_d, "FAQ 1 : la fraction se lit comme elle est écrite")
    a_, b_, c_, d_, part, coupe, n2, ord2 = lu[1].groups()
    kk = [k for k, v in MOT.items() if v == coupe]
    ok(ORD1.get(int(b_)) == part and kk and int(c_) == int(a_) * kk[0] and int(d_) == int(b_) * kk[0] and MOT[int(c_)] == n2 and ORD_PL[int(d_)] == ord2,
       "FAQ 2 : le recoupage décrit donne bien la fraction écrite")
    g3 = [int(x) for x in lu[2].groups()]
    ok(g3[1] == g3[3] and g3[0] < g3[2] and g3[4] == g3[6] and g3[5] > g3[7], "FAQ 3 : même dénominateur, puis même numérateur")
    g4 = [int(x) for x in lu[3].groups()]
    ok(g4[1] == g4[3] == g4[5] and g4[0] + g4[2] == g4[4], "FAQ 4 : parts de même taille")
    g5 = lu[4].groups()
    v5 = [int(x) for x in g5[1:]]
    ok(ORD_PL[v5[1]] == g5[0] and v5[1] == v5[3] == v5[5] and v5[6] == v5[0] + v5[2] and v5[7] == v5[1] + v5[3], "FAQ 5 : l’erreur citée additionne les dénominateurs")
    for deja in re.findall(r"\d+/\d+(?: [+<] \d+/\d+)+", faq):
        a_, op_, b_ = re.split(r" ([+<]) ", deja)[:3]
        motif = re.escape(fr(*a_.split("/"))) + r"\s*" + re.escape(op_) + r"\s*" + re.escape(fr(*b_.split("/")))
        ok(not re.search(motif, CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")

# contextes et calculs : pas déjà dans les pages liées, ni dans les chapitres de fractions de CE2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres.append(("exercices-corriges/fractions-cm2", (FRONT / "contenu" / "exercices-corriges" / "fractions-cm2" / "formulaire.md").read_text(encoding="utf-8")))
for dossier in ("352_reconnaitre-des-fractions-egales", "353_comparer-des-fractions", "354_mesurer-avec-des-fractions-dunite", "355_additionner-et-soustraire-des-fractions"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CE2 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))

PROPRES = ["gommette", "Capucine", "Elio", "kermesse", "citronnade", "fontaine"]
for chemin, autre in autres:
    if chemin in ("exercices-corriges/problemes-ce2", "exercices-corriges/multiplication-ce2"):
        continue                                   # pages de CE2 sur d’autres thèmes : elles parlent de cette page dans leur lien retour
    for propre in PROPRES:
        ok(not re.search(r"\b" + re.escape(propre) + r"(?:s|x)?\b", autre, re.I), f"contexte déjà présent dans {chemin} : {propre}")


def plat(t_):
    t_ = re.sub(r"\\[dt]?frac\{(\d+)\}\{(\d+)\}", r"\1/\2", t_)
    return t_.replace(" ", "").replace(MOINS, "-").replace(NBSP, "")


# chaque comparaison, addition ou soustraction de fractions de la page est nouvelle (les égalités du cours, 1/2 = 4/8…, sont permises)
CALCULS = set()
for source_ in (CORPS, faq):
    for m_ in re.finditer(r"\d+/\d+(?:[+\-]\d+/\d+)*(?:[<>=]\d+/\d+(?:[+\-]\d+/\d+)*)+", plat(source_)):
        CALCULS.add(m_.group(0))
OPERATIONS = sorted(c_ for c_ in CALCULS if re.search(r"[<>+\-]", c_))
ok(len(OPERATIONS) >= 15, f"calculs de fractions relevés : {len(OPERATIONS)}")
for chemin, autre in autres:
    pa = plat(autre)
    for c_ in OPERATIONS:
        morceaux = re.split(r"([<>=])", c_)
        for i_ in range(1, len(morceaux), 2):
            ga, op_, dr = morceaux[i_ - 1], morceaux[i_], morceaux[i_ + 1]
            if op_ == "=" and not re.search(r"[+\-]", ga + dr):
                continue
            formes = [ga + op_ + dr] + ([dr + {"<": ">", ">": "<"}[op_] + ga] if op_ in "<>" else [])
            for fo in formes:
                ok(not re.search(r"(?<![\d/])" + re.escape(fo) + r"(?![\d/])", pa), f"calcul {fo} déjà fait dans {chemin}")

# phrases du rappel (exemples de cours, sans donnée d'exercice)
ecrit(r"dans $\dfrac{2}{5}$, l’unité est partagée en $5$ parts égales et on en prend $2$.", "rappel : lire")
ecrit(r"en coupant chaque part en deux, on ne change pas la quantité, $\dfrac{3}{5} = \dfrac{6}{10}$.", "rappel : fractions égales")
ecrit(r"avec le même dénominateur, on compare les numérateurs, $\dfrac{4}{7} < \dfrac{6}{7}$ ; avec le même numérateur, la fraction qui a le plus grand dénominateur est la "
      r"plus petite, $\dfrac{2}{9} < \dfrac{2}{5}$.", "rappel : comparer")
ecrit(r"on additionne ou on soustrait les numérateurs, et le dénominateur ne change pas, $\dfrac{2}{9} + \dfrac{5}{9} = \dfrac{7}{9}$.", "rappel : additionner")
ecrit(r"On sert $\dfrac{3}{8}$ de la fontaine le matin", "énoncé Ex2")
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
