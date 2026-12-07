# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « La tension électrique » (PC 4e, notion 544).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
La maison de poupée de Jade : un bloc d'alimentation de 9 V (branché sur une prise de 230 V) alimente en dérivation
un plafonnier L1 marqué 9 V et une guirlande commandée par un interrupteur K : trois lampes identiques L2, L3, L4 en série.
Guirlande : 9 / 3 = 3 V par lampe ; L4 remplacée par une DEL (1,8 V) : (9 - 1,8) / 2 = 3,6 V ; L1 : 9 V (dérivation) ;
bloc de 6 V : plafonnier en sous-tension ; lampes marquées 1,5 V : 9 / 1,5 = 6 lampes en série.
Six parties du cours, dans l'ordre (P0, P1, P2, P2, P3, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La tension et sa mesure",
    "Quelques tensions particulières",
    "La loi d’additivité des tensions en série",
    "La loi d’égalité des tensions en dérivation",
    "Les tensions de la vie courante",
    "Adapter la tension",
]
_MESURE, _PARTIC, _SERIE, _DERIV, _VIE, _ADAPT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la maison de poupée de Jade",
    "intro": "Une épreuve en 8 questions : voltmètre, interrupteur, loi d’additivité, loi d’égalité, danger électrique et tension nominale.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Jade éclaire sa maison de poupée. Un bloc d’alimentation, branché sur une prise de courant de $230$ V, fournit une tension de $9$ V. Il alimente le circuit de la figure : un plafonnier $L_1$, marqué $9$ V, et une guirlande commandée par un interrupteur $K$, formée de trois lampes identiques $L_2$, $L_3$ et $L_4$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mesurer la tension du plafonnier",
            "partie": _MESURE,
            "enonce": r"Pour mesurer la tension aux bornes du plafonnier $L_1$, comment Jade doit-elle brancher le voltmètre ?",
            "choix": [
                r"En dérivation aux bornes de $L_1$, la borne V du côté de la borne $+$ du bloc.",
                r"En série avec $L_1$, la borne V du côté de la borne $+$ du bloc.",
                r"En dérivation aux bornes de $L_1$, la borne COM du côté de la borne $+$ du bloc.",
                r"En série avec $L_1$, la borne COM du côté de la borne $-$ du bloc.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le branchement** : un voltmètre se branche en dérivation, ses deux fils reliés aux deux bornes de $L_1$, sans ouvrir le circuit (figure).
2. **Les bornes** : la borne V est reliée du côté de la borne $+$ du bloc, la borne COM du côté de la borne $-$.
3. **La conclusion** : en dérivation aux bornes de $L_1$, borne V côté $+$ ; l’écran affiche alors une valeur positive.

::: resultat
En dérivation aux bornes de $L_1$, borne V du côté de la borne $+$.
:::

::: attention Erreur fréquente
Brancher le voltmètre en série, comme un ampèremètre : il empêcherait presque le courant de passer et le plafonnier s’éteindrait.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La tension de l’interrupteur",
            "partie": _PARTIC,
            "enonce": r"L’interrupteur $K$ est fermé et la guirlande brille. Un voltmètre branché aux bornes de $K$ indique $9$ V.",
            "reponse": False,
            "explication": r"""1. **L’interrupteur fermé** : il se comporte comme un fil de connexion (figure).
2. **La propriété** : la tension aux bornes d’un fil ou d’un interrupteur fermé est nulle.
3. **La conclusion** : le voltmètre indique $0$ V, pas $9$ V : l’affirmation est fausse.

::: resultat
Faux : $U_K = 0$ V.
:::

::: attention Erreur fréquente
Confondre interrupteur fermé et interrupteur ouvert : c’est ouvert, quand le courant ne passe plus, qu’on retrouve la tension du générateur à ses bornes.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La tension d’une lampe de la guirlande",
            "partie": _SERIE,
            "enonce": r"$K$ est fermé. Quelle est la tension aux bornes de chaque lampe de la guirlande, en volts ?",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "tension en V",
            "acceptees": ["3", "3,0"],
            "refusees": ["9", "27", "4,5", "0"],
            "explication": r"""1. **Le montage** : $L_2$, $L_3$ et $L_4$ sont en série ; la guirlande entière est branchée sur le bloc, elle a $9$ V à ses bornes (figure).
2. **La loi d’additivité** : $U_2 + U_3 + U_4 = 9$ V ; les trois lampes étant identiques, elles se partagent la tension à parts égales.
3. **Le calcul** : $9 \div 3 = 3$ V ; contrôle : $3 + 3 + 3 = 9$ V.

::: resultat
$3$ V aux bornes de chaque lampe.
:::

::: attention Erreur fréquente
Donner $9$ V à chaque lampe : ce sont les dipôles en dérivation qui ont la même tension ; en série, les tensions s’ajoutent.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La diode à la place de L4",
            "partie": _SERIE,
            "enonce": r"Jade remplace $L_4$ par une diode électroluminescente rouge, branchée dans le sens passant. Elle mesure $1{,}8$ V aux bornes de la diode. Quelle est maintenant la tension aux bornes de $L_2$, identique à $L_3$ ?",
            "choix": [
                r"$3{,}6$ V",
                r"$3$ V",
                r"$7{,}2$ V",
                r"$5{,}4$ V",
            ],
            "bonne": 0,
            "explication": r"""1. **La loi d’additivité** : la guirlande a toujours $9$ V à ses bornes, donc $U_2 + U_3 + 1{,}8 = 9$ (figure).
2. **Les deux lampes** : $U_2 + U_3 = 9 - 1{,}8 = 7{,}2$ V, partagés à parts égales entre deux lampes identiques.
3. **Le calcul** : $U_2 = 7{,}2 \div 2 = 3{,}6$ V ; contrôle : $3{,}6 + 3{,}6 + 1{,}8 = 9$ V.

::: resultat
$U_2 = 3{,}6$ V
:::

::: attention Erreur fréquente
Garder $3$ V par lampe : la diode n’a pas la même tension qu’une lampe ; il faut refaire le bilan $U_2 + U_3 + U_{\text{diode}} = 9$ V.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La tension du plafonnier",
            "partie": _DERIV,
            "enonce": r"Quelle est la tension aux bornes du plafonnier $L_1$ ?",
            "choix": [
                r"$9$ V : il est en dérivation avec la guirlande, sur le bloc.",
                r"$3$ V, comme chaque lampe de la guirlande.",
                r"$4{,}5$ V, car la tension se partage entre les deux branches.",
                r"$0$ V, car il est branché sur un nœud.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le montage** : $L_1$ et la guirlande sont branchés entre les deux mêmes nœuds, reliés au bloc : ils sont en dérivation (figure).
2. **La loi d’égalité** : les dipôles en dérivation ont la même tension que le générateur : $U_1 = U_{\text{guirlande}} = 9$ V.
3. **La conclusion** : le plafonnier a $9$ V à ses bornes, sa tension nominale : il brille normalement.

::: resultat
$U_1 = 9$ V
:::

::: attention Erreur fréquente
Partager la tension entre les branches comme en série : en dérivation, chaque branche reçoit la tension entière du générateur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le bloc et la prise",
            "partie": _VIE,
            "enonce": r"Le bloc d’alimentation est branché sur une prise de $230$ V et fournit $9$ V à la maison de poupée. Cocher toutes les affirmations justes.",
            "choix": [
                r"Une tension de $9$ V ne présente pas de danger pour le corps humain.",
                r"Une tension de quelques dizaines de volts peut déjà être dangereuse.",
                r"Brancher la maison de poupée directement sur la prise ne changerait rien : ses lampes recevraient toujours $9$ V.",
                r"On n’introduit jamais un objet dans une prise : $230$ V peut provoquer une électrocution.",
                r"$230$ V, c’est $23$ kV.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le danger** : une tension supérieure à quelques dizaines de volts peut être dangereuse ; $9$ V ne l’est pas, $230$ V peut électrocuter (figure).
2. **La prise** : elle fournit $230$ V ; branchées directement dessus, les lampes recevraient $230$ V et non $9$ V : elles grilleraient aussitôt.
3. **La conversion** : $1$ kV $= 1~000$ V, donc $230$ V $= 230 \div 1~000 = 0{,}23$ kV, et non $23$ kV.

::: resultat
Vraies : $9$ V est sans danger ; quelques dizaines de volts peuvent être dangereux ; jamais d’objet dans une prise.
:::

::: attention Erreur fréquente
Diviser par $10$ au lieu de $1~000$ pour passer aux kilovolts : $230$ V $= 0{,}23$ kV.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un bloc de 6 V",
            "partie": _ADAPT,
            "enonce": r"Jade remplace le bloc de $9$ V par un bloc de $6$ V. Comment brille le plafonnier $L_1$, marqué $9$ V ?",
            "choix": [
                r"Faiblement : il est en sous-tension.",
                r"Normalement : il reçoit sa tension nominale.",
                r"Très fort, puis il risque de griller : il est en surtension.",
                r"Il reste éteint : une lampe ne brille qu’avec exactement sa tension nominale.",
            ],
            "bonne": 0,
            "explication": r"""1. **La tension reçue** : en dérivation sur le bloc, $L_1$ reçoit maintenant $6$ V (figure).
2. **La comparaison** : $6$ V $< 9$ V, la tension nominale inscrite sur le plafonnier : il est en sous-tension.
3. **La conclusion** : il brille, mais faiblement ; il faut un générateur de $9$ V pour qu’il brille normalement.

::: resultat
Il brille faiblement : sous-tension.
:::

::: attention Erreur fréquente
Croire qu’une lampe en sous-tension reste complètement éteinte : elle brille moins, d’autant moins que la tension est faible.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une seconde guirlande",
            "partie": _ADAPT,
            "enonce": r"De nouveau avec le bloc de $9$ V, Jade veut ajouter, en dérivation, une seconde guirlande de lampes identiques marquées $1{,}5$ V, branchées en série. Combien de lampes doit-elle mettre pour qu’elles brillent normalement ?",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "nombre de lampes",
            "acceptees": ["6"],
            "refusees": ["9", "3", "13,5", "1"],
            "explication": r"""1. **La tension de la guirlande** : en dérivation sur le bloc, elle reçoit $9$ V (figure).
2. **Le fonctionnement normal** : chaque lampe doit recevoir sa tension nominale, $1{,}5$ V ; en série, les tensions s’ajoutent : $n \times 1{,}5 = 9$.
3. **Le calcul** : $n = 9 \div 1{,}5 = 6$ lampes ; contrôle : $6 \times 1{,}5 = 9$ V.

::: resultat
$6$ lampes
:::

::: attention Erreur fréquente
Multiplier $9 \times 1{,}5$ ($13{,}5$) : on cherche combien de fois $1{,}5$ V « tient » dans $9$ V, donc une division.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
