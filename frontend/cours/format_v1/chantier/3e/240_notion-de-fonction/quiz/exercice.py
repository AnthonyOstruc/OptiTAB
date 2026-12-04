# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Notion de fonction » (3e, notion 240).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une boîte sans couvercle est fabriquée dans une plaque carrée de 24 cm de côté en découpant un carré de côté x
à chaque coin : V(x) = x(24 − 2x)², 0 < x < 12 ; V(2) = 800, V(3) = 972, V(4) = 1 024 (maximum), V(5) = 980,
V(6) = 864 ; 972 a deux antécédents : 3 et (21 − √117)/2 ≈ 5,09 ; fond de 16 cm → x = 4.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Qu'est-ce qu'une fonction ?",
    "Calculer une image, chercher un antécédent",
    "Tableau de valeurs",
    "Représentation graphique",
    "Modéliser une situation par une fonction",
]
_DEF, _CALC, _TAB, _GRAPH, _MOD = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la boîte en carton",
    "intro": "Une épreuve en 8 questions : modéliser un volume par une fonction, calculer des images, lire un tableau de valeurs et une courbe, chercher des antécédents.",
    "duree": 25,
    "parties": [_DEF, _CALC, _TAB, _GRAPH, _MOD],
    "contexte": r"""Dans une plaque de carton carrée de $24$ cm de côté, on découpe à chaque coin un carré de côté $x$ cm, puis on replie les bords pour obtenir une boîte sans couvercle en forme de pavé droit.

On note $V(x)$ le volume de la boîte, en cm³. On admet que $V(x) = x(24 - 2x)^2$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les dimensions de la boîte",
            "partie": _MOD,
            "enonce": r"Quelles sont les dimensions de la boîte, en cm ?",
            "choix": [
                r"$24 - 2x$, $24 - 2x$ et $x$",
                r"$24 - x$, $24 - x$ et $x$",
                r"$24$, $24$ et $x$",
                r"$24 - 2x$, $24 - 2x$ et $2x$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le fond** : sur chaque côté de la plaque, on retire **deux** carrés de côté $x$, un à chaque bout ; le fond est un carré de côté $24 - 2x$ (figure).
2. **La hauteur** : les bords repliés ont la largeur des carrés découpés, donc la boîte a pour hauteur $x$.
3. **Le volume** : $V(x) = (24 - 2x) \times (24 - 2x) \times x = x(24 - 2x)^2$, la formule de l'énoncé.

::: resultat
La boîte mesure $24 - 2x$ sur $24 - 2x$, et sa hauteur est $x$.
:::

::: attention Erreur fréquente
Écrire $24 - x$ : on découpe un carré à **chaque** coin, donc on retire $x$ deux fois sur chaque côté.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Calculer V(5)",
            "partie": _CALC,
            "enonce": r"Affirmation : « $V(5) = 1\,805$. »",
            "reponse": False,
            "explication": r"""1. **Remplacer $x$ par $5$** : $V(5) = 5 \times (24 - 2 \times 5)^2$ (figure).
2. **Calculer dans l'ordre** : parenthèse $24 - 10 = 14$, puis carré $14^2 = 196$, puis produit $5 \times 196 = 980$.
3. **Conclure** : $V(5) = 980$, et non $1\,805$ ; l'affirmation est fausse.

::: resultat
Faux : $V(5) = 980$.
:::

::: attention Erreur fréquente
Calculer $5 \times (24 - 5)^2 = 5 \times 19^2 = 1\,805$ : dans la parenthèse, $2x$ vaut $2 \times 5 = 10$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'image de 2",
            "partie": _CALC,
            "enonce": r"Calculer l'image de $2$ par la fonction $V$.",
            "nature": "nombre",
            "reponses": ["800"],
            "acceptees": ["800"],
            "refusees": ["968", "400", "40"],
            "unite": "",
            "placeholder": "V(2)",
            "explication": r"""1. **Remplacer** : $V(2) = 2 \times (24 - 2 \times 2)^2$ (figure).
2. **Parenthèse, puis carré** : $24 - 4 = 20$ et $20^2 = 400$.
3. **Produit** : $V(2) = 2 \times 400 = 800$ ; avec $x = 2$, la boîte a un volume de $800$ cm³.

::: resultat
L'image de $2$ par $V$ est $800$ : $V(2) = 800$.
:::

::: attention Erreur fréquente
Oublier le facteur $x$ devant la parenthèse ($20^2 = 400$) ou multiplier avant d'élever au carré ($2 \times 20 = 40$) : on respecte les priorités, la puissance avant le produit.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire le tableau de valeurs",
            "partie": _TAB,
            "enonce": r"Voici un tableau de valeurs de la fonction $V$ (figure). Quelle affirmation est juste ?",
            "figure": "x4_enonce",
            "choix": [
                r"$3$ est un antécédent de $972$, et il peut en exister d'autres qui ne sont pas dans le tableau.",
                r"$972$ a un seul antécédent : $3$.",
                r"L'image de $972$ par $V$ est $3$.",
                r"$V(972) = 3$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire le tableau** : sous $x = 3$, on lit $V(3) = 972$ ; donc $3$ est un antécédent de $972$, et $972$ est l'image de $3$ (figure).
2. **Le tableau est incomplet** : $V(5) = 980$ et $V(6) = 864$, donc $V$ passe par $972$ entre $x = 5$ et $x = 6$ ; $972$ a un autre antécédent, absent du tableau.
3. **Écarter les autres phrases** : « l'image de $972$ est $3$ » et « $V(972) = 3$ » inversent image et antécédent ; d'ailleurs $x = 972$ n'a pas de sens ici ($x < 12$).

::: resultat
$3$ est un antécédent de $972$ ; il en existe un autre, compris entre $5$ et $6$, qui n'est pas dans le tableau.
:::

::: attention Erreur fréquente
Croire qu'un tableau montre tous les antécédents : il ne donne que les valeurs choisies pour $x$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Un point de la courbe",
            "partie": _GRAPH,
            "enonce": r"On veut savoir si le point $A(6\ ;\ 864)$ appartient à la courbe représentative de $V$. Ranger les étapes dans l'ordre.",
            "etapes": [
                r"L'abscisse de $A$ est $6$ : on calcule $V(6)$.",
                r"$V(6) = 6 \times (24 - 2 \times 6)^2$.",
                r"$V(6) = 6 \times 12^2 = 6 \times 144 = 864$.",
                r"On compare avec l'ordonnée de $A$ : $864 = 864$.",
                r"Le point $A$ appartient à la courbe de $V$.",
            ],
            "explication": r"""1. **La propriété** : $A(a\ ;\ b)$ appartient à la courbe si et seulement si $V(a) = b$ ; ici $a = 6$ et $b = 864$ (figure).
2. **Calculer l'image de l'abscisse** : $V(6) = 6 \times (24 - 12)^2 = 6 \times 144 = 864$.
3. **Comparer et conclure** : $V(6)$ est égal à l'ordonnée de $A$, donc $A$ est sur la courbe.

::: resultat
Abscisse → calcul de $V(6)$ → $864$ → comparaison avec l'ordonnée → $A$ appartient à la courbe.
:::

::: attention Erreur fréquente
Calculer $V(864)$ : on remplace $x$ par l'**abscisse** du point, puis on compare le résultat avec son **ordonnée**.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire la courbe du volume",
            "partie": _GRAPH,
            "enonce": r"La figure donne la courbe représentative de $V$ pour $x$ compris entre $0$ et $12$. Cocher les affirmations vraies.",
            "figure": "x6_enonce",
            "choix": [
                r"Le nombre $1\,100$ a un antécédent par $V$.",
                r"Le volume est maximal pour $x = 4$.",
                r"Le nombre $500$ a deux antécédents entre $0$ et $12$.",
                r"Pour $x = 2$ et pour $x = 6$, la boîte a le même volume.",
                r"$V(12) = 0$.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Le maximum** : le point le plus haut de la courbe a pour abscisse $4$ et pour ordonnée $1\,024$ ; le volume est maximal pour $x = 4$ (vrai) et ne dépasse jamais $1\,024$ cm³, donc $1\,100$ n'a aucun antécédent (faux) (figure).
2. **Antécédents de $500$** : la droite horizontale d'ordonnée $500$ coupe la courbe en deux points, l'un d'abscisse comprise entre $1$ et $2$, l'autre entre $8$ et $9$ (vrai).
3. **Comparer des images** : $V(2) = 800$ et $V(6) = 864$, les volumes sont différents (faux) ; $V(12) = 12 \times 0^2 = 0$ : il ne reste plus de fond (vrai).

::: resultat
Vraies : le volume est maximal pour $x = 4$ ; le nombre $500$ a deux antécédents entre $0$ et $12$ ; $V(12) = 0$.
:::

::: attention Erreur fréquente
Oublier un antécédent : on suit la droite horizontale sur **toute** la courbe, à gauche et à droite du sommet.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un fond de 16 cm",
            "partie": _MOD,
            "enonce": r"On veut une boîte dont le fond est un carré de $16$ cm de côté. Quel est alors son volume, en cm³ ?",
            "nature": "nombre",
            "reponses": ["1024"],
            "acceptees": ["1024", "1 024"],
            "refusees": ["2048", "64", "256"],
            "unite": "cm³",
            "placeholder": "volume",
            "explication": r"""1. **Trouver $x$** : le fond mesure $24 - 2x$, on résout $24 - 2x = 16$, d'où $2x = 8$ et $x = 4$ (figure).
2. **Vérifier que $x$ est possible** : $0 < 4 < 12$, la découpe est réalisable.
3. **Calculer l'image** : $V(4) = 4 \times 16^2 = 4 \times 256 = 1\,024$ cm³.

::: resultat
Pour un fond de $16$ cm de côté, on découpe des carrés de $4$ cm et la boîte a un volume de $1\,024$ cm³.
:::

::: attention Erreur fréquente
Prendre $x = 24 - 16 = 8$ (on trouve $8 \times 8^2 = 512$, ou $2\,048$ en gardant $16^2$) : le fond perd $x$ de **chaque** côté, donc $2x = 8$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le vocabulaire des fonctions",
            "partie": _DEF,
            "enonce": r"Cocher les affirmations vraies au sujet de la fonction $V$.",
            "choix": [
                r"Chaque valeur de $x$ donne un seul volume : $V$ est bien une fonction.",
                r"Comme $V(2) = 800$, on a aussi $V(800) = 2$.",
                r"Un même volume peut être obtenu avec deux valeurs de $x$ différentes.",
                r"$V(4) = 1\,024$ signifie que $4$ est l'image de $1\,024$.",
                r"$972$ a deux antécédents : $3$ et un nombre compris entre $5$ et $6$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Une seule image** : pour un $x$ donné, la boîte est unique, son volume aussi ; $V$ est une fonction (vrai) (figure).
2. **Image et antécédent** : $V(4) = 1\,024$ signifie que $1\,024$ est l'image de $4$, et que $4$ est un antécédent de $1\,024$ (faux) ; $V(2) = 800$ ne dit rien de $V(800)$, qui n'a d'ailleurs pas de sens car $x < 12$ (faux).
3. **Plusieurs antécédents** : la courbe monte puis descend, donc un même volume est obtenu pour deux valeurs de $x$ (vrai) ; par exemple, $972$ a pour antécédents $3$ et un nombre compris entre $5$ et $6$, car $V(5) = 980$ et $V(6) = 864$ (vrai).

::: resultat
Vraies : $V$ est bien une fonction ; un même volume peut être obtenu avec deux valeurs de $x$ ; $972$ a deux antécédents, $3$ et un nombre compris entre $5$ et $6$.
:::

::: attention Erreur fréquente
Inverser image et antécédent : dans $V(a) = b$, le nombre de départ $a$ est l'antécédent, le résultat $b$ est l'image.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
