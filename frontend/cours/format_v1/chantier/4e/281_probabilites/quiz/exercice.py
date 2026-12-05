# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Probabilités » (4e, notion 281).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le stand de la fête du collège : une boîte de 20 jetons indiscernables, 9 jaunes, 6 bleus, 4 rouges, 1 doré ;
événement certain, issues favorables, P(jaune) = 9/20, P(rouge ou doré) = 1/4, P(pas doré) = 0,95 ; 400 tirages
avec remise, doré 22 fois (fréquence 0,055) ; second jeu : une roue à 3 secteurs égaux (étoile, lune, soleil)
tournée deux fois, P(deux symboles identiques) = 3/9 = 1/3.
Les cinq parties du cours dans l'ordre.
"""
PARTIES = [
    "Expérience aléatoire, issues, événements",
    "Probabilité d'un événement",
    "Événement contraire",
    "Fréquence et probabilité",
    "Découverte : expériences à deux épreuves",
]
_ALE, _PRO, _CON, _FRE, _DEU = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le stand de la fête du collège",
    "intro": "Une épreuve en 8 questions : vocabulaire, probabilités dans une boîte de jetons, événement contraire, fréquence observée, puis un jeu à deux épreuves.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""À la fête du collège, un stand propose un jeu. Une boîte contient $20$ jetons indiscernables au toucher : $9$ jaunes, $6$ bleus, $4$ rouges et $1$ doré.

Le joueur tire un jeton au hasard. Il gagne un petit lot avec un jeton rouge et le gros lot avec le jeton doré.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un événement certain",
            "partie": _ALE,
            "enonce": r"Lequel de ces événements est certain ?",
            "choix": [
                r"Tirer un jeton jaune, bleu, rouge ou doré.",
                r"Tirer un jeton jaune.",
                r"Tirer un jeton vert.",
                r"Tirer un jeton qui n'est pas doré.",
            ],
            "bonne": 0,
            "explication": r"""1. **Rappeler la définition** : un événement certain est réalisé par **toutes** les issues, c'est-à-dire par les $20$ jetons (figure).
2. **Tester chaque événement** : tous les jetons sont jaunes, bleus, rouges ou doré ; en revanche, « jaune » laisse de côté $11$ jetons et « pas doré » laisse de côté le jeton doré.
3. **Écarter l'événement impossible** : aucun jeton n'est vert, « tirer un jeton vert » n'est réalisé par aucune issue.

::: resultat
L'événement certain est « tirer un jeton jaune, bleu, rouge ou doré ».
:::

::: attention Erreur fréquente
Croire que « pas doré » est certain parce qu'il est très probable : il suffit d'un jeton qui ne le réalise pas pour qu'un événement ne soit pas certain.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les issues favorables",
            "partie": _ALE,
            "enonce": r"L'événement « gagner un petit lot » a $4$ issues favorables.",
            "reponse": True,
            "explication": r"""1. **Traduire l'événement** : on gagne un petit lot avec un jeton rouge (figure).
2. **Repérer les issues favorables** : chaque jeton rouge est une issue qui réalise l'événement.
3. **Compter** : il y a $4$ jetons rouges, donc $4$ issues favorables. L'affirmation est vraie.

::: resultat
Vrai : « gagner un petit lot » a $4$ issues favorables, les $4$ jetons rouges.
:::

::: attention Erreur fréquente
Compter une seule issue « rouge » : les issues sont les **jetons**, et chacun des $4$ jetons rouges en est une.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La probabilité de tirer un jeton jaune",
            "partie": _PRO,
            "enonce": r"Quelle est la probabilité de tirer un jeton jaune ?",
            "choix": [
                r"$\dfrac{9}{20}$",
                r"$\dfrac{1}{4}$",
                r"$\dfrac{9}{11}$",
                r"$\dfrac{1}{9}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Justifier l'équiprobabilité** : les $20$ jetons sont indiscernables au toucher et tirés au hasard, ils ont tous la même chance d'être tirés (figure).
2. **Compter** : $20$ issues possibles, dont $9$ favorables (les jetons jaunes).
3. **Écrire le quotient** : $P(\text{jaune}) = \dfrac{9}{20}$, soit $0{,}45$.

::: resultat
$P(\text{jaune}) = \dfrac{9}{20}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{4}$ parce qu'il y a $4$ couleurs : ce sont les **jetons** qui sont équiprobables, pas les couleurs.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La probabilité de gagner un lot",
            "partie": _PRO,
            "enonce": r"Quelle est la probabilité que le joueur gagne un lot, petit ou gros ? Donner un nombre décimal ou une fraction.",
            "nature": "nombre",
            "reponses": ["0,25"],
            "acceptees": ["0,25", "0.25", "1/4", "5/20"],
            "refusees": ["5", "0,5", "2/4", "4/20"],
            "placeholder": "une probabilité",
            "explication": r"""1. **Repérer les issues favorables** : les $4$ jetons rouges et le jeton doré, soit $4 + 1 = 5$ jetons (figure).
2. **Écrire le quotient** : $P(\text{gagner un lot}) = \dfrac{5}{20}$.
3. **Simplifier** : $\dfrac{5}{20} = \dfrac{1}{4} = 0{,}25$.

::: resultat
La probabilité de gagner un lot est $\dfrac{1}{4} = 0{,}25$.
:::

::: attention Erreur fréquente
Compter « rouge » et « doré » comme $2$ issues sur $4$ couleurs ($\dfrac{2}{4}$) : on compte les jetons, $5$ sur $20$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Ne pas tirer le jeton doré",
            "partie": _CON,
            "enonce": r"Quelle est la probabilité de ne pas tirer le jeton doré ? Donner un nombre décimal ou une fraction.",
            "nature": "nombre",
            "reponses": ["0,95"],
            "acceptees": ["0,95", "0.95", "19/20"],
            "refusees": ["0,05", "1/20", "19", "0,19"],
            "placeholder": "une probabilité",
            "explication": r"""1. **Reconnaître le contraire** : « ne pas tirer le jeton doré » est le contraire de « tirer le jeton doré » (figure).
2. **Calculer la probabilité de l'événement** : $P(\text{doré}) = \dfrac{1}{20} = 0{,}05$.
3. **Passer au contraire** : $P(\text{pas doré}) = 1 - 0{,}05 = 0{,}95$ ; contrôle : $19$ jetons sur $20$ ne sont pas dorés, et $\dfrac{19}{20} = 0{,}95$.

::: resultat
La probabilité de ne pas tirer le jeton doré est $0{,}95$.
:::

::: attention Erreur fréquente
Donner $P(\text{doré}) = 0{,}05$ au lieu de son contraire : on lit bien la question, « ne pas tirer ».
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une fréquence observée",
            "partie": _FRE,
            "enonce": r"Pendant la fête, le jeu a été joué $400$ fois, en remettant chaque fois le jeton dans la boîte. Le jeton doré est sorti $22$ fois. Quelle conclusion est correcte ?",
            "choix": [
                r"La fréquence du jeton doré est $0{,}055$ : elle est proche de la probabilité $0{,}05$, le résultat est normal.",
                r"La fréquence du jeton doré est $0{,}055$ : elle n'est pas égale à $0{,}05$, la boîte est donc truquée.",
                r"La fréquence du jeton doré est $0{,}22$, bien plus que sa probabilité.",
                r"La probabilité de tirer le jeton doré est maintenant $\dfrac{22}{400}$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Calculer la fréquence** : $f = \dfrac{22}{400} = 0{,}055$ (figure).
2. **Comparer à la probabilité** : $P(\text{doré}) = \dfrac{1}{20} = 0{,}05$ ; l'écart est de $0{,}005$ seulement.
3. **Conclure** : sur un grand nombre de tirages, la fréquence est proche de la probabilité sans lui être égale ; rien d'anormal. La probabilité, elle, ne change pas : elle reste $0{,}05$.

::: resultat
La fréquence $0{,}055$ est proche de la probabilité $0{,}05$ : le résultat est normal.
:::

::: attention Erreur fréquente
Exiger que la fréquence soit **égale** à la probabilité : elle varie d'une série de tirages à l'autre et se stabilise seulement **autour** de la probabilité.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Hasard, fréquence et probabilité",
            "partie": _FRE,
            "enonce": r"On joue toujours en remettant le jeton dans la boîte après chaque tirage. Cocher les affirmations vraies.",
            "choix": [
                r"Après $10$ tirages sans le jeton doré, la probabilité de le tirer au tirage suivant est toujours $\dfrac{1}{20}$.",
                r"Sur $20$ tirages, on tirera forcément une fois le jeton doré.",
                r"Sur $10\,000$ tirages, la fréquence du jeton doré sera très probablement proche de $0{,}05$.",
                r"Une autre série de $400$ tirages donnerait sans doute une fréquence un peu différente.",
                r"La fréquence observée sur $400$ tirages est égale à la probabilité.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le hasard n'a pas de mémoire** : la boîte est la même à chaque tirage, la probabilité du doré reste $\dfrac{1}{20}$, même après $10$ échecs ; et rien n'oblige le doré à sortir une fois sur $20$ tirages (figure).
2. **Grand nombre d'essais** : sur $10\,000$ tirages, la fréquence se stabilise autour de $0{,}05$.
3. **Fréquence et probabilité** : la fréquence change d'une série à l'autre ($0{,}055$ ici, autre chose la fois suivante) ; la probabilité, elle, est fixe.

::: resultat
Vraies : la probabilité reste $\dfrac{1}{20}$ après $10$ échecs ; sur $10\,000$ tirages, la fréquence sera proche de $0{,}05$ ; une autre série donnerait une fréquence un peu différente.
:::

::: attention Erreur fréquente
Croire qu'un événement « doit » finir par arriver après une série d'échecs : chaque tirage recommence avec les mêmes chances.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un jeu à deux épreuves",
            "partie": _DEU,
            "enonce": r"Un second jeu utilise une roue partagée en $3$ secteurs de même angle : étoile, lune et soleil. On fait tourner la roue deux fois ; on gagne si les deux symboles obtenus sont identiques. Quelle est la probabilité de gagner ?",
            "choix": [
                r"$\dfrac{1}{3}$",
                r"$\dfrac{1}{9}$",
                r"$\dfrac{1}{2}$",
                r"$\dfrac{2}{3}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Construire l'arbre** : $3$ branches pour le premier tour, puis $3$ branches au bout de chacune, soit $3 \times 3 = 9$ chemins, tous équiprobables (figure).
2. **Repérer les chemins gagnants** : étoile-étoile, lune-lune et soleil-soleil, soit $3$ chemins.
3. **Écrire le quotient** : $P(\text{gagner}) = \dfrac{3}{9} = \dfrac{1}{3}$.

::: resultat
La probabilité de gagner est $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{2}$ (« on gagne ou on perd ») : ces deux résultats ne sont pas équiprobables, on compte les $9$ chemins de l'arbre.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
