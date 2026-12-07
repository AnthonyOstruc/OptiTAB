# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Parallélogrammes et aires » (5e, notion 276).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le cerf-volant d'Inès (figure) : toile PQRS, diagonales [PR] et [QS] perpendiculaires, de même milieu O ;
PR = 96 cm, QS = 40 cm, côtés de 52 cm (48² + 20² = 52²). OP = 48 cm ; parallélogramme (diagonales de même
milieu) ; construction de S ; losange mais pas carré ; aire 2 × 96 × 20 ÷ 2 = 1 920 cm² = 0,192 m² ; disque
peint de rayon 6 cm : reste 1 920 − 36π ≈ 1 806,9 cm² ; galon 208 cm, baguettes 136 cm, bord du disque ≈ 37,7 cm.
Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le parallélogramme et ses propriétés",
    "Démontrer qu'un quadrilatère est un parallélogramme",
    "Construire un parallélogramme",
    "Rectangle, losange et carré",
    "Aires et longueurs",
]
_PRO, _DEM, _CON, _PAR, _AIR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le cerf-volant d’Inès",
    "intro": "Une épreuve en 8 questions : utiliser les propriétés du parallélogramme, démontrer, construire, reconnaître un losange, puis calculer des aires et des longueurs.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Inès fabrique un cerf-volant. Sa toile est le quadrilatère $PQRS$ (figure) : ses diagonales $[PR]$ et $[QS]$ sont perpendiculaires et se coupent en $O$, qui est le milieu de chacune d’elles. On a $PR = 96$ cm et $QS = 40$ cm, et les quatre côtés de la toile mesurent $52$ cm.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La demi-diagonale",
            "partie": _PRO,
            "enonce": r"Combien mesure le segment $[OP]$ ?",
            "choix": [r"$48$ cm", r"$96$ cm", r"$24$ cm", r"$20$ cm"],
            "bonne": 0,
            "explication": r"""1. **La donnée** : $O$ est le milieu de la diagonale $[PR]$, qui mesure $96$ cm (figure).
2. **Partager en deux** : $OP = OR = 96 \div 2$.
3. **Calculer** : on obtient $OP = 48$ cm.

::: resultat
$OP = 48$ cm.
:::

::: attention Erreur fréquente
Prendre la moitié de l’autre diagonale : $40 \div 2 = 20$ cm, c’est $OQ$ ; le point $P$ est une extrémité de $[PR]$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La démonstration de Yanis",
            "partie": _DEM,
            "enonce": r"Yanis affirme : « La toile $PQRS$ est un parallélogramme, car ses diagonales ont le même milieu. »",
            "reponse": True,
            "explication": r"""1. **On sait** : $O$ est le milieu de $[PR]$ et aussi le milieu de $[QS]$ (figure).
2. **Or** : si les diagonales d’un quadrilatère non croisé ont le même milieu, c’est un parallélogramme.
3. **Donc** : on obtient que $PQRS$ est un parallélogramme ; Yanis cite la bonne propriété.

::: resultat
Vrai : les diagonales $[PR]$ et $[QS]$ ont le même milieu $O$, donc $PQRS$ est un parallélogramme.
:::

::: attention Erreur fréquente
Conclure « parce que cela se voit » sur le dessin : une démonstration cite toujours une propriété, ici celle des diagonales de même milieu.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Placer le sommet S",
            "partie": _CON,
            "enonce": r"Pour tracer la toile en vraie grandeur, Inès place d’abord les sommets $P$, $Q$ et $R$. Comment peut-elle placer le sommet $S$ ?",
            "choix": [r"$S$ est le symétrique de $Q$ par rapport au milieu $O$ de $[PR]$",
                      r"$S$ est le symétrique de $P$ par rapport à $Q$",
                      r"$S$ est le milieu du segment $[PR]$",
                      r"$S$ est le symétrique de $R$ par rapport au milieu $O$ de $[PR]$"],
            "bonne": 0,
            "explication": r"""1. **La propriété utilisée** : $PQRS$ est un parallélogramme, donc ses diagonales $[PR]$ et $[QS]$ ont le même milieu $O$ (figure).
2. **Le milieu** : on trace la diagonale $[PR]$, dont on connaît les deux extrémités, et on place son milieu $O$.
3. **Le symétrique** : on place $S$ sur la demi-droite $[QO)$, au-delà de $O$, avec $OS = OQ$ ; on obtient $S$, symétrique de $Q$ par rapport à $O$.

::: resultat
$S$ est le symétrique de $Q$ par rapport au milieu $O$ de $[PR]$.
:::

::: attention Erreur fréquente
Prendre le symétrique de $R$ par rapport à $O$ : on retombe sur $P$, déjà placé. C’est le sommet $Q$, opposé à $S$, qu’il faut transformer.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La nature de la toile",
            "partie": _PAR,
            "enonce": r"Lou affirme : « La toile $PQRS$ est un losange, mais ce n’est pas un carré. »",
            "reponse": True,
            "explication": r"""1. **Un parallélogramme** : ses diagonales ont le même milieu, donc $PQRS$ est un parallélogramme (figure).
2. **Un losange** : ce parallélogramme a des diagonales perpendiculaires, donc c’est un losange.
3. **Pas un carré** : ses diagonales n’ont pas la même longueur, car $96 \neq 40$ ; ce n’est donc pas un rectangle, et on obtient un losange qui n’est pas un carré.

::: resultat
Vrai : $PQRS$ est un losange, mais pas un carré.
:::

::: attention Erreur fréquente
Croire qu’un losange est toujours un carré : pour un carré, il faut aussi des diagonales de même longueur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’aire de la toile",
            "partie": _AIR,
            "enonce": r"Quelle est l’aire de la toile $PQRS$, en cm$^2$ ?",
            "reponses": ["1920"],
            "nature": "nombre",
            "unite": "cm²",
            "acceptees": ["1920"],
            "refusees": ["3840", "960", "2704"],
            "explication": r"""1. **Découper** : la diagonale $[PR]$ partage la toile en deux triangles, $PQR$ et $PSR$, de même base $PR = 96$ cm (figure).
2. **Les hauteurs** : $(QS)$ est perpendiculaire à $(PR)$, donc $OS = 20$ cm et $OQ = 20$ cm sont leurs hauteurs : chaque triangle a pour aire $\dfrac{96 \times 20}{2} = 960$ cm$^2$.
3. **Additionner** : $960 + 960 = 1\,920$ ; on obtient une aire de $1\,920$ cm$^2$.

::: resultat
L’aire de la toile est $1\,920$ cm$^2$.
:::

::: attention Erreur fréquente
Multiplier les deux diagonales sans diviser par $2$ : $96 \times 40 = 3\,840$ cm$^2$, c’est l’aire du rectangle qui entoure la toile. Et $52 \times 52$ serait l’aire d’un carré, pas d’un losange.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L’aire en m²",
            "partie": _AIR,
            "enonce": r"Quelle est l’aire de la toile, en m$^2$ ?",
            "choix": [r"$0{,}192$ m$^2$", r"$19{,}2$ m$^2$", r"$1{,}92$ m$^2$", r"$0{,}0192$ m$^2$"],
            "bonne": 0,
            "explication": r"""1. **L’aire en cm$^2$** : la toile mesure $1\,920$ cm$^2$ (figure).
2. **La conversion** : pour les aires, on multiplie par $100$ d’une unité à la suivante : $1$ m$^2 = 100$ dm$^2 = 10\,000$ cm$^2$.
3. **Diviser** : $1\,920 \div 10\,000$ ; on obtient $0{,}192$ m$^2$.

::: resultat
L’aire de la toile est $0{,}192$ m$^2$.
:::

::: attention Erreur fréquente
Convertir comme une longueur, en divisant par $100$ : on trouverait $19{,}2$ m$^2$, la surface d’une grande chambre, pour une toile de moins d’un mètre de large.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le disque peint",
            "partie": _AIR,
            "enonce": r"Inès peint au centre de la toile un disque de centre $O$ et de rayon $6$ cm. Quelle aire de toile reste non peinte, en cm$^2$, arrondie au dixième ?",
            "reponses": ["1806,9"],
            "nature": "nombre",
            "unite": "cm²",
            "acceptees": ["1806,9"],
            "refusees": ["1467,6", "1882,3", "113,1"],
            "explication": r"""1. **L’aire du disque** : $\mathcal{A} = \pi \times r^2 = \pi \times 6^2 = 36\pi$ (figure).
2. **Une valeur approchée** : avec la touche $\pi$ de la calculatrice, $36\pi \approx 113{,}1$ cm$^2$.
3. **Soustraire** : $1\,920 - 36\pi \approx 1\,806{,}9$ ; on obtient environ $1\,806{,}9$ cm$^2$ non peints.

::: resultat
Il reste environ $1\,806{,}9$ cm$^2$ de toile non peinte.
:::

::: attention Erreur fréquente
Prendre le diamètre $12$ cm à la place du rayon : on retirerait $\pi \times 12^2$ et on trouverait $1\,467{,}6$ cm$^2$. Retirer la longueur du cercle ($2 \times \pi \times 6$) n’a pas de sens non plus : on ne soustrait pas une longueur d’une aire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Galon, baguettes et disque",
            "partie": _AIR,
            "enonce": r"Inès borde la toile d’un galon et pose une baguette sur chaque diagonale. Cocher toutes les affirmations justes.",
            "choix": [
                r"La toile a la même aire qu’un rectangle de $96$ cm sur $40$ cm.",
                r"Le galon qui borde la toile mesure $208$ cm.",
                r"Les deux baguettes mesurent $136$ cm à elles deux.",
                r"Le disque peint couvre plus de la moitié de la toile.",
                r"Le bord du disque peint mesure environ $37{,}7$ cm.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Les longueurs** : le galon fait le tour de la toile, $4 \times 52 = 208$ cm ; les baguettes suivent les diagonales, $96 + 40 = 136$ cm (figure).
2. **Le disque** : son bord mesure $2 \times \pi \times 6 \approx 37{,}7$ cm ; son aire, environ $113{,}1$ cm$^2$, est bien moins que la moitié de la toile ($960$ cm$^2$).
3. **Le rectangle** : $96 \times 40 = 3\,840$ cm$^2$ ; on obtient le double de l’aire de la toile ($1\,920$ cm$^2$), pas la même aire.

::: resultat
Vraies : le galon mesure $208$ cm ; les baguettes mesurent $136$ cm à elles deux ; le bord du disque mesure environ $37{,}7$ cm.
:::

::: attention Erreur fréquente
Confondre périmètre et aire : le galon se mesure en cm (une longueur), la toile en cm$^2$ (une aire).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
