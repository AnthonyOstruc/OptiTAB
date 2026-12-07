# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Circuits en série et en dérivation » (physique-chimie 5e, notion 560).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La maquette de la fête foraine (figure x_contexte) : une pile, l'interrupteur K1 dans la branche principale, deux lampes
identiques L1 et L2 et le moteur du manège (avec K2) en dérivation ; états calculés par figures.etats (verif_quiz.py).
"""
PARTIES = [
    "Deux façons de brancher des récepteurs",
    "Nœuds et branches",
    "Quand une lampe grille",
    "L’éclat des lampes",
    "Où placer l’interrupteur ?",
    "L’installation électrique de la maison",
    "Les erreurs à éviter",
]
_DEUX, _NOE, _GRI, _ECL, _INT, _MAI, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la maquette de la fête foraine",
    "intro": "Une épreuve en 8 questions : reconnaître un montage, repérer la branche principale, prévoir l’effet d’une panne, comparer l’éclat des lampes, choisir l’interrupteur, comprendre l’installation d’une fête foraine et corriger des erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Elsa et Malik construisent la maquette d’une fête foraine (schéma). Deux lampes identiques $L_1$ et $L_2$ éclairent le stand de chamboule-tout et un moteur fait tourner le manège. Une seule pile alimente le tout ; $K_1$ et $K_2$ sont deux interrupteurs, fermés au départ.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le montage de la maquette",
            "partie": _DEUX,
            "enonce": r"Comment les lampes $L_1$, $L_2$ et le moteur du manège sont-ils branchés ?",
            "choix": [r"En dérivation : chacun a sa propre boucle qui passe par la pile", r"En série : ils sont tous dans une seule boucle",
                      r"En série, car le courant traverse $L_1$ avant $L_2$", r"En dérivation, car les deux lampes sont identiques"],
            "bonne": 0,
            "explication": r"""1. **Suivre les fils** : on part de la borne $+$ de la pile et l’on suit les fils jusqu’à la borne $-$ (figure).
2. **Compter les chemins** : on peut passer par $L_1$, par $L_2$ ou par le moteur : trois chemins, donc trois boucles.
3. **Conclure** : il y a plusieurs boucles ; on obtient un montage en dérivation.

::: resultat
Les lampes $L_1$, $L_2$ et le moteur sont en dérivation : chacun a sa propre boucle avec la pile.
:::

::: attention Erreur fréquente
Conclure « en série » parce que les dipôles sont dessinés les uns après les autres : on compte les boucles, on ne regarde pas leur place sur le dessin.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La branche principale",
            "partie": _NOE,
            "enonce": r"Malik affirme : « L’interrupteur $K_1$ est dans la branche principale du circuit. »",
            "reponse": True,
            "explication": r"""1. **Les nœuds** : là où la branche de $L_1$ part du fil du haut, trois fils se rejoignent : c’est un nœud ; de même en bas (figure).
2. **La branche principale** : c’est la portion entre ces deux nœuds qui contient la pile ; elle passe par $K_1$.
3. **Conclure** : $K_1$ est sur cette portion ; on obtient : Malik a raison.

::: resultat
Vrai : $K_1$ est dans la branche principale, celle qui contient la pile.
:::

::: attention Erreur fréquente
Prendre pour branche principale la plus longue ou celle du milieu : c’est celle qui contient le générateur, ici la pile.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une lampe du stand grille",
            "partie": _GRI,
            "enonce": r"Les deux interrupteurs sont fermés. La lampe $L_2$ grille. Que se passe-t-il ?",
            "choix": [r"$L_1$ reste allumée et le manège continue de tourner", r"$L_1$ s’éteint et le manège s’arrête",
                      r"$L_1$ reste allumée, mais le manège s’arrête", r"$L_1$ s’éteint, mais le manège continue de tourner"],
            "bonne": 0,
            "explication": r"""1. **La boucle de $L_2$** : son filament est cassé : la boucle de $L_2$ est ouverte (figure).
2. **Les autres boucles** : celle de $L_1$ et celle du moteur passent par la pile sans passer par $L_2$ : elles restent fermées.
3. **Conclure** : on obtient : $L_1$ reste allumée et le manège continue de tourner.

::: resultat
$L_1$ reste allumée et le manège continue de tourner ; seule $L_2$ est éteinte.
:::

::: attention Erreur fréquente
Penser qu’en dérivation une lampe grillée éteint tout le circuit : seule sa boucle est ouverte.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Quatre montages pour un stand",
            "partie": _ECL,
            "enonce": r"Pour éclairer un autre stand, Elsa essaie quatre montages, avec la même pile et des lampes identiques. Ranger ces montages, de celui où chaque lampe brille le moins à celui où elle brille le plus.",
            "etapes": [r"Quatre lampes en série.", r"Trois lampes en série.", r"Deux lampes en série.", r"Une lampe seule."],
            "explication": r"""1. **La règle** : avec la même pile, plus il y a de lampes identiques en série dans la boucle, plus chacune brille faiblement (figure).
2. **Classer** : quatre lampes en série brillent moins que trois, trois moins que deux, et deux moins qu’une lampe seule, qui brille normalement.
3. **Conclure** : on obtient l’ordre : quatre, trois, deux lampes en série, puis la lampe seule.

::: resultat
Ordre : quatre lampes en série, trois lampes en série, deux lampes en série, puis une lampe seule.
:::

::: attention Erreur fréquente
Croire que l’éclat ne dépend pas du nombre de lampes en série : chaque lampe ajoutée dans la boucle fait briller toutes les lampes plus faiblement.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’interrupteur de la branche principale",
            "partie": _INT,
            "enonce": r"Elsa ouvre $K_1$ ; $K_2$ reste fermé. Que se passe-t-il ?",
            "choix": [r"Les deux lampes s’éteignent et le manège s’arrête", r"Seul le manège s’arrête", r"Seules les deux lampes s’éteignent",
                      r"Rien ne change, car $K_2$ est resté fermé"],
            "bonne": 0,
            "explication": r"""1. **La place de $K_1$** : il est dans la branche principale, celle de la pile (figure).
2. **Les boucles** : les trois boucles, celles de $L_1$, de $L_2$ et du moteur, passent toutes par la branche principale : elles sont toutes ouvertes.
3. **Conclure** : on obtient : les deux lampes s’éteignent et le manège s’arrête.

::: resultat
Les deux lampes s’éteignent et le manège s’arrête : $K_1$ commande tout le circuit.
:::

::: attention Erreur fréquente
Penser que $K_2$, resté fermé, suffit à faire tourner le manège : la boucle du moteur passe aussi par $K_1$, qui est ouvert.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La vraie fête foraine",
            "partie": _MAI,
            "enonce": r"À la vraie fête foraine, les manèges et les stands sont branchés en dérivation sur l’armoire électrique, comme les appareils d’une maison. Cocher toutes les affirmations justes.",
            "choix": [
                r"On peut arrêter un manège sans arrêter les autres.",
                r"Si une ampoule d’un stand grille, toute la fête foraine s’éteint.",
                r"Chaque manège fonctionne normalement, même quand tous les autres tournent.",
                r"Branchés en série, les manèges pourraient être arrêtés un par un sans gêner les autres.",
                r"Un interrupteur général placé dans la branche principale coupe tout d’un coup.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Indépendance** : chaque manège a sa propre boucle et son propre interrupteur : on l’arrête sans toucher aux autres (figure).
2. **Pannes et fonctionnement** : une ampoule grillée n’ouvre que sa boucle, et chaque appareil fonctionne normalement quel que soit le nombre d’appareils en marche ; en série, au contraire, arrêter un manège arrêterait tous les autres.
3. **L’interrupteur général** : placé dans la branche principale, il ouvre toutes les boucles à la fois ; on obtient trois affirmations justes.

::: resultat
Vraies : on peut arrêter un manège sans arrêter les autres ; chaque manège fonctionne normalement même quand tous les autres tournent ; un interrupteur général dans la branche principale coupe tout d’un coup.
:::

::: attention Erreur fréquente
Croire qu’un montage en série permettrait de commander chaque manège séparément : en série, ouvrir la boucle unique à un endroit arrête tout.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le raisonnement d’Elsa",
            "partie": _ERR,
            "enonce": r"Elsa dit : « Sur le schéma, $L_1$ et $L_2$ sont dessinées l’une à côté de l’autre : elles sont donc en dérivation. » Que penser de ce raisonnement ?",
            "choix": [r"La conclusion est juste, mais la raison est fausse : c’est le nombre de boucles qui compte, pas la place sur le dessin.",
                      r"Le raisonnement est juste : deux lampes dessinées côte à côte sont toujours en dérivation.",
                      r"La conclusion est fausse : $L_1$ et $L_2$ sont en série.",
                      r"On ne peut rien conclure sans allumer le circuit."],
            "bonne": 0,
            "explication": r"""1. **La conclusion** : $L_1$ et $L_2$ ont chacune leur boucle avec la pile : elles sont bien en dérivation (figure).
2. **La raison** : deux lampes dessinées côte à côte peuvent aussi être dans une seule boucle, donc en série ; leur place sur le dessin ne prouve rien.
3. **La bonne méthode** : suivre les fils de la borne $+$ à la borne $-$ et compter les boucles ; on obtient : conclusion juste, raison fausse.

::: resultat
La conclusion d’Elsa est juste, mais sa raison est fausse : il faut compter les boucles, pas regarder la place des lampes sur le dessin.
:::

::: attention Erreur fréquente
Juger le montage d’après la forme du dessin : seul le nombre de boucles permet de conclure.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "L’éclat des deux lampes du stand",
            "partie": _ERR,
            "enonce": r"Malik affirme : « Les interrupteurs étant fermés, $L_1$ brille plus que $L_2$, car le courant de la pile arrive d’abord dans $L_1$ et s’use un peu avant d’atteindre $L_2$. »",
            "reponse": False,
            "explication": r"""1. **Le montage** : $L_1$ et $L_2$ sont en dérivation : chacune a sa propre boucle avec la pile (figure).
2. **L’éclat** : deux lampes identiques en dérivation brillent chacune normalement, comme une lampe seule ; de plus, le courant ne « s’use » pas en traversant un récepteur.
3. **Conclure** : $L_1$ et $L_2$ ont le même éclat ; on obtient une affirmation fausse : Malik se trompe.

::: resultat
Faux : $L_1$ et $L_2$ brillent normalement toutes les deux, avec le même éclat.
:::

::: attention Erreur fréquente
Croire que la lampe la plus proche de la pile brille davantage : le courant ne s’use pas, et chaque lampe en dérivation a sa propre boucle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
