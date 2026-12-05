# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Programmes de construction » (CM2, notion 305).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (programme suivi pas à pas, report au compas, parallèle à l'équerre qui glisse, rayon et
diamètre, milieu et report, lignes et intervalles, rectangle construit, arcs qui ne se coupent pas, instructions
précises ou non, carré incliné sur quadrillage).
Vérifications : verif_quiz.py (dépendances des instructions, figures recalculées par leurs coordonnées : milieux,
angles droits, parallèles, distances au compas, intervalles comptés, calculs refaits, données absentes).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire un programme",
    "Perpendiculaire et parallèle",
    "Milieu, report, cercle",
    "Les figures usuelles",
    "Changer de support",
    "Écrire un programme",
]

_CHAPITRE = {
    "notion": 305,
    "titre": "Programmes de construction",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, tracer, reporter
    {
        "id": "i1",
        "type": "ordre",
        "niveau": "Découverte",
        "theme": "Suivre un programme dans l'ordre",
        "partie": _P[0],
        "enonce": r"Remettre dans l'ordre les instructions de ce programme de construction.",
        "etapes": [r"Tracer le segment $[KL]$ de $8\ \text{cm}.$",
                   r"Placer le milieu $J$ du segment $[KL].$",
                   r"Tracer la droite $d$ perpendiculaire à $(KL)$ passant par $J.$",
                   r"Placer sur $d$ le point $N$, à $3\ \text{cm}$ de $J$, au-dessus de $(KL).$",
                   r"Relier $N$ à $K$ et à $L.$"],
        "explication": r"""1. **Ce qui existe d'abord** : le segment $[KL]$ ne dépend de rien ; son milieu $J$ a besoin de $[KL]$ (figure).
2. **Une instruction à la fois** : la droite $d$ passe par $J$, donc elle vient après $J$ ; $N$ est placé sur $d$, donc après $d$.
3. **Terminer** : on ne peut relier $N$ à $K$ et à $L$ qu'une fois $N$ placé : c'est la dernière instruction.

::: resultat
$[KL]$, puis le milieu $J$, puis la droite $d$, puis le point $N$, puis les segments $[NK]$ et $[NL]$.
:::

::: attention Erreur fréquente
Utiliser un point avant de l'avoir créé, par exemple tracer $d$ « par $J$ » avant d'avoir placé $J$.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reporter une longueur",
        "partie": _P[0],
        "enonce": r"Pour reporter la longueur $RS$ au compas, on pique la pointe en $R$, on ouvre jusqu'à $S$, puis on garde le même écartement pour tracer un arc ailleurs.",
        "reponse": True,
        "explication": r"""1. **Prendre la longueur** : pointe en $R$, mine en $S$ : l'écartement du compas est égal à $RS$ (figure).
2. **La garder** : sans changer l'écartement, on pique en un autre point $U$ et on trace un arc : chaque point de cet arc est à la distance $RS$ de $U$.
3. **Conclure** : c'est bien ainsi que l'on reporte une longueur, sans la mesurer à la règle.

::: resultat
Vrai : reporter une longueur, c'est garder l'écartement $RS$.
:::

::: attention Erreur fréquente
Resserrer ou ouvrir le compas entre la prise de la longueur et le tracé : la longueur reportée n'est plus $RS$.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Tracer une parallèle",
        "partie": _P[1],
        "enonce": r"On veut tracer la droite parallèle à la droite $d$ passant par le point $P$. Quelle méthode convient ?",
        "choix": [r"Aligner un bord de l'équerre sur $d$, fixer la règle contre l'équerre, faire glisser l'équerre sans la tourner jusqu'à $P$, puis tracer le long du même bord.",
                  r"Poser un bord de l'angle droit de l'équerre sur $d$, glisser jusqu'à $P$, puis tracer le long de l'autre bord de l'angle droit.",
                  r"Poser la règle sur $P$ et tracer une droite qui a l'air de ne jamais couper $d$.",
                  r"Aligner l'équerre sur $d$, puis la tourner jusqu'à ce qu'un bord passe par $P$, et tracer."],
        "bonne": 0,
        "explication": r"""1. **Garder la direction** : l'équerre alignée sur $d$ prend sa direction ; la règle fixe l'empêche de tourner pendant qu'elle glisse (figure).
2. **Tracer par $P$** : quand le même bord atteint $P$, on trace : la droite obtenue a la même direction que $d$, elle lui est parallèle.
3. **Écarter les autres méthodes** : l'autre bord de l'angle droit donne la perpendiculaire ; tourner l'équerre change la direction ; tracer à l'œil ne prouve rien.

::: resultat
On fait glisser l'équerre le long de la règle fixe, sans la tourner, jusqu'à $P$, puis on trace le long du même bord.
:::

::: attention Erreur fréquente
Confondre avec la perpendiculaire : le long de l'autre bord de l'angle droit, on obtient une droite qui coupe $d$ à angle droit.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Rayon ou diamètre",
        "partie": _P[2],
        "enonce": r"Pour tracer le cercle de centre $O$ et de diamètre $9\ \text{cm}$, on ouvre le compas de $9\ \text{cm}$.",
        "reponse": False,
        "explication": r"""1. **Le compas trace avec le rayon** : l'écartement du compas est la distance du centre au cercle, c'est-à-dire le rayon (figure).
2. **Du diamètre au rayon** : un diamètre vaut deux rayons : $9 \div 2 = 4{,}5\ \text{cm}$.
3. **Conclure** : on ouvre le compas de $4{,}5\ \text{cm}$ ; avec $9\ \text{cm}$, le cercle serait deux fois trop grand.

::: resultat
Faux : on ouvre le compas de $4{,}5\ \text{cm}$, la longueur du rayon.
:::

::: attention Erreur fréquente
Ouvrir le compas de la longueur du diamètre : le cercle obtenu aurait un diamètre de $18\ \text{cm}$.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Milieu puis report",
        "partie": _P[2],
        "enonce": r"On trace le segment $[GH]$ de $10\ \text{cm}$ et on place son milieu $M$. Avec le compas, on reporte la longueur $GM$ au-delà de $H$, sur la droite $(GH)$ : on obtient le point $T$. Quelle est la longueur $GT$, en centimètres ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["10", "20"],
        "placeholder": "longueur en cm",
        "explication": r"""1. **Le milieu** : $M$ partage $[GH]$ en deux moitiés : $GM = 10 \div 2 = 5\ \text{cm}$ (figure).
2. **Le report** : le compas, ouvert de $G$ à $M$, place $T$ au-delà de $H$, à $5\ \text{cm}$ de $H$.
3. **Additionner** : $GT$ est formé de $[GH]$ et de $[HT]$ : $10 + 5 = 15\ \text{cm}$.

::: resultat
$GT = 15\ \text{cm}$.
:::

::: attention Erreur fréquente
Reporter toute la longueur $GH$ au lieu de $GM$ : on trouverait $20\ \text{cm}$.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : figures, supports, programmes
    {
        "id": "j1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Compter les intervalles",
        "partie": _P[4],
        "enonce": r"Sur un quadrillage à carreaux de $1\ \text{cm}$, un segment est tracé le long d'une ligne. Associer le nombre de lignes du quadrillage qu'il touche, extrémités comprises, à sa longueur.",
        "gauche": [r"Il touche $3$ lignes.", r"Il touche $6$ lignes.", r"Il touche $8$ lignes.", r"Il touche $10$ lignes."],
        "droite": [r"$2\ \text{cm}$", r"$5\ \text{cm}$", r"$7\ \text{cm}$", r"$9\ \text{cm}$"],
        "explication": r"""1. **Compter les intervalles** : entre deux lignes voisines, il y a un carreau de $1\ \text{cm}$ ; la longueur est le nombre d'intervalles (figure).
2. **Une ligne de plus** : les deux extrémités sont sur des lignes, donc il y a toujours une ligne de plus que d'intervalles.
3. **Calculer** : $3 - 1 = 2$ ; $6 - 1 = 5$ ; $8 - 1 = 7$ ; $10 - 1 = 9$.

::: resultat
$3$ lignes : $2\ \text{cm}$. $6$ lignes : $5\ \text{cm}$. $8$ lignes : $7\ \text{cm}$. $10$ lignes : $9\ \text{cm}$.
:::

::: attention Erreur fréquente
Compter les lignes au lieu des intervalles : on trouverait un centimètre de trop.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Construire un rectangle",
        "partie": _P[3],
        "enonce": r"Pour construire le rectangle $RSTU$ de $7\ \text{cm}$ sur $3\ \text{cm}$, on trace $[RS]$ de $7\ \text{cm}$ et les perpendiculaires à $(RS)$ en $R$ et en $S$ ; on place $U$ et $T$ sur ces perpendiculaires, à $3\ \text{cm}$ de $R$ et de $S$, du même côté de $(RS)$ ; on relie $T$ et $U$. Ce programme convient.",
        "reponse": True,
        "explication": r"""1. **Les angles droits** : les perpendiculaires en $R$ et en $S$ donnent deux angles droits (figure).
2. **La largeur** : $U$ et $T$ sont à $3\ \text{cm}$ de $R$ et de $S$, du même côté : $[UT]$ est parallèle à $[RS]$ et mesure aussi $7\ \text{cm}$.
3. **Contrôler** : à l'équerre, les angles en $T$ et en $U$ sont droits eux aussi : $RSTU$ est bien un rectangle de $7\ \text{cm}$ sur $3\ \text{cm}$.

::: resultat
Vrai : ce programme construit le rectangle demandé.
:::

::: attention Erreur fréquente
Oublier « du même côté » : avec $U$ au-dessus de $(RS)$ et $T$ au-dessous, on obtient une figure croisée, pas un rectangle.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des arcs qui ne se coupent pas",
        "partie": _P[3],
        "enonce": r"On peut construire un triangle $DEF$ tel que $DE = 9\ \text{cm}$, $DF = 4\ \text{cm}$ et $EF = 3\ \text{cm}$.",
        "reponse": False,
        "explication": r"""1. **Tracer la base et les arcs** : $[DE]$ de $9\ \text{cm}$, un arc de centre $D$ et de rayon $4\ \text{cm}$, un arc de centre $E$ et de rayon $3\ \text{cm}$ (figure).
2. **Comparer** : les deux arcs couvrent au plus $4 + 3 = 7\ \text{cm}$ de la base, et $7 < 9$ : il reste un trou de $2\ \text{cm}$ entre eux.
3. **Conclure** : aucun point n'est à la fois à $4\ \text{cm}$ de $D$ et à $3\ \text{cm}$ de $E$ : il n'y a pas de sommet $F$, le triangle est impossible.

::: resultat
Faux : $4 + 3 = 7$ et $7 < 9$ : les arcs ne se coupent pas.
:::

::: attention Erreur fréquente
Tracer quand même les côtés « à peu près » : sans point commun aux deux arcs, il n'existe aucun sommet $F$.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Des instructions précises",
        "partie": _P[5],
        "enonce": r"Les points $A$, $B$ et $O$ sont déjà placés. Cocher les instructions qui ne laissent qu'une seule possibilité.",
        "choix": [r"Tracer un cercle de $6\ \text{cm}$.",
                  r"Tracer le cercle de centre $O$ et de rayon $6\ \text{cm}$.",
                  r"Placer un point $C$ à $4\ \text{cm}$ de $A$.",
                  r"Placer le milieu $I$ du segment $[AB]$.",
                  r"Tracer la perpendiculaire à $(AB)$ passant par $A$."],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Le cercle** : « un cercle de $6\ \text{cm}$ » ne dit ni son centre, ni s'il s'agit du rayon ou du diamètre ; avec le centre $O$ et « de rayon », il n'y a qu'un cercle.
2. **Le point $C$** : tous les points du cercle de centre $A$ et de rayon $4\ \text{cm}$ conviennent ; il faut préciser une direction ou un côté (figure).
3. **Milieu et perpendiculaire** : un segment n'a qu'un milieu, et par $A$ ne passe qu'une seule perpendiculaire à $(AB)$.

::: resultat
Justes : le cercle de centre $O$ et de rayon $6\ \text{cm}$ ; le milieu $I$ de $[AB]$ ; la perpendiculaire à $(AB)$ en $A$.
:::

::: attention Erreur fréquente
Croire que « à $4\ \text{cm}$ de $A$ » suffit pour placer $C$ : toutes les positions d'un cercle conviennent.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un carré incliné sur quadrillage",
        "partie": _P[4],
        "enonce": r"Sur ce quadrillage, pour aller de $A$ à $B$, on avance de $3$ carreaux vers la droite et de $1$ carreau vers le haut. Pour placer $D$ et finir le carré $ABCD$ au-dessus de $[AB]$, comment se déplacer à partir de $A$ ?",
        "figure": "j5_enonce",
        "choix": [r"$1$ carreau vers la gauche et $3$ vers le haut",
                  r"$3$ carreaux vers la gauche et $1$ vers le haut",
                  r"$1$ carreau vers la droite et $3$ vers le haut",
                  r"$3$ carreaux vers le haut seulement"],
        "bonne": 0,
        "explication": r"""1. **Tourner le déplacement d'un quart de tour** : « $3$ vers la droite, $1$ vers le haut » devient « $1$ vers la gauche, $3$ vers le haut » : on échange les deux nombres et on change un sens (figure).
2. **Placer $D$, puis $C$** : $D$ est à $1$ carreau à gauche et $3$ carreaux au-dessus de $A$ ; $C$ s'obtient de la même façon à partir de $B$.
3. **Contrôler** : à l'équerre, l'angle en $A$ est droit ; au compas, $AD$ est égal à $AB$.

::: resultat
À partir de $A$ : $1$ carreau vers la gauche et $3$ vers le haut.
:::

::: attention Erreur fréquente
Garder les mêmes nombres dans le même ordre (« $3$ vers la gauche, $1$ vers le haut ») : l'angle en $A$ n'est plus droit.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire un programme, tracer, reporter",
        "intro": "Suivre les instructions dans l'ordre, reporter au compas, tracer une parallèle à l'équerre, puis passer du diamètre au rayon et reporter un milieu.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Figures, supports et programmes précis",
        "intro": "Construire un rectangle et un triangle, compter les intervalles d'un quadrillage, tracer un carré incliné et écrire des instructions précises.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
