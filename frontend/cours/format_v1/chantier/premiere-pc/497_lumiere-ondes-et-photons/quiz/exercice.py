# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Lumière : ondes et photons » (notion 497).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Les aurores polaires : trois niveaux de l'atome d'oxygène (−13,62 ; −11,65 ; −9,43 eV) ; raies observées à 427,8 nm,
557,7 nm et 630,0 nm. Fréquence de la raie verte (5,38 × 10¹⁴ Hz), photons d'une aurore plus lumineuse, raie rouge
E2 → E1 (631 nm), photons émis depuis E3, nature du spectre, photons reçus par un capteur (5,6 × 10⁷), raie
E3 → E1 dans l'ultraviolet (297 nm), programme Python qui identifie les raies. Vérifications : verif_quiz.py.
"""

_I = "La lumière, une onde électromagnétique"
_PH = "Le photon"
_N = "Les niveaux d’énergie d’un atome"
_S = "Spectres de raies"
_PY = "Calculer des énergies de photons avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les aurores polaires",
    "intro": "Une épreuve en 8 questions : fréquence d'une raie, photons, niveaux d'énergie de l'oxygène, spectre d'émission, nombre de photons, ultraviolet, programme Python.",
    "duree": 30,
    "parties": [_I, _PH, _N, _S, _PY],
    "contexte": r"""Près des pôles, des particules venues du Soleil heurtent les atomes de la haute atmosphère et les excitent : en se désexcitant, ces atomes émettent la lumière des aurores polaires. Le spectre d'une aurore présente trois raies brillantes, à $427{,}8$ nm, $557{,}7$ nm et $630{,}0$ nm (figure). La figure donne aussi trois niveaux d'énergie de l'atome d'oxygène : $E_1 = -13{,}62$ eV (fondamental), $E_2 = -11{,}65$ eV et $E_3 = -9{,}43$ eV.

Données : $h = 6{,}63 \times 10^{-34}$ J$\cdot$s ; $c = 3{,}00 \times 10^{8}\ \text{m}\cdot\text{s}^{-1}$ ; $1$ eV $= 1{,}60 \times 10^{-19}$ J.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La fréquence de la raie verte",
            "partie": _I,
            "enonce": r"Quelle est la fréquence de la radiation de la raie verte ($557{,}7$ nm) ?",
            "choix": [
                r"$5{,}38 \times 10^{5}$ Hz",
                r"$1{,}67 \times 10^{2}$ Hz",
                r"$5{,}38 \times 10^{14}$ Hz",
                r"$1{,}86 \times 10^{-15}$ Hz",
            ],
            "bonne": 2,
            "explication": r"""1. **Relation** : $\lambda = \dfrac{c}{\nu}$, donc $\nu = \dfrac{c}{\lambda}$, avec $\lambda$ en mètres : $557{,}7$ nm $= 5{,}577 \times 10^{-7}$ m.
2. **Calcul** : $\nu = \dfrac{3{,}00 \times 10^{8}}{5{,}577 \times 10^{-7}} = 5{,}38 \times 10^{14}$ Hz (figure).
3. **Contrôle** : les fréquences du visible vont de $3{,}75 \times 10^{14}$ à $7{,}50 \times 10^{14}$ Hz : la valeur trouvée est bien dans cet intervalle.

::: resultat
$\nu = 5{,}38 \times 10^{14}$ Hz.
:::

::: attention Erreur fréquente
Garder $\lambda$ en nanomètres ($\nu = \dfrac{3{,}00 \times 10^{8}}{557{,}7}$) : on obtient $5{,}38 \times 10^{5}$ Hz, un milliard de fois trop peu.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une aurore plus lumineuse",
            "partie": _PH,
            "enonce": r"Lors d'une aurore plus lumineuse, les photons de la raie verte transportent chacun plus d'énergie.",
            "reponse": False,
            "explication": r"""1. **Énergie d'un photon** : elle ne dépend que de la longueur d'onde : $E = \dfrac{h \times c}{\lambda}$ ; la raie reste à $557{,}7$ nm.
2. **Luminosité** : une aurore plus lumineuse émet **plus de photons** chaque seconde (figure).
3. **Conclusion** : chaque photon vert transporte toujours $2{,}23$ eV environ.

::: resultat
Faux : les photons verts ont toujours la même énergie ; ils sont seulement plus nombreux.
:::

::: attention Erreur fréquente
Associer luminosité et énergie d'un photon : la luminosité dépend du nombre de photons, pas de l'énergie de chacun.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La raie rouge de l'oxygène",
            "partie": _N,
            "enonce": r"Calculer, en nanomètres, la longueur d'onde du photon émis lorsqu'un atome d'oxygène passe du niveau $E_2$ au niveau $E_1$.",
            "nature": "nombre",
            "reponses": ["631"],
            "acceptees": ["631", "630", "632"],
            "refusees": ["49", "6,31", "0,631"],
            "tolerance": 1.5,
            "unite": "nm",
            "placeholder": "longueur d'onde",
            "explication": r"""1. **Écart** : $\Delta E = E_2 - E_1 = -11{,}65 - (-13{,}62) = 1{,}97$ eV $= 1{,}97 \times 1{,}60 \times 10^{-19} = 3{,}152 \times 10^{-19}$ J.
2. **Longueur d'onde** : $\lambda = \dfrac{h \times c}{\Delta E} = \dfrac{1{,}989 \times 10^{-25}}{3{,}152 \times 10^{-19}} = 6{,}31 \times 10^{-7}$ m, soit $631$ nm (figure).
3. **Comparaison** : c'est la raie rouge observée à $630{,}0$ nm ; le petit écart vient des arrondis.

::: resultat
$\lambda \approx 631$ nm : la raie rouge des aurores.
:::

::: attention Erreur fréquente
Additionner $13{,}62$ et $11{,}65$ : on trouve $25{,}27$ eV et $49$ nm, faux ; l'écart est « niveau haut moins niveau bas ».
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les photons émis depuis le niveau E3",
            "partie": _N,
            "enonce": r"Un atome d'oxygène excité dans l'état $E_3$ revient à l'état fondamental. Quels photons peut-il émettre ?",
            "choix": [
                r"Uniquement un photon de $4{,}19$ eV",
                r"Deux photons de $4{,}19$ eV",
                r"Un photon de $4{,}19$ eV, ou bien un photon de $2{,}22$ eV puis un photon de $1{,}97$ eV",
                r"Un photon de $9{,}43$ eV",
            ],
            "bonne": 2,
            "explication": r"""1. **Retour direct** : de $E_3$ à $E_1$, un seul photon d'énergie $E_3 - E_1 = -9{,}43 - (-13{,}62) = 4{,}19$ eV.
2. **Retour en deux étapes** : de $E_3$ à $E_2$ ($2{,}22$ eV), puis de $E_2$ à $E_1$ ($1{,}97$ eV) (figure).
3. **Contrôle** : $2{,}22 + 1{,}97 = 4{,}19$ eV : l'énergie totale perdue est la même par les deux chemins.

::: resultat
Un photon de $4{,}19$ eV, ou deux photons successifs de $2{,}22$ eV et $1{,}97$ eV.
:::

::: attention Erreur fréquente
Oublier le passage par le niveau intermédiaire : c'est justement lui qui produit les raies verte et rouge des aurores.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le spectre d'une aurore",
            "partie": _S,
            "enonce": r"Cocher les affirmations justes sur le spectre de l'aurore.",
            "choix": [
                "C'est un spectre d'émission de raies",
                "La raie rouge à 630,0 nm correspond à la transition de E2 à E1 de l'oxygène",
                "Les gaz de la haute atmosphère émettent un spectre continu, comme la surface du Soleil",
                "Les photons d'une même raie ont tous la même énergie",
                "Les photons de la raie verte sont moins énergétiques que ceux de la raie rouge",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Type de spectre** : des raies brillantes sur fond noir, émises par un gaz excité : spectre d'émission de raies : juste ; pas un spectre continu, réservé aux corps denses et chauds : faux.
2. **Raie rouge** : la transition $E_2 \to E_1$ donne $631$ nm, c'est la raie à $630{,}0$ nm : juste (figure).
3. **Une raie** : c'est une radiation d'une seule longueur d'onde, donc des photons d'une seule énergie : juste.
4. **Verte et rouge** : $557{,}7$ nm $< 630{,}0$ nm : les photons verts sont **plus** énergétiques ($2{,}23$ eV contre $1{,}97$ eV) : faux.

::: resultat
Justes : spectre d'émission de raies, raie rouge $E_2 \to E_1$, photons d'une même raie de même énergie.
:::

::: attention Erreur fréquente
Penser que le rouge, couleur « chaude », correspond à des photons plus énergétiques : c'est le contraire, l'énergie croît du rouge vers le violet.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les photons reçus par un capteur",
            "partie": _PH,
            "enonce": r"Pendant une pose de $10$ s, un pixel du capteur d'un appareil photo reçoit la lumière de la raie verte ($557{,}7$ nm) avec une puissance de $2{,}0 \times 10^{-12}$ W. Combien de photons verts reçoit-il ?",
            "choix": [
                r"$5{,}6 \times 10^{6}$",
                r"$5{,}6 \times 10^{7}$",
                r"$1{,}8 \times 10^{-7}$",
                r"$2{,}0 \times 10^{-11}$",
            ],
            "bonne": 1,
            "explication": r"""1. **Énergie d'un photon** : $E = \dfrac{h \times c}{\lambda} = \dfrac{1{,}989 \times 10^{-25}}{5{,}577 \times 10^{-7}} = 3{,}57 \times 10^{-19}$ J.
2. **Énergie reçue** : $P \times \Delta t = 2{,}0 \times 10^{-12} \times 10 = 2{,}0 \times 10^{-11}$ J.
3. **Nombre de photons** : $N = \dfrac{2{,}0 \times 10^{-11}}{3{,}57 \times 10^{-19}} = 5{,}6 \times 10^{7}$ photons (figure).

::: resultat
Le pixel reçoit environ $5{,}6 \times 10^{7}$ photons.
:::

::: attention Erreur fréquente
Oublier la durée de la pose : $\dfrac{P}{E} = 5{,}6 \times 10^{6}$ est le nombre de photons reçus **par seconde**, pas pendant $10$ s.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une raie invisible",
            "partie": _I,
            "enonce": r"L'atome d'oxygène peut aussi passer directement de $E_3$ à $E_1$. Peut-on voir la radiation émise ?",
            "choix": [
                r"Oui : $\lambda \approx 560$ nm, elle est verte",
                r"Non : $\lambda \approx 297$ nm, elle est dans l'ultraviolet",
                r"Non : $\lambda \approx 2{,}97\ \mu$m, elle est dans l'infrarouge",
                r"Oui : $\lambda \approx 297$ nm, elle est violette",
            ],
            "bonne": 1,
            "explication": r"""1. **Écart** : $E_3 - E_1 = 4{,}19$ eV $= 6{,}704 \times 10^{-19}$ J.
2. **Longueur d'onde** : $\lambda = \dfrac{1{,}989 \times 10^{-25}}{6{,}704 \times 10^{-19}} = 2{,}97 \times 10^{-7}$ m $= 297$ nm.
3. **Domaine** : $297$ nm $< 400$ nm : la radiation est ultraviolette, invisible pour l'œil (figure).

::: resultat
Non : $\lambda \approx 297$ nm, dans l'ultraviolet.
:::

::: attention Erreur fréquente
Croire que toute radiation émise par une aurore est visible : la limite du visible est $400$ nm ; en dessous, c'est l'ultraviolet.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Identifier les raies avec Python",
            "partie": _PY,
            "enonce": r"""On calcule l'énergie des photons des trois raies de l'aurore.

```python
h, c, e = 6.63e-34, 3.00e8, 1.60e-19
for nm in [427.8, 557.7, 630.0]:
    E = h * c / (nm * 1e-9 * e)
    print(nm, round(E, 2))
```

Il affiche `427.8 2.91`, `557.7 2.23` et `630.0 1.97`. Quelle conclusion est juste ?""",
            "choix": [
                "Les trois raies viennent de transitions entre les niveaux E1, E2 et E3 de l'oxygène",
                "Les raies à 557,7 nm et 630,0 nm correspondent aux écarts E3 − E2 et E2 − E1 de l'oxygène ; la raie à 427,8 nm ne correspond à aucun de ses écarts",
                "La raie à 427,8 nm est celle dont les photons sont les moins énergétiques",
                "Le programme affiche les énergies en joules",
            ],
            "bonne": 1,
            "explication": r"""1. **Le calcul** : `nm * 1e-9` convertit en mètres et la division par `e` donne l'énergie en **eV**.
2. **Écarts de l'oxygène** : $E_2 - E_1 = 1{,}97$ eV, $E_3 - E_2 = 2{,}22$ eV, $E_3 - E_1 = 4{,}19$ eV. La raie à $630{,}0$ nm ($1{,}97$ eV) et la raie à $557{,}7$ nm ($2{,}23 \approx 2{,}22$ eV) leur correspondent (figure).
3. **La raie violette** : $2{,}91$ eV ne correspond à aucun écart entre ces niveaux : elle vient d'une autre espèce de la haute atmosphère (des molécules d'azote ionisées) ; ses photons sont les **plus** énergétiques des trois.

::: resultat
Les raies verte et rouge viennent de l'oxygène ; la raie à $427{,}8$ nm ne correspond à aucun de ses écarts.
:::

::: attention Erreur fréquente
Attribuer toutes les raies d'un spectre au même élément : chaque raie doit correspondre exactement à un écart entre les niveaux de l'élément proposé.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
