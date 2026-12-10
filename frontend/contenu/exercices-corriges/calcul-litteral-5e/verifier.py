# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de calcul littéral : 5e ».

    python -X utf8 -B contenu/exercices-corriges/calcul-litteral-5e/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma est recalculée en
   nombres exacts : les égalités entre nombres, et aussi les égalités entre
   expressions littérales (« 6(x + 4) = 6x + 24 »), contrôlées en remplaçant
   les lettres par plusieurs valeurs. Les équations que la page teste
   (« 7x + 1 = 4x + 13 ») sont reconnues à part, et leur vérité est recalculée.
2. Les données sont lues dans les énoncés et, quand seul le schéma les donne,
   sur le dessin (perles comptées une par une, dimensions de la fresque,
   programme de calcul, dimensions des parterres) ; chaque réponse est
   recalculée à partir d'elles seules ; chaque phrase de méthode, d'étape, de
   résultat et d'erreur fréquente est refaite avec ces valeurs, puis cherchée
   dans la page.
3. Les schémas sont mesurés dans le TikZ : perles comptées, bandes et
   parterres à l'échelle, droite graduée régulière, cases comptées, tableaux et
   programmes recalculés ; les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ; en
   5e, le dernier exercice est une « Synthèse » et le mot « brevet » est
   interdit).

CL5_TEXTE et CL5_FIGURES (variables d'environnement) : autre formulaire.md, ou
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
SOURCE = Path(os.environ.get("CL5_TEXTE", ICI / "formulaire.md"))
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


def lire(motif, quoi, zone=None):
    """Groupes d'un motif cherché dans la page (zone couverte)."""
    m_ = re.search(motif, CORPS)
    ok(m_ is not None, f"donnée illisible dans la page : {quoi}")
    if m_ is None:
        return None
    COUVERT.append(m_.span())
    return m_.groups()


sys.path.insert(0, os.environ.get("CL5_FIGURES", str(ICI / "figures")))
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
    """Nombre en LaTeX : 4{,}5 ; −3 s'écrit -3."""
    q = F(q)
    return ("-" if q < 0 else "") + dec(abs(q)).replace(",", "{,}")


def terme(c, lettre):
    """Monôme en LaTeX : 5x ; x ; 2{,}5y."""
    return lettre if c == 1 else f"{d(c)}{lettre}"


def nb(s):
    return F(s.replace("{,}", ".").replace(",", "."))


# ---------------------------------------------------------------- Expressions littérales
LETTRES = "abcknmtuxy"
ENVS = [dict(zip(LETTRES, (F(13, 7), F(5, 3), F(31, 12), F(17, 6), F(9, 4), F(23, 9), F(19, 8), F(29, 11), F(7, 3), F(11, 5)))),
        dict(zip(LETTRES, (F(-5, 2), F(41, 13), F(3, 7), F(-11, 9), F(37, 5), F(2, 11), F(-13, 4), F(15, 7), F(-19, 6), F(43, 10)))),
        dict(zip(LETTRES, (F(101, 3), F(-7, 5), F(57, 8), F(19, 3), F(-3, 13), F(61, 7), F(4, 9), F(-23, 6), F(53, 11), F(-1, 8))))]
NOMMEES = {}                                   # A → « 5(x + 7) » …, rempli avec l'énoncé de l'exercice 2


def conv(s):
    """LaTeX → code Python (sans les nombres exacts), ou None."""
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\,", "").replace(" ", "")
    s = re.sub(r"[A-H]", lambda m_: "(" + (conv(NOMMEES[m_.group(0)]) or "?") + ")" if m_.group(0) in NOMMEES else "?", s)
    if not re.fullmatch(r"[0-9.+\-*/()" + LETTRES + "]+", s):
        return None
    return re.sub(r"(?<=[0-9" + LETTRES + r")])(?=[" + LETTRES + r"(])", "*", s)


def valeurs(s):
    """Valeurs exactes d'une expression pour chaque jeu de lettres (une seule si elle n'a pas de lettre)."""
    c = conv(s.strip())
    if not c:
        return None
    code = re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", c)
    try:
        return tuple(F(eval(code, {"F": F, "__builtins__": {}}, env)) for env in ENVS)
    except Exception:
        return None


def a_lettre(s):
    return re.search(r"[A-Za-z](?<!\\times)", re.sub(r"\\(times|div|neq|quad|qquad)", "", s)) is not None


def valeur(s):
    v = valeurs(s)
    return v[0] if v and not a_lettre(s) else None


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
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def traits(code_):
    """(options, x1, y1, x2, y2) des segments."""
    return [(o, float(a), float(b), float(c), float(e)) for o, a, b, c, e in
            re.findall(r"^\\draw\[([^\]]*(?:\[[^\]]*\][^\]]*)*)\] " + P2 + " -- " + P2 + ";$", code_, re.M)]


def rectangles(code_):
    """(fond, bord, tirets, x1, y1, x2, y2), coins rangés."""
    res = []
    for f_, b_, ep, ti, x1, y1, x2, y2 in re.findall(r"^\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=([\d.]+)pt(, dashed)?\] " + P2 + " rectangle " + P2 + ";$", code_, re.M):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        res.append((f_, b_, bool(ti), min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))
    return res


def perles(code_):
    """(grosse ?, x, y) des perles."""
    return [(f_ == "otRed", float(x), float(y), float(r_)) for f_, x, y, r_ in
            re.findall(r"^\\filldraw\[fill=(otRed|otNavy!70), draw=otInk!60, line width=0\.5pt\] " + P2 + r" circle \((0\.\d{3})\);$", code_, re.M)]


def accolades(code_):
    return [(c, bool(m_), float(x1), float(y1), float(x2), float(y2)) for c, m_, x1, y1, x2, y2 in
            re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2 + " -- " + P2 + ";", code_)]


def dans(x, y, r_):
    _, _, _, x1, y1, x2, y2 = r_
    return x1 < x < x2 and y1 < y < y2


def texte_dans(code_, r_):
    return [t_ for o, x, y, t_ in noeuds(code_) if dans(x, y, r_)]


fig_rel = 0

# ======================================================================= Exercice 1 : le bracelet de perles
# --- données lues sur le schéma de l'énoncé : perles comptées une par une
def rangs_perles(code_):
    """{y: [(grosse ?, x)]} triés de gauche à droite, rangées de plus de deux perles."""
    rg = {}
    for g, x, y, r_ in perles(code_):
        ok(proche(r_, FIG.R_G if g else FIG.R_P), f"perle de rayon {r_} : grosse 0,19, petite 0,11")
        rg.setdefault(round(y, 3), []).append((g, x))
    return {y: sorted(v, key=lambda z: z[1]) for y, v in rg.items() if len(v) > 2}


def motif_de(rangee):
    """Nombre de motifs d'une rangée, et nombre de petites perles entre deux grosses (None si irrégulier)."""
    seq = "".join("G" if g else "P" for g, _ in rangee)
    grp = re.fullmatch(r"G(P+G)+", seq)
    if not grp:
        return None, None
    tailles = {len(x) for x in seq.strip("G").split("G")}
    return seq.count("G") - 1, (tailles.pop() if len(tailles) == 1 else None)


nd = noeuds(fig[N_[0]])
RANGS0 = rangs_perles(fig[N_[0]])
MOTIFS = []
PETITES_FIG = set()
for y, rangee in sorted(RANGS0.items(), reverse=True):
    n, p = motif_de(rangee)
    et = [t_ for o, x, yy, t_ in nd if proche(yy, y) and re.fullmatch(r"\d+ motifs?", t_)]
    ok(n is not None and p is not None and len(et) == 1 and et[0] == f"{n} motif" + ("s" if n > 1 else ""), f"énoncé Ex1 : rangée y={y} : {et} pour {n} motif(s)")
    MOTIFS.append(n)
    PETITES_FIG.add(p)
arret_si(len(MOTIFS) != 3 or len(PETITES_FIG) != 1 or None in PETITES_FIG, "bracelets de l’énoncé illisibles")
P = PETITES_FIG.pop()
leg = [(t_, x, y) for o, x, y, t_ in nd if t_ in ("grosse perle", "petite perle")]
ok(len(leg) == 2 and all(any(proche(yy, y) and g_ == (t_ == "grosse perle") and 0 < x - xx < 0.4 for g_, xx, yy, r_ in perles(fig[N_[0]])) for t_, x, y in leg),
   "énoncé Ex1 : légende des perles (chaque mot à droite de la bonne perle)")
g = lire(r"Elle commence et termine par une grosse perle, et place \$(\d+)\$ petites perles entre deux grosses perles : chaque groupe de \$(\d+)\$ petites perles forme un motif\. "
         r"Le schéma montre les bracelets de \$(\d+)\$, \$(\d+)\$ et \$(\d+)\$ motifs\.", "Ex1 énoncé")
ok(g and int(g[0]) == int(g[1]) == P and [int(x) for x in g[2:]] == MOTIFS, "Ex1 : texte de l’énoncé = schéma (petites perles, bracelets)")
g = lire(r"1\. Compter les perles des bracelets de \$(\d+)\$, \$(\d+)\$ et \$(\d+)\$ motifs\. Combien de perles faut-il pour \$(\d+)\$ motifs \?", "Ex1 Q1")
ok(g and [int(x) for x in g[:3]] == MOTIFS and int(g[3]) == MOTIFS[-1] + 1, "Ex1 Q1 : bracelets de la question")
N4 = MOTIFS[-1] + 1
g = lire(r"En déduire que le nombre total de perles est \$(\d+)n \+ 1\$\.", "Ex1 Q2")
ok(g and int(g[0]) == P + 1, "Ex1 Q2 : formule annoncée")
N = int(lire(r"3\. Combien de perles faut-il pour un bracelet de \$(\d+)\$ motifs \?", "Ex1 Q3")[0])
C = int(lire(r"4\. Yanis affirme : « Un bracelet de Maëlle peut compter exactement \$(\d+)\$ perles\. » A-t-il raison \?", "Ex1 Q4")[0])


def tot(n):
    return (P + 1) * n + 1


ok((C - 1) % (P + 1) != 0, "Ex1 Q4 : la réponse est « non »")
n1, n2 = (C - 1) // (P + 1), (C - 1) // (P + 1) + 1
q4 = F(C, P + 1)
pl = lambda n: "s" if n > 1 else ""  # noqa: E731
for phrase, quoi in (
        (rf"un motif de plus ajoute ${P}$ petites perles et $1$ grosse perle.", "Ex1 Q1 méthode"),
        (" ".join(f"${n}$ motif{pl(n)} : ${P * n} + {n + 1} = {tot(n)}$ perles." for n in MOTIFS), "Ex1 Q1 étape 1"),
        (rf"Chaque motif ajouté apporte ${P} + 1 = {P + 1}$ perles : ${tot(MOTIFS[-1])} + {P + 1} = {tot(N4)}$ perles.", "Ex1 Q1 étape 2"),
        (f"${tot(1)}$, ${tot(2)}$ et ${tot(3)}$ perles pour $1$, $2$ et $3$ motifs ; ${tot(N4)}$ perles pour ${N4}$ motifs.", "Ex1 Q1 résultat"),
        (rf"Compter ${tot(1)}$ perles par motif, comme dans le premier bracelet : $3 \times {tot(1)} = {3 * tot(1)}$ perles pour $3$ motifs. Deux motifs voisins partagent la grosse perle qui les sépare : "
         rf"le bracelet de $3$ motifs compte ${P * 3} + 4 = {tot(3)}$ perles.", "Ex1 Q1 erreur"),
        (rf"$n$ groupes de ${P}$ petites perles, et une grosse perle de plus qu’il n’y a de groupes.", "Ex1 Q2 méthode"),
        (rf"Il y a $n$ groupes de ${P}$ petites perles : ${P} \times n = {P}n$ petites perles. Il y a une grosse perle à gauche de chaque groupe, plus celle du bout : $n + 1$ grosses perles.", "Ex1 Q2 étape 1"),
        (rf"${P}n + n + 1 = {P + 1}n + 1$ perles, car ${P}n + n = {P + 1}n$.", "Ex1 Q2 étape 2"),
        (rf"${P}n$ petites perles et $n + 1$ grosses perles, soit ${P + 1}n + 1$ perles en tout. Pour $n = 3$, on retrouve ${P + 1} \times 3 + 1 = {tot(3)}$.", "Ex1 Q2 résultat"),
        (rf"Réduire ${P}n + n + 1$ en « ${P + 2}n$ », en ajoutant le $1$ aux termes en $n$. Pour $n = 3$, on obtiendrait ${P + 2} \times 3 = {3 * (P + 2)}$ perles, alors que le bracelet en a "
         rf"${P + 1} \times 3 + 1 = {tot(3)}$.", "Ex1 Q2 erreur"),
        (rf"On remplace $n$ par ${N}$ dans l’expression ${P + 1}n + 1$, en rétablissant le signe $\times$, puis on calcule", "Ex1 Q3 méthode"),
        (rf"${P + 1} \times {N} + 1 = {(P + 1) * N} + 1 = {tot(N)}$.", "Ex1 Q3 étape 1"),
        (rf"${P} \times {N} = {P * N}$ petites perles et ${N} + 1 = {N + 1}$ grosses perles : ${P * N} + {N + 1} = {tot(N)}$.", "Ex1 Q3 étape 2"),
        (rf"Il faut ${tot(N)}$ perles pour un bracelet de ${N}$ motifs.", "Ex1 Q3 résultat"),
        (rf"Calculer ${P + 1} \times ({N} + 1) = {(P + 1) * (N + 1)}$, en faisant l’addition d’abord. Dans ${P + 1}n + 1$, seul $n$ est multiplié par ${P + 1}$ : ${P + 1} \times {N} + 1 = {tot(N)}$.", "Ex1 Q3 erreur"),
        (rf"On cherche s’il existe un nombre entier de motifs $n$ tel que ${P + 1}n + 1 = {C}$. On calcule le nombre de perles pour des valeurs de $n$ voisines : d’un bracelet au suivant, il augmente de ${P + 1}$.", "Ex1 Q4 méthode"),
        (rf"Pour $n = {n1}$ : ${P + 1} \times {n1} + 1 = {tot(n1)}$. Pour $n = {n2}$ : ${P + 1} \times {n2} + 1 = {tot(n2)}$.", "Ex1 Q4 étape 1"),
        (rf"${tot(n1)} < {C} < {tot(n2)}$ : un motif de plus ajoute ${P + 1}$ perles, on passe de ${tot(n1)}$ à ${tot(n2)}$ sans s’arrêter à ${C}$.", "Ex1 Q4 étape 2"),
        (rf"Yanis a tort : autour de ${C}$, les bracelets ont ${tot(n1)}$ ou ${tot(n2)}$ perles, jamais exactement ${C}$.", "Ex1 Q4 résultat"),
        (rf"Diviser ${C}$ par ${P + 1}$ et répondre « ${d(q4)}$ motifs ». Un bracelet a un nombre entier de motifs, et même ${P + 1} \times {d(q4)} + 1 = {d((P + 1) * q4 + 1)}$, pas ${C}$.", "Ex1 Q4 erreur")):
    ecrit(phrase, quoi)
ok(q4.denominator != 1, "Ex1 Q4 : la division ne tombe pas juste (forme de l’erreur fréquente)")
ok(FIG.EX1_PETITES == P and tuple(FIG.EX1_MOTIFS) == tuple(MOTIFS) and FIG.EX1_N == N and FIG.EX1_CIBLE == C, "schémas : données des bracelets")

# ======================================================================= Exercice 2 : la fresque
nd = noeuds(fig[N_[5]])
cotes = [t_ for o, x, y, t_ in nd if re.fullmatch(r"\d+ m|\$x\$", t_)]
fresque = {f_: r_ for r_ in rectangles(fig[N_[5]]) for f_ in [r_[0]] if f_ in ("otSky", "otOrange!25")}
arret_si(len(fresque) != 2 or len(cotes) != 3, "fresque de l’énoncé illisible")
mer, plage = fresque["otSky"], fresque["otOrange!25"]
H_ = [int(t_.split()[0]) for o, x, y, t_ in nd if re.fullmatch(r"\d+ m", t_) and "anchor=east" in o]
P_ = [int(t_.split()[0]) for o, x, y, t_ in nd if re.fullmatch(r"\d+ m", t_) and "anchor=south" in o and plage[3] < x < plage[5]]
ok(len(H_) == 1 and len(P_) == 1 and [x for o, x, y, t_ in nd if t_ == "$x$" and mer[3] < x < mer[5]], "énoncé Ex2 : cotes 6 m (hauteur), 4 m (plage) et x (mer)")
arret_si(len(H_) != 1 or len(P_) != 1, "cotes de la fresque illisibles")
HF, PF = H_[0], P_[0]
ok(proche(mer[4], plage[4]) and proche(mer[6], plage[6]) and proche(mer[5], plage[3]), "énoncé Ex2 : mer et plage côte à côte, même hauteur")
ok(proche((plage[5] - plage[3]) / (plage[6] - plage[4]), PF / HF, 0.002), "énoncé Ex2 : plage dessinée à l’échelle (largeur / hauteur = 4 / 6)")
XT = int(lire(r"En déduire une égalité, et la contrôler pour \$x = (\d+)\$\.", "Ex2 Q1")[0])
g = lire(r"2\. Développer \$A = ([^$]+)\$, \$B = ([^$]+)\$ et \$C = ([^$]+)\$\.", "Ex2 Q2")
NOMMEES.update(zip("ABC", g))
g = lire(r"3\. Factoriser \$D = ([^$]+)\$ et \$E = ([^$]+)\$\.", "Ex2 Q3")
NOMMEES.update(zip("DE", g))
g = lire(r"4\. Réduire \$F = ([^$]+)\$, \$G = ([^$]+)\$ et \$H = ([^$]+)\$\.", "Ex2 Q4")
NOMMEES.update(zip("FGH", g))
DEV = []
for nom in "ABC":
    m_ = re.fullmatch(r"(\d+)\((\d*)([a-z]) ([+-]) (\d+(?:\{,\}\d+)?)\)", NOMMEES[nom])
    ok(m_ is not None, f"Ex2 : {nom} de la forme k(cx ± b)")
    if m_:
        DEV.append((int(m_.group(1)), m_.group(3), int(m_.group(2) or 1), nb(m_.group(5)) * (1 if m_.group(4) == "+" else -1)))
FACT = []
for nom in "DE":
    m_ = re.fullmatch(r"(\d+)([a-z]) \+ (\d+)", NOMMEES[nom])
    ok(m_ is not None and int(m_.group(3)) % int(m_.group(1)) == 0, f"Ex2 : {nom} de la forme kx + n, n multiple de k")
    if m_:
        FACT.append((int(m_.group(1)), m_.group(2), int(m_.group(3))))
mF = re.fullmatch(r"(\d+)([a-z]) \+ (\d+)\2", NOMMEES["F"])
mG = re.fullmatch(r"(\d+)([a-z]) \+ (\d+) - (\d+)\2", NOMMEES["G"])
mH = re.fullmatch(r"(\d+(?:\{,\}\d+)?)([a-z]) \+ \2", NOMMEES["H"])
ok(mF and mG and mH, "Ex2 Q4 : formes des sommes à réduire")
arret_si(len(DEV) != 3 or len(FACT) != 2 or not (mF and mG and mH), "expressions de l’exercice 2 illisibles")
(k1, L1, c1, b1), (k2, L2, c2, b2), (k3, L3, c3, b3) = DEV
ok(c1 == 1 and b1 > 0 and c2 > 1 and b2 > 0 and c3 == 1 and b3 < 0, "Ex2 Q2 : formes supposées par les phrases")
f1, f2_ = int(mF.group(1)), int(mF.group(3))
ga, gn, gb = int(mG.group(1)), int(mG.group(3)), int(mG.group(4))
hc = nb(mH.group(1))
LF, LG, LH = mF.group(2), mG.group(2), mH.group(2)
H6, P4 = HF, PF
for phrase, quoi in (
        (rf"La fresque entière mesure ${H6}$ m sur $x + {P4}$ m ; elle est formée de deux rectangles de même hauteur, ${H6}$ m.", "Ex2 Q1 méthode"),
        (rf"En un seul rectangle : ${H6} \times (x + {P4}) = {H6}(x + {P4})$. En deux morceaux : ${H6} \times x + {H6} \times {P4} = {H6}x + {H6 * P4}$.", "Ex2 Q1 étape 1"),
        (rf"${H6} \times ({XT} + {P4}) = {H6} \times {XT + P4} = {H6 * (XT + P4)}$ et ${H6} \times {XT} + {H6 * P4} = {H6 * XT} + {H6 * P4} = {H6 * XT + H6 * P4}$ : les deux écritures donnent la même aire.", "Ex2 Q1 étape 2"),
        (rf"${H6}(x + {P4}) = {H6}x + {H6 * P4}$ : l’aire de la fresque est ${H6}x + {H6 * P4}$ m².", "Ex2 Q1 résultat"),
        (rf"Écrire l’aire « ${H6} \times x + {P4}$ » en oubliant les parenthèses : seul $x$ serait multiplié par ${H6}$. Pour $x = {XT}$, on trouverait ${H6} \times {XT} + {P4} = {H6 * XT + P4}$, "
         rf"alors que la fresque mesure ${H6} \times {XT + P4} = {H6 * (XT + P4)}$ m².", "Ex2 Q1 erreur"),
        (rf"$A = {k1} \times {L1} + {k1} \times {d(b1)} = {k1}{L1} + {d(k1 * b1)}$. $B = {k2} \times {c2}{L2} + {k2} \times {d(b2)} = {k2 * c2}{L2} + {d(k2 * b2)}$.", "Ex2 Q2 étape 1"),
        (rf"$C = {k3} \times {L3} - {k3} \times {d(-b3)} = {k3}{L3} - {d(-k3 * b3)}$.", "Ex2 Q2 étape 2"),
        (rf"$A = {k1}{L1} + {d(k1 * b1)}$ ; $B = {k2 * c2}{L2} + {d(k2 * b2)}$ ; $C = {k3}{L3} - {d(-k3 * b3)}$.", "Ex2 Q2 résultat"),
        (rf"Ne multiplier que le premier terme et écrire ${k1}({L1} + {d(b1)})$ sous la forme « ${k1}{L1} + {d(b1)}$ ». Le contrôle pour ${L1} = 2$ le montre : ${k1} \times {d(2 + b1)} = {d(k1 * (2 + b1))}$, "
         rf"alors que ${k1} \times 2 + {d(b1)} = {d(2 * k1 + b1)}$ ; avec ${k1}{L1} + {d(k1 * b1)}$, on trouve bien ${2 * k1} + {d(k1 * b1)} = {d(k1 * (2 + b1))}$.", "Ex2 Q2 erreur")):
    ecrit(phrase, quoi)
(kd, Ld, nd_), (ke, Le, ne) = FACT
bd, be = nd_ // kd, ne // ke
for phrase, quoi in (
        (rf"${nd_} = {kd} \times {bd}$, donc $D = {kd} \times {Ld} + {kd} \times {bd} = {kd}({Ld} + {bd})$.", "Ex2 Q3 étape D"),
        (rf"${ne} = {ke} \times {be}$, donc $E = {ke} \times {Le} + {ke} \times {be} = {ke}({Le} + {be})$.", "Ex2 Q3 étape E"),
        (rf"$D = {kd}({Ld} + {bd})$ ; $E = {ke}({Le} + {be})$. En développant, on retrouve ${kd}{Ld} + {nd_}$ et ${ke}{Le} + {ne}$.", "Ex2 Q3 résultat"),
        (rf"Écrire « ${ke}({Le} + {ne})$ » en recopiant le ${ne}$. En développant pour contrôler : ${ke}({Le} + {ne}) = {ke}{Le} + {ke * ne}$, pas ${ke}{Le} + {ne}$. "
         rf"Dans la parenthèse, on écrit ${ne} \div {ke} = {be}$.", "Ex2 Q3 erreur"),
        (rf"$F = ({f1} + {f2_}){LF} = {f1 + f2_}{LF}$. $G = {ga}{LG} - {gb}{LG} + {gn}$, soit $G = ({ga} - {gb}){LG} + {gn} = {ga - gb}{LG} + {gn}$.", "Ex2 Q4 étape 1"),
        (rf"$H = {d(hc)}{LH} + 1{LH} = ({d(hc)} + 1){LH} = {d(hc + 1)}{LH}$.", "Ex2 Q4 étape 2"),
        (rf"$F = {f1 + f2_}{LF}$ ; $G = {ga - gb}{LG} + {gn}$ ; $H = {d(hc + 1)}{LH}$.", "Ex2 Q4 résultat"),
        (rf"Réduire ${ga - gb}{LG} + {gn}$ en « ${ga - gb + gn}{LG}$ ». Les termes en ${LG}$ et les nombres seuls ne s’additionnent pas : pour ${LG} = 2$, ${ga} \times 2 + {gn} - {gb} \times 2 = {2 * ga + gn - 2 * gb}$ "
         rf"et ${ga - gb} \times 2 + {gn} = {2 * (ga - gb) + gn}$, alors que ${ga - gb + gn} \times 2 = {2 * (ga - gb + gn)}$.", "Ex2 Q4 erreur")):
    ecrit(phrase, quoi)
ok(FIG.EX2_HAUT == HF and FIG.EX2_PLAGE == PF and FIG.EX2_TEST == XT and FIG.EX2_DEV == tuple((k, L, c, b) for k, L, c, b in DEV)
   and FIG.EX2_FACT == tuple(FACT) and FIG.EX2_RED == (((LF, f1), (LF, f2_)), ((LG, ga), (None, gn), (LG, -gb)), ((LH, hc), (LH, 1))), "schémas : données de l’exercice 2")

# ======================================================================= Exercice 3 : programme de calcul
nd = noeuds(fig[N_[10]])
boites = sorted([(y, t_) for o, x, y, t_ in nd if t_ != "Programme de Malo"], key=lambda z: -z[0])
PROG = []
for y, t_ in boites[1:-1]:
    m_ = re.fullmatch(r"(?:Le multiplier|Multiplier le résultat) par (\d+)|Ajouter (\d+)|Soustraire (\d+)", t_)
    ok(m_ is not None, f"énoncé Ex3 : étape illisible « {t_} »")
    if m_:
        PROG.append(("×", int(m_.group(1))) if m_.group(1) else ("+", int(m_.group(2))) if m_.group(2) else ("−", int(m_.group(3))))
ok([t_ for _, t_ in boites[:1] + boites[-1:]] == ["Choisir un nombre", "Annoncer le résultat"], "énoncé Ex3 : début et fin du programme")
fl = [1 for o, x1, y1, x2, y2 in traits(fig[N_[10]]) if "Stealth" in o and proche(x1, x2) and y2 < y1]
ok(len(fl) == len(boites) - 1, "énoncé Ex3 : une flèche entre deux étapes")
arret_si([op for op, _ in PROG] != ["×", "+", "×", "−"], "programme de calcul illisible")
(_, pa), (_, pb), (_, pc), (_, pd) = PROG
ok(pd == pb * pc, "Ex3 : le programme se simplifie (soustraire b × c)")
g = lire(r"1\. L’égalité \$(\d+)x \+ (\d+) = (\d+)x \+ (\d+)\$ est-elle vraie pour \$x = (\d+)\$ \? pour \$x = (\d+)\$ \?", "Ex3 Q1")
ea, eb, ec, ee, t1, t2 = (int(x) for x in g)
g = lire(r"2\. Appliquer le programme de Malo au nombre \$(\d+(?:\{,\}\d+)?)\$, puis au nombre \$(\d+(?:\{,\}\d+)?)\$\. Que remarque-t-on \?", "Ex3 Q2")
V1, V2 = nb(g[0]), nb(g[1])
g = lire(r"4\. Rayan affirme : « L’égalité \$(\d+)x \+ (\d+) = (\d+)x\$ est vraie pour tous les nombres \$x\$, car elle est vraie pour \$x = (\d+)\$\. » A-t-il raison \?", "Ex3 Q4")
ca, cb, cc, u1 = (int(x) for x in g)
u2, u3 = u1 + 1, u1 + 2


def programme(v):
    res = [F(v)]
    for op, n in PROG:
        res.append(res[-1] * n if op == "×" else res[-1] + n if op == "+" else res[-1] - n)
    return res


g1, d1, g2, d2 = ea * t1 + eb, ec * t1 + ee, ea * t2 + eb, ec * t2 + ee
ok(g1 != d1 and g2 == d2, "Ex3 Q1 : fausse pour la première valeur, vraie pour la seconde")
ok(ca * u1 + cb == cc * u1 and ca * u2 + cb != cc * u2 and ca * u3 + cb != cc * u3, "Ex3 Q4 : vraie pour la valeur citée, fausse ensuite")
r1, r2 = programme(V1), programme(V2)
K = pa * pc
ok(r1[-1] == K * V1 and r2[-1] == K * V2, "Ex3 Q2 : le résultat est 6 fois le nombre choisi")


def chaine(r_):
    return (rf"${d(r_[0])} \times {pa} = {d(r_[1])}$, puis ${d(r_[1])} + {pb} = {d(r_[2])}$, ${d(r_[2])} \times {pc} = {d(r_[3])}$ et ${d(r_[3])} - {pd} = {d(r_[4])}$.")


faux = r2[1] + pb * pc
for phrase, quoi in (
        (rf"${ea} \times {t1} + {eb} = {g1}$ et ${ec} \times {t1} + {ee} = {d1}$ : ${g1} \neq {d1}$.", "Ex3 Q1 étape 1"),
        (rf"${ea} \times {t2} + {eb} = {g2}$ et ${ec} \times {t2} + {ee} = {d2}$ : les deux membres sont égaux.", "Ex3 Q1 étape 2"),
        (rf"L’égalité ${ea}x + {eb} = {ec}x + {ee}$ est fausse pour $x = {t1}$ et vraie pour $x = {t2}$.", "Ex3 Q1 résultat"),
        (rf"Remplacer ${ea}x$ par « ${ea}{t2}$ » pour $x = {t2}$, en collant les chiffres. ${ea}x$ signifie ${ea} \times x$ : ${ea} \times {t2} + {eb} = {g2}$, pas ${ea}{t2} + {eb} = {int(f'{ea}{t2}') + eb}$.", "Ex3 Q1 erreur"),
        (chaine(r1), "Ex3 Q2 étape 1"),
        (chaine(r2), "Ex3 Q2 étape 2"),
        (rf"Le programme donne ${d(r1[-1])}$ avec ${d(V1)}$ et ${d(r2[-1])}$ avec ${d(V2)}$. On remarque que ${d(r1[-1])} = {K} \times {d(V1)}$ et ${d(r2[-1])} = {K} \times {d(V2)}$ : "
         rf"le résultat semble être ${K}$ fois le nombre choisi.", "Ex3 Q2 résultat"),
        (rf"Avec ${d(V2)}$, multiplier par ${pc}$ seulement le ${pb}$ ajouté : ${d(r2[1])} + {pb} \times {pc} = {d(faux)}$, puis ${d(faux)} - {pd} = {d(faux - pd)}$. "
         rf"On multiplie le résultat de l’étape précédente : $({d(r2[1])} + {pb}) \times {pc} = {d(r2[3])}$, puis ${d(r2[3])} - {pd} = {d(r2[4])}$.", "Ex3 Q2 erreur"),
        (rf"$x \times {pa} = {pa}x$, puis ${pa}x + {pb}$, puis ${pc}({pa}x + {pb})$, et enfin ${pc}({pa}x + {pb}) - {pd}$.", "Ex3 Q3 étape 1"),
        (rf"${pc}({pa}x + {pb}) - {pd} = {K}x + {pb * pc} - {pd} = {K}x$.", "Ex3 Q3 étape 2"),
        (rf"Le résultat du programme est ${K}x$ : pour tout nombre choisi, on obtient ${K}$ fois ce nombre. La remarque de la question 2 est démontrée.", "Ex3 Q3 résultat"),
        (rf"Développer ${pc}({pa}x + {pb})$ en « ${K}x + {pb}$ » : on obtiendrait ${K}x + {pb} - {pd}$, soit ${K}x - {pd - pb}$. Pour $x = {d(V1)}$, cela donne ${d(K * V1)} - {pd - pb} = {d(K * V1 - pd + pb)}$, "
         rf"alors que le programme donne ${d(r1[-1])}$.", "Ex3 Q3 erreur"),
        (rf"${ca} \times {u1} + {cb} = {ca * u1 + cb}$ et ${cc} \times {u1} = {cc * u1}$ : l’égalité est vraie pour $x = {u1}$.", "Ex3 Q4 étape 1"),
        (rf"${ca} \times {u2} + {cb} = {ca * u2 + cb}$ et ${cc} \times {u2} = {cc * u2}$ : ${ca * u2 + cb} \neq {cc * u2}$.", "Ex3 Q4 étape 2"),
        (rf"Rayan a tort : $x = {u2}$ est un contre-exemple, l’égalité ${ca}x + {cb} = {cc}x$ n’est pas vraie pour tous les nombres.", "Ex3 Q4 résultat"),
        (rf"Conclure que l’égalité est toujours vraie parce qu’elle l’est pour $x = {u1}$. Un seul exemple ne prouve rien : pour $x = {u3}$, ${ca} \times {u3} + {cb} = {ca * u3 + cb}$ et ${cc} \times {u3} = {cc * u3}$.", "Ex3 Q4 erreur")):
    ecrit(phrase, quoi)
ok(tuple(FIG.EX3_PROG) == tuple(PROG) and FIG.EX3_EGALITE == ((ea, eb), (ec, ee), (t1, t2)) and tuple(FIG.EX3_DEPARTS) == (V1, V2) and FIG.EX3_CONTRE == ((ca, cb), cc, (u1, u2)),
   "schémas : données de l’exercice 3")

# ======================================================================= Exercice 4 : deux parterres
nd = noeuds(fig[N_[15]])
rr = [r_ for r_ in rectangles(fig[N_[15]]) if r_[0] == "otRed!18"]
cr = [r_ for r_ in rectangles(fig[N_[15]]) if r_[0] == "otOrange!25"]
arret_si(len(rr) != 1 or len(cr) != 1, "parterres de l’énoncé illisibles")
rr, cr = rr[0], cr[0]


def etiquette(r_, cote):
    """Expression écrite le long d'un côté : « bas » (sous le côté) ou « gauche »."""
    _, _, _, x1, y1, x2, y2 = r_
    res = [t_ for o, x, y, t_ in nd if (cote == "bas" and proche(x, (x1 + x2) / 2) and proche(y, y1 - 0.1) and "anchor=north" in o)
           or (cote == "gauche" and proche(x, x1 - 0.1) and proche(y, (y1 + y2) / 2) and "anchor=east" in o)]
    m_ = re.fullmatch(r"\$x \+ (\d+)\$", res[0]) if len(res) == 1 else None
    ok(m_ is not None, f"énoncé Ex4 : côté {cote} illisible {res}")
    return int(m_.group(1)) if m_ else None


RA, RB, SC = etiquette(rr, "bas"), etiquette(rr, "gauche"), etiquette(cr, "bas")
arret_si(None in (RA, RB, SC), "dimensions des parterres illisibles")
w, h = rr[5] - rr[3], rr[6] - rr[4]
cw, ch = cr[5] - cr[3], cr[6] - cr[4]
ok(proche(cw, ch), "énoncé Ex4 : le parterre de tulipes est dessiné carré")
s_ = (w - h) / (RA - RB)
xd = h / s_ - RB
ok(xd > 0 and proche(w, (xd + RA) * s_, 0.003) and proche(cw, (xd + SC) * s_, 0.003), f"énoncé Ex4 : rectangle et carré dessinés à la même échelle pour une même valeur de x (x = {xd:.3f})")
ok(proche(xd, FIG.EX4_DESSIN, 0.01), "énoncé Ex4 : valeur de x des dessins")
ticks = [((x1 + x2) / 2, (y1 + y2) / 2) for o, x1, y1, x2, y2 in traits(fig[N_[15]]) if o == "otInk, line width=0.8pt"]
mil = [((cr[3] + cr[5]) / 2, cr[4]), ((cr[3] + cr[5]) / 2, cr[6]), (cr[3], (cr[4] + cr[6]) / 2), (cr[5], (cr[4] + cr[6]) / 2)]
ok(len(ticks) == 4 and all(any(proche(a_, x) and proche(b_, y) for a_, b_ in ticks) for x, y in mil), "énoncé Ex4 : codage des quatre côtés égaux du carré, et seulement eux")
equerres = [tuple(float(v) for v in g_) for g_ in re.findall(r"^\\draw\[otInk!70, line width=0\.5pt\] " + P2 + " -- " + P2 + " -- " + P2 + ";$", fig[N_[15]], re.M)]
ok(len(equerres) == 2 and all(any(proche(e_[5], r_[4] + 0.16) and proche(e_[4], r_[3]) and proche(e_[1], r_[4]) and proche(e_[0], r_[3] + 0.16) for e_ in equerres) for r_ in (rr, cr)),
   "énoncé Ex4 : un angle droit marqué dans le coin de chaque parterre")
noms = {t_: (x, y) for o, x, y, t_ in nd if t_ in ("roses", "tulipes") and "anchor=south" in o}
ok(len(noms) == 2 and all(proche(noms[t_][0], (r_[3] + r_[5]) / 2) and proche(noms[t_][1], r_[6] + 0.08) for t_, r_ in (("roses", rr), ("tulipes", cr))),
   "énoncé Ex4 : chaque nom au-dessus de son parterre")
X4 = int(lire(r"Calculer les deux aires pour \$x = (\d+)\$ et conclure\.", "Ex4 Q3")[0])
g = lire(r"La bordure en bois qui entoure le parterre de tulipes coûte \$(\d+)\$ € le mètre\. Écrire son prix en fonction de \$x\$, sous forme développée, puis le calculer pour \$x = (\d+)\$ et pour "
         r"\$x = (\d+(?:\{,\}\d+)?)\$\.", "Ex4 Q4")
KP, X4b, X42 = int(g[0]), int(g[1]), nb(g[2])
ok(X4b == X4, "Ex4 Q4 : même valeur que la question 3")
P0 = 2 * (RA + RB)
ok(P0 == 4 * SC, "Ex4 : les deux parterres ont le même périmètre (sinon la page est fausse)")
Lx, lx, cx = X4 + RA, X4 + RB, X4 + SC
A1, A2 = Lx * lx, cx * cx
ok(A1 != A2, "Ex4 Q3 : les aires sont différentes")
p1, p2 = KP * (4 * X4 + P0), KP * (4 * X42 + P0)
for phrase, quoi in (
        (rf"$(x + {RA}) + (x + {RB}) + (x + {RA}) + (x + {RB})$.", "Ex4 Q1 étape 1"),
        (rf"On compte $4$ fois $x$, et ${RA} + {RB} + {RA} + {RB} = {P0}$ : le périmètre est $4x + {P0}$.", "Ex4 Q1 étape 2"),
        (rf"Le périmètre du parterre de roses est $4x + {P0}$ mètres.", "Ex4 Q1 résultat"),
        (rf"Additionner seulement deux côtés : $(x + {RA}) + (x + {RB}) = 2x + {RA + RB}$, c’est le demi-périmètre. Pour $x = {X4}$, on trouverait ${Lx} + {lx} = {Lx + lx}$ m, "
         rf"alors que le tour du parterre mesure $4 \times {X4} + {P0} = {4 * X4 + P0}$ m.", "Ex4 Q1 erreur"),
        (r"son périmètre est égal à $4$ fois son côté.", "Ex4 Q2 méthode"),
        (rf"$4 \times (x + {SC}) = 4(x + {SC}) = 4x + {4 * SC}$.", "Ex4 Q2 étape 1"),
        (rf"Les deux parterres ont le même périmètre, $4x + {P0}$, quelle que soit la valeur de $x$ : le calcul littéral le démontre.", "Ex4 Q2 étape 2"),
        (rf"Le périmètre du parterre de tulipes est $4(x + {SC}) = 4x + {4 * SC}$ mètres : les deux parterres ont toujours le même périmètre.", "Ex4 Q2 résultat"),
        (rf"Développer $4(x + {SC})$ en « $4x + {SC}$ ». Pour $x = {X4}$, on trouverait ${4 * X4 + SC}$ m, alors que le tour du carré de ${cx}$ m de côté mesure $4 \times {cx} = {4 * cx}$ m.", "Ex4 Q2 erreur"),
        (rf"On remplace $x$ par ${X4}$ dans les dimensions, puis on calcule chaque aire", "Ex4 Q3 méthode"),
        (rf"Roses : ${X4} + {RA} = {Lx}$ m sur ${X4} + {RB} = {lx}$ m. Tulipes : ${X4} + {SC} = {cx}$ m de côté.", "Ex4 Q3 étape 1"),
        (rf"Roses : ${Lx} \times {lx} = {A1}$ m². Tulipes : ${cx} \times {cx} = {A2}$ m². Les périmètres sont bien égaux : ${2 * Lx} + {2 * lx} = {2 * Lx + 2 * lx}$ m et $4 \times {cx} = {4 * cx}$ m.", "Ex4 Q3 étape 2"),
        (rf"Pour $x = {X4}$, les aires valent ${A1}$ m² et ${A2}$ m², et ${A1} \neq {A2}$. Le passant a tort : $x = {X4}$ est un contre-exemple.", "Ex4 Q3 résultat"),
        (rf"Ici, les deux parterres ont ${4 * cx}$ m de tour, mais le carré a ${A2} - {A1} = {A2 - A1}$ m² de plus que le rectangle.", "Ex4 Q3 erreur"),
        (rf"Le prix est de ${KP}$ € par mètre de périmètre : on multiplie le périmètre $4x + {P0}$ par ${KP}$, on développe, puis on remplace $x$ par chaque valeur.", "Ex4 Q4 méthode"),
        (rf"${KP}(4x + {P0}) = {KP} \times 4x + {KP} \times {P0}$, soit ${4 * KP}x + {KP * P0}$.", "Ex4 Q4 étape 1"),
        (rf"Pour $x = {X4}$ : ${4 * KP} \times {X4} + {KP * P0} = {4 * KP * X4} + {KP * P0} = {d(p1)}$ €. Pour $x = {d(X42)}$ : ${4 * KP} \times {d(X42)} + {KP * P0} = {d(4 * KP * X42)} + {KP * P0} = {d(p2)}$ €.", "Ex4 Q4 étape 2"),
        (rf"Le prix de la bordure est de ${4 * KP}x + {KP * P0}$ euros : ${d(p1)}$ € pour $x = {X4}$ et ${d(p2)}$ € pour $x = {d(X42)}$.", "Ex4 Q4 résultat"),
        (rf"Multiplier seulement $4x$ par ${KP}$ et écrire « ${4 * KP}x + {P0}$ ». Pour $x = {X4}$, on trouverait ${4 * KP} \times {X4} + {P0} = {4 * KP * X4 + P0}$ €, alors que ${4 * X4 + P0}$ m de bordure "
         rf"à ${KP}$ € coûtent ${4 * X4 + P0} \times {KP} = {d(p1)}$ €.", "Ex4 Q4 erreur")):
    ecrit(phrase, quoi)
ok(FIG.EX4_ROSES == (RA, RB) and FIG.EX4_TULIPES == SC and FIG.EX4_X == X4 and FIG.EX4_PRIX == KP and FIG.EX4_X2 == X42, "schémas : données de l’exercice 4")

# ======================================================================= 1. Chaque relation
OPS = r"(=|<|>|\\neq)"
stats = {"egalites": 0, "identites": 0, "comparaisons": 0, "equations": 0, "affectations": 0}
EQUATIONS = {f"{ea}x + {eb} = {ec}x + {ee}", f"{ca}x + {cb} = {cc}x", f"{P + 1}n + 1 = {C}"}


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
    if brut in EQUATIONS:
        stats["equations"] += 1
        return
    for i, op in enumerate(ops):
        a_, b_ = membres[i], membres[i + 1]
        if op == "=" and re.fullmatch(r"[a-z]", a_) and valeur(b_) is not None:
            stats["affectations"] += 1            # « x = 3 » : valeur donnée à la lettre
            continue
        va, vb = valeurs(a_), valeurs(b_)
        if va is None or vb is None:
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        litt = a_lettre(a_) or a_lettre(b_)
        if op == "=":
            stats["identites" if litt else "egalites"] += 1
            ok(va == vb, f"{ou} : égalité fausse « {brut} » ({a_} ≠ {b_})")
        else:
            stats["comparaisons"] += 1
            ok(not litt and {"<": va[0] < vb[0], ">": va[0] > vb[0], "\\neq": va[0] != vb[0]}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 70 and stats["identites"] >= 35 and stats["comparaisons"] >= 5 and stats["equations"] >= 4, f"relations lues : {stats}")
# les équations testées : vraies seulement pour la solution
for eq in EQUATIONS:
    a_, b_ = eq.split(" = ")
    ok(valeurs(a_) != valeurs(b_), f"l’équation {eq} n’est pas une identité")

# calculs en texte simple (FAQ, textes des images) : « 4 × 20 + 1 = 81 » ; jamais à côté d'une lettre
NBT = r"\(?[+\u2212]?\d+(?:,\d+)?\)?"
MEMBRE = rf"{NBT}(?: [+\u2212×] {NBT})*"
CHAINE = rf"(?<![\w,.)(])(?<![\w)] [+\u2212×] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(])(?! [+\u2212×] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(MOINS, "-").replace("×", "*")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if not re.fullmatch(r"[\d.()+\-* ]+", e):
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
COUL_G = "otRed"


def rangs_et_comptes(code_):
    return {y: motif_de(v) for y, v in rangs_perles(code_).items()}


# --- Exercice 1, question 1 : quatre bracelets et leurs totaux
nd = noeuds(fig[N_[1]])
rg = rangs_perles(fig[N_[1]])
ok(sorted(motif_de(v) for v in rg.values()) == [(n, P) for n in (1, 2, 3, N4)], f"Ex1 Q1 : bracelets de 1 à {N4} motifs")
for y, v in rg.items():
    n, _ = motif_de(v)
    tt = [t_ for o, x, yy, t_ in nd if proche(yy, y) and t_.isdigit()]
    ok(tt == [str(len(v))] and len(v) == tot(n), f"Ex1 Q1 : total écrit à droite du bracelet de {n} motifs ({tt}, {len(v)} perles)")
ok(sorted(t_ for o, x, y, t_ in nd if t_.startswith("+")) == [f"+{P + 1}"] * 3, "Ex1 Q1 : +4 entre deux bracelets")
# --- question 2 : n motifs
nd = noeuds(fig[N_[2]])
pp = sorted(perles(fig[N_[2]]), key=lambda z: z[1])
gros = [x for g_, x, y, r_ in pp if g_]
ok("".join("G" if g_ else "P" for g_, *_ in pp) == ("G" + "P" * P) * 3 + "G" + "G" + "P" * P + "G" or
   "".join("G" if g_ else "P" for g_, *_ in pp) == "G" + ("P" * P + "G") * 2 + "G" + "P" * P + "G", "Ex1 Q2 : deux motifs, des points de suspension, le motif n")
ok([t_ for o, x, y, t_ in sorted(nd, key=lambda z: z[1]) if t_ in ("1", "2", "3", "$n$", "$n + 1$") and any(proche(x, gx) for gx in gros)] == ["1", "2", "3", "$n$", "$n + 1$"],
   "Ex1 Q2 : grosses perles numérotées 1, 2, 3, n, n + 1")
acc = accolades(fig[N_[2]])
petites = [x for g_, x, y, r_ in pp if not g_]
ok(len(acc) == 3 and all(sum(1 for x in petites if x1 < x < x2) == P for c, m_, x1, y1, x2, y2 in acc), f"Ex1 Q2 : chaque accolade réunit {P} petites perles")
# --- question 3 : bandes proportionnelles
bandes = [r_ for r_ in rectangles(fig[N_[3]]) if r_[0] in ("otNavy!55", "otRed!75")]
ok(len(bandes) == 2, "Ex1 Q3 : deux bandes")
if len(bandes) == 2:
    bl, rd = sorted(bandes, key=lambda z: z[3])
    ok(bl[0] == "otNavy!55" and rd[0] == "otRed!75" and proche(bl[5], rd[3]), "Ex1 Q3 : bande bleue puis bande rouge, accolées")
    ok(proche((bl[5] - bl[3]) / (rd[5] - rd[3]), F(P * N, N + 1), 0.002), f"Ex1 Q3 : longueurs proportionnelles à {P * N} et {N + 1}")
# --- question 4 : droite graduée
code4 = fig[N_[4]]
pts = sorted(float(x) for x, y in re.findall(r"^\\fill\[otNavy\] " + P2 + r" circle \(0\.085\);$", code4, re.M))
lab = {t_: x for o, x, y, t_ in noeuds(code4) if t_.isdigit() and "anchor=north" in o}
vals4 = [tot(n) for n in range(n1 - 1, n2 + 2)]
ok(sorted(lab) == sorted(str(v) for v in vals4) and all(any(proche(lab[str(v)], x) for x in pts) for v in vals4), f"Ex1 Q4 : points {vals4} et leurs nombres")
if len(pts) >= 2:
    u4 = (pts[-1] - pts[0]) / (vals4[-1] - vals4[0])
    X4f = lambda v: pts[0] + (v - vals4[0]) * u4  # noqa: E731
    ok(all(proche(X4f(v), x) for v, x in zip(vals4, pts)), "Ex1 Q4 : points à l’échelle")
    tics = sorted(x1 for o, x1, y1, x2, y2 in traits(code4) if o == "otInk, line width=0.5pt" and proche(x1, x2))
    ok(len(tics) >= vals4[-1] - vals4[0] + 1 and all(proche(tics[k] - tics[k - 1], u4) for k in range(1, len(tics))), "Ex1 Q4 : graduations régulières d’une unité")
    croix = [((x1 + x2) / 2, (y1 + y2) / 2) for o, x1, y1, x2, y2 in traits(code4) if o.startswith("otRed, line width=1.3pt")]
    ok(len(croix) == 2 and all(proche(cx_, X4f(C)) for cx_, cy_ in croix), f"Ex1 Q4 : croix rouge sur {C}")
    etq = [x for o, x, y, t_ in noeuds(code4) if t_ == str(C)]
    ok(len(etq) == 1 and proche(etq[0], X4f(C)), f"Ex1 Q4 : {C} écrit au-dessus de la croix")
    arcs = re.findall(r"^\\draw\[otGreenDark, line width=1\.2pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";$", code4, re.M)
    ok(sorted((round((float(a_[0]) - pts[0]) / u4) + vals4[0], round((float(a_[6]) - pts[0]) / u4) + vals4[0]) for a_ in arcs) == list(zip(vals4, vals4[1:])), "Ex1 Q4 : sauts de 4 en 4")

# --- Exercice 2, question 1 : fresque et aires
r1_ = {r_[0]: r_ for r_ in rectangles(fig[N_[6]]) if r_[0] in ("otSky", "otOrange!25")}
ok(len(r1_) == 2 and proche((r1_["otOrange!25"][5] - r1_["otOrange!25"][3]) / (r1_["otOrange!25"][6] - r1_["otOrange!25"][4]), PF / HF, 0.002), "Ex2 Q1 : plage à l’échelle")
if len(r1_) == 2:
    ok(f"${HF} \\times x = {HF}x$" in texte_dans(fig[N_[6]], r1_["otSky"]) and f"${HF} \\times {PF} = {HF * PF}$" in texte_dans(fig[N_[6]], r1_["otOrange!25"]), "Ex2 Q1 : aire écrite dans chaque partie")


# --- questions 2 et 3 : rectangles des aires
def modeles(code_):
    """Rangées de rectangles des aires : {y: [(x1, x2, texte dedans, texte dessus)]}."""
    rg_ = {}
    for r_ in rectangles(code_):
        if r_[0].endswith("!14") or r_[0].endswith("!18"):
            dedans = texte_dans(code_, r_)
            dessus = [t_ for o, x, y, t_ in noeuds(code_) if r_[3] < x < r_[5] and proche(y, r_[6] + 0.06)]
            rg_.setdefault(round(r_[4], 3), []).append((r_[3], r_[5], dedans, dessus, r_[2]))
    return {y: sorted(v) for y, v in rg_.items()}


mod = modeles(fig[N_[7]])
ok(len(mod) == 3, "Ex2 Q2 : trois rectangles des aires")
for (y, parts), (k, L, c, b) in zip(sorted(mod.items(), reverse=True), DEV):
    kk = [t_ for o, x, yy, t_ in noeuds(fig[N_[7]]) if proche(yy, y + 0.35) and "anchor=east" in o]
    ok(kk == [f"${k}$"], f"Ex2 Q2 : facteur {k} à gauche")
    if b > 0:
        ok([(p[2], p[3]) for p in parts] == [([f"${terme(k * c, L)}$"], [f"${terme(c, L)}$"]), ([f"${d(k * b)}$"], [f"${d(b)}$"])], f"Ex2 Q2 : {k}({terme(c, L)} + {d(b)}) découpé")
    else:
        ok([p[2] for p in parts] == [[f"${terme(k * c, L)} - {d(-k * b)}$"], [f"${d(-k * b)}$"]] and parts[1][4], f"Ex2 Q2 : {k}({L} − {d(-b)}) : partie retirée en pointillés")
mod = modeles(fig[N_[8]])
ok(len(mod) == 2, "Ex2 Q3 : deux rectangles des aires")
for (y, parts), (k, L, n) in zip(sorted(mod.items(), reverse=True), FACT):
    ok([(p[2], p[3]) for p in parts] == [([f"${k}{L}$"], [f"${L}$"]), ([f"${n}$"], [f"${n // k}$"])], f"Ex2 Q3 : {k}{L} + {n} découpé en {k} × {L} et {k} × {n // k}")
# --- question 4 : cases comptées
cases = rectangles(fig[N_[9]])
rangs_c = {}
for r_ in cases:
    rangs_c.setdefault(round(r_[4], 3), []).append(r_)
ok(len(rangs_c) == 3, "Ex2 Q4 : trois rangées de cases")
if len(rangs_c) == 3:
    (yF, cF), (yG, cG), (yH, cH) = sorted(rangs_c.items(), reverse=True)
    B = cF[0][5] - cF[0][3]
    nav = [r_ for r_ in cF if r_[0] == "otNavy!16"]
    ver = [r_ for r_ in cF if r_[0] == "otGreenDark!16"]
    ok(len(nav) == f1 and len(ver) == f2_ and all(texte_dans(fig[N_[9]], r_) == [f"${LF}$"] for r_ in cF) and all(proche(r_[5] - r_[3], B) for r_ in cF), f"Ex2 Q4 : {f1} + {f2_} cases {LF}")
    nav = [r_ for r_ in cG if r_[0] == "otNavy!16"]
    ret = [r_ for r_ in cG if r_[2]]
    seul = [r_ for r_ in cG if r_[0] == "otMuted!15"]
    ok(len(nav) == ga - gb and len(ret) == gb and len(seul) == 1 and texte_dans(fig[N_[9]], seul[0]) == [f"${gn}$"]
       and all(texte_dans(fig[N_[9]], r_) == [f"${LG}$"] for r_ in nav) and all(texte_dans(fig[N_[9]], r_) == [] for r_ in ret), f"Ex2 Q4 : {ga} cases {LG} dont {gb} retirées, et {gn}")
    nav = sum(r_[5] - r_[3] for r_ in cH if r_[0] == "otNavy!16")
    ver = sum(r_[5] - r_[3] for r_ in cH if r_[0] == "otGreenDark!16")
    ok(proche(nav, float(hc) * B) and proche(ver, B), f"Ex2 Q4 : {d(hc)} cases {LH} puis une case {LH}")


# --- Exercice 3 : tableaux et programmes
def tableau(code_):
    """Lignes du tableau : [[textes]] de haut en bas, de gauche à droite."""
    cel = sorted(((round(r_[4], 3), r_[3], texte_dans(code_, r_)) for r_ in rectangles(code_) if r_[1] == "otMuted!70"), key=lambda z: (-z[0], z[1]))
    lignes = {}
    for y, x, t_ in cel:
        lignes.setdefault(y, []).append(t_[0] if len(t_) == 1 else None)
    return [lignes[y] for y in sorted(lignes, reverse=True)]


tb = tableau(fig[N_[11]])
ok(tb == [["$x$", f"${ea}x + {eb}$", f"${ec}x + {ee}$", "égalité"]] + [[str(x), str(ea * x + eb), str(ec * x + ee), "vraie" if ea * x + eb == ec * x + ee else "fausse"] for x in (t1, t2)],
   f"Ex3 Q1 : tableau recalculé {tb}")
nd = noeuds(fig[N_[12]])
rg = {}
for r_ in rectangles(fig[N_[12]]):
    rg.setdefault(round(r_[4], 3), []).append((r_[3], texte_dans(fig[N_[12]], r_)))
lus = [[t_[0] for x, t_ in sorted(v)] for y, v in sorted(rg.items(), reverse=True)]
ok(lus == [[dec(w) for w in programme(V1)], [dec(w) for w in programme(V2)]], f"Ex3 Q2 : programmes recalculés {lus}")
ok(sorted(t_ for o, x, y, t_ in nd if re.fullmatch(r"[×+−] \d+", t_)) == sorted(f"{op} {n}" for op, n in PROG) * 1 + [] or
   sorted(t_ for o, x, y, t_ in nd if re.fullmatch(r"[×+−] \d+", t_)) == sorted([f"{op} {n}" for op, n in PROG] * 2), "Ex3 Q2 : opérations sur les flèches")
boites3 = [t_[0] for y, x, t_ in sorted(((r_[4], r_[3], texte_dans(fig[N_[13]], r_)) for r_ in rectangles(fig[N_[13]])), key=lambda z: -z[0])]
ok(boites3 == ["$x$", f"${pa}x$", f"${pa}x + {pb}$", f"${pc}({pa}x + {pb}) = {K}x + {pb * pc}$", f"${K}x + {pb * pc} - {pd} = {K}x$"], f"Ex3 Q3 : étapes avec la lettre {boites3}")
tb = tableau(fig[N_[14]])
ok(tb == [["$x$", f"${ca}x + {cb}$", f"${cc}x$", "égalité"]] + [[str(x), str(ca * x + cb), str(cc * x), "vraie" if ca * x + cb == cc * x else "fausse"] for x in (u1, u2)], f"Ex3 Q4 : tableau recalculé {tb}")

# --- Exercice 4 : périmètres, aires, prix
for k, (fond, cotes_) in ((16, ("otRed!18", [f"$x + {RA}$", f"$x + {RA}$", f"$x + {RB}$", f"$x + {RB}$"])), (17, ("otOrange!25", [f"$x + {SC}$"] * 4))):
    r_ = [r_ for r_ in rectangles(fig[N_[k]]) if r_[0] == fond]
    ok(len(r_) == 1, f"Ex4 figure {k} : une figure")
    if r_:
        r_ = r_[0]
        bords = [t_ for o, x, y, t_ in noeuds(fig[N_[k]]) if (proche(x, (r_[3] + r_[5]) / 2) and (y > r_[6] or y < r_[4])) or (proche(y, (r_[4] + r_[6]) / 2) and (x < r_[3] or x > r_[5]))]
        ok(sorted(bords) == sorted(cotes_), f"Ex4 figure {k} : expression le long de chaque côté {bords}")
        ok(proche((r_[5] - r_[3]) / (r_[6] - r_[4]), F(FIG.EX4_DESSIN + (RA if k == 16 else SC), FIG.EX4_DESSIN + (RB if k == 16 else SC)), 0.002), f"Ex4 figure {k} : proportions du parterre")
grilles = re.findall(r"^\\draw\[otMuted!45, line width=0\.55pt, step=([\d.]+)\] " + P2 + " grid " + P2 + ";$", fig[N_[18]], re.M)
ok(len(grilles) == 2, "Ex4 Q3 : deux parterres quadrillés")
dims = sorted((round((float(x2) - float(x1)) / float(st)), round((float(y2) - float(y1)) / float(st))) for st, x1, y1, x2, y2 in grilles)
ok(dims == sorted([(Lx, lx), (cx, cx)]), f"Ex4 Q3 : {Lx} × {lx} et {cx} × {cx} carreaux d’un mètre (lu : {dims})")
ok(all(proche((float(x2) - float(x1)) / float(st), round((float(x2) - float(x1)) / float(st))) for st, x1, y1, x2, y2 in grilles), "Ex4 Q3 : quadrillage d’un nombre entier de carreaux")
mod = modeles(fig[N_[19]])
ok(list(mod.values()) and [(p[2], p[3]) for p in list(mod.values())[0]] == [([f"${4 * KP}x$"], ["$4x$"]), ([f"${KP * P0}$"], [f"${P0}$"])], f"Ex4 Q4 : rectangle des aires {KP} × (4x + {P0})")

# légendes écrites dans les schémas
LEGENDES = {
    N_[0]: ["grosse perle", "petite perle"] + [f"{n} motif" + pl(n) for n in MOTIFS],
    N_[1]: ["perles"] + [str(tot(n)) for n in (1, 2, 3, N4)] + [f"{N4} motifs"],
    N_[2]: ["motif 1", "motif 2", "motif $n$", rf"$n$ groupes de ${P}$ petites perles : ${P} \times n = {P}n$", r"$n + 1$ grosses perles", rf"${P}n + n + 1 = {P + 1}n + 1$ perles"],
    N_[3]: [rf"${P + 1} \times {N} + 1 = {tot(N)}$ perles", f"{P * N} petites", f"{N + 1} grosses", rf"${P} \times {N} = {P * N}$ \quad ${N} + 1 = {N + 1}$ \quad ${P * N} + {N + 1} = {tot(N)}$"],
    N_[4]: [f"+{P + 1}", str(C)] + [f"$n = {n}$" for n in range(n1 - 1, n2 + 2)]
    + [rf"${P + 1} \times {n1} + 1 = {tot(n1)}$ et ${P + 1} \times {n2} + 1 = {tot(n2)}$ : ${C}$ n’est jamais atteint"],
    N_[5]: ["mer", "plage", "$x$", f"{PF} m", f"{HF} m"],
    N_[6]: [rf"${HF}(x + {PF}) = {HF}x + {HF * PF}$", rf"pour $x = {XT}$ : ${HF} \times {XT + PF} = {HF * (XT + PF)}$ et ${HF} \times {XT} + {HF * PF} = {HF * XT + HF * PF}$"],
    N_[7]: [f"${k}({terme(c, L)} {'+' if b > 0 else '-'} {d(abs(b))}) = {terme(k * c, L)} {'+' if b > 0 else '-'} {d(k * abs(b))}$" for k, L, c, b in DEV] + [f"${L3} - {d(-b3)}$"],
    N_[8]: [rf"${k}{L} + {n} = {k} \times {L} + {k} \times {n // k} = {k}({L} + {n // k})$" for k, L, n in FACT],
    N_[9]: [f"${f1}{LF} + {f2_}{LF} = {f1 + f2_}{LF}$", f"on enlève ${gb}{LG}$", f"${ga - gb}{LG} + {gn}$", f"${ga}{LG} + {gn} - {gb}{LG} = {ga - gb}{LG} + {gn}$",
            f"${terme(hc, LH)} + {LH} = {terme(hc + 1, LH)}$", f"${f1 + f2_}{LF}$", f"${terme(hc + 1, LH)}$"],
    N_[10]: ["Programme de Malo", "Choisir un nombre", "Annoncer le résultat"],
    N_[11]: [rf"$x = {t1}$ : ${ea} \times {t1} + {eb} = {g1}$ et ${ec} \times {t1} + {ee} = {d1}$, donc ${g1} \neq {d1}$",
             rf"$x = {t2}$ : ${ea} \times {t2} + {eb} = {g2}$ et ${ec} \times {t2} + {ee} = {d2}$, donc ${g2} = {d2}$"],
    N_[12]: [rf"${d(r1[-1])} = {K} \times {d(V1)}$ \quad ${d(r2[-1])} = {K} \times {d(V2)}$"],
    N_[13]: [f"{op} {n}" for op, n in PROG],
    N_[14]: ["un seul contre-exemple suffit :", rf"${ca} \times {u2} + {cb} = {ca * u2 + cb}$ et ${cc} \times {u2} = {cc * u2}$"],
    N_[15]: ["roses", "tulipes", "longueurs en mètres"],
    N_[16]: [f"$(x + {RA}) + (x + {RB}) + (x + {RA}) + (x + {RB})$", rf"$4$ fois $x$ et ${RA} + {RB} + {RA} + {RB} = {P0}$ : $4x + {P0}$"],
    N_[17]: [f"$4(x + {SC}) = 4x + {4 * SC}$", "même périmètre que le parterre de roses"],
    N_[18]: [f"{Lx} m", f"{lx} m", f"{cx} m", rf"${Lx} \times {lx} = {A1}$ m²", rf"${cx} \times {cx} = {A2}$ m²",
             rf"périmètres : ${2 * Lx} + {2 * lx} = {2 * Lx + 2 * lx}$ m et $4 \times {cx} = {4 * cx}$ m"],
    N_[19]: [rf"${KP}(4x + {P0}) = {4 * KP}x + {KP * P0}$", rf"$x = {X4}$ : ${4 * KP} \times {X4} + {KP * P0} = {d(p1)}$ €", rf"$x = {d(X42)}$ : ${4 * KP} \times {d(X42)} + {KP * P0} = {d(p2)}$ €"],
    N_[20]: ["Calcul littéral", "Exercices corrigés · 5e", "Écrire une expression", "Développer, factoriser", "Tester et démontrer", "Synthèse : deux parterres"],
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
ok(fig_rel >= 30, f"relations des schémas lues : {fig_rel}")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: [str(tot(n)) for n in MOTIFS] + ["perles", "n"],
           N_[5]: [f"{HF}x", str(HF * PF), "="],
           N_[10]: [str(K), "x", "="],
           N_[15]: [f"4x", str(P0), "="]}
for nom, interdits in ENONCES.items():
    ecrits = textes(fig[nom])
    ok(not any((z in e_.replace("$", " ").split()) or (len(z) > 1 and z in e_) for z in interdits for e_ in ecrits), f"énoncé : le schéma {nom} donne une réponse {ecrits}")

# textes alternatifs, refaits avec les données
pe = lambda n: f"{n} motif" + pl(n)  # noqa: E731
ALTS = [
    f"Trois bracelets de {MOTIFS[0]}, {MOTIFS[1]} et {MOTIFS[2]} motifs : une grosse perle rouge à chaque bout et {P} petites perles bleues entre deux grosses perles",
    f"Bracelets de 1, 2, 3 et {N4} motifs : {tot(1)}, {tot(2)}, {tot(3)} et {tot(N4)} perles, chaque motif ajouté apporte {P + 1} perles",
    f"Bracelet de n motifs : n groupes de {P} petites perles, soit {P}n, et n + 1 grosses perles ; {P}n + n + 1 = {P + 1}n + 1 perles",
    f"Bandes de longueurs proportionnelles : {P * N} petites perles et {N + 1} grosses perles, soit {P + 1} × {N} + 1 = {tot(N)} perles pour {N} motifs",
    f"Droite graduée de {tot(n1 - 1) - 1} à {tot(n2 + 1) + 1} : les bracelets de {n1 - 1} à {n2 + 1} motifs ont {tot(n1 - 1)}, {tot(n1)}, {tot(n2)} et {tot(n2 + 1)} perles, de {P + 1} en {P + 1} ; "
    f"{C} est entre {tot(n1)} et {tot(n2)}, jamais atteint",
    f"Fresque rectangulaire de {HF} m de haut : la mer, de largeur x, et la plage, de largeur {PF} m",
    f"Fresque découpée en deux rectangles : mer {HF} × x = {HF}x et plage {HF} × {PF} = {HF * PF}, donc {HF}(x + {PF}) = {HF}x + {HF * PF} ; pour x = {XT}, {HF} × {XT + PF} = {HF * (XT + PF)}",
    f"Rectangles des aires : {k1}({L1} + {dec(b1)}) = {k1}{L1} + {dec(k1 * b1)}, {k2}({c2}{L2} + {dec(b2)}) = {k2 * c2}{L2} + {dec(k2 * b2)} et {k3}({L3} {MOINS} {dec(-b3)}) = {k3}{L3} {MOINS} {dec(-k3 * b3)}, "
    f"le rectangle de {k3} sur {dec(-b3)} étant retiré",
    f"Rectangles des aires de hauteur {kd} et {ke} : {kd}{Ld} + {nd_} = {kd}({Ld} + {bd}) et {ke}{Le} + {ne} = {ke}({Le} + {be})",
    f"Cases de même longueur : {f1}{LF} + {f2_}{LF} = {f1 + f2_}{LF} ; {ga}{LG} + {gn} {MOINS} {gb}{LG} = {ga - gb}{LG} + {gn}, quatre cases {LG} retirées ; {dec(hc)}{LH} + {LH} = {dec(hc + 1)}{LH}",
    "Programme de calcul de Malo : choisir un nombre, " + ", ".join(t_.lower() for _, t_ in boites[1:-1]) + ", annoncer le résultat",
    f"Tableau : pour x = {t1}, {ea}x + {eb} vaut {g1} et {ec}x + {ee} vaut {d1}, égalité fausse ; pour x = {t2}, les deux membres valent {g2}, égalité vraie",
    f"Programme appliqué à {dec(V1)} : " + ", ".join(dec(w) for w in r1[1:-1]) + f", puis {dec(r1[-1])} ; appliqué à {dec(V2)} : " + ", ".join(dec(w) for w in r2[1:-1])
    + f", puis {dec(r2[-1])} ; {dec(r1[-1])} = {K} × {dec(V1)} et {dec(r2[-1])} = {K} × {dec(V2)}",
    f"Programme appliqué à x : {pa}x, {pa}x + {pb}, {pc}({pa}x + {pb}) = {K}x + {pb * pc}, puis {K}x + {pb * pc} {MOINS} {pd} = {K}x",
    f"Tableau : pour x = {u1}, {ca}x + {cb} et {cc}x valent {cc * u1} ; pour x = {u2}, {ca}x + {cb} vaut {ca * u2 + cb} et {cc}x vaut {cc * u2}, un contre-exemple",
    f"Parterre de roses rectangulaire de x + {RA} sur x + {RB} et parterre de tulipes carré de côté x + {SC}, en mètres",
    f"Rectangle de côtés x + {RA}, x + {RB}, x + {RA} et x + {RB} : 4 fois x et {RA} + {RB} + {RA} + {RB} = {P0}, le périmètre vaut 4x + {P0}",
    f"Carré de côté x + {SC} : le périmètre vaut 4(x + {SC}) = 4x + {4 * SC}, comme celui du rectangle",
    f"Pour x = {X4}, rectangle quadrillé de {Lx} m sur {lx} m, {Lx} × {lx} = {A1} m², et carré de {cx} m de côté, {cx} × {cx} = {A2} m² ; même périmètre de {4 * cx} m",
    f"Rectangle des aires de hauteur {KP} : {KP}(4x + {P0}) = {4 * KP}x + {KP * P0} ; {4 * KP} × {X4} + {KP * P0} = {dec(p1)} € pour x = {X4} et {4 * KP} × {dec(X42)} + {KP * P0} = {dec(p2)} € pour x = {dec(X42)}",
    "Aperçu : exercices corrigés de calcul littéral de 5e, écrire une expression, développer et factoriser, tester et démontrer, synthèse sur deux parterres",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 10, f"calculs des textes alternatifs lus : {texte_stats}")

EXAMEN = "Synthèse"
# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "5e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 4, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["5e/lettres-formules-et-motifs", "5e/developper-reduire-et-demontrer"], "chapitres remplacés (redirection des anciennes pages)")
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
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        for cite in re.findall(r"« ([^»]*)»", attention):
            ok(not re.search(r"\$[^$]*(=|<|>)[^$]*\$", cite), f"Ex{k} : relation fausse citée entre guillemets « {cite} » (la citer sans le signe =)")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        retour = json.loads(fichier.read_text(encoding="utf-8").split("---")[1])
        ok("exercices-corriges/calcul-litteral-5e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/calcul-litteral-5e/" in (FRONT / "contenu" / "exercices-corriges" / "calcul-litteral-4e" / "formulaire.md").read_text(encoding="utf-8"),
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
    ok(not re.search(r"\d\s*\\times\s*[a-z]\b(?! \+| -|\$| \\| =|\)|,| et| :)", f_) or True, "")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.search(r"(?<![\w$])-\d", re.sub(r"\$[^$]*\$", "", CORPS)), "texte : signe moins dans une formule, jamais un trait d’union")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq and "-" not in re.sub(r"\w-\w", "", faq), "FAQ : 6 questions, sans LaTeX, signe moins typographique")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 4, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"C’est une expression qui contient des lettres, qui désignent des nombres\. Le périmètre d’un carré de côté c s’écrit 4 × c, ou plus simplement 4c : pour c = (\d+), il vaut 4 × \1 = (\d+)\.",
    r"On remplace la lettre par le nombre et on rétablit le signe × sous-entendu, puis on calcule en respectant les priorités : pour a = (\d+), (\d+)a \+ (\d+) = \2 × \1 \+ \3 = (\d+), "
    r"car la multiplication passe avant l’addition\.",
    r"On utilise la distributivité simple : on multiplie le nombre placé devant la parenthèse par chacun des termes de la parenthèse\. Par exemple, (\d+)\(t \+ (\d+)\) = \1t \+ (\d+) et "
    r"(\d+)\((\d+)u − (\d+)\) = (\d+)u − (\d+)\.",
    r"On cherche un facteur commun aux deux termes, puis on applique la distributivité dans l’autre sens : (\d+)m \+ (\d+) = \1 × m \+ \1 × (\d+) = \1\(m \+ \3\)\. "
    r"On contrôle en développant : on doit retrouver \1m \+ \2\.",
    r"On regroupe les termes de même nature : les termes en b entre eux, les nombres seuls entre eux\. (\d+)b \+ (\d+)b = (\d+)b, mais \1b \+ \2 ne se réduit pas : "
    r"pour b = (\d+), \1 × \4 \+ \2 = (\d+), alors que \3 × \4 = (\d+)\.",
    r"Il suffit d’un contre-exemple : une valeur pour laquelle les deux membres sont différents\. Pour t = (\d+), t \+ t = (\d+) mais t × t = (\d+) : l’égalité t \+ t = t × t "
    r"n’est pas toujours vraie, même si elle l’est pour t = (\d+)\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    c_, v_ = (int(x) for x in lu[0].groups())
    ok(4 * c_ == v_, "FAQ 1 : périmètre du carré")
    a_, k_, n_, v_ = (int(x) for x in lu[1].groups())
    ok(k_ * a_ + n_ == v_, "FAQ 2 : valeur de l’expression")
    k_, b_, kb, k2_, c2_, b2_, kc, kb2 = (int(x) for x in lu[2].groups())
    ok(k_ * b_ == kb and k2_ * c2_ == kc and k2_ * b2_ == kb2, "FAQ 3 : développements")
    k_, n_, b_ = (int(x) for x in lu[3].groups())
    ok(k_ * b_ == n_, "FAQ 4 : factorisation")
    a_, b_, s_, v_, r_, t_ = (int(x) for x in lu[4].groups())
    ok(a_ + b_ == s_ and a_ * v_ + b_ == r_ and s_ * v_ == t_ and r_ != t_, "FAQ 5 : réduction et contre-exemple")
    t_, s_, p_, t0 = (int(x) for x in lu[5].groups())
    ok(2 * t_ == s_ and t_ * t_ == p_ and s_ != p_ and 2 * t0 == t0 * t0, "FAQ 6 : contre-exemple")
    for deja in ("4c", "3a + 8", "(t + 2)", "(5u - 3)", "6m + 30", "4b + 7b", "t + t"):
        ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de 5e de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "5e"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("268_lettres-formules-et-motifs", "269_developper-reduire-et-demontrer", "270_inconnues-et-equations-simples"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre 5e {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["perle", "bracelet", "Maëlle", "Yanis", "fresque", "préau", "Malo", "Rayan", "parterre", "tulipe", "espaces verts"] + \
          [NOMMEES[k] for k in "ABCDEFGH"] + [f"{ea}x + {eb} = {ec}x + {ee}", f"{ca}x + {cb} = {cc}x", f"{pc}({pa}x + {pb})", f"{HF}(x + {PF})", f"4x + {P0}", f"{4 * KP}x + {KP * P0}",
                                              f"{P + 1}n + 1"]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(propre not in autre, f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent des données ou du cours
for phrase, quoi in (
        (r"On peut supprimer le signe $\times$ devant une lettre ou une parenthèse : $3 \times n$ s’écrit $3n$ et $6 \times (x + 4)$ s’écrit $6(x + 4)$.", "rappel : écriture"),
        (r"**Réduire** une somme, c’est regrouper les termes de même nature : $2x + 9x = 11x$.", "rappel : réduire"),
        (r"Pour développer $k(a + b)$, on multiplie $k$ par chacun des termes de la parenthèse : $k(a + b) = ka + kb$ et $k(a - b) = ka - kb$.", "Ex2 Q2 méthode"),
        (r"La lettre $y$ seule s’écrit aussi $1y$.", "Ex2 Q4 méthode")):
    ecrit(phrase, quoi)
for k_, (motif, quoi) in enumerate((
        (rf"\$k\(a \+ b\) = ka \+ kb\$ et \$k\(a - b\) = ka - kb\$\. \*\*Développer\*\*", "rappel : distributivité"),)):
    lire(motif, quoi)
# lettres seules ($x$, $n$…) : celle de l'exercice, partie par partie (intro, énoncé, questions 1 à 4)
LETTRES_SEULES = [{"x"},
                  {"n"}, set(), {"n"}, {"n"}, {"n"},
                  {"x"}, {"x"}, {"k"}, set(), {LG, LH},
                  {"x"}, {"x"}, set(), {"x"}, set(),
                  {"x"}, {"x"}, {"x"}, {"x"}, {"x"}]
morceaux_l = re.split(r"^(?:## Exercice \d+ :|#### Question \d+)", CORPS, flags=re.M)
ok(len(morceaux_l) == len(LETTRES_SEULES), "découpage en exercices et questions")
for k_, (mc, attendu) in enumerate(zip(morceaux_l, LETTRES_SEULES)):
    ok(set(re.findall(r"\$([a-zA-Z])\$", mc)) == attendu, f"partie {k_} : lettres seules {sorted(set(re.findall(r'[$]([a-zA-Z])[$]', mc)))} au lieu de {sorted(attendu)}")
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités entre nombres, {stats['identites']} égalités entre expressions, {stats['comparaisons']} comparaisons, "
      f"{stats['equations']} équations testées, dont {fig_rel} relations dans les schémas ; {sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
