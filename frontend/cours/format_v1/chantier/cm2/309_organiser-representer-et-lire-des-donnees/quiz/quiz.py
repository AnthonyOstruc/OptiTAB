# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Organiser, représenter et lire des données » (CM2, notion 309).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (relevé à bâtons, bande de trente réponses, tableau à double entrée, diagrammes en
barres gradués, quatre graphiques types, courbes, disques partagés en quarts et en huitièmes).
Vérifications : verif_quiz.py (bâtons recomptés, moitié, sommes de colonnes, hauteurs des barres = graduations ×
pas, affirmations du choix multiple, points des courbes, ordre des étapes, parts des disques, données absentes
des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "D'une enquête à un tableau",
    "Le tableau à double entrée",
    "Les barres",
    "Points et courbes",
    "Le disque",
    "Choisir un graphique",
]

_CHAPITRE = {
    "notion": 309,
    "titre": "Organiser, représenter et lire des données",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : relevés, tableaux et barres
    {
        "id": "q1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter des bâtons",
        "partie": _P[0],
        "enonce": r"Des élèves ont dit quel fruit ils préfèrent ; chaque réponse est notée par un bâton. Combien d'élèves ont choisi la pomme ?",
        "figure": "q1_enonce",
        "choix": [r"$12$", r"$10$", r"$9$", r"$7$"],
        "bonne": 0,
        "explication": r"""1. **Les paquets** : quatre bâtons barrés par un cinquième font un paquet de $5$ (figure).
2. **La ligne de la pomme** : on y voit deux paquets et deux bâtons seuls.
3. **Le total** : $5 + 5 + 2 = 12$.

::: resultat
$12$ élèves ont choisi la pomme.
:::

::: attention Erreur fréquente
Compter $4$ bâtons par paquet en oubliant celui qui barre : on trouverait $4 + 4 + 2 = 10$.
:::""",
        "figure_corrige": "q1_corrige",
    },
    {
        "id": "q2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La catégorie en tête",
        "partie": _P[0],
        "enonce": r"$30$ élèves ont répondu à une enquête. Le choix arrivé en tête a obtenu $13$ réponses : il a donc été fait par plus de la moitié des élèves.",
        "reponse": False,
        "explication": r"""1. **La moitié** : la moitié de $30$, c'est $30 \div 2 = 15$ (figure).
2. **Comparer** : $13 < 15$.
3. **Conclure** : les $30 - 13 = 17$ autres réponses se partagent entre les autres choix ; ensemble, elles sont plus nombreuses.

::: resultat
Faux : $13$ réponses, c'est moins de la moitié de $30$.
:::

::: attention Erreur fréquente
Croire que le choix en tête a toujours plus de la moitié des réponses : il a seulement plus de réponses que chacun des autres choix.
:::""",
        "figure_corrige": "q2_corrige",
    },
    {
        "id": "q3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une colonne",
        "partie": _P[1],
        "enonce": r"Ce tableau donne la sortie choisie par les élèves de deux classes. Combien d'élèves, en tout, ont choisi le zoo ?",
        "figure": "q3_enonce",
        "nature": "nombre",
        "reponses": ["19"],
        "acceptees": ["19"],
        "refusees": ["11", "27"],
        "placeholder": "nombre d'élèves",
        "explication": r"""1. **Repérer la colonne** : la colonne « zoo » donne, classe par classe, les élèves qui ont choisi le zoo (figure).
2. **Lire les deux cases** : CM1 : $11$ ; CM2 : $8$.
3. **Additionner** : $11 + 8 = 19$.

::: resultat
$19$ élèves ont choisi le zoo.
:::

::: attention Erreur fréquente
Additionner la ligne au lieu de la colonne : $9 + 7 + 11 = 27$, c'est le nombre d'élèves du CM1, pas celui du zoo.
:::""",
        "figure_corrige": "q3_corrige",
    },
    {
        "id": "q4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le pas de l'axe",
        "partie": _P[2],
        "enonce": r"Ce diagramme donne le nombre de visiteurs d'une exposition chaque jour, du lundi au jeudi. La barre du mercredi représente $28$ visiteurs.",
        "figure": "q4_enonce",
        "reponse": True,
        "explication": r"""1. **Le pas** : les nombres vont de $8$ en $8$ et chaque intervalle est coupé en deux : une graduation vaut $8 \div 2 = 4$ (figure).
2. **Compter** : le haut de la barre du mercredi est sur la $7$e graduation.
3. **Calculer** : $7 \times 4 = 28$.

::: resultat
Vrai : la barre du mercredi représente $28$ visiteurs.
:::

::: attention Erreur fréquente
Croire qu'une graduation vaut $1$, ou $8$ comme les nombres écrits : on cherche d'abord le pas, avant de compter.
:::""",
        "figure_corrige": "q4_corrige",
    },
    {
        "id": "q5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire et comparer des barres",
        "partie": _P[2],
        "enonce": r"Ce diagramme donne le nombre de crêpes vendues par trois stands. Quelles affirmations sont justes ?",
        "figure": "q5_enonce",
        "choix": [
            r"Le stand C a vendu $10$ crêpes de plus que le stand A.",
            r"Les trois stands ont vendu $100$ crêpes en tout.",
            r"Le stand A a vendu plus de la moitié des crêpes.",
            r"La barre du stand B s'arrête à la $4$e graduation.",
            r"Le stand C a vendu $9$ crêpes.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le pas et les valeurs** : une graduation vaut $5$ ; on lit A : $35$, B : $20$, C : $45$ (figure).
2. **Comparer et additionner** : $45 - 35 = 10$ ; $35 + 20 + 45 = 100$, dont la moitié est $100 \div 2 = 50$, et $35 < 50$.
3. **Les graduations** : B s'arrête à la $4$e graduation, car $20 \div 5 = 4$ ; C s'arrête à la $9$e, qui vaut $9 \times 5 = 45$ crêpes.

::: resultat
Justes : C a vendu $10$ crêpes de plus que A ; $100$ crêpes en tout ; la barre de B s'arrête à la $4$e graduation.
:::

::: attention Erreur fréquente
Prendre le nombre de graduations pour le nombre de crêpes, comme « $9$ crêpes » pour le stand C : il faut multiplier par le pas.
:::""",
        "figure_corrige": "q5_corrige",
    },
    # ================================================================ quiz 2 : courbes, disques, choix du graphique
    {
        "id": "r1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Le bon graphique",
        "partie": _P[5],
        "enonce": r"Associer chaque situation au graphique le mieux adapté.",
        "gauche": [
            r"La température d'une eau qu'on chauffe, minute par minute",
            r"Les livres lus par quatre élèves, pour les comparer",
            r"La part de chaque dépense dans le budget d'une fête",
            r"Les sorties choisies par deux classes, classe par classe",
        ],
        "droite": [r"Une courbe", r"Des barres", r"Un disque", r"Un tableau à double entrée"],
        "explication": r"""1. **Une évolution** : une mesure qui change au fil des minutes se suit sur une courbe (figure).
2. **Comparer ou partager** : des barres comparent des quantités ; un disque montre les parts d'un tout.
3. **Deux critères** : la sortie et la classe se croisent dans un tableau à double entrée.

::: resultat
Température : une courbe. Livres lus : des barres. Budget : un disque. Sorties de deux classes : un tableau à double entrée.
:::

::: attention Erreur fréquente
Choisir un disque pour comparer des quantités qui ne forment pas un tout : le disque sert à montrer les parts d'un total.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire deux points",
        "partie": _P[3],
        "enonce": r"Cette courbe donne la masse d'un chiot, mois après mois. Entre le mois $1$ et le mois $3$, le chiot a pris $5$ kg.",
        "figure": "r2_enonce",
        "reponse": True,
        "explication": r"""1. **Le mois $1$** : on monte de $1$ jusqu'au point, puis on va vers l'axe des masses : $3$ kg (figure).
2. **Le mois $3$** : de la même façon, on lit $8$ kg.
3. **Calculer** : $8 - 3 = 5$.

::: resultat
Vrai : le chiot a pris $5$ kg entre le mois $1$ et le mois $3$.
:::

::: attention Erreur fréquente
Lire $8$ kg au mois $3$ et dire que le chiot a pris $8$ kg : il faut enlever la masse du départ.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer une courbe",
        "partie": _P[3],
        "enonce": r"Une journée, on a relevé $9$ °C à $8$ h, $15$ °C à $11$ h, $19$ °C à $14$ h et $13$ °C à $17$ h. Remettre dans l'ordre les étapes pour tracer la courbe de ces températures.",
        "etapes": [
            r"Tracer deux axes : les heures à l'horizontale, les températures à la verticale.",
            r"Graduer chaque axe avec un pas régulier.",
            r"Placer un point pour chaque relevé, par exemple au-dessus de $14$ h et en face de $19$ °C.",
            r"Relier les points dans l'ordre des heures.",
            r"Lire la courbe : la température monte jusqu'à $14$ h, puis baisse.",
        ],
        "explication": r"""1. **Le cadre d'abord** : on trace les deux axes, puis on les gradue avec un pas régulier (figure).
2. **Les points** : chaque relevé donne un point, au-dessus de son heure et en face de sa température.
3. **Relier puis lire** : on relie les points de gauche à droite ; $9$, $15$ et $19$ montent, puis $13$ redescend.

::: resultat
Axes, graduations, points, tracé, lecture.
:::

::: attention Erreur fréquente
Placer les points avant d'avoir gradué les axes : sans pas régulier, la courbe ne montre pas la vraie évolution.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le quart d'un disque",
        "partie": _P[4],
        "enonce": r"Un disque représente les $64$ élèves d'une école. Le quart de ce disque représente $32$ élèves.",
        "reponse": False,
        "explication": r"""1. **Un quart** : le disque est partagé en $4$ parts égales (figure).
2. **Calculer une part** : $64 \div 4 = 16$.
3. **Comparer** : $32$ élèves, c'est la moitié du disque, car $64 \div 2 = 32$.

::: resultat
Faux : le quart du disque représente $16$ élèves.
:::

::: attention Erreur fréquente
Confondre le quart et la moitié : pour le quart, on divise le total par $4$, pas par $2$.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des parts aux effectifs",
        "partie": _P[4],
        "enonce": r"Ce disque, partagé en $8$ parts égales, montre l'activité choisie par les $56$ élèves d'un club. Combien d'élèves ont choisi le judo ?",
        "figure": "r5_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["7", "3"],
        "placeholder": "nombre d'élèves",
        "explication": r"""1. **Une part** : $56 \div 8 = 7$ : une part représente $7$ élèves (figure).
2. **Les parts du judo** : le judo occupe $3$ parts.
3. **Calculer** : $3 \times 7 = 21$.

::: resultat
$21$ élèves ont choisi le judo.
:::

::: attention Erreur fréquente
Répondre $3$, le nombre de parts, ou $7$, une seule part : il faut multiplier le nombre de parts par la valeur d'une part.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Relevés, tableaux et barres",
        "intro": "Compter des réponses, lire un tableau à double entrée, trouver le pas d'un diagramme en barres et comparer.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("q1", "q2", "q3", "q4", "q5")],
    },
    {
        "titre": "Courbes, disques et choix du graphique",
        "intro": "Lire et tracer une courbe, passer des parts d'un disque aux effectifs, choisir le graphique adapté.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
