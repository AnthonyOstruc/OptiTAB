# -*- coding: utf-8 -*-
"""Quiz du chapitre « Lunette astronomique » (physique-chimie Terminale, notion 455).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (tracés de rayons calculés : lentille seule, objet à l'infini, construction d'image,
lunette afocale à l'échelle avec règle, triangles du grossissement, courbe α'(f'_2), champs d'oculaire calculés,
cercle oculaire). Vérifications : verif_quiz.py. Parties = sections du cours (cours_456.txt).
Données différentes du cours (objet à 30 cm et f' 10 cm, 5,0 δ, 40 δ, Lune 9,1e-3 rad, objectif 900 mm, 2,0 δ et
50 δ, Jupiter 2,2e-4 rad, oculaires 25/10/6 mm, 70/700, 80/400, 90/900, pupille 7 mm, champ 52° ou 0,87 rad) et des
exercices (1,0 δ et 40 δ, f' 50 cm et 0,50°, 1,20 m et 15 mm, 70/700 et oculaires 20 et 4 mm, cratère de 10 km,
5/10/20 δ, oculaires 32/25/12/9/6 mm, 6,0 et 2,0 cm à 10°, 900/70/10, Meudon 83 cm et 16,2 m, jumelles 10 × 50) :
lentille de 12,5 δ, objet à 10,5 cm d'une lentille de 7,0 cm, lentilles de 2,5 δ et 25 δ, lunettes 75/600 et 150/600
avec un oculaire de 24 mm, Saturne (9,0e-5 rad) avec 640 mm et 1 500 mm, maquette 32 cm + 8 cm, lunette 100/1 000 et
oculaire de 4,5 mm, pupille de 5,0 mm, Pléiades (3,1e-2 rad) et champ de 68°, lunette du club (1,25 δ, 80 δ, 64 mm).
"""

_CHAPITRE = {
    "notion": 455,
    "titre": "Lunette astronomique",
    "parties": [
        "Rappels sur la lentille convergente",
        "La lunette afocale",
        "Le grossissement",
        "Exploiter les données d’une lunette commerciale",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : lentille convergente et lunette afocale
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vergence et distance focale",
        "partie": "Rappels sur la lentille convergente",
        "enonce": r"Une lentille mince convergente a une vergence $C = 12{,}5\ \delta$. Sa distance focale vaut $f' = 8{,}0\ \mathrm{cm}$.",
        "reponse": True,
        "explication": r"""1. **Relation** : $C = \dfrac{1}{f'}$, avec $C$ en dioptries et $f'$ en mètres ; donc $f' = \dfrac{1}{C}$.
2. **Calcul** : $f' = \dfrac{1}{12{,}5} = 0{,}080\ \mathrm{m}$.
3. **Conversion** : $0{,}080\ \mathrm{m} = 8{,}0\ \mathrm{cm}$. Un faisceau parallèle à l'axe converge en $F'$, à $8{,}0\ \mathrm{cm}$ du centre optique (figure).

::: resultat
Vrai : $f' = 0{,}080\ \mathrm{m} = 8{,}0\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Lire $\dfrac{1}{12{,}5} = 0{,}080$ comme des centimètres : une vergence en dioptries correspond à une focale en **mètres**. Autre piège : croire qu'une vergence plus grande donne une focale plus longue ; c'est l'inverse.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'image d'une étoile",
        "partie": "Rappels sur la lentille convergente",
        "enonce": r"Une lentille convergente est pointée vers une étoile dont la lumière arrive inclinée par rapport à l'axe optique. Le trait pointillé vertical est le plan focal image de la lentille. Quel schéma représente correctement la marche du faisceau après la lentille ?",
        "choix_figures": ["a2_a", "a2_b", "a2_c", "a2_d"],
        "bonne": 0,
        "explication": r"""1. **Objet à l'infini** : les rayons issus de l'étoile arrivent parallèles entre eux ; leur image se forme dans le **plan focal image** de la lentille.
2. **Rayon passant par le centre optique** : il n'est pas dévié ; il coupe le plan focal en $B_1$, à la distance $A_1B_1 = f'\tan\alpha$ de l'axe, **sous** l'axe puisque la lumière descend (figure).
3. **Tous les rayons** du faisceau, après réfraction, passent par ce même point $B_1$.
4. **Les autres schémas** : faire converger le faisceau en $F'$, sur l'axe, dévierait le rayon qui passe par le centre optique ; un point de convergence au-delà du plan focal correspondrait à un objet proche ; un point situé au-dessus de l'axe obligerait aussi le rayon central à changer de direction.

::: resultat
Le faisceau converge en un point $B_1$ du plan focal image, situé sur le rayon qui passe par le centre optique sans être dévié.
:::

::: attention Erreur fréquente
Faire converger tout faisceau parallèle au foyer image $F'$ : ce n'est vrai que pour un faisceau parallèle à l'axe optique. Un faisceau incliné converge **ailleurs** dans le plan focal image.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Position d'une image",
        "partie": "Rappels sur la lentille convergente",
        "enonce": r"Un objet lumineux $AB$ est placé à $10{,}5\ \mathrm{cm}$ avant une lentille convergente de distance focale $f' = 7{,}0\ \mathrm{cm}$ (figure, échelle verticale agrandie). Avec la relation de conjugaison $\dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{f'}$, calculer la position $\overline{OA'}$ de son image, en centimètres.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "placeholder": "en cm",
        "tolerance": 0.2,
        "acceptees": ["21", "21,0", "21.0"],
        "refusees": ["4.2", "-21", "-4.2", "3.5"],
        "explication": r"""1. **Mesures algébriques** : l'objet est avant la lentille, donc $\overline{OA} = -10{,}5\ \mathrm{cm}$ ; $f' = +7{,}0\ \mathrm{cm}$.
2. **Relation de conjugaison** : $\dfrac{1}{\overline{OA'}} = \dfrac{1}{f'} + \dfrac{1}{\overline{OA}} = \dfrac{1}{7{,}0} - \dfrac{1}{10{,}5} = \dfrac{3 - 2}{21} = \dfrac{1}{21}$.
3. **Position** : $\overline{OA'} = 21\ \mathrm{cm}$ : l'image est réelle, après la lentille.
4. **Contrôle graphique** (figure) : les trois rayons particuliers issus de $B$ se coupent en $B'$, à $21\ \mathrm{cm}$ de $O$ ; le grandissement $\gamma = \dfrac{\overline{OA'}}{\overline{OA}} = \dfrac{21}{-10{,}5} = -2$ : image renversée, deux fois plus grande.

::: resultat
$\overline{OA'} = 21\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Oublier le signe de $\overline{OA}$ : avec $+10{,}5$, on obtient $\dfrac{1}{7{,}0} + \dfrac{1}{10{,}5}$, soit $4{,}2\ \mathrm{cm}$, une image plus proche que $F'$ : impossible, car un objet réel placé avant $F$ donne une image réelle au-delà de $F'$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Une lunette afocale",
        "partie": "La lunette afocale",
        "enonce": r"Une lunette astronomique est réglée pour être afocale. Quelles affirmations sont exactes ?",
        "choix": [
            r"Le foyer image de l'objectif est confondu avec le foyer objet de l'oculaire.",
            r"L'objectif est la lentille de plus petite distance focale.",
            r"D'une étoile, l'œil reçoit un faisceau parallèle : il l'observe sans accommoder.",
            r"L'image intermédiaire $A_1B_1$, donnée par l'objectif, est droite.",
            r"La distance entre les deux lentilles vaut $f'_1 - f'_2$.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Définition** : « afocale » signifie $F'_1 = F_2$ (figure) ; la distance entre les lentilles vaut alors $O_1O_2 = f'_1 + f'_2$, et non $f'_1 - f'_2$.
2. **Rôles** : l'objectif, tourné vers l'astre, a la **grande** distance focale ; l'oculaire, contre l'œil, a la petite.
3. **Image intermédiaire** : l'objectif donne de l'astre une image réelle **renversée** $A_1B_1$, dans son plan focal image.
4. **Sortie** : $B_1$ est dans le plan focal objet de l'oculaire, donc les rayons émergent parallèles : l'œil normal, au repos, voit l'image à l'infini sans effort.

::: resultat
Affirmations exactes : $F'_1 = F_2$, et un faisceau parallèle en sortie, observé sans accommoder.
:::

::: attention Erreur fréquente
Calculer la longueur de la lunette par $f'_1 - f'_2$ ou confondre les rôles des lentilles : l'objectif est la lentille de **plus grande** focale, et les deux distances focales s'**ajoutent**.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Monter une lunette afocale",
        "partie": "La lunette afocale",
        "enonce": r"Pour construire une lunette afocale, on dispose de deux lentilles convergentes : $L_{\mathrm{A}}$, de vergence $2{,}5\ \delta$, et $L_{\mathrm{B}}$, de vergence $25\ \delta$ (figure). À quelle distance $d$ l'une de l'autre faut-il les placer ? Donner $d$ en centimètres.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["44"],
        "placeholder": "en cm",
        "tolerance": 0.2,
        "acceptees": ["44", "44,0", "44.0"],
        "refusees": ["36", "27.5", "0.44", "40"],
        "explication": r"""1. **Distances focales** : $f'_{\mathrm{A}} = \dfrac{1}{2{,}5} = 0{,}40\ \mathrm{m} = 40\ \mathrm{cm}$ et $f'_{\mathrm{B}} = \dfrac{1}{25} = 0{,}040\ \mathrm{m} = 4{,}0\ \mathrm{cm}$.
2. **Rôles** : l'objectif est $L_{\mathrm{A}}$ (grande focale), l'oculaire est $L_{\mathrm{B}}$ (petite focale).
3. **Condition afocale** : $F'_1 = F_2$ (figure), donc $d = O_1O_2 = f'_1 + f'_2$.
4. **Calcul** : $d = 40 + 4{,}0 = 44\ \mathrm{cm}$ ; cette lunette grossira $\dfrac{40}{4{,}0} = 10$ fois.

::: resultat
$d = 44\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Soustraire les focales ($40 - 4{,}0 = 36\ \mathrm{cm}$) ou additionner les vergences ($2{,}5 + 25 = 27{,}5$) : il faut d'abord convertir chaque vergence en distance focale, puis **ajouter** les deux focales.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : le grossissement
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un plus gros objectif grossit-il plus ?",
        "partie": "Le grossissement",
        "enonce": r"Deux lunettes ont des objectifs de même distance focale, $600\ \mathrm{mm}$, mais de diamètres différents : $75\ \mathrm{mm}$ et $150\ \mathrm{mm}$ (figure). Avec le même oculaire de $24\ \mathrm{mm}$, la lunette « $150/600$ » grossit deux fois plus que la lunette « $75/600$ ».",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""1. **Expression** : $G = \dfrac{f'_1}{f'_2}$ ; le diamètre de l'objectif n'y figure pas.
2. **Calcul** : pour les deux lunettes, $G = \dfrac{600}{24} = 25$ (figure).
3. **Rôle du diamètre** : la surface de l'objectif est $\left(\dfrac{150}{75}\right)^2 = 4$ fois plus grande : la « $150/600$ » collecte $4$ fois plus de lumière et montre des détails $2$ fois plus fins, mais elle ne grossit pas davantage.

::: resultat
Faux : les deux lunettes grossissent $25$ fois ; la plus large est plus lumineuse, pas plus grossissante.
:::

::: attention Erreur fréquente
Croire qu'un objectif plus large donne un grossissement plus fort. Le grossissement ne dépend que des deux distances focales ; le diamètre fixe la luminosité et la finesse des détails.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Établir l'expression du grossissement",
        "partie": "Le grossissement",
        "enonce": r"On veut établir l'expression du grossissement $G = \dfrac{\alpha'}{\alpha}$ d'une lunette afocale (figure). Remettre les étapes du raisonnement dans l'ordre.",
        "figure": "b2_enonce",
        "etapes": [
            r"Le rayon issu de $B$ qui passe par $O_1$ n'est pas dévié : il atteint $B_1$, dans le plan focal image de l'objectif",
            r"Dans le triangle $O_1A_1B_1$, rectangle en $A_1$ : $\tan\alpha = \dfrac{A_1B_1}{f'_1}$",
            r"Ce même segment $A_1B_1$, vu depuis $O_2$ à la distance $f'_2$, donne $\tan\alpha' = \dfrac{A_1B_1}{f'_2}$",
            r"Avec les petits angles ($\tan\alpha \approx \alpha$ et $\tan\alpha' \approx \alpha'$, en radians), faire le rapport $\dfrac{\alpha'}{\alpha}$ : $A_1B_1$ se simplifie",
        ],
        "explication": r"""1. **Image intermédiaire** : le rayon passant par $O_1$ n'est pas dévié ; il donne $B_1$ dans le plan focal image de l'objectif, à la verticale de $A_1 = F'_1$.
2. **Côté objectif** : dans le triangle rectangle $O_1A_1B_1$, $\tan\alpha = \dfrac{A_1B_1}{O_1A_1} = \dfrac{A_1B_1}{f'_1}$ (figure, triangle bleu).
3. **Côté oculaire** : $A_1 = F_2$, donc $O_2A_1 = f'_2$ ; le rayon $B_1O_2$ n'est pas dévié et fixe la direction du faisceau émergent : $\tan\alpha' = \dfrac{A_1B_1}{f'_2}$ (triangle vert).
4. **Rapport** : $G = \dfrac{\alpha'}{\alpha} = \dfrac{A_1B_1}{f'_2} \times \dfrac{f'_1}{A_1B_1} = \dfrac{f'_1}{f'_2}$.

::: resultat
Ordre : rayon par $O_1$ → $\tan\alpha = \dfrac{A_1B_1}{f'_1}$ → $\tan\alpha' = \dfrac{A_1B_1}{f'_2}$ → rapport des angles, d'où $G = \dfrac{f'_1}{f'_2}$.
:::

::: attention Erreur fréquente
Écrire $\tan\alpha = \dfrac{A_1B_1}{f'_1 + f'_2}$ en prenant toute la longueur de la lunette : l'angle $\alpha$ se lit au centre de l'objectif, à la distance $f'_1$ de l'image intermédiaire.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Comparer des oculaires en Python",
        "partie": "Le grossissement",
        "enonce": r"""Le programme calcule, pour plusieurs oculaires, le grossissement d'une lunette et l'angle sous lequel on voit alors Saturne, vue à l'œil nu sous $\alpha = 9{,}0 \times 10^{-5}\ \mathrm{rad}$. Quelle est la dernière ligne affichée ?

```python
f1 = 640           # objectif (mm)
alpha = 9.0e-5     # Saturne (rad)
for f2 in [40, 16, 8]:
    G = f1 / f2
    print(f2, G, round(G * alpha, 4))
```""",
        "choix": [
            r"`8 80.0 0.0072`",
            r"`8 80 0.0072`",
            r"`8 0.0125 0.0`",
            r"`40 16.0 0.0014`",
        ],
        "bonne": 0,
        "explication": r"""1. **Boucle** : `f2` prend successivement les valeurs $40$, $16$ puis $8$ ; la dernière ligne correspond à `f2 = 8`.
2. **Grossissement** : `G = f1 / f2`, soit $\dfrac{640}{8} = 80$ ; en Python, `/` donne toujours un flottant : `80.0`.
3. **Angle** : $G\,\alpha = 80 \times 9{,}0 \times 10^{-5} = 7{,}2 \times 10^{-3}\ \mathrm{rad}$, arrondi à $4$ décimales : `0.0072`.
4. **Affichage complet** : `40 16.0 0.0014`, puis `16 40.0 0.0036`, puis `8 80.0 0.0072`.

::: resultat
`8 80.0 0.0072`
:::

::: attention Erreur fréquente
Oublier que `/` renvoie un flottant (`80.0`, pas `80`), inverser le rapport (`f2 / f1` donnerait `0.0125`) ou donner la première ligne au lieu de la dernière.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire le grossissement sur un schéma",
        "partie": "Le grossissement",
        "enonce": r"La figure représente, à l'échelle, une maquette de lunette afocale pointée vers une étoile ; la règle est graduée en centimètres. Déterminer le grossissement $G$ de cette lunette.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "sans unité",
        "tolerance": 0.05,
        "acceptees": ["4", "4,0", "4.0"],
        "refusees": ["5", "0.25", "1.25", "32"],
        "explication": r"""1. **Lecture de la figure** : l'objectif est en $0$, l'oculaire en $40\ \mathrm{cm}$ ; le faisceau issu de l'étoile converge en $B_1$, à la verticale de la graduation $32\ \mathrm{cm}$ : c'est le plan focal image de l'objectif.
2. **Distances focales** : $f'_1 = 32\ \mathrm{cm}$ ; la lunette étant afocale ($F'_1 = F_2$), $f'_2 = 40 - 32 = 8\ \mathrm{cm}$ (figure).
3. **Grossissement** : $G = \dfrac{f'_1}{f'_2} = \dfrac{32}{8} = 4$.
4. **Contrôle** : à la sortie, le faisceau est parallèle et nettement plus incliné qu'à l'entrée : $\tan\alpha' = 4\tan\alpha$.

::: resultat
$G = 4$.
:::

::: attention Erreur fréquente
Prendre la longueur de la lunette pour $f'_1$ : $\dfrac{40}{8} = 5$. La focale de l'objectif se lit au point de convergence du faisceau, pas à la position de l'oculaire.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Choisir l'oculaire pour Saturne",
        "partie": "Le grossissement",
        "enonce": r"Une lunette a un objectif de distance focale $f'_1 = 1\,500\ \mathrm{mm}$. Saturne (sans ses anneaux) est vue à l'œil nu sous l'angle $\alpha = 9{,}0 \times 10^{-5}\ \mathrm{rad}$. On veut la voir dans la lunette sous un angle d'au moins $1{,}8 \times 10^{-2}\ \mathrm{rad}$. Quelle est la plus grande distance focale d'oculaire qui convient ? Donner $f'_2$ en millimètres.",
        "nature": "nombre",
        "reponses": ["7.5"],
        "placeholder": "en mm",
        "tolerance": 0.05,
        "acceptees": ["7.5", "7,5", "7,50"],
        "refusees": ["200", "27", "75"],
        "explication": r"""1. **Grossissement nécessaire** : $\alpha' = G\,\alpha \ge 1{,}8 \times 10^{-2}\ \mathrm{rad}$, donc $G \ge \dfrac{1{,}8 \times 10^{-2}}{9{,}0 \times 10^{-5}} = 200$.
2. **Oculaire** : $G = \dfrac{f'_1}{f'_2} \ge 200$, soit $f'_2 \le \dfrac{f'_1}{200} = \dfrac{1\,500}{200} = 7{,}5\ \mathrm{mm}$.
3. **Lecture graphique** (figure) : $\alpha' = \dfrac{f'_1\,\alpha}{f'_2}$ diminue quand $f'_2$ augmente ; la courbe passe sous le seuil au-delà de $7{,}5\ \mathrm{mm}$.

::: resultat
$f'_2 \le 7{,}5\ \mathrm{mm}$ : la plus grande focale qui convient est $7{,}5\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Croire qu'un oculaire de plus grande focale grossit davantage : c'est l'inverse, puisque $G = \dfrac{f'_1}{f'_2}$. Autre piège : s'arrêter à $G = 200$ sans calculer la focale demandée.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : exploiter une lunette commerciale
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trop de grossissement ?",
        "partie": "Exploiter les données d’une lunette commerciale",
        "enonce": r"Une lunette du commerce porte l'indication « $100/1\,000$ » (figure). Avec un oculaire de $4{,}5\ \mathrm{mm}$, son grossissement dépasse le grossissement maximal utile, estimé à environ deux fois le diamètre de l'objectif exprimé en millimètres.",
        "figure": "c1_enonce",
        "reponse": True,
        "explication": r"""1. **Lecture** : « $100/1\,000$ » signifie : diamètre $D = 100\ \mathrm{mm}$ et distance focale de l'objectif $f'_1 = 1\,000\ \mathrm{mm}$.
2. **Grossissement** : $G = \dfrac{1\,000}{4{,}5} \approx 222$.
3. **Maximum utile** : $2 \times 100 = 200$ (figure).
4. **Comparaison** : $222 \gt 200$ : l'image est plus grande, mais plus sombre et floue ; aucun détail supplémentaire n'apparaît.

::: resultat
Vrai : $G \approx 222$ dépasse le grossissement maximal utile, d'environ $200$.
:::

::: attention Erreur fréquente
Inverser les deux nombres de l'indication (diamètre de $1\,000\ \mathrm{mm}$, focale de $100\ \mathrm{mm}$) : le premier nombre est le diamètre, le second la distance focale de l'objectif.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Lire la fiche technique",
        "partie": "Exploiter les données d’une lunette commerciale",
        "enonce": r"Associer chaque caractéristique d'une lunette à ce qu'elle détermine.",
        "gauche": [
            r"Le diamètre $D$ de l'objectif",
            r"Le rapport $\dfrac{f'_1}{f'_2}$ des distances focales",
            r"Le champ apparent de l'oculaire",
            r"Le quotient $\dfrac{D}{G}$",
        ],
        "droite": [
            r"La quantité de lumière collectée et la finesse des détails",
            r"Le grossissement",
            r"La portion de ciel visible dans l'oculaire",
            r"Le diamètre du cercle oculaire, où l'on place l'œil",
        ],
        "explication": r"""1. **Diamètre** : la lumière collectée est proportionnelle à $D^2$ ; la diffraction, qui limite la finesse des détails, est d'autant moins gênante que $D$ est grand.
2. **Focales** : le grossissement vaut $G = \dfrac{f'_1}{f'_2}$.
3. **Champ apparent** : un objet vu sous l'angle $\alpha$ apparaît en entier si $G\,\alpha$ ne dépasse pas ce champ.
4. **Cercle oculaire** : toute la lumière qui sort de la lunette y passe ; son diamètre vaut $d = \dfrac{D}{G}$.

::: resultat
$D$ → lumière et détails ; $\dfrac{f'_1}{f'_2}$ → grossissement ; champ apparent → portion de ciel ; $\dfrac{D}{G}$ → cercle oculaire.
:::

::: attention Erreur fréquente
Attribuer le grossissement au diamètre de l'objectif. Un objectif plus large rend l'image plus lumineuse et plus fine, mais seul le rapport des focales fixe le grossissement.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La lumière collectée",
        "partie": "Exploiter les données d’une lunette commerciale",
        "enonce": r"Le soir, la pupille d'un observateur mesure $5{,}0\ \mathrm{mm}$ de diamètre. Combien de fois plus de lumière l'objectif de la lunette « $100/1\,000$ », de diamètre $100\ \mathrm{mm}$, collecte-t-il que son œil nu ?",
        "nature": "nombre",
        "reponses": ["400"],
        "placeholder": "nombre de fois",
        "tolerance": 4,
        "acceptees": ["400", "400,0"],
        "refusees": ["20", "200", "40"],
        "explication": r"""1. **Lumière collectée** : elle est proportionnelle à la surface de l'ouverture, donc au **carré** du diamètre.
2. **Rapport des diamètres** : $\dfrac{100}{5{,}0} = 20$ (figure : $20$ pupilles tiennent sur un diamètre de l'objectif).
3. **Rapport des surfaces** : $20^2 = 400$.

::: resultat
L'objectif collecte $400$ fois plus de lumière que l'œil nu.
:::

::: attention Erreur fréquente
S'arrêter au rapport des diamètres ($20$) : la lumière dépend de la surface, donc de $D^2$. Ne pas confondre non plus avec le grossissement maximal utile ($2D = 200$), qui n'a rien à voir.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Les Pléiades en entier",
        "partie": "Exploiter les données d’une lunette commerciale",
        "enonce": r"L'amas des Pléiades est vu à l'œil nu sous l'angle $\alpha = 3{,}1 \times 10^{-2}\ \mathrm{rad}$ (environ $1{,}8^\circ$). On l'observe avec la lunette « $100/1\,000$ » ; les oculaires disponibles ont tous un champ apparent de $68^\circ$, soit $1{,}19\ \mathrm{rad}$. Quel est l'oculaire le plus grossissant qui montre l'amas en entier ?",
        "choix": [
            r"L'oculaire de $30\ \mathrm{mm}$",
            r"L'oculaire de $40\ \mathrm{mm}$",
            r"L'oculaire de $18\ \mathrm{mm}$",
            r"L'oculaire de $9\ \mathrm{mm}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Condition** : l'amas est vu en entier si $G\,\alpha \le 1{,}19\ \mathrm{rad}$, soit $G \le \dfrac{1{,}19}{3{,}1 \times 10^{-2}} \approx 38$.
2. **Grossissements**, avec $G = \dfrac{1\,000}{f'_2}$ : $25$ ($40\ \mathrm{mm}$), $33$ ($30\ \mathrm{mm}$), $56$ ($18\ \mathrm{mm}$) et $111$ ($9\ \mathrm{mm}$).
3. **Tri** (figure) : $G\,\alpha \approx 0{,}78$ et $1{,}03\ \mathrm{rad}$ pour les oculaires de $40$ et $30\ \mathrm{mm}$ : amas entier ; $1{,}72$ et $3{,}44\ \mathrm{rad}$ pour ceux de $18$ et $9\ \mathrm{mm}$ : amas coupé.
4. **Choix** : parmi les oculaires qui conviennent, le plus grossissant est celui de **plus petite** focale : $30\ \mathrm{mm}$.

::: resultat
L'oculaire de $30\ \mathrm{mm}$ ($G \approx 33$).
:::

::: attention Erreur fréquente
Comparer $G\,\alpha$ au champ exprimé en degrés ($68$) : tous les oculaires sembleraient convenir et l'on choisirait à tort celui de $9\ \mathrm{mm}$. Autre piège : choisir $40\ \mathrm{mm}$, qui convient mais grossit moins.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Toute la lumière dans l'œil",
        "partie": "Exploiter les données d’une lunette commerciale",
        "enonce": r"Avec la lunette « $100/1\,000$ », un observateur dont la pupille mesure $5{,}0\ \mathrm{mm}$ le soir veut que tout le faisceau sortant de l'oculaire entre dans son œil : le cercle oculaire, de diamètre $d = \dfrac{D}{G}$, ne doit pas dépasser sa pupille. Quelle est la plus grande distance focale d'oculaire qu'il peut utiliser ? Donner $f'_2$ en millimètres.",
        "nature": "nombre",
        "reponses": ["50"],
        "placeholder": "en mm",
        "tolerance": 0.2,
        "acceptees": ["50", "50,0", "50.0"],
        "refusees": ["20", "0.5", "200"],
        "explication": r"""1. **Condition** : $d = \dfrac{D}{G} \le 5{,}0\ \mathrm{mm}$, donc $G \ge \dfrac{100}{5{,}0} = 20$.
2. **Oculaire** : $G = \dfrac{f'_1}{f'_2} \ge 20$, soit $f'_2 \le \dfrac{1\,000}{20} = 50\ \mathrm{mm}$.
3. **Expression littérale** : $d = \dfrac{D\,f'_2}{f'_1}$ : plus la focale de l'oculaire est longue, plus le faisceau de sortie est large (figure).
4. **Contrôle** : avec $f'_2 = 50\ \mathrm{mm}$, $G = 20$ et $d = \dfrac{100}{20} = 5{,}0\ \mathrm{mm}$ : le faisceau remplit exactement la pupille.

::: resultat
$f'_2 \le 50\ \mathrm{mm}$ : la plus grande focale utilisable est $50\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Écrire la condition à l'envers ($G \le 20$) : c'est un **faible** grossissement qui donne un faisceau **large**, capable de déborder de la pupille ; une partie de la lumière collectée est alors perdue.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# ------------------------------------------------------------------ quiz 4 : l'épreuve de synthèse (exercice.py)
import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_455", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lentille convergente et lunette afocale",
        "intro": "Vergence, image d'un objet à l'infini, relation de conjugaison, réglage afocal et rôles des deux lentilles.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le grossissement",
        "intro": "Établir G = f'₁/f'₂, le lire sur un schéma, le calculer en Python et choisir un oculaire.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Exploiter une lunette commerciale",
        "intro": "Indication D/f'₁, grossissement maximal utile, lumière collectée, champ de l'oculaire et cercle oculaire.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
