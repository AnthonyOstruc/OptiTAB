# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Symétries et demi-tour » (5e, notion 275).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le logo de Malik (figure) : quadrillage de 1 cm ; triangle EFG rectangle en E (EF = 3 cm, EG = 4 cm, FG = 5 cm),
axe vertical (d), centre O sur (d). E1F1G1 = symétrique par rapport à (d) ; E2F2G2 = image par le demi-tour de
centre O. GG1 = 10 carreaux ; E2 : 10 à droite et 4 plus bas ; G2 : 12 carreaux sous G ; aire 6 cm², périmètre
12 cm ; 4e triangle = image de E1F1G1 par le demi-tour ; E1F1G1 → E2F2G2 : symétrie d'axe (h), pas un demi-tour ;
comparaison des deux symétries. Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La symétrie axiale (rappels)",
    "Le demi-tour (symétrie centrale)",
    "Propriétés du demi-tour",
    "Axes et centres de symétrie d'une figure",
    "Comparer les deux symétries",
]
_AXI, _DEM, _PRO, _AXC, _CMP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le logo de Malik",
    "intro": "Une épreuve en 8 questions : placer des symétriques sur quadrillage, utiliser les propriétés du demi-tour, chercher un centre de symétrie et comparer les deux symétries.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Malik dessine le logo du club de jeux de son collège sur un quadrillage dont les carreaux mesurent $1$ cm (figure). Le motif de départ est le triangle $EFG$, rectangle en $E$, avec $EF = 3$ cm, $EG = 4$ cm et $FG = 5$ cm. La droite $(d)$ est verticale et le point $O$ est sur $(d)$. Malik ajoute le triangle $E_1F_1G_1$, symétrique de $EFG$ par rapport à $(d)$, et le triangle $E_2F_2G_2$, image de $EFG$ par le demi-tour de centre $O$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le point G₁",
            "partie": _AXI,
            "enonce": r"À combien de carreaux du point $G$ Malik doit-il placer $G_1$, le symétrique de $G$ par rapport à $(d)$ ?",
            "choix": [r"$10$ carreaux", r"$5$ carreaux", r"$15$ carreaux", r"$20$ carreaux"],
            "bonne": 0,
            "explication": r"""1. **Distance à l’axe** : $G$ est à $5$ carreaux à gauche de $(d)$, sur une ligne horizontale du quadrillage (figure).
2. **Reporter** : $G_1$ est sur la même ligne, à $5$ carreaux à droite de $(d)$, car $(d)$ est la médiatrice de $[GG_1]$.
3. **Additionner** : $GG_1 = 5 + 5 = 10$ ; on obtient $10$ carreaux.

::: resultat
$G_1$ est à $10$ carreaux de $G$.
:::

::: attention Erreur fréquente
Répondre $5$ carreaux : c’est seulement la distance de $G$ à l’axe ; $G_1$ est de l’autre côté de $(d)$, à la même distance.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le chemin de Jade",
            "partie": _DEM,
            "enonce": r"Pour placer $E_2$, Jade compte le chemin de $E$ à $O$ : $5$ carreaux vers la droite et $2$ vers le bas ; elle refait ce chemin à partir de $O$. Elle affirme : « $E_2$ est à $10$ carreaux à droite de $E$ et à $4$ carreaux plus bas. »",
            "reponse": True,
            "explication": r"""1. **Le chemin** : de $E$ à $O$, on compte $5$ carreaux vers la droite et $2$ vers le bas (figure).
2. **Le refaire** : à partir de $O$, encore $5$ vers la droite et $2$ vers le bas : on arrive en $E_2$, et $O$ est le milieu de $[EE_2]$.
3. **Additionner** : $5 + 5 = 10$ carreaux vers la droite et $2 + 2 = 4$ vers le bas ; on obtient bien la position annoncée par Jade.

::: resultat
Vrai : $E_2$ est à $10$ carreaux à droite de $E$ et à $4$ carreaux plus bas.
:::

::: attention Erreur fréquente
Faire le chemin inverse à partir de $O$ ($5$ vers la gauche, $2$ vers le haut) : on revient en $E$ au lieu d’aller de l’autre côté de $O$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le point G₂",
            "partie": _DEM,
            "enonce": r"De combien de carreaux le point $G_2$ est-il plus bas que le point $G$ ?",
            "reponses": ["12"],
            "nature": "nombre",
            "unite": "carreaux",
            "acceptees": ["12"],
            "refusees": ["6", "10", "24"],
            "explication": r"""1. **Le chemin de $G$ à $O$** : $5$ carreaux vers la droite et $6$ vers le bas (figure).
2. **Le même chemin à partir de $O$** : encore $5$ vers la droite et $6$ vers le bas ; on arrive en $G_2$.
3. **Additionner** : $6 + 6 = 12$ ; on obtient $G_2$ à $12$ carreaux sous $G$.

::: resultat
$G_2$ est $12$ carreaux plus bas que $G$.
:::

::: attention Erreur fréquente
S’arrêter en $O$ : $6$ carreaux, ce n’est que la moitié du chemin, puisque $O$ est le milieu de $[GG_2]$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’aire de l’image",
            "partie": _PRO,
            "enonce": r"Quelle est l’aire du triangle $E_2F_2G_2$ ?",
            "choix": [r"$6$ cm$^2$", r"$12$ cm$^2$", r"$3$ cm$^2$", r"$7$ cm$^2$"],
            "bonne": 0,
            "explication": r"""1. **La propriété** : le demi-tour conserve les longueurs et les angles ; $E_2F_2G_2$ est rectangle en $E_2$, avec $E_2F_2 = 3$ cm et $E_2G_2 = 4$ cm (figure).
2. **La formule** : $\mathcal{A} = \dfrac{E_2F_2 \times E_2G_2}{2} = \dfrac{3 \times 4}{2} = \dfrac{12}{2}$.
3. **Calculer** : on obtient $\mathcal{A} = 6$ cm$^2$, la même aire que $EFG$.

::: resultat
$\mathcal{A} = 6$ cm$^2$.
:::

::: attention Erreur fréquente
Croire que le « demi »-tour divise l’aire par $2$ : on trouverait $3$ cm$^2$, alors que la figure tourne sans changer de taille. Et sans diviser par $2$ dans la formule, on trouve $12$ cm$^2$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le périmètre de l’image",
            "partie": _PRO,
            "enonce": r"Quel est le périmètre du triangle $E_2F_2G_2$, en cm ?",
            "reponses": ["12"],
            "nature": "nombre",
            "unite": "cm",
            "acceptees": ["12"],
            "refusees": ["6", "7", "24"],
            "explication": r"""1. **Conservation des longueurs** : $E_2F_2 = EF = 3$ cm, $E_2G_2 = EG = 4$ cm et $F_2G_2 = FG = 5$ cm (figure).
2. **Le périmètre** : on additionne les longueurs des trois côtés.
3. **Calculer** : on obtient $3 + 4 + 5 = 12$ cm.

::: resultat
Le périmètre de $E_2F_2G_2$ est $12$ cm.
:::

::: attention Erreur fréquente
Oublier le grand côté : $3 + 4 = 7$ cm ne fait pas le tour du triangle ; le côté $[F_2G_2]$, en biais sur le quadrillage, mesure $5$ cm comme $[FG]$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un quatrième triangle",
            "partie": _AXC,
            "enonce": r"Malik veut ajouter un quatrième triangle pour que $O$ soit un centre de symétrie du logo formé par $EFG$, $E_1F_1G_1$, $E_2F_2G_2$ et ce nouveau triangle. Lequel doit-il ajouter ?",
            "choix": [r"L’image de $E_1F_1G_1$ par le demi-tour de centre $O$", r"L’image de $EFG$ par le demi-tour de centre $O$",
                      r"L’image de $E_2F_2G_2$ par le demi-tour de centre $O$", r"Le symétrique de $EFG$ par rapport à la droite $(EG)$"],
            "bonne": 0,
            "explication": r"""1. **La condition** : $O$ est un centre de symétrie du logo si l’image de chaque triangle par le demi-tour de centre $O$ est aussi dans le logo (figure).
2. **Ce qui est déjà là** : $EFG$ a pour image $E_2F_2G_2$, et $E_2F_2G_2$ a pour image $EFG$ ; ces images sont déjà dessinées. Le symétrique de $EFG$ par rapport à $(EG)$ serait à gauche de $EFG$, et son image ne serait pas dans le logo.
3. **Ce qui manque** : l’image de $E_1F_1G_1$ ; on obtient le triangle $E_3F_3G_3$, sous $EFG$. Avec lui, les quatre triangles s’échangent deux à deux et $O$ est un centre de symétrie.

::: resultat
Il faut ajouter l’image de $E_1F_1G_1$ par le demi-tour de centre $O$.
:::

::: attention Erreur fréquente
Ajouter l’image de $EFG$ : c’est $E_2F_2G_2$, déjà dessiné ; le triangle $E_1F_1G_1$, lui, n’aurait toujours pas d’image dans le logo.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "L’affirmation de Nora",
            "partie": _CMP,
            "enonce": r"Nora affirme : « Le triangle $E_2F_2G_2$ est l’image du triangle $E_1F_1G_1$ par un demi-tour. »",
            "reponse": False,
            "explication": r"""1. **Tester le demi-tour** : si c’en était un, les segments $[E_1E_2]$ et $[F_1F_2]$ auraient le même milieu, le centre (figure).
2. **Les milieux** : $[E_1E_2]$ et $[F_1F_2]$ sont verticaux, sur deux colonnes différentes ; leurs milieux sont deux points différents : ce n’est pas un demi-tour.
3. **La bonne transformation** : la droite horizontale $(h)$ qui passe par $O$ est la médiatrice de $[E_1E_2]$, de $[F_1F_2]$ et de $[G_1G_2]$ ; on obtient $E_2F_2G_2$ par la symétrie d’axe $(h)$ : en pliant, les deux triangles se superposent.

::: resultat
Faux : $E_2F_2G_2$ est le symétrique de $E_1F_1G_1$ par rapport à la droite horizontale $(h)$ qui passe par $O$.
:::

::: attention Erreur fréquente
Conclure avec un seul segment : $[E_1E_2]$ et $[G_1G_2]$ ont bien le même milieu, mais pas $[F_1F_2]$ ; pour un demi-tour, il faut un milieu commun à tous les segments.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparer les deux images",
            "partie": _CMP,
            "enonce": r"On compare les deux images de $EFG$ : $E_1F_1G_1$, obtenue par la symétrie d’axe $(d)$, et $E_2F_2G_2$, obtenue par le demi-tour de centre $O$. Cocher toutes les affirmations justes.",
            "choix": [
                r"$E_1F_1G_1$ est « retourné » par rapport à $EFG$, alors que $E_2F_2G_2$ a tourné.",
                r"Les droites $(FG)$ et $(F_1G_1)$ sont parallèles.",
                r"Les droites $(FG)$ et $(F_2G_2)$ sont parallèles.",
                r"Par le demi-tour de centre $O$, seul le point $O$ ne bouge pas.",
                r"Par la symétrie d’axe $(d)$, seul le point $O$ ne bouge pas.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Retourné ou tourné** : $EFG$ se lit dans le sens inverse des aiguilles d’une montre, $E_1F_1G_1$ dans l’autre sens : il est retourné ; $E_2F_2G_2$ se lit dans le même sens que $EFG$ : il a tourné (figure).
2. **Les directions** : le demi-tour transforme une droite en une droite parallèle, donc $(F_2G_2) \parallel (FG)$ ; la symétrie axiale ne garde pas cette direction : $(F_1G_1)$ penche dans l’autre sens que $(FG)$.
3. **Les points fixes** : par le demi-tour, seul $O$ ne bouge pas ; par la symétrie d’axe $(d)$, tous les points de $(d)$ restent fixes, pas seulement $O$.

::: resultat
Vraies : $E_1F_1G_1$ est retourné et $E_2F_2G_2$ a tourné ; $(FG) \parallel (F_2G_2)$ ; seul $O$ est fixe par le demi-tour.
:::

::: attention Erreur fréquente
Croire que la symétrie axiale garde les directions comme le demi-tour : seules les droites parallèles ou perpendiculaires à l’axe gardent leur direction.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
