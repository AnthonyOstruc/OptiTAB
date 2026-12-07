# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les formes et les conversions d'énergie » (physique-chimie 5e, notion 558).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (bowling, skateboard, quatre sources, perceuse, grille-pain, bateau solaire, bouteilles
au soleil, plaque signalétique, étiquettes de puissance, diagramme de Paul, refuge de montagne). Diagrammes construits
depuis le relevé DIAGS ; puissances, rangs et rapports calculés.
Vérifications : verif_quiz.py (formes d'énergie relues dans chaque diagramme, conversions kW → W, rangs et rapports
recalculés, températures des thermomètres, données absentes des sources, égalités recalculées).
Parties = sections I à VII du cours (cours_560.txt) ; quiz _P[0:3] et _P[3:7].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_558", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 558,
    "titre": "Les formes et les conversions d’énergie",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : formes, sources, convertisseurs
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La boule de bowling",
        "partie": _P[0],
        "enonce": r"Noa lance sa boule de bowling, qui roule vers les quilles (figure). Quelle forme d’énergie possède la boule qui roule ?",
        "figure": "a1_enonce",
        "choix": [r"De l’énergie de mouvement", r"De l’énergie électrique", r"De l’énergie lumineuse", r"Aucune énergie : une boule n’est pas un appareil"],
        "bonne": 0,
        "explication": r"""1. **Observer l’effet** : la boule bouge ; en arrivant sur les quilles, elle les fait tomber (figure).
2. **Associer l’effet à la forme** : un objet qui bouge possède de l’énergie de mouvement.
3. **Conclure** : on obtient : la boule qui roule possède de l’énergie de mouvement.

::: resultat
La boule de bowling qui roule possède de l’énergie de mouvement.
:::

::: attention Erreur fréquente
Croire que seuls les appareils branchés ont de l’énergie : tout objet qui bouge possède de l’énergie de mouvement.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le skateboard de Timéo",
        "partie": _P[0],
        "enonce": r"La planche de Timéo dévale une pente ; les flèches indiquent sa vitesse en haut et en bas de la pente (figure). Timéo affirme : « En bas de la pente, ma planche a plus d’énergie de mouvement qu’en haut. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Lire le schéma** : la flèche de vitesse est plus longue en bas de la pente : la planche y va plus vite (figure).
2. **La règle** : plus un objet va vite, plus son énergie de mouvement est grande.
3. **Conclure** : en bas, la planche a plus d’énergie de mouvement ; on obtient : Timéo a raison.

::: resultat
Vrai : en bas de la pente, la planche va plus vite ; son énergie de mouvement est plus grande.
:::

::: attention Erreur fréquente
Penser que l’énergie de mouvement est la même tant que c’est le même objet : elle augmente avec la vitesse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre sources d’énergie",
        "partie": _P[1],
        "enonce": r"Voici quatre sources d’énergie (figure). Associer chaque source à la phrase qui la décrit.",
        "figure": "a3_enonce",
        "gauche": [r"Le bois d’une forêt bien gérée", r"L’uranium", r"Les marées", r"Le gaz naturel"],
        "droite": [r"Renouvelable : les arbres repoussent si l’on replante.", r"Non renouvelable : son stock dans les mines est limité.",
                   r"Renouvelable : la mer monte et descend chaque jour.", r"Non renouvelable : il s’est formé en des millions d’années."],
        "explication": r"""1. **Le critère** : une source est renouvelable si elle se reconstitue rapidement, à l’échelle d’une vie humaine ; sinon, son stock est limité (figure).
2. **Les sources renouvelables** : le bois repousse si l’on replante ; les marées reviennent chaque jour.
3. **Les sources non renouvelables** : l’uranium est extrait de mines au stock limité ; le gaz naturel s’est formé en des millions d’années ; on obtient les quatre associations.

::: resultat
Bois : renouvelable si l’on replante ; uranium : stock limité dans les mines ; marées : la mer monte et descend chaque jour ; gaz naturel : formé en des millions d’années.
:::

::: attention Erreur fréquente
Classer le bois parmi les sources non renouvelables : une forêt bien gérée repousse en quelques dizaines d’années.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le diagramme de la perceuse",
        "partie": _P[2],
        "enonce": r"Voici le diagramme énergétique de la perceuse électrique de Léo, avec les énergies numérotées (figure). Que représente l’énergie 2, marquée « utile » ?",
        "figure": "a4_enonce",
        "choix": [r"De l’énergie de mouvement : le foret tourne", r"De l’énergie électrique : la perceuse est branchée",
                  r"De l’énergie thermique : la perceuse chauffe", r"De l’énergie lumineuse : la perceuse éclaire"],
        "bonne": 0,
        "explication": r"""1. **L’énergie reçue** : l’énergie 1 entre dans le cadre : la perceuse branchée reçoit de l’énergie électrique (figure).
2. **L’énergie utile** : on utilise une perceuse pour faire tourner le foret : l’énergie 2 est de l’énergie de mouvement.
3. **L’énergie perdue** : la perceuse chauffe un peu : l’énergie 3 est thermique ; on obtient : l’énergie 2 est de l’énergie de mouvement.

::: resultat
L’énergie 2 est de l’énergie de mouvement : le foret tourne ; c’est l’énergie utile de la perceuse.
:::

::: attention Erreur fréquente
Prendre l’énergie électrique pour l’énergie utile : elle est reçue par la perceuse, elle entre dans le cadre.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le grille-pain de Nina",
        "partie": _P[2],
        "enonce": r"Nina fait griller du pain dans son grille-pain branché sur une prise (figure). Elle voit les fils chauffants rougeoyer. Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Le grille-pain reçoit de l’énergie électrique.",
            r"Pour le grille-pain, l’énergie thermique est l’énergie utile.",
            r"Le grille-pain est une source d’énergie renouvelable.",
            r"En rougeoyant, les fils fournissent un peu d’énergie lumineuse, qui ne sert à rien.",
            r"L’énergie thermique fournie par le grille-pain est de l’énergie perdue.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L’énergie reçue** : le grille-pain est branché sur une prise : il reçoit de l’énergie électrique ; c’est un convertisseur, pas une source (figure).
2. **L’énergie utile** : on l’utilise pour griller le pain, donc pour chauffer : l’énergie thermique est ici utile, comme pour un radiateur.
3. **L’énergie perdue** : la lumière des fils rougeoyants ne sert pas : c’est de l’énergie lumineuse perdue ; on obtient trois affirmations justes.

::: resultat
Vraies : le grille-pain reçoit de l’énergie électrique ; l’énergie thermique est son énergie utile ; la lumière des fils rougeoyants est de l’énergie perdue.
:::

::: attention Erreur fréquente
Croire que l’énergie thermique est toujours perdue : pour un appareil fait pour chauffer, c’est l’énergie utile.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : chaînes, rayonnement, puissance, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bateau solaire de Sacha",
        "partie": _P[3],
        "enonce": r"Le bateau miniature de Sacha porte un panneau solaire relié à un petit moteur qui fait tourner l’hélice (figure). Quelle forme d’énergie le panneau solaire transmet-il au moteur ?",
        "figure": "b1_enonce",
        "choix": [r"De l’énergie électrique", r"De l’énergie lumineuse", r"De l’énergie de mouvement", r"De l’énergie thermique"],
        "bonne": 0,
        "explication": r"""1. **Le premier convertisseur** : le panneau solaire reçoit l’énergie lumineuse du Soleil et fournit de l’énergie électrique (figure).
2. **Le second convertisseur** : le moteur reçoit cette énergie électrique et fournit de l’énergie de mouvement à l’hélice.
3. **Conclure** : dans la chaîne, le panneau transmet au moteur l’énergie qu’il fournit ; on obtient : de l’énergie électrique.

::: resultat
Le panneau solaire transmet de l’énergie électrique au moteur.
:::

::: attention Erreur fréquente
Répondre « lumineuse » : c’est l’énergie que reçoit le panneau, pas celle qu’il fournit au moteur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les deux bouteilles d’Elsa",
        "partie": _P[4],
        "enonce": r"Elsa pose au soleil deux bouteilles identiques remplies de la même eau, l’une enveloppée de papier noir, l’autre de papier d’aluminium brillant (figure). Elle affirme : « Dans une heure, l’eau de la bouteille noire sera la plus chaude. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **L’énergie reçue** : les deux bouteilles reçoivent la même lumière du Soleil, qui transporte de l’énergie (figure).
2. **L’absorption** : une surface sombre absorbe davantage la lumière qu’une surface claire et brillante ; elle en convertit davantage en énergie thermique.
3. **Conclure** : l’eau de la bouteille noire chauffe plus ; on obtient : Elsa a raison.

::: resultat
Vrai : la bouteille noire absorbe davantage la lumière ; son eau devient la plus chaude.
:::

::: attention Erreur fréquente
Penser que les deux bouteilles chauffent pareil puisqu’elles reçoivent la même lumière : la couleur change la part d’énergie absorbée.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La plaque de cuisson",
        "partie": _P[5],
        "enonce": r"Yanis lit la plaque signalétique de la plaque de cuisson (figure). Quelle est sa puissance en watts ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["1 500"],
        "acceptees": ["1500", "1 500"],
        "refusees": ["15", "150", "15000", "1,5"],
        "placeholder": "puissance en W",
        "explication": r"""1. **Lire la plaque** : la puissance indiquée est $1{,}5$ kW (figure).
2. **La conversion** : $1$ kW $= 1~000$ W, donc $1{,}5$ kW $= 1{,}5 \times 1~000$ W $= 1~500$ W.
3. **Conclure** : on obtient une puissance de $1~500$ W.

::: resultat
La plaque de cuisson a une puissance de $1~500$ W.
:::

::: attention Erreur fréquente
Multiplier par $100$ au lieu de $1~000$ et répondre $150$ W : un kilowatt vaut mille watts.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les étiquettes de Maëlle",
        "partie": _P[5],
        "enonce": r"Maëlle a relevé la puissance de quatre appareils de la maison (figure). Les ranger du moins puissant au plus puissant.",
        "figure": "b4_enonce",
        "etapes": [r"La radio ($15$ W).", r"Le réfrigérateur ($150$ W).", r"Le micro-ondes ($0{,}9$ kW).", r"Le lave-linge ($2{,}2$ kW)."],
        "explication": r"""1. **Même unité** : on convertit en watts : $0{,}9$ kW $= 900$ W et $2{,}2$ kW $= 2~200$ W (figure).
2. **Comparer** : $15$ W, puis $150$ W, puis $900$ W, puis $2~200$ W.
3. **Conclure** : on obtient l’ordre : radio, réfrigérateur, micro-ondes, lave-linge.

::: resultat
Ordre : la radio ($15$ W), le réfrigérateur ($150$ W), le micro-ondes ($900$ W), le lave-linge ($2~200$ W).
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder l’unité et croire que $0{,}9$ kW est moins que $15$ W : il faut d’abord tout convertir en watts.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le diagramme de Paul",
        "partie": _P[6],
        "enonce": r"Paul a dessiné le diagramme énergétique du radiateur électrique de sa chambre (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Paul a bien placé l’énergie électrique sur la flèche qui entre.",
            r"Pour un radiateur, l’énergie thermique est perdue, comme l’a écrit Paul.",
            r"Paul aurait dû écrire « utile » à côté de l’énergie thermique.",
            r"Le radiateur est une source d’énergie.",
            r"Pendant la même durée, un radiateur plus puissant convertit plus d’énergie.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’énergie reçue** : le radiateur est branché : il reçoit de l’énergie électrique ; la flèche qui entre est juste ; c’est un convertisseur, pas une source (figure).
2. **L’énergie utile** : on utilise un radiateur pour chauffer : l’énergie thermique est ici utile ; Paul aurait dû écrire « utile ».
3. **La puissance** : pendant une même durée, l’appareil le plus puissant convertit le plus d’énergie ; on obtient trois affirmations justes.

::: resultat
Vraies : l’énergie électrique est bien sur la flèche qui entre ; il fallait écrire « utile » à côté de l’énergie thermique ; un radiateur plus puissant convertit plus d’énergie pendant la même durée.
:::

::: attention Erreur fréquente
Marquer « perdue » l’énergie thermique de tous les appareils : pour un radiateur, c’est justement l’énergie utile.
:::""",
        "figure_corrige": "b5_corrige",
    },
]
_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Formes, sources et convertisseurs",
        "intro": "Reconnaître une forme d’énergie, classer les sources en renouvelables ou non, lire et construire le diagramme énergétique d’un convertisseur.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Chaînes, rayonnement et puissance",
        "intro": "Suivre une chaîne d’énergie, expliquer le chauffage par la lumière, convertir et comparer des puissances, et repérer les erreurs d’un diagramme.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
