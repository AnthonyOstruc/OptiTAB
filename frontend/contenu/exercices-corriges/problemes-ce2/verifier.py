# -*- coding: utf-8 -*-
"""Vérification de la page « Problèmes de maths corrigés : CE2 ».

    python -X utf8 -B contenu/exercices-corriges/problemes-ce2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont relus dans le TikZ : schémas en barres à l'échelle (chaque
   morceau a la longueur de sa quantité, la même échelle dans les trois
   schémas de chaque exercice, accolades au bon endroit), droite graduée du
   complément à son échelle et sauts d'une graduation à l'autre, chapiteau,
   panneaux et seaux avec leurs textes ; les schémas des énoncés ne donnent
   pas les réponses.
4. Référencement et forme de la page (CE2 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, nombres jusqu'à 10 000).

PCE2_TEXTE et PCE2_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("PCE2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/problemes-ce2"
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


sys.path.insert(0, os.environ.get("PCE2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"


def d(n):
    """Entier en LaTeX : 1\\,186 (espace fine dès 4 chiffres)."""
    s = str(n)
    return re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", s) if len(s) >= 4 else s


def tt(n):
    """Entier dans un texte alternatif : 1 186 avec une espace insécable."""
    return d(n).replace(r"\,", NBSP)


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


N = r"(\d+(?:\\,\d{3})?)"
EN_LETTRES = {2: "Deux", 3: "Trois", 4: "Quatre", 5: "Cinq", 6: "Six"}

# ======================================================================= Exercice 1 : le chapiteau du cirque
g = lire(r"Le chapiteau d’un cirque a \$" + N + r"\$ places\. Samedi, \$" + N + r"\$ spectateurs sont venus voir le spectacle\. Dimanche, il en est venu \$(\d+)\$ de plus "
         r"que samedi\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
PLACES, SAM, PLUS = entier(g[0]), entier(g[1]), int(g[2])
lire(r"1\. Combien de spectateurs sont venus dimanche \?", "Ex1 Q1")
lire(r"2\. Dimanche, combien de places sont restées vides \?", "Ex1 Q2")
lire(r"3\. Combien de spectateurs sont venus pendant les deux jours \?", "Ex1 Q3")
ok((FIG.EX1_PLACES, FIG.EX1_SAMEDI, FIG.EX1_DE_PLUS) == (PLACES, SAM, PLUS), "schémas : données de l’exercice 1")
DIM = SAM + PLUS
VID = PLACES - DIM
WE = SAM + DIM
DZ = (DIM // 10 + 1) * 10
C1, U1 = PLUS // 100 * 100, PLUS % 100
MS, MD = SAM // 1000 * 1000, DIM // 1000 * 1000
RS, RD = round(SAM, -2), round(DIM, -2)
ok(0 < VID < 100 and DIM % 10 and PLACES % 100 == 0 and DZ < PLACES and 100 <= PLUS < 1000 and C1 and U1 and SAM > PLUS and MS == MD == 1000
   and SAM % 1000 + DIM % 1000 < 1000 and PLACES - SAM > VID and abs(RS + RD - WE) < 50 and 2 * PLACES > WE,
   "Ex1 : données cohérentes (le chapiteau n’est pas plein, complément par la dizaine, mêmes milliers, ordre de grandeur)")
for phrase, quoi in (
        (rf"« ${PLUS}$ de plus que samedi » : dimanche, il est venu plus de monde que samedi. On ajoute ${PLUS}$ au nombre de spectateurs de samedi.", "Ex1 Q1 méthode"),
        (rf"La barre de dimanche est celle de samedi, plus un morceau de ${PLUS}$.", "Ex1 Q1 étape 1"),
        (rf"${d(SAM)} + {C1} = {d(SAM + C1)}$, puis ${d(SAM + C1)} + {U1} = {d(DIM)}$.", "Ex1 Q1 étape 2"),
        (rf"Dimanche, ${d(DIM)}$ spectateurs sont venus.", "Ex1 Q1 résultat"),
        (rf"Soustraire parce que l’on compare deux jours, et répondre « ${SAM - PLUS}$ ». Dimanche, il est venu ${PLUS}$ spectateurs **de plus** : ${d(SAM)} + {PLUS} = {d(DIM)}$, "
         rf"et ${d(DIM)} > {d(SAM)}$.", "Ex1 Q1 erreur"),
        (rf"Les spectateurs de dimanche et les places vides font, ensemble, les ${d(PLACES)}$ places : on cherche ce qu’il faut ajouter à ${d(DIM)}$ pour arriver à ${d(PLACES)}$.",
         "Ex1 Q2 méthode"),
        (rf"${d(DIM)} + {DZ - DIM} = {d(DZ)}$, puis ${d(DZ)} + {PLACES - DZ} = {d(PLACES)}$ : on a ajouté ${DZ - DIM} + {PLACES - DZ} = {VID}$.", "Ex1 Q2 étape 1"),
        (rf"${d(PLACES)} - {d(DIM)} = {VID}$, et ${d(DIM)} + {VID} = {d(PLACES)}$.", "Ex1 Q2 étape 2"),
        (rf"Dimanche, ${VID}$ places sont restées vides.", "Ex1 Q2 résultat"),
        (rf"Calculer avec les spectateurs de samedi et répondre « ${PLACES - SAM}$ ». La question porte sur dimanche : ${d(PLACES)} - {d(DIM)} = {VID}$, alors que "
         rf"${d(PLACES)} - {d(SAM)} = {PLACES - SAM}$ compte les places vides de samedi.", "Ex1 Q2 erreur"),
        (r"On réunit les spectateurs des deux jours : c’est une addition.", "Ex1 Q3 méthode"),
        (rf"${d(MS)} + {d(MD)} = {d(MS + MD)}$ et ${SAM % 1000} + {DIM % 1000} = {SAM % 1000 + DIM % 1000}$, donc ${d(SAM)} + {d(DIM)} = {d(WE)}$.", "Ex1 Q3 étape 1"),
        (rf"${d(SAM)}$ est proche de ${d(RS)}$ et ${d(DIM)}$ de ${d(RD)}$ : ${d(RS)} + {d(RD)} = {d(RS + RD)}$, proche de ${d(WE)}$.", "Ex1 Q3 étape 2"),
        (rf"Pendant les deux jours, ${d(WE)}$ spectateurs sont venus.", "Ex1 Q3 résultat"),
        (rf"Additionner les places du chapiteau et répondre « ${d(2 * PLACES)}$ ». Les places ne sont pas toutes prises : on additionne les spectateurs, "
         rf"${d(SAM)} + {d(DIM)} = {d(WE)}$, et ${d(WE)} < {d(2 * PLACES)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : les coquillages de la plage
g = lire(r"Pendant la sortie à la plage, Anouk ramasse \$(\d+)\$ coquillages\. Son frère Gaspard en ramasse \$(\d+)\$ fois plus\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
A, K = int(g[0]), int(g[1])
lire(r"1\. Combien de coquillages Gaspard a-t-il ramassés \?", "Ex2 Q1")
lire(r"2\. Combien de coquillages Gaspard a-t-il de plus qu’Anouk \?", "Ex2 Q2")
g = lire(r"3\. Ensemble, ils rangent tous leurs coquillages dans \$(\d+)\$ boîtes, le même nombre dans chaque boîte\. Combien de coquillages y a-t-il dans chaque boîte \?", "Ex2 Q3")
arret_si(g is None, "question 3 de l’exercice 2 illisible")
B = int(g[0])
ok((FIG.EX2_ANOUK, FIG.EX2_FOIS, FIG.EX2_BOITES) == (A, K, B), "schémas : données de l’exercice 2")
G = K * A
E = G - A
T = A + G
P = T // B
ok(T % B == 0 and P % 10 == 0 and B * (P // 10) < 100 and G % B == 0 and G // B != P and A % 10 and 10 < A < 100 and 1 < K < 10 and 1 < B < 10 and K != B,
   "Ex2 : partage exact par la table de 6, dizaines entières, mauvais partage aussi exact")
for phrase, quoi in (
        (rf"« ${K}$ fois plus » : la collection d’Anouk est répétée ${K}$ fois. On multiplie ${A}$ par ${K}$.", "Ex2 Q1 méthode"),
        (rf"La barre de Gaspard est faite de ${K}$ barres comme celle d’Anouk : ${' + '.join([str(A)] * K)} = {K} \times {A}$.", "Ex2 Q1 étape 1"),
        (rf"${K} \times {A} = {K} \times {A // 10 * 10} + {K} \times {A % 10}$, c’est-à-dire ${K * (A // 10 * 10)} + {K * (A % 10)} = {G}$.", "Ex2 Q1 étape 2"),
        (rf"Gaspard a ramassé ${G}$ coquillages.", "Ex2 Q1 résultat"),
        (rf"Ajouter ${K}$ et répondre « ${A + K}$ ». « ${K}$ fois plus » n’est pas « ${K}$ de plus » : ${A} + {K} = {A + K}$, alors que ${K} \times {A} = {G}$.", "Ex2 Q1 erreur"),
        (r"On cherche de combien la barre de Gaspard dépasse celle d’Anouk : c’est une soustraction.", "Ex2 Q2 méthode"),
        (rf"La barre de Gaspard dépasse celle d’Anouk de ${K - 1}$ barres de ${A}$ : ${K - 1} \times {A} = {E}$.", "Ex2 Q2 étape 1"),
        (rf"${G} - {A} = {E}$ ; on vérifie : ${A} + {E} = {G}$.", "Ex2 Q2 étape 2"),
        (rf"Gaspard a ${E}$ coquillages de plus qu’Anouk.", "Ex2 Q2 résultat"),
        (rf"Répondre « ${K}$ » parce que Gaspard en a ${K}$ fois plus. « ${K}$ fois plus » dit combien de fois, pas combien de coquillages de plus : ${G} - {A} = {E}$.",
         "Ex2 Q2 erreur"),
        (rf"On réunit d’abord les deux collections, puis on partage le total en ${B}$ parts égales : on cherche le nombre qui, multiplié par ${B}$, donne le total.",
         "Ex2 Q3 méthode"),
        (rf"${A} + {G} = {T}$.", "Ex2 Q3 étape 1"),
        (rf"${B} \times {P // 10} = {B * (P // 10)}$, donc ${B} \times {P} = {T}$ : chaque boîte reçoit ${P}$ coquillages.", "Ex2 Q3 étape 2"),
        (rf"Il y a ${P}$ coquillages dans chaque boîte.", "Ex2 Q3 résultat"),
        (rf"Partager seulement les coquillages de Gaspard et répondre « ${G // B}$ », car ${B} \times {G // B} = {G}$. Les deux enfants rangent tous leurs coquillages : "
         rf"${B} \times {P} = {T}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# titres des questions et des étapes (les nombres des titres viennent des données)
QTITRES = [["Dimanche", "Les places vides", "Le week-end"], [f"{EN_LETTRES.get(K, K)} fois plus", "L’écart", "Les boîtes"]]
ETITRES = [["Le schéma en barres", "Le calcul", "Compléter", "Vérifier", "Additionner", "Vérifier l’ordre de grandeur"],
           ["Le schéma en barres", "Le calcul", "Sur le schéma", "Le calcul", "Le total", "Le partage"]]
SOUS_TITRES = ["Problème en deux étapes, addition et soustraction · Facile · 15 minutes", "« Fois plus », écart et partage · Synthèse · 20 minutes"]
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
ok(stats["egalites"] >= 32 and stats["comparaisons"] >= 2, f"relations lues : {stats}")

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
    """Flèches en arc : (couleur, x départ, y départ, x arrivée, y arrivée)."""
    return [(c_, float(xa), float(ya), float(xb), float(yb)) for c_, xa, ya, _, _, _, _, xb, yb in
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


# --- Exercice 1, énoncé : le chapiteau et les deux panneaux
code = fig[N_[0]]
memes_textes(code, [f"${d(PLACES)}$ places", "samedi", f"${d(SAM)}$ spectateurs", "dimanche", f"${PLUS}$ de plus que samedi"], "énoncé Ex1")
bandes = sorted(rects(r"\\fill\[(otRed!45|white)\]", code), key=lambda z: z[1])
ok(len(bandes) == 8 and [b_[0] for b_ in bandes] == ["otRed!45", "white"] * 4 and all(proche(bandes[k][3], bandes[k + 1][1]) for k in range(7))
   and all(proche(b_[3] - b_[1], bandes[0][3] - bandes[0][1]) for b_ in bandes), "énoncé Ex1 : le chapiteau, 8 bandes égales rouges et blanches")
if bandes:
    sous = [t_ for o, x, y, t_ in noeuds(code) if proche(x, (bandes[0][1] + bandes[-1][3]) / 2) and y < bandes[0][2] and "anchor=north" in o]
    ok(sous == [f"${d(PLACES)}$ places"], "énoncé Ex1 : le nombre de places sous le chapiteau")
pan = sorted(rects(r"\\filldraw\[fill=otNavy!6, draw=otNavy!50, line width=0\.8pt, rounded corners=4pt\]", code), key=lambda z: -z[1])
ok(len(pan) == 2 and [textes_dans(code, p_) for p_ in pan] == [["samedi", f"${d(SAM)}$ spectateurs"], ["dimanche", f"${PLUS}$ de plus que samedi"]],
   "énoncé Ex1 : panneau de samedi en haut, de dimanche en bas, avec leurs textes")
if bandes and pan:
    ok(all(p_[0] > bandes[-1][3] + 0.3 for p_ in pan), "énoncé Ex1 : les panneaux à droite du chapiteau")
sans_reponse(code, (DIM, VID, WE), "énoncé Ex1")

# --- Ex1 Q1 : samedi, puis dimanche = samedi + 245
code = fig[N_[1]]
b1 = barres(code)
ok([b_[0] for b_ in b1] == ["otNavy!22", "otNavy!22", "otGreenDark!22"], "Ex1 Q1 : barre de samedi, puis dimanche en deux morceaux")
if len(b1) == 3:
    ok(proche(b1[0][3], b1[1][3]) and bout_a_bout(b1[1:]) and b1[0][4] > b1[1][4], "Ex1 Q1 : barres alignées à gauche, le morceau de 245 au bout")
    ok(nom_devant(code, b1[0]) == ["samedi"] and nom_devant(code, b1[1]) == ["dimanche"], "Ex1 Q1 : le jour devant chaque barre")
    for b_, v in zip(b1, (SAM, SAM, PLUS)):
        echelle(1, b_, v, "Ex1 Q1")
        ok(textes_dans(code, b_) == [f"${d(v)}$"], f"Ex1 Q1 : {v} écrit dans sa barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b1[2][3]) and proche(acc[0][2], b1[2][5]) and acc[0][5] == f"${PLUS}$ de plus" and acc[0][0] == "otGreenDark",
       "Ex1 Q1 : accolade « de plus » sous le morceau de 245")
    ok(any(proche(x1, b1[0][5]) and proche(x2, b1[0][5]) and proche(max(y1, y2), b1[0][4]) and proche(min(y1, y2), b1[1][6]) for x1, y1, x2, y2 in guides(code)),
       "Ex1 Q1 : pointillés du bout de samedi à la barre de dimanche")
memes_textes(code, ["samedi", "dimanche", f"${d(SAM)}$", f"${d(SAM)}$", f"${PLUS}$", f"${PLUS}$ de plus", rf"dimanche : ${d(SAM)} + {PLUS} = {d(DIM)}$"], "Ex1 Q1")

# --- Ex1 Q2 : la barre des places et la droite du complément
code = fig[N_[2]]
b2 = barres(code)
ok([b_[0] for b_ in b2] == ["otGreenDark!22", "white"] and len(b2) == 2 and b2[1][1] == "otRed" and b2[1][2].startswith(", dash pattern"),
   "Ex1 Q2 : les spectateurs, puis les places vides en pointillés rouges")
if len(b2) == 2:
    ok(bout_a_bout(b2), "Ex1 Q2 : places vides au bout de la barre")
    for b_, v in zip(b2, (DIM, VID)):
        echelle(1, b_, v, "Ex1 Q2")
    ok([textes_dans(code, b_) for b_ in b2] == [[f"${d(DIM)}$ spectateurs"], []], "Ex1 Q2 : texte dans la barre")
    acc = accolades(code)
    att = [(False, b2[0][3], b2[1][5], f"le chapiteau : ${d(PLACES)}$ places", "otInk"), (True, b2[1][3], b2[1][5], dl(f"${VID}$ places", "vides"), "otRed")]
    ok(len(acc) == 2 and all(any(a_[4] == m and proche(a_[1], x1) and proche(a_[2], x2) and a_[5] == lab and a_[0] == c_ for a_ in acc) for m, x1, x2, lab, c_ in att),
       "Ex1 Q2 : accolades des places et des places vides")
axe = segments(r"\\draw\[otInk, line width=0\.9pt, " + FL + r"\]", code)
gr = sorted([s_ for s_ in segments(r"\\draw\[otInk, line width=0\.9pt\]", code) if proche(s_[0], s_[2])], key=lambda z: z[0])
ok(len(axe) == 1 and len(gr) == 3, "Ex1 Q2 : une droite et trois graduations")
if len(axe) == 1 and len(gr) == 3:
    ya = axe[0][1]
    ok(proche(axe[0][1], axe[0][3]) and axe[0][0] < gr[0][0] and axe[0][2] > gr[-1][0] and all(min(s_[1], s_[3]) < ya < max(s_[1], s_[3]) for s_ in gr),
       "Ex1 Q2 : graduations sur la droite")
    xs = [s_[0] for s_ in gr]
    vals = (DIM, DZ, PLACES)
    ok(abs(((xs[1] - xs[0]) / (DZ - DIM)) / ((xs[2] - xs[1]) / (PLACES - DZ)) - 1) < 0.01, "Ex1 Q2 : droite graduée à l’échelle")
    for x_, v in zip(xs, vals):
        lab = [t_ for o, x, y, t_ in noeuds(code) if proche(x, x_) and y < ya and "anchor=north" in o]
        ok(lab == [f"${d(v)}$"], f"Ex1 Q2 : {v} sous sa graduation")
    ar = sorted(arcs(code), key=lambda z: z[1])
    ok(len(ar) == 2, "Ex1 Q2 : deux sauts")
    if len(ar) == 2:
        for (c_, xa, y1, xb, y2), x0, x1, saut_ in zip(ar, xs, xs[1:], (DZ - DIM, PLACES - DZ)):
            ok(c_ == "otGreenDark" and proche(xa, x0) and 0 < x1 - xb <= 0.04 and proche(y1, y2) and y1 > ya, f"Ex1 Q2 : saut de {saut_} d’une graduation à la suivante")
            lab = [t_ for o, x, y, t_ in noeuds(code) if proche(x, (xa + xb) / 2) and y > y1]
            ok(lab == [f"$+{saut_}$"], f"Ex1 Q2 : « +{saut_} » au-dessus de son saut")
memes_textes(code, [f"${d(DIM)}$ spectateurs", f"le chapiteau : ${d(PLACES)}$ places", dl(f"${VID}$ places", "vides"), f"${d(DIM)}$", f"${d(DZ)}$", f"${d(PLACES)}$",
                    f"$+{DZ - DIM}$", f"$+{PLACES - DZ}$", rf"${DZ - DIM} + {PLACES - DZ} = {VID}$, et ${d(DIM)} + {VID} = {d(PLACES)}$"], "Ex1 Q2")

# --- Ex1 Q3 : les deux jours bout à bout
code = fig[N_[3]]
b3 = barres(code)
ok([b_[0] for b_ in b3] == ["otNavy!22", "otGreenDark!22"], "Ex1 Q3 : samedi puis dimanche")
if len(b3) == 2:
    ok(bout_a_bout(b3), "Ex1 Q3 : les deux jours bout à bout")
    for b_, v in zip(b3, (SAM, DIM)):
        echelle(1, b_, v, "Ex1 Q3")
    ok([textes_dans(code, b_) for b_ in b3] == [[f"samedi : ${d(SAM)}$"], [f"dimanche : ${d(DIM)}$"]], "Ex1 Q3 : texte dans chaque barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b3[0][3]) and proche(acc[0][2], b3[1][5]) and acc[0][5] == rf"${d(SAM)} + {d(DIM)} = {d(WE)}$ spectateurs",
       "Ex1 Q3 : accolade sous les deux jours")
memes_textes(code, [f"samedi : ${d(SAM)}$", f"dimanche : ${d(DIM)}$", rf"${d(SAM)} + {d(DIM)} = {d(WE)}$ spectateurs"], "Ex1 Q3")
ok(len(ECH[1]) == 7 and all(abs(e_ / ECH[1][0][0] - 1) < 0.004 for e_, _ in ECH[1]), f"exercice 1 : même échelle dans les trois schémas {[round(e_ * 1000, 4) for e_, _ in ECH[1]]}")

# --- Exercice 2, énoncé : les deux seaux
code = fig[N_[4]]
memes_textes(code, [f"${A}$", "Anouk", "coquillages", "?", "Gaspard", f"${K}$ fois plus"], "énoncé Ex2")
seaux = sorted([tuple(float(v) for v in m_[2:]) for m_ in re.findall(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.9pt\] " + P2 + " -- " + P2 + " -- " + P2
                                                                      + " -- " + P2 + " -- cycle;", code)])
ok(len(seaux) == 2, "énoncé Ex2 : deux seaux")
if len(seaux) == 2:
    for s_, att in zip(seaux, ([f"${A}$", "Anouk", "coquillages"], ["?", "Gaspard", f"${K}$ fois plus"])):
        xc, yb, yh = (s_[0] + s_[2]) / 2, s_[1], s_[5]
        lus = [t_ for o, x, y, t_ in sorted(noeuds(code), key=lambda z: -z[2]) if proche(x, xc) and y < yh]
        ok(lus == att and [t_ for o, x, y, t_ in noeuds(code) if proche(x, xc) and yb < y < yh] == att[:1], f"énoncé Ex2 : seau de {att[1]} et ses textes")
sans_reponse(code, (G, E, T, P), "énoncé Ex2")

# --- Ex2 Q1 et Q2 : Anouk, et Gaspard en 4 barres
for q, n_ in ((1, N_[5]), (2, N_[6])):
    code = fig[n_]
    bq = barres(code)
    fonds = ["otNavy!22"] + (["otOrange!30"] * K if q == 1 else ["otOrange!30"] + ["otGreenDark!22"] * (K - 1))
    ok([b_[0] for b_ in bq] == fonds, f"Ex2 Q{q} : barre d’Anouk et {K} morceaux pour Gaspard")
    if len(bq) == K + 1:
        ok(proche(bq[0][3], bq[1][3]) and bout_a_bout(bq[1:]) and bq[0][4] > bq[1][4], f"Ex2 Q{q} : barres alignées à gauche, morceaux bout à bout")
        ok(nom_devant(code, bq[0]) == ["Anouk"] and nom_devant(code, bq[1]) == ["Gaspard"], f"Ex2 Q{q} : le prénom devant chaque barre")
        for b_ in bq:
            echelle(2, b_, A, f"Ex2 Q{q}")
            ok(textes_dans(code, b_) == [f"${A}$"], f"Ex2 Q{q} : {A} écrit dans chaque morceau")
        ok(any(proche(x1, bq[0][5]) and proche(x2, bq[0][5]) and proche(max(y1, y2), bq[0][4]) and proche(min(y1, y2), bq[1][6]) for x1, y1, x2, y2 in guides(code)),
           f"Ex2 Q{q} : pointillés au bout de la barre d’Anouk")
        acc = accolades(code)
        if q == 1:
            ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], bq[1][3]) and proche(acc[0][2], bq[-1][5]) and acc[0][5] == rf"${K} \times {A} = {G}$",
               "Ex2 Q1 : accolade sous la barre de Gaspard")
        else:
            ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], bq[2][3]) and proche(acc[0][2], bq[-1][5]) and acc[0][5] == rf"de plus : ${K - 1} \times {A} = {E}$"
               and acc[0][0] == "otGreenDark", "Ex2 Q2 : accolade sous les barres de plus")
    lab = [rf"${K} \times {A} = {G}$"] if q == 1 else [rf"de plus : ${K - 1} \times {A} = {E}$", rf"${G} - {A} = {E}$"]
    memes_textes(code, ["Anouk", "Gaspard"] + [f"${A}$"] * (K + 1) + lab, f"Ex2 Q{q}")

# --- Ex2 Q3 : le total, puis les 6 boîtes
code = fig[N_[7]]
b7 = barres(code)
ok([b_[0] for b_ in b7] == ["otNavy!22", "otOrange!30"] + ["otGreenDark!22"] * B, f"Ex2 Q3 : Anouk et Gaspard, puis {B} boîtes")
if len(b7) == B + 2:
    haut, bas = b7[:2], b7[2:]
    ok(bout_a_bout(haut) and bout_a_bout(bas) and proche(haut[0][3], bas[0][3]) and proche(haut[-1][5], bas[-1][5]) and haut[0][4] > bas[0][4],
       "Ex2 Q3 : les deux barres ont la même longueur, le total")
    for b_, v in zip(b7, [A, G] + [P] * B):
        echelle(2, b_, v, "Ex2 Q3")
    ok([textes_dans(code, b_) for b_ in b7] == [[f"${A}$"], [f"${G}$"]] + [[f"${P}$"]] * B, "Ex2 Q3 : nombres dans les barres")
    acc = accolades(code)
    att = [(False, haut[0][3], haut[-1][5], rf"ensemble : ${A} + {G} = {T}$"), (True, bas[0][3], bas[-1][5], rf"${B}$ boîtes : ${B} \times {P} = {T}$")]
    ok(len(acc) == 2 and all(any(a_[4] == m and proche(a_[1], x1) and proche(a_[2], x2) and a_[5] == lab for a_ in acc) for m, x1, x2, lab in att), "Ex2 Q3 : accolades")
memes_textes(code, [f"${A}$", f"${G}$"] + [f"${P}$"] * B + [rf"ensemble : ${A} + {G} = {T}$", rf"${B}$ boîtes : ${B} \times {P} = {T}$"], "Ex2 Q3")
ok(len(ECH[2]) == 2 * (K + 1) + B + 2 and all(abs(e_ / ECH[2][0][0] - 1) < 0.004 for e_, _ in ECH[2]),
   f"exercice 2 : même échelle dans les trois schémas {[round(e_ * 1000, 4) for e_, _ in ECH[2]]}")
# --- carte
code = fig[N_[8]]
memes_textes(code, ["Problèmes", "Exercices corrigés · CE2", "Problème en deux étapes", "Synthèse : fois plus, écart, partage", rf"$\times {K}$"], "carte")
ok(len(barres(code)) == K + 1, "carte : une barre et quatre fois plus")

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
    f"Le chapiteau du cirque a {tt(PLACES)} places : {tt(SAM)} spectateurs samedi, et dimanche {PLUS} de plus que samedi",
    f"Schéma en barres à l’échelle : samedi {tt(SAM)}, dimanche {tt(SAM)} + {PLUS} = {tt(DIM)}",
    f"Barre des {tt(PLACES)} places à l’échelle : {tt(DIM)} spectateurs et {VID} places vides ; droite graduée : {tt(DIM)} + {DZ - DIM} = {tt(DZ)}, "
    f"{tt(DZ)} + {PLACES - DZ} = {tt(PLACES)}, donc {DZ - DIM} + {PLACES - DZ} = {VID}",
    f"Les deux jours bout à bout, à la même échelle : {tt(SAM)} + {tt(DIM)} = {tt(WE)}",
    f"Sortie à la plage : Anouk a ramassé {A} coquillages, Gaspard {K} fois plus",
    f"Schéma en barres : la barre de Gaspard est faite de {K} barres de {A}, {K} × {A} = {G}",
    f"Gaspard dépasse Anouk de {K - 1} barres de {A} : {K - 1} × {A} = {E} et {G} {MOINS} {A} = {E}",
    f"Les {T} coquillages, {A} + {G}, partagés en {B} boîtes de {P} : {B} × {P} = {T}",
    "Aperçu : exercices corrigés de problèmes en CE2, problème en deux étapes, fois plus, écart et partage",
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
ok(INFO["section"] == "ce2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 1, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["ce2/resoudre-un-probleme-en-une-etape", "ce2/organiser-deux-etapes-additives", "ce2/combiner-les-operations",
                            "ce2/distinguer-de-plus-et-fois-plus"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 2, "2 exercices (consigne CE2)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("12"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
ok("\\div" not in TEXTE and "÷" not in TEXTE, "CE2 : le partage se fait avec les tables, sans signe de division")
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS) for n in re.findall(r"\d+(?:\\,\d{3})*", f_) if entier(n) > 10_000]
grands += [n for _, r_ in INFO["faq"] for n in re.findall(r"\d+(?:\u00a0\d{3})*", r_) if int(n.replace(NBSP, "")) > 10_000]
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
ok(texte_stats["FAQ"] >= 8, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"On lit l’énoncé, on cherche ce que l’on demande, puis on fait un schéma pour choisir l’opération\. Pour (\d+) pions et (\d+) pions de plus : \1 \+ \2 = (\d+) pions\.",
    rf"On additionne quand on réunit ou quand on ajoute ; on soustrait quand on enlève\. Si un puzzle a (\d+) pièces et que l’on en a posé (\d+), il en reste \1 {MOINS} \2 = (\d+) "
    r"à poser\.",
    r"« (\d+) de plus » : on ajoute \1 ; « \1 fois plus » : on multiplie par \1\. À partir de (\d+), on trouve \2 \+ \1 = (\d+), mais \1 × \2 = (\d+)\.",
    rf"On cherche ce qu’il faut ajouter au plus petit pour arriver au plus grand, ou on soustrait\. Entre (\d+) et (\d+) : \1 \+ (\d+) = \2, donc l’écart est \2 {MOINS} \1 = \3\.",
    r"On cherche dans les tables le nombre qui, multiplié par le nombre de parts, donne le total\. Pour partager (\d+) marrons entre (\d+) enfants : \2 × (\d+) = \1, "
    r"chacun en reçoit \3\.",
    rf"On refait le calcul dans l’autre sens, puis on regarde si la réponse est raisonnable\. Si (\d+) {MOINS} (\d+) = (\d+), alors \3 \+ \2 = \1\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["125", "48", "173"], ["96", "58", "38"], ["5", "12", "17", "60"], ["68", "110", "42"], ["54", "6", "9"], ["64", "27", "37"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    for deja in ("125 + 48", "96 - 58", r"5 \times 12", "68 + 42", r"6 \times 9", "64 - 27"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CE2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("346_diviser-partager-et-grouper", "347_resoudre-un-probleme-en-une-etape", "348_organiser-deux-etapes-additives", "349_combiner-les-operations",
                "350_distinguer-de-plus-et-fois-plus"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CE2 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))


def present(propre, autre):
    if propre[0].isdigit():
        motif = r"(?<![\d,.])" + r"(?:\\,| |\u00a0|\{,\}|)".join(re.findall(r"\d+", propre)) + r"(?![\d])"
    else:
        motif = r"\b" + re.escape(propre) + r"(?:s|x)?\b"
    return re.search(motif, autre, re.I)


PROPRES = ["cirque", "chapiteau", "coquillage", "Anouk", "Gaspard", "puzzle", "marron", "pion", d(SAM), d(DIM), d(WE)]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not present(propre, autre), f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
ecrit(r"« De plus que » se calcule par une addition, « fois plus que » par une multiplication : $10$ de plus que $25$, c’est $25 + 10 = 35$ ; $4$ fois plus que $25$, "
      r"c’est $4 \times 25 = 100$.", "rappel : de plus, fois plus")
ecrit(r"Pour **partager en parts égales**, on cherche dans les tables : $5 \times 9 = 45$, donc $45$ partagé en $5$ parts égales donne $9$.", "rappel : partage")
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
