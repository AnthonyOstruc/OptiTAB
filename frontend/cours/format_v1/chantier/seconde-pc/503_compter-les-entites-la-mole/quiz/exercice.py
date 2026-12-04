# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Compter les entités : la mole » (physique-chimie Seconde, notion 503).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le gaz d'un briquet : butane C4H10 (14 atomes, 9,63e-26 kg) ; pesées 18,40 g puis 15,50 g, soit 2,90 g libérés ;
N = 3,01e22 molécules ; n = 5,00e-2 mol, n(C) = 0,200 mol, n(H) = 0,500 mol ; briquet neuf de 0,12 mol, 7,0 g ;
propane C3H8 (44,0 g par mole) contre butane (58,0 g) ; programme Python des pesées. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La masse d’une entité",
    "Le nombre d’entités dans un échantillon",
    "La mole",
    "De la masse à la quantité de matière, et retour",
    "Une mole, combien de grammes ?",
    "Calculer des quantités de matière avec Python",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le gaz d'un briquet",
    "intro": "Une épreuve en 8 questions : masse d'une molécule, nombre d'entités, moles, masse d'une mole et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Un briquet jetable contient du butane $\text{C}_4\text{H}_{10}$, stocké sous forme liquide, qui s'échappe à l'état gazeux à chaque allumage. Pour savoir quelle quantité de gaz il a libérée, on le pèse avant et après une série d'allumages : sa masse passe de $18{,}40$ g à $15{,}50$ g (figure).

Données : masse d'un atome de carbone $m_{\text{C}} = 1{,}99 \times 10^{-26}$ kg ; masse d'un atome d'hydrogène $m_{\text{H}} = 1{,}67 \times 10^{-27}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lire une formule",
            "partie": _I,
            "enonce": r"Combien d'atomes une molécule de butane $\text{C}_4\text{H}_{10}$ contient-elle ?",
            "choix": [
                "$14$ : $4$ atomes de carbone et $10$ atomes d'hydrogène",
                "$2$ : un atome de carbone et un atome d'hydrogène",
                "$40$ : $4 \\times 10$",
                "$10$ : l'indice le plus grand",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire les indices** : l'indice placé après un symbole donne le nombre d'atomes de cet élément : $4$ pour C, $10$ pour H.
2. **Additionner** : la molécule compte $4 + 10 = 14$ atomes (figure).
3. **Contrôler** : la formule développée montre bien une chaîne de $4$ carbones entourée de $10$ hydrogènes.

::: resultat
Une molécule de butane contient $14$ atomes : $4$ de carbone et $10$ d'hydrogène.
:::

::: attention Erreur fréquente
Multiplier les indices ($4 \times 10 = 40$) : chaque indice compte les atomes d'un seul élément ; on les additionne.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Masse d'une molécule",
            "partie": _I,
            "enonce": r"La masse d'une molécule de butane vaut $9{,}63 \times 10^{-26}$ kg.",
            "reponse": True,
            "explication": r"""1. **Les carbones** : $4 \times 1{,}99 \times 10^{-26} = 7{,}96 \times 10^{-26}$ kg.
2. **Les hydrogènes** : $10 \times 1{,}67 \times 10^{-27} = 1{,}67 \times 10^{-26}$ kg ; on écrit les deux termes avec la même puissance de dix (figure).
3. **Additionner** : $m = 7{,}96 \times 10^{-26} + 1{,}67 \times 10^{-26} = 9{,}63 \times 10^{-26}$ kg.

::: resultat
Vrai : $m(\text{C}_4\text{H}_{10}) = 9{,}63 \times 10^{-26}$ kg.
:::

::: attention Erreur fréquente
Additionner $7{,}96$ et $1{,}67$ sans regarder les puissances de dix : on ne peut ajouter les nombres qu'une fois écrits avec la même puissance, ici $10^{-26}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Nombre de molécules libérées",
            "partie": _II,
            "enonce": r"Calculer le nombre $N$ de molécules de butane libérées pendant les allumages. Écrire le résultat sous la forme $N = \ldots \times 10^{22}$ et saisir le nombre qui précède $\times 10^{22}$.",
            "nature": "nombre",
            "reponses": ["3,01"],
            "acceptees": ["3,01", "3,0"],
            "refusees": ["1,91", "1,61", "3,32", "2,79"],
            "tolerance": 0.02,
            "unite": "× 10²² molécules",
            "placeholder": "nombre",
            "explication": r"""1. **La masse libérée** : c'est la différence des deux pesées : $18{,}40 - 15{,}50 = 2{,}90$ g, soit $m = 2{,}90 \times 10^{-3}$ kg (figure).
2. **Diviser par la masse d'une molécule** : $N = \dfrac{m}{m_{\text{entité}}} = \dfrac{2{,}90 \times 10^{-3}}{9{,}63 \times 10^{-26}}$.
3. **Calculer** : $N = 3{,}01 \times 10^{22}$ molécules.

::: resultat
$N = 3{,}01 \times 10^{22}$ molécules de butane.
:::

::: attention Erreur fréquente
Diviser la masse du briquet, $18{,}40$ g ou $15{,}50$ g : elle comprend le plastique et le gaz restant ; seule la différence correspond au gaz libéré.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Molécules et atomes en moles",
            "partie": _III,
            "enonce": r"Associer chaque grandeur, relative au gaz libéré, à sa valeur.",
            "gauche": [
                r"$N(\text{C}_4\text{H}_{10})$",
                r"$n(\text{C}_4\text{H}_{10})$",
                r"$n(\text{C})$",
                r"$n(\text{H})$",
            ],
            "droite": [
                r"$3{,}01 \times 10^{22}$",
                r"$5{,}00 \times 10^{-2}$ mol",
                r"$0{,}200$ mol",
                r"$0{,}500$ mol",
            ],
            "explication": r"""1. **Le nombre de molécules** : $N = 3{,}01 \times 10^{22}$, sans unité (question précédente).
2. **La quantité de molécules** : $n = \dfrac{N}{N_A} = \dfrac{3{,}01 \times 10^{22}}{6{,}02 \times 10^{23}} = 5{,}00 \times 10^{-2}$ mol (figure).
3. **Les atomes** : chaque molécule contient $4$ atomes C et $10$ atomes H ; donc $n(\text{C}) = 4 \times 0{,}0500 = 0{,}200$ mol et $n(\text{H}) = 10 \times 0{,}0500 = 0{,}500$ mol.

::: resultat
$N = 3{,}01 \times 10^{22}$ ; $n(\text{C}_4\text{H}_{10}) = 5{,}00 \times 10^{-2}$ mol ; $n(\text{C}) = 0{,}200$ mol ; $n(\text{H}) = 0{,}500$ mol.
:::

::: attention Erreur fréquente
Donner une unité à $N$ : un nombre d'entités n'a pas d'unité ; seule la quantité de matière $n$ s'exprime en mol.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse d'un briquet neuf",
            "partie": _IV,
            "enonce": r"Un briquet neuf du même modèle contient $0{,}12$ mol de butane. Quelle masse de butane contient-il, en grammes ?",
            "nature": "nombre",
            "reponses": ["7,0"],
            "acceptees": ["7,0", "7", "6,96"],
            "refusees": ["0,0070", "58", "2,07", "0,12"],
            "tolerance": 0.1,
            "unite": "g",
            "placeholder": "masse",
            "explication": r"""1. **Le nombre de molécules** : $N = n \times N_A = 0{,}12 \times 6{,}02 \times 10^{23} = 7{,}22 \times 10^{22}$ (figure).
2. **La masse en kilogrammes** : $m = N \times m_{\text{entité}} = 7{,}22 \times 10^{22} \times 9{,}63 \times 10^{-26} = 6{,}96 \times 10^{-3}$ kg.
3. **Convertir** : $m = 6{,}96$ g, soit $7{,}0$ g avec deux chiffres significatifs, comme $0{,}12$ mol.

::: resultat
Le briquet neuf contient $m = 7{,}0$ g de butane.
:::

::: attention Erreur fréquente
S'arrêter à $6{,}96 \times 10^{-3}$ en le prenant pour des grammes : le calcul avec $m_{\text{entité}}$ en kg donne des kilogrammes, qu'il faut multiplier par $1\,000$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Propane ou butane ?",
            "partie": _V,
            "enonce": r"Un autre briquet contient du propane $\text{C}_3\text{H}_8$ ; une mole de propane a une masse de $44{,}0$ g, une mole de butane $58{,}0$ g. Les deux briquets libèrent chacun $2{,}90$ g de gaz. Lequel libère le plus de molécules ?",
            "choix": [
                "Le briquet à propane : ses molécules sont plus légères, il en faut davantage pour faire $2{,}90$ g.",
                "Le briquet à butane : ses molécules sont plus grosses, donc plus nombreuses dans $2{,}90$ g.",
                "Aucun : même masse de gaz, donc même nombre de molécules.",
                "On ne peut pas conclure sans connaître le volume de gaz libéré.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le butane** : $n = \dfrac{2{,}90}{58{,}0} = 0{,}0500$ mol, en divisant la masse par la masse d'une mole.
2. **Le propane** : $n = \dfrac{2{,}90}{44{,}0} = 0{,}0659$ mol (figure).
3. **Comparer** : $0{,}0659 > 0{,}0500$ : le propane libère plus de molécules, car chacune est plus légère.

::: resultat
Le briquet à propane libère le plus de molécules : $0{,}0659$ mol contre $0{,}0500$ mol.
:::

::: attention Erreur fréquente
Croire qu'une même masse contient le même nombre d'entités : plus les entités sont lourdes, moins il y en a dans une masse donnée.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une mole de butane",
            "partie": _V,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                "Une mole de butane a une masse de $58{,}0$ g.",
                "Une mole de butane a une masse de $14$ g, car la molécule compte $14$ atomes.",
                r"Les $2{,}90$ g libérés représentent $\dfrac{2{,}90}{58{,}0} = 0{,}0500$ mol de butane.",
                "Une mole de butane liquide a une masse plus grande qu'une mole de butane gazeux.",
                "Dans une molécule de butane, les atomes de carbone représentent environ $83\\,\\%$ de la masse.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La masse d'une mole** : $N_A \times m_{\text{entité}} = 6{,}02 \times 10^{23} \times 9{,}63 \times 10^{-26} = 5{,}80 \times 10^{-2}$ kg, soit $58{,}0$ g (vrai) ; elle ne se déduit pas du nombre d'atomes, $14$ g est faux.
2. **Le lien avec la masse** : $\dfrac{2{,}90}{58{,}0} = 0{,}0500$ mol (vrai), le résultat trouvé par le nombre de molécules. Liquide ou gaz, une mole contient les mêmes $6{,}02 \times 10^{23}$ molécules, de même masse : la même masse (faux).
3. **La part du carbone** : $\dfrac{7{,}96 \times 10^{-26}}{9{,}63 \times 10^{-26}} = 0{,}83$, soit environ $83\,\%$ (vrai) (figure).

::: resultat
Vraies : une mole a une masse de $58{,}0$ g ; $2{,}90$ g représentent $0{,}0500$ mol ; le carbone fait environ $83\,\%$ de la masse.
:::

::: attention Erreur fréquente
Confondre « une mole » et « une masse » : une mole est un nombre d'entités ; sa masse dépend de l'espèce, pas de son état physique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Suivre les pesées en Python",
            "partie": _VI,
            "enonce": r"""On suit le gaz libéré au fil des pesées avec ce programme.

```python
NA = 6.02e23
m_molec = 9.63e-26
pesees = [18.40, 17.24, 15.50]
for p in pesees:
    m = (18.40 - p) / 1000
    n = m / m_molec / NA
    print(p, round(n, 3))
```

Cocher les affirmations vraies.""",
            "choix": [
                "La variable `m` contient la masse de butane libérée, en kilogrammes.",
                "Le programme affiche trois lignes.",
                "La ligne affichée pour la pesée $15{,}50$ g est `15.5 0.05`.",
                "Sans la division par `1000`, les quantités affichées seraient $1\\,000$ fois plus petites.",
                "La ligne `17.24 0.02` signifie qu'il reste $0{,}02$ mol de butane dans le briquet.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le calcul de `m`** : `18.40 - p` est la masse perdue en grammes ; divisée par `1000`, elle est en kilogrammes (vrai), comme `m_molec`. Sans cette division, `m` serait $1\,000$ fois trop grande, et `n` aussi : faux.
2. **Suivre la boucle** : trois pesées, trois lignes (vrai) : `18.4 0.0`, `17.24 0.02` et `15.5 0.05` (vrai) (figure).
3. **Interpréter** : `n` est la quantité de butane **libérée** depuis la première pesée, pas celle qui reste dans le briquet (faux).

::: resultat
Vraies : `m` est la masse libérée en kilogrammes ; trois lignes sont affichées ; la pesée $15{,}50$ g donne `15.5 0.05`.
:::

::: attention Erreur fréquente
Oublier la conversion des grammes en kilogrammes : `m_molec` est en kilogrammes ; mélanger les unités fausse le résultat d'un facteur $1\,000$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
