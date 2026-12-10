# -*- coding: utf-8 -*-
"""Vérification de la page « Problèmes de maths corrigés : CM2 ».

    python -X utf8 -B contenu/exercices-corriges/problemes-cm2/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont relus dans le TikZ : schémas en barres à l'échelle (chaque
   morceau a la longueur de sa quantité, la même échelle d'un schéma à
   l'autre, accolades au bon endroit), divisions posées chiffre par chiffre
   (lignes refaites, quotient, reste), groupes comptés (bulbes, caissettes,
   jardinières, parterres), tableaux de proportionnalité ; les schémas des
   énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CM2 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet »).

PCM2_TEXTE et PCM2_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("PCM2_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/problemes-cm2"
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


sys.path.insert(0, os.environ.get("PCM2_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


def d(n):
    """Entier en LaTeX : 1\\,000 (espace fine dès 4 chiffres)."""
    s = str(n)
    return re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", s) if len(s) >= 4 else s


def tt(n):
    return d(n).replace(r"\,", " ")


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
    s = s.replace("\\times", "*").replace("\\div", "/")
    if re.search(r"[A-Za-z\\_'\[\];:€]", s):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d+)", r"F('\1')", s)
    try:
        return F(eval(s, {"F": F, "__builtins__": {}}))
    except Exception:
        return None


N = r"(\d+(?:\\,\d{3})?)"

# ======================================================================= Exercice 1 : le stand de crêpes
g = lire(r"À la kermesse, la classe de CM2 tient le stand de crêpes\. Elle a acheté les ingrédients pour \$" + N + r"\$ € et loué une crêpière pour \$" + N
         + r"\$ €\. Dans la journée, elle vend \$" + N + r"\$ crêpes au sucre à \$" + N + r"\$ € et \$" + N + r"\$ crêpes au chocolat à \$" + N + r"\$ €\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
ING, LOC, NS, PS, NC, PC = (entier(x) for x in g)
g = lire(r"3\. Le stand de maquillage a rapporté \$" + N + r"\$ € de moins que le stand de crêpes\. Combien les deux stands ont-ils rapporté ensemble \?", "Ex1 Q3")
ECART = entier(g[0]) if g else 0
lire(r"1\. Quelle somme la vente des crêpes a-t-elle rapportée \?", "Ex1 Q1")
lire(r"2\. Quel est le bénéfice de la classe, c’est-à-dire ce qui reste une fois les dépenses payées \?", "Ex1 Q2")
ok(FIG.EX1_VENTES == (("sucre", NS, PS), ("chocolat", NC, PC)) and FIG.EX1_DEPENSES == (("ingrédients", ING), ("crêpière", LOC)) and FIG.EX1_ECART == ECART,
   "schémas : données de l’exercice 1")
VS, VC = NS * PS, NC * PC
REC = VS + VC
DEP = ING + LOC
BEN = REC - DEP
MAQ = REC - ECART
ok(PS < PC and NS > NC and 0 < ECART < REC and BEN > 0, "Ex1 : données cohérentes (le chocolat plus cher, moins vendu)")
for phrase, quoi in (
        (r"On cherche d’abord ce que rapporte chaque sorte de crêpe : le nombre de crêpes multiplié par le prix d’une crêpe. Puis on additionne les deux sommes.", "Ex1 Q1 méthode"),
        (rf"${NS}$ crêpes à ${PS}$ € : ${NS} \times {PS} = {VS}$, soit ${VS}$ €.", "Ex1 Q1 étape 1"),
        (rf"${NC}$ crêpes à ${PC}$ € : ${NC} \times {PC} = {VC}$, soit ${VC}$ €. En tout : ${VS} + {VC} = {REC}$.", "Ex1 Q1 étape 2"),
        (rf"La vente des crêpes a rapporté ${REC}$ €.", "Ex1 Q1 résultat"),
        (rf"Additionner les nombres de crêpes et annoncer « ${NS + NC}$ € ». Or ${NS} + {NC} = {NS + NC}$ est le nombre de crêpes vendues, pas une somme d’argent : chaque crêpe "
         rf"rapporte ${PS}$ € ou ${PC}$ €, et ${REC} > {NS + NC}$.", "Ex1 Q1 erreur"),
        (r"Le bénéfice, c’est la recette moins toutes les dépenses. On additionne d’abord les dépenses, puis on les retire de la recette.", "Ex1 Q2 méthode"),
        (rf"Ingrédients et crêpière : ${ING} + {LOC} = {DEP}$, soit ${DEP}$ € de dépenses.", "Ex1 Q2 étape 1"),
        (rf"${REC} - {DEP} = {BEN}$. On vérifie par une addition : ${BEN} + {DEP} = {REC}$.", "Ex1 Q2 étape 2"),
        (rf"Le bénéfice de la classe est de ${BEN}$ €.", "Ex1 Q2 résultat"),
        (rf"Oublier la location de la crêpière et trouver « ${REC - ING}$ € », car ${REC} - {ING} = {REC - ING}$. Toutes les dépenses doivent être retirées : "
         rf"${REC - ING} - {LOC} = {BEN}$.", "Ex1 Q2 erreur"),
        (r"« De moins que » : le stand de maquillage a rapporté moins que le stand de crêpes, on fait une soustraction. Puis on additionne les deux recettes.", "Ex1 Q3 méthode"),
        (rf"${REC} - {ECART} = {MAQ}$ : le stand de maquillage a rapporté ${MAQ}$ €.", "Ex1 Q3 étape 1"),
        (rf"${REC} + {MAQ} = {REC + MAQ}$.", "Ex1 Q3 étape 2"),
        (rf"Les deux stands ont rapporté ${REC + MAQ}$ € ensemble.", "Ex1 Q3 résultat"),
        (rf"Lire « de moins » comme une addition, ${REC} + {ECART} = {REC + ECART}$, puis annoncer « ${2 * REC + ECART}$ € ». Le maquillage a rapporté moins que les crêpes, "
         rf"donc moins de ${REC}$ € : ${MAQ} < {REC}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : les bulbes
g = lire(r"Le club de jardinage a reçu \$" + N + r"\$ bulbes de tulipes\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
NB = entier(g[0])
g = lire(r"1\. Pour les apporter au jardin, on les range dans des caissettes de \$(\d+)\$ bulbes\. Combien faut-il de caissettes \?", "Ex2 Q1")
CA = int(g[0]) if g else 1
g = lire(r"2\. Si l’on plante \$(\d+)\$ bulbes par jardinière, combien de jardinières peut-on remplir complètement \?", "Ex2 Q2")
JA = int(g[0]) if g else 1
g = lire(r"3\. Le club choisit finalement de répartir ses bulbes entre ses \$(\d+)\$ parterres, le même nombre dans chacun et le plus possible\. Combien de bulbes restera-t-il "
         r"pour l’an prochain \?", "Ex2 Q3")
PA = int(g[0]) if g else 1
ok((FIG.EX2_BULBES, FIG.EX2_CAISSETTE, FIG.EX2_JARDINIERE, FIG.EX2_PARTERRES) == (NB, CA, JA, PA), "schémas : données de l’exercice 2")


def division_posee(dividende, diviseur):
    """Lignes de la division posée [(nombre, rang de son dernier chiffre)], refaites ici chiffre par chiffre."""
    s = str(dividende)
    cur, commence, lignes = 0, False, []
    for i, c in enumerate(s):
        r = len(s) - 1 - i
        cur = cur * 10 + int(c)
        if not commence and cur < diviseur:
            continue
        if commence:
            lignes.append((cur, r))
        commence = True
        qd, cur = divmod(cur, diviseur)
        lignes.append((qd * diviseur, r))
    lignes.append((cur, 0))
    return lignes


def partiels(a, dv):
    """Dividendes partiels successifs (le premier, puis ceux obtenus en abaissant un chiffre)."""
    s = str(a)
    k = next(k for k in range(1, len(s) + 1) if int(s[:k]) >= dv)
    return [int(s[:k])] + [n for i, (n, _) in enumerate(division_posee(a, dv)) if i % 2 == 1][:-1]


def etape_division(a, dv):
    """« $26 = 12 \\times 2 + 2$ : on écrit $2$ et on abaisse le $3$. $23 = … $ : on écrit $1$. Donc $263 = 12 \\times 21 + 11$ »."""
    p = partiels(a, dv)
    ok(len(p) == 2 and len(str(a)) == 3, f"division de {a} par {dv} : deux étapes")
    (q1, r1), (q2, r2) = divmod(p[0], dv), divmod(p[1], dv)
    return (rf"${p[0]} = {dv} \times {q1} + {r1}$ : on écrit ${q1}$ et on abaisse le ${str(a)[-1]}$. ${p[1]} = {dv} \times {q2} + {r2}$ : on écrit ${q2}$. "
            rf"Donc ${a} = {dv} \times {a // dv} + {a % dv}$")


QC, RC = divmod(NB, CA)
QJ, RJ = divmod(NB, JA)
QP, RP = divmod(NB, PA)
ok(RC and RJ and RP and RC > 1 and RJ > 1 and len({RC, RJ, RP}) == 3, "Ex2 : trois restes non nuls et différents")
for phrase, quoi in (
        (rf"On cherche combien de fois ${CA}$ dans ${NB}$ : on pose la division de ${NB}$ par ${CA}$. Puis on se demande ce que deviennent les bulbes du reste.", "Ex2 Q1 méthode"),
        (etape_division(NB, CA) + rf", avec ${RC} < {CA}$.", "Ex2 Q1 étape 1"),
        (rf"${QC}$ caissettes sont pleines, et les ${RC}$ derniers bulbes doivent aussi être transportés : il faut une caissette de plus, ${QC} + 1 = {QC + 1}$.", "Ex2 Q1 étape 2"),
        (rf"Il faut ${QC + 1}$ caissettes, dont ${QC}$ pleines.", "Ex2 Q1 résultat"),
        (rf"Répondre « ${QC}$ » caissettes, le quotient. Avec ${QC}$ caissettes, on ne range que ${CA} \times {QC} = {CA * QC}$ bulbes, et ${CA * QC} < {NB}$ : il manque une caissette.",
         "Ex2 Q1 erreur"),
        (rf"On pose la division de ${NB}$ par ${JA}$. Ici, une jardinière doit être complète : on garde le quotient et on laisse de côté les bulbes du reste.", "Ex2 Q2 méthode"),
        (etape_division(NB, JA) + ".", "Ex2 Q2 étape 1"),
        (rf"Il reste ${RJ}$ bulbes, et ${RJ} < {JA}$ : il n’y en a pas assez pour une jardinière de plus.", "Ex2 Q2 étape 2"),
        (rf"On peut remplir ${QJ}$ jardinières, et il reste ${RJ}$ bulbes.", "Ex2 Q2 résultat"),
        (rf"Ajouter une jardinière pour le reste et répondre « ${QJ + 1}$ ». Pour ${QJ + 1}$ jardinières, il faudrait ${JA} \times {QJ + 1} = {JA * (QJ + 1)}$ bulbes, et "
         rf"${JA * (QJ + 1)} > {NB}$.", "Ex2 Q2 erreur"),
        (rf"On partage ${NB}$ bulbes en ${PA}$ parts égales, les plus grandes possible : on pose la division de ${NB}$ par ${PA}$. Cette fois, la réponse est le reste.", "Ex2 Q3 méthode"),
        (etape_division(NB, PA) + ".", "Ex2 Q3 étape 1"),
        (rf"Chaque parterre reçoit ${QP}$ bulbes : ${PA} \times {QP} = {PA * QP}$ bulbes sont plantés, et ${NB} - {PA * QP} = {RP}$.", "Ex2 Q3 étape 2"),
        (rf"Chaque parterre reçoit ${QP}$ bulbes ; il reste ${RP}$ bulbes pour l’an prochain.", "Ex2 Q3 résultat"),
        (rf"Donner le quotient, « ${QP}$ », alors que la question porte sur les bulbes qui restent. On relit la question : on cherche le reste, ${RP}$, et ${RP} < {PA}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 3 : les sablés
g = lire(r"Pour le goûter de fin d’année, la classe prépare des sablés\. Voici la recette pour \$(\d+)\$ sablés :", "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
POUR = int(g[0])
REC3 = []
for mm in re.finditer(r"^- (farine|beurre|sucre) : \$(\d+)\$ g(?: ;|\.)$", CORPS, re.M):
    REC3.append((mm.group(1), int(mm.group(2))))
    COUVERT.append(mm.span())
arret_si([n for n, _ in REC3] != ["farine", "beurre", "sucre"], f"recette illisible {REC3}")
M = dict(REC3)
g = lire(r"1\. Quelles masses de farine, de beurre et de sucre faut-il pour \$(\d+)\$ sablés \?", "Ex3 Q1")
CIB = int(g[0]) if g else 0
g = lire(r"2\. Le paquet de farine contient \$" + N + r"\$ g\. Combien de sablés peut-on faire au plus avec ce paquet \?", "Ex3 Q2")
PAQ = entier(g[0]) if g else 0
lire(r"3\. Quelles masses de beurre et de sucre faut-il pour ce nombre de sablés \?", "Ex3 Q3")
ok(FIG.EX3_POUR == POUR and FIG.EX3_RECETTE == tuple(REC3) and FIG.EX3_CIBLE == CIB and FIG.EX3_PAQUET == PAQ, "schémas : données de l’exercice 3")
MO = POUR // 2
ok(POUR % 2 == 0 and CIB == 2 * POUR + MO and all(m % POUR == 0 for _, m in REC3), "Ex3 : 30 = 12 + 12 + 6 et masses divisibles par 12")
U = {n: m // POUR for n, m in REC3}
NB3, R3 = divmod(PAQ, U["farine"])
P3 = partiels(PAQ, U["farine"]) if PAQ >= 1000 else [0, 0]
ok(R3 and len(str(PAQ)) == 4 and P3[0] == P3[1] == 100 and str(PAQ)[-1] == "0", "Ex3 Q2 : division en deux étapes identiques")
r1 = P3[0] % U["farine"]
for phrase, quoi in (
        (rf"Les masses sont proportionnelles au nombre de sablés. On décompose ${CIB}$ avec des nombres de sablés dont on connaît les masses : ${POUR}$ et sa moitié, ${MO}$.",
         "Ex3 Q1 méthode"),
        (rf"${CIB} = {POUR} + {POUR} + {MO}$, et ${MO}$ sablés, c’est la moitié de ${POUR}$ sablés : il faut la moitié des masses de la recette, "
         + ", ".join(rf"${m} \div 2 = {m // 2}$" for _, m in REC3[:-1]) + rf" et ${REC3[-1][1]} \div 2 = {REC3[-1][1] // 2}$.", "Ex3 Q1 étape 1"),
        (" ".join(rf"{n.capitalize()} : ${m} + {m} + {m // 2} = {2 * m + m // 2}$." for n, m in REC3), "Ex3 Q1 étape 2"),
        (rf"Pour ${CIB}$ sablés, il faut ${2 * M['farine'] + M['farine'] // 2}$ g de farine, ${2 * M['beurre'] + M['beurre'] // 2}$ g de beurre et "
         rf"${2 * M['sucre'] + M['sucre'] // 2}$ g de sucre.", "Ex3 Q1 résultat"),
        (rf"Ajouter ${CIB - POUR}$ g de farine parce qu’il y a ${CIB - POUR}$ sablés de plus (${CIB} - {POUR} = {CIB - POUR}$) et trouver « ${M['farine'] + CIB - POUR}$ g ». "
         rf"Ce n’est pas proportionnel : ${MO}$ sablés demandent déjà ${M['farine'] // 2}$ g de farine, et pour ${CIB}$ sablés, "
         rf"${2 * M['farine'] + M['farine'] // 2} > {M['farine'] + CIB - POUR}$.", "Ex3 Q1 erreur"),
        (rf"On cherche d’abord la masse de farine pour un seul sablé, puis combien de fois cette masse tient dans ${d(PAQ)}$ g.", "Ex3 Q2 méthode"),
        (rf"${M['farine']} \div {POUR} = {U['farine']}$ : un sablé demande ${U['farine']}$ g de farine. On vérifie : ${POUR} \times {U['farine']} = {M['farine']}$.", "Ex3 Q2 étape 1"),
        (rf"On pose la division de ${d(PAQ)}$ par ${U['farine']}$. ${P3[0]} = {U['farine']} \times {P3[0] // U['farine']} + {r1}$ : on écrit ${P3[0] // U['farine']}$ et on abaisse "
         rf"le dernier $0$. On retrouve ${P3[1]} = {U['farine']} \times {P3[1] // U['farine']} + {P3[1] % U['farine']}$ : on écrit ${P3[1] // U['farine']}$. "
         rf"Donc ${d(PAQ)} = {U['farine']} \times {NB3} + {R3}$.", "Ex3 Q2 étape 2"),
        (rf"Avec le paquet, on peut faire au plus ${NB3}$ sablés ; il reste ${R3}$ g de farine.", "Ex3 Q2 résultat"),
        (rf"Répondre « ${NB3 + 1}$ » sablés en comptant un sablé de plus pour le reste. Les ${R3}$ g qui restent ne suffisent pas pour un sablé, car ${R3} < {U['farine']}$.",
         "Ex3 Q2 erreur"),
        (rf"Comme pour la farine, on calcule les masses pour un seul sablé, puis on les multiplie par le nombre de sablés, ${NB3}$.", "Ex3 Q3 méthode"),
        (rf"Beurre : ${M['beurre']} \div {POUR} = {U['beurre']}$, soit ${U['beurre']}$ g. Sucre : ${M['sucre']} \div {POUR} = {U['sucre']}$, soit ${U['sucre']}$ g.", "Ex3 Q3 étape 1"),
        (rf"Beurre : ${NB3} \times {U['beurre']} = {NB3 * U['beurre']}$. Sucre : ${NB3} \times {U['sucre']} = {NB3 * U['sucre']}$. On vérifie avec la farine : "
         rf"${NB3} \times {U['farine']} = {NB3 * U['farine']}$, et ${NB3 * U['farine']} + {R3} = {d(PAQ)}$.", "Ex3 Q3 étape 2"),
        (rf"Pour ${NB3}$ sablés, il faut ${NB3 * U['beurre']}$ g de beurre et ${NB3 * U['sucre']}$ g de sucre.", "Ex3 Q3 résultat"),
        (rf"Multiplier toute la recette par ${NB3}$ et trouver « ${d(M['beurre'] * NB3)}$ g » de beurre. La recette est faite pour ${POUR}$ sablés, pas pour un seul : il faut "
         rf"d’abord diviser par ${POUR}$, et ${d(M['beurre'] * NB3)} \div {POUR} = {NB3 * U['beurre']}$.", "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)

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
ok(stats["egalites"] >= 40 and stats["comparaisons"] >= 8, f"relations lues : {stats}")

NBT = r"[+\u2212]?\d+"
MEMBRE = rf"{NBT}(?: [+\u2212×÷] {NBT})*"
CHAINE = rf"(?<![\w,./])(?<![\w)] [+\u2212×÷] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/])(?!,\d)(?! [+\u2212×÷] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(MOINS, "-").replace("×", "*").replace("÷", "/")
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
P2 = rf"\({NUM},{NUM}\)"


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
    """(options, x, y, texte) de chaque \\node placé."""
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def couleur(o):
    return re.search(r"text=([^,]+)", o).group(1)


def chiffres(code_):
    """Chiffres posés (anchor=base, police des opérations) : (x, y, chiffre, couleur)."""
    return [(x, y, t_, couleur(o)) for o, x, y, t_ in noeuds(code_) if "anchor=base," in o and "inner sep=0pt" in o and "fontsize{13}" in o and re.fullmatch(r"\d", t_)]


def signes(code_):
    return [(x, y, t_) for o, x, y, t_ in noeuds(code_) if "anchor=base," in o and "fontsize{13}" in o and re.fullmatch(r"\$[^$\d]*\$", t_)]


def barres(code_):
    """Morceaux de barre : (fond, bord, style, x1, y1, x2, y2), de gauche à droite."""
    res = [(f_, b_, s_, float(x1), float(y1), float(x2), float(y2)) for f_, b_, s_, x1, y1, x2, y2 in
           re.findall(r"\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.8pt((?:, dashed)?)\] " + P2 + " rectangle " + P2 + ";", code_)]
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


def cellules(code_):
    """Cellules de tableau, lignes de haut en bas : [[texte de chaque cellule]] et les fonds."""
    cel = [(f_, float(x1), float(y1), float(x2), float(y2)) for f_, x1, y1, x2, y2 in
           re.findall(r"\\filldraw\[fill=([^,\]]+), draw=otMuted!70, line width=0\.6pt\] " + P2 + " rectangle " + P2 + ";", code_)]
    lignes = {}
    for f_, x1, y1, x2, y2 in cel:
        tx_ = [t_ for o, x, y, t_ in noeuds(code_) if x1 < x < x2 and y1 < y < y2]
        lignes.setdefault(round(y1, 3), []).append((x1, tx_[0] if len(tx_) == 1 else None, f_, (x1 + x2) / 2))
    return [sorted(lignes[y]) for y in sorted(lignes, reverse=True)]


def fleches_courbes(code_):
    """Flèches en arc : (couleur, x départ, x arrivée, texte)."""
    res = []
    for c_, xa, ya, _, _, _, _, xb, yb in re.findall(r"\\draw\[([^,\]]+), line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2
                                                 + r" \.\. " + P2 + ";", code_):
        lab = [t_ for o, x, y, t_ in noeuds(code_) if proche(x, (float(xa) + float(xb)) / 2) and float(y) > float(ya)]
        res.append((c_, float(xa), float(xb), lab[0] if len(lab) == 1 else None))
    return res


def bulbes(code_):
    return [(float(x), float(y)) for x, y in re.findall(r"\\filldraw\[fill=otRed!45, draw=otRed!70!black, line width=0\.5pt\] " + P2 + r" circle \(0\.1\);", code_)]


def lire_division(code_, quoi):
    """Division posée relue : (dividende, diviseur, quotient, lignes [(nombre, rang, couleur)])."""
    pot = [float(x) for x, y1, x2, y2 in re.findall(r"\\draw\[otInk, line width=1pt\] " + P2 + " -- " + P2 + ";", code_) if x == x2]
    ok(len(pot) == 1, f"{quoi} : potence")
    if len(pot) != 1:
        return None
    xp = pot[0]
    rangs = {}
    for x, y, c, coul in chiffres(code_):
        rangs.setdefault((x > xp, round(y, 3)), []).append((x, c, coul))
    lignes = []
    for (droite, y), r in sorted(rangs.items(), key=lambda z: (z[0][0], -z[0][1])):
        r.sort()
        ok(all(proche(r[k + 1][0] - r[k][0], FIG.W) for k in range(len(r) - 1)), f"{quoi} : chiffres régulièrement espacés (ligne y = {y})")
        cs = {c_ for _, _, c_ in r}
        lignes.append((droite, y, int("".join(c for _, c, _ in r)), r[-1][0], cs.pop() if len(cs) == 1 else "mêlées"))
    gauche = [li for li in lignes if not li[0]]
    dte = [li for li in lignes if li[0]]
    if not gauche or len(dte) != 2:
        ok(False, f"{quoi} : dividende, diviseur et quotient")
        return None
    xu = gauche[0][3]
    ok(proche(dte[0][1], gauche[0][1]) and dte[1][1] < dte[0][1], f"{quoi} : diviseur à côté du dividende, quotient dessous")
    lues = [(n, round((xu - xr) / FIG.W), c_) for _, _, n, xr, c_ in gauche[1:]]
    ok(all(abs((xu - xr) / FIG.W - round((xu - xr) / FIG.W)) < 0.01 for _, _, _, xr, _ in gauche[1:]), f"{quoi} : chiffres dans les colonnes du dividende")
    return gauche[0][2], dte[0][2], dte[1][2], lues


def verifie_division(code_, a, dv, quoi):
    lu = lire_division(code_, quoi)
    if lu is None:
        return
    A_, D_, Q_, lignes = lu
    ok((A_, D_, Q_) == (a, dv, a // dv), f"{quoi} : {A_} divisé par {D_}, quotient {Q_}")
    attendu = division_posee(a, dv)
    ok([(n, r) for n, r, _ in lignes] == attendu, f"{quoi} : lignes {[(n, r) for n, r, _ in lignes]} au lieu de {attendu}")
    couls = [c_ for _, _, c_ in lignes]
    ok(couls == ["otMuted" if i % 2 == 0 else "otInk" for i in range(len(attendu) - 1)] + [FIG.ORANGE], f"{quoi} : produits en gris, reste en orange")
    ok([t_ for *_, t_ in signes(code_)] == ["$-$"] * ((len(attendu) - 1 + 1) // 2), f"{quoi} : un signe − par soustraction")


# --- Exercice 1, énoncé
code = fig[N_[0]]
t0 = textes(code)
ok([x for x in t0 if x.startswith("au ")] == [f"au sucre : {PS} €", f"au chocolat : {PC} €"], "énoncé Ex1 : prix sur l’ardoise")
ok(f"sucre : {NS}" in t0 and f"chocolat : {NC}" in t0 and f"ingrédients : {ING} €" in t0 and f"crêpière : {LOC} €" in t0, "énoncé Ex1 : ventes et dépenses")
for rep in (VS, VC, REC, DEP, BEN, MAQ, REC + MAQ):
    ok(not any(re.search(rf"(?<!\d){rep}(?!\d)", x) for x in t0), f"énoncé Ex1 : le schéma donne la réponse {rep}")
# --- Ex1 : échelle commune des schémas en barres
ECH = []


def echelle(seg, v, quoi):
    ECH.append(((seg[5] - seg[3]) / v, quoi))


code = fig[N_[1]]
b2 = barres(code)
ok(len(b2) == 2 and proche(b2[0][5], b2[1][3]) and proche(b2[0][4], b2[1][4]), "Ex1 Q1 : deux morceaux bout à bout")
if len(b2) == 2:
    echelle(b2[0], VS, "Ex1 Q1 sucre")
    echelle(b2[1], VC, "Ex1 Q1 chocolat")
    ok([b_[0] for b_ in b2] == ["otNavy!22", "otOrange!30"], "Ex1 Q1 : couleurs des deux morceaux")
    dans = [[t_ for o, x, y, t_ in noeuds(code) if b_[3] < x < b_[5] and b_[4] < y < b_[6]] for b_ in b2]
    ok(dans == [[f"{VS} €"], [f"{VC} €"]], f"Ex1 Q1 : somme écrite dans chaque morceau {dans}")
    acc = accolades(code)
    haut_ = sorted((a_ for a_ in acc if not a_[4]), key=lambda z: z[1])
    bas_ = [a_ for a_ in acc if a_[4]]
    ok(len(haut_) == 2 and all(proche(a_[1], b_[3]) and proche(a_[2], b_[5]) for a_, b_ in zip(haut_, b2)), "Ex1 Q1 : une accolade sur chaque morceau")
    ok([a_[5] for a_ in haut_] == [FIG.deux_lignes("au sucre", rf"${NS} \times {PS} = {VS}$"), FIG.deux_lignes("au chocolat", rf"${NC} \times {PC} = {VC}$")],
       "Ex1 Q1 : calcul de chaque morceau")
    ok(len(bas_) == 1 and proche(bas_[0][1], b2[0][3]) and proche(bas_[0][2], b2[1][5]) and bas_[0][5] == rf"recette : ${VS} + {VC} = {REC}$", "Ex1 Q1 : accolade du total")
code = fig[N_[2]]
b3 = barres(code)
ok(len(b3) == 3 and all(proche(b3[k][5], b3[k + 1][3]) for k in range(2)), "Ex1 Q2 : trois morceaux bout à bout")
if len(b3) == 3:
    for b_, v, q_ in zip(b3, (ING, LOC, BEN), ("ingrédients", "crêpière", "bénéfice")):
        echelle(b_, v, f"Ex1 Q2 {q_}")
    ok([b_[0] for b_ in b3] == ["otRed!35", "otRed!18", "otGreenDark!22"], "Ex1 Q2 : dépenses en rouge, bénéfice en vert")
    acc = accolades(code)
    attendu = [(False, b3[0][3], b3[2][5], f"recette : {REC} €"), (True, b3[0][3], b3[1][5], FIG.deux_lignes("dépenses", rf"${ING} + {LOC} = {DEP}$")),
               (True, b3[2][3], b3[2][5], FIG.deux_lignes("bénéfice", rf"${REC} - {DEP} = {BEN}$"))]
    ok(len(acc) == 3 and all(any(a_[4] == m and proche(a_[1], x1) and proche(a_[2], x2) and a_[5] == lab for a_ in acc) for m, x1, x2, lab in attendu), "Ex1 Q2 : accolades")
    ok([t_ for o, x, y, t_ in noeuds(code) if b3[2][3] < x < b3[2][5] and b3[2][4] < y < b3[2][6]] == [f"{BEN} €"], "Ex1 Q2 : bénéfice écrit dans sa barre")
code = fig[N_[3]]
b4 = barres(code)
ok(len(b4) == 3, "Ex1 Q3 : deux barres et l’écart")
if len(b4) == 3:
    cre, maq, ecart = b4
    ok(cre[0] == "otOrange!30" and maq[0] == "otNavy!22" and ecart[2] == ", dashed" and proche(cre[3], maq[3]) and proche(maq[5], ecart[3]) and proche(cre[5], ecart[5])
       and proche(maq[4], ecart[4]) and cre[4] > maq[4], "Ex1 Q3 : barres alignées à gauche, l’écart en pointillés au bout de la plus courte")
    echelle(cre, REC, "Ex1 Q3 crêpes")
    echelle(maq, MAQ, "Ex1 Q3 maquillage")
    echelle(ecart, ECART, "Ex1 Q3 écart")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], ecart[3]) and proche(acc[0][2], ecart[5]) and acc[0][5] == f"{ECART} € de moins", "Ex1 Q3 : accolade de l’écart")
    ok([t_ for o, x, y, t_ in noeuds(code) if maq[3] < x < maq[5] and maq[4] < y < maq[6]] == [rf"${REC} - {ECART} = {MAQ}$"], "Ex1 Q3 : calcul dans la barre du maquillage")
    ok([t_ for o, x, y, t_ in noeuds(code) if cre[3] < x < cre[5] and cre[4] < y < cre[6]] == [f"{REC} €"], "Ex1 Q3 : recette dans la barre des crêpes")
ok(len(ECH) == 8 and all(abs(e_ / ECH[0][0] - 1) < 0.002 for e_, _ in ECH), f"exercice 1 : même échelle dans les trois schémas en barres {ECH}")
# --- Exercice 2, énoncé : groupes comptés
code = fig[N_[4]]
t4 = textes(code)
cadres = [(float(x1), float(y1), float(x2), float(y2)) for x1, y1, x2, y2 in re.findall(r"\\filldraw\[fill=otOrange!12, draw=otOrange!60!black, line width=0\.9pt\] " + P2 + " rectangle " + P2 + ";", code)]
ok(len(cadres) == 1, "énoncé Ex2 : une caissette")
bl = bulbes(code)
if cadres:
    x1, y1, x2, y2 = cadres[0]
    dans = [b_ for b_ in bl if x1 < b_[0] < x2 and y1 < b_[1] < y2]
    ok(len(dans) == CA, f"énoncé Ex2 : {len(dans)} bulbes dans la caissette au lieu de {CA}")
    jard = [b_ for b_ in bl if b_ not in dans]
    ok(len(jard) == JA and len({round(y, 3) for _, y in jard}) == 1, f"énoncé Ex2 : {len(jard)} bulbes sur la jardinière au lieu de {JA}")
ell = re.findall(r"\\filldraw\[fill=otGreenDark!25, draw=otGreenDark, line width=0\.7pt\] " + P2 + r" ellipse", code)
ok(len(ell) == PA, f"énoncé Ex2 : {len(ell)} parterres au lieu de {PA}")
ok(FIG.deux_lignes("caisse de", f"{NB} bulbes") in t4 and f"caissette de {CA} bulbes" in t4 and f"jardinière de {JA} bulbes" in t4 and f"{PA} parterres" in t4, "énoncé Ex2 : légendes")
for rep in (QC, QC + 1, RC, QJ, RJ, QP, RP):
    ok(not any(re.search(rf"(?<!\d){rep}(?!\d)", x) for x in t4 if x not in (f"caissette de {CA} bulbes", f"jardinière de {JA} bulbes", f"{PA} parterres")),
       f"énoncé Ex2 : le schéma donne la réponse {rep}")
# --- Ex2 : divisions posées et barres de groupes
ECH2 = []
for k, (dv, qt, r, quoi) in enumerate(((CA, QC, RC, "Ex2 Q1"), (JA, QJ, RJ, "Ex2 Q2"), (PA, QP, RP, "Ex2 Q3"))):
    code = fig[N_[5 + k]]
    verifie_division(code, NB, dv, quoi)
    b_ = barres(code)
    pleins = [x for x in b_ if x[2] == "" and x[0] != "otOrange!45"]
    taille = qt if k == 2 else dv
    nb_ = dv if k == 2 else qt
    ok(len(pleins) == nb_ and all(proche(pleins[i][5], pleins[i + 1][3]) for i in range(len(pleins) - 1)), f"{quoi} : {len(pleins)} morceaux bout à bout au lieu de {nb_}")
    for x in pleins:
        ECH2.append(((x[5] - x[3]) / taille, quoi))
    acc = accolades(code)
    ok(len(acc) == 1 and pleins and proche(acc[0][1], pleins[0][3]) and proche(acc[0][2], pleins[-1][5]), f"{quoi} : accolade sous les morceaux")
    lab = acc[0][5] if acc else None
    if k < 2:
        reste_ = [x for x in b_ if x[0] == "otOrange!45"]
        ok(len(reste_) == 1 and pleins and proche(reste_[0][3], pleins[-1][5]), f"{quoi} : le reste au bout de la barre")
        if reste_:
            ECH2.append(((reste_[0][5] - reste_[0][3]) / r, f"{quoi} reste"))
    if k == 0:
        tir = [x for x in b_ if x[2] == ", dashed"]
        ok(len(tir) == 1 and pleins and proche(tir[0][3], pleins[-1][5]) and abs((tir[0][5] - tir[0][3]) / dv - ECH2[0][0]) < 1e-3, "Ex2 Q1 : la caissette de plus, en pointillés")
        ok(lab == f"{qt} caissettes pleines de {dv} bulbes", f"Ex2 Q1 : accolade « {lab} »")
    elif k == 1:
        ok(lab == f"{qt} jardinières complètes de {dv} bulbes", f"Ex2 Q2 : accolade « {lab} »")
    else:
        ok(lab == rf"{dv} parterres de {qt} bulbes : ${dv} \times {qt} = {dv * qt}$", f"Ex2 Q3 : accolade « {lab} »")
        ok(all([t_ for o, x, y, t_ in noeuds(code) if p_[3] < x < p_[5] and p_[4] < y < p_[6]] == [str(qt)] for p_ in pleins), "Ex2 Q3 : nombre de bulbes écrit dans chaque parterre")
        bl = bulbes(code)
        ok(len(bl) == r and pleins and all(x > pleins[-1][5] for x, _ in bl), f"Ex2 Q3 : {len(bl)} bulbes restants dessinés au lieu de {r}")
ok(ECH2 and all(abs(e_ / ECH2[0][0] - 1) < 0.002 for e_, _ in ECH2), f"exercice 2 : même échelle dans les trois barres {ECH2[:3]}")
# --- Exercice 3, énoncé
code = fig[N_[8]]
t8 = textes(code)
ok(f"Recette pour {POUR} sablés" in t8 and all(f"{n} : {m} g" in t8 for n, m in REC3) and f"{tt(PAQ)} g" in t8, "énoncé Ex3 : recette et paquet")
for rep in [2 * m + m // 2 for _, m in REC3] + [NB3, R3] + [NB3 * u for u in U.values()]:
    ok(not any(re.search(rf"(?<!\d){rep}(?!\d)", x) for x in t8), f"énoncé Ex3 : le schéma donne la réponse {rep}")
# --- Ex3 Q1 : tableau
code = fig[N_[9]]
tab = cellules(code)
lu = [[t_ for _, t_, _, _ in li] for li in tab]
att = [["sablés", str(POUR), str(MO), rf"${POUR} + {POUR} + {MO} = {CIB}$"]] + [[f"{n} (g)", str(m), str(m // 2), rf"${m} + {m} + {m // 2} = {2 * m + m // 2}$"] for n, m in REC3]
ok(lu == att, f"Ex3 Q1 : tableau {lu}")
fc = fleches_courbes(code)
ok(len(fc) == 1 and tab and proche(fc[0][1], tab[0][1][3]) and proche(fc[0][2], tab[0][2][3]) and fc[0][3] == r"$\div 2$", "Ex3 Q1 : flèche « ÷ 2 » de 12 à 6 sablés")
# --- Ex3 Q2 : division et barre du paquet
code = fig[N_[10]]
verifie_division(code, PAQ, U["farine"], "Ex3 Q2")
b_ = barres(code)
ok(len(b_) == 2 and proche(b_[0][5], b_[1][3]) and b_[1][0] == "otOrange!60", "Ex3 Q2 : la barre et le reste au bout")
if len(b_) == 2:
    e1_, e2_ = (b_[0][5] - b_[0][3]) / (NB3 * U["farine"]), (b_[1][5] - b_[1][3]) / R3
    ok(abs(e2_ / e1_ - 1) < 0.02, f"Ex3 Q2 : reste à l’échelle ({e1_}, {e2_})")
    sep = sorted(float(x) for x, y1, x2, y2 in re.findall(r"\\draw\[otNavy!70, line width=0\.35pt\] " + P2 + " -- " + P2 + ";", code) if x == x2)
    ok(len(sep) == NB3 - 1 and all(proche(sep[k] - (sep[k - 1] if k else b_[0][3]), U["farine"] * e1_, 0.002) for k in range(len(sep))),
       f"Ex3 Q2 : {len(sep) + 1} parts de {U['farine']} g au lieu de {NB3}")
    acc = accolades(code)
    ok(len(acc) == 1 and proche(acc[0][1], b_[0][3]) and proche(acc[0][2], b_[0][5]) and acc[0][5] == rf"{NB3} sablés : ${U['farine']} \times {NB3} = {NB3 * U['farine']}$ g",
       "Ex3 Q2 : accolade des sablés")
# --- Ex3 Q3 : tableau 12 → 1 → 66
code = fig[N_[11]]
tab = cellules(code)
lu = [[t_ for _, t_, _, _ in li] for li in tab]
att = [["sablés", str(POUR), "1", str(NB3)]] + [[f"{n} (g)", str(m), str(m // POUR), str(NB3 * (m // POUR))] for n, m in REC3 if n != "farine"]
ok(lu == att, f"Ex3 Q3 : tableau {lu}")
fc = sorted(fleches_courbes(code), key=lambda z: z[1])
ok(len(fc) == 2 and tab and abs(fc[0][1] - tab[0][1][3]) < 0.1 and abs(fc[0][2] - tab[0][2][3]) < 0.1 and abs(fc[1][1] - tab[0][2][3]) < 0.1 and abs(fc[1][2] - tab[0][3][3]) < 0.1
   and [f_[3] for f_ in fc] == [rf"$\div {POUR}$", rf"$\times {NB3}$"], "Ex3 Q3 : flèches « ÷ 12 » puis « × 66 »")

LEGENDES = {
    N_[0]: ["Crêpes", "Ventes", "Dépenses", "Kermesse"],
    N_[1]: [rf"recette : ${VS} + {VC} = {REC}$"],
    N_[2]: [f"recette : {REC} €"],
    N_[3]: ["stand de crêpes", "stand de maquillage", rf"ensemble : ${REC} + {MAQ} = {REC + MAQ}$"],
    N_[4]: [],
    N_[5]: [rf"${p} = {CA} \times {p // CA} + {p % CA}$" for p in partiels(NB, CA)] + [rf"${NB} = {CA} \times {QC} + {RC}$", rf"{RC} bulbes : ${QC} + 1 = {QC + 1}$ caissettes"],
    N_[6]: [rf"${p} = {JA} \times {p // JA} + {p % JA}$" for p in partiels(NB, JA)] + [rf"${NB} = {JA} \times {QJ} + {RJ}$", rf"reste : {RJ} bulbes, ${RJ} < {JA}$"],
    N_[7]: [rf"${p} = {PA} \times {p // PA} + {p % PA}$" for p in partiels(NB, PA)] + [rf"${NB} = {PA} \times {QP} + {RP}$", f"{RP} bulbes pour l’an prochain"],
    N_[8]: ["farine"],
    N_[9]: [f"{MO} sablés : la moitié de la recette"],
    N_[10]: [rf"${p} = {U['farine']} \times {p // U['farine']} + {p % U['farine']}$" for p in P3] + [rf"${d(PAQ)} = {U['farine']} \times {NB3} + {R3}$",
             f"1 sablé : {U['farine']} g", rf"reste : {R3} g, ${R3} < {U['farine']}$"],
    N_[11]: [rf"{n} : ${m} \div {POUR} = {m // POUR}$ et ${NB3} \times {m // POUR} = {NB3 * (m // POUR)}$" for n, m in REC3 if n != "farine"],
    N_[12]: ["Problèmes", "Exercices corrigés · CM2", "Problèmes à étapes", "Diviser et interpréter le reste", "Synthèse : les sablés du goûter"],
}
for nom, attendus in LEGENDES.items():
    ecrits = textes(fig[nom])
    for a_ in attendus:
        ok(a_ in ecrits, f"figure {nom} : texte attendu « {a_} »")
fig_rel = 0
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 30, f"relations des schémas lues : {fig_rel}")
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Stand de crêpes de la kermesse : crêpe au sucre {PS} €, {NS} vendues ; crêpe au chocolat {PC} €, {NC} vendues ; dépenses : ingrédients {ING} € et location de la "
    f"crêpière {LOC} €",
    f"Schéma en barres de la recette, à l’échelle : {NS} × {PS} = {VS} et {NC} × {PC} = {VC} ; {VS} + {VC} = {REC}",
    f"Schéma en barres : la recette de {REC} € partagée entre les dépenses, {ING} + {LOC} = {DEP}, et le bénéfice, {REC} {MOINS} {DEP} = {BEN}",
    f"Deux barres à l’échelle : crêpes {REC} €, maquillage {ECART} € de moins, {REC} {MOINS} {ECART} = {MAQ} ; ensemble {REC} + {MAQ} = {REC + MAQ}",
    f"Club de jardinage : une caisse de {NB} bulbes de tulipes, une caissette de {CA} bulbes, une jardinière de {JA} bulbes et {PA} parterres",
    f"Division posée de {NB} par {CA} : quotient {QC}, reste {RC} ; {QC} caissettes pleines et une caissette de plus pour les {RC} derniers bulbes, {QC} + 1 = {QC + 1}",
    f"Division posée de {NB} par {JA} : quotient {QJ}, reste {RJ} ; {QJ} jardinières complètes et {RJ} bulbes de côté, {RJ} < {JA}",
    f"Division posée de {NB} par {PA} : quotient {QP}, reste {RP} ; {PA} parterres de {QP} bulbes et {RP} bulbes pour l’an prochain, {PA} × {QP} = {PA * QP}",
    f"Fiche recette pour {POUR} sablés : " + ", ".join(f"{n} {m} g" for n, m in REC3) + f", et un paquet de farine de {tt(PAQ)} g",
    f"Tableau de proportionnalité : {POUR}, {POUR} et {MO} sablés font {CIB} sablés ; " + ", ".join(f"{n} {m} + {m} + {m // 2} = {2 * m + m // 2}" for n, m in REC3),
    f"Schéma en barres du paquet de {tt(PAQ)} g : {NB3} parts de {U['farine']} g, {U['farine']} × {NB3} = {NB3 * U['farine']}, et {R3} g de reste, {R3} < {U['farine']}",
    f"Tableau de proportionnalité de {POUR} sablés à 1 sablé puis à {NB3} sablés : "
    + " ; ".join(f"{n} {m}, {m // POUR} et {NB3 * (m // POUR)} g" for n, m in REC3 if n != "farine"),
    "Aperçu : exercices corrigés de problèmes en CM2, problème à étapes, division et reste, proportionnalité sur une recette",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 12, f"calculs des textes alternatifs lus : {texte_stats}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm2" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm2/additionner-soustraire-et-multiplier-des-entiers", "cm2/diviser-et-interpreter-le-quotient", "cm2/raisonner-en-situation-de-proportionnalite"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM2)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("123"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower() and "produit en croix" not in CORPS, "« brevet » interdit avant la 3e ; pas de produit en croix en CM2")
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
        ok(SLUG in retour.get("liees", []), f"lien retour absent : {chemin}")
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
    ok(not re.search(r"\d{4}", f_), f"nombre de 4 chiffres sans espace fine : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.findall(r"\$[A-Za-z]\$", CORPS), "pas de lettre seule en formule")

# FAQ : exemples justes, fixés, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"On cherche d’abord ce que l’on demande, puis les petites questions qui y mènent\. Pour (\d+) ballons à (\d+) € et (\d+) raquettes à (\d+) € : \1 × \2 = (\d+), "
    r"\3 × \4 = (\d+), puis \5 \+ \6 = (\d+), soit \7 € en tout\.",
    r"C’est une comparaison : la plus petite quantité s’obtient par une soustraction\. Si Inès a (\d+) billes et que Tom en a (\d+) de moins qu’elle, Tom a \1 − \2 = (\d+) billes\.",
    r"Quand le reste doit lui aussi trouver sa place\. Pour asseoir (\d+) invités à des tables de (\d+) places : \1 = \2 × (\d+) \+ (\d+), donc \3 tables ne suffisent pas et "
    r"il faut (\d+) tables\.",
    r"Tout dépend de la question : on le laisse de côté, on ajoute 1 au quotient ou on donne le reste lui-même\. Avec (\d+) cartes partagées entre (\d+) joueurs, "
    r"\1 = \2 × (\d+) \+ (\d+) : chacun reçoit \3 cartes et il en reste \4\.",
    r"Deux quantités sont proportionnelles quand on passe de l’une à l’autre en multipliant toujours par le même nombre\. Si une gomme coûte (\d+) €, (\d+) gommes coûtent "
    r"\2 × \1 = (\d+) € et (\d+) gommes coûtent \4 × \1 = (\d+) €\.",
    r"On ajoute ou on multiplie des cas connus, ou on passe par une seule unité\. Si (\d+) crayons coûtent (\d+) €, (\d+) crayons coûtent (\d+) × \2 = (\d+) € et (\d+) crayons "
    r"coûtent \5 \+ \2 = (\d+) €\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    g_ = [int(x) for x in lu[2].groups()]
    ok(g_[0] % g_[1] and g_[4] == g_[0] // g_[1] + 1, "FAQ 3 : il faut une table de plus")
    g_ = [int(x) for x in lu[3].groups()]
    ok(g_[3] < g_[1], "FAQ 4 : reste plus petit que le diviseur")
    g_ = [int(x) for x in lu[5].groups()]
    ok(g_[2] == g_[3] * g_[0] and g_[5] == g_[2] + g_[0], "FAQ 6 : cas connus (15 = 3 × 5, 20 = 15 + 5)")
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["3", "9", "5", "6", "27", "30", "57"], ["43", "19", "24"], ["50", "6", "8", "2", "9"], ["38", "5", "7", "3"], ["2", "4", "8", "7", "14"],
                    ["5", "4", "15", "3", "12", "20", "16"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    for deja in ("57", "43 - 19", "50 = 6", "38 = 5", "7 \\times 2", "20 crayons"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM2 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm2"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("297_additionner-soustraire-et-multiplier-des-entiers", "298_diviser-et-interpreter-le-quotient", "300_raisonner-en-situation-de-proportionnalite"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM2 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["kermesse", "crêpe", "maquillage", "jardinage", "bulbe", "tulipe", "caissette", "parterre", "sablé", "goûter", str(NB), str(REC), str(REC + MAQ), d(M["beurre"] * NB3)]
for chemin, autre in autres:
    for propre in PROPRES:
        motif = (r"(?<!\d)" + re.escape(propre) + r"(?!\d)") if propre[0].isdigit() else re.escape(propre)
        ok(not re.search(motif, autre, re.I), f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
ecrit(r"Dans une division, le reste est toujours plus petit que le diviseur : $53 = 6 \times 8 + 5$, avec $5 < 6$. Selon la question, la réponse est le quotient, le quotient plus un, "
      r"ou le reste.", "rappel : division")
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
