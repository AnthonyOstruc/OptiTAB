# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Proportionnalité et pourcentages » (3e, notion 238).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une coopérative presse des pommes : 50 kg donnent 32 L de jus (coefficient 0,64) ; 125 kg → 80 L ; 208 L ← 325 kg ;
cocktail pomme-cassis de 54 L au ratio 5 : 1 (45 L + 9 L) ; plan du verger au 1/2 000 (6,5 cm → 130 m) ;
bouteille de 1 L à 2,80 € (remise de 35 % → 1,82 € ; hausse de 10 % → 3,08 € ; 2,94 € après +5 % ← 2,80 €) ;
production 2 400 L → 2 616 L (+9 %), puis +10 % et −10 % → 2 589,84 L (−1 %).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Reconnaître une situation de proportionnalité",
    "Calculer une quatrième proportionnelle",
    "Ratios et échelles",
    "Pourcentages et coefficient multiplicateur",
    "Pourcentage d'évolution et évolutions successives",
]
_RECO, _QUAT, _RATIO, _POURC, _EVOL = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la coopérative de jus de pomme",
    "intro": "Une épreuve en 8 questions : coefficient de proportionnalité, quatrième proportionnelle, ratio, échelle, pourcentages et évolutions, autour d'une coopérative qui fabrique du jus de pomme.",
    "duree": 25,
    "parties": [_RECO, _QUAT, _RATIO, _POURC, _EVOL],
    "contexte": r"""Une coopérative agricole fabrique du jus de pomme.

Le volume de jus obtenu est proportionnel à la masse de pommes pressées : $50$ kg de pommes donnent $32$ L de jus. Le jus est vendu en bouteilles de $1$ L, au prix de $2{,}80$ € la bouteille.

Le verger est dessiné sur un plan à l'échelle $\dfrac{1}{2\,000}$. La production de jus est passée de $2\,400$ L en 2025 à $2\,616$ L en 2026.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le coefficient de proportionnalité",
            "partie": _RECO,
            "enonce": r"Par quel nombre faut-il multiplier la masse de pommes, en kg, pour obtenir le volume de jus, en L ?",
            "choix": [r"$0{,}64$", r"$1{,}5625$", r"$18$", r"$82$"],
            "bonne": 0,
            "explication": r"""1. **Diviser la deuxième grandeur par la première** : $\dfrac{32}{50} = 0{,}64$ (figure).
2. **Interpréter** : chaque kilogramme de pommes donne $0{,}64$ L de jus ; c'est le coefficient de proportionnalité.
3. **Contrôler** : $50 \times 0{,}64 = 32$ ; et pour $100$ kg, $100 \times 0{,}64 = 64$ L, le double de $32$ L.

::: resultat
Le coefficient de proportionnalité est $0{,}64$ : volume (L) $=$ masse (kg) $\times 0{,}64$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{50}{32} = 1{,}5625$ (c'est le coefficient dans l'autre sens) ou faire une différence ($50 - 32 = 18$) : un coefficient de proportionnalité est un quotient, pris dans le bon sens.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Prévoir un volume de jus",
            "partie": _QUAT,
            "enonce": r"Affirmation : « Avec $125$ kg de pommes, la coopérative obtient $80$ L de jus. »",
            "reponse": True,
            "explication": r"""1. **Utiliser le coefficient** : volume $=$ masse $\times 0{,}64$ (figure).
2. **Calculer** : $125 \times 0{,}64 = 80$ L.
3. **Confirmer autrement** : $125$ kg, c'est $2{,}5$ fois $50$ kg, donc $2{,}5 \times 32 = 80$ L ; l'affirmation est vraie.

::: resultat
Vrai : $125$ kg de pommes donnent $80$ L de jus.
:::

::: attention Erreur fréquente
Raisonner avec des différences ($50 - 32 = 18$, donc $125 - 18 = 107$ L) : dans une situation de proportionnalité, on multiplie toujours par le même nombre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Retrouver une masse",
            "partie": _QUAT,
            "enonce": r"Quelle masse de pommes, en kg, faut-il presser pour obtenir $208$ L de jus ?",
            "nature": "nombre",
            "reponses": ["325"],
            "acceptees": ["325"],
            "refusees": ["133,12", "226", "176"],
            "unite": "kg",
            "placeholder": "masse",
            "explication": r"""1. **Remonter le tableau** : on passe de la masse au volume en multipliant par $0{,}64$, donc du volume à la masse en divisant par $0{,}64$ (figure).
2. **Calculer** : $208 \div 0{,}64 = 325$ kg ; avec le produit en croix : $\dfrac{208 \times 50}{32} = \dfrac{10\,400}{32} = 325$.
3. **Vérifier** : $325 \times 0{,}64 = 208$ L.

::: resultat
Il faut presser $325$ kg de pommes.
:::

::: attention Erreur fréquente
Multiplier $208$ par $0{,}64$ (on trouve $133{,}12$, moins de pommes que de jus en litres) : on cherche la masse, on divise donc par le coefficient.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le cocktail pomme-cassis",
            "partie": _RATIO,
            "enonce": r"La coopérative prépare $54$ L de cocktail en mélangeant du jus de pomme et du jus de cassis selon le ratio $5 : 1$ (pomme : cassis). Quel volume de jus de pomme faut-il ?",
            "choix": [r"$45$ L", r"$9$ L", r"$10{,}8$ L", r"$270$ L"],
            "bonne": 0,
            "explication": r"""1. **Compter les parts** : le ratio $5 : 1$ donne $5 + 1 = 6$ parts égales (figure).
2. **Valeur d'une part** : $54 \div 6 = 9$ L.
3. **Jus de pomme** : $5 \times 9 = 45$ L (et $9$ L de cassis ; $45 + 9 = 54$).

::: resultat
Il faut $45$ L de jus de pomme et $9$ L de jus de cassis.
:::

::: attention Erreur fréquente
Diviser par $5$ ($54 \div 5 = 10{,}8$) : le ratio $5 : 1$ partage le tout en $5 + 1 = 6$ parts, pas en $5$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Une allée sur le plan",
            "partie": _RATIO,
            "enonce": r"Sur le plan du verger, une allée mesure $6{,}5$ cm. Ranger dans l'ordre les étapes pour trouver sa longueur réelle.",
            "etapes": [
                r"À l'échelle $\dfrac{1}{2\,000}$, $1$ cm sur le plan représente $2\,000$ cm en réalité.",
                r"La longueur réelle est donc $6{,}5 \times 2\,000$ cm.",
                r"$6{,}5 \times 2\,000 = 13\,000$ cm.",
                r"On convertit : $13\,000$ cm $= 130$ m ; l'allée mesure $130$ m.",
            ],
            "explication": r"""1. **Lire l'échelle** : $\dfrac{1}{2\,000}$ signifie que les longueurs réelles sont $2\,000$ fois plus grandes que sur le plan (figure).
2. **Calculer dans la même unité** : $6{,}5 \times 2\,000 = 13\,000$ cm.
3. **Convertir** : $100$ cm $= 1$ m, donc $13\,000$ cm $= 130$ m.

::: resultat
Lire l'échelle → multiplier par $2\,000$ → $13\,000$ cm → $130$ m.
:::

::: attention Erreur fréquente
Annoncer $13\,000$ m : le résultat est dans l'unité du plan (le centimètre) ; il faut encore convertir.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le prix de la bouteille",
            "partie": _POURC,
            "enonce": r"La bouteille de $1$ L coûte $2{,}80$ €. Cocher les affirmations vraies.",
            "choix": [
                r"Avec une remise de $35\ \%$, la bouteille coûte $1{,}82$ €.",
                r"Le coefficient multiplicateur d'une baisse de $35\ \%$ est $0{,}65$.",
                r"Une hausse de $10\ \%$ fait passer le prix à $2{,}90$ €.",
                r"Une bouteille qui coûte $2{,}94$ € après une hausse de $5\ \%$ coûtait $2{,}80$ € avant.",
                r"Si $9$ bouteilles sur $60$ sont des cocktails, les cocktails représentent $9\ \%$ des bouteilles.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Baisse de $35\ \%$** : coefficient $1 - \dfrac{35}{100} = 0{,}65$ (vrai), et $2{,}80 \times 0{,}65 = 1{,}82$ € (vrai) (figure).
2. **Hausses** : $+10\ \%$ donne $2{,}80 \times 1{,}1 = 3{,}08$ €, et non $2{,}90$ € (faux) ; $+5\ \%$ : $2{,}80 \times 1{,}05 = 2{,}94$, donc $2{,}94 \div 1{,}05 = 2{,}80$ € (vrai).
3. **Une part en pourcentage** : $\dfrac{9}{60} = 0{,}15$, soit $15\ \%$, et non $9\ \%$ (faux).

::: resultat
Vraies : avec une remise de $35\ \%$, la bouteille coûte $1{,}82$ € ; le coefficient multiplicateur d'une baisse de $35\ \%$ est $0{,}65$ ; une bouteille qui coûte $2{,}94$ € après une hausse de $5\ \%$ coûtait $2{,}80$ € avant.
:::

::: attention Erreur fréquente
Ajouter $10$ centimes pour une hausse de $10\ \%$ : $10\ \%$ de $2{,}80$ € font $0{,}28$ € ; on multiplie par le coefficient $1{,}1$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'évolution de la production",
            "partie": _EVOL,
            "enonce": r"De quel pourcentage la production de jus a-t-elle augmenté entre 2025 et 2026 ?",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9"],
            "refusees": ["216", "8,26", "109"],
            "unite": "%",
            "placeholder": "pourcentage",
            "explication": r"""1. **L'augmentation** : $2\,616 - 2\,400 = 216$ L (figure).
2. **La rapporter à la valeur de départ** : $t = \dfrac{2\,616 - 2\,400}{2\,400} = \dfrac{216}{2\,400} = 0{,}09$.
3. **Écrire en pourcentage et contrôler** : $0{,}09 = 9\ \%$ ; $2\,400 \times 1{,}09 = 2\,616$.

::: resultat
La production a augmenté de $9\ \%$.
:::

::: attention Erreur fréquente
Diviser par la valeur d'arrivée ($\dfrac{216}{2\,616} \approx 8{,}26\ \%$) : un taux d'évolution se calcule toujours par rapport à la valeur de départ.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Deux années de suite",
            "partie": _EVOL,
            "enonce": r"La coopérative prévoit une hausse de $10\ \%$ de sa production en 2027, puis une baisse de $10\ \%$ en 2028, à partir des $2\,616$ L de 2026. Cocher les affirmations vraies.",
            "choix": [
                r"Le coefficient multiplicateur global est $1{,}1 \times 0{,}9 = 0{,}99$.",
                r"En 2028, la production revient à $2\,616$ L.",
                r"En 2028, la production est de $2\,589{,}84$ L.",
                r"Entre 2026 et 2028, la production baisse de $1\ \%$.",
                r"La part du jus de pomme dans les ventes passe de $20\ \%$ à $22\ \%$ : elle augmente de $2\ \%$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Multiplier les coefficients** : $+10\ \%$ puis $-10\ \%$ donnent $1{,}1 \times 0{,}9 = 0{,}99$ (vrai) (figure).
2. **Appliquer** : $2\,616 \times 0{,}99 = 2\,589{,}84$ L (vrai) ; ce n'est pas un retour à $2\,616$ L (faux) ; $0{,}99 = 1 - 0{,}01$ : baisse de $1\ \%$ (vrai).
3. **Points ou pourcentage** : de $20\ \%$ à $22\ \%$, la part gagne $2$ points, soit une hausse de $\dfrac{2}{20} = 10\ \%$, et non de $2\ \%$ (faux).

::: resultat
Vraies : le coefficient multiplicateur global est $1{,}1 \times 0{,}9 = 0{,}99$ ; en 2028, la production est de $2\,589{,}84$ L ; entre 2026 et 2028, la production baisse de $1\ \%$.
:::

::: attention Erreur fréquente
Additionner les pourcentages ($+10 - 10 = 0$) : la baisse de $10\ \%$ porte sur une production déjà augmentée ; on multiplie les coefficients.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
