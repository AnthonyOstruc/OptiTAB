# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer et calculer avec des fractions » (CM2, notion 294).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes repartagées, repère de la moitié, partages communs, parts ajoutées ou retirées,
ruban coupé, bassine vidée, avance d'un cycliste, tableaux de méthodes et de calculs).
Vérifications : verif_quiz.py (fractions égales, comparaisons, sommes et différences recalculées en fractions exactes,
ordre unique, appariement unique, éléments des figures relus).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Une quantité, plusieurs écritures",
    "Choisir une comparaison simple",
    "Comparer avec un partage commun",
    "Ajouter et retirer des parts",
    "Des problèmes avec des fractions",
]

_CHAPITRE = {
    "notion": 294,
    "titre": "Comparer et calculer avec des fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : écritures égales et comparaisons
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Repartager des septièmes",
        "partie": _P[0],
        "enonce": r"La bande représente $\dfrac{3}{7}$ de l'unité (figure). Quelle fraction est égale à $\dfrac{3}{7}$ ?",
        "figure": "i1_enonce",
        "choix": [r"$\dfrac{9}{21}$", r"$\dfrac{6}{10}$", r"$\dfrac{9}{7}$", r"$\dfrac{3}{21}$"],
        "bonne": 0,
        "explication": r"""1. **Changer le partage** : on coupe chaque septième en $3$ parts égales : l'unité compte $7 \times 3 = 21$ parts (figure).
2. **Compter les parts prises** : les $3$ septièmes colorés deviennent $3 \times 3 = 9$ vingt-et-unièmes.
3. **Écrire l'égalité** : on a multiplié le numérateur **et** le dénominateur par $3$ : $\dfrac{3}{7} = \dfrac{9}{21}$, la quantité n'a pas changé.

::: resultat
$\dfrac{3}{7} = \dfrac{9}{21}$.
:::

::: attention Erreur fréquente
Ajouter le même nombre en haut et en bas ($\dfrac{3+3}{7+3}$) : cela change la quantité ; il faut **multiplier** les deux nombres par le même nombre.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le repère de la moitié",
        "partie": _P[1],
        "enonce": r"La fraction $\dfrac{7}{15}$ est plus grande que $\dfrac{1}{2}$.",
        "reponse": False,
        "explication": r"""1. **Chercher la moitié du dénominateur** : la moitié de $15$ est $7{,}5$ : une moitié, c'est $7{,}5$ quinzièmes (figure).
2. **Comparer les numérateurs** : $7 < 7{,}5$ : il manque un peu pour atteindre la moitié.
3. **Conclure** : $\dfrac{7}{15} < \dfrac{1}{2}$.

::: resultat
Faux : $\dfrac{7}{15}$ est un peu plus petit que $\dfrac{1}{2}$, car $7$ est plus petit que la moitié de $15$.
:::

::: attention Erreur fréquente
Penser que $7$ est « presque $15$ » ou comparer $7$ et $2$ : on compare le numérateur à la **moitié du dénominateur**.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compléter une égalité",
        "partie": _P[0],
        "enonce": r"Quel numérateur faut-il écrire pour que $\dfrac{4}{9} = \dfrac{\ldots}{36}$ ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16"],
        "refusees": ["31", "4", "144", "27"],
        "placeholder": "numérateur",
        "explication": r"""1. **Trouver le multiplicateur** : $9 \times 4 = 36$ : chaque neuvième est coupé en $4$ parts égales (figure).
2. **Faire de même en haut** : $4 \times 4 = 16$.
3. **Écrire et contrôler** : $\dfrac{4}{9} = \dfrac{16}{36}$ ; les $4$ neuvièmes colorés deviennent bien $16$ petites parts.

::: resultat
Le numérateur est $16$ : $\dfrac{4}{9} = \dfrac{16}{36}$.
:::

::: attention Erreur fréquente
Ajouter $27$ en haut comme en bas ($4 + 27 = 31$) : on ne garde la même quantité qu'en **multipliant** les deux nombres par le même nombre.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des trente-cinquièmes",
        "partie": _P[2],
        "enonce": r"En utilisant des trente-cinquièmes, on trouve que $\dfrac{6}{7}$ est plus grand que $\dfrac{4}{5}$.",
        "reponse": True,
        "explication": r"""1. **Un partage commun** : $35$ est dans la table de $7$ ($7 \times 5$) et dans celle de $5$ ($5 \times 7$) (figure).
2. **Transformer** : $\dfrac{6}{7} = \dfrac{6 \times 5}{7 \times 5} = \dfrac{30}{35}$ et $\dfrac{4}{5} = \dfrac{4 \times 7}{5 \times 7} = \dfrac{28}{35}$.
3. **Comparer des parts de même taille** : $30 > 28$, donc $\dfrac{30}{35} > \dfrac{28}{35}$.

::: resultat
Vrai : $\dfrac{6}{7} = \dfrac{30}{35}$ et $\dfrac{4}{5} = \dfrac{28}{35}$, donc $\dfrac{6}{7} > \dfrac{4}{5}$.
:::

::: attention Erreur fréquente
Changer seulement les dénominateurs ($\dfrac{6}{35}$ et $\dfrac{4}{35}$) : chaque numérateur doit être multiplié par le même nombre que son dénominateur.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La bonne méthode de comparaison",
        "partie": _P[1],
        "enonce": r"Cocher les comparaisons justes.",
        "choix": [r"$\dfrac{8}{11} > \dfrac{6}{11}$",
                  r"$\dfrac{8}{15} > \dfrac{8}{9}$",
                  r"$\dfrac{11}{9} > \dfrac{14}{15}$",
                  r"$\dfrac{5}{11} > \dfrac{1}{2}$",
                  r"$\dfrac{5}{14} < \dfrac{5}{9}$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Même dénominateur, même numérateur** : des onzièmes de même taille, $8$ parts contre $6$ ; avec $8$ parts, les neuvièmes sont plus grands que les quinzièmes ; avec $5$ parts, les neuvièmes sont plus grands que les quatorzièmes (figure).
2. **Le repère $1$** : $\dfrac{11}{9}$ dépasse $1$ ($11 > 9$) et $\dfrac{14}{15}$ n'y arrive pas ($14 < 15$) : $\dfrac{11}{9} > 1 > \dfrac{14}{15}$.
3. **Le repère $\dfrac{1}{2}$** : la moitié de $11$ est $5{,}5$, et $5 < 5{,}5$ : $\dfrac{5}{11} < \dfrac{1}{2}$.

::: resultat
Justes : $\dfrac{8}{11} > \dfrac{6}{11}$ ; $\dfrac{11}{9} > \dfrac{14}{15}$ ; $\dfrac{5}{14} < \dfrac{5}{9}$.
:::

::: attention Erreur fréquente
Croire que $\dfrac{8}{15}$ est plus grand que $\dfrac{8}{9}$ parce que $15 > 9$ : avec le même nombre de parts, ce sont les **plus petits** dénominateurs qui donnent les plus grandes parts.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : ajouter, retirer, résoudre
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des onzièmes",
        "partie": _P[3],
        "enonce": r"$\dfrac{2}{11} + \dfrac{7}{11} = \dfrac{9}{22}$.",
        "reponse": False,
        "explication": r"""1. **Des parts de même taille** : les deux fractions comptent des onzièmes (figure).
2. **Compter les parts** : $2$ onzièmes et $7$ onzièmes font $2 + 7 = 9$ onzièmes.
3. **Garder le dénominateur** : $\dfrac{2}{11} + \dfrac{7}{11} = \dfrac{9}{11}$ ; les parts restent des onzièmes.

::: resultat
Faux : $\dfrac{2}{11} + \dfrac{7}{11} = \dfrac{9}{11}$.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs ($11 + 11 = 22$) : on obtiendrait des parts deux fois plus petites, alors que la somme dépasse chaque terme.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Changer de parts puis calculer",
        "partie": _P[3],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$\dfrac{3}{14} + \dfrac{2}{7}$", r"$\dfrac{11}{15} - \dfrac{1}{5}$", r"$\dfrac{5}{18} + \dfrac{4}{9}$", r"$1 - \dfrac{2}{7}$"],
        "droite": [r"$\dfrac{7}{14}$", r"$\dfrac{8}{15}$", r"$\dfrac{13}{18}$", r"$\dfrac{5}{7}$"],
        "explication": r"""1. **Changer le partage** : un septième fait deux quatorzièmes, un cinquième trois quinzièmes, un neuvième deux dix-huitièmes, et $1 = \dfrac{7}{7}$ (figure).
2. **Calculer avec des parts de même taille** : $\dfrac{3}{14} + \dfrac{4}{14} = \dfrac{7}{14}$ ; $\dfrac{11}{15} - \dfrac{3}{15} = \dfrac{8}{15}$ ; $\dfrac{5}{18} + \dfrac{8}{18} = \dfrac{13}{18}$ ; $\dfrac{7}{7} - \dfrac{2}{7} = \dfrac{5}{7}$.
3. **Contrôler le sens** : chaque somme dépasse ses deux termes, chaque différence est plus petite que le nombre de départ.

::: resultat
$\dfrac{3}{14} + \dfrac{2}{7} = \dfrac{7}{14}$ ; $\dfrac{11}{15} - \dfrac{1}{5} = \dfrac{8}{15}$ ; $\dfrac{5}{18} + \dfrac{4}{9} = \dfrac{13}{18}$ ; $1 - \dfrac{2}{7} = \dfrac{5}{7}$.
:::

::: attention Erreur fréquente
Calculer sans changer le partage ($\dfrac{3}{14} + \dfrac{2}{7}$ n'est pas $\dfrac{5}{14}$) : un septième vaut **deux** quatorzièmes.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le ruban de Mia",
        "partie": _P[4],
        "enonce": r"Mia a un ruban de $\dfrac{13}{14}$ de mètre (figure). Elle en coupe $\dfrac{3}{7}$ de mètre. Quelle longueur lui reste-t-il ? Remettre le raisonnement dans l'ordre.",
        "figure": "j3_enonce",
        "etapes": [
            r"On cherche ce qui reste : c'est une soustraction, $\dfrac{13}{14} - \dfrac{3}{7}.$",
            r"Pour retirer des parts de même taille, on change le partage : $\dfrac{3}{7} = \dfrac{6}{14}.$",
            r"On retire $6$ quatorzièmes : $\dfrac{13}{14} - \dfrac{6}{14} = \dfrac{7}{14}.$",
            r"On regroupe les parts : $\dfrac{7}{14} = \dfrac{1}{2}$ ; il reste un demi-mètre.",
            r"Contrôle : un demi-mètre et les $\dfrac{6}{14}$ coupés redonnent $\dfrac{7}{14} + \dfrac{6}{14} = \dfrac{13}{14}.$",
        ],
        "explication": r"""1. **Choisir l'opération** : on retire une longueur : c'est une soustraction (figure).
2. **Parts de même taille** : $14$ est dans la table de $7$ : $\dfrac{3}{7} = \dfrac{6}{14}$, puis $\dfrac{13}{14} - \dfrac{6}{14} = \dfrac{7}{14}$, soit un demi-mètre.
3. **Contrôler** : reste $+$ retrait $=$ départ : $\dfrac{7}{14} + \dfrac{6}{14} = \dfrac{13}{14}$.

::: resultat
Soustraction, changement de partage, calcul ($\dfrac{7}{14}$), regroupement (un demi-mètre), puis contrôle.
:::

::: attention Erreur fréquente
Soustraire les numérateurs et les dénominateurs ($\dfrac{13-3}{14-7} = \dfrac{10}{7}$) : on trouverait plus d'un mètre, plus que le ruban de départ.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La bassine",
        "partie": _P[4],
        "enonce": r"Une bassine est remplie aux $\dfrac{8}{9}$. On en retire $\dfrac{5}{18}$ de bassine. Il en reste alors plus de la moitié.",
        "reponse": True,
        "explication": r"""1. **Même partage** : $18$ est dans la table de $9$ : $\dfrac{8}{9} = \dfrac{16}{18}$ (figure).
2. **Retirer** : $\dfrac{16}{18} - \dfrac{5}{18} = \dfrac{11}{18}$.
3. **Comparer à la moitié** : la moitié de la bassine, c'est $\dfrac{9}{18}$ ; $11 > 9$, donc $\dfrac{11}{18} > \dfrac{9}{18}$.

::: resultat
Vrai : il reste $\dfrac{11}{18}$ de la bassine, plus que $\dfrac{9}{18}$ (la moitié).
:::

::: attention Erreur fréquente
Retirer sans changer le partage ($8 - 5 = 3$, donc « $\dfrac{3}{9}$ ») : les neuvièmes et les dix-huitièmes n'ont pas la même taille.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "L'avance de Nina",
        "partie": _P[4],
        "enonce": r"Sur le même circuit, Nina a parcouru $\dfrac{5}{7}$ du trajet et Théo $\dfrac{13}{21}$. Quelle fraction du trajet Nina a-t-elle d'avance sur Théo ?",
        "nature": "nombre",
        "reponses": ["2/21"],
        "acceptees": ["2/21"],
        "refusees": ["2/7", "8/14", "2", "15/21"],
        "placeholder": "fraction, par exemple 3/8",
        "explication": r"""1. **Comparer avec des parts de même taille** : $21$ est dans la table de $7$ : $\dfrac{5}{7} = \dfrac{15}{21}$ ; $15 > 13$, Nina est devant (figure).
2. **Calculer l'écart** : $\dfrac{15}{21} - \dfrac{13}{21} = \dfrac{2}{21}$.
3. **Contrôler** : $\dfrac{13}{21} + \dfrac{2}{21} = \dfrac{15}{21}$ : on retrouve l'avancée de Nina.

::: resultat
Nina a $\dfrac{2}{21}$ du trajet d'avance sur Théo.
:::

::: attention Erreur fréquente
Garder des septièmes pour l'écart ($\dfrac{2}{7}$) : la différence $15 - 13 = 2$ compte des **vingt-et-unièmes**.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Écrire autrement et comparer",
        "intro": "Trouver des fractions égales, comparer avec le bon repère (même partage, même numérateur, 1 ou un demi) et avec un partage commun.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Ajouter, retirer et résoudre",
        "intro": "Ajouter et retirer des parts de même taille, changer de partage avant de calculer et résoudre des problèmes en contrôlant la réponse.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
