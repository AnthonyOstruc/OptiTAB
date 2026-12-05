# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Transformations du plan » (3e, notion 246).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le fanion du club de voile, sur un quadrillage de 1 cm : voile ABC rectangle en A, A(1 ; 2), B(3 ; 2), C(1 ; 7),
AB = 2 cm, AC = 5 cm, aire 5 cm² ; axe (d) : x = 5 ; centre O(6 ; 5) ; flèche u de P(8 ; 1) à Q(14 ; 2).
Huit des neuf parties du cours (la partie I est travaillée par le quiz 1).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Transformer une figure",
    "La symétrie axiale",
    "La symétrie centrale",
    "La translation",
    "La rotation",
    "Ce que conservent ces transformations",
    "L'homothétie",
    "Agrandissement et réduction : longueurs, aires, volumes",
    "Frises, pavages et rosaces",
]
_FIG, _AXI, _CEN, _TRA, _ROT, _CONS, _HOM, _AGR, _FRI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le fanion du club de voile",
    "intro": "Une épreuve en 8 questions : symétries, translation, rotation, ce qui est conservé, homothétie, aires agrandies et rosace.",
    "duree": 25,
    "parties": [_AXI, _CEN, _TRA, _ROT, _CONS, _HOM, _AGR, _FRI],
    "contexte": r"""Pour le fanion d'un club de voile, une graphiste travaille sur un quadrillage dont les carreaux mesurent $1$ cm. La voile est le triangle $ABC$ rectangle en $A$, avec $AB = 2$ cm et $AC = 5$ cm ; son aire vaut $\dfrac{2 \times 5}{2} = 5$ cm² (figure).

La figure montre aussi la droite $(d)$, le point $O$ et la flèche $\vec{u}$, qui va de $P$ à $Q$ : $6$ carreaux vers la droite et $1$ vers le haut.""",
    "contexte_figure": "x_voile",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le symétrique d'un sommet",
            "partie": _AXI,
            "enonce": r"On construit le symétrique $B'$ du point $B$ par rapport à la droite $(d)$. Combien de carreaux séparent $B$ de $B'$ ?",
            "choix": [r"$4$ carreaux", r"$2$ carreaux", r"$6$ carreaux", r"$8$ carreaux"],
            "bonne": 0,
            "explication": r"""1. **La règle** : $(d)$ est la médiatrice de $[BB']$ : $B'$ est sur la perpendiculaire à $(d)$ passant par $B$, à la même distance de $(d)$ que $B$ (figure).
2. **Compter** : $B$ est à $2$ carreaux de $(d)$ ; on continue de $2$ carreaux de l'autre côté de l'axe.
3. **Le total** : $2 + 2 = 4$ carreaux entre $B$ et $B'$, sur la même ligne du quadrillage.

::: resultat
$B'$ est à $4$ carreaux de $B$.
:::

::: attention Erreur fréquente
S'arrêter sur l'axe ($2$ carreaux) : l'axe passe par le milieu de $[BB']$, il n'en est pas l'extrémité.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le demi-tour autour de O",
            "partie": _CEN,
            "enonce": r"Affirmation : « Par la symétrie de centre $O$, la voile est retournée, comme dans un miroir. »",
            "reponse": False,
            "explication": r"""1. **La symétrie centrale** : c'est un demi-tour autour de $O$, c'est-à-dire une rotation de $180^\circ$ ; $O$ est le milieu de $[AA']$, de $[BB']$ et de $[CC']$ (figure).
2. **Ce que l'on voit** : la voile image est « tête en bas », mais elle n'est pas retournée : on parcourt $A'$, $B'$, $C'$ dans le même sens que $A$, $B$, $C$.
3. **Conclure** : seule la symétrie axiale retourne une figure ; l'affirmation est fausse.

::: resultat
Faux : la symétrie de centre $O$ est un demi-tour ; la voile est tête en bas, sans être retournée.
:::

::: attention Erreur fréquente
Confondre la symétrie centrale (un demi-tour) et la symétrie axiale (un retournement, comme dans un miroir).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur du glissement",
            "partie": _TRA,
            "enonce": r"La translation qui transforme $P$ en $Q$ transforme $C$ en $C'$. Calculer la longueur $CC'$, arrondie au millimètre.",
            "nature": "nombre",
            "reponses": ["6,1"],
            "acceptees": ["6,1"],
            "refusees": ["7", "6", "37"],
            "unite": "cm",
            "placeholder": "au millimètre",
            "explication": r"""1. **La translation** : chaque point glisse du même déplacement que de $P$ à $Q$, donc $CC' = PQ$ (figure).
2. **Le théorème de Pythagore** : le déplacement fait $6$ carreaux vers la droite et $1$ vers le haut : $CC'^2 = 6^2 + 1^2 = 37$.
3. **Calculer** : $CC' = \sqrt{37} \approx 6{,}08$, soit $6{,}1$ cm au millimètre.

::: resultat
$CC' = \sqrt{37} \approx 6{,}1$ cm.
:::

::: attention Erreur fréquente
Additionner les carreaux ($6 + 1 = 7$ cm) : le déplacement est oblique, sa longueur se calcule avec le théorème de Pythagore.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Un quart de tour autour de A",
            "partie": _ROT,
            "enonce": r"On construit l'image $B_1$ du point $B$ par la rotation de centre $A$, d'angle $90^\circ$, dans le sens inverse des aiguilles d'une montre. Ranger dans l'ordre les étapes de la construction.",
            "etapes": [
                r"Lire le déplacement de $A$ à $B$ : $2$ carreaux vers la droite.",
                r"Le tourner d'un quart de tour dans le sens inverse des aiguilles d'une montre : $2$ carreaux vers le haut.",
                r"Faire ce déplacement à partir de $A$ : on obtient $B_1$, sur le côté $[AC]$.",
                r"Contrôle : $AB_1 = AB = 2$ cm et $\widehat{BAB_1} = 90^\circ$.",
            ],
            "explication": r"""1. **Le déplacement de départ** : de $A$ à $B$, on va de $2$ carreaux vers la droite (figure).
2. **Le quart de tour** : dans le sens inverse des aiguilles d'une montre, « vers la droite » devient « vers le haut » : de $A$, on monte de $2$ carreaux et l'on arrive en $B_1$, sur $[AC]$.
3. **Le contrôle** : $B_1$ est sur le cercle de centre $A$ passant par $B$ ($AB_1 = AB = 2$ cm) et $\widehat{BAB_1} = 90^\circ$.

::: resultat
$B_1$ est sur $[AC]$, à $2$ carreaux au-dessus de $A$.
:::

::: attention Erreur fréquente
Tourner dans le sens des aiguilles d'une montre : on descendrait alors de $2$ carreaux sous $A$. Le sens de la rotation change l'image.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'aire qui change",
            "partie": _CONS,
            "enonce": r"Par laquelle de ces transformations l'image de la voile n'a-t-elle pas une aire de $5$ cm² ?",
            "choix": [
                r"L'homothétie de centre $A$ et de rapport $-3$.",
                r"La rotation de centre $A$ et d'angle $90^\circ$.",
                r"La symétrie d'axe $(d)$.",
                r"La translation qui transforme $P$ en $Q$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les isométries** : une symétrie axiale, une rotation et une translation conservent les longueurs, les angles et les aires : l'image de la voile a encore une aire de $5$ cm² (figure).
2. **L'homothétie** : avec le rapport $-3$, les longueurs sont multipliées par $|-3| = 3$ et les aires par $(-3)^2 = 9$.
3. **L'aire de l'image** : $5 \times 9 = 45$ cm², différente de $5$ cm².

::: resultat
Seule l'homothétie de rapport $-3$ change l'aire : $45$ cm² au lieu de $5$ cm².
:::

::: attention Erreur fréquente
Croire qu'une figure qui change de position ou d'orientation change d'aire : seules les homothéties (de rapport différent de $1$ et de $-1$) changent la taille.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La voile de la banderole",
            "partie": _HOM,
            "enonce": r"Pour une banderole, on construit l'image $A'B'C'$ de la voile par l'homothétie de centre $A$ et de rapport $3{,}5$. Cocher les affirmations vraies.",
            "choix": [
                r"Le point $A$ est sa propre image : $A' = A$.",
                r"$A'C' = 17{,}5$ cm.",
                r"$\widehat{B'A'C'} = 315^\circ$.",
                r"L'aire de la voile est multipliée par $3{,}5$.",
                r"La droite $(B'C')$ est parallèle à $(BC)$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Le centre et les longueurs** : le centre d'une homothétie est sa propre image ; ici le centre est $A$, donc $A' = A$ (vrai) ; les longueurs sont multipliées par $3{,}5$ : $A'C' = 3{,}5 \times 5 = 17{,}5$ cm (vrai) (figure).
2. **Les angles et les droites** : une homothétie conserve les angles, $\widehat{B'A'C'} = 90^\circ$ (faux pour $315^\circ$) ; l'image d'un segment est un segment parallèle : $(B'C')$ est parallèle à $(BC)$ (vrai).
3. **Les aires** : elles sont multipliées par $3{,}5^2 = 12{,}25$, et non par $3{,}5$ (faux).

::: resultat
Vraies : $A' = A$ ; $A'C' = 17{,}5$ cm ; $(B'C')$ est parallèle à $(BC)$.
:::

::: attention Erreur fréquente
Multiplier les angles par le rapport : une homothétie agrandit les longueurs mais ne change aucun angle.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'aire de la grande voile",
            "partie": _AGR,
            "enonce": r"Calculer l'aire de la voile de la banderole, image de la voile $ABC$ par l'homothétie de centre $A$ et de rapport $3{,}5$.",
            "nature": "nombre",
            "reponses": ["61,25"],
            "acceptees": ["61,25"],
            "refusees": ["17,5", "35", "214,375"],
            "unite": "cm²",
            "placeholder": "aire en cm²",
            "explication": r"""1. **La règle** : un agrandissement de rapport $k$ multiplie les aires par $k^2$ (figure).
2. **Le coefficient** : $3{,}5^2 = 12{,}25$.
3. **L'aire** : $5 \times 12{,}25 = 61{,}25$ cm² ; contrôle avec les côtés agrandis : $\dfrac{7 \times 17{,}5}{2} = 61{,}25$ cm².

::: resultat
L'aire de la grande voile est $61{,}25$ cm².
:::

::: attention Erreur fréquente
Multiplier l'aire par $3{,}5$ ($17{,}5$ cm²) ou par $2 \times 3{,}5$ ($35$ cm²) : c'est le carré du rapport qui compte, $3{,}5 \times 3{,}5$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La rosace de l'écusson",
            "partie": _FRI,
            "enonce": r"Pour un écusson, on répète la voile par des rotations de centre $C$ : $9$ voiles régulièrement réparties forment une rosace. Cocher les affirmations vraies.",
            "choix": [
                r"L'angle entre deux voiles consécutives est de $40^\circ$.",
                r"La 5e voile est l'image de la 1re par la rotation de centre $C$ et d'angle $160^\circ$.",
                r"Chaque voile de la rosace a une aire de $5$ cm².",
                r"On passe d'une voile à la suivante par une translation.",
                r"Avec $12$ voiles, l'angle entre deux voiles consécutives serait de $36^\circ$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **L'angle de la rosace** : $\alpha = \dfrac{360^\circ}{9} = 40^\circ$ (vrai) ; de la 1re à la 5e voile, il y a $4$ rotations : $4 \times 40^\circ = 160^\circ$ (vrai) (figure).
2. **Les copies** : chaque voile est l'image de la précédente par une rotation de centre $C$, qui conserve les aires : $5$ cm² chacune (vrai) ; ce n'est pas une translation, les voiles tournent autour de $C$ (faux).
3. **Avec $12$ voiles** : $\dfrac{360^\circ}{12} = 30^\circ$, et non $36^\circ$ (faux) ; l'angle de la voile en $C$ (environ $21{,}8^\circ$) reste plus petit que $30^\circ$ : les voiles ne se chevauchent pas.

::: resultat
Vraies : l'angle entre deux voiles est de $40^\circ$ ; la 5e voile s'obtient par la rotation de $160^\circ$ ; chaque voile a une aire de $5$ cm².
:::

::: attention Erreur fréquente
Compter $5$ rotations pour aller de la 1re à la 5e voile ($200^\circ$) : il y a une rotation de moins que de voiles parcourues.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
