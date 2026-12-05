# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les formes et les conversions d'énergie » (PC 3e, notion 526).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le vélo à assistance électrique de Malik : 92 kg avec le vélo, une côte de 120 m de dénivelé, un moteur qui reçoit
96 000 J et en cède 72 000 J utiles ; la batterie est rechargée par l'électricité d'une centrale hydraulique
(hauteur de chute 250 m, rendement 88 %). g = 9,8 N/kg. Les six parties du cours dans l'ordre.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les formes d’énergie",
    "Les sources d’énergie",
    "Les conversions d’énergie",
    "Conservation de l’énergie et rendement",
    "Énergie de position et énergie cinétique",
    "Une chaîne énergétique : la centrale hydraulique",
]
_FORMES, _SOURCES, _CONV, _REND, _POS, _CENTRALE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le vélo à assistance électrique",
    "intro": "Une épreuve en 8 questions : énergie des aliments, source renouvelable, diagramme d’un moteur, rendement, énergie de position, descente et freinage, centrale hydraulique et chaîne énergétique.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Malik monte une côte avec son vélo à assistance électrique : en haut, il s’est élevé de $120$ m (figure). Malik et son vélo ont ensemble une masse de $92$ kg. Le moteur du vélo est alimenté par une batterie, rechargée sur une prise du réseau ; l’électricité de la recharge vient d’une centrale hydraulique. Données : $g = 9{,}8$ N/kg ; $E_{pp} = m \times g \times h$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’énergie des aliments",
            "partie": _FORMES,
            "enonce": r"Pour pédaler, Malik utilise l’énergie apportée par ses repas. Sous quelle forme cette énergie est-elle stockée dans les aliments ?",
            "choix": [
                r"Sous forme d’énergie chimique.",
                r"Sous forme d’énergie thermique.",
                r"Sous forme d’énergie cinétique.",
                r"Sous forme d’énergie électrique.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les aliments** : comme les carburants ou le bois, ils contiennent des substances qui libèrent de l’énergie en réagissant dans le corps (figure).
2. **La forme stockée** : c’est donc de l’énergie chimique.
3. **Dans les muscles** : elle est convertie en énergie cinétique (les jambes pédalent) et en énergie thermique (Malik a chaud).

::: resultat
Les aliments stockent de l’énergie chimique.
:::

::: attention Erreur fréquente
Répondre « thermique » parce qu’on a chaud en faisant du sport : cette chaleur est produite par les muscles ; dans les aliments, l’énergie est stockée sous forme chimique.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L’eau du barrage",
            "partie": _SOURCES,
            "enonce": r"Affirmation : « L’eau du barrage qui produit l’électricité de la recharge est une source d’énergie non renouvelable. »",
            "reponse": False,
            "explication": r"""1. **La définition** : une source est renouvelable si elle se reconstitue rapidement à l’échelle humaine (figure).
2. **L’eau du barrage** : la pluie et la fonte des neiges remplissent à nouveau le lac de retenue chaque année ; l’eau se renouvelle.
3. **Conclure** : l’eau des barrages est une source renouvelable ; l’affirmation est fausse.

::: resultat
Faux : l’eau du barrage est une source d’énergie renouvelable.
:::

::: attention Erreur fréquente
Croire qu’une source est non renouvelable dès qu’elle se vide quand on l’utilise : le lac baisse, mais il se remplit à nouveau en quelques mois ; le charbon ou le gaz, eux, ont mis des millions d’années à se former.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le diagramme du moteur",
            "partie": _CONV,
            "enonce": r"Dans la côte, le moteur du vélo aide Malik. Quel est le diagramme de conversion de ce moteur ?",
            "choix": [
                r"Électrique → cinétique (utile) + thermique (perdue).",
                r"Chimique → électrique (utile) + thermique (perdue).",
                r"Cinétique → électrique (utile) + thermique (perdue).",
                r"Électrique → thermique (utile) + cinétique (perdue).",
            ],
            "bonne": 0,
            "explication": r"""1. **L’énergie reçue** : le moteur est alimenté par la batterie, par le courant : il reçoit de l’énergie électrique (figure).
2. **L’énergie utile** : on l’utilise pour faire avancer le vélo : c’est de l’énergie cinétique.
3. **L’énergie perdue** : le moteur chauffe un peu : il cède aussi de l’énergie thermique à l’air.

::: resultat
Électrique → cinétique (utile) + thermique (perdue).
:::

::: attention Erreur fréquente
Confondre le moteur avec la batterie (chimique → électrique) ou avec un alternateur (cinétique → électrique) : un moteur reçoit de l’énergie électrique et cède du mouvement.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le rendement du moteur",
            "partie": _REND,
            "enonce": r"Pendant la montée, Malik pédale et le moteur l’aide : le moteur reçoit $96\,000$ J d’énergie électrique et cède $72\,000$ J d’énergie cinétique utile. Calculer le rendement du moteur, en %.",
            "nature": "nombre",
            "reponses": ["75"],
            "acceptees": ["75"],
            "refusees": ["133", "25", "24000", "0,75"],
            "placeholder": "rendement en %",
            "explication": r"""1. **La relation** : $\eta = \dfrac{E_{\text{utile}}}{E_{\text{reçue}}}$ (figure).
2. **Calculer** : $\eta = \dfrac{72\,000}{96\,000} = 0{,}75$.
3. **En pourcentage** : $0{,}75 = 75\ \%$ ; l’énergie perdue, thermique, vaut $96\,000 - 72\,000 = 24\,000$ J.

::: resultat
Le rendement du moteur vaut $75\ \%$.
:::

::: attention Erreur fréquente
Inverser le quotient ($96\,000 \div 72\,000 \approx 1{,}33$, soit $133\ \%$) : un rendement ne dépasse jamais $100\ \%$, l’énergie utile est toujours au numérateur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’énergie de position en haut",
            "partie": _POS,
            "enonce": r"Calculer l’énergie de position gagnée par Malik et son vélo entre le bas et le haut de la côte, en J.",
            "nature": "nombre",
            "reponses": ["108192"],
            "acceptees": ["108192"],
            "refusees": ["11040", "901,6", "1081920"],
            "placeholder": "énergie en J",
            "explication": r"""1. **La relation** : $E_{pp} = m \times g \times h$, avec $m$ en kg et $h$ en m (figure).
2. **Les valeurs** : $m = 92$ kg ; $g = 9{,}8$ N/kg ; $h = 120$ m.
3. **Calculer** : $E_{pp} = 92 \times 9{,}8 \times 120 = 108\,192$ J.

::: resultat
Malik et son vélo ont gagné $108\,192$ J d’énergie de position.
:::

::: attention Erreur fréquente
Oublier $g$ ($92 \times 120 = 11\,040$) : l’énergie de position fait intervenir la masse, $g$ et la hauteur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La descente et le freinage",
            "partie": _POS,
            "enonce": r"En haut, Malik redescend de l’autre côté une pente de même hauteur, sans pédaler, puis freine pour s’arrêter en bas. Cocher les affirmations justes.",
            "choix": [
                r"Au freinage, l’énergie cinétique disparaît.",
                r"Pendant la descente, l’énergie de position est convertie en énergie cinétique.",
                r"Juste avant de freiner, l’énergie cinétique vaut plus de $108\,192$ J.",
                r"Avec les frottements de l’air, l’énergie cinétique gagnée est plus petite que l’énergie de position perdue.",
                r"Au freinage, l’énergie cinétique est convertie en énergie thermique dans les freins.",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **La descente** : la hauteur diminue et la vitesse augmente : l’énergie de position est convertie en énergie cinétique (figure).
2. **Les frottements** : l’air freine un peu le vélo et une partie de l’énergie devient thermique ; l’énergie cinétique gagnée est donc plus petite que les $108\,192$ J d’énergie de position perdue, elle ne peut pas les dépasser.
3. **Le freinage** : les freins chauffent : l’énergie cinétique est convertie en énergie thermique ; elle ne disparaît pas, l’énergie se conserve.

::: resultat
Vraies : dans la descente, l’énergie de position est convertie en énergie cinétique ; avec les frottements, l’énergie cinétique gagnée est plus petite que l’énergie de position perdue ; au freinage, l’énergie cinétique est convertie en énergie thermique dans les freins.
:::

::: attention Erreur fréquente
Dire que l’énergie « disparaît » au freinage : elle change de forme ; les freins et les roues chauffent.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’eau d’une recharge",
            "partie": _CENTRALE,
            "enonce": r"Une recharge complète de la batterie demande $2{,}156 \times 10^{6}$ J d’énergie électrique. La centrale hydraulique qui la produit a une hauteur de chute de $250$ m et un rendement de $88\ \%$. Quelle masse d’eau doit descendre dans la centrale pour cette recharge, en kg ?",
            "nature": "nombre",
            "reponses": ["1000"],
            "acceptees": ["1000"],
            "refusees": ["880", "774,4", "2156"],
            "placeholder": "masse en kg",
            "explication": r"""1. **L’énergie de position nécessaire** : $E_{\text{élec}} = \eta \times E_{pp}$, donc $E_{pp} = \dfrac{E_{\text{élec}}}{\eta} = \dfrac{2{,}156 \times 10^{6}}{0{,}88} = 2{,}45 \times 10^{6}$ J (figure).
2. **La masse** : $E_{pp} = m \times g \times h$, donc $m = \dfrac{E_{pp}}{g \times h} = \dfrac{2{,}45 \times 10^{6}}{9{,}8 \times 250}$.
3. **Calculer** : $9{,}8 \times 250 = 2\,450$, donc $m = \dfrac{2\,450\,000}{2\,450} = 1\,000$ kg, soit environ $1$ m$^3$ d’eau.

::: resultat
Il faut que $1\,000$ kg d’eau (environ $1$ m$^3$) descendent dans la centrale.
:::

::: attention Erreur fréquente
Oublier le rendement ($\dfrac{2{,}156 \times 10^{6}}{9{,}8 \times 250} = 880$ kg) : la centrale perd une partie de l’énergie, il faut donc plus d’eau que ce calcul ne l’indique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Du lac au vélo",
            "partie": _CENTRALE,
            "enonce": r"De l’eau du lac de barrage jusqu’au vélo qui avance dans la côte, quelle est la suite des formes d’énergie ?",
            "choix": [
                r"De position → cinétique → électrique → chimique → électrique → cinétique.",
                r"De position → cinétique → chimique → électrique → cinétique.",
                r"Chimique → électrique → cinétique → de position.",
                r"De position → cinétique → électrique → cinétique → chimique.",
            ],
            "bonne": 0,
            "explication": r"""1. **À la centrale** : l’eau du lac (énergie de position) descend dans la conduite forcée (énergie cinétique) ; la turbine et l’alternateur produisent de l’énergie électrique (figure).
2. **À la recharge** : l’énergie électrique du réseau est stockée dans la batterie sous forme chimique.
3. **Dans la côte** : la batterie cède de l’énergie électrique au moteur, qui la convertit en énergie cinétique : le vélo avance.

::: resultat
De position → cinétique → électrique → chimique → électrique → cinétique.
:::

::: attention Erreur fréquente
Oublier le passage par la batterie : l’énergie du réseau n’y est pas stockée telle quelle, elle est convertie en énergie chimique, puis à nouveau en énergie électrique.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
