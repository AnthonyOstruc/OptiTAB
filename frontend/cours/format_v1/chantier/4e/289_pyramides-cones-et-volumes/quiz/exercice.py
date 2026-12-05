# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Pyramides, cônes et volumes » (4e, notion 289).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Les chocolats de Noé : chocolat-pyramide (pyramide régulière à base carrée de 2 cm, hauteur 3,6 cm, volume
4,8 cm³) ; chocolat-cône de sommet K, centre de base H, R sur le cercle de base (HR = 1,2 cm, KR = 3,7 cm,
KH = 3,5 cm, volume 1,68π ≈ 5,28 cm³) ; boîte en pavé droit 12 × 8 × 4 cm (384 cm³) ; 0,6 L de chocolat
fondu → 125 chocolats-pyramides ; repère d'origine Q, base du chocolat entre les abscisses 4 et 6 et les
ordonnées 2 et 4 → sommet (5 ; 3 ; 3,6).
Les sept parties du cours dans l'ordre : I, II, III, IV, V, V, VI, VII.
"""
PARTIES = [
    "Rappels : pavé droit, prisme droit et cylindre",
    "La pyramide",
    "Le cône de révolution",
    "Représenter une pyramide ou un cône",
    "Volume d'une pyramide et d'un cône",
    "Unités de volume et contenances",
    "Se repérer dans un pavé droit",
]
_RAP, _PYR, _CONE, _REPR, _VOL, _UNI, _REP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les chocolats de Noé",
    "intro": "Une épreuve en 8 questions : pavé droit, pyramide, cône, patrons, volumes, contenances et repérage, autour d'une même situation.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Noé est chocolatier. Il fabrique deux sortes de chocolats, dessinés ci-dessous en perspective cavalière :

- le **chocolat-pyramide**, une pyramide régulière à base carrée de $2$ cm de côté et de hauteur $3{,}6$ cm ;
- le **chocolat-cône**, un cône de révolution de sommet $K$ ; $H$ est le centre de sa base et $R$ un point du cercle de base, avec $HR = 1{,}2$ cm et $KR = 3{,}7$ cm.

Il les range dans une boîte en forme de pavé droit de $12$ cm de long, $8$ cm de large et $4$ cm de haut.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le volume de la boîte",
            "partie": _RAP,
            "enonce": r"Quel est le volume de la boîte ?",
            "choix": [r"$384$ cm³", r"$128$ cm³", r"$96$ cm³", r"$24$ cm³"],
            "bonne": 0,
            "explication": r"""1. **Reconnaître le solide** : la boîte est un pavé droit de $12$ cm, $8$ cm et $4$ cm (figure).
2. **Écrire la formule** : $V = L \times \ell \times h$.
3. **Calculer** : $V = 12 \times 8 \times 4 = 384$ cm³.

::: resultat
Le volume de la boîte est $384$ cm³.
:::

::: attention Erreur fréquente
Diviser par $3$ ($128$ cm³) : le tiers sert pour la pyramide et le cône, pas pour le pavé droit.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une pyramide régulière",
            "partie": _PYR,
            "enonce": r"Les quatre faces latérales du chocolat-pyramide sont des triangles isocèles superposables.",
            "reponse": True,
            "explication": r"""1. **Lire l'énoncé** : le chocolat est une pyramide **régulière** ; sa base est un carré et le pied de sa hauteur est le centre de ce carré (figure).
2. **En déduire les arêtes** : le sommet est à la même distance des quatre sommets du carré ; les quatre arêtes latérales ont donc la même longueur.
3. **Conclure** : chaque face latérale a deux côtés égaux (deux arêtes latérales) et un côté de $2$ cm ; les quatre triangles sont isocèles et superposables.

::: resultat
Vrai : les quatre faces latérales sont des triangles isocèles superposables.
:::

::: attention Erreur fréquente
Les croire équilatérales : les arêtes latérales ne mesurent pas $2$ cm comme les côtés de la base, elles sont bien plus longues.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La hauteur du cône",
            "partie": _CONE,
            "enonce": r"Calculer la hauteur $KH$ du chocolat-cône.",
            "nature": "nombre",
            "reponses": ["3,5"],
            "acceptees": ["3,5", "3.5", "7/2"],
            "refusees": ["2,5", "4,9", "3,89", "12,25"],
            "unite": "cm",
            "placeholder": "une longueur en cm",
            "explication": r"""1. **Repérer le triangle rectangle** : la hauteur $[KH]$ est perpendiculaire à la base, donc $KHR$ est rectangle en $H$ ; son hypoténuse est la génératrice $[KR]$ (figure).
2. **Appliquer le théorème de Pythagore** : $KH^2 = KR^2 - HR^2$, soit $KH^2 = 3{,}7^2 - 1{,}2^2$, soit $KH^2 = 13{,}69 - 1{,}44 = 12{,}25$.
3. **Prendre la racine carrée** : $KH = \sqrt{12{,}25} = 3{,}5$ cm.

::: resultat
La hauteur du chocolat-cône est $KH = 3{,}5$ cm.
:::

::: attention Erreur fréquente
Calculer $3{,}7 - 1{,}2 = 2{,}5$ cm : on soustrait les **carrés** des longueurs, puis on prend la racine carrée.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Les patrons des chocolats",
            "partie": _REPR,
            "enonce": r"Pour envelopper chaque chocolat dans du papier doré, Noé découpe un patron de chaque chocolat. Cocher les affirmations vraies.",
            "choix": [
                r"Le patron du chocolat-pyramide comporte un carré et quatre triangles.",
                r"Ce patron est formé de cinq morceaux séparés, à découper un par un.",
                r"Le patron du chocolat-cône comporte deux disques.",
                r"Dans le patron du chocolat-cône, la portion de disque a pour rayon la génératrice, soit $3{,}7$ cm.",
                r"Dans ce patron, l'arc de la portion de disque a la même longueur que le périmètre de la base du cône.",
            ],
            "bonnes": [0, 3, 4],
            "explication": r"""1. **Patron de la pyramide** : la base carrée et quatre faces latérales triangulaires, chacune accolée à un côté du carré (figure).
2. **Un seul morceau** : un patron est une figure plane d'un seul tenant ; on la plie, on ne recolle pas des pièces séparées.
3. **Patron du cône** : un disque de rayon $1{,}2$ cm (la base) et une portion de disque de rayon $3{,}7$ cm, la génératrice ; son arc s'enroule exactement sur le cercle de base.

::: resultat
Vraies : le carré et les quatre triangles ; la portion de disque de rayon $3{,}7$ cm ; l'arc de même longueur que le périmètre de la base.
:::

::: attention Erreur fréquente
Dessiner deux disques pour le cône : la surface latérale se déroule en une **portion** de disque, pas en un disque entier.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le volume du chocolat-pyramide",
            "partie": _VOL,
            "enonce": r"Calculer le volume d'un chocolat-pyramide.",
            "nature": "nombre",
            "reponses": ["4,8"],
            "acceptees": ["4,8", "4.8", "24/5"],
            "refusees": ["14,4", "2,4", "9,6", "7,2"],
            "unite": "cm³",
            "placeholder": "un volume en cm³",
            "explication": r"""1. **Calculer l'aire de la base** : $\mathcal{B} = 2 \times 2 = 4$ cm² (figure).
2. **Écrire la formule** : $V = \dfrac{\mathcal{B} \times h}{3}$.
3. **Calculer** : $V = \dfrac{4 \times 3{,}6}{3} = \dfrac{14{,}4}{3} = 4{,}8$ cm³.

::: resultat
Un chocolat-pyramide a un volume de $4{,}8$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $3$ ($14{,}4$ cm³) : c'est le volume du pavé droit de même base et de même hauteur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le volume du chocolat-cône",
            "partie": _VOL,
            "enonce": r"Quel est le volume d'un chocolat-cône, arrondi au centième ?",
            "choix": [r"$5{,}28$ cm³", r"$15{,}83$ cm³", r"$21{,}11$ cm³", r"$5{,}58$ cm³"],
            "bonne": 0,
            "explication": r"""1. **Rassembler les données** : rayon $HR = 1{,}2$ cm et hauteur $KH = 3{,}5$ cm, trouvée à la question 3 (figure).
2. **Écrire la formule** : $V = \dfrac{\pi \times r^2 \times h}{3}$.
3. **Calculer** : $V = \dfrac{\pi \times 1{,}2^2 \times 3{,}5}{3}$, soit $V = 1{,}68\pi \approx 5{,}28$ cm³.

::: resultat
Un chocolat-cône a un volume d'environ $5{,}28$ cm³.
:::

::: attention Erreur fréquente
Mettre la génératrice $3{,}7$ cm à la place de la hauteur (environ $5{,}58$ cm³) : la formule utilise la hauteur $[KH]$, perpendiculaire à la base.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Le chocolat fondu",
            "partie": _UNI,
            "enonce": r"Noé fait fondre $0{,}6$ L de chocolat. Ranger dans l'ordre les étapes du calcul du nombre de chocolats-pyramides qu'il peut mouler.",
            "etapes": [
                r"Convertir : $0{,}6$ L $= 0{,}6$ dm³ $= 600$ cm³.",
                r"Rappeler le volume d'un chocolat-pyramide : $4{,}8$ cm³.",
                r"Diviser : $600 \div 4{,}8 = 125$.",
                r"Conclure : Noé peut mouler $125$ chocolats-pyramides.",
            ],
            "explication": r"""1. **La même unité d'abord** : $1$ L $= 1$ dm³ $= 1\,000$ cm³, donc $0{,}6$ L $= 600$ cm³ (figure).
2. **Le volume d'un chocolat** : $4{,}8$ cm³, calculé à la question 5.
3. **Diviser** : $600 \div 4{,}8 = 125$ ; on vérifie que $125 \times 4{,}8 = 600$.

::: resultat
Noé peut mouler $125$ chocolats-pyramides.
:::

::: attention Erreur fréquente
Écrire $0{,}6$ L $= 60$ cm³ : de L (ou dm³) à cm³, on multiplie par $1\,000$, pas par $100$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le sommet dans la boîte",
            "partie": _REP,
            "enonce": r"Noé munit la boîte d'un repère d'origine $Q$, un coin du fond (figure) ; l'unité est le centimètre. Un chocolat-pyramide est posé au fond : sa base est le carré dont les sommets ont pour abscisses $4$ et $6$, et pour ordonnées $2$ et $4$. Quelles sont les coordonnées du sommet de ce chocolat ?",
            "figure": "x8",
            "choix": [r"$(5\ ;\ 3\ ;\ 3{,}6)$", r"$(6\ ;\ 4\ ;\ 3{,}6)$", r"$(5\ ;\ 3\ ;\ 4)$", r"$(3\ ;\ 5\ ;\ 3{,}6)$"],
            "bonne": 0,
            "explication": r"""1. **Trouver le pied de la hauteur** : la pyramide est régulière, le pied de sa hauteur est le centre du carré de base ; abscisse $5$, milieu de $4$ et $6$ ; ordonnée $3$, milieu de $2$ et $4$ (figure).
2. **Monter de la hauteur** : le sommet est à la verticale de ce centre, à $3{,}6$ cm du fond ; son altitude est $3{,}6$.
3. **Écrire dans l'ordre** : abscisse, puis ordonnée, puis altitude.

::: resultat
Le sommet du chocolat a pour coordonnées $(5\ ;\ 3\ ;\ 3{,}6)$.
:::

::: attention Erreur fréquente
Prendre la hauteur de la boîte ($4$) comme altitude : le sommet du chocolat est à $3{,}6$ cm du fond, sous le couvercle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
