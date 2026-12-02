# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Structures conditionnelles et logique » (notion 101) : un parking.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Gratuit pour les abonnés et jusqu'à 30 min ; sinon 2 € par heure commencée, plafond 15 €.
Vérifications : verif_quiz.py (la fonction du contexte est exécutée).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le tarif d'un parking",
    "intro": "Une épreuve type bac en 8 questions : lire une fonction à conditions, calculer des cas, suivre le chemin d'exécution et tester les frontières.",
    "duree": 25,
    "parties": [
        "Booléens et comparaisons",
        "Opérateurs logiques",
        "La structure if … else",
        "Fonctions et conditions",
        "Tester un programme",
    ],
    "contexte": r"""Un parking est gratuit pour les abonnés, et pour tous pendant les $30$ premières minutes. Sinon, il coûte $2$ € par heure **commencée**, sans dépasser $15$ €. La fonction suivante calcule le prix, pour une durée `minutes` (nombre entier) :

```python
def prix(minutes, abonne):
    if abonne:
        return 0
    if minutes <= 30:
        return 0
    heures = (minutes + 59) // 60
    p = 2 * heures
    if p > 15:
        p = 15
    return p
```""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un premier cas",
            "partie": "Fonctions et conditions",
            "enonce": r"Que renvoie `prix(45, False)` ?",
            "choix": [r"`2`", r"`0`", r"`1.5`", r"`4`"],
            "bonne": 0,
            "explication": r"""`abonne` est faux, `45 <= 30` est faux : on calcule `heures = 104 // 60 = 1`, puis `p = 2`, qui ne dépasse pas $15$.

::: resultat
`prix(45, False)` renvoie `2` : une heure commencée.
:::

::: attention Erreur fréquente
Compter $0{,}75$ heure : on paie chaque heure **commencée** en entier.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une frontière",
            "partie": "Booléens et comparaisons",
            "enonce": r"`prix(30, False)` renvoie `0`.",
            "reponse": True,
            "explication": r"""`30 <= 30` est vrai : « inférieur **ou égal** ». La fonction renvoie `0`.

::: resultat
Vrai : les $30$ premières minutes sont gratuites, $30$ comprises.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Heure commencée",
            "partie": "Fonctions et conditions",
            "enonce": r"Que renvoie `prix(61, False)` ?",
            "nature": "nombre",
            "reponses": ["4"],
            "placeholder": "un nombre",
            "acceptees": ["4", "2*2"],
            "refusees": ["2", "6", "0", "15"],
            "explication": r"""`heures = (61 + 59) // 60 = 120 // 60 = 2` : la deuxième heure est commencée. Donc `p = 4`.

::: resultat
`prix(61, False)` renvoie $4$.
:::

::: attention Erreur fréquente
Calculer `61 // 60 = 1` : ce quotient compte les heures **complètes**, pas les heures commencées.
:::""",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Plusieurs appels",
            "partie": "Tester un programme",
            "enonce": r"Associer chaque appel à ce qu'il renvoie.",
            "gauche": [r"`prix(120, False)`", r"`prix(121, False)`", r"`prix(600, False)`", r"`prix(600, True)`"],
            "droite": [r"`4`", r"`6`", r"`15`", r"`0`"],
            "explication": r"""- $120$ min : `179 // 60 = 2` heures, $4$ € ;
- $121$ min : `180 // 60 = 3` heures, $6$ € ;
- $600$ min : $10$ heures, $20$ €, ramenés au plafond de $15$ € ;
- abonné : le premier `return 0` termine la fonction.

::: resultat
`4` ; `6` ; `15` ; `0`.
:::

::: attention Erreur fréquente
Oublier le plafond (répondre $20$) ou le cas de l'abonné, testé en premier.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire une instruction",
            "partie": "Fonctions et conditions",
            "enonce": r"Pour une durée `minutes` (entier positif), la valeur `(minutes + 59) // 60` est :",
            "choix": [
                r"le nombre d'heures commencées",
                r"le nombre d'heures complètes",
                r"le nombre de minutes de la dernière heure",
                r"la durée en heures, arrondie à l'entier le plus proche",
            ],
            "bonne": 0,
            "explication": r"""Ajouter $59$ avant le quotient entier par $60$ arrondit à l'heure **supérieure** dès qu'une heure est entamée : $60$ min donne $1$, $61$ min donne $2$, $90$ min donne $2$.

::: resultat
C'est le nombre d'heures commencées.
:::

::: attention Erreur fréquente
Confondre avec un arrondi au plus proche : $61$ min donnerait alors $1$ heure.
:::""",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Chemin d'exécution",
            "partie": "La structure if … else",
            "enonce": r"Remettre dans l'ordre l'exécution de l'appel `prix(500, False)`.",
            "etapes": [
                r"`abonne` vaut `False` : on ne renvoie pas $0$.",
                r"`500 <= 30` est faux : on continue.",
                r"`heures = 559 // 60 = 9`, puis `p = 18`.",
                r"`18 > 15` est vrai : `p` devient $15$, et la fonction renvoie $15$.",
            ],
            "explication": r"""On suit les instructions de haut en bas ; chaque `if` sans `else` est soit exécuté, soit sauté.

::: resultat
`prix(500, False)` renvoie $15$ : le plafond s'applique.
:::

::: attention Erreur fréquente
S'arrêter à `p = 18` : le dernier `if` modifie encore `p` avant le `return`.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Logique et cas limites",
            "partie": "Opérateurs logiques",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Les deux premiers tests peuvent être remplacés par `if abonne or minutes <= 30: return 0`.",
                r"Remplacer `minutes <= 30` par `minutes < 30` change le prix pour $30$ minutes.",
                r"Le prix maximal renvoyé est $20$ €.",
                r"`prix(90, False)` et `prix(91, False)` sont différents.",
                r"$30$, $31$, $120$ et $121$ sont de bonnes valeurs à tester.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""- Vrai : dans les deux cas on renvoie $0$ ; `or` réunit les deux conditions.
- Vrai : avec `<`, $30$ minutes ne serait plus gratuit ($1$ heure commencée, $2$ €).
- Faux : le dernier `if` plafonne le prix à $15$ €.
- Faux : $149 // 60 = 2$ et $150 // 60 = 2$ : $4$ € dans les deux cas. Le prix change entre $120$ et $121$.
- Vrai : ce sont les frontières où le prix change.

::: resultat
Vraies : la condition avec `or`, l'effet de `<` à $30$ minutes, et les valeurs frontières.
:::

::: attention Erreur fréquente
Tester des valeurs « au hasard » ($90$, $91$) au lieu des frontières, où se cachent les erreurs.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Atteindre le plafond",
            "partie": "Tester un programme",
            "enonce": r"À partir de combien de minutes (nombre entier) un non-abonné paie-t-il le plafond de $15$ € ?",
            "nature": "nombre",
            "reponses": ["421"],
            "placeholder": "un nombre",
            "acceptees": ["421"],
            "refusees": ["420", "450", "480", "360"],
            "explication": r"""Le plafond s'applique dès que $2 \times \text{heures} > 15$, c'est-à-dire dès $8$ heures commencées ($16$ €). Le quotient entier `(minutes + 59) // 60` vaut au moins $8$ exactement quand :

$$\text{minutes} + 59 \geqslant 8 \times 60 = 480 \iff \text{minutes} \geqslant 421$$

Vérification : `prix(420, False)` renvoie $14$ ($7$ heures) et `prix(421, False)` renvoie $15$.

::: resultat
Dès $421$ minutes ($7$ h $01$).
:::

::: attention Erreur fréquente
Répondre $420$ : à $420$ minutes, seules $7$ heures sont commencées, le prix est $14$ €.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
