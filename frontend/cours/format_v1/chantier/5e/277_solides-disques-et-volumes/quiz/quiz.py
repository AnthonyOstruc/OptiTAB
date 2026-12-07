# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides, disques et volumes » (5e, notion 277).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (prisme couché à bases en trapèze, prisme à base octogonale, empilements, pavé en
perspective, vue de dessus codée, cylindre et son patron, assemblage de carrés, prisme à base triangulaire,
citerne, boîte à chaussures, abri à hérissons).
Vérifications : verif_quiz.py (faces, arêtes et sommets comptés sur les solides, cubes et vues recalculés,
patron testé, aires, volumes et conversions ; égalités des corrigés recalculées ; données absentes des sources).
Parties = sections I à V du cours (cours_272.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_277", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 277,
    "titre": "Solides, disques et volumes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : reconnaître et représenter
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un prisme couché",
        "partie": _P[0],
        "enonce": r"Ce prisme droit est couché (figure). Quelles sont ses bases ?",
        "figure": "a1_enonce",
        "choix": [r"Les deux trapèzes, à l’avant et à l’arrière", r"La face du dessous et la face du dessus",
                  r"Les deux faces penchées", r"La face du dessous et la face avant"],
        "bonne": 0,
        "explication": r"""1. **La définition** : les bases d’un prisme droit sont deux faces superposables et parallèles ; les autres faces, les faces latérales, sont des rectangles (figure).
2. **Chercher** : la face avant et la face arrière sont deux trapèzes superposables et parallèles. Le dessous et le dessus sont parallèles, mais ce sont des rectangles de largeurs différentes : ils ne sont pas superposables.
3. **Conclure** : on obtient pour bases les deux trapèzes, à l’avant et à l’arrière.

::: resultat
Les bases sont les deux trapèzes, à l’avant et à l’arrière.
:::

::: attention Erreur fréquente
Prendre la face du dessous comme base, parce que le prisme est posé dessus : un prisme couché a ses bases à l’avant et à l’arrière.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le prisme de Malo",
        "partie": _P[0],
        "enonce": r"Ce prisme droit a pour bases deux octogones, des polygones à $8$ côtés (figure). Malo affirme : « Il a $10$ faces, $24$ arêtes et $16$ sommets. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **La règle** : un prisme dont la base a $n$ côtés a $n + 2$ faces, $3 \times n$ arêtes et $2 \times n$ sommets (figure).
2. **Ici $n = 8$** : $8 + 2 = 10$ faces ; $3 \times 8 = 24$ arêtes ; $2 \times 8 = 16$ sommets.
3. **Conclure** : on obtient exactement les nombres annoncés par Malo.

::: resultat
Vrai : $10$ faces, $24$ arêtes et $16$ sommets.
:::

::: attention Erreur fréquente
Compter $2 \times 8 = 16$ arêtes en oubliant les $8$ arêtes latérales qui relient les deux bases : chaque base a $8$ arêtes, plus $8$ entre les deux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les cubes",
        "partie": _P[1],
        "enonce": r"Cet empilement est fait de cubes identiques posés sur six cases ; chaque pile descend jusqu’au sol, sans trou (figure). Combien de cubes contient-il ?",
        "figure": "a3_enonce",
        "reponses": ["12"],
        "nature": "nombre",
        "unite": "cubes",
        "acceptees": ["12"],
        "refusees": ["6", "18", "11"],
        "explication": r"""1. **Vue de dessus** : on écrit sur chaque case le nombre de cubes de sa pile : au fond $3$, $3$ et $2$ ; devant $2$, $1$ et $1$ (figure).
2. **Les cubes cachés** : chaque pile descend jusqu’au sol ; on compte aussi les cubes cachés derrière ou sous d’autres cubes.
3. **Additionner** : $3 + 3 + 2 + 2 + 1 + 1 = 12$ ; on obtient $12$ cubes.

::: resultat
L’empilement contient $12$ cubes.
:::

::: attention Erreur fréquente
Ne compter que les cubes visibles sur le dessin : les piles du fond ont des cubes cachés derrière celles de devant.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "La perspective cavalière",
        "partie": _P[1],
        "enonce": r"Le pavé droit de la figure mesure $6$ cm sur $4$ cm sur $3$ cm ; il est dessiné en perspective cavalière. Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"La face avant est dessinée en vraie grandeur.",
            r"Les arêtes cachées sont tracées en pointillés.",
            r"L’arête de $4$ cm est dessinée en vraie grandeur.",
            r"Les fuyantes sont parallèles entre elles.",
            r"Sur le dessin, toutes les faces sont des rectangles.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La face avant** : elle est dessinée en vraie grandeur, avec ses angles droits ; les arêtes cachées sont en pointillés (figure).
2. **Les fuyantes** : les arêtes qui partent vers l’arrière, comme celle de $4$ cm, sont obliques, parallèles entre elles et raccourcies : elles ne sont pas en vraie grandeur.
3. **Les autres faces** : le dessus et le côté droit sont dessinés comme des parallélogrammes ; on obtient trois affirmations justes.

::: resultat
Vraies : la face avant est en vraie grandeur ; les arêtes cachées sont en pointillés ; les fuyantes sont parallèles entre elles.
:::

::: attention Erreur fréquente
Mesurer une fuyante sur le dessin pour trouver la profondeur : elle est raccourcie ; la vraie longueur est donnée dans l’énoncé.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Les vues d’un empilement",
        "partie": _P[1],
        "enonce": r"La vue de dessus codée d’un empilement de cubes donne le nombre de cubes de chaque pile (figure). Associer chaque élément à sa description.",
        "figure": "a5_enonce",
        "gauche": [r"La vue de face", r"La vue de droite", r"Le nombre total de cubes", r"La plus haute pile"],
        "droite": [r"Trois colonnes de $2$, $2$ et $3$ carrés", r"Deux colonnes de $2$ et $3$ carrés", r"$10$ cubes", r"$3$ cubes"],
        "explication": r"""1. **La vue de face** : chaque colonne montre sa pile la plus haute : à gauche, la pile de $2$ cache celle de $1$ ; au milieu, on voit $2$ ; à droite, $3$ (figure).
2. **La vue de droite** : on voit deux colonnes, la rangée de devant (plus haute pile : $2$) et celle du fond (plus haute pile : $3$).
3. **Les cubes** : $1 + 2 + 3 + 2 + 1 + 1 = 10$ ; on obtient $10$ cubes, et la plus haute pile en a $3$.

::: resultat
De face : $2$, $2$ et $3$ carrés ; de droite : $2$ et $3$ carrés ; $10$ cubes ; plus haute pile : $3$ cubes.
:::

::: attention Erreur fréquente
Dessiner la vue de face avec les seules piles de devant ($2$, $1$, $1$) : une pile plus haute au fond dépasse, et on la voit.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : patrons, volumes, contenances
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le patron d’un cylindre",
        "partie": _P[2],
        "enonce": r"Un cylindre de révolution a un rayon de $2{,}8$ cm et une hauteur de $13$ cm (figure). Dans son patron, quelle est la longueur du rectangle, arrondie au dixième ?",
        "figure": "b1_enonce",
        "choix": [r"$17{,}6$ cm", r"$8{,}8$ cm", r"$13$ cm", r"$24{,}6$ cm"],
        "bonne": 0,
        "explication": r"""1. **Le patron** : deux disques de rayon $2{,}8$ cm et un rectangle dont un côté est la hauteur, $13$ cm, et l’autre le tour de la base (figure).
2. **Le tour de la base** : c’est la longueur du cercle, $2 \times \pi \times r = 2 \times \pi \times 2{,}8 = 5{,}6\pi$.
3. **Calculer** : $5{,}6\pi \approx 17{,}6$ ; on obtient un rectangle de $17{,}6$ cm sur $13$ cm.

::: resultat
Le rectangle mesure environ $17{,}6$ cm de long.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ ($\pi \times 2{,}8 \approx 8{,}8$ cm), ou calculer l’aire du disque, $\pi \times 2{,}8^2 \approx 24{,}6$ cm$^2$, qui n’est pas une longueur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le patron de Jules",
        "partie": _P[2],
        "enonce": r"Jules affirme : « Cet assemblage de six carrés identiques est un patron de cube. » (figure)",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Six carrés ne suffisent pas** : il faut aussi que le pliage place les six faces sans chevauchement (figure).
2. **Le bloc de $2 \times 2$** : quatre carrés forment un carré de $2$ sur $2$ ; or, à un sommet du cube, seules trois faces se rejoignent.
3. **Conclure** : au pliage, deux faces arriveraient au même endroit ; on obtient que ce n’est pas un patron de cube.

::: resultat
Faux : un bloc de $2 \times 2$ carrés n’appartient jamais à un patron de cube.
:::

::: attention Erreur fréquente
Croire que tout assemblage de six carrés se plie en cube : il faut replier les faces en pensée pour vérifier.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d’un prisme",
        "partie": _P[3],
        "enonce": r"Ce prisme droit a pour base un triangle de côté $9$ cm et de hauteur relative $5$ cm ; la hauteur du prisme est $12$ cm (figure). Quel est son volume, en cm$^3$ ?",
        "figure": "b3_enonce",
        "reponses": ["270"],
        "nature": "nombre",
        "unite": "cm³",
        "acceptees": ["270"],
        "refusees": ["540", "22,5", "26"],
        "explication": r"""1. **Bases et hauteur** : les bases sont les deux triangles ; la hauteur du prisme est la distance entre eux, $12$ cm (figure).
2. **L’aire de la base** : $\mathcal{B} = \dfrac{9 \times 5}{2} = 22{,}5$ cm$^2$.
3. **Le volume** : $V = \mathcal{B} \times h = 22{,}5 \times 12$ ; on obtient $270$ cm$^3$.

::: resultat
$V = 270$ cm$^3$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ l’aire du triangle : on trouverait $540$ cm$^3$. Et la hauteur du triangle ($5$ cm) n’est pas celle du prisme ($12$ cm).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La contenance d’une citerne",
        "partie": _P[4],
        "enonce": r"Une citerne cylindrique a un rayon de $0{,}6$ m et une hauteur de $1{,}5$ m (figure). Remettre dans l’ordre les étapes pour trouver sa contenance en litres.",
        "figure": "b4_enonce",
        "etapes": [
            r"Calculer l’aire de la base : $\mathcal{B} = \pi \times 0{,}6^2 = 0{,}36\pi \text{ m}^2.$",
            r"Multiplier par la hauteur : $V = 0{,}36\pi \times 1{,}5 = 0{,}54\pi \text{ m}^3.$",
            r"Convertir : $0{,}54\pi \text{ m}^3 \approx 1{,}696 \text{ m}^3 \approx 1\,696 \text{ dm}^3.$",
            r"Conclure avec $1 \text{ dm}^3 = 1 \text{ L}$ : environ $1\,696 \text{ L}.$",
        ],
        "explication": r"""1. **L’aire de la base** : la base est un disque de rayon $0{,}6$ m : $\mathcal{B} = \pi \times 0{,}6^2 = 0{,}36\pi$ m$^2$ (figure).
2. **Le volume** : $V = \mathcal{B} \times h = 0{,}36\pi \times 1{,}5 = 0{,}54\pi$ m$^3$, soit environ $1{,}696$ m$^3$.
3. **La contenance** : $1$ m$^3 = 1\,000$ dm$^3$ et $1$ dm$^3 = 1$ L ; on obtient environ $1\,696$ L.

::: resultat
L’aire de la base, le volume, la conversion en dm$^3$, puis la contenance : environ $1\,696$ L.
:::

::: attention Erreur fréquente
Multiplier par $100$ au lieu de $1\,000$ pour passer des m$^3$ aux dm$^3$ : d’une unité de volume à la suivante, le facteur est $1\,000$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La boîte à chaussures",
        "partie": _P[4],
        "enonce": r"Une boîte à chaussures a la forme d’un pavé droit de $32$ cm sur $18$ cm sur $12{,}5$ cm (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Son volume est $7\,200$ cm$^3$.",
            r"Son volume est $72$ dm$^3$.",
            r"Sa contenance est $7{,}2$ L.",
            r"Sa contenance est $720$ cL.",
            r"Elle peut contenir $8$ L de sable.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le volume** : $V = L \times \ell \times h = 32 \times 18 \times 12{,}5 = 7\,200$ cm$^3$ (figure).
2. **Convertir** : $1$ dm$^3 = 1\,000$ cm$^3$, donc $7\,200$ cm$^3 = 7{,}2$ dm$^3 = 7{,}2$ L ; et $1$ L $= 100$ cL, donc $7{,}2$ L $= 720$ cL.
3. **Comparer** : $7{,}2$ L, c’est moins que $8$ L ; on obtient trois affirmations justes, et la boîte ne peut pas contenir $8$ L de sable.

::: resultat
Vraies : le volume est $7\,200$ cm$^3$ ; la contenance est $7{,}2$ L ; elle est aussi de $720$ cL.
:::

::: attention Erreur fréquente
Diviser par $100$ pour passer des cm$^3$ aux dm$^3$ : on trouverait $72$ dm$^3$, dix fois trop.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et représenter des solides",
        "intro": "Reconnaître un prisme droit et ses bases, compter faces, arêtes et sommets, lire une perspective cavalière et un empilement de cubes.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Patrons, volumes et contenances",
        "intro": "Étudier le patron d’un cylindre ou d’un cube, calculer le volume d’un prisme ou d’un pavé et l’exprimer en litres.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
