# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Solides, assemblages et volumes » (6e, notion 138).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour de la maquette d'une ville : citerne en
cylindre, tour et mur de cubes de même volume, immeuble de cubes (nombre de cubes puis vue de face), contenances
égales, socle en pavé droit, carafe et verres, deux assemblages de même vue de face.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Reconnaître et décrire les solides",
    "Assemblages de cubes",
    "Volumes",
    "Volumes et contenances",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la maquette de la ville",
    "intro": "Une épreuve en 8 questions autour de la maquette d'une ville : solides, assemblages de cubes et leurs vues, volumes et contenances.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Au club de maquettes, on construit une petite ville avec des solides, des cubes de $1\ \text{cm}$ d'arête, des boîtes et des récipients.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le cylindre",
            "partie": _I,
            "enonce": r"La citerne de la maquette a la forme d'un cylindre. Quelle phrase décrit ce solide ?",
            "choix": [
                r"Il a deux bases en forme de disque et une surface courbe",
                r"Il a une base en forme de disque et une pointe",
                r"Il a six faces planes",
                r"Il n'a qu'une surface courbe, sans aucune base",
            ],
            "bonne": 0,
            "explication": r"""1. **Les bases** : le dessus et le dessous de la citerne sont deux disques identiques et parallèles (figure).
2. **Le tour** : entre les deux bases, une surface courbe, qui n'est pas plane.
3. **Écarter les autres** : une base et une pointe, c'est un cône ; six faces planes, c'est un pavé droit ; sans aucune base, c'est une boule.

::: resultat
Le cylindre a deux bases en forme de disque et une surface courbe.
:::

::: attention Erreur fréquente
Confondre le cylindre et le cône : le cône n'a qu'une base et se termine par une pointe.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Même volume, formes différentes",
            "partie": _III,
            "enonce": r"La tour $P$ a $3$ étages de $2 \times 2$ cubes. Le mur $Q$ a une seule rangée de $6$ cubes de long sur $2$ cubes de haut. La tour et le mur ont le même volume.",
            "reponse": True,
            "explication": r"""1. **La tour** : $2 \times 2 = 4$ cubes par étage, $3$ étages : $4 \times 3 = 12$ cubes (figure).
2. **Le mur** : $6$ cubes par rangée, $2$ rangées l'une sur l'autre : $6 \times 2 = 12$ cubes.
3. **Comparer** : même unité (le cube de $1\ \text{cm}$ d'arête), même nombre de cubes, donc même volume, $12\ \text{cm}^3$.

::: resultat
Vrai : la tour et le mur ont le même volume, $12\ \text{cm}^3$, avec des formes différentes.
:::

::: attention Erreur fréquente
Croire que la tour, plus haute, a un plus grand volume : on compte les cubes, la hauteur ne suffit pas.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'immeuble de cubes",
            "partie": _II,
            "enonce": r"L'immeuble de la maquette est un assemblage de cubes ; chaque pile est posée sur la table, sans trou, et la rangée avant est en bas du dessin (figure). Combien de cubes contient-il ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["15"],
            "acceptees": ["15"],
            "refusees": ["9", "3", "7", "6"],
            "placeholder": "nombre de cubes",
            "explication": r"""1. **Coder la vue de dessus** : rangée avant $1$, $1$, $1$ ; rangée du milieu $2$, $2$, $1$ ; rangée arrière $3$, $2$, $2$ (figure).
2. **Par piles** : $3 + 5 + 7 = 15$.
3. **Par étages, pour vérifier** : $9$ cubes au premier étage, $5$ au deuxième, $1$ au troisième ; $9 + 5 + 1 = 15$.

::: resultat
L'immeuble contient $15$ cubes.
:::

::: attention Erreur fréquente
Compter seulement les cases de la vue de dessus ($9$) : chaque pile peut avoir plusieurs cubes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La vue de face",
            "partie": _II,
            "enonce": r"On regarde l'immeuble de cubes de face, dans le sens de la flèche (figure). Comment est formée sa vue de face ?",
            "figure": "x4_enonce",
            "choix": [
                r"$3$ colonnes de $3$, $2$ et $2$ carrés",
                r"$3$ colonnes de $1$, $1$ et $1$ carrés",
                r"$3$ colonnes de $6$, $5$ et $4$ carrés",
                r"$3$ colonnes de $3$, $3$ et $3$ carrés",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce que montre la vue de face** : pour chaque colonne, seulement la pile la plus haute (figure).
2. **Colonne par colonne** : à gauche $1$, $2$, $3$ : la plus haute a $3$ cubes ; au milieu $1$, $2$, $2$ : $2$ ; à droite $1$, $1$, $2$ : $2$.
3. **Conclure** : la vue de face a $3$ colonnes de $3$, $2$ et $2$ carrés.

::: resultat
La vue de face est formée de $3$ colonnes de $3$, $2$ et $2$ carrés.
:::

::: attention Erreur fréquente
Additionner les piles d'une colonne ($6$, $5$, $4$) : de face, les piles de derrière sont cachées par les plus hautes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Contenances égales",
            "partie": _IV,
            "enonce": r"Associer chaque contenance à la contenance qui lui est égale.",
            "gauche": [r"$3{,}5\ \text{L}$", r"$0{,}6\ \text{L}$", r"$45\ \text{cL}$", r"$2{,}4\ \text{dL}$"],
            "droite": [r"$350\ \text{cL}$", r"$6\ \text{dL}$", r"$450\ \text{mL}$", r"$240\ \text{mL}$"],
            "explication": r"""1. **Les relations** : $1\ \text{L} = 10\ \text{dL} = 100\ \text{cL} = 1\,000\ \text{mL}$ (figure).
2. **Convertir** : $3{,}5\ \text{L} = 350\ \text{cL}$ ; $0{,}6\ \text{L} = 6\ \text{dL}$.
3. **Vers le mL** : $1\ \text{cL} = 10\ \text{mL}$, donc $45\ \text{cL} = 450\ \text{mL}$ ; $1\ \text{dL} = 100\ \text{mL}$, donc $2{,}4\ \text{dL} = 240\ \text{mL}$.

::: resultat
$3{,}5\ \text{L} = 350\ \text{cL}$ ; $0{,}6\ \text{L} = 6\ \text{dL}$ ; $45\ \text{cL} = 450\ \text{mL}$ ; $2{,}4\ \text{dL} = 240\ \text{mL}$.
:::

::: attention Erreur fréquente
Multiplier toujours par $10$, ou toujours par $100$ : le facteur dépend des deux unités ($\text{L} \to \text{cL}$ : $\times 100$ ; $\text{dL} \to \text{mL}$ : $\times 100$ ; $\text{L} \to \text{dL}$ : $\times 10$).
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le socle",
            "partie": _III,
            "enonce": r"Le socle de la maquette est un pavé droit de $7\ \text{cm}$ de long, $5\ \text{cm}$ de large et $3\ \text{cm}$ de haut, rempli de cubes de $1\ \text{cm}$ d'arête. Cocher les affirmations justes.",
            "choix": [
                r"Une couche contient $35$ cubes",
                r"Le socle compte $3$ couches",
                r"Son volume est $105\ \text{cm}^3$",
                r"Son volume est $15\ \text{cm}^3$",
                r"Son volume est $105\ \text{cm}^2$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Une couche** : $7$ rangées de $5$ cubes, soit $7 \times 5 = 35$ cubes (figure).
2. **Les couches** : la hauteur est $3\ \text{cm}$, donc $3$ couches : $35 \times 3 = 105$ cubes.
3. **Le volume** : $V = 7 \times 5 \times 3 = 105\ \text{cm}^3$.

::: resultat
Justes : une couche contient $35$ cubes ; le socle compte $3$ couches ; son volume est $105\ \text{cm}^3$.
:::

::: attention Erreur fréquente
Additionner les dimensions ($7 + 5 + 3 = 15$), ou écrire $\text{cm}^2$ : un volume s'exprime en $\text{cm}^3$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La carafe et les verres",
            "partie": _IV,
            "enonce": r"Une carafe contient $1{,}5\ \text{L}$ d'eau. Combien de verres de $20\ \text{cL}$ peut-on remplir entièrement ?",
            "nature": "nombre",
            "reponses": ["7"],
            "acceptees": ["7"],
            "refusees": ["7,5", "8", "75", "30"],
            "placeholder": "nombre de verres",
            "explication": r"""1. **La même unité** : $1{,}5\ \text{L} = 150\ \text{cL}$ (figure).
2. **Remplir les verres** : $7 \times 20 = 140\ \text{cL}$ et $8 \times 20 = 160\ \text{cL}$ ; $140 < 150 < 160$.
3. **Conclure** : $7$ verres pleins, et il reste $150 - 140 = 10\ \text{cL}$, pas assez pour un huitième verre.

::: resultat
On peut remplir entièrement $7$ verres.
:::

::: attention Erreur fréquente
Répondre $7{,}5$ ou $8$ : on demande des verres remplis entièrement ; ou oublier de convertir ($1{,}5\ \text{L}$ et $20\ \text{cL}$ ne sont pas dans la même unité).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Une vue ne suffit pas",
            "partie": _II,
            "enonce": r"Deux assemblages de cubes ont la même vue de face. Ils ont donc forcément le même nombre de cubes.",
            "reponse": False,
            "explication": r"""1. **Un exemple** : l'assemblage $A$ a une seule rangée de piles $2$ et $1$ : $3$ cubes (figure).
2. **Un autre** : l'assemblage $B$ a une rangée avant $1$, $1$ et une rangée arrière $2$, $1$ : $5$ cubes.
3. **Comparer** : de face, on voit dans les deux cas une colonne de $2$ carrés et une colonne de $1$ carré ; pourtant $3 \neq 5$.

::: resultat
Faux : deux assemblages peuvent avoir la même vue de face sans avoir le même nombre de cubes.
:::

::: attention Erreur fréquente
Compter les cubes sur une seule vue : la vue de face cache les piles de derrière.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
