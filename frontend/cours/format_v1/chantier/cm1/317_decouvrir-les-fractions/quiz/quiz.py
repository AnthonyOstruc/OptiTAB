# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Découvrir les fractions » (CM1, notion 317).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (disque et bande en parts égales, rectangle en parts de même aire, tableaux, demi-droite
en cinquièmes, billes en tiers, crêpes partagées).
Vérifications : verif_quiz.py (fractions lues sur les figures, parts recomptées et formes comparées, décompositions et
encadrements recalculés, ordre unique, fractions de quantités recalculées, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager une unité en parts égales",
    "Au-delà de 1",
    "Décomposer et recomposer",
    "Encadrer entre deux entiers",
    "Une fraction d'une quantité",
]

_CHAPITRE = {
    "notion": 317,
    "titre": "Découvrir les fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, parts égales, au-delà de 1
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un disque en sixièmes",
        "partie": _P[0],
        "enonce": r"Ce disque est partagé en parts égales (figure). Quelle fraction du disque est colorée ?",
        "figure": "g1_enonce",
        "choix": [r"$\dfrac{4}{6}$", r"$\dfrac{6}{4}$", r"$\dfrac{2}{6}$", r"$\dfrac{4}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Compter les parts de l'unité** : le disque est partagé en $6$ parts égales : c'est le dénominateur (figure).
2. **Compter les parts prises** : $4$ parts sont colorées : c'est le numérateur.
3. **Écrire et lire** : $\dfrac{4}{6}$ se lit « quatre sixièmes » ; les $2$ parts blanches forment les $\dfrac{2}{6}$ restants, et $\dfrac{4}{6} + \dfrac{2}{6} = 1$.

::: resultat
La partie colorée représente $\dfrac{4}{6}$ du disque (quatre sixièmes).
:::

::: attention Erreur fréquente
Comparer les parts colorées aux parts blanches ($\dfrac{4}{2}$) : le dénominateur compte **toutes** les parts du disque, ici $6$.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Même aire, formes différentes",
        "partie": _P[0],
        "enonce": r"Ce rectangle est partagé en trois parts, marquées par les traits épais ; elles n'ont pas toutes la même forme (figure). La part colorée représente un tiers du rectangle.",
        "figure": "g2_enonce",
        "reponse": True,
        "explication": r"""1. **Compter les carreaux de chaque part** : chaque part contient $4$ carreaux (figure).
2. **Comparer les aires** : les trois parts ont la même aire, même si leurs formes sont différentes ; $4 + 4 + 4 = 12$ carreaux.
3. **Conclure** : le rectangle est partagé en $3$ parts de même aire et la part colorée est l'une d'elles : elle vaut $\dfrac{1}{3}$ du rectangle.

::: resultat
Vrai : la part colorée a $4$ carreaux sur $12$ ; c'est un tiers du rectangle.
:::

::: attention Erreur fréquente
Croire que les trois parts doivent avoir la même forme : ce qui compte, c'est la même aire (ici $4$ carreaux chacune).
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des fractions entières",
        "partie": _P[1],
        "enonce": r"Ces fractions sont égales à des nombres entiers. Associer chaque fraction à sa valeur.",
        "gauche": [r"$\dfrac{18}{6}$", r"$\dfrac{20}{5}$", r"$\dfrac{10}{10}$", r"$\dfrac{0}{3}$"],
        "droite": [r"$3$", r"$4$", r"$1$", r"$0$"],
        "explication": r"""1. **Faire des paquets complets** : une unité, c'est $6$ sixièmes ; $18 = 6 \times 3$, donc $\dfrac{18}{6} = 3$ (figure).
2. **Même méthode** : $20 = 5 \times 4$, donc $\dfrac{20}{5} = 4$ ; dans $\dfrac{10}{10}$, le numérateur est égal au dénominateur : c'est $1$.
3. **Aucune part prise** : $\dfrac{0}{3}$ ne prend aucun tiers : $\dfrac{0}{3} = 0$.

::: resultat
$\dfrac{18}{6} = 3$ ; $\dfrac{20}{5} = 4$ ; $\dfrac{10}{10} = 1$ ; $\dfrac{0}{3} = 0$.
:::

::: attention Erreur fréquente
Croire que $\dfrac{0}{3}$ vaut $3$ : le numérateur $0$ dit qu'on ne prend **aucune** part.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Recomposer avec des tiers",
        "partie": _P[2],
        "enonce": r"Malo écrit : $4 + \dfrac{1}{3} = \dfrac{5}{3}$.",
        "reponse": False,
        "explication": r"""1. **Les unités en tiers** : une unité, c'est $3$ tiers ; $4$ unités font $4 \times 3 = 12$ tiers (figure).
2. **Ajouter le tiers** : $12 + 1 = 13$ tiers, donc $4 + \dfrac{1}{3} = \dfrac{13}{3}$.
3. **Contrôler** : $\dfrac{5}{3} = 1 + \dfrac{2}{3}$, c'est moins de $2$ unités ; or $4 + \dfrac{1}{3}$ dépasse $4$.

::: resultat
Faux : $4 + \dfrac{1}{3} = \dfrac{13}{3}$, pas $\dfrac{5}{3}$.
:::

::: attention Erreur fréquente
Ajouter $4$ et $1$ au numérateur : il faut d'abord écrire les $4$ unités en tiers ($12$ tiers) ; le dénominateur ne change pas.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer à 1 et décomposer",
        "partie": _P[1],
        "enonce": r"Cocher les écritures justes.",
        "choix": [r"$\dfrac{19}{6} = 3 + \dfrac{1}{6}$",
                  r"$\dfrac{7}{8} > 1$",
                  r"$\dfrac{10}{3} = 3 + \dfrac{1}{3}$",
                  r"$\dfrac{6}{6} < 1$",
                  r"$\dfrac{13}{8} > 1$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Comparer à $1$** : $7 < 8$, donc $\dfrac{7}{8}$ est plus petit que $1$ ; $13 > 8$, donc $\dfrac{13}{8}$ est plus grand que $1$ (figure).
2. **Le cas égal** : numérateur et dénominateur égaux : $\dfrac{6}{6} = 1$, ni plus petit ni plus grand que $1$.
3. **Décomposer** : $19 = 6 \times 3 + 1$ donne $\dfrac{19}{6} = 3 + \dfrac{1}{6}$ ; $10 = 3 \times 3 + 1$ donne $\dfrac{10}{3} = 3 + \dfrac{1}{3}$.

::: resultat
Justes : $\dfrac{19}{6} = 3 + \dfrac{1}{6}$ ; $\dfrac{10}{3} = 3 + \dfrac{1}{3}$ ; $\dfrac{13}{8} > 1$.
:::

::: attention Erreur fréquente
Se fier à la taille des nombres : $\dfrac{7}{8}$ s'écrit avec de « grands » nombres, mais son numérateur est plus petit que son dénominateur : elle est plus petite que $1$.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : encadrer, une fraction d'une quantité
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une graduation en cinquièmes",
        "partie": _P[3],
        "enonce": r"Sur cette demi-droite graduée régulièrement (figure), le point $A$ repère le nombre $\dfrac{12}{5}$.",
        "figure": "h1_enonce",
        "reponse": True,
        "explication": r"""1. **Compter les intervalles d'une unité** : entre $0$ et $1$, il y a $5$ intervalles égaux : un pas vaut $\dfrac{1}{5}$ (figure).
2. **Compter les pas** : $A$ est $2$ pas après $2$ ; jusqu'à $2$, il y a $2 \times 5 = 10$ pas, donc $10 + 2 = 12$ pas en tout.
3. **Écrire le nombre** : $12$ pas de $\dfrac{1}{5}$ font $\dfrac{12}{5}$, et $\dfrac{12}{5} = 2 + \dfrac{2}{5}$ : donc $2 < \dfrac{12}{5} < 3$.

::: resultat
Vrai : $A$ repère $\dfrac{12}{5} = 2 + \dfrac{2}{5}$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles : entre $0$ et $1$, il y a $6$ traits mais seulement $5$ intervalles ; on lirait des sixièmes.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les deux tiers d'un sac",
        "partie": _P[4],
        "enonce": r"Un sac contient $18$ billes. Les $\dfrac{2}{3}$ de ces billes sont rouges. Combien de billes rouges y a-t-il ?",
        "choix": [r"$12$", r"$6$", r"$9$", r"$27$"],
        "bonne": 0,
        "explication": r"""1. **Faire des tiers** : on partage les $18$ billes en $3$ groupes égaux : $18 \div 3 = 6$ billes par groupe (figure).
2. **Prendre deux tiers** : on prend $2$ groupes : $2 \times 6 = 12$ billes.
3. **Contrôler** : il reste $1$ groupe de $6$ billes, et $12 + 6 = 18$.

::: resultat
Il y a $12$ billes rouges.
:::

::: attention Erreur fréquente
Répondre $6$ : c'est un seul tiers ; les $\dfrac{2}{3}$, ce sont **deux** groupes de $6$ billes.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger grâce aux entiers",
        "partie": _P[3],
        "enonce": r"Ranger ces fractions de la plus petite à la plus grande.",
        "etapes": [r"$\dfrac{9}{10}$", r"$\dfrac{10}{6}$", r"$\dfrac{17}{8}$", r"$\dfrac{7}{2}$", r"$\dfrac{14}{3}$"],
        "explication": r"""1. **Décomposer** : $10 = 6 \times 1 + 4$ ; $17 = 8 \times 2 + 1$ ; $7 = 2 \times 3 + 1$ ; $14 = 3 \times 4 + 2$ ; et $9 < 10$ (figure).
2. **Encadrer** : $0 < \dfrac{9}{10} < 1$ ; $1 < \dfrac{10}{6} < 2$ ; $2 < \dfrac{17}{8} < 3$ ; $3 < \dfrac{7}{2} < 4$ ; $4 < \dfrac{14}{3} < 5$.
3. **Ranger** : chaque fraction est entre deux entiers différents : l'ordre des entiers donne l'ordre des fractions.

::: resultat
$\dfrac{9}{10}$ ; $\dfrac{10}{6}$ ; $\dfrac{17}{8}$ ; $\dfrac{7}{2}$ ; $\dfrac{14}{3}$.
:::

::: attention Erreur fréquente
Ranger d'après les numérateurs seuls : $\dfrac{7}{2}$ a le plus petit numérateur, mais elle vaut plus de $3$.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Partager des crêpes",
        "partie": _P[4],
        "enonce": r"On partage $8$ crêpes identiques entre $3$ enfants, en parts égales. Chaque enfant reçoit $\dfrac{3}{8}$ de crêpe.",
        "reponse": False,
        "explication": r"""1. **Distribuer les crêpes entières** : $8 = 3 \times 2 + 2$ : chaque enfant reçoit $2$ crêpes entières et il en reste $2$ (figure).
2. **Partager le reste** : on coupe chacune des $2$ crêpes restantes en $3$ parts égales : chaque enfant reçoit $2$ tiers, soit $\dfrac{2}{3}$ de crêpe.
3. **La part totale** : $2 + \dfrac{2}{3} = \dfrac{8}{3}$ de crêpe ; contrôle : $3$ enfants reçoivent $3 \times 8 = 24$ tiers, soit $8$ crêpes.

::: resultat
Faux : chaque enfant reçoit $\dfrac{8}{3}$ de crêpe, soit $2 + \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Inverser les nombres ($\dfrac{3}{8}$) : on partage $8$ crêpes entre $3$ enfants, chacun reçoit $\dfrac{8}{3}$ de crêpe, plus de $2$ crêpes.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux dons sur une collection",
        "partie": _P[4],
        "enonce": r"Léo a $40$ images. Il en donne les $\dfrac{2}{5}$ à sa sœur et le quart à son cousin (les deux fractions portent sur les $40$ images). Combien d'images lui reste-t-il ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["26", "24", "30"],
        "placeholder": "nombre",
        "explication": r"""1. **Les deux cinquièmes** : $40 \div 5 = 8$, puis $2 \times 8 = 16$ images pour sa sœur (figure).
2. **Le quart** : $40 \div 4 = 10$ images pour son cousin ; il donne $16 + 10 = 26$ images.
3. **Ce qui reste** : $40 - 26 = 14$ images ; contrôle : $14 + 26 = 40$.

::: resultat
Il reste $14$ images à Léo.
:::

::: attention Erreur fréquente
Répondre $26$ : ce sont les images **données** ; la question demande ce qui reste.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire une fraction, dépasser l'unité",
        "intro": "Lire et écrire une fraction, reconnaître des parts égales, comparer à 1, décomposer et recomposer.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Encadrer, prendre une fraction d'une quantité",
        "intro": "Lire une demi-droite graduée, encadrer et ranger des fractions, partager, calculer une fraction d'une collection.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
