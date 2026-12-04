# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Calcul vectoriel et produit scalaire » (notion 158).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Régate : bouées A(1;1), B(9;7), C(5;9) dans un repère orthonormé d'unité 100 m.
AB(8;6), AC(4;8) : AB·AC = 80 ; AB = 10 (1 000 m), AC = √80 = 4√5 ; cos BAC = 2/√5, BAC ≈ 26,6° ;
CA·CB = 0 (rectangle en C) ; projeté H de C sur (AB) : AH = 8 (800 m), CH = 4 (400 m), HB = 2 (200 m) ;
I milieu de [AB] : CA² + CB² = 2CI² + AB²/2, CI = 5 (500 m).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le parcours d'une régate",
    "intro": "Une épreuve en 7 questions : produit scalaire en coordonnées, longueur, angle, angle droit, projeté orthogonal, distance à une droite et formule de la médiane.",
    "duree": 25,
    "parties": [
        "Définition du produit scalaire",
        "Produit scalaire et projection orthogonale",
        "Dans un repère orthonormé",
        "Applications au triangle et au cercle",
    ],
    "contexte": r"""Pour une régate, le comité de course mouille trois bouées $A$, $B$ et $C$. La carte du plan d'eau est munie d'un repère orthonormé d'unité $100$ m (figure) : $A(1\,;1)$, $B(9\,;7)$ et $C(5\,;9)$. Les voiliers font le tour $A \to B \to C \to A$.

Les longueurs se calculent dans le repère, puis se convertissent en mètres ; les angles sont arrondis au dixième de degré.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Produit scalaire en coordonnées",
            "partie": "Dans un repère orthonormé",
            "enonce": r"Calculer le produit scalaire $\overrightarrow{AB} \cdot \overrightarrow{AC}$ (dans l'unité du repère).",
            "nature": "nombre",
            "reponses": ["80"],
            "placeholder": "un nombre",
            "acceptees": ["80", "80,0", "160/2"],
            "refusees": ["88", "20", "-80", "48", "108"],
            "explication": r"""1. **Coordonnées des vecteurs** (extrémité moins origine) : $\overrightarrow{AB}\,(9 - 1\,;7 - 1) = (8\,;6)$ et $\overrightarrow{AC}\,(5 - 1\,;9 - 1) = (4\,;8)$.
2. **Formule** : dans un repère orthonormé, $\overrightarrow{AB} \cdot \overrightarrow{AC} = xx' + yy'$.
3. **Calcul** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = 8 \times 4 + 6 \times 8 = 32 + 48 = 80$ (figure).

::: resultat
$\overrightarrow{AB} \cdot \overrightarrow{AC} = 80$.
:::

::: attention Erreur fréquente
Multiplier les coordonnées des points ($9 \times 5 + 7 \times 9$) au lieu de celles des vecteurs, ou croiser les coordonnées ($8 \times 8 + 6 \times 4 = 88$).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Longueur d'un bord",
            "partie": "Dans un repère orthonormé",
            "enonce": r"Quelle est la longueur réelle du premier bord, de la bouée $A$ à la bouée $B$ ?",
            "choix": [r"$1\,000$ m", r"$1\,400$ m", r"$100$ m", r"$10$ m"],
            "bonne": 0,
            "explication": r"""1. **Norme** : dans un repère orthonormé, $AB = \|\overrightarrow{AB}\| = \sqrt{8^2 + 6^2}$.
2. **Calcul** : $AB = \sqrt{64 + 36} = \sqrt{100} = 10$ unités.
3. **Conversion** : une unité vaut $100$ m, donc $AB = 10 \times 100 = 1\,000$ m (figure).

::: resultat
Le premier bord mesure $1\,000$ m.
:::

::: attention Erreur fréquente
Additionner les déplacements horizontal et vertical ($800 + 600 = 1\,400$ m) : le bateau va en ligne droite, on applique Pythagore. Ne pas oublier non plus la conversion d'unité ($10$ unités et non $10$ m).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Angle d'un triangle",
            "partie": "Définition du produit scalaire",
            "enonce": r"Calculer la mesure de l'angle $\widehat{BAC}$ au départ de la bouée $A$, en degrés, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["26,6"],
            "placeholder": "un nombre",
            "unite": "°",
            "tolerance": 0.05,
            "acceptees": ["26,6", "26,57", "26.6"],
            "refusees": ["63,4", "0,894", "26", "153,4", "27"],
            "explication": r"""1. **Méthode** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AC \times \cos\widehat{BAC}$, donc $\cos\widehat{BAC} = \dfrac{\overrightarrow{AB} \cdot \overrightarrow{AC}}{AB \times AC}$.
2. **Longueurs** : $AB = 10$ et $AC = \sqrt{4^2 + 8^2} = \sqrt{80} = 4\sqrt{5}$.
3. **Cosinus** : $\cos\widehat{BAC} = \dfrac{80}{10 \times \sqrt{80}} = \dfrac{8}{\sqrt{80}} = \dfrac{2}{\sqrt{5}} \approx 0{,}894$.
4. **Angle** : avec la touche $\cos^{-1}$ (en mode degrés), $\widehat{BAC} \approx 26{,}6^\circ$ (figure).

::: resultat
$\widehat{BAC} \approx 26{,}6^\circ$.
:::

::: attention Erreur fréquente
Donner le cosinus ($0{,}894$) au lieu de l'angle, ou laisser la calculatrice en mode radians (on lirait $0{,}46$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Angle droit",
            "partie": "Applications au triangle et au cercle",
            "enonce": r"Le parcours $ABC$ forme un triangle rectangle en $C$.",
            "reponse": True,
            "explication": r"""1. **Méthode** : le triangle est rectangle en $C$ si et seulement si $\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$.
2. **Coordonnées** : $\overrightarrow{CA}\,(1 - 5\,;1 - 9) = (-4\,;-8)$ et $\overrightarrow{CB}\,(9 - 5\,;7 - 9) = (4\,;-2)$.
3. **Calcul** : $\overrightarrow{CA} \cdot \overrightarrow{CB} = (-4) \times 4 + (-8) \times (-2) = -16 + 16 = 0$.
4. **Conclusion** : l'angle en $C$ est droit ; $C$ est donc sur le cercle de diamètre $[AB]$ (figure).

::: resultat
Vrai : $\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$, le triangle est rectangle en $C$.
:::

::: attention Erreur fréquente
Tester l'angle au mauvais sommet : pour un angle droit en $C$, les deux vecteurs doivent partir de $C$ ($\overrightarrow{CA}$ et $\overrightarrow{CB}$), pas de $A$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Projeté orthogonal",
            "partie": "Produit scalaire et projection orthogonale",
            "enonce": r"On note $H$ le projeté orthogonal de la bouée $C$ sur la droite $(AB)$. À l'aide du produit scalaire, calculer la distance $AH$, en mètres.",
            "nature": "nombre",
            "reponses": ["800"],
            "placeholder": "un nombre",
            "unite": "m",
            "acceptees": ["800", "800,0", "8*100"],
            "refusees": ["8", "80", "894", "640", "400"],
            "explication": r"""1. **Formule du projeté** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = \overrightarrow{AB} \cdot \overrightarrow{AH}$.
2. **Sens** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = 80 \gt 0$, donc $H$ est du côté de $B$ et $\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AH$.
3. **Calcul** : $80 = 10 \times AH$, donc $AH = 8$ unités.
4. **Conversion** : $AH = 8 \times 100 = 800$ m (figure).

::: resultat
$AH = 800$ m.
:::

::: attention Erreur fréquente
Diviser par $AC$ au lieu de $AB$ : la longueur projetée se lit sur la droite qui porte $\overrightarrow{AB}$, donc $AH = \dfrac{\overrightarrow{AB} \cdot \overrightarrow{AC}}{AB}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Distance à une droite",
            "partie": "Produit scalaire et projection orthogonale",
            "enonce": r"$H$ est toujours le projeté orthogonal de $C$ sur $(AB)$. Cocher les affirmations justes.",
            "choix": [
                r"$H$ appartient au segment $[AB]$",
                r"La distance de la bouée $C$ à la droite $(AB)$ est $400$ m",
                r"$HB = 200$ m",
                r"$H$ est le milieu de $[AB]$",
                r"$CH = CB$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Position de $H$** : $H$ est du côté de $B$ et $AH = 8 \lt AB = 10$, donc $H \in [AB]$ et $HB = 10 - 8 = 2$ unités, soit $200$ m.
2. **Distance à la droite** : la distance de $C$ à $(AB)$ est $CH$. Le triangle $ACH$ est rectangle en $H$ : $CH^2 = AC^2 - AH^2 = 80 - 64 = 16$, donc $CH = 4$ unités, soit $400$ m.
3. **Milieu** : le milieu de $[AB]$ est à $5$ unités de $A$, alors que $AH = 8$ : $H$ n'est pas le milieu.
4. **Comparaison** : $CB = \sqrt{4^2 + 2^2} = \sqrt{20} \approx 4{,}47$ unités, plus long que $CH = 4$ (l'hypoténuse de $CHB$) (figure).

::: resultat
Justes : $H \in [AB]$, distance de $C$ à $(AB)$ égale à $400$ m, $HB = 200$ m.
:::

::: attention Erreur fréquente
Confondre la distance d'un point à une droite avec une distance à un point quelconque de la droite : c'est la plus courte, mesurée perpendiculairement, donc $CH$ et non $CB$ ou $CA$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Formule de la médiane",
            "partie": "Applications au triangle et au cercle",
            "enonce": r"Le bateau du comité mouille au milieu $I$ de $[AB]$. À l'aide de la formule de la médiane, calculer la distance $CI$, en mètres.",
            "nature": "nombre",
            "reponses": ["500"],
            "placeholder": "un nombre",
            "unite": "m",
            "acceptees": ["500", "500,0", "5*100"],
            "refusees": ["5", "50", "250", "707", "25"],
            "explication": r"""1. **Formule de la médiane** : $CA^2 + CB^2 = 2CI^2 + \dfrac{AB^2}{2}$.
2. **Longueurs au carré** : $CA^2 = 80$, $CB^2 = 4^2 + (-2)^2 = 20$ et $AB^2 = 100$.
3. **Calcul** : $80 + 20 = 2CI^2 + 50$, donc $2CI^2 = 50$, $CI^2 = 25$ et $CI = 5$ unités, soit $500$ m.
4. **Contrôle** : $CI = \dfrac{AB}{2}$, ce qui confirme que $C$ est sur le cercle de diamètre $[AB]$ (triangle rectangle en $C$) (figure).

::: resultat
$CI = 500$ m.
:::

::: attention Erreur fréquente
Oublier de prendre la racine carrée ($CI^2 = 25$ n'est pas $CI$), ou oublier la conversion : $5$ unités font $500$ m.
:::""",
            "figure_corrige": "x7_corrige",
        },
    ],
}
