# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Utiliser les notions de multiple, diviseur et de nombre premier »
(notion 166).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Carreler une salle de 390 cm sur 270 cm avec des dalles carrées sans coupe : côté qui convient (15 cm), division
euclidienne de 390 par 270, décomposition de 270, plus grand côté (30 cm), nombre de dalles (13 × 9 = 117), damier
(parité), programme d'Euclide, erreur « 285 = 30 × 9,5 ». Vérifications : verif_quiz.py.
"""

_I = "Multiples et diviseurs"
_II = "Nombres pairs et impairs"
_III = "Pour aller plus loin : nombres premiers"
_IV = "Applications"
_V = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : carreler une salle",
    "intro": "Une épreuve en 8 questions : diviseurs communs, division euclidienne, facteurs premiers, plus grand diviseur commun, damier, programme Python.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Une salle rectangulaire mesure $390$ cm sur $270$ cm. On veut la carreler avec des dalles **carrées** identiques, sans en couper aucune : le côté $c$ des dalles, en centimètres, est un entier qui doit diviser $390$ et $270$. La figure représente la salle.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un côté qui convient",
            "partie": _I,
            "enonce": r"Parmi ces côtés de dalle, lequel convient ?",
            "choix": [r"$18$ cm", r"$15$ cm", r"$45$ cm", r"$26$ cm"],
            "bonne": 1,
            "explication": r"""1. **Condition** : $c$ doit diviser $390$ **et** $270$.
2. **Tests** : $390 = 15 \times 26$ et $270 = 15 \times 18$ : $15$ convient (figure). En revanche $390 = 18 \times 21 + 12$ et $390 = 45 \times 8 + 30$, et $270 = 26 \times 10 + 10$.
3. **Conclusion** : seules les dalles de $15$ cm tombent juste dans les deux sens.

::: resultat
$15$ cm : $26$ dalles sur la longueur et $18$ sur la largeur.
:::

::: attention Erreur fréquente
Vérifier une seule dimension : $18$ cm convient pour la largeur ($270 = 18 \times 15$), mais pas pour la longueur.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Diviser 390 par 270",
            "partie": _I,
            "enonce": r"Dans la division euclidienne de $390$ par $270$, le quotient vaut $1$ et le reste $120$.",
            "reponse": True,
            "explication": r"""1. **Calcul** : $270 \times 1 = 270$ et $390 - 270 = 120$, donc $390 = 270 \times 1 + 120$.
2. **Condition** : $0 \le 120 \lt 270$ : c'est bien la division euclidienne (figure).
3. **Conséquence** : le reste n'est pas nul : $390$ n'est pas un multiple de $270$.

::: resultat
Vrai : $390 = 270 \times 1 + 120$.
:::

::: attention Erreur fréquente
Oublier de vérifier $0 \le r \lt b$ : ici $120 \lt 270$, la condition est remplie.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Décomposer 270",
            "partie": _III,
            "enonce": r"Quelle est la décomposition de $270$ en produit de facteurs premiers ?",
            "choix": [r"$2 \times 3^{3} \times 5$", r"$2 \times 27 \times 5$", r"$2 \times 3^{2} \times 15$", r"$3^{3} \times 10$"],
            "bonne": 0,
            "explication": r"""1. **Divisions successives** : $270 = 2 \times 135$, $135 = 3 \times 45$, $45 = 3 \times 15$, $15 = 3 \times 5$ (figure).
2. **Écriture** : $270 = 2 \times 3^{3} \times 5$.
3. **Les autres écritures** : elles sont justes, mais $27$, $15$ et $10$ ne sont pas premiers.

::: resultat
$270 = 2 \times 3^{3} \times 5$.
:::

::: attention Erreur fréquente
S'arrêter à un produit juste qui contient des nombres non premiers ($2 \times 27 \times 5$) : chaque facteur doit être premier.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le plus grand côté",
            "partie": _IV,
            "enonce": r"Quel est, en centimètres, le plus grand côté possible des dalles ?",
            "nature": "nombre",
            "reponses": ["30"],
            "acceptees": ["30"],
            "refusees": ["15", "10", "60", "3510", "120"],
            "tolerance": 0,
            "unite": "cm",
            "placeholder": "côté en cm",
            "explication": r"""1. **Modéliser** : $c$ divise $390$ et $270$, et on le veut le plus grand possible : c'est le plus grand diviseur commun.
2. **Décompositions** : $390 = 2 \times 3 \times 5 \times 13$ et $270 = 2 \times 3^{3} \times 5$ ; facteurs communs : $2 \times 3 \times 5 = 30$ (figure).
3. **Contrôle** : $390 = 30 \times 13$ et $270 = 30 \times 9$.

::: resultat
$c = 30$ cm.
:::

::: attention Erreur fréquente
Prendre le reste $120$ (il ne divise pas $270$) ou le plus petit multiple commun : le côté d'une dalle est un **diviseur** commun, forcément inférieur ou égal à $270$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le nombre de dalles",
            "partie": _IV,
            "enonce": r"Combien de dalles de $30$ cm de côté faut-il pour carreler la salle ?",
            "choix": [r"$117$", r"$22$", r"$108$", r"$130$"],
            "bonne": 0,
            "explication": r"""1. **Longueur** : $390 = 30 \times 13$ : $13$ dalles par rangée.
2. **Largeur** : $270 = 30 \times 9$ : $9$ rangées (figure).
3. **Total** : $13 \times 9 = 117$ dalles ; contrôle par les aires : $390 \times 270 = 105\,300$ et $105\,300 \div 900 = 117$.

::: resultat
Il faut $117$ dalles.
:::

::: attention Erreur fréquente
Additionner $13 + 9 = 22$ : dans un rectangle, on multiplie le nombre de dalles d'une rangée par le nombre de rangées.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un carrelage en damier",
            "partie": _II,
            "enonce": r"Le carreleur pose ces $117$ dalles en damier : les couleurs noire et blanche alternent dans chaque rangée et dans chaque colonne. Cocher les affirmations justes.",
            "choix": [
                r"$117$ est impair, car c'est le produit de deux nombres impairs",
                r"Il y a autant de dalles noires que de blanches",
                r"Dans chaque rangée de $13$ dalles, la première et la dernière ont la même couleur",
                r"Avec des dalles de $15$ cm ($26$ par rangée, $18$ rangées), il y aurait autant de noires que de blanches",
                r"$13 + 9$ est impair",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Produit** : $13 = 2 \times 6 + 1$ et $9 = 2 \times 4 + 1$ ; impair $\times$ impair $=$ impair : $117$ est impair et ne se partage pas en deux moitiés égales ; il y a $59$ dalles d'une couleur et $58$ de l'autre (figure).
2. **Une rangée** : les couleurs alternent ; les dalles n° $1$, $3$, $5$, …, $13$ ont la même couleur, car $13$ est impair.
3. **Dalles de 15 cm** : chaque rangée compte $26$ dalles, nombre pair : $13$ noires et $13$ blanches par rangée, donc autant de noires que de blanches au total.
4. **Somme** : $13 + 9 = 22$ : impair $+$ impair $=$ pair.

::: resultat
Justes : $117$ est impair ; première et dernière dalles d'une rangée de même couleur ; égalité avec des dalles de $15$ cm.
:::

::: attention Erreur fréquente
Croire qu'un damier compte toujours autant de cases de chaque couleur : c'est vrai seulement quand le nombre total de cases est pair.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le programme d'Euclide",
            "partie": _IV,
            "enonce": r"""On exécute ce programme.

```python
a = 390
b = 270
while b != 0:
    a, b = b, a % b
print(a)
```

Qu'affiche-t-il, et que représente ce nombre ?""",
            "choix": [
                r"$30$ : le plus grand diviseur commun de $390$ et $270$",
                r"$0$ : le dernier reste calculé",
                r"$3\,510$ : le plus petit multiple commun de $390$ et $270$",
                r"$120$ : le reste de la division de $390$ par $270$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le principe** : à chaque tour, on remplace $(a\,;b)$ par $(b\,;r)$, où $r$ est le reste de la division de $a$ par $b$ (`a % b`) : c'est l'algorithme d'Euclide.
2. **Les tours** : $(390\,;270) \to (270\,;120) \to (120\,;30) \to (30\,;0)$ (figure).
3. **Arrêt** : quand `b` vaut $0$, `a` contient le dernier reste non nul : $30$.

::: resultat
Le programme affiche $30$, le plus grand diviseur commun de $390$ et $270$.
:::

::: attention Erreur fréquente
Croire que le programme affiche le dernier reste calculé, $0$ : la boucle s'arrête quand `b` est nul, et c'est `a`, le reste précédent, qui est affiché.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une seconde salle",
            "partie": _V,
            "enonce": r"Pour une seconde salle de $420$ cm sur $285$ cm, un élève affirme : « des dalles de $30$ cm conviennent, car $420 = 30 \times 14$ et $285 = 30 \times 9{,}5$ ». Qu'en penser ?",
            "choix": [
                r"Il a tort : $9{,}5$ n'est pas entier, donc $30$ ne divise pas $285$",
                r"Il a raison, car $30$ divise $420$",
                r"Il a raison : l'égalité $285 = 30 \times 9{,}5$ est exacte",
                r"Il a tort, car $285$ n'est pas un nombre premier",
            ],
            "bonne": 0,
            "explication": r"""1. **Définition** : $30$ divise $285$ s'il existe un **entier** $k$ tel que $285 = 30 \times k$.
2. **Test** : $285 = 30 \times 9 + 15$ : le reste n'est pas nul, $30$ ne divise pas $285$ ; la dernière rangée devrait être coupée (figure).
3. **Le bon choix** : $420 = 2^{2} \times 3 \times 5 \times 7$ et $285 = 3 \times 5 \times 19$ : le plus grand côté possible est $3 \times 5 = 15$ cm ($28$ dalles sur $19$ rangées).

::: resultat
L'élève a tort : $30$ ne divise pas $285$ ; pour cette salle, des dalles de $15$ cm conviennent.
:::

::: attention Erreur fréquente
Accepter une écriture $a = b \times k$ avec $k$ décimal : pour parler de multiple et de diviseur, le facteur $k$ doit être un **entier**.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
