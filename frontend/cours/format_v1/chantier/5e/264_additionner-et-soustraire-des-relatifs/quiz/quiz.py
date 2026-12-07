# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner et soustraire des relatifs » (5e, notion 264).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (déplacements sur une droite graduée, tableaux de contrôle, étapes d'un calcul,
niveau d'un lac, thermomètre, altitudes d'un spéléologue, l'immeuble de l'épreuve).
Vérifications : verif_quiz.py (sommes, différences, termes manquants, écritures simplifiées, variations et écarts
recalculés en fractions exactes ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à IV du cours (cours_259.txt) ; quiz _P[0:2] et _P[2:4].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_264", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 264,
    "titre": "Additionner et soustraire des relatifs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : additionner, soustraire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux nombres négatifs",
        "partie": _P[0],
        "enonce": r"Calculer $(-8) + (-5)$.",
        "choix": [r"$-13$", r"$13$", r"$-3$", r"$3$"],
        "bonne": 0,
        "explication": r"""1. **Les signes** : $-8$ et $-5$ sont tous les deux négatifs (figure).
2. **Même signe** : on additionne les distances à zéro, $8 + 5 = 13$, et on garde le signe $-$.
3. **Le résultat** : $(-8) + (-5) = -13$ ; sur la droite graduée, on part de $-8$ et on recule encore de $5$.

::: resultat
$(-8) + (-5) = -13$
:::

::: attention Erreur fréquente
Répondre $13$ « car deux signes moins donnent plus » : dans une addition, deux négatifs donnent un négatif.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux signes contraires",
        "partie": _P[0],
        "enonce": r"$(+4{,}5) + (-7) = -2{,}5$",
        "reponse": True,
        "explication": r"""1. **Les signes** : $+4{,}5$ et $-7$ sont de signes contraires (figure).
2. **Les distances à zéro** : on soustrait la plus petite de la plus grande : $7 - 4{,}5 = 2{,}5$.
3. **Le signe** : $-7$ est le plus éloigné de zéro, la somme est négative : $(+4{,}5) + (-7) = -2{,}5$ ; l’affirmation est vraie.

::: resultat
Vrai : $(+4{,}5) + (-7) = -2{,}5$.
:::

::: attention Erreur fréquente
Prendre le signe du premier terme et répondre $+2{,}5$ : c’est le nombre le plus éloigné de zéro qui donne le signe.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Soustraire un négatif",
        "partie": _P[1],
        "enonce": r"Calculer $-6 - (-13)$.",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "résultat",
        "acceptees": ["7", "+7"],
        "refusees": ["-19", "-7", "19"],
        "explication": r"""1. **Ajouter l’opposé** : l’opposé de $-13$ est $13$, donc $-6 - (-13) = -6 + 13$ (figure).
2. **Les signes contraires** : $13 - 6 = 7$.
3. **Le signe** : $13$ est le plus éloigné de zéro, le résultat est positif : $-6 + 13 = 7$.

::: resultat
$-6 - (-13) = 7$
:::

::: attention Erreur fréquente
Ne changer qu’un signe et calculer $-6 - 13 = -19$ : on change l’opération **et** le signe du nombre soustrait.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une soustraction décimale",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes du calcul de $3{,}2 - 8{,}5$.",
        "etapes": [
            r"Soustraire, c’est ajouter l’opposé : $3{,}2 - 8{,}5 = 3{,}2 + (-8{,}5).$",
            r"Signes contraires : on soustrait les distances à zéro, $8{,}5 - 3{,}2 = 5{,}3.$",
            r"Le plus éloigné de zéro est $-8{,}5$ : le résultat est négatif, $3{,}2 - 8{,}5 = -5{,}3.$",
            r"Vérifier en ajoutant le nombre soustrait : $-5{,}3 + 8{,}5 = 3{,}2.$",
        ],
        "explication": r"""1. **Transformer** : soustraire $8{,}5$, c’est ajouter $-8{,}5$ : $3{,}2 + (-8{,}5)$ (figure).
2. **Calculer** : signes contraires, $8{,}5 - 3{,}2 = 5{,}3$, avec le signe de $-8{,}5$ : $-5{,}3$.
3. **Vérifier** : $-5{,}3 + 8{,}5 = 3{,}2$ : on retrouve le premier terme.

::: resultat
$3{,}2 - 8{,}5 = -5{,}3$
:::

::: attention Erreur fréquente
Écrire $5{,}3$ sans signe : $3{,}2$ moins un nombre plus grand donne un résultat négatif.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Termes manquants et soustractions",
        "partie": _P[1],
        "enonce": r"Cocher toutes les affirmations justes.",
        "choix": [
            r"Dans $\ldots + (-6) = 4$, le nombre manquant est $10$.",
            r"$-9 - (-9) = -18$",
            r"$0 - (-5{,}5) = 5{,}5$",
            r"Dans $\ldots - 7 = -2$, le nombre manquant est $-9$.",
            r"$-1{,}5 - 2{,}5 = -4$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les termes manquants** : $4 - (-6) = 10$, et $10 + (-6) = 4$ ; dans l’autre, on ajoute $7$ : $-2 + 7 = 5$, pas $-9$ (figure).
2. **Soustraire un négatif** : $-9 - (-9) = -9 + 9 = 0$, pas $-18$ ; $0 - (-5{,}5) = 0 + 5{,}5 = 5{,}5$.
3. **Soustraire un positif** : $-1{,}5 - 2{,}5 = -1{,}5 + (-2{,}5) = -4$.

::: resultat
Vraies : le nombre manquant $10$ dans $\ldots + (-6) = 4$ ; $0 - (-5{,}5) = 5{,}5$ ; $-1{,}5 - 2{,}5 = -4$.
:::

::: attention Erreur fréquente
Chercher le nombre dont on a retiré $7$ en calculant $-2 - 7 = -9$ : pour le retrouver, on ajoute $7$ ; contrôle : $5 - 7 = -2$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : somme algébrique, variation et écart
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Écritures simplifiées",
        "partie": _P[2],
        "enonce": r"Associer chaque somme à son écriture simplifiée.",
        "gauche": [r"$(+3) - (-8)$", r"$(-3) + (+8)$", r"$(-3) - (+8)$", r"$(+3) + (-8)$"],
        "droite": [r"$3 + 8$", r"$-3 + 8$", r"$-3 - 8$", r"$3 - 8$"],
        "explication": r"""1. **Deux signes pareils** donnent un seul signe $+$ : « $-\,(-8)$ » et « $+\,(+8)$ » deviennent « $+\,8$ » (figure).
2. **Deux signes différents** donnent un seul signe $-$ : « $-\,(+8)$ » et « $+\,(-8)$ » deviennent « $-\,8$ ».
3. **Le premier terme** perd ses parenthèses : $(+3)$ s’écrit $3$ et $(-3)$ s’écrit $-3$.

::: resultat
$(+3) - (-8) = 3 + 8$ ; $(-3) + (+8) = -3 + 8$ ; $(-3) - (+8) = -3 - 8$ ; $(+3) + (-8) = 3 - 8$.
:::

::: attention Erreur fréquente
Écrire $3 - 8$ comme écriture simplifiée de $(+3) - (-8)$ : soustraire $-8$, c’est ajouter $8$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le niveau d’un lac",
        "partie": _P[3],
        "enonce": r"Par rapport à son niveau habituel, le niveau d’un lac de barrage passe de $-3$ m à $-8$ m. La variation est de $+5$ m.",
        "reponse": False,
        "explication": r"""1. **La formule** : variation $=$ valeur finale $-$ valeur initiale (figure).
2. **Le calcul** : $-8 - (-3) = -8 + 3 = -5$.
3. **Le sens** : la variation est négative, le niveau baisse de $5$ m : l’affirmation est fausse.

::: resultat
Faux : la variation est de $-5$ m (une baisse).
:::

::: attention Erreur fréquente
Calculer initiale moins finale, $-3 - (-8) = 5$ : une variation se calcule toujours en partant de la valeur finale.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une parenthèse d’abord",
        "partie": _P[2],
        "enonce": r"Calculer $A = 7 - (2 - 9) + (-4)$.",
        "nature": "nombre",
        "reponses": ["10"],
        "placeholder": "A",
        "acceptees": ["10", "+10"],
        "refusees": ["-8", "-4", "18"],
        "explication": r"""1. **La parenthèse d’abord** : $2 - 9 = -7$ (figure).
2. **L’écriture simplifiée** : $A = 7 - (-7) + (-4) = 7 + 7 - 4$.
3. **Le calcul** : $A = 14 - 4 = 10$.

::: resultat
$A = 10$
:::

::: attention Erreur fréquente
Enlever la parenthèse sans changer les signes, $7 - 2 - 9 - 4 = -8$ : le signe $-$ devant la parenthèse porte sur tout son contenu.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’écart de température",
        "partie": _P[3],
        "enonce": r"Un matin d’hiver, il fait $-13{,}5$ °C à Moscou et $2{,}5$ °C à Lisbonne. Quel est l’écart entre ces deux températures ?",
        "choix": [r"$16$ °C", r"$11$ °C", r"$-16$ °C", r"$-11$ °C"],
        "bonne": 0,
        "explication": r"""1. **L’écart** : le plus grand moins le plus petit (figure).
2. **Le calcul** : $2{,}5 - (-13{,}5) = 2{,}5 + 13{,}5 = 16$.
3. **Le contrôle** : un écart est toujours positif : il vaut $16$ °C.

::: resultat
$16$ °C
:::

::: attention Erreur fréquente
Calculer $13{,}5 - 2{,}5 = 11$ : soustraire $-13{,}5$, c’est ajouter $13{,}5$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le spéléologue",
        "partie": _P[3],
        "enonce": r"L’altitude d’un spéléologue est mesurée par rapport à l’entrée d’un gouffre (altitude $0$). Il est à $-45$ m, remonte de $15$ m, puis descend de $40$ m. Cocher toutes les affirmations justes.",
        "choix": [
            r"Après la remontée, il est à $-30$ m.",
            r"Il termine à $-70$ m.",
            r"La variation totale de son altitude est $+25$ m.",
            r"L’écart entre sa position la plus haute et sa position la plus basse est $100$ m.",
            r"La variation totale vaut $15 - 40 = -25$ m.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les altitudes successives** : $-45 + 15 = -30$, puis $-30 - 40 = -70$ (figure).
2. **La variation totale** : $-70 - (-45) = -70 + 45 = -25$, comme $15 - 40 = -25$ : une baisse de $25$ m, pas une hausse.
3. **L’écart** : entre la plus haute, $-30$, et la plus basse, $-70$ : $-30 - (-70) = -30 + 70 = 40$ m, pas $100$.

::: resultat
Vraies : il est à $-30$ m après la remontée ; il termine à $-70$ m ; la variation totale vaut $15 - 40 = -25$ m.
:::

::: attention Erreur fréquente
Ajouter les distances à zéro, $30 + 70 = 100$ : les deux altitudes sont négatives, l’écart est leur différence, $-30 - (-70) = 40$ m.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Additionner et soustraire",
        "intro": "Additionner deux relatifs, soustraire en ajoutant l’opposé, trouver un terme manquant.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Sommes algébriques, variations et écarts",
        "intro": "Écriture simplifiée, parenthèses, variation d’une grandeur et écart entre deux nombres.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
