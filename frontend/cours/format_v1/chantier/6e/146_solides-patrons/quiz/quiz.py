# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides et patrons » (6e, notion 146).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (solides en perspective cavalière, arêtes cachées calculées, cylindre, patrons de cube
pliés par calcul, patrons de pavé droit à l'échelle).
Vérifications : verif_quiz.py (faces, arêtes et sommets recomptés sur les solides dessinés, arêtes cachées retrouvées
par lancer de rayons, patrons repliés par roulement du cube, aires des patrons recalculées sur les rectangles,
étapes rangées dans tous les ordres, appariements uniques).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_146", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 146,
    "titre": "Solides et patrons",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : les solides, faces, arêtes, sommets
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un solide",
        "partie": _P[0],
        "enonce": r"Quel est le nom de ce solide ?",
        "figure": "a1_enonce",
        "choix": [r"Un prisme droit", r"Une pyramide", r"Un pavé droit", r"Un cylindre"],
        "bonne": 0,
        "explication": r"""1. **Les bases** : le solide a deux faces identiques, des pentagones, placées face à face (figure).
2. **Les autres faces** : elles relient les deux bases ; ce sont des rectangles, dessinés en parallélogrammes à cause de la perspective.
3. **Conclure** : deux bases identiques face à face reliées par des rectangles, c'est un prisme droit. Il n'a pas de pointe (ce n'est pas une pyramide) et toutes ses faces sont planes (ce n'est pas un cylindre).

::: resultat
C'est un prisme droit, à base pentagonale.
:::

::: attention Erreur fréquente
Le confondre avec un pavé droit : un pavé n'a que des faces rectangulaires ; ici, les deux bases sont des pentagones.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Polyèdre ou pas ?",
        "partie": _P[0],
        "enonce": r"Le solide dessiné est un polyèdre.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La définition** : un polyèdre est un solide dont toutes les faces sont planes, comme le cube, le pavé, le prisme ou la pyramide.
2. **Ce solide** : c'est un cylindre ; il a deux disques plats, mais aussi une surface courbe qui les relie (figure).
3. **Conclure** : une surface courbe n'est pas une face plane, et le cylindre peut rouler : ce n'est pas un polyèdre.

::: resultat
Faux : c'est un cylindre ; il a une surface courbe, ce n'est pas un polyèdre.
:::

::: attention Erreur fréquente
Croire que deux faces plates suffisent : pour un polyèdre, il faut que **toutes** les faces soient planes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les arêtes",
        "partie": _P[1],
        "enonce": r"Combien d'arêtes possède cette pyramide, dont la base est un hexagone ($6$ côtés) ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["6", "7"],
        "placeholder": "nombre d'arêtes",
        "explication": r"""1. **Compter par étages** : on compte d'abord les arêtes de la base, puis celles qui montent vers le sommet de la pyramide (figure).
2. **Les deux étages** : la base a $6$ côtés, donc $6$ arêtes ; chaque sommet de la base est relié au sommet de la pyramide, ce qui fait encore $6$ arêtes.
3. **Calculer** : $6 + 6 = 12$ arêtes, en comptant aussi celles dessinées en pointillés.

::: resultat
Cette pyramide a $12$ arêtes.
:::

::: attention Erreur fréquente
Ne compter que la base ($6$) ou oublier les arêtes cachées en pointillés : chaque sommet de la base envoie aussi une arête vers le sommet.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du moins d'arêtes au plus d'arêtes",
        "partie": _P[1],
        "enonce": r"Ranger ces solides du plus petit au plus grand nombre d'arêtes.",
        "etapes": [
            r"La pyramide à base triangulaire.",
            r"La pyramide à base carrée.",
            r"Le prisme droit à base triangulaire.",
            r"La pyramide à base pentagonale.",
            r"Le cube.",
        ],
        "explication": r"""1. **Les pyramides** : autant d'arêtes à la base que de côtés, et autant qui montent au sommet : base triangulaire $3 + 3 = 6$, base carrée $4 + 4 = 8$, base pentagonale $5 + 5 = 10$ (figure).
2. **Le prisme et le cube** : le prisme droit à base triangulaire a $3$ arêtes sur chaque base et $3$ qui les relient, $3 + 3 + 3 = 9$ ; le cube en a $4 + 4 + 4 = 12$.
3. **Ranger** : $6 < 8 < 9 < 10 < 12$.

::: resultat
Pyramide à base triangulaire ($6$), pyramide à base carrée ($8$), prisme droit à base triangulaire ($9$), pyramide à base pentagonale ($10$), cube ($12$).
:::

::: attention Erreur fréquente
Ranger d'après le nombre de côtés de la base : le prisme à base triangulaire a deux bases, il a plus d'arêtes que la pyramide à base carrée.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un prisme à base octogonale",
        "partie": _P[1],
        "enonce": r"Ce prisme droit a pour bases deux octogones, des polygones à $8$ côtés. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"Il a $10$ faces.", r"Il a $16$ sommets.", r"Il a $16$ arêtes.", r"Il a $24$ arêtes.", r"Il a $9$ faces."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les faces** : $2$ bases, et une face rectangulaire pour chaque côté de la base : $2 + 8 = 10$ faces (figure).
2. **Les sommets** : $8$ sommets sur chaque base : $8 + 8 = 16$ sommets.
3. **Les arêtes, par étages** : $8$ sur la base de devant, $8$ sur celle du fond, $8$ qui les relient : $8 + 8 + 8 = 24$ arêtes. Contrôle : $10 + 16 - 24 = 2$.

::: resultat
Justes : il a $10$ faces ; il a $16$ sommets ; il a $24$ arêtes.
:::

::: attention Erreur fréquente
Oublier les $8$ arêtes qui relient les deux bases et ne trouver que $16$ arêtes.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : patrons du cube et du pavé droit
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La face opposée",
        "partie": _P[2],
        "enonce": r"On plie ce patron pour fabriquer un cube. Quelle face sera opposée à la face $Q$ ?",
        "figure": "b1_enonce",
        "choix": [r"La face $S$", r"La face $R$", r"La face $U$", r"La face $P$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : deux carrés séparés par un seul carré, sur une même ligne ou une même colonne, deviennent des faces opposées (figure).
2. **La ligne de quatre** : $P$, $Q$, $R$ et $S$ forment une bande qui fait le tour du cube ; entre $Q$ et $S$, il y a un seul carré, $R$.
3. **Les autres faces** : $P$, $R$ et $U$ touchent $Q$ par un côté ; en pliant, elles deviennent des faces voisines de $Q$.

::: resultat
La face opposée à $Q$ est la face $S$.
:::

::: attention Erreur fréquente
Choisir une face qui touche $Q$ par un côté, comme $U$ : en pliant, elle devient une face voisine de $Q$, pas la face opposée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une boîte sans couvercle",
        "partie": _P[3],
        "enonce": r"Le patron d'une boîte en forme de pavé droit, **sans couvercle**, est formé de $5$ rectangles.",
        "reponse": True,
        "explication": r"""1. **Le pavé complet** : un pavé droit a $6$ faces rectangulaires, égales deux à deux.
2. **Sans couvercle** : la boîte n'a pas de dessus ; il reste le fond et les $4$ côtés (figure).
3. **Conclure** : le patron est formé de $6 - 1 = 5$ rectangles.

::: resultat
Vrai : le patron d'une boîte sans couvercle est formé de $5$ rectangles.
:::

::: attention Erreur fréquente
Dessiner les $6$ faces par habitude : sans couvercle, la face du dessus disparaît.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'aire d'un patron",
        "partie": _P[3],
        "enonce": r"Quelle est l'aire d'un patron de ce pavé droit de $11\ \text{cm}$ de long, $7\ \text{cm}$ de large et $3\ \text{cm}$ de haut ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["262"],
        "acceptees": ["262"],
        "refusees": ["131", "231"],
        "placeholder": "aire",
        "unite": "cm²",
        "explication": r"""1. **Les faces** : $2$ faces de $11 \times 3 = 33\ \text{cm}^2$ (devant et derrière), $2$ de $7 \times 3 = 21\ \text{cm}^2$ (les côtés) et $2$ de $11 \times 7 = 77\ \text{cm}^2$ (dessus et dessous) (figure).
2. **Les doubler** : $2 \times 33 = 66$, $2 \times 21 = 42$ et $2 \times 77 = 154$.
3. **Additionner** : $66 + 42 + 154 = 262$.

::: resultat
L'aire du patron est $262\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Ne compter chaque sorte de face qu'une fois ($33 + 21 + 77 = 131$) : les faces d'un pavé vont par deux.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Patron de cube ou pas ?",
        "partie": _P[2],
        "enonce": r"Chaque figure est formée de $6$ carrés identiques. Associer chaque figure à ce que l'on peut en dire.",
        "figure": "b4_enonce",
        "gauche": [r"La figure 1", r"La figure 2", r"La figure 3", r"La figure 4"],
        "droite": [r"Pas un patron : elle contient un bloc de $4$ carrés",
                   r"Un patron de cube",
                   r"Pas un patron, bien qu'elle n'ait ni bloc de $4$ carrés ni $5$ carrés alignés",
                   r"Pas un patron : $5$ carrés sont alignés"],
        "explication": r"""1. **Les deux tests rapides** : un bloc de $2 \times 2$ carrés ou $5$ carrés alignés empêchent de fermer un cube ; la figure 1 a un bloc de $4$ carrés, la figure 4 a $5$ carrés alignés (figure).
2. **Plier en pensée la figure 3** : la bande de $4$ carrés fait le tour du cube ; le carré posé dessus devient le dessus, et le suivant se rabat contre le dernier carré de la bande : deux carrés au même endroit, et le dessous manque.
3. **La figure 2** : en pliant, chaque carré trouve sa place, sans trou ni superposition : c'est un patron de cube.

::: resultat
Figure 1 : bloc de $4$ carrés ; figure 2 : patron de cube ; figure 3 : pas un patron, sans bloc ni $5$ carrés alignés ; figure 4 : $5$ carrés alignés.
:::

::: attention Erreur fréquente
Croire qu'une figure sans bloc de $4$ carrés ni $5$ carrés alignés est forcément un patron : il faut encore plier en pensée.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le patron en croix",
        "partie": _P[3],
        "enonce": r"On dessine le patron en croix d'un pavé droit de $7\ \text{cm}$ de long, $4\ \text{cm}$ de large et $3\ \text{cm}$ de haut : une bande de quatre faces de $3\ \text{cm}$ de haut, avec le dessus et le dessous accolés à la face de devant (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"La bande mesure $22\ \text{cm}$ de long.",
                  r"Le patron mesure $11\ \text{cm}$ de haut.",
                  r"L'aire du patron est $122\ \text{cm}^2$.",
                  r"L'aire du patron est $61\ \text{cm}^2$.",
                  r"Le dessus mesure $7\ \text{cm}$ sur $3\ \text{cm}$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La bande** : elle fait le tour du pavé : $4 + 7 + 4 + 7 = 22\ \text{cm}$ de long, sur $3\ \text{cm}$ de haut (figure).
2. **La hauteur du patron** : le dessus et le dessous mesurent $7\ \text{cm}$ sur $4\ \text{cm}$ ; accolés à la face de devant, ils ajoutent $4\ \text{cm}$ en haut et $4\ \text{cm}$ en bas : $4 + 3 + 4 = 11\ \text{cm}$.
3. **L'aire** : $7 \times 3 = 21$, $4 \times 3 = 12$ et $7 \times 4 = 28$, chacune deux fois : $2 \times (21 + 12 + 28) = 2 \times 61 = 122\ \text{cm}^2$.

::: resultat
Justes : la bande mesure $22\ \text{cm}$ de long ; le patron mesure $11\ \text{cm}$ de haut ; son aire est $122\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Donner au dessus la hauteur de la bande ($7\ \text{cm}$ sur $3\ \text{cm}$) : le dessus mesure la longueur sur la largeur, $7\ \text{cm}$ sur $4\ \text{cm}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les solides, leurs faces, arêtes et sommets",
        "intro": "Reconnaître les solides usuels, distinguer les polyèdres, compter les faces, les arêtes et les sommets d'un solide dessiné en perspective.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Patrons du cube et du pavé droit",
        "intro": "Reconnaître un patron de cube, trouver les faces opposées, décrire et calculer l'aire d'un patron de pavé droit.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
