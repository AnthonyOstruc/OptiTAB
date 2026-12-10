# -*- coding: utf-8 -*-
"""Vérification de la page « Monnaie : exercices corrigés de CE1 ».

    python -X utf8 -B contenu/exercices-corriges/monnaie-ce1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés (le contenu de la tirelire, le prix
   du puzzle, les deux prix et le billet de la boulangerie) ; chaque réponse
   est recalculée à partir d'elles seules ; chaque phrase de méthode, d'étape,
   de résultat et d'erreur fréquente est refaite avec ces valeurs, puis
   cherchée dans la page. La monnaie rendue avec le moins de pièces est
   recalculée de deux façons (plus grosse pièce d'abord, et recherche de
   toutes les façons de payer).
3. Les schémas sont relus dans le TikZ : chaque pièce a sa valeur, son VRAI
   DIAMÈTRE (diamètres officiels des pièces en euros) et ses vraies couleurs
   (1, 2 et 5 centimes cuivrées ; 10, 20 et 50 centimes dorées ; 1 € argent
   autour d'un cœur doré, 2 € l'inverse) ; chaque billet a son vrai format ;
   les pièces et les billets dessinés sont ceux des énoncés ; les accolades
   regroupent les bons objets ; les barres et les droites sont à l'échelle ;
   les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CE1 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, nombres jusqu'à 1 000 ; « € » collé à son nombre
   par une espace insécable).
5. Les contextes et les calculs de la page ne viennent pas du chapitre de
   monnaie de CE1 de la plateforme ni des pages liées.

MON_TEXTE et MON_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("MON_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/monnaie-ce1"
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


sys.path.insert(0, os.environ.get("MON_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"
EUR = NBSP + "€"                      # « € » collé à son nombre


def entier(s):
    return int(s.replace(r"\,", ""))


def mille(n):
    """Nombre en LaTeX, avec l’espace fine des milliers : 1000 → 1\\,000."""
    return rf"{n // 1000}\,{n % 1000:03d}" if n >= 1000 else str(n)


def prix_tex(c):
    """Somme de c centimes écrite avec une virgule : 105 → $1{,}05$ €."""
    return rf"${c // 100}{{,}}{c % 100:02d}$" + EUR


def prix_txt(c):
    return f"{c // 100},{c % 100:02d} €"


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
    if re.search(r"[A-Za-z\\_'\[\];:€,]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d+)", r"F('\1')", s)
    try:
        return F(eval(s, {"F": F, "__builtins__": {}}))
    except Exception:
        return None


# ======================================================================= La monnaie en euros (valeurs officielles, indépendantes de figures.py)
PIECES_EURO = (200, 100, 50, 20, 10, 5, 2, 1)                       # en centimes
DIAM_OFFICIELS = {1: 16.25, 2: 18.75, 5: 21.25, 10: 19.75, 20: 22.25, 50: 24.25, 100: 23.25, 200: 25.75}     # mm
FORMATS_BILLETS = {500: (120, 62), 1000: (127, 67), 2000: (133, 72)}                                     # mm
ok(FIG.DIAMETRES == DIAM_OFFICIELS, "schémas : diamètres officiels des pièces")
ok(all(FIG.BILLETS[v] == FORMATS_BILLETS[v] for v in FIG.BILLETS), "schémas : formats officiels des billets")
MM = FIG.MM
ok(0.02 <= MM <= 0.05, "schémas : échelle des pièces et des billets")


def moins_de_pieces(r):
    """Le plus petit nombre de pièces pour faire r centimes, par recherche de toutes les façons (sans l’idée de la plus grosse pièce)."""
    meilleur = [0] + [None] * r
    for s in range(1, r + 1):
        cands = [meilleur[s - p] for p in PIECES_EURO if p <= s and meilleur[s - p] is not None]
        meilleur[s] = min(cands) + 1 if cands else None
    return meilleur[r]


def plus_grosse_d_abord(r):
    res = []
    for p in PIECES_EURO:
        while r >= p:
            res.append(p)
            r -= p
    return res


MOTS_NB = {"un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4}
NOMS_NB = {1: "une", 2: "deux", 3: "trois", 4: "quatre"}

# ======================================================================= Exercice 1 : la tirelire de Maëlle
UNITE = rf"(?:{EUR}| centimes)"
g = lire(r"Maëlle ouvre sa tirelire\. Elle y trouve ((?:(?:un|une|deux|trois|quatre) (?:billet|pièce)s? de \$\d+\$" + UNITE + r"(?:, | et )?)+)\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
LISTE1 = g[0]
OBJETS1 = re.findall(r"(un|une|deux|trois|quatre) (billet|pièce)(s?) de \$(\d+)\$" + rf"({EUR}| centimes)", LISTE1)
TIRELIRE = {}
for nb_, sorte, pl, v_, unite in OBJETS1:
    val = int(v_) * (100 if "€" in unite else 1)
    n_ = MOTS_NB[nb_]
    ok((sorte == "billet") == (val in FORMATS_BILLETS) and (sorte == "pièce") == (val in PIECES_EURO), f"Ex1 énoncé : « {sorte} de {v_} {unite} » n’existe pas")
    ok((nb_ == "un") == (sorte == "billet" and n_ == 1) and (pl == "s") == (n_ > 1), f"Ex1 énoncé : accord de « {nb_} {sorte}{pl} »")
    ok(val not in TIRELIRE, "Ex1 énoncé : chaque valeur citée une fois")
    TIRELIRE[val] = n_
ok([v for v in TIRELIRE] == sorted(TIRELIRE, reverse=True), "Ex1 énoncé : de la plus grosse valeur à la plus petite")
ok(LISTE1.count(" et ") == 1 and LISTE1.rsplit(", ", 1)[-1].count(" et ") == 1, "Ex1 énoncé : énumération avec « et » à la fin")
lire(r"1\. Combien d’argent Maëlle a-t-elle \? Écris la somme en euros et en centimes, puis avec une virgule\.", "Ex1 Q1")
lire(r"2\. Combien de centimes cela fait-il en tout \?", "Ex1 Q2")
g = lire(r"3\. Maëlle voudrait un puzzle à \$(\d+)\$" + EUR + r"\. A-t-elle assez d’argent \? S’il lui en manque, combien \?", "Ex1 Q3")
arret_si(g is None, "question 3 de l’exercice 1 illisible")
P1 = int(g[0])
PRIX1 = 100 * P1
ok(FIG.EX1_TIRELIRE == TIRELIRE and FIG.EX1_PRIX == PRIX1, "schémas : données de l’exercice 1")

EN_EUROS = [v for v in TIRELIRE for _ in range(TIRELIRE[v]) if v >= 100]          # dans l’ordre de l’énoncé
EN_CENTIMES = [v for v in TIRELIRE for _ in range(TIRELIRE[v]) if v < 100]
EUROS1 = sum(EN_EUROS) // 100
CENT1 = sum(EN_CENTIMES)
TOTAL1 = 100 * EUROS1 + CENT1
MANQUE = PRIX1 - TOTAL1
ok(sum(EN_EUROS) % 100 == 0 and 0 < CENT1 < 100 and len(EN_EUROS) >= 3 and len(EN_CENTIMES) >= 3 and 0 < MANQUE < 10 and PRIX1 <= 1000 and P1 - EUROS1 == 1,
   "Ex1 : données cohérentes (des euros entiers, moins d’un euro en centimes, il manque quelques centimes, et un euro si on oublie les centimes)")
ok(EUROS1 + CENT1 != TOTAL1 and 10 * EUROS1 + CENT1 != TOTAL1, "Ex1 : les deux erreurs fréquentes donnent bien un autre résultat")


def objets_en_euros():
    """« Le billet de $5$ € et les deux pièces de $2$ € », refait avec l’énoncé."""
    morceaux = []
    for v in TIRELIRE:
        if v < 100:
            continue
        n_ = TIRELIRE[v]
        sorte = "billet" if v in FORMATS_BILLETS else "pièce"
        if n_ == 1:
            morceaux.append(f"{'le' if sorte == 'billet' else 'la'} {sorte} de ${v // 100}${EUR}")
        else:
            morceaux.append(f"les {NOMS_NB[n_]} {sorte}s de ${v // 100}${EUR}")
    txt = ", ".join(morceaux[:-1]) + " et " + morceaux[-1] if len(morceaux) > 1 else morceaux[0]
    return txt[0].upper() + txt[1:]


def liste_dollars(vals):
    vals = [f"${v}$" for v in vals]
    return ", ".join(vals[:-1]) + " et " + vals[-1]


DISTINCTS_C = sorted(set(EN_CENTIMES), reverse=True)
for phrase, quoi in (
        (r"On sépare l’argent en deux tas : d’un côté les euros, de l’autre les centimes, puis on compte chaque tas.", "Ex1 Q1 méthode"),
        (rf"{objets_en_euros()} : ${' + '.join(str(v // 100) for v in EN_EUROS)} = {EUROS1}$ euros.", "Ex1 Q1 étape 1"),
        (rf"Les pièces de {liste_dollars(EN_CENTIMES)} centimes : ${' + '.join(str(v) for v in EN_CENTIMES)} = {CENT1}$ centimes.", "Ex1 Q1 étape 2"),
        (rf"Maëlle a ${EUROS1}$ euros et ${CENT1}$ centimes, soit {prix_tex(TOTAL1)}.", "Ex1 Q1 résultat"),
        (rf"Tout additionner et répondre « ${EUROS1 + CENT1}${EUR} ». Les pièces de {liste_dollars(DISTINCTS_C)} centimes ne valent pas des euros : ensemble, elles font "
         rf"${CENT1}$ centimes, moins d’un euro, car ${CENT1} < 100$.", "Ex1 Q1 erreur"),
        (r"Un euro vaut $100$ centimes : on change les euros en centimes, puis on ajoute les autres centimes.", "Ex1 Q2 méthode"),
        (rf"${EUROS1}$ euros valent ${EUROS1} \times 100 = {100 * EUROS1}$ centimes.", "Ex1 Q2 étape 1"),
        (rf"${100 * EUROS1} + {CENT1} = {TOTAL1}$.", "Ex1 Q2 étape 2"),
        (rf"Maëlle a ${TOTAL1}$ centimes en tout.", "Ex1 Q2 résultat"),
        (rf"Compter $10$ centimes par euro et répondre « ${10 * EUROS1 + CENT1}$ centimes ». Un euro vaut $100$ centimes, pas $10$ : ${EUROS1} \times 100 = {100 * EUROS1}$, "
         rf"puis ${100 * EUROS1} + {CENT1} = {TOTAL1}$.", "Ex1 Q2 erreur"),
        (rf"On compare les deux sommes en centimes : ${P1}$ euros valent ${P1} \times 100 = {mille(PRIX1)}$ centimes.", "Ex1 Q3 méthode"),
        (rf"${TOTAL1} < {mille(PRIX1)}$ : Maëlle n’a pas assez d’argent.", "Ex1 Q3 étape 1"),
        (rf"On avance de ${TOTAL1}$ jusqu’à ${mille(PRIX1)}$ : {', '.join(f'${mille(v)}$' for v in range(TOTAL1 + 1, PRIX1 + 1))}, "
         rf"donc ${TOTAL1} + {MANQUE} = {mille(PRIX1)}$.", "Ex1 Q3 étape 2"),
        (rf"Maëlle n’a pas assez d’argent : il lui manque ${MANQUE}$ centimes.", "Ex1 Q3 résultat"),
        (rf"Compter seulement les euros, ${EUROS1} + {P1 - EUROS1} = {P1}$, et répondre « ${P1 - EUROS1}${EUR} ». Maëlle a aussi ${CENT1}$ centimes : "
         rf"${TOTAL1} + {MANQUE} = {mille(PRIX1)}$, il ne manque que ${MANQUE}$ centimes.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : à la boulangerie
g = lire(r"À la boulangerie, Gaspard achète un croissant à \$(\d+)\{,\}(\d\d)\$" + EUR + r" et une brioche à \$(\d+)\{,\}(\d\d)\$" + EUR
         + r"\. Il paie avec un billet de \$(\d+)\$" + EUR + r"\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
CR = 100 * int(g[0]) + int(g[1])
BR = 100 * int(g[2]) + int(g[3])
B2 = int(g[4])
BILLET2 = 100 * B2
lire(r"1\. Combien Gaspard doit-il payer \?", "Ex2 Q1")
lire(r"2\. Combien la boulangère doit-elle lui rendre \?", "Ex2 Q2")
lire(r"3\. La boulangère rend la monnaie avec le moins de pièces possible\. Quelles pièces donne-t-elle \?", "Ex2 Q3")
ok((FIG.EX2_CROISSANT, FIG.EX2_BRIOCHE, FIG.EX2_BILLET) == (CR, BR, BILLET2), "schémas : données de l’exercice 2")
ok(BILLET2 in FORMATS_BILLETS, "Ex2 : un vrai billet")
T2 = CR + BR
R2 = BILLET2 - T2
CENTAINE = (T2 // 100 + 1) * 100
RENDU = plus_grosse_d_abord(R2)
ok(len(RENDU) == moins_de_pieces(R2), f"Ex2 Q3 : la plus grosse pièce d’abord donne bien le moins de pièces ({RENDU})")
FAUX_CR = 100 * (CR // 100) + 10 * (CR % 100)                   # 1,05 lu « 1 euro et 50 centimes »
ok(CR // 100 == BR // 100 == 1 and 0 < CR % 100 < 10 and BR % 10 == 0 and T2 % 100 and 0 < T2 < BILLET2 and CENTAINE < BILLET2,
   "Ex2 : données cohérentes (prix d’un euro et quelques centimes, le 0 du croissant, achats sous le billet)")
ok(len(RENDU) == 3 and RENDU[0] == 200 and all(v < 100 for v in RENDU[1:]) and len(set(RENDU)) == 3 and R2 not in (CR, BR),
   "Ex2 Q3 : une pièce de 2 € et deux pièces de centimes différentes")
ok(FAUX_CR + BR != T2 and T2 // 100 * 100 != T2, "Ex2 : les erreurs fréquentes donnent bien un autre résultat")
arret_si(len(RENDU) != 3, f"la monnaie rendue ({R2} centimes) ne se fait pas en 3 pièces : {RENDU}")
P0, PA, PB = RENDU
for phrase, quoi in (
        (r"On écrit les deux prix en centimes, puis on les ajoute.", "Ex2 Q1 méthode"),
        (rf"{prix_tex(CR)} c’est ${CR // 100}$ euro et ${CR % 100}$ centimes : $100 + {CR % 100} = {CR}$. De même, {prix_tex(BR)} c’est $100 + {BR % 100} = {BR}$ centimes.",
         "Ex2 Q1 étape 1"),
        (rf"${CR} + {BR} = {T2}$.", "Ex2 Q1 étape 2"),
        (rf"Gaspard doit payer ${T2}$ centimes, soit {prix_tex(T2)}.", "Ex2 Q1 résultat"),
        (rf"Lire {prix_tex(CR)} comme ${CR // 100}$ euro et ${10 * (CR % 100)}$ centimes, et répondre « {prix_tex(FAUX_CR + BR)} ». Le $0$ après la virgule dit qu’il n’y a "
         rf"pas de dizaine de centimes : {prix_tex(CR)} font $100 + {CR % 100} = {CR}$ centimes, et ${CR} + {BR} = {T2}$.", "Ex2 Q1 erreur"),
        (rf"On part du prix des achats et on avance jusqu’au billet : ${B2}$ euros valent ${B2} \times 100 = {BILLET2}$ centimes.", "Ex2 Q2 méthode"),
        (rf"${T2} + {CENTAINE - T2} = {CENTAINE}$.", "Ex2 Q2 étape 1"),
        (rf"${CENTAINE} + {BILLET2 - CENTAINE} = {BILLET2}$.", "Ex2 Q2 étape 2"),
        (rf"La boulangère rend ${CENTAINE - T2} + {BILLET2 - CENTAINE} = {R2}$ centimes, soit {prix_tex(R2)}.", "Ex2 Q2 résultat"),
        (rf"Oublier les centimes, calculer ${B2} - {T2 // 100} = {B2 - T2 // 100}$ et répondre « ${B2 - T2 // 100}${EUR} ». Les achats coûtent {prix_tex(T2)}, "
         rf"pas ${T2 // 100}${EUR} : ${T2} + {R2} = {BILLET2}$, on rend {prix_tex(R2)}.", "Ex2 Q2 erreur"),
        (r"On donne toujours la plus grosse pièce qui ne dépasse pas ce qu’il reste à rendre.", "Ex2 Q3 méthode"),
        (rf"Une pièce de ${P0 // 100}${EUR}, car ${P0} < {R2}$ ; il reste ${R2 - P0}$ centimes : ${P0} + {R2 - P0} = {R2}$.", "Ex2 Q3 étape 1"),
        (rf"Pour ${R2 - P0}$ centimes : une pièce de ${PA}$ centimes et une de ${PB}$ centimes, ${PA} + {PB} = {R2 - P0}$.", "Ex2 Q3 étape 2"),
        (rf"La boulangère donne ${len(RENDU)}$ pièces : une de ${P0 // 100}${EUR}, une de ${PA}$ centimes et une de ${PB}$ centimes, car ${P0} + {PA} + {PB} = {R2}$.",
         "Ex2 Q3 résultat"),
        (rf"Rendre deux pièces de $1${EUR} à la place de la pièce de $2${EUR}, et répondre « ${len(RENDU) + 1}$ pièces ». La somme est juste, mais une seule pièce de "
         rf"$2${EUR} remplace les deux : $100 + 100 = 200$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)
ok(100 + 100 + PA + PB == R2, "Ex2 Q3 erreur : deux pièces de 1 € font bien la même somme")

# ======================================================================= 3. Les schémas (outils)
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


def rects(motif, code_):
    """Rectangles d'un style donné : (groupes du style…, x1, y1, x2, y2)."""
    res = []
    for m_ in re.finditer(motif + " " + P2 + " rectangle " + P2 + ";", code_):
        gr = m_.groups()
        x1, y1, x2, y2 = (float(v) for v in gr[-4:])
        res.append(gr[:-4] + (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))      # coins remis dans l’ordre
    return res


def segments(motif, code_):
    return [tuple(float(v) for v in m_.groups()[-4:]) for m_ in re.finditer(motif + " " + P2 + " -- " + P2 + ";", code_)]


def accolades(code_):
    """Accolades : (couleur, x1, x2, y, en dessous ?, texte de l'étiquette)."""
    res = []
    for c_, mir, x1, y1, x2, y2 in re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_):
        x1, x2, y = float(x1), float(x2), float(y1)
        ok(proche(y1, y2) and x1 < x2, "accolade horizontale, de gauche à droite")
        dy = -0.2 if mir else 0.2
        lab = [t_ for o, x, yy, t_ in noeuds(code_) if proche(x, (x1 + x2) / 2) and proche(yy, y + dy)]
        res.append((c_, x1, x2, y, bool(mir), lab[0] if len(lab) == 1 else None))
    return res


def arcs(code_):
    """Flèches en arc : (couleur, x départ, y départ, x arrivée, y arrivée, hauteur des points de contrôle)."""
    return [(c_, float(xa), float(ya), float(xb), float(yb), float(yc)) for c_, xa, ya, _, yc, _, _, xb, yb in
            re.findall(r"\\draw\[([^,\]]+), line width=1\.0pt, " + FL + r"\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";", code_)]


def chiffres_de(x):
    return re.findall(r"\d+", x.replace(r"\,", "").replace("{,}", ","))


def sans_reponse(code_, reponses, quoi):
    lus = [n for t_ in textes(code_) for n in chiffres_de(t_)]
    for rep in reponses:
        ok(str(rep) not in lus, f"{quoi} : le schéma donne la réponse {rep}")


def couleur(o):
    m_ = re.search(r"text=([^,\]]+)", o)
    return m_.group(1) if m_ else None


NAVY, VERT, ORANGE = "otNavy", "otGreenDark", "otOrange!90!black"


# --- la monnaie dessinée
def valeur_ecrite(t_):
    """« 2 € » → 200, « 50 c » → 50."""
    m_ = re.fullmatch(r"(\d+) (€|c)", t_)
    return None if m_ is None else int(m_.group(1)) * (100 if m_.group(2) == "€" else 1)


def pieces(code_, quoi):
    """Pièces : [(valeur, x, y, r)] ; chacune à son vrai diamètre et à ses vraies couleurs, sans en toucher une autre."""
    res = []
    for fond, x, y, r in re.findall(r"\\filldraw\[fill=(otOr|otCuivre|otArgent), draw=otInk!70, line width=0\.6pt\] " + P2 + r" circle \((\d+\.\d{3})\);", code_):
        x, y, r = float(x), float(y), float(r)
        lab = [(o, t_) for o, xx, yy, t_ in noeuds(code_) if proche(xx, x) and proche(yy, y)]
        v = valeur_ecrite(lab[0][1]) if len(lab) == 1 else None
        ok(v in DIAM_OFFICIELS, f"{quoi} : une pièce sans valeur lisible {lab}")
        if v not in DIAM_OFFICIELS:
            continue
        ok("anchor=center" in lab[0][0] and "inner sep=0pt" in lab[0][0], f"{quoi} : valeur écrite au centre de la pièce de {lab[0][1]}")
        ok(proche(r, DIAM_OFFICIELS[v] / 2 * MM), f"{quoi} : la pièce de {lab[0][1]} n’a pas son vrai diamètre ({r} au lieu de {DIAM_OFFICIELS[v] / 2 * MM:.3f})")
        coeur = re.findall(r"\\fill\[(otOr|otArgent)\] " + re.escape(f"({x:.3f},{y:.3f})") + r" circle \((\d+\.\d{3})\);", code_)
        if v >= 100:
            att = ("otOr", "otArgent") if v == 200 else ("otArgent", "otOr")
            ok(fond == att[0] and len(coeur) == 1 and coeur[0][0] == att[1] and proche(float(coeur[0][1]), 0.7 * r),
               f"{quoi} : pièce de {lab[0][1]} bicolore ({'or autour, argent au centre' if v == 200 else 'argent autour, or au centre'})")
            centre = f"({x:.3f},{y:.3f}) circle "
            ok(bool(coeur) and code_.find(centre + f"({r:.3f});") < code_.find(centre + f"({coeur[0][1]});"), f"{quoi} : le cœur de la pièce de {lab[0][1]} dessiné par-dessus")
        else:
            ok(fond == ("otCuivre" if v < 10 else "otOr") and not coeur, f"{quoi} : pièce de {lab[0][1]} {'cuivrée' if v < 10 else 'dorée'}, d’une seule couleur")
        res.append((v, x, y, r))
    for i, a_ in enumerate(res):
        for b_ in res[i + 1:]:
            ok(math.hypot(a_[1] - b_[1], a_[2] - b_[2]) >= a_[3] + b_[3] + 0.05, f"{quoi} : deux pièces se touchent ({a_[0]} et {b_[0]})")
    ecrites = [t_ for o, x, y, t_ in noeuds(code_) if "fontsize{6.5}" in o]
    ok(len(ecrites) == len(res), f"{quoi} : chaque valeur en petit est sur une pièce")
    return sorted(res, key=lambda z: (-round(z[2], 2), z[1]))


def billets(code_, quoi, pcs=()):
    """Billets : [(valeur, x1, y1, x2, y2)] ; chacun à son vrai format, avec son cadre intérieur, sans toucher une pièce."""
    res = []
    for x1, y1, x2, y2 in rects(r"\\filldraw\[fill=otMuted!22, draw=otInk!70, line width=0\.8pt, rounded corners=2pt\]", code_):
        lab = [t_ for o, x, y, t_ in noeuds(code_) if proche(x, (x1 + x2) / 2) and proche(y, (y1 + y2) / 2)]
        v = valeur_ecrite(lab[0]) if len(lab) == 1 else None
        ok(v in FORMATS_BILLETS, f"{quoi} : billet sans valeur lisible {lab}")
        if v not in FORMATS_BILLETS:
            continue
        w, h = FORMATS_BILLETS[v]
        ok(proche(x2 - x1, w * MM) and proche(y2 - y1, h * MM), f"{quoi} : le billet de {lab[0]} n’a pas son vrai format")
        cadre = [c_ for c_ in rects(r"\\draw\[otInk!40, line width=0\.5pt, rounded corners=2pt\]", code_) if x1 < c_[0] < c_[2] < x2 and y1 < c_[1] < c_[3] < y2]
        ok(len(cadre) == 1 and proche(cadre[0][0] - x1, 0.15) and proche(x2 - cadre[0][2], 0.15) and proche(cadre[0][1] - y1, 0.15) and proche(y2 - cadre[0][3], 0.15),
           f"{quoi} : le cadre intérieur du billet de {lab[0]}")
        for p_ in pcs:
            ok(p_[1] + p_[3] + 0.05 < x1 or p_[1] - p_[3] - 0.05 > x2 or p_[2] + p_[3] + 0.05 < y1 or p_[2] - p_[3] - 0.05 > y2, f"{quoi} : une pièce touche le billet")
        res.append((v, x1, y1, x2, y2))
    return sorted(res, key=lambda z: z[1])


def gauche(o_):
    """Bord gauche d’une pièce (v, x, y, r) ou d’un billet (v, x1, y1, x2, y2)."""
    return o_[1] - o_[3] if len(o_) == 4 else o_[1]


def droite(o_):
    return o_[1] + o_[3] if len(o_) == 4 else o_[3]


def bas(o_):
    return o_[2] - o_[3] if len(o_) == 4 else o_[2]


def sous_accolade(objets, a_):
    """Objets de la rangée posée juste sur l’accolade a_ (moins d’1 cm au-dessus) : ceux qu’elle couvre entièrement, de gauche à droite, et ceux qu’elle coupe."""
    rangee = [o_ for o_ in objets if 0 < bas(o_) - a_[3] < 1.0]
    dedans = [o_ for o_ in rangee if a_[1] - 0.01 <= gauche(o_) and droite(o_) <= a_[2] + 0.01]
    coupes = [o_ for o_ in rangee if o_ not in dedans and gauche(o_) < a_[2] and droite(o_) > a_[1]]
    return sorted(dedans, key=gauche), coupes


# --- Exercice 1, énoncé : la tirelire
code = fig[N_[0]]
pc = pieces(code, "énoncé Ex1")
bl = billets(code, "énoncé Ex1", pc)
ok(Counter(v for v, *_ in pc) + Counter(v for v, *_ in bl) == Counter({v: n for v, n in TIRELIRE.items()}), f"énoncé Ex1 : la monnaie de l’énoncé dessinée {[v for v, *_ in bl + pc]}")
tapis = rects(r"\\filldraw\[fill=otSky, draw=otNavy!40, line width=0\.8pt, rounded corners=6pt\]", code)
ok(len(tapis) == 1 and all(tapis[0][0] < gauche(o_) and droite(o_) < tapis[0][2] and tapis[0][1] < bas(o_) for o_ in pc + bl), "énoncé Ex1 : toute la monnaie dans la tirelire")
titre1 = [(x, y) for o, x, y, t_ in noeuds(code) if t_ == "dans la tirelire de Maëlle"]
ok(len(titre1) == 1 and tapis and titre1[0][1] < tapis[0][3] and all(titre1[0][1] - 0.4 > (o_[2] + o_[3] if len(o_) == 4 else o_[4]) for o_ in pc + bl),
   "énoncé Ex1 : le titre en haut, au-dessus de la monnaie")
memes_textes(code, ["dans la tirelire de Maëlle"] + [f"{v // 100} €" for v, *_ in bl] + [FIG.nom_piece(v) for v, *_ in pc], "énoncé Ex1")
ok(all(FIG.nom_piece(v) == (f"{v // 100} €" if v >= 100 else f"{v} c") for v in PIECES_EURO), "schémas : noms des pièces")
sans_reponse(code, (EUROS1, CENT1, TOTAL1), "énoncé Ex1")          # le manque (5) est aussi la valeur d’une pièce

# --- Ex1 Q1 : les euros, puis les centimes
code = fig[N_[1]]
pc = pieces(code, "Ex1 Q1")
bl = billets(code, "Ex1 Q1", pc)
haut_ = [o_ for o_ in pc if o_[0] >= 100] + bl
bas_ = [o_ for o_ in pc if o_[0] < 100]
acc = accolades(code)
ok(len(bl) == 1 and len(acc) == 2 and all(a_[4] for a_ in acc), "Ex1 Q1 : un billet et deux accolades sous la monnaie")
if len(bl) == 1 and len(acc) == 2:
    b_ = bl[0]
    ok(all(proche(o_[2], (b_[2] + b_[4]) / 2) for o_ in pc if o_[0] >= 100), "Ex1 Q1 : les pièces en euros à côté du billet, à mi-hauteur")
    ok(len({round(o_[2], 3) for o_ in bas_}) == 1 and all(o_[2] + o_[3] + 0.6 < b_[2] for o_ in bas_), "Ex1 Q1 : les pièces en centimes sur une ligne, en dessous")
    a_e = [a_ for a_ in acc if a_[0] == NAVY]
    a_c = [a_ for a_ in acc if a_[0] == ORANGE]
    ok(len(a_e) == 1 and len(a_c) == 1, "Ex1 Q1 : une accolade bleue pour les euros, une orange pour les centimes")
    if a_e and a_c:
        dedans, coupes = sous_accolade(haut_ + bas_, a_e[0])
        vals = [o_[0] for o_ in dedans]
        ok(not coupes and sorted(vals) == sorted(v for v in EN_EUROS) and a_e[0][3] < min(bas(o_) for o_ in dedans) and a_e[0][3] > max(o_[2] + o_[3] for o_ in bas_),
           f"Ex1 Q1 : l’accolade bleue sous les euros, et eux seuls {vals}")
        ok(a_e[0][5] == rf"${' + '.join(str(v // 100) for v in vals)} = {EUROS1}$ euros", f"Ex1 Q1 : la somme des euros sous l’accolade ({a_e[0][5]})")
        ok(bool(dedans) and proche(a_e[0][1], gauche(dedans[0])) and abs(a_e[0][2] - droite(dedans[-1])) <= 0.05, "Ex1 Q1 : l’accolade bleue va du bord du billet au bord de la dernière pièce")
        dedans, coupes = sous_accolade(haut_ + bas_, a_c[0])
        vals = [o_[0] for o_ in dedans]
        ok(not coupes and vals == EN_CENTIMES and a_c[0][3] < min(bas(o_) for o_ in dedans), f"Ex1 Q1 : l’accolade orange sous les centimes, et eux seuls {vals}")
        ok(a_c[0][5] == rf"${' + '.join(str(v) for v in vals)} = {CENT1}$ centimes", f"Ex1 Q1 : la somme des centimes sous l’accolade ({a_c[0][5]})")
        fin1 = [y for o, x, y, t_ in noeuds(code) if t_ == rf"${EUROS1}$ euros et ${CENT1}$ centimes : {FIG.prix(TOTAL1)}"]
        ok(len(fin1) == 1 and fin1[0] < a_c[0][3] - 0.7, "Ex1 Q1 : la somme avec une virgule tout en bas")
ok(FIG.prix(TOTAL1) == prix_tex(TOTAL1).replace(EUR, " €"), "schémas : prix écrits avec une virgule")
memes_textes(code, [f"{v // 100} €" for v, *_ in bl] + [FIG.nom_piece(v) for v, *_ in pc] + [rf"${' + '.join(str(v // 100) for v in EN_EUROS)} = {EUROS1}$ euros",
                    rf"${' + '.join(str(v) for v in EN_CENTIMES)} = {CENT1}$ centimes", rf"${EUROS1}$ euros et ${CENT1}$ centimes : {FIG.prix(TOTAL1)}"], "Ex1 Q1")

# --- Ex1 Q2 : la barre des centimes, à l’échelle
code = fig[N_[2]]
blocs = sorted(rects(r"\\filldraw\[fill=otNavy!15, draw=otInk, line width=0\.8pt\]", code), key=lambda z: z[0])
reste = rects(r"\\filldraw\[fill=otOrange!25, draw=otInk, line width=0\.8pt\]", code)
ok(len(blocs) == EUROS1 and len(reste) == 1, f"Ex1 Q2 : {EUROS1} blocs de 100 et un bloc de {CENT1}")
if len(blocs) == EUROS1 and len(reste) == 1:
    w100 = blocs[0][2] - blocs[0][0]
    ok(all(proche(b_[2] - b_[0], w100) and proche(b_[1], blocs[0][1]) and proche(b_[3], blocs[0][3]) for b_ in blocs), "Ex1 Q2 : blocs de 100 de même taille, alignés")
    ok(all(proche(blocs[k][2], blocs[k + 1][0]) for k in range(len(blocs) - 1)) and proche(blocs[-1][2], reste[0][0]) and proche(reste[0][1], blocs[0][1])
       and proche(reste[0][3], blocs[0][3]), "Ex1 Q2 : barre d’un seul tenant")
    ok(abs((reste[0][2] - reste[0][0]) / w100 - CENT1 / 100) < 0.003, f"Ex1 Q2 : le bloc de {CENT1} à l’échelle des blocs de 100")
    for b_ in blocs:
        ok([t_ for o, x, y, t_ in noeuds(code) if proche(x, (b_[0] + b_[2]) / 2) and proche(y, (b_[1] + b_[3]) / 2)] == ["$100$"], "Ex1 Q2 : « 100 » au milieu de chaque bloc")
    ok([t_ for o, x, y, t_ in noeuds(code) if proche(x, (reste[0][0] + reste[0][2]) / 2) and proche(y, (reste[0][1] + reste[0][3]) / 2)] == [f"${CENT1}$"],
       f"Ex1 Q2 : « {CENT1} » au milieu de son bloc")
    acc = accolades(code)
    h_ = [a_ for a_ in acc if not a_[4]]
    b2_ = [a_ for a_ in acc if a_[4]]
    ok(len(h_) == 1 and h_[0][0] == NAVY and proche(h_[0][1], blocs[0][0]) and proche(h_[0][2], blocs[-1][2]) and h_[0][3] > blocs[0][3]
       and h_[0][5] == rf"${EUROS1}$ euros : ${EUROS1} \times 100 = {100 * EUROS1}$ centimes", "Ex1 Q2 : l’accolade du haut sur les blocs de 100 seulement")
    ok(len(b2_) == 1 and proche(b2_[0][1], blocs[0][0]) and proche(b2_[0][2], reste[0][2]) and b2_[0][3] < blocs[0][1]
       and b2_[0][5] == rf"${100 * EUROS1} + {CENT1} = {TOTAL1}$ centimes", "Ex1 Q2 : l’accolade du bas sur toute la barre")
memes_textes(code, ["$100$"] * EUROS1 + [f"${CENT1}$", rf"${EUROS1}$ euros : ${EUROS1} \times 100 = {100 * EUROS1}$ centimes", rf"${100 * EUROS1} + {CENT1} = {TOTAL1}$ centimes"],
             "Ex1 Q2")


# --- les droites
def droites(code_):
    """Droites : [(y, x début du trait, x bout de la flèche, [x des graduations], [x des grandes graduations])], de haut en bas."""
    res = []
    traits = segments(r"\\draw\[otInk, line width=0\.9pt, " + FL + r"\]", code_)
    grads = [s_ for s_ in segments(r"\\draw\[otInk, line width=0\.9pt\]", code_) if proche(s_[0], s_[2])]
    for xa, ya, xb, yb in traits:
        ok(proche(ya, yb) and xa < xb, "droite : trait horizontal, flèche vers la droite")
        gr = sorted([s_ for s_ in grads if min(s_[1], s_[3]) < ya < max(s_[1], s_[3]) and xa < s_[0] < xb], key=lambda z: z[0])
        ok(all(proche(ya - min(s_[1], s_[3]), max(s_[1], s_[3]) - ya) for s_ in gr), "droite : graduations centrées sur le trait")
        grandes = [s_[0] for s_ in gr if max(s_[1], s_[3]) - ya > 0.15]
        res.append((ya, xa, xb, [s_[0] for s_ in gr], grandes))
    ok(sum(len(d_[3]) for d_ in res) == len(grads), "droites : chaque graduation est sur une droite")
    return sorted(res, key=lambda z: -z[0])


def sous(code_, x_, y_):
    """Textes écrits sous la graduation d'abscisse x_ (droite à la hauteur y_), de haut en bas."""
    return [t_ for o, x, y, t_ in sorted(noeuds(code_), key=lambda z: -z[2]) if proche(x, x_) and y < y_ - 0.15 and "anchor=north" in o]


def verifie_sauts(code_, xs, y_, attendus, quoi):
    """Un arc vert par saut, d’une graduation à la suivante (sans la toucher), et son nombre au-dessus."""
    ar = sorted(arcs(code_), key=lambda z: z[1])
    ok(len(ar) == len(attendus), f"{quoi} : {len(attendus)} sauts")
    for k, ((c_, xa, y1, xb, y2, yc), txt_) in enumerate(zip(ar, attendus)):
        ok(c_ == VERT and proche(xa, xs[k]) and 0 < xs[k + 1] - xb <= 0.04 and proche(y1, y2) and y1 > y_, f"{quoi} : saut {k + 1} d’une graduation à la suivante")
        sommet = y1 + 0.75 * (yc - y1)
        lab = [(y, t_) for o, x, y, t_ in noeuds(code_) if proche(x, (xa + xb) / 2) and y > y1]
        ok([t_ for _, t_ in lab] == [txt_] and all(y >= sommet + 0.05 for y, _ in lab), f"{quoi} : « {txt_} » au-dessus de son saut, sans le toucher")


# --- Ex1 Q3 : de 990 à 1 000, de 1 en 1
code = fig[N_[3]]
dr = droites(code)
ok(len(dr) == 1, "Ex1 Q3 : une droite graduée")
D0 = PRIX1 - 10
if len(dr) == 1:
    d_ = dr[0]
    xs = d_[3]
    ok(len(xs) == 11 and all(abs((xs[k + 1] - xs[k]) / (xs[1] - xs[0]) - 1) < 0.003 for k in range(len(xs) - 1)), f"Ex1 Q3 : 11 graduations régulières, de {D0} à {PRIX1}")
    ok(d_[4] == [xs[0], xs[-1]] and d_[1] < xs[0] and xs[-1] < d_[2], "Ex1 Q3 : grandes graduations aux deux bouts, trait qui dépasse")
    if len(xs) == 11:
        X = lambda v: xs[v - D0]  # noqa: E731
        for v in range(D0, PRIX1 + 1):
            att = {D0: [f"${D0}$"], TOTAL1: [f"${TOTAL1}$", "Maëlle"], PRIX1: [f"${mille(PRIX1)}$", "le puzzle"]}.get(v, [])
            ok(sous(code, X(v), d_[0]) == att, f"Ex1 Q3 : sous la graduation {v} : {att}")
        pt = re.findall(r"\\fill\[otGreenDark\] " + P2 + r" circle \(0\.08\);", code)
        ok(len(pt) == 1 and proche(float(pt[0][0]), X(TOTAL1)) and proche(float(pt[0][1]), d_[0]), f"Ex1 Q3 : le point vert de Maëlle sur {TOTAL1}")
        verifie_sauts(code, [X(v) for v in range(TOTAL1, PRIX1 + 1)], d_[0], ["$+1$"] * MANQUE, "Ex1 Q3")
        fin3 = [y for o, x, y, t_ in noeuds(code) if t_ == rf"${TOTAL1} + {MANQUE} = {mille(PRIX1)}$ : il manque ${MANQUE}$ centimes"]
        ok(len(fin3) == 1 and fin3[0] < d_[0] - 1.0, "Ex1 Q3 : la phrase de réponse sous la droite")
memes_textes(code, [f"${D0}$", f"${TOTAL1}$", f"${mille(PRIX1)}$", "Maëlle", "le puzzle"] + ["$+1$"] * MANQUE
             + [rf"${TOTAL1} + {MANQUE} = {mille(PRIX1)}$ : il manque ${MANQUE}$ centimes"], "Ex1 Q3")

# --- Exercice 2, énoncé : le comptoir
code = fig[N_[4]]
comptoir = rects(r"\\filldraw\[fill=otOrange!15, draw=otOrange!80!black, line width=0\.8pt\]", code)
cro = re.findall(r"\\filldraw\[fill=otOrange!55, draw=otOrange!80!black, line width=0\.8pt\] " + P2 + r" arc\[start angle=180, end angle=0, radius=0\.75\] -- " + P2
                 + r" arc\[start angle=0, end angle=180, radius=0\.38\] -- cycle;", code)
bri = re.findall(r"\\filldraw\[fill=otOrange!45, draw=otOrange!80!black, line width=0\.8pt\] " + P2 + r" ellipse \((\d+\.\d{3}) and (\d+\.\d{3})\);", code)
tete = re.findall(r"\\filldraw\[fill=otOrange!60, draw=otOrange!80!black, line width=0\.8pt\] " + P2 + r" circle \((\d+\.\d{3})\);", code)
etiquettes = sorted(rects(r"\\filldraw\[fill=white, draw=otInk!70, line width=0\.8pt, rounded corners=2pt\]", code), key=lambda z: z[0])
ok(len(comptoir) == 1 and len(cro) == 1 and len(bri) == 1 and len(tete) == 1 and len(etiquettes) == 2, "énoncé Ex2 : le comptoir, un croissant, une brioche, deux étiquettes")
if len(comptoir) == 1 and len(cro) == 1 and len(bri) == 1 and len(tete) == 1 and len(etiquettes) == 2:
    haut_c = comptoir[0][3]
    xc_c, yb_c = float(cro[0][0]) + 0.75, float(cro[0][1])
    ok(proche(yb_c, haut_c) and proche(float(cro[0][2]), xc_c + 0.38) and proche(float(cro[0][3]), yb_c), "énoncé Ex2 : le croissant posé sur le comptoir")
    xc_b, yc_b, rx, ry = (float(v) for v in bri[0])
    ok(proche(yc_b - ry, haut_c) and proche(float(tete[0][0]), xc_b) and abs(float(tete[0][1]) - (yc_b + ry)) < float(tete[0][2]), "énoncé Ex2 : la brioche posée sur le comptoir, sa tête dessus")
    ok(comptoir[0][0] < xc_c - 0.75 and xc_c + 0.75 + 0.2 < xc_b - rx and xc_b + rx < comptoir[0][2], "énoncé Ex2 : croissant et brioche sur le comptoir, séparés")
    for et_, xc, haut_objet, nom, c in ((etiquettes[0], xc_c, yb_c + 0.75, "croissant", CR), (etiquettes[1], xc_b, float(tete[0][1]) + float(tete[0][2]), "brioche", BR)):
        ok(proche((et_[0] + et_[2]) / 2, xc) and et_[1] > haut_objet + 0.1, f"énoncé Ex2 : l’étiquette au-dessus du {nom} ou de la {nom}, sans le toucher")
        ok([t_ for o, x, y, t_ in noeuds(code) if proche(x, xc) and et_[1] < y < et_[3]] == [FIG.prix(c)], f"énoncé Ex2 : le prix {prix_txt(c)} sur l’étiquette")
        lab = [(o, y) for o, x, y, t_ in noeuds(code) if t_ == nom]
        ok(len(lab) == 1 and "anchor=south" in lab[0][0] and lab[0][1] >= et_[3] + 0.05, f"énoncé Ex2 : « {nom} » au-dessus de son étiquette")
    bl = billets(code, "énoncé Ex2")
    ok([b_[0] for b_ in bl] == [BILLET2] and bl[0][1] > max(comptoir[0][2], etiquettes[1][2]) + 0.2, f"énoncé Ex2 : le billet de {B2} € à droite du comptoir")
    lab = [(o, x, y) for o, x, y, t_ in noeuds(code) if t_ == "Gaspard paie avec ce billet"]
    ok(len(lab) == 1 and bl and proche(lab[0][1], (bl[0][1] + bl[0][3]) / 2) and lab[0][2] < bl[0][2] and "anchor=north" in lab[0][0], "énoncé Ex2 : « Gaspard paie avec ce billet » sous le billet")
    lab = [(o, x, y) for o, x, y, t_ in noeuds(code) if t_ == "le comptoir de la boulangerie"]
    ok(len(lab) == 1 and proche(lab[0][1], (comptoir[0][0] + comptoir[0][2]) / 2) and lab[0][2] < comptoir[0][1], "énoncé Ex2 : le nom du comptoir dessous")
memes_textes(code, ["le comptoir de la boulangerie", "croissant", "brioche", FIG.prix(CR), FIG.prix(BR), f"{B2} €", "Gaspard paie avec ce billet"], "énoncé Ex2")
sans_reponse(code, (T2, R2), "énoncé Ex2")
ok(not any(s_ in " ".join(textes(code)) for s_ in (FIG.prix(T2), FIG.prix(R2))), "énoncé Ex2 : ni le total ni la monnaie")
ok(not pieces(code, "énoncé Ex2"), "énoncé Ex2 : pas de pièce (la monnaie est la réponse)")

# --- Ex2 Q1 : la barre des deux prix, à l’échelle
code = fig[N_[5]]
b_c = rects(r"\\filldraw\[fill=otOrange!30, draw=otInk, line width=0\.8pt\]", code)
b_b = rects(r"\\filldraw\[fill=otNavy!15, draw=otInk, line width=0\.8pt\]", code)
ok(len(b_c) == 1 and len(b_b) == 1, "Ex2 Q1 : une barre pour le croissant, une pour la brioche")
if len(b_c) == 1 and len(b_b) == 1:
    a_, b_ = b_c[0], b_b[0]
    ok(proche(a_[2], b_[0]) and proche(a_[1], b_[1]) and proche(a_[3], b_[3]), "Ex2 Q1 : barre d’un seul tenant")
    ok(abs((b_[2] - b_[0]) / (a_[2] - a_[0]) - BR / CR) < 0.003, f"Ex2 Q1 : les deux barres à l’échelle ({BR} et {CR})")
    for r_, nom, c, coul in ((a_, "croissant", CR, ORANGE), (b_, "brioche", BR, NAVY)):
        mil = [(o, t_) for o, x, y, t_ in noeuds(code) if proche(x, (r_[0] + r_[2]) / 2) and proche(y, (r_[1] + r_[3]) / 2)]
        ok([t_ for _, t_ in mil] == [f"${c}$"] and couleur(mil[0][0]) == coul, f"Ex2 Q1 : « {c} » au milieu de la barre du {nom} ou de la {nom}")
        dessus = [y for o, x, y, t_ in noeuds(code) if t_ == nom and proche(x, (r_[0] + r_[2]) / 2)]
        ok(len(dessus) == 1 and dessus[0] > r_[3], f"Ex2 Q1 : « {nom} » au-dessus de sa barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], a_[0]) and proche(acc[0][2], b_[2]) and acc[0][3] < a_[1]
       and acc[0][5] == rf"${CR} + {BR} = {T2}$ centimes, soit {FIG.prix(T2)}", "Ex2 Q1 : l’accolade sous toute la barre, avec le total")
memes_textes(code, [f"${CR}$", f"${BR}$", "croissant", "brioche", rf"${CR} + {BR} = {T2}$ centimes, soit {FIG.prix(T2)}"], "Ex2 Q1")

# --- Ex2 Q2 : compléter jusqu’au billet, à l’échelle
code = fig[N_[6]]
dr = droites(code)
ok(len(dr) == 1, "Ex2 Q2 : une droite")
if len(dr) == 1:
    d_ = dr[0]
    xs = d_[3]
    ok(len(xs) == 3 and d_[1] < xs[0] and xs[-1] < d_[2], f"Ex2 Q2 : trois graduations, {T2}, {CENTAINE} et {BILLET2}")
    if len(xs) == 3:
        ok(abs((xs[1] - xs[0]) / (xs[2] - xs[1]) - (CENTAINE - T2) / (BILLET2 - CENTAINE)) < 0.003, "Ex2 Q2 : les deux sauts à l’échelle")
        for x_, att in zip(xs, ([f"${T2}$", "les achats"], [f"${CENTAINE}$"], [f"${BILLET2}$", "le billet"])):
            ok(sous(code, x_, d_[0]) == att, f"Ex2 Q2 : sous la graduation : {att}")
        verifie_sauts(code, xs, d_[0], [f"$+{CENTAINE - T2}$", f"$+{BILLET2 - CENTAINE}$"], "Ex2 Q2")
        fin2 = [(o, y) for o, x, y, t_ in noeuds(code) if t_ == rf"${CENTAINE - T2} + {BILLET2 - CENTAINE} = {R2}$ centimes, soit {FIG.prix(R2)}"]
        ok(len(fin2) == 1 and couleur(fin2[0][0]) == VERT and fin2[0][1] < d_[0] - 1.0, "Ex2 Q2 : la monnaie rendue sous la droite")
memes_textes(code, [f"${T2}$", f"${CENTAINE}$", f"${BILLET2}$", "les achats", "le billet", f"$+{CENTAINE - T2}$", f"$+{BILLET2 - CENTAINE}$",
                    rf"${CENTAINE - T2} + {BILLET2 - CENTAINE} = {R2}$ centimes, soit {FIG.prix(R2)}"], "Ex2 Q2")

# --- Ex2 Q3 : les pièces rendues
code = fig[N_[7]]
pc = sorted(pieces(code, "Ex2 Q3"), key=lambda z: z[1])
ok([v for v, *_ in pc] == RENDU, f"Ex2 Q3 : les pièces rendues dessinées {[v for v, *_ in pc]}, attendu {RENDU}")
ok(len({round(p_[2], 3) for p_ in pc}) == 1, "Ex2 Q3 : les pièces sur une ligne")
plus = sorted(x for o, x, y, t_ in noeuds(code) if t_ == "$+$")
ok(len(plus) == len(pc) - 1 and all(droite(pc[k]) + 0.1 < plus[k] < gauche(pc[k + 1]) - 0.1 for k in range(len(plus))), "Ex2 Q3 : un « + » entre deux pièces voisines")
acc = accolades(code)
ok(len(acc) == 1 and acc[0][4] and acc[0][0] == ORANGE, "Ex2 Q3 : une accolade orange sous les pièces de centimes")
if len(acc) == 1 and pc:
    dedans, coupes = sous_accolade(pc, acc[0])
    ok(not coupes and [o_[0] for o_ in dedans] == RENDU[1:] and acc[0][3] < min(bas(o_) for o_ in dedans), "Ex2 Q3 : l’accolade sous les pièces de centimes, et elles seules")
    ok(acc[0][5] == rf"${' + '.join(str(v) for v in RENDU[1:])} = {R2 - RENDU[0]}$ centimes", f"Ex2 Q3 : la somme sous l’accolade ({acc[0][5]})")
fin_ = [(o, y) for o, x, y, t_ in noeuds(code) if t_ == rf"${' + '.join(str(v) for v in RENDU)} = {R2}$ centimes : ${len(RENDU)}$ pièces"]
ok(len(fin_) == 1 and couleur(fin_[0][0]) == VERT and acc and fin_[0][1] < acc[0][3] - 0.6, "Ex2 Q3 : la phrase de réponse en bas")
memes_textes(code, [FIG.nom_piece(v) for v in RENDU] + ["$+$"] * (len(RENDU) - 1) + [rf"${' + '.join(str(v) for v in RENDU[1:])} = {R2 - RENDU[0]}$ centimes",
                                                                                   rf"${' + '.join(str(v) for v in RENDU)} = {R2}$ centimes : ${len(RENDU)}$ pièces"], "Ex2 Q3")

# --- carte
code = fig[N_[8]]
pc = pieces(code, "carte")
memes_textes(code, ["Monnaie", "Exercices corrigés · CE1", "Compter les euros et les centimes", "Synthèse : payer, rendre la monnaie"] + [FIG.nom_piece(v) for v, *_ in pc], "carte")
ok(len(pc) == 4 and {200, 100} <= {v for v, *_ in pc}, "carte : quatre pièces, dont 1 € et 2 €")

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
ok(stats["egalites"] >= 28 and stats["comparaisons"] >= 3, f"relations lues : {stats}")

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
NB = lambda n: f"{n:,}".replace(",", NBSP)  # noqa: E731
ALTS = [
    f"La tirelire de Maëlle : {LISTE1.replace('$', '').replace(NBSP, ' ')}",
    f"Les euros d’un côté, les centimes de l’autre : {' + '.join(str(v // 100) for v in EN_EUROS)} = {EUROS1} euros et {' + '.join(str(v) for v in EN_CENTIMES)} = {CENT1} "
    f"centimes, soit {prix_txt(TOTAL1)}",
    f"Barre de {EUROS1} blocs de 100 centimes et d’un bloc de {CENT1} centimes : {EUROS1} × 100 = {100 * EUROS1} et {100 * EUROS1} + {CENT1} = {TOTAL1} centimes",
    f"Droite graduée de {D0} à {NB(PRIX1)} centimes : {TOTAL1} + {MANQUE} = {NB(PRIX1)}, il manque {MANQUE} centimes pour le puzzle à {P1} €",
    f"Le comptoir de la boulangerie : un croissant à {prix_txt(CR)}, une brioche à {prix_txt(BR)} et le billet de {B2} € de Gaspard",
    f"Barre du croissant et de la brioche, à l’échelle : {CR} + {BR} = {T2} centimes, soit {prix_txt(T2)}",
    f"Compléter de {T2} à {BILLET2} sur une droite : {T2} + {CENTAINE - T2} = {CENTAINE}, puis {CENTAINE} + {BILLET2 - CENTAINE} = {BILLET2}, donc "
    f"{CENTAINE - T2} + {BILLET2 - CENTAINE} = {R2} centimes, soit {prix_txt(R2)}",
    f"La monnaie rendue : une pièce de {P0 // 100} €, une de {PA} centimes et une de {PB} centimes, {P0} + {PA} + {PB} = {R2} centimes",
    "Aperçu : exercices corrigés sur la monnaie en CE1, compter les euros et les centimes, payer et rendre la monnaie",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 10, f"calculs des textes alternatifs lus : {texte_stats}")
NOMS_ATTENDUS = [
    "tirelire-billet-de-5-euros-et-pieces", f"compter-{EUROS1}-euros-et-{CENT1}-centimes", f"{EUROS1}-euros-{CENT1}-centimes-egal-{TOTAL1}-centimes",
    f"{TOTAL1}-plus-{MANQUE}-egal-{PRIX1}-centimes-{P1}-euros", f"boulangerie-croissant-brioche-billet-{B2}-euros", f"{CR}-plus-{BR}-egal-{T2}-centimes",
    f"rendre-la-monnaie-de-{T2}-a-{BILLET2}", f"rendre-{R2}-centimes-en-{len(RENDU)}-pieces", "carte-exercices-monnaie-ce1"]
ok([f_["nom"] for f_ in figs] == NOMS_ATTENDUS, "noms des images : ils disent les bons nombres")
ok(TIRELIRE.get(500) == 1, "nom de la première image : un billet de 5 € dans la tirelire")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b2 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "ce1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(all("onnaie" in INFO[c_] for c_ in ("titre", "titreCourt", "titreSeo", "description", "theme")), "« monnaie » dans les titres")
ok(INFO["chapitresLies"] == ["ce1/euros-centimes-et-prix-a-virgule"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 2, "2 exercices (consigne CE1)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("12"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
QTITRES = [["Compter la tirelire", "Tout en centimes", "Le puzzle"], ["Le prix des deux achats", "La monnaie à rendre", "Les pièces rendues"]]
ETITRES = [["Les euros", "Les centimes", "Changer les euros", "Ajouter les centimes", "Comparer", "Ce qui manque"],
           ["En centimes", "Ajouter", "Jusqu’à la centaine", "Jusqu’au billet", "La plus grosse pièce", "Les centimes"]]
SOUS_TITRES = ["Compter, convertir en centimes, comparer · Facile · 15 minutes", "Ajouter des prix, rendre la monnaie · Synthèse · 20 minutes"]
ok(re.findall(r"^\*([^*\n]+)\*$", CORPS, re.M) == SOUS_TITRES, f"sous-titres des exercices {re.findall(r'^[*]([^*\n]+)[*]$', CORPS, re.M)}")
parties_ex = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)[1:]
for k, (txt, qt_, et_) in enumerate(zip(parties_ex, QTITRES, ETITRES)):
    lus = re.findall(r"^#### Question (\d) : (.+)$", txt, re.M)
    ok(lus == [(str(i + 1), t_) for i, t_ in enumerate(qt_)], f"Ex{k + 1} : titres des questions {lus}")
    ok(re.findall(r"^::: etape (.+)$", txt, re.M) == et_, f"Ex{k + 1} : titres des étapes {re.findall(r'^::: etape (.+)$', txt, re.M)}")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
ok("\\div" not in TEXTE and "÷" not in TEXTE, "CE1 : pas de signe de division")
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS) for n in re.findall(r"\d+(?:\\,\d{3})*", f_) if entier(n) > 1000]
grands += [n for _, r_ in INFO["faq"] for n in re.findall(r"\d+(?:\u00a0\d{3})*", r_) if int(n.replace(NBSP, "")) > 1000]
ok(not grands, f"CE1 : nombres au-delà de 1 000 {grands}")
tables = [(int(a_), int(b_)) for f_ in re.findall(r"\$([^$]+)\$", CORPS) for a_, b_ in re.findall(r"(\d+) \\times (\d+)", f_)]
tables += [(int(a_), int(b_)) for _, r_ in INFO["faq"] for a_, b_ in re.findall(r"(\d+) × (\d+)", r_)]
ok(tables and all(min(a_, b_) <= 10 for a_, b_ in tables), f"CE1 : multiplications par un nombre d’un chiffre ou par 10 seulement {tables}")
ok(not re.search(r"\$[^$]*\{,\}[^$]*(?:[+\-=<>]|\\times)[^$]*\$", CORPS), "CE1 : pas de calcul avec des nombres à virgule (on calcule en centimes)")
ok(not re.search(r"[^\u00a0]€", CORPS) and not re.search(r"\d €", " ".join(r_ for _, r_ in INFO["faq"])), "« € » collé à son nombre par une espace insécable")
ok(not re.search(r"(?<![\w])(?:0|[1-9]\d*)\$\s*c(?:ts?)?\b", CORPS), "« centimes » écrit en entier dans le texte")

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
# des pages liées sont écrites par un générateur : le lien retour doit y être, sinon une nouvelle génération l’effacerait
GEN_FICHES = (FRONT / "contenu" / "fiches" / "generer_fiches.py").read_text(encoding="utf-8")
for chemin in INFO["liees"]:
    if chemin.startswith("fiches/"):
        ok(re.search(r'^ *"' + re.escape(chemin.split("/")[1]) + r'": \[.*"' + re.escape(SLUG) + '"', GEN_FICHES, re.M) is not None,
           f"lien retour absent de generer_fiches.py : {chemin}")
    gen = FRONT / "contenu" / chemin / "generer.py"
    if gen.exists():
        g_txt = gen.read_text(encoding="utf-8")
        ok(f'"{SLUG}"' in g_txt and url_publique(SLUG) in g_txt, f"lien retour absent du générateur de {chemin}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 100, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d{4}", f_), f"nombre de 4 chiffres sans espace fine : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule sans accolades {{,}} dans une formule : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.findall(r"\$[A-Za-z]\$", CORPS), "pas de lettre seule en formule")
for f_ in figs:
    ok(not re.search(r"(?<!\w)\d{1,3} \d{3}(?!\d)", f_["alt"]), f"alt de {f_['nom']} : espace ordinaire dans un nombre (insécable attendue)")
    ok(not re.search(r"[A-Za-z]\u00a0\d", f_["alt"]), f"alt de {f_['nom']} : espace insécable après un mot")

# FAQ : exemples justes, fixés, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 9, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Un euro vaut 100 centimes\. Donc (\d+) euros valent \1 × 100 = (\d+) centimes\.",
    rf"Les euros sont avant la virgule, les centimes après : (\d),0(\d){EUR} c’est \1 euros et \2 centimes, soit (\d)00 \+ \2 = (\d+) centimes\. Le 0 dit qu’il n’y a "
    r"pas de dizaine de centimes\.",
    rf"On compte d’abord les billets et les pièces en euros, puis les pièces en centimes : (\d+) \+ (\d+) = (\d+) euros et (\d+) \+ (\d+) = (\d+) centimes, soit "
    rf"\3,\6{EUR}\.",
    rf"On part du prix et on avance jusqu’à la somme donnée\. Pour un achat de (\d),(\d\d){EUR} payé avec un billet de (\d+){EUR} : (\d+) \+ (\d+) = (\d+), puis \6 \+ (\d+) = "
    rf"1{NBSP}000, donc on rend \5 \+ \7 = (\d+) centimes, soit (\d),(\d\d){EUR}\.",
    r"On prend toujours la plus grosse pièce qui ne dépasse pas ce qu’il reste à rendre\. Pour (\d+) centimes : une pièce de (\d+) centimes, puis une de (\d+) centimes, "
    r"car \2 \+ \3 = \1\.",
    rf"On les écrit en centimes : (\d),(\d\d){EUR} font (\d+) centimes et (\d),(\d\d){EUR} font (\d+) centimes\. Comme \3 < \6, le prix de \1,\2{EUR} est le plus petit\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["4", "400"], ["7", "6", "7", "706"], ["5", "1", "6", "20", "10", "30"], ["6", "70", "10", "670", "30", "700", "300", "330", "3", "30"],
                    ["70", "50", "20"], ["3", "09", "309", "3", "90", "390"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    g4 = [int(x) for x in lu[3].groups()]
    ok(100 * g4[0] + g4[1] == g4[3] and g4[2] == 10 and g4[3] + g4[4] == g4[5] and g4[5] % 100 == 0 and g4[5] + g4[6] == 1000 and g4[4] + g4[6] == g4[7]
       and 100 * g4[8] + g4[9] == g4[7], "FAQ 4 : prix, centaine, billet et monnaie cohérents")
    g6 = lu[5].groups()
    ok(int(g6[0]) * 100 + int(g6[1]) == int(g6[2]) and int(g6[3]) * 100 + int(g6[4]) == int(g6[5]) and g6[0] == g6[3] and g6[1] == g6[4][::-1],
       "FAQ 6 : prix et centimes cohérents, mêmes chiffres échangés")
    g2 = lu[1].groups()
    ok(int(g2[0]) == int(g2[2]) and 100 * int(g2[0]) + int(g2[1]) == int(g2[3]), "FAQ 2 : prix et centimes cohérents")
    g3 = lu[2].groups()
    ok(int(g3[3]) + int(g3[4]) == int(g3[5]) < 100, "FAQ 3 : moins d’un euro en centimes")
    ok(plus_grosse_d_abord(int(lu[4].group(1))) == [int(lu[4].group(2)), int(lu[4].group(3))], "FAQ 5 : la plus grosse pièce d’abord")
    for deja in ("4 \\times 100", "700 + 6", "670 + 30", "50 + 20 = 70", "309", "390"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")

# ======================================================================= 5. Contextes et calculs nouveaux
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("392_euros-centimes-et-prix-a-virgule",):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CE1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))

PROPRES = ["Maëlle", "Gaspard", "tirelire", "puzzle", "boulangerie", "boulangère", "croissant", "brioche", "comptoir"]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not re.search(r"\b" + re.escape(propre) + r"(?:s|x)?\b", autre, re.I), f"contexte déjà présent dans {chemin} : {propre}")


def plat(t_):
    t_ = t_.replace("\\times", "×").replace("\\,", "").replace("\u202f", "").replace(NBSP, "").replace(MOINS, "-").replace("$", "").replace("{,}", ",")
    return re.sub(r"\s+", "", t_)


def propre_au_calcul(a_, b_):
    """Calcul qui porte la marque de la page : un nombre d’au moins 11 qui n’est pas une dizaine entière (les calculs de dizaines et de centaines sont permis)."""
    return any(n_ >= 11 and n_ % 10 for n_ in (a_, b_))


CALCULS = set()
for source_ in (CORPS, faq):
    for chaine_ in re.findall(r"(?<![\d,])\d+(?:[+\-×]\d+)*(?:[<>=]\d+(?:[+\-×]\d+)*)+", plat(source_)):
        for m_ in re.finditer(r"(?=(?<![\d+\-×])(\d+)([+\-×<>])(\d+)(?![\d×]))", chaine_):
            a_, op_, b_ = int(m_.group(1)), m_.group(2), int(m_.group(3))
            if propre_au_calcul(a_, b_):
                CALCULS.add((a_, op_, b_))
ok(len(CALCULS) >= 10, f"calculs propres relevés : {len(CALCULS)} {sorted(CALCULS)}")
for chemin, autre in autres:
    pa = plat(autre).replace("x", "×").replace("*", "×")
    for a_, op_, b_ in sorted(CALCULS):
        formes = [f"{a_}{op_}{b_}"] + ([f"{b_}{op_}{a_}"] if op_ in "+×" else []) + ([f"{b_}{ {'<': '>', '>': '<'}[op_]}{a_}"] if op_ in "<>" else [])
        for fo in formes:
            ok(not re.search(r"(?<![\d,])" + re.escape(fo) + r"(?![\d,])", pa), f"calcul {fo} déjà fait dans {chemin}")
NOMBRES_PAGE = {TOTAL1, CR, BR, T2, R2}
for chemin, autre in autres:
    a_txt = autre.replace("{,}", ",")
    for n_ in sorted(NOMBRES_PAGE):
        ok(not re.search(r"(?<![\d,.])" + str(n_) + r"(?![\d,])", a_txt), f"nombre {n_} de la page déjà employé dans {chemin}")
        ok(not re.search(rf"(?<![\d,.]){n_ // 100},{n_ % 100:02d}(?!\d)", a_txt), f"prix {prix_txt(n_)} de la page déjà employé dans {chemin}")

# phrases du rappel (exemples de cours, sans donnée d'exercice)
ecrit(r"Un euro vaut **$100$ centimes** : les pièces de $50$, $20$, $20$ et $10$ centimes font $1$ euro, car $50 + 20 + 20 + 10 = 100$.", "rappel : un euro")
ecrit(rf"Dans un **prix à virgule**, les euros sont avant la virgule et les centimes après : $4{{,}}35${EUR} c’est $4$ euros et $35$ centimes, soit $400 + 35 = 435$ centimes.",
      "rappel : prix à virgule")
ecrit(r"Pour **comparer** ou **ajouter** des prix, on les écrit tous en centimes.", "rappel : en centimes")
ecrit(r"Pour **rendre la monnaie**, on avance du prix jusqu’à la somme donnée, en passant par une centaine : $460 + 40 = 500$.", "rappel : rendre la monnaie")
ecrit(r"Pour rendre **le moins de pièces possible**, on prend d’abord la plus grosse pièce qui ne dépasse pas la somme à rendre.", "rappel : le moins de pièces")
ok(460 % 100 and (460 + 40) % 100 == 0, "rappel : on passe par une centaine")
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
