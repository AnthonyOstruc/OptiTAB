# -*- coding: utf-8 -*-
"""Vérification de la page « Problèmes de maths corrigés : CM1 ».

    python -X utf8 -B contenu/exercices-corriges/problemes-cm1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons) est recalculée en nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont relus dans le TikZ : schémas en barres à l'échelle (chaque
   morceau a la longueur de sa quantité, la même échelle dans les quatre
   schémas de l'exercice 1, accolades au bon endroit), pots, lots, cagettes et
   jours comptés un à un, tableau de proportionnalité, droite graduée et sauts,
   table et robot à la même échelle (énoncé et corrigé), « vu de plus près »
   qui montre exactement la portion encadrée ; les schémas des énoncés ne
   donnent pas les réponses.
4. Référencement et forme de la page (CM1 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   diviseurs à un chiffre, nombres jusqu'à 999 999).

PCM1_TEXTE et PCM1_FIGURES (variables d'environnement) : autre formulaire.md,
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
SOURCE = Path(os.environ.get("PCM1_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = "exercices-corriges/problemes-cm1"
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


sys.path.insert(0, os.environ.get("PCM1_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"
NBSP = "\u00a0"


def d(n):
    """Entier en LaTeX : 1\\,270 (espace fine dès 4 chiffres)."""
    s = str(n)
    return re.sub(r"(?<=\d)(?=(?:\d{3})+$)", r"\\,", s) if len(s) >= 4 else s


def tt(n):
    """Entier dans un texte alternatif : 1 270 avec une espace insécable."""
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

# ======================================================================= Exercice 1 : les bouchons de l’association
g = lire(r"Pour une association, trois classes de l’école rassemblent des bouchons en plastique\. Les CE1 en ont rassemblé \$" + N + r"\$\. Les CM1 en ont rassemblé "
         r"\$(\d+)\$ fois plus que les CE1, et les CM2 \$" + N + r"\$ de plus que les CE1\.", "Ex1 énoncé")
arret_si(g is None, "énoncé de l’exercice 1 illisible")
CE1, FOIS, PLUS = entier(g[0]), int(g[1]), entier(g[2])
lire(r"1\. Combien de bouchons les CM1 ont-ils rassemblés \?", "Ex1 Q1")
lire(r"2\. Combien de bouchons les CM2 ont-ils rassemblés \? Quelle classe en a rassemblé le plus \?", "Ex1 Q2")
g = lire(r"3\. L’association remplit un grand sac avec \$" + N + r"\$ bouchons\. Combien de bouchons manque-t-il aux trois classes pour remplir le sac \?", "Ex1 Q3")
arret_si(g is None, "question 3 de l’exercice 1 illisible")
SAC = entier(g[0])
ok((FIG.EX1_CE1, FIG.EX1_FOIS, FIG.EX1_DE_PLUS, FIG.EX1_SAC) == (CE1, FOIS, PLUS, SAC), "schémas : données de l’exercice 1")
CM1 = FOIS * CE1
CM2 = CE1 + PLUS
TOT = CE1 + CM1 + CM2
MANQ = SAC - TOT
H, R = CE1 // 100 * 100, CE1 % 100
ok(CM1 > CM2 > CE1 and PLUS > CE1 and 0 < MANQ < CE1 and CM1 // 1000 == CM2 // 1000 and CM1 // 100 % 10 > CM2 // 100 % 10 and 0 < R < 100 and FOIS < 10,
   "Ex1 : données cohérentes (CM1 > CM2, mêmes milliers, centaines différentes, le sac n’est pas plein)")
for phrase, quoi in (
        (rf"« ${FOIS}$ fois plus » veut dire que la quantité des CE1 est répétée ${FOIS}$ fois : on multiplie par ${FOIS}$.", "Ex1 Q1 méthode"),
        (rf"La barre des CM1 est faite de ${FOIS}$ barres comme celle des CE1 : ${' + '.join([str(CE1)] * FOIS)} = {FOIS} \times {CE1}$.", "Ex1 Q1 étape 1"),
        (rf"${FOIS} \times {CE1} = {FOIS} \times {H} + {FOIS} \times {R}$, c’est-à-dire ${d(FOIS * H)} + {d(FOIS * R)} = {d(CM1)}$.", "Ex1 Q1 étape 2"),
        (rf"Les CM1 ont rassemblé ${d(CM1)}$ bouchons.", "Ex1 Q1 résultat"),
        (rf"Ajouter ${FOIS}$ au lieu de multiplier et répondre « ${CE1 + FOIS}$ ». « ${FOIS}$ fois plus » n’est pas « ${FOIS}$ de plus » : ${CE1} + {FOIS} = {CE1 + FOIS}$, "
         rf"alors que ${FOIS} \times {CE1} = {d(CM1)}$.", "Ex1 Q1 erreur"),
        (rf"« ${d(PLUS)}$ de plus que les CE1 » veut dire qu’on ajoute ${d(PLUS)}$ aux bouchons des CE1. Pour comparer deux nombres, on regarde d’abord les milliers, puis les "
         r"centaines.", "Ex1 Q2 méthode"),
        (rf"${CE1} + {d(PLUS)} = {d(CM2)}$.", "Ex1 Q2 étape 1"),
        (rf"${d(CM1)}$ et ${d(CM2)}$ ont ${CM1 // 1000}$ milliers ; on compare les centaines : ${CM1 // 100 % 10} > {CM2 // 100 % 10}$, donc ${d(CM1)} > {d(CM2)}$.",
         "Ex1 Q2 étape 2"),
        (rf"Les CM2 ont rassemblé ${d(CM2)}$ bouchons. Ce sont les CM1 qui en ont rassemblé le plus : ${d(CM1)} > {d(CM2)}$.", "Ex1 Q2 résultat"),
        (rf"Calculer ${d(PLUS)} - {CE1}$ et répondre « ${d(PLUS - CE1)}$ ». Les CM2 en ont « de plus » que les CE1 : ils en ont davantage, donc ${CE1} + {d(PLUS)} = {d(CM2)}$, "
         rf"et ${d(CM2)} > {CE1}$.", "Ex1 Q2 erreur"),
        (rf"On calcule d’abord le total des trois classes, puis ce qui manque pour arriver à ${d(SAC)}$ : c’est une soustraction.", "Ex1 Q3 méthode"),
        (rf"${CE1} + {d(CM1)} + {d(CM2)} = {d(TOT)}$.", "Ex1 Q3 étape 1"),
        (rf"${d(SAC)} - {d(TOT)} = {d(MANQ)}$ ; on vérifie : ${d(TOT)} + {d(MANQ)} = {d(SAC)}$.", "Ex1 Q3 étape 2"),
        (rf"Il manque ${d(MANQ)}$ bouchons pour remplir le sac.", "Ex1 Q3 résultat"),
        (rf"Oublier les CE1, dont le nombre est dans l’énoncé, et répondre « ${d(SAC - CM1 - CM2)}$ ». Les trois classes comptent : ${CE1} + {d(CM1)} + {d(CM2)} = {d(TOT)}$, "
         rf"et ${d(SAC)} - {d(TOT)} = {d(MANQ)}$.", "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : le miel de l’apicultrice
g = lire(r"L’apicultrice du village a rempli \$(\d+)\$ pots de miel\. Elle les vend par lots de \$(\d+)\$ pots, à \$(\d+)\$ € le lot, et les transporte au marché dans des "
         r"cagettes de \$(\d+)\$ pots\.", "Ex2 énoncé")
arret_si(g is None, "énoncé de l’exercice 2 illisible")
POTS, LOT, PRIX, CAG = (int(x) for x in g)
lire(r"1\. Combien de lots complets peut-elle faire \? Combien de pots restent hors des lots \?", "Ex2 Q1")
lire(r"2\. Combien de cagettes lui faut-il pour transporter tous ses pots \?", "Ex2 Q2")
g = lire(r"3\. Au marché, elle vend tous ses lots en \$(\d+)\$ jours, le même nombre de lots chaque jour\. Combien de lots vend-elle chaque jour \? Quelle somme gagne-t-elle "
         r"chaque jour \?", "Ex2 Q3")
arret_si(g is None, "question 3 de l’exercice 2 illisible")
JOURS = int(g[0])
ok((FIG.EX2_POTS, FIG.EX2_LOT, FIG.EX2_PRIX, FIG.EX2_CAGETTE, FIG.EX2_JOURS) == (POTS, LOT, PRIX, CAG, JOURS), "schémas : données de l’exercice 2")
QL, RL = divmod(POTS, LOT)
QC, RC = divmod(POTS, CAG)
PJ = QL // JOURS
ok(RL and RC and RL != RC and QL % JOURS == 0 and LOT < 10 and CAG < 10 and JOURS < 10, "Ex2 : restes non nuls et différents, lots partagés sans reste, diviseurs à un chiffre")
for phrase, quoi in (
        (rf"On cherche combien de fois ${LOT}$ tient dans ${POTS}$ : c’est une division. Le quotient donne le nombre de lots complets, le reste le nombre de pots qui restent.",
         "Ex2 Q1 méthode"),
        (rf"${LOT} \times {QL} = {LOT * QL}$ et ${LOT} \times {QL + 1} = {LOT * (QL + 1)}$ : ${LOT * QL} < {POTS} < {LOT * (QL + 1)}$, donc le quotient est ${QL}$.", "Ex2 Q1 étape 1"),
        (rf"${POTS} - {LOT * QL} = {RL}$ : ${POTS} = {LOT} \times {QL} + {RL}$, avec ${RL} < {LOT}$.", "Ex2 Q1 étape 2"),
        (rf"Elle peut faire ${QL}$ lots complets, et ${RL}$ pots restent hors des lots.", "Ex2 Q1 résultat"),
        (rf"Répondre « ${QL + 1}$ » lots. Un lot doit avoir ${LOT}$ pots : ${LOT} \times {QL + 1} = {LOT * (QL + 1)}$, et ${LOT * (QL + 1)} > {POTS}$. Il manquerait "
         rf"${LOT * (QL + 1) - POTS}$ pots pour le dernier lot.", "Ex2 Q1 erreur"),
        (rf"Tous les pots doivent partir, même ceux qui ne remplissent pas une cagette : on divise par ${CAG}$, puis on ajoute une cagette pour le reste.", "Ex2 Q2 méthode"),
        (rf"${CAG} \times {QC} = {CAG * QC}$ et ${CAG} \times {QC + 1} = {CAG * (QC + 1)}$ : ${POTS} = {CAG} \times {QC} + {RC}$, soit ${QC}$ cagettes pleines et ${RC}$ pots de plus.",
         "Ex2 Q2 étape 1"),
        (rf"Les ${RC}$ derniers pots prennent une cagette de plus : ${QC} + 1 = {QC + 1}$.", "Ex2 Q2 étape 2"),
        (rf"Il lui faut ${QC + 1}$ cagettes : ${QC}$ pleines et une avec ${RC}$ pots.", "Ex2 Q2 résultat"),
        (rf"Répondre « ${QC}$ » cagettes. ${CAG} \times {QC} = {CAG * QC}$ et ${CAG * QC} < {POTS}$ : ${RC}$ pots resteraient au village.", "Ex2 Q2 erreur"),
        (rf"C’est un partage : on répartit les ${QL}$ lots en ${JOURS}$ parts égales, puis on multiplie le nombre de lots d’un jour par le prix d’un lot.", "Ex2 Q3 méthode"),
        (rf"${QL} \div {JOURS} = {PJ}$, car ${JOURS} \times {PJ} = {QL}$ : ${PJ}$ lots chaque jour.", "Ex2 Q3 étape 1"),
        (rf"${PJ} \times {PRIX} = {PJ * PRIX}$ : elle gagne ${PJ * PRIX}$ € chaque jour.", "Ex2 Q3 étape 2"),
        (rf"Elle vend ${PJ}$ lots par jour et gagne ${PJ * PRIX}$ € chaque jour.", "Ex2 Q3 résultat"),
        (rf"Répondre « ${QL * PRIX}$ » €. C’est la somme des ${JOURS}$ jours, car ${QL} \times {PRIX} = {QL * PRIX}$ ; pour un jour : ${QL * PRIX} \div {JOURS} = {PJ * PRIX}$.",
         "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 3 : le robot de la classe
g = lire(r"Le robot de la classe avance toujours à la même vitesse : en \$(\d+)\$ secondes, il parcourt \$(\d+)\$ cm\.", "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
DUREE, DIST = int(g[0]), int(g[1])
g = lire(r"1\. Quelle distance parcourt-il en \$(\d+)\$ secondes \? En \$(\d+)\$ secondes \?", "Ex3 Q1")
arret_si(g is None, "question 1 de l’exercice 3 illisible")
T2, T3 = int(g[0]), int(g[1])
g = lire(r"2\. Quelle distance parcourt-il en \$1\$ seconde \? En \$(\d+)\$ secondes \?", "Ex3 Q2")
arret_si(g is None, "question 2 de l’exercice 3 illisible")
T9 = int(g[0])
g = lire(r"3\. On le pose sur une table : l’avant du robot est à \$(\d+)\$ cm du bord, et il avance tout droit vers ce bord\. Pendant combien de secondes entières peut-il "
         r"avancer sans que son avant dépasse le bord \? À quelle distance du bord s’arrête-t-il alors \?", "Ex3 Q3")
arret_si(g is None, "question 3 de l’exercice 3 illisible")
TABLE = int(g[0])
ok((FIG.EX3_DUREE, FIG.EX3_DISTANCE, FIG.EX3_TABLE) == (DUREE, DIST, TABLE), "schémas : données de l’exercice 3")
V = DIST // DUREE
D2, D3, D9 = 2 * DIST, 3 * DIST, T9 * V
QS, RS = divmod(TABLE, V)
ok(DIST % DUREE == 0 and T2 == 2 * DUREE and T3 == DUREE + T2 and T9 == T2 + 1 and RS and DUREE < 10 and V < 10 and DUREE > 2,
   "Ex3 : 8 = 2 × 4, 12 = 4 + 8, 9 = 8 + 1, distance divisible par la durée, reste non nul")
ok(F(TABLE, V) - QS < F(1, 2), "Ex3 Q3 : l’entier le plus proche est bien le quotient (l’erreur « 22 » vient du reste)")
for phrase, quoi in (
        (r"La distance parcourue est proportionnelle à la durée : en deux fois plus de temps, le robot va deux fois plus loin. On peut aussi ajouter deux cas connus.", "Ex3 Q1 méthode"),
        (rf"${T2} = 2 \times {DUREE}$ : la durée double, la distance aussi, $2 \times {DIST} = {D2}$ cm.", "Ex3 Q1 étape 1"),
        (rf"${T3} = {DUREE} + {T2}$ : on ajoute les distances, ${DIST} + {D2} = {D3}$ cm.", "Ex3 Q1 étape 2"),
        (rf"En ${T2}$ secondes, il parcourt ${D2}$ cm, et en ${T3}$ secondes, ${D3}$ cm.", "Ex3 Q1 résultat"),
        (rf"Ajouter ${T2 - DUREE}$ cm parce que la durée augmente de ${T2 - DUREE}$ secondes, et répondre « ${DIST + T2 - DUREE}$ » cm. La durée double, donc la distance double : "
         rf"$2 \times {DIST} = {D2}$.", "Ex3 Q1 erreur"),
        (rf"On passe par une seule seconde : on partage les ${DIST}$ cm parcourus en ${DUREE}$ secondes en ${DUREE}$ parts égales.", "Ex3 Q2 méthode"),
        (rf"${DIST} \div {DUREE} = {V}$, car ${DUREE} \times {V} = {DIST}$ : le robot avance de ${V}$ cm chaque seconde.", "Ex3 Q2 étape 1"),
        (rf"${T9} \times {V} = {D9}$ cm. On vérifie avec la question 1 : ${D2} + {V} = {D9}$.", "Ex3 Q2 étape 2"),
        (rf"En $1$ seconde, il parcourt ${V}$ cm, et en ${T9}$ secondes, ${D9}$ cm.", "Ex3 Q2 résultat"),
        (rf"Retirer ${DUREE - 1}$ secondes et ${DUREE - 1}$ cm, et répondre « ${DIST - (DUREE - 1)}$ » cm pour $1$ seconde. On ne retire pas, on partage : "
         rf"${DIST} \div {DUREE} = {V}$.", "Ex3 Q2 erreur"),
        (rf"Chaque seconde, le robot avance de ${V}$ cm : on cherche combien de fois ${V}$ tient dans ${TABLE}$, puis ce qui reste.", "Ex3 Q3 méthode"),
        (rf"${V} \times {QS} = {V * QS}$ et ${V} \times {QS + 1} = {V * (QS + 1)}$ : ${V * QS} < {TABLE} < {V * (QS + 1)}$, donc ${TABLE} = {V} \times {QS} + {RS}$.", "Ex3 Q3 étape 1"),
        (rf"En ${QS}$ secondes, il parcourt ${V * QS}$ cm ; une seconde de plus mènerait son avant à ${V * (QS + 1)}$ cm, au-delà du bord. Il reste ${TABLE} - {V * QS} = {RS}$ cm.",
         "Ex3 Q3 étape 2"),
        (rf"Il peut avancer pendant ${QS}$ secondes, et son avant s’arrête à ${RS}$ cm du bord.", "Ex3 Q3 résultat"),
        (rf"Répondre « ${QS + 1}$ » secondes en comptant une seconde de plus pour les ${RS}$ cm qui restent. ${V} \times {QS + 1} = {V * (QS + 1)}$ et ${V * (QS + 1)} > {TABLE}$ : "
         r"l’avant du robot dépasserait le bord, et il tomberait.", "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)

# titres des questions et des étapes (les nombres des titres viennent des données)
QTITRES = [["Les bouchons des CM1", "Les bouchons des CM2", "Le grand sac"], ["Les lots", "Les cagettes", "Au marché"],
           ["Deux fois plus de temps", "Une seule seconde", "Au bord de la table"]]
ETITRES = [["Le schéma en barres", "Le calcul", "Les CM2", "Comparer", "Le total", "Ce qui manque"], ["Encadrer", "Le reste", "Diviser", "Le reste", "Le partage", "La somme"],
           [f"En {T2} secondes", f"En {T3} secondes", "En 1 seconde", f"En {T9} secondes", "Diviser", "Conclure"]]
SOUS_TITRES = ["Problème à étapes, « fois plus », « de plus » · Facile · 15 minutes", "Division, quotient et reste, partage · Moyen · 20 minutes",
               "Proportionnalité, division, problème à étapes · Synthèse · 25 minutes"]
ok(re.findall(r"^\*([^*\n]+)\*$", CORPS, re.M) == SOUS_TITRES, f"sous-titres des exercices {re.findall(r'^[*]([^*\n]+)[*]$', CORPS, re.M)}")
parties_ex = re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)[1:]
ok(len(parties_ex) == 3, "trois exercices")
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
ok(stats["egalites"] >= 45 and stats["comparaisons"] >= 12, f"relations lues : {stats}")

NBT = r"[+\u2212]?(?:\d{1,3}(?:\u00a0\d{3})+|\d+)"
MEMBRE = rf"{NBT}(?: [+\u2212×÷] {NBT})*"
CHAINE = rf"(?<![\w,./\u00a0])(?<![\w)] [+\u2212×÷] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/\u00a0])(?!,\d)(?! [+\u2212×÷] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(NBSP, "").replace(MOINS, "-").replace("×", "*").replace("÷", "/")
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


def dans_rect(rect, pts):
    x1, y1, x2, y2 = rect[-4:]
    return [p_ for p_ in pts if x1 < p_[0] < x2 and y1 < p_[1] < y2]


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


def cellules(code_):
    """Cellules de tableau, lignes de haut en bas : [[(x1, texte, fond, x milieu)]]."""
    cel = rects(r"\\filldraw\[fill=([^,\]]+), draw=otMuted!70, line width=0\.6pt\]", code_)
    lignes = {}
    for f_, x1, y1, x2, y2 in cel:
        tx_ = [t_ for o, x, y, t_ in noeuds(code_) if x1 < x < x2 and y1 < y < y2]
        lignes.setdefault(round(y1, 3), []).append((x1, tx_[0] if len(tx_) == 1 else None, f_, (x1 + x2) / 2))
    return [sorted(lignes[y]) for y in sorted(lignes, reverse=True)]


def arcs(code_):
    """Flèches en arc : (couleur, style, x départ, y départ, x arrivée, y arrivée)."""
    return [(c_, s_, float(xa), float(ya), float(xb), float(yb)) for c_, s_, xa, ya, _, _, _, _, xb, yb in
            re.findall(r"\\draw\[([^,\]]+), line width=1\.0pt([^\]]*), " + FL + r"\] " + P2 + r" \.\. controls " + P2 + " and " + P2 + r" \.\. " + P2 + ";", code_)]


def pots(code_):
    return [(float(x), float(y), float(r_)) for x, y, r_ in re.findall(r"\\filldraw\[fill=otOrange!55, draw=otOrange!80!black, line width=0\.4pt\] " + P2 + r" circle \(([\d.]+)\);", code_)]


def places_vides(code_):
    return [(float(x), float(y)) for x, y in re.findall(r"\\draw\[otMuted, line width=0\.4pt, dash pattern=on 1pt off 1pt\] " + P2 + r" circle", code_)]


def lots(code_):
    return rects(r"\\draw\[(otNavy), line width=0\.7pt, rounded corners=2pt\]", code_)


def cagettes(code_):
    return rects(r"\\filldraw\[fill=otOrange!10, draw=otOrange!60!black, line width=0\.8pt([^\]]*)\]", code_)


def robots(code_):
    """Caisses des robots : (style, x arrière, y bas, x avant, y haut)."""
    return sorted(rects(r"\\filldraw\[fill=otNavy!25, draw=otNavy, line width=0\.8pt, rounded corners=[\d.]+pt([^\]]*)\]", code_), key=lambda z: (z[2], z[1]))


def roues(code_):
    return [(float(x), float(y), float(r_)) for x, y, r_ in re.findall(r"\\filldraw\[fill=otInk!70, draw=otInk, line width=0\.5pt[^\]]*\] " + P2 + r" circle \(([\d.]+)\);", code_)]


def planches(code_):
    """Plateaux de table fermés : (x1, y1, x2, y2)."""
    return rects(r"\\filldraw\[fill=otOrange!25, draw=otOrange!60!black, line width=0\.9pt\]", code_)


def guides(code_):
    return segments(r"\\draw\[otMuted, line width=0\.5pt, dash pattern=on 1\.5pt off 1\.5pt\]", code_)


def cadres(code_):
    return rects(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 1\.5pt\]", code_)


def chiffres_de(x):
    return re.findall(r"\d+", x.replace(r"\,", ""))


def sans_reponse(code_, reponses, quoi, sauf=()):
    lus = [n for t_ in textes(code_) if t_ not in sauf for n in chiffres_de(t_)]
    for rep in reponses:
        ok(str(rep) not in lus, f"{quoi} : le schéma donne la réponse {rep}")


dl = FIG.deux_lignes

# --- Exercice 1, énoncé
code = fig[N_[0]]
memes_textes(code, [f"${CE1}$", "CE1", "?", "CM1", dl(f"${FOIS}$ fois plus", "que les CE1"), "?", "CM2", dl(f"${d(PLUS)}$ de plus", "que les CE1"),
                    dl(f"${d(SAC)}$", "bouchons"), "le grand sac"], "énoncé Ex1")
ok(len(re.findall(r"line width=0\.9pt, rounded corners=5pt\]", code)) == 4, "énoncé Ex1 : trois sacs de classe et le grand sac")
sans_reponse(code, (CM1, CM2, TOT, MANQ), "énoncé Ex1")
# --- Ex1 : schémas en barres, tous à la même échelle
ECH = []


def echelle(b_, v, quoi):
    ECH.append(((b_[5] - b_[3]) / v, quoi))


def nom_devant(b_):
    """Nom de classe écrit devant une barre (à gauche, à sa hauteur)."""
    return [t_ for o, x, y, t_ in noeuds(code) if "anchor=east" in o and proche(y, (b_[4] + b_[6]) / 2, 0.002) and x < b_[3]]


code = fig[N_[1]]
b1 = barres(code)
ok([b_[0] for b_ in b1] == ["otNavy!22"] + ["otOrange!30"] * FOIS, f"Ex1 Q1 : une barre des CE1 et {FOIS} morceaux pour les CM1")
if len(b1) == FOIS + 1:
    ok(proche(b1[0][3], b1[1][3]) and all(proche(b1[k][5], b1[k + 1][3]) and proche(b1[k][4], b1[k + 1][4]) for k in range(1, FOIS)),
       "Ex1 Q1 : barres alignées à gauche, morceaux des CM1 bout à bout")
    ok(nom_devant(b1[0]) == ["CE1"] and nom_devant(b1[1]) == ["CM1"], "Ex1 Q1 : nom de chaque classe devant sa barre")
    for b_ in b1:
        echelle(b_, CE1, "Ex1 Q1")
        ok(textes_dans(code, b_) == [f"${CE1}$"], "Ex1 Q1 : 845 écrit dans chaque morceau")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b1[1][3]) and proche(acc[0][2], b1[-1][5]) and acc[0][5] == rf"${FOIS} \times {CE1} = {d(CM1)}$",
       "Ex1 Q1 : accolade sous la barre des CM1")
    ok(any(proche(x1, b1[0][5]) and proche(x2, b1[0][5]) for x1, y1, x2, y2 in segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code)),
       "Ex1 Q1 : pointillés au bout de la barre des CE1")
memes_textes(code, ["CE1", "CM1"] + [f"${CE1}$"] * (FOIS + 1) + [rf"${FOIS} \times {CE1} = {d(CM1)}$"], "Ex1 Q1")
code = fig[N_[2]]
b2 = barres(code)
ok([b_[0] for b_ in b2] == ["otNavy!22", "otOrange!30", "otNavy!22", "otGreenDark!22"], "Ex1 Q2 : barres CE1, CM1, puis CM2 en deux morceaux")
if len(b2) == 4:
    ok(proche(b2[0][3], b2[1][3]) and proche(b2[1][3], b2[2][3]) and proche(b2[2][5], b2[3][3]) and proche(b2[2][4], b2[3][4]) and b2[0][4] > b2[1][4] > b2[2][4],
       "Ex1 Q2 : barres alignées à gauche, CE1 puis CM1 puis CM2")
    ok([nom_devant(b_) for b_ in b2[:3]] == [["CE1"], ["CM1"], ["CM2"]], "Ex1 Q2 : nom de chaque classe devant sa barre")
    for b_, v in zip(b2, (CE1, CM1, CE1, PLUS)):
        echelle(b_, v, "Ex1 Q2")
        ok(textes_dans(code, b_) == [f"${d(v)}$"], f"Ex1 Q2 : {v} écrit dans sa barre")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], b2[3][3]) and proche(acc[0][2], b2[3][5]) and acc[0][5] == f"${d(PLUS)}$ de plus", "Ex1 Q2 : accolade « de plus »")
    ok(any(proche(x1, b2[1][5]) and proche(x2, b2[1][5]) and proche(max(y1, y2), b2[1][4]) and proche(min(y1, y2), b2[2][6])
           for x1, y1, x2, y2 in segments(r"\\draw\[otMuted, line width=0\.6pt, dash pattern=on 2pt off 2pt\]", code)), "Ex1 Q2 : pointillés du bout des CM1 à la barre des CM2")
memes_textes(code, ["CE1", "CM1", "CM2", f"${CE1}$", f"${d(CM1)}$", f"${CE1}$", f"${d(PLUS)}$", f"${d(PLUS)}$ de plus", rf"${CE1} + {d(PLUS)} = {d(CM2)}$",
                    rf"${d(CM1)} > {d(CM2)}$ : les CM1 en ont rassemblé le plus"], "Ex1 Q2")
code = fig[N_[3]]
b3 = barres(code)
ok([b_[0] for b_ in b3] == ["otNavy!22", "otOrange!30", "otGreenDark!22", "white"] and len(b3) == 4 and b3[3][2].startswith(", dash pattern") and b3[3][1] == "otRed",
   "Ex1 Q3 : trois barres et ce qui manque, en pointillés rouges")
if len(b3) == 4:
    ok(all(proche(b3[k][5], b3[k + 1][3]) and proche(b3[k][4], b3[k + 1][4]) for k in range(3)), "Ex1 Q3 : morceaux bout à bout")
    for b_, v in zip(b3, (CE1, CM1, CM2, MANQ)):
        echelle(b_, v, "Ex1 Q3")
    ok([textes_dans(code, b_) for b_ in b3] == [[f"${d(v)}$"] for v in (CE1, CM1, CM2)] + [[]], "Ex1 Q3 : nombres dans les barres")
    acc = accolades(code)
    att = [(False, b3[0][3], b3[3][5], f"le grand sac : ${d(SAC)}$ bouchons"), (True, b3[0][3], b3[2][5], rf"${CE1} + {d(CM1)} + {d(CM2)} = {d(TOT)}$"),
           (True, b3[3][3], b3[3][5], dl("il manque", f"${d(MANQ)}$"))]
    ok(len(acc) == 3 and all(any(a_[4] == m and proche(a_[1], x1) and proche(a_[2], x2) and a_[5] == lab for a_ in acc) for m, x1, x2, lab in att), "Ex1 Q3 : accolades")
memes_textes(code, [f"${d(v)}$" for v in (CE1, CM1, CM2)] + [f"le grand sac : ${d(SAC)}$ bouchons", rf"${CE1} + {d(CM1)} + {d(CM2)} = {d(TOT)}$", dl("il manque", f"${d(MANQ)}$"),
                                                             rf"${d(SAC)} - {d(TOT)} = {d(MANQ)}$"], "Ex1 Q3")
ok(len(ECH) == 12 and all(abs(e_ / ECH[0][0] - 1) < 0.004 for e_, _ in ECH), f"exercice 1 : même échelle dans les trois schémas en barres {[round(e_ * 1000, 4) for e_, _ in ECH]}")

# --- Exercice 2, énoncé
code = fig[N_[4]]
memes_textes(code, [dl(f"${POTS}$ pots", "de miel"), dl(f"un lot de ${LOT}$ pots", f"${PRIX}$ € le lot"), dl("une cagette", f"de ${CAG}$ pots")], "énoncé Ex2")
lo, ca, po = lots(code), cagettes(code), pots(code)
ok(len(lo) == 1 and len(dans_rect(lo[0], po)) == LOT, f"énoncé Ex2 : un lot de {LOT} pots")
ok(len(ca) == 1 and len(dans_rect(ca[0], po)) == CAG and not places_vides(code), f"énoncé Ex2 : une cagette de {CAG} pots")
ok(len(po) == LOT + CAG, "énoncé Ex2 : pas d’autre pot compté")
sans_reponse(code, (QL, RL, QC, QC + 1, PJ, PJ * PRIX), "énoncé Ex2")
# --- Ex2 Q1 : les lots
code = fig[N_[5]]
lo, po = lots(code), pots(code)
ok(len(lo) == QL and all(len(dans_rect(l_, po)) == LOT for l_ in lo), f"Ex2 Q1 : {len(lo)} lots dessinés au lieu de {QL}, {LOT} pots chacun")
hors = rects(r"\\draw\[otOrange!90!black, line width=0\.7pt, dash pattern=on 2pt off 1\.5pt, rounded corners=2pt\]", code)
ok(len(hors) == 1 and len(dans_rect(hors[0], po)) == RL, f"Ex2 Q1 : {RL} pots hors des lots")
ok(len(po) == POTS, f"Ex2 Q1 : {len(po)} pots dessinés au lieu de {POTS}")
memes_textes(code, [f"${QL}$ lots de ${LOT}$ pots", dl(f"${RL}$ pots", "hors lot"), rf"${POTS} = {LOT} \times {QL} + {RL}$, avec ${RL} < {LOT}$"], "Ex2 Q1")
# --- Ex2 Q2 : les cagettes
code = fig[N_[6]]
ca, po, vi = cagettes(code), pots(code), places_vides(code)
pleines = [c_ for c_ in ca if c_[0] == ""]
derniere = [c_ for c_ in ca if "dash pattern" in c_[0]]
ok(len(ca) == QC + 1 and len(pleines) == QC and len(derniere) == 1, f"Ex2 Q2 : {len(pleines)} cagettes pleines et {len(derniere)} en pointillés")
ok(all(len(dans_rect(c_, po)) == CAG and not dans_rect(c_, vi) for c_ in pleines), f"Ex2 Q2 : {CAG} pots dans chaque cagette pleine")
if derniere:
    ok(len(dans_rect(derniere[0], po)) == RC and len(dans_rect(derniere[0], vi)) == CAG - RC, f"Ex2 Q2 : {RC} pots et {CAG - RC} places vides dans la dernière cagette")
    lab = [(x, t_) for o, x, y, t_ in noeuds(code) if t_ == f"${RC}$ pots"]
    ok(len(lab) == 1 and lab[0][0] > derniere[0][3], "Ex2 Q2 : « 6 pots » à côté de la dernière cagette")
ok(len(po) == POTS, f"Ex2 Q2 : {len(po)} pots dessinés au lieu de {POTS}")
memes_textes(code, [f"${QC}$ cagettes pleines de ${CAG}$ pots, et une de plus", f"${RC}$ pots", rf"${POTS} = {CAG} \times {QC} + {RC}$ : ${QC} + 1 = {QC + 1}$ cagettes"], "Ex2 Q2")
# --- Ex2 Q3 : le partage en jours
code = fig[N_[7]]
jo = sorted(rects(r"\\filldraw\[fill=otNavy!5, draw=otNavy!50, line width=0\.7pt, rounded corners=3pt\]", code), key=lambda z: z[0])
lo, po = lots(code), pots(code)
ok(len(jo) == JOURS and all(len([l_ for l_ in lo if jx1 < l_[1] and l_[3] < jx2 and jy1 < l_[2] and l_[4] < jy2]) == PJ for jx1, jy1, jx2, jy2 in jo),
   f"Ex2 Q3 : {JOURS} jours de {PJ} lots")
ok(len(lo) == QL and all(len(dans_rect(l_, po)) == LOT for l_ in lo) and len(po) == LOT * QL, f"Ex2 Q3 : {QL} lots de {LOT} pots")
ok(all([t_ for t_ in textes_dans(code, j_) if t_.startswith("jour")] == [f"jour ${k + 1}$"] for k, j_ in enumerate(jo)), "Ex2 Q3 : jour 1, 2, 3 dans les cadres")
memes_textes(code, [f"jour ${k + 1}$" for k in range(JOURS)] + [rf"${QL} \div {JOURS} = {PJ}$ lots par jour ; ${PJ} \times {PRIX} = {PJ * PRIX}$ € par jour"], "Ex2 Q3")

# --- Exercice 3, énoncé : la table et le robot à la même échelle
ECH3 = []


def robot_sur(r_, y_dessus, quoi):
    """Les roues du robot touchent le dessus de la table."""
    ro = [w for w in roues(code) if r_[1] < w[0] < r_[3]]
    ok(len(ro) == 2 and all(proche(y - rr, y_dessus, 0.002) for x, y, rr in ro), f"{quoi} : roues posées sur la table")


code = fig[N_[8]]
pl, ro = planches(code), robots(code)
fleche28 = segments(r"\\draw\[otGreenDark, line width=1\.0pt, " + FL + r"\]", code)
fleche150 = segments(r"\\draw\[otInk!70, line width=0\.8pt, \{Stealth\[length=2\.2mm\]\}" + FL + r"\]", code)
ok(len(pl) == 1 and len(ro) == 2 and len(fleche28) == 1 and len(fleche150) == 1, "énoncé Ex3 : une table, deux robots, deux flèches")
if len(pl) == 1 and len(ro) == 2 and len(fleche28) == 1 and len(fleche150) == 1:
    plein = [r_ for r_ in ro if r_[0] == ""]
    tir = [r_ for r_ in ro if "dash pattern" in r_[0]]
    ok(len(plein) == len(tir) == 1, "énoncé Ex3 : le robot au départ, et en pointillés après 4 secondes")
    if len(plein) == len(tir) == 1:
        a0, a28 = plein[0][3], tir[0][3]
        f28, f150 = fleche28[0], fleche150[0]
        u = (f150[2] - f150[0]) / TABLE
        ECH3.append(u)
        ok(proche(f28[0], a0) and proche(f28[2], a28) and proche(f150[0], a0) and proche(f150[2], pl[0][2]), "énoncé Ex3 : flèches de l’avant du robot à l’avant, puis au bord")
        ok(proche(a28 - a0, DIST * u, 0.003), f"énoncé Ex3 : {DIST} cm à la même échelle que {TABLE} cm")
        ok(all(proche(r_[3] - r_[1], FIG.ROBOT * u, 0.003) for r_ in ro), "énoncé Ex3 : robot à l’échelle")
        for r_ in ro:
            robot_sur(r_, pl[0][3], "énoncé Ex3")
        gu = guides(code)
        ok(len(gu) == 3 and any(proche(x1, a0) and proche(y2, f150[1]) for x1, y1, x2, y2 in gu) and any(proche(x1, a28) and proche(y2, f28[1]) for x1, y1, x2, y2 in gu)
           and any(proche(x1, pl[0][2]) and proche(y1, pl[0][3]) and proche(y2, f150[1]) for x1, y1, x2, y2 in gu), "énoncé Ex3 : repères en pointillés")
memes_textes(code, [f"${DIST}$ cm en ${DUREE}$ secondes", f"${TABLE}$ cm entre l’avant du robot et le bord"], "énoncé Ex3")
sans_reponse(code, (D2, D3, V, D9, QS, RS, V * QS), "énoncé Ex3")
# --- Ex3 Q1 : tableau de proportionnalité
code = fig[N_[9]]
tab = cellules(code)
lu = [[t_ for _, t_, _, _ in li] for li in tab]
ok(lu == [["durée (s)", f"${DUREE}$", f"${T2}$", f"${T3}$"], ["distance (cm)", f"${DIST}$", f"${D2}$", f"${D3}$"]], f"Ex3 Q1 : tableau {lu}")
ar = arcs(code)
cel = rects(r"\\filldraw\[fill=[^,\]]+, draw=otMuted!70, line width=0\.6pt\]", code)
ybas, yhaut = (min(c_[1] for c_ in cel), max(c_[3] for c_ in cel)) if cel else (0, 0)
ok(len(ar) == 2 and len(tab) == 2 and all(proche(a_[2], tab[0][1][3]) and abs(a_[4] - tab[0][2][3]) < 0.1 for a_ in ar)
   and sorted(a_[3] > yhaut for a_ in ar) == [False, True] and sorted(a_[3] < ybas for a_ in ar) == [False, True],
   "Ex3 Q1 : flèches « × 2 » de 4 à 8 secondes (au-dessus) et de 28 à 56 cm (en dessous)")
memes_textes(code, [t_ for li in lu for t_ in li] + [r"$\times 2$"] * 2 + [rf"${T3} = {DUREE} + {T2}$, donc ${DIST} + {D2} = {D3}$ cm"], "Ex3 Q1")
# --- Ex3 Q2 : droite graduée et sauts de 7 cm
code = fig[N_[10]]
gr = sorted((x1, y1) for x1, y1, x2, y2 in segments(r"\\draw\[otInk, line width=0\.9pt\]", code) if proche(x1, x2))
etiq_ = {round(x, 3): t_ for o, x, y, t_ in noeuds(code) if "anchor=north" in o and re.fullmatch(r"\$\d+\$", t_)}
vals = [int(etiq_[round(x, 3)].strip("$")) if round(x, 3) in etiq_ else None for x, _ in gr]
ok(vals == list(range(0, vals[-1] + 1, V)) if vals and None not in vals else False, f"Ex3 Q2 : graduations de {V} en {V} : {vals}")
if len(gr) >= 2:
    u2 = (gr[1][0] - gr[0][0]) / V
    ok(all(proche(x - gr[0][0], v * u2, 0.002) for (x, _), v in zip(gr, vals)), "Ex3 Q2 : graduations régulières")
    ar = sorted(arcs(code), key=lambda z: z[2])
    ok(len(ar) == T9 and all(proche(a_[2], gr[0][0] + k * V * u2, 0.002) and proche(a_[4], gr[0][0] + (k + 1) * V * u2 - 0.02, 0.002) for k, a_ in enumerate(ar)),
       f"Ex3 Q2 : {len(ar)} sauts de {V} cm au lieu de {T9}")
    acc = accolades(code)
    ok(len(acc) == 1 and acc[0][4] and proche(acc[0][1], gr[0][0]) and proche(acc[0][2], gr[0][0] + D9 * u2, 0.002) and acc[0][5] == rf"${T9} \times {V} = {D9}$ cm en ${T9}$ secondes",
       "Ex3 Q2 : accolade sous les sauts")
memes_textes(code, list(etiq_.values()) + ["cm"] + [f"$+{V}$"] * T9 + [rf"${T9} \times {V} = {D9}$ cm en ${T9}$ secondes", rf"${DIST} \div {DUREE} = {V}$ : ${V}$ cm en $1$ seconde"],
             "Ex3 Q2")
# --- Ex3 Q3 : la table entière, puis vue de plus près
code = fig[N_[11]]
pl, ro, ca3 = planches(code), robots(code), sorted(cadres(code), key=lambda z: -z[1])
ouv = rects(r"\\fill\[otOrange!25\]", code)
ok(len(pl) == 1 and len(ouv) == 1 and len(ro) == 3 and len(ca3) == 2, "Ex3 Q3 : la table, la table vue de près, trois robots, deux cadres")
if len(pl) == 1 and len(ouv) == 1 and len(ro) == 3 and len(ca3) == 2:
    haut = sorted((r_ for r_ in ro if r_[2] > pl[0][1]), key=lambda z: z[1])
    bas = [r_ for r_ in ro if r_ not in haut]
    ok(len(haut) == 2 and "dash pattern" in haut[0][0] and haut[1][0] == "" and len(bas) == 1 and bas[0][0] == "", "Ex3 Q3 : robot de départ en pointillés, robot arrêté en plein")
    if len(haut) == 2 and len(bas) == 1:
        x0, xk = haut[0][3], haut[1][3]
        u = (xk - x0) / (V * QS)
        ECH3.append(u)
        ok(proche(pl[0][2] - x0, TABLE * u, 0.003), "Ex3 Q3 : l’avant du robot part à 150 cm du bord, à l’échelle")
        ok(all(proche(r_[3] - r_[1], FIG.ROBOT * u, 0.003) for r_ in haut), "Ex3 Q3 : robots du haut à l’échelle")
        for r_ in haut:
            robot_sur(r_, pl[0][3], "Ex3 Q3 haut")
        acc = [a_ for a_ in accolades(code) if not a_[4]]
        ok(len(acc) == 1 and proche(acc[0][1], x0) and proche(acc[0][2], xk) and acc[0][5] == rf"en ${QS}$ secondes : ${V} \times {QS} = {V * QS}$ cm", "Ex3 Q3 : accolade des 21 secondes")
        c1, c2 = ca3
        za, zb = (c1[0] - x0) / u, (c1[2] - x0) / u
        ok(c1[0] < haut[1][1] and xk < pl[0][2] < c1[2] and c1[1] < pl[0][3] and c1[3] > haut[1][4], "Ex3 Q3 : le cadre du haut entoure le robot arrêté et le bord")
        uz = (c2[2] - c2[0]) / (zb - za)
        Z = lambda v: c2[0] + (v - za) * uz  # noqa: E731
        ok(abs(uz / FIG.UZ - 1) < 0.01, f"Ex3 Q3 : le cadre du bas montre exactement la portion encadrée en haut ({za:.1f} à {zb:.1f} cm)")
        ok(proche(ouv[0][0], c2[0]) and proche(ouv[0][2], Z(TABLE), 0.003), "Ex3 Q3 : vue de près, la table s’arrête au bord, à l’échelle")
        ok(proche(bas[0][3], Z(V * QS), 0.003) and proche(bas[0][3] - bas[0][1], FIG.ROBOT * uz, 0.003), "Ex3 Q3 : vue de près, robot à l’échelle, l’avant à 147 cm")
        robot_sur(bas[0], ouv[0][3], "Ex3 Q3 bas")
        rouge = segments(r"\\draw\[otRed, line width=1\.0pt, dash pattern=on 2\.5pt off 1\.5pt, " + FL + r"\]", code)
        ok(len(rouge) == 1 and proche(rouge[0][0], bas[0][3] + 0.06) and proche(rouge[0][2], Z(V * (QS + 1)), 0.003), "Ex3 Q3 : flèche rouge d’une seconde de plus, 7 cm à l’échelle")
        acc = [a_ for a_ in accolades(code) if a_[4]]
        ok(len(acc) == 1 and proche(acc[0][1], bas[0][3]) and proche(acc[0][2], ouv[0][2]) and acc[0][5] == rf"${TABLE} - {V * QS} = {RS}$ cm", "Ex3 Q3 : accolade des 3 cm")
memes_textes(code, [rf"en ${QS}$ secondes : ${V} \times {QS} = {V * QS}$ cm", "vu de plus près", dl(f"${V}$ cm de plus :", "trop loin"), rf"${TABLE} - {V * QS} = {RS}$ cm"], "Ex3 Q3")
ok(len(ECH3) == 2 and abs(ECH3[1] / ECH3[0] - 1) < 0.01, f"exercice 3 : la table a la même échelle dans l’énoncé et dans le corrigé {ECH3}")
# --- carte
memes_textes(fig[N_[12]], ["Problèmes", "Exercices corrigés · CM1", "Problèmes à étapes", "Diviser : quotient et reste", "Synthèse : le robot de la classe", r"$\times 3$"], "carte")

fig_rel = 0
for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 16, f"relations des schémas lues : {fig_rel}")
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")

# textes alternatifs, refaits avec les données
EN_LETTRES = {9: "Neuf"}
ALTS = [
    f"Collecte de bouchons : les CE1 en ont {CE1}, les CM1 {FOIS} fois plus que les CE1, les CM2 {tt(PLUS)} de plus que les CE1 ; le grand sac de l’association se remplit avec "
    f"{tt(SAC)} bouchons",
    f"Schéma en barres à l’échelle : la barre des CM1 est faite de {FOIS} barres des CE1, {FOIS} × {CE1} = {tt(CM1)}",
    f"Trois barres à la même échelle : CE1 {CE1}, CM1 {tt(CM1)}, CM2 {CE1} + {tt(PLUS)} = {tt(CM2)} ; {tt(CM1)} > {tt(CM2)}",
    f"Barre du sac de {tt(SAC)} bouchons : {CE1} + {tt(CM1)} + {tt(CM2)} = {tt(TOT)}, il manque {tt(SAC)} {MOINS} {tt(TOT)} = {tt(MANQ)}",
    f"L’apicultrice a {POTS} pots de miel ; un lot de {LOT} pots vendu {PRIX} € et une cagette de {CAG} pots",
    f"{QL} lots de {LOT} pots dessinés un à un et {RL} pots hors des lots : {POTS} = {LOT} × {QL} + {RL}",
    f"{QC} cagettes pleines de {CAG} pots et une {QC + 1}e cagette pour les {RC} derniers pots : {POTS} = {CAG} × {QC} + {RC} et {QC} + 1 = {QC + 1}",
    f"Les {QL} lots partagés en {JOURS} jours : {PJ} lots par jour, {JOURS} × {PJ} = {QL} ; {PJ} × {PRIX} = {PJ * PRIX} € par jour",
    f"Le robot de la classe sur une table, à l’échelle : il avance de {DIST} cm en {DUREE} secondes, et son avant est à {TABLE} cm du bord",
    f"Tableau de proportionnalité : {DUREE}, {T2} et {T3} secondes, {DIST}, {D2} et {D3} cm ; 2 × {DIST} = {D2} et {DIST} + {D2} = {D3}",
    f"{EN_LETTRES.get(T9, T9)} sauts égaux de {V} cm sur une règle graduée : {DIST} ÷ {DUREE} = {V} et {T9} × {V} = {D9}",
    f"La table à l’échelle : en {QS} secondes, {V} × {QS} = {V * QS} cm ; vu de plus près, {V} cm de plus serait trop loin, et l’avant du robot s’arrête à "
    f"{TABLE} {MOINS} {V * QS} = {RS} cm du bord",
    "Aperçu : exercices corrigés de problèmes en CM1, problème à étapes, division et reste, proportionnalité",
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
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 3, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm1/additionner-et-soustraire", "cm1/multiplier-des-entiers", "cm1/diviser-partages-et-restes", "cm1/la-proportionnalite"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM1)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("123"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M), "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower() and "produit en croix" not in TEXTE, "« brevet » interdit avant la 3e ; pas de produit en croix en CM1")
diviseurs = re.findall(r"\\div (\d+)", CORPS) + re.findall(r"÷ (\d+)", json.dumps(INFO, ensure_ascii=False))
ok(diviseurs and all(len(x) == 1 for x in diviseurs), f"CM1 : diviseurs à un chiffre {diviseurs}")
grands = [n for f_ in re.findall(r"\$([^$]+)\$", CORPS) for n in re.findall(r"\d+(?:\\,\d{3})*", f_) if entier(n) > 999_999]
ok(not grands, f"CM1 : nombres au-delà de 999 999 {grands}")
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
ok(len(formules) > 140, f"formules lues : {len(formules)}")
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
    r"On cherche d’abord ce que l’on demande, puis ce qu’il faut calculer avant\. Pour (\d+) rangs de (\d+) chaises et (\d+) chaises de plus : \1 × \2 = (\d+), puis \4 \+ \3 = (\d+) "
    r"chaises\.",
    r"On multiplie\. Si une ficelle mesure (\d+) cm et une autre (\d+) fois plus, la seconde mesure \2 × \1 = (\d+) cm\.",
    r"« (\d+) de plus » : on ajoute \1 ; « \1 fois plus » : on multiplie par \1\. À partir de (\d+), on trouve \2 \+ \1 = (\d+), mais \1 × \2 = (\d+)\.",
    r"Quand tout doit être rangé ou transporté, le reste compris\. Pour (\d+) enfants dans des voitures de (\d+) places : \1 = \2 × (\d+) \+ (\d+), il faut donc \3 \+ 1 = (\d+) voitures\.",
    r"Dans un partage, on cherche la taille de chaque part : (\d+) autocollants pour (\d+) enfants, \1 ÷ \2 = (\d+) autocollants chacun\. Dans un groupement, on cherche le nombre "
    r"de parts : \1 autocollants par groupes de \2, \3 groupes\.",
    r"On prend le double, on ajoute deux cas connus ou on passe par une seule unité\. Si (\d+) gourdes coûtent (\d+) €, une gourde coûte \2 ÷ \1 = (\d+) €, et (\d+) gourdes coûtent "
    r"\4 × \3 = (\d+) €\.",
]
lu = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(lu):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
if all(lu):
    g_ = [int(x) for x in lu[3].groups()]
    ok(0 < g_[3] < g_[1] and g_[4] == g_[2] + 1, "FAQ 4 : reste non nul, plus petit que le diviseur, une voiture de plus")
    # les exemples de la FAQ n'ont pas d'autre source qu'eux-mêmes : ils sont fixés ici
    EXEMPLES_FAQ = [["4", "12", "7", "48", "55"], ["16", "5", "80"], ["7", "30", "37", "210"], ["43", "5", "8", "3", "9"], ["56", "4", "14"], ["3", "18", "6", "5", "30"]]
    for k_, (m_, attendus) in enumerate(zip(lu, EXEMPLES_FAQ)):
        ok(list(m_.groups()) == attendus, f"FAQ {k_ + 1} : exemples {list(m_.groups())} au lieu de {attendus}")
    for deja in (r"4 \times 12", r"5 \times 16", "30 + 7", "43 = 5", r"56 \div 4", r"18 \div 3"):
        ok(not re.search(r"(?<!\d)" + re.escape(deja) + r"(?!\d)", CORPS), f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM1 de la plateforme
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("313_additionner-et-soustraire", "314_multiplier-des-entiers", "315_diviser-partages-et-restes", "330_la-proportionnalite"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt")) + sorted((CHANTIER / dossier / "quiz").glob("*.py"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))


def present(propre, autre):
    if propre[0].isdigit():
        motif = r"(?<![\d,.])" + r"(?:\\,| |\u00a0|\{,\}|)".join(re.findall(r"\d+", propre)) + r"(?![\d])"
    else:
        motif = r"\b" + re.escape(propre) + r"(?:s|x)?\b"
    return re.search(motif, autre, re.I)


PROPRES = ["bouchon", "apicultrice", "miel", "cagette", "robot", "chaise", "ficelle", "autocollant", "gourde", "voiture",
           d(CE1), d(CM1), d(PLUS), d(CM2), d(TOT), d(MANQ), d(SAC - CM1 - CM2), str(POTS), str(PJ * PRIX)]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not present(propre, autre), f"contexte ou exemple déjà présent dans {chemin} : {propre}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
ecrit(r"« De plus que » se calcule par une addition, « fois plus que » par une multiplication : $12$ de plus que $40$, c’est $40 + 12 = 52$ ; $3$ fois plus que $40$, "
      r"c’est $3 \times 40 = 120$.", "rappel : de plus, fois plus")
ecrit(r"Dans une division, le reste est toujours plus petit que le diviseur : $59 = 7 \times 8 + 3$, avec $3 < 7$. Selon la question, la réponse est le quotient, le quotient plus un, "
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
