# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Multiples, diviseurs et partages » (5e, notion 262).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le tournoi de basket de Lina : 154 joueurs (équipes de 5 : 154 = 5 × 30 + 4 ; 154 = 8 × 19 + 2, pas un multiple de 8),
90 bouteilles (12 diviseurs : 6 paires), 132 barres (divisible par 4, pas par 5, 9 ni 10), maillot n° 39 = 3 × 13,
dossards 1, 33, 53 et 65 (seul 53 est premier), sacs identiques : diviseurs communs de 90 et 132 = 1, 2, 3, 6, donc
6 sacs de 15 bouteilles et 22 barres ; matchs toutes les 12 min et toutes les 18 min : de nouveau ensemble après
36 min (14 h 36). Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La division euclidienne",
    "Multiples et diviseurs",
    "Les critères de divisibilité",
    "Les nombres premiers",
    "Partages et regroupements",
]
_DIV, _MULT, _CRIT, _PREM, _PART = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le tournoi de basket de Lina",
    "intro": "Une épreuve en 8 questions : division euclidienne, multiples et diviseurs, critères de divisibilité, nombres premiers, partage sans reste et rendez-vous.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le club de basket de Lina organise un tournoi (figure) : $154$ joueurs sont inscrits, $90$ bouteilles d’eau et $132$ barres de céréales sont à répartir, et les premiers matchs commencent à $14$ h sur deux terrains, A et B.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Former les équipes",
            "partie": _DIV,
            "enonce": r"Les $154$ joueurs forment des équipes de $5$. Quelle égalité est la division euclidienne de $154$ par $5$ ?",
            "choix": [
                r"$154 = 5 \times 30 + 4$",
                r"$154 = 5 \times 29 + 9$",
                r"$154 = 5 \times 31 - 1$",
                r"$154 = 4 \times 38 + 2$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le quotient** : $5 \times 30 = 150 \leqslant 154 < 155 = 5 \times 31$, donc $q = 30$ (figure).
2. **Le reste** : $r = 154 - 150 = 4$, et $4 < 5$ : on ne peut plus former d’équipe complète.
3. **L’égalité** : $154 = 5 \times 30 + 4$ : $30$ équipes complètes et $4$ joueurs restants.

::: resultat
$154 = 5 \times 30 + 4$
:::

::: attention Erreur fréquente
Garder $154 = 5 \times 29 + 9$ : l’égalité est juste, mais le reste $9$ dépasse $5$ ; on peut encore former une équipe.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Des équipes de 8 ?",
            "partie": _MULT,
            "enonce": r"$154$ est un multiple de $8$ : on pourrait former des équipes de $8$ joueurs sans laisser personne.",
            "reponse": False,
            "explication": r"""1. **La division par 8** : on cherche le reste de la division euclidienne de $154$ par $8$ (figure).
2. **Le calcul** : $154 = 8 \times 19 + 2$, avec $2 < 8$ : le reste n’est pas nul.
3. **La conclusion** : $154$ n’est pas un multiple de $8$ ; $2$ joueurs resteraient sans équipe : l’affirmation est fausse.

::: resultat
Faux : $154 = 8 \times 19 + 2$, le reste vaut $2$.
:::

::: attention Erreur fréquente
Conclure trop vite parce que $154$ est pair : être divisible par $2$ ne suffit pas pour être divisible par $8$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les bouteilles en rectangle",
            "partie": _MULT,
            "enonce": r"Pour ranger les $90$ bouteilles en rectangle complet (rangées toutes égales), Lina cherche tous les diviseurs de $90$. Combien en trouve-t-elle ?",
            "nature": "nombre",
            "reponses": ["12"],
            "placeholder": "nombre de diviseurs",
            "acceptees": ["12"],
            "refusees": ["6", "10", "11"],
            "explication": r"""1. **Les produits par paires** : $90 = 1 \times 90 = 2 \times 45 = 3 \times 30 = 5 \times 18 = 6 \times 15 = 9 \times 10$ (figure).
2. **Les tests** : $4$, $7$ et $8$ ne divisent pas $90$ ; après $9$, on retrouverait $10 \times 9$ : les paires recommencent, on s’arrête.
3. **Le compte** : $6$ paires de deux nombres différents, soit $12$ diviseurs : $1$ ; $2$ ; $3$ ; $5$ ; $6$ ; $9$ ; $10$ ; $15$ ; $18$ ; $30$ ; $45$ ; $90$.

::: resultat
$12$ diviseurs.
:::

::: attention Erreur fréquente
Compter les paires ($6$) au lieu des diviseurs : chaque paire apporte deux diviseurs.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les barres de céréales",
            "partie": _CRIT,
            "enonce": r"Par lequel de ces nombres $132$ est-il divisible ?",
            "choix": [r"$4$", r"$5$", r"$9$", r"$10$"],
            "bonne": 0,
            "explication": r"""1. **Le chiffre des unités** : c’est $2$, ni $0$ ni $5$ : $132$ n’est divisible ni par $5$ ni par $10$ (figure).
2. **Les deux derniers chiffres** : $32 = 4 \times 8$ : $132$ est divisible par $4$.
3. **La somme des chiffres** : $1 + 3 + 2 = 6$, pas un multiple de $9$ : $132$ n’est pas divisible par $9$.

::: resultat
Par $4$ : $132 = 4 \times 33$.
:::

::: attention Erreur fréquente
Tester $4$ sur le seul chiffre des unités ($2$) : le critère porte sur le nombre formé par les deux derniers chiffres.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le maillot de Lina",
            "partie": _PREM,
            "enonce": r"Le numéro du maillot de Lina, $39$, est un nombre premier.",
            "reponse": False,
            "explication": r"""1. **La définition** : un nombre premier a exactement deux diviseurs, $1$ et lui-même (figure).
2. **Le critère de 3** : $3 + 9 = 12$ est un multiple de $3$, donc $3$ divise $39$ : $39 = 3 \times 13$.
3. **La conclusion** : $39$ a quatre diviseurs, $1$ ; $3$ ; $13$ ; $39$ : il n’est pas premier ; l’affirmation est fausse.

::: resultat
Faux : $39 = 3 \times 13$.
:::

::: attention Erreur fréquente
Croire qu’un nombre impair est premier : $39$ est impair mais divisible par $3$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les dossards de l’équipe",
            "partie": _PREM,
            "enonce": r"Dans l’équipe de Lina, les dossards portent les numéros $1$, $33$, $53$ et $65$. Cocher toutes les affirmations vraies.",
            "choix": [
                r"Le dossard $1$ est un nombre premier.",
                r"Le dossard $53$ est un nombre premier.",
                r"Le dossard $33$ est un nombre premier.",
                r"Un nombre premier autre que $2$ est toujours impair.",
                r"$65 = 5 \times 13$, donc $65$ n’est pas premier.",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Le cas de 1** : $1$ n’a qu’un seul diviseur, lui-même : il n’est pas premier (figure).
2. **Les autres dossards** : $33 = 3 \times 11$ et $65 = 5 \times 13$ ne sont pas premiers ; $53$ n’est divisible ni par $2$, ni par $3$, ni par $5$, ni par $7$ : il est premier.
3. **Les nombres pairs** : un nombre pair plus grand que $2$ est divisible par $2$, donc n’est pas premier : tout nombre premier autre que $2$ est impair.

::: resultat
Vraies : $53$ est premier ; un premier autre que $2$ est impair ; $65 = 5 \times 13$ n’est pas premier.
:::

::: attention Erreur fréquente
Compter $1$ parmi les nombres premiers : il faut **exactement deux** diviseurs, et $1$ n’en a qu’un.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Des sacs identiques",
            "partie": _PART,
            "enonce": r"Lina veut répartir les $90$ bouteilles et les $132$ barres dans des sacs identiques, en utilisant tout. Quel est le plus grand nombre de sacs possible ?",
            "choix": [r"$6$ sacs", r"$3$ sacs", r"$12$ sacs", r"$18$ sacs"],
            "bonne": 0,
            "explication": r"""1. **La condition** : le nombre de sacs doit diviser $90$ **et** $132$ : on cherche les diviseurs communs (figure).
2. **Les diviseurs communs** : ceux de $90$ et de $132$ ont en commun $1$ ; $2$ ; $3$ ; $6$ ; $12$ divise $132$ mais pas $90$, et $18$ divise $90$ mais pas $132$.
3. **Le maximum** : $6$ sacs, chacun avec $90 \div 6 = 15$ bouteilles et $132 \div 6 = 22$ barres.

::: resultat
$6$ sacs de $15$ bouteilles et $22$ barres.
:::

::: attention Erreur fréquente
Ne tester qu’un des deux nombres : $12$ divise $132$, mais $90 = 12 \times 7 + 6$ : il resterait $6$ bouteilles.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les coups d’envoi",
            "partie": _PART,
            "enonce": r"Sur le terrain A, un nouveau match commence toutes les $12$ min ; sur le terrain B, toutes les $18$ min. Les deux premiers matchs commencent ensemble à $14$ h. Au bout de combien de minutes deux matchs recommenceront-ils ensemble pour la première fois ?",
            "nature": "nombre",
            "reponses": ["36"],
            "placeholder": "durée en minutes",
            "acceptees": ["36"],
            "refusees": ["30", "216", "6"],
            "explication": r"""1. **Les multiples** : terrain A, $12$ ; $24$ ; $36$ ; $48$… ; terrain B, $18$ ; $36$ ; $54$… minutes après $14$ h (figure).
2. **Le premier multiple commun** : $36$ est le plus petit nombre (non nul) qui est à la fois dans les deux listes.
3. **L’heure** : les coups d’envoi coïncident de nouveau au bout de $36$ min, à $14$ h $36$, puis toutes les $36$ min.

::: resultat
Au bout de $36$ min (à $14$ h $36$).
:::

::: attention Erreur fréquente
Additionner les durées ($12 + 18 = 30$) : $30$ n’est un multiple ni de $12$ ni de $18$ ; un rendez-vous demande un multiple commun.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
