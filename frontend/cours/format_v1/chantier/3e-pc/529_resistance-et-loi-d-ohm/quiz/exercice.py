# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Résistance et loi d'Ohm » (PC 3e, notion 529).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le gilet chauffant de Yanis : batterie de 7,4 V, élément chauffant de 4,0 Ω (réglage fort) ; en réglage doux,
une résistance R' en série (0,9 A) ; thermistance de sécurité sous 3,3 V, 7,5 kΩ à 32 °C, coupure au-delà de
0,48 mA. Les cinq parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La résistance électrique",
    "L’effet d’une résistance dans un circuit",
    "La loi d’Ohm",
    "L’effet Joule",
    "Des résistances qui servent de capteurs",
]
_RES, _EFFET, _OHM, _JOULE, _CAPT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le gilet chauffant de Yanis",
    "intro": "Une épreuve en 8 questions : mesurer une résistance, effet d’une résistance en série, loi d’Ohm, effet Joule et capteur de température.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour ses sorties à vélo en hiver, Yanis porte un gilet chauffant. Une batterie de $7{,}4$ V alimente un élément chauffant de résistance $4{,}0$ $\Omega$ : c’est le réglage « fort » (figure, en haut). En réglage « doux », une résistance $R'$ est ajoutée en série avec l’élément chauffant : l’ampèremètre indique alors $0{,}9$ A. Pour la sécurité, une thermistance, dont la résistance diminue quand la température augmente, est alimentée sous $3{,}3$ V (figure, en bas) : elle vaut $7{,}5$ k$\Omega$ à $32$ °C, et le chauffage se coupe si l’intensité qui la traverse dépasse $0{,}48$ mA.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mesurer la résistance de l’élément",
            "partie": _RES,
            "enonce": r"Yanis veut vérifier la résistance de l’élément chauffant. Comment doit-il s’y prendre ?",
            "choix": [
                r"Débrancher l’élément de la batterie, puis brancher un ohmmètre à ses bornes.",
                r"Brancher un ohmmètre à ses bornes pendant que le gilet chauffe.",
                r"Brancher un ampèremètre en série avec l’élément.",
                r"Brancher un voltmètre aux bornes de la batterie.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’appareil** : une résistance se mesure avec un multimètre réglé en ohmmètre, sur la position $\Omega$ (figure).
2. **Hors circuit** : on débranche d’abord l’élément de la batterie ; mesuré dans un circuit alimenté, il donnerait une valeur fausse et pourrait abîmer l’ohmmètre.
3. **Le branchement** : les bornes COM et V$\Omega$ de l’ohmmètre sont reliées aux deux bornes de l’élément ; l’écran affiche $4{,}0$ $\Omega$.

::: resultat
Débrancher l’élément chauffant, puis brancher l’ohmmètre à ses bornes.
:::

::: attention Erreur fréquente
Mesurer la résistance pendant que le gilet fonctionne : l’ohmmètre se branche toujours sur un dipôle débranché.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Du réglage fort au réglage doux",
            "partie": _EFFET,
            "enonce": r"Affirmation : « En passant du réglage fort au réglage doux, l’intensité du courant dans l’élément chauffant augmente. »",
            "reponse": False,
            "explication": r"""1. **Le montage** : en réglage doux, la résistance $R'$ est ajoutée en série avec l’élément chauffant (figure).
2. **L’effet d’une résistance en série** : elle fait diminuer l’intensité dans toute la boucle, donc aussi dans l’élément chauffant.
3. **Conclure** : l’intensité diminue, elle ne vaut plus que $0{,}9$ A ; l’affirmation est fausse, et l’élément chauffe moins.

::: resultat
Faux : en réglage doux, l’intensité diminue.
:::

::: attention Erreur fréquente
Croire qu’ajouter un dipôle ajoute du courant : en série, chaque résistance ajoutée fait diminuer l’intensité.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’intensité en réglage fort",
            "partie": _OHM,
            "enonce": r"En réglage fort, l’élément chauffant a $7{,}4$ V à ses bornes. Calculer l’intensité $I$ du courant qui le traverse, en A.",
            "nature": "nombre",
            "reponses": ["1,85"],
            "acceptees": ["1,85"],
            "refusees": ["29,6", "0,54", "3,4"],
            "placeholder": "intensité en A",
            "explication": r"""1. **La loi d’Ohm** : pour l’élément chauffant, $U = R \times I$, donc $I = \dfrac{U}{R}$ (figure).
2. **Les données** : $U = 7{,}4$ V et $R = 4{,}0$ $\Omega$, déjà dans les bonnes unités.
3. **Calculer** : $I = 7{,}4 \div 4{,}0 = 1{,}85$ A.

::: resultat
L’intensité vaut $1{,}85$ A.
:::

::: attention Erreur fréquente
Multiplier ($7{,}4 \times 4{,}0 = 29{,}6$) ou diviser la résistance par la tension ($4{,}0 \div 7{,}4 \approx 0{,}54$) : pour trouver $I$, on divise la tension par la résistance.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La tension en réglage doux",
            "partie": _OHM,
            "enonce": r"En réglage doux, quelle est la tension $U$ aux bornes de l’élément chauffant ?",
            "choix": [
                r"$3{,}6$ V",
                r"$7{,}4$ V",
                r"$3{,}8$ V",
                r"$4{,}9$ V",
            ],
            "bonne": 0,
            "explication": r"""1. **La loi d’Ohm** : pour l’élément chauffant, $U = R \times I$ (figure).
2. **Les données** : $R = 4{,}0$ $\Omega$ ; en série, l’intensité est la même partout : $I = 0{,}9$ A.
3. **Calculer** : $U = 4{,}0 \times 0{,}9 = 3{,}6$ V ; les $7{,}4 - 3{,}6 = 3{,}8$ V restants sont aux bornes de $R'$.

::: resultat
La tension aux bornes de l’élément chauffant vaut $3{,}6$ V.
:::

::: attention Erreur fréquente
Répondre $7{,}4$ V : en série, la tension de la batterie se partage entre l’élément chauffant et la résistance $R'$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La conversion d’énergie",
            "partie": _JOULE,
            "enonce": r"Quelle conversion d’énergie réalise l’élément chauffant ?",
            "choix": [
                r"Électrique → thermique : c’est l’effet Joule.",
                r"Thermique → électrique.",
                r"Électrique → chimique.",
                r"Chimique → thermique.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce qu’il reçoit** : de l’énergie électrique, apportée par le courant de la batterie (figure).
2. **Ce qu’il cède** : il chauffe le gilet ; il cède de l’énergie thermique.
3. **Le nom** : un conducteur parcouru par un courant qui chauffe, c’est l’effet Joule ; ici, c’est l’effet recherché.

::: resultat
Électrique → thermique : c’est l’effet Joule.
:::

::: attention Erreur fréquente
Confondre avec la batterie, qui convertit de l’énergie chimique en énergie électrique : l’élément chauffant, lui, reçoit de l’énergie électrique.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Qui chauffe dans le gilet ?",
            "partie": _JOULE,
            "enonce": r"Le gilet fonctionne en réglage doux. Cocher les affirmations justes.",
            "choix": [
                r"La résistance $R'$ chauffe elle aussi.",
                r"Le courant ressort de l’élément chauffant avec une intensité plus faible qu’à l’entrée.",
                r"Les fils de connexion chauffent un peu.",
                r"L’effet Joule n’existe que dans les appareils de chauffage.",
                r"L’élément chauffant cède sous forme thermique l’énergie électrique qu’il reçoit.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Tout conducteur chauffe** : l’effet Joule existe dans tout conducteur parcouru par un courant, pas seulement dans les appareils de chauffage ; dans l’élément chauffant, il est recherché (figure).
2. **Les autres conducteurs** : la résistance $R'$ et les fils de connexion sont traversés par le même courant : $R'$ chauffe, les fils un peu, car leur résistance est très faible.
3. **Le courant ne s’use pas** : l’intensité est la même à l’entrée et à la sortie de l’élément ; ce qui est converti, c’est l’énergie électrique, cédée sous forme thermique.

::: resultat
Vraies : la résistance $R'$ chauffe aussi ; les fils de connexion chauffent un peu ; l’élément chauffant cède sous forme thermique l’énergie électrique qu’il reçoit.
:::

::: attention Erreur fréquente
Croire qu’un conducteur qui chauffe « consomme » du courant : l’intensité ne diminue pas quand il le traverse ; seule l’énergie est convertie.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le courant de la thermistance",
            "partie": _CAPT,
            "enonce": r"À $32$ °C, calculer l’intensité du courant qui traverse la thermistance, en mA.",
            "nature": "nombre",
            "reponses": ["0,44"],
            "acceptees": ["0,44"],
            "refusees": ["440", "0,00044", "24750"],
            "placeholder": "intensité en mA",
            "explication": r"""1. **Convertir** : $7{,}5$ k$\Omega$ $= 7\,500$ $\Omega$ (figure).
2. **La loi d’Ohm** : $I = \dfrac{U}{R} = 3{,}3 \div 7\,500 = 0{,}000\,44$ A.
3. **En milliampères** : $0{,}000\,44 \times 1\,000 = 0{,}44$ mA, sous le seuil de $0{,}48$ mA : le chauffage fonctionne.

::: resultat
L’intensité vaut $0{,}44$ mA.
:::

::: attention Erreur fréquente
Laisser le résultat en ampères ($0{,}000\,44$) ou multiplier la tension par la résistance : on divise la tension par la résistance en ohms, puis on convertit en milliampères.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La coupure de sécurité",
            "partie": _CAPT,
            "enonce": r"Pendant une longue montée, l’intensité dans la thermistance passe de $0{,}44$ mA à $0{,}52$ mA. Que se passe-t-il ?",
            "choix": [
                r"La température a augmenté : la résistance de la thermistance a diminué, et le chauffage se coupe.",
                r"La température a diminué : la résistance de la thermistance a augmenté, et le chauffage se coupe.",
                r"La température a augmenté, mais le chauffage continue : l’intensité reste sous le seuil.",
                r"La résistance de la thermistance n’a pas changé : seul le courant est plus fort.",
            ],
            "bonne": 0,
            "explication": r"""1. **La résistance** : sous la tension fixe de $3{,}3$ V, $R = U \div I$ ; l’intensité augmente, donc la résistance diminue (figure).
2. **La température** : la résistance de cette thermistance diminue quand la température augmente : le gilet s’est réchauffé.
3. **Le seuil** : $0{,}52$ mA dépasse $0{,}48$ mA : le chauffage se coupe.

::: resultat
La température a augmenté, la résistance de la thermistance a diminué et le chauffage se coupe.
:::

::: attention Erreur fréquente
Croire que l’intensité varie dans le même sens que la résistance : sous une tension fixe, quand l’intensité augmente, la résistance diminue.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
