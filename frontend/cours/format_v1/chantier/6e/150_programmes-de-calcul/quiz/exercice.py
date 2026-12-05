# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Programmes de calcul » (6e, notion 150).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Le programme écrit au tableau par Mme Roux
(ajouter 3, multiplier par 6, soustraire 8) et les deux tarifs d'un parc de loisirs (Liberté : 5 € par attraction ;
Pass : 14 € l'entrée puis 3 € par attraction) : appliquer, écrire en une ligne, changer l'ordre, remonter depuis
quatre résultats, ranger les étapes d'un retour, réfuter par un contre-exemple, traduire les tarifs, budget.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Qu'est-ce qu'un programme de calcul ?",
    "Présenter un programme",
    "L'ordre des étapes compte",
    "Retrouver le nombre de départ",
    "Le schéma en barres",
    "Traduire une situation",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un programme et une sortie au parc",
    "intro": "Une épreuve en 8 questions : appliquer un programme, l'écrire, le remonter, le tester, puis comparer deux tarifs.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""En classe, Mme Roux écrit au tableau le programme de calcul suivant : choisir un nombre ; ajouter $3$ ; multiplier par $6$ ; soustraire $8$. Pour la sortie de fin d'année, la classe compare aussi deux tarifs d'un parc de loisirs : avec le tarif Liberté, on paie $5\ \text{€}$ par attraction ; avec le tarif Pass, on paie $14\ \text{€}$ à l'entrée, puis $3\ \text{€}$ par attraction.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Appliquer le programme",
            "partie": _I,
            "enonce": r"On applique le programme du tableau au nombre $5$ (figure). Quel résultat obtient-on ?",
            "figure": "x1_enonce",
            "choix": [r"$40$", r"$48$", r"$15$", r"$22$"],
            "bonne": 0,
            "explication": r"""1. **Ajouter $3$** : $5 + 3 = 8$ (figure).
2. **Multiplier par $6$ le résultat précédent** : $8 \times 6 = 48$.
3. **Soustraire $8$** : $48 - 8 = 40$.

::: resultat
Avec $5$, le programme du tableau donne $40$.
:::

::: attention Erreur fréquente
S'arrêter à $48$ en oubliant l'étape « soustraire $8$ », ou ne multiplier que le $3$ par $6$ : $5 + 3 \times 6 - 8 = 15$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "En une ligne",
            "partie": _II,
            "enonce": r"Avec le nombre $5$, le programme du tableau (figure) s'écrit en une ligne : $(5 + 3) \times 6 - 8$.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Les parenthèses** : la multiplication par $6$ porte sur tout le résultat $5 + 3$ : on l'écrit entre parenthèses (figure).
2. **L'étape « soustraire $8$ »** : elle s'applique à tout le produit ; aucune autre parenthèse n'est utile : $(5 + 3) \times 6 - 8$.
3. **Contrôler** : $(5 + 3) \times 6 - 8 = 8 \times 6 - 8 = 48 - 8 = 40$, le résultat du programme.

::: resultat
Vrai : $(5 + 3) \times 6 - 8 = 40$ traduit bien le programme appliqué à $5$.
:::

::: attention Erreur fréquente
Écrire $5 + 3 \times 6 - 8$ : sans parenthèses, la multiplication passe d'abord et l'on trouve $15$ ; ce n'est plus le même programme.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les mêmes étapes dans un autre ordre",
            "partie": _III,
            "enonce": r"Malo applique les mêmes étapes au nombre $5$, mais dans cet ordre : multiplier par $6$, soustraire $8$, puis ajouter $3$ (figure). Quel résultat obtient-il ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25"],
            "refusees": ["40", "22", "30"],
            "placeholder": "résultat",
            "explication": r"""1. **Multiplier par $6$** : $5 \times 6 = 30$ (figure).
2. **Soustraire $8$, puis ajouter $3$** : $30 - 8 = 22$, puis $22 + 3 = 25$.
3. **Comparer** : le programme du tableau donne $40$ avec $5$. Chez Malo, le $3$ n'est plus multiplié par $6$ : il compte $3$ au lieu de $18$, d'où $15$ de moins ($40 - 15 = 25$).

::: resultat
Malo obtient $25$ : en changeant l'ordre des étapes, on a changé le résultat.
:::

::: attention Erreur fréquente
Penser qu'avec les mêmes étapes on retrouve forcément $40$ : l'ordre des étapes compte.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Quatre résultats à remonter",
            "partie": _IV,
            "enonce": r"Quatre élèves ont appliqué le programme du tableau et annoncent leur résultat (figure). Associer chaque résultat au nombre choisi au départ.",
            "figure": "x4_enonce",
            "gauche": [r"Résultat $16$", r"Résultat $19$", r"Résultat $28$", r"Résultat $52$"],
            "droite": [r"$1$", r"$1{,}5$", r"$3$", r"$7$"],
            "explication": r"""1. **Remonter** : on part du résultat et on défait les étapes de la dernière à la première : ajouter $8$, diviser par $6$, puis soustraire $3$ (figure).
2. **Calculer** : $16 + 8 = 24$, $24 \div 6 = 4$, $4 - 3 = 1$ ; $19 + 8 = 27$, $27 \div 6 = 4{,}5$, $4{,}5 - 3 = 1{,}5$ ; $28 + 8 = 36$, $36 \div 6 = 6$, $6 - 3 = 3$ ; $52 + 8 = 60$, $60 \div 6 = 10$, $10 - 3 = 7$.
3. **Vérifier un cas** : $(7 + 3) \times 6 - 8 = 60 - 8 = 52$.

::: resultat
Le résultat $16$ vient de $1$ ; $19$ vient de $1{,}5$ ; $28$ vient de $3$ ; $52$ vient de $7$.
:::

::: attention Erreur fréquente
Défaire les étapes en commençant par « ajouter $3$ » : on ne remonte pas dans le bon ordre, et la vérification ne redonne pas le résultat annoncé.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les étapes du retour",
            "partie": _IV,
            "enonce": r"Un élève a obtenu $64$ avec le programme du tableau (figure). Ranger les étapes du calcul qui retrouve son nombre de départ.",
            "figure": "x5_enonce",
            "etapes": [
                r"Défaire « soustraire $8$ » : $64 + 8 = 72.$",
                r"Défaire « multiplier par $6$ » : $72 \div 6 = 12.$",
                r"Défaire « ajouter $3$ » : $12 - 3 = 9.$",
                r"Vérifier avec le programme : $(9 + 3) \times 6 - 8 = 64.$",
            ],
            "explication": r"""1. **Partir de la fin** : l'étape « soustraire $8$ » a été faite en dernier ; on la défait en premier : $64 + 8 = 72$ (figure).
2. **Remonter étape par étape** : on défait « multiplier par $6$ » : $72 \div 6 = 12$, puis « ajouter $3$ » : $12 - 3 = 9$.
3. **Vérifier en dernier** : $(9 + 3) \times 6 - 8 = 72 - 8 = 64$.

::: resultat
On défait « soustraire $8$ », puis « multiplier par $6$ », puis « ajouter $3$ », et l'on vérifie : le nombre de départ est $9$.
:::

::: attention Erreur fréquente
Défaire les étapes en partant de « ajouter $3$ » ($64 - 3$) : on ne remonte pas dans le bon ordre, et la vérification échoue.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Des essais et une conclusion",
            "partie": _V,
            "enonce": r"Hugo applique le programme du tableau à $1$, à $2$ et à $4$ : il obtient $16$, $22$ et $34$ (figure). Il en conclut que ce programme donne toujours un nombre pair. Hugo a raison.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Des essais** : trois résultats pairs permettent une conjecture, mais des exemples ne prouvent pas qu'une propriété est toujours vraie (figure).
2. **Chercher un contre-exemple** : avec $1{,}5$ : $1{,}5 + 3 = 4{,}5$ ; $4{,}5 \times 6 = 27$ ; $27 - 8 = 19$, un nombre impair.
3. **Conclure** : un seul contre-exemple suffit pour montrer que « toujours » est faux.

::: resultat
Faux : avec $1{,}5$, le programme donne $19$, qui n'est pas pair.
:::

::: attention Erreur fréquente
Croire que trois essais réussis prouvent une propriété : il faut une explication valable pour tous les nombres, alors qu'un seul contre-exemple suffit à la réfuter.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Deux tarifs",
            "partie": _VI,
            "enonce": r"Au parc de loisirs, on compare les deux tarifs selon le nombre d'attractions (figure). Cocher les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [r"Le prix au tarif Pass s'obtient avec le programme : multiplier le nombre d'attractions par $3$, puis ajouter $14$.",
                      r"Pour $4$ attractions, le tarif Liberté coûte $20\ \text{€}$ et le tarif Pass $26\ \text{€}$.",
                      r"Pour $7$ attractions, les deux tarifs coûtent le même prix.",
                      r"Le tarif Pass est toujours le plus cher, à cause des $14\ \text{€}$ d'entrée.",
                      r"Le prix au tarif Pass s'obtient en ajoutant $14$ au nombre d'attractions, puis en multipliant par $3$."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Traduire** : Liberté : nombre d'attractions $\times 5$ ; Pass : nombre d'attractions $\times 3 + 14$, car l'entrée se paie une seule fois (figure).
2. **Calculer** : pour $4$ attractions : $4 \times 5 = 20\ \text{€}$ et $4 \times 3 + 14 = 26\ \text{€}$ ; pour $7$ : $7 \times 5 = 35\ \text{€}$ et $7 \times 3 + 14 = 35\ \text{€}$ ; pour $10$ : $50\ \text{€}$ et $44\ \text{€}$.
3. **Comparer** : à chaque attraction en plus, le tarif Liberté augmente de $5\ \text{€}$ et le tarif Pass de $3\ \text{€}$ seulement ; à partir de $8$ attractions, le Pass devient le moins cher.

::: resultat
Justes : le Pass se calcule par « attractions $\times 3$, puis $+ 14$ » ; pour $4$ attractions, $20\ \text{€}$ au tarif Liberté et $26\ \text{€}$ au tarif Pass ; pour $7$ attractions, $35\ \text{€}$ avec les deux tarifs.
:::

::: attention Erreur fréquente
Ajouter les $14\ \text{€}$ avant de multiplier par $3$ : l'entrée serait payée trois fois ; elle se paie une seule fois, à la fin du calcul.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un budget",
            "partie": _VI,
            "enonce": r"Avec un budget de $47\ \text{€}$, combien d'attractions peut-on faire au plus avec le tarif Pass (figure) ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["11"],
            "acceptees": ["11"],
            "refusees": ["9", "15", "20"],
            "placeholder": "attractions",
            "explication": r"""1. **Le programme du tarif Pass** : nombre d'attractions $\times 3$, puis $+ 14$ ; on le remonte à partir de $47\ \text{€}$ (figure).
2. **Remonter** : on défait « ajouter $14$ » : $47 - 14 = 33$ ; on défait « multiplier par $3$ » : $33 \div 3 = 11$.
3. **Vérifier** : $11 \times 3 + 14 = 33 + 14 = 47\ \text{€}$ : tout le budget est utilisé ; une attraction de plus porterait le prix à $50\ \text{€}$.

::: resultat
Avec $47\ \text{€}$, on peut faire $11$ attractions au tarif Pass.
:::

::: attention Erreur fréquente
Diviser tout le budget par $3$ en oubliant les $14\ \text{€}$ d'entrée ($47 \div 3$ donne un peu plus de $15$), ou calculer avec le tarif Liberté ($9$ attractions).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
