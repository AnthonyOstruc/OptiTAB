# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Grandeurs et mesures » (3e, notion 239).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un atelier fabrique des bougies en cire : colonne = cylindre r = 4 cm, h = 15 cm (240π ≈ 754 cm³) ; pointe = cône
r = 3 cm, h = 14 cm (42π ≈ 132 cm³) ; mini = réduction de rapport 1/2 de la colonne (30π ≈ 94 cm³) ; cire à
0,9 g/cm³ (colonne : 216π ≈ 679 g) ; la colonne raccourcit de 0,3 cm par heure (50 h) ; cuve de 0,036 m³ = 36 L ;
machine à 1,4 L/min pendant 10 min = 14 L → 18 colonnes pleines ; 50 colonnes ≈ 33,9 kg → 7 sacs de 5 kg ;
camionnette 21 km en 20 min = 63 km/h.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Conversions",
    "Volumes des solides",
    "Agrandissement et réduction",
    "Grandeurs composées",
    "Contrôler un résultat",
]
_CONV, _VOL, _AGR, _COMP, _CTRL = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'atelier de bougies",
    "intro": "Une épreuve en 8 questions : conversions, volumes d'un cylindre et d'un cône, réduction, masse volumique, durée, débit et contrôle des résultats, autour d'un atelier qui fabrique des bougies.",
    "duree": 25,
    "parties": [_CONV, _VOL, _AGR, _COMP, _CTRL],
    "contexte": r"""Un atelier fabrique trois modèles de bougies en cire.

La bougie « colonne » est un cylindre de rayon $4$ cm et de hauteur $15$ cm. La bougie « pointe » est un cône de rayon $3$ cm et de hauteur $14$ cm. La bougie « mini » est une réduction de la bougie colonne de rapport $\dfrac{1}{2}$.

La cire a une masse volumique de $0{,}9$ g/cm³. Une bougie colonne allumée raccourcit régulièrement de $0{,}3$ cm par heure. La cuve de l'atelier contient $0{,}036$ m³ de cire fondue.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La cire de la cuve",
            "partie": _CONV,
            "enonce": r"Quel volume de cire fondue la cuve contient-elle, en litres ?",
            "choix": [r"$36$ L", r"$3{,}6$ L", r"$360$ L", r"$36\,000$ L"],
            "bonne": 0,
            "explication": r"""1. **Passer des m³ aux dm³** : entre deux unités de volume voisines, le facteur est $10^3 = 1\,000$ (figure).
2. **Calculer** : $0{,}036$ m³ $= 0{,}036 \times 1\,000$ dm³ $= 36$ dm³.
3. **Passer aux litres** : $1$ dm³ $= 1$ L, donc $36$ dm³ $= 36$ L.

::: resultat
La cuve contient $36$ L de cire fondue.
:::

::: attention Erreur fréquente
Multiplier par $100$ (on trouve $3{,}6$ L) ou par $10\,000$ : ces facteurs sont ceux des longueurs et des aires. Pour un volume, chaque unité vaut $1\,000$ fois la suivante.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le volume de la bougie colonne",
            "partie": _VOL,
            "enonce": r"Affirmation : « Le volume d'une bougie colonne est égal à $240\pi$ cm³, soit environ $754$ cm³. »",
            "reponse": True,
            "explication": r"""1. **Choisir la formule** : la bougie colonne est un cylindre, $V = \pi r^2 h$ (figure).
2. **Remplacer** : $V = \pi \times 4^2 \times 15 = \pi \times 16 \times 15 = 240\pi$ cm³.
3. **Arrondir** : $240\pi \approx 753{,}98$, soit environ $754$ cm³ ; l'affirmation est vraie.

::: resultat
Vrai : $V = 240\pi$ cm³ $\approx 754$ cm³.
:::

::: attention Erreur fréquente
Élever au carré le produit $\pi \times 4$, ou calculer $2 \times 4$ au lieu de $4^2$ : dans $\pi r^2 h$, seul le rayon est au carré ($4^2 = 16$).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le volume de la bougie pointe",
            "partie": _VOL,
            "enonce": r"Calculer le volume d'une bougie pointe, en cm³, arrondi à l'unité.",
            "nature": "nombre",
            "reponses": ["132"],
            "acceptees": ["132"],
            "refusees": ["396", "528", "44"],
            "unite": "cm³",
            "placeholder": "volume",
            "explication": r"""1. **Choisir la formule** : la bougie pointe est un cône, $V = \dfrac{\pi r^2 h}{3}$ (figure).
2. **Remplacer** : $V = \dfrac{\pi \times 3^2 \times 14}{3} = \dfrac{126\pi}{3} = 42\pi$ cm³.
3. **Arrondir** : $42\pi \approx 131{,}95$, soit $132$ cm³ à l'unité près.

::: resultat
Une bougie pointe a un volume d'environ $132$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $3$ ($126\pi \approx 396$ cm³, c'est le volume du cylindre de même base et de même hauteur) ou utiliser le diamètre $6$ cm comme rayon ($\approx 528$ cm³).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La masse d'une bougie colonne",
            "partie": _COMP,
            "enonce": r"Quelle est, environ, la masse de cire d'une bougie colonne ?",
            "choix": [r"$679$ g", r"$838$ g", r"$754$ g", r"$119$ g"],
            "bonne": 0,
            "explication": r"""1. **Écrire la formule** : $\rho = \dfrac{m}{V}$, donc $m = \rho \times V$ (figure).
2. **Vérifier les unités** : $\rho$ est en g/cm³ et $V = 240\pi$ cm³, le produit est en grammes.
3. **Calculer** : $m = 0{,}9 \times 240\pi = 216\pi \approx 678{,}6$ g.

::: resultat
Une bougie colonne contient environ $679$ g de cire.
:::

::: attention Erreur fréquente
Diviser le volume par la masse volumique ($754 \div 0{,}9 \approx 838$ g) : la cire est moins dense que l'eau, $1$ cm³ pèse $0{,}9$ g, donc la masse en grammes est **plus petite** que le volume en cm³.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La bougie mini",
            "partie": _AGR,
            "enonce": r"Ranger dans l'ordre les étapes du calcul du volume d'une bougie mini.",
            "etapes": [
                r"La bougie mini est une réduction de rapport $k = \dfrac{1}{2}$ de la bougie colonne.",
                r"Les volumes sont multipliés par $k^3 = \dfrac{1}{8}$.",
                r"$V_{\text{mini}} = 240\pi \times \dfrac{1}{8} = 30\pi$ cm³.",
                r"$V_{\text{mini}} \approx 94$ cm³.",
                r"Contrôle : rayon $2$ cm, hauteur $7{,}5$ cm et $\pi \times 2^2 \times 7{,}5 = 30\pi$.",
            ],
            "explication": r"""1. **Le rapport** : la bougie mini est une réduction de rapport $k = \dfrac{1}{2}$ de la bougie colonne (figure).
2. **L'effet sur le volume** : les volumes sont multipliés par $k^3 = \left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$, d'où $240\pi \times \dfrac{1}{8} = 30\pi \approx 94$ cm³.
3. **Contrôler** : les dimensions sont divisées par $2$ (rayon $2$ cm, hauteur $7{,}5$ cm) et $\pi \times 2^2 \times 7{,}5 = 30\pi$.

::: resultat
Rapport $\dfrac{1}{2}$ → volumes multipliés par $\dfrac{1}{8}$ → $30\pi$ cm³ → environ $94$ cm³ → contrôle avec les dimensions.
:::

::: attention Erreur fréquente
Diviser le volume par $2$ ($120\pi \approx 377$ cm³) : quand les longueurs sont divisées par $2$, le volume est divisé par $2^3 = 8$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La durée de combustion",
            "partie": _COMP,
            "enonce": r"Une bougie colonne neuve est allumée ; elle raccourcit de $0{,}3$ cm par heure. Cocher les affirmations vraies.",
            "choix": [
                r"Elle peut brûler pendant $50$ h en tout.",
                r"En $2$ h $30$ min, elle raccourcit de $0{,}69$ cm.",
                r"Elle met $3$ h $20$ min pour raccourcir de $1$ cm.",
                r"Après $30$ h, la bougie mesure encore $6$ cm.",
                r"Raccourcir de $0{,}3$ cm par heure, c'est raccourcir de $3$ mm par minute.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Durée totale et hauteur restante** : $t = \dfrac{15}{0{,}3} = 50$ h (vrai) ; en $30$ h, elle raccourcit de $30 \times 0{,}3 = 9$ cm et mesure encore $15 - 9 = 6$ cm (vrai) (figure).
2. **Durées en base $60$** : $2$ h $30$ min $= 2{,}5$ h, donc $2{,}5 \times 0{,}3 = 0{,}75$ cm, et non $0{,}69$ cm (faux) ; pour $1$ cm, $t = \dfrac{1}{0{,}3} = \dfrac{10}{3}$ h $= 3$ h $+ \dfrac{1}{3} \times 60$ min $= 3$ h $20$ min (vrai).
3. **Changer d'unité de temps** : $0{,}3$ cm par heure, c'est $3$ mm par **heure**, soit $3 \div 60 = 0{,}05$ mm par minute (faux).

::: resultat
Vraies : elle peut brûler pendant $50$ h en tout ; elle met $3$ h $20$ min pour raccourcir de $1$ cm ; après $30$ h, la bougie mesure encore $6$ cm.
:::

::: attention Erreur fréquente
Écrire $2$ h $30$ min $= 2{,}30$ h : les minutes se comptent par $60$, donc $30$ min $= 0{,}5$ h et $2$ h $30$ min $= 2{,}5$ h.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le débit de la machine",
            "partie": _COMP,
            "enonce": r"Une machine verse de la cire fondue avec un débit de $1{,}4$ L/min pendant $10$ min. Combien de bougies colonne peut-elle remplir entièrement ?",
            "nature": "nombre",
            "reponses": ["18"],
            "acceptees": ["18"],
            "refusees": ["19", "0,02", "1,86"],
            "unite": "bougies",
            "placeholder": "nombre",
            "explication": r"""1. **Volume versé** : $V = q \times t = 1{,}4 \times 10 = 14$ L (figure).
2. **Unités cohérentes** : $14$ L $= 14$ dm³ $= 14\,000$ cm³ ; une bougie colonne a un volume de $240\pi \approx 754$ cm³.
3. **Diviser et conclure** : $\dfrac{14\,000}{240\pi} \approx 18{,}57$ ; on remplit $18$ bougies entières, la $19^{\text{e}}$ n'est remplie qu'à $57\ \%$ environ.

::: resultat
La machine remplit entièrement $18$ bougies colonne.
:::

::: attention Erreur fréquente
Arrondir $18{,}57$ à $19$ : on demande des bougies **entièrement** remplies, on garde donc la partie entière. Diviser $14$ par $754$ sans convertir les litres en cm³ donne aussi un résultat absurde ($0{,}02$ bougie).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Vérifier les calculs de l'atelier",
            "partie": _CTRL,
            "enonce": r"L'atelier prépare une commande de $50$ bougies colonne. Cocher les calculs justes.",
            "choix": [
                r"Il faut environ $33{,}9$ kg de cire pour ces $50$ bougies.",
                r"La cuve de $36$ L ne remplit que $36 \div 754 \approx 0{,}05$ bougie colonne.",
                r"La camionnette de livraison parcourt $21$ km en $20$ min : sa vitesse moyenne est $63$ km/h.",
                r"Une bougie mini a une masse d'environ $85$ kg.",
                r"Avec des sacs de cire de $5$ kg, il faut acheter $7$ sacs pour ces $50$ bougies.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La cire à acheter** : $50 \times 216\pi = 10\,800\pi \approx 33\,929$ g $\approx 33{,}9$ kg (vrai) ; $33{,}9 \div 5 \approx 6{,}8$, il faut donc $7$ sacs : on arrondit à l'entier **supérieur** pour un achat (vrai) (figure).
2. **Unités cohérentes** : $36$ L $= 36\,000$ cm³ et $36\,000 \div 754 \approx 47{,}7$ : la cuve remplit $47$ bougies, pas $0{,}05$ (faux) ; $20$ min $= \dfrac{1}{3}$ h, donc $v = 21 \div \dfrac{1}{3} = 63$ km/h (vrai).
3. **Ordre de grandeur** : une bougie mini a un volume d'environ $94$ cm³, donc une masse de $0{,}9 \times 30\pi \approx 85$ **g** ; $85$ kg est absurde (faux).

::: resultat
Vraies : il faut environ $33{,}9$ kg de cire pour ces $50$ bougies ; la camionnette roule à $63$ km/h ; il faut acheter $7$ sacs de $5$ kg.
:::

::: attention Erreur fréquente
Calculer avec des unités incohérentes (des litres avec des cm³) ou oublier l'unité du résultat : chaque résultat doit avoir une unité et un ordre de grandeur plausible.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
