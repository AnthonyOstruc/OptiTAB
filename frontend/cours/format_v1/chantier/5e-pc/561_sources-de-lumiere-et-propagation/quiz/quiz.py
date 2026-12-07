# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Sources de lumière et propagation » (physique-chimie 5e, notion 561).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (salon, ciel du soir et Jupiter, cuisine, quadrillage et carton percé, laser et aquarium,
vidéoprojecteur, Soleil et Terre, abat-jour, feuille et pile de feuilles, schéma de Malo, plan du camping).
Vérifications : verif_quiz.py (tache de lumière calculée par alignement, visibilité des campeurs par intersection
segment-obstacle, rayons fléchés de la source vers l'œil, égalités recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_563.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_561", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 561,
    "titre": "Sources de lumière et propagation",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : sources, voir un objet, ligne droite
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le salon de Lou",
        "partie": _P[0],
        "enonce": r"Le soir, dans le salon de Lou (figure), lequel de ces objets est une source primaire de lumière ?",
        "figure": "a1_enonce",
        "choix": [r"La guirlande lumineuse allumée", r"Le miroir accroché au mur", r"Le vase blanc posé sur le buffet",
                  r"La lampe éteinte"],
        "bonne": 0,
        "explication": r"""1. **La méthode** : se demander si l’objet resterait visible dans le noir complet (figure).
2. **Examiner chaque objet** : la guirlande allumée produit sa lumière ; le miroir, le vase et la lampe éteinte ne font que renvoyer la lumière qu’ils reçoivent.
3. **Conclure** : on obtient une seule source primaire, la guirlande allumée.

::: resultat
La guirlande lumineuse allumée est une source primaire.
:::

::: attention Erreur fréquente
Choisir le miroir parce qu’il brille : il renvoie la lumière de la pièce, il n’en produit pas ; dans le noir complet, on ne le voit plus.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Jupiter dans le ciel du soir",
        "partie": _P[0],
        "enonce": r"Le soir, Ilan remarque un point très brillant dans le ciel : la planète Jupiter (figure). Il affirme : « Jupiter brille autant parce qu’elle produit sa propre lumière, comme une étoile. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Étoile ou planète** : les étoiles, comme le Soleil, produisent leur lumière ; les planètes n’en produisent pas (figure).
2. **Le trajet** : Jupiter reçoit la lumière du Soleil et en renvoie une partie dans toutes les directions ; une partie arrive dans l’œil d’Ilan.
3. **Conclure** : Jupiter est un objet diffusant ; on obtient : Ilan se trompe.

::: resultat
Faux : Jupiter ne produit pas de lumière, elle renvoie celle du Soleil.
:::

::: attention Erreur fréquente
Croire que tout point brillant du ciel est une source primaire : la Lune et les planètes renvoient la lumière du Soleil.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L’horloge de la cuisine",
        "partie": _P[1],
        "enonce": r"Dans la cuisine, Zoé lit l’heure sur l’horloge éclairée par le plafonnier (figure). Ranger les étapes du trajet de la lumière dans l’ordre.",
        "figure": "a3_enonce",
        "etapes": [r"Le plafonnier allumé produit de la lumière.",
                   r"Une partie de cette lumière arrive sur l’horloge.",
                   r"L’horloge renvoie cette lumière dans toutes les directions.",
                   r"Une partie de la lumière renvoyée entre dans l’œil de Zoé."],
        "explication": r"""1. **Le départ** : la seule source primaire est le plafonnier allumé ; la lumière part de lui (figure).
2. **L’objet éclairé** : l’horloge reçoit cette lumière et la renvoie dans toutes les directions.
3. **L’arrivée** : une partie de la lumière renvoyée entre dans l’œil de Zoé ; on obtient la chaîne plafonnier $\to$ horloge $\to$ œil.

::: resultat
Ordre : le plafonnier produit la lumière, elle arrive sur l’horloge, l’horloge la renvoie, puis une partie entre dans l’œil de Zoé.
:::

::: attention Erreur fréquente
Commencer par l’œil, comme s’il envoyait de la lumière vers l’horloge : l’œil reçoit la lumière, il n’en émet pas.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La tache de lumière sur le mur",
        "partie": _P[2],
        "enonce": r"Sur ce quadrillage (figure), une lampe ponctuelle éclaire un carton percé d’un petit trou. À quelle hauteur, en carreaux, se trouve la tache de lumière sur le mur ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["5", "7", "3"],
        "unite": "carreaux",
        "placeholder": "hauteur",
        "explication": r"""1. **En ligne droite** : la seule lumière qui traverse le carton passe par le trou ; elle continue en ligne droite, dans l’alignement de la lampe et du trou (figure).
2. **La pente** : de la lampe au trou, la lumière descend de $2$ carreaux en avançant de $4$, soit $1$ carreau tous les $2$ carreaux ; du trou au mur, elle avance encore de $6$ carreaux, donc descend de $3$.
3. **La hauteur** : $5 - 3 = 2$ ; on obtient une tache à $2$ carreaux du bas.

::: resultat
La tache de lumière est à $2$ carreaux de hauteur sur le mur.
:::

::: attention Erreur fréquente
Répondre $5$, la hauteur du trou, comme si la lumière ressortait à l’horizontale : elle garde la direction qu’elle avait entre la lampe et le trou.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le laser et l’aquarium",
        "partie": _P[2],
        "enonce": r"Dans une pièce sombre à l’air propre, Kenza dirige un pointeur laser vers le mur, à travers un aquarium rempli d’eau claire (figure). Elle voit seulement un point rouge sur le mur. Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Dans l’eau de l’aquarium, la lumière du laser se propage en ligne droite.",
            r"Le faisceau se courbe vers le bas en traversant l’eau.",
            r"Dans l’air propre de la pièce, on voit le faisceau sur tout son trajet.",
            r"Le point rouge sur le mur est exactement dans le prolongement du laser.",
            r"Sans air dans la pièce, la lumière du laser ne pourrait pas atteindre le mur.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Des milieux transparents** : l’air, le verre et l’eau claire sont transparents et homogènes ; dans chacun, la lumière se propage en ligne droite (figure).
2. **Le point rouge** : le faisceau arrive de face sur les parois de l’aquarium et le traverse en ligne droite : le point rouge est dans le prolongement du laser ; dans l’air propre, rien ne renvoie la lumière vers les yeux, on ne voit pas le faisceau.
3. **Le vide** : la lumière n’a pas besoin d’air, elle traverse même le vide ; on obtient deux affirmations justes.

::: resultat
Vraies : dans l’eau, la lumière du laser se propage en ligne droite ; le point rouge est exactement dans le prolongement du laser.
:::

::: attention Erreur fréquente
Croire que l’on voit un faisceau de lumière partout : on ne le voit que si quelque chose, comme de la fumée, renvoie une partie de sa lumière vers nos yeux.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : rayons, faisceaux, matériaux, pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le vidéoprojecteur",
        "partie": _P[3],
        "enonce": r"En classe, le vidéoprojecteur projette une grande image sur le tableau (figure). Comment est son faisceau de lumière ?",
        "figure": "b1_enonce",
        "choix": [r"Divergent : ses rayons s’écartent", r"Parallèle : ses rayons ne s’écartent pas",
                  r"Réduit à un seul rayon très fin", r"Il n’y a pas de faisceau : la lumière part du tableau"],
        "bonne": 0,
        "explication": r"""1. **Les tailles** : la lumière sort par un petit objectif, mais l’image sur le tableau est bien plus grande (figure).
2. **Les rayons** : les rayons qui vont de l’objectif aux bords de l’image s’écartent les uns des autres.
3. **Conclure** : des rayons qui s’écartent forment un faisceau divergent ; on obtient un faisceau divergent.

::: resultat
Le faisceau du vidéoprojecteur est divergent : ses rayons s’écartent.
:::

::: attention Erreur fréquente
Répondre « parallèle » : des rayons parallèles donneraient sur le tableau une tache de la taille de l’objectif, pas une grande image.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les rayons du Soleil sur la cour",
        "partie": _P[3],
        "enonce": r"Romane affirme : « Les rayons du Soleil qui éclairent la cour du collège sont presque parallèles entre eux. » (figure)",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Au départ** : les rayons partent du Soleil dans toutes les directions : ils s’écartent (figure).
2. **Très loin** : la Terre est si loin du Soleil que seuls des rayons de directions presque identiques l’atteignent.
3. **Conclure** : sur la cour, on obtient un faisceau presque parallèle : Romane a raison.

::: resultat
Vrai : les rayons du Soleil qui arrivent sur la cour sont presque parallèles.
:::

::: attention Erreur fréquente
Croire que les rayons du Soleil sont parallèles dès leur départ : ils s’écartent, mais ceux qui atteignent la Terre, très lointaine, sont presque parallèles.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’abat-jour de Léna",
        "partie": _P[4],
        "enonce": r"Léna fabrique un abat-jour : la lumière de l’ampoule doit passer, mais on ne doit pas voir l’ampoule nettement à travers (figure). Quel matériau choisir ?",
        "figure": "b3_enonce",
        "choix": [r"Du papier sulfurisé", r"Une plaque de verre ordinaire", r"Une planche de contreplaqué", r"Une plaque de métal"],
        "bonne": 0,
        "explication": r"""1. **Ce qu’on veut** : la lumière doit passer, mais on doit voir flou à travers : il faut un matériau translucide (figure).
2. **Classer les matériaux** : le verre ordinaire est transparent, on verrait l’ampoule nettement ; le contreplaqué et le métal sont opaques, la lumière ne passerait pas ; le papier sulfurisé est translucide.
3. **Conclure** : on obtient le papier sulfurisé.

::: resultat
Léna doit choisir le papier sulfurisé, un matériau translucide.
:::

::: attention Erreur fréquente
Choisir le verre parce que la lumière le traverse : il est transparent, on verrait l’ampoule nettement.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Une feuille ou une pile de feuilles",
        "partie": _P[4],
        "enonce": r"Mathis place une feuille de papier, puis une pile épaisse de feuilles, entre une lampe allumée et son œil (figure). Avec la feuille, il voit une lueur floue ; avec la pile, il ne voit plus rien. Cocher toutes les affirmations justes.",
        "figure": "b4_enonce",
        "choix": [
            r"Une seule feuille de papier est translucide.",
            r"La pile de feuilles est transparente.",
            r"La pile de feuilles est opaque, bien qu’elle soit blanche.",
            r"À travers la feuille, Mathis voit nettement la forme de la lampe.",
            r"Une feuille translucide ne laisse passer aucune lumière.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **La feuille** : une lueur passe, mais floue : la lumière traverse la feuille sans que l’on voie net, la feuille est translucide (figure).
2. **La pile** : plus aucune lumière n’arrive à l’œil : la pile est opaque ; être blanche ne l’empêche pas d’arrêter la lumière.
3. **L’épaisseur compte** : en empilant les feuilles, on passe de translucide à opaque ; on obtient deux affirmations justes.

::: resultat
Vraies : une seule feuille de papier est translucide ; la pile de feuilles est opaque, bien qu’elle soit blanche.
:::

::: attention Erreur fréquente
Penser qu’un objet blanc ou clair laisse forcément passer la lumière : opaque veut seulement dire que la lumière ne le traverse pas.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Le schéma de Malo",
        "partie": _P[5],
        "enonce": r"Malo a dessiné ce schéma pour expliquer comment il voit la Lune (figure). Associer chaque erreur à sa correction.",
        "figure": "b5_enonce",
        "gauche": [r"Les petits traits autour de la Lune, comme si elle brillait seule.",
                   r"La flèche qui part de l’œil.",
                   r"Le trait ondulé, tracé à main levée.",
                   r"La légende « dans l’espace, sans air, la lumière ne passe pas »."],
        "droite": [r"La Lune ne produit pas de lumière : elle renvoie celle du Soleil.",
                   r"La lumière entre dans l’œil : la flèche va de la Lune vers l’œil.",
                   r"Un rayon se trace à la règle, car la lumière va en ligne droite.",
                   r"La lumière traverse le vide de l’espace."],
        "explication": r"""1. **La source** : la Lune n’est pas une source primaire ; le schéma doit partir du Soleil, qui éclaire la Lune (figure).
2. **Le sens et le tracé** : la lumière va de la Lune vers l’œil, jamais de l’œil vers la Lune ; elle se propage en ligne droite, donc le rayon se trace à la règle.
3. **Le vide** : la lumière du Soleil traverse l’espace, où il n’y a pas d’air ; on obtient les quatre corrections.

::: resultat
Traits autour de la Lune : elle renvoie la lumière du Soleil ; flèche partant de l’œil : la flèche va vers l’œil ; trait ondulé : rayon tracé à la règle ; légende sur l’air : la lumière traverse le vide.
:::

::: attention Erreur fréquente
Corriger seulement le sens de la flèche : un bon schéma part du Soleil, passe par la Lune et arrive à l’œil, avec des rayons droits et fléchés.
:::""",
        "figure_corrige": "b5_corrige",
    },
]
_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Sources, voir un objet, ligne droite",
        "intro": "Distinguer une source primaire d’un objet diffusant, décrire le trajet de la lumière jusqu’à l’œil et utiliser sa propagation en ligne droite.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Rayons, faisceaux et matériaux",
        "intro": "Représenter la lumière par un rayon ou un faisceau, classer les matériaux en transparents, translucides et opaques, et corriger les erreurs classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
