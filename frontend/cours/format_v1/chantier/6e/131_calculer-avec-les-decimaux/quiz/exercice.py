# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Calculer avec les décimaux » (6e, notion 131).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour des courses du goûter de la classe : addition
posée, multiplication par 10, prix unitaire par division, multiplication par 0,01, produit de deux décimaux, calcul
de tête, dépense totale et monnaie rendue.
Les huit questions couvrent les sept parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Additionner et soustraire",
    "Multiplier et diviser par 10, 100, 1 000",
    "Multiplier par 0,1 ; 0,01 ; 0,001",
    "Multiplier deux décimaux",
    "Diviser par un entier",
    "Calculer de tête",
    "Résoudre un problème",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le goûter de la classe",
    "intro": "Une épreuve en 8 questions autour des courses du goûter : additionner, multiplier, diviser, calculer de tête, rendre la monnaie.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Sami fait les courses du goûter de la classe avec $30$ €. Au magasin :

un pack de $3$ bouteilles de jus coûte $5{,}58$ € ; les clémentines coûtent $2{,}90$ € le kg ; un paquet de $100$ gobelets coûte $3{,}70$ € ; un sachet de madeleines coûte $2{,}65$ €.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Additionner des décimaux",
            "partie": _I,
            "enonce": r"Combien coûtent ensemble le paquet de gobelets et un sachet de madeleines ?",
            "choix": [r"$6{,}35$ €", r"$5{,}72$ €", r"$5{,}35$ €", r"$63{,}5$ €"],
            "bonne": 0,
            "explication": r"""1. **Poser virgule sous virgule** : $3{,}70$ au-dessus de $2{,}65$, les dixièmes sous les dixièmes, les centièmes sous les centièmes (figure).
2. **Additionner de droite à gauche** : centièmes $0 + 5 = 5$ ; dixièmes $7 + 6 = 13$, on écrit $3$ et on retient $1$ ; unités $3 + 2 + 1 = 6$.
3. **Contrôler avec un ordre de grandeur** : $4 + 3 = 7$, proche de $6{,}35$.

::: resultat
Ensemble, ils coûtent $6{,}35$ €.
:::

::: attention Erreur fréquente
Additionner à part les entiers et les chiffres après la virgule, sans aligner : $3 + 2 = 5$ et $7 + 65 = 72$ donnent $5{,}72$. Les dixièmes s'ajoutent aux dixièmes, avec une retenue s'il le faut.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Multiplier par 10",
            "partie": _II,
            "enonce": r"$10$ paquets de gobelets coûtent $37$ €.",
            "reponse": True,
            "explication": r"""1. **Le calcul** : $10$ paquets à $3{,}70$ € coûtent $3{,}70 \times 10$ €.
2. **Multiplier par $10$** : chaque chiffre avance d'un rang vers la gauche ; les $3$ unités deviennent $3$ dizaines, les $7$ dixièmes deviennent $7$ unités (figure).
3. **Conclure** : $3{,}70 \times 10 = 37{,}0 = 37$.

::: resultat
Vrai : $10$ paquets coûtent $37$ €.
:::

::: attention Erreur fréquente
« Ajouter un zéro » : on écrirait $3{,}700$, qui vaut toujours $3{,}7$. Pour un décimal, ce sont les chiffres qui avancent d'un rang.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Multiplier deux décimaux",
            "partie": _IV,
            "enonce": r"Sami prend $1{,}5$ kg de clémentines. Combien paie-t-il, en euros ?",
            "nature": "nombre",
            "reponses": ["4,35"],
            "acceptees": ["4,35", "4.35", "4,350"],
            "refusees": ["0,435", "43,5", "4,4", "435", "4,45"],
            "placeholder": "nombre à virgule",
            "explication": r"""1. **Le calcul** : $1{,}5$ kg à $2{,}90$ € le kg coûtent $2{,}90 \times 1{,}5$ €.
2. **Multiplier sans les virgules** : on pose les nombres alignés à droite, $290 \times 15 = 4\,350$ (figure).
3. **Placer la virgule** : $2$ chiffres après la virgule dans $2{,}90$ et $1$ dans $1{,}5$, soit $3$ ; $4{,}350 = 4{,}35$. Contrôle : $3 \times 1{,}5 = 4{,}5$, proche.

::: resultat
Sami paie $4{,}35$ € de clémentines.
:::

::: attention Erreur fréquente
Supprimer le zéro de $4\,350$ avant de placer la virgule : on garde $435$ et on trouve $0{,}435$ €. On place d'abord la virgule, on retire les zéros inutiles ensuite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Diviser par un entier",
            "partie": _V,
            "enonce": r"Quel est le prix d'une bouteille de jus ?",
            "choix": [r"$1{,}86$ €", r"$18{,}6$ €", r"$1{,}96$ €", r"$0{,}186$ €"],
            "bonne": 0,
            "explication": r"""1. **Le calcul** : le pack de $3$ bouteilles coûte $5{,}58$ €, donc une bouteille coûte $5{,}58 \div 3$ €.
2. **Poser la division** : $5 \div 3 = 1$, reste $2$ ; en abaissant les dixièmes, on écrit la virgule au quotient, $25 \div 3 = 8$, reste $1$ ; puis $18 \div 3 = 6$, reste $0$ (figure).
3. **Vérifier** : $1{,}86 \times 3 = 5{,}58$.

::: resultat
Une bouteille coûte $1{,}86$ €.
:::

::: attention Erreur fréquente
Oublier la virgule au quotient en abaissant les dixièmes : on obtient $186$, ou $18{,}6$ si on la place au hasard. L'ordre de grandeur $6 \div 3 = 2$ montre que le prix est proche de $2$ €.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Multiplier par 0,01",
            "partie": _III,
            "enonce": r"Cocher les calculs qui donnent le prix d'un gobelet, en euros.",
            "choix": [
                r"$3{,}70 \div 100$",
                r"$3{,}70 \times 0{,}01$",
                r"$3{,}70 \div 10 \div 10$",
                r"$3{,}70 \times 0{,}1$",
                r"$3{,}70 \times 100$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le calcul** : $100$ gobelets coûtent $3{,}70$ €, donc un gobelet coûte $3{,}70 \div 100$ €.
2. **Les écritures équivalentes** : multiplier par $0{,}01$, c'est diviser par $100$ ; diviser deux fois par $10$, c'est aussi diviser par $100$. Chaque chiffre recule de $2$ rangs (figure).
3. **Les calculs faux** : $3{,}70 \times 0{,}1 = 0{,}37$ ne divise que par $10$ ; $3{,}70 \times 100 = 370$ est le prix de $100$ paquets.

::: resultat
Justes : $3{,}70 \div 100$ ; $3{,}70 \times 0{,}01$ ; $3{,}70 \div 10 \div 10$. Un gobelet coûte $0{,}037$ €.
:::

::: attention Erreur fréquente
Croire que multiplier rend toujours plus grand : multiplier par $0{,}01$, nombre plus petit que $1$, donne un résultat plus petit.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Calculer de tête",
            "partie": _VI,
            "enonce": r"Sami calcule de tête. Associer chaque calcul à son résultat.",
            "gauche": [r"$2{,}65 \times 9$", r"$5{,}58 \times 5$", r"$3{,}70 \times 11$", r"$2{,}90 \times 0{,}25$"],
            "droite": [r"$23{,}85$", r"$27{,}9$", r"$40{,}7$", r"$0{,}725$"],
            "explication": r"""1. **$\times 9$ et $\times 11$** : $2{,}65 \times 9 = 26{,}5 - 2{,}65 = 23{,}85$ ; $3{,}70 \times 11 = 37 + 3{,}7 = 40{,}7$ (figure).
2. **$\times 5$ : $\times 10$ puis la moitié** : $5{,}58 \times 10 = 55{,}8$, et la moitié de $55{,}8$ est $27{,}9$.
3. **$\times 0{,}25$ : le quart** : la moitié de $2{,}90$ est $1{,}45$, et la moitié de $1{,}45$ est $0{,}725$.

::: resultat
$2{,}65 \times 9 = 23{,}85$ ; $5{,}58 \times 5 = 27{,}9$ ; $3{,}70 \times 11 = 40{,}7$ ; $2{,}90 \times 0{,}25 = 0{,}725$.
:::

::: attention Erreur fréquente
Pour $\times 9$, retirer $1$ au lieu du nombre lui-même : $26{,}5 - 1 = 25{,}5$ est faux. Multiplier par $9$, c'est multiplier par $10$ puis retirer une fois le nombre.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Résoudre un problème",
            "partie": _VII,
            "enonce": r"Sami achète le pack de jus, $1{,}5$ kg de clémentines, le paquet de gobelets et $2$ sachets de madeleines. Combien dépense-t-il, en euros ?",
            "nature": "nombre",
            "reponses": ["18,93"],
            "acceptees": ["18,93", "18.93"],
            "refusees": ["16,28", "18,83", "19", "17,93"],
            "placeholder": "nombre à virgule",
            "explication": r"""1. **Le prix de chaque achat** : jus $5{,}58$ € ; clémentines $2{,}90 \times 1{,}5 = 4{,}35$ € ; gobelets $3{,}70$ € ; madeleines $2 \times 2{,}65 = 5{,}30$ € (figure).
2. **Additionner** : $5{,}58 + 4{,}35 + 3{,}70 + 5{,}30 = 18{,}93$.
3. **Contrôler** : ordre de grandeur $6 + 4 + 4 + 5 = 19$, proche de $18{,}93$.

::: resultat
Sami dépense $18{,}93$ €.
:::

::: attention Erreur fréquente
Oublier qu'il y a $2$ sachets de madeleines : on trouve $16{,}28$ €. On fait la liste des achats avant de calculer.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Soustraire et vérifier",
            "partie": _I,
            "enonce": r"Après ces achats, il reste $12{,}07$ € à Sami sur ses $30$ €.",
            "reponse": False,
            "explication": r"""1. **Le calcul** : il reste $30 - 18{,}93$ €.
2. **Poser la soustraction** : on écrit $30{,}00$ pour aligner les virgules, puis on soustrait de droite à gauche avec les retenues ; $30{,}00 - 18{,}93 = 11{,}07$ (figure).
3. **Vérifier par une addition** : $11{,}07 + 18{,}93 = 30$.

::: resultat
Faux : il reste $11{,}07$ € à Sami, et non $12{,}07$ €.
:::

::: attention Erreur fréquente
Oublier une retenue dans la soustraction : on trouve $12{,}07$. L'addition de contrôle le montre, car $12{,}07 + 18{,}93 = 31$, et non $30$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
