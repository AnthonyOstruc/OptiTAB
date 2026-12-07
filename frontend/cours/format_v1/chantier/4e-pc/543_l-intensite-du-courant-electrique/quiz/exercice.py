# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « L'intensité du courant électrique » (PC 4e, notion 543).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
La cabane de jardin de Lina : une batterie, puis dans la branche principale un interrupteur K, un fusible F (2 A) et
un ampèremètre A1 ; deux branches en dérivation entre les nœuds N et P : la lampe L (avec l'ampèremètre A2) et le
ventilateur M. A1 indique 0,9 A, A2 indique 340 mA = 0,34 A ; donc I_M = 0,9 - 0,34 = 0,56 A.
Un chargeur de 0,75 A en plus : I = 0,34 + 0,56 + 0,75 = 1,65 A ; une pompe de 1,1 A en plus : 2,75 A > 2 A, le fusible fond.
Sept parties du cours, dans l'ordre (P0, P1, P2, P3, P4, P5, P5, P6). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Schématiser un circuit",
    "Le sens du courant",
    "Série ou dérivation",
    "L’intensité et sa mesure",
    "L’intensité dans un circuit en série",
    "L’intensité dans un circuit avec dérivations",
    "Le court-circuit",
]
_SCHEMA, _SENS, _MONTAGE, _MESURE, _SERIE, _NOEUDS, _COURT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la cabane de jardin de Lina",
    "intro": "Une épreuve en 8 questions : générateur, sens du courant, montage, conversion, loi d’unicité, loi des nœuds et fusible.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lina installe l’éclairage de sa cabane de jardin. Une batterie alimente le circuit de la figure : un interrupteur $K$, un fusible $F$ et un ampèremètre $A_1$, puis une lampe $L$ (avec un second ampèremètre $A_2$) et un ventilateur, représenté par un moteur $M$.

Interrupteur fermé, l’ampèremètre $A_1$ indique $0{,}9$ A et l’ampèremètre $A_2$ indique $340$ mA. Le fusible fond si l’intensité du courant qui le traverse dépasse $2$ A.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le rôle de la batterie",
            "partie": _SCHEMA,
            "enonce": r"Quel est le rôle de la batterie dans le circuit de la cabane ?",
            "choix": [
                r"C’est le générateur : elle fait circuler le courant dans le circuit.",
                r"C’est un récepteur, comme la lampe et le ventilateur.",
                r"C’est un fil de connexion qui relie les dipôles.",
                r"C’est un appareil qui mesure l’intensité du courant.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les dipôles du circuit** : une batterie, un interrupteur, un fusible, deux ampèremètres, une lampe et un ventilateur (figure).
2. **Les rôles** : le générateur fournit l’énergie et fait circuler le courant ; les récepteurs, la lampe et le ventilateur, la reçoivent et la convertissent.
3. **La conclusion** : la batterie est le générateur du circuit ; sans elle, aucun courant ne circule.

::: resultat
C’est le générateur : elle fait circuler le courant.
:::

::: attention Erreur fréquente
Prendre la batterie pour un récepteur parce qu’on la recharge parfois : dans ce circuit, c’est elle qui fournit le courant aux autres dipôles.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le sens du courant",
            "partie": _SENS,
            "enonce": r"À l’extérieur de la batterie, le courant sort par sa borne $+$, traverse l’interrupteur $K$, le fusible $F$ et l’ampèremètre $A_1$, puis rejoint les récepteurs.",
            "reponse": True,
            "explication": r"""1. **La borne $+$** : sur le symbole de la batterie, le trait long et fin est la borne $+$ ; ici, il est en haut, du côté de l’interrupteur (figure).
2. **Le sens conventionnel** : à l’extérieur du générateur, le courant circule de la borne $+$ vers la borne $-$.
3. **Le trajet** : il traverse $K$, $F$ et $A_1$, puis les récepteurs, et revient à la batterie par sa borne $-$ : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Faire partir le courant de la borne $-$ : à l’extérieur du générateur, le sens conventionnel va toujours de la borne $+$ vers la borne $-$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le montage de la cabane",
            "partie": _MONTAGE,
            "enonce": r"Comment la lampe $L$ et le ventilateur $M$ sont-ils branchés ?",
            "choix": [
                r"En dérivation : le circuit a deux nœuds et forme deux boucles.",
                r"En série : ils forment une seule boucle avec la batterie.",
                r"En dérivation, bien que le circuit n’ait aucun nœud.",
                r"En série, car le circuit a deux nœuds.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les nœuds** : en suivant les fils depuis la borne $+$, on trouve deux points où trois fils se rejoignent, $N$ et $P$ (figure).
2. **Les boucles** : une boucle passe par la lampe, une autre par le ventilateur ; chacune se referme sur la batterie.
3. **La conclusion** : $L$ et $M$ sont branchés en dérivation ; si la lampe grillait, le ventilateur continuerait de tourner.

::: resultat
En dérivation : deux nœuds, deux boucles.
:::

::: attention Erreur fréquente
Conclure « en série » parce que tous les dipôles sont dessinés sur un même grand rectangle : ce sont les nœuds qui décident du montage.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’intensité dans la lampe",
            "partie": _MESURE,
            "enonce": r"L’ampèremètre $A_2$ indique $340$ mA. Convertir cette intensité en ampères.",
            "nature": "nombre",
            "reponses": ["0,34"],
            "placeholder": "intensité en A",
            "acceptees": ["0,34", "0.34"],
            "refusees": ["340000", "3,4", "34", "340"],
            "explication": r"""1. **La relation** : $1$ A $= 1~000$ mA ; pour passer des milliampères aux ampères, on divise par $1~000$ (figure).
2. **Le calcul** : $340 \div 1~000 = 0{,}34$.
3. **Le contrôle** : $340$ mA, c’est un peu plus d’un tiers d’ampère : $0{,}34$ A est cohérent.

::: resultat
$I_L = 0{,}34$ A
:::

::: attention Erreur fréquente
Multiplier par $1~000$ ($340~000$ A) : un ampère vaut mille milliampères, donc le nombre d’ampères est plus petit que le nombre de milliampères.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’ampèremètre déplacé",
            "partie": _SERIE,
            "enonce": r"Lina branche l’ampèremètre $A_1$ juste après la borne $+$ de la batterie, puis juste avant sa borne $-$, toujours dans la branche principale. Que lit-elle ?",
            "choix": [
                r"$0{,}9$ A aux deux endroits.",
                r"$0{,}9$ A, puis presque $0$ A : le courant s’est usé dans les récepteurs.",
                r"$0{,}9$ A, puis $0{,}34$ A.",
                r"$0{,}45$ A à chaque endroit, car le courant se partage.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les deux emplacements** : avant l’interrupteur et après le nœud $P$, toujours dans la branche principale, qui est une portion de circuit en série (figure).
2. **La loi d’unicité** : dans une portion en série, l’intensité est la même en tout point.
3. **La conclusion** : l’ampèremètre indique $0{,}9$ A aux deux endroits ; le courant ne s’use pas en traversant les récepteurs.

::: resultat
$0{,}9$ A aux deux endroits.
:::

::: attention Erreur fréquente
Croire que le courant « s’use » dans la lampe et le ventilateur : les récepteurs convertissent de l’énergie, mais l’intensité qui revient à la batterie est la même que celle qui en sort.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’intensité dans le ventilateur",
            "partie": _NOEUDS,
            "enonce": r"Quelle est l’intensité $I_M$ du courant qui traverse le ventilateur, en ampères ?",
            "nature": "nombre",
            "reponses": ["0,56"],
            "placeholder": "intensité en A",
            "acceptees": ["0,56", "0.56"],
            "refusees": ["339,1", "1,24", "0,34", "0,9", "560"],
            "explication": r"""1. **La loi des nœuds** : au nœud $N$, le courant de la branche principale se partage : $I = I_L + I_M$ (figure).
2. **La même unité** : $I = 0{,}9$ A et $I_L = 340$ mA $= 0{,}34$ A.
3. **Le calcul** : $I_M = I - I_L = 0{,}9 - 0{,}34 = 0{,}56$ A ; contrôle : $0{,}34 + 0{,}56 = 0{,}9$ A.

::: resultat
$I_M = 0{,}56$ A
:::

::: attention Erreur fréquente
Soustraire sans convertir ($340 - 0{,}9 = 339{,}1$) : on ne mélange jamais des ampères et des milliampères dans un calcul.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le chargeur en plus",
            "partie": _NOEUDS,
            "enonce": r"Lina branche en plus, dans une troisième branche en dérivation, un chargeur de téléphone traversé par $0{,}75$ A. Cocher toutes les affirmations justes.",
            "choix": [
                r"L’ampèremètre $A_1$ indique maintenant $1{,}65$ A.",
                r"La lampe est toujours traversée par $340$ mA.",
                r"Le ventilateur ralentit, car le courant se partage entre plus de branches.",
                r"La loi des nœuds s’écrit maintenant $I = 0{,}34 + 0{,}56 + 0{,}75$.",
                r"$A_1$ indique toujours $0{,}9$ A, car la batterie n’a pas changé.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Une branche de plus** : le chargeur forme une troisième boucle avec la batterie ; il est en dérivation, comme la lampe et le ventilateur (figure).
2. **Les branches dérivées** : chacune garde son intensité ; la lampe reste à $340$ mA et le ventilateur à $0{,}56$ A, il ne ralentit pas.
3. **La branche principale** : $I = 0{,}34 + 0{,}56 + 0{,}75 = 1{,}65$ A ; c’est elle qui augmente, et $A_1$ indique $1{,}65$ A.

::: resultat
Vraies : $A_1$ indique $1{,}65$ A ; la lampe reste à $340$ mA ; $I = 0{,}34 + 0{,}56 + 0{,}75$.
:::

::: attention Erreur fréquente
Croire que l’intensité totale reste la même et se partage autrement : chaque appareil ajouté en dérivation ajoute son intensité à celle de la branche principale.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La pompe d’arrosage",
            "partie": _COURT,
            "enonce": r"Avec le chargeur toujours branché, Lina veut ajouter, en dérivation, une pompe d’arrosage traversée par $1{,}1$ A. Que se passe-t-il ?",
            "choix": [
                r"Le fusible fond et tout s’éteint : la branche principale serait traversée par $2{,}75$ A, plus que $2$ A.",
                r"Rien : chaque branche est traversée par moins de $2$ A.",
                r"Seule la pompe s’arrête ; les autres appareils continuent de fonctionner.",
                r"Le fusible fond, mais la lampe reste allumée, car elle est en dérivation.",
            ],
            "bonne": 0,
            "explication": r"""1. **La nouvelle intensité** : dans la branche principale, $I = 1{,}65 + 1{,}1 = 2{,}75$ A (figure).
2. **Le fusible** : placé dans la branche principale, il est traversé par toute cette intensité ; il fond dès qu’elle dépasse $2$ A, et $2{,}75 > 2$.
3. **La conséquence** : la branche principale est ouverte, plus aucune boucle n’est fermée : tout s’éteint ; le fusible a protégé la batterie et les fils d’un échauffement dangereux.

::: resultat
Le fusible fond : $2{,}75$ A $> 2$ A, tout s’éteint.
:::

::: attention Erreur fréquente
Comparer le calibre du fusible à l’intensité d’une seule branche : dans la branche principale, il est traversé par la somme des intensités de toutes les branches.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
