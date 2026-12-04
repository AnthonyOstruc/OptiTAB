# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonctions linéaires et affines » (3e, notion 241).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Recharge d'une voiture électrique, x kWh par mois : Éclair E(x) = 0,45x (linéaire) ; Volt V(x) = 0,3x + 6 (affine) ;
Zen affine avec Z(20) = 11 et Z(50) = 23, donc Z(x) = 0,4x + 3. E = V pour x = 40 (18 €) ; après une baisse de 20 %,
E'(x) = 0,36x et E' = V pour x = 100 (36 €) ; Z = V pour x = 30 (15 €).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Fonctions linéaires",
    "Fonctions affines",
    "Représentation graphique",
    "Déterminer une fonction affine",
    "Comparer deux tarifs",
]
_LIN, _AFF, _GRA, _DET, _TAR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la recharge de la voiture électrique",
    "intro": "Une épreuve en 8 questions : écrire des tarifs comme des fonctions linéaires ou affines, lire leurs droites, retrouver un tarif à partir de deux factures, appliquer un pourcentage et comparer des offres.",
    "duree": 25,
    "parties": [_LIN, _AFF, _GRA, _DET, _TAR],
    "contexte": r"""Pour recharger sa voiture électrique, Inès compare trois opérateurs de bornes. Pour $x$ kWh d'énergie dans le mois :
- **Éclair** : $0{,}45$ € par kWh ;
- **Volt** : un abonnement de $6$ € par mois, plus $0{,}30$ € par kWh ;
- **Zen** : un abonnement fixe plus un prix par kWh ; un mois à $20$ kWh lui a coûté $11$ €, un mois à $50$ kWh, $23$ €.

On note $E(x)$, $V(x)$ et $Z(x)$ les prix payés dans le mois, en €, chez Éclair, Volt et Zen.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le tarif Éclair",
            "partie": _LIN,
            "enonce": r"Quelle est l'expression de $E(x)$ ?",
            "choix": [
                r"$E(x) = 0{,}45x$",
                r"$E(x) = x + 0{,}45$",
                r"$E(x) = 45x$",
                r"$E(x) = \dfrac{x}{0{,}45}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Reconnaître la proportionnalité** : chaque kWh coûte $0{,}45$ € ; $10$ kWh coûtent $4{,}50$ €, $20$ kWh coûtent $9$ € : le prix est proportionnel à l'énergie (figure).
2. **Écrire la fonction** : on multiplie le nombre de kWh par $0{,}45$, donc $E(x) = 0{,}45x$ ; c'est une fonction linéaire de coefficient $0{,}45$.
3. **Contrôler** : $E(40) = 0{,}45 \times 40 = 18$ €, soit $40$ fois $0{,}45$ €.

::: resultat
$E(x) = 0{,}45x$ : le tarif Éclair est une fonction linéaire de coefficient $0{,}45$.
:::

::: attention Erreur fréquente
Écrire $45x$ : le prix serait en centimes, pas en euros. On garde l'unité de l'énoncé, $0{,}45$ € par kWh.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le tarif Volt",
            "partie": _AFF,
            "enonce": r"Affirmation : « La fonction $V : x \longmapsto 0{,}3x + 6$ est une fonction linéaire. »",
            "reponse": False,
            "explication": r"""1. **Identifier la forme** : $V(x) = 0{,}3x + 6$ est de la forme $ax + b$, avec $a = 0{,}3$ et $b = 6$ (figure).
2. **Regarder $b$** : $b = V(0) = 6 \neq 0$ ; sans aucune recharge, Inès paie déjà l'abonnement de $6$ €. La fonction est affine, mais pas linéaire.
3. **Contrôler la proportionnalité** : $V(10) = 9$ et $V(20) = 12$ ; doubler l'énergie ne double pas le prix ($12 \neq 2 \times 9$).

::: resultat
Faux : $V$ est une fonction affine non linéaire, car son ordonnée à l'origine vaut $6$.
:::

::: attention Erreur fréquente
Croire qu'un prix qui augmente régulièrement est forcément proportionnel : l'abonnement fixe empêche la proportionnalité.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Reconnaître la droite de Volt",
            "partie": _GRA,
            "enonce": r"Les tarifs Éclair et Volt sont représentés par les droites $(d_1)$ et $(d_2)$ de la figure. Quelle droite représente le tarif Volt ?",
            "figure": "x3_enonce",
            "choix": [
                r"$(d_2)$, car elle coupe l'axe des ordonnées au point $(0\ ;\ 6)$.",
                r"$(d_1)$, car elle passe par l'origine du repère.",
                r"$(d_1)$, car c'est la droite qui monte le plus vite.",
                r"$(d_2)$, car elle passe par le point $(10\ ;\ 4{,}5)$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ordonnée à l'origine** : $V(0) = 6$, donc la droite de Volt coupe l'axe des ordonnées au point $(0\ ;\ 6)$ : c'est $(d_2)$ (figure).
2. **La droite d'Éclair** : $E$ est linéaire, sa droite passe par l'origine : c'est $(d_1)$ ; elle monte plus vite, car son coefficient directeur $0{,}45$ est plus grand que $0{,}3$.
3. **Contrôler avec un point** : $V(10) = 3 + 6 = 9$, donc $(10\ ;\ 9)$ est sur $(d_2)$ ; le point $(10\ ;\ 4{,}5)$ est sur $(d_1)$, car $E(10) = 4{,}5$.

::: resultat
Le tarif Volt est représenté par $(d_2)$, qui coupe l'axe des ordonnées en $6$.
:::

::: attention Erreur fréquente
Associer la droite la plus raide au tarif le plus cher : la pente donne le prix d'un kWh, pas le prix total ; le point de départ sur l'axe des ordonnées donne l'abonnement.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Éclair ou Volt ?",
            "partie": _TAR,
            "enonce": r"Pour quelle quantité d'énergie, en kWh, les tarifs Éclair et Volt coûtent-ils le même prix ?",
            "nature": "nombre",
            "reponses": ["40"],
            "acceptees": ["40"],
            "refusees": ["18", "20", "8"],
            "unite": "kWh",
            "placeholder": "énergie",
            "explication": r"""1. **Écrire l'équation** : on cherche $x$ tel que $E(x) = V(x)$, soit $0{,}45x = 0{,}3x + 6$ (figure).
2. **Résoudre** : $0{,}45x - 0{,}3x = 6$, donc $0{,}15x = 6$ et $x = \dfrac{6}{0{,}15} = 40$.
3. **Contrôler** : $E(40) = 18$ et $V(40) = 12 + 6 = 18$ ; les deux droites se coupent au point $(40\ ;\ 18)$. En dessous de $40$ kWh, Éclair est moins cher ; au-delà, Volt l'est.

::: resultat
Pour $40$ kWh, les deux tarifs coûtent $18$ €.
:::

::: attention Erreur fréquente
Répondre $18$ : c'est le prix commun (l'ordonnée du point d'intersection). On demande l'énergie, l'abscisse du point.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Retrouver le tarif Zen",
            "partie": _DET,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de $Z(x)$.",
            "etapes": [
                r"$Z$ est affine : $Z(x) = ax + b$, avec $Z(20) = 11$ et $Z(50) = 23$.",
                r"$a = \dfrac{23 - 11}{50 - 20} = \dfrac{12}{30} = 0{,}4$.",
                r"$0{,}4 \times 20 + b = 11$, soit $8 + b = 11$.",
                r"$b = 3$, donc $Z(x) = 0{,}4x + 3$.",
                r"Contrôle : $Z(50) = 0{,}4 \times 50 + 3 = 23$.",
            ],
            "explication": r"""1. **Le coefficient directeur** : de $20$ à $50$ kWh ($+30$), le prix passe de $11$ à $23$ € ($+12$) ; $a = \dfrac{12}{30} = 0{,}4$ € par kWh (figure).
2. **L'ordonnée à l'origine** : avec le point $(20\ ;\ 11)$, $0{,}4 \times 20 + b = 11$, donc $b = 11 - 8 = 3$ € d'abonnement.
3. **Contrôler avec l'autre facture** : $Z(50) = 20 + 3 = 23$ €, la facture de l'énoncé.

::: resultat
Données → $a = 0{,}4$ → équation en $b$ → $Z(x) = 0{,}4x + 3$ → contrôle avec $Z(50) = 23$.
:::

::: attention Erreur fréquente
Diviser une facture par son nombre de kWh ($11 \div 20 = 0{,}55$) : ce calcul oublie l'abonnement ; on utilise les **accroissements** entre les deux factures.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une baisse de 20 %",
            "partie": _LIN,
            "enonce": r"Le mois suivant, Éclair baisse son prix par kWh de $20\,\%$. Cocher les affirmations vraies.",
            "choix": [
                r"Le nouveau prix est $0{,}36$ € par kWh.",
                r"Le nouveau tarif est encore une fonction linéaire de $x$.",
                r"Pour revenir à l'ancien prix, il suffirait d'augmenter le nouveau prix de $20\,\%$.",
                r"Désormais, $40$ kWh coûtent $14{,}40$ € chez Éclair.",
                r"Le nouveau prix s'obtient en retirant $0{,}20$ € au prix d'un kWh.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Coefficient multiplicateur** : baisser de $20\,\%$, c'est multiplier par $1 - \dfrac{20}{100} = 0{,}8$ ; $0{,}45 \times 0{,}8 = 0{,}36$ € par kWh (vrai), et le nouveau tarif $x \longmapsto 0{,}36x$ est linéaire (vrai) (figure).
2. **Utiliser le nouveau tarif** : $0{,}36 \times 40 = 14{,}40$ € (vrai) ; la baisse est de $0{,}45 \times 0{,}2 = 0{,}09$ € par kWh, et non de $0{,}20$ € (faux).
3. **Revenir en arrière** : $0{,}36 \times 1{,}2 = 0{,}432 \neq 0{,}45$ (faux) ; il faut diviser par $0{,}8$, c'est-à-dire multiplier par $1{,}25$ : une hausse de $25\,\%$.

::: resultat
Vraies : le nouveau prix est $0{,}36$ € par kWh ; le nouveau tarif est encore linéaire ; $40$ kWh coûtent $14{,}40$ €.
:::

::: attention Erreur fréquente
Croire qu'une hausse de $20\,\%$ annule une baisse de $20\,\%$ : les deux pourcentages ne portent pas sur le même prix de départ.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le nouveau point d'équilibre",
            "partie": _TAR,
            "enonce": r"Après cette baisse, Éclair coûte $0{,}36$ € par kWh. Pour quelle quantité d'énergie, en kWh, Éclair et Volt coûtent-ils alors le même prix ?",
            "nature": "nombre",
            "reponses": ["100"],
            "acceptees": ["100"],
            "refusees": ["40", "20", "36"],
            "unite": "kWh",
            "placeholder": "énergie",
            "explication": r"""1. **Écrire l'équation** : $0{,}36x = 0{,}3x + 6$ (figure).
2. **Résoudre** : $0{,}36x - 0{,}3x = 6$, donc $0{,}06x = 6$ et $x = \dfrac{6}{0{,}06} = 100$.
3. **Contrôler** : $0{,}36 \times 100 = 36$ € et $V(100) = 30 + 6 = 36$ € ; au-delà de $100$ kWh, Volt redevient moins cher.

::: resultat
Les deux tarifs coûtent le même prix, $36$ €, pour $100$ kWh.
:::

::: attention Erreur fréquente
Garder l'ancienne réponse, $40$ kWh : le prix d'Éclair a changé, il faut résoudre une nouvelle équation.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les droites de Zen et de Volt",
            "partie": _GRA,
            "enonce": r"On rappelle que $Z(x) = 0{,}4x + 3$ et $V(x) = 0{,}3x + 6$. Cocher les affirmations vraies.",
            "choix": [
                r"Les droites représentant $Z$ et $V$ se coupent au point $(30\ ;\ 15)$.",
                r"Pour $20$ kWh, Zen est moins cher que Volt.",
                r"Les droites représentant $Z$ et $V$ sont parallèles.",
                r"Le prix payé chez Zen est proportionnel à l'énergie.",
                r"Pour $60$ kWh, Volt est moins cher que Zen.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Point d'intersection** : $0{,}4x + 3 = 0{,}3x + 6$ donne $0{,}1x = 3$, soit $x = 30$, et $Z(30) = 12 + 3 = 15$ : les droites se coupent en $(30\ ;\ 15)$ (vrai) ; elles ne sont pas parallèles, car $0{,}4 \neq 0{,}3$ (faux) (figure).
2. **De part et d'autre** : $Z(20) = 11 < V(20) = 12$ (vrai) ; $Z(60) = 27 > V(60) = 24$, donc Volt est moins cher pour $60$ kWh (vrai).
3. **Proportionnalité** : $Z(0) = 3 \neq 0$, la droite de $Z$ ne passe pas par l'origine ; le prix Zen n'est pas proportionnel (faux).

::: resultat
Vraies : les droites se coupent en $(30\ ;\ 15)$ ; pour $20$ kWh, Zen est moins cher ; pour $60$ kWh, Volt est moins cher.
:::

::: attention Erreur fréquente
Conclure sur un seul exemple : avant le point d'intersection, c'est le petit abonnement qui gagne ; après, c'est le petit prix par kWh.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
