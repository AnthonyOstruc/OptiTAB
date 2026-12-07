# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Nombres rationnels et fractions » (3e, notion 233).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (rationnels, sommes), _P[2:3] (produits, quotients, priorités),
_P[3:5] (fraction d'une quantité, comparer, valeur approchée).
Données différentes du cours, des exercices et de la fiche : √11, 22/7, 0,36, −6 ; 91/143 = 7/11 (facteur 13) ;
3/14 + 5/21 = 19/42 ; 7/16, 5/11, 13/20, 11/4 ; jardin 4/15 + 7/20 = 37/60, fleurs 23/60 ; inverse de −4/11 ;
9/20 × 8/15 = 6/25 ; 9/8 − 5/9 × 27/16 = 3/16 ; −35/24 × 18/49 = −15/28 ; (14 + 7)/7, 10/13 ÷ 5 ;
salle de 840 places aux 11/14 (660) ; −4/5 et −9/11 ; budget : 2/11 puis 4/9 du reste (4/11) ;
3/11, 5/13, 8/13, 13/15 sur une droite ; ruban de 11 m en 6 (11/6 ≈ 1,83).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_233", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 233,
    "titre": "Nombres rationnels et fractions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : rationnels, additionner et soustraire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un nombre rationnel",
        "partie": _P[0],
        "enonce": r"Lequel de ces nombres n'est pas un nombre rationnel ?",
        "choix": [
            r"$\sqrt{11}$",
            r"$\dfrac{22}{7}$",
            r"$0{,}36$",
            r"$-6$",
        ],
        "bonne": 0,
        "explication": r"""1. **Chercher un quotient d'entiers** : $\dfrac{22}{7}$ en est un ; $0{,}36 = \dfrac{36}{100} = \dfrac{9}{25}$ et $-6 = \dfrac{-6}{1}$ (figure).
2. **Le cas de $\sqrt{11}$** : comme $\sqrt{2}$, ce nombre ne s'écrit pas comme un quotient d'entiers ; son écriture décimale $3{,}316\,6\ldots$ est illimitée et non périodique.
3. **Conclure** : $\dfrac{22}{7}$, $0{,}36$ et $-6$ sont rationnels ; $\sqrt{11}$ ne l'est pas.

::: resultat
$\sqrt{11}$ n'est pas un nombre rationnel.
:::

::: attention Erreur fréquente
Rejeter $\dfrac{22}{7}$ parce qu'il est proche de $\pi$ : c'est un quotient de deux entiers, donc un rationnel ; $\pi$, lui, ne l'est pas.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fraction irréductible ?",
        "partie": _P[0],
        "enonce": r"La fraction $\dfrac{91}{143}$ est irréductible.",
        "reponse": False,
        "explication": r"""1. **Décomposer** : $91 = 7 \times 13$ et $143 = 11 \times 13$ (figure).
2. **Chercher un facteur commun** : $13$ divise $91$ et $143$, la fraction n'est donc pas irréductible.
3. **Simplifier** : $\dfrac{91}{143} = \dfrac{7 \times 13}{11 \times 13} = \dfrac{7}{11}$, et $7$ et $11$ n'ont plus de facteur premier commun.

::: resultat
Faux : $\dfrac{91}{143} = \dfrac{7}{11}$, en simplifiant par $13$.
:::

::: attention Erreur fréquente
Ne tester que $2$, $3$ et $5$ : $91$ et $143$ ne sont divisibles par aucun d'eux, mais ils ont le facteur premier $13$ en commun.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Additionner deux fractions",
        "partie": _P[1],
        "enonce": r"Calculer $A = \dfrac{3}{14} + \dfrac{5}{21}$. Écrire le résultat sous forme de fraction.",
        "nature": "nombre",
        "reponses": ["19/42"],
        "acceptees": ["19/42", "38/84", "133/294"],
        "refusees": ["8/35", "8/42", "15/294"],
        "unite": "",
        "placeholder": "A = …",
        "explication": r"""1. **Un dénominateur commun** : les multiples de $21$ sont $21$, $42$… et $42 = 14 \times 3$ est aussi un multiple de $14$ (figure).
2. **Transformer** : $\dfrac{3}{14} = \dfrac{3 \times 3}{14 \times 3} = \dfrac{9}{42}$ et $\dfrac{5}{21} = \dfrac{5 \times 2}{21 \times 2} = \dfrac{10}{42}$.
3. **Additionner les numérateurs** : $A = \dfrac{9 + 10}{42} = \dfrac{19}{42}$, irréductible car $19$ est premier et ne divise pas $42$.

::: resultat
$A = \dfrac{19}{42}$.
:::

::: attention Erreur fréquente
Additionner numérateurs et dénominateurs : $\dfrac{3 + 5}{14 + 21} = \dfrac{8}{35}$ est faux ; on additionne des parts de même taille.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écritures décimales",
        "partie": _P[0],
        "enonce": r"Associer chaque fraction à son écriture décimale.",
        "gauche": [
            r"$\dfrac{7}{16}$",
            r"$\dfrac{5}{11}$",
            r"$\dfrac{13}{20}$",
            r"$\dfrac{11}{4}$",
        ],
        "droite": [
            r"$0{,}4375$",
            r"$0{,}454\,545\ldots$",
            r"$0{,}65$",
            r"$2{,}75$",
        ],
        "explication": r"""1. **Diviser le numérateur par le dénominateur** : $7 \div 16 = 0{,}4375$ et $11 \div 4 = 2{,}75$ (figure).
2. **Une écriture illimitée** : dans $5 \div 11$, le reste $5$ revient ; les chiffres $4$ et $5$ se répètent sans fin : $0{,}454\,545\ldots$
3. **Une fraction décimale** : $\dfrac{13}{20} = \dfrac{13 \times 5}{20 \times 5} = \dfrac{65}{100} = 0{,}65$.

::: resultat
$\dfrac{7}{16}$ : $0{,}4375$ ; $\dfrac{5}{11}$ : $0{,}454\,545\ldots$ ; $\dfrac{13}{20}$ : $0{,}65$ ; $\dfrac{11}{4}$ : $2{,}75$.
:::

::: attention Erreur fréquente
Arrêter la division trop tôt : $\dfrac{7}{16}$ et $\dfrac{5}{11}$ commencent tous deux par $0{,}4$ ; on divise jusqu'à un reste nul ou à un reste qui revient.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le partage d'un jardin",
        "partie": _P[1],
        "enonce": r"Dans un jardin, le potager occupe les $\dfrac{4}{15}$ de la surface et la pelouse les $\dfrac{7}{20}$. Le reste est planté de fleurs. Cocher les affirmations vraies.",
        "choix": [
            r"$60$ est un dénominateur commun à $\dfrac{4}{15}$ et $\dfrac{7}{20}$.",
            r"Le potager et la pelouse occupent les $\dfrac{37}{60}$ du jardin.",
            r"Le potager et la pelouse occupent les $\dfrac{11}{35}$ du jardin.",
            r"Les fleurs occupent les $\dfrac{23}{60}$ du jardin.",
            r"Les fleurs occupent plus de la moitié du jardin.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Dénominateur commun** : $60 = 15 \times 4 = 20 \times 3$ (vrai) ; $\dfrac{4}{15} = \dfrac{16}{60}$ et $\dfrac{7}{20} = \dfrac{21}{60}$ (figure).
2. **Additionner** : $\dfrac{16}{60} + \dfrac{21}{60} = \dfrac{37}{60}$ (vrai) ; $\dfrac{11}{35}$ additionne numérateurs et dénominateurs (faux).
3. **Le reste** : $1 - \dfrac{37}{60} = \dfrac{60}{60} - \dfrac{37}{60} = \dfrac{23}{60}$ (vrai) ; la moitié vaut $\dfrac{30}{60}$ et $23 \lt 30$ (faux).

::: resultat
Vraies : $60$ est un dénominateur commun ; le potager et la pelouse occupent les $\dfrac{37}{60}$ du jardin ; les fleurs en occupent les $\dfrac{23}{60}$.
:::

::: attention Erreur fréquente
Oublier que le jardin entier vaut $1 = \dfrac{60}{60}$ : la part des fleurs se calcule par $1 - \dfrac{37}{60}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : multiplier et diviser, priorités
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'inverse d'une fraction",
        "partie": _P[2],
        "enonce": r"Quel est l'inverse de $-\dfrac{4}{11}$ ?",
        "choix": [
            r"$-\dfrac{11}{4}$",
            r"$\dfrac{11}{4}$",
            r"$\dfrac{4}{11}$",
            r"$\dfrac{7}{11}$",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : deux nombres sont inverses quand leur produit vaut $1$ (figure).
2. **Échanger** : on échange le numérateur et le dénominateur et on garde le signe : $-\dfrac{11}{4}$.
3. **Vérifier** : $-\dfrac{4}{11} \times \left(-\dfrac{11}{4}\right) = \dfrac{44}{44} = 1$ ; avec $\dfrac{11}{4}$, le produit vaut $-1$.

::: resultat
L'inverse de $-\dfrac{4}{11}$ est $-\dfrac{11}{4}$.
:::

::: attention Erreur fréquente
Confondre inverse et opposé : l'opposé de $-\dfrac{4}{11}$ est $\dfrac{4}{11}$ (leur somme vaut $0$), son inverse est $-\dfrac{11}{4}$ (leur produit vaut $1$).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le produit de deux fractions",
        "partie": _P[2],
        "enonce": r"$\dfrac{9}{20} \times \dfrac{8}{15} = \dfrac{6}{25}$",
        "reponse": True,
        "explication": r"""1. **Multiplier** : numérateurs entre eux, dénominateurs entre eux : $\dfrac{9 \times 8}{20 \times 15} = \dfrac{72}{300}$ (figure).
2. **Chercher le facteur commun** : $72 = 12 \times 6$ et $300 = 12 \times 25$.
3. **Simplifier** : $\dfrac{72}{300} = \dfrac{6}{25}$ ; l'égalité est vraie.

::: resultat
Vrai : $\dfrac{9}{20} \times \dfrac{8}{15} = \dfrac{72}{300} = \dfrac{6}{25}$.
:::

::: attention Erreur fréquente
Chercher un dénominateur commun avant de multiplier : il sert pour additionner ou soustraire, pas pour un produit.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Priorités de calcul",
        "partie": _P[2],
        "enonce": r"Calculer $C = \dfrac{9}{8} - \dfrac{5}{9} \times \dfrac{27}{16}$ en respectant les priorités. Écrire le résultat sous forme de fraction.",
        "nature": "nombre",
        "reponses": ["3/16"],
        "acceptees": ["3/16", "6/32", "0,1875"],
        "refusees": ["123/128", "15/16", "-3/16"],
        "unite": "",
        "placeholder": "C = …",
        "explication": r"""1. **La priorité** : la multiplication se calcule avant la soustraction (figure).
2. **Le produit, simplifié** : $\dfrac{5}{9} \times \dfrac{27}{16} = \dfrac{5 \times 3 \times 9}{9 \times 16} = \dfrac{15}{16}$.
3. **La soustraction** : $C = \dfrac{18}{16} - \dfrac{15}{16} = \dfrac{3}{16}$.

::: resultat
$C = \dfrac{3}{16}$.
:::

::: attention Erreur fréquente
Calculer de gauche à droite : $\left(\dfrac{9}{8} - \dfrac{5}{9}\right) \times \dfrac{27}{16} = \dfrac{123}{128}$ ne respecte pas la priorité de la multiplication.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Simplifier avant de multiplier",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes du calcul de $\dfrac{-35}{24} \times \dfrac{18}{49}$.",
        "etapes": [
            "Un nombre négatif multiplié par un nombre positif donne un résultat négatif.",
            r"$\dfrac{-35}{24} \times \dfrac{18}{49} = -\dfrac{35 \times 18}{24 \times 49}$",
            r"$= -\dfrac{5 \times 7 \times 2 \times 3 \times 3}{2 \times 2 \times 2 \times 3 \times 7 \times 7}$",
            r"$= -\dfrac{5 \times 3}{2 \times 2 \times 7}$",
            r"$= -\dfrac{15}{28}$",
        ],
        "explication": r"""1. **Le signe d'abord** : un facteur négatif et un facteur positif, le produit est négatif (figure).
2. **Décomposer** : $35 = 5 \times 7$, $18 = 2 \times 3 \times 3$, $24 = 2 \times 2 \times 2 \times 3$ et $49 = 7 \times 7$.
3. **Simplifier avant de multiplier** : on simplifie $2$, $3$ et $7$ en haut et en bas ; il reste $-\dfrac{5 \times 3}{2 \times 2 \times 7} = -\dfrac{15}{28}$.

::: resultat
Signe → une seule fraction → décomposition → simplification → $-\dfrac{15}{28}$.
:::

::: attention Erreur fréquente
Effectuer les produits d'abord : $-\dfrac{630}{1\,176}$ est juste mais difficile à simplifier ; on simplifie les facteurs communs avant de multiplier.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Simplifier sans se tromper",
        "partie": _P[2],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$\dfrac{14 + 7}{7} = 3$",
            r"$\dfrac{14 + 7}{7} = 14 + 1$",
            r"$\dfrac{14 \times 5}{7} = 10$",
            r"$\dfrac{10}{13} \div 5 = \dfrac{2}{13}$",
            r"$\dfrac{10}{13} \div 5 = \dfrac{50}{13}$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La barre divise toute la somme** : $\dfrac{14 + 7}{7} = \dfrac{21}{7} = 3$ (vrai) ; « $14 + 1$ » simplifie un seul terme de la somme (faux) (figure).
2. **Un facteur se simplifie** : $\dfrac{14 \times 5}{7} = \dfrac{2 \times 7 \times 5}{7} = 2 \times 5 = 10$ (vrai).
3. **Diviser par $5$** : c'est multiplier par $\dfrac{1}{5}$ : $\dfrac{10}{13} \times \dfrac{1}{5} = \dfrac{2}{13}$ (vrai) ; $\dfrac{50}{13}$ vient d'une multiplication par $5$ (faux).

::: resultat
Vraies : $\dfrac{14 + 7}{7} = 3$ ; $\dfrac{14 \times 5}{7} = 10$ ; $\dfrac{10}{13} \div 5 = \dfrac{2}{13}$.
:::

::: attention Erreur fréquente
Simplifier un terme d'une somme : on ne simplifie que des facteurs d'un produit.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : fraction d'une quantité, comparer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La fraction d'une quantité",
        "partie": _P[3],
        "enonce": r"Une salle de concert de $840$ places est remplie aux $\dfrac{11}{14}$. Combien de spectateurs sont présents ?",
        "choix": [
            r"$660$ spectateurs",
            r"$60$ spectateurs",
            r"$180$ spectateurs",
            r"environ $1\,069$ spectateurs",
        ],
        "bonne": 0,
        "explication": r"""1. **Une part** : on partage les $840$ places en $14$ parts égales : $840 \div 14 = 60$ places (figure).
2. **Prendre onze parts** : $11 \times 60 = 660$ spectateurs.
3. **Contrôler** : il reste $3 \times 60 = 180$ places vides et $660 + 180 = 840$.

::: resultat
$660$ spectateurs sont présents.
:::

::: attention Erreur fréquente
Diviser par la fraction au lieu de multiplier : $840 \div \dfrac{11}{14} \approx 1\,069$ dépasse le nombre de places de la salle.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux nombres négatifs",
        "partie": _P[4],
        "enonce": r"$-\dfrac{4}{5} \lt -\dfrac{9}{11}$",
        "reponse": False,
        "explication": r"""1. **Même dénominateur** : $-\dfrac{4}{5} = -\dfrac{44}{55}$ et $-\dfrac{9}{11} = -\dfrac{45}{55}$ (figure).
2. **Entre deux négatifs** : le plus petit est le plus loin de zéro : $-\dfrac{45}{55} \lt -\dfrac{44}{55}$.
3. **Conclure** : $-\dfrac{9}{11} \lt -\dfrac{4}{5}$ ; l'inégalité proposée est fausse.

::: resultat
Faux : $-\dfrac{9}{11} \lt -\dfrac{4}{5}$.
:::

::: attention Erreur fréquente
Comparer comme des nombres positifs : $\dfrac{44}{55} \lt \dfrac{45}{55}$, mais pour leurs opposés l'ordre s'inverse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une fraction du reste",
        "partie": _P[3],
        "enonce": r"Une association dépense les $\dfrac{2}{11}$ de son budget pour louer une salle, puis les $\dfrac{4}{9}$ du reste pour acheter du matériel. Quelle fraction du budget total est consacrée au matériel ?",
        "nature": "nombre",
        "reponses": ["4/11"],
        "acceptees": ["4/11", "8/22", "36/99"],
        "refusees": ["4/9", "8/99", "5/11"],
        "unite": "",
        "placeholder": "fraction du budget",
        "explication": r"""1. **Le reste** : après la salle, il reste $1 - \dfrac{2}{11} = \dfrac{9}{11}$ du budget (figure).
2. **Fraction du reste** : $\dfrac{4}{9} \times \dfrac{9}{11} = \dfrac{4 \times 9}{9 \times 11} = \dfrac{4}{11}$ du budget.
3. **Contrôler** : salle $\dfrac{2}{11}$, matériel $\dfrac{4}{11}$, il reste $\dfrac{5}{11}$ ; au total $\dfrac{11}{11} = 1$.

::: resultat
Le matériel représente les $\dfrac{4}{11}$ du budget.
:::

::: attention Erreur fréquente
Répondre $\dfrac{4}{9}$ : c'est une fraction du reste, pas du budget total ; on repère toujours le tout de référence.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Placer des fractions",
        "partie": _P[4],
        "enonce": r"Les points $E$, $F$, $G$ et $H$ de la droite graduée ont pour abscisses $\dfrac{3}{11}$, $\dfrac{5}{13}$, $\dfrac{8}{13}$ et $\dfrac{13}{15}$, dans le désordre. Associer chaque fraction à son point.",
        "figure": "c4_enonce",
        "gauche": [
            r"$\dfrac{3}{11}$",
            r"$\dfrac{5}{13}$",
            r"$\dfrac{8}{13}$",
            r"$\dfrac{13}{15}$",
        ],
        "droite": [
            r"le point $G$",
            r"le point $E$",
            r"le point $H$",
            r"le point $F$",
        ],
        "explication": r"""1. **Comparer à $\dfrac{1}{2}$** : $\dfrac{3}{11}$ et $\dfrac{5}{13}$ sont inférieurs à $\dfrac{1}{2}$ (numérateur inférieur à la moitié du dénominateur), $\dfrac{8}{13}$ et $\dfrac{13}{15}$ lui sont supérieurs (figure).
2. **Même dénominateur** : $\dfrac{3}{11} = \dfrac{39}{143} \lt \dfrac{55}{143} = \dfrac{5}{13}$ et $\dfrac{8}{13} = \dfrac{120}{195} \lt \dfrac{169}{195} = \dfrac{13}{15}$.
3. **Ranger** : $\dfrac{3}{11} \lt \dfrac{5}{13} \lt \dfrac{8}{13} \lt \dfrac{13}{15}$ ; de gauche à droite, les points sont $G$, $E$, $H$ et $F$.

::: resultat
$\dfrac{3}{11}$ : $G$ ; $\dfrac{5}{13}$ : $E$ ; $\dfrac{8}{13}$ : $H$ ; $\dfrac{13}{15}$ : $F$.
:::

::: attention Erreur fréquente
Croire que le plus petit dénominateur donne la plus grande fraction : $\dfrac{3}{11}$ a le plus petit dénominateur, et c'est pourtant la plus petite des quatre.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Valeur exacte ou approchée",
        "partie": _P[4],
        "enonce": r"Un ruban de $11$ m est coupé en $6$ morceaux de même longueur. Cocher les affirmations vraies.",
        "choix": [
            r"Chaque morceau mesure exactement $\dfrac{11}{6}$ m.",
            r"Chaque morceau mesure exactement $1{,}83$ m.",
            r"$\dfrac{11}{6} \approx 1{,}83$ au centième près.",
            r"$\dfrac{11}{6}$ a une écriture décimale illimitée.",
            r"Six morceaux de $1{,}83$ m mesurent en tout $11$ m.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La valeur exacte** : chaque morceau mesure $11 \div 6 = \dfrac{11}{6}$ m (vrai) (figure).
2. **L'écriture décimale** : $11 \div 6 = 1{,}8333\ldots$, le chiffre $3$ se répète sans fin (vrai) ; au centième, $\dfrac{11}{6} \approx 1{,}83$ (vrai), mais pas « exactement » (faux).
3. **Contrôler** : $6 \times 1{,}83 = 10{,}98$ m, il manque $2$ cm (faux) ; $6 \times \dfrac{11}{6} = 11$ m exactement.

::: resultat
Vraies : chaque morceau mesure exactement $\dfrac{11}{6}$ m ; $\dfrac{11}{6} \approx 1{,}83$ au centième près ; $\dfrac{11}{6}$ a une écriture décimale illimitée.
:::

::: attention Erreur fréquente
Écrire $\dfrac{11}{6} = 1{,}83$ : c'est une valeur approchée ; on écrit $\dfrac{11}{6} \approx 1{,}83$ et on garde la fraction dans les calculs.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Rationnels, sommes et différences",
        "intro": "Reconnaître un nombre rationnel, simplifier une fraction, trouver une écriture décimale et additionner des fractions.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Produits, quotients et priorités",
        "intro": "Trouver un inverse, multiplier et diviser des fractions, simplifier avant de multiplier et respecter les priorités.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Fraction d'une quantité et comparaisons",
        "intro": "Prendre une fraction d'une quantité ou d'un reste, comparer des fractions et distinguer valeur exacte et valeur approchée.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
