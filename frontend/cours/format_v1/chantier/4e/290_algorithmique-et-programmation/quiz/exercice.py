# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Algorithmique et programmation » (4e, notion 290).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le rempart de Sami : bloc personnalisé « créneau (c) » (stylo baissé ; ↺ 90, avancer de c, ↻ 90, avancer de c,
↻ 90, avancer de c, ↺ 90, avancer de c) ; script principal : effacer tout, demander n, plafonner n à 6,
aller à (−180 ; −40), s'orienter à 90, répéter n fois « créneau (30) ». Les sept parties du cours, dans l'ordre
(deux questions pour le tracé). Vérifications : verif_quiz.py (les scripts de figures/figures.py sont exécutés).
"""
PARTIES = [
    "Algorithme, programme et script",
    "Variables et programmes de calcul",
    "Instructions conditionnelles",
    "Les boucles",
    "Déplacer le lutin et tracer",
    "Blocs personnalisés",
    "Événements et messages",
]
_SCR, _VAR, _SI, _BOU, _LUT, _PERSO, _EVT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le rempart du château",
    "intro": "Une épreuve en 8 questions : ordre des blocs, variable, test, boucle, tracé, bloc personnalisé et événement.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour un jeu vidéo, Sami programme un lutin qui dessine le rempart d'un château : une suite de créneaux. Le script principal utilise le bloc personnalisé « créneau », dont la définition est écrite sous lui (figure).

Le lutin ne trace que lorsque le stylo est en position d'écriture ; au départ, le stylo est relevé.""",
    "contexte_figure": "x_rempart",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le premier bloc exécuté",
            "partie": _SCR,
            "enonce": r"Sami clique sur le drapeau vert. Quel bloc du script principal est exécuté en premier ?",
            "choix": [
                r"« effacer tout »",
                r"« demander Combien de créneaux ? et attendre »",
                r"« aller à x : −180 y : −40 »",
                r"« créneau (30) »",
            ],
            "bonne": 0,
            "explication": r"""1. **Le bloc chapeau** : « quand le drapeau est cliqué » démarre le script ; c'est un événement, pas une instruction (figure).
2. **De haut en bas** : le lutin exécute ensuite les blocs dans l'ordre de la pile ; le premier sous le chapeau est « effacer tout ».
3. **Les autres blocs** viennent après : la question, le test, le placement du lutin, puis la boucle qui appelle « créneau (30) ».

::: resultat
Le premier bloc exécuté est « effacer tout ».
:::

::: attention Erreur fréquente
Croire que le bloc personnalisé passe en premier parce que sa définition est écrite à part : il n'est exécuté qu'au moment de son appel, dans la boucle.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La valeur de n",
            "partie": _VAR,
            "enonce": r"Sami répond $3$. Affirmation : « Pendant toute la boucle, la variable n vaut $3$. »",
            "reponse": True,
            "explication": r"""1. **L'entrée** : la réponse $3$ est rangée dans le bloc réponse, puis « mettre n à réponse » donne n $= 3$ (figure).
2. **Le test** : $3 > 6$ est faux, le bloc « mettre n à 6 » n'est pas exécuté ; n garde la valeur $3$.
3. **La boucle** : aucun bloc de la boucle ni du bloc « créneau » ne modifie n ; n vaut $3$ à chaque tour, et la boucle fait $3$ tours.

::: resultat
Vrai : n vaut $3$ pendant toute la boucle.
:::

::: attention Erreur fréquente
Penser que n diminue à chaque tour de « répéter n fois » : la boucle compte ses tours elle-même, sans modifier la variable n.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La valeur frontière",
            "partie": _SI,
            "enonce": r"Pour laquelle de ces réponses le bloc « mettre n à 6 » est-il exécuté ?",
            "choix": [r"$7$", r"$6$", r"$4$", r"$1$"],
            "bonne": 0,
            "explication": r"""1. **La condition** : le bloc « mettre n à 6 » n'est exécuté que si « n > 6 » est vraie (figure).
2. **La valeur frontière** : pour $6$, « $6 > 6$ » est fausse ; pour $4$ et pour $1$, la condition est fausse aussi.
3. **Pour $7$** : « $7 > 6$ » est vraie ; n passe de $7$ à $6$, et le lutin dessine $6$ créneaux.

::: resultat
Le bloc « mettre n à 6 » est exécuté pour la réponse $7$.
:::

::: attention Erreur fréquente
Croire que la réponse $6$ déclenche le bloc : le signe $>$ est strict, $6 > 6$ est faux.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur tracée",
            "partie": _BOU,
            "enonce": r"Sami répond $4$. Quelle longueur totale, en pas, le lutin trace-t-il ?",
            "nature": "nombre",
            "reponses": ["480"],
            "acceptees": ["480"],
            "refusees": ["120", "240", "360"],
            "unite": "pas",
            "placeholder": "longueur en pas",
            "explication": r"""1. **Un créneau** : le bloc « créneau (30) » exécute $4$ fois « avancer de c » avec c $= 30$ : $4 \times 30 = 120$ pas (figure).
2. **La boucle** : « répéter n fois » avec n $= 4$ appelle le bloc $4$ fois, soit $4 \times 120$.
3. **Le total** : $4 \times 120 = 480$ pas ; le stylo est en position d'écriture pendant chaque créneau.

::: resultat
Le lutin trace $480$ pas en tout.
:::

::: attention Erreur fréquente
Ne compter que les déplacements vers la droite ($4 \times 60 = 240$ pas) : la montée et la descente de chaque créneau sont tracées aussi.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Suivre le lutin",
            "partie": _LUT,
            "enonce": r"Sami répond $1$. Ranger dans l'ordre les points par lesquels passe le lutin, à partir du bloc « aller à ».",
            "etapes": [r"$(-180\ ;\ {-40})$", r"$(-180\ ;\ {-10})$", r"$(-150\ ;\ {-10})$", r"$(-150\ ;\ {-40})$", r"$(-120\ ;\ {-40})$"],
            "explication": r"""1. **Le départ** : « aller à x : −180 y : −40 » place le lutin en $(-180\ ;\ {-40})$ ; « s'orienter à 90 » le tourne vers la droite (figure).
2. **La montée et le haut du créneau** : « tourner ↺ de 90 degrés » le tourne vers le haut ; « avancer de 30 pas » le mène en $(-180\ ;\ {-10})$ ; un quart de tour ↻ le remet vers la droite : il avance jusqu'en $(-150\ ;\ {-10})$.
3. **La descente et la fin** : un quart de tour ↻ le tourne vers le bas, il descend en $(-150\ ;\ {-40})$ ; un quart de tour ↺ le remet vers la droite : il avance jusqu'en $(-120\ ;\ {-40})$.

::: resultat
$(-180\ ;\ {-40})$, puis $(-180\ ;\ {-10})$, puis $(-150\ ;\ {-10})$, puis $(-150\ ;\ {-40})$, puis $(-120\ ;\ {-40})$.
:::

::: attention Erreur fréquente
Faire partir le créneau vers la droite : dans la définition, « tourner ↺ de 90 degrés » vient avant le premier « avancer », le lutin monte d'abord.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Orientation et positions",
            "partie": _LUT,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"À la fin d'un créneau, le lutin regarde de nouveau vers la droite.",
                r"Avec la réponse $2$, le lutin passe par le point $(-90\ ;\ {-10})$.",
                r"Pendant le premier « avancer de c » d'un créneau, le lutin se déplace vers la droite.",
                r"Avec la réponse $6$, le rempart dépasse le bord droit de la scène.",
                r"Avec la réponse $3$, le lutin finit au point $(0\ ;\ {-40})$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **L'orientation** : dans un créneau, le lutin tourne de $90^\circ$ deux fois dans chaque sens ; il finit tourné vers la droite (vrai). Le premier « avancer de c » vient juste après « tourner ↺ de 90 degrés » : le lutin monte, il ne va pas vers la droite (faux) (figure).
2. **Les positions** : chaque créneau décale le lutin de $2 \times 30 = 60$ pas vers la droite. Avec $2$ créneaux, le second part de $(-120\ ;\ {-40})$, monte en $(-120\ ;\ {-10})$ et passe par $(-90\ ;\ {-10})$ (vrai). Avec $3$ créneaux, le lutin finit en x $= -180 + 3 \times 60 = 0$, au point $(0\ ;\ {-40})$ (vrai).
3. **Le bord de la scène** : avec $6$ créneaux, le lutin finit en x $= -180 + 6 \times 60 = 180$ ; or l'abscisse va jusqu'à $240$ : le rempart ne dépasse pas (faux).

::: resultat
Vraies : le lutin regarde de nouveau vers la droite ; avec $2$, il passe par $(-90\ ;\ {-10})$ ; avec $3$, il finit en $(0\ ;\ {-40})$.
:::

::: attention Erreur fréquente
Oublier le point de départ : le rempart commence en x $= -180$, pas en x $= 0$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Choisir le paramètre",
            "partie": _PERSO,
            "enonce": r"Sami garde $6$ créneaux et le départ en x $= -180$. Il veut que le rempart s'arrête exactement au bord droit de la scène, en x $= 240$. Quel nombre doit-il écrire à la place de $30$ dans l'appel « créneau (30) » ?",
            "nature": "nombre",
            "reponses": ["35"],
            "acceptees": ["35"],
            "refusees": ["70", "40", "20"],
            "placeholder": "valeur de c",
            "explication": r"""1. **La largeur à couvrir** : de x $= -180$ à x $= 240$, il y a $240 - (-180) = 420$ pas (figure).
2. **Le paramètre** : chaque créneau décale le lutin de $2$c vers la droite, donc $6$ créneaux le décalent de $6 \times 2$c $= 12$c.
3. **L'équation** : $12$c $= 420$, soit c $= \dfrac{420}{12} = 35$.

::: resultat
Sami doit écrire « créneau (35) ».
:::

::: attention Erreur fréquente
Diviser $420$ par $6$ ($70$) : un créneau avance de deux fois c vers la droite, le haut du créneau puis le bas.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un créneau à chaque touche",
            "partie": _EVT,
            "enonce": r"Sami ajoute au lutin le script « quand la touche espace est pressée : créneau (30) ». Il clique sur le drapeau vert, répond $2$, attend la fin du dessin, puis appuie $3$ fois sur la touche espace. Où le lutin se trouve-t-il à la fin ?",
            "choix": [r"$(120\ ;\ {-40})$", r"$(0\ ;\ {-40})$", r"$(-60\ ;\ {-40})$", r"$(60\ ;\ {-40})$"],
            "bonne": 0,
            "explication": r"""1. **Le script du drapeau** : avec la réponse $2$, le lutin dessine $2$ créneaux et s'arrête en x $= -180 + 2 \times 60 = -60$, tourné vers la droite (figure).
2. **Les événements** : chaque appui sur espace déclenche le nouveau script ; le lutin dessine un créneau de plus à partir de l'endroit où il se trouve.
3. **Le total** : $3$ appuis ajoutent $3 \times 60 = 180$ pas vers la droite : x $= -60 + 180 = 120$, et y revient à $-40$.

::: resultat
Le lutin se trouve en $(120\ ;\ {-40})$.
:::

::: attention Erreur fréquente
Compter les $3$ créneaux de la touche espace à partir du point de départ ($(0\ ;\ {-40})$) : ce script ne contient pas « aller à », le lutin repart de l'endroit où il s'est arrêté.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
