# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Lentilles minces et vision » (physique-chimie Seconde, notion 514).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une maquette d'œil au club de sciences : écran fixe (la « rétine ») à 14 cm de la lentille ; L1 donne l'image nette
d'un immeuble lointain (f'1 = 14 cm) ; un objet AB de 9,5 cm à 35 cm donne avec L1 une image floue (elle se forme
derrière l'écran, à 23,3 cm) ; L2, plus bombée (f'2 = 10 cm), ramène l'image sur l'écran : γ = 14 / (−35) = −0,4,
A'B' = 3,8 cm ; programme Python (γ pour 35, 70 et 140 cm) ; œil réel (rétine à 17 mm : image de 4,6 mm).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les lentilles minces convergentes",
    "Foyers et distance focale",
    "Construire l’image d’un objet",
    "Le grandissement",
    "L’œil",
]
_LENT, _FOY, _CONS, _GRAND, _OEIL = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une maquette d'œil",
    "intro": "Une épreuve en 8 questions : lentille convergente, distance focale, image floue ou nette, modèle de l'œil, grandissement, un programme Python et l'œil réel.",
    "duree": 25,
    "parties": [_LENT, _FOY, _CONS, _GRAND, _OEIL],
    "contexte": r"""Au club de sciences, des élèves fabriquent une maquette d'œil sur un banc d'optique (figure) : un diaphragme, une lentille convergente qui joue le rôle du cristallin, et un écran fixe, la « rétine », placé à $14$ cm de la lentille.
- Avec une lentille $L_1$, l'image d'un immeuble très éloigné est nette sur l'écran.
- Ils placent ensuite un objet lumineux AB de $9{,}5$ cm de haut à $35$ cm devant la lentille. Avec $L_1$, son image sur l'écran est floue ; elle ne devient nette que si l'on recule l'écran.
- Ils remplacent alors $L_1$ par une lentille $L_2$, plus bombée, de distance focale $10$ cm : l'image de AB devient nette sur l'écran, et renversée.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Reconnaître une lentille convergente",
            "partie": _LENT,
            "enonce": r"Sans instrument, comment vérifier au toucher que la lentille $L_2$ est convergente ?",
            "choix": [
                "ses bords sont plus minces que son centre",
                "ses bords sont plus épais que son centre",
                "ses deux faces sont planes et parallèles",
                r"elle est plus lourde que $L_1$",
            ],
            "bonne": 0,
            "explication": r"""1. **La forme** : une lentille convergente a les bords plus minces que le centre (figure).
2. **Écarter les autres choix** : une lentille aux bords plus épais que le centre est divergente ; une lame à faces planes et parallèles ne fait pas converger la lumière ; le poids ne renseigne pas sur la forme.
3. **Une autre vérification** : un texte regardé de près à travers $L_2$ paraît agrandi.

::: resultat
Ses bords sont plus minces que son centre.
:::

::: attention Erreur fréquente
Inverser les deux formes : bords plus minces que le centre, lentille convergente ; bords plus épais, lentille divergente.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La distance focale de L1",
            "partie": _FOY,
            "enonce": r"La distance focale de la lentille $L_1$ vaut $14$ cm.",
            "reponse": True,
            "explication": r"""1. **Un objet très éloigné** : ses rayons arrivent pratiquement parallèles à l'axe ; après $L_1$, ils convergent au foyer image $F'_1$ (figure).
2. **L'image nette** : elle se forme sur l'écran ; l'écran est donc au foyer image, à $14$ cm de la lentille.
3. **Conclure** : $f'_1 = OF'_1 = 14$ cm. L'affirmation est vraie.

::: resultat
Vrai : $f'_1 = 14$ cm.
:::

::: attention Erreur fréquente
Mesurer la distance focale avec un objet proche : seule l'image d'un objet très éloigné se forme au foyer image.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une image floue",
            "partie": _CONS,
            "enonce": r"Avec $L_1$, pourquoi l'image de l'objet AB est-elle floue sur l'écran ?",
            "choix": [
                "les rayons issus de B se rejoignent derrière l'écran : sur l'écran, ils forment une tache",
                "les rayons issus de B se rejoignent avant l'écran, puis se séparent",
                "AB est entre le foyer objet et la lentille : il n'y a pas d'image réelle",
                "l'image d'un objet proche est toujours floue sur un écran",
            ],
            "bonne": 0,
            "explication": r"""1. **La construction** : à l'échelle, les rayons particuliers issus de B se coupent en $B'_1$, à environ $23$ cm de $L_1$ (figure).
2. **Sur l'écran** : à $14$ cm, ces rayons ne se sont pas encore rejoints : chaque point de AB donne une petite tache, et l'image est floue.
3. **Vérifier** : il faut reculer l'écran pour obtenir l'image nette, donc l'image se forme bien derrière l'écran. AB, à $35$ cm, est avant le foyer objet $F_1$ : l'image réelle existe.

::: resultat
Les rayons issus de B se rejoignent derrière l'écran ; sur l'écran, ils forment une tache.
:::

::: attention Erreur fréquente
Conclure qu'il n'y a pas d'image : l'image existe, mais pas à l'endroit de l'écran ; c'est la mise au point qui manque.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "La maquette et l'œil",
            "partie": _OEIL,
            "enonce": r"Associer chaque élément de la maquette à ce qu'il représente dans l'œil.",
            "gauche": [
                "le diaphragme",
                "la lentille convergente",
                "l'écran",
                r"le remplacement de $L_1$ par $L_2$, plus bombée",
            ],
            "droite": [
                "l'iris",
                "la cornée et le cristallin",
                "la rétine",
                "l'accommodation",
            ],
            "explication": r"""1. **Régler la lumière** : le diaphragme joue le rôle de l'iris (figure).
2. **Former l'image** : la lentille modélise l'ensemble cornée et cristallin ; l'écran, où se forme l'image, modélise la rétine.
3. **Voir de près** : passer à une lentille plus bombée, donc plus convergente, imite le cristallin qui se bombe : c'est l'accommodation.

::: resultat
Diaphragme : iris ; lentille : cornée et cristallin ; écran : rétine ; passage de $L_1$ à $L_2$ : accommodation.
:::

::: attention Erreur fréquente
Associer la lentille à la pupille : la pupille est l'ouverture de l'iris, que modélise le diaphragme ; ce sont la cornée et le cristallin qui dévient la lumière.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le grandissement avec L2",
            "partie": _GRAND,
            "enonce": r"Avec $L_2$, calculer le grandissement $\gamma$ de l'image de AB (avec son signe).",
            "nature": "nombre",
            "reponses": ["-0,4"],
            "acceptees": ["-0,4", "-0,40", "−0,4"],
            "refusees": ["0,4", "-2,5", "2,5"],
            "tolerance": 0.01,
            "unite": "",
            "placeholder": "grandissement",
            "explication": r"""1. **Les positions** : comptées dans le sens de la lumière, $\overline{OA} = -35$ cm (objet avant la lentille) et $\overline{OA'} = +14$ cm (image sur l'écran) (figure).
2. **Calculer** : $\gamma = \dfrac{\overline{OA'}}{\overline{OA}} = \dfrac{14}{-35} = -0{,}4$.
3. **Interpréter** : $\gamma < 0$, l'image est renversée ; $|\gamma| < 1$, elle est réduite : $A'B' = 0{,}4 \times 9{,}5 = 3{,}8$ cm.

::: resultat
$\gamma = -0{,}4$.
:::

::: attention Erreur fréquente
Oublier le signe de $\overline{OA}$ : on trouve $+0{,}4$, une image droite, impossible pour une image réelle donnée par une seule lentille.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparer L1 et L2",
            "partie": _FOY,
            "enonce": r"On compare les deux lentilles de la maquette. Cocher les affirmations vraies.",
            "choix": [
                r"$L_2$ est plus convergente que $L_1$ : elle dévie davantage la lumière.",
                r"Pour voir net l'immeuble très éloigné, il faut utiliser $L_2$.",
                r"Avec $L_2$, des rayons parallèles à l'axe convergent à $10$ cm de la lentille, avant l'écran.",
                r"Les foyers F et F$'$ de $L_2$ sont à $20$ cm l'un de l'autre.",
                "Plus une lentille est bombée, plus sa distance focale est grande.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Comparer** : $f'_2 = 10$ cm, plus courte que $f'_1 = 14$ cm : $L_2$, plus bombée, est plus convergente (vrai) ; plus une lentille est bombée, plus sa distance focale est courte (faux) (figure).
2. **L'objet lointain** : ses rayons parallèles convergent au foyer image ; avec $L_2$, à $10$ cm, avant l'écran (vrai) : l'image de l'immeuble serait floue, c'est $L_1$ qu'il faut (faux).
3. **Les foyers** : F et F$'$ sont symétriques par rapport à O, chacun à $10$ cm : $FF' = 2 \times 10 = 20$ cm (vrai).

::: resultat
Vraies : $L_2$ est plus convergente que $L_1$ ; avec $L_2$, des rayons parallèles convergent à $10$ cm, avant l'écran ; les foyers de $L_2$ sont à $20$ cm l'un de l'autre.
:::

::: attention Erreur fréquente
Croire qu'une lentille plus convergente voit mieux de loin : elle fait converger la lumière trop tôt, avant la rétine ; elle ne sert qu'à voir de près.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le grandissement en Python",
            "partie": _GRAND,
            "enonce": r"""Les élèves gardent l'écran à $14$ cm et changent chaque fois de lentille pour que l'image de AB reste nette. Ils calculent le grandissement pour trois positions de l'objet.

```python
OA2 = 14
for OA in [-35, -70, -140]:
    g = OA2 / OA
    t = 9.5 * abs(g)
    print(OA, g, round(t, 2))
```

Cocher les affirmations vraies.""",
            "choix": [
                r"Le programme calcule $\gamma = \dfrac{\overline{OA'}}{\overline{OA}}$ pour trois positions de l'objet.",
                "Les grandissements affichés sont positifs, car l'image est nette sur l'écran.",
                r"Pour l'objet placé à $70$ cm, l'image mesure $1{,}9$ cm.",
                "Quand la distance de l'objet double, la taille de l'image double aussi.",
                "La dernière ligne affichée est -140 -0.1 0.95.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le calcul** : `g = OA2 / OA` est le grandissement $\dfrac{\overline{OA'}}{\overline{OA}}$, et `t` la taille de l'image, $9{,}5 \times |\gamma|$ en cm (vrai) (figure).
2. **L'affichage** : `-35 -0.4 3.8`, puis `-70 -0.2 1.9`, puis `-140 -0.1 0.95` : grandissements négatifs, images renversées (faux pour « positifs ») ; à $70$ cm, l'image mesure $1{,}9$ cm (vrai) ; la dernière ligne est bien `-140 -0.1 0.95` (vrai).
3. **La tendance** : quand la distance de l'objet double, $|\gamma|$ et la taille de l'image sont divisés par $2$ (faux).

::: resultat
Vraies : le programme calcule $\gamma$ pour trois positions de l'objet ; à $70$ cm, l'image mesure $1{,}9$ cm ; la dernière ligne affichée est -140 -0.1 0.95.
:::

::: attention Erreur fréquente
Prendre le signe moins de `-0.2` pour une erreur du programme : il indique seulement que l'image est renversée.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'œil réel",
            "partie": _OEIL,
            "enonce": r"Dans un œil humain, la rétine est à environ $17$ mm du cristallin. Cocher les affirmations vraies.",
            "choix": [
                "Comme dans la maquette, l'œil voit net de près en rendant sa lentille plus convergente : le cristallin se bombe.",
                r"Regardé à $35$ cm, l'objet AB donne sur la rétine une image d'environ $4{,}6$ mm.",
                "Sur la rétine, cette image est droite.",
                r"Pour un objet très éloigné, la distance focale de l'œil au repos vaut environ $17$ mm.",
                "Dans l'œil, la mise au point se fait en déplaçant la rétine.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L'accommodation** : la rétine est fixe ; pour voir de près, le cristallin se bombe, comme le passage de $L_1$ à $L_2$ (vrai) ; la rétine ne se déplace pas (faux) (figure).
2. **La taille de l'image** : le rayon issu de B passe par O sans être dévié ; d'après Thalès, $A'B' = 95 \times \dfrac{17}{350} \approx 4{,}6$ mm (vrai), renversée (faux pour « droite »).
3. **Au repos** : l'image d'un objet très éloigné se forme au foyer image, sur la rétine : $f' \approx 17$ mm (vrai).

::: resultat
Vraies : l'œil voit net de près en bombant son cristallin ; l'image de AB sur la rétine mesure environ $4{,}6$ mm ; au repos, la distance focale de l'œil vaut environ $17$ mm.
:::

::: attention Erreur fréquente
Mélanger les unités dans Thalès : on convertit tout en millimètres ($9{,}5$ cm $= 95$ mm, $35$ cm $= 350$ mm) avant de calculer.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
