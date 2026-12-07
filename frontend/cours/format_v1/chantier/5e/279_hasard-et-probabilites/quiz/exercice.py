# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Hasard et probabilités » (5e, notion 279).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le jeu de billes du club de maths (figure) : une boîte de 40 billes indiscernables, 18 bleues, 10 jaunes,
8 rouges et 4 blanches ; on gagne avec une rouge ou une blanche (12 issues favorables, probabilité 3/10).
200 tirages notés (bille remise) : bleue 93, jaune 50, rouge 38, blanche 19 ; 57 parties gagnées (28,5 %).
Pour une probabilité de 1/2 : ajouter 16 billes blanches (28/56). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Expériences aléatoires",
    "Probabilité d'un événement",
    "Fréquence et probabilité",
]
_ALE, _PRO, _FRE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jeu de billes du club de maths",
    "intro": "Une épreuve en 8 questions : reconnaître des événements, calculer des probabilités, modifier le contenu d'une boîte, puis comparer fréquences et probabilités.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lors du forum des associations, le club de maths propose un jeu. Une boîte opaque contient $40$ billes indiscernables au toucher : $18$ bleues, $10$ jaunes, $8$ rouges et $4$ blanches (figure). Le joueur tire une bille au hasard ; il gagne si elle est rouge ou blanche. Le club a noté la couleur obtenue lors des $200$ premiers tirages, la bille étant remise dans la boîte après chaque tirage.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un événement certain",
            "partie": _ALE,
            "enonce": r"Parmi ces événements, lequel est certain ?",
            "choix": [r"« Tirer une bille bleue, jaune, rouge ou blanche »", r"« Tirer une bille bleue »",
                      r"« Tirer une bille verte »", r"« Gagner »"],
            "bonne": 0,
            "explication": r"""1. **La définition** : un événement certain est réalisé par toutes les issues (figure).
2. **Les $40$ billes** : chacune est bleue, jaune, rouge ou blanche ; toutes réalisent cet événement.
3. **Les autres** : « bleue » et « gagner » ne sont réalisés que par une partie des billes, et « verte » par aucune ; on obtient un seul événement certain.

::: resultat
L’événement « tirer une bille bleue, jaune, rouge ou blanche » est certain.
:::

::: attention Erreur fréquente
Prendre « tirer une bille bleue » pour un événement certain parce que les bleues sont les plus nombreuses : on peut aussi tirer une bille d’une autre couleur.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les issues favorables",
            "partie": _ALE,
            "enonce": r"Ilyès affirme : « L’événement “gagner” a $12$ issues favorables : les $8$ billes rouges et les $4$ billes blanches. »",
            "reponse": True,
            "explication": r"""1. **Les issues** : chaque bille de la boîte est une issue ; il y en a $40$ (figure).
2. **Les issues favorables** : on gagne avec une bille rouge ou avec une bille blanche.
3. **Compter** : $8 + 4 = 12$ ; on obtient $12$ issues favorables : Ilyès a raison.

::: resultat
Vrai : $12$ billes font gagner, les $8$ rouges et les $4$ blanches.
:::

::: attention Erreur fréquente
Compter $2$ issues favorables, une par couleur gagnante : ce sont les billes qui sont équiprobables, pas les couleurs.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La probabilité d’une bille bleue",
            "partie": _PRO,
            "enonce": r"Quelle est la probabilité de tirer une bille bleue, en pourcentage ?",
            "reponses": ["45"],
            "nature": "nombre",
            "unite": "%",
            "acceptees": ["45"],
            "refusees": ["18", "0,45", "25"],
            "explication": r"""1. **Équiprobabilité** : les $40$ billes sont indiscernables au toucher ; chacune a la même chance d’être tirée (figure).
2. **Le quotient** : $P(\text{bleue}) = \dfrac{18}{40} = 0{,}45$.
3. **En pourcentage** : $0{,}45 = \dfrac{45}{100}$ ; on obtient $45\,\%$.

::: resultat
La probabilité de tirer une bille bleue est $45\,\%$.
:::

::: attention Erreur fréquente
Répondre $25\,\%$, une couleur sur quatre : les couleurs ne sont pas équiprobables, ce sont les billes qui le sont.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La probabilité de gagner",
            "partie": _PRO,
            "enonce": r"Quelle est la probabilité de gagner à ce jeu ?",
            "choix": [r"$\dfrac{3}{10}$", r"$\dfrac{1}{2}$", r"$\dfrac{12}{28}$", r"$\dfrac{1}{10}$"],
            "bonne": 0,
            "explication": r"""1. **Les issues favorables** : $8 + 4 = 12$ billes font gagner (figure).
2. **Le quotient** : on divise par le nombre total de billes, $40$ : $P(\text{gagner}) = \dfrac{12}{40}$.
3. **Simplifier** : $\dfrac{12}{40} = \dfrac{3}{10} = 0{,}3$ ; on obtient $\dfrac{3}{10}$.

::: resultat
La probabilité de gagner est $\dfrac{3}{10}$, soit $0{,}3$.
:::

::: attention Erreur fréquente
Diviser par le nombre de billes perdantes ($\dfrac{12}{28}$) au lieu du nombre total de billes, ou compter deux couleurs gagnantes sur quatre ($\dfrac{1}{2}$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Gagner ou perdre ?",
            "partie": _PRO,
            "enonce": r"Romane affirme : « À ce jeu, un joueur a plus de chances de gagner que de perdre. »",
            "reponse": False,
            "explication": r"""1. **Gagner** : $P(\text{gagner}) = \dfrac{12}{40} = 0{,}3$ (figure).
2. **Perdre** : $40 - 12 = 28$ billes perdantes, donc $P(\text{perdre}) = \dfrac{28}{40} = 0{,}7$.
3. **Comparer** : $0{,}3 < 0{,}7$ ; on obtient plus de chances de perdre que de gagner : Romane se trompe.

::: resultat
Faux : on gagne avec une probabilité de $0{,}3$ et on perd avec une probabilité de $0{,}7$.
:::

::: attention Erreur fréquente
Croire que gagner et perdre ont chacun une chance sur deux parce qu’il n’y a que deux résultats : ces deux événements ne sont pas équiprobables.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une chance sur deux",
            "partie": _PRO,
            "enonce": r"Le club veut que la probabilité de gagner soit égale à $\dfrac{1}{2}$. Combien de billes blanches doit-il ajouter dans la boîte ?",
            "reponses": ["16"],
            "nature": "nombre",
            "unite": "billes",
            "acceptees": ["16"],
            "refusees": ["8", "28", "20"],
            "explication": r"""1. **Ajouter des blanches** : chaque bille blanche ajoutée est gagnante, et elle augmente aussi le nombre total de billes (figure).
2. **Égaliser** : il faut autant de billes gagnantes que de perdantes ; les $28$ perdantes ne changent pas, il faut donc $28$ gagnantes : $28 - 12 = 16$.
3. **Vérifier** : $\dfrac{12 + 16}{40 + 16} = \dfrac{28}{56} = \dfrac{1}{2}$ ; on obtient $16$ billes blanches à ajouter.

::: resultat
Le club doit ajouter $16$ billes blanches.
:::

::: attention Erreur fréquente
Ajouter $8$ billes pour avoir $20$ gagnantes, la moitié de $40$ : le total passe alors à $48$ billes, et $\dfrac{20}{48}$ est inférieur à $\dfrac{1}{2}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La fréquence des parties gagnées",
            "partie": _FRE,
            "enonce": r"Sur les $200$ tirages notés, quelle est la fréquence des parties gagnées ?",
            "choix": [r"$28{,}5\,\%$", r"$57\,\%$", r"$30\,\%$", r"$19\,\%$"],
            "bonne": 0,
            "explication": r"""1. **Les parties gagnées** : billes rouges et billes blanches : $38 + 19 = 57$ (figure).
2. **La fréquence** : $\dfrac{57}{200} = 0{,}285$.
3. **En pourcentage** : $0{,}285 = \dfrac{28{,}5}{100}$ ; on obtient $28{,}5\,\%$.

::: resultat
La fréquence des parties gagnées est $28{,}5\,\%$.
:::

::: attention Erreur fréquente
Donner la probabilité, $30\,\%$, au lieu de la fréquence observée, ou oublier les billes blanches ($\dfrac{38}{200} = 19\,\%$).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Fréquences et probabilités",
            "partie": _FRE,
            "enonce": r"Cocher toutes les affirmations justes.",
            "choix": [
                r"La fréquence des billes jaunes, $\dfrac{50}{200}$, est égale à leur probabilité.",
                r"La fréquence des parties gagnées est proche de la probabilité de gagner, sans lui être égale.",
                r"Le jeu est truqué, car la fréquence des billes bleues n’est pas égale à $0{,}45$.",
                r"Après trois parties perdues de suite, le joueur suivant a plus de chances de gagner.",
                r"Sur $2\,000$ tirages, la fréquence des parties gagnées serait en général proche de $0{,}3$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Les jaunes** : fréquence $\dfrac{50}{200} = 0{,}25$ et probabilité $\dfrac{10}{40} = 0{,}25$ ; ici, elles sont égales (figure).
2. **Gagner** : fréquence $0{,}285$, probabilité $0{,}3$ : proches, sans être égales ; de même pour les bleues, $\dfrac{93}{200} = 0{,}465$ contre $0{,}45$ ; ces écarts sont normaux et ne prouvent aucune tricherie.
3. **Le hasard n’a pas de mémoire** : la bille est remise, la probabilité de gagner reste $0{,}3$ à chaque tirage ; sur beaucoup de tirages, la fréquence s’en rapproche en général ; on obtient trois affirmations justes.

::: resultat
Vraies : la fréquence des billes jaunes est égale à leur probabilité ; la fréquence des parties gagnées est proche de la probabilité de gagner ; sur $2\,000$ tirages, elle serait en général proche de $0{,}3$.
:::

::: attention Erreur fréquente
Croire qu’après plusieurs défaites une victoire « doit » arriver : le hasard ne compense pas, la probabilité de gagner reste $0{,}3$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
