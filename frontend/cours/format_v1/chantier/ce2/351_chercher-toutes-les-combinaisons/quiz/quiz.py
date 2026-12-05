# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Chercher toutes les combinaisons » (CE2, notion 351).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux à double entrée remplis case par case, colonne ajoutée en vert, case oubliée
en orange ; arbres à trois catégories développés jusqu'aux codes complets ; tableau des comptages).
Vérifications : verif_quiz.py (chaque liste de codes reconstruite, doublons et oublis cherchés, chaque comptage refait
par multiplication ; pièges recalculés : additionner les options, chemin trop court, code écrit dans l'autre ordre,
doublon qui cache un oubli).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Un choix complet",
    "Deux catégories : le tableau",
    "Ajouter une option",
    "Trois catégories : l’arbre",
    "Vérifier sa liste",
]

_CHAPITRE = {
    "notion": 351,
    "titre": "Chercher toutes les combinaisons",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : choix complets et tableau
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un choix dans chaque catégorie",
        "partie": _P[0],
        "enonce": r"Un goûter réunit une boisson, lait L ou jus J, puis un gâteau : cookie C, madeleine M ou brioche B. Le code donne d'abord la boisson. Quel code décrit un goûter complet ?",
        "choix": [r"L‑M", r"L‑J", r"C‑M", r"J"],
        "bonne": 0,
        "explication": r"""1. **Une boisson, puis un gâteau** : un goûter complet contient exactement un choix de chaque catégorie (figure).
2. **L‑M** : lait, puis madeleine : une boisson et un gâteau, dans le bon ordre.
3. **Écarter les autres** : L‑J réunit deux boissons, C‑M deux gâteaux, et J n'a pas de gâteau.

::: resultat
L‑M : un lait et une madeleine.
:::

::: attention Erreur fréquente
Prendre deux choix dans la même catégorie : L‑J a deux boissons et aucun gâteau.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compter les cases du tableau",
        "partie": _P[1],
        "enonce": r"Avec $3$ bonnets et $5$ écharpes, on peut former $15$ tenues différentes, chacune avec un bonnet et une écharpe.",
        "reponse": True,
        "explication": r"""1. **Le tableau** : une ligne par bonnet, une colonne par écharpe (figure).
2. **Une case, un couple** : chaque croisement donne une tenue : $3$ lignes de $5$ cases.
3. **Compter** : $3 \times 5 = 15$ tenues.

::: resultat
Vrai : $3 \times 5 = 15$ tenues différentes.
:::

::: attention Erreur fréquente
Additionner : $3 + 5 = 8$ compte les bonnets et les écharpes, pas les tenues.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Multiplier les options",
        "partie": _P[1],
        "enonce": r"On choisit une option de chaque catégorie. Associer chaque situation au nombre de couples possibles.",
        "gauche": [r"$2$ boissons et $7$ gâteaux",
                   r"$4$ cartables et $4$ trousses",
                   r"$3$ fleurs et $6$ vases",
                   r"$5$ couleurs et $4$ formes"],
        "droite": [r"$14$", r"$16$", r"$18$", r"$20$"],
        "explication": r"""1. **Un tableau par situation** : une ligne par option de la première catégorie, une colonne par option de la seconde (figure).
2. **Multiplier** : $2 \times 7 = 14$ ; $4 \times 4 = 16$ ; $3 \times 6 = 18$ ; $5 \times 4 = 20$.
3. **Contrôler** : chaque nombre de couples est plus grand que le nombre d'options réunies, par exemple $14 > 2 + 7$.

::: resultat
Boissons et gâteaux : $14$ ; cartables et trousses : $16$ ; fleurs et vases : $18$ ; couleurs et formes : $20$.
:::

::: attention Erreur fréquente
Additionner les options : $3 + 6 = 9$ compte les fleurs et les vases, pas les bouquets possibles.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Additionner ne suffit pas",
        "partie": _P[1],
        "enonce": r"Un glacier propose $4$ parfums et $3$ coulis. Une glace contient un parfum et un coulis. Tom dit : « Il y a $4 + 3 = 7$ glaces différentes. »",
        "reponse": False,
        "explication": r"""1. **Fixer un parfum** : il se marie avec les $3$ coulis : $3$ glaces par parfum (figure).
2. **Parcourir les parfums** : $4$ lignes de $3$ cases : $4 \times 3 = 12$ glaces.
3. **Le calcul de Tom** : $4 + 3 = 7$ compte les parfums et les coulis, pas les couples.

::: resultat
Faux : il y a $4 \times 3 = 12$ glaces différentes.
:::

::: attention Erreur fréquente
Additionner les nombres d'options : on obtient le nombre d'options, pas le nombre de couples.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fixer, puis parcourir",
        "partie": _P[1],
        "enonce": r"Un code se compose d'une lettre, P, Q ou R, puis d'un chiffre, 2, 4, 6 ou 8 : Q4, par exemple. Cocher les affirmations justes.",
        "choix": [r"Il y a $3 \times 4 = 12$ codes.",
                  r"Avec la lettre Q, on peut écrire Q2, Q4, Q6 et Q8.",
                  r"Le code R6 est possible.",
                  r"Il y a $3 + 4 = 7$ codes.",
                  r"6R est un nouveau code, différent de R6."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Fixer la lettre Q** : on la marie avec les $4$ chiffres : Q2, Q4, Q6, Q8 (figure).
2. **Parcourir toutes les lettres** : $3$ lignes de $4$ codes : $3 \times 4 = 12$ codes ; R6 en fait partie.
3. **Garder le codage** : on écrit toujours la lettre, puis le chiffre ; 6R n'est pas un code permis.

::: resultat
Justes : il y a $3 \times 4 = 12$ codes ; avec Q : Q2, Q4, Q6 et Q8 ; R6 est possible.
:::

::: attention Erreur fréquente
Compter deux fois les mêmes choix : R6 et 6R réunissent la même lettre et le même chiffre.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : ajouter, l'arbre et vérifier
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une option de plus",
        "partie": _P[2],
        "enonce": r"Avec $3$ jupes et $2$ tee-shirts, on forme $6$ tenues. Avec un tee-shirt de plus, on obtient $3$ tenues nouvelles, donc $9$ tenues en tout.",
        "reponse": True,
        "explication": r"""1. **Le tableau de départ** : $3$ lignes de $2$ cases : $3 \times 2 = 6$ tenues (figure).
2. **La nouvelle colonne** : le tee-shirt ajouté se marie avec chacune des $3$ jupes : $3$ tenues nouvelles.
3. **Compter** : $6 + 3 = 9$, et l'on retrouve $3 \times 3 = 9$.

::: resultat
Vrai : $6 + 3 = 9$ tenues, comme $3 \times 3 = 9$.
:::

::: attention Erreur fréquente
Ajouter une seule tenue : le nouveau tee-shirt va avec chaque jupe, il donne donc $3$ tenues nouvelles.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les chemins de l'arbre",
        "partie": _P[3],
        "enonce": r"Une pizza se compose d'une pâte (fine F ou épaisse E), d'une sauce (tomate T, crème C ou pesto P) et d'un fromage (mozzarella M, chèvre H ou emmental N). Combien de pizzas différentes peut-on composer ?",
        "choix": [r"$18$ pizzas", r"$8$ pizzas", r"$6$ pizzas", r"$9$ pizzas"],
        "bonne": 0,
        "explication": r"""1. **L'arbre** : une branche par pâte, puis une par sauce, puis une par fromage (figure).
2. **Deux catégories** : $2 \times 3 = 6$ chemins pâte‑sauce.
3. **Trois catégories** : chaque chemin se prolonge par $3$ fromages : $6 \times 3 = 18$ pizzas.

::: resultat
On peut composer $2 \times 3 \times 3 = 18$ pizzas.
:::

::: attention Erreur fréquente
S'arrêter trop tôt : $6$ compte les chemins pâte‑sauce, il manque encore le fromage.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une liste organisée",
        "partie": _P[4],
        "enonce": r"On veut écrire tous les codes formés d'une lettre, X ou Y, puis d'un chiffre, 3, 5, 7 ou 9. Remettre dans l'ordre les étapes.",
        "etapes": [r"Fixer la lettre X et écrire X3, X5, X7, X9.",
                   r"Changer de lettre et écrire Y3, Y5, Y7, Y9.",
                   r"Compter : $2 \times 4 = 8$ codes.",
                   r"Vérifier : aucun code écrit deux fois, aucun code oublié."],
        "explication": r"""1. **Fixer, puis parcourir** : X avec tous les chiffres, puis Y avec tous les chiffres (figure).
2. **Compter** : $2$ lettres et $4$ chiffres : $2 \times 4 = 8$ codes.
3. **Vérifier** : $8$ codes tous différents, chacun avec une lettre puis un chiffre.

::: resultat
Fixer X, changer pour Y, compter ($2 \times 4 = 8$), puis vérifier la liste.
:::

::: attention Erreur fréquente
Écrire les codes au hasard : on risque d'oublier un code ou d'en écrire un deux fois.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un doublon cache un oubli",
        "partie": _P[4],
        "enonce": r"Un drapeau a un fond jaune J ou vert V, et un symbole : soleil S, cœur C ou flèche F. Inès écrit : J‑S, J‑C, J‑F, V‑S, V‑C, V‑S. Elle dit : « J'ai $6$ codes, donc ma liste est complète. »",
        "reponse": False,
        "explication": r"""1. **Le bon nombre** : $2 \times 3 = 6$ drapeaux différents (figure).
2. **Chercher les doublons** : V‑S est écrit deux fois.
3. **Chercher l'oubli** : V‑F manque ; la liste a $6$ lignes, mais seulement $5$ drapeaux différents.

::: resultat
Faux : V‑S est écrit deux fois et V‑F est oublié.
:::

::: attention Erreur fréquente
Vérifier seulement le nombre de lignes : un doublon peut cacher un oubli.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un code à trois choix",
        "partie": _P[3],
        "enonce": r"Un code de cadenas se compose d'une lettre (A, B ou C), puis d'un chiffre (1, 2, 3 ou 4), puis d'une couleur (rouge R ou vert V). Combien de codes différents peut-on former ?",
        "nature": "nombre",
        "reponses": ["24"],
        "acceptees": ["24"],
        "refusees": ["9", "12"],
        "placeholder": "nombre",
        "unite": "codes",
        "explication": r"""1. **L'arbre** : avec la lettre A, $4$ chiffres puis $2$ couleurs : $4 \times 2 = 8$ codes (figure).
2. **Toutes les lettres** : $3 \times 4 = 12$ chemins lettre‑chiffre.
3. **Le code complet** : chaque chemin se prolonge par $2$ couleurs : $12 \times 2 = 24$ codes.

::: resultat
On peut former $3 \times 4 \times 2 = 24$ codes.
:::

::: attention Erreur fréquente
Additionner les options ($3 + 4 + 2 = 9$) ou oublier la couleur ($12$ chemins seulement).
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Choix complets et tableau",
        "intro": "Former un choix complet, organiser les couples dans un tableau et les compter en multipliant.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Ajouter, l'arbre et vérifier",
        "intro": "Ajouter une option, compter les chemins d'un arbre et vérifier une liste sans oubli ni doublon.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
