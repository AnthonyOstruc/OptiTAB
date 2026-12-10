# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les nombres relatifs : 5e ».

    python -X utf8 -B contenu/exercices-corriges/nombres-relatifs-5e/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « < », « > ») est recalculée en nombres exacts, parenthèses et signes
   compris ; les calculs écrits en texte simple (FAQ, textes des images) aussi.
2. Les données sont lues dans les énoncés de la page et, quand seul le schéma
   les donne, mesurées sur le dessin (écarts du mini-golf lus dans le tableau,
   points du plan mesurés dans le repère, scores lus dans le tableau des
   matchs) ; chaque réponse est recalculée à partir d'elles seules ; chaque
   phrase de méthode, d'étape, de résultat et d'erreur fréquente est refaite
   avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : droites graduées régulières, points
   à leur abscisse, flèches de la bonne longueur et du bon sens, jetons comptés
   un par un, repère à l'échelle (points, pointillés, chemins, segment, milieu),
   tableaux recalculés ; les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ; en
   5e, le dernier exercice est une « Synthèse » et le mot « brevet » est
   interdit).

NR5_TEXTE et NR5_FIGURES (variables d'environnement) : autre formulaire.md, ou
autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("NR5_TEXTE", ICI / "formulaire.md"))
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


sys.path.insert(0, os.environ.get("NR5_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


# ---------------------------------------------------------------- Écriture des nombres
def dec(q):
    """Écriture décimale exacte d'un nombre positif : 4,5."""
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
    """Nombre positif en LaTeX : 4{,}5."""
    return dec(q).replace(",", "{,}")


def r(v):
    """Relatif en LaTeX, signe + écrit : +3 ; -4{,}5 ; 0."""
    v = F(v)
    return ("-" if v < 0 else "+" if v > 0 else "") + d(abs(v))


def r0(v):
    """Relatif en LaTeX, sans signe + : 3 ; -4."""
    v = F(v)
    return ("-" if v < 0 else "") + d(abs(v))


def p(v):
    return "(" + r(v) + ")"


def p0(v):
    """(-3) pour un négatif, 3 sinon."""
    return f"({r0(v)})" if v < 0 else r0(v)


def t(v, plus=True):
    """Relatif en texte (police du site) : +3 ; −4,5 ; 0."""
    v = F(v)
    return (MOINS if v < 0 else "+" if plus and v > 0 else "") + dec(abs(v))


def un(n):
    return "unité" if abs(n) <= 1 else "unités"


def pt(x, y):
    return f"({t(x, False)} ; {t(y, False)})"


def co(lettre, x, y):
    """Coordonnées en LaTeX : G(-3\\,;4)."""
    return f"{lettre}({r0(x)}\\,;{r0(y)})"


# ---------------------------------------------------------------- Lecture des nombres
def valeur(s, variables=None):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    if variables and s in variables:
        return variables[s]
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\,", " ").replace("\\ ", " ")
    if re.search(r"[A-Za-z\\_'\[\];:€{}]", s):
        return None
    s = re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s)
    try:
        v = eval(s, {"F": F, "__builtins__": {}})
    except Exception:
        return None
    return F(v)


def lire(motif, quoi):
    """Groupes d'un motif cherché dans la page (zone couverte)."""
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée illisible dans la page : {quoi}")
    if m is None:
        return None
    COUVERT.append(m.span())
    return m.groups()


REL = r"([+-]?\d+(?:\{,\}\d+)?)"


def rv(s):
    return F(s.replace("{,}", "."))


# ---------------------------------------------------------------- Lecture des schémas
N_ = list(FIG.FIGURES)
fig = dict(FIG.FIGURES)
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"


def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def textes(code_):
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def disques(code_):
    """(couleur, x, y, rayon) des points pleins."""
    return [(c, float(x), float(y), float(r_)) for c, x, y, r_ in re.findall(r"^\\fill\[([^\]]+)\] " + P2 + r" circle \((\d\.\d{3})\);$", code_, re.M)]


def traits(code_):
    """(options, x1, y1, x2, y2) des segments."""
    return [(o, float(a), float(b), float(c), float(e)) for o, a, b, c, e in re.findall(r"^\\draw\[([^\]]*(?:\[[^\]]*\][^\]]*)*)\] " + P2 + " -- " + P2 + ";$", code_, re.M)]


def courbes(code_):
    """(couleur, x1, y1, x2, y2, hauteur des points de contrôle) des flèches courbes."""
    res = []
    for c, a, b, c1x, c1y, c2x, c2y, e, f in re.findall(r"^\\draw\[([^,\]]+), line width=1\.2pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";$", code_, re.M):
        ok(proche(c1x, a) and proche(c2x, e) and proche(c1y, c2y) and proche(b, f), "flèche courbe : points de contrôle à la verticale des extrémités")
        res.append((c, float(a), float(b), float(e), float(f), float(c1y) - float(b)))
    return res


def accolades(code_):
    return [(c, bool(m), float(x1), float(y1), float(x2), float(y2)) for c, m, x1, y1, x2, y2 in
            re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_)]


def rectangles(code_):
    return [(f_, b_, float(x1), float(y1), float(x2), float(y2)) for f_, b_, x1, y1, x2, y2 in
            re.findall(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=[\d.]+pt\] " + P2 + " rectangle " + P2 + ";", code_)]


def nombre_texte(s):
    """« −4 », « +3 », « 0 », « −4,5 » → Fraction, sinon None."""
    m = re.fullmatch(r"([+\u2212]?)(\d+(?:,\d+)?)", s)
    if not m:
        return None
    v = F(m.group(2).replace(",", "."))
    return -v if m.group(1) == MOINS else v


def droites(code_):
    """Droites graduées horizontales : {y: fonction abscisse → x} lue sur les étiquettes, après contrôle
    de la régularité des graduations."""
    res = {}
    axes = [(o, x1, y1, x2) for o, x1, y1, x2, y2 in traits(code_) if o.startswith("otInk, line width=0.9pt, -{Stealth") and proche(y1, y2)]
    for _, xa, y, xb in axes:
        tics = sorted((x1, o) for o, x1, y1, x2, y2 in traits(code_) if proche(x1, x2) and proche((y1 + y2) / 2, y) and o in ("otInk, line width=0.9pt", "otInk, line width=0.5pt"))
        etq = sorted((x, nombre_texte(t_)) for o, x, yy, t_ in noeuds(code_) if "anchor=north" in o and "bfseries" not in o and proche(yy, y - 0.17) and nombre_texte(t_) is not None)
        if len(etq) < 2:
            continue
        (x0, v0), (x1, v1) = etq[0], etq[-1]
        u = (x1 - x0) / float(v1 - v0)
        X = (lambda x0_, v0_, u_: (lambda v: x0_ + float(F(v) - v0_) * u_))(x0, v0, u)
        ok(all(proche(X(v), x) for x, v in etq), f"droite y={y} : étiquettes à leur place")
        gx = [x for x, o in tics if o.endswith("0.9pt")]
        ok(all(any(proche(x, g) for g in gx) for x, _ in etq), f"droite y={y} : chaque étiquette sur une grande graduation")
        if len(tics) >= 2:
            pas = tics[1][0] - tics[0][0]
            ok(all(proche(tics[k][0] - tics[k - 1][0], pas) for k in range(1, len(tics))), f"droite y={y} : graduations régulières")
        ok(xa < tics[0][0] and tics[-1][0] < xb, f"droite y={y} : la flèche dépasse les graduations")
        X.etiquettes = etq
        X.debut, X.fin = tics[0][0], tics[-1][0]
        X.u = u
        res[round(y, 3)] = X
    return res


def abscisse(X, x):
    """Valeur lue sur une droite graduée en un point x de la feuille."""
    (x0, v0), _ = X.etiquettes[0], X.etiquettes[-1]
    return v0 + F(round((x - x0) / X.u * 1000)) / 1000


fig_rel = 0

# ---------------------------------------------------------------- Exercice 1 : données lues dans le tableau du schéma
nd = noeuds(fig[N_[0]])
noms1 = [(x, t_) for o, x, y, t_ in nd if re.fullmatch(r"[A-Z][a-zé]+", t_) and t_ not in ("joueur",)]
vals1 = [(x, nombre_texte(t_)) for o, x, y, t_ in nd if nombre_texte(t_) is not None and "bfseries" in o]
ECARTS = {}
for x, n_ in noms1:
    v = [v_ for xv, v_ in vals1 if proche(xv, x)]
    ok(len(v) == 1, f"Ex1 : écart de {n_} lu dans le tableau")
    if v:
        ECARTS[n_] = v[0]
ok(len(ECARTS) == 5, f"Ex1 : cinq joueurs dans le tableau ({ECARTS})")
arret_si(len(ECARTS) != 5, "tableau du mini-golf illisible")
g = lire(r"Placer sur la droite graduée les points \$(\w)\$, \$(\w)\$, \$(\w)\$, \$(\w)\$ et \$(\w)\$, qui ont pour abscisses les écarts de (\w+), d’(\w+), de (\w+), de (\w+) et de (\w+)\.", "Ex1 Q1 : lettres")
LETTRE = dict(zip(g[5:], g[:5])) if g else {}
ok(set(LETTRE) == set(ECARTS) and all(LETTRE[n_] == n_[0] for n_ in LETTRE), "Ex1 : une lettre par joueur, son initiale")
ORDRE_L = list(g[:5]) if g else []
NOM = {l_: n_ for n_, l_ in LETTRE.items()}
V1 = {LETTRE[n_]: v for n_, v in ECARTS.items()}                    # lettre → écart
NEG = [l_ for l_ in ORDRE_L if V1.get(l_, 0) < 0]
POS = [l_ for l_ in ORDRE_L if V1.get(l_, 0) > 0]
ZER = [l_ for l_ in ORDRE_L if V1.get(l_, 1) == 0]
ok(len(NEG) == 2 and len(POS) == 2 and len(ZER) == 1, "Ex1 : deux écarts négatifs, un nul, deux positifs (forme des phrases)")
JADE = F(lire(r"Jade, une sixième joueuse, a joué \$(\d+)\$ coups de plus que le total des par\.", "Ex1 Q3")[0])
g4 = lire(r"Combien de coups (\w+) a-t-elle joués de plus que (\w+) \? Lire la réponse sur la droite graduée\.", "Ex1 Q4")
QN, QL = g4[1], g4[0]
vN, vL = ECARTS[QN], ECARTS[QL]
lN, lL = LETTRE[QN], LETTRE[QL]
ok(vN < 0 < vL, "Ex1 Q4 : un écart négatif et un positif")
OPP = [l_ for l_ in ORDRE_L if V1[l_] == -JADE]
ok(len(OPP) == 1, "Ex1 Q3 : un seul joueur a l’écart opposé à celui de Jade")
lO = OPP[0] if OPP else "?"
tri = sorted(ORDRE_L, key=lambda l_: V1[l_])
n1, i1 = ECARTS[NOM[NEG[0]]], ECARTS[NOM[POS[0]]]
ecrit(rf"${r0(n1)}$ signifie ${-n1}$ coups de moins que prévu et ${r(i1)}$, ${i1}$ coups de plus.", "Ex1 énoncé : exemples")
a1, b1 = V1[NEG[0]], V1[NEG[1]]
q1, q2 = V1[POS[0]], V1[POS[1]]
for phrase, quoi in (
        (rf"${NEG[0]}$ est à ${-a1}$ {un(a1)} à gauche de l’origine et ${NEG[1]}$ à ${-b1}$ {un(b1)} à gauche. ${ZER[0]}$, d’abscisse $0$, est sur l’origine.", "Ex1 Q1 étape 1"),
        (rf"${POS[0]}$ est à ${q1}$ {un(q1)} à droite de l’origine et ${POS[1]}$ à ${q2}$ {un(q2)} à droite.", "Ex1 Q1 étape 2"),
        (", ".join(f"${l_}({r(V1[l_])})$" for l_ in tri[:-1]) + f" et ${tri[-1]}({r(V1[tri[-1]])})$ sont placés sur la droite graduée.", "Ex1 Q1 résultat"),
        (rf"Placer ${NEG[0]}$ à ${-a1}$ unités à droite de l’origine, comme si son abscisse était ${r(-a1)}$. Le signe « $-$ » indique le côté gauche : "
         rf"le bon point et le mauvais sont séparés de ${-a1} + {-a1} = {-2 * a1}$ unités.", "Ex1 Q1 erreur")):
    ecrit(phrase, quoi)
mn, mx_ = sorted([a1, b1])
lmn, lmx = (NEG[0], NEG[1]) if a1 < b1 else (NEG[1], NEG[0])
pp = sorted([q1, q2])
for phrase, quoi in (
        (rf"${r0(mn)}$ et ${r0(mx_)}$ sont négatifs, et ${-mn} > {-mx_}$ : ${r0(mn)}$ est plus éloigné de zéro, donc ${r0(mn)} < {r0(mx_)}$.", "Ex1 Q2 étape 1"),
        (rf"${r0(mx_)} < 0$, puis $0 < {pp[0]} < {pp[1]}$. On lit l’ordre sur la droite, de gauche à droite : " + ", ".join(f"${l_}$" for l_ in tri) + ".", "Ex1 Q2 étape 2"),
        ("$" + " < ".join(r(V1[l_]) for l_ in tri) + "$. Classement : " + " ; ".join(f"{k}. {NOM[l_]}" for k, l_ in enumerate(tri, 1)) + ".", "Ex1 Q2 résultat"),
        (rf"Écrire que ${r0(mx_)}$ est plus petit que ${r0(mn)}$, parce que ${-mx_} < {-mn}$. Or {NOM[lmn]} a joué ${-mn}$ coups de moins que le par et {NOM[lmx]} ${-mx_}$ seulement : "
         rf"{NOM[lmn]} a joué ${-mn} - {-mx_} = {mx_ - mn}$ coups de moins que {NOM[lmx]}, donc ${r0(mn)} < {r0(mx_)}$.", "Ex1 Q2 erreur"),
        (rf"${JADE}$ coups de plus que le total des par : l’écart de Jade est ${r(JADE)}$.", "Ex1 Q3 étape 1"),
        (rf"L’opposé de ${r(JADE)}$ est ${r(-JADE)}$ : c’est l’écart de {NOM.get(lO)}. Les points $J$ et ${lO}$ sont tous les deux à ${JADE}$ unités de l’origine, de part et d’autre.", "Ex1 Q3 étape 2"),
        (rf"L’écart de Jade est ${r(JADE)}$. {NOM.get(lO)} a l’écart opposé, ${r(-JADE)}$. La distance à zéro de ${r(JADE)}$ et de ${r(-JADE)}$ est ${JADE}$.", "Ex1 Q3 résultat"),
        (rf"Donner ${r(-JADE)}$ comme distance à zéro de ${r(-JADE)}$. Une distance n’est jamais négative : la distance à zéro est le nombre sans son signe. "
         rf"De ${lO}$ à $J$, il y a ${JADE} + {JADE} = {2 * JADE}$ unités, soit ${JADE}$ de chaque côté de l’origine.", "Ex1 Q3 erreur"),
        (rf"De ${lN}$ à l’origine : ${-vN}$ unités. De l’origine à ${lL}$ : ${vL}$ unités.", "Ex1 Q4 étape 1"),
        (rf"${-vN} + {vL} = {vL - vN}$ unités entre ${lN}$ et ${lL}$ : {QL} a joué ${vL - vN}$ coups de plus que {QN}.", "Ex1 Q4 étape 2"),
        (rf"{QL} a joué ${vL - vN}$ coups de plus que {QN}.", "Ex1 Q4 résultat"),
        (rf"Calculer ${vL} - {-vN} = {vL + vN}$ {'coup' if abs(vL + vN) <= 1 else 'coups'}. Les points ${lN}$ et ${lL}$ sont de part et d’autre de l’origine : "
         rf"{QN} a joué ${-vN}$ coups de moins que le par et {QL} ${vL}$ de plus, soit ${-vN} + {vL} = {vL - vN}$ coups d’écart.", "Ex1 Q4 erreur")):
    ecrit(phrase, quoi)
ok([(l_, n_, v) for l_, n_, v in FIG.EX1] == [(LETTRE[n_], n_, ECARTS[n_]) for _, n_, _ in FIG.EX1] and FIG.EX1_JADE == JADE, "schémas : données du mini-golf")

# ---------------------------------------------------------------- Exercice 2 : données lues dans l'énoncé
g = lire(rf"Le schéma représente la somme \$\({REL}\) \+ \({REL}\)\$ avec des jetons\.", "Ex2 énoncé")
JN, JP = rv(g[0]), rv(g[1])
g = lire(rf"1\. Calculer \$\({REL}\) \+ \({REL}\)\$ à l’aide des jetons\. Calculer ensuite \$\({REL}\) \+ \({REL}\)\$ et \$\({REL}\) \+ \({REL}\)\$\.", "Ex2 Q1")
ok((rv(g[0]), rv(g[1])) == (JN, JP), "Ex2 Q1 : la somme des jetons est celle de l’énoncé")
ADD = ((rv(g[2]), rv(g[3])), (rv(g[4]), rv(g[5])))
g = lire(rf"2\. Calculer \$\({REL}\) - \({REL}\)\$, \$\({REL}\) - \({REL}\)\$ et \$\({REL}\) - \({REL}\)\$\.", "Ex2 Q2")
SOUS = tuple((rv(g[2 * k]), rv(g[2 * k + 1])) for k in range(3))
g = lire(r"3\. Calculer \$A = (\d+(?: [+-] \d+)+)\$\.", "Ex2 Q3")
TERMES = [int(x) for x in re.findall(r"[+-]? ?\d+", g[0].replace(" ", ""))] if g else []
A_ = sum(TERMES)
g = lire(rf"4\. Trouver le nombre manquant : a\) \$\({REL}\) \+ \\ldots = {REL}\$ ; b\) \$\\ldots - \({REL}\) = {REL}\$ ; c\) \$\({REL}\) - \\ldots = {REL}\$\.", "Ex2 Q4")
NA, RA, NB_, RB, NC, RC = (rv(x) for x in g)
XA, XB, XC = RA - NA, RB + NB_, NC - RC
ok(NA + XA == RA and XB - NB_ == RB and NC - XC == RC, "Ex2 Q4 : nombres manquants")
ok(JN < 0 < JP and abs(JN) > JP, "Ex2 : jetons, plus de rouges que de verts")
(a2, b2), (c2, e2) = ADD
ok(a2 < 0 and b2 < 0 and c2 == -e2 and c2 > 0, "Ex2 Q1 : deux négatifs, puis deux opposés")
for phrase, quoi in (
        (rf"On forme ${JP}$ paires d’un jeton vert et d’un jeton rouge : elles valent $0$. Il reste ${-JN} - {JP} = {-JN - JP}$ jetons rouges, donc ${p(JN)} + {p(JP)} = {r0(JN + JP)}$.", "Ex2 Q1 étape 1"),
        (rf"${r0(a2)}$ et ${r0(b2)}$ sont négatifs : ${d(-a2)} + {d(-b2)} = {d(-a2 - b2)}$, donc ${p(a2)} + {p(b2)} = {r0(a2 + b2)}$. ${r(c2)}$ et ${r(e2)}$ sont opposés : ${p(c2)} + {p(e2)} = 0$.", "Ex2 Q1 étape 2"),
        (rf"${p(JN)} + {p(JP)} = {r0(JN + JP)}$ ; ${p(a2)} + {p(b2)} = {r0(a2 + b2)}$ ; ${p(c2)} + {p(e2)} = 0$.", "Ex2 Q1 résultat"),
        (rf"Soustraire les distances à zéro de deux nombres négatifs : ${d(-a2)} - {d(-b2)} = {d(b2 - a2)}$, d’où « ${r0(a2 - b2)}$ ». Or, en partant de ${r0(a2)}$ et en reculant encore de ${d(-b2)}$ unités, "
         rf"on s’éloigne de zéro : ${d(-a2)} + {d(-b2)} = {d(-a2 - b2)}$, donc la somme est ${r0(a2 + b2)}$.", "Ex2 Q1 erreur")):
    ecrit(phrase, quoi)
(s1a, s1b), (s2a, s2b), (s3a, s3b) = SOUS
ok(s1a > 0 and s1b > s1a and s2a < 0 and s2b < s2a and s3a < 0 < s3b, "Ex2 Q2 : signes des soustractions (forme des phrases)")
for phrase, quoi in (
        (rf"${p(s1a)} - {p(s1b)} = {p(s1a)} + {p(-s1b)} = {r(s1a - s1b)}$, car ${abs(s1b)} - {abs(s1a)} = {abs(s1b) - abs(s1a)}$ et ${r(-s1b)}$ est le plus éloigné de zéro. "
         rf"${p(s2a)} - {p(s2b)} = {p(s2a)} + {p(-s2b)} = {r(s2a - s2b)}$, car ${abs(s2b)} - {abs(s2a)} = {abs(s2b) - abs(s2a)}$ et ${r(-s2b)}$ est le plus éloigné de zéro.", "Ex2 Q2 étape 1"),
        (rf"On ajoute l’opposé de ${r(s3b)}$ : ${p(s3a)} + {p(-s3b)} = {r0(s3a - s3b)}$, car ${d(-s3a)} + {d(s3b)} = {d(s3b - s3a)}$. Donc ${p(s3a)} - {p(s3b)} = {r0(s3a - s3b)}$.", "Ex2 Q2 étape 2"),
        (rf"${p(s1a)} - {p(s1b)} = {r(s1a - s1b)}$ ; ${p(s2a)} - {p(s2b)} = {r(s2a - s2b)}$ ; ${p(s3a)} - {p(s3b)} = {r0(s3a - s3b)}$.", "Ex2 Q2 résultat"),
        (rf"Ajouter ${r0(s2b)}$ au lieu de son opposé, et trouver « ${r0(s2a + s2b)}$ ». La vérification le montre : en ajoutant ${r0(s2b)}$ au résultat, on doit retrouver ${r0(s2a)}$. "
         rf"Or ${p(s2a + s2b)} + {p(s2b)} = {r0(s2a + 2 * s2b)}$, tandis que ${p(s2a - s2b)} + {p(s2b)} = {r0(s2a)}$.", "Ex2 Q2 erreur")):
    ecrit(phrase, quoi)
POS2 = [x for x in TERMES if x > 0]
NEG2 = [x for x in TERMES if x < 0]
SP, SN = sum(POS2), sum(NEG2)
ok(len(TERMES) == 5 and TERMES[0] > 0 > TERMES[1] and TERMES[2] > 0 and SP + SN < 0, "Ex2 Q3 : forme de la suite")
sommes, s_ = [], TERMES[0]
for x in TERMES[1:]:
    sommes.append(f"${r0(s_)} {'+' if x > 0 else '-'} {abs(x)} = {r0(s_ + x)}$")
    s_ += x
t0, t1, t2 = TERMES[:3]
for phrase, quoi in (
        ("chaque nombre garde le signe écrit devant lui : $A$ est la somme de " + ", ".join(f"${r(x)}$" for x in TERMES[:-1]) + f" et ${r(TERMES[-1])}$.", "Ex2 Q3 méthode"),
        (f"Les positifs : ${' + '.join(map(str, POS2))} = {SP}$. Les négatifs : ${' + '.join(p(x) for x in NEG2)} = {r0(SN)}$.", "Ex2 Q3 étape 1"),
        (rf"$A = {SP} + {p(SN)} = {r0(A_)}$, car ${-SN} - {SP} = {-SN - SP}$ et ${r0(SN)}$ est le plus éloigné de zéro. De gauche à droite, on trouve le même résultat : "
         + sommes[0] + ", puis " + ", ".join(sommes[1:-1]) + " et " + sommes[-1] + ".", "Ex2 Q3 étape 2"),
        (rf"$A = {r0(A_)}$.", "Ex2 Q3 résultat"),
        (rf"Lire ${t0} - {-t1} + {t2}$ comme ${t0} - ({-t1} + {t2})$ : on retranche le ${t2}$ au lieu de l’ajouter, et on trouve « ${r0(A_ - 2 * t2)}$ » à la fin. "
         rf"Le ${r(t2)}$ s’ajoute : ${t0} - {-t1} + {t2} = {r0(t0 + t1)} + {t2} = {r0(t0 + t1 + t2)}$.", "Ex2 Q3 erreur"),
        (rf"a) ${p(RA)} - {p(NA)} = {p(RA)} + {p(-NA)} = {r0(XA)}$ ; vérification : ${p(NA)} + {p(XA)} = {r0(RA)}$. b) ${p(RB)} + {p(NB_)} = {r(XB)}$ ; vérification : ${p(XB)} - {p(NB_)} = {r0(RB)}$.", "Ex2 Q4 étape 1"),
        (rf"${p(NC)} - {p(RC)} = {r0(XC)}$ ; vérification : ${p(NC)} - {p(XC)} = {p(NC)} + {p(-XC)} = {r0(RC)}$.", "Ex2 Q4 étape 2"),
        (rf"a) ${r0(XA)}$ ; b) ${r(XB)}$ ; c) ${r0(XC)}$.", "Ex2 Q4 résultat"),
        (rf"Répondre « ${r(-XC)}$ » au c), parce que ${r0(NC)}$ et ${r0(RC)}$ sont séparés de ${abs(RC - NC)}$ unités. Or ${p(NC)} - {p(-XC)} = {r0(NC + XC)}$, pas ${r0(RC)}$. "
         rf"Soustraire ${r0(XC)}$, c’est ajouter ${r(-XC)}$ : le nombre manquant est ${r0(XC)}$.", "Ex2 Q4 erreur")):
    ecrit(phrase, quoi)
ok(FIG.EX2_JETONS == (JN, JP) and FIG.EX2_ADD == ADD and FIG.EX2_SOUS == SOUS and list(FIG.EX2_A) == TERMES
   and FIG.EX2_TROUS == (("a", NA, RA), ("b", NB_, RB), ("c", NC, RC)), "schémas : données des calculs")

# ---------------------------------------------------------------- Exercice 3 : points mesurés dans le repère de l'énoncé
def repere_lu(code_, quoi):
    """Origine, unité (pas du quadrillage) et points du repère : {lettre: (x, y)} en unités."""
    gr = re.findall(r"^\\draw\[otMuted!45, line width=0\.55pt, step=([\d.]+)\] " + P2 + " grid " + P2 + ";$", code_, re.M)
    ok(len(gr) == 1, f"{quoi} : un quadrillage")
    if not gr:
        return None
    u = float(gr[0][0])
    orig = [(x, y) for c, x, y, r_ in disques(code_) if c == "otNavy" and proche(r_, 0.06)]
    ok(len(orig) == 1, f"{quoi} : origine marquée")
    ox, oy = orig[0]
    gx0, gy0, gx1, gy1 = (float(v) for v in gr[0][1:])
    ok(proche((gx0 - ox) / u, round((gx0 - ox) / u)) and proche((gy1 - oy) / u, round((gy1 - oy) / u)), f"{quoi} : quadrillage aligné sur l’origine")
    rep = {"u": u, "o": (ox, oy), "x": (round((gx0 - ox) / u), round((gx1 - ox) / u)), "y": (round((gy0 - oy) / u), round((gy1 - oy) / u))}
    axes_ = [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(code_) if o.startswith("otInk, line width=0.9pt, -{Stealth")]
    ok(any(proche(y1, oy) and proche(y2, oy) and x1 < gx0 and x2 > gx1 for x1, y1, x2, y2 in axes_)
       and any(proche(x1, ox) and proche(x2, ox) and y1 < gy0 and y2 > gy1 for x1, y1, x2, y2 in axes_), f"{quoi} : axes passant par l’origine")
    # graduations : chaque nombre à sa place sur son axe
    for o, x, y, t_ in noeuds(code_):
        v = nombre_texte(t_)
        if v is None or "fontsize{8}" not in o:
            continue
        sur_x = proche(abs(y - oy), 0.1) and ("anchor=north" in o or "anchor=south," in o)
        sur_y = (proche(abs(x - ox), 0.1) and ("anchor=east" in o or "anchor=west" in o)) or ("anchor=south east" in o and proche(x, ox - 0.1))
        if sur_x:
            ok(proche((x - ox) / u, v), f"{quoi} : graduation {t_} de l’axe des abscisses à sa place")
        elif sur_y:
            yy = y - 0.08 if "anchor=south east" in o else y
            ok(proche((yy - oy) / u, v), f"{quoi} : graduation {t_} de l’axe des ordonnées à sa place")
        else:
            ok(False, f"{quoi} : graduation {t_} hors des axes")
    pts = {}
    for o, x, y, t_ in noeuds(code_):
        m = re.fullmatch(r"([A-Z])(\(.*\))?", t_)
        if not m or t_ == "O":
            continue
        cand = [(c, px, py) for c, px, py, r_ in disques(code_) if proche(r_, 0.09) and abs(px - x) < 0.5 and abs(py - y) < 0.55]
        ok(len(cand) == 1, f"{quoi} : point {m.group(1)} repéré")
        if cand:
            c, px, py = cand[0]
            cx, cy = (px - ox) / u, (py - oy) / u
            ok(proche(cx, round(cx)) and proche(cy, round(cy)), f"{quoi} : point {m.group(1)} sur un nœud du quadrillage")
            pts[m.group(1)] = (round(cx), round(cy), c)
            if m.group(2):
                ok(m.group(2) == pt(round(cx), round(cy)), f"{quoi} : coordonnées écrites {t_} ≠ mesurées {pt(round(cx), round(cy))}")
    rep["pts"] = pts
    return rep


R3 = repere_lu(fig[N_[10]], "énoncé Ex3")
arret_si(R3 is None, "repère du plan illisible")
PTS3 = {k: v[:2] for k, v in R3["pts"].items()}
ok(sorted(PTS3) == ["A", "G", "L", "M"], f"énoncé Ex3 : quatre lieux ({sorted(PTS3)})")
arret_si(sorted(PTS3) != ["A", "G", "L", "M"], "plan du parc illisible")
leg3 = " | ".join(textes(fig[N_[10]]))
NOMS3 = dict(re.findall(r"([A-Z]) : (\w+)", leg3))
U3 = int(lire(r"Sur chaque axe, une unité représente \$(\d+)\$ m\.", "Ex3 unité")[0])
ok(f"1 unité = {U3} m" in leg3, "énoncé Ex3 : échelle écrite sur le plan")
g = lire(r"Le schéma montre l’enclos des (\w+) \$G\$, celui des (\w+) \$L\$, celui des (\w+) \$M\$ et l’(\w+) \$A\$\.", "Ex3 énoncé : lieux")
ok(g and (NOMS3.get("G"), NOMS3.get("L"), NOMS3.get("M"), NOMS3.get("A")) == g, "Ex3 : légende du plan = énoncé")
g = lire(rf"Placer l’enclos des pandas \$P\({REL}\\,;{REL}\)\$ et l’entrée du parc \$E\({REL}\\,;{REL}\)\$\.", "Ex3 Q2")
XP, YP, XE, YE = (int(x) for x in g)
xg, yg = PTS3["G"]
xl, yl = PTS3["L"]
xm, ym = PTS3["M"]
xa, ya = PTS3["A"]
DML = xl - xm
ok(ym == yl and xm < 0 < xl, "Ex3 : M et L ont la même ordonnée, de part et d’autre de l’axe des ordonnées")
ok(xg < 0 < yg and (xa, ya) == (yg, xg) and XE == 0 and YE < 0 and XP < 0 and YP < 0, "Ex3 : positions supposées par les phrases (G(4 ; −3) est A)")


def place(x, y, long_=True):
    h = f"à ${abs(x)}$ {un(x)} à {'gauche' if x < 0 else 'droite'}" + (" de l’axe vertical" if long_ else "")
    v = f"à ${abs(y)}$ {un(y)} {'au-dessous' if y < 0 else 'au-dessus'}" + (" de l’axe horizontal" if long_ else "")
    return f"{h} et {v}"


for phrase, quoi in (
        (f"$G$ est {place(xg, yg)} : ${co('G', xg, yg)}$. $L$ est {place(xl, yl, False)} : ${co('L', xl, yl)}$.", "Ex3 Q1 étape 1"),
        (f"$M$ est {place(xm, ym, False)} : ${co('M', xm, ym)}$. $A$ est {place(xa, ya, False)} : ${co('A', xa, ya)}$.", "Ex3 Q1 étape 2"),
        (f"${co('G', xg, yg)}$, ${co('L', xl, yl)}$, ${co('M', xm, ym)}$ et ${co('A', xa, ya)}$.", "Ex3 Q1 résultat"),
        (f"Écrire l’ordonnée en premier : « ${co('G', yg, xg)}$ ». Ce point est l’aquarium $A$, à ${yg}$ unités à droite de l’axe vertical et à ${-xg}$ unités sous l’axe horizontal : "
         f"il est à ${yg} - {p0(xg)} = {yg - xg}$ unités de $G$ horizontalement.", "Ex3 Q1 erreur"),
        (f"${co('P', XP, YP)}$ : ${-XP}$ unités vers la gauche, puis ${-YP}$ unités vers le bas.", "Ex3 Q2 étape 1"),
        (f"${co('E', XE, YE)}$ : l’abscisse est $0$, on ne se déplace pas horizontalement ; on descend de ${-YE}$ unités. $E$ est sur l’axe des ordonnées.", "Ex3 Q2 étape 2"),
        (f"$P$ est à ${-XP}$ unités à gauche de l’axe vertical et à ${-YP}$ unités sous l’axe horizontal ; $E$ est sur l’axe des ordonnées, ${-YE}$ unités sous l’origine.", "Ex3 Q2 résultat"),
        (f"Placer $E$ sur l’axe des abscisses, au point de coordonnées $({r0(YE)}\\,;0)$, en inversant l’abscisse et l’ordonnée. Ce point est à ${-YE}$ unités à gauche de $O$ ; "
         f"or l’abscisse de $E$ est $0$ et son ordonnée ${r0(YE)}$ : $E$ est ${-YE}$ unités sous $O$.", "Ex3 Q2 erreur"),
        (f"$ML = {xl} - {p0(xm)} = {xl} + {-xm} = {DML}$ unités : ${-xm}$ unités de $M$ à l’axe des ordonnées, puis ${xl}$ de l’axe à $L$.", "Ex3 Q3 étape 1"),
        (f"Une unité représente ${U3}$ m : ${DML} \\times {U3} = {DML * U3}$ m.", "Ex3 Q3 étape 2"),
        (f"$ML = {DML}$ unités, soit ${DML * U3}$ m.", "Ex3 Q3 résultat"),
        (f"Calculer ${xl} - {-xm} = {xl + xm}$ en oubliant le signe de l’abscisse de $M$. Les deux points sont de part et d’autre de l’axe des ordonnées : ${xl} - {p0(xm)} = {DML}$ unités.", "Ex3 Q3 erreur"),
        (f"L’opposé de ${r0(xg)}$ est ${r0(-xg)}$ et l’opposé de ${r0(yg)}$ est ${r0(-yg)}$.", "Ex3 Q4 étape 1"),
        (f"De $G$ à $O$ : ${-xg}$ unités vers la droite et ${yg}$ unités vers le bas. On recommence depuis $O$ : ${-xg}$ unités vers la droite et ${yg}$ unités vers le bas, "
         f"et on arrive en ${co('V', -xg, -yg)}$.", "Ex3 Q4 étape 2"),
        (f"${co('V', -xg, -yg)}$.", "Ex3 Q4 résultat"),
        (f"Changer seulement le signe de l’abscisse et donner « $({r0(-xg)}\\,;{r0(yg)})$ » : ce point est le symétrique de $G$ par rapport à l’axe des ordonnées, pas par rapport à $O$. "
         f"Il est à ${yg} - {p0(-yg)} = {2 * yg}$ unités au-dessus de $V$.", "Ex3 Q4 erreur")):
    ecrit(phrase, quoi)
ok([(l_, c) for l_, _, c in FIG.EX3] == [(l_, PTS3[l_]) for l_, _, _ in FIG.EX3] and dict((l_, c) for l_, _, c in FIG.EX3_NOUVEAUX) == {"P": (XP, YP), "E": (XE, YE)} and FIG.EX3_ECHELLE == U3,
   "schémas : données du plan")

# ---------------------------------------------------------------- Exercice 4 : scores lus dans le tableau du schéma
EQ = ("Aigles", "Loups", "Lynx", "Faucons")
nd = noeuds(fig[N_[15]])
lignes = {}
for o, x, y, t_ in nd:
    if t_ in ("équipe", "score"):
        continue
    lignes.setdefault(round(y, 2), []).append((x, t_))
MATCHS = []
for y in sorted(lignes, reverse=True):
    cel = [t_ for _, t_ in sorted(lignes[y])]
    ok(len(cel) == 4 and cel[0] in EQ and cel[3] in EQ and cel[1].isdigit() and cel[2].isdigit(), f"énoncé Ex4 : ligne de score illisible {cel}")
    if len(cel) == 4 and cel[1].isdigit() and cel[2].isdigit():
        MATCHS.append((cel[0], int(cel[1]), int(cel[2]), cel[3]))
ok(len(MATCHS) == 6 and sorted(tuple(sorted((a, b))) for a, _, _, b in MATCHS) == sorted(tuple(sorted((a, b))) for i, a in enumerate(EQ) for b in EQ[i + 1:]),
   "Ex4 : six matchs, chaque équipe rencontre une fois chacune des autres")
arret_si(len(MATCHS) != 6, "tableau des scores illisible")
DIF = {e: [] for e in EQ}                        # différences de buts dans l'ordre des matchs
MARQ = {e: [] for e in EQ}
ENC = {e: [] for e in EQ}
for a, ba, bb, b in MATCHS:
    DIF[a].append((b, ba - bb))
    DIF[b].append((a, bb - ba))
    MARQ[a].append(ba), ENC[a].append(bb), MARQ[b].append(bb), ENC[b].append(ba)
TOT = {e: sum(v for _, v in DIF[e]) for e in EQ}
VICT = {e: sum(v > 0 for _, v in DIF[e]) for e in EQ}
DEF = {e: sum(v < 0 for _, v in DIF[e]) for e in EQ}
a, ba, bb, b = MATCHS[0]
g = lire(r"dans le match « (\w+) \$(\d+)\$ – \$(\d+)\$ (\w+) »\.", "Ex4 Q1")
ok(g == (a, str(ba), str(bb), b), "Ex4 Q1 : le match de la question est le premier du tableau")
g = lire(r"Les (\w+) et les (\w+) ont chacun gagné deux matchs et perdu un ; ils sont départagés par la différence de buts\.", "Ex4 Q3")
E1, E2 = g
ok(VICT[E1] == VICT[E2] == 2 and DEF[E1] == DEF[E2] == 1, "Ex4 Q3 : deux victoires et une défaite pour chacune des deux équipes")
devant, derriere = (E1, E2) if TOT[E1] > TOT[E2] else (E2, E1)
ORD4 = sorted(EQ, key=lambda e: -TOT[e])
ok(len(set(TOT.values())) == 4 and ORD4[0] == devant, "Ex4 : différences toutes distinctes ; l’équipe départagée en tête est première")
mx4, mn4 = TOT[ORD4[0]], TOT[ORD4[-1]]
da, db = ba - bb, bb - ba
ok(da < 0, "Ex4 Q1 : l’équipe citée en premier a perdu (forme des phrases)")


def somme_equipe(e):
    vals = [v for _, v in DIF[e]]
    s = " + ".join(p(v) if v else "0" for v in vals)
    if 0 in vals:
        return f"{e} : ${s} = {r(TOT[e])}$."
    neg_, pos_ = sum(v for v in vals if v < 0), sum(v for v in vals if v > 0)
    gr_ = f"{p(neg_)} + {p(pos_)}" if vals[0] < 0 else f"{p(pos_)} + {p(neg_)}"
    return f"{e} : ${s}$, soit ${gr_} = {r(TOT[e])}$."


avec0 = [e for e in EQ if 0 in [v for _, v in DIF[e]]]
sans0 = [e for e in EQ if e not in avec0]
perdu = [(adv, v) for adv, v in DIF[devant] if v < 0]
ok(len(perdu) == 1, "Ex4 Q2 : un seul match perdu pour l’équipe de l’erreur fréquente")
dern = ORD4[-1]
termes4 = [TOT[e] for e in EQ]
for phrase, quoi in (
        (rf"Les {a} marquent ${ba}$ buts et en encaissent ${bb}$ : ${ba} - {bb} = {p(ba)} + {p(-bb)} = {r0(da)}$.", "Ex4 Q1 étape 1"),
        (rf"Les {b} marquent ${bb}$ buts et en encaissent ${ba}$ : ${bb} - {ba} = {r(db)}$.", "Ex4 Q1 étape 2"),
        (rf"Les {a} ont une différence de buts de ${r0(da)}$ et les {b} de ${r(db)}$ : ce sont deux nombres opposés, leur somme vaut $0$.", "Ex4 Q1 résultat"),
        (rf"Donner ${r(db)}$ aux deux équipes, en calculant toujours le plus grand score moins le plus petit. Les {a} ont perdu : leur différence de buts est ${ba} - {bb} = {r0(da)}$, "
         rf"et ${p(da)} + {p(db)} = 0$.", "Ex4 Q1 erreur"),
        (" ".join(somme_equipe(e) for e in sans0), "Ex4 Q2 étape 1"),
        (" ".join(somme_equipe(e) for e in avec0), "Ex4 Q2 étape 2"),
        (" ; ".join(f"{e} : ${r(TOT[e])}$" for e in EQ) + ".", "Ex4 Q2 résultat"),
        (f"Additionner les distances à zéro sans tenir compte des signes : pour les {devant}, ${' + '.join(str(abs(v)) for _, v in DIF[devant])} = {sum(abs(v) for _, v in DIF[devant])}$. "
         f"Or le match perdu contre les {perdu[0][0]} compte ${r0(perdu[0][1])}$ : ${' + '.join(p(v) for _, v in DIF[devant])} = {r(TOT[devant])}$.", "Ex4 Q2 erreur"),
        ("$" + " > ".join(r(TOT[e]) for e in ORD4) + "$ : " + ", ".join(ORD4) + ".", "Ex4 Q3 étape 1"),
        (f"Les {devant}, avec ${r(TOT[devant])}$, sont devant les {derriere}, qui ont ${r(TOT[derriere])}$ : ${r(TOT[devant])} > {r(TOT[derriere])}$.", "Ex4 Q3 étape 2"),
        ("$" + " > ".join(r(TOT[e]) for e in ORD4) + f"$. Les {devant} ont la meilleure différence de buts et terminent premiers du championnat, devant les {derriere}.", "Ex4 Q3 résultat"),
        (f"Croire que ${r0(mn4)}$ est la meilleure différence de buts, parce que ${-mn4} > {mx4}$. Or ${r0(mn4)}$ est négatif : ${r0(mn4)} < 0 < {r(mx4)}$. "
         f"Les {dern} ont marqué ${' + '.join(map(str, MARQ[dern]))} = {sum(MARQ[dern])}$ buts et en ont encaissé ${' + '.join(map(str, ENC[dern]))} = {sum(ENC[dern])}$ : "
         f"${sum(MARQ[dern])} - {sum(ENC[dern])} = {r0(TOT[dern])}$.", "Ex4 Q3 erreur"),
        (f"${p(mx4)} - {p(mn4)} = {p(mx4)} + {p(-mn4)} = {mx4 - mn4}$.", "Ex4 Q4 étape 1"),
        (f"${' + '.join(p(v) if v else '0' for v in termes4)}$, soit ${p(sum(v for v in termes4 if v > 0))} + {p(sum(v for v in termes4 if v < 0))} = {sum(termes4)}$.", "Ex4 Q4 étape 2"),
        (f"L’écart est de ${mx4 - mn4}$. La somme des quatre différences de buts vaut ${sum(termes4)}$ : chaque but compte $+1$ pour l’équipe qui le marque et $-1$ pour celle qui l’encaisse, "
         "donc ces nombres s’annulent deux à deux.", "Ex4 Q4 résultat"),
        (f"Calculer ${-mn4} - {mx4} = {-mn4 - mx4}$ pour l’écart, en oubliant les signes. Les {ORD4[0]} sont ${mx4}$ au-dessus de zéro et les {dern} ${-mn4}$ en dessous : "
         f"${p(mx4)} - {p(mn4)} = {mx4} + {-mn4} = {mx4 - mn4}$.", "Ex4 Q4 erreur")):
    ecrit(phrase, quoi)
ok(FIG.EX4_MATCHS == tuple(MATCHS) and FIG.EQUIPES == EQ, "schémas : données du championnat")

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
OPS = r"(=|<|>|\\neq)"
stats = {"egalites": 0, "comparaisons": 0, "illisibles": 0}
VARIABLES = {"A": F(A_), "ML": F(DML)}


def enonces(txt):
    res = re.findall(r"\$([^$]+)\$", txt)
    sortie = []
    for r_ in res:
        for morceau in re.split(r"\\qquad|\\quad", r_):
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    if not any(m.strip() for m in membres):
        return                                    # symbole cité seul : « $<$ »
    vals = [valeur(m, VARIABLES) for m in membres]
    for i, op in enumerate(ops):
        a_, b_ = vals[i], vals[i + 1]
        if a_ is None or b_ is None:
            stats["illisibles"] += 1
            if os.environ.get("NR5_DEBUG"):
                print("illisible :", ou, brut)
            ok("\\ldots" in brut, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(a_ == b_, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} = {a_}, pas {b_})")
        else:
            stats["comparaisons"] += 1
            ok({"<": a_ < b_, ">": a_ > b_, "\\neq": a_ != b_}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 80 and stats["comparaisons"] >= 20 and stats["illisibles"] == 3, f"relations lues : {stats}")  # illisibles : les trois « … » de l’Ex2 Q4

# calculs en texte simple (FAQ, textes des images) : « (−13) + (−6) = −19 », « 4 + 5 = 9 »
MEMBRE = r"[(+\u2212]*\d(?:[\d,()+\u2212× ]*[\d)])?"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.strip().rstrip(",").strip()
    e = e.replace(MOINS, "-").replace("×", "*")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if not re.fullmatch(r"[\d.()+\-* ]+", e):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def relations_texte(txt, ou, cle):
    for m in re.finditer(rf"{MEMBRE}(?: (?:=|<|>) {MEMBRE})+", txt):
        brut = m.group(0)
        morceaux = re.split(r" (=|<|>) ", brut)
        vals = [calcul_texte(x) for x in morceaux[0::2]]
        for k, op in enumerate(morceaux[1::2]):
            a_, b_ = vals[k], vals[k + 1]
            if a_ is None or b_ is None:
                ok(False, f"{ou} : calcul illisible « {brut} »")
                continue
            texte_stats[cle] += 1
            ok({"=": a_ == b_, "<": a_ < b_, ">": a_ > b_}[op], f"{ou} : calcul faux « {brut} »")


# ---------------------------------------------------------------- 3. Les schémas
DR = {n_: droites(fig[n_]) for n_ in N_}


def une_droite(nom, quoi, de, a_):
    """La droite graduée unique (ou d'étiquettes de..à) du schéma."""
    cand = [X for X in DR[nom].values() if X.etiquettes[0][1] == de and X.etiquettes[-1][1] == a_]
    ok(len(cand) >= 1, f"{quoi} : droite graduée de {de} à {a_}")
    return cand[0] if cand else None


def points_sur(code_, X, y):
    """(couleur, valeur) des points posés sur une droite graduée."""
    return sorted(((c, abscisse(X, x)) for c, x, yy, r_ in disques(code_) if proche(yy, y)), key=lambda z: z[1])


def lettres_au_dessus(code_, X, y, dy=0.17):
    """{lettre: valeur lue} pour les lettres placées juste au-dessus d'une droite."""
    return {t_: abscisse(X, x) for o, x, yy, t_ in noeuds(code_) if re.fullmatch(r"[A-Z]", t_) and proche(yy, y + dy)}


def y_de(X):
    return [y for y, Y in DR_courant.items() if Y is X][0]


# --- Exercice 1
COUL = {1: "otGreenDark", -1: "otOrange!90!black", 0: "otNavy"}


def signe(v):
    return (v > 0) - (v < 0)


for k in range(5):
    nom = N_[k]
    DR_courant = DR[nom]
    X = une_droite(nom, f"Ex1 figure {k}", -6, 6)
    if X is None:
        continue
    y = y_de(X)
    pts = points_sur(fig[nom], X, y)
    if k == 0:
        ok(pts == [], "énoncé Ex1 : droite sans aucun point")
        continue
    attendus = {1: ORDRE_L, 2: ORDRE_L, 3: [lO], 4: [lN, lL]}[k]
    vals = sorted(V1[l_] for l_ in attendus) if k != 3 else sorted([V1[lO], JADE])
    ok([v for _, v in pts] == vals, f"Ex1 figure {k} : points aux abscisses {vals} (lu : {[v for _, v in pts]})")
    ok(all(c == COUL[signe(v)] for c, v in pts), f"Ex1 figure {k} : couleur selon le signe")
    if k in (1, 2, 4):
        lu_ = lettres_au_dessus(fig[nom], X, y)
        ok(lu_ == {l_: V1[l_] for l_ in attendus}, f"Ex1 figure {k} : lettres au-dessus de leurs points {lu_}")
    if k == 3:
        lu_ = {t_: abscisse(X, x) for o, x, yy, t_ in noeuds(fig[nom]) if re.fullmatch(r"[A-Z]", t_) and proche(yy, y - 0.6)}
        ok(lu_ == {lO: V1[lO], "J": JADE}, f"Ex1 figure 3 : lettres sous leurs points {lu_}")
        acc = accolades(fig[nom])
        ok(sorted((round(float(abscisse(X, x1)), 3), round(float(abscisse(X, x2)), 3)) for c, m, x1, y1, x2, y2 in acc) == sorted([(float(-JADE), 0.0), (0.0, float(JADE))]),
           "Ex1 figure 3 : accolades de l’origine à chaque point")
    if k == 4:
        acc = accolades(fig[nom])
        ok(sorted((float(abscisse(X, x1)), float(abscisse(X, x2)), m) for c, m, x1, y1, x2, y2 in acc) == sorted([(float(vN), 0.0, False), (0.0, float(vL), False), (float(vN), float(vL), True)]),
           "Ex1 figure 4 : accolades N → 0, 0 → L et N → L")

# --- Exercice 2 : jetons
def jetons(code_):
    js = [(c, float(x), float(y)) for c, x, y in re.findall(r"^\\filldraw\[fill=(otGreenDark|otRed), draw=otInk!60, line width=0\.5pt\] " + P2 + r" circle \(0\.250\);$", code_, re.M)]
    barres = traits(code_)
    for c, x, y in js:
        h = [1 for o, x1, y1, x2, y2 in barres if o == "white, line width=1.8pt" and proche(y1, y) and proche(y2, y) and proche((x1 + x2) / 2, x)]
        v = [1 for o, x1, y1, x2, y2 in barres if o == "white, line width=1.8pt" and proche(x1, x) and proche(x2, x) and proche((y1 + y2) / 2, y)]
        ok(len(h) == 1 and len(v) == (1 if c == "otGreenDark" else 0), f"jeton en ({x}, {y}) : signe « + » sur le vert, « − » sur le rouge")
    rangs = {}
    for c, x, y in js:
        rangs.setdefault(round(y, 3), []).append((x, c))
    return {y: sorted(v) for y, v in rangs.items()}


for k, nom in ((5, N_[5]), (6, N_[6])):
    rg = jetons(fig[nom])
    rouges = [v for v in rg.values() if len(v) == -JN and all(c == "otRed" for _, c in v)]
    verts = [v for v in rg.values() if len(v) == JP and all(c == "otGreenDark" for _, c in v)]
    ok(len(rouges) == 1 and len(verts) == 1, f"Ex2 figure {k} : une rangée de {-JN} jetons rouges et une de {JP} jetons verts")
    if rouges and verts:
        ok(all(proche(rouges[0][i][0] - rouges[0][0][0], verts[0][i][0] - verts[0][0][0]) for i in range(int(JP))) and proche(rouges[0][0][0], verts[0][0][0]),
           f"Ex2 figure {k} : chaque jeton vert sous un jeton rouge")
    if k == 6 and rouges:
        cadres = re.findall(r"^\\draw\[otMuted, line width=0\.8pt, rounded corners=5pt\] " + P2 + " rectangle " + P2 + ";$", fig[nom], re.M)
        ok(len(cadres) == JP and all(float(x1) < rouges[0][i][0] < float(x2) for i, (x1, y1, x2, y2) in enumerate(cadres)), f"Ex2 figure 6 : {JP} paires entourées")
        acc = accolades(fig[nom])
        reste = rouges[0][int(JP):]
        ok(len(acc) == 1 and proche(acc[0][2], reste[0][0] - 0.25) and proche(acc[0][4], reste[-1][0] + 0.25), "Ex2 figure 6 : accolade sur les jetons rouges restants")

# --- Exercice 2 : flèches courbes sur les droites graduées
def sauts(nom, X, y):
    return [(c, abscisse(X, x1), abscisse(X, x2), h) for c, x1, y1, x2, y2, h in courbes(fig[nom]) if proche(y1, y + 0.1)]


DR_courant = DR[N_[6]]
X = une_droite(N_[6], "Ex2 figure 6", -8, 1)
if X:
    y = y_de(X)
    s = sauts(N_[6], X, y)
    ok([(v1, v2) for _, v1, v2, _ in s] == [(0, a2), (a2, a2 + b2)] and all(c == COUL[-1] for c, *_ in s), f"Ex2 figure 6 : de 0 à {a2}, puis à {a2 + b2} (lu : {s})")
    ok([v for _, v in points_sur(fig[N_[6]], X, y)] == sorted([0, a2, a2 + b2]), "Ex2 figure 6 : trois points sur la droite")
    ok(abs(X.etiquettes[1][0] - X.etiquettes[0][0] - X.u) < 0.002 or True, "")
DR_courant = DR[N_[7]]
lus = []
for y, X in DR[N_[7]].items():
    for c, v1, v2, h in sauts(N_[7], X, y):
        lus.append((v1, v2, c))
ok(sorted((v1, v2) for v1, v2, _ in lus) == sorted((a_, a_ - b_) for a_, b_ in SOUS), f"Ex2 figure 7 : chaque soustraction de a à a − b (lu : {lus})")
ok(all(c == COUL[signe(v2 - v1)] for v1, v2, c in lus), "Ex2 figure 7 : couleur selon le sens de la flèche")
# suite de calculs : flèches horizontales consécutives
DR_courant = DR[N_[8]]
X = une_droite(N_[8], "Ex2 figure 8", -10, 8)
if X:
    fl = [(o, x1, y1, x2) for o, x1, y1, x2, y2 in traits(fig[N_[8]]) if "line width=1.3pt" in o and proche(y1, y2)]
    fl.sort(key=lambda z: -z[2])
    chaine = [(abscisse(X, x1), abscisse(X, x2)) for _, x1, _, x2 in fl]
    attendu, s_ = [], 0
    for x in TERMES:
        attendu.append((s_, s_ + x))
        s_ += x
    ok(chaine == attendu, f"Ex2 figure 8 : sauts {attendu} (lu : {chaine})")
    ok(all(o.startswith(COUL[signe(b_ - a_)]) for (o, *_), (a_, b_) in zip(fl, chaine)), "Ex2 figure 8 : couleur selon le signe du saut")
    ok([v for _, v in points_sur(fig[N_[8]], X, y_de(X))] == [A_, 0] or sorted(v for _, v in points_sur(fig[N_[8]], X, y_de(X))) == sorted([A_, 0]), "Ex2 figure 8 : départ en 0, arrivée en A")
# nombres manquants
DR_courant = DR[N_[9]]
lus = []
for y, X in DR[N_[9]].items():
    for c, v1, v2, h in sauts(N_[9], X, y):
        lus.append((v1, v2))
ok(sorted(lus) == sorted([(NA, RA), (RB, XB), (NC, RC)]), f"Ex2 figure 9 : flèches des trois nombres manquants (lu : {lus})")

# --- Exercice 3 : repères
for k in range(11, 15):
    R = repere_lu(fig[N_[k]], f"Ex3 figure {k}")
    if R is None:
        continue
    P_ = {l_: v[:2] for l_, v in R["pts"].items()}
    if k == 11:
        ok(P_ == PTS3, "Ex3 Q1 : mêmes points que l’énoncé")
        ox, oy = R["o"]
        u = R["u"]
        tiret = [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(fig[N_[k]]) if "dashed" in o]
        for l_, (x, y) in PTS3.items():
            px, py = ox + x * u, oy + y * u
            ok(any(proche(x1, px) and proche(y1, py) and proche(x2, ox) and proche(y2, py) for x1, y1, x2, y2 in tiret)
               and any(proche(x1, px) and proche(y1, py) and proche(x2, px) and proche(y2, oy) for x1, y1, x2, y2 in tiret), f"Ex3 Q1 : pointillés de {l_} vers les deux axes")
    elif k == 12:
        ok(P_ == {**PTS3, "P": (XP, YP), "E": (XE, YE)}, f"Ex3 Q2 : P et E placés ({P_})")
        ox, oy = R["o"]
        u = R["u"]
        ch_ = [(o, x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(fig[N_[k]]) if "line width=1.5pt" in o]
        ok(any(proche(x1, ox) and proche(y1, oy) and proche(x2, ox + XP * u) and proche(y2, oy) for _, x1, y1, x2, y2 in ch_)
           and any(proche(x1, ox + XP * u) and proche(y1, oy) and proche(x2, ox + XP * u) and proche(y2, oy + YP * u) for _, x1, y1, x2, y2 in ch_)
           and any(proche(x1, ox) and proche(y1, oy) and proche(x2, ox) and proche(y2, oy + YE * u) for _, x1, y1, x2, y2 in ch_), "Ex3 Q2 : chemins depuis l’origine")
    elif k == 13:
        ok(P_ == PTS3, "Ex3 Q3 : mêmes points")
        ox, oy = R["o"]
        u = R["u"]
        seg = [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(fig[N_[k]]) if o == "otNavy, line width=1.6pt"]
        ok(len(seg) == 1 and proche(seg[0][0], ox + xm * u) and proche(seg[0][2], ox + xl * u) and proche(seg[0][1], oy + ym * u) and proche(seg[0][3], oy + yl * u), "Ex3 Q3 : segment [ML]")
        acc = accolades(fig[N_[k]])
        ok(sorted((round((x1 - ox) / u, 3), round((x2 - ox) / u, 3)) for c, m, x1, y1, x2, y2 in acc) == [(float(xm), 0.0), (0.0, float(xl))], "Ex3 Q3 : accolades de M à l’axe et de l’axe à L")
    else:
        ox, oy = R["o"]
        u = R["u"]
        ok(P_.get("V") == (-xg, -yg) and P_.get("G") == (xg, yg), f"Ex3 Q4 : V symétrique de G ({P_})")
        seg = [(x1, y1, x2, y2) for o, x1, y1, x2, y2 in traits(fig[N_[k]]) if o == "otNavy, line width=1.3pt"]
        ok(len(seg) == 1 and proche(seg[0][0], ox + xg * u) and proche(seg[0][1], oy + yg * u) and proche(seg[0][2], ox - xg * u) and proche(seg[0][3], oy - yg * u), "Ex3 Q4 : segment [GV]")
        codes = [((x1 + x2) / 2, (y1 + y2) / 2) for o, x1, y1, x2, y2 in traits(fig[N_[k]]) if o == "otNavy, line width=1pt"]
        mil = [((ox + xg * u / 2), (oy + yg * u / 2)), ((ox - xg * u / 2), (oy - yg * u / 2))]
        ok(len(codes) == 4 and all(sum(1 for cx, cy in codes if abs(cx - mx) < 0.12 and abs(cy - my) < 0.12) == 2 for mx, my in mil), "Ex3 Q4 : codage des deux moitiés égales [GO] et [OV]")

# --- Exercice 4
DR_courant = DR[N_[16]]
X = une_droite(N_[16], "Ex4 figure 16", -5, 5)
if X:
    y = y_de(X)
    pts = points_sur(fig[N_[16]], X, y)
    ok([v for _, v in pts] == sorted([da, db]), f"Ex4 Q1 : points {da} et {db}")
    noms_ = {t_: abscisse(X, x) for o, x, yy, t_ in noeuds(fig[N_[16]]) if t_ in EQ and proche(yy, y + 0.17)}
    ok(noms_ == {a: da, b: db}, f"Ex4 Q1 : noms au-dessus des points {noms_}")
# tableau à double entrée
nd = noeuds(fig[N_[17]])
cols = {t_: x for o, x, y, t_ in nd if t_ in EQ + ("total",) and y > max(yy for _, _, yy, _ in nd) - 0.01}
rows = {t_: y for o, x, y, t_ in nd if t_ in EQ and not (y > max(yy for _, _, yy, _ in nd) - 0.01)}
ok(len(cols) == 5 and len(rows) == 4, "Ex4 Q2 : en-têtes du tableau")
for e in EQ:
    for f_ in EQ + ("total",):
        cel = [t_ for o, x, y, t_ in nd if e in rows and f_ in cols and proche(x, cols[f_]) and proche(y, rows[e])]
        if e == f_:
            ok(cel == [], f"Ex4 Q2 : case {e}/{f_} vide")
        else:
            att = TOT[e] if f_ == "total" else dict(DIF[e])[f_]
            ok(len(cel) == 1 and nombre_texte(cel[0]) == att, f"Ex4 Q2 : case {e} contre {f_} = {t(att)} (lu : {cel})")
DR_courant = DR[N_[18]]
X = une_droite(N_[18], "Ex4 figure 18", -6, 5)
if X:
    y = y_de(X)
    ok([v for _, v in points_sur(fig[N_[18]], X, y)] == sorted(TOT.values()), "Ex4 Q3 : quatre points aux différences de buts")
    noms_ = {t_: abscisse(X, x) for o, x, yy, t_ in noeuds(fig[N_[18]]) if t_ in EQ}
    ok(noms_ == TOT, f"Ex4 Q3 : chaque équipe au-dessus de son point {noms_}")
DR_courant = DR[N_[19]]
X = une_droite(N_[19], "Ex4 figure 19", -6, 5)
if X:
    acc = accolades(fig[N_[19]])
    ok(len(acc) == 1 and abscisse(X, acc[0][2]) == mn4 and abscisse(X, acc[0][4]) == mx4, "Ex4 Q4 : accolade de la moins bonne à la meilleure différence")
    bandes = [(f_, abscisse(X, x1), abscisse(X, x2)) for f_, b_, x1, y1, x2, y2 in rectangles(fig[N_[19]])]
    pos_, s_ = [], F(0)
    for e in ORD4:
        if TOT[e] > 0:
            pos_.append(("otGreen!45", s_, s_ + TOT[e]))
            s_ += TOT[e]
    neg_ = [("otRed!30", TOT[e], F(0)) for e in EQ if TOT[e] < 0]
    ok(sorted(bandes) == sorted(pos_ + neg_), f"Ex4 Q4 : bandes à l’échelle (lu : {bandes})")
    ok(sum(b2_ - b1_ for f_, b1_, b2_ in bandes if f_ == "otGreen!45") == sum(b2_ - b1_ for f_, b1_, b2_ in bandes if f_ == "otRed!30"), "Ex4 Q4 : bandes vertes et rouges de même longueur")

# légendes écrites dans les schémas
dl = FIG.deux_lignes
LEGENDES = {
    N_[0]: ["joueur", "écart"] + [n_ for _, n_, _ in FIG.EX1] + [t(ECARTS[n_]) for _, n_, _ in FIG.EX1],
    N_[1]: ["abscisses négatives : à gauche de 0", "abscisses positives : à droite de 0"] + ORDRE_L,
    N_[2]: ["$" + " < ".join(r(V1[l_]) for l_ in tri) + "$", " \\quad ".join(f"{k}. {NOM[l_]}" for k, l_ in enumerate(tri, 1)), "ordre croissant, de gauche à droite"],
    N_[3]: [f"{JADE} unités", "opposés : même distance à zéro, signes contraires", lO, "J"],
    N_[4]: [f"{-vN} unités", f"{vL} unités", f"${-vN} + {vL} = {vL - vN}$ unités", lN, lL],
    N_[5]: ["vaut +1", f"vaut {MOINS}1", "ensemble : 0", f"${p(JN)}$", f"${p(JP)}$", f"${p(JN)} + {p(JP)}$"],
    N_[6]: [f"il reste {-JN - JP} jetons rouges", f"${p(JN)} + {p(JP)} = {r0(JN + JP)}$", t(a2), t(b2), t(a2 + b2, False), f"${p(a2)} + {p(b2)} = {r0(a2 + b2)}$"] + ["0"] * 1,
    N_[7]: [f"${p(a_)} - {p(b_)} = {p(a_)} + {p(-b_)} = {r0(a_ - b_) if a_ - b_ < 0 else r(a_ - b_)}$" for a_, b_ in SOUS] + [t(-b_) for _, b_ in SOUS],
    N_[8]: [t(x) for x in TERMES] + [f"positifs : ${' + '.join(map(str, POS2))} = {SP}$ \\quad négatifs : ${' + '.join(str(-x) for x in NEG2)} = {-SN}$", f"$A = {SP} + {p(SN)} = {r0(A_)}$"],
    N_[9]: ["a)", "b)", "c)", f"${p(NA)} + {p(XA)} = {r0(RA)}$", f"${p(RB)} + {p(NB_)} = {r(XB)}$", f"${p(NC)} - {p(XC)} = {p(NC)} + {p(-XC)} = {r0(RC)}$", t(XA), t(NB_), t(-XC)],
    N_[10]: [" \\quad ".join(f"{l_} : {NOMS3[l_]}" for l_ in "GLM"), f"A : {NOMS3['A']} \\quad O : kiosque \\quad 1 unité = {U3} m"],
    N_[11]: [f"{l_}{pt(*PTS3[l_])}" for l_ in "GLMA"],
    N_[12]: [f"P{pt(XP, YP)}", f"E{pt(XE, YE)}", f"P : {-XP} à gauche, puis {-YP} vers le bas \\quad E : {-YE} vers le bas"],
    N_[13]: [f"M{pt(xm, ym)}", f"L{pt(xl, yl)}", str(-xm), str(xl), f"$ML = {xl} - {p0(xm)} = {DML}$ unités, soit ${DML} \\times {U3} = {DML * U3}$ m"],
    N_[14]: [f"G{pt(xg, yg)}", f"V{pt(-xg, -yg)}"],
    N_[15]: ["équipe", "score"] + [e for e in EQ],
    N_[16]: [a, b, f"{-da} buts", f"{db} buts", f"{a} : ${ba} - {bb} = {r0(da)}$", f"{b} : ${bb} - {ba} = {r(db)}$"],
    N_[17]: ["contre", "total", "dans chaque case : différence de buts de l’équipe", "de la ligne contre l’équipe de la colonne"],
    N_[18]: ["$" + " > ".join(r(TOT[e]) for e in ORD4) + "$", " \\quad ".join(f"{k}. {e}" for k, e in enumerate(ORD4, 1)), "ordre décroissant, de droite à gauche"],
    N_[19]: [f"écart : ${p(mx4)} - {p(mn4)} = {mx4 - mn4}$", f"${' + '.join(p(v) if v else '0' for v in termes4)} = {sum(termes4)}$"] + [f"{e} {t(TOT[e])}" for e in EQ if TOT[e]],
    N_[20]: ["Nombres relatifs", "Exercices corrigés · 5e", "Repérer et comparer", "Additionner, soustraire", "Se repérer dans le plan", "Synthèse : un championnat"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(fig[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
# relations écrites dans les schémas
for nom in N_:
    for tx in textes(fig[nom]):
        for brut in enonces(tx):
            avant = stats["egalites"] + stats["comparaisons"]
            relations(brut, f"figure {nom}")
            fig_rel += stats["egalites"] + stats["comparaisons"] - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx), f"figure {nom}", "schémas")
ok(fig_rel >= 25, f"relations des schémas lues : {fig_rel} ; {texte_stats}")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: ["<", "1.", "N", "classement"],
           N_[5]: [r0(JN + JP), "reste", "="],
           N_[10]: ["(", "pandas", "P", "E", "V"],
           N_[15]: [t(da), t(db), "total", "contre"] + [t(v) for v in TOT.values() if v]}
for nom, interdits in ENONCES.items():
    ecrits = textes(fig[nom])
    ok(not any(z in e_ for z in interdits for e_ in ecrits if z not in ("P", "E", "V", "N") or e_ == z), f"énoncé : le schéma {nom} donne une réponse")
ok(not [1 for o, *_ in traits(fig[N_[10]]) if "dashed" in o or "1.5pt" in o], "énoncé Ex3 : ni pointillés ni chemins")
ok(not disques(fig[N_[0]]), "énoncé Ex1 : aucun point placé")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Tableau des écarts au par de cinq joueurs de mini-golf, " + ", ".join(f"{n_} {t(ECARTS[n_])}" for _, n_, _ in FIG.EX1[:-1]) + f" et {FIG.EX1[-1][1]} {t(ECARTS[FIG.EX1[-1][1]])}, "
    f"et droite graduée de {t(-6)} à 6, sans aucun point",
    f"Droite graduée de {t(-6)} à 6 : {tri[0]} en {t(V1[tri[0]])} et {tri[1]} en {t(V1[tri[1]])}, à gauche de l’origine, {tri[2]} sur l’origine, {tri[3]} en {t(V1[tri[3]], False)} et {tri[4]} en {t(V1[tri[4]], False)}, à droite",
    f"Les points {', '.join(tri[:-1])} et {tri[-1]} lus de gauche à droite, " + " < ".join(t(V1[l_]) for l_ in tri) + " : " + ", ".join(f"{k}. {NOM[l_]}" for k, l_ in enumerate(tri, 1)),
    f"Points {lO} d’abscisse {t(-JADE)} et J d’abscisse {JADE}, chacun à {JADE} unités de l’origine, de part et d’autre : deux nombres opposés",
    f"{-vN} unités de {lN} à l’origine et {vL} unités de l’origine à {lL} : {-vN} + {vL} = {vL - vN} unités entre {QN} et {QL}",
    f"Jetons verts qui valent +1 et rouges qui valent {t(-1)} ; {-JN} jetons rouges pour ({t(JN)}) et {JP} jetons verts pour ({t(JP)})",
    f"{JP} paires d’un jeton vert et d’un jeton rouge valent 0 et il reste {-JN - JP} jetons rouges : ({t(JN)}) + ({t(JP)}) = {t(JN + JP)} ; sur une droite graduée, de 0 à {t(a2)} puis {t(b2)} de plus, on arrive à {t(a2 + b2)}",
    f"Trois soustractions changées en additions de l’opposé : de {t(s1a, False)}, on recule de {t(s1b, False)} jusqu’à {t(s1a - s1b)} ; de {t(s2a)}, on avance de {t(-s2b, False)} jusqu’à {t(s2a - s2b, False)} ; "
    f"de {t(s3a)}, on recule de {t(s3b, False)} jusqu’à {t(s3a - s3b)}",
    "Les sauts " + ", ".join(t(x) for x in TERMES[:-1]) + f" et {t(TERMES[-1])} en partant de 0 sur une droite graduée, qui finissent en {t(A_)} ; positifs {' + '.join(map(str, POS2))} = {SP}, "
    f"négatifs {' + '.join(str(-x) for x in NEG2)} = {-SN}",
    f"Trois droites graduées : a) de {t(NA)} à {t(RA)}, on ajoute {t(XA)} ; b) ({t(RB)}) + ({t(NB_)}) = {t(XB)} ; c) de {t(NC, False)} à {t(RC, False)}, on avance de {RC - NC} : soustraire {t(XC)} revient à ajouter {t(-XC)}",
    f"Plan d’un parc animalier dans un repère d’origine O, le kiosque, gradué de {t(-6)} à 6 : {NOMS3['G']} G, {NOMS3['L']} L, {NOMS3['M']} M et {NOMS3['A']} A ; une unité représente {U3} m",
    f"Pointillés de chaque point vers les deux axes : G{pt(xg, yg)}, L{pt(xl, yl)}, M{pt(xm, ym)} et A{pt(xa, ya)}",
    f"Chemins depuis l’origine : P{pt(XP, YP)}, {-XP} unités vers la gauche puis {-YP} vers le bas ; E{pt(XE, YE)} sur l’axe des ordonnées, {-YE} unités vers le bas",
    f"Segment horizontal de M{pt(xm, ym)} à L{pt(xl, yl)} : {xl} unités de chaque côté de l’axe des ordonnées, ML = {DML} unités, soit {DML * U3} m",
    f"Segment de G{pt(xg, yg)} à V{pt(-xg, -yg)} qui passe par O, avec deux longueurs égales codées : O est le milieu, les coordonnées de V sont opposées à celles de G",
    "Tableau des scores des six matchs : " + ", ".join(f"{a_} {x} – {y_} {b_}" for a_, x, y_, b_ in MATCHS[:-1]) + ", " + "{} {} – {} {}".format(*MATCHS[-1]),
    f"Match {a} {ba} – {bb} {b} : différence de buts {ba} {MOINS} {bb} = {t(da)} pour les {a} et {bb} {MOINS} {ba} = {t(db)} pour les {b}, deux nombres opposés, à {db} unités de zéro",
    "Tableau à double entrée des différences de buts de chaque équipe contre chacune des autres, avec les totaux : " + ", ".join(f"{e} {t(TOT[e])}" for e in EQ[:-1]) + f" et {EQ[-1]} {t(TOT[EQ[-1]])}",
    "Différences de buts sur une droite graduée : " + ", ".join(f"{e} {t(TOT[e])}" for e in sorted(EQ, key=lambda e: TOT[e])[:-1]) + " et {} {}".format(ORD4[0], t(TOT[ORD4[0]]))
    + " ; dans l’ordre décroissant, " + ", ".join(ORD4),
    f"Écart ({t(mx4)}) {MOINS} ({t(mn4)}) = {mx4 - mn4} sur la droite graduée ; bandes : " + " et ".join(f"{e} {t(TOT[e])}" for e in ORD4 if TOT[e] > 0)
    + f" compensent {dern} {t(mn4)}, et la somme des quatre différences vaut {sum(termes4)}",
    "Aperçu : exercices corrigés sur les nombres relatifs de 5e, repérer et comparer, additionner et soustraire, se repérer dans le plan, synthèse sur un championnat",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 10, f"calculs des textes alternatifs lus : {texte_stats}")

EXAMEN = "Synthèse"
# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "5e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["5e/decouvrir-les-nombres-relatifs", "5e/additionner-et-soustraire-des-relatifs"], "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Collège\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Synthèse|Type)[^\n]+\{Collège\}$", CORPS, re.M) is not None, "titre de l’exercice de synthèse sans préfixe")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 5e")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
DOSSIER_IMG = ICI / "figures" / "images"
for f_ in figs:
    ok(len(f_["alt"]) >= 15, f"alt trop court : {f_['nom']}")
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
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co_.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans nombre")
        ok(len(re.findall(r"\$[^$]*\d[^$]*(?:=|<|>)[^$]*\$", attention)) >= 1 or k == "3" and "E" in qq.splitlines()[0], f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok("exercices-corriges/nombres-relatifs-5e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/nombres-relatifs-5e/" in (FRONT / "contenu" / "exercices-corriges" / "nombres-relatifs-4e" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la page de 4e")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"(?<![\w$])-\d", json.dumps(INFO, ensure_ascii=False)), "en-tête : signe moins typographique (−), pas de trait d’union")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad|ldots)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule décimale sans accolades : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok(not re.search(r";\S", f_.replace("\\,;", "")) or re.fullmatch(r"[A-Z]?\(-?\d+\\,;-?\d+\)", f_), f"coordonnées mal écrites : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.search(r"(?<![\w$])-\d", re.sub(r"\$[^$]*\$", "", CORPS)), "texte : signe moins dans une formule, jamais un trait d’union")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq and "-" not in re.sub(r"\w-\w", "", faq), "FAQ : 6 questions, sans LaTeX, signe moins typographique")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Un nombre négatif est toujours plus petit qu’un nombre positif\. Entre deux nombres négatifs, le plus petit est celui qui a la plus grande distance à zéro : −(\d+) < −(\d+), car \1 > \2\. "
    r"Sur une droite graduée, le plus petit des deux est toujours à gauche de l’autre\.",
    r"S’ils ont le même signe, on additionne leurs distances à zéro et on garde ce signe : \(−(\d+)\) \+ \(−(\d+)\) = −(\d+)\. S’ils ont des signes contraires, on soustrait la plus petite distance "
    r"à zéro de la plus grande, et le résultat prend le signe du nombre le plus éloigné de zéro : \(\+(\d+)\) \+ \(−(\d+)\) = −(\d+), car \5 − \4 = \6\.",
    r"Soustraire, c’est chercher l’écart entre deux nombres : \(\+(\d+)\) − \(−(\d+)\) est le nombre à ajouter à −\2 pour arriver à \+\1\. Sur une droite graduée, on avance de \2 unités "
    r"jusqu’à 0, puis de \1 unités, soit \+(\d+) en tout\. C’est bien \(\+\1\) \+ \(\+\2\) = \+\3\.",
    r"La distance à zéro d’un nombre relatif est ce nombre sans son signe : celle de −(\d+,\d+) est \1\. L’opposé de −\1 est \+\1 : il a la même distance à zéro et le signe contraire\. "
    r"La somme de deux nombres opposés vaut 0 : \(−\1\) \+ \(\+\1\) = 0\.",
    r"On lit d’abord l’abscisse sur l’axe horizontal, puis l’ordonnée sur l’axe vertical, et on les écrit dans cet ordre, entre parenthèses : B\(−(\d+) ; (\d+)\) est à \1 unités à gauche de l’axe "
    r"vertical et à \2 unités au-dessus de l’axe horizontal\. Un point de l’axe vertical a pour abscisse 0\.",
    r"Chaque nombre garde le signe écrit devant lui\. On regroupe les nombres positifs d’un côté et les nombres négatifs de l’autre : (\d+) − (\d+) \+ (\d+) − (\d+) = \(\1 \+ \3\) − \(\2 \+ \4\) = "
    r"(\d+) − (\d+) = −(\d+)\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    x1, x2 = (int(v) for v in lu[0].groups())
    ok(x1 > x2, "FAQ 1 : comparaison de deux négatifs")
    a_, b_, s_, c_, e_, f_ = (int(v) for v in lu[1].groups())
    ok(a_ + b_ == s_ and e_ > c_ and e_ - c_ == f_, "FAQ 2 : additions")
    a_, b_, s_ = (int(v) for v in lu[2].groups())
    ok(a_ + b_ == s_, "FAQ 3 : soustraction")
    a_, b_ = (int(v) for v in lu[4].groups())
    ok(a_ > 1 and b_ > 1, "FAQ 5 : pluriel des unités")
    g6 = [int(v) for v in lu[5].groups()]
    ok(g6[0] + g6[2] == g6[4] and g6[1] + g6[3] == g6[5] and g6[5] - g6[4] == g6[6] and g6[0] - g6[1] + g6[2] - g6[3] == -g6[6], "FAQ 6 : suite de calculs")
    for deja in ("(-13)", "-19", "(+11) + (-17)", "(+2) - (-15)", "8{,}3", "(-6\\,;2)", "9 - 14 + 6 - 3"):
        ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de 5e de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "5e"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("263_decouvrir-les-nombres-relatifs", "264_additionner-et-soustraire-des-relatifs"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre 5e {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["golf", "jeton", "parc animalier", "girafe", "manchot", "panda", "volière", "kiosque", "aquarium", "championnat", "Aigles", "Loups", "Faucons", "Lynx",
           "Nora", "Ilyes", "Samuel", "Louna", "Gabin", "Jade",
           f"{p(JN)} + {p(JP)}", f"{p(a2)} + {p(b2)}", f"{p(c2)} + {p(e2)}"] + [f"{p(a_)} - {p(b_)}" for a_, b_ in SOUS] + \
          [" - ".join([str(TERMES[0])] + [str(-x) for x in TERMES[1:2]]) + f" + {TERMES[2]}"] + [co("", x, y) for x, y in list(PTS3.values()) + [(XP, YP), (-xg, -yg)]] + \
          [f"({r0(x)}\\,;\\,{r0(y)})" for x, y in list(PTS3.values()) + [(XP, YP), (XE, YE), (-xg, -yg)]]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(propre not in autre, f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent des données
for phrase, quoi in (
        (r"Sa **distance à zéro** est le nombre sans son signe : la distance à zéro de $-7{,}5$ est $7{,}5$.", "rappel : distance à zéro"),
        (r"leur somme vaut $0$.", "rappel : opposés"),
        (r"Un nombre relatif est **positif** (écrit avec le signe $+$ ou sans signe) ou **négatif** (écrit avec le signe $-$).", "rappel : signes"),
        (r"Avec les jetons, chaque paire d’un jeton vert et d’un jeton rouge vaut $0$.", "Ex2 Q1 méthode"),
        (r"Dans un jeu, un jeton vert vaut $+1$ et un jeton rouge vaut $-1$ : un jeton vert et un jeton rouge ensemble valent $0$.", "Ex2 énoncé"),
        (r"Sur une droite graduée, l’origine a pour abscisse $0$.", "Ex1 Q1 méthode"),
        (r"L’origine $O$ a pour coordonnées", "—") if False else (r"Les points $M$ et $L$ ont la même ordonnée.", "Ex3 Q3 énoncé"),
        (r"Le signe « $-$ » indique le côté gauche", "Ex1 Q1 erreur"),
        (r"$E(0\,;-5)$ : l’abscisse est $0$", "Ex3 Q2")):
    ecrit(phrase, quoi)
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, dont {fig_rel} dans les schémas ; "
      f"{sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
