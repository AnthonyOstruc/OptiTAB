# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Relier des grandeurs et lire des graphiques » (4e, notion 259).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La sortie en kayak : prix P = 5 + 7t (5 € pour le gilet et la pagaie, 7 € par heure) ; tableur =5+7*A2 ;
le point (3 ; 26), et non (26 ; 3) ; graphique de la distance au ponton : (0 ; 0), (1,5 ; 4,5), (2 ; 4,5),
(2,5 ; 6), (4 ; 0) ; à 3 h : 4 km ; 3 km à 1 h et à 3 h 15 min ; maximum 6 km à 2 h 30 min ; prix non
proportionnel (droite qui ne passe pas par l'origine) ; pause de 30 min ; retour le plus rapide (4 km/h).
Les six parties du cours dans l'ordre.
"""
PARTIES = [
    "Une grandeur qui dépend d'une autre",
    "Tableau de valeurs et tableur",
    "Représenter graphiquement",
    "Lire un graphique",
    "Proportionnalité et graphique",
    "Interpréter l'allure d'une courbe",
]
_DEP, _TAB, _REP, _LIR, _PRO, _ALL = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sortie en kayak",
    "intro": "Une épreuve en 8 questions : écrire une formule et la saisir dans un tableur, placer un point, lire un graphique, reconnaître la proportionnalité, puis interpréter l'allure d'une courbe.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un club nautique loue des kayaks : $5$ € pour le gilet et la pagaie, puis $7$ € par heure de location. On note $t$ la durée de location, en heures, et $P$ le prix à payer, en euros.

Noé loue un kayak pendant $4$ heures. Le graphique ci-dessous donne sa distance au ponton du club, en kilomètres, en fonction du temps écoulé depuis son départ, en heures.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La formule du prix",
            "partie": _DEP,
            "enonce": r"Quelle formule donne le prix $P$, en euros, en fonction de la durée $t$, en heures ?",
            "choix": [
                r"$P = 5 + 7t$",
                r"$P = 7 + 5t$",
                r"$P = 12t$",
                r"$P = 5t + 7t$",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer la variable** : la durée $t$, en heures ; le prix dépend de $t$ (figure).
2. **Traduire l'énoncé** : on paie $5$ € une seule fois, puis $7$ € pour chacune des $t$ heures, soit $7 \times t$ : $P = 5 + 7t$.
3. **Tester sur une valeur simple** : pour $2$ h, $P = 5 + 7 \times 2 = 19$ € ; on retrouve bien $5 + 7 + 7$.

::: resultat
$P = 5 + 7t$.
:::

::: attention Erreur fréquente
Écrire $P = 12t$ : les $5$ € du gilet ne se paient qu'une fois, pas à chaque heure ($12 \times 2 = 24$ € au lieu de $19$ € pour $2$ h).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La formule du tableur",
            "partie": _TAB,
            "enonce": r"Dans un tableur, les durées sont écrites dans la colonne A, à partir de la cellule A2. Quelle formule faut-il saisir en B2, puis étirer vers le bas, pour calculer les prix ?",
            "choix": [
                r"`=5+7*A2`",
                r"`5+7*A2`",
                r"`=5+7A2`",
                r"`=5+7*B2`",
            ],
            "bonne": 0,
            "explication": r"""1. **Commencer par le signe** `=` : sans lui, le tableur affiche le texte au lieu de calculer (figure).
2. **Écrire le produit avec** `*` et **le nom de la cellule** de la durée : $7t$ devient `7*A2`.
3. **Étirer vers le bas** : le tableur remplace `A2` par `A3`, `A4`… et calcule le prix de chaque ligne.

::: resultat
On saisit `=5+7*A2` en B2, puis on étire vers le bas.
:::

::: attention Erreur fréquente
Écrire `=5+7A2` : le tableur ne comprend pas un produit sans le signe `*`.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Un point du graphique du prix",
            "partie": _REP,
            "enonce": r"Le point de coordonnées $(26\ ;\ 3)$ appartient à la représentation graphique du prix $P$ en fonction de la durée $t$.",
            "reponse": False,
            "explication": r"""1. **Placer chaque grandeur sur son axe** : la durée $t$ (grandeur de départ) se lit sur l'axe horizontal, le prix $P$ sur l'axe vertical ; un point s'écrit $(t\ ;\ P)$ (figure).
2. **Calculer** : pour $t = 3$, $P = 5 + 7 \times 3 = 26$ € ; le point du graphique est $(3\ ;\ 26)$.
3. **Conclure** : le point $(26\ ;\ 3)$ voudrait dire $26$ h de location pour $3$ €, ce qui est faux. L'affirmation est fausse.

::: resultat
Faux : le point du graphique est $(3\ ;\ 26)$, pas $(26\ ;\ 3)$.
:::

::: attention Erreur fréquente
Inverser les coordonnées : on écrit d'abord la valeur de l'axe horizontal (la durée), puis celle de l'axe vertical (le prix).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La distance au bout de 3 h",
            "partie": _LIR,
            "enonce": r"D'après le graphique, à quelle distance du ponton Noé se trouve-t-il au bout de $3$ h ? Répondre en km.",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4", "4,0"],
            "refusees": ["3", "6", "4,5"],
            "unite": "km",
            "placeholder": "une distance en km",
            "explication": r"""1. **Partir de l'axe horizontal** : on repère $3$ h (figure).
2. **Monter jusqu'à la courbe**, puis aller horizontalement jusqu'à l'axe vertical.
3. **Lire** : on arrive à $4$ km ; contrôle : de $6$ km à $2$ h $30$ min à $0$ km à $4$ h, Noé se rapproche de $4$ km par heure, donc $6 - 4 \times 0{,}5 = 4$ km.

::: resultat
Au bout de $3$ h, Noé est à $4$ km du ponton.
:::

::: attention Erreur fréquente
Partir de l'axe vertical et lire $3$ km : la valeur donnée ($3$ h) est une durée, elle se repère sur l'axe horizontal.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Lectures sur le graphique",
            "partie": _LIR,
            "enonce": r"D'après le graphique, cocher les affirmations vraies.",
            "choix": [
                r"Noé est à $3$ km du ponton au bout de $1$ h.",
                r"Noé est à $3$ km du ponton au bout de $3$ h $15$ min.",
                r"Noé n'est qu'une seule fois à $3$ km du ponton.",
                r"La plus grande distance au ponton est de $6$ km, atteinte au bout de $2$ h $30$ min.",
                r"Au bout de $4$ h, Noé est à $6$ km du ponton.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Chercher les instants où la distance vaut $3$ km** : on trace la droite horizontale à $3$ km ; elle coupe la courbe **deux** fois, à $1$ h et à $3$ h $15$ min (figure).
2. **Repérer le maximum** : le point le plus haut de la courbe est à $6$ km, au bout de $2$ h $30$ min.
3. **Lire la fin** : à $4$ h, la courbe revient à $0$ km : Noé est rentré au ponton.

::: resultat
Vraies : à $3$ km au bout de $1$ h ; à $3$ km au bout de $3$ h $15$ min ; maximum de $6$ km au bout de $2$ h $30$ min.
:::

::: attention Erreur fréquente
S'arrêter au premier point trouvé : il faut repérer **tous** les points communs de la droite horizontale et de la courbe.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le prix est-il proportionnel ?",
            "partie": _PRO,
            "enonce": r"Le prix $P = 5 + 7t$ est-il proportionnel à la durée de location $t$ ?",
            "choix": [
                r"Non : les points sont alignés, mais la droite ne passe pas par l'origine.",
                r"Oui : les points du graphique sont alignés.",
                r"Oui : le prix augmente quand la durée augmente.",
                r"Non : les points du graphique ne sont pas alignés.",
            ],
            "bonne": 0,
            "explication": r"""1. **Rappeler la propriété** : deux grandeurs sont proportionnelles si et seulement si leurs points sont alignés **avec l'origine** (figure).
2. **Regarder les points** : $(0\ ;\ 5)$, $(1\ ;\ 12)$, $(2\ ;\ 19)$… sont alignés (on ajoute $7$ € par heure), mais pour $t = 0$, $P = 5$ : la droite passe par $(0\ ;\ 5)$, pas par l'origine.
3. **Confirmer par les quotients** : $12 \div 1 = 12$ et $19 \div 2 = 9{,}5$ ne sont pas égaux.

::: resultat
Non : les points sont alignés, mais la droite ne passe pas par l'origine.
:::

::: attention Erreur fréquente
Conclure à la proportionnalité parce que les points sont alignés : la droite doit **aussi** passer par l'origine.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La durée de la pause",
            "partie": _ALL,
            "enonce": r"Pendant sa sortie, Noé fait une pause : sa distance au ponton ne change pas. Combien de minutes dure cette pause ?",
            "nature": "nombre",
            "reponses": ["30"],
            "acceptees": ["30"],
            "refusees": ["0,5", "2", "1,5"],
            "unite": "min",
            "placeholder": "une durée en minutes",
            "explication": r"""1. **Chercher la partie horizontale** (le palier) : la distance reste à $4{,}5$ km (figure).
2. **Lire ses extrémités** sur l'axe horizontal : de $1{,}5$ h ($1$ h $30$ min) à $2$ h.
3. **Calculer la durée** : $2$ h $- 1$ h $30$ min $= 30$ min.

::: resultat
La pause dure $30$ minutes.
:::

::: attention Erreur fréquente
Répondre $2$ (l'instant de la fin de la pause) : une durée est l'écart entre le début et la fin du palier.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La partie la plus rapide",
            "partie": _ALL,
            "enonce": r"Sur quelle partie de sa sortie Noé pagaie-t-il le plus vite ?",
            "choix": [
                r"Au retour, de $2$ h $30$ min à $4$ h : $6$ km en $1$ h $30$ min, soit $4$ km/h.",
                r"Au départ, de $0$ h à $1$ h $30$ min : $4{,}5$ km en $1$ h $30$ min, soit $3$ km/h.",
                r"De $2$ h à $2$ h $30$ min, car la courbe y monte jusqu'à son point le plus haut.",
                r"Pendant la pause, de $1$ h $30$ min à $2$ h.",
            ],
            "bonne": 0,
            "explication": r"""1. **Utiliser l'allure** : plus la courbe est raide (qu'elle monte ou qu'elle descende), plus la distance change vite (figure).
2. **Calculer la vitesse de chaque partie** : départ $4{,}5 \div 1{,}5 = 3$ km/h ; de $2$ h à $2$ h $30$ min, $1{,}5 \div 0{,}5 = 3$ km/h ; retour $6 \div 1{,}5 = 4$ km/h ; pause : $0$ km/h.
3. **Comparer** : la partie la plus raide est la descente du retour, à $4$ km/h.

::: resultat
Au retour, de $2$ h $30$ min à $4$ h, à $4$ km/h.
:::

::: attention Erreur fréquente
Croire qu'une courbe qui descend correspond à un ralentissement : ici, elle descend parce que Noé se rapproche du ponton, et c'est là qu'il va le plus vite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
