# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Chercher des inconnues et des régularités » (6e, notion 151).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (schémas en barres, balances de Roberval, hexagones d'allumettes, L de jetons,
guirlande, tableaux de motifs et d'essais).
Vérifications : verif_quiz.py (inconnues retrouvées par recherche exhaustive, barres et balances relues sur les
figures, règles des motifs recomptées sur les dessins, périodes et restes, ordres testés dans tous les rangements,
appariements uniques, choix justes et faux recalculés).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_151", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 151,
    "titre": "Chercher des inconnues et des régularités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : inconnues, barres, balance
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Enlever, puis partager",
        "partie": _P[0],
        "enonce": r"Un fleuriste prépare $5$ bouquets identiques et garde $7$ roses à part : il utilise $52$ roses en tout (figure). Combien de roses y a-t-il dans un bouquet ?",
        "figure": "a1_enonce",
        "choix": [r"$9$", r"$10{,}4$", r"$11{,}8$", r"$45$"],
        "bonne": 0,
        "explication": r"""1. **Enlever ce qui est connu** : les $7$ roses à part ne sont dans aucun bouquet : $52 - 7 = 45$ roses dans les bouquets (figure).
2. **Partager** : $5$ bouquets identiques : $45 \div 5 = 9$.
3. **Vérifier** : $5 \times 9 + 7 = 45 + 7 = 52$.

::: resultat
Un bouquet contient $9$ roses.
:::

::: attention Erreur fréquente
Partager $52$ tout de suite ($52 \div 5 = 10{,}4$, impossible pour des roses) : il faut d'abord enlever les $7$ roses à part.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "« Fois plus » ou « de plus » ?",
        "partie": _P[1],
        "enonce": r"On veut représenter « Adam a $5$ fois plus de timbres que Jules ». Le schéma proposé montre la barre de Jules et, pour Adam, la même barre suivie d'une petite barre de $5$ (figure). Ce schéma convient.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **« Fois plus »** : Adam a $5$ fois la quantité de Jules : il faut $5$ barres identiques à celle de Jules (figure).
2. **Ce que montre le schéma** : la barre de Jules suivie d'une petite barre de $5$ : c'est « $5$ de plus », pas « $5$ fois plus ».
3. **Conclure** : le schéma ne convient pas ; pour Adam, on dessine $5$ barres de même longueur que celle de Jules.

::: resultat
Faux : ce schéma représente « $5$ de plus » ; « $5$ fois plus » demande $5$ barres égales à celle de Jules.
:::

::: attention Erreur fréquente
Confondre « $5$ de plus » (une petite barre ajoutée) et « $5$ fois plus » (cinq barres identiques).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter toutes les parts",
        "partie": _P[1],
        "enonce": r"Chloé a $5$ fois plus de cartes postales que Sami. Ensemble, ils en ont $42$ (figure). Combien de cartes postales Sami a-t-il ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["8,4", "35", "37"],
        "placeholder": "cartes",
        "explication": r"""1. **Compter toutes les parts** : une part pour Sami, $5$ parts pour Chloé : $6$ parts égales (figure).
2. **Partager** : $42 \div 6 = 7$ : une part vaut $7$ cartes.
3. **Vérifier** : Chloé : $5 \times 7 = 35$ ; $35 + 7 = 42$, et $35$ est bien $5$ fois $7$.

::: resultat
Sami a $7$ cartes postales (et Chloé $35$).
:::

::: attention Erreur fréquente
Oublier la part de Sami et partager en $5$ : $42 \div 5 = 8{,}4$, qui n'est même pas un nombre entier de cartes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Somme et écart",
        "partie": _P[1],
        "enonce": r"Pour chaque couple de deux nombres, on connaît la somme et l'écart (figure). Associer chaque couple à son plus petit nombre.",
        "figure": "a4_enonce",
        "gauche": [r"Somme $44$, écart $10$", r"Somme $44$, écart $6$", r"Somme $38$, écart $12$", r"Somme $52$, écart $10$"],
        "droite": [r"$17$", r"$19$", r"$13$", r"$21$"],
        "explication": r"""1. **Enlever l'écart** : il reste deux barres égales : $44 - 10 = 34$ ; $44 - 6 = 38$ ; $38 - 12 = 26$ ; $52 - 10 = 42$ (figure).
2. **Partager en deux** : $34 \div 2 = 17$ ; $38 \div 2 = 19$ ; $26 \div 2 = 13$ ; $42 \div 2 = 21$.
3. **Vérifier un couple** : $21$ et $21 + 10 = 31$ : somme $52$, écart $10$.

::: resultat
Somme $44$ et écart $10$ : $17$ ; somme $44$ et écart $6$ : $19$ ; somme $38$ et écart $12$ : $13$ ; somme $52$ et écart $10$ : $21$.
:::

::: attention Erreur fréquente
Partager la somme en deux sans enlever l'écart : $44 \div 2 = 22$ donnerait deux nombres égaux, donc un écart nul.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une balance en équilibre",
        "partie": _P[2],
        "enonce": r"Une balance est en équilibre : sur un plateau, $4$ boîtes identiques et $2\ \text{kg}$ ; sur l'autre, $1$ boîte et $11\ \text{kg}$ (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"On peut enlever une boîte de chaque plateau : la balance reste en équilibre.",
                  r"Après cela, $3$ boîtes et $2\ \text{kg}$ équilibrent $11\ \text{kg}$.",
                  r"Une boîte pèse $3\ \text{kg}$.",
                  r"On peut enlever $2\ \text{kg}$ d'un seul plateau sans changer l'équilibre.",
                  r"Une boîte pèse $2{,}6\ \text{kg}$, car $(11 + 2) \div 5 = 2{,}6$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La même chose des deux côtés** : enlever une boîte de chaque plateau garde l'équilibre : $3$ boîtes et $2\ \text{kg}$ contre $11\ \text{kg}$ (figure).
2. **Enlever $2\ \text{kg}$ de chaque plateau** : $3$ boîtes contre $9\ \text{kg}$ ; une boîte : $9 \div 3 = 3\ \text{kg}$.
3. **Vérifier** : $4 \times 3 + 2 = 14\ \text{kg}$ et $3 + 11 = 14\ \text{kg}$.

::: resultat
Justes : on peut enlever une boîte de chaque plateau ; il reste alors $3$ boîtes et $2\ \text{kg}$ contre $11\ \text{kg}$ ; une boîte pèse $3\ \text{kg}$.
:::

::: attention Erreur fréquente
Ajouter les masses des deux plateaux ou enlever d'un seul côté : seules les mêmes actions sur les deux plateaux gardent l'équilibre.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : motifs, essais
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une rangée d'hexagones",
        "partie": _P[3],
        "enonce": r"On construit une rangée d'hexagones avec des allumettes ; deux hexagones voisins partagent une allumette (figure). Combien faut-il d'allumettes pour une rangée de $7$ hexagones ?",
        "figure": "b1_enonce",
        "choix": [r"$36$", r"$42$", r"$35$", r"$41$"],
        "bonne": 0,
        "explication": r"""1. **Compter les premières étapes** : $1$ hexagone : $6$ allumettes ; $2$ : $11$ ; $3$ : $16$ : on ajoute $5$ allumettes par hexagone (figure).
2. **Partie fixe et partie qui grandit** : $1$ allumette au départ, à gauche, puis $5$ par hexagone : $1 + 5 \times 7 = 36$.
3. **Vérifier avec le tableau** : de $3$ à $7$ hexagones, on ajoute $4$ fois $5$ allumettes : $16 + 20 = 36$.

::: resultat
Il faut $36$ allumettes pour $7$ hexagones.
:::

::: attention Erreur fréquente
Multiplier l'étape $1$ par $7$ ($6 \times 7 = 42$) : chaque allumette partagée serait comptée deux fois.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retrouver l'étape",
        "partie": _P[3],
        "enonce": r"On forme des L avec des jetons : l'étape $1$ compte $3$ jetons, l'étape $2$ en compte $5$, l'étape $3$ en compte $7$ (figure). Avec $41$ jetons, on construit exactement le L de l'étape $20$.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **La règle** : un jeton au coin, puis deux branches de $n$ jetons à l'étape $n$ : $1 + 2 \times n$ jetons (figure).
2. **À l'étape $20$** : $1 + 2 \times 20 = 41$ jetons.
3. **Remonter la règle** : avec $41$ jetons : $41 - 1 = 40$, puis $40 \div 2 = 20$ : c'est bien l'étape $20$.

::: resultat
Vrai : le L de l'étape $20$ compte exactement $41$ jetons.
:::

::: attention Erreur fréquente
Oublier le jeton du coin : $2 \times 20 = 40$ jetons seulement.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une guirlande",
        "partie": _P[4],
        "enonce": r"Une guirlande répète toujours le même groupe d'ampoules : jaune, bleue, bleue, rouge (figure). Combien y a-t-il d'ampoules bleues parmi les $30$ premières ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["14", "16", "7"],
        "placeholder": "ampoules bleues",
        "explication": r"""1. **La période** : le groupe qui se répète compte $4$ ampoules, dont $2$ bleues (figure).
2. **Diviser** : $30 = 4 \times 7 + 2$ : $7$ groupes complets, puis $2$ ampoules.
3. **Compter** : $7 \times 2 = 14$ bleues dans les groupes complets ; les $2$ ampoules restantes sont jaune et bleue : $14 + 1 = 15$.

::: resultat
Parmi les $30$ premières ampoules, $15$ sont bleues.
:::

::: attention Erreur fréquente
Oublier les $2$ ampoules du reste et répondre $14$, ou compter $8$ groupes complets et répondre $16$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre motifs à l'étape 10",
        "partie": _P[3],
        "enonce": r"Quatre motifs grandissent régulièrement (figure). Ranger les motifs du plus petit au plus grand nombre d'éléments à l'étape $10$.",
        "figure": "b4_enonce",
        "etapes": [
            r"Le motif C : $10$ éléments à l'étape $1$, puis $1$ de plus à chaque étape.",
            r"Le motif A : $7$ éléments à l'étape $1$, puis $2$ de plus à chaque étape.",
            r"Le motif B : $2$ éléments à l'étape $1$, puis $3$ de plus à chaque étape.",
            r"Le motif D : $1$ élément à l'étape $1$, puis $4$ de plus à chaque étape.",
        ],
        "explication": r"""1. **De l'étape $1$ à l'étape $10$** : on ajoute $9$ fois, pas $10$ fois (figure).
2. **Calculer** : A : $7 + 9 \times 2 = 25$ ; B : $2 + 9 \times 3 = 29$ ; C : $10 + 9 \times 1 = 19$ ; D : $1 + 9 \times 4 = 37$.
3. **Ranger** : $19 < 25 < 29 < 37$.

::: resultat
C ($19$ éléments), puis A ($25$), puis B ($29$), puis D ($37$).
:::

::: attention Erreur fréquente
Ranger d'après l'étape $1$ : le motif C, le plus grand au départ, devient le plus petit à l'étape $10$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des essais organisés",
        "partie": _P[5],
        "enonce": r"Un sac à dos et une gourde coûtent $23\ \text{€}$ ensemble ; le sac à dos coûte $11\ \text{€}$ de plus que la gourde. Lina teste deux prix pour la gourde (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Avec une gourde à $5\ \text{€}$, le total est trop petit : il faut essayer un prix plus grand.",
                  r"La gourde coûte $6\ \text{€}$ et le sac à dos $17\ \text{€}$.",
                  r"Le sac à dos coûte $11\ \text{€}$ et la gourde $12\ \text{€}$, car $11 + 12 = 23$.",
                  r"On peut aussi calculer le prix de la gourde : $(23 - 11) \div 2 = 6$.",
                  r"Un seul essai juste suffit : inutile de vérifier les deux phrases de l'énoncé."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Lire les essais** : gourde à $5\ \text{€}$ : sac à dos à $16\ \text{€}$, total $21\ \text{€}$, trop peu ; gourde à $7\ \text{€}$ : sac à dos à $18\ \text{€}$, total $25\ \text{€}$, trop (figure).
2. **Corriger** : le prix cherché est entre $5\ \text{€}$ et $7\ \text{€}$ ; avec $6\ \text{€}$ : sac à dos à $17\ \text{€}$, total $23\ \text{€}$, juste ; le calcul $(23 - 11) \div 2 = 6$ le confirme.
3. **Vérifier chaque phrase** : $6 + 17 = 23$ et $17 - 6 = 11$. Avec $11\ \text{€}$ et $12\ \text{€}$, la somme est juste, mais l'écart ne vaut que $1\ \text{€}$.

::: resultat
Justes : avec $5\ \text{€}$, le total est trop petit ; la gourde coûte $6\ \text{€}$ et le sac à dos $17\ \text{€}$ ; $(23 - 11) \div 2 = 6$.
:::

::: attention Erreur fréquente
S'arrêter dès que le total est juste, sans vérifier l'écart : c'est le piège de $11\ \text{€}$ et $12\ \text{€}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Inconnues, barres et balances",
        "intro": "Représenter une quantité inconnue par une barre, résoudre « fois plus » et « somme et écart », garder une balance en équilibre.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Motifs et essais",
        "intro": "Prévoir une étape lointaine d'un motif qui grandit ou qui se répète, chercher par essais organisés et vérifier.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
