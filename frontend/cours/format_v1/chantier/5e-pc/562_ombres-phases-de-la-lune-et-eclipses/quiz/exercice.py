# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Ombres, phases de la Lune et éclipses » (physique-chimie 5e, notion 562).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La soirée du club d'astronomie (figure x_contexte) : mât de 6 m et bâton de 1 m dont l'ombre mesure 1,5 m au même
moment (rayons du Soleil parallèles), Lune au premier quartier le 12 au soir.
Tous les résultats sont recalculés dans verif_quiz.py (proportionnalité des ombres, quart de cycle lunaire, cônes
d'ombre des éclipses).
"""
PARTIES = [
    "Ombre propre, ombre portée, cône d’ombre",
    "La taille et la longueur d’une ombre",
    "Les phases de la Lune",
    "Les éclipses",
    "Les erreurs à éviter",
]
_OMB, _TAI, _PHA, _ECL, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la soirée du club d’astronomie",
    "intro": "Une épreuve en 8 questions : nommer une ombre, comparer des longueurs d’ombre, reconnaître une phase de la Lune, prévoir une éclipse et corriger une erreur classique.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le $12$ octobre, le club d’astronomie du collège se retrouve dans la cour (figure). L’après-midi, Jade et Elio observent l’ombre du mât du drapeau, haut de $6$ m, et celle d’un bâton vertical de $1$ m : au même moment, l’ombre du bâton mesure $1{,}5$ m. Le soir, ils observent la Lune, dessinée dans le cadre.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La tache sombre sur le sol",
            "partie": _OMB,
            "enonce": r"Comment s’appelle la tache sombre que le mât dessine sur le sol de la cour ?",
            "choix": [r"Son ombre portée", r"Son ombre propre", r"Son cône d’ombre", r"Sa partie éclairée"],
            "bonne": 0,
            "explication": r"""1. **Le mât arrête la lumière** : derrière lui, la lumière du Soleil n’arrive pas ; cette région de l’espace est son cône d’ombre (figure).
2. **Sur le sol** : là où ce cône d’ombre rencontre le sol, il dessine une tache sombre, du côté opposé au Soleil.
3. **Nommer** : une tache sombre sur une surface est une ombre portée ; on obtient : la tache est l’ombre portée du mât.

::: resultat
La tache sombre sur le sol est l’ombre portée du mât.
:::

::: attention Erreur fréquente
Répondre « ombre propre » : l’ombre propre est la face du mât lui-même qui n’est pas éclairée, pas la tache sur le sol.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L’ombre au fil de l’après-midi",
            "partie": _TAI,
            "enonce": r"Le lendemain, Jade observe le mât à $13$ h, puis à $16$ h, quand le Soleil est plus bas dans le ciel. Elle affirme : « À $16$ h, l’ombre du mât est plus longue qu’à $13$ h. »",
            "reponse": True,
            "explication": r"""1. **Le rayon qui frôle le sommet** : l’ombre du mât s’arrête là où le rayon du Soleil qui frôle le haut du mât touche le sol (figure).
2. **Un Soleil plus bas** : à $16$ h, les rayons arrivent plus inclinés ; le rayon qui frôle le sommet touche le sol plus loin du pied du mât.
3. **Comparer** : sur la figure, l’ombre passe d’environ $4{,}2$ m à environ $10{,}4$ m ; on obtient une ombre plus longue à $16$ h : Jade a raison.

::: resultat
Vrai : plus le Soleil est bas dans le ciel, plus l’ombre du mât est longue.
:::

::: attention Erreur fréquente
Penser qu’une ombre garde la même longueur toute la journée : elle dépend de la hauteur du Soleil, et elle est la plus courte vers le milieu de la journée.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur de l’ombre du mât",
            "partie": _TAI,
            "enonce": r"Au même moment, l’ombre du bâton de $1$ m mesure $1{,}5$ m. Quelle est la longueur de l’ombre du mât, haut de $6$ m ?",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9"],
            "refusees": ["7,5", "4", "1,5"],
            "unite": "m",
            "placeholder": "longueur",
            "explication": r"""1. **Les mêmes rayons** : au même moment, les rayons du Soleil arrivent tous avec la même inclinaison sur la cour (figure).
2. **La proportionnalité** : le mât est $6$ fois plus haut que le bâton ($6 \div 1 = 6$), donc son ombre est $6$ fois plus longue.
3. **Le calcul** : $6 \times 1{,}5 = 9$ ; on obtient une ombre de $9$ m.

::: resultat
L’ombre du mât mesure $9$ m.
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier ($6 + 1{,}5 = 7{,}5$) : un objet $6$ fois plus haut a une ombre $6$ fois plus longue.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La prochaine pleine lune",
            "partie": _PHA,
            "enonce": r"La Lune du $12$ au soir est dessinée dans le cadre : sa moitié droite est éclairée. Vers quelle date le club pourra-t-il observer la pleine lune ?",
            "choix": [r"Vers le $19$", r"Vers le $5$", r"Vers le $26$", r"Le $13$"],
            "bonne": 0,
            "explication": r"""1. **Reconnaître la phase** : la moitié droite éclairée, c’est le premier quartier ; la Lune est croissante (figure).
2. **Le cycle** : un cycle complet dure environ $29{,}5$ jours ; du premier quartier à la pleine lune, il y a un quart de cycle : $29{,}5 \div 4 \approx 7{,}4$ jours, environ une semaine.
3. **La date** : $12 + 7 = 19$ ; on obtient la pleine lune vers le $19$.

::: resultat
La pleine lune aura lieu vers le $19$.
:::

::: attention Erreur fréquente
Compter une semaine en arrière (vers le $5$) : la Lune est croissante, la pleine lune vient après le premier quartier ; vers le $5$, c’était la nouvelle lune.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Une éclipse de Lune le 12 ?",
            "partie": _ECL,
            "enonce": r"Elio affirme : « Ce soir du $12$, une éclipse de Lune pourrait se produire. »",
            "reponse": False,
            "explication": r"""1. **La condition** : une éclipse de Lune a lieu quand la Lune entre dans le cône d’ombre de la Terre : Soleil, Terre et Lune alignés, la Terre au milieu (figure).
2. **La position le 12** : au premier quartier, la Lune est sur le côté de la Terre, à un quart de tour de cet alignement : elle ne peut pas être dans l’ombre de la Terre.
3. **Conclure** : une éclipse de Lune ne peut se produire qu’à la pleine lune ; on obtient : pas d’éclipse de Lune le $12$, Elio se trompe.

::: resultat
Faux : une éclipse de Lune ne peut se produire qu’à la pleine lune, pas au premier quartier.
:::

::: attention Erreur fréquente
Croire qu’une éclipse de Lune peut arriver n’importe quel soir : il faut l’alignement Soleil, Terre, Lune, donc la pleine lune.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Qui voit l’éclipse de Lune ?",
            "partie": _ECL,
            "enonce": r"Quelques mois plus tard, une éclipse de Lune a lieu. Qui peut l’observer ?",
            "choix": [r"Toutes les personnes pour qui il fait nuit à ce moment-là",
                      r"Seulement les habitants d’une petite région de la Terre",
                      r"Seulement les personnes du côté de la Terre éclairé par le Soleil",
                      r"Seulement les personnes équipées de lunettes spéciales"],
            "bonne": 0,
            "explication": r"""1. **La Lune dans l’ombre** : pendant une éclipse de Lune, la Lune est dans le cône d’ombre de la Terre, du côté opposé au Soleil (figure).
2. **Qui voit la Lune** : la Lune est alors dans le ciel de toutes les personnes du côté nuit de la Terre ; du côté jour, elle est sous l’horizon.
3. **Conclure** : regarder la Lune ne présente aucun danger ; on obtient : toutes les personnes pour qui il fait nuit peuvent observer l’éclipse.

::: resultat
Toutes les personnes pour qui il fait nuit à ce moment-là peuvent observer l’éclipse de Lune.
:::

::: attention Erreur fréquente
Confondre avec l’éclipse de Soleil, visible seulement d’une petite région : l’éclipse de Lune se voit de toute la moitié nuit de la Terre.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L’exposé sur les éclipses de Soleil",
            "partie": _ECL,
            "enonce": r"Le club prépare un exposé sur les éclipses de Soleil. Cocher toutes les affirmations justes.",
            "choix": [
                r"Il y a une éclipse de Soleil à chaque nouvelle lune.",
                r"Pendant une éclipse de Soleil, la Lune est entre le Soleil et la Terre.",
                r"Une éclipse totale de Soleil n’est visible que depuis une petite région de la Terre.",
                r"À une nouvelle lune où la Lune passe au-dessus de l’alignement Soleil-Terre, il n’y a pas d’éclipse.",
                r"Pendant une éclipse de Soleil, la Lune est pleine.",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **L’alignement** : pendant une éclipse de Soleil, la Lune passe entre le Soleil et la Terre ; sa face éclairée est tournée vers le Soleil, c’est une nouvelle lune, pas une pleine lune (figure).
2. **La petite région** : la pointe du cône d’ombre de la Lune ne touche qu’une petite région de la Terre : seuls ses habitants voient le Soleil entièrement caché.
3. **Pas à chaque nouvelle lune** : l’orbite de la Lune est un peu inclinée ; le plus souvent, la Lune passe au-dessus ou au-dessous de l’alignement et son ombre manque la Terre ; on obtient trois affirmations justes.

::: resultat
Vraies : pendant une éclipse de Soleil, la Lune est entre le Soleil et la Terre ; une éclipse totale n’est visible que d’une petite région de la Terre ; quand la Lune passe au-dessus de l’alignement, il n’y a pas d’éclipse.
:::

::: attention Erreur fréquente
Croire qu’il y a une éclipse à chaque nouvelle lune : l’orbite de la Lune étant inclinée, l’alignement exact est rare.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Corriger une explication",
            "partie": _ERR,
            "enonce": r"Pour expliquer l’aspect de la Lune le $12$, un élève écrit : « L’ombre de la Terre cache la moitié gauche de la Lune. » Quelle est son erreur ?",
            "choix": [r"Les phases ne sont pas dues à l’ombre de la Terre : on voit de côté la moitié éclairée de la Lune.",
                      r"La Lune n’est pas éclairée par le Soleil : elle produit sa propre lumière.",
                      r"C’est l’ombre du Soleil qui cache la moitié gauche de la Lune.",
                      r"Il n’y a pas d’erreur : l’ombre de la Terre crée chaque phase."],
            "bonne": 0,
            "explication": r"""1. **Où est l’ombre de la Terre** : elle s’étend derrière la Terre, du côté opposé au Soleil (figure).
2. **Où est la Lune le 12** : au premier quartier, elle est sur le côté, loin de cette ombre ; sa moitié tournée vers le Soleil est éclairée, et depuis la Terre on n’en voit que la moitié.
3. **Conclure** : la partie sombre est la face de la Lune non éclairée par le Soleil, son ombre propre ; on obtient : les phases ne sont pas dues à l’ombre de la Terre.

::: resultat
L’erreur : les phases ne sont pas dues à l’ombre de la Terre ; on voit de côté la moitié éclairée de la Lune.
:::

::: attention Erreur fréquente
Expliquer les phases par l’ombre de la Terre : cette ombre n’atteint la Lune que pendant une éclipse de Lune, à la pleine lune.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
