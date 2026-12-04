# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Proportionnalité et échelles » (6e, notion 134).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour de l'atelier confiture de la classe :
fois plus, prix par lot, coefficient, correspondances fléchées, plan à l'échelle dans les deux sens, problème à
plusieurs grandeurs et erreur de l'addition des deux lignes.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Deux grandeurs proportionnelles",
    "Reconnaître une situation de proportionnalité",
    "Représenter : un tableau ou des flèches",
    "Calculer une valeur manquante",
    "Plans, cartes et échelles",
    "Résoudre un problème",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'atelier confiture",
    "intro": "Une épreuve en 8 questions autour d'un atelier confiture : reconnaître la proportionnalité, calculer une quantité, lire et utiliser un plan à l'échelle, résoudre un problème.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""La classe prépare de la confiture de fraises. La recette : pour $1$ kg de fraises, il faut $750$ g de sucre, et on remplit $4$ pots. Les quantités sont proportionnelles.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Fois plus",
            "partie": _I,
            "enonce": r"Pour $2$ kg de fraises, il faut $1\,500$ g de sucre.",
            "reponse": True,
            "explication": r"""1. **Repérer le rapport** : $2$ kg, c'est $2$ fois plus que $1$ kg (figure).
2. **Appliquer la propriété** : la masse de sucre est donc $2$ fois plus grande, $2 \times 750 = 1\,500$ g.
3. **Contrôler avec le coefficient** : on multiplie toujours la masse de fraises (en kg) par $750$ ; $2 \times 750 = 1\,500$.

::: resultat
Vrai : pour $2$ kg de fraises, il faut $1\,500$ g de sucre.
:::

::: attention Erreur fréquente
Ajouter $1$ aux deux grandeurs ($1$ kg de plus, donc $751$ g) : on multiplie les deux grandeurs par **le même nombre**.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un prix par lot",
            "partie": _II,
            "enonce": r"Les pots vides coûtent $0{,}85$ € l'un, ou $4{,}20$ € le lot de $6$. Le prix est-il proportionnel au nombre de pots ?",
            "choix": [
                r"Non : $6$ pots à l'unité coûtent $5{,}10$ €",
                r"Oui : le prix augmente avec le nombre de pots",
                r"Oui : $4{,}20 \div 6 = 0{,}70$ € par pot",
                r"Non : $0{,}85$ n'est pas un nombre entier",
            ],
            "bonne": 0,
            "explication": r"""1. **Le prix de $6$ pots à l'unité** : $6 \times 0{,}85 = 5{,}10$ € (figure).
2. **Comparer avec le lot** : le lot de $6$ coûte $4{,}20$ €, et non $5{,}10$ € ; le prix d'un pot n'est pas toujours le même.
3. **Conclure** : un prix par lot n'est pas proportionnel au nombre de pots.

::: resultat
Non : $6$ pots à l'unité coûtent $5{,}10$ €, mais le lot coûte $4{,}20$ €.
:::

::: attention Erreur fréquente
Dire « proportionnel » parce que le prix augmente avec le nombre de pots : il faut multiplier **toujours** par le même nombre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le coefficient",
            "partie": _IV,
            "enonce": r"Combien de grammes de sucre faut-il pour $1{,}4$ kg de fraises ?",
            "nature": "nombre",
            "reponses": ["1050"],
            "acceptees": ["1050", "1 050"],
            "refusees": ["750,4", "750.4", "750", "1400", "105"],
            "placeholder": "nombre entier",
            "explication": r"""1. **Le coefficient** : pour $1$ kg de fraises, $750$ g de sucre ; on multiplie la masse de fraises (en kg) par $750$ (figure).
2. **Décomposer** : $1{,}4 = 1 + 0{,}4$ ; pour $0{,}4$ kg, $0{,}4 \times 750 = 300$ g.
3. **Additionner** : $750 + 300 = 1\,050$ g, c'est-à-dire $1{,}4 \times 750 = 1\,050$.

::: resultat
Il faut $1\,050$ g de sucre.
:::

::: attention Erreur fréquente
Ajouter $0{,}4$ à $750$ (et trouver $750{,}4$ g) : pour $0{,}4$ kg de fraises de plus, on ajoute **le sucre de $0{,}4$ kg**, soit $300$ g.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Des correspondances",
            "partie": _III,
            "enonce": r"Associer chaque masse de fraises à la masse de sucre nécessaire.",
            "gauche": [r"$240$ g", r"$2$ kg", r"$1{,}2$ kg", r"$6$ kg"],
            "droite": [r"$180$ g", r"$1{,}5$ kg", r"$900$ g", r"$4{,}5$ kg"],
            "explication": r"""1. **La règle** : $1\,000$ g de fraises demandent $750$ g de sucre ; on multiplie toujours par $0{,}75$ (figure).
2. **Avec des grammes** : $240 \times 0{,}75 = 180$ g ; $1{,}2$ kg $= 1\,200$ g, et $1\,200 \times 0{,}75 = 900$ g.
3. **Avec des kilogrammes** : $2 \times 0{,}75 = 1{,}5$ kg ; $6 \times 0{,}75 = 4{,}5$ kg.

::: resultat
$240$ g $\longrightarrow$ $180$ g ; $2$ kg $\longrightarrow$ $1{,}5$ kg ; $1{,}2$ kg $\longrightarrow$ $900$ g ; $6$ kg $\longrightarrow$ $4{,}5$ kg.
:::

::: attention Erreur fréquente
Confondre $1{,}2$ kg et $120$ g : on convertit avant de comparer, $1{,}2$ kg $= 1\,200$ g.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Du plan à la réalité",
            "partie": _V,
            "enonce": r"Sur le plan de la salle, $1$ cm représente $25$ cm. La table de travail mesure $7{,}6$ cm sur le plan. Quelle est sa longueur réelle ?",
            "choix": [r"$1{,}90$ m", r"$190$ m", r"$32{,}6$ cm", r"$19$ cm"],
            "bonne": 0,
            "explication": r"""1. **Lire l'échelle** : $1$ cm sur le plan représente $25$ cm en réalité ; on multiplie par $25$ (figure).
2. **Calculer** : $7{,}6 \times 25 = 190$ cm.
3. **Convertir** : $190$ cm $= 1{,}90$ m, une longueur raisonnable pour une table.

::: resultat
La table mesure $1{,}90$ m.
:::

::: attention Erreur fréquente
Garder le nombre $190$ en changeant d'unité ($190$ m) : $190$ cm, c'est $1{,}90$ m.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un problème à trois grandeurs",
            "partie": _VI,
            "enonce": r"La classe dispose de $3{,}5$ kg de fraises. Cocher les affirmations justes.",
            "choix": [
                r"On peut remplir $14$ pots",
                r"Il faut $2\,625$ g de sucre",
                r"Il faut plus de $2{,}5$ kg de sucre",
                r"On peut remplir $7{,}5$ pots",
                r"Il faut $753{,}5$ g de sucre",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le rapport** : $3{,}5$ kg, c'est $3{,}5$ fois $1$ kg ; on multiplie toutes les quantités par $3{,}5$ (figure).
2. **Les pots** : $4 \times 3{,}5 = 14$ pots ; **le sucre** : $750 \times 3{,}5 = 2\,625$ g, soit $2{,}625$ kg, plus de $2{,}5$ kg.
3. **Les pièges** : $7{,}5 = 4 + 3{,}5$ et $753{,}5 = 750 + 3{,}5$ ajoutent au lieu de multiplier.

::: resultat
Justes : $14$ pots ; $2\,625$ g de sucre ; plus de $2{,}5$ kg de sucre.
:::

::: attention Erreur fréquente
Ajouter le même nombre aux deux grandeurs : dans une situation de proportionnalité, on **multiplie** par le même nombre.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "De la réalité au plan",
            "partie": _V,
            "enonce": r"Sur le même plan ($1$ cm pour $25$ cm), quelle longueur, en centimètres, faut-il dessiner pour une étagère de $2{,}75$ m ?",
            "nature": "nombre",
            "reponses": ["11"],
            "acceptees": ["11", "11,0"],
            "refusees": ["0,11", "68,75", "110", "275", "9"],
            "placeholder": "nombre de cm",
            "explication": r"""1. **Même unité** : $2{,}75$ m $= 275$ cm (figure).
2. **Diviser par l'échelle** : chaque centimètre du plan représente $25$ cm ; $275 \div 25 = 11$.
3. **Vérifier** : $11 \times 25 = 275$ cm, soit $2{,}75$ m.

::: resultat
On dessine l'étagère sur $11$ cm.
:::

::: attention Erreur fréquente
Diviser $2{,}75$ par $25$ sans convertir les mètres en centimètres : les deux longueurs doivent être dans la **même unité**.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Additionner : le piège",
            "partie": _IV,
            "enonce": r"Au marché, le prix des fraises est proportionnel à la masse : $1{,}5$ kg coûtent $5{,}70$ €. Alors $2{,}5$ kg coûtent $6{,}70$ €.",
            "reponse": False,
            "explication": r"""1. **Fois moins** : $0{,}5$ kg, c'est $3$ fois moins que $1{,}5$ kg ; $5{,}70 \div 3 = 1{,}90$ € (figure).
2. **Fois plus** : $2{,}5$ kg, c'est $5$ fois $0{,}5$ kg ; $5 \times 1{,}90 = 9{,}50$ €.
3. **Le piège** : $6{,}70$ € ajoute $1$ aux deux lignes ($1$ kg de plus, $1$ € de plus) ; $1$ kg coûte en fait $3{,}80$ €.

::: resultat
Faux : $2{,}5$ kg coûtent $9{,}50$ €.
:::

::: attention Erreur fréquente
Ajouter le même nombre aux deux lignes : on ajoute **le prix de la masse ajoutée**, ici $3{,}80$ € pour $1$ kg.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
