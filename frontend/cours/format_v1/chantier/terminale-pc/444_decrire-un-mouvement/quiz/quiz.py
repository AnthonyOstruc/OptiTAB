# -*- coding: utf-8 -*-
"""Quiz du chapitre « Décrire un mouvement » (physique-chimie Terminale, notion 444).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (cycloïde, chronophotographies, graphiques v(t), lancer, repère de Frenet, tambour).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_445.txt) ; données différentes du cours et des exercices
(autoporteur relié à un fil, palet qui ralentit, ascenseur, avion au décollage, lave-linge, karting pour l'épreuve).
"""

_CHAPITRE = {
    "notion": 444,
    "titre": "Décrire un mouvement",
    "parties": [
        "Le vecteur position",
        "Le vecteur vitesse",
        "Le vecteur accélération",
        "Mouvements rectilignes",
        "Mouvement circulaire : le repère de Frenet",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : position et vitesse
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le mouvement dépend du référentiel",
        "partie": "Le vecteur position",
        "enonce": r"Un caillou est coincé dans le pneu d'un vélo qui roule en ligne droite (figure). Dans le référentiel du vélo, sa trajectoire est un cercle ; dans le référentiel terrestre, c'est aussi un cercle.",
        "figure": "a1_enonce",
        "reponse": False,
        "explication": r"""Dans le référentiel du vélo, le caillou tourne autour du moyeu : sa trajectoire est le cercle de la roue. Dans le référentiel terrestre, il tourne **et** avance avec le vélo : sa trajectoire est une suite d'arches (une cycloïde), et il revient toucher le sol à chaque tour.

::: resultat
Faux : la trajectoire dépend du référentiel.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Équations horaires et trajectoire",
        "partie": "Le vecteur position",
        "enonce": r"Dans un repère $(O\,;\vec{i},\vec{j})$, les équations horaires d'un point $M$ sont $x(t) = 2{,}0\,t$ et $y(t) = 4{,}0 - 1{,}0\,t$ (en mètres, $t$ en secondes, pour $0 \le t \le 4{,}0\ \mathrm{s}$). Quelle est sa trajectoire ?",
        "choix": [
            r"une portion de droite : le mouvement est rectiligne",
            r"une portion de parabole, car $t$ apparaît dans les deux coordonnées",
            r"un arc de cercle de rayon $4{,}0\ \mathrm{m}$",
            r"un point : $M$ reste immobile",
        ],
        "bonne": 0,
        "explication": r"""On élimine le temps : $t = \dfrac{x}{2{,}0}$, donc
$$y = 4{,}0 - 0{,}50\,x$$
C'est l'équation d'une droite : les positions à $t = 0$, $1$, $2$, $3$ et $4\ \mathrm{s}$ sont alignées (figure).

::: resultat
Une portion de droite : le mouvement est rectiligne.
:::

::: attention Erreur fréquente
Croire qu'un mouvement dont les deux coordonnées varient est forcément courbe : pour connaître la trajectoire, on exprime $y$ en fonction de $x$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Norme de la vitesse",
        "partie": "Le vecteur vitesse",
        "enonce": r"Les équations horaires d'un point $M$ sont $x(t) = 6{,}0\,t + 3{,}0$ et $y(t) = -2{,}5\,t^2 + 10\,t$ (en mètres, $t$ en secondes). Calculer la valeur de sa vitesse à $t = 0{,}40\ \mathrm{s}$, en $\mathrm{m\cdot s^{-1}}$.",
        "nature": "nombre",
        "reponses": ["10"],
        "placeholder": "un nombre",
        "tolerance": 0.1,
        "acceptees": ["10,0", "sqrt(6^2+8^2)", "√100"],
        "refusees": ["14", "100", "8", "6"],
        "explication": r"""1. **Dériver chaque coordonnée** : $v_x = \dfrac{\mathrm{d}x}{\mathrm{d}t} = 6{,}0$ (la constante $3{,}0$ disparaît) et $v_y = \dfrac{\mathrm{d}y}{\mathrm{d}t} = -5{,}0\,t + 10$.
2. **Remplacer $t$** : à $t = 0{,}40\ \mathrm{s}$, $v_x = 6{,}0\ \mathrm{m\cdot s^{-1}}$ et $v_y = -2{,}0 + 10 = 8{,}0\ \mathrm{m\cdot s^{-1}}$.
3. **Norme** :
$$v = \sqrt{6{,}0^2 + 8{,}0^2} = \sqrt{100}$$

::: resultat
$v = 10\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Additionner les coordonnées ($6{,}0 + 8{,}0 = 14$) : la norme d'un vecteur se calcule avec le théorème de Pythagore.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La vitesse, dérivée de la position",
        "partie": "Le vecteur vitesse",
        "enonce": r"Sur un axe $Ox$, associer chaque équation horaire (en mètres, $t$ en secondes) à la vitesse correspondante.",
        "gauche": [
            r"$x(t) = 4{,}0\,t + 2{,}0$",
            r"$x(t) = 2{,}0\,t^2 + 4{,}0$",
            r"$x(t) = -2{,}0\,t^2 + 4{,}0\,t$",
            r"$x(t) = 4{,}0$",
        ],
        "droite": [
            r"$v = 4{,}0$ (constante)",
            r"$v(t) = 4{,}0\,t$",
            r"$v(t) = -4{,}0\,t + 4{,}0$",
            r"$v = 0$ (immobile)",
        ],
        "explication": r"""On dérive par rapport au temps, terme à terme :
- $(4{,}0\,t + 2{,}0)' = 4{,}0$ : vitesse constante, mouvement uniforme ;
- $(2{,}0\,t^2 + 4{,}0)' = 4{,}0\,t$ : la vitesse augmente ;
- $(-2{,}0\,t^2 + 4{,}0\,t)' = -4{,}0\,t + 4{,}0$ : la vitesse s'annule à $t = 1{,}0\ \mathrm{s}$, puis change de signe ;
- $(4{,}0)' = 0$ : le point reste à $x = 4{,}0\ \mathrm{m}$.

::: resultat
$4{,}0\,t + 2{,}0 \to 4{,}0$ ; $2{,}0\,t^2 + 4{,}0 \to 4{,}0\,t$ ; $-2{,}0\,t^2 + 4{,}0\,t \to -4{,}0\,t + 4{,}0$ ; $4{,}0 \to 0$.
:::

::: attention Erreur fréquente
Garder la constante en dérivant : la dérivée de $2{,}0$ ou de $4{,}0$ est nulle, la position de départ n'influe pas sur la vitesse.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vitesse sur une chronophotographie",
        "partie": "Le vecteur vitesse",
        "enonce": r"Un autoporteur, relié par un fil à un point fixe $O$, glisse sur une table horizontale. Ses positions sont enregistrées toutes les $\tau = 0{,}10\ \mathrm{s}$ (figure) ; on mesure, en vraie grandeur, $M_2M_4 = 9{,}6\ \mathrm{cm}$. Cocher les affirmations **vraies**.",
        "figure": "a5_enonce",
        "choix": [
            r"$v_3 \approx \dfrac{M_2M_4}{2\tau} \approx 0{,}48\ \mathrm{m\cdot s^{-1}}$",
            r"$v_3 \approx \dfrac{M_2M_4}{\tau} \approx 0{,}96\ \mathrm{m\cdot s^{-1}}$",
            r"$\vec{v}_3$ est tangent à la trajectoire en $M_3$ : il est parallèle à $(M_2M_4)$, dans le sens du mouvement.",
            r"$\vec{v}_3$ est porté par le fil, c'est-à-dire par la droite $(OM_3)$.",
            r"Les points sont régulièrement espacés : le vecteur vitesse est donc constant.",
        ],
        "bonnes": [0, 2],
        "explication": r"""- Entre $M_2$ et $M_4$, il s'écoule $2\tau = 0{,}20\ \mathrm{s}$ : $v_3 \approx \dfrac{0{,}096}{0{,}20} \approx 0{,}48\ \mathrm{m\cdot s^{-1}}$.
- Faux : $M_2$ et $M_4$ sont séparés de **deux** intervalles de temps.
- La corde $M_2M_4$ est parallèle à la tangente en $M_3$ (figure).
- Faux : le fil est perpendiculaire à la trajectoire, alors que la vitesse lui est tangente.
- Faux : la **valeur** de la vitesse est constante, mais sa **direction** tourne avec le fil.

::: resultat
Vraies : $v_3 \approx 0{,}48\ \mathrm{m\cdot s^{-1}}$ et $\vec{v}_3$ tangent en $M_3$.
:::

::: attention Erreur fréquente
Confondre « vitesse de valeur constante » et « vecteur vitesse constant » : sur un cercle, la direction de $\vec{v}$ change sans cesse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : accélération et mouvements rectilignes
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Accélération dans un virage",
        "partie": "Le vecteur accélération",
        "enonce": r"Une voiture prend un virage circulaire, compteur bloqué sur $50\ \mathrm{km\cdot h^{-1}}$ (figure). Son accélération est nulle, puisque sa vitesse ne change pas.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""La valeur de la vitesse est constante, mais sa direction change : en $P_1$ et en $P_2$, les vecteurs $\vec{v}_1$ et $\vec{v}_2$ ont la même longueur et des directions différentes. Leur différence $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$ n'est pas nulle : elle pointe vers le centre du virage, comme l'accélération.

::: resultat
Faux : une voiture qui tourne à vitesse constante accélère.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Accélération sur une chronophotographie",
        "partie": "Le vecteur accélération",
        "enonce": r"Un palet glisse sur une table et ralentit. Ses positions sont enregistrées toutes les $\tau = 0{,}10\ \mathrm{s}$ (figure, distances en vraie grandeur). Calculer la valeur de l'accélération au point $M_3$, en $\mathrm{m\cdot s^{-2}}$.",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["0.5"],
        "placeholder": "un nombre",
        "tolerance": 0.02,
        "acceptees": ["0,50", "(0,45-0,35)/0,2"],
        "refusees": ["0,1", "1"],
        "explication": r"""1. **Vitesse en $M_2$** : $v_2 = \dfrac{M_1M_3}{2\tau} = \dfrac{9{,}0 \times 10^{-2}}{0{,}20} = 0{,}45\ \mathrm{m\cdot s^{-1}}$.
2. **Vitesse en $M_4$** : $v_4 = \dfrac{M_3M_5}{2\tau} = \dfrac{7{,}0 \times 10^{-2}}{0{,}20} = 0{,}35\ \mathrm{m\cdot s^{-1}}$.
3. **Accélération en $M_3$** : les deux vitesses ont la même direction, donc
$$a_3 = \dfrac{v_2 - v_4}{2\tau} = \dfrac{0{,}10}{0{,}20}$$
$\vec{a}_3$ est de sens opposé au mouvement : le palet ralentit (figure).

::: resultat
$a_3 = 0{,}50\ \mathrm{m\cdot s^{-2}}$.
:::

::: attention Erreur fréquente
Diviser la variation de vitesse par $\tau$ ($1{,}0\ \mathrm{m\cdot s^{-2}}$) : les vitesses $v_2$ et $v_4$ sont séparées de $2\tau$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Distance et aire sous la courbe v(t)",
        "partie": "Mouvements rectilignes",
        "enonce": r"Le graphique donne la vitesse d'un ascenseur qui monte, sans s'arrêter, d'un étage à un autre. De quelle hauteur est-il monté ?",
        "figure": "b3_enonce",
        "choix": [r"$24\ \mathrm{m}$", r"$30\ \mathrm{m}$", r"$18\ \mathrm{m}$", r"$21\ \mathrm{m}$"],
        "bonne": 0,
        "explication": r"""La distance parcourue est l'aire sous la courbe $v(t)$ (figure) :
- démarrage (triangle) : $\tfrac{1}{2} \times 2 \times 3{,}0 = 3\ \mathrm{m}$ ;
- vitesse constante (rectangle) : $6 \times 3{,}0 = 18\ \mathrm{m}$ ;
- arrêt (triangle) : $\tfrac{1}{2} \times 2 \times 3{,}0 = 3\ \mathrm{m}$.

::: resultat
L'ascenseur est monté de $3 + 18 + 3 = 24\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Multiplier la vitesse maximale par la durée totale ($3{,}0 \times 10 = 30\ \mathrm{m}$) : pendant le démarrage et l'arrêt, l'ascenseur va moins vite.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Mouvement uniformément accéléré",
        "partie": "Mouvements rectilignes",
        "enonce": r"Un avion, parti du repos, accélère sur une piste rectiligne avec une accélération constante $a = 2{,}0\ \mathrm{m\cdot s^{-2}}$ ; il décolle à $80\ \mathrm{m\cdot s^{-1}}$ (figure). Cocher les affirmations **vraies**.",
        "figure": "b4_enonce",
        "choix": [
            r"La phase d'accélération dure $40\ \mathrm{s}$.",
            r"L'avion parcourt $1\,600\ \mathrm{m}$ avant de décoller.",
            r"L'avion parcourt $3\,200\ \mathrm{m}$ avant de décoller.",
            r"Le graphique de la position $x(t)$ est une droite.",
            r"À mi-distance, l'avion roule à $40\ \mathrm{m\cdot s^{-1}}$.",
        ],
        "bonnes": [0, 1],
        "explication": r"""- $v = a\,t$, donc $t = \dfrac{80}{2{,}0} = 40\ \mathrm{s}$.
- Relation sans le temps : $d = \dfrac{v^2}{2a} = \dfrac{6\,400}{4{,}0} = 1\,600\ \mathrm{m}$ ; c'est l'aire du triangle sous $v(t)$ (figure).
- Faux : $80 \times 40$ supposerait que l'avion roule à $80\ \mathrm{m\cdot s^{-1}}$ dès le départ.
- Faux : $x = \tfrac{1}{2}\,a\,t^2 = 1{,}0\,t^2$, c'est une parabole.
- Faux : à $800\ \mathrm{m}$, $v = \sqrt{2 \times 2{,}0 \times 800} \approx 57\ \mathrm{m\cdot s^{-1}}$ ; la vitesse de $40\ \mathrm{m\cdot s^{-1}}$ est atteinte au bout de $400\ \mathrm{m}$.

::: resultat
Vraies : la durée de $40\ \mathrm{s}$ et la distance de $1\,600\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Calculer la distance par « vitesse × durée » alors que la vitesse varie : on utilise $x = \tfrac{1}{2}\,a\,t^2$ ou $v^2 = 2\,a\,d$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Accéléré ou ralenti",
        "partie": "Le vecteur accélération",
        "enonce": r"Un ballon est lancé ; on a représenté ses vecteurs vitesse et accélération en trois points de sa trajectoire (figure). En quel(s) point(s) le mouvement est-il ralenti ?",
        "figure": "b5_enonce",
        "choix": [
            r"en A seulement",
            r"en D seulement",
            r"en A et en S",
            r"en aucun point, puisque $\vec{a}$ est le même partout",
        ],
        "bonne": 0,
        "explication": r"""On regarde l'angle entre $\vec{v}$ et $\vec{a}$, c'est-à-dire le signe de $\vec{v}\cdot\vec{a}$ (figure) :
- en A, l'angle est obtus : $\vec{v}\cdot\vec{a} < 0$, la vitesse diminue, le ballon monte en ralentissant ;
- en S, l'angle est droit : $\vec{v}\cdot\vec{a} = 0$, la vitesse est minimale à cet instant ;
- en D, l'angle est aigu : $\vec{v}\cdot\vec{a} > 0$, le ballon redescend en accélérant.

::: resultat
En A seulement.
:::

::: attention Erreur fréquente
Croire qu'une accélération constante donne un mouvement toujours accéléré : c'est l'angle entre $\vec{v}$ et $\vec{a}$ qui décide.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mouvement circulaire et repère de Frenet
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Accélération du mouvement circulaire uniforme",
        "partie": "Mouvement circulaire : le repère de Frenet",
        "enonce": r"Le point $M$ décrit d'un mouvement circulaire **uniforme** le cercle de centre $O$, dans le sens indiqué (figure). Quelle flèche peut représenter son vecteur accélération ?",
        "figure": "c1_enonce",
        "choix": [r"la flèche 1", r"la flèche 2", r"la flèche 3", r"la flèche 4"],
        "bonne": 1,
        "explication": r"""Le mouvement est uniforme : $a_t = \dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$. Il ne reste que la composante normale $a_n = \dfrac{v^2}{R}$, dirigée vers le centre, selon $\vec{u}_n$ (figure).
- La flèche 1 est tangente : c'est la direction de $\vec{v}$.
- La flèche 3 pointe vers l'extérieur : l'accélération n'a jamais ce sens.
- La flèche 4 penche vers l'avant : ce serait un mouvement circulaire accéléré.

::: resultat
La flèche 2 : l'accélération est centripète.
:::

::: attention Erreur fréquente
Croire qu'un mouvement uniforme n'a pas d'accélération : la direction de $\vec{v}$ change, donc $\vec{a} \neq \vec{0}$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Accélération centripète",
        "partie": "Mouvement circulaire : le repère de Frenet",
        "enonce": r"Pendant l'essorage, le tambour d'un lave-linge, de diamètre $D = 50\ \mathrm{cm}$, tourne à $1\,200$ tours par minute (figure). Calculer l'accélération d'une chaussette plaquée contre la paroi, en $\mathrm{m\cdot s^{-2}}$.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["3948"],
        "placeholder": "un nombre",
        "tolerance": 60,
        "acceptees": ["3950", "3,95*10^3", "4*pi^2*0,25/0,05^2"],
        "refusees": ["7896", "31,4", "987", "126"],
        "explication": r"""1. **Période** : $1\,200$ tours en $60\ \mathrm{s}$, donc $T = \dfrac{60}{1\,200} = 0{,}050\ \mathrm{s}$.
2. **Rayon** : $R = \dfrac{D}{2} = 0{,}25\ \mathrm{m}$.
3. **Vitesse** : $v = \dfrac{2\pi R}{T} = \dfrac{2\pi \times 0{,}25}{0{,}050} \approx 31{,}4\ \mathrm{m\cdot s^{-1}}$.
4. **Accélération** (mouvement circulaire uniforme) :
$$a = \dfrac{v^2}{R} = \dfrac{31{,}4^2}{0{,}25}$$

::: resultat
$a \approx 3{,}9 \times 10^{3}\ \mathrm{m\cdot s^{-2}}$, environ $400\,g$, dirigée vers l'axe du tambour.
:::

::: attention Erreur fréquente
Prendre le diamètre pour le rayon : on trouverait le double, $7{,}9 \times 10^{3}\ \mathrm{m\cdot s^{-2}}$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Direction du vecteur accélération",
        "partie": "Mouvement circulaire : le repère de Frenet",
        "enonce": r"Associer chaque mouvement au schéma qui le représente ($\vec{v}$ en bleu, $\vec{a}$ en orange, pointillés vers le centre du cercle).",
        "gauche": [
            r"circulaire, de plus en plus rapide",
            r"circulaire uniforme",
            r"circulaire, de plus en plus lent",
            r"rectiligne, de plus en plus lent",
        ],
        "droite_figures": ["c3_a", "c3_b", "c3_c", "c3_d"],
        "explication": r"""- Circulaire accéléré : $a_t > 0$, $\vec{a}$ penche vers l'avant (angle aigu avec $\vec{v}$).
- Circulaire uniforme : $a_t = 0$, $\vec{a}$ pointe vers le centre (angle droit).
- Circulaire ralenti : $a_t < 0$, $\vec{a}$ penche vers l'arrière (angle obtus).
- Rectiligne ralenti : pas de composante normale ; $\vec{a}$ est porté par la trajectoire, de sens opposé à $\vec{v}$.

::: resultat
Plus rapide : $\vec{a}$ vers l'avant ; uniforme : vers le centre ; plus lent : vers l'arrière ; rectiligne ralenti : opposé à $\vec{v}$.
:::

::: attention Erreur fréquente
Oublier la composante normale : sur un cercle, $\vec{a}$ n'est jamais tangent, il est toujours tourné vers l'intérieur du virage.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Ordres de grandeur d'accélérations",
        "partie": "Mouvement circulaire : le repère de Frenet",
        "enonce": r"Ces quatre mouvements sont circulaires et uniformes. Les ranger de la plus **petite** à la plus **grande** accélération.",
        "etapes": [
            r"une nacelle de grande roue : $R = 30\ \mathrm{m}$, un tour en $10\ \mathrm{min}$",
            r"un point de l'équateur, entraîné par la rotation de la Terre : $R = 6\,370\ \mathrm{km}$, un tour en $24\ \mathrm{h}$",
            r"une voiture dans un rond-point : $R = 25\ \mathrm{m}$, à $36\ \mathrm{km\cdot h^{-1}}$",
            r"le bout d'une pale de ventilateur : $R = 20\ \mathrm{cm}$, $1\,500$ tours par minute",
        ],
        "explication": r"""Avec $a = \dfrac{4\pi^2 R}{T^2}$ ou $a = \dfrac{v^2}{R}$, en unités SI :
- grande roue : $\dfrac{4\pi^2 \times 30}{600^2} \approx 3{,}3 \times 10^{-3}\ \mathrm{m\cdot s^{-2}}$ ;
- équateur : $\dfrac{4\pi^2 \times 6{,}37 \times 10^{6}}{86\,400^2} \approx 3{,}4 \times 10^{-2}\ \mathrm{m\cdot s^{-2}}$ ;
- rond-point : $v = 10\ \mathrm{m\cdot s^{-1}}$ et $\dfrac{10^2}{25} = 4{,}0\ \mathrm{m\cdot s^{-2}}$ ;
- ventilateur : $T = 0{,}040\ \mathrm{s}$ et $\dfrac{4\pi^2 \times 0{,}20}{0{,}040^2} \approx 4{,}9 \times 10^{3}\ \mathrm{m\cdot s^{-2}}$.

::: resultat
Grande roue, puis équateur, puis rond-point, puis ventilateur.
:::

::: attention Erreur fréquente
Se fier au rayon seul : la Terre a le plus grand rayon, mais elle tourne si lentement que l'accélération reste faible ; la période intervient au carré.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Accélération approchée avec Python",
        "partie": "Mouvement circulaire : le repère de Frenet",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
from math import cos, sin, pi
R, T, tau = 0.50, 2.0, 0.10
x = [R*cos(2*pi*i*tau/T) for i in range(3)]
y = [R*sin(2*pi*i*tau/T) for i in range(3)]
ax = (x[2] - 2*x[1] + x[0]) / tau**2
ay = (y[2] - 2*y[1] + y[0]) / tau**2
print(round((ax**2 + ay**2)**0.5, 1), round(4*pi**2*R/T**2, 1))
```""",
        "choix": [r"`4.9 4.9`", r"`1.6 4.9`", r"`4.9 9.9`", r"`0.0 4.9`"],
        "bonne": 0,
        "explication": r"""Le programme calcule trois positions d'un point qui tourne sur un cercle ($R = 0{,}50\ \mathrm{m}$, $T = 2{,}0\ \mathrm{s}$), à $\tau = 0{,}10\ \mathrm{s}$ d'intervalle, puis l'accélération approchée au point 1 : $a_x \approx \dfrac{x_2 - 2x_1 + x_0}{\tau^2}$, et de même pour $a_y$. Sa norme vaut environ $4{,}9\ \mathrm{m\cdot s^{-2}}$, comme la valeur exacte $\dfrac{4\pi^2 R}{T^2} = \dfrac{4\pi^2 \times 0{,}50}{4{,}0} \approx 4{,}9\ \mathrm{m\cdot s^{-2}}$ ; le vecteur est dirigé vers $O$ (figure).

::: resultat
Le programme affiche `4.9 4.9`.
:::

::: attention Erreur fréquente
Confondre vitesse et accélération : $\dfrac{2\pi R}{T} \approx 1{,}6\ \mathrm{m\cdot s^{-1}}$ est la vitesse. Oublier le carré de $T$ donnerait $9{,}9$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice444", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Position et vitesse",
        "intro": "Référentiel, trajectoire, équations horaires, vitesse dérivée de la position, vitesse sur une chronophotographie.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Accélération et mouvements rectilignes",
        "intro": "Accélération dans un virage, chronophotographie, aire sous v(t), mouvement uniformément accéléré, accéléré ou ralenti.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Mouvement circulaire et repère de Frenet",
        "intro": "Accélération centripète, composantes tangentielle et normale, ordres de grandeur, programme Python.",
        "duree": 8,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
