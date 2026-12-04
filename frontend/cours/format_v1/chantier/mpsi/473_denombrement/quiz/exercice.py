# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Dénombrement » (MPSI, 473).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
L'ensemble E = {1, 2, …, 9} : réunion de deux parties, applications de E dans {0, 1}, parties à 3 éléments de
somme paire, listes et parties, application A ↦ |A| (surjective, pas injective), passage au complémentaire et
pièges du double comptage, classement selon le plus grand élément, cardinaux et parties.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Ensembles finis et cardinal",
    "Applications et parties d’un ensemble fini",
    "Listes et combinaisons",
    "Méthodes de dénombrement",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : compter dans l'ensemble des entiers de 1 à 9",
    "intro": "Une épreuve en 8 questions : réunion et complémentaire, applications, listes et parties, application qui associe à une partie son cardinal, passage au complémentaire, pièges du double comptage, classement selon le plus grand élément.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV],
    "contexte": r"""On note $E = \{1, 2, \dots, 9\}$. Parmi ses éléments, $4$ sont pairs ($2$, $4$, $6$, $8$) et $5$ sont impairs ($1$, $3$, $5$, $7$, $9$).

L'épreuve compte des parties de $E$, des listes d'éléments de $E$ et des applications liées à $E$ : chaque question demande de choisir le bon modèle et de vérifier que chaque objet est compté une seule fois.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Cardinal d'une réunion",
            "partie": _I,
            "enonce": r"Combien d'éléments de $E$ sont pairs ou multiples de $3$ ?",
            "choix": [r"$6$", r"$7$", r"$5$", r"$3$"],
            "bonne": 0,
            "explication": r"""1. **Les deux parties** : $A = \{2, 4, 6, 8\}$ (les pairs) et $B = \{3, 6, 9\}$ (les multiples de $3$), donc $|A| = 4$ et $|B| = 3$.
2. **L'intersection** : $A \cap B = \{6\}$, seul multiple de $6$ dans $E$, d'où $|A \cap B| = 1$ (figure).
3. **La formule** : $|A \cup B| = |A| + |B| - |A \cap B| = 4 + 3 - 1 = 6$ ; on retrouve $A \cup B = \{2, 3, 4, 6, 8, 9\}$.

::: resultat
$6$ éléments de $E$ sont pairs ou multiples de $3$.
:::

::: attention Erreur fréquente
Additionner $4 + 3 = 7$ : l'élément $6$, à la fois pair et multiple de $3$, serait compté deux fois.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Nombre d'applications",
            "partie": _II,
            "enonce": r"Il y a $9^2 = 81$ applications de $E$ dans $\{0, 1\}$.",
            "reponse": False,
            "explication": r"""1. **Construire une application** : on choisit l'image de $1$ ($2$ possibilités), puis celle de $2$ ($2$ possibilités), …, puis celle de $9$ ($2$ possibilités) (figure).
2. **Principe multiplicatif** : deux suites de choix différentes donnent deux applications différentes, d'où $2^9 = 512$ applications ; c'est aussi le nombre de parties de $E$, via les indicatrices.
3. **D'où vient $9^2$** : c'est le nombre d'applications de $\{0, 1\}$ (cardinal $2$) dans $E$ (cardinal $9$), l'autre sens.

::: resultat
Faux : il y a $2^9 = 512$ applications de $E$ dans $\{0, 1\}$.
:::

::: attention Erreur fréquente
Inverser l'exposant : il y a $n^p$ applications d'un ensemble à $p$ éléments **dans** un ensemble à $n$ éléments ; l'exposant est le cardinal de l'ensemble de départ.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Découper en cas",
            "partie": _III,
            "enonce": r"Combien de parties de $E$ à $3$ éléments ont une somme paire ?",
            "nature": "nombre",
            "reponses": ["44"],
            "acceptees": ["44"],
            "refusees": ["84", "40", "42"],
            "tolerance": 0,
            "placeholder": "nombre",
            "explication": r"""1. **Le critère** : la somme de trois entiers est paire si et seulement si le nombre d'impairs parmi eux est pair, c'est-à-dire $0$ ou $2$.
2. **Les deux cas** (principe additif) : $0$ impair, $3$ pairs parmi $4$ : $\binom{4}{3} = 4$ parties ; $2$ impairs parmi $5$, puis $1$ pair parmi $4$ : $\binom{5}{2} \times 4 = 40$ parties (figure).
3. **Total** : $4 + 40 = 44$ ; contrôle : les deux autres cas donnent $5 \times \binom{4}{2} = 30$ et $\binom{5}{3} = 10$, et $44 + 30 + 10 = 84 = \binom{9}{3}$.

::: resultat
$44$ parties de $E$ à $3$ éléments ont une somme paire.
:::

::: attention Erreur fréquente
Oublier le cas « trois pairs » : on ne trouve que $40$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Listes et parties",
            "partie": _III,
            "enonce": r"Associer chaque ensemble à son cardinal.",
            "gauche": [
                r"les listes de $3$ éléments de $E$",
                r"les listes de $3$ éléments distincts de $E$",
                r"les parties de $E$ à $3$ éléments",
                r"les parties de $E$",
            ],
            "droite": [r"$729$", r"$504$", r"$84$", r"$512$"],
            "explication": r"""1. **Listes** : l'ordre compte et les répétitions sont permises : $9^3 = 729$ ; sans répétition, on choisit $9$, puis $8$, puis $7$ termes possibles : $9 \times 8 \times 7 = 504$.
2. **Parties à $3$ éléments** : chaque partie correspond à $3! = 6$ listes d'éléments distincts (principe des bergers) : $\frac{504}{6} = 84 = \binom{9}{3}$ (figure).
3. **Toutes les parties** : $2^9 = 512$, une décision « je garde / je ne garde pas » par élément.

::: resultat
Listes : $729$ ; listes d'éléments distincts : $504$ ; parties à $3$ éléments : $84$ ; parties : $512$.
:::

::: attention Erreur fréquente
Confondre $9^3 = 729$ et $2^9 = 512$ : le premier compte des listes de longueur $3$, le second des parties de toutes tailles.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Injective ou surjective",
            "partie": _II,
            "enonce": r"On note $g$ l'application de $\mathcal{P}(E)$ dans $\{0, 1, \dots, 9\}$ qui à une partie $A$ associe son cardinal $|A|$. Que peut-on dire de $g$ ?",
            "choix": [
                r"Elle est surjective, mais pas injective.",
                r"Elle est injective, mais pas surjective.",
                r"Elle est bijective.",
                r"Elle n'est ni injective ni surjective.",
            ],
            "bonne": 0,
            "explication": r"""1. **Surjective** : pour tout $k \in \{0, \dots, 9\}$, la partie $\{1, \dots, k\}$ (vide si $k = 0$) a $k$ éléments.
2. **Pas injective** : $\mathcal{P}(E)$ a $512$ éléments et l'ensemble d'arrivée $10$ ; comme $512 \gt 10$, deux parties au moins ont le même cardinal (principe des tiroirs), par exemple $\{1\}$ et $\{2\}$.
3. **Les antécédents** : $k$ a exactement $\binom{9}{k}$ antécédents, de $1$ à $126$, et leur somme vaut $2^9 = 512$ (figure).

::: resultat
$g$ est surjective, mais pas injective.
:::

::: attention Erreur fréquente
Croire qu'une application surjective entre ensembles finis est bijective : ce n'est vrai que si les deux ensembles ont le même cardinal, ici $512$ et $10$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Complémentaire et double comptage",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Il y a $2^9 - 2^5 = 480$ parties de $E$ qui contiennent au moins un nombre pair.",
                r"Il y a $4 \times \dbinom{8}{2}$ parties de $E$ à $3$ éléments qui contiennent au moins un nombre pair.",
                r"Il y a $9^3 - 8^3$ listes de $3$ éléments de $E$ dans lesquelles $9$ figure au moins une fois.",
                r"Il y a $\dbinom{9}{3}\dbinom{6}{3} = 1680$ façons de partager $E$ en trois parties à $3$ éléments.",
                r"Il y a $2^7$ parties de $E$ qui contiennent $1$ et $2$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Passer au complémentaire** : les parties sans nombre pair sont les $2^5 = 32$ parties de $\{1, 3, 5, 7, 9\}$, d'où $512 - 32 = 480$ ; les listes sans $9$ sont les $8^3$ listes de $\{1, \dots, 8\}$, d'où $9^3 - 8^3 = 217$. Pour contenir $1$ et $2$, on décide seulement du sort des $7$ autres éléments : $2^7 = 128$.
2. **Un choix qui se recouvre** : « un pair, puis $2$ éléments parmi les $8$ autres » obtient deux fois une partie à deux pairs, et trois fois $\{2, 4, 6\}$ ; on trouve $112$ au lieu de $\binom{9}{3} - \binom{5}{3} = 84 - 10 = 74$ (figure).
3. **Un ordre qui n'existe pas** : $\binom{9}{3}\binom{6}{3} = 1680$ compte des partages **numérotés** ; chaque partage en trois parties est obtenu $3! = 6$ fois, d'où $\frac{1680}{6} = 280$.

::: resultat
Justes : $480$ parties avec au moins un pair ; $9^3 - 8^3$ listes où $9$ figure ; $2^7$ parties contenant $1$ et $2$.
:::

::: attention Erreur fréquente
Compter « au moins un » en imposant d'abord un élément : un objet qui contient plusieurs éléments convenables est alors compté plusieurs fois. On passe au complémentaire.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Classer selon le plus grand élément",
            "partie": _IV,
            "enonce": r"On classe les parties de $E$ à $4$ éléments selon leur plus grand élément $m$. Combien de ces parties vérifient $m \le 7$ ?",
            "nature": "nombre",
            "reponses": ["35"],
            "acceptees": ["35"],
            "refusees": ["126", "20", "56"],
            "tolerance": 0,
            "placeholder": "nombre",
            "explication": r"""1. **Classer selon $m$** : une partie de plus grand élément $m$ s'obtient, de façon unique, en ajoutant $m$ à une partie à $3$ éléments de $\{1, \dots, m - 1\}$ : il y en a $\binom{m-1}{3}$, et $m \ge 4$.
2. **Additionner les cas** $m = 4, 5, 6, 7$ : $\binom{3}{3} + \binom{4}{3} + \binom{5}{3} + \binom{6}{3} = 1 + 4 + 10 + 20 = 35$ (figure).
3. **Contrôle direct** : $m \le 7$ signifie que la partie est incluse dans $\{1, \dots, 7\}$, d'où $\binom{7}{4} = 35$ ; les deux décomptes s'accordent.

::: resultat
$35$ parties de $E$ à $4$ éléments ont un plus grand élément au plus égal à $7$.
:::

::: attention Erreur fréquente
Ne compter que le cas $m = 7$ : on trouve $20$ et l'on oublie les parties dont le plus grand élément vaut $4$, $5$ ou $6$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Cardinaux et parties",
            "partie": _I,
            "enonce": r"Soient $A$ et $B$ deux parties de $E$. Cocher les affirmations vraies.",
            "choix": [
                r"Si $|A| = 9$, alors $A = E$.",
                r"On a toujours $|A \setminus B| = |A| - |B|$.",
                r"$|E \times E| = 81$, et $\mathcal{P}(E \times E)$ a $2^{81}$ éléments.",
                r"Il existe une partie $A$ de $E$ telle que $|A| + |E \setminus A| = 10$.",
                r"Si $|A| = 6$ et $|B| = 5$, alors $A \cap B$ contient au moins deux éléments.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Cas d'égalité et complémentaire** : $A \subset E$ et $|A| = |E|$ donnent $A = E$ ; et $A$, $E \setminus A$ forment une réunion disjointe égale à $E$, donc $|A| + |E \setminus A| = 9$ toujours, jamais $10$.
2. **Différence et produit** : $|A \setminus B| = |A| - |A \cap B|$, qui ne vaut $|A| - |B|$ que si $B \subset A$ (avec $A = \{1\}$, $B = \{2\}$ : $1 \ne 0$) ; $|E \times E| = 9 \times 9 = 81$, et un ensemble à $81$ éléments a $2^{81}$ parties.
3. **Réunion** : $|A \cup B| \le 9$, donc $|A \cap B| = |A| + |B| - |A \cup B| \ge 6 + 5 - 9 = 2$ (figure).

::: resultat
Justes : $|A| = 9$ entraîne $A = E$ ; $|E \times E| = 81$ et $2^{81}$ parties ; $|A| = 6$ et $|B| = 5$ entraînent $|A \cap B| \ge 2$.
:::

::: attention Erreur fréquente
Appliquer $|A \setminus B| = |A| - |B|$ sans vérifier $B \subset A$ : on peut obtenir un « cardinal » négatif.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
