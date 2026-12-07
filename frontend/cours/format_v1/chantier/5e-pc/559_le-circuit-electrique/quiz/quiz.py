# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le circuit électrique » (physique-chimie 5e, notion 559).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (phare de Lina, circuit de Jade, schéma de Malo, flèches de Rayan, pile retournée d'Arthur,
DEL de Chloé, testeur de Léna, objets testés, fil ajouté d'Iris, schéma de Manon, moulin de la kermesse). Chaque schéma
est construit à partir de son relevé de dipôles ; éclats, sens du courant et courts-circuits sont calculés sur ce relevé.
Vérifications : verif_quiz.py (intensités recalculées indépendamment, sens des flèches recalculé, données absentes des
sources, égalités recalculées).
Parties = sections I à VIII du cours (cours_561.txt) ; quiz _P[0:4] et _P[4:8].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_559", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 559,
    "titre": "Le circuit électrique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : éléments, boucle fermée, schéma, sens du courant
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le phare de Lina",
        "partie": _P[0],
        "enonce": r"Lina a construit une maquette de phare : une lampe éclaire et un moteur fait tourner le chapeau du phare (figure). Quels éléments de ce circuit sont des récepteurs ?",
        "figure": "a1_enonce",
        "choix": [r"La lampe et le moteur", r"La pile et la lampe", r"La pile, la lampe et le moteur", r"La lampe, le moteur et l’interrupteur"],
        "bonne": 0,
        "explication": r"""1. **La définition** : un récepteur reçoit le courant et convertit l’énergie électrique en une autre forme (figure).
2. **Examiner chaque élément** : la lampe donne de la lumière, le moteur du mouvement : ce sont des récepteurs ; la pile fournit le courant : c’est le générateur ; l’interrupteur ouvre ou ferme le circuit, il ne convertit rien.
3. **Conclure** : on obtient deux récepteurs : la lampe et le moteur.

::: resultat
Les récepteurs du phare sont la lampe et le moteur.
:::

::: attention Erreur fréquente
Compter l’interrupteur parmi les récepteurs : il laisse passer ou coupe le courant, il ne convertit pas d’énergie.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La lampe grillée de Jade",
        "partie": _P[1],
        "enonce": r"Dans le circuit de Jade, la pile, le moteur, la lampe et l’interrupteur fermé forment une seule boucle (figure). La lampe grille. Jade affirme : « Le moteur continue de tourner, car seule la lampe est en panne. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La lampe grillée** : son filament est cassé : le circuit est ouvert à l’intérieur de la lampe (figure).
2. **La boucle** : il n’y en a qu’une ; elle est coupée, le courant ne circule plus nulle part, même dans le moteur.
3. **Conclure** : le moteur s’arrête ; on obtient une affirmation fausse : Jade se trompe.

::: resultat
Faux : la lampe grillée ouvre la boucle unique ; le moteur s’arrête aussi.
:::

::: attention Erreur fréquente
Croire qu’une panne ne touche que l’élément en panne : dans une boucle unique, la moindre coupure arrête tout.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La pile sans signes",
        "partie": _P[2],
        "enonce": r"Sur son schéma, Malo a oublié d’écrire les signes $+$ et $-$ à côté de la pile (figure). Comment retrouver la borne $+$ ?",
        "figure": "a3_enonce",
        "choix": [r"C’est la borne du côté du trait long et fin", r"C’est la borne du côté du trait court et épais",
                  r"C’est toujours la borne du haut", r"On ne peut pas la retrouver sans les signes"],
        "bonne": 0,
        "explication": r"""1. **Le symbole de la pile** : il a deux traits ; le trait long et fin représente la borne $+$, le trait court et épais la borne $-$ (figure).
2. **Sur le schéma de Malo** : le trait long et fin est en bas : ici, la borne $+$ est celle du bas, pas celle du haut.
3. **Conclure** : on obtient : la borne $+$ est du côté du trait long et fin.

::: resultat
La borne $+$ est du côté du trait long et fin ; sur le schéma de Malo, c’est la borne du bas.
:::

::: attention Erreur fréquente
Inverser les deux traits et prendre le trait épais pour la borne $+$ : le trait long et fin est la borne $+$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les flèches de Rayan",
        "partie": _P[3],
        "enonce": r"Rayan a posé six flèches numérotées sur les fils de ce circuit, interrupteur $K$ fermé (figure). Combien de ces flèches indiquent le sens conventionnel du courant ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["6", "0", "2", "4"],
        "placeholder": "nombre de flèches",
        "explication": r"""1. **La convention** : à l’extérieur de la pile, le courant sort par la borne $+$ (trait long et fin, en haut) et revient par la borne $-$ (figure).
2. **Suivre la boucle** : le courant va vers la droite sur le fil du haut, descend du côté du moteur, va vers la gauche sur le fil du bas et remonte vers la pile ; les flèches 1, 3 et 5 vont dans ce sens, les flèches 2, 4 et 6 en sens contraire.
3. **Conclure** : on obtient $3$ flèches justes.

::: resultat
$3$ flèches indiquent le sens conventionnel du courant : les flèches 1, 3 et 5.
:::

::: attention Erreur fréquente
Faire « remonter » le courant du moteur vers le fil du haut : il part de la borne $+$ et fait le tour de la boucle dans un seul sens.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La pile retournée d’Arthur",
        "partie": _P[3],
        "enonce": r"Arthur a branché une lampe et un moteur dans une seule boucle avec une pile. Puis il retourne la pile (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Le courant circule dans l’autre sens dans toute la boucle.",
            r"La lampe brille de la même façon qu’avant.",
            r"La lampe s’éteint, car le courant arrive maintenant par son autre borne.",
            r"À l’extérieur de la pile, le courant va maintenant de la borne $-$ vers la borne $+$.",
            r"Le moteur tourne dans l’autre sens.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le sens du courant** : en retournant la pile, on échange ses bornes ; le courant sort toujours par la borne $+$, mais il parcourt maintenant la boucle dans l’autre sens (figure).
2. **Les récepteurs** : une lampe brille de la même façon dans les deux sens ; le sens de rotation d’un moteur dépend du sens du courant : il tourne dans l’autre sens.
3. **La convention** : elle ne change pas, de la borne $+$ vers la borne $-$ à l’extérieur de la pile ; on obtient trois affirmations justes.

::: resultat
Vraies : le courant circule dans l’autre sens dans toute la boucle ; la lampe brille de la même façon ; le moteur tourne dans l’autre sens.
:::

::: attention Erreur fréquente
Croire qu’une lampe ne fonctionne que dans un sens : c’est la DEL qui a un sens passant, pas la lampe.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : DEL, conducteurs, court-circuit, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La DEL de Chloé",
        "partie": _P[4],
        "enonce": r"Chloé a branché une DEL avec sa résistance de protection ; l’interrupteur est fermé, mais la DEL reste éteinte (figure). Pourquoi ?",
        "figure": "b1_enonce",
        "choix": [r"La DEL est branchée dans son sens bloquant", r"La résistance empêche le courant de passer",
                  r"Une DEL ne brille jamais avec une pile", r"L’interrupteur est ouvert"],
        "bonne": 0,
        "explication": r"""1. **Le sens du courant** : il sort par la borne $+$ de la pile, passe par la résistance, puis arrive par le haut de la DEL et descend (figure).
2. **Le symbole de la DEL** : la pointe du triangle est tournée vers le haut, contre le sens du courant qui descend : la DEL est dans son sens bloquant, aucun courant ne circule.
3. **Conclure** : il suffit de retourner la DEL ; on obtient : elle est branchée dans son sens bloquant.

::: resultat
La DEL reste éteinte parce qu’elle est branchée dans son sens bloquant ; retournée, elle brille.
:::

::: attention Erreur fréquente
Accuser la résistance de protection : elle limite le courant, mais ne l’empêche pas de circuler.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La cuillère de Léna",
        "partie": _P[5],
        "enonce": r"Léna place une cuillère en acier entre les deux pinces du circuit de test (figure). Elle affirme : « La lampe va s’allumer. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Le test** : si l’objet placé entre les pinces laisse passer le courant, la boucle est fermée et la lampe s’allume (figure).
2. **La matière** : l’acier est un métal ; les métaux sont conducteurs.
3. **Conclure** : la boucle est fermée par la cuillère ; on obtient : Léna a raison.

::: resultat
Vrai : la cuillère en acier est conductrice ; la lampe s’allume.
:::

::: attention Erreur fréquente
Croire qu’il faut un fil électrique pour fermer la boucle : n’importe quel objet conducteur la ferme.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre objets testés",
        "partie": _P[5],
        "enonce": r"Avec le même circuit de test (figure), on essaie quatre objets. Associer chaque objet à la conclusion du test.",
        "figure": "b3_enonce",
        "gauche": [r"Un trombone en acier", r"La mine d’un crayon à papier", r"Un bouchon en plastique", r"Une bille de verre"],
        "droite": [r"Conducteur : c’est un métal.", r"Conducteur, sans être un métal : c’est du graphite.",
                   r"Isolant : c’est une matière plastique.", r"Isolant : c’est du verre."],
        "explication": r"""1. **La méthode** : on place l’objet entre les pinces ; si la lampe s’allume, il est conducteur, sinon il est isolant (figure).
2. **Les conducteurs** : le trombone est en acier, un métal ; la mine est en graphite, une forme de carbone qui n’est pas un métal mais conduit le courant.
3. **Les isolants** : le plastique et le verre ne laissent pas passer le courant ; on obtient les quatre associations.

::: resultat
Trombone en acier : conducteur, c’est un métal ; mine de crayon : conducteur, c’est du graphite ; bouchon en plastique : isolant ; bille de verre : isolant.
:::

::: attention Erreur fréquente
Croire que seuls les métaux sont conducteurs : le graphite de la mine d’un crayon conduit aussi le courant.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le fil ajouté par Iris",
        "partie": _P[6],
        "enonce": r"Iris a branché trois lampes $L_1$, $L_2$ et $L_3$ dans une seule boucle. Elle ajoute un fil qui relie la borne du haut de $L_2$ à la borne du bas de $L_3$ (figure). Combien de lampes restent allumées ?",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["1"],
        "acceptees": ["1"],
        "refusees": ["3", "2", "0"],
        "placeholder": "nombre de lampes",
        "explication": r"""1. **Le fil ajouté** : il relie les deux extrémités de l’ensemble formé par $L_2$ et $L_3$ : ces deux lampes sont court-circuitées (figure).
2. **Le trajet du courant** : il passe par le fil plutôt que par $L_2$ et $L_3$, qui s’éteignent ; la boucle reste fermée par la pile, $L_1$ et le fil.
3. **Conclure** : seule $L_1$ est encore traversée par le courant, et elle brille davantage ; on obtient $1$ lampe allumée.

::: resultat
$1$ seule lampe reste allumée : $L_1$, qui brille davantage ; $L_2$ et $L_3$ sont court-circuitées.
:::

::: attention Erreur fréquente
Penser que le fil ajouté coupe le circuit et répondre $0$ : il referme la boucle en contournant $L_2$ et $L_3$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le schéma de Manon",
        "partie": _P[7],
        "enonce": r"Manon a dessiné ce schéma, avec deux flèches pour le sens du courant (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La DEL est branchée dans son sens passant.",
            r"Les flèches du courant sont dessinées dans le bon sens.",
            r"Il manque une résistance de protection pour la DEL.",
            r"Le circuit est ouvert : la DEL ne peut pas briller.",
            r"Le trait court et épais du symbole de la pile est la borne $-$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La pile et les flèches** : le trait court et épais est la borne $-$, le trait long et fin, en haut, la borne $+$ ; le courant part de la borne $+$ vers la droite sur le fil du haut : les flèches de Manon sont à l’envers (figure).
2. **La DEL** : le courant descend dans la DEL dans le sens de la pointe du triangle : elle est dans son sens passant ; l’interrupteur est fermé, la boucle aussi.
3. **La protection** : aucune résistance n’est dans la boucle : la DEL risque d’être détruite ; on obtient trois affirmations justes.

::: resultat
Vraies : la DEL est dans son sens passant ; il manque une résistance de protection ; le trait court et épais est la borne $-$.
:::

::: attention Erreur fréquente
Oublier la résistance de protection : une DEL branchée directement sur une pile risque d’être détruite.
:::""",
        "figure_corrige": "b5_corrige",
    },
]
_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Éléments, boucle, schéma et sens du courant",
        "intro": "Reconnaître le générateur et les récepteurs, savoir quand le courant circule, lire le symbole de la pile et suivre le sens du courant.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "DEL, conducteurs et courts-circuits",
        "intro": "Brancher une DEL dans le bon sens, tester des conducteurs et des isolants, prévoir un court-circuit et repérer les erreurs d’un schéma.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
