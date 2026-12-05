# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Acides, bases et métaux » (PC 3e, notion 521).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le TP de magnésium : ruban de 2 cm (≈ 20 mg, ruban usuel ≈ 1 g/m, soit 0,82 mmol) dans 10 mL d'acide
chlorhydrique de pH 0,7 (2,0 mmol d'ions H⁺) ; Mg + 2 H⁺ → Mg²⁺ + H₂ consomme 1,65 mmol d'ions H⁺, il en reste
0,35 mmol, pH final ≈ 1,5 (recalculé par verif_quiz.py) : le magnésium est le réactif épuisé.
Spirale de cuivre pour maintenir le ruban au fond (pratique courante : le cuivre n'est pas attaqué).
Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L’action d’un acide sur le fer",
    "Atomes, ions, molécules dans une équation",
    "Tous les métaux ne réagissent pas",
    "Le pH pendant la réaction",
    "Acides et bases : la neutralisation",
    "Manipuler acides et bases en sécurité",
]
_FER, _EQ, _METAUX, _PH, _NEUTRA, _SECU = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le TP de magnésium",
    "intro": "Une épreuve en 8 questions : test du gaz, équation, choix d’un métal, évolution du pH, neutralisation et sécurité.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""En TP, Léa plonge un ruban de magnésium de $2$ cm dans un tube à essais contenant $10$ mL d’acide chlorhydrique de pH $0{,}7$. Une vive effervescence se produit, le tube devient chaud et le ruban disparaît en quelques minutes. Léa recueille le gaz dans un tube retourné et suit le pH de la solution avec un pH-mètre.

Le dispositif est schématisé sur la figure.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le gaz recueilli",
            "partie": _FER,
            "enonce": r"Léa approche une allumette enflammée de l’ouverture du tube retourné : une petite détonation se produit. Quel gaz a-t-elle recueilli ?",
            "choix": [
                r"Du dihydrogène $\text{H}_2$.",
                r"Du dioxygène $\text{O}_2$.",
                r"Du dioxyde de carbone $\text{CO}_2$.",
                r"De la vapeur d’eau $\text{H}_2\text{O}$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le test** : une petite détonation (un « pop ») à l’approche d’une flamme caractérise le dihydrogène (figure).
2. **Écarter le dioxygène** : il rallume une bûchette incandescente, il ne produit pas de détonation.
3. **Interpréter** : en réagissant avec le magnésium, les ions $\text{H}^{+}$ de l’acide forment des molécules de dihydrogène.

::: resultat
Léa a recueilli du dihydrogène $\text{H}_2$.
:::

::: attention Erreur fréquente
Confondre les deux tests : la bûchette rallumée signale le dioxygène, la détonation signale le dihydrogène.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La nature du dihydrogène",
            "partie": _EQ,
            "enonce": r"Affirmation : « Le dihydrogène $\text{H}_2$ est une molécule : il est formé de deux atomes d’hydrogène liés, et il est électriquement neutre. »",
            "reponse": True,
            "explication": r"""1. **Lire la formule** : dans $\text{H}_2$, l’indice $2$ indique deux atomes d’hydrogène liés (figure).
2. **Chercher une charge** : aucun signe $+$ ou $-$ en exposant, l’entité est neutre.
3. **Conclure** : plusieurs atomes liés et aucune charge, c’est une molécule ; l’affirmation est vraie.

::: resultat
Vrai : $\text{H}_2$ est une molécule, formée de deux atomes liés, électriquement neutre.
:::

::: attention Erreur fréquente
Confondre $\text{H}_2$ et $\text{H}^{+}$ : l’indice $2$ en bas compte des atomes, le signe $+$ en haut signale un ion.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Ajuster l’équation",
            "partie": _EQ,
            "enonce": r"L’équation de la réaction s’écrit $\text{Mg} + \ldots\ \text{H}^{+} \longrightarrow \text{Mg}^{2+} + \text{H}_2$. Quel nombre faut-il écrire devant $\text{H}^{+}$ pour l’ajuster ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["1", "3", "4"],
            "placeholder": "coefficient",
            "explication": r"""1. **Les atomes d’hydrogène** : à droite, $\text{H}_2$ en contient $2$ ; à gauche, il faut donc $2$ ions $\text{H}^{+}$ (figure).
2. **Les charges** : à gauche $2 \times (+1) = +2$ ; à droite $+2 + 0 = +2$. Elles sont égales.
3. **Conclure** : avec le coefficient $2$, les atomes et les charges sont conservés : $\ce{Mg + 2 H+ -> Mg^2+ + H2}$.

::: resultat
Il faut écrire $2$ devant $\text{H}^{+}$.
:::

::: attention Erreur fréquente
Laisser le coefficient $1$ : il manque alors un atome d’hydrogène, et la charge vaut $+1$ à gauche contre $+2$ à droite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La spirale qui retient le ruban",
            "partie": _METAUX,
            "enonce": r"Soulevé par les bulles, le ruban remonte à la surface. Pour le maintenir au fond du tube, Léa l’entoure d’une spirale de fil métallique. En quel métal doit être cette spirale ?",
            "choix": [
                r"En cuivre, car il n’est pas attaqué par l’acide chlorhydrique.",
                r"En fer, car c’est le plus solide.",
                r"En aluminium, car il est léger.",
                r"En zinc, car il ne rouille pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le rôle de la spirale** : elle doit rester intacte dans l’acide pendant toute l’expérience (figure).
2. **Trier les métaux** : le fer, l’aluminium et le zinc sont attaqués par l’acide chlorhydrique ; ils produiraient eux aussi du dihydrogène et des ions métalliques.
3. **Choisir** : le cuivre n’est pas attaqué ; la spirale reste intacte et seul le magnésium réagit.

::: resultat
La spirale doit être en cuivre, que l’acide chlorhydrique n’attaque pas.
:::

::: attention Erreur fréquente
Choisir le métal le plus solide ou le plus léger : ce qui compte ici, c’est de ne pas réagir avec l’acide.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’évolution du pH",
            "partie": _PH,
            "enonce": r"Le pH-mètre a enregistré l’évolution du pH pendant la réaction (figure). Quelle phrase décrit et explique cette évolution ?",
            "choix": [
                r"Le pH augmente de $0{,}7$ à $1{,}5$, car des ions $\text{H}^{+}$ sont consommés, puis il ne varie plus.",
                r"Le pH augmente, car la réaction produit des ions $\text{HO}^{-}$.",
                r"Le pH diminue, car il se forme du dihydrogène.",
                r"Le pH augmente jusqu’à $7$ : la solution finale est neutre.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire la courbe** : le pH monte de $0{,}7$ à $1{,}5$ en $3$ minutes, puis reste à $1{,}5$ (figure).
2. **Expliquer** : chaque atome de magnésium consomme $2$ ions $\text{H}^{+}$ ; avec moins d’ions $\text{H}^{+}$, la solution est moins acide.
3. **Le palier** : le magnésium a disparu, la réaction est terminée ; la solution reste acide, car $1{,}5 < 7$ : la réaction n’apporte aucun ion $\text{HO}^{-}$.

::: resultat
Le pH augmente de $0{,}7$ à $1{,}5$, car des ions $\text{H}^{+}$ sont consommés, puis il ne varie plus.
:::

::: attention Erreur fréquente
Croire que la réaction rend la solution neutre ou basique : elle consomme des ions $\text{H}^{+}$ sans apporter d’ions $\text{HO}^{-}$, le pH reste inférieur à $7$.
:::""",
            "figure": "x5_enonce",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Neutraliser avant de jeter",
            "partie": _NEUTRA,
            "enonce": r"Avant de jeter la solution finale (pH $1{,}5$), Léa y ajoute quelques gouttes de bleu de bromothymol, puis de la soude goutte à goutte. Cocher les affirmations justes.",
            "choix": [
                r"Au départ, le mélange est jaune.",
                r"Si Léa verse trop de soude, le mélange redevient jaune.",
                r"Les ions $\text{H}^{+}$ restants réagissent avec les ions $\text{HO}^{-}$ de la soude : $\ce{H+ + HO- -> H2O}$.",
                r"Quand le mélange devient vert, la solution est neutre : son pH vaut $7$.",
                r"Les ions chlorure $\text{Cl}^{-}$ disparaissent pendant la neutralisation.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Au départ** : pH $1{,}5 < 7$, la solution est acide ; le bleu de bromothymol est jaune (figure).
2. **La réaction** : les ions $\text{HO}^{-}$ de la soude réagissent avec les ions $\text{H}^{+}$ restants, $\ce{H+ + HO- -> H2O}$ ; les ions chlorure, spectateurs, restent en solution.
3. **Le virage** : au vert, la solution est neutre (pH $7$) ; si l’on continue, elle devient basique et bleue, pas jaune.

::: resultat
Vraies : le mélange est jaune au départ ; les ions $\text{H}^{+}$ réagissent avec les ions $\text{HO}^{-}$ ; au virage au vert, le pH vaut $7$.
:::

::: attention Erreur fréquente
Penser qu’un excès de soude ramène le jaune : au-delà du vert, la solution est basique et le bleu de bromothymol devient bleu.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le danger du gaz formé",
            "partie": _SECU,
            "enonce": r"Le professeur demande de ne produire que de petites quantités de gaz et d’éloigner les flammes du tube où se fait la réaction. Pourquoi ?",
            "choix": [
                r"Le dihydrogène est inflammable : mélangé à l’air, il peut exploser au contact d’une flamme.",
                r"Le dihydrogène est corrosif : il brûle la peau.",
                r"Le dihydrogène est toxique : on ne doit pas le respirer.",
                r"Le dihydrogène ravive les flammes, comme le dioxygène.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le danger du dihydrogène** : il est inflammable ; mélangé à l’air, il brûle brutalement au contact d’une flamme, d’où la détonation du test (figure).
2. **Les consignes** : de petites quantités et des flammes éloignées, pour qu’une inflammation reste un simple « pop ».
3. **Écarter les autres dangers** : le produit corrosif, c’est l’acide ; c’est le dioxygène qui ravive les flammes.

::: resultat
Le dihydrogène est inflammable : il peut exploser au contact d’une flamme.
:::

::: attention Erreur fréquente
Attribuer au gaz le danger de l’acide : l’acide est corrosif, le dihydrogène est inflammable.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une solution renversée",
            "partie": _SECU,
            "enonce": r"En rangeant, Léa renverse un peu de la solution acide (pH $1{,}5$) sur la paillasse. Son voisin propose de verser dessus de la soude concentrée, de pH $14$, pour la neutraliser. Que faut-il faire ?",
            "choix": [
                r"Refuser : la soude concentrée est corrosive elle aussi ; avec des gants, essuyer puis rincer à grande eau.",
                r"Accepter : un acide et une base donnent de l’eau, il n’y a plus aucun danger.",
                r"Ne rien faire : à pH $1{,}5$, la solution n’est pas dangereuse.",
                r"Essuyer à mains nues : la solution est diluée.",
            ],
            "bonne": 0,
            "explication": r"""1. **La soude concentrée** : de pH $14$, elle est corrosive, autant qu’un acide concentré ; en verser ajoute un danger (figure).
2. **La quantité** : il faudrait exactement la bonne quantité pour atteindre pH $7$ ; avec un excès, la paillasse serait couverte de base corrosive.
3. **Le bon geste** : avec des gants, on essuie la petite flaque et on rince à grande eau ; diluée, la solution devient beaucoup moins agressive.

::: resultat
Refuser la soude concentrée : avec des gants, essuyer puis rincer à grande eau.
:::

::: attention Erreur fréquente
Croire qu’une base supprime tout danger : la soude concentrée est corrosive, et un excès rend le liquide basique.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
