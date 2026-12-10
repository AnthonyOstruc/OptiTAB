# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de multiplication : CE2 ».

    python -X utf8 -B contenu/exercices-corriges/multiplication-ce2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
   Les retenues de la multiplication posée et le résultat « sans retenue » de
   l'erreur fréquente sont recalculés chiffre par chiffre.
3. Les schémas sont relus dans le TikZ : les pommiers comptés un à un (7
   rangées de 26, même pas dans l'énoncé et le corrigé, séparation 20 | 6),
   tableau de numération (chaque chiffre avance d'un rang), multiplications
   posées (chiffres alignés à droite, lignes, retenues au-dessus de la bonne
   colonne), schéma en barres de la course à l'échelle, cases des euros ; les
   schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CE2 : 2 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   pas de signe de division, nombres jusqu'à 10 000).

MCE2_TEXTE et MCE2_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("MCE2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/multiplication-ce2"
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


sys.path.insert(0, os.environ.get("MCE2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"


def d(n):
    """Entier en LaTeX : 3\\,080 (espace fine dès 4 chiffres)."""
    s = str(n)
    return re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", s) if len(s) >= 4 else s


def tt(n):
    """Entier dans un texte alternatif : 3 080 avec une espace insécable."""
    return d(n).replace(r"\,", NBSP)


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


# ======================================================================= Exercice 1 : le verger
g = lire(r"Dans un verger, les pommiers sont plantés en \$(\d+)\$ rangées de \$(\d+)\$ arbres\. Le verger voisin a \$(\d+)\$ rangées de \$(\d+)\$ pommiers\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
R1, N, R2, N2 = (int(x) for x in g)
lire(r"1\. Combien y a-t-il de pommiers dans le premier verger \?", "Ex1 Q1")
lire(r"2\. Combien y a-t-il de pommiers dans le verger voisin \?", "Ex1 Q2")
g = lire(r"3\. Le propriétaire du premier verger achète le verger voisin : il a maintenant \$(\d+)\$ rangées de \$(\d+)\$ pommiers\. Posez la multiplication "
         r"\$(\d+) \\times (\d+)\$\. Retrouve-t-on le total des deux vergers \?", "Ex1 Q3")
arret_si(g is None, "question 3 de l’exercice 1 illisible")
R3, N3, NA, NB = (int(x) for x in g)
ok((FIG.EX1_RANGEES, FIG.EX1_PAR_RANGEE, FIG.EX1_VOISIN) == (R1, N, R2), "schémas : données de l’exercice 1")
DZ, U = N // 10 * 10, N % 10
T = R2 // 10
P1 = R1 * N
P3 = T * N
P2 = R2 * N
TOUT = R3 * N
ok(N2 == N3 == NA == N and NB == R3 == R1 + R2 and R2 % 10 == 0 and 1 < T < 10 and 1 < R1 < 10 and 10 < N < 100 and U and DZ and R1 * DZ + U != P1 and P1 + P3 != TOUT,
   "Ex1 : 26 pommiers par rangée partout, 37 = 7 + 30, 30 rangées = 3 dizaines")
for phrase, quoi in (
        (rf"${R1}$ rangées de ${N}$ arbres : on multiplie ${N}$ par ${R1}$. Pour calculer de tête, on décompose ${N}$ en ${DZ} + {U}$.", "Ex1 Q1 méthode"),
        (rf"${R1} \times {N} = {R1} \times {DZ} + {R1} \times {U}$ : on sépare les ${DZ}$ premières colonnes et les ${U}$ dernières.", "Ex1 Q1 étape 1"),
        (rf"${R1} \times {DZ} = {R1 * DZ}$ et ${R1} \times {U} = {R1 * U}$, donc ${R1 * DZ} + {R1 * U} = {P1}$.", "Ex1 Q1 étape 2"),
        (rf"Le premier verger compte ${P1}$ pommiers.", "Ex1 Q1 résultat"),
        (rf"Multiplier seulement les dizaines et répondre « ${R1 * DZ + U}$ ». Les ${U}$ unités sont aussi répétées ${R1}$ fois : ${R1} \times {U} = {R1 * U}$, "
         rf"et ${R1 * DZ} + {R1 * U} = {P1}$.", "Ex1 Q1 erreur"),
        (rf"Multiplier par ${R2}$, c’est multiplier par ${T}$, puis par $10$, car ${R2} = {T} \times 10$.", "Ex1 Q2 méthode"),
        (rf"${T} \times {N} = {T} \times {DZ} + {T} \times {U}$, c’est-à-dire ${T * DZ} + {T * U} = {P3}$.", "Ex1 Q2 étape 1"),
        (rf"${P3} \times 10 = {P2}$ : chaque chiffre prend une valeur $10$ fois plus grande, et on écrit un $0$ aux unités.", "Ex1 Q2 étape 2"),
        (rf"Le verger voisin compte ${P2}$ pommiers.", "Ex1 Q2 résultat"),
        (rf"Oublier de multiplier par $10$ et répondre « ${P3}$ ». ${R2}$ rangées, c’est $10$ fois plus que ${T}$ rangées : ${P3} \times 10 = {P2}$.", "Ex1 Q2 erreur"),
        (rf"On pose ${N} \times {R3}$ : une ligne pour ${N} \times {R1}$, une ligne pour ${N} \times {R2}$, qui commence par un $0$ aux unités, puis on additionne les deux "
         r"lignes.", "Ex1 Q3 méthode"),
        (rf"${N} \times {R1} = {P1}$ et ${N} \times {R2} = {P2}$ : ce sont les deux vergers.", "Ex1 Q3 étape 1"),
        (rf"${P1} + {P2} = {TOUT}$, donc ${N} \times {R3} = {TOUT}$.", "Ex1 Q3 étape 2"),
        (rf"Les deux vergers comptent ${TOUT}$ pommiers : on retrouve bien le total ${P1} + {P2} = {TOUT}$.", "Ex1 Q3 résultat"),
        (rf"Oublier le $0$ de la deuxième ligne et répondre « ${P1 + P3}$ ». Cette ligne compte ${R2}$ rangées, pas ${T}$ : ${N} \times {R2} = {P2}$, et "
         rf"${P1} + {P2} = {TOUT}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : la course solidaire
g = lire(r"Pour la course solidaire de l’école, Romane fait \$(\d+)\$ tours du parc et Milo \$(\d+)\$ tours\. Un tour du parc mesure \$(\d+)\$ m\. Pour chaque tour couru, "
         r"la mairie verse \$(\d+)\$ € à la caisse de l’école\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
RO, MI, TOUR, DON = (int(x) for x in g)
lire(r"1\. Quelle distance Romane a-t-elle parcourue \?", "Ex2 Q1")
lire(r"2\. Qui a parcouru la plus grande distance, et de combien de mètres \?", "Ex2 Q2")
lire(r"3\. Combien d’euros la mairie verse-t-elle pour les tours des deux enfants \?", "Ex2 Q3")
ok((FIG.EX2_TOUR, FIG.EX2_ROMANE, FIG.EX2_MILO, FIG.EX2_DON) == (TOUR, RO, MI, DON), "schémas : données de l’exercice 2")
DR, DM = RO * TOUR, MI * TOUR
EC = DR - DM
TT = RO + MI
cc, dd, uu = (int(c_) for c_ in f"{TOUR:03d}")
c1 = RO * uu // 10
p2 = RO * dd + c1
c2 = p2 // 10
p3 = RO * cc + c2
SANS = int(f"{RO * cc}{RO * dd % 10}{RO * uu % 10}")          # le produit écrit en oubliant toutes les retenues
ok(100 <= TOUR < 1000 and RO > MI and 1 < RO < 10 and DON == 4 and c1 and c2 and p3 * 100 + p2 % 10 * 10 + RO * uu % 10 == DR and SANS != DR and RO * dd >= 10,
   "Ex2 : deux retenues non nulles, produit par 4 = double du double, oubli des retenues visible")
for phrase, quoi in (
        (rf"${RO}$ tours de ${TOUR}$ m : on multiplie ${TOUR}$ par ${RO}$. On pose la multiplication en commençant par les unités, et on ajoute chaque retenue après "
         r"avoir multiplié.", "Ex2 Q1 méthode"),
        (rf"${RO} \times {uu} = {RO * uu}$ : on écrit ${RO * uu % 10}$ et on retient ${c1}$. Puis ${RO} \times {dd} + {c1} = {p2}$ : on écrit ${p2 % 10}$ et on retient "
         rf"${c2}$.", "Ex2 Q1 étape 1"),
        (rf"${RO} \times {cc} + {c2} = {p3}$ : on écrit ${p3}$. Donc ${TOUR} \times {RO} = {d(DR)}$.", "Ex2 Q1 étape 2"),
        (rf"Romane a parcouru ${d(DR)}$ m.", "Ex2 Q1 résultat"),
        (rf"Oublier les retenues et répondre « ${d(SANS)}$ ». Après chaque produit, on ajoute la retenue : ${RO} \times {dd} + {c1} = {p2}$ et ${RO} \times {cc} + {c2} = {p3}$, "
         rf"donc ${TOUR} \times {RO} = {d(DR)}$.", "Ex2 Q1 erreur"),
        (r"Romane a fait plus de tours que Milo, et tous les tours ont la même longueur : elle a couru plus loin. L’écart, ce sont les tours qu’elle a faits en plus.",
         "Ex2 Q2 méthode"),
        (rf"${RO} - {MI} = {RO - MI}$ : Romane a fait ${RO - MI}$ tours de plus, et ${RO - MI} \times {TOUR} = {EC}$.", "Ex2 Q2 étape 1"),
        (rf"Milo a parcouru ${TOUR} \times {MI} = {d(DM)}$ m, et ${d(DR)} - {d(DM)} = {EC}$.", "Ex2 Q2 étape 2"),
        (rf"Romane a parcouru la plus grande distance : ${EC}$ m de plus que Milo.", "Ex2 Q2 résultat"),
        (rf"Répondre « ${RO - MI}$ » : c’est le nombre de tours en plus, pas de mètres. Chaque tour mesure ${TOUR}$ m : ${RO - MI} \times {TOUR} = {EC}$.", "Ex2 Q2 erreur"),
        (rf"On compte d’abord les tours des deux enfants, puis on multiplie par ${DON}$ : multiplier par ${DON}$, c’est prendre le double du double.", "Ex2 Q3 méthode"),
        (rf"${RO} + {MI} = {TT}$ tours en tout.", "Ex2 Q3 étape 1"),
        (rf"${TT} \times 2 = {2 * TT}$, puis ${2 * TT} \times 2 = {4 * TT}$ : donc ${TT} \times {DON} = {DON * TT}$.", "Ex2 Q3 étape 2"),
        (rf"La mairie verse ${DON * TT}$ € à la caisse de l’école.", "Ex2 Q3 résultat"),
        (rf"Compter seulement les tours de Romane et répondre « ${RO * DON}$ ». Milo a couru lui aussi : ${RO} \times {DON} + {MI} \times {DON} = {RO * DON} + {MI * DON} = "
         rf"{TT * DON}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# titres des questions et des étapes (les nombres des titres viennent des données)
QTITRES = [["Le premier verger", "Le verger voisin", "Les deux vergers"], ["La distance de Romane", "Le plus long parcours", "Le don de la mairie"]]
ETITRES = [["Décomposer", "Calculer", f"Multiplier par {T}", "Multiplier par 10", "Les deux lignes", "Additionner"],
           ["Les unités et les dizaines", "Les centaines", "Les tours en plus", "Vérifier", "Les tours", "Le double du double"]]
SOUS_TITRES = ["Multiplier en décomposant, par des dizaines, en colonnes · Facile · 15 minutes", "Multiplication posée, écart, problème en deux étapes · Synthèse · 20 minutes"]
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
ok(stats["egalites"] >= 40, f"relations lues : {stats}")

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
P2_ = rf"\({NUM},{NUM}\)"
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
    """(options, x, y, texte) de chaque \\node placé (coordonnées à 3 décimales)."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2_ + r" \{(.*)\};$", code_, re.M)]


def textes_dans(code_, rect):
    x1, y1, x2, y2 = rect[-4:]
    return [t_ for o, x, y, t_ in noeuds(code_) if x1 < x < x2 and y1 < y < y2]


def rects(motif, code_):
    """Rectangles d'un style donné : (groupes du style…, x1, y1, x2, y2)."""
    res = []
    for m_ in re.finditer(motif + " " + P2_ + " rectangle " + P2_ + ";", code_):
        gr = m_.groups()
        res.append(gr[:-4] + tuple(float(v) for v in gr[-4:]))
    return res


def segments(motif, code_):
    return [tuple(float(v) for v in m_.groups()[-4:]) for m_ in re.finditer(motif + " " + P2_ + " -- " + P2_ + ";", code_)]


def barres(code_):
    """Morceaux de barre : (fond, bord, style, x1, y1, x2, y2), de haut en bas puis de gauche à droite."""
    res = rects(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.8pt((?:, dash pattern=[^\]]*)?)\]", code_)
    return sorted(res, key=lambda z: (-z[4], z[3]))


def accolades(code_):
    """Accolades : (couleur, x1, y1, x2, y2, en dessous ?, texte de l'étiquette) ; verticales : étiquette à gauche."""
    res = []
    for c_, mir, x1, y1, x2, y2 in re.findall(r"\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt(, mirror)?\}\] " + P2_ + " -- " + P2_ + ";",
                                              code_):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        if proche(x1, x2):
            lab = [t_ for o, x, yy, t_ in noeuds(code_) if proche(x, x1 - 0.2) and proche(yy, (y1 + y2) / 2) and "anchor=east" in o]
        else:
            dy = -0.2 if mir else 0.2
            lab = [t_ for o, x, yy, t_ in noeuds(code_) if proche(x, (x1 + x2) / 2) and proche(yy, y1 + dy)]
        res.append((c_, x1, y1, x2, y2, bool(mir), lab[0] if len(lab) == 1 else None))
    return res


def guides(code_):
    return segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code_)


def chiffres_de(x):
    return re.findall(r"\d+", x.replace(r"\,", ""))


def sans_reponse(code_, reponses, quoi):
    lus = [n for t_ in textes(code_) for n in chiffres_de(t_)]
    for rep in reponses:
        ok(str(rep) not in lus, f"{quoi} : le schéma donne la réponse {rep}")


def arbres(code_):
    """Pommiers : (fond, x, y) de chaque disque de rayon 0,095."""
    return [(f_, float(x), float(y)) for f_, x, y in re.findall(r"\\filldraw\[fill=([^,\]]+), draw=[^,\]]+, line width=0\.5pt\] " + P2_ + r" circle \(0\.095\);", code_)]


def grille(ar, quoi):
    """Les pommiers forment R1 rangées de N, au pas constant ; renvoie (xs, ys, pas x, pas y)."""
    xs = sorted({round(x, 3) for _, x, _ in ar})
    ys = sorted({round(y, 3) for _, _, y in ar})
    ok(len(ar) == R1 * N and len(xs) == N and len(ys) == R1, f"{quoi} : {len(ys)} rangées de {len(xs)} pommiers ({len(ar)} dessinés) au lieu de {R1} × {N}")
    px = {round(b - a, 3) for a, b in zip(xs, xs[1:])}
    py = {round(b - a, 3) for a, b in zip(ys, ys[1:])}
    ok(len(px) <= 1 and len(py) <= 1, f"{quoi} : pommiers au pas constant")
    ok(Counter((round(x, 3), round(y, 3)) for _, x, y in ar).most_common(1)[0][1] == 1 if ar else False, f"{quoi} : deux pommiers au même endroit")
    return xs, ys, (px or {0}).pop(), (py or {0}).pop()


def pose(code_):
    """Multiplication posée (module poser) : lignes de chiffres de haut en bas [(y, [(x, chiffre, couleur)])],
    retenues [(x, y, chiffre)], notes [(y, texte)], signes [(y, signe)], filets [y]."""
    lignes = {}
    for coul, x, y, c_ in re.findall(r"^\\node\[ch,text=([^\],]+)\] at \((-?[\d.]+),(-?[\d.]+)\) \{\$(\d)\$\};$", code_, re.M):
        lignes.setdefault(round(float(y), 3), []).append((float(x), c_, coul))
    ret = [(float(x), float(y), c_) for x, y, c_ in re.findall(r"^\\node\[ret,text=[^\]]+\] at \((-?[\d.]+),(-?[\d.]+)\) \{\$(\d)\$\};$", code_, re.M)]
    notes = [(round(float(y), 3), t_) for x, y, t_ in re.findall(r"^\\node\[note\] at \((-?[\d.]+),(-?[\d.]+)\) \{(.+)\};$", code_, re.M)]
    signes = [(round(float(y), 3), s_) for x, y, s_ in re.findall(r"^\\node\[ch\] at \((-?[\d.]+),(-?[\d.]+)\) \{\$(\\times|\+)\$\};$", code_, re.M)]
    filets = [round(float(y1), 3) for x1, y1, x2, y2 in re.findall(r"^\\draw\[filet\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\);$", code_, re.M)]
    return [(y, sorted(lignes[y])) for y in sorted(lignes, reverse=True)], ret, notes, signes, filets


def nombre(ligne):
    return "".join(c_ for _, c_, _ in ligne)


def alignee(lignes):
    """Chiffres alignés à droite (unités en x = 0) et colonnes au même pas."""
    return all(proche(l_[-1][0], 0) and all(proche(b[0] - a[0], 0.5) for a, b in zip(l_, l_[1:])) for _, l_ in lignes)


dl = FIG.deux_lignes

# --- Exercice 1, énoncé : le verger
code = fig[N_[0]]
memes_textes(code, [f"${N}$ pommiers par rangée", f"${R1}$ rangées", dl("le verger voisin :", f"${R2}$ rangées de ${N}$ pommiers")], "énoncé Ex1")
ar0 = arbres(code)
xs0, ys0, px0, py0 = grille(ar0, "énoncé Ex1")
ok(len({f_ for f_, _, _ in ar0}) == 1, "énoncé Ex1 : tous les pommiers pareils")
acc = accolades(code)
if xs0 and ys0:
    ok(any(not a_[5] and proche(a_[2], a_[4]) and a_[1] < xs0[0] and a_[3] > xs0[-1] and a_[2] > ys0[-1] and a_[6] == f"${N}$ pommiers par rangée" for a_ in acc),
       "énoncé Ex1 : accolade au-dessus d’une rangée")
    ok(any(proche(a_[1], a_[3]) and a_[2] < ys0[0] and a_[4] > ys0[-1] and a_[1] < xs0[0] and a_[6] == f"${R1}$ rangées" for a_ in acc), "énoncé Ex1 : accolade le long des rangées")
    # le cadre du verger voisin est sous le verger, et son texte dedans (rien sur les pommiers)
    cad = rects(r"\\filldraw\[fill=otNavy!6, draw=otNavy!50, line width=0\.8pt, rounded corners=4pt\]", code)
    ok(len(cad) == 1 and cad[0][3] < ys0[0] - 0.095 - 0.05 and textes_dans(code, cad[0]) == [dl("le verger voisin :", f"${R2}$ rangées de ${N}$ pommiers")],
       "énoncé Ex1 : le verger voisin écrit dans son cadre, sous le verger")
    ok(all(not (xs0[0] - 0.2 < x < xs0[-1] + 0.2 and ys0[0] - 0.2 < y < ys0[-1] + 0.2) for o, x, y, t_ in noeuds(code)),
       "énoncé Ex1 : aucun texte sur les pommiers")
sans_reponse(code, (P1, P2, TOUT), "énoncé Ex1")

# --- Ex1 Q1 : 7 × 26 = 7 × 20 + 7 × 6
code = fig[N_[1]]
ar1 = arbres(code)
xs1, ys1, px1, py1 = grille(ar1, "Ex1 Q1")
ok(proche(px1, px0) and proche(py1, py0), "Ex1 Q1 : les pommiers au même pas que dans l’énoncé")
if len(xs1) == N:
    gauche = {f_ for f_, x, _ in ar1 if x < xs1[DZ] - 0.01}
    droite = {f_ for f_, x, _ in ar1 if x > xs1[DZ - 1] + 0.01}
    ok(len(gauche) == 1 and len(droite) == 1 and gauche != droite, f"Ex1 Q1 : les {DZ} premières colonnes d’une couleur, les {U} dernières d’une autre")
    sep = [s_ for s_ in guides(code) if proche(s_[0], s_[2])]
    ok(len(sep) == 1 and proche(sep[0][0], (xs1[DZ - 1] + xs1[DZ]) / 2) and min(sep[0][1], sep[0][3]) < ys1[0] and max(sep[0][1], sep[0][3]) > ys1[-1],
       f"Ex1 Q1 : pointillés entre la {DZ}e et la {DZ + 1}e colonne, sur toutes les rangées")
    acc = accolades(code)
    att = [(False, xs1[0], xs1[DZ - 1], f"${DZ}$", "otNavy"), (False, xs1[DZ], xs1[-1], f"${U}$", "otGreenDark"),
           (True, xs1[0], xs1[DZ - 1], rf"${R1} \times {DZ} = {R1 * DZ}$", "otNavy"), (True, xs1[DZ], xs1[-1], rf"${R1} \times {U} = {R1 * U}$", "otGreenDark")]
    for mir, xa, xb, lab, c_ in att:
        ok(any(a_[5] == mir and proche(a_[2], a_[4]) and xa - 0.2 < a_[1] < xa and xb < a_[3] < xb + 0.2 and a_[6] == lab and a_[0] == c_
               and ((a_[2] < ys1[0]) if mir else (a_[2] > ys1[-1])) for a_ in acc), f"Ex1 Q1 : accolade « {lab} »")
    ok(any(proche(a_[1], a_[3]) and a_[2] < ys1[0] and a_[4] > ys1[-1] and a_[6] == f"${R1}$" for a_ in acc), "Ex1 Q1 : accolade des rangées")
memes_textes(code, [f"${DZ}$", f"${U}$", f"${R1}$", rf"${R1} \times {DZ} = {R1 * DZ}$", rf"${R1} \times {U} = {R1 * U}$", rf"${R1 * DZ} + {R1 * U} = {P1}$ pommiers"], "Ex1 Q1")

# --- Ex1 Q2 : tableau de numération, 78 puis 780
code = fig[N_[2]]
cel = rects(r"\\filldraw\[fill=white, draw=otMuted!70, line width=0\.6pt\]", code)
rangees = {}
for c_ in cel:
    rangees.setdefault(round(c_[1], 3), []).append(c_)
rg = [sorted(rangees[y]) for y in sorted(rangees, reverse=True)]
ok(len(rg) == 2 and all(len(r_) == 3 for r_ in rg), "Ex1 Q2 : deux lignes de trois cases (c, d, u)")
if len(rg) == 2 and all(len(r_) == 3 for r_ in rg):
    ok(all(proche(a_[0], b_[0]) and proche(a_[2], b_[2]) for a_, b_ in zip(*rg)) and all(proche(r_[k][2], r_[k + 1][0]) for r_ in rg for k in range(2)),
       "Ex1 Q2 : colonnes alignées, cases jointives")
    entetes = [[t_ for o, x, y, t_ in noeuds(code) if proche(x, (c_[0] + c_[2]) / 2) and y > rg[0][0][3]] for c_ in rg[0]]
    ok(entetes == [["c"], ["d"], ["u"]], "Ex1 Q2 : c, d, u au-dessus des colonnes")
    lus = ["".join(re.sub(r"\D", "", t_) for t_ in textes_dans(code, c_)) for r_ in rg for c_ in r_]
    ok(lus == (["", *str(P3)] if P3 < 100 else list(str(P3))) + list(str(P2)), f"Ex1 Q2 : chiffres du tableau {lus}")
    ok(int("".join(lus[:3])) == P3 and int("".join(lus[3:])) == P2 and P2 == 10 * P3, "Ex1 Q2 : 78 en haut, 780 en bas")
    couleurs = [[o for o, x, y, t_ in noeuds(code) if c_[0] < x < c_[2] and c_[1] < y < c_[3]] for c_ in rg[1]]
    ok(all(len(c_) == 1 for c_ in couleurs) and "otGreenDark" in couleurs[2][0] and all("otNavy" in c_[0] for c_ in couleurs[:2]), "Ex1 Q2 : le 0 ajouté aux unités en vert")
    for r_, txt in zip(rg, (rf"${T} \times {N} = {P3}$", rf"${P3} \times 10 = {P2}$")):
        ok([t_ for o, x, y, t_ in noeuds(code) if "anchor=east" in o and proche(y, (r_[0][1] + r_[0][3]) / 2) and x < r_[0][0]] == [txt], f"Ex1 Q2 : « {txt} » devant sa ligne")
    fl = segments(r"\\draw\[otOrange!90!black, line width=1\.0pt, " + FL + r"\]", code)
    ok(len(fl) == 2, "Ex1 Q2 : deux flèches")
    for k in (1, 2):
        ok(any(proche(x1, (rg[0][k][0] + rg[0][k][2]) / 2) and y1 < rg[0][k][1] and rg[1][k - 1][0] < x2 < rg[1][k - 1][2] and y2 > rg[1][k - 1][3] for x1, y1, x2, y2 in fl),
           f"Ex1 Q2 : le chiffre de la colonne {'cdu'[k]} avance d’un rang")
memes_textes(code, ["c", "d", "u"] + [f"${c_}$" for c_ in str(P3)] + [f"${c_}$" for c_ in str(P2)] + [rf"${T} \times {N} = {P3}$", rf"${P3} \times 10 = {P2}$", r"$\times 10$"],
             "Ex1 Q2")

# --- Ex1 Q3 : multiplication posée 26 × 37
code = fig[N_[3]]
lg, ret, notes, signes, filets = pose(code)
ok([nombre(l_) for _, l_ in lg] == [str(N), str(R3), str(P1), str(P2), str(TOUT)], f"Ex1 Q3 : lignes de la multiplication posée {[nombre(l_) for _, l_ in lg]}")
if len(lg) == 5:
    ok(alignee(lg), "Ex1 Q3 : chiffres alignés à droite, unités sous les unités")
    ok([c_ for _, _, c_ in lg[3][1]] == ["otInk", "otInk", "otMuted!65"] and all(c_ == "otGreenDark" for _, _, c_ in lg[4][1]),
       "Ex1 Q3 : le 0 de la deuxième ligne en gris, le résultat en vert")
    ok(sorted(notes) == sorted([(lg[2][0], rf"${N} \times {R1}$ : le premier verger"), (lg[3][0], rf"${N} \times {R2}$ : le verger voisin")]), f"Ex1 Q3 : notes {notes}")
    ok(sorted(signes) == sorted([(lg[1][0], r"\times"), (lg[3][0], "+")]), "Ex1 Q3 : signes × et +")
    ok(len(filets) == 2 and lg[1][0] > filets[0] > lg[2][0] and lg[3][0] > filets[1] > lg[4][0], "Ex1 Q3 : deux traits, avant les lignes et avant le résultat")
ok(not ret, "Ex1 Q3 : pas de retenue écrite")
ok(int(str(P1)) + int(str(P2)) == TOUT == N * R3, "Ex1 Q3 : 182 + 780 = 962 = 26 × 37")

# --- Exercice 2, énoncé : le parc et les trois étiquettes
code = fig[N_[4]]
memes_textes(code, ["départ", f"1 tour : ${TOUR}$ m", f"Romane : ${RO}$ tours", f"Milo : ${MI}$ tours", f"${DON}$ € par tour"], "énoncé Ex2")
bad = sorted(rects(r"\\filldraw\[fill=[^,\]]+, draw=[^,\]]+, line width=0\.8pt, rounded corners=4pt\]", code), key=lambda z: -z[1])
ok(len(bad) == 3 and [textes_dans(code, b_) for b_ in bad] == [[f"Romane : ${RO}$ tours"], [f"Milo : ${MI}$ tours"], [f"${DON}$ € par tour"]],
   "énoncé Ex2 : trois étiquettes avec leur texte")
# le chemin du tour : « 1 tour » au milieu de la boucle, « départ » au-dessus du trait de départ, rien sur le chemin
ch = [tuple(float(v) for v in m_) for m_ in re.findall(r"\\draw\[otOrange!45, line width=5pt, rounded corners=0\.6cm\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", code)]
dep = segments(r"\\draw\[otInk, line width=1\.2pt\]", code)
nd = {t_: (x, y) for o, x, y, t_ in noeuds(code)}
if len(ch) == 1 and len(dep) == 1 and f"1 tour : ${TOUR}$ m" in nd and "départ" in nd:
    cx1, cy1, cx2, cy2 = ch[0]
    tx, ty = nd[f"1 tour : ${TOUR}$ m"]
    dx, dy = nd["départ"]
    sx1, sy1, sx2, sy2 = dep[0]
    ok(proche(sx1, sx2) and cx1 < sx1 < cx2 and sy1 < cy1 < sy2, "énoncé Ex2 : le trait de départ coupe le chemin")
    ok(proche(dx, sx1) and sy2 < dy and dy + 0.35 < ty - 0.25, "énoncé Ex2 : « départ » au-dessus du trait, sous « 1 tour »")
    ok(cx1 + 1.5 < tx < cx2 - 1.5 and cy1 + 0.4 < ty < cy2 - 0.4, "énoncé Ex2 : « 1 tour » au milieu de la boucle, loin du chemin")
else:
    ok(False, "énoncé Ex2 : chemin, trait de départ et leurs textes")
sans_reponse(code, (DR, DM, EC, TT, TT * DON), "énoncé Ex2")

# --- Ex2 Q1 : multiplication posée 385 × 8 avec ses retenues
code = fig[N_[5]]
lg, ret, notes, signes, filets = pose(code)
ok([nombre(l_) for _, l_ in lg] == [str(TOUR), str(RO), str(DR)], f"Ex2 Q1 : lignes de la multiplication posée {[nombre(l_) for _, l_ in lg]}")
if len(lg) == 3:
    ok(alignee(lg) and all(c_ == "otGreenDark" for _, _, c_ in lg[2][1]), "Ex2 Q1 : chiffres alignés à droite, résultat en vert")
    attendues, c_ = {}, 0
    for i, ch in enumerate(reversed(str(TOUR))):
        c_ = (int(ch) * RO + c_) // 10
        if c_ and i + 1 < len(str(TOUR)):
            attendues[i + 1] = str(c_)
    lues = {round(-x / 0.5): c_ for x, y, c_ in ret if y > lg[0][0]}
    ok(lues == attendues and len(ret) == len(attendues) and attendues == {1: str(c1), 2: str(c2)}, f"Ex2 Q1 : retenues {lues} au lieu de {attendues}, au-dessus de leur colonne")
    ok(signes == [(lg[1][0], r"\times")] and len(filets) == 1 and lg[1][0] > filets[0] > lg[2][0] and not notes, "Ex2 Q1 : signe ×, un trait")

# --- Ex2 Q2 : les barres de Romane et de Milo, à l’échelle
code = fig[N_[6]]
b6 = barres(code)
ok([b_[0] for b_ in b6] == ["otNavy!22"] * MI + ["otGreenDark!22"] * (RO - MI) + ["otOrange!30"] * MI, f"Ex2 Q2 : {RO} tours pour Romane dont {RO - MI} de plus, {MI} pour Milo")
ech = []
if len(b6) == RO + MI:
    hr, bm = b6[:RO], b6[RO:]
    ok(all(proche(b_[5], c_[3]) and proche(b_[4], c_[4]) for b_, c_ in zip(hr, hr[1:])) and all(proche(b_[5], c_[3]) and proche(b_[4], c_[4])
                                                                                                           for b_, c_ in zip(bm, bm[1:])),
       "Ex2 Q2 : tours bout à bout")
    ok(proche(hr[0][3], bm[0][3]) and hr[0][4] > bm[0][4], "Ex2 Q2 : barres alignées à gauche, Romane au-dessus")
    for b_ in b6:
        ech.append((b_[5] - b_[3]) / TOUR)
        ok(textes_dans(code, b_) == [f"${TOUR}$"], f"Ex2 Q2 : {TOUR} écrit dans chaque tour")
    ok(all(abs(e_ / ech[0] - 1) < 0.004 for e_ in ech), f"Ex2 Q2 : tous les tours à la même échelle {[round(e_ * 1e4, 3) for e_ in ech]}")
    ok([t_ for o, x, y, t_ in noeuds(code) if "anchor=east" in o and x < hr[0][3]] == ["Romane", "Milo"]
       and all(proche(y, (b_[4] + b_[6]) / 2, 0.002) for (o, x, y, t_), b_ in zip([n_ for n_ in noeuds(code) if "anchor=east" in n_[0]], (hr[0], bm[0]))),
       "Ex2 Q2 : le prénom devant chaque barre")
    ok(any(proche(x1, bm[-1][5]) and proche(x2, bm[-1][5]) and proche(min(y1, y2), bm[-1][6]) and proche(max(y1, y2), hr[0][4]) for x1, y1, x2, y2 in guides(code)),
       "Ex2 Q2 : pointillés du bout de la barre de Milo à celle de Romane")
    acc = accolades(code)
    ok(len(acc) == 1 and not acc[0][5] and proche(acc[0][1], hr[MI][3]) and proche(acc[0][3], hr[-1][5]) and acc[0][2] > hr[0][6]
       and acc[0][6] == dl(f"${RO - MI}$ tours de plus :", rf"${RO - MI} \times {TOUR} = {EC}$ m") and acc[0][0] == "otGreenDark", "Ex2 Q2 : accolade au-dessus des tours en plus")
memes_textes(code, ["Romane", "Milo"] + [f"${TOUR}$"] * (RO + MI) + [dl(f"${RO - MI}$ tours de plus :", rf"${RO - MI} \times {TOUR} = {EC}$ m"), rf"${d(DR)} - {d(DM)} = {EC}$"],
             "Ex2 Q2")

# --- Ex2 Q3 : 14 cases de 4 €
code = fig[N_[7]]
b7 = sorted(barres(code), key=lambda z: z[3])
ok([b_[0] for b_ in b7] == ["otNavy!22"] * RO + ["otOrange!30"] * MI, f"Ex2 Q3 : {RO} cases pour Romane puis {MI} pour Milo")
if len(b7) == TT:
    ok(all(proche(b_[5], c_[3]) and proche(b_[4], c_[4]) for b_, c_ in zip(b7, b7[1:])) and all(proche(b_[5] - b_[3], b7[0][5] - b7[0][3]) for b_ in b7),
       "Ex2 Q3 : cases égales et jointives")
    ok(all(textes_dans(code, b_) == [f"${DON}$"] for b_ in b7), f"Ex2 Q3 : {DON} dans chaque case")
    acc = accolades(code)
    att = [(False, b7[0][3], b7[RO - 1][5], f"Romane : ${RO}$ tours"), (False, b7[RO][3], b7[-1][5], f"Milo : ${MI}$ tours"),
           (True, b7[0][3], b7[-1][5], dl(rf"${TT}$ cases de ${DON}$ € : ${TT} \times 2 = {2 * TT}$,", rf"puis ${2 * TT} \times 2 = {4 * TT}$ €"))]
    ok(len(acc) == 3 and all(any(a_[5] == m and proche(a_[1], x1) and proche(a_[3], x2) and a_[6] == lab for a_ in acc) for m, x1, x2, lab in att), "Ex2 Q3 : accolades")
memes_textes(code, [f"${DON}$"] * TT + [f"Romane : ${RO}$ tours", f"Milo : ${MI}$ tours",
                                         dl(rf"${TT}$ cases de ${DON}$ € : ${TT} \times 2 = {2 * TT}$,", rf"puis ${2 * TT} \times 2 = {4 * TT}$ €")], "Ex2 Q3")
# --- carte
code = fig[N_[8]]
memes_textes(code, ["Multiplication", "Exercices corrigés · CE2", "Décomposer, multiplier par 10, poser", "Synthèse : la course solidaire"], "carte")
pc = [(f_, float(x), float(y)) for f_, x, y in re.findall(r"\\filldraw\[fill=([^,\]]+), draw=[^,\]]+, line width=0\.5pt\] " + P2_ + r" circle \(0\.12\);", code)]
ok(len(pc) == 24 and len({round(x, 3) for _, x, _ in pc}) == 8 and len({round(y, 3) for _, _, y in pc}) == 3, "carte : petit verger de 3 rangées de 8")
bleus = [x for f_, x, _ in pc if f_ == "otNavy!30"]
verts = [x for f_, x, _ in pc if f_ == "otGreenDark!45"]
gc = guides(code)
ok(len(bleus) == 18 and len(verts) == 6 and max(bleus) < min(verts) and len(gc) == 1 and proche(gc[0][0], (max(bleus) + min(verts)) / 2)
   and gc[0][1] < min(y for *_, y in pc) - 0.12 and gc[0][3] > max(y for *_, y in pc) + 0.12,
   "carte : 6 colonnes bleues, 2 vertes, pointillés entre les deux sur toutes les rangées")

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
    f"Le verger : {R1} rangées de {N} pommiers ; le verger voisin a {R2} rangées de {N} pommiers",
    f"Les {R1} rangées de {N} pommiers séparées en {DZ} et {U} colonnes : {R1} × {DZ} = {R1 * DZ} et {R1} × {U} = {R1 * U}, {R1 * DZ} + {R1 * U} = {P1}",
    f"Tableau de numération : {T} × {N} = {P3}, puis {P3} × 10 = {P2}, chaque chiffre avance d’un rang",
    f"Multiplication posée de {N} par {R3} : {N} × {R1} = {P1}, {N} × {R2} = {P2}, {P1} + {P2} = {TOUT}",
    f"Course solidaire : un tour du parc de {TOUR} m, Romane fait {RO} tours, Milo {MI} tours, {DON} € par tour",
    f"Multiplication posée de {TOUR} par {RO} avec les retenues {c1} et {c2} : {TOUR} × {RO} = {tt(DR)}",
    f"Schéma en barres à l’échelle : Romane {RO} tours de {TOUR} m, Milo {MI} tours, {RO - MI} × {TOUR} = {EC} m de plus",
    f"{TT} cases de {DON} €, {RO} pour Romane et {MI} pour Milo : {TT} × 2 = {2 * TT}, {2 * TT} × 2 = {4 * TT}, donc {TT} × {DON} = {DON * TT} €",
    "Aperçu : exercices corrigés de multiplication en CE2, décomposer, multiplier par 10 et poser",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 13, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b2 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "ce2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["ce2/multiplier-en-decomposant", "ce2/multiplier-par-10-par-100-et-par-des-dizaines", "ce2/multiplier-en-colonnes-par-un-chiffre",
                            "ce2/multiplier-en-colonnes-par-deux-chiffres", "ce2/multiplier-par-4-et-par-8"], "chapitres remplacés (redirection des anciennes pages)")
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
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS) for n in re.findall(r"\d+(?:\\,\d{3})*", f_) if int(n.replace(r"\,", "")) > 10_000]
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
        ok(f"/ressources-gratuites/{SLUG}/" in fichier.read_text(encoding="utf-8").split("<!-- optitab:1 -->", 1)[-1], f"lien retour absent du texte : {chemin}")
    ok(url_publique(chemin) in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / dossier_de(lien) / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 90, f"formules lues : {len(formules)}")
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
ok(not re.search(r"(?<!\w)\d{1,3} \d{3}(?!\d)", faq), "FAQ : espace ordinaire dans un nombre (insécable attendue)")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Chaque chiffre prend une valeur 10 fois plus grande : les unités deviennent des dizaines, et on écrit un 0 aux unités\. Par exemple, (\d+) × 10 = (\d+)\.",
    r"Chaque chiffre prend une valeur 100 fois plus grande : on écrit deux 0 à droite du nombre\. Par exemple, (\d+) × 100 = (\d+\u00a0\d{3})\.",
    r"On multiplie par 2, 3 ou 4, puis par 10\. Par exemple, (\d+) × (\d+) = (\d+) × \2 × 10 = (\d+)\.",
    r"On sépare les dizaines et les unités, on multiplie chaque partie, puis on additionne : (\d+) × (\d+) = \1 × (\d+) \+ \1 × (\d+) = (\d+) \+ (\d+) = (\d+)\.",
    r"On multiplie chaque chiffre du haut par le chiffre du bas, en commençant par les unités, et on ajoute la retenue au produit suivant\. Par exemple, (\d+) × (\d+) = (\d+)\.",
    r"On calcule un ordre de grandeur : (\d+) × (\d+) est proche de (\d+) × \2 = (\d\u00a0\d{3}), donc \1 × \2 = (\d+) est vraisemblable\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["73", "730"], ["46", f"4{NBSP}600"], ["30", "17", "3", "510"], ["8", "34", "30", "4", "240", "32", "272"], ["216", "4", "864"],
                    ["198", "5", "200", f"1{NBSP}000", "990"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    g4 = lu[4].groups()
    ok(int(g4[0]) % 10 * int(g4[1]) >= 10, "FAQ 5 : l’exemple a bien une retenue")
    for deja in (r"73 \times 10", r"46 \times 100", r"30 \times 17", r"8 \times 34", r"216 \times 4", r"198 \times 5"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de multiplication de CE2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "ce2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("339_tables-facteurs-et-multiples", "340_doubles-moities-et-reperes-de-60", "341_multiplier-par-10-par-100-et-par-des-dizaines", "342_multiplier-en-decomposant",
                "343_multiplier-par-4-et-par-8", "344_multiplier-en-colonnes-par-un-chiffre", "345_multiplier-en-colonnes-par-deux-chiffres"):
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


PROPRES = ["verger", "pommier", "course", "parc", "mairie", "Romane", "Milo", d(DR), d(DM)]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not present(propre, autre), f"contexte ou exemple déjà présent dans {chemin} : {propre}")
# les multiplications de la page ne sont pas déjà faites ailleurs (dans un sens ou dans l’autre)
PRODUITS = [(R1, N), (R2, N), (N, R3), (TOUR, RO), (TOUR, MI), (TT, DON), (54, 10), (40, 21), (6, 23)]
for chemin, autre in autres:
    plat = autre.replace("\\times", "×").replace(r"\,", "").replace(NBSP, "")
    for a_, b_ in PRODUITS:
        ok(not re.search(rf"(?<![\d,.]){a_} ?[×x*] ?{b_}(?![\d,])|(?<![\d,.]){b_} ?[×x*] ?{a_}(?![\d,])", plat), f"multiplication {a_} × {b_} déjà faite dans {chemin}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
ecrit(r"Pour **multiplier par 10**, chaque chiffre prend une valeur $10$ fois plus grande : on écrit un $0$ aux unités, $54 \times 10 = 540$. Pour **multiplier par 100**, "
      r"on écrit deux $0$ : $54 \times 100 = 5\,400$.", "rappel : par 10 et par 100")
ecrit(r"Pour **multiplier par 20, 30, 40…**, on multiplie par $2$, $3$, $4$…, puis par $10$ : $40 \times 21 = 4 \times 21 \times 10 = 840$.", "rappel : par des dizaines")
ecrit(r"Pour **décomposer**, on multiplie les dizaines, puis les unités, et on additionne : $6 \times 23 = 6 \times 20 + 6 \times 3 = 120 + 18 = 138$.", "rappel : décomposer")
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
