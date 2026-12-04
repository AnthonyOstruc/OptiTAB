# -*- coding: utf-8 -*-
"""Quiz du chapitre « Deuxième loi de Newton » (physique-chimie Terminale, notion 445).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (culbuto, barre et deux masses, voiture et objet suspendu, rond-point, palet, luge,
wagonnets, pentes, grue, lancer du marteau, méthode d'Euler). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_446.txt) ; données différentes du cours et des exercices.
"""

_CHAPITRE = {
    "notion": 445,
    "titre": "Deuxième loi de Newton",
    "parties": [
        "Système et centre de masse",
        "Référentiels galiléens",
        "La deuxième loi de Newton",
        "Des forces au mouvement, du mouvement aux forces",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : centre de masse et référentiels galiléens
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Situer le centre de masse",
        "partie": "Système et centre de masse",
        "enonce": r"Un culbuto est un jouet qui se redresse toujours : un corps creux et léger posé sur une base arrondie et lestée, donc lourde (figure). Le jouet est symétrique par rapport à son axe vertical. Quel point numéroté est le plus proche de son centre de masse $G$ ?",
        "figure": "a1_enonce",
        "choix": [
            r"le point 3, sur l'axe, dans la base lestée",
            r"le point 2, au milieu du jouet",
            r"le point 1, au centre de la tête",
            r"le point 4, dans la base, à côté de l'axe",
        ],
        "bonne": 0,
        "explication": r"""1. **Symétrie** : le jouet est symétrique par rapport à son axe vertical, donc $G$ est sur cet axe. Le point 4 est exclu.
2. **Parties lourdes** : $G$ se rapproche des parties les plus lourdes, ici la base lestée. Il est donc bas, au point 3 (figure).

C'est pour cela que le culbuto se redresse : quand on le penche, son poids, appliqué en $G$ très bas, le ramène vers la verticale.

::: resultat
Le point 3 : sur l'axe de symétrie, près de la base lourde.
:::

::: attention Erreur fréquente
Placer $G$ au milieu de l'objet (point 2) comme s'il était homogène : la répartition des masses compte, pas seulement la forme.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Mouvement du centre de masse",
        "partie": "Système et centre de masse",
        "enonce": r"On lance une clé plate en l'air en la faisant tournoyer. Ses extrémités décrivent des courbes compliquées, mais son centre de masse décrit une parabole (on néglige l'action de l'air).",
        "reponse": True,
        "explication": r"""Le centre de masse est justement le point dont le mouvement est le plus simple. La clé n'est soumise qu'à son poids : son centre de masse a le même mouvement qu'un petit objet lancé de la même façon, une parabole. Les autres points de la clé tournent en plus autour de $G$ : leurs trajectoires sont des boucles.

::: resultat
Vrai : le centre de masse décrit une parabole, même si la clé tourne sur elle-même.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Centre de masse de deux objets",
        "partie": "Système et centre de masse",
        "enonce": r"Deux boules de $2{,}0\ \mathrm{kg}$ et $4{,}0\ \mathrm{kg}$ sont fixées aux deux bouts d'une barre de $60\ \mathrm{cm}$, de masse négligeable (figure). On admet que $G$ partage la barre en deux longueurs inversement proportionnelles aux masses. À quelle distance de la boule de $2{,}0\ \mathrm{kg}$ se trouve $G$, en centimètres ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["40"],
        "placeholder": "en cm",
        "tolerance": 0.5,
        "acceptees": ["40,0", "60*2/3"],
        "refusees": ["20", "30"],
        "explication": r"""1. **Rapport des distances** : la boule de $4{,}0\ \mathrm{kg}$ est deux fois plus lourde, donc $G$ est deux fois plus près d'elle : $d_2 = \dfrac{d_1}{2}$.
2. **Longueur totale** : $d_1 + d_2 = 60\ \mathrm{cm}$, soit $\dfrac{3}{2}\,d_1 = 60$, donc $d_1 = 40\ \mathrm{cm}$ et $d_2 = 20\ \mathrm{cm}$ (figure).
3. **Contrôle** : $2{,}0 \times 40 = 4{,}0 \times 20 = 80$ : les produits masse × distance sont égaux.

::: resultat
$G$ est à $40\ \mathrm{cm}$ de la boule de $2{,}0\ \mathrm{kg}$ (et à $20\ \mathrm{cm}$ de l'autre).
:::

::: attention Erreur fréquente
Répondre $20\ \mathrm{cm}$ : c'est la distance à la boule **lourde**. $G$ est toujours plus près de la masse la plus grande.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir un référentiel galiléen",
        "partie": "Référentiels galiléens",
        "enonce": r"Associer chaque mouvement étudié au référentiel galiléen adapté.",
        "gauche": [
            r"une balle de tennis pendant un service",
            r"un satellite GPS autour de la Terre",
            r"la planète Mars autour du Soleil",
            r"une bille posée sur la tablette d'un train qui roule en ligne droite à vitesse constante",
        ],
        "droite": [
            r"le référentiel terrestre",
            r"le référentiel géocentrique",
            r"le référentiel héliocentrique",
            r"le référentiel du train",
        ],
        "explication": r"""- Le service dure une fraction de seconde, à l'échelle d'un court : le référentiel **terrestre** est galiléen pour ce mouvement court.
- Un satellite tourne autour de la Terre en quelques heures : on utilise le référentiel **géocentrique** (centre de la Terre, axes vers des étoiles lointaines).
- Mars tourne autour du Soleil : référentiel **héliocentrique**.
- Le train est en mouvement **rectiligne uniforme** par rapport au sol : son référentiel est galiléen lui aussi, la bille y reste immobile.

::: resultat
Terrestre ; géocentrique ; héliocentrique ; référentiel du train.
:::

::: attention Erreur fréquente
Croire qu'un référentiel en mouvement n'est jamais galiléen : seul un référentiel qui **accélère** (freinage, virage, démarrage) ne l'est pas.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un référentiel qui n'est pas galiléen",
        "partie": "Référentiels galiléens",
        "enonce": r"Une voiture roule en ligne droite sur une route horizontale. Un petit objet, suspendu au rétroviseur par un fil, reste immobile par rapport à la voiture, mais le fil est incliné vers l'arrière (figure). Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            r"Dans le référentiel de la voiture, l'objet est immobile alors que les forces $\vec{P}$ et $\vec{T}$ ne se compensent pas : ce référentiel n'est pas galiléen.",
            r"Dans le référentiel terrestre, $\vec{P} + \vec{T}$ est horizontale et dirigée vers l'avant : la voiture accélère.",
            r"La voiture roule à vitesse constante : c'est la vitesse qui incline le fil.",
            r"Dans le référentiel terrestre, une force horizontale pousse l'objet vers l'arrière.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Forces** : l'objet n'est soumis qu'à son poids $\vec{P}$ (vertical) et à la tension $\vec{T}$ du fil (le long du fil incliné). Ces deux forces ne sont pas opposées : leur somme n'est pas nulle.
2. **Référentiel de la voiture** : l'objet y est immobile malgré $\vec{P} + \vec{T} \neq \vec{0}$ ; le principe d'inertie n'y est pas vérifié, ce référentiel n'est pas galiléen.
3. **Référentiel terrestre**, galiléen : $\vec{P} + \vec{T} = m\,\vec{a}$. La somme est horizontale, vers l'avant (figure) : l'objet, comme la voiture, accélère vers l'avant.

::: resultat
Justes : le référentiel de la voiture n'est pas galiléen ; dans le référentiel terrestre, $\vec{P} + \vec{T}$ est horizontale et dirigée vers l'avant : la voiture accélère.
:::

::: attention Erreur fréquente
Inventer une force qui « pousse vers l'arrière » : dans le référentiel terrestre, il n'y en a pas. Le fil penche parce que l'objet « traîne » derrière le point d'attache, et une vitesse constante en ligne droite laisserait le fil vertical.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la deuxième loi de Newton
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vitesse constante et forces",
        "partie": "La deuxième loi de Newton",
        "enonce": r"Un cycliste fait le tour d'un rond-point en gardant une vitesse de valeur constante (figure, vue de dessus). La somme des forces qui s'exercent sur lui est nulle.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""La **valeur** de la vitesse est constante, mais sa **direction** change à chaque instant : le vecteur vitesse varie, donc l'accélération n'est pas nulle. Elle est dirigée vers le centre du rond-point. D'après la deuxième loi, $\sum\vec{F} = m\,\vec{a} \neq \vec{0}$ : la somme des forces est dirigée vers le centre (figure). C'est le frottement latéral des pneus sur la route qui la fournit.

::: resultat
Faux : la somme des forces est dirigée vers le centre du rond-point.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Bilan des forces",
        "partie": "La deuxième loi de Newton",
        "enonce": r"Un palet de hockey glisse sur la glace vers la droite en ralentissant. Quel schéma représente correctement les forces qui s'exercent sur lui ?",
        "choix_figures": ["b2_a", "b2_b", "b2_c", "b2_d"],
        "bonne": 0,
        "explication": r"""1. **Forces verticales** : le poids $\vec{P}$ et la réaction $\vec{R}$ de la glace se compensent, puisque le palet ne décolle pas et ne s'enfonce pas.
2. **Force horizontale** : le palet ralentit, donc son accélération est dirigée vers l'arrière, et la somme des forces aussi. La seule force horizontale est le frottement $\vec{f}$, opposé au mouvement (figure).
3. **Aucune force « du mouvement »** : une fois lâché par la crosse, plus rien ne pousse le palet vers l'avant.

::: resultat
Le premier schéma : $\vec{P}$, $\vec{R}$ et un frottement $\vec{f}$ vers l'arrière.
:::

::: attention Erreur fréquente
Dessiner une force vers l'avant « parce que le palet avance » (deuxième schéma) : une force fait varier la vitesse, elle n'est pas nécessaire pour avancer.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Accélération à partir des forces",
        "partie": "La deuxième loi de Newton",
        "enonce": r"Un enfant tire horizontalement une luge chargée, de masse totale $m = 15\ \mathrm{kg}$, avec une corde : $F = 30\ \mathrm{N}$. La neige exerce un frottement $f = 6{,}0\ \mathrm{N}$ (figure). Calculer l'accélération de la luge, en $\mathrm{m\cdot s^{-2}}$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["1.6"],
        "placeholder": "en m/s²",
        "tolerance": 0.02,
        "acceptees": ["1,6", "24/15"],
        "refusees": ["2", "2.4", "24"],
        "explication": r"""1. **Système** : la luge chargée ; **référentiel** terrestre, galiléen.
2. **Forces** : poids et réaction de la neige, verticaux, se compensent ; $\vec{F}$ vers l'avant et $\vec{f}$ vers l'arrière.
3. **Projection** sur l'axe horizontal orienté vers l'avant :
$$F - f = m\,a \quad\text{donc}\quad a = \frac{30 - 6{,}0}{15} = \frac{24}{15}$$

::: resultat
$a = 1{,}6\ \mathrm{m\cdot s^{-2}}$, vers l'avant.
:::

::: attention Erreur fréquente
Oublier le frottement ($a = 30/15 = 2{,}0$) ou l'ajouter à la traction ($36/15 = 2{,}4$) : les forces s'ajoutent comme des **vecteurs**, et le frottement est opposé au mouvement.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode",
        "partie": "La deuxième loi de Newton",
        "enonce": r"On cherche la tension du câble d'une benne de chantier qui démarre vers le haut. Remettre les étapes de la résolution dans l'ordre.",
        "etapes": [
            r"Choisir le système (la benne) et le référentiel terrestre, supposé galiléen",
            r"Faire le bilan des forces : poids $\vec{P}$ et tension $\vec{T}$ du câble, sur un schéma",
            r"Écrire la deuxième loi : $\vec{P} + \vec{T} = m\,\vec{a}$",
            r"Projeter sur un axe vertical orienté vers le haut : $T - m\,g = m\,a$",
            r"Résoudre : $T = m\,(g + a)$",
        ],
        "explication": r"""On définit d'abord **sur quoi** et **dans quel référentiel** on travaille, puis on liste les forces ; la loi vectorielle vient ensuite, et la projection la transforme en une équation entre valeurs, que l'on résout.

::: resultat
Système et référentiel, bilan des forces, loi vectorielle, projection, résolution.
:::

::: attention Erreur fréquente
Écrire directement $T = m\,a$ sans bilan des forces : on oublie alors le poids, et l'on trouve une tension bien trop faible.
:::""",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Choisir le système",
        "partie": "La deuxième loi de Newton",
        "enonce": r"Deux wagonnets A ($300\ \mathrm{kg}$) et B ($200\ \mathrm{kg}$), reliés par une attache, roulent sur des rails horizontaux. Une force horizontale $F = 800\ \mathrm{N}$ tire A ; on néglige les frottements (figure). Quelle est la valeur de la force exercée par l'attache sur B ?",
        "figure": "b5_enonce",
        "choix": [r"$320\ \mathrm{N}$", r"$800\ \mathrm{N}$", r"$480\ \mathrm{N}$", r"$0\ \mathrm{N}$"],
        "bonne": 0,
        "explication": r"""1. **Système {A + B}** : la force de l'attache est intérieure, elle n'apparaît pas. Selon l'axe du mouvement : $F = (m_A + m_B)\,a$, d'où $a = \dfrac{800}{500} = 1{,}6\ \mathrm{m\cdot s^{-2}}$.
2. **Système {B}** : la force $\vec{T}$ de l'attache devient extérieure ; c'est la seule force horizontale : $T = m_B\,a = 200 \times 1{,}6$ (figure).
3. **Contrôle avec {A}** : $F - T = 800 - 320 = 480\ \mathrm{N} = m_A\,a = 300 \times 1{,}6$.

::: resultat
$T = 320\ \mathrm{N}$.
:::

::: attention Erreur fréquente
Croire que l'attache transmet toute la force ($800\ \mathrm{N}$) : une partie de $F$ sert à accélérer A lui-même ($480\ \mathrm{N}$).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : des forces au mouvement, du mouvement aux forces
    {
        "id": "c1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Glissade sur une pente",
        "partie": "Des forces au mouvement, du mouvement aux forces",
        "enonce": r"Une luge de $30\ \mathrm{kg}$ glisse sans frottement sur une pente rectiligne inclinée de $\alpha = 12^\circ$ (figure). Calculer son accélération, en $\mathrm{m\cdot s^{-2}}$ ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$).",
        "figure": "c1_enonce",
        "nature": "nombre",
        "reponses": ["2.0"],
        "placeholder": "en m/s²",
        "tolerance": 0.06,
        "acceptees": ["2,04", "2.04", "2"],
        "refusees": ["9.6", "9.81", "61"],
        "explication": r"""1. **Forces** : le poids $\vec{P}$ et la réaction normale $\vec{R}$, perpendiculaire à la pente (figure).
2. **Projection sur l'axe de la pente**, vers le bas : $R_x = 0$ et $P_x = m\,g\sin\alpha$, donc $m\,a = m\,g\sin\alpha$.
3. **Calcul** : $a = g\sin\alpha = 9{,}81 \times \sin 12^\circ \approx 2{,}04\ \mathrm{m\cdot s^{-2}}$. La masse se simplifie : elle ne sert pas.

::: resultat
$a \approx 2{,}0\ \mathrm{m\cdot s^{-2}}$, le long de la pente, vers le bas.
:::

::: attention Erreur fréquente
Prendre $g\cos\alpha \approx 9{,}6$ : sur une piste presque horizontale, l'accélération serait presque $g$, ce qui est absurde. Vérification : pour $\alpha = 0$, il faut trouver $0$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Du mouvement aux forces",
        "partie": "Des forces au mouvement, du mouvement aux forces",
        "enonce": r"Une grue soulève une caisse de $120\ \mathrm{kg}$ avec une accélération de $0{,}50\ \mathrm{m\cdot s^{-2}}$ dirigée vers le haut (figure). Quelle est la tension du câble ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$) ?",
        "figure": "c2_enonce",
        "choix": [
            r"$1{,}24 \times 10^{3}\ \mathrm{N}$",
            r"$1{,}18 \times 10^{3}\ \mathrm{N}$",
            r"$1{,}12 \times 10^{3}\ \mathrm{N}$",
            r"$60\ \mathrm{N}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Forces** sur la caisse : poids $\vec{P}$ vers le bas, tension $\vec{T}$ vers le haut.
2. **Projection** sur un axe vertical vers le haut : $T - m\,g = m\,a$.
3. **Calcul** : $T = m\,(g + a) = 120 \times (9{,}81 + 0{,}50) \approx 1{,}24 \times 10^{3}\ \mathrm{N}$. La tension est un peu plus grande que le poids ($1{,}18 \times 10^{3}\ \mathrm{N}$) : c'est l'excès qui accélère la caisse (figure).

::: resultat
$T \approx 1{,}24 \times 10^{3}\ \mathrm{N}$.
:::

::: attention Erreur fréquente
Écrire $T = m\,g$ (vrai seulement à vitesse constante) ou $T = m\,a = 60\ \mathrm{N}$ en oubliant le poids. Un signe faux donne $m\,(g - a) \approx 1{,}12 \times 10^{3}\ \mathrm{N}$, le cas d'une caisse qui accélère vers le bas.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Mouvement circulaire uniforme",
        "partie": "Des forces au mouvement, du mouvement aux forces",
        "enonce": r"Au lancer du marteau, le boulet ($m = 7{,}26\ \mathrm{kg}$) tourne sur un cercle de rayon $R = 1{,}2\ \mathrm{m}$ à la vitesse constante $v = 20\ \mathrm{m\cdot s^{-1}}$ (figure, vue de dessus). On ne tient compte que des forces horizontales : quelle est la tension du câble ?",
        "figure": "c3_enonce",
        "choix": [
            r"$2{,}4 \times 10^{3}\ \mathrm{N}$, vers le centre",
            r"$1{,}2 \times 10^{2}\ \mathrm{N}$, vers le centre",
            r"$3{,}5 \times 10^{3}\ \mathrm{N}$, vers le centre",
            r"$0\ \mathrm{N}$, car la vitesse est constante",
        ],
        "bonne": 0,
        "explication": r"""1. **Mouvement** : circulaire uniforme, donc accélération dirigée vers le centre, de valeur $a = \dfrac{v^2}{R}$.
2. **Deuxième loi** : la tension est la seule force horizontale, $T = m\,\dfrac{v^2}{R} = 7{,}26 \times \dfrac{20^2}{1{,}2} \approx 2{,}4 \times 10^{3}\ \mathrm{N}$, dirigée vers le centre (figure).
3. **Au lâcher** : plus aucune force horizontale, le boulet part en ligne droite, selon la tangente, dans la direction de $\vec{v}$.

::: resultat
$T \approx 2{,}4 \times 10^{3}\ \mathrm{N}$, vers le centre : plus de $30$ fois le poids du boulet.
:::

::: attention Erreur fréquente
Oublier le carré ($m\,v/R \approx 1{,}2 \times 10^{2}$) ou multiplier par $R$ au lieu de diviser ($3{,}5 \times 10^{3}$). Et en virage, une vitesse de valeur constante n'empêche pas l'accélération.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Méthode d'Euler",
        "partie": "Des forces au mouvement, du mouvement aux forces",
        "enonce": r"""Une balle en mousse de $20\ \mathrm{g}$ tombe dans l'air ; le frottement vaut $f = k\,v$, avec $k = 0{,}050\ \mathrm{kg\cdot s^{-1}}$. Sur un axe vertical vers le bas, la deuxième loi donne $a = g - \dfrac{k}{m}\,v$. Qu'affiche le programme suivant ?

```python
g, m, k, dt = 9.81, 0.020, 0.050, 0.1
v = 0
for i in range(3):
    a = g - k / m * v
    v = v + a * dt
print(round(v, 2))
```""",
        "choix": [r"`2.27`", r"`2.94`", r"`3.92`", r"`0.98`"],
        "bonne": 0,
        "explication": r"""Le programme avance de trois pas de $0{,}1\ \mathrm{s}$, en recalculant l'accélération avec la vitesse du moment ($k/m = 2{,}5\ \mathrm{s^{-1}}$) :
- pas 1 : $a = 9{,}81$, $v \approx 0{,}98\ \mathrm{m\cdot s^{-1}}$ ;
- pas 2 : $a = 9{,}81 - 2{,}5 \times 0{,}98 \approx 7{,}36$, $v \approx 1{,}72\ \mathrm{m\cdot s^{-1}}$ ;
- pas 3 : $a = 9{,}81 - 2{,}5 \times 1{,}72 \approx 5{,}52$, $v \approx 2{,}27\ \mathrm{m\cdot s^{-1}}$.

En poursuivant, la vitesse tend vers $\dfrac{m\,g}{k} \approx 3{,}9\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
Le programme affiche `2.27`.
:::

::: attention Erreur fréquente
Garder $a = g$ à chaque pas ($2{,}94$, chute libre) : le frottement grandit avec la vitesse, il faut recalculer $a$ dans la boucle. $3{,}92$ est la vitesse limite, atteinte bien plus tard.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Équilibre sur une pente",
        "partie": "Des forces au mouvement, du mouvement aux forces",
        "enonce": r"Une voiture de $1\,000\ \mathrm{kg}$ est garée, immobile, dans une rue en pente de $\alpha = 10^\circ$ (figure). Calculer la force de frottement qui l'empêche de glisser, en newtons ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$).",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["1700"],
        "placeholder": "en N",
        "tolerance": 15,
        "acceptees": ["1703", "1704", "1703,5", "1,7*10^3"],
        "refusees": ["9661", "9810", "1730"],
        "explication": r"""1. **Système** : la voiture, immobile dans le référentiel terrestre : $\vec{a} = \vec{0}$, donc $\vec{P} + \vec{R} + \vec{f} = \vec{0}$.
2. **Projection le long de la pente**, vers le bas : $m\,g\sin\alpha - f = 0$.
3. **Calcul** : $f = 1\,000 \times 9{,}81 \times \sin 10^\circ \approx 1{,}70 \times 10^{3}\ \mathrm{N}$, dirigée vers le haut de la pente (figure).

::: resultat
$f \approx 1{,}7 \times 10^{3}\ \mathrm{N}$, vers le haut de la pente.
:::

::: attention Erreur fréquente
Prendre $m\,g\cos\alpha \approx 9{,}66 \times 10^{3}\ \mathrm{N}$ : c'est la valeur de la réaction normale $R$, perpendiculaire à la pente. Ou calculer avec un angle en radians au lieu de degrés.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice445", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Centre de masse et référentiels galiléens",
        "intro": "Situer le centre de masse, son mouvement, choisir un référentiel galiléen, reconnaître un référentiel qui ne l'est pas.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La deuxième loi de Newton",
        "intro": "Forces et accélération, bilan des forces, calcul d'une accélération, méthode de résolution, choix du système.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Des forces au mouvement, du mouvement aux forces",
        "intro": "Pente sans frottement, câble d'une grue, lancer du marteau, méthode d'Euler, voiture garée en pente.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
