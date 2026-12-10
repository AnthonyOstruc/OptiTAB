# -*- coding: utf-8 -*-
"""Vérification de la page « Nombres jusqu’à 1 000 : exercices corrigés de CE1 ».

    python -X utf8 -B contenu/exercices-corriges/nombres-jusqu-a-1000-ce1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
   Les nombres en lettres sont refaits par une fonction indépendante
   (orthographe rectifiée : des traits d'union partout, « cents » seulement
   en fin de nombre).
3. Les schémas sont relus dans le TikZ : chaque carton, chaque fagot (10
   bûchettes sous un élastique) et chaque bûchette seule sont comptés ; les
   tableaux des centaines, des dizaines et des unités ont le bon matériel et
   les bons chiffres dans la bonne colonne ; les droites graduées sont
   régulières, et les numéros A, B et C sont LUS SUR LE DESSIN de l'énoncé
   (position de la lettre sur la graduation), puis comparés aux réponses ;
   les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CE1 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, nombres jusqu'à 1 000).
5. Les contextes et les calculs de la page ne viennent pas des chapitres de
   numération de CE1 de la plateforme ni des pages liées.

N1000_TEXTE et N1000_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("N1000_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/nombres-jusqu-a-1000-ce1"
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


sys.path.insert(0, os.environ.get("N1000_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"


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


def rangs(n):
    return n // 100, n // 10 % 10, n % 10


# ======================================================================= Les nombres en lettres (fonction indépendante de figures.py)
MOTS = {0: "zéro", 1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix", 11: "onze", 12: "douze",
        13: "treize", 14: "quatorze", 15: "quinze", 16: "seize", 20: "vingt", 30: "trente", 40: "quarante", 50: "cinquante", 60: "soixante"}


def en_lettres(n):
    """Orthographe rectifiée de 1990 (celle des programmes) : traits d’union entre tous les mots."""
    assert 0 <= n <= 1000
    if n == 1000:
        return "mille"
    if n >= 100:
        c, r = divmod(n, 100)
        tete = "cent" if c == 1 else MOTS[c] + "-cent"
        if r == 0:
            return tete if c == 1 else tete + "s"
        return tete + "-" + en_lettres(r)
    if n in MOTS:
        return MOTS[n]
    if n < 20:
        return "dix-" + MOTS[n - 10]
    if n < 70:
        d, u = n // 10 * 10, n % 10
        return MOTS[d] + ("-et-un" if u == 1 else "-" + MOTS[u])
    if n < 80:
        return "soixante-et-onze" if n == 71 else "soixante-" + en_lettres(n - 60)
    if n == 80:
        return "quatre-vingts"
    return "quatre-vingt-" + en_lettres(n - 80)


TOUS_LES_NOMBRES = {en_lettres(n): n for n in range(1001)}
ok(en_lettres(746) == "sept-cent-quarante-six" and en_lettres(200) == "deux-cents" and en_lettres(280) == "deux-cent-quatre-vingts"
   and en_lettres(371) == "trois-cent-soixante-et-onze" and en_lettres(91) == "quatre-vingt-onze" and en_lettres(101) == "cent-un",
   "fonction des nombres en lettres (exemples connus)")
ok(all(FIG.lettres(n) == en_lettres(n) for n in range(1001)), "schémas : les nombres en lettres de figures.py")

# ======================================================================= Exercice 1 : les bûchettes de la classe
g = lire(r"Dans la classe de Jade, on range les bûchettes par cartons de \$100\$ et par fagots de \$10\$, attachés avec un élastique\. Jade compte \$(\d)\$ cartons, "
         r"\$(\d)\$ fagots et \$(\d)\$ bûchettes seules\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
C1, D1, U1 = (int(x) for x in g)
lire(r"1\. Combien y a-t-il de bûchettes \? Écris ce nombre en chiffres, puis en lettres\.", "Ex1 Q1")
lire(r"2\. Jade ouvre un carton et fait des fagots de \$10\$ avec ses bûchettes\. Combien y a-t-il maintenant de cartons et de fagots \?", "Ex1 Q2")
g = lire(r"3\. Dans la classe de Romane, on compte \$(\d)\$ cartons, \$(\d)\$ fagots et \$(\d)\$ bûchettes seules\. Quelle classe a le plus de bûchettes \?", "Ex1 Q3")
arret_si(g is None, "question 3 de l’exercice 1 illisible")
RC, RD, RU = (int(x) for x in g)
ok((FIG.EX1_CARTONS, FIG.EX1_FAGOTS, FIG.EX1_SEULES, tuple(FIG.EX1_ROMANE)) == (C1, D1, U1, (RC, RD, RU)), "schémas : données de l’exercice 1")
N = 100 * C1 + 10 * D1 + U1
R = 100 * RC + 10 * RD + RU
FIN = N % 100
TETE = en_lettres(N)[:-len(en_lettres(FIN)) - 1]
ok(2 <= C1 <= 9 and 2 <= D1 and 1 <= U1 and D1 != U1 and FIN >= 20 and TETE.endswith("-cent") and RC == C1 and (RD, RU) == (U1, D1) and R > N,
   "Ex1 : données cohérentes (plusieurs centaines, Romane a les mêmes objets, dizaines et unités échangées, et plus de bûchettes)")
for phrase, quoi in (
        (r"Un carton, c’est $1$ centaine ; un fagot, c’est $1$ dizaine ; une bûchette seule, c’est $1$ unité.", "Ex1 Q1 méthode"),
        (rf"${C1}$ centaines, ${D1}$ dizaines et ${U1}$ unités : ${100 * C1} + {10 * D1} + {U1} = {N}$.", "Ex1 Q1 étape 1"),
        (rf"On lit d’abord les centaines, {TETE}, puis ${FIN}$, {en_lettres(FIN)} : on relie tous les mots par des traits d’union.", "Ex1 Q1 étape 2"),
        (rf"Il y a ${N}$ bûchettes : {en_lettres(N)} bûchettes.", "Ex1 Q1 résultat"),
        (rf"Écrire « {TETE}s-{en_lettres(FIN)} ». Cent prend un s seulement quand il termine le nombre : ${100 * C1}$ s’écrit {en_lettres(100 * C1)}, "
         rf"mais ${N} = {100 * C1} + {FIN}$ s’écrit {en_lettres(N)}.", "Ex1 Q1 erreur"),
        (r"Un carton de $100$ bûchettes donne $10$ fagots de $10$ bûchettes : $10 \times 10 = 100$.", "Ex1 Q2 méthode"),
        (rf"Il reste ${C1} - 1 = {C1 - 1}$ cartons.", "Ex1 Q2 étape 1"),
        (rf"Les $10$ nouveaux fagots s’ajoutent aux ${D1}$ fagots : ${D1} + 10 = {D1 + 10}$.", "Ex1 Q2 étape 2"),
        (rf"Il y a maintenant ${C1 - 1}$ cartons et ${D1 + 10}$ fagots, et toujours ${100 * (C1 - 1)} + {10 * (D1 + 10)} + {U1} = {N}$ bûchettes.", "Ex1 Q2 résultat"),
        (rf"Compter un seul fagot pour le carton ouvert, et répondre « ${D1 + 1}$ fagots ». Le carton contient $100$ bûchettes, donc $10$ fagots : ${D1} + 10 = {D1 + 10}$.",
         "Ex1 Q2 erreur"),
        (r"On compare les deux nombres de bûchettes : d’abord les centaines, puis les dizaines si les centaines sont égales.", "Ex1 Q3 méthode"),
        (rf"${RC}$ centaines, ${RD}$ dizaines et ${RU}$ unités : ${100 * RC} + {10 * RD} + {RU} = {R}$.", "Ex1 Q3 étape 1"),
        (rf"Les centaines sont égales, ${C1} = {RC}$ ; aux dizaines, ${D1} < {RD}$, donc ${N} < {R}$.", "Ex1 Q3 étape 2"),
        (rf"La classe de Romane a le plus de bûchettes : ${R} > {N}$.", "Ex1 Q3 résultat"),
        (rf"Compter les objets et répondre « autant ». Les deux classes ont ${C1} + {D1} + {U1} = {C1 + D1 + U1}$ objets, mais un fagot vaut $10$ bûchettes et une "
         rf"bûchette seule vaut $1$ : ${10 * RD} > {10 * D1}$, donc ${R} > {N}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)
ok(C1 + D1 + U1 == RC + RD + RU, "Ex1 Q3 : les deux classes ont autant d’objets (le piège de l’erreur fréquente)")

# ======================================================================= Exercice 2 : la tombola de la kermesse
g = lire(r"À la kermesse de l’école, les billets de la tombola sont numérotés\. Sur l’affiche, une droite graduée va de \$(\d+)\$ à \$(\d+)\$ ; trois numéros gagnants "
         r"y sont marqués par les lettres A, B et C\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
D0, DF = int(g[0]), int(g[1])
lire(r"1\. Quels sont les numéros gagnants A, B et C \?", "Ex2 Q1")
g = lire(r"2\. Agathe a le billet \$(\d+)\$\. Entre quelles graduations de l’affiche se trouve-t-il \? Combien faut-il ajouter à \$(\d+)\$ pour arriver au numéro B \?",
         "Ex2 Q2")
arret_si(g is None, "question 2 de l’exercice 2 illisible")
G = int(g[0])
ok(int(g[1]) == G, "Ex2 Q2 : le même billet dans les deux phrases")
g = lire(r"3\. Les billets de la famille d’Agathe portent les numéros \$(\d+)\$, \$(\d+)\$, \$(\d+)\$ et \$(\d+)\$\. Range-les du plus petit au plus grand\.", "Ex2 Q3")
arret_si(g is None, "question 3 de l’exercice 2 illisible")
BILLETS = [int(x) for x in g]
ok((FIG.EX2_DEBUT, FIG.EX2_FIN, FIG.EX2_AGATHE, list(FIG.EX2_BILLETS)) == (D0, DF, G, BILLETS), "schémas : données de l’exercice 2")
ok(BILLETS[0] == G, "Ex2 Q3 : le billet d’Agathe est parmi ceux de sa famille")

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
        dy = -0.2 if mir else 0.2
        lab = [t_ for o, x, yy, t_ in noeuds(code_) if proche(x, (x1 + x2) / 2) and proche(yy, y + dy)]
        res.append((c_, x1, x2, y, bool(mir), lab[0] if len(lab) == 1 else None))
    return res


def arcs(code_):
    """Flèches en arc : (couleur, x départ, y départ, x arrivée, y arrivée, hauteur des points de contrôle)."""
    return [(c_, float(xa), float(ya), float(xb), float(yb), float(yc)) for c_, xa, ya, _, yc, _, _, xb, yb in
            re.findall(r"\\draw\[([^,\]]+), line width=1\.0pt, " + FL + r"\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";", code_)]


def chiffres_de(x):
    return re.findall(r"\d+", x.replace(r"\,", ""))


def sans_reponse(code_, reponses, quoi):
    lus = [n for t_ in textes(code_) for n in chiffres_de(t_)]
    for rep in reponses:
        ok(str(rep) not in lus, f"{quoi} : le schéma donne la réponse {rep}")


def couleur(o):
    m_ = re.search(r"text=([^,\]]+)", o)
    return m_.group(1) if m_ else None


GROS = "fontsize{17}"
ORANGE, BLEU, VERT = "otOrange!90!black", "otNavy", "otGreenDark"
ok((FIG.ORANGE, FIG.BLEU, FIG.VERT) == (ORANGE, BLEU, VERT), "code couleur du CE1 : centaines orange, dizaines bleu, unités vert")


# --- le matériel
def cartons(code_):
    """Cartons pleins : (x1, y1, x2, y2), chacun avec « 100 » écrit dedans, une seule fois."""
    res = sorted(rects(r"\\filldraw\[fill=otOrange!25, draw=otOrange!80!black, line width=0\.8pt, rounded corners=1pt\]", code_), key=lambda z: (-z[1], z[0]))
    cent = [(x, y) for o, x, y, t_ in noeuds(code_) if t_ == "100" and couleur(o) == ORANGE]
    for b_ in res:
        ok(sum(1 for x, y in cent if b_[0] < x < b_[2] and b_[1] < y < b_[3]) == 1, "carton : « 100 » écrit une fois dedans")
    ok(len(cent) == len(res), "cartons : chaque « 100 » est dans un carton")
    return res


def cartons_ouverts(code_):
    return rects(r"\\draw\[draw=otOrange!80!black, line width=0\.8pt, dash pattern=on 2pt off 1\.5pt, rounded corners=1pt\]", code_)


def fagots(code_, quoi):
    """Fagots : (x1, y1, x2, y2) de chaque fagot ; chaque élastique tient exactement 10 bûchettes bleues, côte à côte sans se chevaucher."""
    btns = sorted(rects(r"\\filldraw\[fill=otNavy!30, draw=otNavy, line width=0\.4pt\]", code_), key=lambda z: z[0])
    elas = sorted(rects(r"\\fill\[otRed!80!black\]", code_), key=lambda z: (-z[1], z[0]))
    res, pris = [], 0
    for e_ in elas:
        dedans = [b_ for b_ in btns if b_[0] >= e_[0] - 1e-6 and b_[2] <= e_[2] + 1e-6 and b_[1] < e_[1] and e_[3] < b_[3]]
        pris += len(dedans)
        ok(len(dedans) == 10, f"{quoi} : un élastique tient {len(dedans)} bûchettes au lieu de 10")
        if dedans:
            hb = dedans[0][3] - dedans[0][1]
            ok(all(dedans[k + 1][0] - dedans[k][2] >= 0.005 for k in range(len(dedans) - 1)) and len({(round(b_[1], 3), round(b_[3], 3)) for b_ in dedans}) == 1
               and e_[0] < dedans[0][0] and dedans[-1][2] < e_[2] and 0.04 <= e_[3] - e_[1] <= 0.1
               and dedans[0][1] + 0.3 * hb < (e_[1] + e_[3]) / 2 < dedans[0][1] + 0.7 * hb and e_[0] > dedans[0][0] - 0.05 and e_[2] < dedans[-1][2] + 0.05,
               f"{quoi} : fagot serré, bûchettes de même taille, élastique fin autour du milieu")
            res.append((dedans[0][0], dedans[0][1], dedans[-1][2], dedans[0][3]))
    ok(pris == len(btns), f"{quoi} : chaque bûchette bleue est dans un fagot")
    for k in range(len(elas) - 1):
        a_, b_ = elas[k], elas[k + 1]
        if proche(a_[1], b_[1]):
            ok(b_[0] - a_[2] >= 0.08, f"{quoi} : les élastiques de deux fagots voisins ne se touchent pas")
    return sorted(res, key=lambda z: (-z[1], z[0]))


def seules(code_, quoi):
    res = sorted(rects(r"\\filldraw\[fill=otGreen!45, draw=otGreenDark, line width=0\.5pt\]", code_), key=lambda z: z[0])
    ok(all(res[k + 1][0] - res[k][2] >= 0.1 for k in range(len(res) - 1)) and len({(round(b_[1], 3), round(b_[3], 3)) for b_ in res}) <= 1,
       f"{quoi} : bûchettes seules séparées, toutes debout à la même hauteur")
    return res


def dans_x(b_, xa, xb):
    return xa < b_[0] and b_[2] < xb


def colonnes(code_):
    """En-têtes du tableau : [(nom, couleur du texte, x1, x2, y1, y2)] de gauche à droite."""
    res = []
    for fond, x1, y1, x2, y2 in rects(r"\\filldraw\[fill=(otOrange!20|otNavy!12|otGreen!20), draw=otInk!70, line width=0\.8pt\]", code_):
        lab = [(t_, couleur(o)) for o, x, y, t_ in noeuds(code_) if x1 < x < x2 and y1 < y < y2]
        res.append((lab[0][0] if len(lab) == 1 else None, lab[0][1] if len(lab) == 1 else None, x1, x2, y1, y2, fond))
    return sorted(res, key=lambda z: z[2])


ENTETES = [("centaines", ORANGE, "otOrange!20"), ("dizaines", BLEU, "otNavy!12"), ("unités", VERT, "otGreen!20")]


def verifie_entetes(code_, quoi):
    col = colonnes(code_)
    ok([(c_[0], c_[1], c_[6]) for c_ in col] == ENTETES, f"{quoi} : colonnes centaines, dizaines, unités, de gauche à droite, à leurs couleurs")
    ok(all(proche(col[k][3], col[k + 1][2]) for k in range(len(col) - 1)) and len({round(c_[3] - c_[2], 3) for c_ in col}) == 1, f"{quoi} : colonnes accolées, de même largeur")
    return col


def chiffres_gros(code_):
    return [(x, y, t_, couleur(o)) for o, x, y, t_ in noeuds(code_) if GROS in o]


# --- Exercice 1, énoncé : le matériel de la classe de Jade
code = fig[N_[0]]
ct, fg, bs = cartons(code), fagots(code, "énoncé Ex1"), seules(code, "énoncé Ex1")
ok((len(ct), len(fg), len(bs), len(cartons_ouverts(code))) == (C1, D1, U1, 0), f"énoncé Ex1 : {C1} cartons, {D1} fagots et {U1} bûchettes seules dessinés")
ok(len({(round(b_[1], 3), round(b_[3], 3)) for b_ in ct}) == 1 and all(ct[k + 1][0] - ct[k][2] >= 0.15 for k in range(len(ct) - 1)), "énoncé Ex1 : cartons alignés, séparés")
if ct and fg and bs:
    ok(min(b_[1] for b_ in ct) - 0.5 > max(b_[3] for b_ in fg + bs) and max(b_[2] for b_ in fg) + 0.4 < min(b_[0] for b_ in bs),
       "énoncé Ex1 : les cartons au-dessus, puis les fagots et les bûchettes seules, séparés")
    for txt_, coul_, groupe in (("cartons de $100$ bûchettes", ORANGE, ct), ("fagots de $10$", BLEU, fg), ("bûchettes seules", VERT, bs)):
        lab = [(o, x, y) for o, x, y, t_ in noeuds(code) if t_ == txt_]
        ok(len(lab) == 1 and couleur(lab[0][0]) == coul_ and "anchor=north" in lab[0][0] and min(b_[0] for b_ in groupe) < lab[0][1] < max(b_[2] for b_ in groupe)
           and lab[0][2] < min(b_[1] for b_ in groupe), f"énoncé Ex1 : « {txt_} » sous son groupe, à sa couleur")
memes_textes(code, ["100"] * C1 + ["cartons de $100$ bûchettes", "fagots de $10$", "bûchettes seules"], "énoncé Ex1")
sans_reponse(code, (N, R), "énoncé Ex1")

# --- Ex1 Q1 : le tableau, avec le matériel et les chiffres
code = fig[N_[1]]
col = verifie_entetes(code, "Ex1 Q1")
if len(col) == 3:
    ct, fg, bs = cartons(code), fagots(code, "Ex1 Q1"), seules(code, "Ex1 Q1")
    ok([sum(1 for b_ in grp if dans_x(b_, c_[2], c_[3])) for grp, c_ in zip((ct, fg, bs), col)] == [C1, D1, U1] and (len(ct), len(fg), len(bs)) == (C1, D1, U1),
       f"Ex1 Q1 : {C1} cartons chez les centaines, {D1} fagots chez les dizaines, {U1} bûchettes chez les unités")
    gros = chiffres_gros(code)
    ok(sorted((t_, cl) for x, y, t_, cl in gros) == sorted(zip(str(N), (ORANGE, BLEU, VERT))) and all(
        any(proche(x, (c_[2] + c_[3]) / 2) for c_ in col if c_[1] == cl) for x, y, t_, cl in gros), "Ex1 Q1 : chaque chiffre au milieu de sa colonne, à sa couleur")
    ok(all(y < min(b_[1] for b_ in ct + fg + bs) for x, y, t_, cl in gros), "Ex1 Q1 : les chiffres sous le matériel")
mots = [t_ for t_ in textes(code) if "textcolor" in t_]
ok(len(mots) == 1 and re.sub(r"\\textcolor\{[^{}]*\}\{([^{}]*)\}", r"\1", mots[0]) == en_lettres(N), "Ex1 Q1 : le nombre en lettres du schéma")
if mots:
    morceaux = re.findall(r"\\textcolor\{([^{}]*)\}\{([^{}]*)\}", mots[0])
    ok(morceaux == [(ORANGE, TETE), (BLEU, en_lettres(10 * D1)), (VERT, en_lettres(U1))] and FIN == 10 * D1 + U1 and en_lettres(FIN) == f"{en_lettres(10 * D1)}-{en_lettres(U1)}",
       f"Ex1 Q1 : en lettres, les centaines en orange, les dizaines en bleu, les unités en vert {morceaux}")
memes_textes(code, ["centaines", "dizaines", "unités"] + ["100"] * C1 + list(str(N)) + [rf"${100 * C1} + {10 * D1} + {U1} = {N}$"] + mots, "Ex1 Q1")

# --- Ex1 Q2 : le carton ouvert devient 10 fagots
code = fig[N_[2]]
ct, ouv, fg, bs = cartons(code), cartons_ouverts(code), fagots(code, "Ex1 Q2"), seules(code, "Ex1 Q2")
ok((len(ct), len(ouv), len(fg), len(bs)) == (C1 - 1, 1, D1 + 10, U1), f"Ex1 Q2 : {C1 - 1} cartons, 1 carton ouvert (vide), {D1 + 10} fagots, {U1} bûchettes seules")
if len(ouv) == 1 and len(fg) == D1 + 10:
    o_ = ouv[0]
    fg = sorted(fg, key=lambda z: z[0])
    ok(len({round(b_[1], 3) for b_ in fg}) == 1, "Ex1 Q2 : les fagots sur une ligne")
    acc = accolades(code)
    haut = [a_ for a_ in acc if not a_[4]]
    bas = [a_ for a_ in acc if a_[4]]
    ok(len(haut) == 1 and haut[0][5] == "le carton ouvert : $10$ fagots" and haut[0][0] == BLEU and haut[0][3] > fg[0][3]
       and [b_ for b_ in fg if haut[0][1] - 0.01 <= b_[0] and b_[2] <= haut[0][2] + 0.01] == fg[D1:], "Ex1 Q2 : accolade sur les 10 nouveaux fagots, et eux seuls")
    ok(len(bas) == 1 and bas[0][5] == f"${D1}$ fagots" and [b_ for b_ in fg if bas[0][1] - 0.01 <= b_[0] and b_[2] <= bas[0][2] + 0.01] == fg[:D1] and bas[0][3] < fg[0][1],
       f"Ex1 Q2 : accolade sous les {D1} fagots d’avant")
    fl = segments(r"\\draw\[otOrange!90!black, line width=1\.0pt, " + FL + r"\]", code)
    ok(len(fl) == 1 and proche(fl[0][0], fl[0][2]) and o_[0] < fl[0][0] < o_[2] and fl[0][1] < o_[1] and haut and fl[0][3] > haut[0][3] + 0.5
       and haut[0][1] < fl[0][0] < haut[0][2], "Ex1 Q2 : une flèche descend du carton ouvert vers les 10 nouveaux fagots")
    ok(ct and all(proche(b_[1], o_[1]) for b_ in ct) and o_[0] > max(b_[2] for b_ in ct), "Ex1 Q2 : le carton ouvert au bout de la rangée des cartons")
memes_textes(code, ["100"] * (C1 - 1) + ["le carton ouvert : $10$ fagots", f"${D1}$ fagots", rf"${C1} - 1 = {C1 - 1}$ cartons et ${D1} + 10 = {D1 + 10}$ fagots",
                    rf"${100 * (C1 - 1)} + {10 * (D1 + 10)} + {U1} = {N}$ bûchettes, comme avant"], "Ex1 Q2")

# --- Ex1 Q3 : le tableau de Jade et de Romane
code = fig[N_[3]]
col = verifie_entetes(code, "Ex1 Q3")
gros = chiffres_gros(code)
noms = {t_: y for o, x, y, t_ in noeuds(code) if t_ in ("Jade", "Romane")}
ok(set(noms) == {"Jade", "Romane"} and noms["Jade"] > noms["Romane"], "Ex1 Q3 : la ligne de Jade, puis celle de Romane")
if len(col) == 3 and len(noms) == 2:
    for nom, n in (("Jade", N), ("Romane", R)):
        ligne = sorted([(x, t_, cl) for x, y, t_, cl in gros if proche(y, noms[nom])])
        ok([(t_, cl) for _, t_, cl in ligne] == list(zip(str(n), (ORANGE, BLEU, VERT))) and all(proche(x, (c_[2] + c_[3]) / 2) for (x, _, _), c_ in zip(ligne, col)),
           f"Ex1 Q3 : les chiffres de {nom} ({n}) dans leurs colonnes")
    cadre = rects(r"\\draw\[otGreenDark, line width=1\.6pt, rounded corners=4pt\]", code)
    dz = col[1]
    ok(len(cadre) == 1 and dz[2] < cadre[0][0] and cadre[0][2] < dz[3] and cadre[0][1] < noms["Romane"] - 0.35 and cadre[0][3] > noms["Jade"] + 0.35,
       "Ex1 Q3 : le cadre vert entoure les deux chiffres des dizaines, dans leur colonne")
    for txt_, c_ in ((rf"${C1} = {RC}$", col[0]), (rf"${D1} < {RD}$", col[1])):
        lab = [y for o, x, y, t_ in noeuds(code) if t_ == txt_ and proche(x, (c_[2] + c_[3]) / 2)]
        ok(len(lab) == 1 and lab[0] < noms["Romane"] - 0.5, f"Ex1 Q3 : « {txt_} » sous sa colonne")
memes_textes(code, ["centaines", "dizaines", "unités", "Jade", "Romane"] + list(str(N)) + list(str(R)) + [rf"${C1} = {RC}$", rf"${D1} < {RD}$", rf"${N} < {R}$"], "Ex1 Q3")


# --- les droites graduées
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


def reguliere(xs, quoi):
    ok(len(xs) >= 3 and all(abs((xs[k + 1] - xs[k]) / (xs[1] - xs[0]) - 1) < 0.003 for k in range(len(xs) - 1)), f"{quoi} : graduations régulières")


def sous(code_, x_, y_, quoi_txt=None):
    """Textes écrits sous la graduation d'abscisse x_ (droite à la hauteur y_)."""
    return [t_ for o, x, y, t_ in noeuds(code_) if proche(x, x_) and y < y_ - 0.15 and "anchor=north" in o and (quoi_txt is None or t_ == quoi_txt)]


def lettres_sur(code_, d_):
    """Lettres posées sur une droite : {lettre: index de la graduation visée par sa flèche}."""
    res = {}
    fl = segments(r"\\draw\[otNavy, line width=0\.9pt, " + FL + r"\]", code_)
    for o, x, y, t_ in noeuds(code_):
        if t_ in ("A", "B", "C") and "anchor=south" in o:
            f_ = [s_ for s_ in fl if proche(s_[0], x) and proche(s_[2], x) and y - 0.06 < s_[1] <= y and s_[3] < s_[1]]
            ok(len(f_) == 1, f"lettre {t_} : une flèche part de la lettre vers la droite")
            if len(f_) == 1:
                ok(d_[0] + 0.12 < f_[0][3] <= d_[0] + 0.3, f"lettre {t_} : la flèche s’arrête juste au-dessus de la graduation, sans la toucher")
                idx = [k for k, xg in enumerate(d_[3]) if proche(xg, x)]
                ok(len(idx) == 1, f"lettre {t_} : exactement au-dessus d’une graduation")
                if len(idx) == 1:
                    res[t_] = idx[0]
    return res


# --- Exercice 2, énoncé : l'affiche ; les numéros A, B et C sont lus sur le dessin
code = fig[N_[4]]
dr = droites(code)
ok(len(dr) == 1, "énoncé Ex2 : une droite graduée")
LETTRES = {}
if len(dr) == 1:
    d_ = dr[0]
    reguliere(d_[3], "énoncé Ex2")
    NI = len(d_[3]) - 1
    ok(d_[4] == [d_[3][0], d_[3][-1]] and d_[1] < d_[3][0] and d_[3][-1] < d_[2], "énoncé Ex2 : grandes graduations aux deux bouts, trait qui dépasse")
    ok(sous(code, d_[3][0], d_[0]) == [f"${D0}$"] and sous(code, d_[3][-1], d_[0]) == [f"${DF}$"], f"énoncé Ex2 : {D0} et {DF} écrits sous les bouts de la droite")
    ok((DF - D0) % NI == 0, "énoncé Ex2 : chaque graduation vaut un nombre entier")
    PAS = (DF - D0) // NI
    idx = lettres_sur(code, d_)
    ok(sorted(idx) == ["A", "B", "C"] and idx["A"] < idx["B"] < idx["C"], "énoncé Ex2 : A, B et C de gauche à droite")
    LETTRES = {k_: D0 + PAS * v for k_, v in idx.items()}
    ok(LETTRES == FIG.EX2_LETTRES, f"énoncé Ex2 : numéros lus sur le dessin {LETTRES}")
    poster = rects(r"\\filldraw\[fill=otSky, draw=otNavy!50, line width=0\.8pt, rounded corners=4pt\]", code)
    ok(len(poster) == 1 and poster[0][0] < d_[1] and d_[2] < poster[0][2] and poster[0][1] < d_[0] - 0.5, "énoncé Ex2 : la droite est sur l’affiche")
    titre = [(x, y) for o, x, y, t_ in noeuds(code) if t_ == "Tombola de la kermesse : numéros gagnants"]
    ok(len(titre) == 1 and poster and poster[0][1] < titre[0][1] < poster[0][3] and all(y + 0.35 < titre[0][1] - 0.35 for o, x, y, t_ in noeuds(code) if t_ in "ABC"),
       "énoncé Ex2 : le titre en haut de l’affiche, au-dessus des lettres")
    bil = sorted(rects(r"\\filldraw\[fill=white, draw=otMuted, line width=0\.8pt, rounded corners=2pt\]", code), key=lambda z: z[0])
    lus = [[t_ for o, x, y, t_ in noeuds(code) if b_[0] + 0.3 < x < b_[2] and b_[1] < y < b_[3]] for b_ in bil]
    ok(lus == [[f"${n}$"] for n in BILLETS], f"énoncé Ex2 : les billets {BILLETS}, dans l’ordre de l’énoncé")
    ok(poster and all(b_[3] < poster[0][1] - 0.2 for b_ in bil) and all(bil[k + 1][0] - bil[k][2] >= 0.3 for k in range(len(bil) - 1)), "énoncé Ex2 : billets sous l’affiche, séparés")
    perf = segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 1\.5pt off 1\.5pt\]", code)
    ok(len(perf) == len(bil) and all(any(b_[0] < s_[0] < b_[0] + 0.5 and b_[1] < min(s_[1], s_[3]) and max(s_[1], s_[3]) < b_[3] for s_ in perf) for b_ in bil),
       "énoncé Ex2 : la souche pointillée de chaque billet")
memes_textes(code, ["Tombola de la kermesse : numéros gagnants", f"${D0}$", f"${DF}$", "A", "B", "C"] + [f"${n}$" for n in BILLETS] + ["les billets de la famille d’Agathe"],
             "énoncé Ex2")
arret_si(len(LETTRES) != 3, "numéros A, B et C illisibles sur le dessin")
A, B, C = LETTRES["A"], LETTRES["B"], LETTRES["C"]
sans_reponse(code, (A, B, C, B - G), "énoncé Ex2")
ok("<" not in " ".join(textes(code)), "énoncé Ex2 : les billets ne sont pas rangés")

KA, KB, KC = (A - D0) // PAS, (B - D0) // PAS, (DF - C) // PAS
LO, HI = G // 10 * 10, G // 10 * 10 + 10
TRI = sorted(BILLETS)
cs = [rangs(n)[0] for n in TRI]
OC = cs[1]
ok(PAS == 10 and NI == 10 and 1 < KA < KB and KC >= 2 and A < B < C and D0 + KA != A and HI == B and G % 10 and G + G % 10 > B and B - G != G % 10,
   "Ex2 : données cohérentes (graduation de 10, le billet d’Agathe juste avant B)")
ok(len(set(BILLETS)) == 4 and cs[0] < OC and cs[1:] == [OC] * 3 and len({rangs(n)[1] for n in TRI[1:]}) == 3, "Ex2 Q3 : un billet de moins de centaines, trois avec les mêmes centaines et des dizaines différentes")
PIEGE = [(x, y) for x in TRI[1:] for y in TRI[1:] if x < y and x % 10 > y % 10 and rangs(x)[1] + 1 == rangs(y)[1]]
ok(len(PIEGE) == 1, "Ex2 Q3 : une paire où les unités trompent (le piège de l’erreur fréquente)")
X3, Y3 = PIEGE[0] if PIEGE else (TRI[2], TRI[3])
dzs = [rangs(n)[1] for n in TRI[1:]]


def dizaines(n_, d):
    return f"${d}$ dizaine" + ("s" if d > 1 else "")


phrase_dz = rf"${TRI[1]}$ a {dizaines(TRI[1], dzs[0])}, ${TRI[2]}$ a {dizaines(TRI[2], dzs[1])} et ${TRI[3]}$ en a ${dzs[2]}$ : ${TRI[1]} < {TRI[2]} < {TRI[3]}$."
for phrase, quoi in (
        (rf"De ${D0}$ à ${DF}$, il y a ${DF - D0}$, partagé en ${NI}$ intervalles : ${NI} \times {PAS} = {DF - D0}$, donc on avance de ${PAS}$ à chaque graduation.",
         "Ex2 Q1 méthode"),
        (rf"A : {', '.join(f'${D0 + PAS * k}$' for k in range(1, KA + 1))}. B : {', '.join(f'${D0 + PAS * k}$' for k in range(KA + 1, KB + 1))}.", "Ex2 Q1 étape 1"),
        (rf"C est ${KC}$ graduations avant ${DF}$ : ${DF} - {' - '.join([str(PAS)] * KC)} = {C}$.", "Ex2 Q1 étape 2"),
        (rf"Les numéros gagnants sont ${A}$ pour A, ${B}$ pour B et ${C}$ pour C.", "Ex2 Q1 résultat"),
        (rf"Compter $1$ par graduation et lire « ${D0 + KA}$ » pour A. Chaque graduation ajoute ${PAS}$ : ${D0} + {' + '.join([str(PAS)] * KA)} = {A}$.", "Ex2 Q1 erreur"),
        (rf"${G}$, c’est ${rangs(G)[0]}$ centaines, ${rangs(G)[1]}$ dizaines et ${rangs(G)[2]}$ unités : il vient après ${LO}$ et avant ${HI}$.", "Ex2 Q2 méthode"),
        (rf"${LO} < {G} < {HI}$ : le billet est entre les graduations ${LO}$ et ${HI}$.", "Ex2 Q2 étape 1"),
        (rf"On compte {', '.join(f'${v}$' for v in range(G + 1, B + 1))} : on avance de ${B - G}$, et ${G} + {B - G} = {B}$.", "Ex2 Q2 étape 2"),
        (rf"Le billet ${G}$ est entre les graduations ${LO}$ et ${HI}$ ; il faut ajouter ${B - G}$ pour arriver au numéro B, ${B}$.", "Ex2 Q2 résultat"),
        (rf"Prendre le chiffre des unités et répondre « ${G % 10}$ ». On dépasse B : ${G} + {G % 10} = {G + G % 10}$, alors que ${G} + {B - G} = {B}$.", "Ex2 Q2 erreur"),
        (r"On compare d’abord les centaines ; quand elles sont égales, on compare les dizaines.", "Ex2 Q3 méthode"),
        (rf"${TRI[0]}$ a ${cs[0]}$ centaines, les trois autres billets en ont ${OC}$ : ${TRI[0]}$ est le plus petit.", "Ex2 Q3 étape 1"),
        (phrase_dz, "Ex2 Q3 étape 2"),
        (rf"Du plus petit au plus grand : ${' < '.join(str(n) for n in TRI)}$.", "Ex2 Q3 résultat"),
        (rf"Comparer d’abord les unités et ranger « ${Y3}$ » avant ${X3}$. Les deux billets ont ${OC}$ centaines ; aux dizaines, ${10 * rangs(X3)[1]} < {10 * rangs(Y3)[1]}$, "
         rf"donc ${X3} < {Y3}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# --- Ex2 Q1 : toutes les graduations écrites
code = fig[N_[5]]
dr = droites(code)
ok(len(dr) == 1, "Ex2 Q1 : une droite")
if len(dr) == 1:
    d_ = dr[0]
    reguliere(d_[3], "Ex2 Q1")
    ok(len(d_[3]) == NI + 1 and d_[4] == [d_[3][0], d_[3][-1]], "Ex2 Q1 : la même droite que l’affiche")
    for k, xg in enumerate(d_[3]):
        v = D0 + PAS * k
        lab = [(o, t_) for o, x, y, t_ in noeuds(code) if proche(x, xg) and y < d_[0] - 0.15 and "anchor=north" in o]
        trouve = v in (A, B, C)
        ok(len(lab) == 1 and lab[0][1] == f"${v}$" and (couleur(lab[0][0]) == BLEU and "bfseries" in lab[0][0]) == trouve, f"Ex2 Q1 : {v} sous sa graduation"
           + (", en gras" if trouve else ""))
    ok(lettres_sur(code, d_) == {"A": KA, "B": KB, "C": NI - KC}, "Ex2 Q1 : A, B et C aux mêmes graduations que sur l’affiche")
    ecr = [y for o, x, y, t_ in noeuds(code) if t_.startswith(("A : ", "C : "))]
    ok(len(ecr) == 2 and all(y < d_[0] - 0.7 for y in ecr), "Ex2 Q1 : les calculs sous la droite")
memes_textes(code, [f"${D0 + PAS * k}$" for k in range(NI + 1)] + ["A", "B", "C", rf"A : ${D0} + {' + '.join([str(PAS)] * KA)} = {A}$",
                                                                    rf"C : ${DF} - {' - '.join([str(PAS)] * KC)} = {C}$"], "Ex2 Q1")

# --- Ex2 Q2 : la dizaine de 850 à 860, agrandie
code = fig[N_[6]]
dr = droites(code)
ok(len(dr) == 2, "Ex2 Q2 : la droite de l’affiche et la droite agrandie")
if len(dr) == 2:
    haut, bas = dr
    reguliere(haut[3], "Ex2 Q2 (affiche)")
    reguliere(bas[3], "Ex2 Q2 (agrandie)")
    ok(len(haut[3]) == NI + 1 and len(bas[3]) == HI - LO + 1, f"Ex2 Q2 : graduations de {PAS} en {PAS} en haut, de 1 en 1 de {LO} à {HI} en bas")
    XH = lambda v: haut[3][(v - D0) // PAS]  # noqa: E731
    XB = lambda v: bas[3][v - LO]  # noqa: E731
    for v in (D0, LO, HI, DF):
        ok(sous(code, XH(v), haut[0]) == [f"${v}$"], f"Ex2 Q2 : {v} sous sa graduation (affiche)")
    for v in range(LO, HI + 1):
        att = [f"${v}$"] + (["Agathe"] if v == G else []) + (["B"] if v == B else []) if v in (LO, G, HI) else []
        ok(sorted(sous(code, XB(v), bas[0])) == sorted(att), f"Ex2 Q2 : sous la graduation {v} de la droite agrandie : {att}")
    bandes = segments(r"\\draw\[otNavy!35, line width=3pt\]", code)
    ok(len(bandes) == 2 and any(proche(s_[0], XH(LO)) and proche(s_[2], XH(HI)) and proche(s_[1], haut[0]) for s_ in bandes)
       and any(proche(s_[0], XB(LO)) and proche(s_[2], XB(HI)) and proche(s_[1], bas[0]) for s_ in bandes), f"Ex2 Q2 : la dizaine de {LO} à {HI} surlignée sur les deux droites")
    ok(code.index(r"\draw[otNavy!35") < code.index(r"\draw[otInk, line width=0.9pt, -{Stealth"), "Ex2 Q2 : le surlignage sous les traits")
    gd = segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code)
    ok(len(gd) == 2 and sorted((round(s_[0], 3), round(s_[2], 3)) for s_ in gd) == sorted([(round(XH(LO), 3), round(XB(LO), 3)), (round(XH(HI), 3), round(XB(HI), 3))])
       and all(haut[0] - 0.5 >= s_[1] > s_[3] >= bas[0] + 0.9 for s_ in gd), "Ex2 Q2 : les pointillés relient la dizaine à la droite agrandie")
    pt = re.findall(r"\\fill\[otGreenDark\] " + P2 + r" circle \(0\.08\);", code)
    ok(len(pt) == 1 and proche(float(pt[0][0]), XB(G)) and proche(float(pt[0][1]), bas[0]), f"Ex2 Q2 : le point vert de {G} sur sa graduation")
    ar = sorted(arcs(code), key=lambda z: z[1])
    ok(len(ar) == B - G, f"Ex2 Q2 : {B - G} sauts de 1")
    for k, (c_, xa, y1, xb, y2, yc) in enumerate(ar):
        ok(c_ == VERT and proche(xa, XB(G + k)) and 0 < XB(G + k + 1) - xb <= 0.04 and proche(y1, y2) and y1 > bas[0], f"Ex2 Q2 : saut {k + 1} d’une graduation à la suivante")
        sommet = y1 + 0.75 * (yc - y1)
        lab = [(y, t_) for o, x, y, t_ in noeuds(code) if proche(x, (xa + xb) / 2) and y > y1]
        ok([t_ for _, t_ in lab] == ["$+1$"] and all(y >= sommet + 0.05 for y, _ in lab), "Ex2 Q2 : « +1 » au-dessus de son saut, sans le toucher")
        ok(all(not (min(s_[0], s_[2]) < (xa + xb) / 2 < max(s_[0], s_[2])) or
               s_[1] + (s_[3] - s_[1]) * ((xa + xb) / 2 - s_[0]) / (s_[2] - s_[0]) > sommet + 0.45 for s_ in gd), "Ex2 Q2 : les pointillés passent au-dessus des « +1 »")
memes_textes(code, [f"${v}$" for v in (D0, LO, HI, DF)] + [f"${v}$" for v in (LO, G, HI)] + ["Agathe", "B"] + ["$+1$"] * (B - G)
             + [rf"${LO} < {G} < {HI}$ et ${G} + {B - G} = {B}$"], "Ex2 Q2")

# --- Ex2 Q3 : les billets rangés
code = fig[N_[7]]
bil = sorted(rects(r"\\filldraw\[fill=white, draw=otMuted, line width=0\.8pt, rounded corners=2pt\]", code), key=lambda z: z[0])
lus = []
for b_ in bil:
    t_ = [t_ for o, x, y, t_ in noeuds(code) if b_[0] + 0.3 < x < b_[2] and b_[1] < y < b_[3]]
    m_ = re.findall(r"\\textcolor\{([^{}]*)\}\{(\d)\}", t_[0]) if len(t_) == 1 else []
    ok([c_ for c_, _ in m_] == [ORANGE, BLEU, VERT], "Ex2 Q3 : chiffres des billets à la couleur de leur rang")
    lus.append(int("".join(d for _, d in m_)) if m_ else None)
ok(lus == TRI, f"Ex2 Q3 : les billets rangés de gauche à droite {lus}")
signes = sorted(x for o, x, y, t_ in noeuds(code) if t_ == "$<$")
ok(len(signes) == len(bil) - 1 and all(bil[k][2] < signes[k] < bil[k + 1][0] for k in range(len(signes))), "Ex2 Q3 : un signe < entre deux billets voisins")
dessous = [[t_ for o, x, y, t_ in noeuds(code) if b_[0] < x < b_[2] and y < b_[1] and "anchor=north" in o and y > b_[1] - 0.4] for b_ in bil]
ok(dessous == [[f"${cs[0]}$ centaines"]] + [[dizaines(n, d)] for n, d in zip(TRI[1:], dzs)], "Ex2 Q3 : sous les billets, les centaines du premier, puis les dizaines")
acc = accolades(code)
ok(len(acc) == 1 and not acc[0][4] and len(bil) == 4 and proche(acc[0][1], bil[1][0]) and proche(acc[0][2], bil[3][2]) and acc[0][3] > bil[1][3]
   and acc[0][5] == f"${OC}$ centaines : on compare les dizaines", "Ex2 Q3 : accolade au-dessus des trois billets de mêmes centaines")
memes_textes(code, [FIG.colore(n) for n in TRI] + ["$<$"] * 3 + [f"${cs[0]}$ centaines"] + [dizaines(n, d) for n, d in zip(TRI[1:], dzs)]
             + [f"${OC}$ centaines : on compare les dizaines", rf"${' < '.join(str(n) for n in TRI)}$"], "Ex2 Q3")

# --- carte
code = fig[N_[8]]
memes_textes(code, [r"Nombres jusqu’à 1\,000", "Exercices corrigés · CE1", "Écrire, décomposer, comparer", "Synthèse : droite graduée, ranger", "100"], "carte")
ok((len(cartons(code)), len(fagots(code, "carte")), len(seules(code, "carte"))) == (1, 1, 3), "carte : un carton, un fagot et trois bûchettes seules")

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
ok(stats["egalites"] >= 17 and stats["comparaisons"] >= 16, f"relations lues : {stats}")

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
        if tx_ == "$<$":                       # signe seul entre deux billets : la chaîne entière est écrite dessous
            continue
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 15, f"relations des schémas lues : {fig_rel}")
for nom in (N_[0], N_[4]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")

# textes alternatifs, refaits avec les données
NB = lambda n: f"{n:,}".replace(",", NBSP)  # noqa: E731
ALTS = [
    f"Les bûchettes de la classe de Jade : {C1} cartons de 100, {D1} fagots de 10 et {U1} bûchettes seules",
    f"Tableau des centaines, dizaines et unités : {C1} cartons, {D1} fagots, {U1} bûchettes, {100 * C1} + {10 * D1} + {U1} = {N}, {en_lettres(N)}",
    f"Le carton ouvert donne 10 fagots : {C1} {MOINS} 1 = {C1 - 1} cartons, {D1} + 10 = {D1 + 10} fagots, et {100 * (C1 - 1)} + {10 * (D1 + 10)} + {U1} = {N} bûchettes",
    f"Tableau de Jade et de Romane : {C1} = {RC} centaines, puis {D1} < {RD} dizaines, donc {N} < {R}",
    f"Affiche de la tombola : droite graduée de {D0} à {DF} avec les numéros gagnants A, B et C, et les billets {', '.join(str(n) for n in BILLETS[:-1])} et {BILLETS[-1]}",
    f"Droite graduée de {PAS} en {PAS} de {D0} à {DF} : A {A}, B {B}, C {C} ; {D0} + {' + '.join([str(PAS)] * KA)} = {A} et {DF} {MOINS} "
    f"{f' {MOINS} '.join([str(PAS)] * KC)} = {C}",
    f"Zoom de {LO} à {HI} : {LO} < {G} < {HI} et {G} + {B - G} = {B}, le numéro B",
    f"Les billets rangés : {' < '.join(str(n) for n in TRI)}, d’abord par les centaines, puis par les dizaines",
    f"Aperçu : exercices corrigés sur les nombres jusqu’à {NB(1000)} en CE1, écrire, décomposer, comparer, droite graduée et ranger",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 15, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b2 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "ce1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(all(f"1{NBSP}000" in INFO[c_] for c_ in ("titre", "titreCourt", "titreSeo", "description", "theme")), "« 1 000 » avec une espace insécable dans les titres")
ok(INFO["chapitresLies"] == ["ce1/lire-et-ecrire-jusqu-a-1-000", "ce1/decomposer-et-echanger", "ce1/comparer-et-placer-jusqu-a-1-000"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 2, "2 exercices (consigne CE1)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("12"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
QTITRES = [["Compter les bûchettes", "Ouvrir un carton", "Comparer les deux classes"], ["Les numéros gagnants", "Le billet d’Agathe", "Les billets de la famille"]]
ETITRES = [["Le tableau", "En lettres", "Les cartons", "Les fagots", "Le nombre de Romane", "Comparer"],
           [f"Compter de {PAS} en {PAS}", f"Partir de {DF}", "Encadrer", "Compléter", "Les centaines", "Les dizaines"]]
SOUS_TITRES = ["Écrire, décomposer, comparer · Facile · 15 minutes", "Droite graduée, encadrer, ranger · Synthèse · 20 minutes"]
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

# les nombres en lettres : chaque suite de mots-nombres reliés par des traits d’union est un nombre bien écrit
MOT = r"(?:zéro|un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingts?|trente|quarante|cinquante|soixante|cents?|mille|et)"
FAUTE_CITEE = f"« {TETE}s-{en_lettres(FIN)} »"
PHRASE_TETE = f"On lit d’abord les centaines, {TETE}, puis"
relu = CORPS.replace(FAUTE_CITEE, " ").replace(PHRASE_TETE, " ") + " " + " ".join(r_ for _, r_ in INFO["faq"])
ecrits_en_lettres = re.findall(rf"(?<![\w’-]){MOT}(?:-{MOT})+(?![\w-])", relu, re.I)
ok(len(ecrits_en_lettres) >= 8, f"nombres en lettres relus : {ecrits_en_lettres}")
for mot_ in ecrits_en_lettres:
    ok(mot_ in TOUS_LES_NOMBRES, f"nombre mal écrit en lettres : {mot_}")
for n_, mot_ in re.findall(r"\$(\d+)\$ s’écrit ([a-zé-]+)", CORPS) + re.findall(r"(\d+)(?: = [\d +×]+)? s’écrit ([a-zé-]+)", " ".join(r_ for _, r_ in INFO["faq"])):
    ok(en_lettres(int(n_)) == mot_, f"{n_} ne s’écrit pas {mot_}")
ok(TETE + "," in CORPS and FAUTE_CITEE in CORPS, "les deux écritures volontairement incomplètes ou fausses sont bien là, et elles seules")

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
    r"On écrit les centaines, puis la fin du nombre, avec des traits d’union entre tous les mots : (\d+) = (\d+) \+ (\d+) s’écrit ([a-zé-]+)\.",
    r"Cent prend un s quand il est multiplié et qu’il termine le nombre : (\d+) = (\d) × 100 s’écrit ([a-zé-]+)\. S’il est suivi d’un autre nombre, il reste sans s : "
    r"(\d+) = \1 \+ (\d+) s’écrit ([a-zé-]+)\.",
    r"On regarde la place de chaque chiffre : (\d+) = (\d+) \+ (\d+) \+ (\d+), c’est (\d) centaines, (\d) dizaines et (\d) unités\.",
    rf"10 dizaines font 1 centaine : 10 × 10 = 100\. Et 10 centaines font mille : 10 × 100 = 1{NBSP}000\.",
    r"On compare d’abord les centaines, puis les dizaines, puis les unités\. (\d+) et (\d+) ont (\d) centaines ; aux dizaines, (\d+) > (\d+), donc \1 > \2\.",
    r"On cherche de combien on avance à chaque graduation\. Si 10 intervalles vont de (\d+) à (\d+), on avance de 10 : la deuxième graduation après \1 est "
    r"\1 \+ 10 \+ 10 = (\d+)\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["473", "400", "73", "quatre-cent-soixante-treize"], ["600", "6", "six-cents", "608", "8", "six-cent-huit"], ["628", "600", "20", "8", "6", "2", "8"],
                    [], ["593", "539", "5", "90", "30"], ["300", "400", "320"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    n1, n2 = int(lu[4].group(1)), int(lu[4].group(2))
    ok(rangs(n1)[0] == rangs(n2)[0] == int(lu[4].group(3)) and int(lu[4].group(4)) == 10 * rangs(n1)[1] and int(lu[4].group(5)) == 10 * rangs(n2)[1],
       "FAQ 5 : les centaines et les dizaines des deux nombres")
    ok([int(x) for x in lu[2].groups()[4:]] == list(rangs(628)), "FAQ 3 : centaines, dizaines et unités de l’exemple")
    for deja in ("400 + 73", r"6 \times 100", "600 + 8", "600 + 20", "593 > 539", "300 + 10"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")

# ======================================================================= 5. Contextes et calculs nouveaux
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("370_lire-et-ecrire-jusqua-1-000", "371_decomposer-et-echanger", "372_comparer-et-placer-jusqua-1-000"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CE1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))

# « billet » seul n’est pas un contexte propre : la page de la monnaie (liée) parle de billets de banque ; les billets de la tombola sont repérés par « tombola ».
PROPRES = ["bûchette", "fagot", "carton", "élastique", "Jade", "Romane", "Agathe", "tombola", "kermesse"]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not re.search(r"\b" + re.escape(propre) + r"(?:s|x)?\b", autre, re.I), f"contexte déjà présent dans {chemin} : {propre}")


def plat(t_):
    t_ = t_.replace("\\times", "×").replace("\\,", "").replace("\u202f", "").replace(NBSP, "").replace(MOINS, "-").replace("$", "")
    return re.sub(r"\s+", "", t_)


def propre_au_calcul(a_, b_):
    """Calcul qui porte la marque de la page : un nombre d’au moins 11 qui n’est pas une dizaine entière (les calculs de dizaines et de centaines sont permis)."""
    return any(n_ >= 11 and n_ % 10 for n_ in (a_, b_))


CALCULS = set()
for source_ in (CORPS, faq):
    for chaine_ in re.findall(r"\d+(?:[+\-×]\d+)*(?:[<>=]\d+(?:[+\-×]\d+)*)+", plat(source_)):
        for m_ in re.finditer(r"(?=(?<![\d+\-×])(\d+)([+\-×<>])(\d+)(?![\d×]))", chaine_):
            a_, op_, b_ = int(m_.group(1)), m_.group(2), int(m_.group(3))
            if propre_au_calcul(a_, b_):
                CALCULS.add((a_, op_, b_))
ok(len(CALCULS) >= 12, f"calculs propres relevés : {len(CALCULS)} {sorted(CALCULS)}")
for chemin, autre in autres:
    pa = plat(autre).replace("x", "×").replace("*", "×")
    for a_, op_, b_ in sorted(CALCULS):
        formes = [f"{a_}{op_}{b_}"] + ([f"{b_}{op_}{a_}"] if op_ in "+×" else []) + ([f"{b_}{ {'<': '>', '>': '<'}[op_]}{a_}"] if op_ in "<>" else [])
        for fo in formes:
            ok(not re.search(r"(?<![\d])" + re.escape(fo) + r"(?![\d])", pa), f"calcul {fo} déjà fait dans {chemin}")
NOMBRES_PAGE = {N, R, A, B, C, G} | set(BILLETS)
for chemin, autre in autres:
    for n_ in sorted(NOMBRES_PAGE):
        ok(not re.search(r"(?<![\d,.])" + str(n_) + r"(?![\d,])", autre), f"nombre {n_} de la page déjà employé dans {chemin}")

# phrases du rappel (exemples de cours, sans donnée d'exercice)
ecrit(r"Un nombre de trois chiffres a des **centaines**, des **dizaines** et des **unités** : $517 = 500 + 10 + 7$.", "rappel : centaines, dizaines, unités")
ecrit(r"$10$ unités font $1$ dizaine, $10$ dizaines font $1$ centaine, et $10$ centaines font $1\,000$.", "rappel : les échanges")
ecrit(r"En lettres, on met des **traits d’union** entre tous les mots : $293$ s’écrit deux-cent-quatre-vingt-treize. Cent prend un s seulement quand il termine le nombre, "
      r"comme dans deux-cents.", "rappel : en lettres")
ecrit(r"Pour **comparer**, on regarde d’abord les centaines, puis les dizaines, puis les unités : $479 < 512$, car $400 < 500$.", "rappel : comparer")
ecrit(r"Sur une **droite graduée** de $10$ en $10$, on avance de $10$ à chaque graduation : $610$, $620$, $630$.", "rappel : droite graduée")
ok(rangs(479)[0] * 100 == 400 and rangs(512)[0] * 100 == 500, "rappel : centaines de l’exemple de comparaison")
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
