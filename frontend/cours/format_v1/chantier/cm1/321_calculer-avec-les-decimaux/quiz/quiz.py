# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer avec les décimaux » (CM1, notion 321).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de rangs, additions et soustractions posées avec retenues et échanges,
glisse-nombres pour multiplier et diviser par 10, multiplication posée, chaîne de compléments, tableaux de contrôle).
Vérifications : verif_quiz.py (calculs mentaux recalculés, opérations posées recalculées rang par rang, glissements
de rangs contrôlés, produit recalculé, étapes enchaînées, monnaie recalculée, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Calculer de tête avec les rangs",
    "Poser une addition ou une soustraction",
    "Multiplier ou diviser par 10",
    "Multiplier par un petit entier",
    "Compléter et choisir l'opération",
]

_CHAPITRE = {
    "notion": 321,
    "titre": "Calculer avec les décimaux",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : calculer de tête et poser
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ajouter au bon rang",
        "partie": _P[0],
        "enonce": r"Combien vaut $7{,}14 + 0{,}5$ ?",
        "choix": [r"$7{,}64$", r"$7{,}19$", r"$12{,}14$", r"$57{,}14$"],
        "bonne": 0,
        "explication": r"""1. **Lire le rang** : $0{,}5$, ce sont $5$ dixièmes (figure).
2. **Ajouter au bon rang** : $7{,}14$ a $1$ dixième ; $1 + 5 = 6$ dixièmes.
3. **Recopier les autres rangs** : les $7$ unités et les $4$ centièmes ne changent pas.

::: resultat
$7{,}14 + 0{,}5 = 7{,}64$.
:::

::: attention Erreur fréquente
Ajouter le $5$ aux centièmes ($7{,}19$) ou aux unités ($12{,}14$) : $0{,}5$ vaut $5$ dixièmes.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dix dixièmes font une unité",
        "partie": _P[1],
        "enonce": r"$3{,}4 + 4{,}6 = 8$.",
        "reponse": True,
        "explication": r"""1. **Poser virgule sous virgule** : les unités sous les unités, les dixièmes sous les dixièmes (figure).
2. **Les dixièmes** : $4 + 6 = 10$ dixièmes, c'est $1$ unité : on écrit $0$ et on retient $1$.
3. **Les unités** : $3 + 4 + 1 = 8$ ; le résultat $8{,}0$ s'écrit $8$.

::: resultat
Vrai : $3{,}4 + 4{,}6 = 8$.
:::

::: attention Erreur fréquente
Écrire $7{,}10$ : les $10$ dixièmes ne restent pas au rang des dixièmes, ils forment $1$ unité.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer de tête",
        "partie": _P[0],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$8{,}54 - 0{,}3$", r"$8{,}54 - 0{,}03$", r"$8{,}54 + 0{,}7$", r"$8{,}54 + 0{,}06$"],
        "droite": [r"$8{,}24$", r"$8{,}51$", r"$9{,}24$", r"$8{,}6$"],
        "explication": r"""1. **Repérer le rang** : $0{,}3$ et $0{,}7$ sont des dixièmes ; $0{,}03$ et $0{,}06$ sont des centièmes (figure).
2. **Retirer au bon rang** : $8{,}54 - 0{,}3 = 8{,}24$ (dixièmes : $5 - 3 = 2$) et $8{,}54 - 0{,}03 = 8{,}51$ (centièmes : $4 - 3 = 1$).
3. **Ajouter avec un échange** : $5 + 7 = 12$ dixièmes donnent $9{,}24$ ; $4 + 6 = 10$ centièmes donnent $8{,}60 = 8{,}6$.

::: resultat
$8{,}54 - 0{,}3 = 8{,}24$ ; $8{,}54 - 0{,}03 = 8{,}51$ ; $8{,}54 + 0{,}7 = 9{,}24$ ; $8{,}54 + 0{,}06 = 8{,}6$.
:::

::: attention Erreur fréquente
Écrire $8{,}124$ pour $8{,}54 + 0{,}7$ : $12$ dixièmes, c'est $1$ unité et $2$ dixièmes.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Soustraire d'un entier",
        "partie": _P[1],
        "enonce": r"$7 - 2{,}38 = 5{,}38$.",
        "reponse": False,
        "explication": r"""1. **Écrire $7$ avec des centièmes** : $7 = 7{,}00$, virgule sous virgule (figure).
2. **Faire les échanges** : $7{,}00$ devient $6$ unités, $9$ dixièmes et $10$ centièmes ; puis $10 - 8 = 2$, $9 - 3 = 6$ et $6 - 2 = 4$.
3. **Contrôler par une addition** : $4{,}62 + 2{,}38 = 7$, donc $7 - 2{,}38 = 4{,}62$.

::: resultat
Faux : $7 - 2{,}38 = 4{,}62$.
:::

::: attention Erreur fréquente
Calculer seulement $7 - 2 = 5$ et recopier les $38$ centièmes : il faut aussi retirer $3$ dixièmes et $8$ centièmes.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler des calculs",
        "partie": _P[1],
        "enonce": r"Cocher les calculs justes.",
        "choix": [r"$4{,}3 + 1{,}85 = 6{,}15$",
                  r"$9{,}2 - 4{,}75 = 5{,}55$",
                  r"$19 + 2{,}9 = 21{,}9$",
                  r"$6{,}08 + 0{,}4 = 6{,}12$",
                  r"$10 - 2{,}3 = 7{,}7$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Poser virgule sous virgule** : $4{,}30 + 1{,}85 = 6{,}15$ et $19{,}0 + 2{,}9 = 21{,}9$ (figure).
2. **Contrôler les soustractions par une addition** : $7{,}7 + 2{,}3 = 10$ ; mais $5{,}55 + 4{,}75 = 10{,}3$, et non $9{,}2$ : le bon résultat est $4{,}45$.
3. **Repérer l'erreur d'alignement** : $6{,}08 + 0{,}40 = 6{,}48$ ; le $4$ de $0{,}4$ est un dixième, pas un centième.

::: resultat
Justes : $4{,}3 + 1{,}85 = 6{,}15$ ; $19 + 2{,}9 = 21{,}9$ ; $10 - 2{,}3 = 7{,}7$.
:::

::: attention Erreur fréquente
Aligner les derniers chiffres : $6{,}08 + 0{,}4$ ne fait pas $6{,}12$, car $0{,}4$ vaut $40$ centièmes.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : par 10, par un entier, problèmes
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier par 10",
        "partie": _P[2],
        "enonce": r"$7{,}3 \times 10 = 7{,}30$.",
        "reponse": False,
        "explication": r"""1. **Chaque chiffre change de rang** : multiplié par $10$, chaque chiffre devient dix fois plus grand (figure).
2. **Les rangs** : $7$ unités deviennent $7$ dizaines ; $3$ dixièmes deviennent $3$ unités : $7{,}3 \times 10 = 73$.
3. **Le zéro final** : $7{,}30 = 7{,}3$ ; ajouter un zéro à la fin ne change pas la valeur.

::: resultat
Faux : $7{,}3 \times 10 = 73$.
:::

::: attention Erreur fréquente
Multiplier par $10$ en ajoutant un zéro à la fin : cela marche pour un entier, pas pour un nombre à virgule.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Diviser par 10",
        "partie": _P[2],
        "enonce": r"Combien vaut $58{,}3 \div 10$ ?",
        "choix": [r"$5{,}83$", r"$583$", r"$58{,}03$", r"$58{,}30$"],
        "bonne": 0,
        "explication": r"""1. **Diviser par $10$** : chaque chiffre devient dix fois plus petit, il recule d'un rang (figure).
2. **Les rangs** : $5$ dizaines deviennent $5$ unités, $8$ unités deviennent $8$ dixièmes, $3$ dixièmes deviennent $3$ centièmes.
3. **Contrôler** : $5{,}83 < 58{,}3$, et $5{,}83 \times 10 = 58{,}3$.

::: resultat
$58{,}3 \div 10 = 5{,}83$.
:::

::: attention Erreur fréquente
Ajouter un zéro au hasard ($58{,}03$ ou $58{,}30$) : ces nombres ne sont pas dix fois plus petits que $58{,}3$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Multiplier en centièmes",
        "partie": _P[3],
        "enonce": r"On calcule $4{,}35 \times 6$. Ranger les étapes dans l'ordre.",
        "etapes": [r"On écrit $4{,}35$ en centièmes : $435$ centièmes.",
                   r"On multiplie comme des entiers : $435 \times 6 = 2\,610.$",
                   r"On revient aux unités : $2\,610$ centièmes, c'est $26{,}10.$",
                   r"Un zéro final peut disparaître : $26{,}10 = 26{,}1.$",
                   r"On contrôle avec $4 \times 6 = 24$ : le résultat $26{,}1$ est proche."],
        "explication": r"""1. **Compter en centièmes** : $4{,}35$, c'est $435$ centièmes ; on multiplie comme des entiers (figure).
2. **Revenir aux unités** : $2\,610$ centièmes, c'est $26{,}10$, et le zéro final peut disparaître : $26{,}10 = 26{,}1$.
3. **Contrôler** : $4 \times 6 = 24$ est proche de $26{,}1$ ; chaque étape utilise le résultat de la précédente.

::: resultat
Centièmes ; produit $435 \times 6 = 2\,610$ ; retour aux unités ; zéro final ; contrôle : $4{,}35 \times 6 = 26{,}1$.
:::

::: attention Erreur fréquente
Donner $2\,610$ comme résultat : ce sont des centièmes, donc $26{,}1$.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Rendre la monnaie",
        "partie": _P[4],
        "enonce": r"Pour payer un achat de $5{,}85$ euros avec un billet de $10$ euros, on rend $4{,}15$ euros.",
        "reponse": True,
        "explication": r"""1. **Avancer jusqu'à l'unité** : de $5{,}85$ à $6$, il manque $0{,}15$ (figure).
2. **Avancer jusqu'à $10$** : de $6$ à $10$, il manque $4$ ; la monnaie vaut $0{,}15 + 4 = 4{,}15$ euros.
3. **Contrôler** : $5{,}85 + 4{,}15 = 10$.

::: resultat
Vrai : on rend $4{,}15$ euros.
:::

::: attention Erreur fréquente
Rendre $5{,}15$ euros : les $0{,}15$ complètent déjà jusqu'à $6$, il ne reste que $4$ euros jusqu'à $10$.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un problème en trois étapes",
        "partie": _P[4],
        "enonce": r"Nina achète $3$ carnets à $1{,}65$ euro chacun et un stylo à $3{,}1$ euros. Elle paie avec un billet de $20$ euros. Combien d'euros lui rend-on ?",
        "nature": "nombre",
        "reponses": ["11.95"],
        "acceptees": ["11,95", "11.95"],
        "refusees": ["8,05", "15,05", "15,25"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Les carnets** : on répète la même quantité : $1{,}65 \times 3 = 4{,}95$ euros, car $165 \times 3 = 495$ centimes (figure).
2. **Le total** : $4{,}95 + 3{,}1 = 8{,}05$ euros, virgule sous virgule ($3{,}1 = 3{,}10$).
3. **La monnaie** : $20 - 8{,}05 = 11{,}95$ euros ; contrôle : $8{,}05 + 11{,}95 = 20$.

::: resultat
On rend $11{,}95$ euros à Nina.
:::

::: attention Erreur fréquente
Donner le total, $8{,}05$ euros, au lieu de la monnaie : on cherche ce qui reste du billet de $20$ euros.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Calculer de tête et poser",
        "intro": "Agir sur le bon rang, faire un échange, poser une addition ou une soustraction virgule sous virgule, contrôler un calcul.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Par 10, par un entier, problèmes",
        "intro": "Multiplier ou diviser par 10, multiplier par un petit entier, rendre la monnaie, résoudre un problème en plusieurs étapes.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
