# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les ions et le pH » (PC 3e, notion 520).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
L'acide chlorhydrique du laboratoire : flacon d'acide concentré (pictogramme corrosif) ; le professeur en verse
quelques millilitres dans un litre d'eau : solution D, ions H⁺ et Cl⁻, pH 1,3 au pH-mètre (≈ 0,05 mol/L, réaliste) ;
hydrogène Z = 1, chlore Z = 17. Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les ions",
    "Les solutions ioniques",
    "Le pH",
    "Mesurer un pH",
    "Identifier des ions",
    "Sécurité",
]
_ION, _SOL, _PH, _MES, _TEST, _SECU = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’acide chlorhydrique du laboratoire",
    "intro": "Une épreuve en 8 questions : ion hydrogène, neutralité, pH et dilution, mesure, test d’ion et sécurité.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Au laboratoire, un flacon d’acide chlorhydrique concentré porte un pictogramme de danger. Le professeur, en blouse, avec des gants et des lunettes, en verse quelques millilitres dans un litre d’eau : il obtient une solution diluée, appelée solution D. Elle contient des ions hydrogène $\text{H}^{+}$ et des ions chlorure $\text{Cl}^{-}$.

Les données sont dans le tableau (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "L’ion hydrogène",
            "partie": _ION,
            "enonce": r"L’hydrogène a pour numéro atomique $Z = 1$. Combien d’électrons un ion hydrogène $\text{H}^{+}$ possède-t-il ?",
            "nature": "nombre",
            "reponses": ["0"],
            "acceptees": ["0"],
            "refusees": ["1", "2", "-1"],
            "placeholder": "nombre d’électrons",
            "explication": r"""1. **L’atome d’hydrogène** : $Z = 1$, donc $1$ proton et, neutre, $1$ électron (figure).
2. **Le signe $+$** : l’atome a perdu $1$ électron.
3. **Calculer** : $1 - 1 = 0$ ; l’ion $\text{H}^{+}$ n’a plus aucun électron, il se réduit à un proton.

::: resultat
L’ion hydrogène $\text{H}^{+}$ possède $0$ électron.
:::

::: attention Erreur fréquente
Répondre $2$ en ajoutant un électron : le signe $+$ signale un électron perdu, pas gagné.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une solution neutre",
            "partie": _SOL,
            "enonce": r"Affirmation : « La solution D contient autant d’ions $\text{H}^{+}$ que d’ions $\text{Cl}^{-}$. »",
            "reponse": True,
            "explication": r"""1. **Lister les charges** : chaque ion $\text{H}^{+}$ porte une charge $+$, chaque ion $\text{Cl}^{-}$ une charge $-$ (figure).
2. **La règle** : une solution ionique est électriquement neutre, il y a autant de charges $+$ que de charges $-$.
3. **Conclure** : un $\text{Cl}^{-}$ compense un $\text{H}^{+}$, il y en a donc autant ; l’affirmation est vraie.

::: resultat
Vrai : autant d’ions $\text{H}^{+}$ que d’ions $\text{Cl}^{-}$, la solution est neutre.
:::

::: attention Erreur fréquente
Croire qu’une solution acide est chargée positivement à cause des ions $\text{H}^{+}$ : leurs charges sont compensées par celles des ions $\text{Cl}^{-}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le caractère de la solution D",
            "partie": _PH,
            "enonce": r"Que peut-on dire de la solution D, d’après son pH ?",
            "choix": [
                r"Elle est très acide : elle contient beaucoup plus d’ions $\text{H}^{+}$ que d’ions $\text{HO}^{-}$.",
                r"Elle est presque neutre, car son pH est proche de $0$.",
                r"Elle est basique : elle contient plus d’ions $\text{HO}^{-}$ que d’ions $\text{H}^{+}$.",
                r"Elle est neutre, car elle contient autant d’ions $\text{H}^{+}$ que d’ions $\text{Cl}^{-}$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire le pH** : $1{,}3$, bien inférieur à $7$ (figure).
2. **Classer** : pH $< 7$, la solution est acide ; un pH aussi petit indique une solution très acide.
3. **Les ions responsables** : une solution acide contient plus d’ions $\text{H}^{+}$ que d’ions $\text{HO}^{-}$. Le dernier piège confond la neutralité électrique et le pH neutre.

::: resultat
pH $= 1{,}3 < 7$ : la solution D est très acide ($\text{H}^{+}$ majoritaires devant $\text{HO}^{-}$).
:::

::: attention Erreur fréquente
Confondre « électriquement neutre » et « neutre au sens du pH » : toute solution est électriquement neutre, seul un pH de $7$ la rend neutre.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Diluer la solution D",
            "partie": _PH,
            "enonce": r"On verse un peu de solution D dans un grand volume d’eau. Quel pH peut-on alors mesurer ?",
            "choix": [r"$2{,}3$", r"$0{,}9$", r"$7{,}0$", r"$8{,}5$"],
            "bonne": 0,
            "explication": r"""1. **Effet de la dilution** : ajouter de l’eau à une solution acide fait augmenter son pH (figure).
2. **La limite** : le pH se rapproche de $7$ sans jamais l’atteindre ni le dépasser ; la solution reste acide.
3. **Choisir** : il faut une valeur plus grande que $1{,}3$ et plus petite que $7$ ; seul $2{,}3$ convient.

::: resultat
On peut mesurer un pH de $2{,}3$ : plus grand qu’avant, toujours acide.
:::

::: attention Erreur fréquente
Penser que diluer un acide le rend neutre ou basique : le pH monte vers $7$ mais ne le dépasse pas.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "pH-mètre ou papier pH ?",
            "partie": _MES,
            "enonce": r"Pourquoi le professeur a-t-il utilisé un pH-mètre plutôt que du papier pH pour obtenir la valeur $1{,}3$ ?",
            "choix": [
                r"Le papier pH ne donne le pH qu’à une unité près ; le pH-mètre le donne au dixième.",
                r"Le papier pH ne fonctionne qu’avec les solutions basiques.",
                r"Le papier pH est plus précis, mais il ne peut pas toucher un acide.",
                r"Seul le pH-mètre indique si une solution est acide ou basique.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le papier pH** donne une valeur approchée, à une unité près : il aurait indiqué environ $1$ (figure).
2. **Le pH-mètre** mesure au dixième près : il donne $1{,}3$.
3. **Les pièges** : le papier pH fonctionne pour toutes les solutions et suffit pour dire « acide » ou « basique » ; c’est la précision qui change.

::: resultat
Le pH-mètre donne le pH au dixième ($1{,}3$), le papier pH seulement à une unité près.
:::

::: attention Erreur fréquente
Croire que le papier pH ne sait pas distinguer un acide d’une base : il le fait très bien, mais sans le dixième.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Montrer la présence des ions chlorure",
            "partie": _TEST,
            "enonce": r"Quel test, et quel résultat, montreraient que la solution D contient des ions chlorure ?",
            "choix": [
                r"Avec du nitrate d’argent : un précipité blanc qui noircit à la lumière.",
                r"Avec de la soude : un précipité blanc.",
                r"Avec du nitrate d’argent : un précipité bleu.",
                r"Avec de l’oxalate d’ammonium : un précipité blanc.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le réactif des ions chlorure** est le nitrate d’argent, versé dans un petit prélèvement de la solution (figure).
2. **Le résultat attendu** : un précipité blanc qui noircit à la lumière.
3. **Les pièges** : la soude sert aux ions cuivre et fer (bleu, vert, rouille) ; l’oxalate d’ammonium donne un précipité blanc avec les ions calcium.

::: resultat
Nitrate d’argent : précipité blanc qui noircit à la lumière, signe des ions $\text{Cl}^{-}$.
:::

::: attention Erreur fréquente
Retenir seulement « précipité blanc » : l’oxalate d’ammonium en donne un aussi avec les ions calcium ; il faut le bon réactif et le noircissement.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Manipuler l’acide concentré",
            "partie": _SECU,
            "enonce": r"Cocher les consignes justes pour manipuler le flacon d’acide concentré.",
            "choix": [
                r"Porter des lunettes de protection et des gants.",
                r"Pour diluer l’acide, verser l’eau dans l’acide.",
                r"Pour diluer l’acide, verser lentement l’acide dans l’eau.",
                r"Garder le produit dans son flacon étiqueté, hors de portée des enfants.",
                r"Le mélanger avec de l’eau de Javel pour le rendre moins dangereux.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le pictogramme corrosif** : le produit attaque la peau et les yeux ; lunettes et gants sont obligatoires (figure).
2. **Diluer sans danger** : on verse toujours l’acide dans l’eau, jamais l’inverse, pour éviter les projections.
3. **Ranger, ne pas mélanger** : le produit reste dans son flacon étiqueté, hors de portée des enfants ; certains mélanges, comme avec l’eau de Javel, dégagent des gaz toxiques.

::: resultat
Vraies : lunettes et gants ; verser l’acide dans l’eau ; garder le flacon étiqueté hors de portée des enfants.
:::

::: attention Erreur fréquente
Verser l’eau dans l’acide concentré : le mélange peut bouillir brutalement et projeter de l’acide.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une fuite sur la paillasse",
            "partie": _SECU,
            "enonce": r"Un peu de solution D a coulé sur la paillasse. On la recouvre d’une poudre basique, du bicarbonate de soude. Quel est l’effet de cette poudre ?",
            "choix": [
                r"Les ions $\text{H}^{+}$ réagissent avec la poudre basique : le pH remonte vers $7$ et le liquide devient moins dangereux.",
                r"Le pH du liquide descend vers $0$ : il devient encore plus acide.",
                r"Le liquide devient très basique, avec un pH proche de $14$.",
                r"La poudre absorbe le liquide sans réagir : le pH ne change pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **Mélanger un acide et une base** : les ions $\text{H}^{+}$ de l’acide réagissent avec la base, c’est une neutralisation (figure).
2. **L’évolution du pH** : les ions $\text{H}^{+}$ disparaissent peu à peu, le pH remonte vers $7$.
3. **La conséquence** : le liquide est de moins en moins acide, donc moins corrosif ; on peut ensuite l’essuyer avec des gants.

::: resultat
La poudre basique neutralise l’acide : le pH remonte vers $7$.
:::

::: attention Erreur fréquente
Croire qu’une base ajoutée rend le mélange « très basique » : elle sert d’abord à faire disparaître les ions $\text{H}^{+}$, le pH s’approche de $7$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
