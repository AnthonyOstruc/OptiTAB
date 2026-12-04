# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Comparer et mesurer des aires » (6e, notion 137).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour d'un gymnase : deux tapis superposés, unité
de l'aire du terrain, aire d'une estrade, ligne autour du terrain, aires d'objets aux dimensions en m et en cm, sol
d'une salle dont un coin est occupé, affiches qui couvrent un panneau, deux tapis de même aire.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Comparer des aires sans les mesurer",
    "Mesurer une aire avec une unité",
    "Les unités d'aire",
    "Aire d'un carré et d'un rectangle",
    "Figures formées de rectangles",
    "Ne pas confondre aire et périmètre",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le gymnase",
    "intro": "Une épreuve en 8 questions autour d'un gymnase : comparer, mesurer avec une unité, unités d'aire, aire d'un rectangle, figure formée de rectangles, aire et périmètre.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Le club de sport de la ville équipe son gymnase : un terrain, une estrade, des tapis, des affiches, un panneau, une salle de danse.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Superposer deux tapis",
            "partie": _I,
            "enonce": r"On pose le tapis $A$ sur le tapis $B$ : le tapis $A$ tient entièrement sur le tapis $B$, et une partie de $B$ reste visible. Le tapis $A$ a donc une aire plus petite que le tapis $B$.",
            "reponse": True,
            "explication": r"""1. **Superposer** : on pose une surface sur l'autre, sans la plier (figure).
2. **Observer** : $A$ tient entièrement sur $B$, et une partie de $B$ dépasse.
3. **Conclure** : la surface qui tient dans l'autre a la plus petite aire.

::: resultat
Vrai : l'aire du tapis $A$ est plus petite que celle du tapis $B$.
:::

::: attention Erreur fréquente
Comparer une seule longueur : un tapis plus long n'a pas forcément une plus grande aire ; ici, c'est la superposition qui permet de conclure.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Choisir l'unité",
            "partie": _III,
            "enonce": r"Le terrain du gymnase est un rectangle de $40\ \text{m}$ sur $20\ \text{m}$. Son aire est $800$ … Quelle unité convient ?",
            "choix": [r"$\text{m}^2$", r"$\text{m}$", r"$\text{cm}^2$", r"$\text{km}^2$"],
            "bonne": 0,
            "explication": r"""1. **Des longueurs en mètres** : $40$ m et $20$ m (figure).
2. **Le calcul** : $40 \times 20 = 800$ ; des mètres multipliés par des mètres donnent des $\text{m}^2$.
3. **Contrôler** : le quadrillage de $10$ m compte $8$ cases de $10 \times 10 = 100\ \text{m}^2$, soit $800\ \text{m}^2$.

::: resultat
L'aire du terrain est $800\ \text{m}^2$.
:::

::: attention Erreur fréquente
Écrire $800$ m : le mètre mesure une longueur, pas une surface.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Aire de l'estrade",
            "partie": _IV,
            "enonce": r"L'estrade est un rectangle de $5{,}5\ \text{m}$ sur $3\ \text{m}$. Quelle est son aire, en $\text{m}^2$ ?",
            "nature": "nombre",
            "reponses": ["16,5"],
            "acceptees": ["16,5", "16.5", "16,50"],
            "refusees": ["17", "8,5", "15", "165"],
            "placeholder": "nombre de m²",
            "explication": r"""1. **La formule** : $\mathcal{A} = L \times \ell$ (figure).
2. **Calculer** : $5{,}5 \times 3 = 16{,}5$.
3. **Contrôler** : $5 \times 3 = 15$ et $0{,}5 \times 3 = 1{,}5$ ; $15 + 1{,}5 = 16{,}5$.

::: resultat
L'aire de l'estrade est $16{,}5\ \text{m}^2$.
:::

::: attention Erreur fréquente
Calculer $2 \times (5{,}5 + 3) = 17$ : c'est le périmètre de l'estrade, en m.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La ligne du terrain",
            "partie": _VI,
            "enonce": r"On peint une ligne blanche tout autour du terrain de $40\ \text{m}$ sur $20\ \text{m}$. Quelle longueur de ligne faut-il ?",
            "choix": [r"$120\ \text{m}$", r"$800\ \text{m}^2$", r"$60\ \text{m}$", r"$800\ \text{m}$"],
            "bonne": 0,
            "explication": r"""1. **Aire ou périmètre ?** La ligne suit le contour du terrain : c'est un périmètre, en mètres (figure).
2. **Le demi-tour** : $40 + 20 = 60$ m.
3. **Le tour complet** : $2 \times 60 = 120$ m.

::: resultat
Il faut $120$ m de ligne.
:::

::: attention Erreur fréquente
Calculer $40 \times 20 = 800$ : c'est l'aire du terrain (en $\text{m}^2$), pas la longueur de son contour.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Des unités différentes",
            "partie": _IV,
            "enonce": r"Associer chaque objet du gymnase à son aire.",
            "gauche": [
                r"Une banderole de $1{,}5\ \text{m}$ sur $80\ \text{cm}$",
                r"Un miroir carré de $1{,}4\ \text{m}$ de côté",
                r"Un banc de $3\ \text{m}$ sur $30\ \text{cm}$",
                r"Un tableau de $2\ \text{m}$ sur $1{,}1\ \text{m}$",
            ],
            "droite": [r"$1{,}2\ \text{m}^2$", r"$1{,}96\ \text{m}^2$", r"$0{,}9\ \text{m}^2$", r"$2{,}2\ \text{m}^2$"],
            "explication": r"""1. **La même unité d'abord** : $80$ cm $= 0{,}8$ m et $30$ cm $= 0{,}3$ m (figure).
2. **Calculer** : banderole $1{,}5 \times 0{,}8 = 1{,}2$ ; miroir $1{,}4 \times 1{,}4 = 1{,}96$ ; banc $3 \times 0{,}3 = 0{,}9$ ; tableau $2 \times 1{,}1 = 2{,}2$.
3. **Contrôler en dm** : banderole $15 \times 8 = 120\ \text{dm}^2$, soit $1{,}2\ \text{m}^2$.

::: resultat
Banderole $1{,}2\ \text{m}^2$ ; miroir $1{,}96\ \text{m}^2$ ; banc $0{,}9\ \text{m}^2$ ; tableau $2{,}2\ \text{m}^2$.
:::

::: attention Erreur fréquente
Multiplier sans convertir ($1{,}5 \times 80 = 120$, $3 \times 30 = 90$) : les deux longueurs doivent être dans la même unité.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un coin occupé",
            "partie": _V,
            "enonce": r"La salle de danse est un rectangle de $20\ \text{m}$ sur $12\ \text{m}$ ; un local de rangement de $4\ \text{m}$ sur $3\ \text{m}$ occupe un coin (figure). On couvre le reste du sol d'un revêtement. Cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"L'aire à couvrir est $228\ \text{m}^2$",
                r"Le calcul $16 \times 12 + 4 \times 9$ donne aussi cette aire",
                r"Le contour de la partie à couvrir mesure $64\ \text{m}$, comme celui de la salle entière",
                r"L'aire à couvrir est $240\ \text{m}^2$",
                r"Le contour de la partie à couvrir est plus court que celui de la salle entière",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Compléter puis retirer** : $20 \times 12 = 240\ \text{m}^2$, moins le local $4 \times 3 = 12\ \text{m}^2$ : $240 - 12 = 228\ \text{m}^2$ (figure).
2. **Découper pour vérifier** : $20 - 4 = 16$ et $12 - 3 = 9$ ; $16 \times 12 + 4 \times 9 = 192 + 36 = 228$.
3. **Le contour** : $20 + 9 + 4 + 3 + 16 + 12 = 64$ m, comme $2 \times (20 + 12) = 64$ m : les deux côtés du coin remplacent les deux bouts enlevés.

::: resultat
Justes : l'aire à couvrir est $228\ \text{m}^2$ ; le calcul $16 \times 12 + 4 \times 9$ donne aussi cette aire ; le contour mesure $64$ m, comme celui de la salle entière.
:::

::: attention Erreur fréquente
Oublier de retirer le local ($240\ \text{m}^2$), ou croire qu'en enlevant un coin le contour raccourcit.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Couvrir un panneau",
            "partie": _II,
            "enonce": r"On veut couvrir un panneau de $1{,}2\ \text{m}$ sur $60\ \text{cm}$ avec des affiches de $30\ \text{cm}$ sur $20\ \text{cm}$, sans trou ni chevauchement. Combien d'affiches faut-il ?",
            "nature": "nombre",
            "reponses": ["12"],
            "acceptees": ["12"],
            "refusees": ["0,12", "6", "72", "7200"],
            "placeholder": "nombre d'affiches",
            "explication": r"""1. **La même unité** : $1{,}2$ m $= 120$ cm (figure).
2. **Compter le long de chaque bord** : $120 \div 30 = 4$ affiches en longueur et $60 \div 20 = 3$ en largeur, donc $4 \times 3 = 12$ affiches.
3. **Vérifier avec les aires** : panneau $120 \times 60 = 7\,200\ \text{cm}^2$ ; affiche $30 \times 20 = 600\ \text{cm}^2$ ; $7\,200 \div 600 = 12$.

::: resultat
Il faut $12$ affiches.
:::

::: attention Erreur fréquente
Mélanger les unités ($1{,}2 \times 60 = 72$, puis $72 \div 600 = 0{,}12$) : on convertit d'abord le mètre en centimètres.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Même aire, même périmètre ?",
            "partie": _VI,
            "enonce": r"Les tapis de $2{,}4\ \text{m}$ sur $1{,}5\ \text{m}$ et de $3\ \text{m}$ sur $1{,}2\ \text{m}$ ont la même aire ; ils ont donc aussi le même périmètre.",
            "reponse": False,
            "explication": r"""1. **Les aires** : $2{,}4 \times 1{,}5 = 3{,}6$ et $3 \times 1{,}2 = 3{,}6$ : même aire, $3{,}6\ \text{m}^2$ (figure).
2. **Les périmètres** : $2 \times (2{,}4 + 1{,}5) = 7{,}8$ m et $2 \times (3 + 1{,}2) = 8{,}4$ m.
3. **Conclure** : même aire, mais périmètres différents ; le « donc » de la phrase est faux.

::: resultat
Faux : les deux tapis ont la même aire, $3{,}6\ \text{m}^2$, mais pas le même périmètre ($7{,}8$ m et $8{,}4$ m).
:::

::: attention Erreur fréquente
Croire qu'une même aire entraîne un même périmètre : l'aire et le périmètre sont deux grandeurs différentes.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
