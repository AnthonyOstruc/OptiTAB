# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Alignements, milieux et cercles » (CE1, notion 396).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (points et règle grise posée contre deux points, segments à l'échelle avec leur milieu,
cercles tracés au compas avec leur centre, disque colorié ; au corrigé, le bord de la règle, les moitiés et les
rayons en vert).
Vérifications : verif_quiz.py (alignements recalculés sur les coordonnées, avec un écart bien visible pour le point
qui n'est pas aligné ; milieux et moitiés recalculés, dessins à l'échelle ; points du cercle à la même distance du
centre ; erreurs des élèves retrouvées : alignement jugé à l'œil, n'importe quel point pris pour le milieu, centre
placé sur le cercle, ouverture prise égale à toute la longueur).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des points alignés",
    "Le milieu d’un segment",
    "Tracer un cercle",
    "Cercle ou disque ?",
]

_CHAPITRE = {
    "notion": 396,
    "titre": "Alignements, milieux et cercles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : des points alignés, le milieu d'un segment
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Points alignés",
        "partie": _P[0],
        "enonce": r"Quel point n'est pas aligné avec les autres ?",
        "figure": "m1_enonce",
        "choix": [r"le point $G$", r"le point $E$", r"le point $F$", r"le point $H$"],
        "bonne": 0,
        "explication": r"""1. **Poser la règle** contre deux points éloignés, $E$ et $H$ (figure).
2. **Regarder les autres points** : $F$ touche le bord de la règle ; $G$ reste un peu à côté.
3. **Conclure** : $E$, $F$ et $H$ sont alignés, $G$ ne l'est pas.

::: resultat
Le point $G$ n'est pas aligné avec les autres.
:::

::: attention Erreur fréquente
Décider à l'œil : $G$ semble presque sur le trait ; seule la règle permet de trancher.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vérifier avec la règle",
        "partie": _P[0],
        "enonce": r"Le point $F$ touche le bord de la règle posée contre $E$ et $G$ : les trois points sont alignés.",
        "figure": "m2_enonce",
        "reponse": True,
        "explication": r"""1. **La règle** est posée contre $E$ et $G$ : son bord est un trait droit qui passe par ces deux points (figure).
2. **Le troisième point** : $F$ touche ce même bord.
3. **Conclure** : les trois points sont sur un même trait droit.

::: resultat
Vrai : $E$, $F$ et $G$ sont alignés.
:::

::: attention Erreur fréquente
Croire qu'il faut que les points soient régulièrement espacés : il suffit qu'ils touchent le même bord.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La moitié d'un segment",
        "partie": _P[1],
        "enonce": r"Associer chaque segment à la distance entre une extrémité et son milieu.",
        "figure": "m3_enonce",
        "gauche": [r"un segment de $12$ cm", r"un segment de $14$ cm", r"un segment de $18$ cm", r"un segment de $20$ cm"],
        "droite": [r"$6$ cm", r"$7$ cm", r"$9$ cm", r"$10$ cm"],
        "explication": r"""1. **Le milieu** partage le segment en deux longueurs égales (figure).
2. **Prendre la moitié** : $6 + 6 = 12$ ; $7 + 7 = 14$ ; $9 + 9 = 18$ ; $10 + 10 = 20$.
3. **Associer** chaque longueur à sa moitié.

::: resultat
$12$ cm : $6$ cm ; $14$ cm : $7$ cm ; $18$ cm : $9$ cm ; $20$ cm : $10$ cm.
:::

::: attention Erreur fréquente
Enlever $1$ ou $2$ au lieu de partager en deux : la moitié de $18$ cm, ce n'est pas $16$ cm.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le vrai milieu",
        "partie": _P[1],
        "enonce": r"Le point $M$ est placé à $5$ cm de $A$ sur un segment $AB$ de $12$ cm : $M$ est le milieu.",
        "figure": "m4_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux longueurs** : $M$ est à $5$ cm de $A$, et il reste $12 - 5 = 7$ cm jusqu'à $B$ (figure).
2. **Comparer** : $5$ cm et $7$ cm ne sont pas égales.
3. **Le vrai milieu** : la moitié de $12$ cm, c'est $6$ cm, car $6 + 6 = 12$.

::: resultat
Faux : le milieu est à $6$ cm de $A$, pas à $5$ cm.
:::

::: attention Erreur fréquente
Prendre n'importe quel point du segment pour le milieu : les deux longueurs doivent être égales.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décrire un milieu",
        "partie": _P[1],
        "enonce": r"$M$ est le milieu d'un segment $AB$ de $16$ cm. Cocher les phrases justes.",
        "figure": "m5_enonce",
        "choix": [r"$M$ est à $8$ cm de $A$.", r"$M$ est à $8$ cm de $B$.", r"Les longueurs $AM$ et $MB$ sont égales.",
                  r"$M$ est à $16$ cm de $A$.", r"$M$ peut être n'importe quel point du segment."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Partager en deux** : la moitié de $16$ cm, c'est $8$ cm, car $8 + 8 = 16$ (figure).
2. **Les deux côtés du milieu** : $M$ est à $8$ cm de $A$ et à $8$ cm de $B$ ; $AM$ et $MB$ sont égales.
3. **Les autres** : $16$ cm, c'est toute la longueur ; et un point quelconque ne coupe pas en deux parts égales.

::: resultat
Justes : $M$ est à $8$ cm de $A$ ; $M$ est à $8$ cm de $B$ ; Les longueurs $AM$ et $MB$ sont égales.
:::

::: attention Erreur fréquente
Confondre la longueur du segment et la distance au milieu : il faut prendre la moitié.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : tracer un cercle, cercle ou disque
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La même distance",
        "partie": _P[2],
        "enonce": r"Tous les points de ce cercle sont à la même distance du centre $O$.",
        "figure": "n1_enonce",
        "reponse": True,
        "explication": r"""1. **Le tracé au compas** : la pointe reste sur $O$, l'ouverture ne change pas (figure).
2. **Mesurer** de $O$ jusqu'à $P$, $Q$ et $R$ : on trouve la même longueur.
3. **Conclure** : c'est vrai pour tous les points du cercle.

::: resultat
Vrai : tous les points du cercle sont à la même distance de $O$.
:::

::: attention Erreur fréquente
Croire qu'un point du bas est plus loin du centre qu'un point du haut : la distance est partout la même.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un disque",
        "partie": _P[3],
        "enonce": r"Quelle figure est un disque ?",
        "figure": "n2_enonce",
        "choix": [r"la figure $F$", r"la figure $E$", r"la figure $G$", r"la figure $H$"],
        "bonne": 0,
        "explication": r"""1. **Le disque** : c'est le contour rond avec tout l'intérieur (figure).
2. **Regarder chaque figure** : $E$ n'est que le contour ; $G$ a un trou au milieu ; $H$ n'est pas ronde.
3. **Conclure** : seule $F$ est ronde et coloriée jusqu'au centre.

::: resultat
La figure $F$ est un disque.
:::

::: attention Erreur fréquente
Choisir le contour seul : un rond sans son intérieur est un cercle, pas un disque.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer au compas",
        "partie": _P[2],
        "enonce": r"Ranger les étapes pour tracer le cercle de centre $O$ passant par $K$.",
        "figure": "n3_enonce",
        "etapes": [r"Poser la pointe du compas sur $O$, le centre.",
                   r"Ouvrir le compas jusqu'à ce que la mine touche $K$ exactement.",
                   r"Tourner en tenant le compas par le haut, sans bouger la pointe.",
                   r"Contrôler que le tracé passe par $K$ et se referme."],
        "explication": r"""1. **La pointe d'abord** : elle se pose sur le centre $O$ et ne bouge plus (figure).
2. **L'ouverture** : de $O$ jusqu'à $K$, puis on tourne en tenant le compas par le haut.
3. **Contrôler** : le tracé repasse par $K$ et se referme.

::: resultat
Poser la pointe sur $O$, ouvrir jusqu'à $K$, tourner, contrôler.
:::

::: attention Erreur fréquente
Tenir le compas par les branches : l'ouverture change pendant le tour et le tracé n'est plus un cercle.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le centre et le cercle",
        "partie": _P[3],
        "enonce": r"Le centre $O$ est sur le cercle, puisqu'il est dans le disque.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Le cercle** : c'est seulement le contour (figure).
2. **Le disque** : c'est le contour avec tout l'intérieur ; le centre $O$ est à l'intérieur.
3. **Conclure** : $O$ est dans le disque, mais loin du contour.

::: resultat
Faux : le centre est dans le disque, pas sur le cercle.
:::

::: attention Erreur fréquente
Confondre cercle et disque : le cercle est le trait rond, le disque est toute la surface.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un milieu et un cercle",
        "partie": _P[2],
        "enonce": r"Un segment $AB$ mesure $20$ cm et $M$ est son milieu. Pour tracer le cercle de centre $M$ passant par $A$, quelle ouverture du compas faut-il, en cm ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["20", "40", "5"],
        "unite": "cm",
        "placeholder": "nombre",
        "explication": r"""1. **Le centre** : la pointe se pose sur $M$, le milieu de $AB$ (figure).
2. **L'ouverture** : de $M$ jusqu'à $A$, c'est la moitié de $20$ cm, soit $10$ cm, car $10 + 10 = 20$.
3. **Contrôler** : $B$ est aussi à $10$ cm de $M$, le cercle passe donc aussi par $B$.

::: resultat
Il faut une ouverture de $10$ cm.
:::

::: attention Erreur fréquente
Ouvrir le compas de toute la longueur $AB$ : le centre est au milieu, l'ouverture est la moitié.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Points alignés et milieu d'un segment",
        "intro": "La règle contre deux points ; le milieu partage un segment en deux longueurs égales.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Cercle au compas, cercle ou disque",
        "intro": "La pointe fixe sur le centre, tous les points à la même distance ; le cercle est le contour, le disque tout l'intérieur.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
