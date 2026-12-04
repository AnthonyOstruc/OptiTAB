# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Proportionnalité et pourcentages » (3e, notion 238).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:3] (proportionnalité, quatrième proportionnelle, ratios et
échelles), _P[3:4] (pourcentages, coefficient multiplicateur), _P[4:5] (évolutions).
Données différentes du cours, des exercices et de la fiche : carte de bus (4 voyages 6,80 €, 10 → 17 €,
15 → 25,50 €) ; location de kayak (4 € + 2,50 €/h) ; 6 stylos 8,70 € → 14 stylos ; échelles 1/200, 1/25 000, 1/20,
1/1 000 000 ; 91 € au ratio 3 : 4 ; 35 % de 360 ; −6 % ; chorale 24 hommes sur 64 ; loyer 588 € après +12 % ;
coefficients 0,55, 1,4, 0,95, 0,82, 63 € après −10 % ; livre 25 € → 29,50 € ; +50 % puis −50 % ; musée
3 200 → 2 816 visiteurs ; 88 € +25 % puis −20 % ; 1,05², 0,75 × 1,25, 8 % → 10 %, doublement, 50 → 35.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_238", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 238,
    "titre": "Proportionnalité et pourcentages",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : proportionnalité, ratios et échelles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un tarif proportionnel ?",
        "partie": _P[0],
        "enonce": r"Avec une carte de bus, $4$ voyages coûtent $6{,}80$ €, $10$ voyages coûtent $17$ € et $15$ voyages coûtent $25{,}50$ €. Le prix est-il proportionnel au nombre de voyages ?",
        "choix": [
            r"Oui : un voyage coûte toujours $1{,}70$ €.",
            r"Oui, car le prix augmente quand le nombre de voyages augmente.",
            r"Non, car $17 - 6{,}80$ et $25{,}50 - 17$ sont différents.",
            r"Non, car $25{,}50$ n'est pas un nombre entier.",
        ],
        "bonne": 0,
        "explication": r"""1. **Calculer les quotients prix ÷ voyages** : $\dfrac{6{,}80}{4} = 1{,}70$ ; $\dfrac{17}{10} = 1{,}70$ ; $\dfrac{25{,}50}{15} = 1{,}70$ (figure).
2. **Comparer** : les trois quotients sont égaux, donc le prix est proportionnel au nombre de voyages, de coefficient $1{,}70$.
3. **Écarter les fausses raisons** : deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles ; les différences ne servent pas à reconnaître la proportionnalité.

::: resultat
Oui : le prix est proportionnel au nombre de voyages ; un voyage coûte $1{,}70$ €.
:::

::: attention Erreur fréquente
Comparer des différences : $17 - 6{,}80 = 10{,}20$ correspond à $6$ voyages de plus, et $25{,}50 - 17 = 8{,}50$ à $5$ voyages de plus ; seuls les quotients permettent de conclure.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un graphique",
        "partie": _P[0],
        "enonce": r"Le graphique donne le prix payé, en euros, pour louer un kayak, en fonction de la durée de location, en heures. Affirmation : « Le prix payé est proportionnel à la durée de location. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Regarder où commence la droite** : pour une durée de $0$ h, le prix est déjà de $4$ € (figure).
2. **Appliquer la propriété** : une situation de proportionnalité est représentée par une droite qui passe par l'origine ; ici, la droite ne passe pas par l'origine.
3. **Confirmer avec deux valeurs** : $1$ h coûte $6{,}50$ € et $2$ h coûtent $9$ € ; $\dfrac{6{,}50}{1} \neq \dfrac{9}{2}$ ; l'affirmation est fausse.

::: resultat
Faux : les points sont alignés, mais la droite ne passe pas par l'origine ($4$ € à payer dès le départ).
:::

::: attention Erreur fréquente
Conclure « proportionnel » parce que les points sont alignés : il faut aussi que la droite passe par l'origine.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Passer par l'unité",
        "partie": _P[1],
        "enonce": r"$6$ stylos identiques coûtent $8{,}70$ €. Combien coûtent $14$ de ces stylos, en euros ?",
        "nature": "nombre",
        "reponses": ["20,3"],
        "acceptees": ["20,3", "20,30"],
        "refusees": ["16,7", "121,8", "1,45"],
        "unite": "€",
        "placeholder": "prix",
        "explication": r"""1. **Prix d'un stylo** : $8{,}70 \div 6 = 1{,}45$ € (figure).
2. **Prix de $14$ stylos** : $14 \times 1{,}45 = 20{,}30$ €.
3. **Contrôler avec le produit en croix** : $\dfrac{14 \times 8{,}70}{6} = \dfrac{121{,}8}{6} = 20{,}30$ €.

::: resultat
$14$ stylos coûtent $20{,}30$ €.
:::

::: attention Erreur fréquente
Ajouter $8$ stylos en ajoutant $8$ € ($8{,}70 + 8 = 16{,}70$), ou oublier de diviser par $6$ ($121{,}8$) : on passe par le prix d'un stylo.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des échelles",
        "partie": _P[2],
        "enonce": r"Associer chaque longueur mesurée sur un plan, une carte ou une maquette à la longueur réelle qu'elle représente.",
        "gauche": [r"$3$ cm à l'échelle $\dfrac{1}{200}$", r"$6$ cm à l'échelle $\dfrac{1}{25\,000}$",
                   r"$9$ cm à l'échelle $\dfrac{1}{20}$", r"$2{,}5$ cm à l'échelle $\dfrac{1}{1\,000\,000}$"],
        "droite": [r"$6$ m", r"$1{,}5$ km", r"$1{,}8$ m", r"$25$ km"],
        "explication": r"""1. **Multiplier par le dénominateur de l'échelle** : $3 \times 200 = 600$ cm ; $6 \times 25\,000 = 150\,000$ cm ; $9 \times 20 = 180$ cm ; $2{,}5 \times 1\,000\,000 = 2\,500\,000$ cm (figure).
2. **Convertir en mètres** : $600$ cm $= 6$ m ; $180$ cm $= 1{,}8$ m.
3. **Convertir en kilomètres** : $1$ km $= 100\,000$ cm, donc $150\,000$ cm $= 1{,}5$ km et $2\,500\,000$ cm $= 25$ km.

::: resultat
$3$ cm au $\dfrac{1}{200}$ : $6$ m ; $6$ cm au $\dfrac{1}{25\,000}$ : $1{,}5$ km ; $9$ cm au $\dfrac{1}{20}$ : $1{,}8$ m ; $2{,}5$ cm au $\dfrac{1}{1\,000\,000}$ : $25$ km.
:::

::: attention Erreur fréquente
Oublier que le résultat est en centimètres : $3 \times 200 = 600$ cm, soit $6$ m, et non $600$ m.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Partager selon un ratio",
        "partie": _P[2],
        "enonce": r"Lina et Hugo se partagent $91$ € selon le ratio $3 : 4$ (Lina : Hugo). Cocher les affirmations vraies.",
        "choix": [
            r"Le partage se fait en $7$ parts égales de $13$ €.",
            r"Lina reçoit $39$ € et Hugo reçoit $52$ €.",
            r"Lina reçoit $52$ € et Hugo reçoit $39$ €.",
            r"Hugo reçoit $13$ € de plus que Lina.",
            r"Lina reçoit les $\dfrac{3}{4}$ des $91$ €.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Compter les parts** : $3 + 4 = 7$ parts égales de $91 \div 7 = 13$ € (vrai) (figure).
2. **Distribuer** : Lina a $3$ parts, $3 \times 13 = 39$ € ; Hugo a $4$ parts, $4 \times 13 = 52$ € (vrai) ; l'inverse est faux.
3. **Comparer** : $52 - 39 = 13$ €, une part de plus pour Hugo (vrai) ; Lina reçoit $\dfrac{3}{7}$ du total, et non $\dfrac{3}{4}$ (faux).

::: resultat
Vraies : le partage se fait en $7$ parts égales de $13$ € ; Lina reçoit $39$ € et Hugo reçoit $52$ € ; Hugo reçoit $13$ € de plus que Lina.
:::

::: attention Erreur fréquente
Lire le ratio $3 : 4$ comme la fraction $\dfrac{3}{4}$ du total : le total compte $3 + 4 = 7$ parts.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : pourcentages et coefficient multiplicateur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Appliquer un pourcentage",
        "partie": _P[3],
        "enonce": r"Combien font $35\ \%$ de $360$ ?",
        "choix": [r"$126$", r"$12{,}6$", r"$325$", r"$395$"],
        "bonne": 0,
        "explication": r"""1. **Traduire** : prendre $35\ \%$, c'est multiplier par $\dfrac{35}{100} = 0{,}35$ (figure).
2. **Calculer** : $360 \times 0{,}35 = 126$.
3. **Contrôler par morceaux** : $10\ \%$ de $360$ font $36$, $5\ \%$ font $18$ ; $3 \times 36 + 18 = 126$.

::: resultat
$35\ \%$ de $360$ font $126$.
:::

::: attention Erreur fréquente
Retrancher $35$ ($360 - 35 = 325$) : un pourcentage est une fraction de la quantité, on multiplie par $\dfrac{35}{100}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le coefficient d'une baisse",
        "partie": _P[3],
        "enonce": r"Diminuer un prix de $6\ \%$, c'est le multiplier par $0{,}94$.",
        "reponse": True,
        "explication": r"""1. **La règle** : diminuer de $t\ \%$, c'est multiplier par $1 - \dfrac{t}{100}$ (figure).
2. **Calculer le coefficient** : $1 - \dfrac{6}{100} = 1 - 0{,}06 = 0{,}94$.
3. **Contrôler sur $100$ €** : $100 \times 0{,}94 = 94$ €, soit $6$ € de moins ; l'affirmation est vraie.

::: resultat
Vrai : une baisse de $6\ \%$ correspond au coefficient multiplicateur $0{,}94$.
:::

::: attention Erreur fréquente
Écrire $0{,}6$ ou $0{,}06$ : $0{,}06$ ne donne que la baisse elle-même, et $0{,}6$ correspondrait à une baisse de $40\ \%$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une part en pourcentage",
        "partie": _P[3],
        "enonce": r"Une chorale compte $64$ membres, dont $24$ hommes. Quel pourcentage des membres sont des hommes ?",
        "nature": "nombre",
        "reponses": ["37,5"],
        "acceptees": ["37,5"],
        "refusees": ["2,67", "40", "0,375"],
        "unite": "%",
        "placeholder": "pourcentage",
        "explication": r"""1. **Écrire la part** : $\dfrac{24}{64}$, la partie sur le tout (figure).
2. **Calculer** : $\dfrac{24}{64} = \dfrac{3}{8} = 0{,}375$.
3. **Passer en pourcentage** : $0{,}375 \times 100 = 37{,}5$ ; les hommes représentent $37{,}5\ \%$ de la chorale.

::: resultat
Les hommes représentent $37{,}5\ \%$ des membres.
:::

::: attention Erreur fréquente
Diviser le tout par la partie ($64 \div 24 \approx 2{,}67$) ou s'arrêter à $0{,}375$ : c'est la partie sur le tout, multipliée par $100$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retrouver la valeur de départ",
        "partie": _P[3],
        "enonce": r"Après une hausse de $12\ \%$, un loyer est de $588$ €. Ranger dans l'ordre les étapes pour retrouver le loyer de départ.",
        "etapes": [
            r"Une hausse de $12\ \%$ correspond au coefficient multiplicateur $1{,}12$.",
            r"Loyer de départ $\times 1{,}12 = 588$.",
            r"On divise par le coefficient : $588 \div 1{,}12$.",
            r"Le loyer de départ était de $525$ €.",
            r"Contrôle : $525 \times 1{,}12 = 588$.",
        ],
        "explication": r"""1. **Le coefficient** : une hausse de $12\ \%$ multiplie par $1 + \dfrac{12}{100} = 1{,}12$ (figure).
2. **Revenir en arrière** : on a multiplié le loyer de départ par $1{,}12$, on divise donc $588$ par $1{,}12$ : $525$ €.
3. **Contrôler** : $525 \times 1{,}12 = 588$.

::: resultat
Coefficient $1{,}12$ → équation → division → $525$ € → contrôle.
:::

::: attention Erreur fréquente
Retirer $12\ \%$ de $588$ € ($588 \times 0{,}88 = 517{,}44$ €) : les $12\ \%$ portent sur le loyer de départ, pas sur le loyer final.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Coefficients multiplicateurs",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Une baisse de $45\ \%$ correspond au coefficient multiplicateur $0{,}55$.",
            r"Multiplier par $1{,}4$ revient à augmenter de $40\ \%$.",
            r"Multiplier par $0{,}95$ revient à baisser de $95\ \%$.",
            r"Après une baisse de $18\ \%$, un prix de $50$ € passe à $41$ €.",
            r"Un prix de $63$ €, obtenu après une baisse de $10\ \%$, valait $69{,}30$ € avant la baisse.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Du pourcentage au coefficient** : $1 - 0{,}45 = 0{,}55$ (vrai) ; $1{,}4 = 1 + 0{,}4$, hausse de $40\ \%$ (vrai) ; $0{,}95 = 1 - 0{,}05$, baisse de $5\ \%$ seulement (faux) (figure).
2. **Appliquer** : $50 \times (1 - 0{,}18) = 50 \times 0{,}82 = 41$ € (vrai).
3. **Revenir en arrière** : on divise par le coefficient : $63 \div 0{,}9 = 70$ € ; $69{,}30$ € vient d'une hausse de $10\ \%$ appliquée à $63$ € (faux).

::: resultat
Vraies : une baisse de $45\ \%$ correspond au coefficient multiplicateur $0{,}55$ ; multiplier par $1{,}4$ revient à augmenter de $40\ \%$ ; après une baisse de $18\ \%$, un prix de $50$ € passe à $41$ €.
:::

::: attention Erreur fréquente
Lire le coefficient $0{,}95$ comme « $95\ \%$ de baisse » : il garde $95\ \%$ de la valeur, donc il en retire $5\ \%$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : évolutions
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un pourcentage d'évolution",
        "partie": _P[4],
        "enonce": r"Le prix d'un livre passe de $25$ € à $29{,}50$ €. Quel est le pourcentage d'évolution ?",
        "choix": [r"$+18\ \%$", r"$+4{,}5\ \%$", r"$+15{,}3\ \%$", r"$+118\ \%$"],
        "bonne": 0,
        "explication": r"""1. **L'augmentation** : $29{,}50 - 25 = 4{,}50$ € (figure).
2. **Le taux** : $t = \dfrac{29{,}50 - 25}{25} = \dfrac{4{,}50}{25} = 0{,}18$, soit $+18\ \%$.
3. **Contrôler** : $25 \times 1{,}18 = 29{,}50$ €.

::: resultat
Le prix a augmenté de $18\ \%$.
:::

::: attention Erreur fréquente
Diviser par le prix d'arrivée ($\dfrac{4{,}50}{29{,}50} \approx 15{,}3\ \%$) ou donner l'écart en euros ($4{,}5$) : on divise l'écart par la valeur de départ.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une hausse puis une baisse",
        "partie": _P[4],
        "enonce": r"Une hausse de $50\ \%$ suivie d'une baisse de $50\ \%$ ramène à la valeur de départ.",
        "reponse": False,
        "explication": r"""1. **Les coefficients** : $+50\ \%$ donne $\times 1{,}5$ ; $-50\ \%$ donne $\times 0{,}5$ (figure).
2. **Les enchaîner** : $1{,}5 \times 0{,}5 = 0{,}75$ ; par exemple $100 \to 150 \to 75$.
3. **Conclure** : $0{,}75 = 1 - 0{,}25$, c'est une baisse de $25\ \%$ ; l'affirmation est fausse.

::: resultat
Faux : au total, la valeur baisse de $25\ \%$.
:::

::: attention Erreur fréquente
Additionner les pourcentages ($+50 - 50 = 0$) : la baisse porte sur la valeur déjà augmentée ; on multiplie les coefficients.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une baisse en pourcentage",
        "partie": _P[4],
        "enonce": r"Le nombre de visiteurs d'un musée passe de $3\,200$ à $2\,816$. De quel pourcentage a-t-il baissé ?",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["88", "13,64", "384"],
        "unite": "%",
        "placeholder": "pourcentage",
        "explication": r"""1. **L'évolution** : $2\,816 - 3\,200 = -384$ visiteurs (figure).
2. **Le taux** : $t = \dfrac{2\,816 - 3\,200}{3\,200} = \dfrac{-384}{3\,200} = -0{,}12$.
3. **Conclure et contrôler** : c'est une baisse de $12\ \%$ ; $3\,200 \times 0{,}88 = 2\,816$.

::: resultat
Le nombre de visiteurs a baissé de $12\ \%$.
:::

::: attention Erreur fréquente
Confondre le coefficient $0{,}88$ avec le pourcentage ($88$) : $0{,}88 = 1 - 0{,}12$, la baisse est de $12\ \%$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Deux évolutions successives",
        "partie": _P[4],
        "enonce": r"Un article coûte $88$ €. Son prix augmente de $25\ \%$, puis baisse de $20\ \%$. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Hausse de $25\ \%$ : on multiplie $88$ € par $1{,}25$.",
            r"Après la hausse, l'article coûte $110$ €.",
            r"Baisse de $20\ \%$ : on multiplie $110$ € par $0{,}8$.",
            r"Après la baisse, l'article coûte de nouveau $88$ €.",
            r"Contrôle : le coefficient global $1{,}25 \times 0{,}8 = 1$ ne change pas le prix.",
        ],
        "explication": r"""1. **La hausse** : $88 \times 1{,}25 = 110$ € (figure).
2. **La baisse, appliquée au nouveau prix** : $110 \times 0{,}8 = 88$ €.
3. **Contrôler avec le coefficient global** : $1{,}25 \times 0{,}8 = 1$ : ces deux évolutions se compensent exactement.

::: resultat
Hausse ($\times 1{,}25$) → $110$ € → baisse ($\times 0{,}8$) → $88$ € → contrôle par $1{,}25 \times 0{,}8 = 1$.
:::

::: attention Erreur fréquente
Croire qu'une hausse et une baisse ne se compensent que si elles ont le même pourcentage : $+20\ \%$ puis $-20\ \%$ donnent $\times 0{,}96$, alors que $+25\ \%$ puis $-20\ \%$ donnent $\times 1$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Évolutions et points",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Deux hausses successives de $5\ \%$ font une hausse de $10{,}25\ \%$.",
            r"Une baisse de $25\ \%$ suivie d'une hausse de $25\ \%$ fait une baisse de $6{,}25\ \%$.",
            r"Un taux de réussite qui passe de $8\ \%$ à $10\ \%$ augmente de $2\ \%$.",
            r"Une valeur qui double a augmenté de $200\ \%$.",
            r"Le taux d'évolution de $50$ à $35$ est $-30\ \%$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Évolutions successives** : $1{,}05 \times 1{,}05 = 1{,}1025$, hausse de $10{,}25\ \%$ (vrai) ; $0{,}75 \times 1{,}25 = 0{,}9375$, baisse de $6{,}25\ \%$ (vrai) (figure).
2. **Taux d'évolution** : $\dfrac{35 - 50}{50} = -0{,}3$, soit $-30\ \%$ (vrai) ; doubler, c'est multiplier par $2 = 1 + 1$ : hausse de $100\ \%$, et non de $200\ \%$ (faux).
3. **Points** : de $8\ \%$ à $10\ \%$, le taux gagne $2$ points, soit une hausse de $\dfrac{2}{8} = 25\ \%$ (faux).

::: resultat
Vraies : deux hausses successives de $5\ \%$ font une hausse de $10{,}25\ \%$ ; une baisse de $25\ \%$ suivie d'une hausse de $25\ \%$ fait une baisse de $6{,}25\ \%$ ; le taux d'évolution de $50$ à $35$ est $-30\ \%$.
:::

::: attention Erreur fréquente
Confondre points et pourcentage : un écart entre deux pourcentages se compte en points ; le pourcentage d'évolution se calcule par rapport à la valeur de départ.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Proportionnalité, ratios et échelles",
        "intro": "Reconnaître une situation de proportionnalité, calculer une quatrième proportionnelle, partager selon un ratio et utiliser une échelle.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Pourcentages et coefficient multiplicateur",
        "intro": "Appliquer un pourcentage, exprimer une part en pourcentage, utiliser un coefficient multiplicateur et retrouver une valeur de départ.",
        "duree": 7,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Évolutions en pourcentage",
        "intro": "Calculer un pourcentage d'évolution, enchaîner deux évolutions et distinguer points et pourcentage.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
