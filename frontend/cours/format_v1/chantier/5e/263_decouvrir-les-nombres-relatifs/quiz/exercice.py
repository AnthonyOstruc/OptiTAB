# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Découvrir les nombres relatifs » (5e, notion 263).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le jeu de piste du club de Maël : scores Rouge −3, Bleue 2,5, Verte −7,5, Jaune −0,5, Orange −1,5 ; carte au trésor
dans un repère : trésor T(−2 ; 3), cabane C(3 ; −1), puits P(0 ; −2), départ D(−5 ; −3).
Seule l'équipe Bleue a un score positif ; Verte à gauche de Rouge ; la plus grande distance à zéro est 7,5 (Verte) ;
opposé de −1,5 : 1,5 ; ordre croissant −7,5 < −3 < −1,5 < −0,5 < 2,5 ; seul entier strictement entre −3 et −1,5 : −2.
Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Des nombres pour aller « sous zéro »",
    "Se repérer sur une droite graduée",
    "Distance à zéro et opposé",
    "Se repérer dans le plan",
    "Comparer et ranger des nombres relatifs",
]
_ZERO, _DROITE, _DIST, _PLAN, _COMP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jeu de piste de Maël",
    "intro": "Une épreuve en 8 questions : signe, droite graduée, distance à zéro, opposé, coordonnées dans un repère, comparaison et rangement.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le club de Maël organise un jeu de piste. Chaque bonne réponse rapporte des points, chaque erreur en fait perdre : un score peut être négatif. Le tableau des scores est affiché (figure) ; la carte du trésor est un repère quadrillé.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un score positif",
            "partie": _ZERO,
            "enonce": r"Quelle équipe a un score positif ?",
            "choix": [r"L’équipe Bleue", r"L’équipe Jaune", r"L’équipe Rouge", r"L’équipe Orange"],
            "bonne": 0,
            "explication": r"""1. **Lire les signes** : Rouge $-3$, Verte $-7{,}5$, Jaune $-0{,}5$ et Orange $-1{,}5$ ont le signe $-$ (figure).
2. **Le score de l’équipe Bleue** : $2{,}5$ s’écrit sans signe, c’est $+2{,}5$.
3. **La conclusion** : seule l’équipe Bleue a un score positif ; les autres ont perdu plus de points qu’elles n’en ont gagné.

::: resultat
L’équipe Bleue ($2{,}5$ points).
:::

::: attention Erreur fréquente
Choisir l’équipe Jaune parce que $-0{,}5$ est « presque zéro » : il porte le signe $-$, il est strictement négatif.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Placer deux scores",
            "partie": _DROITE,
            "enonce": r"Sur une droite graduée, le point qui représente le score de l’équipe Verte ($-7{,}5$) est à gauche de celui de l’équipe Rouge ($-3$).",
            "reponse": True,
            "explication": r"""1. **Placer un nombre négatif** : on part de l’origine vers la gauche, de sa distance à zéro (figure).
2. **Les deux distances** : $-7{,}5$ est à $7{,}5$ unités à gauche de $0$ ; $-3$ à $3$ unités seulement.
3. **La position** : le point d’abscisse $-7{,}5$ est donc plus à gauche que celui d’abscisse $-3$ : l’affirmation est vraie.

::: resultat
Vrai : $-7{,}5$ est à gauche de $-3$.
:::

::: attention Erreur fréquente
Placer $-7{,}5$ à droite de $-3$ « parce que $7{,}5 > 3$ » : à gauche de l’origine, plus la distance à zéro est grande, plus le point est loin vers la gauche.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La plus grande distance à zéro",
            "partie": _DIST,
            "enonce": r"Parmi les cinq scores, celui de l’équipe Bleue ($2{,}5$) est celui dont la distance à zéro est la plus grande.",
            "reponse": False,
            "explication": r"""1. **La distance à zéro** : c’est le nombre sans son signe (figure).
2. **Les cinq distances** : $3$ ; $2{,}5$ ; $7{,}5$ ; $0{,}5$ ; $1{,}5$.
3. **La plus grande** : $7{,}5$, celle de l’équipe Verte ; $2{,}5$ est le plus grand **score**, pas la plus grande distance à zéro : l’affirmation est fausse.

::: resultat
Faux : la plus grande distance à zéro est $7{,}5$ (équipe Verte).
:::

::: attention Erreur fréquente
Confondre « le plus grand nombre » et « le plus loin de zéro » : $-7{,}5$ est le plus petit score mais le plus éloigné de zéro.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La carte joker",
            "partie": _DIST,
            "enonce": r"L’équipe Orange ($-1{,}5$) joue la carte joker : son score est remplacé par son opposé. Quel est son nouveau score ?",
            "nature": "nombre",
            "reponses": ["1,5"],
            "placeholder": "nouveau score",
            "acceptees": ["1,5", "1.5", "+1,5"],
            "refusees": ["-1,5", "0", "15"],
            "explication": r"""1. **La définition** : deux nombres opposés ont la même distance à zéro et des signes contraires (figure).
2. **La distance à zéro** : celle de $-1{,}5$ est $1{,}5$.
3. **L’opposé** : on change le signe : l’opposé de $-1{,}5$ est $1{,}5$ ; le nouveau score est $1{,}5$ point.

::: resultat
$1{,}5$
:::

::: attention Erreur fréquente
Garder le signe $-$ : l’opposé d’un nombre négatif est toujours positif.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les coordonnées du trésor",
            "partie": _PLAN,
            "enonce": r"Sur la carte (figure), quelles sont les coordonnées du trésor $T$ ?",
            "figure": "x_carte",
            "choix": [r"$(-2\,;\,3)$", r"$(3\,;\,-2)$", r"$(2\,;\,3)$", r"$(-3\,;\,2)$"],
            "bonne": 0,
            "explication": r"""1. **L’abscisse** : depuis $T$, on descend verticalement jusqu’à l’axe horizontal : on arrive à $-2$ (figure).
2. **L’ordonnée** : depuis $T$, on va horizontalement jusqu’à l’axe vertical : on arrive à $3$.
3. **L’écriture** : l’abscisse d’abord, puis l’ordonnée : $T(-2\,;\,3)$.

::: resultat
$T(-2\,;\,3)$
:::

::: attention Erreur fréquente
Écrire l’ordonnée en premier, $(3\,;\,-2)$ : c’est un autre point ; l’abscisse vient toujours en premier.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire la carte",
            "partie": _PLAN,
            "enonce": r"Sur la carte (figure), on a placé la cabane $C$, le puits $P$ et le départ $D$. Cocher toutes les affirmations vraies.",
            "figure": "x_carte",
            "choix": [
                r"Le puits $P$ est sur l’axe des ordonnées.",
                r"La cabane $C$ a une abscisse négative.",
                r"Le départ $D$ a ses deux coordonnées négatives.",
                r"Le départ $D$ a pour coordonnées $(-3\,;\,-5)$.",
                r"La cabane $C$ a pour ordonnée $-1$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Les coordonnées** : $C(3\,;\,-1)$, $P(0\,;\,-2)$ et $D(-5\,;\,-3)$ (figure).
2. **Les axes** : l’abscisse de $P$ est nulle, donc $P$ est sur l’axe des ordonnées ; l’abscisse de $C$ est $3$, positive.
3. **Les signes** : $D$ est à gauche de l’axe vertical et sous l’axe horizontal : ses deux coordonnées, $-5$ et $-3$, sont négatives ; $(-3\,;\,-5)$ inverse l’abscisse et l’ordonnée.

::: resultat
Vraies : $P$ est sur l’axe des ordonnées ; $D$ a ses deux coordonnées négatives ; $C$ a pour ordonnée $-1$.
:::

::: attention Erreur fréquente
Croire qu’un point sur l’axe des ordonnées a une ordonnée nulle : c’est son **abscisse** qui est nulle.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le classement",
            "partie": _COMP,
            "enonce": r"Quel est l’ordre croissant des cinq scores ?",
            "choix": [
                r"$-7{,}5 < -3 < -1{,}5 < -0{,}5 < 2{,}5$",
                r"$-0{,}5 < -1{,}5 < -3 < -7{,}5 < 2{,}5$",
                r"$2{,}5 < -0{,}5 < -1{,}5 < -3 < -7{,}5$",
                r"$-7{,}5 < -3 < -0{,}5 < -1{,}5 < 2{,}5$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les négatifs avant le positif** : $-7{,}5$, $-3$, $-1{,}5$ et $-0{,}5$ sont plus petits que $2{,}5$ (figure).
2. **Entre négatifs** : le plus petit est le plus éloigné de zéro : $-7{,}5 < -3 < -1{,}5 < -0{,}5$.
3. **L’ordre croissant** : du plus petit au plus grand, $-7{,}5 < -3 < -1{,}5 < -0{,}5 < 2{,}5$.

::: resultat
$-7{,}5 < -3 < -1{,}5 < -0{,}5 < 2{,}5$
:::

::: attention Erreur fréquente
Ranger les négatifs comme leurs distances à zéro ($-0{,}5$ avant $-7{,}5$) : c’est l’inverse, $-7{,}5$ est le plus à gauche.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’équipe Violette",
            "partie": _COMP,
            "enonce": r"L’équipe Violette arrive en retard. Son score est un nombre entier strictement compris entre ceux des équipes Rouge ($-3$) et Orange ($-1{,}5$). Quel est ce score ?",
            "nature": "nombre",
            "reponses": ["-2"],
            "placeholder": "score",
            "acceptees": ["-2"],
            "refusees": ["2", "-1", "-3"],
            "explication": r"""1. **L’intervalle** : on cherche un nombre $x$ tel que $-3 < x < -1{,}5$, entre les deux points sur la droite graduée (figure).
2. **Les entiers** : $-3$ est exclu (strictement), $-1$ est à droite de $-1{,}5$ ; il reste $-2$.
3. **Le contrôle** : $-3 < -2 < -1{,}5$ : le score de l’équipe Violette est $-2$.

::: resultat
$-2$
:::

::: attention Erreur fréquente
Proposer $-1$ « car $1$ est entre $1{,}5$ et $3$ » : entre $-3$ et $-1{,}5$, $-1$ est trop à droite, puisque $-1{,}5 < -1$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
