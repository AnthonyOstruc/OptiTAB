# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Notion de liste » (notion 164).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Rebonds d'une balle : h₀ = 200 cm, h_{n+1} = 0,8 h_n ; H = [200] puis 5 ajouts H.append(0.8 * H[-1]) → 6 éléments
(200 ; 160 ; 128 ; 102,4 ; 81,92 ; 65,536) ; dernier élément H[5] ; compréhension [200 * 0.8**n for n in range(6)] ;
distance jusqu'au 6e contact 200 + 2 × 537,856 = 1 275,712 ; len, H[-2], min, moyenne 122,976 ; filtre > 50 sur
h₀ … h₁₀ → 7 éléments ; quotients H[i + 1] / H[i] = 0,8 (5 éléments). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les rebonds d'une balle",
    "intro": "Une épreuve en 8 questions : construire la liste des hauteurs, lire ses éléments, l'écrire en compréhension, calculer une distance, filtrer et étudier les quotients.",
    "duree": 30,
    "parties": [
        "Éléments et indices",
        "Générer une liste",
        "Parcourir une liste",
        "Les listes en mathématiques",
        "Lire un programme qui manipule une liste",
    ],
    "contexte": r"""Une balle est lâchée d'une hauteur de $200$ cm au-dessus d'un sol horizontal. Après chaque rebond, elle remonte à $80\,\%$ de la hauteur précédente (figure : hauteur de la balle au cours du temps).

On note $h_0 = 200$ et $h_n$ la hauteur, en cm, atteinte après le $n$-ième rebond : pour tout entier naturel $n$, $h_{n+1} = 0{,}8\,h_n$. On range ces hauteurs, dans l'ordre, dans une liste `H` qui commence par $h_0$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Construire la liste",
            "partie": "Générer une liste",
            "enonce": r"""On complète le programme suivant pour que `H` contienne $h_0$, $h_1$, …, $h_5$.

```python
H = [200]
for k in range(5):
    ...
```

Quelle instruction faut-il écrire à la place des points de suspension ?""",
            "choix": [r"`H.append(0.8 * H[-1])`", r"`H.append(0.8 * H[0])`", r"`H = H.append(0.8 * H[-1])`", r"`H.append(0.2 * H[-1])`"],
            "bonne": 0,
            "explication": r"""1. **Relation de récurrence** : $h_{n+1} = 0{,}8\,h_n$ ; chaque hauteur se calcule à partir de la **précédente**.
2. **Dernier élément** : la hauteur précédente est le dernier élément ajouté, `H[-1]` ; avec `H[0]`, on repartirait toujours de $200$ (figure).
3. **Ajout** : `H.append(0.8 * H[-1])` ajoute la nouvelle hauteur à la fin de la liste, sans affectation.

::: resultat
Il faut écrire `H.append(0.8 * H[-1])`.
:::

::: attention Erreur fréquente
Écrire `H = H.append(…)` : `append` ne renvoie rien, `H` vaudrait `None` dès le premier tour et le tour suivant provoquerait une erreur.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Dernier élément",
            "partie": "Éléments et indices",
            "enonce": r"Une fois le programme de la question 1 exécuté, le dernier élément de la liste `H` s'écrit `H[6]`.",
            "reponse": False,
            "explication": r"""1. **Longueur** : `H` contient $h_0$, $h_1$, …, $h_5$, soit $1 + 5 = 6$ éléments.
2. **Indices** : ils vont de $0$ à $5$ ; le dernier élément est `H[5]`, ou `H[-1]` (figure).
3. **`H[6]`** : cet indice n'existe pas ; `print(H[6])` provoquerait une erreur `IndexError`.

::: resultat
Faux : le dernier élément est `H[5]`, c'est-à-dire `H[-1]` ; `H[6]` n'existe pas.
:::

::: attention Erreur fréquente
Croire que le dernier indice est égal au nombre d'éléments : avec $6$ éléments, le dernier indice est $6 - 1 = 5$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Suivre la liste tour par tour",
            "partie": "Lire un programme qui manipule une liste",
            "enonce": r"Après le programme de la question 1, que vaut `H[3]` ? Donner la valeur exacte, en cm.",
            "nature": "nombre",
            "reponses": ["102,4"],
            "placeholder": "un nombre",
            "acceptees": ["102,4", "102.4"],
            "refusees": ["128", "81,92", "160"],
            "explication": r"""1. **Départ** : `H = [200]`, donc `H[0]` vaut $h_0 = 200$.
2. **Tableau de suivi** : chaque tour ajoute $0{,}8$ fois le dernier élément : $160$ (indice $1$), puis $128$ (indice $2$), puis $102{,}4$ (indice $3$) (figure).
3. **Indice et rang** : la liste commence par $h_0$, donc `H[3]` est $h_3 = 200 \times 0{,}8^3 = 102{,}4$.

::: resultat
`H[3]` vaut $102{,}4$ cm : c'est la hauteur atteinte après le troisième rebond.
:::

::: attention Erreur fréquente
Prendre pour `H[3]` le troisième élément, $128$ : le premier élément a l'indice $0$ ; `H[3]` est le **quatrième** élément.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Écrire la liste en compréhension",
            "partie": "Générer une liste",
            "enonce": r"Pour tout entier naturel $n$, $h_n = 200 \times 0{,}8^n$. Quelle écriture en compréhension donne la même liste `H` que le programme de la question 1 ?",
            "choix": [
                r"`[200 * 0.8**n for n in range(6)]`",
                r"`[200 * 0.8**n for n in range(5)]`",
                r"`[200 * 0.8 * n for n in range(6)]`",
                r"`[0.8 * 200**n for n in range(6)]`",
            ],
            "bonne": 0,
            "explication": r"""1. **Formule explicite** : $h_n = 200 \times 0{,}8^n$ se calcule directement à partir de $n$ : l'écriture en compréhension convient.
2. **Nombre de termes** : il faut $h_0$ à $h_5$, soit $6$ valeurs de `n` : `range(6)`.
3. **Puissance** : en Python, $0{,}8^n$ s'écrit `0.8**n` ; `0.8 * n` serait un produit.

::: resultat
`[200 * 0.8**n for n in range(6)]` donne la même liste.
:::

::: attention Erreur fréquente
Écrire `range(5)` parce que la boucle de la question 1 fait $5$ tours : cette boucle part de `[200]` et ajoute $5$ termes, alors que la compréhension doit produire les $6$ termes.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Distance parcourue",
            "partie": "Parcourir une liste",
            "enonce": r"""On calcule la distance totale, en cm, parcourue par la balle depuis le lâcher jusqu'à ce qu'elle touche le sol pour la sixième fois.

```python
d = H[0]
for i in range(1, len(H)):
    d = d + 2 * H[i]
print(round(d, 1))
```

Quelle valeur affiche ce programme ?""",
            "nature": "nombre",
            "reponses": ["1275,7"],
            "placeholder": "un nombre",
            "tolerance": 0.05,
            "acceptees": ["1275,7", "1275.7", "1275,712"],
            "refusees": ["737,9", "1475,7", "1075,7"],
            "explication": r"""1. **Trajet** : la balle descend de $h_0 = 200$ cm jusqu'au premier contact ; ensuite, pour chaque rebond $i$ de $1$ à $5$, elle monte de $h_i$ puis redescend de $h_i$, soit $2h_i$, jusqu'au contact suivant (figure).
2. **Accumulateur** : `d` part de `H[0]` ; la boucle par les indices de $1$ à $5$ ajoute `2 * H[i]`.
3. **Calcul** : $200 + 2 \times (160 + 128 + 102{,}4 + 81{,}92 + 65{,}536) = 200 + 2 \times 537{,}856 = 1\,275{,}712$.

::: resultat
Le programme affiche `1275.7` : la balle parcourt environ $1\,275{,}7$ cm.
:::

::: attention Erreur fréquente
Oublier que chaque rebond compte deux fois (montée et descente) : on trouverait $200 + 537{,}856 \approx 737{,}9$ cm. À l'inverse, doubler aussi $h_0$ donne $1\,475{,}7$ cm : la balle est lâchée, elle ne monte pas d'abord à $200$ cm.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Lire la liste",
            "partie": "Éléments et indices",
            "enonce": r"On reprend la liste `H` de la question 1 (six éléments). Associer chaque écriture à sa valeur.",
            "gauche": [r"`len(H)`", r"`H[-2]`", r"`min(H)`", r"`sum(H) / len(H)`"],
            "droite": [r"$6$", r"$81{,}92$", r"$65{,}536$", r"environ $122{,}98$"],
            "explication": r"""1. **`len(H)`** : $h_0$ à $h_5$, soit $6$ éléments.
2. **`H[-2]`** : l'avant-dernier élément, $h_4 = 200 \times 0{,}8^4 = 81{,}92$.
3. **`min(H)`** : les hauteurs diminuent, donc le plus petit élément est le dernier, $h_5 = 65{,}536$.
4. **Moyenne** : la somme vaut $737{,}856$, donc $\dfrac{737{,}856}{6} = 122{,}976 \approx 122{,}98$.

Python affiche par exemple `81.92000000000002` pour `H[-2]` : les calculs sur les nombres décimaux sont approchés.

::: resultat
`len(H)` → $6$ ; `H[-2]` → $81{,}92$ ; `min(H)` → $65{,}536$ ; `sum(H) / len(H)` → environ $122{,}98$.
:::

::: attention Erreur fréquente
Prendre `H[-2]` pour le deuxième élément ($160$) : les indices négatifs comptent à partir de la fin ; `H[-1]` est le dernier élément et `H[-2]` l'avant-dernier.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Filtrer la liste",
            "partie": "Générer une liste",
            "enonce": r"""On prolonge la liste jusqu'à $h_{10}$ en remplaçant `range(5)` par `range(10)` dans le programme de la question 1, puis on exécute :

```python
G = [x for x in H if x > 50]
print(len(G))
```

Qu'affiche ce programme ?""",
            "choix": [r"$7$", r"$6$", r"$8$", r"$11$"],
            "bonne": 0,
            "explication": r"""1. **Liste prolongée** : `H` contient $h_0$ à $h_{10}$, soit $11$ éléments, de $200$ à environ $21{,}5$.
2. **Filtre** : on garde les hauteurs strictement supérieures à $50$ : $200$ ; $160$ ; $128$ ; $102{,}4$ ; $81{,}92$ ; $65{,}536$ ; $52{,}4288$. Ensuite, $h_7 \approx 41{,}9$ est inférieure à $50$, et les suivantes aussi (figure).
3. **Longueur** : `G` contient $7$ éléments.

::: resultat
Le programme affiche `7`.
:::

::: attention Erreur fréquente
Répondre $6$ en ne comptant que les rebonds : la liste `H` contient aussi la hauteur du lâcher, $h_0 = 200$, qui passe le filtre. Six rebonds dépassent $50$ cm, mais `G` contient $7$ éléments.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Étudier les quotients",
            "partie": "Les listes en mathématiques",
            "enonce": r"""Pour étudier la liste `H` de la question 1 (six éléments), on calcule :

```python
n = len(H)
Q = [H[i + 1] / H[i]
     for i in range(n - 1)]
```

Cocher les affirmations justes.""",
            "choix": [
                r"Chaque élément de `Q` vaut $0{,}8$, aux arrondis de calcul près",
                r"`Q` contient autant d'éléments que `H`",
                r"Avec `range(n)` à la place de `range(n - 1)`, le programme s'arrêterait sur une erreur `IndexError`",
                r"Les points de coordonnées $(n\,;h_n)$ sont alignés",
                r"Les hauteurs diminuent et semblent se rapprocher de $0$ : la liste permet de le conjecturer, pas de le démontrer",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Quotients** : `Q[i]` vaut $\dfrac{h_{i+1}}{h_i} = 0{,}8$ pour chaque `i` ; Python affiche par exemple `0.8000000000000002` pour l'un d'eux, car les calculs sur les décimaux sont approchés : juste.
2. **Longueur** : `i` va de $0$ à $n - 2 = 4$, donc `Q` contient $5$ éléments, un de moins que `H` : faux.
3. **Borne** : avec `range(n)`, le dernier tour calcule `H[6]`, qui n'existe pas : erreur `IndexError`, juste.
4. **Nuage** : les écarts $h_{n+1} - h_n$ valent $-40$, $-32$, $-25{,}6$… et ne sont pas constants ; les points ne sont pas alignés (figure). C'est le **quotient** qui est constant : la suite est géométrique.
5. **Conjecture** : les termes calculés diminuent vers $0$ ; une liste finie de valeurs permet de conjecturer, elle ne démontre rien : juste.

::: resultat
Affirmations justes : chaque quotient vaut $0{,}8$ ; `range(n)` provoquerait une erreur `IndexError` ; la liste permet de conjecturer que les hauteurs se rapprochent de $0$.
:::

::: attention Erreur fréquente
Confondre suite arithmétique et suite géométrique : des points alignés correspondent à une différence constante ; ici, c'est le quotient de deux termes consécutifs qui est constant.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
