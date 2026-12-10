# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de statistiques : 3e ».

    python -X utf8 contenu/exercices-corriges/statistiques-3e/verifier.py

1. Chaque relation entre nombres écrite dans la page ou dans un schéma (« = »,
   « ≈ », « < », « > », « ⩽ », « ⩾ », « ≠ ») est recalculée en fractions exactes :
   une égalité doit être exacte, un « ≈ » doit être l'arrondi au nombre de
   décimales écrit, une comparaison doit être vraie. Les blocs `aligned` sont
   relus ligne par ligne (une ligne qui commence par « & » continue la précédente).
2. Chaque réponse est recalculée à partir des seules données de l'énoncé
   (moyennes, médianes, étendues, fréquences, effectifs cumulés, angles,
   pourcentages, comparaisons des villes) et chaque phrase de résultat est
   refaite avec ces valeurs, puis cherchée dans la page.
3. Les données de la page (listes, tableaux) sont celles des schémas ; les
   barres sont mesurées dans le TikZ (hauteur = valeur × échelle), les angles du
   diagramme circulaire aussi, les cellules du tableur sont relues ; les schémas
   des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026).
"""
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import median

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")


def d(x, n=1):
    """Écriture LaTeX à la française, au plus n décimales : 46{,}7 ; 13{,}5 ; 2."""
    s = f"{float(x):.{n}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def mille(n):
    s = str(n)
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

# ---------------------------------------------------------------- Données lues dans la page (pas dans les figures)
def liste_page(motif_avant):
    m = re.search(re.escape(motif_avant) + r"\s*((?:\$\d+\$ ; )+\$\d+\$)", CORPS)
    return [int(v) for v in re.findall(r"\$(\d+)\$", m.group(1))] if m else None


MASSES = liste_page("dans l’ordre où il les a pesées :")
ok(MASSES is not None and len(MASSES) == 9, f"Ex1 : liste des masses illisible {MASSES}")


def tableau_md(entete):
    """Lignes d'un tableau Markdown dont la première cellule est « entete »."""
    lignes = [l for l in CORPS.splitlines() if l.startswith(f"| {entete} |")]
    return [[c.strip() for c in l.strip("|").split("|")][1:] for l in lignes]


def nombres(cases):
    return [int(c.strip("$")) for c in cases]


t2 = tableau_md("Nombre de voitures")
VOIT = nombres(t2[0]) if t2 else None
VALS = nombres(tableau_md("Nombre de personnes")[0])
PLUIE = [v for ligne in tableau_md("Pluie (mm)") for v in nombres(ligne)]
MOIS = [m for ligne in tableau_md("Mois") for m in ligne]
ok(VALS == [1, 2, 3, 4, 5] and VOIT is not None and len(VOIT) == 5, "Ex2 : tableau illisible")
ok(len(PLUIE) == 12 and MOIS[5] == "Juin" and MOIS[6] == "Juil." and MOIS[10] == "Nov.", f"Ex4 : tableaux illisibles {PLUIE} {MOIS}")
INES, HUGO = FIG.EX3_INES, FIG.EX3_HUGO        # données de l'exercice 3 : dans le tableur (relu en 3.)

# ---------------------------------------------------------------- 1. Chaque relation entre nombres
def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def dfrac(s):
    for nom in ("\\dfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            if j >= len(s) or s[j] != "{":
                return None
            f1 = accolade(s, j)
            if f1 + 1 >= len(s) or s[f1 + 1] != "{":
                return None
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    return s


def valeur(s):
    """Valeur exacte (Fraction) d'une expression numérique LaTeX, ou None."""
    s = s.strip()
    if not s:
        return None
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    s = s.replace("^\\circ", "").replace("°", "").replace("\\%", "").replace("\\left", "").replace("\\right", "")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\ ", " ").replace("\\,", " ").replace("\\quad", " ")
    s = dfrac(s)
    if s is None or re.search(r"[A-Za-z\\_'\[\];:]", s):
        return None
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    s = re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s)
    try:
        v = eval(s, {"F": F, "__builtins__": {}})
    except Exception:
        return None
    return F(v)


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\neq|\\approx)"
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "illisibles": 0}


def enonces(txt):
    res = []
    for bloc in re.findall(r"\$\$(.+?)\$\$", txt, re.S):
        bloc = re.sub(r"\\(begin|end)\{aligned\}", " ", bloc)
        courant = None
        for ligne in bloc.split("\\\\"):
            ligne = " ".join(ligne.split())
            if not ligne:
                continue
            suite = ligne.startswith("&")
            ligne = ligne.replace("&", " ")
            if suite and courant is not None:
                courant += " " + ligne
            else:
                if courant is not None:
                    res.append(courant)
                courant = ligne
        if courant is not None:
            res.append(courant)
    res += re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))
    sortie = []
    for r in res:
        for morceau in r.split("\\qquad"):
            morceau = re.sub(r"\\text\{[^{}]*\}\s*:", " ", morceau)
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [valeur(m) for m in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            if membres[i].strip() and membres[i + 1].strip():
                stats["illisibles"] += 1
                ok(not re.search(r"\d", membres[i]) or not re.search(r"\d", membres[i + 1]) or "text" in brut,
                   f"{ou} : relation illisible « {brut} »")
            continue
        if op == "\\approx":
            ecrit_ = membres[i + 1].strip()
            m = re.fullmatch(r"-?\d+(?:\{,\}(\d+))?", ecrit_)
            if not m:
                continue
            n = len(m.group(1) or "")
            stats["arrondis"] += 1
            ok(abs(a - b) <= F(1, 2 * 10 ** n), f"{ou} : arrondi faux « {brut} » ({float(a)})")
        elif op == "=":
            stats["egalites"] += 1
            ok(a == b, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} = {float(a)}, pas {float(b)})")
        else:
            stats["comparaisons"] += 1
            ok({"<": a < b, ">": a > b, "\\leqslant": a <= b, "\\geqslant": a >= b, "\\neq": a != b}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 45 and stats["arrondis"] >= 5 and stats["illisibles"] == 0, f"relations lues : {stats}")
NB_PAGE = dict(stats)

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée depuis l'énoncé
def med(serie):
    return F(median(sorted(serie))).limit_denominator()


def moy(serie):
    return F(sum(serie), len(serie))


# Exercice 1
S1 = sorted(MASSES)
M1, Me1, E1 = moy(MASSES), med(MASSES), max(MASSES) - min(MASSES)
A1 = [m for m in MASSES if m >= FIG.EX1_CALIBRE_A]
P1 = F(100 * len(A1), len(MASSES))
avec = MASSES + [FIG.EX1_AJOUT]
M1b, Me1b = moy(avec), med(avec)
ok(liste_page("::: etape Ranger les masses dans l’ordre croissant\n") == S1, "Ex1 Q2 : série rangée")
ok(liste_page("Série rangée :") == sorted(avec), "Ex1 Q4 : série rangée avec la dixième pomme")
for phrase, quoi in (
        (rf"La masse moyenne d’une pomme du panier est de ${d(M1)}$ g.", "Ex1 Q1"),
        (rf"$1\,404 \div 8 = {d(F(sum(MASSES), len(set(MASSES))))}$ est faux", "Ex1 Q1 : erreur fréquente"),
        (rf"il n’y a que ${len(set(MASSES))}$ masses différentes, mais il y a bien ${len(MASSES)}$ pommes", "Ex1 Q1 : masses différentes"),
        (rf"La masse médiane est de ${d(Me1)}$ g : au moins la moitié des pommes pèsent ${d(Me1)}$ g ou moins", "Ex1 Q2"),
        (rf"La $5^{{\text{{e}}}}$ valeur est ${d(S1[4])}$ : il y a $4$ masses avant elle et $4$ masses après elle.", "Ex1 Q2 : rang 5"),
        (rf"c’est ${MASSES[4]}$ g, la pomme la plus lourde du panier", "Ex1 Q2 : erreur (5e masse non rangée)"),
        (rf"la médiane est ${d(Me1)}$ g, pas ${MASSES[4]}$ g", "Ex1 Q2 : erreur"),
        (rf"Les masses d’au moins ${FIG.EX1_CALIBRE_A}$ g sont " + ", ".join(f"${v}$" for v in sorted(A1)[:-1]) + f" et ${sorted(A1)[-1]}$ : il y a ${len(A1)}$ pommes de calibre A.", "Ex1 Q3 : calibre A"),
        (rf"L’étendue est de ${E1}$ g", "Ex1 Q3 : étendue"),
        (rf"Environ ${d(P1)}$ % des pommes du panier sont de calibre A.", "Ex1 Q3 : pourcentage"),
        (rf"première et la dernière masse de la liste non rangée : ${MASSES[-1]} - {MASSES[0]} = {MASSES[-1] - MASSES[0]}$ g", "Ex1 Q3 : erreur"),
        (rf"La masse moyenne passe de ${d(M1)}$ g à ${d(M1b)}$ g, soit ${d(M1 - M1b)}$ g de moins, alors que la masse médiane reste ${d(Me1b)}$ g.", "Ex1 Q4"),
        (rf"$\dfrac{{{d(M1)} + {FIG.EX1_AJOUT}}}{{2}} = {d((M1 + FIG.EX1_AJOUT) / 2)}$ g", "Ex1 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(Me1 == Me1b and M1 != M1b and MASSES[4] != Me1, "Ex1 : la médiane ne bouge pas, la moyenne si ; la 5e masse non rangée n’est pas la médiane")
ok(S1[0] != MASSES[0] or S1[-1] != MASSES[-1], "Ex1 Q3 : l’erreur fréquente (premier et dernier) doit donner un autre nombre")

# Exercice 2
N2 = sum(VOIT)
serie2 = [v for v, n in zip(VALS, VOIT) for _ in range(n)]
M2, Me2 = moy(serie2), med(serie2)
f_seul = F(100 * VOIT[0], N2)
au_moins_3 = sum(n for v, n in zip(VALS, VOIT) if v >= 3)
angles = [F(360 * n, N2) for n in VOIT]
cumul = [sum(VOIT[:i + 1]) for i in range(len(VOIT))]
for phrase, quoi in (
        (rf"L’agent a observé ${N2}$ voitures. Le conducteur est seul dans environ ${d(f_seul)}$ % des voitures, et environ ${d(F(100 * au_moins_3, N2))}$ % des voitures transportent au moins $3$ personnes.", "Ex2 Q1"),
        (rf"$4 + 2 + 1 = {au_moins_3}$ voitures", "Ex2 Q1 : au moins 3"),
        (rf"soit environ ${d(f_seul)}$ % des voitures.", "Ex2 Q1 : seul"),
        (rf"$\dfrac{{{VOIT[2]}}}{{{N2}}} \approx {d(F(VOIT[2], N2), 3)}$, soit ${d(F(100 * VOIT[2], N2))}$ %", "Ex2 Q1 : erreur"),
        (rf"Il y a en moyenne ${d(M2)}$ personne par voiture.", "Ex2 Q2"),
        (rf"$\dfrac{{1 + 2 + 3 + 4 + 5}}{{5}} = {d(moy(VALS))}$", "Ex2 Q2 : erreur"),
        (rf"${VOIT[0]}$ voitures sur ${N2}$ n’ont qu’une personne à bord", "Ex2 Q2 : erreur (effectif)"),
        (rf"Les effectifs cumulés sont " + ", ".join(f"${c}$" for c in cumul[:-1]) + f" et ${cumul[-1]}$.", "Ex2 Q3 : effectifs cumulés"),
        (rf"Comme ${VOIT[0]} + {VOIT[1]} = {cumul[1]}$, celles de rang ${VOIT[0] + 1}$ à ${cumul[1]}$ en ont $2$.", "Ex2 Q3 : rangs"),
        (rf"Les voitures de rang $1$ à ${VOIT[0]}$ ont $1$ personne.", "Ex2 Q3 : rangs 1"),
        (rf"La médiane vaut ${d(Me2)}$ personnes", "Ex2 Q3"),
        (rf"seules ${VOIT[2]}$ voitures sur ${N2}$ ont $3$ personnes, et la $15^{{\text{{e}}}}$ voiture en a ${serie2[14]}$", "Ex2 Q3 : erreur"),
        (rf"Chaque voiture compte pour $\dfrac{{360}}{{{N2}}} = {d(F(360, N2))}$ degrés", "Ex2 Q4 : 12 degrés"),
        ("Les secteurs mesurent " + ", ".join(f"${d(a)}°$ pour ${v}$" + (" personne" if v == 1 else "") for a, v in list(zip(angles, VALS))[:-1])
         + f" et ${d(angles[-1])}°$ pour ${VALS[-1]}$ personnes.", "Ex2 Q4"),
        (rf"un secteur de ${d(f_seul)}°$ pour le conducteur seul", "Ex2 Q4 : erreur")):
    ecrit(phrase, quoi)
ok(serie2[14] == serie2[15] == Me2, "Ex2 Q3 : 15e et 16e valeurs")
ok(sum(angles) == 360 and all(a.denominator == 1 for a in angles), "Ex2 Q4 : angles entiers, somme 360°")

# Exercice 3
Mi, Mh, Mei, Meh = moy(INES), moy(HUGO), med(INES), med(HUGO)
Ei, Eh = max(INES) - min(INES), max(HUGO) - min(HUGO)
plus15 = [v for v in HUGO if v > FIG.EX3_SEUIL]
ok(liste_page("::: etape La médiane d’Inès\nSérie rangée :") == sorted(INES), "Ex3 Q2 : série d’Inès rangée")
ok(liste_page("::: etape La médiane de Hugo\nSérie rangée :") == sorted(HUGO), "Ex3 Q2 : série de Hugo rangée")
for phrase, quoi in (
        (rf"Inès et Hugo marquent tous les deux en moyenne ${d(Mi)}$ paniers par match.", "Ex3 Q1"),
        (rf"$104 \div 9 \approx {d(F(sum(INES), 9))}$ est faux", "Ex3 Q1 : erreur"),
        (rf"La médiane vaut ${d(Mei)}$ paniers pour Inès et ${d(Meh)}$ paniers pour Hugo", "Ex3 Q2"),
        (rf"$\dfrac{{{HUGO[3]} + {HUGO[4]}}}{{2}} = {d(F(HUGO[3] + HUGO[4], 2))}$", "Ex3 Q2 : erreur"),
        (rf"seuls ${sum(1 for v in HUGO if v > F(HUGO[3] + HUGO[4], 2))}$ matchs sur $8$ dépassent ${d(F(HUGO[3] + HUGO[4], 2))}$ paniers", "Ex3 Q2 : erreur, comptage"),
        (rf"L’étendue vaut ${Ei}$ paniers pour Inès et ${Eh}$ paniers pour Hugo. L’entraîneur doit choisir Inès", "Ex3 Q3"),
        (rf"Hugo a aussi marqué seulement ${sorted(HUGO)[0]}$ et ${sorted(HUGO)[1]}$ paniers", "Ex3 Q3 : erreur"),
        (rf"Inès n’est jamais descendue sous ${min(INES)}$ paniers", "Ex3 Q3 : minimum d’Inès"),
        (rf"Hugo a marqué plus de ${FIG.EX3_SEUIL}$ paniers lors de ${len(plus15)}$ matchs : " + ", ".join(f"${v}$" for v in sorted(plus15, reverse=True)[:-1]) + f" et ${min(plus15)}$ paniers.", "Ex3 Q4"),
        (rf"lors de ${d(F(100 * len(plus15), 8))}$ % de ses matchs", "Ex3 Q4 : pourcentage"),
        ("On peut saisir `=MOYENNE(B2:B9)`, ou `=SOMME(B2:B9)/8`. Étirée jusqu’à C10, elle devient `=MOYENNE(C2:C9)`", "Ex3 Q4 : formules")):
    ecrit(phrase, quoi)
ok(Mi == Mh and Ei < Eh and sum(INES) == sum(HUGO) == 104, "Ex3 : même moyenne, Inès plus régulière")
ok(med(HUGO) == 12 and sum(1 for v in HUGO if v <= 12) * 2 >= len(HUGO), "Ex3 Q2 : interprétation de la médiane de Hugo")

# Exercice 4
M4, Me4 = moy(PLUIE), med(PLUIE)
iM, im = PLUIE.index(max(PLUIE)), PLUIE.index(min(PLUIE))
NOMS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
ete = sum(PLUIE[i] for i in (5, 6, 7))
S4 = sorted(PLUIE)
B = FIG.EX4_VILLE_B
for phrase, quoi in (
        (rf"La plus grande valeur est ${max(PLUIE)}$ mm, en {NOMS[iM]} ; la plus petite est ${min(PLUIE)}$ mm, en {NOMS[im]}.", "Ex4 Q1 : extrêmes"),
        (rf"Le mois le plus pluvieux est {NOMS[iM]}, avec ${max(PLUIE)}$ mm. L’étendue est de ${max(PLUIE) - min(PLUIE)}$ mm", "Ex4 Q1"),
        (rf"La précipitation mensuelle moyenne de la ville A est de ${d(M4)}$ mm. Il est tombé ${d(F(100 * ete, sum(PLUIE)))}$ % de la pluie", "Ex4 Q2"),
        (rf"La part de l’été compare ${ete}$ mm au total de ${sum(PLUIE)}$ mm.", "Ex4 Q2 : erreur"),
        (rf"$\dfrac{{{ete}}}{{3}} = {d(F(ete, 3))}$ mm", "Ex4 Q2 : erreur, moyenne de l’été"),
        (rf"La $6^{{\text{{e}}}}$ valeur est ${S4[5]}$ et la $7^{{\text{{e}}}}$ est ${S4[6]}$ :", "Ex4 Q3 : 6e et 7e"),
        (rf"La médiane est de ${d(Me4)}$ mm", "Ex4 Q3"),
        (rf"$\dfrac{{{PLUIE[5]} + {PLUIE[6]}}}{{2}} = {d(F(PLUIE[5] + PLUIE[6], 2))}$ mm", "Ex4 Q3 : erreur"),
        (rf"Total de la ville B : $12 \times {B['moyenne']} = {12 * B['moyenne']}$ mm, comme pour la ville A (${sum(PLUIE)}$ mm à la question 2). L’affirmation a est **vraie**.", "Ex4 Q4 a"),
        (rf"La médiane de la ville B est ${B['médiane']}$ mm : au moins la moitié des $12$ mois, soit au moins $6$ mois, ont reçu ${B['médiane']}$ mm ou plus. L’affirmation b est **vraie**.", "Ex4 Q4 b"),
        (rf"L’étendue vaut ${max(PLUIE) - min(PLUIE)}$ mm pour la ville A et ${B['étendue']}$ mm pour la ville B : les précipitations de la ville B sont moins dispersées. L’affirmation c est **fausse**.", "Ex4 Q4 c"),
        (rf"moyenne ${B['moyenne']}$ mm, médiane ${B['médiane']}$ mm, étendue ${B['étendue']}$ mm", "Ex4 Q4 : données de B")):
    ecrit(phrase, quoi)
ok(liste_page("::: etape Ranger les valeurs\n") == S4, "Ex4 Q3 : série rangée")
ok(sum(1 for v in PLUIE if v < Me4) == 6 and sum(1 for v in PLUIE if v > Me4) == 6, "Ex4 Q3 : six mois de chaque côté")
ok(12 * B["moyenne"] == sum(PLUIE) and max(PLUIE) - min(PLUIE) > B["étendue"], "Ex4 Q4 : a vraie, c fausse")
ok(PLUIE[5] + PLUIE[6] != S4[5] + S4[6], "Ex4 Q3 : l’erreur fréquente doit donner un autre nombre")

# ---------------------------------------------------------------- 3. Figures
ok(FIG.EX1_MASSES == MASSES and FIG.EX2_VALEURS == VALS and FIG.EX2_EFFECTIFS == VOIT and FIG.EX4_PLUIE == PLUIE, "figures : données ≠ page")
ok(FIG.EX4_ETE == (5, 6, 7) and FIG.EX1_AJOUT == 76 and FIG.EX1_CALIBRE_A == 160 and FIG.EX3_SEUIL == 15, "figures : paramètres ≠ page")
ok(re.search(r"ajoute dans le panier une dixième pomme, abîmée, de \$76\$ g", CORPS) and "d’au moins $160$ g" in CORPS
   and "plus de $15$ paniers ?" in CORPS, "page : paramètres de l’énoncé")
noms_fig = list(FIG.FIGURES)
code = FIG.FIGURES
for i, nom in enumerate(noms_fig[:20]):
    ok("$$" not in code[nom], f"figure {nom} : « $$ » dans le code")
    for brut in enonces(code[nom]):
        relations(brut, f"figure {nom}")
ok(stats["egalites"] - NB_PAGE["egalites"] >= 15, f"figures : trop peu de relations lues ({stats} / {NB_PAGE})")

RECT = r"\\filldraw\[fill=[^,\]]+, draw=[^,\]]+, line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);"


class Hauteurs(list):
    """Hauteurs des barres d'un schéma ; égales à une liste de valeurs si chaque barre mesure valeur × k (à 0,001 cm près)."""
    def __eq__(self, autre):
        return len(self) == len(autre) and all(abs(h - float(v) * self.k) <= 0.0006 for h, v in zip(self, autre))


def hauteurs(c_, k):
    h = Hauteurs(float(y2) - float(y1) for _, y1, _, y2 in re.findall(RECT, c_))
    h.k = k
    return h


def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return " | ".join(res)


ok(hauteurs(code["masses-de-neuf-pommes-diagramme-en-barres"], FIG.K1) == MASSES, "figure : barres des masses")
ok(hauteurs(code["masse-moyenne-des-pommes-156-g"], FIG.K1) == MASSES, "figure : barres des masses (moyenne)")
ok(f"({f'{float(M1) * FIG.K1:.3f}'})" in code["masse-moyenne-des-pommes-156-g"].replace(",", ")(") or
   re.search(rf"-- \([\d.]+,{float(M1) * FIG.K1:.3f}\)", code["masse-moyenne-des-pommes-156-g"]), "figure : ligne de la moyenne à 156 g")
ok(hauteurs(code["nombre-de-personnes-par-voiture-diagramme-en-batons"], FIG.K2) == VOIT, "figure : bâtons des effectifs")
ok(hauteurs(code["frequences-en-pourcentage-des-voitures"], 0.056) == [F(100 * n, N2) for n in VOIT], "figure : barres des fréquences")
ok(hauteurs(code["precipitations-mensuelles-de-la-ville-a"], FIG.K4) == PLUIE, "figure : barres de pluie")
ok(hauteurs(code["mois-le-plus-pluvieux-et-etendue-73-mm"], FIG.K4) == PLUIE, "figure : barres de pluie (étendue)")
ok(hauteurs(code["moyenne-60-mm-et-pluie-de-l-ete-12-5-pourcent"], FIG.K4) == PLUIE, "figure : barres de pluie (moyenne)")
ok(re.search(rf"-- \([\d.]+,{float(M4) * FIG.K4:.3f}\)", code["moyenne-60-mm-et-pluie-de-l-ete-12-5-pourcent"]), "figure : ligne de la moyenne à 60 mm")
comp = code["comparer-les-villes-a-et-b-moyenne-mediane-etendue"]
ok(hauteurs(comp, 0.032) == [float(M4), B["moyenne"], float(Me4), B["médiane"], max(PLUIE) - min(PLUIE), B["étendue"]], "figure : comparaison des villes")
arcs = [round(float(b) - float(a), 3) for a, b in re.findall(r"arc\[start angle=([-\d.]+), end angle=([-\d.]+)", code["diagramme-circulaire-angles-168-108-48-24-12-degres"])]
ok(sorted(arcs) == sorted(float(a) for a in angles) and len(arcs) == 5, f"figure : secteurs {arcs}")
for nom in ("tableur-paniers-de-ines-et-de-hugo-sur-8-matchs", "formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers"):
    for k_, (a, b) in enumerate(zip(INES, HUGO)):
        ok(re.search(rf"\{{Match {k_ + 1}\}};.*?\{{{a}\}};.*?\{{{b}\}};", code[nom], re.S), f"figure {nom} : ligne du match {k_ + 1}")
ok("{Moyenne}" in code["tableur-paniers-de-ines-et-de-hugo-sur-8-matchs"] and "MOYENNE" not in code["tableur-paniers-de-ines-et-de-hugo-sur-8-matchs"],
   "énoncé : la ligne 10 du tableur doit être vide")
ok(code["formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers"].count("otOrange!30") == len(plus15), "figure : matchs de plus de 15 paniers surlignés")
ok("MOYENNE(B2:B9)" in code["formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers"] and "MOYENNE(C2:C9)" in code["formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers"], "figure : formules")
# séries rangées des schémas : les cases contiennent la série rangée
def cases(c_):
    return [int(v) for v in re.findall(r"inner sep=1\.3pt\] at \([-\d.]+,[-\d.]+\) \{\$(\d+)\$\};", c_)]


ok(cases(code["mediane-des-masses-5e-valeur-150-g"])[:9] == S1, "figure : masses rangées")
ok(cases(code["dixieme-pomme-de-76-g-moyenne-et-mediane"])[:19] == S1 + sorted(avec), "figure : masses rangées avant et après")
ok(cases(code["medianes-13-5-et-12-des-deux-series"])[:16] == sorted(INES) + sorted(HUGO), "figure : séries rangées d’Inès et de Hugo")
ok(cases(code["mediane-58-mm-des-precipitations"])[:12] == S4, "figure : pluies rangées")
# légendes écrites en mots : refaites à partir des données
NOMS_MOIS = NOMS
LEGENDES = {
    "mediane-des-masses-5e-valeur-150-g": [rf"médiane : la $5^{{\text{{e}}}}$ valeur sur ${len(MASSES)}$, soit ${S1[4]}$ g", "{4 valeurs}"],
    "etendue-48-g-et-pommes-de-calibre-a": [rf"calibre A (au moins ${FIG.EX1_CALIBRE_A}$ g) : ${len(A1)}$ pommes sur ${len(MASSES)}$",
                                            rf"les ${len(MASSES) - len(A1)}$ autres pèsent moins de ${FIG.EX1_CALIBRE_A}$ g"],
    "dixieme-pomme-de-76-g-moyenne-et-mediane": [rf"avec la pomme de ${FIG.EX1_AJOUT}$ g : moyenne ${d(M1)}$ g $\to$ ${d(M1b)}$ g",
                                                 rf"médiane : ${S1[4]}$ g $\to$"],
    "frequences-en-pourcentage-des-voitures": [rf"${d(F(100 * n, N2))}$ \%" for n in VOIT] + [rf"au moins $3$ personnes : ${au_moins_3}$ voitures, soit $\approx {d(F(100 * au_moins_3, N2))}$ \%"],
    "moyenne-ponderee-57-personnes-pour-30-voitures": [rf"moyenne : ${sum(v * n for v, n in zip(VALS, VOIT))} \div {N2} = {d(M2)}$ personne par voiture"]
    + [rf"{{${v * n}$}}" for v, n in zip(VALS, VOIT)],
    "mediane-15e-et-16e-voitures-2-personnes": [rf"$15^{{\text{{e}}}}$ et $16^{{\text{{e}}}}$ : ${serie2[14]}$ personnes",
                                                rf"effectifs cumulés : ${' \\,;\\ '.join(map(str, cumul))}$"],
    "diagramme-circulaire-angles-168-108-48-24-12-degres": [rf"${v}$ : ${d(a)}^\circ$" for v, a in zip(VALS, angles)],
    "meme-moyenne-13-paniers-pour-ines-et-hugo": [rf"trait rouge : la moyenne, ${d(Mi)}$ paniers"],
    "etendues-7-et-17-paniers-regularite": [rf"Inès : ${max(INES)} - {min(INES)} = {Ei}$ paniers", rf"Hugo : ${max(HUGO)} - {min(HUGO)} = {Eh}$ paniers"],
    "formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers": [rf"Hugo, plus de ${FIG.EX3_SEUIL}$ paniers : ${len(plus15)}$ matchs sur $8$"],
    "mois-le-plus-pluvieux-et-etendue-73-mm": [rf"mois le plus pluvieux : {NOMS_MOIS[iM]}, ${max(PLUIE)}$ mm", rf"le moins pluvieux : {NOMS_MOIS[im]}, ${min(PLUIE)}$ mm",
                                               rf"{{${max(PLUIE) - min(PLUIE)}$ mm}}"],
    "mediane-58-mm-des-precipitations": ["{5 mois}"],
}
for nom, attendus in LEGENDES.items():
    for a_ in attendus:
        ok(a_ in code[nom], f"figure {nom} : légende attendue « {a_} »")
ok(code["mediane-des-masses-5e-valeur-150-g"].count("{4 valeurs}") == 2 and code["mediane-58-mm-des-precipitations"].count("{5 mois}") == 2,
   "figures : accolades de part et d’autre de la médiane")
# schémas des énoncés : aucune réponse
for nom, dessins, interdits in (
        ("masses-de-neuf-pommes-diagramme-en-barres", ("dash pattern", ROUGE := "otRed"), ("moyenne", "médiane", "156", "étendue")),
        ("nombre-de-personnes-par-voiture-diagramme-en-batons", ("dash pattern", "arc["), ("moyenne", "médiane", "{,}", r"\%", "30", "360")),
        ("tableur-paniers-de-ines-et-de-hugo-sur-8-matchs", ("otOrange", "otGreen"), ("MOYENNE", "SOMME", "{,}")),
        ("precipitations-mensuelles-de-la-ville-a", ("dash pattern", "otRed", "otOrange"), ("moyenne", "médiane", "étendue", "720", "$60$", "$73$", "$58$"))):
    ecrits = textes(code[nom])
    ok(len(ecrits) > 20, f"énoncé : textes de {nom} non lus")
    ok(not any(z in code[nom] for z in dessins), f"énoncé : le schéma {nom} marque une réponse")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} écrit une réponse")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in (("masses-de-neuf-pommes-diagramme-en-barres", ("moyenne", "médiane", "156", "étendue")),
                       ("nombre-de-personnes-par-voiture-diagramme-en-batons", ("moyenne", "médiane", "%", "30 voitures", "1,9")),
                       ("tableur-paniers-de-ines-et-de-hugo-sur-8-matchs", ("13 paniers", "MOYENNE", "régulier")),
                       ("precipitations-mensuelles-de-la-ville-a", ("moyenne", "médiane", "étendue", "60 mm", "73"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
ok(alts["masses-de-neuf-pommes-diagramme-en-barres"].endswith(", ".join(map(str, MASSES[:-1])) + f" et {MASSES[-1]} grammes"), "alt : masses")
ok(alts["precipitations-mensuelles-de-la-ville-a"].endswith(", ".join(map(str, PLUIE[:-1])) + f" et {PLUIE[-1]} mm"), "alt : pluies")
ok(f"Inès en colonne B ({', '.join(map(str, INES))}) et Hugo en colonne C ({', '.join(map(str, HUGO))})" in alts["tableur-paniers-de-ines-et-de-hugo-sur-8-matchs"], "alt : tableur")
tous = " ".join(alts.values())
for frag in (f"1 404 ÷ 9 = {M1} g", f"la 5e valeur, {S1[4]} g, est la médiane", f"étendue 183 − 135 = {E1} g", f"les {len(A1)} pommes de calibre A",
             f"passe de {M1} g à {M1b} g, la médiane reste {Me1b} g", "46,7 %, 30 %, 13,3 %, 6,7 % et 3,3 %", f"total {sum(v * n for v, n in zip(VALS, VOIT))}",
             f"moyenne 57 ÷ 30 = 1,9", "la 15e et la 16e ont 2 personnes", "168° pour 1 personne, 108° pour 2, 48° pour 3, 24° pour 4 et 12° pour 5",
             f"la même moyenne, {Mi} paniers", "médiane (13 + 14) ÷ 2 = 13,5 pour Inès et (11 + 13) ÷ 2 = 12 pour Hugo",
             f"Inès de {min(INES)} à {max(INES)} paniers, soit {Ei}, et Hugo de {min(HUGO)} à {max(HUGO)} paniers, soit {Eh}",
             f"les {len(plus15)} matchs de Hugo à plus de 15 paniers en orange, soit 37,5 %", f"novembre avec {max(PLUIE)} mm", f"juillet avec {min(PLUIE)} mm",
             f"étendue {max(PLUIE) - min(PLUIE)} mm", f"la moyenne, {M4} mm", f"{ete} mm, soit 12,5 % de l’année", f"la 6e valeur {S4[5]} et la 7e valeur {S4[6]}",
             f"la médiane, {Me4} mm", f"moyennes {M4} et {B['moyenne']} mm, médianes {Me4} et {B['médiane']} mm, étendues {max(PLUIE) - min(PLUIE)} et {B['étendue']} mm"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

EXAMEN = "Type brevet"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "3e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 7, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["3e/statistiques"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("## Exercice 4 : Type brevet – " in CORPS, "titre de l’exercice type brevet")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(noms_fig == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in INFO["liees"]:
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/statistiques-3e" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/statistiques-3e/" in
   (FRONT / "contenu" / "exercices-corriges" / "probabilites-3e" / "formulaire.md").read_text(encoding="utf-8"), "lien dans le texte de la page de probabilités")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(moy([6, 9, 15]) == 10 and median([3, 5, 7, 8, 12]) == 7 and median([2, 4, 9, 11]) == 6.5 and 18 - 7 == 11, "FAQ : moyenne, médianes, étendue")
ok(F(2 * 3 + 5 * 1, 4) == F(11, 4) == F(275, 100) and moy([10, 11, 12, 13, 54]) == 20 and median([10, 11, 12, 13, 54]) == 12, "FAQ : pondérée, moyenne et médiane")
ok(F(25, 100) * 360 == 90, "FAQ : angle de 25 %")
for ex_faq in ("(6 + 9 + 15) ÷ 3 = 30 ÷ 3 = 10", "pour 3, 5, 7, 8 et 12, c’est 7", "(4 + 9) ÷ 2 = 6,5", "18 − 7 = 11", "(2 × 3 + 5 × 1) ÷ 4 = 11 ÷ 4 = 2,75",
               "la moyenne vaut 100 ÷ 5 = 20, mais la médiane vaut 12", "0,25 × 360° = 90°"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("6 + 9 + 15", "{4 + 9}", "2 \\times 3 + 5", "54", "0{,}25 \\times 360"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et données : pas déjà dans les pages liées
for chemin in INFO["liees"]:
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    for propre in ("pommes", "péage", "basket", "Inès", "précipitations", "1\\,404", "1 404", "57 personnes", "13{,}5", "720 mm"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
