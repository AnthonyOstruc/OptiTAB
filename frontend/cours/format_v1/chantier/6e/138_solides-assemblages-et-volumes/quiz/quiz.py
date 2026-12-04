# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides, assemblages et volumes » (6e, notion 138).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (solides en perspective cavalière, fuyantes à 45° de coefficient 0,5 ; faces vues et
arêtes cachées calculées à partir de la direction de projection, arêtes cachées en pointillés ; assemblages de cubes
dessinés de l'arrière vers l'avant ; vues de dessus codées et vues de face ; pavés quadrillés en cubes de 1 cm ;
tableaux des calculs).
Vérifications : verif_quiz.py (faces, arêtes, sommets recomptés sur les solides des figures, relation d'Euler, arêtes
cachées recalculées ; cubes, vues et hauteurs des piles recalculés ; volumes et contenances en fractions exactes).
Unités écrites dans les formules ($90\ \text{cm}^3$) : l'unité ne passe jamais seule à la ligne.
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_138", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 138,
    "titre": "Solides, assemblages et volumes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solides et assemblages
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un solide",
        "partie": _P[0],
        "enonce": r"Un solide a une seule base, un hexagone, et six faces triangulaires qui se rejoignent en un même point. Quel est ce solide ?",
        "choix": [r"Une pyramide", r"Un prisme droit", r"Un cône", r"Un pavé droit"],
        "bonne": 0,
        "explication": r"""1. **Une seule base** : la base est un hexagone ; il n'y a pas de deuxième base face à elle (figure).
2. **Des faces triangulaires** : les six faces latérales sont des triangles qui se rejoignent au sommet principal.
3. **Conclure** : une base et une pointe, uniquement des faces planes : c'est une pyramide, ici à base hexagonale.

::: resultat
Ce solide est une pyramide à base hexagonale.
:::

::: attention Erreur fréquente
Répondre « prisme droit » : un prisme a deux bases identiques face à face, reliées par des rectangles.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compter faces, arêtes, sommets",
        "partie": _P[0],
        "enonce": r"Un prisme droit à base pentagonale a $6$ faces, $10$ arêtes et $6$ sommets.",
        "reponse": False,
        "explication": r"""1. **Les faces** : $2$ bases pentagonales et $5$ faces rectangulaires, soit $2 + 5 = 7$ faces (figure).
2. **Étage par étage** : arêtes $5 + 5 + 5 = 15$ (base avant, base arrière, arêtes qui les relient) ; sommets $5 + 5 = 10$.
3. **Repérer l'erreur** : $6$ faces, $10$ arêtes et $6$ sommets, ce sont les nombres d'une pyramide à base pentagonale.

::: resultat
Faux : le prisme droit à base pentagonale a $7$ faces, $15$ arêtes et $10$ sommets.
:::

::: attention Erreur fréquente
Compter comme pour une pyramide, avec une seule base : le prisme a deux bases.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les cubes",
        "partie": _P[1],
        "enonce": r"Cet assemblage est formé de cubes identiques ; chaque pile est posée sur la table, sans trou, et la rangée avant est en bas du dessin (figure). Combien de cubes contient-il ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["8", "5", "9", "10"],
        "placeholder": "nombre de cubes",
        "explication": r"""1. **Coder la vue de dessus** : on écrit la hauteur de chaque pile ; rangée avant $1$, $2$, $1$, $1$ ; rangée arrière $2$, $3$, $2$, $2$ (figure).
2. **Par piles** : $1 + 2 + 1 + 1 + 2 + 3 + 2 + 2 = 14$.
3. **Par étages, pour vérifier** : $8$ cubes au premier étage, $5$ au deuxième, $1$ au troisième ; $8 + 5 + 1 = 14$.

::: resultat
L'assemblage contient $14$ cubes.
:::

::: attention Erreur fréquente
Compter seulement les cubes que l'on voit : ceux du bas des piles et ceux de l'arrière sont cachés, mais ils existent.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Prismes et pyramides",
        "partie": _P[0],
        "enonce": r"Associer chaque solide à ses nombres de faces, d'arêtes et de sommets.",
        "gauche": [
            r"Une pyramide à base pentagonale",
            r"Une pyramide à base hexagonale",
            r"Un prisme droit à base hexagonale",
            r"Un prisme droit à base pentagonale",
        ],
        "droite": [
            r"$6$ faces, $10$ arêtes, $6$ sommets",
            r"$7$ faces, $12$ arêtes, $7$ sommets",
            r"$8$ faces, $18$ arêtes, $12$ sommets",
            r"$7$ faces, $15$ arêtes, $10$ sommets",
        ],
        "explication": r"""1. **Les pyramides, étage par étage** : base pentagonale : $1 + 5 = 6$ faces, $5 + 5 = 10$ arêtes, $5 + 1 = 6$ sommets ; base hexagonale : $7$ faces, $12$ arêtes, $7$ sommets (figure).
2. **Les prismes** : base hexagonale : $2 + 6 = 8$ faces, $6 + 6 + 6 = 18$ arêtes, $6 + 6 = 12$ sommets ; base pentagonale : $7$ faces, $15$ arêtes, $10$ sommets.
3. **Départager** : deux solides ont $7$ faces ; ce sont les arêtes et les sommets qui les distinguent.

::: resultat
Pyramide pentagonale : $6$, $10$, $6$ ; pyramide hexagonale : $7$, $12$, $7$ ; prisme hexagonal : $8$, $18$, $12$ ; prisme pentagonal : $7$, $15$, $10$.
:::

::: attention Erreur fréquente
Associer seulement par le nombre de faces : la pyramide à base hexagonale et le prisme à base pentagonale ont tous deux $7$ faces.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les vues d'un assemblage",
        "partie": _P[1],
        "enonce": r"Voici un assemblage de cubes identiques ; chaque pile est posée sur la table, sans trou, et la rangée avant est en bas du dessin (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"L'assemblage compte $10$ cubes",
            r"La vue de dessus compte $5$ carrés",
            r"La vue de face compte $7$ carrés",
            r"La vue de face compte $10$ carrés",
            r"La vue de dessus suffit pour connaître le nombre de cubes",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Par piles** : rangée avant $1$ et $2$ (rien à droite) ; rangée arrière $3$, $2$ et $2$ ; $1 + 2 + 3 + 2 + 2 = 10$ cubes (figure).
2. **Vue de dessus** : un carré par pile, soit $5$ carrés ; elle ne montre pas les hauteurs.
3. **Vue de face** : pour chaque colonne, la pile la plus haute : $3$, $2$ et $2$, soit $7$ carrés.

::: resultat
Justes : l'assemblage compte $10$ cubes ; la vue de dessus compte $5$ carrés ; la vue de face compte $7$ carrés.
:::

::: attention Erreur fréquente
Croire que la vue de face montre tous les cubes : les piles de l'arrière sont cachées en partie par celles de l'avant.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : volumes et contenances
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Volume d'un pavé droit",
        "partie": _P[2],
        "enonce": r"Un pavé droit mesure $9\ \text{cm}$ de long, $2\ \text{cm}$ de large et $5\ \text{cm}$ de haut. Quel est son volume ?",
        "choix": [r"$90\ \text{cm}^3$", r"$16\ \text{cm}^3$", r"$90\ \text{cm}^2$", r"$45\ \text{cm}^3$"],
        "bonne": 0,
        "explication": r"""1. **Une couche** : $9 \times 2 = 18$ cubes de $1\ \text{cm}^3$ (figure).
2. **Les couches** : il y a $5$ couches, donc $18 \times 5 = 90$ cubes.
3. **La formule** : $V = L \times \ell \times h = 9 \times 2 \times 5 = 90\ \text{cm}^3$.

::: resultat
Le volume du pavé droit est $90\ \text{cm}^3$.
:::

::: attention Erreur fréquente
Additionner les longueurs ($9 + 2 + 5 = 16$), oublier une dimension ($9 \times 5 = 45$) ou écrire $\text{cm}^2$ : un volume s'écrit en $\text{cm}^3$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Volume d'un cube",
        "partie": _P[2],
        "enonce": r"Un cube de $6\ \text{cm}$ d'arête a un volume de $216\ \text{cm}^3$.",
        "reponse": True,
        "explication": r"""1. **La formule du cube** : $V = a \times a \times a$ (figure).
2. **Calculer** : $6 \times 6 = 36$, puis $36 \times 6 = 216$.
3. **Interpréter** : une couche de $36$ cubes de $1\ \text{cm}^3$, et $6$ couches.

::: resultat
Vrai : le volume du cube est $216\ \text{cm}^3$.
:::

::: attention Erreur fréquente
S'arrêter à $6 \times 6 = 36$ : c'est l'aire d'une face, en $\text{cm}^2$, pas le volume.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter par couches",
        "partie": _P[2],
        "enonce": r"Un pavé droit est formé de cubes de $1\ \text{cm}$ d'arête : $6$ cubes en longueur, $4$ en largeur et $3$ en hauteur (figure). Quel est son volume, en $\text{cm}^3$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["72"],
        "acceptees": ["72"],
        "refusees": ["13", "24", "18", "36"],
        "placeholder": "nombre de cm³",
        "explication": r"""1. **Une couche** : $6$ rangées de $4$ cubes, soit $6 \times 4 = 24$ cubes (figure).
2. **Les couches** : $3$ couches, donc $24 \times 3 = 72$ cubes.
3. **Le volume** : chaque cube vaut $1\ \text{cm}^3$, donc $72\ \text{cm}^3$ ; contrôle : $6 \times 4 \times 3 = 72$.

::: resultat
Le volume du pavé droit est $72\ \text{cm}^3$.
:::

::: attention Erreur fréquente
Compter seulement les cubes visibles sur le dessin, ou s'arrêter à une seule couche ($24$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des contenances",
        "partie": _P[3],
        "enonce": r"Ranger ces contenances de la plus petite à la plus grande.",
        "etapes": [
            r"$14\ \text{dL}$",
            r"$150\ \text{cL}$",
            r"$1\,550\ \text{mL}$",
            r"$1{,}6\ \text{L}$",
            r"$1\,700\ \text{mL}$",
        ],
        "explication": r"""1. **Tout en mL** : $1\ \text{L} = 1\,000\ \text{mL}$, $1\ \text{dL} = 100\ \text{mL}$ et $1\ \text{cL} = 10\ \text{mL}$ (figure).
2. **Convertir** : $14\ \text{dL} = 1\,400\ \text{mL}$ ; $150\ \text{cL} = 1\,500\ \text{mL}$ ; $1{,}6\ \text{L} = 1\,600\ \text{mL}$.
3. **Ranger** : $1\,400 < 1\,500 < 1\,550 < 1\,600 < 1\,700$ (en mL).

::: resultat
$14\ \text{dL}$, $150\ \text{cL}$, $1\,550\ \text{mL}$, $1{,}6\ \text{L}$, $1\,700\ \text{mL}$.
:::

::: attention Erreur fréquente
Comparer les nombres sans convertir : $1{,}6$ paraît le plus petit, alors que $1{,}6\ \text{L}$ vaut $1\,600\ \text{mL}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Volume et litres",
        "partie": _P[3],
        "enonce": r"Un vase a la forme d'un pavé droit ; à l'intérieur, il mesure $10\ \text{cm}$ de long, $10\ \text{cm}$ de large et $25\ \text{cm}$ de haut (figure). Un cube de $10\ \text{cm}$ d'arête a une contenance de $1\ \text{L}$. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Son volume intérieur est $2\,500\ \text{cm}^3$",
            r"Il peut contenir $2{,}5\ \text{L}$",
            r"On peut y verser $3$ bouteilles de $75\ \text{cL}$ sans le faire déborder",
            r"Il peut contenir $25\ \text{L}$",
            r"Son volume intérieur est $45\ \text{cm}^3$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le volume** : $10 \times 10 \times 25 = 2\,500\ \text{cm}^3$ (figure).
2. **En litres** : un cube de $10\ \text{cm}$ d'arête, c'est $10 \times 10 \times 10 = 1\,000\ \text{cm}^3$ et $1\ \text{L}$ ; le vase en contient deux et demi, soit $2{,}5\ \text{L}$.
3. **Les bouteilles** : $3 \times 75 = 225\ \text{cL} = 2{,}25\ \text{L}$, moins que $2{,}5\ \text{L}$ : cela ne déborde pas.

::: resultat
Justes : son volume intérieur est $2\,500\ \text{cm}^3$ ; il peut contenir $2{,}5\ \text{L}$ ; on peut y verser $3$ bouteilles de $75\ \text{cL}$ sans le faire déborder.
:::

::: attention Erreur fréquente
Additionner les dimensions ($10 + 10 + 25 = 45$), ou diviser par $100$ au lieu de $1\,000$ et trouver $25\ \text{L}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides et assemblages",
        "intro": "Reconnaître et décrire les solides, compter faces, arêtes et sommets, compter les cubes d'un assemblage et lire ses vues.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Volumes et contenances",
        "intro": "Volume d'un pavé droit et d'un cube, comptage par couches, contenances en L, dL, cL et mL.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
