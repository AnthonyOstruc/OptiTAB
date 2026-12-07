# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Penser et programmer par blocs » (5e, notion 280).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Les polygones de Noa (figure x_contexte) : script principal (drapeau) qui demande le nombre de côtés, remplace une
réponse inférieure à 3 par 3, part de (0 ; −80) orienté à 90 et trace un polygone régulier de côté 50 en comptant
la longueur tracée dans « total » ; script 2 : la touche e efface la scène.
Tous les résultats sont recalculés en EXÉCUTANT les scripts (verif_quiz.py).
"""
PARTIES = [
    "Programme, script et blocs",
    "Variables et programmes de calcul",
    "Déplacer le lutin et tracer",
    "Répéter des instructions : la boucle",
    "L'instruction conditionnelle « si … alors »",
    "Les événements",
]
_SCR, _VAR, _DEP, _BOU, _SI, _EVE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les polygones de Noa",
    "intro": "Une épreuve en 8 questions : suivre un script de haut en bas, utiliser des variables, placer le lutin, compter les tours d'une boucle, tester une condition et comprendre les événements.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Noa programme un lutin qui trace des polygones réguliers. Le projet contient deux scripts (figure). Le script principal demande le nombre de côtés, puis le lutin trace le polygone en partant du point $(0\ ;\ {-80})$ ; la variable total compte la longueur tracée, en pas. Le script 2 efface la scène quand on appuie sur la touche e du clavier.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le premier bloc exécuté",
            "partie": _SCR,
            "enonce": r"Noa clique sur le drapeau vert. Quel bloc est exécuté en premier ?",
            "choix": [r"« demander Combien de côtés ? et attendre »", r"« effacer tout »", r"« aller à x : 0 y : −80 »",
                      r"« répéter n fois »"],
            "bonne": 0,
            "explication": r"""1. **L'événement** : le clic sur le drapeau démarre le script principal, celui dont le chapeau est « quand le drapeau est cliqué » (figure).
2. **De haut en bas** : le premier bloc placé sous ce chapeau est « demander Combien de côtés ? et attendre ».
3. **Le script 2** : « effacer tout » ne s'exécute que si l'on appuie sur la touche e ; on obtient le bloc « demander » comme premier bloc exécuté.

::: resultat
Le premier bloc exécuté est « demander Combien de côtés ? et attendre ».
:::

::: attention Erreur fréquente
Choisir « effacer tout », placé dans le script 2 : ce script attend la touche e, il ne démarre pas avec le drapeau.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les variables avant la boucle",
            "partie": _VAR,
            "enonce": r"Noa répond $5$. Ilan affirme : « Juste avant la boucle, la variable n vaut $5$ et la variable total vaut $0$. »",
            "reponse": True,
            "explication": r"""1. **L'entrée** : la réponse $5$ est rangée dans le bloc réponse, puis « mettre n à réponse » donne à n la valeur $5$ (figure).
2. **La condition** : $5 < 3$ est fausse, donc « mettre n à 3 » n'est pas exécuté ; n garde la valeur $5$.
3. **La variable total** : « mettre total à 0 » lui donne la valeur $0$ ; on obtient : n vaut $5$ et total vaut $0$ avant la boucle : Ilan a raison.

::: resultat
Vrai : juste avant la boucle, n vaut $5$ et total vaut $0$.
:::

::: attention Erreur fréquente
Croire que « mettre n à 3 » est toujours exécuté parce qu'il est écrit dans le script : il est à l'intérieur du « si », et la condition $5 < 3$ est fausse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le nombre dit à la fin",
            "partie": _VAR,
            "enonce": r"Noa répond $5$. Quel nombre le lutin dit-il à la fin du script ?",
            "nature": "nombre",
            "reponses": ["250"],
            "acceptees": ["250"],
            "refusees": ["50", "5", "72"],
            "placeholder": "nombre dit",
            "explication": r"""1. **La boucle** : n vaut $5$, donc le contenu de « répéter n fois » est exécuté $5$ fois (figure).
2. **La variable total** : elle part de $0$ et augmente de $50$ à chaque tour : $50$, $100$, $150$, $200$, $250$.
3. **La sortie** : « dire total » est placé après la boucle ; $5 \times 50 = 250$ ; on obtient $250$.

::: resultat
Le lutin dit $250$.
:::

::: attention Erreur fréquente
Répondre $50$, la valeur ajoutée en un seul tour : « ajouter 50 à total » est dans la boucle, il est exécuté $5$ fois.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le premier côté",
            "partie": _DEP,
            "enonce": r"Noa répond $5$. Où se trouve le lutin juste après le premier « avancer de 50 pas » ?",
            "choix": [r"$(50\ ;\ {-80})$", r"$(0\ ;\ {-30})$", r"$(-50\ ;\ {-80})$", r"$(50\ ;\ 0)$"],
            "bonne": 0,
            "explication": r"""1. **Le départ** : « aller à x : 0 y : −80 » place le lutin en $(0\ ;\ {-80})$, et « s'orienter à 90 » le tourne vers la droite (figure).
2. **Avancer vers la droite** : $50$ pas vers la droite augmentent l'abscisse de $50$ : $0 + 50 = 50$ ; l'ordonnée ne change pas.
3. **La position** : on obtient $(50\ ;\ {-80})$.

::: resultat
Après le premier « avancer », le lutin est en $(50\ ;\ {-80})$.
:::

::: attention Erreur fréquente
Faire monter le lutin, comme si l'orientation $90$ désignait le haut : $90$ est la droite, le haut est l'orientation $0$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'angle de rotation",
            "partie": _BOU,
            "enonce": r"Noa répond $6$. De combien de degrés le lutin tourne-t-il à chaque tour de boucle ?",
            "nature": "nombre",
            "reponses": ["60"],
            "acceptees": ["60"],
            "refusees": ["120", "6", "360"],
            "unite": "degrés",
            "placeholder": "angle",
            "explication": r"""1. **Le bloc de rotation** : « tourner ↺ de 360 / n degrés » utilise la valeur de n (figure).
2. **Le calcul** : n vaut $6$ et $360 \div 6 = 60$.
3. **Le tracé** : $6$ rotations de $60^\circ$ font $360^\circ$, un tour complet : le lutin trace un hexagone régulier ; on obtient $60^\circ$.

::: resultat
À chaque tour, le lutin tourne de $60^\circ$.
:::

::: attention Erreur fréquente
Répondre $120^\circ$, l'angle de l'hexagone : le lutin tourne de l'angle qui prolonge sa direction, $180^\circ - 120^\circ = 60^\circ$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le polygone selon la réponse",
            "partie": _BOU,
            "enonce": r"Cocher toutes les affirmations justes.",
            "choix": [
                r"Avec la réponse $4$, le lutin trace un carré de côté $50$ pas.",
                r"Avec la réponse $8$, le lutin tourne de $8$ degrés à chaque tour.",
                r"Avec la réponse $10$, le lutin dit $500$.",
                r"Quel que soit le nombre entier répondu, le lutin revient à la fin au point $(0\ ;\ {-80})$.",
                r"Le bloc « ajouter 50 à total » est exécuté une seule fois.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Réponse 4** : n vaut $4$ et l'angle vaut $360 \div 4 = 90^\circ$ : $4$ côtés de $50$ pas à angle droit, c'est un carré (figure).
2. **Réponses 8 et 10** : avec $8$, l'angle vaut $360 \div 8 = 45^\circ$, et non $8^\circ$ ; avec $10$, la boucle fait $10$ tours et $10 \times 50 = 500$.
3. **Le retour et le compteur** : les n rotations font $360^\circ$, le polygone se referme au départ ; « ajouter 50 à total » est dans la boucle, il est exécuté n fois ; on obtient trois affirmations justes.

::: resultat
Vraies : avec la réponse $4$, le lutin trace un carré de côté $50$ pas ; avec la réponse $10$, il dit $500$ ; quel que soit le nombre entier répondu, il revient en $(0\ ;\ {-80})$.
:::

::: attention Erreur fréquente
Confondre le nombre de côtés et l'angle : avec $8$ côtés, le lutin tourne de $360 \div 8 = 45^\circ$ à chaque tour.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Une réponse trop petite",
            "partie": _SI,
            "enonce": r"Noa répond $2$. Sacha affirme : « Le lutin ne trace rien, car un polygone ne peut pas avoir $2$ côtés. »",
            "reponse": False,
            "explication": r"""1. **La condition** : n vaut $2$ et $2 < 3$ est vraie, donc le bloc « mettre n à 3 » est exécuté : n devient $3$ (figure).
2. **La boucle** : $3$ tours, avec une rotation de $360 \div 3 = 120^\circ$ : le lutin trace un triangle équilatéral de côté $50$ pas.
3. **La sortie** : total vaut $3 \times 50 = 150$ ; on obtient un triangle, et le lutin dit $150$ : Sacha se trompe.

::: resultat
Faux : avec la réponse $2$, n devient $3$ ; le lutin trace un triangle équilatéral et dit $150$.
:::

::: attention Erreur fréquente
Lire le « si » sans tester la condition : ici elle est vraie, et c'est justement ce bloc qui remplace une réponse trop petite par $3$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Deux clics sur le drapeau",
            "partie": _EVE,
            "enonce": r"Noa clique sur le drapeau et répond $5$. Une fois le tracé fini, Noa clique de nouveau sur le drapeau et répond $4$, sans appuyer sur la touche e. Que voit-on sur la scène à la fin ?",
            "choix": [r"Le pentagone et le carré, tracés l'un sur l'autre", r"Seulement le carré", r"Seulement le pentagone",
                      r"Rien : la scène est vide"],
            "bonne": 0,
            "explication": r"""1. **Le second clic** : il relance le script principal depuis le début ; quand n vaut $4$, le lutin trace un carré de côté $50$ pas à partir de $(0\ ;\ {-80})$ (figure).
2. **Effacer** : seul le script 2 contient « effacer tout », et il ne démarre que si l'on appuie sur la touche e ; le pentagone reste donc sur la scène.
3. **La scène** : les deux figures partent du même point avec le même premier côté ; on obtient le pentagone et le carré, l'un sur l'autre.

::: resultat
On voit le pentagone et le carré, tracés l'un sur l'autre.
:::

::: attention Erreur fréquente
Croire qu'un clic sur le drapeau efface la scène : un dessin ne disparaît que si un bloc « effacer tout » est exécuté.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
