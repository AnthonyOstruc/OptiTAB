# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Notion de fonction » (mathématiques Seconde, notion 178).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La location de vélos : prix(h) = 4 si h <= 1, sinon 4 + 3 * (h - 1) ; recette(n, h) = n * prix(h) ;
duree() = randint(1, 5). Image, ordre des arguments, fonction qui en appelle une autre, tableau de valeurs,
valeurs possibles d'un appel aléatoire, fréquence (probabilité 3/5), seuil avec while (ordre des lignes),
bilan des erreurs. Tous les programmes sont exécutés par verif_quiz.py.
"""

PARTIES = [
    "Définir et appeler une fonction",
    "Plusieurs arguments, plusieurs instructions",
    "Fonctions qui en appellent d’autres ; variables locales",
    "Fonctions renvoyant un nombre aléatoire",
    "Répéter une expérience : fréquence",
    "Tableau de valeurs et balayage",
    "Pour aller plus loin : moyenne et écart type, sans liste",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la location de vélos",
    "intro": "Une épreuve en 8 questions : appel d'une fonction, ordre des arguments, fonction qui en appelle une autre, tableau de valeurs, hasard, fréquence, seuil avec while, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VIII],
    "contexte": r"""Une station loue des vélos à l'heure : $4$ € pour la première heure (ou moins), puis $3$ € par heure supplémentaire (figure). Son programme commence par les lignes suivantes ; `h` est une durée en heures et `n` un nombre de clients.

```python
from random import randint

def prix(h):
    if h <= 1:
        return 4
    return 4 + 3 * (h - 1)

def recette(n, h):
    return n * prix(h)

def duree():
    return randint(1, 5)
```

Les programmes des questions sont écrits à la suite de ces lignes.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Calculer un prix",
            "partie": _I,
            "enonce": r"Que renvoie l'appel `prix(3)` ?",
            "choix": [r"`10`", r"`13`", r"`12`", r"`7`"],
            "bonne": 0,
            "explication": r"""1. **Le test** : `3 <= 1` est faux, le premier `return` n'est pas exécuté.
2. **Le calcul** : la fonction renvoie $4 + 3 \times (3 - 1) = 4 + 6 = 10$ (figure).
3. **Le sens** : $4$ € pour la première heure, puis $3$ € pour chacune des deux heures suivantes, soit $10$ €.

::: resultat
`prix(3)` renvoie `10`.
:::

::: attention Erreur fréquente
Compter $3$ € pour les trois heures en plus des $4$ € ($4 + 9 = 13$) : seules les `h - 1` heures après la première sont facturées $3$ €.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'ordre des arguments",
            "partie": _II,
            "enonce": r"Les appels `recette(5, 2)` et `recette(2, 5)` renvoient la même valeur.",
            "reponse": False,
            "explication": r"""1. **Premier appel** : dans `recette(5, 2)`, `n` vaut $5$ et `h` vaut $2$ : $5 \times$ `prix(2)` $= 5 \times 7 = 35$.
2. **Second appel** : dans `recette(2, 5)`, `n` vaut $2$ et `h` vaut $5$ : $2 \times$ `prix(5)` $= 2 \times 16 = 32$ (figure).
3. **Conclusion** : $35 \neq 32$ ; les valeurs sont affectées aux arguments dans l'ordre de la définition, `n` puis `h`.

::: resultat
Faux : `recette(5, 2)` renvoie `35` et `recette(2, 5)` renvoie `32`.
:::

::: attention Erreur fréquente
Croire que l'ordre ne compte pas, comme dans un produit : ici les deux arguments n'ont pas le même rôle (clients, puis heures).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une fonction qui appelle prix",
            "partie": _III,
            "enonce": r"""Un groupe loue trois vélos, pour $1$ h, $2$ h et $4$ h. Que renvoie l'appel `journee(1, 2, 4)` ?

```python
def journee(a, b, c):
    return prix(a) + prix(b) + prix(c)
```""",
            "nature": "nombre",
            "reponses": ["24"],
            "acceptees": ["24"],
            "refusees": ["22", "21", "13", "7"],
            "tolerance": 0,
            "placeholder": "valeur renvoyée",
            "explication": r"""1. **Trois appels** : `journee` appelle `prix` trois fois, avec $1$, puis $2$, puis $4$ (figure).
2. **Les prix** : `prix(1)` $= 4$ ; `prix(2)` $= 4 + 3 = 7$ ; `prix(4)` $= 4 + 3 \times 3 = 13$.
3. **La somme** : $4 + 7 + 13 = 24$.

::: resultat
`journee(1, 2, 4)` renvoie `24`.
:::

::: attention Erreur fréquente
Additionner les durées puis calculer `prix(7)` $= 22$ : chaque vélo paie sa propre première heure à $4$ €.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Un tableau de valeurs",
            "partie": _VI,
            "enonce": r"""On exécute la boucle suivante. Associer chaque durée affichée au prix affiché à côté d'elle.

```python
for h in range(2, 9, 2):
    print(h, prix(h))
```""",
            "gauche": [r"`2`", r"`4`", r"`6`", r"`8`"],
            "droite": [r"`7`", r"`13`", r"`19`", r"`25`"],
            "explication": r"""1. **Les durées** : `range(2, 9, 2)` donne $2$, $4$, $6$, $8$ ; la borne $9$ est exclue.
2. **Les prix** : `prix(2)` $= 7$, `prix(4)` $= 13$, `prix(6)` $= 19$, `prix(8)` $= 25$ (figure).
3. **La régularité** : quand la durée augmente de $2$ h, le prix augmente de $2 \times 3 = 6$ €.

::: resultat
`2` : `7` ; `4` : `13` ; `6` : `19` ; `8` : `25`.
:::

::: attention Erreur fréquente
Calculer $4 + 3h$ au lieu de $4 + 3(h - 1)$ : on trouverait $10$ pour $2$ h, en faisant payer deux fois la première heure.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les valeurs possibles",
            "partie": _IV,
            "enonce": r"La station simule la durée d'une location avec `duree()`. Quelles valeurs l'appel `prix(duree())` peut-il renvoyer ?",
            "choix": [
                r"$4$, $7$, $10$, $13$ ou $16$",
                r"$1$, $2$, $3$, $4$ ou $5$",
                r"$4$, $7$, $10$ ou $13$",
                r"$4$, $7$, $10$, $13$, $16$ ou $19$",
            ],
            "bonne": 0,
            "explication": r"""1. **D'abord `duree()`** : l'appel le plus intérieur est calculé en premier ; `randint(1, 5)` renvoie une durée entière de $1$ à $5$ heures, bornes incluses.
2. **Puis `prix`** : chaque durée donne un prix : $4$, $7$, $10$, $13$, $16$ (figure).
3. **Conclusion** : cinq prix possibles, chacun avec la probabilité $\dfrac{1}{5}$.

::: resultat
`prix(duree())` renvoie $4$, $7$, $10$, $13$ ou $16$.
:::

::: attention Erreur fréquente
Exclure la durée $5$ comme dans un `range` (on oublie $16$), ou donner les durées au lieu des prix.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une fréquence de longues locations",
            "partie": _V,
            "enonce": r"""On considère la fonction suivante.

```python
def freq(n):
    k = 0
    for i in range(n):
        if prix(duree()) > 8:
            k = k + 1
    return k / n
```

Pour un très grand nombre `n` de locations simulées, de quelle probabilité la valeur renvoyée par `freq(n)` est-elle en général proche ?""",
            "nature": "nombre",
            "reponses": ["0,6"],
            "acceptees": ["0,6", "3/5"],
            "refusees": ["0,4", "0,5", "3", "0,8"],
            "tolerance": 0,
            "placeholder": "probabilité (décimal)",
            "explication": r"""1. **La condition** : `prix(duree()) > 8` est vraie pour les prix $10$, $13$, $16$, c'est-à-dire pour les durées $3$, $4$, $5$ (figure).
2. **La probabilité** : `duree()` renvoie chacune des $5$ durées avec la probabilité $\dfrac{1}{5}$ ; $3$ durées conviennent : $p = \dfrac{3}{5} = 0{,}6$.
3. **La fréquence** : la fonction compte les succès dans `k` et renvoie `k / n` ; pour `n` grand, cette fréquence est en général proche de $0{,}6$.

::: resultat
Pour `n` grand, `freq(n)` est en général proche de $0{,}6$.
:::

::: attention Erreur fréquente
Comparer les **durées** à $8$ (« plus de $8$ heures : impossible ») : la condition porte sur le **prix**, et $10 \gt 8$ dès $3$ heures.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Un seuil avec while",
            "partie": _VI,
            "enonce": r"La fonction `heures_max(budget)` doit renvoyer la plus longue durée, en heures entières, que l'on peut louer avec `budget` euros. Remettre ses lignes dans l'ordre.",
            "etapes": [
                r"`def heures_max(budget):`",
                r"`h = 1` (indenté une fois)",
                r"`while prix(h + 1) <= budget:` (indenté une fois)",
                r"`h = h + 1` (indenté deux fois)",
                r"`return h` (indenté une fois, après la boucle)",
            ],
            "explication": r"""1. **En-tête et départ** : la ligne `def` vient en premier, puis on part d'une heure, `h = 1`.
2. **La boucle** : on ajoute une heure **tant que** la durée suivante reste payable, `while prix(h + 1) <= budget:`, puis `h = h + 1` dans la boucle (figure).
3. **Le renvoi** : `return h` après la boucle. Pour $30$ € : `prix(9)` $= 28 \le 30$ mais `prix(10)` $= 31 \gt 30$, donc `heures_max(30)` renvoie $9$.

::: resultat
Ordre : `def heures_max(budget):` ; `h = 1` ; `while prix(h + 1) <= budget:` ; `h = h + 1` ; `return h`. Par exemple, `heures_max(30)` renvoie `9`.
:::

::: attention Erreur fréquente
Écrire `while prix(h) <= budget:` : la boucle irait une heure trop loin et renverrait $10$, une durée qui coûte $31$ €.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur le programme",
            "partie": _VIII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Deux appels `freq(1000)` renvoient toujours le même nombre",
                r"Si l'on remplace les deux `return` de `prix` par des `print`, l'appel `journee(1, 2, 4)` provoque une erreur",
                r"`prix(2.5)` provoque une erreur, car une durée doit être entière",
                r"Sans la ligne `from random import randint`, l'appel `duree()` provoque une erreur `NameError`",
                r"`prix(0)` renvoie $4$ : une location très courte paie la première heure",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Fluctuation et cas limite** : `freq` simule des locations au hasard, deux appels donnent en général deux fréquences différentes (faux) ; `0 <= 1` est vrai, donc `prix(0)` renvoie $4$ (vrai).
2. **`print` au lieu de `return`** : `prix` renverrait `None`, et `None + None` provoque une `TypeError` dans `journee` (vrai) ; `prix(2.5)` calcule $4 + 3 \times 1{,}5 = 8{,}5$ sans erreur (faux ; figure).
3. **L'import** : sans lui, Python ne connaît pas `randint` et l'appel `duree()` provoque une `NameError` (vrai).

::: resultat
Vraies : le remplacement par `print` fait échouer `journee` ; sans import, `NameError` ; `prix(0)` renvoie $4$.
:::

::: attention Erreur fréquente
Croire qu'une fonction qui « affiche le bon nombre » le renvoie : un `print` ne transmet rien à la fonction qui l'appelle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
