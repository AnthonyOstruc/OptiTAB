# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Comprendre le hasard » (6e, notion 149).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Le stand de la fête du collège : une roue de douze
secteurs égaux (on gagne avec un multiple de 4) et, au stand voisin, une boîte de vingt jetons dont sept à étoile :
issues gagnantes, évènement certain, probabilité d'un évènement, comparaison de la roue et de la boîte, rangement
d'évènements, piège « gagner ou perdre », fréquence observée après la fête, jetons à ajouter pour une chance sur deux.
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Des expériences dues au hasard",
    "La probabilité, un nombre entre $0$ et $1$",
    "Calculer une probabilité",
    "Comparer des probabilités",
    "Probabilité et fréquence",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la roue de la fête",
    "intro": "Une épreuve en 8 questions sur les jeux d'une fête : issues, probabilités, comparaisons et fréquences.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Pour la fête du collège, les élèves de 6e tiennent un stand. Leur roue est partagée en $12$ secteurs de même taille, numérotés de $1$ à $12$ ; on la fait tourner et une flèche fixe désigne un secteur. On gagne un lot si la flèche s'arrête sur un multiple de $4$. Au stand voisin, on tire au hasard un jeton dans une boîte de $20$ jetons identiques au toucher, dont $7$ portent une étoile : une étoile fait gagner un lot.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les issues gagnantes",
            "partie": _I,
            "enonce": r"Quelles issues font gagner un lot à la roue (figure) ?",
            "figure": "x1_enonce",
            "choix": [r"$4$, $8$ et $12$", r"$4$ et $8$", r"$1$, $2$ et $4$", r"$4$, $8$, $12$ et $16$"],
            "bonne": 0,
            "explication": r"""1. **Les issues** : la flèche peut s'arrêter sur chacun des nombres de $1$ à $12$ : $12$ issues (figure).
2. **Les multiples de $4$** : $4 \times 1 = 4$, $4 \times 2 = 8$, $4 \times 3 = 12$ ; $4 \times 4 = 16$ dépasse $12$.
3. **Conclure** : les issues gagnantes sont $4$, $8$ et $12$, et elles seules.

::: resultat
Les issues $4$, $8$ et $12$ font gagner un lot.
:::

::: attention Erreur fréquente
Ajouter $16$ : c'est bien un multiple de $4$, mais ce n'est pas une issue, car aucun secteur ne porte $16$. Et $1$, $2$, $4$ sont les diviseurs de $4$, pas ses multiples.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un évènement certain",
            "partie": _II,
            "enonce": r"Avec la roue (figure), la probabilité d'obtenir un nombre plus petit que $13$ est égale à $1$.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Les issues** : les secteurs portent les nombres de $1$ à $12$ (figure).
2. **Tester chaque issue** : chacun de ces douze nombres est plus petit que $13$ : $12$ issues favorables sur $12$.
3. **Conclure** : $\dfrac{12}{12} = 1$ : l'évènement se produit à coup sûr.

::: resultat
Vrai : obtenir un nombre plus petit que $13$ est un évènement certain ; sa probabilité vaut $1$.
:::

::: attention Erreur fréquente
Croire qu'une probabilité ne peut jamais valoir $1$ « à cause du hasard » : un évènement certain a pour probabilité $1$, un évènement impossible $0$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Plus grand que 8",
            "partie": _III,
            "enonce": r"On fait tourner la roue (figure). Quelle est la probabilité d'obtenir un nombre plus grand que $8$ ? Donner une fraction.",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["1/3"],
            "acceptees": ["1/3", "4/12", "2/6"],
            "refusees": ["5/12", "4/8", "3/12"],
            "placeholder": "une fraction",
            "unite": "",
            "explication": r"""1. **Toutes les issues** : $12$ secteurs de même taille, donc $12$ issues qui ont la même chance (figure).
2. **Les issues favorables** : $9$, $10$, $11$ et $12$, soit $4$ issues ; « plus grand que $8$ » ne compte pas le $8$.
3. **Le quotient** : $\dfrac{4}{12} = \dfrac{4 \div 4}{12 \div 4} = \dfrac{1}{3}$, bien entre $0$ et $1$.

::: resultat
La probabilité d'obtenir un nombre plus grand que $8$ est $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Compter le $8$ ($\dfrac{5}{12}$), ou diviser par le nombre d'issues défavorables ($\dfrac{4}{8}$) : on divise par le nombre **total** d'issues.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La roue ou la boîte ?",
            "partie": _IV,
            "enonce": r"Pour gagner un lot, vaut-il mieux jouer à la roue ou tirer un jeton dans la boîte du stand voisin (figure) ?",
            "figure": "x4_enonce",
            "choix": [r"La boîte, car $\dfrac{7}{20} = 0{,}35$ et $\dfrac{3}{12} = 0{,}25$.",
                      r"La boîte, car elle a $7$ jetons gagnants et la roue seulement $3$ secteurs gagnants.",
                      r"La roue, car elle a moins de secteurs que la boîte n'a de jetons.",
                      r"Les deux jeux donnent les mêmes chances."],
            "bonne": 0,
            "explication": r"""1. **La roue** : $3$ issues gagnantes ($4$, $8$ et $12$) sur $12$ : $\dfrac{3}{12} = \dfrac{1}{4} = 0{,}25$ (figure).
2. **La boîte** : $7$ jetons à étoile sur $20$ : $\dfrac{7}{20} = \dfrac{35}{100} = 0{,}35$.
3. **Comparer** : $0{,}35 > 0{,}25$ : la boîte est plus favorable. Comparer seulement $7$ et $3$ ne suffit pas : il faut tenir compte du total.

::: resultat
La boîte : $\dfrac{7}{20} = 0{,}35$, plus que $\dfrac{3}{12} = 0{,}25$ pour la roue.
:::

::: attention Erreur fréquente
Justifier par le nombre de cas gagnants ($7 > 3$) : avec $7$ étoiles sur $40$ jetons, la boîte donnerait $\dfrac{7}{40}$, moins que $\dfrac{10}{40} = \dfrac{1}{4}$, la chance de la roue.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Du moins probable au plus probable",
            "partie": _IV,
            "enonce": r"Avec la roue (figure), ranger ces évènements du moins probable au plus probable.",
            "figure": "x5_enonce",
            "etapes": [
                r"Obtenir le numéro sept.",
                r"Obtenir un multiple de quatre.",
                r"Obtenir un nombre pair.",
                r"Obtenir un nombre plus petit que douze.",
            ],
            "explication": r"""1. **Compter les issues favorables** sur les $12$ secteurs (figure) : le sept : $1$ ; les multiples de $4$ : $3$ ; les nombres pairs : $6$ ; les nombres plus petits que $12$ : $11$.
2. **Les probabilités** : $\dfrac{1}{12}$, $\dfrac{3}{12}$, $\dfrac{6}{12}$ et $\dfrac{11}{12}$, toutes avec le dénominateur $12$.
3. **Ranger** : même dénominateur, on compare les numérateurs : $1 < 3 < 6 < 11$.

::: resultat
Le numéro sept, puis un multiple de quatre, puis un nombre pair, puis un nombre plus petit que douze.
:::

::: attention Erreur fréquente
Compter le $12$ parmi les nombres plus petits que $12$ : il y en a $11$, pas $12$ ; cet évènement est très probable, mais pas certain.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Gagner ou perdre",
            "partie": _III,
            "enonce": r"Enzo dit : « À la roue, il n'y a que deux résultats, gagner ou perdre ; la probabilité de gagner un lot est donc $\dfrac{1}{2}$. » Enzo a raison.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Les issues de même chance** : ce sont les $12$ secteurs de même taille de la roue (figure).
2. **Gagner et perdre** : $3$ secteurs font gagner, $9$ font perdre : ces deux résultats n'ont pas la même chance.
3. **La vraie probabilité** : $\dfrac{3}{12} = \dfrac{1}{4}$, et non $\dfrac{1}{2}$.

::: resultat
Faux : « gagner » et « perdre » ne sont pas deux issues de même chance ; la probabilité de gagner est $\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Compter les résultats au lieu des issues de même chance : deux résultats possibles ne font pas toujours « une chance sur deux ».
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Après la fête",
            "partie": _V,
            "enonce": r"Pendant la fête, la roue a tourné $400$ fois et a donné $112$ fois un multiple de $4$ (figure). Cocher les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [r"On pouvait prévoir environ $100$ parties gagnantes.",
                      r"La fréquence des parties gagnantes est $0{,}28$.",
                      r"L'écart entre $0{,}28$ et $0{,}25$ ne prouve pas que la roue est truquée.",
                      r"Sur $400$ tours, il y a toujours exactement $100$ parties gagnantes.",
                      r"Après ces $400$ tours, la probabilité de gagner est devenue $0{,}28$."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La prévision** : la probabilité de gagner est $\dfrac{1}{4}$ ; le quart de $400$ est $400 \div 4 = 100$ : environ $100$ parties gagnantes (figure).
2. **La fréquence** : $\dfrac{112}{400} = \dfrac{28}{100} = 0{,}28$, en divisant $112$ et $400$ par $4$.
3. **Interpréter** : la fréquence change d'une série de tours à l'autre et se rapproche de $0{,}25$ sur un très grand nombre de tours ; la probabilité, elle, ne change pas : elle reste $\dfrac{1}{4}$.

::: resultat
Justes : on pouvait prévoir environ $100$ parties gagnantes ; la fréquence est $0{,}28$ ; l'écart ne prouve pas que la roue est truquée.
:::

::: attention Erreur fréquente
Croire que la probabilité « se corrige » avec les résultats observés : la fréquence observée varie, la probabilité de la roue reste $\dfrac{1}{4}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une chance sur deux",
            "partie": _III,
            "enonce": r"En fin de journée, on veut une chance sur deux exactement de gagner à la boîte ($7$ jetons à étoile sur $20$). Combien de jetons à étoile faut-il ajouter, sans retirer aucun jeton (figure) ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["6"],
            "acceptees": ["6"],
            "refusees": ["3", "13", "10"],
            "placeholder": "nombre de jetons",
            "unite": "jetons",
            "explication": r"""1. **Ce qui ne change pas** : les $20 - 7 = 13$ jetons sans étoile restent dans la boîte (figure).
2. **Une chance sur deux** : il faut autant de jetons à étoile que de jetons sans étoile, donc $13$ jetons à étoile.
3. **L'ajout** : $13 - 7 = 6$ jetons. Contrôle : $13$ étoiles sur $26$ jetons, $\dfrac{13}{26} = \dfrac{1}{2}$.

::: resultat
Il faut ajouter $6$ jetons à étoile.
:::

::: attention Erreur fréquente
Ajouter $3$ jetons pour avoir $10$ étoiles, la moitié de $20$ : en ajoutant des jetons, le total passe à $23$, et $\dfrac{10}{23}$ n'est pas $\dfrac{1}{2}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
