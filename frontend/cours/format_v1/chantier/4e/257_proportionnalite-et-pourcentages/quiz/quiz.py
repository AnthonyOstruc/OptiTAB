# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Proportionnalité et pourcentages » (4e, notion 257).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (reconnaître, quatrième proportionnelle), _P[2:3]
(pourcentages), _P[3:5] (échelles, vitesse).
Données différentes du cours, des exercices et de la fiche : tableaux 4, 10, 14 (coefficient 1,5) ; taxi
(4 € + 1,50 €/km) ; 7 stylos pour 9,80 € ; 250 g de farine pour 6 personnes ; tableau 5 → 14, 20 → 56 ;
45 % de 220 € ; abonnement de 35 € + 14 % ; 72 places sur 240 ; ±3 %, ±70 % ; jeu à 91 € après −35 % ;
plan au 1/40 (4,6 cm) ; 7 cm pour 35 m ; train à 240 km/h pendant 2 h 45 min ; 42 km en 1 h 30 min ;
voiture à 80 km/h.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_257", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 257,
    "titre": "Proportionnalité et pourcentages",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : reconnaître, quatrième proportionnelle
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un tableau de proportionnalité",
        "partie": _P[0],
        "enonce": r"Lequel de ces tableaux (première ligne $\to$ deuxième ligne) est un tableau de proportionnalité ?",
        "choix": [
            r"$4 \to 6$ ; $10 \to 15$ ; $14 \to 21$",
            r"$4 \to 8$ ; $10 \to 20$ ; $14 \to 30$",
            r"$4 \to 7$ ; $10 \to 13$ ; $14 \to 17$",
            r"$4 \to 2$ ; $10 \to 5$ ; $14 \to 8$",
        ],
        "bonne": 0,
        "explication": r"""1. **Calculer les quotients** « deuxième ligne $\div$ première ligne » pour chaque colonne (figure).
2. **Premier tableau** : $6 \div 4 = 1{,}5$ ; $15 \div 10 = 1{,}5$ ; $21 \div 14 = 1{,}5$, tous égaux.
3. **Les autres** : $2$ ; $2$ puis $30 \div 14 \approx 2{,}14$ ; dans le troisième, on ajoute $3$ ; dans le dernier, $0{,}5$ ; $0{,}5$ puis $8 \div 14 \approx 0{,}57$.

::: resultat
Le tableau $4 \to 6$ ; $10 \to 15$ ; $14 \to 21$ est un tableau de proportionnalité, de coefficient $1{,}5$.
:::

::: attention Erreur fréquente
S'arrêter aux deux premières colonnes : il faut que **tous** les quotients soient égaux.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le prix d'un taxi",
        "partie": _P[0],
        "enonce": r"Le graphique donne le prix d'une course de taxi en fonction de la distance parcourue. Le prix est proportionnel à la distance.",
        "figure": "a2",
        "reponse": False,
        "explication": r"""1. **Regarder le point de départ** : pour $0$ km, le prix vaut déjà $4$ € ; la droite ne passe pas par l'origine (figure).
2. **Confirmer par les quotients** : $2$ km coûtent $7$ €, soit $3{,}5$ € par km ; $6$ km coûtent $13$ €, soit environ $2{,}17$ € par km.
3. **Conclure** : les quotients sont différents, le prix n'est pas proportionnel à la distance. L'affirmation est fausse.

::: resultat
Faux : la droite ne passe pas par l'origine ($4$ € de prise en charge).
:::

::: attention Erreur fréquente
Croire que des points alignés suffisent : la droite doit aussi passer par l'origine.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le prix des stylos",
        "partie": _P[1],
        "enonce": r"$7$ stylos identiques coûtent $9{,}80$ €. Combien coûtent $12$ de ces stylos, en euros ?",
        "nature": "nombre",
        "reponses": ["16,8"],
        "acceptees": ["16,8", "16,80"],
        "refusees": ["14,8"],
        "unite": "€",
        "placeholder": "un prix en euros",
        "explication": r"""1. **Justifier** : les stylos sont identiques, le prix est proportionnel au nombre de stylos (figure).
2. **Passer par l'unité** : un stylo coûte $9{,}80 \div 7 = 1{,}40$ €.
3. **Multiplier** : $12 \times 1{,}40 = 16{,}80$ € ; contrôle : $\dfrac{9{,}80 \times 12}{7} = \dfrac{117{,}6}{7} = 16{,}8$.

::: resultat
$12$ stylos coûtent $16{,}80$ €.
:::

::: attention Erreur fréquente
Ajouter $5$ € parce qu'on achète $5$ stylos de plus ($14{,}80$ €) : on multiplie par le prix d'un stylo.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La farine de la recette",
        "partie": _P[1],
        "enonce": r"Une recette demande $250$ g de farine pour $6$ personnes. Ranger dans l'ordre les étapes du calcul de la masse de farine pour $15$ personnes.",
        "etapes": [
            r"La masse de farine est proportionnelle au nombre de personnes.",
            r"Égalité des quotients : $\dfrac{250}{6} = \dfrac{?}{15}$",
            r"Produits en croix : $6 \times ? = 15 \times 250$",
            r"$? = 3\,750 \div 6 = 625$ g",
        ],
        "explication": r"""1. **Justifier d'abord la proportionnalité** : la recette garde les mêmes proportions (figure).
2. **Écrire l'égalité des quotients puis les produits en croix** : $\dfrac{250}{6} = \dfrac{?}{15}$, donc $6 \times ? = 15 \times 250 = 3\,750$.
3. **Diviser** : $? = 3\,750 \div 6 = 625$ g ; contrôle : $15$ personnes, c'est $2{,}5$ fois $6$, et $250 \times 2{,}5 = 625$.

::: resultat
Ordre : justifier ; égalité des quotients ; produits en croix ; diviser. Il faut $625$ g de farine.
:::

::: attention Erreur fréquente
Utiliser le produit en croix sans avoir justifié la proportionnalité : dans une situation non proportionnelle, il donne un résultat faux.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les propriétés de linéarité",
        "partie": _P[1],
        "enonce": r"Dans un tableau de proportionnalité, $5$ correspond à $14$ et $20$ correspond à $56$. Cocher les affirmations vraies.",
        "choix": [
            r"$25$ correspond à $70$.",
            r"Le coefficient de proportionnalité est $2{,}8$.",
            r"$7$ correspond à $16$, car $7 = 5 + 2$.",
            r"$10$ correspond à $28$.",
            r"$100$ correspond à $784$, car $100 = 5 \times 20$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Additionner deux colonnes** : $25 = 5 + 20$, donc $14 + 56 = 70$ ; **multiplier une colonne** : $10 = 2 \times 5$, donc $2 \times 14 = 28$ (figure).
2. **Le coefficient** : $14 \div 5 = 2{,}8$ et $56 \div 20 = 2{,}8$ ; donc $7$ correspond à $7 \times 2{,}8 = 19{,}6$, et non à $16$.
3. **Pas de produit de deux colonnes** : $100$ correspond à $100 \times 2{,}8 = 280$, et non à $14 \times 56 = 784$.

::: resultat
Vraies : $25$ correspond à $70$ ; le coefficient est $2{,}8$ ; $10$ correspond à $28$.
:::

::: attention Erreur fréquente
Ajouter $2$ aux deux lignes : on peut additionner deux colonnes du tableau, pas un même nombre aux deux lignes.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : pourcentages
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Prendre un pourcentage",
        "partie": _P[2],
        "enonce": r"Combien valent $45\ \%$ de $220$ € ?",
        "choix": [
            r"$99$ €",
            r"$175$ €",
            r"Environ $4{,}89$ €",
            r"$9{,}90$ €",
        ],
        "bonne": 0,
        "explication": r"""1. **Traduire** : prendre $45\ \%$, c'est multiplier par $\dfrac{45}{100} = 0{,}45$ (figure).
2. **Calculer** : $0{,}45 \times 220 = 99$ €.
3. **Contrôler mentalement** : $50\ \%$ de $220$ € font $110$ € et $5\ \%$ font $11$ €, donc $110 - 11 = 99$ €.

::: resultat
$45\ \%$ de $220$ € valent $99$ €.
:::

::: attention Erreur fréquente
Soustraire $45$ à $220$ ($175$ €) : un pourcentage est une fraction de la quantité, pas un nombre à retirer.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une hausse d'abonnement",
        "partie": _P[2],
        "enonce": r"Un abonnement de $35$ € augmente de $14\ \%$ : il coûte alors $39{,}90$ €.",
        "reponse": True,
        "explication": r"""1. **Le coefficient multiplicateur** d'une hausse de $14\ \%$ : $1 + \dfrac{14}{100} = 1{,}14$ (figure).
2. **Appliquer** : $35 \times 1{,}14 = 39{,}9$ €.
3. **Contrôler en deux temps** : la hausse vaut $0{,}14 \times 35 = 4{,}90$ €, et $35 + 4{,}90 = 39{,}90$ €. L'affirmation est vraie.

::: resultat
Vrai : le nouvel abonnement coûte $39{,}90$ €.
:::

::: attention Erreur fréquente
Multiplier par $0{,}14$ et s'arrêter : on obtient le montant de la hausse ($4{,}90$ €), pas le nouveau prix.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le taux de remplissage",
        "partie": _P[2],
        "enonce": r"Dans une salle de cinéma de $240$ places, $72$ places sont occupées. Quel pourcentage des places est occupé ?",
        "nature": "nombre",
        "reponses": ["30"],
        "acceptees": ["30", "30,0"],
        "refusees": ["0,3", "3,33"],
        "unite": "%",
        "placeholder": "un pourcentage",
        "explication": r"""1. **Repérer la partie et le total** : la partie est $72$ places, le total $240$ places (figure).
2. **Diviser la partie par le total** : $\dfrac{72}{240} = 0{,}3$.
3. **Écrire sur $100$** : $0{,}3 = \dfrac{30}{100}$, soit $30\ \%$.

::: resultat
$30\ \%$ des places sont occupées.
:::

::: attention Erreur fréquente
Répondre $0{,}3$ : c'est le quotient, il faut encore le multiplier par $100$ pour obtenir le pourcentage.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les coefficients multiplicateurs",
        "partie": _P[2],
        "enonce": r"Associer chaque évolution au nombre par lequel on multiplie la quantité.",
        "gauche": [
            r"une hausse de $3\ \%$",
            r"une baisse de $3\ \%$",
            r"une hausse de $70\ \%$",
            r"une baisse de $70\ \%$",
        ],
        "droite": [r"$1{,}03$", r"$0{,}97$", r"$1{,}7$", r"$0{,}3$"],
        "explication": r"""1. **Une hausse de $t\ \%$** : on multiplie par $1 + \dfrac{t}{100}$, donc $1{,}03$ pour $3\ \%$ et $1{,}7$ pour $70\ \%$ (figure).
2. **Une baisse de $t\ \%$** : on multiplie par $1 - \dfrac{t}{100}$, donc $0{,}97$ pour $3\ \%$ et $0{,}3$ pour $70\ \%$.
3. **Contrôler** : un coefficient plus grand que $1$ fait augmenter, un coefficient plus petit que $1$ fait diminuer.

::: resultat
Hausse de $3\ \%$ : $1{,}03$ ; baisse de $3\ \%$ : $0{,}97$ ; hausse de $70\ \%$ : $1{,}7$ ; baisse de $70\ \%$ : $0{,}3$.
:::

::: attention Erreur fréquente
Écrire $1{,}3$ pour une hausse de $3\ \%$ : $3\ \%$, c'est $0{,}03$, donc le coefficient est $1{,}03$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le prix avant les soldes",
        "partie": _P[2],
        "enonce": r"Après une réduction de $35\ \%$, un jeu coûte $91$ €. Cocher les affirmations vraies.",
        "choix": [
            r"$91$ € représentent $65\ \%$ du prix initial.",
            r"Le prix initial est $122{,}85$ €.",
            r"Le prix initial est $140$ €.",
            r"La réduction est de $49$ €.",
            r"On retrouve le prix initial en calculant $91 \times 1{,}35$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Ce que représente le prix soldé** : après $35\ \%$ de réduction, il reste $100 - 35 = 65\ \%$ du prix initial (figure).
2. **Quatrième proportionnelle** : $65 \to 91$ et $100 \to ?$, donc $? = \dfrac{91 \times 100}{65} = 140$ € ; la réduction est $140 - 91 = 49$ €.
3. **Vérifier** : $140 \times 0{,}65 = 91$ € ; en revanche, $91 \times 1{,}35 = 122{,}85$ € ne redonne pas le prix initial.

::: resultat
Vraies : $91$ € représentent $65\ \%$ du prix initial ; le prix initial est $140$ € ; la réduction est de $49$ €.
:::

::: attention Erreur fréquente
Ajouter $35\ \%$ au prix soldé : les $35\ \%$ portaient sur le prix de départ, pas sur $91$ €.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : échelles et vitesse
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La longueur d'une table",
        "partie": _P[3],
        "enonce": r"Sur un plan à l'échelle $\dfrac{1}{40}$, une table mesure $4{,}6$ cm. Quelle est sa longueur réelle ?",
        "choix": [
            r"$1{,}84$ m",
            r"$18{,}4$ m",
            r"$4{,}6$ m",
            r"$184$ m",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire l'échelle** : $1$ cm sur le plan représente $40$ cm en réalité (figure).
2. **Multiplier** : $4{,}6 \times 40 = 184$ cm.
3. **Convertir** : $184$ cm $= 1{,}84$ m, une longueur raisonnable pour une table.

::: resultat
La table mesure $1{,}84$ m.
:::

::: attention Erreur fréquente
Oublier que le résultat est en centimètres et écrire $184$ m : on garde l'unité du plan, puis on convertit.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Trouver l'échelle",
        "partie": _P[3],
        "enonce": r"Sur un plan, $7$ cm représentent $35$ m. L'échelle du plan est $\dfrac{1}{500}$.",
        "reponse": True,
        "explication": r"""1. **Même unité** : $35$ m $= 3\,500$ cm (figure).
2. **Écrire le quotient** : $\dfrac{\text{plan}}{\text{réel}} = \dfrac{7}{3\,500}$.
3. **Simplifier par $7$** : $\dfrac{7}{3\,500} = \dfrac{1}{500}$. L'affirmation est vraie.

::: resultat
Vrai : l'échelle est $\dfrac{1}{500}$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{7}{35} = \dfrac{1}{5}$ sans convertir : les deux longueurs doivent être dans la même unité.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La distance du train",
        "partie": _P[4],
        "enonce": r"Un train roule à la vitesse constante de $240$ km/h pendant $2$ h $45$ min. Quelle distance parcourt-il, en km ?",
        "nature": "nombre",
        "reponses": ["660"],
        "acceptees": ["660", "660,0"],
        "refusees": ["588"],
        "unite": "km",
        "placeholder": "une distance en km",
        "explication": r"""1. **Convertir la durée** : $45$ min $= \dfrac{45}{60}$ h $= 0{,}75$ h, donc $2$ h $45$ min $= 2{,}75$ h (figure).
2. **Appliquer $d = v \times t$** : $d = 240 \times 2{,}75 = 660$ km.
3. **Contrôler** : $2$ h donnent $480$ km et $45$ min, les trois quarts d'une heure, donnent $180$ km ; $480 + 180 = 660$ km.

::: resultat
Le train parcourt $660$ km.
:::

::: attention Erreur fréquente
Écrire $2$ h $45$ min $= 2{,}45$ h : on trouverait $588$ km ; $45$ min, c'est $0{,}75$ h.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La vitesse d'un cycliste",
        "partie": _P[4],
        "enonce": r"Un cycliste parcourt $42$ km en $1$ h $30$ min. Ranger dans l'ordre les étapes du calcul de sa vitesse moyenne.",
        "etapes": [
            r"Convertir les minutes : $30$ min $= \dfrac{30}{60}$ h $= 0{,}5$ h",
            r"Écrire la durée en heures décimales : $t = 1{,}5$ h",
            r"Appliquer $v = \dfrac{d}{t}$ : $v = 42 \div 1{,}5$",
            r"Conclure : $v = 28$ km/h",
        ],
        "explication": r"""1. **Convertir la durée en heures décimales** : $30$ min $= 0{,}5$ h, donc $t = 1{,}5$ h (figure).
2. **Appliquer la formule** $v = \dfrac{d}{t} = \dfrac{42}{1{,}5}$.
3. **Calculer et contrôler** : $42 \div 1{,}5 = 28$ km/h ; contrôle : $28 \times 1{,}5 = 42$ km.

::: resultat
Ordre : convertir les minutes ; durée en heures décimales ; $v = \dfrac{d}{t}$ ; conclure. La vitesse moyenne est $28$ km/h.
:::

::: attention Erreur fréquente
Diviser par $1{,}30$ : $1$ h $30$ min n'est pas $1{,}30$ h mais $1{,}5$ h.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Distances et durées",
        "partie": _P[4],
        "enonce": r"Une voiture roule à la vitesse constante de $80$ km/h. Cocher les affirmations vraies.",
        "choix": [
            r"En $45$ min, elle parcourt $60$ km.",
            r"En $1$ h $24$ min, elle parcourt $99{,}2$ km.",
            r"Pour parcourir $200$ km, il lui faut $2$ h $30$ min.",
            r"Pour parcourir $200$ km, il lui faut $2$ h $50$ min.",
            r"En $1$ h $24$ min, elle parcourt $112$ km.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Durées en heures décimales** : $45$ min $= 0{,}75$ h et $1$ h $24$ min $= 1 + \dfrac{24}{60} = 1{,}4$ h (figure).
2. **Distances** : $80 \times 0{,}75 = 60$ km et $80 \times 1{,}4 = 112$ km ($99{,}2$ km correspond à la durée mal convertie $1{,}24$ h).
3. **Durée pour $200$ km** : $t = \dfrac{200}{80} = 2{,}5$ h, et $0{,}5$ h $= 30$ min, soit $2$ h $30$ min, et non $2$ h $50$ min.

::: resultat
Vraies : $60$ km en $45$ min ; $2$ h $30$ min pour $200$ km ; $112$ km en $1$ h $24$ min.
:::

::: attention Erreur fréquente
Lire $2{,}5$ h comme « $2$ h $50$ min » : la partie décimale est une fraction d'heure, $0{,}5$ h $= 30$ min.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et calculer",
        "intro": "Reconnaître la proportionnalité dans un tableau ou sur un graphique, puis calculer une quatrième proportionnelle.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Pourcentages",
        "intro": "Prendre un pourcentage, calculer un taux, appliquer une hausse ou une baisse et retrouver un prix avant réduction.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Échelles et vitesse",
        "intro": "Utiliser l'échelle d'un plan, calculer une échelle, puis relier distance, durée et vitesse moyenne.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
