# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Le principe d’inertie » (physique-chimie Seconde, notion 510).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un drone de 4,0 kg (dont un colis de 1,5 kg) vole à 8,0 m/s constants ; frottement de l'air 12 N ; il lâche le colis :
|P + f| = √(39,2² + 12²) ≈ 41 N ; force des hélices ≈ 41 N vers le haut et l'avant ; colis en chute libre relevé
toutes les 0,20 s : Δv = (0 ; −2,0) m/s ≈ g Δt ; drone allégé : somme 14,7 N vers le haut, Δv ≈ 0,59 m/s en 0,10 s ;
programme Python des variations de vitesse verticale. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Système et somme des forces",
    "Le principe d’inertie",
    "Variation du vecteur vitesse et somme des forces",
    "La chute libre",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un drone lâche un colis",
    "intro": "Une épreuve en 8 questions : modèle du point, somme des forces, principe d'inertie, variation du vecteur vitesse, chute libre et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV],
    "contexte": r"""Un drone de livraison, de masse totale $4{,}0$ kg dont un colis de $1{,}5$ kg, vole horizontalement, en ligne droite, à $8{,}0$ m/s constants. Il subit son poids, une force de frottement de l'air de $12$ N, horizontale, vers l'arrière, et la force exercée par l'air sur ses hélices. Au-dessus du point de livraison, il lâche le colis ; une caméra relève la position du colis toutes les $0{,}20$ s. Les actions de l'air sur le colis sont négligées (figure).

| Point | $t$ (s) | $x$ (m) | $y$ (m) |
|---|---|---|---|
| $\mathrm{M_0}$ | $0$ | $0$ | $20{,}00$ |
| $\mathrm{M_1}$ | $0{,}20$ | $1{,}6$ | $19{,}80$ |
| $\mathrm{M_2}$ | $0{,}40$ | $3{,}2$ | $19{,}22$ |
| $\mathrm{M_3}$ | $0{,}60$ | $4{,}8$ | $18{,}24$ |
| $\mathrm{M_4}$ | $0{,}80$ | $6{,}4$ | $16{,}86$ |

Données : $g = 9{,}8$ N/kg ; l'axe $y$ est vertical, orienté vers le haut.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le vol à vitesse constante",
            "partie": _II,
            "enonce": r"Avant le largage, le drone vole en ligne droite à vitesse constante. D'après le principe d'inertie :",
            "choix": [
                "les forces qui s'exercent sur le drone se compensent",
                "aucune force ne s'exerce sur le drone",
                "une force vers l'avant l'emporte sur le frottement de l'air, sinon le drone s'arrêterait",
                "le poids du drone l'emporte sur les autres forces",
            ],
            "bonne": 0,
            "explication": r"""1. **Le mouvement** : trajectoire droite et vitesse constante : le mouvement du drone est rectiligne uniforme (figure).
2. **Le principe d'inertie** : dans le référentiel terrestre, un mouvement rectiligne uniforme signifie que les forces se compensent : $\sum\vec{F} = \vec{0}$.
3. **Pas d'absence de force** : le drone subit bien trois forces (poids, frottement, action de l'air sur les hélices), mais leur somme est nulle.

::: resultat
Les forces qui s'exercent sur le drone se compensent.
:::

::: attention Erreur fréquente
Croire qu'il faut une force « en plus » vers l'avant pour avancer : à vitesse constante, l'action des hélices compense seulement le poids et le frottement ; aucune force ne l'emporte.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le drone modélisé par un point",
            "partie": _I,
            "enonce": r"Pour étudier le mouvement d'ensemble du drone, on le modélise par son centre de gravité G, auquel on attribue toute sa masse ; toutes les forces sont alors représentées à partir de G.",
            "reponse": True,
            "explication": r"""1. **Le modèle du point** : pour étudier la trajectoire et la vitesse d'un système, on le réduit à son centre de gravité G, qui porte toute la masse (figure).
2. **Les forces** : dans ce modèle, le poids, le frottement et l'action de l'air sur les hélices partent tous de G.
3. **Ce que l'on perd** : la rotation des hélices et l'inclinaison du drone ne sont plus décrites ; seul le mouvement d'ensemble l'est. L'affirmation est vraie.

::: resultat
Vrai : modélisé par le point G, qui porte toute la masse, le drone a toutes ses forces représentées à partir de G.
:::

::: attention Erreur fréquente
Faire partir chaque force de l'endroit où elle agit sur le vrai drone (hélices, carrosserie) alors qu'on a choisi le modèle du point : dans ce modèle, toutes les forces partent de G.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La somme du poids et du frottement",
            "partie": _I,
            "enonce": r"Calculer la norme de la somme $\vec{P} + \vec{f}$ du poids du drone (avant le largage) et de la force de frottement de l'air, en N.",
            "nature": "nombre",
            "reponses": ["41"],
            "acceptees": ["41", "41,0", "40,99"],
            "refusees": ["51,2", "27,2", "39,2"],
            "tolerance": 0.5,
            "unite": "N",
            "placeholder": "norme",
            "explication": r"""1. **Le poids** : $P = m\,g = 4{,}0 \times 9{,}8 = 39{,}2$ N, vertical, vers le bas (figure).
2. **Bout à bout** : $\vec{P}$ est vertical, $\vec{f}$ horizontal : mis bout à bout, ils forment un triangle rectangle ; la somme en est l'hypoténuse.
3. **Pythagore** : $\sqrt{39{,}2^2 + 12^2} = \sqrt{1\,680{,}64} \approx 41$ N.

::: resultat
$\|\vec{P} + \vec{f}\| \approx 41$ N.
:::

::: attention Erreur fréquente
Additionner les normes, $39{,}2 + 12 = 51{,}2$ N : ce n'est juste que pour deux forces de même direction et de même sens ; ici, elles sont perpendiculaires.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'action de l'air sur les hélices",
            "partie": _II,
            "enonce": r"Avant le largage, quelle est la force $\vec{F}$ exercée par l'air sur les hélices ?",
            "choix": [
                r"environ $41$ N, inclinée vers le haut et vers l'avant",
                r"$39{,}2$ N, verticale, vers le haut",
                r"environ $41$ N, inclinée vers le bas et vers l'arrière",
                r"$51{,}2$ N, inclinée vers le haut et vers l'avant",
            ],
            "bonne": 0,
            "explication": r"""1. **Le principe d'inertie** : les forces se compensent : $\vec{F} + \vec{P} + \vec{f} = \vec{0}$, donc $\vec{F} = -(\vec{P} + \vec{f})$ (figure).
2. **La norme** : $F = \|\vec{P} + \vec{f}\| \approx 41$ N.
3. **Le sens** : $\vec{P} + \vec{f}$ pointe vers le bas et vers l'arrière ; $\vec{F}$ est opposée : vers le haut et vers l'avant.

::: resultat
Environ $41$ N, inclinée vers le haut et vers l'avant.
:::

::: attention Erreur fréquente
Compenser seulement le poids ($39{,}2$ N vers le haut) : le frottement de l'air doit aussi être compensé ; c'est pourquoi un drone s'incline vers l'avant pour avancer à vitesse constante.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La variation de vitesse du colis",
            "partie": _III,
            "enonce": r"Calculer les coordonnées de $\vec{v}_1$ (entre $\mathrm{M_1}$ et $\mathrm{M_2}$) et de $\vec{v}_2$ (entre $\mathrm{M_2}$ et $\mathrm{M_3}$), puis la norme de $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$, en m/s.",
            "nature": "nombre",
            "reponses": ["2,0"],
            "acceptees": ["2,0", "2", "1,96"],
            "refusees": ["4,9", "0,40", "8,0"],
            "tolerance": 0.1,
            "unite": "m/s",
            "placeholder": "norme",
            "explication": r"""1. **Les vitesses** : $\vec{v}_1\left(\dfrac{3{,}2 - 1{,}6}{0{,}20} \,;\, \dfrac{19{,}22 - 19{,}80}{0{,}20}\right) = (8{,}0 \,;\, -2{,}9)$ et $\vec{v}_2\left(\dfrac{4{,}8 - 3{,}2}{0{,}20} \,;\, \dfrac{18{,}24 - 19{,}22}{0{,}20}\right) = (8{,}0 \,;\, -4{,}9)$, en m/s (figure).
2. **La variation** : $\Delta\vec{v}\,(8{,}0 - 8{,}0 \,;\, -4{,}9 - (-2{,}9)) = (0 \,;\, -2{,}0)$.
3. **La norme** : $\Delta v = 2{,}0$ m/s ; $\Delta\vec{v}$ est vertical, vers le bas.

::: resultat
$\Delta v = 2{,}0$ m/s.
:::

::: attention Erreur fréquente
Soustraire les déplacements sans diviser par $\Delta t$ : $-0{,}98 - (-0{,}58) = -0{,}40$ ; ce sont des mètres, pas des m/s ; il faut d'abord calculer chaque vitesse.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La chute libre du colis",
            "partie": _IV,
            "enonce": r"Le drone continue à $8{,}0$ m/s après le largage. Cocher les affirmations vraies sur la chute du colis.",
            "choix": [
                r"$\Delta\vec{v}$ est vertical, vers le bas, de norme proche de $g\,\Delta t \approx 1{,}96$ m/s.",
                "La composante horizontale de la vitesse du colis diminue à chaque intervalle.",
                r"Un colis deux fois plus lourd aurait le même $\Delta\vec{v}$.",
                "Juste après le largage, la vitesse du colis est nulle.",
                "Le colis reste à chaque instant à la verticale du drone.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La chute libre** : le colis ne subit que son poids ; $\Delta\vec{v}$ est vertical, vers le bas, et $\Delta v \approx g\,\Delta t = 9{,}8 \times 0{,}20 = 1{,}96$ m/s (vrai), indépendant de la masse (vrai) (figure).
2. **L'horizontale** : aucune force horizontale : $v_x$ reste $8{,}0$ m/s (faux) ; au largage, le colis a déjà la vitesse du drone, $8{,}0$ m/s : elle n'est pas nulle (faux).
3. **À la verticale du drone** : colis et drone avancent tous deux de $1{,}6$ m toutes les $0{,}20$ s : le colis reste sous le drone (vrai).

::: resultat
Vraies : $\Delta\vec{v}$ est vertical, vers le bas, de norme proche de $1{,}96$ m/s ; un colis deux fois plus lourd aurait le même $\Delta\vec{v}$ ; le colis reste à la verticale du drone.
:::

::: attention Erreur fréquente
Croire que le colis « reste en arrière » ou tombe à la verticale du point de largage : par inertie, il garde sa vitesse horizontale de $8{,}0$ m/s ; seule sa vitesse verticale change.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le drone allégé",
            "partie": _III,
            "enonce": r"Juste après le largage, la force $\vec{F}$ exercée par l'air sur les hélices et le frottement $\vec{f}$ n'ont pas encore changé ; la masse du drone n'est plus que $2{,}5$ kg. Cocher les affirmations vraies.",
            "choix": [
                "Les forces qui s'exercent sur le drone ne se compensent plus.",
                r"La somme des forces est verticale, vers le haut, de norme $14{,}7$ N.",
                "Le drone continue en ligne droite à vitesse constante.",
                r"En $0{,}10$ s, la vitesse du drone varie d'environ $0{,}59$ m/s.",
                r"Le vecteur $\Delta\vec{v}$ du drone est dirigé vers l'avant.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le nouveau poids** : $P' = 2{,}5 \times 9{,}8 = 24{,}5$ N ; $\vec{F}$ compensait $\vec{P} + \vec{f}$ avec $P = 39{,}2$ N : il manque $39{,}2 - 24{,}5 = 14{,}7$ N vers le bas (figure).
2. **La somme** : $\sum\vec{F} = \vec{F} + \vec{P'} + \vec{f}$ est verticale, vers le haut, de norme $14{,}7$ N (vrai) : les forces ne se compensent plus (vrai), le mouvement n'est plus rectiligne uniforme (faux).
3. **La relation approchée** : $\Delta\vec{v}$ a le sens de $\sum\vec{F}$, vers le haut (faux pour l'avant) ; $\Delta v \approx \dfrac{14{,}7 \times 0{,}10}{2{,}5} \approx 0{,}59$ m/s (vrai).

::: resultat
Vraies : les forces ne se compensent plus ; la somme des forces est verticale, vers le haut, de norme $14{,}7$ N ; en $0{,}10$ s, la vitesse varie d'environ $0{,}59$ m/s.
:::

::: attention Erreur fréquente
Diviser par la masse avant le largage ($4{,}0$ kg) : la relation $m\,\Delta\vec{v} \approx \sum\vec{F} \times \Delta t$ s'applique au système étudié, le drone seul, de $2{,}5$ kg.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les variations de vitesse en Python",
            "partie": _IV,
            "enonce": r"""Le programme suivant reprend les altitudes du colis (en m) et calcule les variations successives de sa vitesse verticale.

```python
dt = 0.20
y = [20.00, 19.80, 19.22,
     18.24, 16.86]
for i in range(3):
    v1 = (y[i+1] - y[i]) / dt
    v2 = (y[i+2] - y[i+1]) / dt
    print(round(v2 - v1, 1))
```

Cocher les affirmations vraies.""",
            "choix": [
                r"Les valeurs affichées sont négatives car $\Delta\vec{v}$ est dirigé vers le bas et l'axe $y$ vers le haut.",
                r"Les valeurs affichées sont proches de $-g\,\Delta t \approx -1{,}96$ m/s.",
                "Le programme affiche quatre lignes.",
                r"La première valeur, $-1{,}9$, prouve que le colis n'est pas en chute libre au début.",
                "Un programme semblable, appliqué aux abscisses x, afficherait des variations nulles.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **L'affichage** : la boucle tourne $3$ fois (pas $4$, faux) et affiche `-1.9`, `-2.0`, `-2.0` (figure).
2. **Le signe et la valeur** : $y$ est orienté vers le haut et $\Delta\vec{v}$ vers le bas : valeurs négatives (vrai), proches de $-9{,}8 \times 0{,}20 = -1{,}96$ (vrai) ; l'écart de $-1{,}9$ vient des positions arrondies au centimètre, pas d'une autre force (faux).
3. **L'horizontale** : les abscisses augmentent toujours de $1{,}6$ m : $v_x = 8{,}0$ m/s à chaque intervalle, donc des variations nulles (vrai).

::: resultat
Vraies : les valeurs sont négatives car $\Delta\vec{v}$ est vers le bas et l'axe $y$ vers le haut ; elles sont proches de $-1{,}96$ m/s ; appliqué aux abscisses, le programme afficherait des variations nulles.
:::

::: attention Erreur fréquente
Compter les lignes affichées d'après la longueur de la liste : `range(3)` donne $i = 0$, $1$ et $2$ : trois tours de boucle, trois lignes.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
