# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer et mesurer des aires » (CM2, notion 302).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (sol à couvrir, carré découpé et recollé, carreaux entiers et demi-carreaux, carreaux de
4 cm², encadrement d'un disque, unités carrées, affiche, rectangle et carré de même périmètre, jardin quadrillé).
Vérifications : verif_quiz.py (aires recalculées par les sommets, carreaux recomptés, encadrement du disque recalculé,
égalités converties selon les unités, appariement unique, ordre des étapes, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Quelle surface faut-il couvrir ?",
    "Choisir une unité et compter",
    "Les unités carrées",
    "L'aire d'un rectangle",
    "Aire et périmètre",
]

_CHAPITRE = {
    "notion": 302,
    "titre": "Comparer et mesurer des aires",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer et compter
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Couvrir un sol",
        "partie": _P[0],
        "enonce": r"Pour poser de la moquette sur tout le sol d'une chambre, quelle grandeur faut-il connaître ?",
        "choix": [r"L'aire du sol de la chambre.",
                  r"Le périmètre de la chambre.",
                  r"La hauteur des murs.",
                  r"La longueur d'un seul mur."],
        "bonne": 0,
        "explication": r"""1. **Ce que fait la moquette** : elle couvre toute la surface du sol (figure).
2. **La grandeur d'une surface** : c'est l'aire ; le périmètre mesure seulement le bord, par exemple pour poser une plinthe.
3. **Écarter les autres** : la hauteur des murs ne concerne pas le sol, et un seul mur ne dit rien de toute la surface.

::: resultat
Il faut connaître l'aire du sol de la chambre.
:::

::: attention Erreur fréquente
Confondre aire et périmètre : le périmètre fait le tour, l'aire remplit l'intérieur.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Découper puis recoller",
        "partie": _P[0],
        "enonce": r"On découpe ce carré en deux triangles le long du pointillé, puis on les recolle autrement, sans trou ni chevauchement. Le grand triangle obtenu a une plus grande aire que le carré.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **Les mêmes morceaux** : le grand triangle est fait exactement des deux triangles du carré (figure).
2. **Sans trou ni chevauchement** : déplacer et tourner des morceaux ne change pas l'aire ; on compte $9$ carreaux dans chaque figure.
3. **Conclure** : le triangle paraît plus grand parce qu'il est plus large, mais il est aussi moins haut.

::: resultat
Faux : le carré et le grand triangle ont la même aire.
:::

::: attention Erreur fréquente
Juger l'aire à l'œil : une figure plus large n'a pas forcément une plus grande aire.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des demi-carreaux",
        "partie": _P[1],
        "enonce": r"Chaque carreau du quadrillage représente $1\ \text{cm}^2$. Quelle est l'aire de la surface coloriée, en $\text{cm}^2$ ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["14", "10"],
        "placeholder": "aire en cm²",
        "explication": r"""1. **Compter les carreaux entiers** : il y en a $10$ (figure).
2. **Réunir les demi-carreaux par deux** : $4$ demi-carreaux font $2$ carreaux.
3. **Additionner** : $10 + 2 = 12\ \text{cm}^2$.

::: resultat
L'aire de la surface est $12\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Compter un demi-carreau comme un carreau entier (on trouverait $14\ \text{cm}^2$) : deux demi-carreaux font un seul carreau.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un carreau de quatre centimètres carrés",
        "partie": _P[1],
        "enonce": r"Une forme couvre exactement $7$ carreaux. Chaque carreau représente $4\ \text{cm}^2$. L'aire de la forme est $28\ \text{cm}^2$.",
        "reponse": True,
        "explication": r"""1. **L'unité est le carreau de $4\ \text{cm}^2$** : chaque carreau contient $4$ petits carrés de $1\ \text{cm}^2$ (figure).
2. **Multiplier** : $7 \times 4 = 28\ \text{cm}^2$.
3. **Contrôler** : on compte $28$ petits carrés de $1\ \text{cm}^2$ sur la figure.

::: resultat
Vrai : l'aire de la forme est $28\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Répondre $7\ \text{cm}^2$ : ce serait juste avec des carreaux de $1\ \text{cm}^2$ ; ici, chaque carreau vaut $4\ \text{cm}^2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrer l'aire d'un étang",
        "partie": _P[1],
        "enonce": r"Sur un plan quadrillé, chaque carreau représente $1$ u. $12$ carreaux sont entièrement à l'intérieur d'un étang rond, et $32$ carreaux suffisent à le recouvrir entièrement. Cocher les affirmations justes.",
        "choix": [r"L'aire de l'étang est plus grande que $12$ u.",
                  r"L'aire de l'étang est plus petite que $32$ u.",
                  r"L'aire de l'étang est exactement $22$ u, le nombre du milieu.",
                  r"L'aire de l'étang est plus grande que $32$ u.",
                  r"Compter les carreaux donne un encadrement, pas une valeur exacte."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Un minimum** : les $12$ carreaux intérieurs ne couvrent qu'une partie de l'étang : l'aire est plus grande que $12$ u (figure).
2. **Un maximum** : les $32$ carreaux recouvrent l'étang et le dépassent : l'aire est plus petite que $32$ u.
3. **Pas de valeur exacte** : l'aire est entre $12$ u et $32$ u ; rien ne prouve qu'elle vaut $22$ u, le nombre du milieu.

::: resultat
Justes : l'aire est plus grande que $12$ u ; elle est plus petite que $32$ u ; on obtient un encadrement, pas une valeur exacte.
:::

::: attention Erreur fréquente
Prendre le nombre du milieu pour l'aire exacte : l'encadrement dit seulement entre quelles valeurs se trouve l'aire.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : unités carrées, rectangle, aire et périmètre
    {
        "id": "d1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Changer d'unité d'aire",
        "partie": _P[2],
        "enonce": r"Associer chaque aire à une écriture égale.",
        "gauche": [r"$5\ \text{dm}^2$", r"$0{,}6\ \text{m}^2$", r"$7\,000\ \text{cm}^2$", r"$2\ \text{m}^2$"],
        "droite": [r"$500\ \text{cm}^2$", r"$60\ \text{dm}^2$", r"$70\ \text{dm}^2$", r"$20\,000\ \text{cm}^2$"],
        "explication": r"""1. **Les relations** : $1\ \text{m}^2 = 100\ \text{dm}^2$ et $1\ \text{dm}^2 = 100\ \text{cm}^2$ : entre deux unités voisines, le facteur est $100$ (figure).
2. **Convertir** : $5\ \text{dm}^2 = 500\ \text{cm}^2$ ; $0{,}6\ \text{m}^2 = 60\ \text{dm}^2$ ; $7\,000\ \text{cm}^2 = 70\ \text{dm}^2$ ; $2\ \text{m}^2 = 20\,000\ \text{cm}^2$.
3. **Contrôler** : $2\ \text{m}^2 = 200\ \text{dm}^2$, et $200 \times 100 = 20\,000$ : deux changements d'unité, deux fois $\times 100$.

::: resultat
$5\ \text{dm}^2$ : $500\ \text{cm}^2$. $0{,}6\ \text{m}^2$ : $60\ \text{dm}^2$. $7\,000\ \text{cm}^2$ : $70\ \text{dm}^2$. $2\ \text{m}^2$ : $20\,000\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Multiplier par $10$ comme pour les longueurs ($5\ \text{dm}^2$ n'est pas $50\ \text{cm}^2$) : pour les aires, le facteur entre unités voisines est $100$.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Cent, pas dix",
        "partie": _P[2],
        "enonce": r"$2{,}3\ \text{dm}^2 = 23\ \text{cm}^2$.",
        "reponse": False,
        "explication": r"""1. **La relation** : $1\ \text{dm}^2 = 100\ \text{cm}^2$, car un carré de $10\ \text{cm}$ de côté contient $10$ rangées de $10$ carrés de $1\ \text{cm}^2$ (figure).
2. **Convertir** : $2{,}3 \times 100 = 230$, donc $2{,}3\ \text{dm}^2 = 230\ \text{cm}^2$.
3. **Comparer** : $230 \neq 23$ : l'égalité proposée est fausse.

::: resultat
Faux : $2{,}3\ \text{dm}^2 = 230\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Multiplier par $10$, comme pour les longueurs : entre le $\text{dm}^2$ et le $\text{cm}^2$, le facteur est $100$.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L'aire d'une affiche, dans l'ordre",
        "partie": _P[3],
        "enonce": r"Une affiche rectangulaire mesure $1{,}3\ \text{m}$ sur $70\ \text{cm}$. Remettre dans l'ordre les étapes du calcul de son aire.",
        "etapes": [r"Repérer les unités : la longueur est en mètres, la largeur en centimètres.",
                   r"Convertir la longueur : $1{,}3\ \text{m} = 130\ \text{cm}.$",
                   r"Multiplier la longueur par la largeur : $130 \times 70 = 9\,100.$",
                   r"Écrire l'unité : l'aire est $9\,100\ \text{cm}^2.$",
                   r"Contrôler : un carré de $1\ \text{m}$ de côté couvre $10\,000\ \text{cm}^2$ ; un peu moins est plausible."],
        "explication": r"""1. **Une seule unité** : les côtés sont en m et en cm ; on convertit : $1{,}3\ \text{m} = 130\ \text{cm}$ (figure).
2. **Longueur × largeur** : $130 \times 70 = 9\,100$, donc l'aire est $9\,100\ \text{cm}^2$.
3. **Contrôler** : un carré de $1\ \text{m}$ de côté couvre $10\,000\ \text{cm}^2$ ; $9\,100\ \text{cm}^2$, un peu moins, est plausible.

::: resultat
Repérer les unités, convertir, multiplier, écrire l'unité, contrôler : l'affiche couvre $9\,100\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Multiplier sans convertir : $1{,}3 \times 70$ ne veut rien dire, car les deux côtés ne sont pas dans la même unité.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Même contour, aires différentes",
        "partie": _P[4],
        "enonce": r"Un rectangle de $10\ \text{cm}$ sur $2\ \text{cm}$ et un carré de $6\ \text{cm}$ de côté ont le même périmètre, mais le carré a une plus grande aire.",
        "reponse": True,
        "explication": r"""1. **Les périmètres** : rectangle, $2 \times 10 + 2 \times 2 = 24\ \text{cm}$ ; carré, $4 \times 6 = 24\ \text{cm}$ (figure).
2. **Les aires** : rectangle, $10 \times 2 = 20\ \text{cm}^2$ ; carré, $6 \times 6 = 36\ \text{cm}^2$.
3. **Comparer** : même contour de $24\ \text{cm}$, mais $36 > 20$ : le carré couvre plus de surface.

::: resultat
Vrai : même périmètre, $24\ \text{cm}$ ; mais $36\ \text{cm}^2$ pour le carré contre $20\ \text{cm}^2$ pour le rectangle.
:::

::: attention Erreur fréquente
Croire qu'un même périmètre donne une même aire : l'aire et le périmètre sont deux grandeurs différentes.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "De l'aire à la clôture",
        "partie": _P[3],
        "enonce": r"Un jardin rectangulaire a une aire de $72\ \text{m}^2$ et une largeur de $6\ \text{m}$. Combien de mètres de clôture faut-il pour en faire tout le tour ?",
        "nature": "nombre",
        "reponses": ["36"],
        "acceptees": ["36"],
        "refusees": ["12", "72", "18"],
        "placeholder": "longueur en mètres",
        "explication": r"""1. **Retrouver la longueur** : $6$ rangées de carrés de $1\ \text{m}^2$ ; $6 \times 12 = 72$, donc la longueur est $12\ \text{m}$ (figure).
2. **Calculer le périmètre** : $2 \times 12 + 2 \times 6 = 36\ \text{m}$.
3. **Contrôler l'unité** : une clôture est une longueur, en m ; l'aire, elle, est en $\text{m}^2$.

::: resultat
Il faut $36\ \text{m}$ de clôture.
:::

::: attention Erreur fréquente
Répondre $12$ (la longueur seule) ou $18$ (une longueur et une largeur) : la clôture fait tout le tour, deux longueurs et deux largeurs.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer et compter des surfaces",
        "intro": "Distinguer l'aire du périmètre, comparer en découpant, compter des carreaux entiers et des demi-carreaux, puis encadrer une surface courbe.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Unités carrées, rectangle, aire et périmètre",
        "intro": "Convertir avec le facteur 100, calculer l'aire d'un rectangle dans une même unité, puis ne pas confondre aire et périmètre.",
        "duree": 7,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
