# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Utiliser les variables et les instructions élémentaires » (notion 177).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Les relevés de pluie : pluie = [0, 12, 3, 0, 25, 8, 0, 17, 4, 31] (10 jours, total 100 mm) ; indice et rang,
type de 100 / len(pluie), somme sur range(4, 8), conditions et nombres de jours, if / elif / else, cumul avec
while, recherche du maximum (ordre des lignes), bilan. Tous les programmes sont exécutés par verif_quiz.py.
"""

PARTIES = [
    "Variables et types",
    "Affectation et séquence d’instructions",
    "Écrire une formule combinant des variables",
    "Instruction conditionnelle",
    "Boucle bornée : for",
    "Boucle non bornée : while",
    "Conditions composées : and, or, not",
    "Listes : stocker, parcourir et filtrer des données",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les relevés de pluie",
    "intro": "Une épreuve en 8 questions : indices d'une liste, types, boucle for, conditions composées, if / elif / else, boucle while, recherche du maximum, bilan.",
    "duree": 30,
    "parties": [_I, _IV, _V, _VI, _VII, _VIII, _IX],
    "contexte": r"""Une station météo a noté la hauteur de pluie tombée chaque jour, en millimètres, pendant $10$ jours (figure). Les relevés sont rangés dans l'ordre des jours dans une liste Python :

```python
pluie = [0, 12, 3, 0, 25,
         8, 0, 17, 4, 31]
```

Les programmes des questions sont écrits à la suite de cette ligne.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Indice et rang",
            "partie": _VIII,
            "enonce": r"Que vaut `pluie[4]` ?",
            "choix": [r"`25`", r"`0`", r"`8`", r"Une erreur `IndexError`"],
            "bonne": 0,
            "explication": r"""1. **Les indices** : le premier élément a l'indice $0$ ; les indices vont donc de $0$ à $9$ pour $10$ éléments.
2. **L'indice $4$** : c'est le **cinquième** élément de la liste, la pluie du jour $5$ (figure).
3. **La lecture** : `pluie[0]` à `pluie[4]` valent $0$, $12$, $3$, $0$, $25$ : `pluie[4]` vaut $25$.

::: resultat
`pluie[4]` vaut `25` (pluie du cinquième jour).
:::

::: attention Erreur fréquente
Compter les indices à partir de $1$ : on lit alors le quatrième élément, `0`, au lieu du cinquième.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le type d'un quotient",
            "partie": _I,
            "enonce": r"La pluie totale est de $100$ mm. L'expression `100 / len(pluie)` est de type `int`, puisque sa valeur est un nombre entier.",
            "reponse": False,
            "explication": r"""1. **La longueur** : `len(pluie)` vaut $10$, donc l'expression calcule $100 \div 10$.
2. **L'opérateur `/`** : en Python, une division `/` donne **toujours** un flottant, même quand le résultat tombe juste (figure).
3. **Le résultat** : `100 / len(pluie)` vaut `10.0`, de type `float` ; seul le quotient entier `100 // len(pluie)` donnerait l'entier `10`.

::: resultat
Faux : `100 / len(pluie)` vaut `10.0`, de type `float`.
:::

::: attention Erreur fréquente
Juger le type sur la valeur mathématique : `10.0` et `10` sont égaux, mais `10.0` est un `float` et `10` un `int`.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une somme avec range",
            "partie": _V,
            "enonce": r"""Qu'affiche le programme suivant ?

```python
t = 0
for i in range(4, 8):
    t = t + pluie[i]
print(t)
```""",
            "nature": "nombre",
            "reponses": ["50"],
            "acceptees": ["50"],
            "refusees": ["54", "33", "58", "25"],
            "tolerance": 0,
            "placeholder": "valeur affichée",
            "explication": r"""1. **Les indices parcourus** : `range(4, 8)` donne $4$, $5$, $6$, $7$ ; la borne $8$ est exclue.
2. **Le tableau de suivi** : `t` vaut $0$, puis $0 + 25 = 25$, $25 + 8 = 33$, $33 + 0 = 33$, $33 + 17 = 50$ (figure).
3. **L'affichage** : après la boucle, le programme affiche $50$, la pluie des jours $5$ à $8$.

::: resultat
Le programme affiche `50`.
:::

::: attention Erreur fréquente
Inclure l'indice $8$ (on trouve $54$) ou décaler les indices d'un rang (on trouve $33$) : `range(4, 8)` donne exactement $4$, $5$, $6$, $7$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Compter avec des conditions",
            "partie": _VII,
            "enonce": r"Pour chaque condition portant sur une hauteur `h` de la liste, associer le nombre de jours qui la vérifient.",
            "gauche": [r"`h == 0`", r"`h >= 20`", r"`not (h > 5)`", r"`h < 5 or h > 20`"],
            "droite": [r"$3$", r"$2$", r"$5$", r"$7$"],
            "explication": r"""1. **Conditions simples** : `h == 0` est vraie pour les trois jours sans pluie ; `h >= 20` pour $25$ et $31$, soit $2$ jours (figure).
2. **Le connecteur `not`** : `not (h > 5)` équivaut à `h <= 5` : $0$, $3$, $0$, $0$, $4$, soit $5$ jours.
3. **Le connecteur `or`** : `h < 5 or h > 20` est vraie si l'une des deux l'est : $0$, $3$, $0$, $0$, $4$ (moins de $5$) et $25$, $31$ (plus de $20$), soit $7$ jours.

::: resultat
`h == 0` : $3$ jours ; `h >= 20` : $2$ ; `not (h > 5)` : $5$ ; `h < 5 or h > 20` : $7$.
:::

::: attention Erreur fréquente
Traduire `not (h > 5)` par `h < 5` : le contraire de « strictement plus grand que $5$ » est « inférieur **ou égal** à $5$ ».
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Classer une journée",
            "partie": _IV,
            "enonce": r"""Qu'affiche le programme suivant ?

```python
h = pluie[8]
if h >= 20:
    print("forte")
elif h >= 5:
    print("modérée")
elif h > 0:
    print("faible")
else:
    print("sèche")
```""",
            "choix": [r"`faible`", r"`modérée`", r"`sèche`", r"`faible` puis `sèche`"],
            "bonne": 0,
            "explication": r"""1. **La valeur** : `pluie[8]` est le neuvième relevé, `h` vaut $4$.
2. **Les tests, dans l'ordre** : `4 >= 20` est faux, `4 >= 5` est faux, `4 > 0` est vrai : Python exécute `print("faible")` (figure).
3. **La suite** : dès qu'un test est vrai, les autres cas (`else` compris) sont ignorés : une seule ligne est affichée.

::: resultat
Le programme affiche `faible`.
:::

::: attention Erreur fréquente
Croire que le `else` s'exécute aussi : dans un `if` / `elif` / `else`, **un seul** bloc est exécuté.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un cumul avec while",
            "partie": _VI,
            "enonce": r"""Qu'affiche le programme suivant ?

```python
c = 0
j = 0
while c <= 50:
    c = c + pluie[j]
    j = j + 1
print(j)
```""",
            "nature": "nombre",
            "reponses": ["8"],
            "acceptees": ["8"],
            "refusees": ["7", "65", "9", "5"],
            "tolerance": 0,
            "placeholder": "valeur affichée",
            "explication": r"""1. **Le principe** : `c` cumule les hauteurs de pluie, `j` compte les jours ; on continue **tant que** le cumul ne dépasse pas $50$ mm.
2. **Le tableau de suivi** : après chaque tour, `c` vaut $0$, $12$, $15$, $15$, $40$, $48$, $48$, puis $65$ au huitième tour, et `j` vaut alors $8$ (figure).
3. **La sortie** : le test `65 <= 50` est faux, la boucle s'arrête et le programme affiche $8$ : le cumul dépasse $50$ mm au bout de $8$ jours.

::: resultat
Le programme affiche `8`.
:::

::: attention Erreur fréquente
Répondre l'indice du dernier relevé ajouté ($7$) ou la valeur de `c` ($65$) : `j` a été augmenté **après** l'ajout, il compte les jours.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Chercher la plus forte pluie",
            "partie": _VIII,
            "enonce": r"Remettre dans l'ordre les lignes d'un programme qui affiche la plus forte pluie de la période.",
            "etapes": [
                r"`m = pluie[0]`",
                r"`for h in pluie:`",
                r"`if h > m:` (indenté une fois)",
                r"`m = h` (indenté deux fois)",
                r"`print(m)` (sans indentation)",
            ],
            "explication": r"""1. **Initialiser** : on part du premier relevé, `m = pluie[0]`, avant la boucle.
2. **Parcourir et comparer** : `for h in pluie:` puis, dans la boucle, `if h > m:` et, dans ce test, `m = h` : `m` prend successivement les valeurs $0$, $12$, $25$, $31$ (figure).
3. **Afficher après la boucle** : `print(m)` n'est pas indenté ; le programme affiche $31$.

::: resultat
Ordre : `m = pluie[0]` ; `for h in pluie:` ; `if h > m:` ; `m = h` ; `print(m)`. Il affiche `31`.
:::

::: attention Erreur fréquente
Écrire `m = 0` « par habitude » ou mettre `print(m)` dans la boucle : on affiche alors un maximum provisoire à chaque tour.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur la liste",
            "partie": _IX,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"`pluie[10]` provoque une erreur `IndexError`",
                r"`for i in range(1, 10):` parcourt tous les indices de `pluie`",
                r"La pluie moyenne, $10$ mm, s'obtient en additionnant les hauteurs dans une boucle puis en divisant par `len(pluie)`",
                r"`if h = 0:` teste si le jour est sec",
                r"Après `pluie.append(6)`, `len(pluie)` vaut $11$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Indices** : ils vont de $0$ à $9$ : `pluie[10]` n'existe pas (`IndexError`, vrai) et `range(1, 10)` oublie l'indice $0$ (faux).
2. **Moyenne** : le total vaut $100$, et $100 \div 10 = 10$ : vrai ; **comparer** se fait avec `==`, `if h = 0:` est une `SyntaxError` : faux (figure).
3. **Ajouter** : `append` place $6$ à la fin, la liste compte alors $11$ éléments : vrai.

::: resultat
Vraies : `pluie[10]` provoque `IndexError` ; la moyenne vaut $10$ mm ; après `append`, la longueur est $11$.
:::

::: attention Erreur fréquente
Oublier que le dernier indice est `len(pluie) - 1` : une liste de $10$ éléments n'a pas d'indice $10$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
