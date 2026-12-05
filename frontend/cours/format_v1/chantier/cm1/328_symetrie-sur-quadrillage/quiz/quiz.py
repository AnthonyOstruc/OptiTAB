# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Symétrie sur quadrillage » (CM1, notion 328).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (lettre H et ses axes, point et image sur quadrillage, quatre points et leurs images
numérotées, parallélogramme partagé en deux moitiés non superposables, points et axe horizontal, segment et triangle
images, fusée au hublot sans image, copie glissée, motif complété selon deux axes).
Vérifications : verif_quiz.py (axes comptés en testant toutes les directions, images recalculées par symétrie,
appariement unique, pliage simulé, détails sans image relevés, copie glissée distinguée du symétrique, cases comptées).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Plier pour faire coïncider",
    "Construire l'image d'un point",
    "Un segment ou un triangle",
    "Compléter un dessin",
]

_CHAPITRE = {
    "notion": 328,
    "titre": "Symétrie sur quadrillage",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : axes et images de points
    {
        "id": "h1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les axes",
        "partie": _P[0],
        "enonce": r"Combien d'axes de symétrie possède cette lettre $H$ ?",
        "figure": "h1_enonce",
        "choix": [r"$2$", r"$1$", r"$4$", r"$0$"],
        "bonne": 0,
        "explication": r"""1. **Le pli vertical** : la droite verticale qui passe au milieu de la lettre superpose les deux jambes du $H$ (figure).
2. **Le pli horizontal** : la droite horizontale qui passe au milieu de la barre superpose le haut et le bas.
3. **Les autres plis** : un pli en biais envoie une jambe verticale sur une position couchée : rien ne se superpose ; il n'y a pas d'autre axe.

::: resultat
La lettre $H$ possède $2$ axes de symétrie.
:::

::: attention Erreur fréquente
Ne voir que le pli vertical : une figure peut avoir plusieurs axes ; on teste aussi le pli horizontal.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'image d'un point",
        "partie": _P[1],
        "enonce": r"L'axe est vertical et le point $K$ est à $5$ carreaux à gauche de l'axe. Son symétrique $K'$ est sur la même ligne, à $5$ carreaux à droite de l'axe, et $KK' = 10$ carreaux.",
        "figure": "h2_enonce",
        "reponse": True,
        "explication": r"""1. **La ligne** : l'axe est vertical, on reste donc sur la même ligne que $K$ (figure).
2. **La distance** : $K$ est à $5$ carreaux de l'axe ; on reporte $5$ carreaux de l'autre côté pour placer $K'$.
3. **La distance $KK'$** : $5 + 5 = 10$ carreaux.

::: resultat
Vrai : $K'$ est sur la même ligne, à $5$ carreaux à droite de l'axe, et $KK' = 10$ carreaux.
:::

::: attention Erreur fréquente
Compter $5$ carreaux à partir de $K$ au lieu de partir de l'axe : $K'$ tomberait sur l'axe.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Retrouver les images",
        "partie": _P[1],
        "enonce": r"L'axe est vertical. Associer chaque point à son symétrique, parmi les points numérotés.",
        "figure": "h3_enonce",
        "gauche": [r"le symétrique de $P$", r"le symétrique de $Q$", r"le symétrique de $R$", r"le symétrique de $T$"],
        "droite": [r"le point $3$", r"le point $1$", r"le point $4$", r"le point $2$"],
        "explication": r"""1. **La méthode** : pour chaque point, on garde sa ligne et on compte ses carreaux jusqu'à l'axe, puis on reporte le même nombre de l'autre côté (figure).
2. **Les points du haut** : $P$ est à $4$ carreaux de l'axe, $Q$ à $2$ : leurs images sont sur la même ligne, à $4$ carreaux (point $3$) et à $2$ carreaux (point $1$).
3. **Les autres** : $R$ est à $3$ carreaux, son image est le point $4$ ; $T$ est à $1$ carreau, son image est le point $2$.

::: resultat
$P$ et le point $3$ ; $Q$ et le point $1$ ; $R$ et le point $4$ ; $T$ et le point $2$.
:::

::: attention Erreur fréquente
Faire glisser le point de l'autre côté au lieu de le retourner : le point le plus loin de l'axe a son image la plus loin de l'axe.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux moitiés égales",
        "partie": _P[0],
        "enonce": r"La droite en pointillés partage cette figure en deux parties de même forme. C'est donc un axe de symétrie de la figure.",
        "figure": "h4_enonce",
        "reponse": False,
        "explication": r"""1. **Le test du pliage** : un axe doit superposer exactement les deux parties quand on plie sur la droite (figure).
2. **Plier** : la partie de gauche, pliée sur la droite, prend la place dessinée en vert ; elle ne recouvre pas la partie de droite.
3. **Conclure** : les deux parties ont la même forme, mais le pliage ne les superpose pas.

::: resultat
Faux : la droite partage la figure en deux parties de même forme, mais ce n'est pas un axe de symétrie.
:::

::: attention Erreur fréquente
Croire que deux moitiés de même forme suffisent : seul le pliage, qui retourne la figure, décide.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un axe horizontal",
        "partie": _P[1],
        "enonce": r"L'axe est horizontal. On construit les symétriques $U'$, $V'$ et $W'$ des points $U$, $V$ et $W$. Cocher les affirmations justes.",
        "figure": "h5_enonce",
        "choix": [r"$U'$ est dans la même colonne que $U$.",
                  r"$U'$ est à $3$ carreaux au-dessus de l'axe.",
                  r"$V'$ est le point $V$ lui-même.",
                  r"$W'$ est sur la même ligne que $W$.",
                  r"La distance $UU'$ est de $6$ carreaux."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La colonne** : l'axe est horizontal, chaque point garde sa colonne ; $W'$ n'est donc pas sur la ligne de $W$ (figure).
2. **La distance** : $U$ est à $3$ carreaux au-dessus de l'axe, donc $U'$ est à $3$ carreaux au-dessous, et $UU'$ mesure $3 + 3 = 6$ carreaux.
3. **Le point du pli** : $V$ est sur l'axe : il est sa propre image, $V'$ est le point $V$.

::: resultat
Justes : $U'$ est dans la même colonne que $U$ ; $V'$ est le point $V$ lui-même ; la distance $UU'$ est de $6$ carreaux.
:::

::: attention Erreur fréquente
Laisser $U'$ du même côté que $U$ : le symétrique passe de l'autre côté de l'axe, à la même distance.
:::""",
        "figure_corrige": "h5_corrige",
    },
    # ================================================================ quiz 2 : segments, triangles et dessins
    {
        "id": "i1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'image d'un segment",
        "partie": _P[2],
        "enonce": r"Le segment tracé à droite de l'axe est le symétrique du segment [LN].",
        "figure": "i1_enonce",
        "reponse": True,
        "explication": r"""1. **Les extrémités** : $L$ est à $4$ carreaux à gauche de l'axe ; son image $L'$ est sur la même ligne, à $4$ carreaux à droite (figure).
2. **L'autre extrémité** : $N$ est à $2$ carreaux à gauche ; son image $N'$ est sur sa ligne, à $2$ carreaux à droite.
3. **Relier** : le segment tracé à droite joint exactement $L'$ et $N'$ ; il a la même longueur que [LN] et il est retourné.

::: resultat
Vrai : le segment de droite est [L'N'], le symétrique de [LN].
:::

::: attention Erreur fréquente
Juger à l'œil l'inclinaison du segment : on contrôle les deux extrémités, carreau par carreau.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ne pas oublier les détails",
        "partie": _P[3],
        "enonce": r"Cette fusée doit être symétrique par rapport à l'axe. Que faut-il faire pour terminer le dessin ?",
        "figure": "i2_enonce",
        "choix": [r"Dessiner l'image du hublot, à droite de l'axe, à la même distance.",
                  r"Tracer un trait le long de l'axe.",
                  r"Rien : le contour est déjà symétrique.",
                  r"Effacer l'aileron de droite."],
        "bonne": 0,
        "explication": r"""1. **Le contour** : chaque sommet du contour a son jumeau de l'autre côté de l'axe ; le contour est déjà symétrique (figure).
2. **Les détails** : le hublot n'a pas d'image à droite ; sans elle, le pliage ne superpose pas tout le dessin.
3. **Compléter** : on dessine le hublot à droite, sur la même ligne et à la même distance de l'axe ; l'axe, lui, n'est pas un trait du dessin.

::: resultat
Il faut dessiner l'image du hublot, à droite de l'axe, à la même distance.
:::

::: attention Erreur fréquente
Ne vérifier que le contour : un hublot, une fenêtre ou une case intérieure doivent aussi avoir leur image.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un triangle image",
        "partie": _P[2],
        "enonce": r"Le triangle $JEU$ est sous un axe horizontal. Remettre dans l'ordre les étapes pour construire son symétrique.",
        "etapes": [r"Repérer la colonne de $J$ et compter ses carreaux jusqu'à l'axe.",
                   r"Reporter le même nombre de carreaux au-dessus de l'axe, dans la même colonne, pour placer $J'.$",
                   r"Placer de même $E'$ et $U'$, chacun dans sa colonne.",
                   r"Relier $J'$, $E'$ et $U'$ dans le même ordre que $J$, $E$ et $U.$",
                   r"Vérifier par pliage que les deux triangles se superposent."],
        "explication": r"""1. **Un premier sommet** : $J$ est à $1$ carreau sous l'axe ; dans sa colonne, on place $J'$ à $1$ carreau au-dessus (figure).
2. **Les autres sommets** : $E$ est à $2$ carreaux sous l'axe, $U$ à $3$ : $E'$ et $U'$ sont à $2$ et $3$ carreaux au-dessus, chacun dans sa colonne.
3. **Relier et vérifier** : on relie les images dans le même ordre, puis on contrôle par pliage.

::: resultat
Repérer $J$ et compter ; placer $J'$ ; placer $E'$ et $U'$ ; relier dans le même ordre ; vérifier par pliage.
:::

::: attention Erreur fréquente
Tracer le triangle image d'un seul coup, à l'œil : on construit d'abord l'image de chaque sommet.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Retourner, pas glisser",
        "partie": _P[2],
        "enonce": r"Le triangle dessiné à droite de l'axe est le symétrique du triangle $XYZ$.",
        "figure": "i4_enonce",
        "reponse": False,
        "explication": r"""1. **Un sommet à contrôler** : $X$ est le sommet le plus éloigné de l'axe, à $5$ carreaux ; son image doit être sur sa ligne, à $5$ carreaux à droite (figure).
2. **Le triangle dessiné** : son sommet correspondant est à $7$ carreaux de l'axe, et le triangle garde la même orientation : il a été glissé, sans être retourné.
3. **Le vrai symétrique** : il est retourné, comme dans un miroir ; c'est le triangle vert.

::: resultat
Faux : le triangle de droite est une copie glissée de $XYZ$, pas son symétrique.
:::

::: attention Erreur fréquente
Recopier la figure telle quelle de l'autre côté : le symétrique est retourné, le sommet le plus loin de l'axe reste le plus loin.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compléter selon deux axes",
        "partie": _P[3],
        "enonce": r"Un motif de $7$ cases est colorié en haut à droite. On complète le dessin pour qu'il soit symétrique par rapport aux deux axes. Combien de cases sont coloriées dans le dessin complet ?",
        "figure": "i5_enonce",
        "nature": "nombre",
        "reponses": ["28"],
        "acceptees": ["28"],
        "refusees": ["14", "21", "7"],
        "placeholder": "nombre",
        "explication": r"""1. **Le premier axe** : on reflète le motif selon l'axe vertical : $2$ motifs (figure).
2. **Le second axe** : on reflète tout le dessin obtenu selon l'axe horizontal : $2$ motifs de plus, soit $4$ motifs.
3. **Compter** : le motif ne touche pas les cases d'un autre quart, donc $4 \times 7 = 28$ cases.

::: resultat
Le dessin complet compte $28$ cases coloriées.
:::

::: attention Erreur fréquente
Refléter seulement le motif de départ selon chaque axe : on obtient $3$ motifs, soit $21$ cases, et il manque le quart en bas à gauche.
:::""",
        "figure_corrige": "i5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Axes et images de points",
        "intro": "Reconnaître un axe de symétrie par pliage et construire l'image d'un point avec un axe vertical ou horizontal.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
    {
        "titre": "Segments, triangles et dessins",
        "intro": "Construire l'image d'un segment et d'un triangle, distinguer retourner et glisser, compléter un dessin selon un ou deux axes.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
]}
