# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Circuits en série et en dérivation » (physique-chimie 5e, notion 560).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (robot, circuit d'Inès, maison de poupée, théâtre de marionnettes, circuit de Maëlys,
circuits de Hugo et de Rose, positions de l'interrupteur, appartement de Mehdi, schéma de Nolan, maquette de la fête
foraine). Chaque schéma est construit à partir de son relevé de dipôles ; éclats et nœuds sont calculés sur ce relevé.
Vérifications : verif_quiz.py (lois des nœuds recalculées indépendamment, boucles comptées, nœuds comptés, données
absentes des sources, égalités recalculées).
Parties = sections I à VII du cours (cours_562.txt) ; quiz _P[0:3] et _P[3:7].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_560", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 560,
    "titre": "Circuits en série et en dérivation",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : série ou dérivation, nœuds, pannes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le robot de Timéo",
        "partie": _P[0],
        "enonce": r"Les yeux du robot de Timéo sont une lampe, et ses bras sont actionnés par un moteur (figure). Comment la lampe et le moteur sont-ils branchés ?",
        "figure": "a1_enonce",
        "choix": [r"En dérivation : il y a deux boucles", r"En série : il y a une seule boucle",
                  r"En série : la lampe et le moteur sont reliés à la même pile", r"En dérivation : la lampe est plus près de la pile que le moteur"],
        "bonne": 0,
        "explication": r"""1. **Partir de la pile** : de la borne $+$, on suit les fils jusqu’au nœud, où le chemin se sépare (figure).
2. **Compter les chemins** : on peut passer soit par la lampe, soit par le moteur, avant de revenir à la borne $-$ : deux boucles.
3. **Conclure** : il y a plusieurs boucles ; on obtient un montage en dérivation.

::: resultat
La lampe et le moteur sont en dérivation : il y a deux boucles.
:::

::: attention Erreur fréquente
Répondre « en série » parce qu’il n’y a qu’une pile : être alimentés par la même pile ne veut pas dire être dans la même boucle.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le circuit d’Inès",
        "partie": _P[0],
        "enonce": r"Inès a branché une pile, un interrupteur fermé, une lampe et un moteur en une seule boucle (figure). Elle affirme : « Si un fil se débranche, n’importe où dans le circuit, la lampe et le moteur s’arrêtent tous les deux. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Le montage** : il n’y a qu’une seule boucle : la lampe et le moteur sont en série (figure).
2. **Un fil débranché** : où qu’il soit, il ouvre cette boucle unique : le courant ne circule plus nulle part.
3. **Conclure** : la lampe et le moteur s’arrêtent ensemble ; on obtient : Inès a raison.

::: resultat
Vrai : en série, un seul fil débranché ouvre la boucle unique, et tout s’arrête.
:::

::: attention Erreur fréquente
Croire que seul l’appareil voisin du fil débranché s’arrête : en série, le courant ne circule plus du tout.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les nœuds de la maison de poupée",
        "partie": _P[1],
        "enonce": r"Clara a câblé l’éclairage de sa maison de poupée : trois lampes $L_1$, $L_2$ et $L_3$ alimentées par une pile (figure, nœuds non marqués). Combien ce schéma compte-t-il de nœuds ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["8", "6", "2"],
        "placeholder": "nombre de nœuds",
        "explication": r"""1. **La définition** : un nœud est un point où se rejoignent au moins trois fils (figure).
2. **Examiner les points** : au départ des branches de $L_1$ et de $L_2$, trois fils se rejoignent, en haut comme en bas ; à la branche de $L_3$ et de part et d’autre de la pile, seulement deux : ce sont des coins.
3. **Compter** : $2 + 2 = 4$ ; on obtient $4$ nœuds.

::: resultat
Le schéma de Clara compte $4$ nœuds.
:::

::: attention Erreur fréquente
Compter aussi les coins et répondre $8$ : à un coin, seuls deux fils se rejoignent, ce n’est pas un nœud.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le théâtre de marionnettes",
        "partie": _P[2],
        "enonce": r"Pour son théâtre de marionnettes, Lucas a branché trois lampes identiques en série sur une pile (figure). La lampe $L_2$ grille. Combien de lampes restent allumées ?",
        "figure": "a4_enonce",
        "choix": [r"Aucune : la boucle unique est ouverte", r"Les deux autres, $L_1$ et $L_3$", r"Seulement $L_1$, placée avant la lampe grillée",
                  r"Seulement $L_3$, placée après la lampe grillée"],
        "bonne": 0,
        "explication": r"""1. **Le montage** : les trois lampes sont dans une seule boucle : elles sont en série (figure).
2. **La panne** : le filament de $L_2$ est cassé : la boucle unique est ouverte, le courant ne circule plus.
3. **Conclure** : $L_1$ et $L_3$ ne sont plus alimentées ; on obtient : aucune lampe ne reste allumée.

::: resultat
Aucune lampe ne reste allumée : la lampe grillée ouvre la boucle unique.
:::

::: attention Erreur fréquente
Penser que la lampe placée avant la lampe grillée reste allumée : en série, le courant ne circule plus nulle part dans la boucle.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le circuit de Maëlys",
        "partie": _P[2],
        "enonce": r"Maëlys a branché trois lampes identiques : $L_1$ sur le fil qui part de la pile, $L_2$ et $L_3$ dans deux branches (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Si $L_2$ grille, $L_1$ et $L_3$ restent allumées.",
            r"Si $L_1$ grille, les trois lampes s’éteignent.",
            r"Si $L_3$ grille, $L_2$ s’éteint aussi.",
            r"$L_1$ est dans une branche dérivée.",
            r"Si l’on dévisse $L_1$, $L_2$ et $L_3$ restent allumées.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Les boucles** : deux boucles passent par la pile, l’une par $L_1$ et $L_2$, l’autre par $L_1$ et $L_3$ ; $L_1$ est dans la branche principale, commune aux deux (figure).
2. **$L_2$ ou $L_3$ grille** : seule sa boucle s’ouvre ; l’autre reste fermée : $L_1$ et la lampe restante restent allumées.
3. **$L_1$ grille ou est dévissée** : les deux boucles s’ouvrent ensemble et tout s’éteint ; on obtient deux affirmations justes.

::: resultat
Vraies : si $L_2$ grille, $L_1$ et $L_3$ restent allumées ; si $L_1$ grille, les trois lampes s’éteignent.
:::

::: attention Erreur fréquente
Croire que $L_1$ est dans une branche dérivée parce qu’elle est seule sur son fil : elle est dans la branche principale, avec la pile, et commande tout le circuit.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : éclat, interrupteur, maison, pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les deux circuits de Hugo",
        "partie": _P[3],
        "enonce": r"Avec la même pile, Hugo branche une lampe seule (circuit 1), puis deux lampes identiques en série (circuit 2) (figure). Comment brillent les lampes du circuit 2 ?",
        "figure": "b1_enonce",
        "choix": [r"Plus faiblement que la lampe seule", r"Normalement, comme la lampe seule", r"Plus fort que la lampe seule",
                  r"Celle qui reçoit le courant en premier normalement, l’autre plus faiblement"],
        "bonne": 0,
        "explication": r"""1. **Le circuit 2** : les deux lampes sont dans une seule boucle avec la pile : elles sont en série (figure).
2. **La règle** : avec la même pile, deux lampes identiques en série brillent moins qu’une lampe seule, et toutes les deux avec le même éclat.
3. **Conclure** : on obtient : les lampes du circuit 2 brillent plus faiblement que la lampe seule.

::: resultat
Les deux lampes du circuit 2 brillent plus faiblement que la lampe seule, avec le même éclat.
:::

::: attention Erreur fréquente
Penser que la première lampe brille normalement et la seconde moins : en série, deux lampes identiques ont le même éclat.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les deux lampes de Rose",
        "partie": _P[3],
        "enonce": r"Rose branche deux lampes identiques en dérivation sur une pile (figure). Elle affirme : « Chaque lampe brille moins qu’une lampe seule branchée sur la même pile. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Le montage** : chaque lampe a sa propre boucle avec la pile (figure).
2. **La règle** : deux lampes identiques en dérivation brillent chacune normalement, comme une lampe seule ; en revanche, la pile s’use plus vite.
3. **Conclure** : on obtient une affirmation fausse : Rose se trompe.

::: resultat
Faux : en dérivation, chaque lampe brille normalement, comme une lampe seule.
:::

::: attention Erreur fréquente
Appliquer au montage en dérivation la règle du montage en série : seules des lampes en série brillent plus faiblement.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’interrupteur du moteur",
        "partie": _P[4],
        "enonce": r"Arthur veut ajouter à son circuit un interrupteur qui commande seulement le moteur, sans éteindre la lampe (figure). Où doit-il le placer ?",
        "figure": "b3_enonce",
        "choix": [r"À la position 3, dans la branche du moteur", r"À la position 1, dans la branche principale",
                  r"À la position 2, dans la branche de la lampe", r"À la position 4, sur le fil du bas, près de la pile"],
        "bonne": 0,
        "explication": r"""1. **Ce qu’il faut commander** : seulement le moteur ; l’interrupteur doit ouvrir la boucle du moteur, pas celle de la lampe (figure).
2. **Les positions** : les positions 1 et 4 sont dans la branche principale, commune aux deux boucles : elles commanderaient tout ; la position 2 commanderait la lampe.
3. **Conclure** : on obtient la position 3, dans la branche du moteur.

::: resultat
Arthur doit placer l’interrupteur à la position 3, dans la branche du moteur.
:::

::: attention Erreur fréquente
Placer l’interrupteur près de la pile, dans la branche principale : il éteindrait aussi la lampe.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "L’appartement de Mehdi",
        "partie": _P[5],
        "enonce": r"Voici l’installation électrique de l’appartement de Mehdi (figure). Associer chaque observation à son explication.",
        "figure": "b4_enonce",
        "gauche": [r"Mehdi éteint la lampe de sa chambre : la machine à laver continue de tourner.",
                   r"La lampe du couloir grille : la lampe de la chambre reste allumée.",
                   r"Les deux lampes, la machine à laver et le four fonctionnent normalement en même temps.",
                   r"Le disjoncteur général s’ouvre : plus rien ne fonctionne."],
        "droite": [r"Chaque appareil a son propre interrupteur, dans sa propre boucle.",
                   r"Seule la boucle de la lampe grillée est ouverte ; les autres restent fermées.",
                   r"En dérivation, chaque appareil fonctionne normalement, quel que soit le nombre d’appareils allumés.",
                   r"Il est dans la branche principale, par laquelle passent toutes les boucles."],
        "explication": r"""1. **Le montage** : chaque appareil est dans sa propre branche, avec son interrupteur : l’installation est en dérivation (figure).
2. **Interrupteurs et pannes** : ouvrir un interrupteur ou griller une lampe n’ouvre qu’une boucle ; les autres appareils continuent de fonctionner, et chacun fonctionne normalement.
3. **Le disjoncteur** : il est dans la branche principale, par laquelle passent toutes les boucles ; on obtient les quatre associations.

::: resultat
Lampe de la chambre éteinte : chaque appareil a son interrupteur dans sa boucle ; lampe du couloir grillée : seule sa boucle est ouverte ; tout fonctionne normalement ensemble : montage en dérivation ; disjoncteur ouvert : il est dans la branche principale.
:::

::: attention Erreur fréquente
Croire que les appareils de la maison sont en série : il faudrait alors tout allumer en même temps, et une seule lampe grillée couperait tout.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le schéma de Nolan",
        "partie": _P[6],
        "enonce": r"Nolan a dessiné ce circuit : une pile, deux lampes identiques $L_1$ et $L_2$ et un interrupteur $K$ fermé (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le point où le fil du haut tourne vers $L_2$ est un coin, pas un nœud.",
            r"Si $L_2$ grille, $L_1$ s’éteint aussi.",
            r"$K$ étant fermé, $L_1$ et $L_2$ brillent normalement.",
            r"Ouvrir $K$ éteint les deux lampes.",
            r"$L_1$ et $L_2$ sont en série, puisqu’elles sont dessinées côte à côte.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Nœuds et coins** : au départ de la branche de $L_1$, trois fils se rejoignent : c’est un nœud ; là où le fil tourne vers $L_2$, il n’y en a que deux : c’est un coin (figure).
2. **Le montage** : deux boucles passent par la pile, l’une par $K$ et $L_1$, l’autre par $L_2$ : les lampes sont en dérivation, quelle que soit leur place sur le dessin ; elles brillent normalement, et l’une peut griller sans éteindre l’autre.
3. **L’interrupteur** : $K$ est dans la branche de $L_1$ : il ne commande que $L_1$ ; on obtient deux affirmations justes.

::: resultat
Vraies : le point où le fil tourne vers $L_2$ est un coin, pas un nœud ; $K$ étant fermé, $L_1$ et $L_2$ brillent normalement.
:::

::: attention Erreur fréquente
Croire qu’un interrupteur commande toujours tout le circuit : placé dans une branche dérivée, il ne commande que cette branche.
:::""",
        "figure_corrige": "b5_corrige",
    },
]
_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Série, dérivation, nœuds et pannes",
        "intro": "Reconnaître un montage en série ou en dérivation, repérer les nœuds et prévoir l’effet d’une lampe grillée.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Éclat, interrupteurs et maison",
        "intro": "Comparer l’éclat des lampes, choisir la place d’un interrupteur, comprendre l’installation de la maison et éviter les erreurs classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
