# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Le circuit électrique » (physique-chimie 5e, notion 559).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le moulin de la kermesse (figure x_contexte) : une seule boucle, pile plate, interrupteur K fermé, lampe, moteur ;
états calculés par figures.etats (verif_quiz.py).
"""
PARTIES = [
    "Les éléments d’un circuit",
    "Circuit fermé, circuit ouvert",
    "Le schéma normalisé",
    "Le sens du courant",
    "La diode électroluminescente",
    "Conducteurs et isolants",
    "Le court-circuit et les dangers",
    "Les erreurs à éviter",
]
_ELE, _FER, _SCH, _SENS, _DEL, _CON, _CC, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le moulin de la kermesse",
    "intro": "Une épreuve en 8 questions : reconnaître le générateur, prévoir l’effet de l’interrupteur, lire le schéma, suivre le sens du courant, brancher une DEL, choisir un conducteur, comprendre un court-circuit et corriger une erreur classique.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour la kermesse de l’école, Adam et Zoé fabriquent un moulin miniature (schéma). Un moteur fait tourner les ailes et une lampe éclaire le moulin. Une pile plate de $4{,}5$ V alimente le tout ; l’interrupteur $K$ est fermé au départ.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le rôle de la pile",
            "partie": _ELE,
            "enonce": r"Quel est le rôle de la pile plate dans le moulin ?",
            "choix": [r"C’est le générateur : elle fournit le courant au circuit", r"C’est un récepteur : elle reçoit le courant du moteur",
                      r"Elle ouvre et ferme le circuit, comme un interrupteur", r"Elle convertit la lumière de la lampe en mouvement"],
            "bonne": 0,
            "explication": r"""1. **Les rôles** : le générateur fournit le courant ; les récepteurs le reçoivent et convertissent l’énergie électrique en une autre forme (figure).
2. **Dans le moulin** : la lampe (lumière) et le moteur (mouvement) sont les récepteurs ; l’interrupteur $K$ ouvre ou ferme le circuit.
3. **Conclure** : la pile fournit le courant ; on obtient : c’est le générateur.

::: resultat
La pile plate est le générateur : elle fournit le courant au circuit.
:::

::: attention Erreur fréquente
Classer la pile parmi les récepteurs : elle fournit le courant, elle ne le reçoit pas.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L’interrupteur du moulin",
            "partie": _FER,
            "enonce": r"Zoé affirme : « Si j’ouvre l’interrupteur $K$, la lampe s’éteint et les ailes du moulin s’arrêtent de tourner. »",
            "reponse": True,
            "explication": r"""1. **Le montage** : la pile, $K$, la lampe et le moteur forment une seule boucle (figure).
2. **$K$ ouvert** : la boucle est coupée ; le courant ne circule plus nulle part.
3. **Conclure** : aucun récepteur ne fonctionne ; on obtient : Zoé a raison.

::: resultat
Vrai : $K$ ouvert coupe la boucle ; la lampe s’éteint et le moteur s’arrête.
:::

::: attention Erreur fréquente
Penser que l’interrupteur ne commande que l’élément placé à côté de lui : il coupe toute la boucle.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le schéma du moulin",
            "partie": _SCH,
            "enonce": r"Sur la table, la pile du moulin est posée à droite, loin de la lampe. Pourtant, sur le schéma, Adam l’a dessinée à gauche. Que montre un schéma normalisé ?",
            "choix": [r"L’ordre dans lequel les éléments sont reliés, pas leur place sur la table",
                      r"La place exacte de chaque objet sur la table", r"La longueur réelle de chaque fil de connexion",
                      r"La taille réelle de chaque élément, à l’échelle"],
            "bonne": 0,
            "explication": r"""1. **Le principe** : sur un schéma normalisé, chaque élément est remplacé par son symbole, et les fils par des traits droits (figure).
2. **Ce qui compte** : l’ordre des branchements : pile, $K$, lampe, moteur, puis retour à la pile ; la place des objets sur la table n’apparaît pas.
3. **Conclure** : le schéma d’Adam est juste ; on obtient : il montre l’ordre des branchements.

::: resultat
Un schéma normalisé montre l’ordre dans lequel les éléments sont reliés, pas leur place sur la table.
:::

::: attention Erreur fréquente
Croire qu’un schéma est faux parce qu’il ne reproduit pas la disposition des objets : seul l’ordre des branchements compte.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le trajet du courant",
            "partie": _SENS,
            "enonce": r"L’interrupteur $K$ est fermé. En partant de la borne $+$ de la pile, ranger les éléments dans l’ordre où le courant les traverse.",
            "etapes": [r"L’interrupteur $K$.", r"La lampe.", r"Le moteur.", r"La borne $-$ de la pile."],
            "explication": r"""1. **Le départ** : à l’extérieur de la pile, le courant sort par la borne $+$, le trait long et fin du symbole (figure).
2. **Suivre la boucle** : du fil du haut, il traverse d’abord $K$, puis la lampe ; il descend par le moteur et revient par le fil du bas.
3. **Conclure** : on obtient l’ordre : $K$, la lampe, le moteur, puis la borne $-$.

::: resultat
Ordre : l’interrupteur $K$, la lampe, le moteur, puis la borne $-$ de la pile.
:::

::: attention Erreur fréquente
Faire partir le courant de la borne $-$ : à l’extérieur de la pile, il va toujours de la borne $+$ vers la borne $-$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une DEL témoin",
            "partie": _DEL,
            "enonce": r"Pour montrer que le moulin est alimenté, Zoé veut ajouter une DEL témoin dans la boucle. Comment doit-elle la brancher pour qu’elle brille sans être abîmée ?",
            "choix": [r"Dans son sens passant, avec une résistance de protection dans la même boucle",
                      r"Dans n’importe quel sens : une DEL laisse passer le courant dans les deux sens",
                      r"Dans son sens bloquant, pour qu’elle protège la lampe",
                      r"Seule, directement entre les deux bornes de la pile"],
            "bonne": 0,
            "explication": r"""1. **Le sens** : une DEL ne laisse passer le courant que dans son sens passant, celui de la pointe du triangle ; dans l’autre sens, elle bloque le courant et tout le moulin s’arrête (figure).
2. **La protection** : branchée sans résistance, une DEL risque d’être détruite ; on place une résistance de protection dans la même boucle.
3. **Conclure** : on obtient : sens passant, avec une résistance de protection.

::: resultat
Zoé doit brancher la DEL dans son sens passant, avec une résistance de protection dans la même boucle.
:::

::: attention Erreur fréquente
Brancher une DEL comme une lampe, dans n’importe quel sens : retournée, elle bloque le courant de toute la boucle.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le fil qui manque",
            "partie": _CON,
            "enonce": r"Un fil du moulin s’est cassé. Pour refermer la boucle en attendant, Adam cherche un objet conducteur. Cocher les objets conducteurs.",
            "choix": [r"Une ficelle", r"Un trombone en acier", r"Une paille en plastique", r"Un morceau de papier d’aluminium",
                      r"La mine d’un crayon à papier"],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **La règle** : un matériau conducteur laisse passer le courant ; les métaux sont conducteurs, ainsi que le graphite de la mine d’un crayon (figure).
2. **Les objets** : le trombone (acier) et le papier d’aluminium sont des métaux ; la mine est en graphite ; la ficelle et la paille en plastique sont isolantes.
3. **Conclure** : on obtient trois objets conducteurs.

::: resultat
Vraies : le trombone en acier, le papier d’aluminium et la mine d’un crayon à papier sont conducteurs.
:::

::: attention Erreur fréquente
Oublier la mine du crayon parce que ce n’est pas un métal : le graphite est conducteur.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un fil de trop sur la lampe",
            "partie": _CC,
            "enonce": r"$K$ est fermé. Par erreur, Adam relie les deux bornes de la lampe par un fil. Que se passe-t-il ?",
            "choix": [r"La lampe s’éteint et les ailes tournent plus vite", r"La lampe s’éteint et les ailes s’arrêtent",
                      r"La lampe brille davantage et les ailes s’arrêtent", r"Rien ne change : le fil ne touche que la lampe"],
            "bonne": 0,
            "explication": r"""1. **Le court-circuit** : les deux bornes de la lampe sont reliées par un fil : la lampe est court-circuitée, le courant passe par le fil plutôt que par elle (figure).
2. **La boucle** : elle reste fermée par le fil, avec la pile, $K$ et le moteur ; le moteur, désormais seul récepteur, reçoit plus de courant.
3. **Conclure** : on obtient : la lampe s’éteint et les ailes tournent plus vite.

::: resultat
La lampe court-circuitée s’éteint ; le moteur reçoit plus de courant et les ailes tournent plus vite.
:::

::: attention Erreur fréquente
Croire qu’un fil ajouté sur la lampe coupe le circuit : il referme la boucle en contournant la lampe.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Les flèches du courant",
            "partie": _ERR,
            "enonce": r"Adam affirme : « Sur le schéma, les flèches du courant doivent partir de la borne $-$ de la pile, puisque c’est le trait court et épais. »",
            "reponse": False,
            "explication": r"""1. **Le symbole** : le trait court et épais est bien la borne $-$ ; le trait long et fin est la borne $+$ (figure).
2. **La convention** : à l’extérieur de la pile, le courant va de la borne $+$ vers la borne $-$ ; les flèches partent donc de la borne $+$.
3. **Conclure** : on obtient une affirmation fausse : Adam se trompe.

::: resultat
Faux : les flèches du courant partent de la borne $+$ (trait long et fin) et reviennent vers la borne $-$.
:::

::: attention Erreur fréquente
Dessiner le courant de la borne $-$ vers la borne $+$ à l’extérieur de la pile : c’est l’inverse du sens conventionnel.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
