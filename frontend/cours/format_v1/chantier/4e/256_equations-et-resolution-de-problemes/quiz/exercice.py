# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Équations et résolution de problèmes » (4e, notion 256).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Les deux citernes : A contient 200 L et se vide de 7 L par minute (200 − 7x) ; B contient 20 L et se remplit
de 5 L par minute (20 + 5x). 10 n'est pas solution de 200 − 7x = 20 + 5x (130 et 70) ; ajouter 7x aux deux
membres donne 200 = 20 + 12x ; même volume au bout de 15 min (95 L) ; B double de A au bout de 20 min
(60 L et 120 L) ; une citerne D (50 + 5x) : 20 = 50, aucune solution ; B a 120 L de plus que A :
20 + 5x = (200 − 7x) + 120, x = 25 (25 L et 145 L) ; A vide pour x = 200/7 ≈ 28,6 : entre la 28e et la
29e minute. Toutes les solutions trouvées (15, 20, 25) sont inférieures à 200/7 : le modèle reste valable.
Les quatre parties du cours dans l'ordre.
"""
PARTIES = [
    "Équation, inconnue, solution",
    "Les règles de la balance",
    "Résoudre une équation du premier degré",
    "Mettre un problème en équation",
]
_SOL, _BAL, _RES, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les deux citernes",
    "intro": "Une épreuve en 8 questions : tester une solution, transformer une équation, résoudre, puis mettre des questions en équation et vérifier que la solution a un sens.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""La citerne A d'un jardin contient $200$ litres d'eau ; elle sert à l'arrosage et se vide de $7$ litres par minute. Au même moment, la citerne B contient $20$ litres et se remplit de $5$ litres par minute sous la gouttière.

Au bout de $x$ minutes, la citerne A contient $(200 - 7x)$ litres et la citerne B $(20 + 5x)$ litres.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Tester le nombre 10",
            "partie": _SOL,
            "enonce": r"Les deux citernes contiennent le même volume quand $200 - 7x = 20 + 5x$. Le nombre $10$ est-il solution de cette équation ?",
            "choix": [
                r"Non : le membre de gauche vaut $130$ et le membre de droite $70$.",
                r"Non : le membre de gauche vaut $1\,930$ et le membre de droite $250$.",
                r"Oui, car $10$ minutes est une durée possible.",
                r"On ne peut pas le savoir sans résoudre l'équation.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le membre de gauche** : pour $x = 10$, $200 - 7 \times 10 = 200 - 70 = 130$ (figure).
2. **Le membre de droite, séparément** : $20 + 5 \times 10 = 20 + 50 = 70$.
3. **Comparer** : $130 \neq 70$, donc $10$ n'est pas solution ; au bout de $10$ minutes, les volumes sont différents.

::: resultat
Non : pour $x = 10$, le membre de gauche vaut $130$ et le membre de droite $70$.
:::

::: attention Erreur fréquente
Calculer $(200 - 7) \times 10$ au lieu de $200 - 7 \times 10$ : la multiplication passe avant la soustraction.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une même opération",
            "partie": _BAL,
            "enonce": r"Si l'on ajoute $7x$ aux deux membres de $200 - 7x = 20 + 5x$, on obtient l'équation $200 = 20 + 12x$, qui a les mêmes solutions.",
            "reponse": True,
            "explication": r"""1. **La règle** : ajouter une même expression aux deux membres donne une équation qui a les mêmes solutions (figure).
2. **Membre de gauche** : $200 - 7x + 7x = 200$, les termes en $x$ s'annulent.
3. **Membre de droite** : $20 + 5x + 7x = 20 + 12x$. L'affirmation est vraie.

::: resultat
Vrai : on obtient $200 = 20 + 12x$, qui a les mêmes solutions.
:::

::: attention Erreur fréquente
Ajouter $7x$ d'un seul côté, ou « faire passer » $-7x$ à droite sans changer son signe ($20 - 2x$) : la même opération se fait sur les deux membres.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le même volume",
            "partie": _RES,
            "enonce": r"Résoudre l'équation $200 - 7x = 20 + 5x$. Au bout de combien de minutes les deux citernes contiennent-elles le même volume ?",
            "nature": "nombre",
            "reponses": ["15"],
            "acceptees": ["15", "15,0"],
            "refusees": ["-90", "90", "180"],
            "unite": "min",
            "placeholder": "un nombre de minutes",
            "explication": r"""1. **Regrouper les $x$** : on ajoute $7x$ aux deux membres, d'où $200 = 20 + 12x$ (figure).
2. **Isoler le terme en $x$** : on soustrait $20$ aux deux membres, d'où $180 = 12x$, puis on divise par $12$ : $x = 15$.
3. **Vérifier** : $200 - 7 \times 15 = 95$ et $20 + 5 \times 15 = 95$ ; les deux citernes contiennent alors $95$ litres.

::: resultat
Au bout de $15$ minutes, les deux citernes contiennent le même volume, $95$ litres.
:::

::: attention Erreur fréquente
Déplacer $-7x$ sans changer son signe : $180 = 5x - 7x = -2x$ donnerait $x = -90$, une durée négative absurde.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le double de l'autre",
            "partie": _RES,
            "enonce": r"À quel moment la citerne B contient-elle le double du volume de la citerne A ? On résout $20 + 5x = 2(200 - 7x)$.",
            "choix": [
                r"$x = 20$",
                r"$x = 15$",
                r"$x = \dfrac{95}{3}$",
                r"$x = 380$",
            ],
            "bonne": 0,
            "explication": r"""1. **Développer** : $2(200 - 7x) = 400 - 14x$, d'où $20 + 5x = 400 - 14x$ (figure).
2. **Regrouper et isoler** : on ajoute $14x$, puis on soustrait $20$ : $19x = 380$ ; on divise par $19$ : $x = 20$.
3. **Vérifier** : au bout de $20$ minutes, A contient $200 - 140 = 60$ L et B $20 + 100 = 120$ L, soit le double de $60$.

::: resultat
$x = 20$ : au bout de $20$ minutes, B contient $120$ L, le double des $60$ L de A.
:::

::: attention Erreur fréquente
Ne multiplier que $200$ par $2$ ($400 - 7x$) : on trouverait $12x = 380$ ; le $2$ multiplie chaque terme de la parenthèse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Une troisième citerne",
            "partie": _RES,
            "enonce": r"Une citerne D contient $50$ litres au départ et se remplit, comme B, de $5$ litres par minute. Pour savoir quand B et D contiennent le même volume, on écrit $20 + 5x = 50 + 5x$. Cocher les affirmations vraies.",
            "choix": [
                r"En soustrayant $5x$ aux deux membres, on obtient $20 = 50$.",
                r"La solution est $x = 0$.",
                r"L'équation n'a aucune solution.",
                r"$x = 30$ est solution.",
                r"Les citernes B et D ne contiendront jamais le même volume.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Soustraire $5x$ aux deux membres** : il reste $20 = 50$ (figure).
2. **Lire l'égalité obtenue** : $20 = 50$ est fausse, quel que soit $x$ ; l'équation n'a donc aucune solution, et $x = 30$ n'en est pas une ($170 \neq 200$).
3. **Interpréter** : D a toujours $30$ litres de plus que B, puisqu'elles se remplissent au même rythme.

::: resultat
Vraies : on obtient $20 = 50$ ; l'équation n'a aucune solution ; B et D ne contiendront jamais le même volume.
:::

::: attention Erreur fréquente
Conclure « $x = 0$ » parce que les $x$ ont disparu : on regarde seulement si l'égalité obtenue est vraie ou fausse.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Écrire l'équation",
            "partie": _PB,
            "enonce": r"On cherche au bout de combien de minutes la citerne B contient $120$ litres de plus que la citerne A. Quelle équation traduit ce problème ?",
            "choix": [
                r"$20 + 5x = (200 - 7x) + 120$",
                r"$(20 + 5x) + 120 = 200 - 7x$",
                r"$20 + 5x = 120(200 - 7x)$",
                r"$5x = 7x + 120$",
            ],
            "bonne": 0,
            "explication": r"""1. **L'inconnue et les quantités** : $x$ est la durée en minutes ; A contient $200 - 7x$ litres et B $20 + 5x$ litres (figure).
2. **Traduire la phrase** : « B contient $120$ L de plus que A » signifie : volume de B $=$ volume de A $+ 120$.
3. **Écrire l'équation** : $20 + 5x = (200 - 7x) + 120$.

::: resultat
L'équation est $20 + 5x = (200 - 7x) + 120$.
:::

::: attention Erreur fréquente
Ajouter $120$ au volume de B : $(20 + 5x) + 120 = 200 - 7x$ traduirait « A contient $120$ L de plus que B ».
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Résoudre et vérifier",
            "partie": _PB,
            "enonce": r"Résoudre l'équation $20 + 5x = (200 - 7x) + 120$. Au bout de combien de minutes la citerne B contient-elle $120$ litres de plus que la citerne A ?",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25", "25,0"],
            "refusees": ["5", "300"],
            "unite": "min",
            "placeholder": "un nombre de minutes",
            "explication": r"""1. **Réduire le membre de droite** : $(200 - 7x) + 120 = 320 - 7x$, d'où $20 + 5x = 320 - 7x$ (figure).
2. **Résoudre** : on ajoute $7x$ et on soustrait $20$ : $12x = 300$, puis $x = 300 \div 12 = 25$.
3. **Vérifier avec l'énoncé** : au bout de $25$ minutes, A contient $200 - 175 = 25$ L et B $20 + 125 = 145$ L ; $145 - 25 = 120$.

::: resultat
Au bout de $25$ minutes, la citerne B contient $120$ litres de plus que la citerne A.
:::

::: attention Erreur fréquente
Oublier la dernière division : $12x = 300$ n'est pas la solution, il faut encore diviser par $12$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une solution qui a un sens",
            "partie": _PB,
            "enonce": r"La citerne A est vide quand $200 - 7x = 0$. Que peut-on conclure ?",
            "choix": [
                r"Elle est vide entre la $28^\text{e}$ et la $29^\text{e}$ minute, car $x = \dfrac{200}{7} \approx 28{,}6$.",
                r"Elle est vide au bout de $28$ minutes exactement.",
                r"Elle est vide au bout de $193$ minutes.",
                r"Elle n'est jamais vide, car $x = -\dfrac{200}{7}$ est négatif.",
            ],
            "bonne": 0,
            "explication": r"""1. **Résoudre** : on ajoute $7x$ aux deux membres, d'où $200 = 7x$, puis $x = \dfrac{200}{7}$, valeur exacte (figure).
2. **Donner une valeur approchée** : $\dfrac{200}{7} \approx 28{,}6$ ; ce n'est pas un nombre entier de minutes.
3. **Vérifier avec l'énoncé** : au bout de $28$ minutes, il reste $200 - 196 = 4$ L ; au bout de $29$ minutes, le calcul donnerait $200 - 203 = -3$ L, impossible : la citerne est vide avant.

::: resultat
La citerne A est vide au bout de $\dfrac{200}{7} \approx 28{,}6$ minutes, entre la $28^\text{e}$ et la $29^\text{e}$ minute.
:::

::: attention Erreur fréquente
Arrondir $28{,}6$ à $28$ et dire « exactement » : au bout de $28$ minutes, il reste encore $4$ litres dans la citerne.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
