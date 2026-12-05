# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer, encadrer et arrondir les décimaux » (CM1, notion 320).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de rangs, tableaux d'encadrements et de rangements, grilles de centièmes,
zooms gradués, points placés entre deux entiers).
Vérifications : verif_quiz.py (comparaisons recalculées, encadrements et parties entières recalculés, rangements
contrôlés, nombres intercalés comptés, arrondis recalculés, étapes enchaînées, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Comparer rang par rang",
    "Fractions décimales et rangement",
    "Partie entière et encadrement",
    "Intercaler et lire une graduation",
    "Arrondir à l'entier le plus proche",
]

_CHAPITRE = {
    "notion": 320,
    "titre": "Comparer, encadrer et arrondir les décimaux",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer, ranger, encadrer
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le plus grand nombre",
        "partie": _P[0],
        "enonce": r"Quel est le plus grand de ces nombres ?",
        "choix": [r"$7{,}4$", r"$7{,}38$", r"$7{,}09$", r"$6{,}95$"],
        "bonne": 0,
        "explication": r"""1. **Les parties entières** : $6 < 7$, donc $6{,}95$ est le plus petit, même avec $95$ centièmes (figure).
2. **Les dixièmes** : pour les trois nombres qui ont $7$ unités, on compare les dixièmes : $4 > 3 > 0$.
3. **Conclure** : $7{,}4 = 7{,}40$ et $7{,}40 > 7{,}38 > 7{,}09 > 6{,}95$.

::: resultat
Le plus grand nombre est $7{,}4$.
:::

::: attention Erreur fréquente
Comparer $38$ et $4$ comme des entiers : on compare rang par rang, et $4$ dixièmes dépassent $3$ dixièmes.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Décider aux dixièmes",
        "partie": _P[0],
        "enonce": r"$13{,}2 > 13{,}18$.",
        "reponse": True,
        "explication": r"""1. **Les parties entières** : les deux nombres ont $13$ unités (figure).
2. **Les dixièmes** : $13{,}2$ a $2$ dixièmes et $13{,}18$ en a $1$ : $2 > 1$, on peut décider.
3. **Contrôler en centièmes** : $13{,}2 = 13{,}20$ et $20 > 18$.

::: resultat
Vrai : $13{,}2 > 13{,}18$.
:::

::: attention Erreur fréquente
Croire que $13{,}18$ est plus grand parce qu'il a plus de chiffres : on compare d'abord les dixièmes.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Entre deux entiers",
        "partie": _P[2],
        "enonce": r"Associer chaque nombre à sa place par rapport aux entiers.",
        "gauche": [r"$14{,}06$", r"$\dfrac{93}{10}$", r"$0{,}97$", r"$\dfrac{1500}{100}$"],
        "droite": [r"entre $14$ et $15$", r"entre $9$ et $10$", r"entre $0$ et $1$", r"égal à $15$"],
        "explication": r"""1. **Écrire avec une virgule** : $\dfrac{93}{10} = 9{,}3$ et $\dfrac{1500}{100} = 15$ (figure).
2. **Lire les parties entières** : $14$ pour $14{,}06$ ; $9$ pour $9{,}3$ ; $0$ pour $0{,}97$.
3. **Encadrer** : $14 < 14{,}06 < 15$ ; $9 < 9{,}3 < 10$ ; $0 < 0{,}97 < 1$ ; et $\dfrac{1500}{100}$ vaut exactement $15$.

::: resultat
$14{,}06$ : entre $14$ et $15$ ; $\dfrac{93}{10}$ : entre $9$ et $10$ ; $0{,}97$ : entre $0$ et $1$ ; $\dfrac{1500}{100}$ : égal à $15$.
:::

::: attention Erreur fréquente
Croire que $0{,}97$ est presque $97$ : sa partie entière est $0$, il est plus petit que $1$.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer deux fractions décimales",
        "partie": _P[1],
        "enonce": r"$\dfrac{125}{100} > \dfrac{13}{10}$.",
        "reponse": False,
        "explication": r"""1. **Les mêmes parts** : on écrit les deux fractions en centièmes : $\dfrac{13}{10} = \dfrac{130}{100}$ (figure).
2. **Comparer les numérateurs** : $125 < 130$, donc $\dfrac{125}{100} < \dfrac{130}{100}$.
3. **Contrôler avec la virgule** : $\dfrac{125}{100} = 1{,}25$ et $\dfrac{13}{10} = 1{,}3 = 1{,}30$ ; $1{,}25 < 1{,}30$.

::: resultat
Faux : $\dfrac{125}{100} < \dfrac{13}{10}$.
:::

::: attention Erreur fréquente
Comparer $125$ et $13$ directement : les parts ne sont pas les mêmes, des centièmes d'un côté, des dixièmes de l'autre.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler des rangements",
        "partie": _P[1],
        "enonce": r"Cocher les rangements justes, du plus petit au plus grand.",
        "choix": [r"$8{,}09 < 8{,}9 < 8{,}91$",
                  r"$0{,}7 < 0{,}65 < 0{,}8$",
                  r"$\dfrac{3}{10} < 0{,}31 < \dfrac{4}{10}$",
                  r"$10{,}5 < 10{,}45 < 11$",
                  r"$1{,}99 < 2 < 2{,}01$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Tout écrire en centièmes** : $8{,}09$ ; $8{,}90$ ; $8{,}91$ et $0{,}30$ ; $0{,}31$ ; $0{,}40$ et $1{,}99$ ; $2{,}00$ ; $2{,}01$ (figure).
2. **Les rangements justes** : $809 < 890 < 891$, $30 < 31 < 40$ et $199 < 200 < 201$ centièmes.
3. **Les rangements faux** : $0{,}65 < 0{,}70$, donc $0{,}65$ doit venir avant $0{,}7$ ; $10{,}45 < 10{,}50$, donc $10{,}45$ vient avant $10{,}5$.

::: resultat
Justes : $8{,}09 < 8{,}9 < 8{,}91$ ; $\dfrac{3}{10} < 0{,}31 < \dfrac{4}{10}$ ; $1{,}99 < 2 < 2{,}01$.
:::

::: attention Erreur fréquente
Comparer $0{,}7$ et $0{,}65$ en lisant « $7$ et $65$ » : on écrit $0{,}70$, et $70 > 65$.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : intercaler, arrondir
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux centièmes qui se suivent",
        "partie": _P[3],
        "enonce": r"On peut trouver un nombre qui a au plus deux chiffres après la virgule et qui est strictement compris entre $5{,}91$ et $5{,}92$.",
        "reponse": False,
        "explication": r"""1. **Compter en centièmes** : $5{,}91$, c'est $591$ centièmes, et $5{,}92$, c'est $592$ centièmes (figure).
2. **Chercher entre les deux** : $591$ et $592$ se suivent : aucun nombre entier de centièmes n'est entre eux.
3. **Conclure** : avec au plus deux chiffres après la virgule, aucun nombre ne convient ; il faudrait des millièmes.

::: resultat
Faux : $5{,}91$ et $5{,}92$ sont deux centièmes qui se suivent.
:::

::: attention Erreur fréquente
Proposer $5{,}915$ : ce nombre a trois chiffres après la virgule, ce que la phrase interdit.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Arrondir à l'entier",
        "partie": _P[4],
        "enonce": r"Quel est l'arrondi de $14{,}61$ à l'entier le plus proche ?",
        "choix": [r"$15$", r"$14$", r"$14{,}6$", r"$14{,}7$"],
        "bonne": 0,
        "explication": r"""1. **Encadrer** : $14 < 14{,}61 < 15$ : l'arrondi à l'entier est $14$ ou $15$ (figure).
2. **Regarder le chiffre des dixièmes** : c'est $6$, entre $5$ et $9$ : on prend l'entier suivant.
3. **Contrôler sur la graduation** : $14{,}61 > 14{,}5$, le milieu : le point est plus près de $15$.

::: resultat
L'arrondi de $14{,}61$ à l'entier le plus proche est $15$.
:::

::: attention Erreur fréquente
Répondre $14$, la partie entière : l'arrondi regarde aussi le chiffre des dixièmes.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les étapes d'un arrondi",
        "partie": _P[4],
        "enonce": r"On cherche l'arrondi de $19{,}73$ à l'entier le plus proche. Ranger les étapes dans l'ordre.",
        "etapes": [r"La partie entière de $19{,}73$ est $19.$",
                   r"On encadre : $19 < 19{,}73 < 20.$",
                   r"Le milieu de $19$ et $20$ est $19{,}5$, et $19{,}73 > 19{,}5.$",
                   r"Donc $19{,}73$ est plus près de $20$ que de $19.$",
                   r"L'arrondi à l'entier le plus proche est $20.$"],
        "explication": r"""1. **Partir de la partie entière** : $19$ donne l'entier juste avant le nombre (figure).
2. **Encadrer puis comparer au milieu** : $19 < 19{,}73 < 20$ ; le milieu est $19{,}5$ et $19{,}73$ le dépasse.
3. **Conclure** : $19{,}73$ est plus près de $20$ ; chaque étape utilise la précédente.

::: resultat
Partie entière ; encadrement ; comparaison au milieu ; entier le plus proche ; arrondi : $20$.
:::

::: attention Erreur fréquente
S'arrêter à la partie entière, $19$ : il faut encore regarder de quel côté du milieu se trouve le nombre.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Partie entière ou arrondi",
        "partie": _P[4],
        "enonce": r"$26{,}5$ a pour partie entière $26$, et son arrondi à l'entier le plus proche est $27$.",
        "reponse": True,
        "explication": r"""1. **La partie entière** : c'est le nombre avant la virgule : $26$ (figure).
2. **La position** : $26{,}5$ est pile au milieu entre $26$ et $27$, à $0{,}5$ de chacun.
3. **La règle du milieu** : au milieu, on choisit l'entier supérieur : l'arrondi est $27$.

::: resultat
Vrai : partie entière $26$, arrondi $27$.
:::

::: attention Erreur fréquente
Croire que partie entière et arrondi sont toujours égaux : ici, ils diffèrent de $1$.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compter des nombres intercalés",
        "partie": _P[3],
        "enonce": r"Combien de nombres ayant exactement deux chiffres après la virgule, le dernier différent de $0$, sont strictement compris entre $6{,}7$ et $6{,}8$ ?",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["10", "11", "8"],
        "placeholder": "nombre",
        "explication": r"""1. **Écrire les bornes en centièmes** : $6{,}7 = 6{,}70$ et $6{,}8 = 6{,}80$ (figure).
2. **Lister les nombres** : $6{,}71$ ; $6{,}72$ ; … ; $6{,}79$ : les chiffres des centièmes vont de $1$ à $9$.
3. **Compter** : de $1$ à $9$, il y a $9$ nombres ; $6{,}70$ et $6{,}80$ sont les bornes, ils ne comptent pas.

::: resultat
Il y a $9$ nombres : de $6{,}71$ à $6{,}79$.
:::

::: attention Erreur fréquente
Compter les traits de la graduation, bornes comprises ($11$) : les bornes ne sont pas strictement entre $6{,}7$ et $6{,}8$.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer, ranger, encadrer",
        "intro": "Comparer rang par rang, comparer des fractions décimales, contrôler un rangement, encadrer entre deux entiers.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Intercaler et arrondir",
        "intro": "Intercaler un nombre, lire une graduation, distinguer partie entière et arrondi, arrondir à l'entier.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
