# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Décrire un mouvement » (physique-chimie Seconde, notion 508).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le lancer du poids, l'action de l'air négligée : x = 10 t ; y = 2,0 + 8,5 t − 4,9 t² (mètres, secondes), positions
toutes les 0,10 s ; portée ≈ 19 m ; boule de 12 cm ; M0M1 = 1,28 m → 12,8 m/s → 46 km/h ; vecteurs vitesse
(échelle 1 cm pour 5 m/s) ; caméra sur rail à 10 m/s : trajectoire verticale ; programme Python vx, vy.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le système et sa modélisation",
    "Le référentiel",
    "Trajectoire et chronophotographie",
    "La vitesse",
    "Tracer positions et vecteurs vitesse avec Python",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le lancer du poids",
    "intro": "Une épreuve en 8 questions : modèle du point, référentiel, trajectoire, vitesse, vecteur vitesse et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Une athlète lance le poids, une boule de métal de $12$ cm de diamètre, qui retombe à environ $19$ m de distance. Une caméra fixée au sol a permis de repérer la position du centre de la boule toutes les $0{,}10$ s, à partir de la position $\mathrm{M_0}$ où elle quitte la main (figure). On néglige l'action de l'air.

Les coordonnées des premières positions, en mètres, mesurées horizontalement ($x$) et verticalement ($y$) dans le référentiel terrestre, sont :

| Position | $\mathrm{M_0}$ | $\mathrm{M_1}$ | $\mathrm{M_2}$ | $\mathrm{M_3}$ |
|---|---|---|---|---|
| $x$ (m) | $0$ | $1{,}0$ | $2{,}0$ | $3{,}0$ |
| $y$ (m) | $2{,}0$ | $2{,}8$ | $3{,}5$ | $4{,}1$ |""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le modèle du point",
            "partie": _I,
            "enonce": r"On décrit le mouvement de la boule par celui de son seul centre. Ce modèle est raisonnable car :",
            "choix": [
                "le diamètre de la boule est très petit devant la distance qu'elle parcourt",
                "la boule est lourde",
                "la boule ne tourne pas sur elle-même",
                "la boule se déplace lentement",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer les dimensions** : la boule mesure $12$ cm, soit $0{,}12$ m, et parcourt environ $19$ m (figure).
2. **Calculer le rapport** : $\dfrac{19}{0{,}12} \approx 160$ : la distance parcourue est environ $160$ fois plus grande que la boule.
3. **Conclure** : la boule est petite devant sa trajectoire ; on peut la modéliser par son centre, en renonçant à décrire sa rotation.

::: resultat
Le diamètre de la boule est très petit devant la distance qu'elle parcourt.
:::

::: attention Erreur fréquente
Croire que le modèle du point exige un objet qui ne tourne pas : la boule peut tourner sur elle-même ; le modèle ignore simplement cette rotation.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La caméra et le spectateur",
            "partie": _II,
            "enonce": r"Un spectateur assis dans la tribune voit la boule décrire la même trajectoire que celle enregistrée par la caméra fixée au sol.",
            "reponse": True,
            "explication": r"""1. **Repérer les référentiels** : la caméra est fixée au sol ; le spectateur assis est lui aussi immobile par rapport au sol (figure).
2. **Comparer** : tous deux décrivent le mouvement dans le même référentiel, le référentiel terrestre.
3. **Conclure** : la trajectoire est la même pour les deux, seul l'angle de vue change.

::: resultat
Vrai : le spectateur et la caméra sont immobiles par rapport au sol ; ils observent la même trajectoire, dans le référentiel terrestre.
:::

::: attention Erreur fréquente
Confondre le point de vue (l'endroit d'où l'on regarde) et le référentiel (l'objet par rapport auquel on repère les positions) : deux observateurs immobiles par rapport au sol utilisent le même référentiel.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La nature du mouvement",
            "partie": _III,
            "enonce": r"D'après la chronophotographie, le mouvement de la boule dans le référentiel terrestre est :",
            "choix": [
                "curviligne",
                "rectiligne uniforme",
                "rectiligne accéléré",
                "circulaire uniforme",
            ],
            "bonne": 0,
            "explication": r"""1. **La forme de la trajectoire** : les positions forment une courbe qui monte puis redescend ; ce n'est ni une droite ni un cercle (figure).
2. **Le vocabulaire** : une trajectoire qui n'est ni rectiligne ni circulaire est dite curviligne.
3. **Les écarts** : ils ne sont pas tous égaux ; ils diminuent jusqu'au sommet puis augmentent : la vitesse varie aussi.

::: resultat
Le mouvement est curviligne.
:::

::: attention Erreur fréquente
Qualifier la trajectoire de circulaire parce qu'elle est courbe : un mouvement circulaire suit un cercle, de centre et de rayon fixes ; ici la courbure n'est pas constante.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse au départ",
            "partie": _IV,
            "enonce": r"La distance réelle entre $\mathrm{M_0}$ et $\mathrm{M_1}$ vaut $1{,}28$ m. Calculer la vitesse moyenne de la boule entre ces deux positions, en m/s.",
            "nature": "nombre",
            "reponses": ["12,8"],
            "acceptees": ["12,8", "13"],
            "refusees": ["0,128", "1,28", "128"],
            "tolerance": 0.25,
            "unite": "m/s",
            "placeholder": "vitesse",
            "explication": r"""1. **Les données** : $\mathrm{M_0M_1} = 1{,}28$ m, parcourue pendant $\Delta t = 0{,}10$ s (figure).
2. **Calculer** : $v = \dfrac{\mathrm{M_0M_1}}{\Delta t} = \dfrac{1{,}28}{0{,}10} = 12{,}8$ m/s.
3. **Contrôler** : la boule parcourt un peu plus de $1$ m en un dixième de seconde : sa vitesse dépasse bien $10$ m/s.

::: resultat
$v = 12{,}8$ m/s.
:::

::: attention Erreur fréquente
Multiplier par $\Delta t$ au lieu de diviser : $1{,}28 \times 0{,}10 = 0{,}128$, une vitesse absurde ; la vitesse est une distance divisée par une durée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "En kilomètres par heure",
            "partie": _IV,
            "enonce": r"Convertir la vitesse de $12{,}8$ m/s en km/h.",
            "nature": "nombre",
            "reponses": ["46"],
            "acceptees": ["46", "46,1", "46,08"],
            "refusees": ["3,6", "3,56", "12,8"],
            "tolerance": 0.5,
            "unite": "km/h",
            "placeholder": "vitesse",
            "explication": r"""1. **La règle** : $1$ m/s $= 3{,}6$ km/h ; pour passer des m/s aux km/h, on multiplie par $3{,}6$ (figure).
2. **Calculer** : $12{,}8 \times 3{,}6 \approx 46$ km/h.
3. **Contrôler** : en km/h, le nombre est plus grand qu'en m/s, puisqu'une heure dure $3\,600$ s et un kilomètre vaut $1\,000$ m.

::: resultat
Environ $46$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ : on trouverait $3{,}6$ km/h, l'allure d'un marcheur ; on vérifie toujours que le résultat en km/h est plus grand que celui en m/s.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le vecteur vitesse",
            "partie": _IV,
            "enonce": r"On représente le vecteur vitesse de la boule en plusieurs positions, avec l'échelle $1$ cm pour $5$ m/s. Cocher les affirmations vraies.",
            "choix": [
                r"Le vecteur vitesse en $\mathrm{M_0}$ est dirigé de $\mathrm{M_0}$ vers $\mathrm{M_1}$.",
                "Le vecteur vitesse garde la même direction pendant tout le lancer.",
                r"Le vecteur vitesse en $\mathrm{M_0}$ est représenté par une flèche d'environ $2{,}6$ cm.",
                "La vitesse de la boule est la même en tout point de la trajectoire.",
                "Au sommet de la trajectoire, le vecteur vitesse est horizontal.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Direction et sens** : le vecteur vitesse en $\mathrm{M_0}$ part de $\mathrm{M_0}$ et suit le déplacement $\overrightarrow{\mathrm{M_0M_1}}$ (vrai) ; il est presque tangent à la trajectoire, qui est courbe : sa direction change (faux) (figure).
2. **La longueur de la flèche** : $\dfrac{12{,}8}{5} \approx 2{,}6$ cm (vrai).
3. **La norme et le sommet** : les écarts entre positions diminuent puis augmentent : la vitesse varie (faux) ; au sommet, la boule ne monte plus et ne descend pas encore : le vecteur vitesse, tangent à la trajectoire, est horizontal (vrai).

::: resultat
Vraies : le vecteur vitesse en $\mathrm{M_0}$ est dirigé vers $\mathrm{M_1}$ ; il mesure environ $2{,}6$ cm ; au sommet, il est horizontal.
:::

::: attention Erreur fréquente
Croire que le vecteur vitesse est nul au sommet : la boule ne monte plus, mais elle avance toujours horizontalement ; seule la partie verticale de la vitesse s'annule.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Vu d'une caméra sur rail",
            "partie": _II,
            "enonce": r"Une seconde caméra filme le lancer depuis un chariot qui roule sur un rail rectiligne, parallèle à la direction du lancer, à $10$ m/s par rapport au sol, dans le même sens que la boule. D'après le tableau, la boule avance de $1{,}0$ m toutes les $0{,}10$ s. Cocher les affirmations vraies.",
            "choix": [
                "Dans le référentiel du chariot, la boule monte puis redescend à la verticale.",
                "Dans le référentiel du chariot, la trajectoire de la boule est rectiligne.",
                "La trajectoire est la même courbe que celle observée par la caméra fixée au sol.",
                "Le chariot étant en mouvement, on ne peut pas l'utiliser comme référentiel.",
                "Le mouvement de la boule dépend du référentiel choisi.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Le mouvement horizontal** : la boule avance de $1{,}0$ m en $0{,}10$ s, soit $10$ m/s, exactement comme le chariot : par rapport au chariot, elle n'avance pas (figure).
2. **Ce qu'il reste** : par rapport au chariot, la boule ne fait que monter puis redescendre : sa trajectoire est un segment vertical, rectiligne (vrai pour les deux premières affirmations ; faux pour « la même courbe »).
3. **Le référentiel** : tout objet peut servir de référentiel, même en mouvement (faux) ; la trajectoire dépend du référentiel : le mouvement est relatif (vrai).

::: resultat
Vraies : dans le référentiel du chariot, la boule monte puis redescend à la verticale ; sa trajectoire y est rectiligne ; le mouvement dépend du référentiel.
:::

::: attention Erreur fréquente
Croire qu'un référentiel doit être immobile : immobile par rapport à quoi ? Le chariot est un référentiel aussi valable que le sol ; il donne simplement une autre trajectoire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les coordonnées de la vitesse en Python",
            "partie": _V,
            "enonce": r"""Le programme suivant calcule, à partir du tableau, les coordonnées $v_x$ et $v_y$ du vecteur vitesse en $\mathrm{M_0}$, $\mathrm{M_1}$ et $\mathrm{M_2}$, en m/s.

```python
dt = 0.10
x = [0, 1.0, 2.0, 3.0]
y = [2.0, 2.8, 3.5, 4.1]
for i in range(3):
    vx = (x[i+1] - x[i]) / dt
    vy = (y[i+1] - y[i]) / dt
    print(round(vx), round(vy))
```

Cocher les affirmations vraies.""",
            "choix": [
                "La coordonnée `vx` vaut $10$ m/s à chaque ligne.",
                "La coordonnée `vy` diminue : la boule monte de moins en moins vite.",
                "Le vecteur vitesse est constant pendant ces trois intervalles.",
                "La deuxième ligne affichée est `10 7`.",
                "Le programme affiche quatre lignes, une par position.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les affichages** : `10 8`, puis `10 7` (vrai), puis `10 6` : trois lignes, une par intervalle entre deux positions, pas quatre (faux) (figure).
2. **La coordonnée horizontale** : `vx` vaut $10$ m/s à chaque fois (vrai) ; la coordonnée verticale `vy` passe de $8$ à $7$ puis à $6$ m/s : la boule monte de moins en moins vite (vrai).
3. **Le vecteur vitesse** : une de ses coordonnées change, il n'est donc pas constant (faux).

::: resultat
Vraies : `vx` vaut $10$ m/s à chaque ligne ; `vy` diminue, la boule monte de moins en moins vite ; la deuxième ligne affichée est `10 7`.
:::

::: attention Erreur fréquente
Croire que la boucle tourne autant de fois qu'il y a de positions : quatre positions ne délimitent que trois intervalles, donc trois vecteurs vitesse.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
