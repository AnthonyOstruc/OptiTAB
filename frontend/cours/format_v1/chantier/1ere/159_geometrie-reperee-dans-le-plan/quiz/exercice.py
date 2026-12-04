# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Géométrie repérée dans le plan » (notion 159).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Antenne-relais en Ω(2;3), portée 5 km (repère orthonormé d'unité 1 km) ; route passant par le village V(9;2),
de vecteur normal n(1;2) : x + 2y − 13 = 0. ΩV = √50 > 7 ; projeté de Ω sur la route H(3;5) (perpendiculaire
y = 2x − 1) ; ΩH = √5 < 5 : deux points communs E(−1;7) et F(7;3) ; tronçon couvert EF = 4√5 ≈ 8,94 km.
L'énoncé ne trace pas la route (son équation et ses points communs avec le cercle sont demandés).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une antenne-relais au bord d'une route",
    "intro": "Une épreuve en 7 questions : équation d'une droite, distance entre deux points, projeté orthogonal, distance à une droite, position d'une droite et d'un cercle, points d'intersection et longueur.",
    "duree": 25,
    "parties": [
        "Vecteur normal et équation de droite",
        "Projeté orthogonal d’un point sur une droite",
        "Équation d’un cercle",
        "Méthodes et configurations",
    ],
    "contexte": r"""Un opérateur installe une antenne-relais au point $\Omega(2\,;3)$ ; elle couvre le disque de centre $\Omega$ et de rayon $5$ km. Le plan est muni d'un repère orthonormé d'unité $1$ km (figure).

Une route rectiligne passe par le village $V(9\,;2)$ et admet $\vec{n}\,(1\,;2)$ pour vecteur normal. On veut savoir si la route traverse la zone couverte et sur quelle longueur.

Les distances sont en kilomètres ; les valeurs approchées sont arrondies au centième.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Équation de la route",
            "partie": "Vecteur normal et équation de droite",
            "enonce": r"Quelle est une équation cartésienne de la route ?",
            "choix": [r"$x + 2y - 13 = 0$", r"$2x - y - 16 = 0$", r"$x + 2y + 13 = 0$", r"$x + 2y - 9 = 0$"],
            "bonne": 0,
            "explication": r"""1. **Méthode** : $M(x\,;y)$ est sur la route si et seulement si $\overrightarrow{VM} \cdot \vec{n} = 0$, avec $\overrightarrow{VM}\,(x - 9\,;y - 2)$.
2. **Équation** : $1(x - 9) + 2(y - 2) = 0$, soit $x - 9 + 2y - 4 = 0$, c'est-à-dire $x + 2y - 13 = 0$.
3. **Contrôle** : $V$ vérifie l'équation : $9 + 2 \times 2 - 13 = 0$ (figure).

::: resultat
La route a pour équation $x + 2y - 13 = 0$.
:::

::: attention Erreur fréquente
Utiliser $\vec{n}$ comme vecteur **directeur** : on obtient $2x - y - 16 = 0$, qui passe bien par $V$ mais est perpendiculaire à la route.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Distance entre deux points",
            "partie": "Équation d’un cercle",
            "enonce": r"Le village $V$ est à moins de $7$ km de l'antenne.",
            "reponse": False,
            "explication": r"""1. **Distance** : $\overrightarrow{\Omega V}\,(7\,;-1)$, donc $\Omega V = \sqrt{7^2 + (-1)^2} = \sqrt{50}$.
2. **Comparaison** : $7 = \sqrt{49}$ et $50 > 49$, donc $\Omega V > 7$ ($\Omega V \approx 7{,}07$ km).
3. **Lien avec les cercles** : $\Omega V^2 = 50 > 7^2$, donc $V$ est à l'extérieur du cercle de centre $\Omega$ et de rayon $7$ ; a fortiori, il est hors de la zone couverte, car $50 > 5^2$ (figure).

::: resultat
Faux : $\Omega V = \sqrt{50} \approx 7{,}07$ km, un peu plus de $7$ km.
:::

::: attention Erreur fréquente
Conclure « à l'œil » sur la figure : $\sqrt{50}$ et $7$ sont trop proches. On compare les carrés, $50$ et $49$, sans arrondir.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Projeté de l'antenne sur la route",
            "partie": "Projeté orthogonal d’un point sur une droite",
            "enonce": r"Remettre dans l'ordre les étapes du calcul des coordonnées du projeté orthogonal $H$ de $\Omega$ sur la route.",
            "etapes": [
                r"Prendre le vecteur directeur $(-2\,;1)$ de la route comme vecteur normal de la perpendiculaire $\Delta$ passant par $\Omega$",
                r"Écrire $\Delta : -2(x - 2) + (y - 3) = 0$, soit $y = 2x - 1$",
                r"Remplacer dans l'équation de la route : $x + 2(2x - 1) - 13 = 0$, d'où $x = 3$",
                r"Conclure : $H(3\,;5)$, puis vérifier que $H$ est bien sur la route",
            ],
            "explication": r"""1. **Vecteur normal de $\Delta$** : la route $x + 2y - 13 = 0$ est dirigée par $(-b\,;a) = (-2\,;1)$, qui est normal à la perpendiculaire $\Delta$.
2. **Équation de $\Delta$** (passant par $\Omega(2\,;3)$) : $-2(x - 2) + (y - 3) = 0$, soit $-2x + y + 1 = 0$, ou $y = 2x - 1$.
3. **Intersection** : $x + 2(2x - 1) - 13 = 0$, soit $5x - 15 = 0$, donc $x = 3$ et $y = 2 \times 3 - 1 = 5$.
4. **Contrôle** : $3 + 2 \times 5 - 13 = 0$ : $H(3\,;5)$ est bien sur la route (figure).

::: resultat
Vecteur normal de $\Delta$, équation de $\Delta$, intersection, conclusion : $H(3\,;5)$.
:::

::: attention Erreur fréquente
Prendre $\vec{n}\,(1\,;2)$ comme vecteur normal de $\Delta$ : on obtiendrait une droite parallèle à la route, qui ne la coupe jamais.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Distance de l'antenne à la route",
            "partie": "Projeté orthogonal d’un point sur une droite",
            "enonce": r"Calculer la distance $\Omega H$ de l'antenne à la route, en km (valeur exacte, ou arrondie au centième).",
            "nature": "nombre",
            "reponses": ["√5"],
            "placeholder": "par exemple 2√3",
            "unite": "km",
            "tolerance": 0.005,
            "acceptees": ["√5", "2,24", "2.24"],
            "refusees": ["5", "√50", "3", "2"],
            "explication": r"""1. **Méthode** : la distance d'un point à une droite est la distance au projeté orthogonal : c'est $\Omega H$.
2. **Coordonnées** : $\overrightarrow{\Omega H}\,(3 - 2\,;5 - 3) = (1\,;2)$.
3. **Calcul** : $\Omega H = \sqrt{1^2 + 2^2} = \sqrt{5} \approx 2{,}24$ km (figure).

::: resultat
$\Omega H = \sqrt{5} \approx 2{,}24$ km.
:::

::: attention Erreur fréquente
Oublier la racine ($\Omega H^2 = 5$ n'est pas la distance), ou calculer $\Omega V$ : $V$ est sur la route, mais ce n'est pas le point le plus proche de l'antenne.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Position de la route et du cercle",
            "partie": "Méthodes et configurations",
            "enonce": r"Que peut-on en déduire pour la route et le cercle de centre $\Omega$ et de rayon $5$ ?",
            "choix": [
                r"La route coupe le cercle en deux points : elle traverse la zone couverte",
                r"La route est tangente au cercle",
                r"La route ne rencontre pas le cercle",
                r"On ne peut pas conclure sans calculer les points d'intersection",
            ],
            "bonne": 0,
            "explication": r"""1. **Méthode** : on compare la distance du centre à la droite, $\Omega H$, au rayon $r = 5$.
2. **Comparaison** : $\Omega H = \sqrt{5} \approx 2{,}24 < 5$.
3. **Conclusion** : la route coupe le cercle en deux points ; le tronçon situé entre eux est dans la zone couverte (figure).

::: resultat
$\Omega H \lt r$ : la route coupe le cercle en deux points.
:::

::: attention Erreur fréquente
Croire qu'il faut résoudre un système pour conclure : la comparaison de $\Omega H$ et de $r$ suffit pour connaître la position.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Points communs à la route et au cercle",
            "partie": "Méthodes et configurations",
            "enonce": r"Parmi les points suivants, lesquels sont à la fois sur la route et sur le cercle de centre $\Omega$ et de rayon $5$ ?",
            "choix": [r"$E(-1\,;7)$", r"$F(7\,;3)$", r"$H(3\,;5)$", r"$V(9\,;2)$", r"$G(1\,;6)$"],
            "bonnes": [0, 1],
            "explication": r"""1. **Méthode** : on résout le système formé par la route, $x = 13 - 2y$, et le cercle, $(x - 2)^2 + (y - 3)^2 = 25$.
2. **Substitution** : $(11 - 2y)^2 + (y - 3)^2 = 25$, soit $5y^2 - 50y + 105 = 0$, c'est-à-dire $y^2 - 10y + 21 = 0$.
3. **Racines** : $y = 7$ ou $y = 3$, d'où $x = -1$ ou $x = 7$ : les points $E(-1\,;7)$ et $F(7\,;3)$.
4. **Les autres** : $H$, $V$ et $G$ sont bien sur la route, mais $\Omega H^2 = 5$, $\Omega G^2 = 1 + 9 = 10$ (intérieur du cercle) et $\Omega V^2 = 50$ (extérieur) sont différents de $25$ (figure).

::: resultat
$E(-1\,;7)$ et $F(7\,;3)$.
:::

::: attention Erreur fréquente
Vérifier seulement l'équation de la route : les cinq points y sont ! Il faut aussi tester l'équation du cercle.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Longueur du tronçon couvert",
            "partie": "Méthodes et configurations",
            "enonce": r"Calculer la longueur $EF$ du tronçon de route situé dans la zone couverte, en km (valeur exacte, ou arrondie au centième).",
            "nature": "nombre",
            "reponses": ["4√5"],
            "placeholder": "par exemple 3√2",
            "unite": "km",
            "tolerance": 0.005,
            "acceptees": ["4√5", "√80", "8,94", "8.94"],
            "refusees": ["80", "10", "8", "2√5", "4√3"],
            "explication": r"""1. **Coordonnées** : $\overrightarrow{EF}\,(7 - (-1)\,;3 - 7) = (8\,;-4)$.
2. **Longueur** : $EF = \sqrt{8^2 + (-4)^2} = \sqrt{80} = 4\sqrt{5} \approx 8{,}94$ km.
3. **Contrôle par Pythagore** : dans le triangle $\Omega HE$ rectangle en $H$, $HE = \sqrt{25 - 5} = \sqrt{20} = 2\sqrt{5}$, et $H$ est le milieu de $[EF]$ : $EF = 4\sqrt{5}$ (figure).

::: resultat
$EF = 4\sqrt{5} \approx 8{,}94$ km.
:::

::: attention Erreur fréquente
Donner $EF^2 = 80$, ou seulement la demi-longueur $HE = 2\sqrt{5}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
    ],
}
