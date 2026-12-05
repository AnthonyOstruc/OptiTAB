# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Circuits électriques : intensité et tension » (PC 3e, notion 528).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le robot de Lina : batterie de 7,2 V ; en dérivation, deux moteurs (0,37 A chacun) et une branche témoin
(résistance de protection + DEL rouge en série, 14 mA, 1,9 V aux bornes de la DEL) ; interrupteur général K
dans la branche principale. Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le circuit électrique",
    "Circuits en série et en dérivation",
    "L’intensité du courant électrique",
    "La loi des nœuds",
    "La tension électrique",
    "Les dangers du courant électrique",
]
_CIRC, _MONT, _INT, _NOEUDS, _TENS, _DANG = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le robot de Lina",
    "intro": "Une épreuve en 8 questions : sens passant d’une DEL, branches en dérivation, choix d’un calibre, loi des nœuds, tensions, sécurité et choix d’un fusible.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour un concours de robotique, Lina construit un robot. Sa batterie de $7{,}2$ V alimente, en dérivation, le moteur gauche $M_1$, le moteur droit $M_2$ et une branche « témoin » formée d’une résistance de protection $R$ et d’une DEL rouge en série. L’interrupteur général $K$ est placé dans la branche principale (figure). Robot en marche, $K$ fermé : chaque moteur est parcouru par un courant de $0{,}37$ A, la branche témoin par un courant de $14$ mA, et la tension aux bornes de la DEL allumée vaut $1{,}9$ V.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La DEL retournée",
            "partie": _CIRC,
            "enonce": r"Lina retourne la DEL du témoin dans le circuit. Comment se comporte-t-elle ?",
            "choix": [
                r"Elle reste éteinte : elle ne laisse pas passer le courant dans ce sens.",
                r"Elle éclaire normalement : une DEL fonctionne dans les deux sens.",
                r"Elle éclaire plus fort qu’avant.",
                r"Elle provoque un court-circuit de la batterie.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le sens passant** : une DEL ne laisse passer le courant que dans le sens de la pointe du triangle de son symbole (figure).
2. **Retournée** : la pointe est maintenant opposée au sens du courant, qui sort par la borne $+$ de la batterie ; la DEL bloque le courant.
3. **Conséquence** : la branche témoin est ouverte et la DEL reste éteinte ; les moteurs, dans d’autres branches, ne sont pas concernés.

::: resultat
La DEL retournée reste éteinte : elle bloque le courant.
:::

::: attention Erreur fréquente
Croire qu’une DEL fonctionne comme une lampe, dans les deux sens : branchée à l’envers, elle reste éteinte.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un fil débranché",
            "partie": _MONT,
            "enonce": r"Affirmation : « Si un fil de la branche du moteur gauche $M_1$ se débranche, le moteur droit $M_2$ continue de tourner. »",
            "reponse": True,
            "explication": r"""1. **Le montage** : $M_1$, $M_2$ et la branche témoin sont en dérivation ; chaque branche forme sa propre boucle avec la batterie (figure).
2. **Le fil débranché** : seule la boucle de $M_1$ est ouverte ; $M_1$ s’arrête.
3. **Pour $M_2$** : sa boucle (batterie, $K$, $M_2$) reste fermée, il continue de tourner ; l’affirmation est vraie.

::: resultat
Vrai : en dérivation, les branches sont indépendantes ; $M_2$ continue de tourner.
:::

::: attention Erreur fréquente
Raisonner comme en série (« un fil débranché, tout s’arrête ») : ici, seule la branche où se trouve la coupure ne fonctionne plus.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le bon calibre",
            "partie": _INT,
            "enonce": r"Lina veut mesurer précisément l’intensité dans la branche témoin, environ $14$ mA. Son multimètre possède les calibres $10$ A, $200$ mA et $20$ mA. Quel calibre doit-elle garder pour la mesure ?",
            "choix": [
                r"$20$ mA",
                r"$200$ mA",
                r"$10$ A",
                r"N’importe lequel : l’affichage est le même.",
            ],
            "bonne": 0,
            "explication": r"""1. **La règle** : on commence par le plus grand calibre, puis on garde le plus petit calibre supérieur à la valeur mesurée (figure).
2. **Comparer** : $14$ mA est plus petit que $20$ mA, que $200$ mA et que $10$ A $= 10\,000$ mA : les trois calibres conviennent.
3. **Choisir** : le plus petit, $20$ mA, affiche le plus de chiffres ; c’est la mesure la plus précise.

::: resultat
Le calibre $20$ mA.
:::

::: attention Erreur fréquente
Garder le calibre $10$ A « par sécurité » : il convient pour commencer, mais il affiche trop peu de chiffres pour une mesure précise.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’intensité délivrée par la batterie",
            "partie": _NOEUDS,
            "enonce": r"Calculer l’intensité $I$ du courant dans la branche principale, en A.",
            "nature": "nombre",
            "reponses": ["0,754"],
            "acceptees": ["0,754"],
            "refusees": ["14,74", "0,74", "0,384"],
            "placeholder": "intensité en A",
            "explication": r"""1. **Les mêmes unités** : $14$ mA $= 0{,}014$ A (figure).
2. **La loi des nœuds** : l’intensité dans la branche principale est la somme des intensités des trois branches : $I = I_{M_1} + I_{M_2} + I_{\text{témoin}}$.
3. **Calculer** : $I = 0{,}37 + 0{,}37 + 0{,}014 = 0{,}754$ A.

::: resultat
L’intensité dans la branche principale vaut $0{,}754$ A.
:::

::: attention Erreur fréquente
Additionner $14$ sans convertir ($0{,}37 + 0{,}37 + 14 = 14{,}74$) : les intensités doivent être dans la même unité.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La tension d’un moteur",
            "partie": _TENS,
            "enonce": r"Quelle est la tension aux bornes du moteur $M_2$ ?",
            "choix": [
                r"$7{,}2$ V",
                r"$3{,}6$ V",
                r"$2{,}4$ V",
                r"$0$ V",
            ],
            "bonne": 0,
            "explication": r"""1. **Le montage** : $M_2$ est branché en dérivation, entre les deux nœuds reliés aux bornes de la batterie (figure).
2. **L’interrupteur fermé** : la tension aux bornes de $K$ fermé est nulle ; les nœuds reçoivent donc les $7{,}2$ V de la batterie.
3. **La loi** : en dérivation, chaque branche a la même tension à ses bornes : $U_{M_2} = 7{,}2$ V.

::: resultat
La tension aux bornes de $M_2$ vaut $7{,}2$ V.
:::

::: attention Erreur fréquente
Partager la tension entre les branches ($7{,}2 \div 2 = 3{,}6$ V ou $7{,}2 \div 3 = 2{,}4$ V) : ce partage n’existe qu’en série ; en dérivation, chaque branche reçoit toute la tension.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La résistance de protection",
            "partie": _TENS,
            "enonce": r"Dans la branche témoin, calculer la tension $U_R$ aux bornes de la résistance de protection, en V.",
            "nature": "nombre",
            "reponses": ["5,3"],
            "acceptees": ["5,3"],
            "refusees": ["9,1", "1,9", "7,2"],
            "placeholder": "tension en V",
            "explication": r"""1. **La tension de la branche** : la branche témoin est en dérivation ; la tension à ses bornes vaut $7{,}2$ V (figure).
2. **L’additivité** : dans cette branche, $R$ et la DEL sont en série : $7{,}2 = U_R + U_{\text{DEL}}$.
3. **Calculer** : $U_R = 7{,}2 - 1{,}9 = 5{,}3$ V.

::: resultat
La tension aux bornes de la résistance vaut $5{,}3$ V.
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire ($7{,}2 + 1{,}9 = 9{,}1$ V) : la tension d’un récepteur ne peut pas dépasser celle de la branche qui le contient.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Recharger en sécurité",
            "partie": _DANG,
            "enonce": r"Lina recharge la batterie avec un chargeur branché sur une prise de $230$ V. Cocher les affirmations justes.",
            "choix": [
                r"Toucher les deux bornes de la batterie de $7{,}2$ V avec les mains sèches est sans danger d’électrocution.",
                r"Elle peut manipuler le chargeur avec les mains mouillées, puisque la batterie n’a que $7{,}2$ V.",
                r"Relier les deux bornes de la batterie par un fil est sans risque, car sa tension est faible.",
                r"Si la gaine du câble du chargeur est abîmée, il faut remplacer ce câble.",
                r"Avant d’ouvrir le chargeur, il faut le débrancher de la prise.",
            ],
            "bonnes": [0, 3, 4],
            "explication": r"""1. **Les tensions** : $7{,}2$ V est bien inférieur à $25$ V, pas de risque d’électrocution ; le chargeur, lui, est branché sur les $230$ V du secteur : jamais avec les mains mouillées (figure).
2. **Le court-circuit** : un fil entre les bornes de la batterie court-circuite le générateur ; l’intensité devient très grande, les fils chauffent, avec un risque d’incendie, même à $7{,}2$ V.
3. **Les bons gestes** : remplacer un câble dont la gaine est abîmée ; débrancher un appareil avant de l’ouvrir.

::: resultat
Vraies : toucher les bornes de $7{,}2$ V, mains sèches, est sans danger d’électrocution ; une gaine abîmée impose de remplacer le câble ; on débranche le chargeur avant de l’ouvrir.
:::

::: attention Erreur fréquente
Penser qu’une faible tension rend tout sans risque : une batterie en court-circuit débite une très grande intensité et peut provoquer un incendie.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le choix du fusible",
            "partie": _DANG,
            "enonce": r"Lina place un fusible dans la branche principale du robot. Lequel protège le mieux le circuit, sans fondre quand le robot fonctionne normalement ?",
            "choix": [
                r"$1{,}25$ A",
                r"$0{,}63$ A",
                r"$4$ A",
                r"$10$ A",
            ],
            "bonne": 0,
            "explication": r"""1. **Le rôle du fusible** : il fond et coupe le courant quand l’intensité devient trop grande (figure).
2. **En fonctionnement normal** : $I = 0{,}754$ A ; un fusible de $0{,}63$ A fondrait dès la mise en marche.
3. **Choisir** : parmi les fusibles qui supportent $0{,}754$ A, le plus petit, $1{,}25$ A, coupe le plus tôt en cas de surintensité ; avec $4$ A ou $10$ A, l’intensité pourrait devenir plus de cinq fois trop grande sans que rien ne coupe.

::: resultat
Le fusible de $1{,}25$ A.
:::

::: attention Erreur fréquente
Choisir le plus gros fusible « pour être tranquille » : il ne fondrait qu’à une intensité bien trop grande et ne protégerait plus le circuit.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
