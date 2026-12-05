# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer des fractions » (CE2, notion 353).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes de même longueur coloriées, parts recoupées en traits épais, règles graduées
de même unité avec les points placés, repère de la moitié en pointillés, tableaux des comparaisons).
Vérifications : verif_quiz.py (chaque comparaison recalculée en fractions exactes ; même dénominateur, même
numérateur ou recoupage reconnus pour chaque paire ; chaque bande et chaque point relus ; pièges recalculés :
grand dénominateur pris pour de grandes parts, numérateurs comparés sur des parts différentes, moitié prise pour
« moins que la moitié »).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les signes",
    "Même dénominateur",
    "Même numérateur",
    "Recouper pour comparer",
    "Sur une graduation",
    "Comparer à la moitié ou à l’unité",
]

_CHAPITRE = {
    "notion": 353,
    "titre": "Comparer des fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : signes, même dénominateur, même numérateur
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire le signe",
        "partie": _P[0],
        "enonce": r"Que signifie l'écriture $\dfrac{6}{7} > \dfrac{3}{7}$ ?",
        "choix": [r"$\dfrac{6}{7}$ est plus grand que $\dfrac{3}{7}$.",
                  r"$\dfrac{6}{7}$ est plus petit que $\dfrac{3}{7}$.",
                  r"$\dfrac{6}{7}$ est égal à $\dfrac{3}{7}$.",
                  r"Le côté ouvert du signe est tourné vers $\dfrac{3}{7}$."],
        "bonne": 0,
        "explication": r"""1. **Le côté ouvert** : le signe $>$ s'ouvre vers $\dfrac{6}{7}$, le plus grand nombre (figure).
2. **Lire de gauche à droite** : « $\dfrac{6}{7}$ est plus grand que $\dfrac{3}{7}$ ».
3. **Vérifier sur les bandes** : $6$ septièmes recouvrent plus que $3$ septièmes de la même bande.

::: resultat
$\dfrac{6}{7} > \dfrac{3}{7}$ se lit : $\dfrac{6}{7}$ est plus grand que $\dfrac{3}{7}$.
:::

::: attention Erreur fréquente
Confondre $<$ et $>$ : la pointe du signe est tournée vers le plus petit nombre.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des parts de même taille",
        "partie": _P[1],
        "enonce": r"Sur des bandes identiques, $\dfrac{5}{8} < \dfrac{7}{8}$ : les huitièmes ont tous la même taille, et $5$ parts sont moins que $7$ parts.",
        "reponse": True,
        "explication": r"""1. **Même dénominateur** : $\dfrac{5}{8}$ et $\dfrac{7}{8}$ comptent des huitièmes, des parts de même taille (figure).
2. **Comparer les numérateurs** : $5 < 7$.
3. **Conclure** : $\dfrac{5}{8} < \dfrac{7}{8}$ ; la bande de $\dfrac{7}{8}$ est la plus coloriée.

::: resultat
Vrai : $\dfrac{5}{8} < \dfrac{7}{8}$.
:::

::: attention Erreur fréquente
Oublier l'unité : on ne compare des fractions que sur des bandes entières de même longueur.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le bon signe et sa raison",
        "partie": _P[1],
        "enonce": r"Les bandes représentent la même unité. Associer chaque paire de fractions au bon signe et à sa raison.",
        "gauche": [r"$\dfrac{4}{6} \;\ldots\; \dfrac{1}{6}$",
                   r"$\dfrac{2}{5} \;\ldots\; \dfrac{2}{8}$",
                   r"$\dfrac{2}{9} \;\ldots\; \dfrac{5}{9}$",
                   r"$\dfrac{4}{9} \;\ldots\; \dfrac{4}{6}$"],
        "droite": [r"$>$ : plus de parts de même taille",
                   r"$>$ : des parts plus grandes",
                   r"$<$ : moins de parts de même taille",
                   r"$<$ : des parts plus petites"],
        "explication": r"""1. **Même dénominateur** : on compare les numérateurs : $4 > 1$, donc $\dfrac{4}{6} > \dfrac{1}{6}$ ; $2 < 5$, donc $\dfrac{2}{9} < \dfrac{5}{9}$ (figure).
2. **Même numérateur, cinquièmes et huitièmes** : un cinquième est plus grand qu'un huitième, donc $\dfrac{2}{5} > \dfrac{2}{8}$.
3. **Même numérateur, neuvièmes et sixièmes** : un neuvième est plus petit qu'un sixième, donc $\dfrac{4}{9} < \dfrac{4}{6}$.

::: resultat
$\dfrac{4}{6} > \dfrac{1}{6}$ : plus de parts ; $\dfrac{2}{5} > \dfrac{2}{8}$ : parts plus grandes ; $\dfrac{2}{9} < \dfrac{5}{9}$ : moins de parts ; $\dfrac{4}{9} < \dfrac{4}{6}$ : parts plus petites.
:::

::: attention Erreur fréquente
Comparer les dénominateurs comme des nombres : $9$ est plus grand que $6$, mais un neuvième est plus petit qu'un sixième.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un grand dénominateur",
        "partie": _P[2],
        "enonce": r"Les bandes représentent la même unité. Tom dit : « $\dfrac{5}{10}$ est plus grand que $\dfrac{5}{6}$, car $10$ est plus grand que $6$. »",
        "reponse": False,
        "explication": r"""1. **Même numérateur** : $5$ parts de chaque côté ; on regarde la taille des parts (figure).
2. **La taille des parts** : $10$ parts dans l'unité au lieu de $6$ : un dixième est plus petit qu'un sixième.
3. **Conclure** : $\dfrac{5}{10} < \dfrac{5}{6}$.

::: resultat
Faux : $\dfrac{5}{10} < \dfrac{5}{6}$, car un dixième est plus petit qu'un sixième.
:::

::: attention Erreur fréquente
Croire qu'un grand dénominateur donne de grandes parts : il donne plus de parts, donc des parts plus petites.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir la bonne règle",
        "partie": _P[2],
        "enonce": r"Les bandes représentent la même unité. Cocher les comparaisons justes.",
        "choix": [r"$\dfrac{6}{9} > \dfrac{5}{9}$",
                  r"$\dfrac{3}{6} < \dfrac{3}{5}$",
                  r"$\dfrac{7}{12} < \dfrac{7}{8}$",
                  r"$\dfrac{4}{7} > \dfrac{4}{5}$",
                  r"$\dfrac{9}{10} < \dfrac{7}{10}$"],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Même dénominateur** : $6 > 5$, donc $\dfrac{6}{9} > \dfrac{5}{9}$ ; $9 > 7$, donc $\dfrac{9}{10} > \dfrac{7}{10}$ (figure).
2. **Même numérateur** : un sixième est plus petit qu'un cinquième, donc $\dfrac{3}{6} < \dfrac{3}{5}$ ; un douzième est plus petit qu'un huitième, donc $\dfrac{7}{12} < \dfrac{7}{8}$.
3. **Même numérateur** : un septième est plus petit qu'un cinquième, donc $\dfrac{4}{7} < \dfrac{4}{5}$.

::: resultat
Justes : $\dfrac{6}{9} > \dfrac{5}{9}$ ; $\dfrac{3}{6} < \dfrac{3}{5}$ ; $\dfrac{7}{12} < \dfrac{7}{8}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{4}{7} > \dfrac{4}{5}$ parce que $7$ est plus grand que $5$ : avec le même numérateur, le plus grand dénominateur donne la plus petite fraction.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : recouper, graduation, moitié et unité
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Plus à droite, plus grand",
        "partie": _P[4],
        "enonce": r"Sur une règle graduée de $0$ à $1$ en cinquièmes, le point placé à $\dfrac{4}{5}$ est à droite du point placé à $\dfrac{2}{5}$ : donc $\dfrac{2}{5} < \dfrac{4}{5}$.",
        "reponse": True,
        "explication": r"""1. **Partir de $0$** : $\dfrac{2}{5}$ est à $2$ graduations de $0$, et $\dfrac{4}{5}$ à $4$ graduations (figure).
2. **Plus à droite** : le point de $\dfrac{4}{5}$ est plus loin de $0$, donc plus à droite.
3. **Conclure** : plus à droite, plus grand : $\dfrac{2}{5} < \dfrac{4}{5}$.

::: resultat
Vrai : $\dfrac{2}{5} < \dfrac{4}{5}$.
:::

::: attention Erreur fréquente
Lire la règle à l'envers : les nombres augmentent toujours vers la droite, en partant de $0$.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'unité comme repère",
        "partie": _P[5],
        "enonce": r"Quelle comparaison est juste ?",
        "choix": [r"$\dfrac{5}{6} < 1$", r"$\dfrac{5}{6} > 1$", r"$\dfrac{5}{6} = 1$", r"$\dfrac{6}{6} < 1$"],
        "bonne": 0,
        "explication": r"""1. **L'unité** : $1$, c'est toute la bande, soit $\dfrac{6}{6}$ (figure).
2. **Compter ce qui manque** : à $\dfrac{5}{6}$, il manque $1$ part pour remplir la bande.
3. **Conclure** : $\dfrac{5}{6} < \dfrac{6}{6}$, donc $\dfrac{5}{6} < 1$.

::: resultat
$\dfrac{5}{6} < 1$ : il manque un sixième pour faire l'unité.
:::

::: attention Erreur fréquente
Croire que $\dfrac{6}{6}$ est plus petit que $1$ : quand le numérateur est égal au dénominateur, la fraction vaut exactement $1$.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Recouper, puis comparer",
        "partie": _P[3],
        "enonce": r"On compare $\dfrac{2}{3}$ et $\dfrac{5}{6}$ sur des bandes identiques. Remettre les étapes dans l'ordre.",
        "etapes": [r"Remarquer que les parts n'ont pas la même taille : des tiers et des sixièmes.",
                   r"Couper chaque tiers en $2$ : $\dfrac{2}{3} = \dfrac{4}{6}.$",
                   r"Comparer les numérateurs des sixièmes : $\dfrac{4}{6} < \dfrac{5}{6}.$",
                   r"Conclure : $\dfrac{2}{3} < \dfrac{5}{6}.$"],
        "explication": r"""1. **Des parts différentes** : des tiers et des sixièmes ne se comparent pas directement (figure).
2. **Recouper** : chaque tiers coupé en $2$ : $3 \times 2 = 6$ parts, dont $2 \times 2 = 4$ coloriées : $\dfrac{2}{3} = \dfrac{4}{6}$.
3. **Comparer** : $\dfrac{4}{6} < \dfrac{5}{6}$, donc $\dfrac{2}{3} < \dfrac{5}{6}$.

::: resultat
Remarquer les parts différentes, recouper les tiers, comparer les sixièmes, puis conclure : $\dfrac{2}{3} < \dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Comparer tout de suite les numérateurs $2$ et $5$ : les parts n'ont pas la même taille, il faut d'abord recouper.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des parts de tailles différentes",
        "partie": _P[3],
        "enonce": r"Nina compare $\dfrac{4}{9}$ et $\dfrac{2}{3}$ sur des bandes identiques. Elle dit : « $4$ est plus grand que $2$, donc $\dfrac{4}{9} > \dfrac{2}{3}$. »",
        "reponse": False,
        "explication": r"""1. **Des parts différentes** : des neuvièmes et des tiers : on ne peut pas comparer seulement $4$ et $2$ (figure).
2. **Recouper** : chaque tiers coupé en $3$ : $\dfrac{2}{3} = \dfrac{6}{9}$.
3. **Comparer** : $\dfrac{4}{9} < \dfrac{6}{9}$, donc $\dfrac{4}{9} < \dfrac{2}{3}$.

::: resultat
Faux : $\dfrac{4}{9} < \dfrac{2}{3}$, car $\dfrac{2}{3} = \dfrac{6}{9}$.
:::

::: attention Erreur fréquente
Comparer les numérateurs alors que les parts n'ont pas la même taille : il faut d'abord recouper.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Moins que la moitié",
        "partie": _P[5],
        "enonce": r"On veut colorier moins de la moitié d'une bande partagée en $10$ parts égales. Combien de dixièmes peut-on colorier au plus ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["5", "9"],
        "placeholder": "nombre",
        "unite": "dixièmes",
        "explication": r"""1. **La moitié en dixièmes** : $10$ parts ; la moitié en contient $5$, soit $\dfrac{5}{10}$ (figure).
2. **Moins que la moitié** : il faut moins de $5$ dixièmes : $4$, $3$, $2$ ou $1$ dixième.
3. **Le plus grand** : $4$ dixièmes, car $\dfrac{4}{10} < \dfrac{5}{10}$.

::: resultat
On peut colorier au plus $4$ dixièmes : $\dfrac{4}{10}$ est moins que la moitié.
:::

::: attention Erreur fréquente
Répondre $5$ : $\dfrac{5}{10}$ est exactement la moitié, pas moins. Répondre $9$, c'est chercher moins que l'unité, pas moins que la moitié.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Signes, mêmes parts, même numérateur",
        "intro": "Lire les signes, comparer des fractions de même dénominateur, puis de même numérateur.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Recouper, graduer, la moitié et l'unité",
        "intro": "Recouper pour comparer, lire une graduation et se repérer à la moitié ou à l'unité.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
