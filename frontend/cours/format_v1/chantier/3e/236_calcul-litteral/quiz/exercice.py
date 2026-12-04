# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Calcul littéral » (3e, notion 236).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le club de maths étudie trois programmes de calcul : A donne (x + 9)² − x² = 18x + 81 = 9(2x + 9) ; B donne 18x + 81 ;
C donne (x + 5)(x + 13) = x² + 18x + 65. Avec −5, A donne −9 ; avec 91, A donne 100² − 91² = 9 × 191 = 1 719.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Expressions littérales",
    "Développer",
    "Factoriser",
    "Les identités remarquables",
    "Démontrer avec le calcul littéral",
]
_LIT, _DEV, _FACT, _IDR, _DEM = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les programmes du club de maths",
    "intro": "Une épreuve en 8 questions : valeur d'une expression, développement, identités remarquables, factorisation et démonstration, autour de trois programmes de calcul.",
    "duree": 25,
    "parties": [_LIT, _DEV, _FACT, _IDR, _DEM],
    "contexte": r"""Au club de maths, on étudie trois programmes de calcul.

**Programme A** : choisir un nombre ; lui ajouter $9$ ; élever le résultat au carré ; soustraire le carré du nombre de départ.

**Programme B** : choisir un nombre ; le multiplier par $18$ ; ajouter $81$ au résultat.

**Programme C** : choisir un nombre ; multiplier ce nombre augmenté de $5$ par ce nombre augmenté de $13$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Tester le programme A",
            "partie": _LIT,
            "enonce": r"On choisit le nombre $-5$. Quel résultat donne le programme A ?",
            "choix": [r"$-9$", r"$41$", r"$81$", r"$16$"],
            "bonne": 0,
            "explication": r"""1. **Remplacer entre parenthèses** : avec $-5$, le programme A donne $(-5 + 9)^2 - (-5)^2$ (figure).
2. **Les puissances d'abord** : $(-5 + 9)^2 = 4^2 = 16$ (et non $25 + 81$) ; $(-5)^2 = 25$.
3. **La soustraction** : $16 - 25 = -9$.

::: resultat
Avec $-5$, le programme A donne $-9$.
:::

::: attention Erreur fréquente
Écrire $-5^2 = -25$ et calculer $16 + 25 = 41$ : le carré de $-5$ est $(-5)^2 = 25$, et c'est ce carré que l'on soustrait.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une autre écriture du programme B",
            "partie": _DEV,
            "enonce": r"Un élève écrit le résultat du programme B sous la forme $9(2x + 9)$, puis le développe. Affirmation : « $9(2x + 9) = 18x + 9$ ».",
            "reponse": False,
            "explication": r"""1. **Distribuer** : $k(a + b) = ka + kb$ : le facteur $9$ multiplie **chaque** terme de la parenthèse (figure).
2. **Calculer** : $9 \times 2x = 18x$ et $9 \times 9 = 81$, donc $9(2x + 9) = 18x + 81$.
3. **Conclure** : pour $x = 0$, on trouve $81$ d'un côté et $9$ de l'autre ; l'affirmation est fausse.

::: resultat
Faux : $9(2x + 9) = 18x + 81$, c'est bien le résultat du programme B.
:::

::: attention Erreur fréquente
Ne multiplier que le premier terme : le $9$ de la parenthèse est lui aussi multiplié par $9$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le programme A avec une lettre",
            "partie": _IDR,
            "enonce": r"Avec le nombre $x$, le programme A donne $(x + 9)^2 - x^2$. Développée et réduite, cette expression s'écrit $ax + 81$. Quelle est la valeur de $a$ ?",
            "nature": "nombre",
            "reponses": ["18"],
            "acceptees": ["18"],
            "refusees": ["9", "0", "81"],
            "unite": "",
            "placeholder": "valeur de a",
            "explication": r"""1. **L'identité** : $(a + b)^2 = a^2 + 2ab + b^2$ avec $a = x$ et $b = 9$ : $(x + 9)^2 = x^2 + 18x + 81$ (figure).
2. **Soustraire $x^2$** : $x^2 + 18x + 81 - x^2 = 18x + 81$ ; les termes en $x^2$ s'annulent.
3. **Lire et contrôler** : $a = 18$ ; avec $x = 1$ : $10^2 - 1^2 = 99$ et $18 + 81 = 99$.

::: resultat
$(x + 9)^2 - x^2 = 18x + 81$ : $a = 18$.
:::

::: attention Erreur fréquente
Oublier le double produit ($(x + 9)^2 \neq x^2 + 81$, d'où $a = 0$) ou ne pas le doubler ($9x$ au lieu de $2 \times x \times 9 = 18x$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Développer le programme C",
            "partie": _DEV,
            "enonce": r"Avec le nombre $x$, le programme C donne $(x + 5)(x + 13)$. Quelle est la forme développée et réduite de cette expression ?",
            "choix": [r"$x^2 + 18x + 65$", r"$x^2 + 65$", r"$x^2 + 18x + 18$", r"$x^2 + 13x + 65$"],
            "bonne": 0,
            "explication": r"""1. **Les quatre produits** : $x \times x = x^2$ ; $x \times 13 = 13x$ ; $5 \times x = 5x$ ; $5 \times 13 = 65$ (figure).
2. **Réduire** : $13x + 5x = 18x$, donc $(x + 5)(x + 13) = x^2 + 18x + 65$.
3. **Contrôler avec $x = 1$** : $6 \times 14 = 84$ et $1 + 18 + 65 = 84$.

::: resultat
$(x + 5)(x + 13) = x^2 + 18x + 65$.
:::

::: attention Erreur fréquente
N'écrire que deux produits ($x^2 + 65$), en oublier un ($x^2 + 13x + 65$) ou additionner $5 + 13$ au lieu de les multiplier : il y a toujours quatre produits.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démontrer que A et B sont égaux",
            "partie": _DEM,
            "enonce": r"On veut démontrer que les programmes A et B donnent toujours le même résultat. Ranger dans l'ordre les étapes de la démonstration.",
            "etapes": [
                r"On note $x$ le nombre choisi au départ.",
                r"Le programme A donne $(x + 9)^2 - x^2$.",
                r"On développe : on obtient $x^2 + 18x + 81 - x^2$.",
                r"On réduit : le programme A donne $18x + 81$.",
                r"Le programme B donne aussi $18x + 81$ : les résultats sont égaux pour tout nombre $x$.",
            ],
            "explication": r"""1. **Nommer** : une démonstration doit valoir pour tous les nombres, d'où la lettre $x$ (figure).
2. **Traduire puis transformer** : écrire A avec $x$, développer avec $(a + b)^2$, puis réduire.
3. **Comparer** : B donne $x \times 18 + 81 = 18x + 81$ : c'est la même expression.

::: resultat
Nommer $x$ → traduire A → développer → réduire → comparer avec B.
:::

::: attention Erreur fréquente
Tester quelques nombres (par exemple $0$, $1$ et $2$) puis conclure : des exemples ne prouvent rien pour tous les nombres.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Factoriser les résultats",
            "partie": _FACT,
            "enonce": r"Cocher les égalités vraies pour tout nombre $x$.",
            "choix": [
                r"$18x + 81 = 9(2x + 9)$",
                r"$18x + 81 = 9(2x + 81)$",
                r"$(x + 9)^2 - x^2 = (x + 9 - x)(x + 9 + x) = 9(2x + 9)$",
                r"$18x + 81 = 18(x + 81)$",
                r"$x^2 + 18x = x(x + 18)$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le facteur commun** : $18x = 9 \times 2x$ et $81 = 9 \times 9$, donc $18x + 81 = 9(2x + 9)$ (vrai) ; de même $x^2 + 18x = x \times x + x \times 18 = x(x + 18)$ (vrai) (figure).
2. **Redévelopper les autres** : $9(2x + 81) = 18x + 729$ et $18(x + 81) = 18x + 1\,458$ (faux).
3. **Avec $a^2 - b^2$** : $(x + 9)^2 - x^2 = (x + 9 - x)(x + 9 + x) = 9(2x + 9)$ (vrai) : on factorise A sans le développer.

::: resultat
Vraies : $18x + 81 = 9(2x + 9)$ ; $(x + 9)^2 - x^2 = 9(2x + 9)$ ; $x^2 + 18x = x(x + 18)$.
:::

::: attention Erreur fréquente
Recopier le terme entier dans la parenthèse : quand on factorise $81$ par $9$, il reste $9$, pas $81$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un calcul astucieux",
            "partie": _IDR,
            "enonce": r"Avec le nombre $91$, le programme A donne $100^2 - 91^2$. Calculer ce résultat sans calculatrice.",
            "nature": "nombre",
            "reponses": ["1719"],
            "acceptees": ["1719"],
            "refusees": ["81", "8281", "10000"],
            "unite": "",
            "placeholder": "résultat",
            "explication": r"""1. **Reconnaître $a^2 - b^2$** : $100^2 - 91^2 = (100 - 91)(100 + 91)$ (figure).
2. **Calculer** : $9 \times 191 = 1\,719$.
3. **Contrôler avec le programme B** : $91 \times 18 + 81 = 1\,638 + 81 = 1\,719$.

::: resultat
$100^2 - 91^2 = 1\,719$.
:::

::: attention Erreur fréquente
Écrire $100^2 - 91^2 = (100 - 91)^2 = 81$ : une différence de deux carrés n'est pas le carré de la différence.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Ce que l'on peut affirmer",
            "partie": _DEM,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Les programmes A et B donnent le même résultat, quel que soit le nombre choisi.",
                r"Le résultat du programme A est toujours positif.",
                r"Si le nombre choisi est un entier, le résultat du programme A est un multiple de $9$.",
                r"Si le nombre choisi est un entier, le résultat du programme A est un nombre impair.",
                r"A et B donnent le même résultat avec $0$, avec $1$ et avec $2$ : c'est une démonstration.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le même résultat** : A et B donnent $18x + 81$ pour tout $x$ (vrai) ; mais avec $-5$, A donne $-9$ : il n'est pas toujours positif (faux) (figure).
2. **Avec un entier $n$** : $18n + 81 = 9(2n + 9)$, avec $2n + 9$ entier : multiple de $9$ (vrai) ; $18n + 81 = 2(9n + 40) + 1$ est de la forme $2k + 1$ : impair (vrai).
3. **Exemples et preuve** : trois exemples ne démontrent rien ; seule la démonstration avec la lettre $x$ vaut pour tous les nombres (faux).

::: resultat
Vraies : A et B donnent le même résultat quel que soit le nombre ; avec un entier, le résultat de A est un multiple de $9$ ; avec un entier, il est impair.
:::

::: attention Erreur fréquente
Croire que le résultat est positif parce qu'il contient un carré : on soustrait ici un autre carré, et $-5$ donne $-9$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
