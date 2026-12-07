# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « La résistance électrique et la loi d'Ohm » (PC 4e, notion 545).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
La veilleuse de Malo : une DEL rouge en série avec une résistance de protection R, sur une pile de 9,0 V.
R plus grande : I plus petite ; ohmmètre calibre 2 kΩ, 0,360 → 360 Ω ; DEL sans résistance : elle grille ;
caractéristique (5 mA ; 1,8 V), lecture à 10 mA : 3,6 V ; DEL sous 1,8 V : U_R = 7,2 V, I = 7,2 / 360 = 20 mA ;
DEL bleue 3,0 V ; 15 mA : R = 6,0 / 0,015 = 400 Ω ; lampe « 6,0 V ; 0,30 A » : R = 3,0 / 0,30 = 10 Ω ; effet Joule.
Six parties du cours, dans l'ordre (P0, P1, P2, P3, P4, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le rôle d’une résistance",
    "L’ohm et l’ohmmètre",
    "Protéger une diode électroluminescente",
    "La caractéristique d’une résistance",
    "La loi d’Ohm",
    "Des résistances utiles au quotidien",
]
_ROLE, _OHM, _DEL, _CARAC, _LOI, _QUOTI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la veilleuse de Malo",
    "intro": "Une épreuve en 8 questions : rôle d’une résistance, ohmmètre, protection d’une DEL, caractéristique, loi d’Ohm et effet Joule.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Malo fabrique une veilleuse pour la chambre de sa petite sœur : une diode électroluminescente (DEL) rouge, branchée en série avec une résistance de protection $R$, est alimentée par une pile de $9{,}0$ V (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une résistance plus grande",
            "partie": _ROLE,
            "enonce": r"Malo remplace la résistance $R$ par une résistance de valeur plus grande, sans rien changer d’autre. Que devient l’intensité du courant dans la DEL ?",
            "choix": [
                r"Elle diminue : la DEL brille moins.",
                r"Elle augmente : la DEL brille davantage.",
                r"Elle ne change pas : seule la pile fixe l’intensité.",
                r"Elle devient nulle : une résistance arrête le courant.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le rôle d’une résistance** : elle s’oppose au passage du courant ; dans un circuit en série, elle diminue l’intensité (figure).
2. **Une résistance plus grande** : elle s’oppose davantage au courant ; l’intensité, la même dans tout le circuit en série, diminue.
3. **La conséquence** : la DEL est traversée par un courant plus faible ; elle brille moins, mais elle brille encore.

::: resultat
L’intensité diminue : la DEL brille moins.
:::

::: attention Erreur fréquente
Croire qu’une résistance coupe le courant : elle le freine seulement ; seul un circuit ouvert l’arrête.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La mesure à l’ohmmètre",
            "partie": _OHM,
            "enonce": r"Malo retire la résistance du circuit et la mesure avec un multimètre réglé en ohmmètre, sur le calibre $2$ k$\Omega$ (figure). L’écran affiche $0{,}360$ : la résistance vaut $360~\Omega$.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **La lecture** : sur le calibre $2$ k$\Omega$, la valeur affichée est en kiloohms : $R = 0{,}360$ k$\Omega$ (figure).
2. **La conversion** : $1$ k$\Omega = 1~000~\Omega$, donc $R = 0{,}360 \times 1~000 = 360~\Omega$.
3. **La conclusion** : l’affirmation est vraie ; Malo a bien fait la mesure hors du circuit.

::: resultat
Vrai : $R = 360~\Omega$.
:::

::: attention Erreur fréquente
Lire $0{,}360~\Omega$ en oubliant l’unité du calibre : sur un calibre en kiloohms, l’affichage est en kiloohms.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Supprimer la résistance ?",
            "partie": _DEL,
            "enonce": r"Pour gagner de la place, le frère de Malo propose de supprimer la résistance et de brancher la DEL directement sur la pile de $9{,}0$ V. Que va-t-il se passer ?",
            "choix": [
                r"La DEL, traversée par un courant trop intense, va griller.",
                r"La DEL va briller normalement : la résistance ne servait à rien.",
                r"La DEL ne va pas s’allumer : sans résistance, le circuit est ouvert.",
                r"La DEL va briller plus faiblement qu’avec la résistance.",
            ],
            "bonne": 0,
            "explication": r"""1. **La DEL** : c’est un composant fragile ; traversée par un courant trop intense, elle est détruite (figure).
2. **Le rôle de $R$** : la résistance de protection, branchée en série, limite l’intensité du courant qui traverse la DEL.
3. **Sans résistance** : plus rien ne limite le courant ; la DEL, branchée seule sur $9{,}0$ V, grille aussitôt.

::: resultat
La DEL grille : il faut toujours la protéger par une résistance en série.
:::

::: attention Erreur fréquente
Penser que la résistance « gaspille » de la tension et qu’on peut s’en passer : sans elle, la DEL est détruite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire la caractéristique",
            "partie": _CARAC,
            "enonce": r"Pour vérifier sa résistance, Malo la branche sur un générateur réglable et trace sa caractéristique (figure). Quelle tension mesure-t-il à ses bornes pour une intensité de $10$ mA ?",
            "figure": "x4_enonce",
            "choix": [
                r"$3{,}6$ V",
                r"$10$ V",
                r"$1{,}8$ V",
                r"$36$ V",
            ],
            "bonne": 0,
            "explication": r"""1. **La lecture** : on part de $10$ mA sur l’axe horizontal, on monte jusqu’à la droite, puis on se déplace horizontalement jusqu’à l’axe vertical (figure).
2. **La valeur lue** : on arrive à $3{,}6$ V.
3. **Le contrôle** : la caractéristique est une droite passant par l’origine ; $5$ mA donne $1{,}8$ V, donc le double, $10$ mA, donne le double : $3{,}6$ V.

::: resultat
$U = 3{,}6$ V
:::

::: attention Erreur fréquente
Recopier le nombre de l’intensité ($10$ V) ou lire le mauvais axe : $I$ est en abscisse, $U$ en ordonnée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le courant de la veilleuse",
            "partie": _LOI,
            "enonce": r"Dans la veilleuse, la DEL fonctionne sous $1{,}8$ V : la tension aux bornes de la résistance de $360~\Omega$ vaut donc $9{,}0 - 1{,}8 = 7{,}2$ V. Quelle est, en milliampères, l’intensité du courant qui traverse la résistance (et la DEL) ?",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "intensité en mA",
            "acceptees": ["20", "20,0"],
            "refusees": ["2592", "50", "0,02", "0,05"],
            "explication": r"""1. **La loi d’Ohm** : pour la résistance, $U = R \times I$, donc $I = U \div R$ (figure).
2. **Le calcul** : $I = 7{,}2 \div 360 = 0{,}020$ A.
3. **La conversion** : $0{,}020 \times 1~000 = 20$, donc $I = 20$ mA ; en série, la DEL est traversée par le même courant.

::: resultat
$I = 20$ mA
:::

::: attention Erreur fréquente
Calculer $360 \div 7{,}2$ ($50$) ou $360 \times 7{,}2$ : l’intensité s’obtient en divisant la tension par la résistance.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une DEL bleue",
            "partie": _LOI,
            "enonce": r"Malo veut remplacer la DEL rouge par une DEL bleue, qui fonctionne sous $3{,}0$ V, traversée par un courant de $15$ mA. Il garde la pile de $9{,}0$ V. Quelle résistance de protection, en ohms, doit-il choisir ?",
            "nature": "nombre",
            "reponses": ["400"],
            "placeholder": "résistance en Ω",
            "acceptees": ["400"],
            "refusees": ["600", "200", "0,4", "90"],
            "explication": r"""1. **La tension de la résistance** : en série, les tensions s’ajoutent ; la résistance reçoit $U_R = 9{,}0 - 3{,}0 = 6{,}0$ V (figure).
2. **La conversion** : $I = 15$ mA $= 0{,}015$ A, la même dans la DEL et dans la résistance.
3. **La loi d’Ohm** : $R = U_R \div I = 6{,}0 \div 0{,}015 = 400~\Omega$.

::: resultat
$R = 400~\Omega$
:::

::: attention Erreur fréquente
Diviser la tension de la pile ($9{,}0 \div 0{,}015 = 600~\Omega$) : la résistance ne reçoit que la tension que la DEL lui laisse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La lampe de lecture",
            "partie": _QUOTI,
            "enonce": r"Malo ajoute une petite lampe de lecture, marquée « $6{,}0$ V ; $0{,}30$ A », qu’il veut faire fonctionner normalement avec la même pile de $9{,}0$ V. Il la branche en série avec une résistance (figure). Quelle valeur doit avoir cette résistance ?",
            "figure": "x7_enonce",
            "choix": [
                r"$10~\Omega$",
                r"$30~\Omega$",
                r"$20~\Omega$",
                r"$0{,}1~\Omega$",
            ],
            "bonne": 0,
            "explication": r"""1. **La tension de la résistance** : pour fonctionner normalement, la lampe doit recevoir $6{,}0$ V ; la résistance reçoit le reste : $9{,}0 - 6{,}0 = 3{,}0$ V (figure).
2. **L’intensité** : en série, la résistance est traversée par le courant de la lampe, $0{,}30$ A.
3. **La loi d’Ohm** : $R = 3{,}0 \div 0{,}30 = 10~\Omega$.

::: resultat
$R = 10~\Omega$
:::

::: attention Erreur fréquente
Diviser la tension de la pile ($9{,}0 \div 0{,}30 = 30~\Omega$) ou celle de la lampe ($6{,}0 \div 0{,}30 = 20~\Omega$) : on applique la loi d’Ohm à la résistance, avec sa propre tension.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La lampe et sa résistance",
            "partie": _QUOTI,
            "enonce": r"Malo branche la lampe de lecture en série avec la résistance de $10~\Omega$ sur la pile de $9{,}0$ V. Cocher toutes les affirmations justes.",
            "choix": [
                r"Un fil de connexion très fin, traversé par un courant trop intense, ne chauffe pas.",
                r"Sans la résistance, la lampe recevrait $9{,}0$ V et risquerait de griller.",
                r"La résistance chauffe un peu quand le courant la traverse : c’est l’effet Joule.",
                r"Placer la résistance avant ou après la lampe ne change pas l’éclat de la lampe.",
                r"La loi d’Ohm s’applique aussi à la lampe, comme à la résistance.",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **L’effet Joule** : toute résistance traversée par un courant chauffe ; un fil trop fin parcouru par un courant trop intense chauffe aussi, et peut provoquer un incendie (figure).
2. **La protection et la place** : sans résistance, la lampe recevrait $9{,}0$ V au lieu de $6{,}0$ V et risquerait de griller ; en série, l’intensité est la même partout, donc la place de la résistance ne compte pas.
3. **La loi d’Ohm** : elle ne vaut que pour les résistances ; le filament de la lampe chauffe et sa résistance change.

::: resultat
Vraies : sans la résistance, la lampe risquerait de griller ; la résistance chauffe (effet Joule) ; sa place ne change pas l’éclat.
:::

::: attention Erreur fréquente
Appliquer la loi d’Ohm à la lampe : sa caractéristique n’est pas une droite passant par l’origine.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
