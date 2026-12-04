# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les fractions comme nombres » (6e, notion 132).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour des gâteaux de la fête de la classe :
parts restantes, fraction supérieure à 1, partage en quotient, abscisse en tiers, fractions égales, écritures
décimales, fraction d'une quantité et fraction non décimale.
Les huit questions couvrent les sept parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Partager l'unité",
    "Une fraction est un quotient",
    "Sur une demi-droite graduée",
    "Fractions supérieures à 1",
    "Fractions égales",
    "Fractions et décimaux",
    "Fraction d'une quantité",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les gâteaux de la fête",
    "intro": "Une épreuve en 8 questions autour des gâteaux de la fête : lire et partager, placer, écrire en nombre mixte, en fractions égales et en décimal, prendre une fraction d'une quantité.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Pour la fête de la classe de $30$ élèves, Mme Durand apporte $3$ gâteaux identiques, chacun coupé en $12$ parts égales. À la fin de la fête, $29$ parts ont été mangées.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lire une fraction",
            "partie": _I,
            "enonce": r"Quelle fraction d'un gâteau représentent les parts qui restent ?",
            "choix": [r"$\dfrac{7}{12}$", r"$\dfrac{5}{12}$", r"$\dfrac{12}{7}$", r"$\dfrac{7}{36}$"],
            "bonne": 0,
            "explication": r"""1. **Compter les parts** : $3$ gâteaux de $12$ parts font $3 \times 12 = 36$ parts.
2. **Les parts restantes** : $36 - 29 = 7$ parts ; chacune est un douzième de gâteau (figure).
3. **Écrire la fraction** : $7$ parts sur $12$ parts égales, soit $\dfrac{7}{12}$ d'un gâteau.

::: resultat
Il reste $\dfrac{7}{12}$ d'un gâteau.
:::

::: attention Erreur fréquente
Diviser par le nombre total de parts des trois gâteaux, $\dfrac{7}{36}$ : l'unité est un gâteau, partagé en $12$, donc le dénominateur est $12$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Fraction supérieure à 1",
            "partie": _IV,
            "enonce": r"Les $29$ parts mangées représentent $\dfrac{29}{12}$ de gâteau, c'est-à-dire plus de $2$ gâteaux.",
            "reponse": True,
            "explication": r"""1. **Écrire la fraction** : $29$ parts de $\dfrac{1}{12}$, soit $\dfrac{29}{12}$ de gâteau.
2. **Chercher les gâteaux entiers** : $29 = 12 \times 2 + 5$, donc $\dfrac{29}{12} = 2 + \dfrac{5}{12}$ (figure).
3. **Comparer** : $2 < 2 + \dfrac{5}{12} < 3$ ; c'est plus de $2$ gâteaux, moins de $3$.

::: resultat
Vrai : $\dfrac{29}{12} = 2 + \dfrac{5}{12}$, plus de $2$ gâteaux.
:::

::: attention Erreur fréquente
Croire qu'une fraction est toujours plus petite que $1$ : quand le numérateur dépasse le dénominateur, la fraction dépasse $1$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une fraction est un quotient",
            "partie": _II,
            "enonce": r"Le lendemain, on partage équitablement $5$ autres gâteaux entre $3$ tables. Quelle part de gâteau reçoit chaque table ? Écrire une fraction.",
            "nature": "nombre",
            "reponses": ["5/3"],
            "acceptees": ["5/3", "10/6"],
            "refusees": ["3/5", "1,6", "1,7", "2/3", "15"],
            "placeholder": "fraction, par exemple 2/7",
            "explication": r"""1. **Le calcul** : chaque table reçoit $5 \div 3$ gâteaux.
2. **Une fraction est un quotient** : le résultat exact de $5 \div 3$ est $\dfrac{5}{3}$ ; on peut aussi prendre le tiers de chacun des $5$ gâteaux, $5$ tiers (figure).
3. **Vérifier** : $3 \times \dfrac{5}{3} = 5$ ; les trois tables ont bien les $5$ gâteaux.

::: resultat
Chaque table reçoit $\dfrac{5}{3}$ de gâteau.
:::

::: attention Erreur fréquente
Inverser, $\dfrac{3}{5}$ : le nombre partagé, $5$, va en haut ; le nombre de parts, $3$, va en bas.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire une abscisse",
            "partie": _III,
            "enonce": r"Sur la demi-droite graduée de la figure, quelle est l'abscisse du point $P$ ?",
            "figure": "x4_enonce",
            "choix": [r"$\dfrac{11}{3}$", r"$\dfrac{12}{3}$", r"$\dfrac{11}{12}$", r"$\dfrac{3}{11}$"],
            "bonne": 0,
            "explication": r"""1. **Valeur d'un intervalle** : chaque unité est partagée en $3$ intervalles égaux, un intervalle vaut $\dfrac{1}{3}$ (figure).
2. **Compter les intervalles depuis $0$** : $3$ unités font $9$ intervalles, puis encore $2$ jusqu'à $P$, soit $11$ intervalles.
3. **Écrire l'abscisse** : $\dfrac{11}{3} = 3 + \dfrac{2}{3}$.

::: resultat
$P\left(\dfrac{11}{3}\right)$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles, en comptant celui de $0$ : on trouve $\dfrac{12}{3}$, qui vaut $4$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Fractions égales",
            "partie": _V,
            "enonce": r"Une table a mangé $\dfrac{10}{12}$ d'un gâteau. Cocher les fractions égales à $\dfrac{10}{12}$.",
            "choix": [r"$\dfrac{5}{6}$", r"$\dfrac{20}{24}$", r"$\dfrac{15}{18}$", r"$\dfrac{11}{13}$", r"$\dfrac{8}{10}$"],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Diviser en haut et en bas par $2$** : $\dfrac{10}{12} = \dfrac{10 \div 2}{12 \div 2} = \dfrac{5}{6}$ (figure).
2. **Multiplier en haut et en bas** : $\dfrac{5 \times 4}{6 \times 4} = \dfrac{20}{24}$ et $\dfrac{5 \times 3}{6 \times 3} = \dfrac{15}{18}$.
3. **Les fractions fausses** : $\dfrac{11}{13}$ ajoute $1$ en haut et en bas, $\dfrac{8}{10}$ retire $2$ ; ajouter ou retirer change la fraction.

::: resultat
Justes : $\dfrac{5}{6}$ ; $\dfrac{20}{24}$ ; $\dfrac{15}{18}$.
:::

::: attention Erreur fréquente
Ajouter ou retirer le même nombre en haut et en bas : seules la multiplication et la division par un même nombre gardent la fraction.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Écriture décimale",
            "partie": _VI,
            "enonce": r"Associer chaque fraction à son écriture décimale.",
            "gauche": [r"$\dfrac{19}{4}$", r"$\dfrac{19}{5}$", r"$\dfrac{19}{10}$", r"$\dfrac{19}{20}$"],
            "droite": [r"$4{,}75$", r"$3{,}8$", r"$1{,}9$", r"$0{,}95$"],
            "explication": r"""1. **Fraction décimale directe** : $\dfrac{19}{10} = 1{,}9$ (figure).
2. **Fraction décimale égale** : $\dfrac{19}{5} = \dfrac{38}{10} = 3{,}8$ ; $\dfrac{19}{20} = \dfrac{95}{100} = 0{,}95$ ; $\dfrac{19}{4} = \dfrac{475}{100} = 4{,}75$.
3. **Contrôler** : plus le dénominateur est grand, plus le nombre est petit ; $4{,}75 > 3{,}8 > 1{,}9 > 0{,}95$.

::: resultat
$\dfrac{19}{4} = 4{,}75$ ; $\dfrac{19}{5} = 3{,}8$ ; $\dfrac{19}{10} = 1{,}9$ ; $\dfrac{19}{20} = 0{,}95$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur : pour passer de $\dfrac{19}{5}$ à des dixièmes, on multiplie aussi $19$ par $2$, d'où $\dfrac{38}{10}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Fraction d'une quantité",
            "partie": _VII,
            "enonce": r"Les $\dfrac{7}{15}$ des $30$ élèves ont préféré le gâteau au chocolat. Combien d'élèves cela fait-il ?",
            "nature": "nombre",
            "reponses": ["14"],
            "acceptees": ["14"],
            "refusees": ["210", "2", "7", "15"],
            "placeholder": "nombre entier",
            "explication": r"""1. **Diviser par le dénominateur** : $30 \div 15 = 2$ ; un quinzième des élèves, c'est $2$ élèves (figure).
2. **Multiplier par le numérateur** : $7 \times 2 = 14$.
3. **Contrôler** : $\dfrac{7}{15}$ est un peu moins que la moitié, et $14$ est un peu moins que $15$, la moitié de $30$.

::: resultat
$14$ élèves ont préféré le gâteau au chocolat.
:::

::: attention Erreur fréquente
Multiplier $30$ par $7$ sans diviser par $15$ : on trouve $210$, plus que le nombre d'élèves de la classe.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Fraction non décimale",
            "partie": _VI,
            "enonce": r"Le surlendemain, chaque élève reçoit $\dfrac{1}{6}$ de gâteau. Cette part s'écrit exactement $0{,}17$ gâteau.",
            "reponse": False,
            "explication": r"""1. **Poser la division $1 \div 6$** : $10 \div 6 = 1$, reste $4$ ; puis $40 \div 6 = 6$, reste $4$, et le reste $4$ revient toujours (figure).
2. **Le quotient ne s'arrête pas** : $\dfrac{1}{6} = 0{,}1666\ldots$ ; $\dfrac{1}{6}$ n'est pas un nombre décimal.
3. **Contrôler** : $6 \times 0{,}17 = 1{,}02$, et non $1$ ; $0{,}17$ n'est qu'une valeur approchée.

::: resultat
Faux : $\dfrac{1}{6} \approx 0{,}17$, mais ce n'est pas une égalité exacte.
:::

::: attention Erreur fréquente
Prendre une valeur approchée pour la valeur exacte : on écrit $\dfrac{1}{6} \approx 0{,}17$, avec le signe $\approx$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
