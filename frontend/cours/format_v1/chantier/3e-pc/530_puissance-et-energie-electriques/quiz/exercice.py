# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Puissance et énergie électriques » (PC 3e, notion 530).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La piscine de Mathéo : pompe de filtration (230 V, 920 W, 8 h par jour, 120 jours) et pompe à chaleur (230 V,
3 450 W) ; kilowattheure à 0,25 €. Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La puissance électrique",
    "Puissance, tension et intensité",
    "L’énergie électrique",
    "Le compteur et la facture",
    "Économiser l’énergie électrique",
    "Bien choisir ses unités",
]
_PUIS, _PUI, _ENER, _FACT, _ECO, _UNIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la piscine de Mathéo",
    "intro": "Une épreuve en 8 questions : plaque signalétique, intensité, énergie consommée, coût d’une saison, économies d’énergie et conversions d’unités.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le local technique de la piscine de Mathéo abrite deux appareils branchés sur le secteur : une pompe de filtration, qui fait circuler l’eau dans le filtre, et une pompe à chaleur, qui réchauffe l’eau. Leurs plaques signalétiques sont reproduites ci-dessous (figure). La pompe de filtration fonctionne $8$ h par jour pendant les $120$ jours de la saison, et le kilowattheure coûte $0{,}25$ €.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lire la plaque",
            "partie": _PUIS,
            "enonce": r"Que signifie l’indication « $920$ W » sur la plaque de la pompe de filtration ?",
            "choix": [
                r"C’est sa puissance nominale, reçue quand elle fonctionne normalement.",
                r"C’est l’énergie qu’elle consomme chaque jour.",
                r"C’est la tension sous laquelle il faut la brancher.",
                r"C’est l’intensité du courant qui la traverse.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’unité** : le watt (W) est l’unité de la puissance (figure).
2. **Les autres indications** : la tension nominale s’écrit en volts ($230$ V), la fréquence du secteur en hertz ($50$ Hz) ; une énergie s’écrirait en Wh ou en kWh.
3. **Conclure** : $920$ W est la puissance nominale de la pompe, celle qu’elle reçoit quand elle fonctionne normalement sous $230$ V.

::: resultat
$920$ W est la puissance nominale de la pompe de filtration.
:::

::: attention Erreur fréquente
Prendre une puissance pour une énergie : la plaque donne une puissance en watts ; l’énergie consommée dépend en plus de la durée de fonctionnement.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Quelle pompe demande le plus de courant ?",
            "partie": _PUI,
            "enonce": r"Affirmation : « La pompe à chaleur est traversée par un courant plus intense que la pompe de filtration. »",
            "reponse": True,
            "explication": r"""1. **La relation** : $P = U \times I$, donc $I = \dfrac{P}{U}$ (figure).
2. **Les deux pompes** : sous $230$ V, $I = 920 \div 230 = 4$ A pour la filtration et $I = 3\,450 \div 230 = 15$ A pour la pompe à chaleur.
3. **Conclure** : à tension égale, l’intensité est proportionnelle à la puissance ; la pompe à chaleur, plus puissante, est traversée par le courant le plus intense : l’affirmation est vraie.

::: resultat
Vrai : $15$ A pour la pompe à chaleur, contre $4$ A pour la pompe de filtration.
:::

::: attention Erreur fréquente
Croire que tous les appareils branchés sur le secteur sont traversés par le même courant : ils ont la même tension, $230$ V, mais pas la même intensité.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’énergie d’une journée",
            "partie": _ENER,
            "enonce": r"Calculer l’énergie consommée par la pompe de filtration en une journée, en kWh.",
            "nature": "nombre",
            "reponses": ["7,36"],
            "acceptees": ["7,36"],
            "refusees": ["7360", "115", "736"],
            "placeholder": "énergie en kWh",
            "explication": r"""1. **Les unités** : pour une énergie en kWh, la puissance en kW et la durée en heures : $920$ W $= 0{,}92$ kW (figure).
2. **La relation** : $E = P \times t$, avec $t = 8$ h.
3. **Calculer** : $E = 0{,}92 \times 8 = 7{,}36$ kWh.

::: resultat
La pompe de filtration consomme $7{,}36$ kWh par jour.
:::

::: attention Erreur fréquente
Garder la puissance en watts ($920 \times 8 = 7\,360$) : on obtient des wattheures, pas des kilowattheures ; ou diviser la puissance par la durée ($920 \div 8 = 115$) : l’énergie est le produit $P \times t$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le coût de la saison",
            "partie": _FACT,
            "enonce": r"Combien coûte la filtration sur toute la saison ?",
            "choix": [
                r"Environ $221$ €.",
                r"Environ $1{,}84$ €.",
                r"Environ $883$ €.",
                r"Environ $27\,600$ €.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’énergie de la saison** : $7{,}36$ kWh par jour pendant $120$ jours : $7{,}36 \times 120 = 883{,}2$ kWh (figure).
2. **Le prix** : on paie l’énergie consommée, à $0{,}25$ € le kilowattheure.
3. **Calculer** : $883{,}2 \times 0{,}25 = 220{,}8$ €, soit environ $221$ €.

::: resultat
La filtration coûte environ $221$ € par saison.
:::

::: attention Erreur fréquente
S’arrêter à un jour ($7{,}36 \times 0{,}25 = 1{,}84$ €) ou oublier le prix ($883$ kWh ne sont pas des euros) : on calcule l’énergie de toute la saison, puis on la multiplie par le prix du kWh.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Consommer moins",
            "partie": _ECO,
            "enonce": r"Sans changer de pompe, que peut faire Mathéo pour diminuer l’énergie consommée par la filtration ?",
            "choix": [
                r"Réduire la durée de filtration chaque jour, par exemple à $6$ h.",
                r"La faire fonctionner la nuit, en heures creuses.",
                r"La brancher sur un circuit protégé par un disjoncteur plus gros.",
                r"La laisser en veille au lieu de l’éteindre.",
            ],
            "bonne": 0,
            "explication": r"""1. **La relation** : $E = P \times t$ ; sans changer de pompe, $P$ reste $0{,}92$ kW : il faut agir sur la durée $t$ (figure).
2. **Réduire la durée** : avec $6$ h au lieu de $8$ h, $E = 0{,}92 \times 6 = 5{,}52$ kWh par jour au lieu de $7{,}36$ kWh.
3. **Les autres propositions** : les heures creuses baissent la facture mais pas l’énergie ; le disjoncteur ne change rien à la consommation ; la veille consomme encore.

::: resultat
Réduire la durée de filtration chaque jour.
:::

::: attention Erreur fréquente
Confondre économiser de l’énergie et payer moins cher : en heures creuses, la pompe consomme exactement la même énergie, seul le prix du kilowattheure est plus bas.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une pompe à vitesse variable",
            "partie": _ECO,
            "enonce": r"Mathéo envisage une pompe à vitesse variable de $400$ W, qui filtrerait la même eau en fonctionnant $11$ h par jour. Cocher les affirmations justes.",
            "choix": [
                r"Elle fonctionne plus longtemps, donc elle consomme plus d’énergie.",
                r"Elle consommerait $4{,}4$ kWh par jour.",
                r"L’économie serait d’environ $2{,}96$ kWh par jour.",
                r"Sur $120$ jours, l’économie vaudrait $2{,}96 \times 120 = 355{,}2$ €.",
                r"Sur $120$ jours, l’économie dépasserait $85$ €.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **L’énergie par jour** : $E = 0{,}4 \times 11 = 4{,}4$ kWh, contre $7{,}36$ kWh pour la pompe actuelle (figure). Elle fonctionne plus longtemps, mais avec une puissance bien plus faible.
2. **L’économie** : $7{,}36 - 4{,}4 = 2{,}96$ kWh par jour, soit $2{,}96 \times 120 = 355{,}2$ kWh sur la saison ; ce sont des kilowattheures, pas des euros.
3. **En euros** : $355{,}2 \times 0{,}25 = 88{,}8$ €, plus de $85$ €.

::: resultat
Vraies : elle consommerait $4{,}4$ kWh par jour ; l’économie serait d’environ $2{,}96$ kWh par jour ; sur $120$ jours, l’économie dépasserait $85$ €.
:::

::: attention Erreur fréquente
Ne regarder que la durée : l’énergie dépend du produit $P \times t$ ; une pompe moins puissante qui tourne plus longtemps peut consommer moins.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les minutes de la pompe à chaleur",
            "partie": _UNIT,
            "enonce": r"Au printemps, la pompe à chaleur fonctionne $18$ min pour remonter la température de l’eau. Calculer l’énergie qu’elle reçoit, en kWh.",
            "nature": "nombre",
            "reponses": ["1,035"],
            "acceptees": ["1,035"],
            "refusees": ["62,1", "0,621", "1035"],
            "placeholder": "énergie en kWh",
            "explication": r"""1. **La durée en heures** : $18$ min $= \dfrac{18}{60}$ h $= 0{,}3$ h (figure).
2. **La puissance en kW** : $3\,450$ W $= 3{,}45$ kW.
3. **Calculer** : $E = P \times t = 3{,}45 \times 0{,}3 = 1{,}035$ kWh.

::: resultat
La pompe à chaleur reçoit $1{,}035$ kWh.
:::

::: attention Erreur fréquente
Écrire $18$ min $= 0{,}18$ h, ou garder les minutes ($3{,}45 \times 18 = 62{,}1$) : une heure compte $60$ minutes, on divise donc par $60$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La même énergie en joules",
            "partie": _UNIT,
            "enonce": r"Exprimer en joules l’énergie reçue par la pompe à chaleur pendant ces $18$ min.",
            "choix": [
                r"$3{,}726 \times 10^{6}$ J",
                r"$3\,726$ J",
                r"$62\,100$ J",
                r"$1{,}035 \times 10^{3}$ J",
            ],
            "bonne": 0,
            "explication": r"""1. **La conversion** : $1$ kWh $= 3{,}6 \times 10^{6}$ J (figure).
2. **Calculer** : $1{,}035 \times 3{,}6 \times 10^{6} = 3{,}726 \times 10^{6}$ J.
3. **Vérifier en watts et en secondes** : $18$ min $= 1\,080$ s ; $E = 3\,450 \times 1\,080 = 3\,726\,000$ J : le même résultat.

::: resultat
L’énergie reçue vaut $3{,}726 \times 10^{6}$ J.
:::

::: attention Erreur fréquente
Multiplier par $3\,600$ au lieu de $3{,}6 \times 10^{6}$ : $1$ Wh vaut $3\,600$ J, mais $1$ kWh vaut $1\,000$ fois plus.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
