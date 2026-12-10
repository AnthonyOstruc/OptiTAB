# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fractions : CM1 ».

    python -X utf8 -B contenu/exercices-corriges/fractions-cm1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons, avec des fractions \\dfrac) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : bandes des drapeaux comptées une à
   une (même largeur, bandes peintes d'abord), milieu des drapeaux, demi-droite
   graduée régulière et points à l'échelle, accolades et saut sur les bonnes
   graduations, parcelles du potager comptées une à une ; les schémas des
   énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CM1 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet »).

FCM1_TEXTE et FCM1_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("FCM1_TEXTE", ICI / "formulaire.md"))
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
    m_ = re.search(motif, CORPS, re.M)
    ok(m_ is not None, f"donnée illisible dans la page : {quoi}")
    if m_ is None:
        return None
    COUVERT.append(m_.span())
    return m_.groups()


sys.path.insert(0, os.environ.get("FCM1_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def valeur(s):
    """Valeur exacte d'une expression LaTeX sans lettre (fractions \\dfrac, + − × ÷), ou None."""
    s = s.strip()
    s = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\,", "").replace(" ", "")
    if not re.fullmatch(r"[0-9.+\-*/()]+", s):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


LETTRES_N = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix"}
ORD = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 7: "septièmes", 8: "huitièmes", 9: "neuvièmes", 10: "dixièmes",
       11: "onzièmes", 12: "douzièmes"}
ORD1 = {3: "tiers", 4: "quart", 5: "cinquième", 6: "sixième", 12: "douzième"}


def mots(k, n):
    return f"{LETTRES_N[k]} {ORD1[n] if k == 1 else ORD[n]}"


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
    for f_, b_, x1, y1, x2, y2 in re.findall(r"^\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=[\d.]+pt\] " + P2 + " rectangle " + P2 + ";$", code_, re.M):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        res.append((f_, b_, min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))
    return res


def points(code_):
    return [(c, float(x), float(y)) for c, x, y in re.findall(r"^\\fill\[([^\]]+)\] " + P2 + r" circle \(0\.075\);$", code_, re.M)]


def accolades(code_):
    """(couleur, pointe vers le bas ?, x gauche, x droite, y) des accolades horizontales."""
    res = []
    for c, x1, y1, x2, y2 in re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt\}\] " + P2 + " -- " + P2 + ";", code_):
        x1, x2 = float(x1), float(x2)
        ok(proche(y1, y2), "accolade horizontale")
        res.append((c, x1 > x2, min(x1, x2), max(x1, x2), float(y1)))
    return res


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


def texte_en(code_, x, y=None, eps=0.0011):
    return [t_ for o, xx, yy, t_ in noeuds(code_) if proche(xx, x, eps) and (y is None or proche(yy, y, eps))]


def couleur(o):
    m_ = re.search(r"text=([^,]+)", o)
    return m_.group(1) if m_ else None


def trois(a, b, c):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\\{c}\end{{tabular}}"


def deux(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


# ======================================================================= Exercice 1 : les drapeaux
ecrit("Pour la fête du sport, trois équipes ont peint leur drapeau. Chaque drapeau est partagé en bandes de même largeur :", "Ex1 énoncé")
EQ = []
for mm in re.finditer(r"^- (\w+) : \$(\d+)\$ bandes, dont \$(\d+)\$ (\w+)(?: ;|\.)$", CORPS, re.M):
    EQ.append((mm.group(1), int(mm.group(2)), int(mm.group(3)), mm.group(4)))
    COUVERT.append(mm.span())
arret_si([e_[0] for e_ in EQ] != ["Aigles", "Loups", "Dauphins"], f"équipes de l’exercice 1 illisibles {EQ}")
(A_, n1, k1, c1), (L_, n2, k2, c2), (D_, n3, k3, c3) = EQ
ok(tuple((nom, n, k) for nom, n, k, _ in FIG.EX1) == tuple((nom, n, k) for nom, n, k, _ in EQ), "schémas : données des drapeaux")
COUL_MOT = {"bleues": "otNavy", "rouges": "otRed", "vertes": "otGreenDark"}
ok(all(FIG.EX1[i][3].startswith(COUL_MOT.get(EQ[i][3], "?")) for i in range(3)), "schémas : couleur des bandes = couleur annoncée")
ok(all(FIG.EX1_MOTS[(k, n)] == mots(k, n) and FIG.EX1_MOTS[(n - k, n)] == mots(n - k, n) for _, n, k, _ in EQ), "schémas : fractions en lettres")
ok(n1 % 2 == 0 and n2 % 2 == 0 and n3 % 2 == 1 and 2 * k1 > n1 and 2 * k2 < n2 and 2 * k3 > n3, "Ex1 : formes des phrases (moitiés)")
ok(n2 == max(n1, n2, n3) and n2 > n3 and n1 - k1 == 1, "Ex1 : formes des erreurs fréquentes")
plus = [nom for nom, n, k, _ in EQ if 2 * k > n]
moins = [nom for nom, n, k, _ in EQ if 2 * k < n]
lire(r"^1\. Quelle fraction de chaque drapeau est peinte \? Écrire chaque fraction en chiffres et en lettres\.$", "Ex1 Q1")
lire(r"^2\. Quels drapeaux sont peints sur plus de la moitié \?$", "Ex1 Q2")
lire(r"^3\. Quelle fraction de chaque drapeau reste blanche \? Vérifier que, pour chaque drapeau, la partie peinte et la partie blanche font une unité\.$", "Ex1 Q3")
for phrase, quoi in (
        (rf"{A_} : ${k1}$ bandes sur ${n1}$, soit ${fr(k1, n1)}$, {mots(k1, n1)}. {L_} : ${k2}$ bandes sur ${n2}$, soit ${fr(k2, n2)}$, {mots(k2, n2)}.", "Ex1 Q1 étape 1"),
        (rf"{D_} : ${k3}$ bandes sur ${n3}$, soit ${fr(k3, n3)}$, {mots(k3, n3)}.", "Ex1 Q1 étape 2"),
        (rf"{A_} ${fr(k1, n1)}$ ({mots(k1, n1)}), {L_} ${fr(k2, n2)}$ ({mots(k2, n2)}) et {D_} ${fr(k3, n3)}$ ({mots(k3, n3)}).", "Ex1 Q1 résultat"),
        (rf"Écrire le nombre de bandes peintes sur le nombre de bandes blanches : « ${fr(k1, n1 - k1)}$ » pour les {A_}. Le dénominateur compte toutes les bandes : "
         rf"${k1} + {n1 - k1} = {n1}$, donc ${fr(k1, n1)}$.", "Ex1 Q1 erreur"),
        (rf"La moitié de ${n1}$ bandes, c’est ${n1 // 2}$ bandes, et ${k1} > {n1 // 2}$ : les {A_} dépassent la moitié. La moitié de ${n2}$ bandes, c’est ${n2 // 2}$ bandes, "
         rf"et ${k2} < {n2 // 2}$ : les {L_} n’y arrivent pas.", "Ex1 Q2 étape 1"),
        (rf"La moitié de ${n3}$ bandes, c’est {LETTRES_N[n3 // 2]} bandes et demie. Avec ${k3}$ bandes, on la dépasse : ${k3} \times 2 = {2 * k3}$ et ${2 * k3} > {n3}$.", "Ex1 Q2 étape 2"),
        (f"Les drapeaux des {plus[0]} et des {plus[1]} sont peints sur plus de la moitié ; celui des {moins[0]}, sur moins de la moitié.", "Ex1 Q2 résultat"),
        (rf"Choisir les {L_} parce que leur drapeau a le plus de bandes, ${n2} > {n3}$, et répondre « ${fr(k2, n2)}$ ». Plus il y a de bandes, plus chaque bande est étroite : "
         rf"${k2}$ bandes sur ${n2}$, c’est moins que la moitié, car ${k2} \times 2 = {2 * k2}$ et ${2 * k2} < {n2}$.", "Ex1 Q2 erreur"),
        (rf"{A_} : ${n1} - {k1} = {n1 - k1}$ bande blanche, soit ${fr(n1 - k1, n1)}$. {L_} : ${n2} - {k2} = {n2 - k2}$, soit ${fr(n2 - k2, n2)}$. "
         rf"{D_} : ${n3} - {k3} = {n3 - k3}$, soit ${fr(n3 - k3, n3)}$.", "Ex1 Q3 étape 1"),
        (" ; ".join(rf"${fr(k, n)} + {fr(n - k, n)} = {fr(n, n)} = 1$" for _, n, k, _ in EQ) + ".", "Ex1 Q3 étape 2"),
        (rf"Parties blanches : ${fr(n1 - k1, n1)}$ pour les {A_}, ${fr(n2 - k2, n2)}$ pour les {L_} et ${fr(n3 - k3, n3)}$ pour les {D_}.", "Ex1 Q3 résultat"),
        (rf"Compter la bande blanche des {A_} sur les bandes peintes : « ${fr(n1 - k1, k1)}$ ». Une fraction du drapeau se lit sur toutes ses bandes : "
         rf"${n1 - k1} + {k1} = {n1}$, donc ${fr(n1 - k1, n1)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : les grenouilles
g = lire(r"Au concours de sauts de grenouilles en papier, on mesure chaque saut sur une demi-droite graduée : l’unité est le mètre, partagé en \$(\d+)\$ parts égales\. "
         r"Pistache saute \$\\dfrac\{(\d+)\}\{(\d+)\}\$ m, Réglisse \$\\dfrac\{(\d+)\}\{(\d+)\}\$ m et Myrtille \$\\dfrac\{(\d+)\}\{(\d+)\}\$ m\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
D, nP, dP, nR, dR, nM, dM = (int(x) for x in g)
ok(dP == dR == dM == D, "Ex2 : les trois sauts en parts de l’unité")
ok(FIG.EX2_DEN == D and tuple(n for _, _, n in FIG.EX2) == (nP, nR, nM) and [nom for _, nom, _ in FIG.EX2] == ["Pistache", "Réglisse", "Myrtille"], "schémas : données des sauts")
eR, rR = divmod(nR, D)
eM, rM = divmod(nM, D)
ECART = nM - nR
ok(nP < D < nR < 2 * D < nM < 3 * D and eR == 1 and eM == 2 and rR > 0 and rM > 0, "Ex2 : un saut par mètre (forme des phrases)")
ok(nM >= 10 and nM // 10 == 1 and 0 < nM % 10 < D and 1 + F(nM % 10, D) < 2, "Ex2 Q2 : forme de l’erreur fréquente (chiffres de 12)")
ok(0 < ECART < D, "Ex2 Q3 : l’écart est plus petit que 1 m")
O = ORD[D]
lire(r"^1\. Placer sur la demi-droite les points \$P\$, \$R\$ et \$M\$ qui marquent l’arrivée de Pistache, de Réglisse et de Myrtille\.$", "Ex2 Q1")
ecrit(rf"2. Encadrer chaque longueur entre deux nombres entiers qui se suivent. Écrire ${fr(nR, D)}$ et ${fr(nM, D)}$ comme la somme d’un nombre entier et d’une fraction plus petite que $1$.", "Ex2 Q2")
lire(r"^3\. Ranger les trois longueurs dans l’ordre croissant\. De combien le saut de Myrtille dépasse-t-il celui de Réglisse \?$", "Ex2 Q3")
ordre2 = sorted(FIG.EX2, key=lambda z: z[2])
for phrase, quoi in (
        (rf"Chaque unité est partagée en ${D}$ : chaque petit intervalle vaut ${fr(1, D)}$. On compte les {O} depuis $0$.", "Ex2 Q1 méthode"),
        (rf"$P$ est à ${nP}$ petits intervalles de $0$. Pour $R$, ${fr(D, D)} = 1$ : on arrive à $1$, puis on avance encore de ${rR}$ {O}.", "Ex2 Q1 étape 1"),
        (rf"${fr(2 * D, D)} = 2$ : on arrive à $2$, puis on avance encore de ${rM}$ {O} pour placer $M$.", "Ex2 Q1 étape 2"),
        (rf"$P$ est à ${nP}$ graduations de $0$, $R$ à ${rR}$ graduations après $1$ et $M$ à ${rM}$ graduations après $2$.", "Ex2 Q1 résultat"),
        (rf"Compter en mètres et placer Réglisse à « ${nR}$ m ». Le dénominateur ${D}$ dit qu’on compte des {O} de mètre : ${fr(nR, D)}$ est entre $1$ et $2$, "
         rf"car ${fr(D, D)} = 1$ et ${fr(2 * D, D)} = 2$.", "Ex2 Q1 erreur"),
        (rf"On cherche les multiples de ${D}$ qui entourent le numérateur : ${D}$ {O} font $1$ unité, ${2 * D}$ {O} font $2$ unités et ${3 * D}$ {O} font $3$ unités.", "Ex2 Q2 méthode"),
        (rf"$0 < {fr(nP, D)} < 1$, car ${nP} < {D}$ ; $1 < {fr(nR, D)} < 2$, car ${D} < {nR} < {2 * D}$ ; $2 < {fr(nM, D)} < 3$, car ${2 * D} < {nM} < {3 * D}$.", "Ex2 Q2 étape 1"),
        (rf"${fr(nR, D)} = {fr(D, D)} + {fr(rR, D)} = 1 + {fr(rR, D)}$ et ${fr(nM, D)} = {fr(2 * D, D)} + {fr(rM, D)} = 2 + {fr(rM, D)}$.", "Ex2 Q2 étape 2"),
        (rf"$0 < {fr(nP, D)} < 1$, $1 < {fr(nR, D)} < 2$ et $2 < {fr(nM, D)} < 3$ ; ${fr(nR, D)} = 1 + {fr(rR, D)}$ et ${fr(nM, D)} = 2 + {fr(rM, D)}$.", "Ex2 Q2 résultat"),
        (rf"Lire les chiffres de ${nM}$ et écrire « ${nM // 10} + {fr(nM % 10, D)}$ » pour ${fr(nM, D)}$. Or ${nM // 10} + {fr(nM % 10, D)} < 2$, alors que ${fr(nM, D)} > 2$ : "
         rf"dans ${nM}$ {O}, il y a {LETTRES_N[eM]} fois ${D}$ {O}, car ${nM} = {D} \times {eM} + {rM}$.", "Ex2 Q2 erreur"),
        (rf"${nP} < {nR} < {nM}$, donc ${fr(nP, D)} < {fr(nR, D)} < {fr(nM, D)}$.", "Ex2 Q3 étape 1"),
        (rf"${fr(nM, D)} - {fr(nR, D)} = {fr(ECART, D)}$, car ${nM} - {nR} = {ECART}$ : de $R$ à $M$, il y a ${ECART}$ petits intervalles.", "Ex2 Q3 étape 2"),
        (rf"${fr(ordre2[0][2], D)} < {fr(ordre2[1][2], D)} < {fr(ordre2[2][2], D)}$ : {ordre2[0][1]}, {ordre2[1][1]}, puis {ordre2[2][1]}. "
         rf"Le saut de Myrtille dépasse celui de Réglisse de ${fr(ECART, D)}$ m, {LETTRES_N[ECART]} {O} de mètre.", "Ex2 Q3 résultat"),
        (rf"Soustraire aussi les dénominateurs et écrire « ${fr(ECART, 0)}$ ». Le dénominateur ne change pas, on compte des {O} : ${nM} - {nR} = {ECART}$ {O}, "
         rf"donc ${fr(ECART, D)}$ m.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 3 : le potager
g = lire(r"Le potager de l’école est un rectangle partagé en \$(\d+)\$ parcelles égales, sur \$(\d+)\$ rangées de \$(\d+)\$ parcelles\. Les élèves plantent des tomates "
         r"sur \$\\dfrac\{(\d+)\}\{(\d+)\}\$ du potager, des carottes sur \$\\dfrac\{(\d+)\}\{(\d+)\}\$ du potager et des salades sur le reste\.", "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
T, R, C, aT, dT, aC, dC = (int(x) for x in g)
ok(T == R * C and aT == 1 and aC == 1 and dT == C and dC == R, "Ex3 : un quart = une colonne, un tiers = une rangée")
ok((FIG.EX3_RANGEES, FIG.EX3_COLONNES, FIG.EX3_TOMATES, FIG.EX3_CAROTTES) == (R, C, F(aT, dT), F(aC, dC)), "schémas : données du potager")
nT, nC = T // dT * aT, T // dC * aC
PL = nT + nC
S = T - PL
ok(dT == 4 and dC == 3 and T == 12, "Ex3 : un quart, un tiers, douzièmes (mots des phrases)")
ok(nT < nC < S, "Ex3 Q3 : ordre tomates, carottes, salades (forme du résultat)")
ecrit(rf"1. Combien de parcelles les tomates occupent-elles ? Et les carottes ? Écrire ces deux fractions avec le dénominateur ${T}$.", "Ex3 Q1")
lire(r"^2\. Quelle fraction du potager les tomates et les carottes occupent-elles ensemble \?$", "Ex3 Q2")
lire(r"^3\. Quelle fraction du potager reste pour les salades \? Ranger les trois cultures, de celle qui prend le moins de place à celle qui en prend le plus\.$", "Ex3 Q3")
CULT = sorted((("tomates", nT), ("carottes", nC), ("salades", S)), key=lambda z: z[1])
for phrase, quoi in (
        (rf"Un quart, c’est une part quand on partage le potager en ${dT}$ parts égales ; un tiers, une part quand on le partage en ${dC}$ parts égales. "
         rf"On compte les parcelles d’une part.", "Ex3 Q1 méthode"),
        (rf"Les ${C}$ colonnes du potager sont ${C}$ parts égales, et ${C} \times {R} = {T}$ : une colonne compte ${R}$ parcelles, donc ${fr(1, dT)} = {fr(nT, T)}$.", "Ex3 Q1 étape 1"),
        (rf"Les ${R}$ rangées sont ${R}$ parts égales, et ${R} \times {C} = {T}$ : une rangée compte ${C}$ parcelles, donc ${fr(1, dC)} = {fr(nC, T)}$.", "Ex3 Q1 étape 2"),
        (rf"Les tomates occupent ${nT}$ parcelles, soit ${fr(nT, T)}$ du potager, et les carottes ${nC}$ parcelles, soit ${fr(nC, T)}$.", "Ex3 Q1 résultat"),
        (rf"Croire qu’un quart est plus grand qu’un tiers, parce que ${dT}$ est plus grand que ${dC}$, et donner « ${dT}$ parcelles » aux tomates. "
         rf"Plus on partage, plus les parts sont petites : un quart, ce sont ${nT}$ parcelles, car ${C} \times {R} = {T}$.", "Ex3 Q1 erreur"),
        (rf"Les deux fractions s’écrivent avec le même dénominateur, ${T}$ : on ajoute les numérateurs, c’est-à-dire les parcelles, et on garde le dénominateur.", "Ex3 Q2 méthode"),
        (rf"Tomates : ${nT}$ parcelles. Carottes : ${nC}$ parcelles. Ensemble : ${nT} + {nC} = {PL}$ parcelles.", "Ex3 Q2 étape 1"),
        (rf"${fr(nT, T)} + {fr(nC, T)} = {fr(PL, T)}$.", "Ex3 Q2 étape 2"),
        (rf"Les tomates et les carottes occupent ${fr(PL, T)}$ du potager.", "Ex3 Q2 résultat"),
        (rf"Ajouter les fractions de l’énoncé telles quelles, numérateurs et dénominateurs : « ${fr(aT + aC, dT + dC)}$ ». Un quart et un tiers ne sont pas des parts de même taille : "
         rf"on les écrit d’abord en douzièmes, puis ${nT} + {nC} = {PL}$ douzièmes.", "Ex3 Q2 erreur"),
        (rf"Le potager entier, c’est ${fr(T, T)}$. On retire les parcelles déjà plantées ; pour ranger, on compare les numérateurs, car les trois fractions ont le même dénominateur.", "Ex3 Q3 méthode"),
        (rf"${fr(T, T)} - {fr(PL, T)} = {fr(S, T)}$, car ${T} - {PL} = {S}$ : il reste ${S}$ parcelles pour les salades.", "Ex3 Q3 étape 1"),
        (rf"${CULT[0][1]} < {CULT[1][1]} < {CULT[2][1]}$, donc ${fr(CULT[0][1], T)} < {fr(CULT[1][1], T)} < {fr(CULT[2][1], T)}$.", "Ex3 Q3 étape 2"),
        (rf"Les salades occupent ${fr(S, T)}$ du potager. Les {CULT[0][0]} prennent le moins de place, puis les {CULT[1][0]}, puis les {CULT[2][0]}.", "Ex3 Q3 résultat"),
        (rf"Compter les salades sur les seules parcelles déjà plantées : « ${fr(S, PL)}$ ». Une fraction du potager se compte sur ses ${T}$ parcelles : ${T} - {PL} = {S}$, "
         rf"donc ${fr(S, T)}$.", "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)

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
ok(stats["egalites"] >= 40 and stats["comparaisons"] >= 30, f"relations lues : {stats}")

# calculs en texte simple (FAQ, textes des images) : « 17 = 3 × 5 + 2 », « 3/4 + 1/4 = 1 »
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


# --- Ex1 : les drapeaux, bandes comptées une à une
def drapeaux_lus(code_):
    """[(x gauche, x droite, y bas, y haut, [fond de chaque bande])] de gauche à droite."""
    bandes = sorted(r_ for r_ in rectangles(code_) if r_[1] == "otInk")
    res = []
    for f_, b_, x1, y1, x2, y2 in sorted(bandes, key=lambda r_: r_[2]):
        if res and proche(res[-1][1], x1) and proche(res[-1][2], y1) and proche(res[-1][3], y2):
            res[-1][1] = x2
            res[-1][4].append((x1, x2, f_))
        else:
            res.append([x1, x2, y1, y2, [(x1, x2, f_)]])
    out = []
    for xa, xb, ya, yb, bd in res:
        ok(all(proche(b2 - a2, bd[0][1] - bd[0][0]) for a2, b2, _ in bd), f"drapeau à x={xa:.2f} : bandes de même largeur")
        out.append((xa, xb, ya, yb, [f_ for _, _, f_ in bd]))
    return out


for k_ in range(4):
    code = fig[N_[k_]]
    dr = drapeaux_lus(code)
    ok(len(dr) == 3, f"figure {N_[k_]} : trois drapeaux")
    for (nom, n, k, mot), (xa, xb, ya, yb, fonds) in zip(EQ, dr):
        attendu = [FIG.EX1[[e_[0] for e_ in FIG.EX1].index(nom)][3]] * k + ["white"] * (n - k)
        ok(fonds == attendu, f"figure {N_[k_]} : drapeau des {nom}, {n} bandes dont {k} peintes d’abord ({fonds})")
        ok(proche(xb - xa, dr[0][1] - dr[0][0]) and proche(yb - ya, dr[0][3] - dr[0][2]), f"figure {N_[k_]} : drapeaux de même taille")
        mat = [x1 for o, x1, y1, x2, y2 in traits(code) if o.startswith("otInk!60, line width=1.6pt") and proche(x1, x2) and x1 < xa and xa - x1 < 0.1 and y1 <= ya and y2 > yb]
        ok(len(mat) == 1, f"figure {N_[k_]} : un mât à gauche du drapeau des {nom}")
        xc = (xa + xb) / 2
        ok(texte_en(code, xc, yb + 0.1) == [nom], f"figure {N_[k_]} : nom des {nom} au-dessus du drapeau")
        dessous = [t_ for o, xx, yy, t_ in noeuds(code) if yy < ya]
        if k_ == 0:
            ok(not dessous, f"énoncé Ex1 : rien d’écrit sous les drapeaux ({dessous})")
        elif k_ == 1:
            ok(texte_en(code, xc, ya - 0.15) == [deux(f"${fr(k, n)}$", mots(k, n))], f"Ex1 Q1 : fraction et lecture sous le drapeau des {nom}")
        elif k_ == 2:
            pt = [(x1, y1, y2) for o, x1, y1, x2, y2 in traits(code) if "dashed" in o and proche(x1, x2) and xa < x1 < xb]
            ok(len(pt) == 1 and proche(pt[0][0], xc) and pt[0][1] < ya and pt[0][2] > yb, f"Ex1 Q2 : pointillés au milieu du drapeau des {nom}")
            moitie = f"{n // 2} bandes" if n % 2 == 0 else f"{n // 2} bandes et demie"
            verdict = "plus de la moitié" if 2 * k > n else "moins de la moitié"
            lab = [(o, t_) for o, xx, yy, t_ in noeuds(code) if proche(xx, xc) and yy < ya]
            ok([t_ for _, t_ in lab] == [trois(verdict, "la moitié :", moitie)] and couleur(lab[0][0]) == ("otGreenDark" if 2 * k > n else "otRed"),
               f"Ex1 Q2 : verdict sous le drapeau des {nom} ({lab})")
        else:
            acc = [a_ for a_ in accolades(code) if xa - 0.01 < a_[2] and a_[3] < xb + 0.01]
            w = (xb - xa) / n
            ok(len(acc) == 1 and acc[0][1] and proche(acc[0][2], xa + k * w) and proche(acc[0][3], xb) and acc[0][4] < ya,
               f"Ex1 Q3 : accolade sous les {n - k} bandes blanches des {nom}")
            ok(any(t_ == rf"blanc : ${fr(n - k, n)}$" for t_ in texte_en(code, xa + k * w + (n - k) * w / 2)), f"Ex1 Q3 : « blanc » des {nom}")
            ok(texte_en(code, xc) == [rf"${fr(k, n)} + {fr(n - k, n)} = 1$"] or rf"${fr(k, n)} + {fr(n - k, n)} = 1$" in texte_en(code, xc), f"Ex1 Q3 : somme sous le drapeau des {nom}")

# --- Ex2 : la demi-droite graduée
GR2 = None
for k_ in range(4, 8):
    code = fig[N_[k_]]
    ax = axe(code)
    arret_si(ax is None, f"demi-droite de la figure {N_[k_]} illisible")
    _, Y2, XA, XB = ax
    gr, pe = graduations(code, Y2)
    U = round(FIG.EX2_UNITES)
    ok(len(gr) == U + 1 and len(pe) == U * (D - 1), f"figure {N_[k_]} : {U} mètres de {D} parts ({len(gr)} grandes, {len(pe)} petites graduations)")
    toutes = sorted(gr + pe)
    pas = (gr[-1] - gr[0]) / (U * D) if len(gr) > 1 else 1
    ok(all(proche(toutes[j + 1] - toutes[j], pas) for j in range(len(toutes) - 1)) and proche(gr[0], XA), f"figure {N_[k_]} : graduations régulières depuis l’origine")
    ok(all(proche(gr[j], gr[0] + j * D * pas) for j in range(len(gr))), f"figure {N_[k_]} : une grande graduation tous les {D} intervalles")
    ok([t_ for o, x, y, t_ in sorted(noeuds(code), key=lambda z: z[1]) if re.fullmatch(r"\d", t_) and proche(y, Y2 - 0.19)] == [str(j) for j in range(U + 1)]
       and all(any(proche(x, g_) for g_ in gr) for o, x, y, t_ in noeuds(code) if re.fullmatch(r"\d", t_)), f"figure {N_[k_]} : mètres numérotés sous les grandes graduations")
    X = lambda n, g0=gr[0], p=pas: g0 + n * p  # noqa: E731
    pts_ = {}
    for c, x, y in points(code):
        n = (x - gr[0]) / pas
        let = [t_ for o, xx, yy, t_ in noeuds(code) if proche(xx, x) and proche(yy, y + 0.12) and re.fullmatch(r"\$[A-Z]\$", t_)]
        ok(proche(n, round(n), 0.01) and proche(y, Y2) and len(let) == 1, f"figure {N_[k_]} : point sur une graduation, avec sa lettre ({n:.3f}, {let})")
        if let:
            pts_[let[0].strip("$")] = round(n)
    attendu = {4: {}, 5: {"P": nP, "R": nR, "M": nM}, 6: {"R": nR, "M": nM}, 7: {"P": nP, "R": nR, "M": nM}}[k_]
    ok(pts_ == attendu, f"figure {N_[k_]} : points {pts_} au lieu de {attendu}")
    if k_ == 4:
        noms = [t_ for o, x, y, t_ in noeuds(code) if y > Y2 + 1]
        ok(noms == ["Pistache", "Réglisse", "Myrtille"] and len(re.findall(r"ellipse \(0\.3 and 0\.2\)", code)) == 3, "énoncé Ex2 : trois grenouilles et leurs noms")
        ok(not any("dfrac" in t_ or "=" in t_ for t_ in textes(code)), "énoncé Ex2 : aucune fraction sur la demi-droite")
    if k_ == 5:
        for lettre, n in attendu.items():
            ok(texte_en(code, X(n), Y2 + 0.55) == [f"${fr(n, D)}$"], f"Ex2 Q1 : {fr(n, D)} au-dessus de {lettre}")
    if k_ == 6:
        acc = sorted((round((a_[2] - gr[0]) / pas, 3), round((a_[3] - gr[0]) / pas, 3)) for a_ in accolades(code) if not a_[1])
        ok(acc == [(float(eR * D), float(nR)), (float(eM * D), float(nM))], f"Ex2 Q2 : accolades {acc}")
        for n, e_, r_ in ((nR, eR, rR), (nM, eM, rM)):
            ok(rf"${fr(n, D)} = {e_} + {fr(r_, D)}$" in texte_en(code, (X(e_ * D) + X(n)) / 2), f"Ex2 Q2 : décomposition de {n}/{D} au-dessus de l’accolade")
    if k_ == 7:
        arcs = re.findall(r"^\\draw\[otGreenDark, line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";$", code, re.M)
        sauts = [(round((float(a_[0]) - gr[0]) / pas, 3), round((float(a_[6]) - gr[0]) / pas, 3)) for a_ in arcs]
        ok(sauts == [(float(nR), float(nM))], f"Ex2 Q3 : saut de R à M {sauts}")
        ok([t_ for o, xx, yy, t_ in noeuds(code) if proche(xx, (X(nR) + X(nM)) / 2) and yy > Y2 + 0.5] == [rf"$+{fr(ECART, D)}$"], "Ex2 Q3 : écart écrit au-dessus du saut")
    if k_ in (6, 7):
        ok(not any(t_ == f"${fr(n, D)}$" for t_ in textes(code) for n in (nP, nR, nM)), f"figure {N_[k_]} : pas de fraction seule au-dessus des points")

# --- Ex3 : le potager, parcelles comptées une à une
C_TOM, C_CAR, C_SAL, C_TERRE = FIG.C_TOM, FIG.C_CAR, FIG.C_SAL, FIG.C_TERRE


def potagers(code_):
    """Grilles de parcelles : [[(i, j, fond)], ...] avec i = 0 en haut, de gauche à droite."""
    parc = [r_ for r_ in rectangles(code_) if r_[1] == "otInk!60" and r_[4] - r_[2] > 0.5]
    grilles = []
    for r_ in sorted(parc, key=lambda z: z[2]):
        for gr_ in grilles:
            if r_[2] < max(q[4] for q in gr_) + 0.01:
                gr_.append(r_)
                break
        else:
            grilles.append([r_])
    out = []
    for gr_ in grilles:
        xs = sorted({round(q[2], 3) for q in gr_})
        ys = sorted({round(q[3], 3) for q in gr_}, reverse=True)
        lc, hc = gr_[0][4] - gr_[0][2], gr_[0][5] - gr_[0][3]
        ok(len(xs) == C and len(ys) == R and len(gr_) == T, f"potager : {len(ys)} rangées de {len(xs)} parcelles ({len(gr_)})")
        ok(all(proche(q[4] - q[2], lc) and proche(q[5] - q[3], hc) for q in gr_), "potager : parcelles égales")
        ok(all(proche(xs[j + 1] - xs[j], lc) for j in range(len(xs) - 1)) and all(proche(ys[i] - ys[i + 1], hc) for i in range(len(ys) - 1)), "potager : parcelles accolées")
        cadre = re.findall(r"^\\draw\[otInk, line width=1\.4pt\] " + P2 + " rectangle " + P2 + ";$", code_, re.M)
        ok(any(proche(float(c_[0]), xs[0]) and proche(float(c_[1]), ys[-1]) and proche(float(c_[2]), xs[-1] + lc) and proche(float(c_[3]), ys[0] + hc) for c_ in cadre),
           "potager : cadre épais autour des parcelles")
        out.append(({(ys.index(round(q[3], 3)), xs.index(round(q[2], 3))): q[0] for q in gr_}, xs, ys, lc, hc))
    return out


def compte(cases, fond):
    return sum(1 for v in cases.values() if v == fond)


def legendes(code_):
    """{fond du carré de légende : texte à sa droite}."""
    res = {}
    for f_, b_, x1, y1, x2, y2 in rectangles(code_):
        if b_ == "otInk!60" and x2 - x1 < 0.5:
            t_ = texte_en(code_, x2 + 0.15, (y1 + y2) / 2)
            res[f_] = t_[0] if len(t_) == 1 else None
    return res


code = fig[N_[8]]
pg = potagers(code)
ok(len(pg) == 1 and compte(pg[0][0], C_TERRE) == T, "énoncé Ex3 : potager vide de 12 parcelles")
ok(legendes(code) == {C_TOM: "tomates", C_CAR: "carottes", C_SAL: "salades"}, f"énoncé Ex3 : légende des trois cultures {legendes(code)}")
code = fig[N_[9]]
pg = potagers(code)
ok(len(pg) == 2, "Ex3 Q1 : deux potagers")
if len(pg) == 2:
    (ca, xa_, ya_, lca, hca), (cb, xb_, yb_, lcb, hcb) = pg
    ok(sorted(k for k, v in ca.items() if v == C_TOM) == [(i, 0) for i in range(R)] and compte(ca, C_TERRE) == T - R, "Ex3 Q1 : un quart = la première colonne")
    ok(sorted(k for k, v in cb.items() if v == C_CAR) == [(0, j) for j in range(C)] and compte(cb, C_TERRE) == T - C, "Ex3 Q1 : un tiers = la première rangée")
    epa = [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(code) if o == "otInk, line width=1.4pt"]
    cols = sorted(round(x1, 3) for x1, y1, x2, y2 in epa if proche(x1, x2) and x1 < xa_[-1] + lca)
    rangs = sorted(round(y1, 3) for x1, y1, x2, y2 in epa if proche(y1, y2) and x1 >= xb_[0] - 0.01)
    ok(cols == [round(xa_[0] + j * lca, 3) for j in range(1, C)] and len(epa) == (C - 1) + (R - 1), f"Ex3 Q1 : {C} colonnes séparées par des traits épais")
    ok(rangs == sorted(round(yb_[-1] + i * hcb, 3) for i in range(1, R)), f"Ex3 Q1 : {R} rangées séparées par des traits épais")
    for x0, lc, part, n, f_ in ((xa_[0], lca, "un quart : une colonne", nT, F(aT, dT)), (xb_[0], lcb, "un tiers : une rangée", nC, F(aC, dC))):
        xc = x0 + C * lc / 2
        ok(deux(part, f"{n} parcelles") in texte_en(code, xc) and rf"${fr(f_.numerator, f_.denominator)} = {fr(n, T)}$" in texte_en(code, xc), f"Ex3 Q1 : textes sous le potager « {part} »")
for k_, sal in ((10, False), (11, True)):
    code = fig[N_[k_]]
    pg = potagers(code)
    ok(len(pg) == 1, f"figure {N_[k_]} : un potager")
    if pg:
        cases = pg[0][0]
        ok(compte(cases, C_TOM) == nT and compte(cases, C_CAR) == nC and compte(cases, C_SAL if sal else C_TERRE) == S, f"figure {N_[k_]} : {nT} + {nC} + {S} parcelles")
        tom = sorted(k for k, v in cases.items() if v == C_TOM)
        ok(len({j for _, j in tom}) == 1 and len(tom) == R, f"figure {N_[k_]} : les tomates forment une colonne")
        car = sorted(k for k, v in cases.items() if v == C_CAR)
        ok(len(car) == 4 and max(i for i, _ in car) - min(i for i, _ in car) == 1 and max(j for _, j in car) - min(j for _, j in car) == 1, f"figure {N_[k_]} : les carottes forment un carré de 2 sur 2")
    lg = legendes(code)
    att = {C_TOM: f"tomates : {nT} parcelles", C_CAR: f"carottes : {nC} parcelles"}
    if sal:
        att[C_SAL] = f"salades : {S} parcelles"
    ok(lg == att, f"figure {N_[k_]} : légende {lg}")
# --- carte : le drapeau des Aigles
code = fig[N_[12]]
bc = [r_[0] for r_ in sorted(rectangles(code), key=lambda r_: r_[2]) if r_[1] == "otInk"]
ok(bc == [FIG.EX1[0][3]] * k1 + ["white"] * (n1 - k1), f"carte : drapeau des {A_}, {k1} bandes peintes sur {n1} ({bc})")

LEGENDES = {
    N_[0]: [A_, L_, D_],
    N_[1]: [deux(f"${fr(k, n)}$", mots(k, n)) for _, n, k, _ in EQ],
    N_[2]: [trois("plus de la moitié" if 2 * k > n else "moins de la moitié", "la moitié :", f"{n // 2} bandes" + ("" if n % 2 == 0 else " et demie")) for _, n, k, _ in EQ],
    N_[3]: [rf"blanc : ${fr(n - k, n)}$" for _, n, k, _ in EQ] + [rf"${fr(k, n)} + {fr(n - k, n)} = 1$" for _, n, k, _ in EQ],
    N_[4]: ["Pistache", "Réglisse", "Myrtille", "m"] + [str(j) for j in range(4)],
    N_[5]: ["$P$", "$R$", "$M$", rf"${fr(D, D)} = 1$ \quad ${fr(2 * D, D)} = 2$"] + [f"${fr(n, D)}$" for n in (nP, nR, nM)],
    N_[6]: [rf"${fr(nR, D)} = 1 + {fr(rR, D)}$", rf"${fr(nM, D)} = 2 + {fr(rM, D)}$", rf"$1 < {fr(nR, D)} < 2$ \quad $2 < {fr(nM, D)} < 3$"],
    N_[7]: [rf"$+{fr(ECART, D)}$", f"${fr(nP, D)} < {fr(nR, D)} < {fr(nM, D)}$"],
    N_[8]: ["le potager de l’école"],
    N_[9]: [deux("un quart : une colonne", f"{nT} parcelles"), deux("un tiers : une rangée", f"{nC} parcelles"), rf"${fr(1, dT)} = {fr(nT, T)}$", rf"${fr(1, dC)} = {fr(nC, T)}$"],
    N_[10]: [rf"${fr(nT, T)} + {fr(nC, T)} = {fr(PL, T)}$"],
    N_[11]: [rf"${fr(T, T)} - {fr(PL, T)} = {fr(S, T)}$", "$" + " < ".join(fr(n, T) for _, n in CULT) + "$"],
    N_[12]: ["Fractions", "Exercices corrigés · CM1", "Lire et écrire des fractions", "Placer sur une demi-droite", "Synthèse : le potager de l’école"],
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
ok(fig_rel >= 18, f"relations des schémas lues : {fig_rel}")

# schémas des énoncés : aucune réponse
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits and "dfrac" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")
ok(not points(fig[N_[4]]), "énoncé Ex2 : aucun point placé")
ok(not any(re.search(r"\d", t_) for t_ in textes(fig[N_[8]])), "énoncé Ex3 : aucun nombre sur le potager")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Trois drapeaux partagés en bandes de même largeur : {A_} {n1} bandes dont {k1} {c1}, {L_} {n2} bandes dont {k2} {c2}, {D_} {n3} bandes dont {k3} {c3}",
    f"Les trois drapeaux avec leur fraction peinte : {A_} {k1}/{n1}, {L_} {k2}/{n2} et {D_} {k3}/{n3}",
    f"Une ligne en pointillés au milieu de chaque drapeau : la moitié vaut {n1 // 2} bandes sur {n1}, {n2 // 2} bandes sur {n2} et {n3 // 2} bandes et demie sur {n3} ; "
    f"{k1}/{n1} et {k3}/{n3} dépassent la moitié, {k2}/{n2} n’y arrive pas",
    f"Parties blanches des drapeaux : {n1 - k1}/{n1}, {n2 - k2}/{n2} et {n3 - k3}/{n3} ; {k1}/{n1} + {n1 - k1}/{n1} = 1, {k2}/{n2} + {n2 - k2}/{n2} = 1 et {k3}/{n3} + {n3 - k3}/{n3} = 1",
    f"Demi-droite graduée de 0 à {FIG.EX2_UNITES} mètres, chaque mètre partagé en {D} parts égales, et trois grenouilles en papier : Pistache, Réglisse et Myrtille",
    f"Points P à {nP}/{D}, R à {nR}/{D} et M à {nM}/{D} sur la demi-droite graduée en {O} ; {D}/{D} = 1 et {2 * D}/{D} = 2",
    f"Accolades sur la demi-droite : {nR}/{D} = 1 + {rR}/{D} et {nM}/{D} = 2 + {rM}/{D} ; 1 < {nR}/{D} < 2 et 2 < {nM}/{D} < 3",
    f"Un saut de R à M sur la demi-droite : {ECART} {O}, {nM}/{D} {MOINS} {nR}/{D} = {ECART}/{D} ; {nP}/{D} < {nR}/{D} < {nM}/{D}",
    f"Le potager de l’école : un rectangle de {R} rangées de {C} parcelles, soit {T} parcelles égales, encore vides",
    f"Deux fois le potager : en {C} colonnes égales de {R} parcelles, une colonne est un quart, 1/{dT} = {nT}/{T} ; en {R} rangées égales de {C} parcelles, "
    f"une rangée est un tiers, 1/{dC} = {nC}/{T}",
    f"Un plan du potager : une colonne de {nT} parcelles de tomates et un carré de {nC} parcelles de carottes ; {nT}/{T} + {nC}/{T} = {PL}/{T}",
    f"Les {S} parcelles qui restent sont pour les salades : {T}/{T} {MOINS} {PL}/{T} = {S}/{T} ; " + " < ".join(f"{n}/{T}" for _, n in CULT),
    "Aperçu : exercices corrigés sur les fractions en CM1, lire, comparer à la moitié, placer sur une demi-droite, additionner et ranger",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 20, f"calculs des textes alternatifs lus : {texte_stats}")
NOMS = ["drapeaux-des-trois-equipes-en-bandes", "trois-quarts-deux-sixiemes-trois-cinquiemes", "comparer-trois-drapeaux-a-la-moitie",
        "parties-blanches-un-quart-quatre-sixiemes-deux-cinquiemes", "demi-droite-graduee-en-cinquiemes-de-0-a-3", f"placer-{nP}-{D}-{nR}-{D}-et-{nM}-{D}",
        f"encadrer-{nR}-{D}-et-{nM}-{D}-entre-deux-entiers", f"de-{nR}-{D}-a-{nM}-{D}-{LETTRES_N[ECART]}-{O.replace('è', 'e')}", f"potager-de-{T}-parcelles",
        "un-quart-et-un-tiers-du-potager", f"tomates-et-carottes-{PL}-douziemes", f"salades-{S}-douziemes", "carte-exercices-fractions-cm1"]
ok([f_["nom"] for f_ in figs] == NOMS, f"noms des images (nombres dans les noms) : {[f_['nom'] for f_ in figs]}")
ok(mots(k1, n1) == "trois quarts" and mots(k2, n2) == "deux sixièmes" and mots(k3, n3) == "trois cinquièmes"
   and (mots(n1 - k1, n1), mots(n2 - k2, n2), mots(n3 - k3, n3)) == ("un quart", "quatre sixièmes", "deux cinquièmes"), "noms des images de l’exercice 1")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 1, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm1/decouvrir-les-fractions", "cm1/utiliser-les-fractions"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM1)")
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
        autre_txt = fichier.read_text(encoding="utf-8")
        retour = json.loads(autre_txt.split("---")[1])
        ok("exercices-corriges/fractions-cm1" in retour.get("liees", []), f"lien retour absent : {chemin}")
        ok("/ressources-gratuites/exercices-corriges/fractions-cm1/" in autre_txt, f"lien retour sans lien dans le texte : {chemin}")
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
    for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", f_):
        ok(int(b_) <= 20, f"dénominateur au-delà du programme de CM1 : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.search(r"\{,\}|\d,\d", CORPS), "pas de nombre décimal dans une page de fractions de CM1")

# lettres seules ($P$, $R$, $M$) : celles de l'exercice 2 seulement
morceaux_l = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)
ok(set(re.findall(r"\$([A-Za-z])\$", morceaux_l[2])) == {"P", "R", "M"} and not re.findall(r"\$([A-Za-z])\$", morceaux_l[1] + morceaux_l[3]), "lettres seules : P, R, M dans l’exercice 2")

# FAQ : exemples justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 8, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Le dénominateur donne le nom des parts : demis, tiers, quarts, puis cinquièmes, sixièmes, et ainsi de suite\. Le numérateur dit combien de parts on prend : "
    r"(\d+)/(\d+) se lit « (\w+) (\w+) »\.",
    r"On compare le numérateur et le dénominateur : (\d+)/(\d+) est plus grande que 1 car \1 > \2, (\d+)/(\d+) est plus petite que 1 car \3 < \4, et (\d+)/(\d+) = 1\.",
    r"On regarde en combien de parts l’unité est partagée, puis on compte les parts depuis 0\. Pour (\d+)/(\d+), l’unité est partagée en \2 : (\d+)/\2 = (\d+), "
    r"puis on avance encore de (\d+) (\w+)\.",
    r"On cherche combien de fois le dénominateur tient dans le numérateur : (\d+)/(\d+) = (\d+)/\2 \+ (\d+)/\2 = (\d+) \+ \4/\2, car \1 = \2 × \5 \+ \4\.",
    r"On ajoute les numérateurs et on garde le dénominateur : (\d+)/(\d+) \+ (\d+)/\2 = (\d+)/\2\. On n’ajoute jamais les dénominateurs, car la taille des parts ne change pas\.",
    r"On compare les numérateurs : (\d+)/(\d+) < (\d+)/\2 car \1 < \3\. Les parts ont la même taille, donc la fraction qui en compte le plus est la plus grande\.",
]
# exemples choisis (absents des chapitres de CM1 et des pages liées) : un changement de nombre est une erreur
EXEMPLES_FAQ = [["8", "9", "huit", "neuvièmes"], ["9", "7", "3", "11", "11", "11"], ["19", "8", "16", "2", "3", "huitièmes"], ["17", "3", "15", "2", "5"],
                ["2", "11", "6", "8"], ["2", "10", "5"]]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
    ok(m_ is not None and list(m_.groups()) == EXEMPLES_FAQ[k_], f"FAQ : exemples de la réponse {k_ + 1} changés")
if all(lu):
    a_, b_, mot_a, mot_b = lu[0].groups()
    ok(LETTRES_N.get(int(a_)) == mot_a and ORD.get(int(b_)) == mot_b and int(a_) < int(b_), "FAQ 1 : lecture de la fraction")
    a_, b_, c_, d_, e_, f_ = (int(x) for x in lu[1].groups())
    ok(a_ > b_ and c_ < d_ and e_ == f_, "FAQ 2 : comparaisons à 1")
    a_, b_, c_, q_, r_ = (int(x) for x in lu[2].groups()[:5])
    ok(c_ == q_ * b_ and a_ == c_ + r_ and 0 < r_ < b_ and lu[2].group(6) == ORD[b_], "FAQ 3 : placement")
    a_, b_, c_, r_, q_ = (int(x) for x in lu[3].groups())
    ok(c_ == b_ * q_ and a_ == c_ + r_ and 0 < r_ < b_, "FAQ 4 : entier plus fraction")
    a_, b_, c_, s_ = (int(x) for x in lu[4].groups())
    ok(a_ + c_ == s_, "FAQ 5 : addition")
    a_, b_, c_ = (int(x) for x in lu[5].groups())
    ok(a_ < c_, "FAQ 6 : comparaison")
    FAQ_FR = re.findall(r"(\d+)/(\d+)", faq)
    for a_, b_ in FAQ_FR:
        ok(fr(a_, b_) not in CORPS or (a_, b_) in (("1", "4"),), f"exemple de la FAQ repris dans la page : {a_}/{b_}")


# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM1 de la plateforme
def present(propre, texte):
    if isinstance(propre, tuple):
        a_, b_ = propre
        return re.search(rf"\\d?frac\{{{a_}\}}\{{{b_}\}}|(?<![\d,/]){a_}/{b_}(?![\d/])", texte) is not None
    return propre in texte


CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("317_decouvrir-les-fractions", "318_utiliser-les-fractions"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["drapeau", "Aigles", "Dauphins", "grenouille", "Pistache", "Réglisse", "Myrtille", "potager", "parcelle", (nR, D), (nM, D), (PL, T), (2, 7), (8, 7), (11, 10)]
PROPRES += [(int(a_), int(b_)) for a_, b_ in re.findall(r"(\d+)/(\d+)", faq) if (a_, b_) not in (("16", "8"), ("15", "3"), ("11", "11"), ("2", "3"))]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not present(propre, autre), f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
for phrase, quoi in (
        (r"Dans $\dfrac{2}{7}$, le dénominateur $7$ dit en combien de parts égales on partage l’unité, et le numérateur $2$ combien de parts on prend.", "rappel : fraction"),
        (r"Une fraction est égale à $1$ quand son numérateur et son dénominateur sont égaux, comme $\dfrac{10}{10} = 1$ ; elle est plus grande que $1$ quand son numérateur "
         r"est le plus grand, comme $\dfrac{11}{10} > 1$.", "rappel : comparer à 1"),
        (r"Pour ajouter deux fractions de même dénominateur, on ajoute les numérateurs et on garde le dénominateur : $\dfrac{2}{7} + \dfrac{6}{7} = \dfrac{8}{7}$.", "rappel : addition")):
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
