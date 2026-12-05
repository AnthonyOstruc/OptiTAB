# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Aires et angles : comparer » (CM1, notion 324).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (figure découpée et recollée, quadrillages, tableau des demi-carreaux, deux rectangles de
même périmètre, flaque encadrée, angles nommés, équerre posée, quatre angles rangés, pentagone et ses angles droits).
Vérifications : verif_quiz.py (aires et périmètres recalculés, carreaux de la flaque recomptés d'après le dessin,
angles mesurés dans les figures, angles droits du pentagone recalculés, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Comparer des surfaces",
    "Mesurer avec une unité",
    "Encadrer une aire et distinguer le contour",
    "Un angle : sommet, côtés et notation",
    "L'équerre comme repère",
    "Comparer avec un gabarit",
]

_CHAPITRE = {
    "notion": 324,
    "titre": "Aires et angles : comparer",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : des aires
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Découper et recoller",
        "partie": _P[0],
        "enonce": r"On découpe le triangle à gauche du pointillé et on le recolle contre le bord droit de la figure grise, sans trou ni chevauchement : on obtient un rectangle. Que peut-on dire ?",
        "figure": "w1_enonce",
        "choix": [r"Le rectangle a la même aire que la figure grise.",
                  r"Le rectangle a une plus grande aire que la figure grise.",
                  r"Le rectangle a une plus petite aire que la figure grise.",
                  r"On ne peut pas comparer deux figures de formes différentes."],
        "bonne": 0,
        "explication": r"""1. **Suivre le morceau** : le triangle découpé à gauche est recollé à droite ; il change seulement de place (figure).
2. **Rien de perdu, rien d'ajouté** : chaque morceau sert une seule fois, sans trou ni chevauchement.
3. **Contrôler en comptant** : le rectangle a $2$ rangées de $4$ carreaux, $4 + 4 = 8$ ; la figure grise couvre aussi $8$ carreaux.

::: resultat
Le rectangle a la même aire que la figure grise.
:::

::: attention Erreur fréquente
Croire que l'aire change parce que la forme change : découper et recoller sans trou ni chevauchement conserve l'aire.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compter par rangées",
        "partie": _P[1],
        "enonce": r"Une surface est faite de $4$ rangées de $6$ carreaux ; chaque carreau est un carré de $1$ cm de côté. Son aire est de $24$ cm².",
        "reponse": True,
        "explication": r"""1. **Compter par rangées** : $4$ rangées de $6$ carreaux (figure).
2. **Additionner** : $6 + 6 + 6 + 6 = 24$, soit $4 \times 6 = 24$ carreaux.
3. **L'unité** : un carré de $1$ cm de côté a une aire de $1$ cm² ; $24$ carreaux font $24$ cm².

::: resultat
Vrai : l'aire de la surface est de $24$ cm².
:::

::: attention Erreur fréquente
Additionner $6 + 4 = 10$ : il y a $4$ rangées de $6$ carreaux, soit $6 + 6 + 6 + 6$ carreaux.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Carreaux et demi-carreaux",
        "partie": _P[1],
        "enonce": r"Chaque carreau a une aire de $1$ cm². Associer chaque surface à son aire.",
        "gauche": [r"$7$ carreaux et $2$ demi-carreaux", r"$3$ carreaux et $8$ demi-carreaux", r"$10$ demi-carreaux",
                   r"$6$ carreaux et $1$ demi-carreau"],
        "droite": [r"$8$ cm²", r"$7$ cm²", r"$5$ cm²", r"$6{,}5$ cm²"],
        "explication": r"""1. **Deux demis font un carreau** : on regroupe les demi-carreaux deux par deux (figure).
2. **Calculer** : $7 + 2 \div 2 = 8$ ; $3 + 8 \div 2 = 7$ ; $10 \div 2 = 5$ ; $6 + 1 \div 2 = 6{,}5$.
3. **Le demi qui reste seul** : il vaut $0{,}5$ cm², d'où l'écriture à virgule $6{,}5$ cm².

::: resultat
$7$ carreaux et $2$ demi-carreaux : $8$ cm² ; $3$ carreaux et $8$ demi-carreaux : $7$ cm² ; $10$ demi-carreaux : $5$ cm² ; $6$ carreaux et $1$ demi-carreau : $6{,}5$ cm².
:::

::: attention Erreur fréquente
Compter chaque demi-carreau comme un carreau entier ($7 + 2 = 9$) : deux demis ne font qu'un carreau.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Aire et périmètre",
        "partie": _P[2],
        "enonce": r"Sur un quadrillage de carreaux de $1$ cm, un rectangle de $5$ carreaux sur $2$ et un rectangle de $4$ carreaux sur $3$ ont le même périmètre. Ils ont donc la même aire.",
        "reponse": False,
        "explication": r"""1. **Les périmètres** : $5 + 2 + 5 + 2 = 14$ et $4 + 3 + 4 + 3 = 14$ : même contour de $14$ cm (figure).
2. **Les aires** : $5 \times 2 = 10$ et $4 \times 3 = 12$ : $10$ cm² et $12$ cm².
3. **Comparer** : $10 < 12$ : même périmètre, mais pas la même aire.

::: resultat
Faux : les deux périmètres valent $14$ cm, mais les aires valent $10$ cm² et $12$ cm².
:::

::: attention Erreur fréquente
Confondre le contour et la surface : le périmètre se mesure en cm, l'aire en cm², et l'un ne décide pas de l'autre.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrer une aire",
        "partie": _P[2],
        "enonce": r"Sur ce quadrillage, chaque carreau a une aire de $1$ cm² ; $8$ carreaux sont entièrement dans la flaque et $26$ carreaux suffisent à la recouvrir. Cocher les affirmations justes.",
        "figure": "w5_enonce",
        "choix": [r"L'aire de la flaque est d'au moins $8$ cm².",
                  r"L'aire de la flaque vaut exactement $8$ cm².",
                  r"L'aire de la flaque dépasse $26$ cm².",
                  r"L'aire de la flaque est d'au plus $26$ cm².",
                  r"L'aire de la flaque est comprise entre $8$ cm² et $26$ cm²."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Les carreaux dedans** : les $8$ carreaux vert foncé sont entièrement dans la flaque ; son aire est d'au moins $8$ cm² (figure).
2. **Les carreaux qui recouvrent** : avec les carreaux vert clair, $26$ carreaux couvrent toute la flaque ; son aire est d'au plus $26$ cm².
3. **Encadrer** : $8 < 26$ ; l'aire est entre les deux, et elle ne vaut pas exactement $8$ cm², car des morceaux de carreaux du bord sont aussi dans la flaque.

::: resultat
Justes : l'aire de la flaque est d'au moins $8$ cm² ; l'aire de la flaque est d'au plus $26$ cm² ; l'aire de la flaque est comprise entre $8$ cm² et $26$ cm².
:::

::: attention Erreur fréquente
Donner $8$ cm² comme aire exacte : les morceaux de carreaux coupés par le bord de la flaque comptent aussi.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : des angles
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nommer un angle",
        "partie": _P[3],
        "enonce": r"L'angle marqué sur la figure peut se nommer $\widehat{KHG}$.",
        "figure": "x1_enonce",
        "reponse": True,
        "explication": r"""1. **Trouver le sommet** : les deux côtés partent du point $H$ : c'est le sommet (figure).
2. **Lire le nom** : dans $\widehat{KHG}$, la lettre du milieu est $H$ ; $K$ et $G$ sont sur les côtés.
3. **Les autres écritures** : $\widehat{GHK}$ et $\widehat{H}$ désignent le même angle.

::: resultat
Vrai : $\widehat{KHG}$ est un nom de l'angle de sommet $H$.
:::

::: attention Erreur fréquente
Écrire $\widehat{HKG}$ : la lettre du milieu, $K$, devient le sommet, et ce n'est plus le même angle.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aigu, droit ou obtus",
        "partie": _P[4],
        "enonce": r"On pose le coin de l'équerre sur le sommet $J$ et un bord sur un côté de l'angle. Quelle est la nature de l'angle $\widehat{J}$ ?",
        "figure": "x2_enonce",
        "choix": [r"Un angle obtus.",
                  r"Un angle aigu.",
                  r"Un angle droit.",
                  r"On ne peut pas savoir sans mesurer ses côtés."],
        "bonne": 0,
        "explication": r"""1. **Poser l'équerre** : le coin sur $J$, un bord le long du côté horizontal (figure).
2. **Regarder l'autre côté** : il passe à l'extérieur du coin de l'équerre : l'angle est plus ouvert que l'angle droit.
3. **Conclure** : plus ouvert que le coin de l'équerre, c'est un angle obtus ; la longueur des côtés ne compte pas.

::: resultat
L'angle $\widehat{J}$ est obtus.
:::

::: attention Erreur fréquente
Confondre aigu et obtus : un angle aigu reste à l'intérieur du coin de l'équerre, un angle obtus le dépasse.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des angles",
        "partie": _P[5],
        "enonce": r"Ranger les angles $\widehat{f}$, $\widehat{g}$, $\widehat{h}$ et $\widehat{k}$ du moins ouvert au plus ouvert.",
        "figure": "x3_enonce",
        "etapes": [r"$\widehat{f}$", r"$\widehat{h}$", r"$\widehat{g}$", r"$\widehat{k}$"],
        "explication": r"""1. **Comparer au coin de l'équerre** : $\widehat{g}$ est droit, $\widehat{f}$ et $\widehat{h}$ sont aigus, $\widehat{k}$ est obtus (figure).
2. **Départager les deux aigus** : avec un calque, on superpose les sommets et un côté ; l'autre côté de $\widehat{h}$ est plus écarté que celui de $\widehat{f}$.
3. **Ne pas regarder les traits** : les côtés de $\widehat{f}$ sont les plus longs, mais son ouverture est la plus petite.

::: resultat
Du moins ouvert au plus ouvert : $\widehat{f}$ ; $\widehat{h}$ ; $\widehat{g}$ ; $\widehat{k}$.
:::

::: attention Erreur fréquente
Ranger selon la longueur des traits ou selon l'orientation du dessin : seule l'ouverture compte.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les côtés d'un angle",
        "partie": _P[3],
        "enonce": r"Les côtés de l'angle $\widehat{VPQ}$ sont les demi-droites [VP) et [PQ).",
        "reponse": False,
        "explication": r"""1. **Le sommet** : dans $\widehat{VPQ}$, la lettre du milieu est $P$ : le sommet est $P$ (figure).
2. **Les côtés partent du sommet** : ce sont les demi-droites [PV) et [PQ), qui commencent en $P$.
3. **Le piège** : [VP) commence en $V$ ; ce n'est pas un côté de l'angle.

::: resultat
Faux : les côtés de $\widehat{VPQ}$ sont [PV) et [PQ).
:::

::: attention Erreur fréquente
Recopier les lettres dans l'ordre du nom : un côté d'un angle est une demi-droite qui commence toujours au sommet.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compter les angles droits",
        "partie": _P[4],
        "enonce": r"Ce pentagone en forme de maison est dessiné sur un quadrillage. Combien a-t-il d'angles droits ?",
        "figure": "x5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "5", "4"],
        "placeholder": "nombre",
        "explication": r"""1. **Les deux angles du bas** : entre le côté horizontal et les côtés verticaux, le coin de l'équerre s'ajuste : $2$ angles droits (figure).
2. **Le sommet du toit** : les deux côtés du toit suivent les diagonales des carreaux ; le coin de l'équerre s'ajuste aussi : c'est un angle droit tourné.
3. **Les deux derniers angles** : entre un côté vertical et le toit, l'angle dépasse le coin de l'équerre : il est obtus. Total : $2 + 1 = 3$.

::: resultat
Le pentagone a $3$ angles droits.
:::

::: attention Erreur fréquente
Oublier l'angle du sommet parce qu'il est tourné : tourner un angle ne change pas sa nature.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer et mesurer des aires",
        "intro": "Découper et recoller, compter les carreaux et les demi-carreaux, distinguer aire et périmètre, encadrer une aire.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Nommer et comparer des angles",
        "intro": "Nommer un angle et ses côtés, le classer avec l'équerre, ranger des angles, compter les angles droits.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
