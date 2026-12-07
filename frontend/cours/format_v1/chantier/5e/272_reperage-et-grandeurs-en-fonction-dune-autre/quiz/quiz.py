# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Repérage et grandeurs en fonction d'une autre » (5e, notion 272).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (schéma « en fonction de », tableaux, graphiques de la fréquence cardiaque, de la
montgolfière, des places de cinéma, de l'imprimante 3D, trois petits graphiques, feuilles de tableur, fusée à eau).
Vérifications : verif_quiz.py (formules, lectures graphiques recalculées sur les données des figures, recopie et
calculs du tableur simulés, proportionnalité testée ; égalités des corrigés et des figures recalculées ; données
absentes des sources).
Parties = sections I à V du cours (cours_267.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_272", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 272,
    "titre": "Repérage et grandeurs en fonction d’une autre",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : en fonction de, lire un graphique
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les clémentines du marché",
        "partie": _P[0],
        "enonce": r"Au marché, on étudie le prix payé en fonction de la masse de clémentines achetée. Sur le graphique, quelle grandeur se lit sur l’axe horizontal ?",
        "choix": [r"La masse de clémentines achetée", r"Le prix payé", r"Le prix d’un kilogramme de clémentines", r"Le nombre de clémentines achetées"],
        "bonne": 0,
        "explication": r"""1. **Repérer « en fonction de »** : on part de la masse de clémentines ; c’est la grandeur de départ (figure).
2. **Ce qui en dépend** : le prix payé dépend de la masse achetée ; il se lit sur l’axe vertical.
3. **Conclure** : la grandeur de départ, la masse, se lit sur l’axe horizontal.

::: resultat
La masse de clémentines achetée.
:::

::: attention Erreur fréquente
Placer le prix à l’horizontale parce qu’il est cité en premier : dans « le prix en fonction de la masse », c’est la grandeur citée après « en fonction de » qui va sur l’axe horizontal.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La facture du plombier",
        "partie": _P[0],
        "enonce": r"Un plombier facture $40$ € de déplacement, puis $35$ € par heure de travail : pour $t$ heures, le prix $P$ en euros est $P = 40 + 35t$. Lina affirme que pour $3$ heures de travail, il facture $145$ €.",
        "reponse": True,
        "explication": r"""1. **Remplacer la lettre** : pour $t = 3$, $P = 40 + 35 \times 3$ (figure).
2. **La multiplication d’abord** : $35 \times 3 = 105$, puis $40 + 105 = 145$.
3. **Conclure** : Lina a raison ; de la même façon, on obtient $75$ € pour $1$ h et $110$ € pour $2$ h.

::: resultat
Vrai : $40 + 35 \times 3 = 145$ €.
:::

::: attention Erreur fréquente
Additionner avant de multiplier : $(40 + 35) \times 3 = 225$ € est faux, car le déplacement n’est payé qu’une fois.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La fréquence cardiaque d’Elsa",
        "partie": _P[1],
        "enonce": r"La montre d’Elsa mesure sa fréquence cardiaque, en battements par minute, pendant un entraînement de $30$ min (figure). Quelle est sa fréquence cardiaque au bout de $5$ min ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["130"],
        "placeholder": "nombre",
        "unite": "battements par minute",
        "acceptees": ["130"],
        "refusees": ["5", "120", "140", "150"],
        "explication": r"""1. **Lire les graduations** : sur l’axe horizontal, une graduation vaut $5$ min ; sur l’axe vertical, une graduation vaut $10$ battements par minute (figure).
2. **Lire la valeur** : on part de $5$ min, on monte jusqu’à la courbe, puis on va horizontalement jusqu’à l’axe vertical.
3. **Compter les graduations** : on arrive une graduation au-dessus de $120$, soit $130$ battements par minute.

::: resultat
$130$ battements par minute
:::

::: attention Erreur fréquente
Lire une graduation comme si elle valait $20$ : entre les nombres $120$ et $140$ écrits sur l’axe, il y a une graduation intermédiaire, qui vaut $130$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Décrire l’entraînement",
        "partie": _P[1],
        "enonce": r"Sur le graphique de la fréquence cardiaque d’Elsa (figure), cocher toutes les affirmations justes.",
        "figure": "a3_enonce",
        "choix": [
            r"De $0$ à $10$ min, la fréquence cardiaque augmente.",
            r"De $10$ à $20$ min, la fréquence cardiaque diminue.",
            r"Le maximum de la fréquence cardiaque est $150$ battements par minute.",
            r"La fréquence cardiaque vaut $110$ battements par minute à un seul instant.",
            r"Le minimum de la fréquence cardiaque est atteint au départ.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Suivre le graphique de gauche à droite** : il monte de $0$ à $10$ min, il est horizontal de $10$ à $20$ min, puis il descend (figure).
2. **Maximum et minimum** : le point le plus haut est à $150$ battements par minute ; le plus bas est le départ, à $70$ battements par minute (à la fin, on lit $90$).
3. **Pour $110$ battements par minute** : la droite horizontale de $110$ coupe le graphique deux fois, pendant la montée et à $25$ min.

::: resultat
Vraies : la fréquence augmente de $0$ à $10$ min ; le maximum est $150$ battements par minute ; le minimum est atteint au départ.
:::

::: attention Erreur fréquente
Dire « diminue » pour la partie horizontale : de $10$ à $20$ min, la fréquence reste constante, égale à $150$ battements par minute.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Le vol en montgolfière",
        "partie": _P[1],
        "enonce": r"Le graphique donne l’altitude d’une montgolfière en fonction du temps (figure). Associer chaque question à sa réponse.",
        "figure": "a5_enonce",
        "gauche": [r"L’altitude au bout de $5$ min", r"L’altitude maximale", r"Les instants où l’altitude vaut $400$ m",
                   r"L’instant où la montgolfière se pose"],
        "droite": [r"$150$ m", r"$500$ m", r"$30$ min et $55$ min", r"$75$ min"],
        "explication": r"""1. **Lire les graduations** : sur l’axe horizontal, une graduation vaut $5$ min ; sur l’axe vertical, $50$ m (figure).
2. **Lire des valeurs** : au bout de $5$ min, la montgolfière est à $150$ m ; le point le plus haut donne le maximum, $500$ m ; elle se pose quand l’altitude revient à $0$ m, à $75$ min.
3. **Chercher pour quelle valeur** : la droite horizontale de $400$ m coupe le graphique deux fois, à $30$ min (elle monte) et à $55$ min (elle descend).

::: resultat
Altitude à $5$ min : $150$ m ; maximum : $500$ m ; $400$ m : à $30$ min et à $55$ min ; posée à $75$ min.
:::

::: attention Erreur fréquente
Ne donner qu’un seul instant pour $400$ m : la montgolfière passe à cette altitude en montant, puis en redescendant.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : construire, tableur, proportionnalité
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les places de cinéma",
        "partie": _P[2],
        "enonce": r"Au cinéma, une place coûte $8$ €. Pour construire le graphique du prix en fonction du nombre de places, on place le point qui correspond à $3$ places. Quel est ce point ?",
        "choix": [r"$(3\ ;\ 24)$", r"$(24\ ;\ 3)$", r"$(3\ ;\ 8)$", r"$(8\ ;\ 24)$"],
        "bonne": 0,
        "explication": r"""1. **Calculer le prix** : $3$ places coûtent $3 \times 8 = 24$ € (figure).
2. **L’ordre des coordonnées** : un point s’écrit (valeur de départ ; valeur obtenue) : le nombre de places d’abord, le prix ensuite.
3. **Conclure** : on place le point $(3\ ;\ 24)$ : $3$ sur l’axe horizontal, $24$ sur l’axe vertical.

::: resultat
$(3\ ;\ 24)$
:::

::: attention Erreur fréquente
Inverser les coordonnées : le point $(24\ ;\ 3)$ correspondrait à $24$ places pour $3$ €.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La recopie vers le bas",
        "partie": _P[3],
        "enonce": r"Dans un tableur, les cellules A2 à A6 contiennent les nombres $1$ à $5$. Hugo écrit la formule `=2*A2+7` dans la cellule B2, puis la recopie vers le bas jusqu’à la cellule B6. Il affirme que la cellule B6 contient encore la formule `=2*A2+7`.",
        "reponse": False,
        "explication": r"""1. **Ce que fait la recopie** : quand on recopie une formule vers le bas, le numéro de ligne des cellules qu’elle utilise change avec elle (figure).
2. **Ligne par ligne** : B3 contient `=2*A3+7`, B4 contient `=2*A4+7`, et ainsi de suite jusqu’à B6.
3. **Conclure** : B6 contient `=2*A6+7` et affiche $2 \times 5 + 7 = 17$ ; avec `=2*A2+7`, elle afficherait $9$, comme B2.

::: resultat
Faux : la cellule B6 contient `=2*A6+7`.
:::

::: attention Erreur fréquente
Croire que la recopie copie la formule à l’identique : toute la colonne B afficherait alors le même résultat.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’abonnement d’escalade",
        "partie": _P[3],
        "enonce": r"Une salle d’escalade fait payer $15$ € d’inscription, puis $6$ € par séance. Dans un tableur, la colonne A donne le nombre de séances et la cellule B2 contient la formule `=15+6*A2` (figure). Après recopie vers le bas, quel nombre affiche la cellule B5 ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["39"],
        "placeholder": "nombre affiché",
        "unite": "€",
        "acceptees": ["39"],
        "refusees": ["21", "84", "24", "45"],
        "explication": r"""1. **La formule de B5** : après recopie, B5 contient `=15+6*A5` ; elle utilise la cellule A5, qui contient $4$ (figure).
2. **Calculer** : $15 + 6 \times 4 = 15 + 24 = 39$.
3. **Contrôler** : $4$ séances coûtent $15$ € d’inscription et $4 \times 6 = 24$ € de séances, soit $39$ €.

::: resultat
$39$
:::

::: attention Erreur fréquente
Remplacer A5 par $5$, le numéro de la ligne : $15 + 6 \times 5 = 45$ est faux ; la cellule A5 contient $4$ séances.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le graphique de l’imprimante 3D",
        "partie": _P[2],
        "enonce": r"Une imprimante 3D fabrique une figurine ; le tableau donne la hauteur imprimée en fonction du temps (figure). Remettre dans l’ordre les étapes pour construire le graphique, puis l’utiliser.",
        "figure": "b4_enonce",
        "etapes": [
            r"Tracer les axes : le temps à l’horizontale, la hauteur à la verticale, avec $1$ graduation pour $5\text{ min}$ et $1$ graduation pour $4\text{ mm}.$",
            r"Placer les points du tableau : $(0\ ;\ 0)$, $(10\ ;\ 8)$, $(20\ ;\ 16)$ et $(30\ ;\ 24).$",
            r"Relier les points, car le temps prend toutes les valeurs de $0$ à $30\text{ min}.$",
            r"Lire la hauteur au bout de $25$ min : $h = 20\text{ mm}.$",
        ],
        "explication": r"""1. **Les axes d’abord** : le temps, grandeur de départ, à l’horizontale ; la hauteur à la verticale, avec une graduation régulière sur chaque axe (figure).
2. **Placer, puis relier** : on place les quatre points du tableau ; le temps peut prendre toutes les valeurs, $25$ min par exemple, donc on relie les points.
3. **Utiliser le graphique** : au bout de $25$ min, on lit $20$ mm ; contrôle : la hauteur augmente de $8$ mm en $10$ min, donc de $4$ mm en $5$ min, et $16 + 4 = 20$.

::: resultat
Les axes gradués, les points du tableau, la droite qui les relie, puis la lecture : $20$ mm au bout de $25$ min.
:::

::: attention Erreur fréquente
Placer les points avant d’avoir choisi les graduations : sans graduation régulière sur chaque axe, les points sont mal placés et la lecture est fausse.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois graphiques",
        "partie": _P[4],
        "enonce": r"Les trois graphiques (figure) donnent : le prix de cerises à $6$ € le kilogramme ; le prix au bowling, $3$ € de location de chaussures puis $4$ € par partie ; la distance de freinage d’une voiture en fonction de sa vitesse. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le prix des cerises est proportionnel à leur masse.",
            r"Le prix au bowling est proportionnel au nombre de parties, car ses points sont alignés.",
            r"La distance de freinage est proportionnelle à la vitesse, car sa courbe passe par l’origine.",
            r"$2$ kg de cerises coûtent $2$ fois plus cher que $1$ kg.",
            r"À $60$ km/h, la distance de freinage est $4$ fois plus grande qu’à $30$ km/h.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **La règle** : deux grandeurs sont proportionnelles quand leurs points sont alignés avec l’origine du repère (figure).
2. **Les cerises** : une droite qui passe par l’origine, donc proportionnalité ; $1$ kg coûte $6$ € et $2$ kg coûtent $12$ €, le double.
3. **Les deux autres** : au bowling, les points sont alignés mais pas avec l’origine ($7$ € pour $1$ partie, $11$ € pour $2$, et $11 \neq 2 \times 7$) ; le freinage donne une courbe : $5$ m à $30$ km/h, $20$ m à $60$ km/h, soit $4$ fois plus.

::: resultat
Vraies : le prix des cerises est proportionnel à leur masse ; $2$ kg coûtent $2$ fois plus cher que $1$ kg ; à $60$ km/h, la distance de freinage est $4$ fois plus grande qu’à $30$ km/h.
:::

::: attention Erreur fréquente
Se contenter d’un seul critère : des points alignés ne suffisent pas (bowling), passer par l’origine non plus (freinage) ; il faut une droite qui passe par l’origine.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Grandeurs et lectures graphiques",
        "intro": "Repérer la grandeur de départ, calculer avec une formule, lire un graphique dans les deux sens et décrire ses variations.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Construire, tableur et proportionnalité",
        "intro": "Placer des points, construire un graphique, utiliser un tableur et reconnaître la proportionnalité sur un graphique.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
