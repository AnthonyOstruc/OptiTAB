# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Carrés et racines carrées » (4e, notion 254).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (carré, racine carrée), _P[2:3] (encadrer, approcher),
_P[3:5] (équation x² = a, sommes d'aires).
Données différentes du cours, des exercices et de la fiche : (−9)² ; 0,7² ; −4², (−4)², 2 × 4², (2 × 4)² ; √1,69 ;
√−25, √0,81, √(144 + 25), (√11)² ; √57 ; √53 et 7,3 ; √150 ; √40 ; √28 ; x² = 81 ; x² = −16 ; 5x² = 320 ;
triangles 20, 21, 29 et 6, 7, 9 ; carrés de côtés 1,1 et 6.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_254", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 254,
    "titre": "Carrés et racines carrées",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : carré et racine carrée
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le carré d'un négatif",
        "partie": _P[0],
        "enonce": r"Calculer $(-9)^2$.",
        "choix": [
            r"$81$",
            r"$-81$",
            r"$-18$",
            r"$18$",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : $(-9)^2 = (-9) \times (-9)$ ; le carré porte sur tout ce qui est entre parenthèses (figure).
2. **Le signe** : deux facteurs de même signe donnent un produit positif.
3. **La valeur** : $9 \times 9 = 81$, donc $(-9)^2 = 81$ ; un nombre et son opposé ont le même carré : $9^2 = 81$ aussi.

::: resultat
$(-9)^2 = 81$.
:::

::: attention Erreur fréquente
Multiplier par $2$ : $(-9) \times 2 = -18$ ; le carré multiplie le nombre par lui-même.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le carré d'un décimal",
        "partie": _P[0],
        "enonce": r"$0{,}7^2 = 0{,}49$.",
        "reponse": True,
        "explication": r"""1. **Écrire le produit** : $0{,}7^2 = 0{,}7 \times 0{,}7$ (figure).
2. **Calculer** : $7 \times 7 = 49$, et le produit a $1 + 1 = 2$ chiffres après la virgule : $0{,}49$.
3. **Contrôler** : un nombre entre $0$ et $1$ a un carré plus petit que lui : $0{,}49 < 0{,}7$. L'affirmation est vraie.

::: resultat
Vrai : $0{,}7^2 = 0{,}49$.
:::

::: attention Erreur fréquente
Écrire $0{,}7^2 = 1{,}4$ (le double) ou $0{,}049$ (mauvais nombre de décimales).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Parenthèses et priorités",
        "partie": _P[0],
        "enonce": r"Associer chaque expression à sa valeur.",
        "gauche": [
            r"$-4^2$",
            r"$(-4)^2$",
            r"$2 \times 4^2$",
            r"$(2 \times 4)^2$",
        ],
        "droite": [r"$-16$", r"$16$", r"$32$", r"$64$"],
        "explication": r"""1. **Sans parenthèses, le carré ne porte que sur le nombre juste devant** : $-4^2 = -(4 \times 4) = -16$ et $2 \times 4^2 = 2 \times 16 = 32$ (figure).
2. **Avec parenthèses, il porte sur toute la parenthèse** : $(-4)^2 = (-4) \times (-4) = 16$ et $(2 \times 4)^2 = 8^2 = 64$.
3. **Contrôler** : les quatre valeurs sont différentes, alors que les expressions se ressemblent : les parenthèses changent tout.

::: resultat
$-4^2 = -16$ ; $(-4)^2 = 16$ ; $2 \times 4^2 = 32$ ; $(2 \times 4)^2 = 64$.
:::

::: attention Erreur fréquente
Lire $-4^2$ comme $(-4)^2$ : la puissance passe avant le signe « $-$ », qui s'applique ensuite.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La racine d'un décimal",
        "partie": _P[1],
        "enonce": r"Calculer $\sqrt{1{,}69}$.",
        "nature": "nombre",
        "reponses": ["1,3"],
        "acceptees": ["1,3", "13/10", "1,30"],
        "refusees": ["0,845", "13", "-1,3"],
        "unite": "",
        "placeholder": "un nombre",
        "explication": r"""1. **Chercher le nombre positif dont le carré vaut $1{,}69$** : $13^2 = 169$ (figure).
2. **Placer la virgule** : $1{,}3^2 = 1{,}3 \times 1{,}3 = 1{,}69$ (deux chiffres après la virgule).
3. **Conclure** : $1{,}3$ est positif et $1{,}3^2 = 1{,}69$, donc $\sqrt{1{,}69} = 1{,}3$.

::: resultat
$\sqrt{1{,}69} = 1{,}3$.
:::

::: attention Erreur fréquente
Prendre la moitié : $1{,}69 \div 2 = 0{,}845$ ; la racine carrée n'est pas la moitié.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux sur les racines",
        "partie": _P[1],
        "enonce": r"Cocher les égalités et affirmations vraies.",
        "choix": [
            r"$\sqrt{-25}$ n'existe pas.",
            r"$\sqrt{0{,}81} = 0{,}09$.",
            r"$\sqrt{144 + 25} = 13$.",
            r"$\sqrt{144} + \sqrt{25} = 13$.",
            r"$\left(\sqrt{11}\right)^2 = 11$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le domaine** : un carré n'est jamais négatif, aucun nombre n'a pour carré $-25$ : $\sqrt{-25}$ n'existe pas ; et $0{,}9^2 = 0{,}81$, donc $\sqrt{0{,}81} = 0{,}9$, pas $0{,}09$ (figure).
2. **Racine d'une somme** : $\sqrt{144 + 25} = \sqrt{169} = 13$, mais $\sqrt{144} + \sqrt{25} = 12 + 5 = 17$.
3. **La racine défait le carré** : pour $a \geq 0$, $\left(\sqrt{a}\right)^2 = a$, donc $\left(\sqrt{11}\right)^2 = 11$.

::: resultat
Vraies : $\sqrt{-25}$ n'existe pas ; $\sqrt{144 + 25} = 13$ ; $\left(\sqrt{11}\right)^2 = 11$.
:::

::: attention Erreur fréquente
Croire que $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$ : ici $13 \neq 17$ ; on calcule d'abord la somme sous le radical.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : encadrer et approcher
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Encadrer entre deux entiers",
        "partie": _P[2],
        "enonce": r"Entre quels entiers consécutifs se trouve $\sqrt{57}$ ?",
        "choix": [
            r"Entre $7$ et $8$",
            r"Entre $28$ et $29$",
            r"Entre $6$ et $7$",
            r"Entre $8$ et $9$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les carrés parfaits qui entourent $57$** : $49 < 57 < 64$ (figure).
2. **Écrire avec des carrés** : $7^2 = 49 < 57 < 64 = 8^2$.
3. **Prendre les racines** : les nombres positifs sont rangés comme leurs carrés, donc $7 < \sqrt{57} < 8$.

::: resultat
$7 < \sqrt{57} < 8$.
:::

::: attention Erreur fréquente
Diviser par $2$ : $57 \div 2 = 28{,}5$ ; or $28^2 = 784$, bien plus que $57$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer une racine et un décimal",
        "partie": _P[2],
        "enonce": r"$\sqrt{53} > 7{,}3$.",
        "reponse": False,
        "explication": r"""1. **Deux nombres positifs** : on peut les comparer en comparant leurs carrés (figure).
2. **Les carrés** : $\left(\sqrt{53}\right)^2 = 53$ et $7{,}3^2 = 53{,}29$.
3. **Conclure** : $53 < 53{,}29$, donc $\sqrt{53} < 7{,}3$. L'affirmation est fausse.

::: resultat
Faux : $\sqrt{53} < 7{,}3$.
:::

::: attention Erreur fréquente
Comparer $53$ et $7{,}3$ directement : il faut comparer $53$ au carré de $7{,}3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arrondir une racine au dixième",
        "partie": _P[2],
        "enonce": r"Donner l'arrondi au dixième de $\sqrt{150}$.",
        "nature": "nombre",
        "reponses": ["12,2"],
        "acceptees": ["12,2", "12.2", "12,20"],
        "refusees": ["12", "75", "12,3"],
        "unite": "",
        "placeholder": "arrondi au dixième",
        "explication": r"""1. **Encadrer entre deux entiers** : $12^2 = 144 < 150 < 169 = 13^2$, donc $12 < \sqrt{150} < 13$ (figure).
2. **Affiner au dixième** : $12{,}2^2 = 148{,}84 < 150 < 151{,}29 = 12{,}3^2$, donc $12{,}2 < \sqrt{150} < 12{,}3$.
3. **Choisir le plus proche** : $12{,}25^2 = 150{,}062\,5 > 150$, donc $\sqrt{150} < 12{,}25$ ; la calculatrice affiche $12{,}247\ldots$ et l'arrondi au dixième est $12{,}2$.

::: resultat
$\sqrt{150} \approx 12{,}2$.
:::

::: attention Erreur fréquente
Arrondir à $12{,}3$ parce que $\sqrt{150}$ est « presque au milieu » : il faut regarder le chiffre des centièmes, ici $4$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Encadrer au dixième",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de l'encadrement de $\sqrt{40}$ au dixième.",
        "etapes": [
            r"$6^2 = 36 < 40 < 49 = 7^2$",
            r"$6 < \sqrt{40} < 7$",
            r"$6{,}3^2 = 39{,}69 < 40 < 40{,}96 = 6{,}4^2$",
            r"$6{,}3 < \sqrt{40} < 6{,}4$",
        ],
        "explication": r"""1. **Les carrés parfaits** : $40$ est entre $36 = 6^2$ et $49 = 7^2$ (figure).
2. **Encadrement à l'unité** : on prend les racines : $6 < \sqrt{40} < 7$.
3. **Affiner** : on essaie $6{,}1$ ; $6{,}2$ ; … : $6{,}3^2 = 39{,}69 < 40 < 40{,}96 = 6{,}4^2$, donc $6{,}3 < \sqrt{40} < 6{,}4$.

::: resultat
$6^2 = 36 < 40 < 49 = 7^2$, donc $6 < \sqrt{40} < 7$ ; puis $6{,}3^2 = 39{,}69 < 40 < 40{,}96 = 6{,}4^2$, donc $6{,}3 < \sqrt{40} < 6{,}4$.
:::

::: attention Erreur fréquente
Chercher les dixièmes avant de connaître l'entier : on encadre d'abord entre deux entiers, puis on affine.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Valeur exacte et valeur approchée",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$\sqrt{28} > 5$.",
            r"$\sqrt{28} = 5{,}29$.",
            r"$\sqrt{28} < 5{,}3$.",
            r"$\sqrt{28} > \sqrt{29}$.",
            r"$\sqrt{28} \approx 5{,}29$ (arrondi au centième).",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Comparer avec des carrés** : $5^2 = 25 < 28$ donc $\sqrt{28} > 5$ ; $5{,}3^2 = 28{,}09 > 28$ donc $\sqrt{28} < 5{,}3$ (figure).
2. **Ranger deux racines** : $28 < 29$, donc $\sqrt{28} < \sqrt{29}$.
3. **Valeur exacte ou approchée** : la calculatrice affiche $5{,}291\,5\ldots$ ; $5{,}29^2 = 27{,}984\,1 \neq 28$, donc on écrit $\sqrt{28} \approx 5{,}29$ et non « $=$ ».

::: resultat
Vraies : $\sqrt{28} > 5$ ; $\sqrt{28} < 5{,}3$ ; $\sqrt{28} \approx 5{,}29$ au centième.
:::

::: attention Erreur fréquente
Écrire « $=$ » avec une valeur arrondie : seul $\sqrt{28}$ est la valeur exacte.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : équations et sommes d'aires
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux solutions",
        "partie": _P[3],
        "enonce": r"Quelles sont les solutions de l'équation $x^2 = 81$ ?",
        "choix": [
            r"$9$ et $-9$",
            r"$9$ seulement",
            r"$40{,}5$ et $-40{,}5$",
            r"Il n'y a aucune solution.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le signe de $81$** : $81 > 0$, donc l'équation $x^2 = 81$ a deux solutions, $\sqrt{81}$ et $-\sqrt{81}$ (figure).
2. **Calculer** : $\sqrt{81} = 9$ car $9^2 = 81$.
3. **Contrôler les deux** : $9^2 = 81$ et $(-9)^2 = 81$.

::: resultat
Les solutions sont $9$ et $-9$.
:::

::: attention Erreur fréquente
Oublier la solution négative : $(-9)^2 = 81$ aussi.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une équation sans solution",
        "partie": _P[3],
        "enonce": r"L'équation $x^2 = -16$ n'a aucune solution.",
        "reponse": True,
        "explication": r"""1. **Le signe d'un carré** : pour tout nombre $x$, $x^2 \geq 0$ (figure).
2. **Comparer** : $-16 < 0$, aucun carré ne peut valoir $-16$.
3. **Tester les candidats** : $4^2 = 16$ et $(-4)^2 = 16$, jamais $-16$. L'affirmation est vraie.

::: resultat
Vrai : l'équation $x^2 = -16$ n'a aucune solution.
:::

::: attention Erreur fréquente
Répondre $x = -4$ : $(-4)^2 = 16$, pas $-16$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Se ramener à x² = a",
        "partie": _P[3],
        "enonce": r"Résoudre l'équation $5x^2 = 320$ et donner sa solution positive.",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8", "8,0"],
        "refusees": ["64", "32", "-8"],
        "unite": "",
        "placeholder": "solution positive",
        "explication": r"""1. **Isoler $x^2$** : on divise par $5$ : $x^2 = 320 \div 5 = 64$ (figure).
2. **Appliquer la propriété** : $64 > 0$, donc deux solutions, $\sqrt{64} = 8$ et $-8$.
3. **Choisir et contrôler** : la solution positive est $8$ ; $5 \times 8^2 = 5 \times 64 = 320$.

::: resultat
La solution positive est $x = 8$ (l'autre solution est $-8$).
:::

::: attention Erreur fréquente
S'arrêter à $x^2 = 64$ et répondre $64$ : il reste à prendre la racine carrée.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Comparer des aires de carrés",
        "partie": _P[4],
        "enonce": r"On construit un carré sur chaque côté de deux triangles : l'un a des côtés de $20$ cm, $21$ cm et $29$ cm, l'autre de $6$ cm, $7$ cm et $9$ cm. Dans quel triangle l'aire du carré construit sur le plus grand côté est-elle égale à la somme des aires des deux autres carrés ?",
        "choix": [
            r"Seulement dans le triangle de côtés $20$, $21$ et $29$ cm",
            r"Seulement dans le triangle de côtés $6$, $7$ et $9$ cm",
            r"Dans les deux triangles",
            r"Dans aucun des deux triangles",
        ],
        "bonne": 0,
        "explication": r"""1. **Premier triangle** : $20^2 + 21^2 = 400 + 441 = 841$ et $29^2 = 841$ : les aires sont égales (figure).
2. **Second triangle** : $6^2 + 7^2 = 36 + 49 = 85$ et $9^2 = 81$ : $85 \neq 81$.
3. **Conclure** : l'égalité n'a lieu que dans le premier triangle ; on verra au chapitre suivant à quel type de triangle cela correspond.

::: resultat
Seulement dans le triangle de côtés $20$ cm, $21$ cm et $29$ cm.
:::

::: attention Erreur fréquente
Comparer les longueurs au lieu des aires : $20 + 21 = 41 \neq 29$, mais ce sont les carrés qu'il faut additionner.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le côté d'une somme d'aires",
        "partie": _P[4],
        "enonce": r"On a deux carrés de côtés $1{,}1$ cm et $6$ cm, et un troisième carré dont l'aire est la somme de leurs aires. Cocher les affirmations vraies.",
        "choix": [
            r"Les deux premiers carrés ont pour aires $1{,}21$ cm² et $36$ cm².",
            r"Le troisième carré a pour côté $1{,}1 + 6 = 7{,}1$ cm.",
            r"Le troisième carré a pour aire $37{,}21$ cm² et pour côté $6{,}1$ cm.",
            r"$\sqrt{1{,}21} + \sqrt{36} = \sqrt{37{,}21}$.",
            r"$6{,}1^2 = 1{,}1^2 + 6^2$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les aires** : $1{,}1^2 = 1{,}21$ cm² et $6^2 = 36$ cm², d'où une somme de $37{,}21$ cm² (figure).
2. **Le côté du troisième carré** : $\sqrt{37{,}21} = 6{,}1$ cm, car $6{,}1^2 = 37{,}21$ ; donc $6{,}1^2 = 1{,}1^2 + 6^2$.
3. **Écarter le piège** : $\sqrt{1{,}21} + \sqrt{36} = 1{,}1 + 6 = 7{,}1 \neq 6{,}1$ ; ajouter les côtés ne donne pas le côté du carré.

::: resultat
Vraies : les aires sont $1{,}21$ cm² et $36$ cm² ; le troisième carré a pour aire $37{,}21$ cm² et pour côté $6{,}1$ cm ; $6{,}1^2 = 1{,}1^2 + 6^2$.
:::

::: attention Erreur fréquente
Additionner les côtés ($7{,}1$ cm) : la racine d'une somme n'est pas la somme des racines.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Carré et racine carrée",
        "intro": "Calculer un carré en respectant les parenthèses, calculer une racine carrée et éviter les pièges du radical.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Encadrer et approcher une racine carrée",
        "intro": "Encadrer une racine carrée entre deux entiers puis au dixième, comparer avec un décimal et arrondir.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations et sommes d'aires",
        "intro": "Résoudre une équation x² = a, puis comparer et additionner des aires de carrés avant le théorème de Pythagore.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
