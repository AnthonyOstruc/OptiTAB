# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Statistiques très simples » (6e, notion 148).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (diagrammes en barres dessinés sur leur graduation, diagrammes circulaires aux angles
calculés, courbes point par point, tableaux).
Vérifications : verif_quiz.py (barres relues sur la graduation, angles des secteurs et parts recalculés, hausses de
chaque intervalle, tableaux et totaux, proportions, défauts d'un axe, appariements uniques).
Parties = sections I à VII du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_148", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 148,
    "titre": "Statistiques très simples",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : barres, disques et courbes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Combien de fois plus ?",
        "partie": _P[0],
        "enonce": r"Le diagramme donne le sport choisi par les élèves de 6e pour le tournoi (figure). Combien de fois plus d'élèves ont choisi le basket que le tennis ?",
        "figure": "a1_enonce",
        "choix": [r"$3$ fois plus", r"$16$ fois plus", r"$2$ fois plus", r"$4$ fois plus"],
        "bonne": 0,
        "explication": r"""1. **Le pas** : la graduation va de $4$ en $4$ (figure).
2. **Lire les deux barres** : basket $24$ élèves, tennis $8$ élèves.
3. **Combien de fois plus** : on cherche par quel nombre multiplier $8$ pour obtenir $24$ : $8 \times 3 = 24$, soit $24 \div 8 = 3$.

::: resultat
$3$ fois plus d'élèves ont choisi le basket que le tennis.
:::

::: attention Erreur fréquente
Calculer la différence $24 - 8 = 16$ : elle répond à « combien de plus ? », pas à « combien de fois plus ? ».
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un quart de disque",
        "partie": _P[1],
        "enonce": r"Le diagramme circulaire montre le goûter préféré des élèves d'une classe (figure). Le secteur « gâteau » représente le quart des élèves.",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Le repère** : un quart de disque a un angle droit, $90^\circ$, car $4 \times 90 = 360$ (figure).
2. **Le secteur « gâteau »** : ses deux bords forment un angle droit, codé sur le dessin.
3. **Conclure** : c'est un quart du disque, donc le quart des élèves.

::: resultat
Vrai : le secteur « gâteau » est un quart de disque (angle droit) ; il représente le quart des élèves.
:::

::: attention Erreur fréquente
Comparer le secteur à un autre secteur au lieu du disque entier : la part se lit par rapport au total, tout le disque.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "D'un angle à un effectif",
        "partie": _P[1],
        "enonce": r"Les $72$ élèves inscrits aux ateliers du midi se répartissent entre théâtre, musique et danse. Le diagramme circulaire donne l'angle de chaque secteur (figure). Combien d'élèves sont inscrits au théâtre ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["24"],
        "acceptees": ["24"],
        "refusees": ["120", "36"],
        "placeholder": "nombre d'élèves",
        "unite": "élèves",
        "explication": r"""1. **La part du théâtre** : son secteur mesure $120^\circ$ ; $3 \times 120 = 360$, c'est donc le tiers du disque (figure).
2. **L'effectif** : le tiers de $72$ élèves, c'est $72 \div 3 = 24$ élèves.
3. **Contrôler** : musique $90^\circ$, le quart : $18$ ; danse $150^\circ$ : $72 - 24 - 18 = 30$ ; et $120 + 90 + 150 = 360$.

::: resultat
$24$ élèves sont inscrits au théâtre.
:::

::: attention Erreur fréquente
Répondre $120$ : c'est l'angle du secteur, pas un nombre d'élèves ; l'angle donne la part du disque.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les variations d'une courbe",
        "partie": _P[2],
        "enonce": r"La courbe donne le nombre moyen de baigneurs par jour à la piscine du quartier, d'avril à août (figure). Associer chaque période à ce que fait la courbe.",
        "figure": "a4_enonce",
        "gauche": [r"D'avril à mai", r"De mai à juin", r"De juin à juillet", r"De juillet à août"],
        "droite": [r"Une petite hausse", r"La plus forte hausse", r"Ni hausse ni baisse", r"Une baisse"],
        "explication": r"""1. **Lire les points** : $20$ en avril, $30$ en mai, $70$ en juin, $70$ en juillet et $60$ en août (figure).
2. **Calculer chaque variation** : $30 - 20 = 10$ ; $70 - 30 = 40$ ; $70 - 70 = 0$ ; de $70$ à $60$, $10$ de moins.
3. **Décrire la courbe** : elle monte un peu, puis très fort, reste horizontale, puis descend.

::: resultat
D'avril à mai : une petite hausse ; de mai à juin : la plus forte hausse ; de juin à juillet : ni hausse ni baisse ; de juillet à août : une baisse.
:::

::: attention Erreur fréquente
Confondre « la courbe est haute » et « la courbe monte » : en juillet, la courbe est au plus haut mais elle ne monte plus.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La pousse d'un tournesol",
        "partie": _P[2],
        "enonce": r"Une classe a mesuré la hauteur d'un tournesol toutes les deux semaines ; la courbe relie les mesures (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"Entre la semaine $2$ et la semaine $4$, le tournesol a grandi de $8\ \text{cm}$.",
                  r"La plus forte hausse a lieu entre la semaine $2$ et la semaine $4$.",
                  r"Entre la semaine $0$ et la semaine $6$, la hauteur a été multipliée par $5$.",
                  r"À la semaine $3$, le tournesol mesurait exactement $12\ \text{cm}$.",
                  r"La courbe descend entre la semaine $6$ et la semaine $8$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire les mesures** : $4\ \text{cm}$, $8\ \text{cm}$, $16\ \text{cm}$, $20\ \text{cm}$ et $22\ \text{cm}$ aux semaines $0$, $2$, $4$, $6$ et $8$ (figure).
2. **Les hausses** : $4$, $8$, $4$ puis $2$ : la plus forte est $16 - 8 = 8\ \text{cm}$, entre les semaines $2$ et $4$ ; la dernière est petite, mais la courbe monte encore. De $4$ à $20$ : $4 \times 5 = 20$.
3. **Entre deux mesures** : à la semaine $3$, on n'a rien mesuré ; $12$ est au milieu de $8$ et $16$, mais on peut seulement estimer une hauteur entre $8$ et $16\ \text{cm}$.

::: resultat
Justes : entre les semaines $2$ et $4$, il a grandi de $8\ \text{cm}$ ; c'est la plus forte hausse ; de la semaine $0$ à la semaine $6$, la hauteur a été multipliée par $5$.
:::

::: attention Erreur fréquente
Donner une valeur « exacte » entre deux mesures : le trait qui relie deux points ne remplace pas une mesure, on ne peut qu'estimer.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : tableaux, proportions, esprit critique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner dans un tableau",
        "partie": _P[3],
        "enonce": r"Le tableau donne les légumes récoltés au potager du collège, en kilogrammes (figure). Combien de kilogrammes de tomates a-t-on récoltés en tout, en juin et en juillet ?",
        "figure": "b1_enonce",
        "choix": [r"$37\ \text{kg}$", r"$23\ \text{kg}$", r"$29\ \text{kg}$", r"$14\ \text{kg}$"],
        "bonne": 0,
        "explication": r"""1. **La bonne ligne** : on suit la ligne « tomates » (figure).
2. **Les deux cases** : $14\ \text{kg}$ en juin et $23\ \text{kg}$ en juillet.
3. **Additionner** : $14 + 23 = 37\ \text{kg}$.

::: resultat
On a récolté $37\ \text{kg}$ de tomates en tout.
:::

::: attention Erreur fréquente
Additionner la colonne de juin ($14 + 9 + 6 = 29$) au lieu de la ligne des tomates : on suit d'abord le bon titre.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux classes de tailles différentes",
        "partie": _P[4],
        "enonce": r"En 6e E, $9$ élèves sur $18$ sont inscrits au club d'échecs ; en 6e F, $10$ élèves sur $25$. La 6e F a une plus grande part d'élèves inscrits que la 6e E.",
        "reponse": False,
        "explication": r"""1. **Comparer des parts** : les classes n'ont pas le même effectif ; on compare « $9$ sur $18$ » et « $10$ sur $25$ » (figure).
2. **La 6e E** : $18 \div 2 = 9$ : la moitié de la classe est inscrite.
3. **La 6e F** : la moitié de $25$ est $12{,}5$, et $10 < 12{,}5$ : moins de la moitié ; $10$ sur $25$, ce sont $2$ élèves sur $5$.

::: resultat
Faux : la 6e E a la moitié de ses élèves inscrits, la 6e F moins de la moitié.
:::

::: attention Erreur fréquente
Comparer les effectifs ($10 > 9$) : la 6e F a plus d'inscrits, mais aussi plus d'élèves ; seule la part compte.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du diagramme au tableau",
        "partie": _P[5],
        "enonce": r"Le diagramme donne le nombre de vélos garés devant le collège chaque jour d'une semaine (figure). On recopie les valeurs dans un tableau. Combien de vélos ont été garés en tout dans la semaine ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["100"],
        "acceptees": ["100"],
        "refusees": ["20", "90"],
        "placeholder": "nombre de vélos",
        "unite": "vélos",
        "explication": r"""1. **Le pas** : les nombres écrits vont de $10$ en $10$ et un trait coupe chaque intervalle en deux : une ligne vaut $5$ vélos (figure).
2. **Le tableau** : lundi $25$, mardi $15$, mercredi $30$, jeudi $10$, vendredi $20$.
3. **Le total** : $25 + 15 + 30 + 10 + 20 = 100$ vélos. Contrôle : $25 + 15 = 40$, $30 + 10 = 40$, $40 + 40 + 20 = 100$.

::: resultat
$100$ vélos ont été garés dans la semaine.
:::

::: attention Erreur fréquente
Additionner les nombres de lignes ($5 + 3 + 6 + 2 + 4 = 20$) au lieu des valeurs : chaque ligne vaut $5$ vélos.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir la représentation",
        "partie": _P[3],
        "enonce": r"Associer chaque besoin à la représentation qui convient le mieux.",
        "gauche": [r"Comparer le nombre d'adhérents de quatre clubs",
                   r"Montrer comment se partage le budget d'une sortie",
                   r"Suivre la masse d'un chiot, semaine après semaine",
                   r"Donner les notes exactes de chaque élève dans trois matières"],
        "droite": [r"Un diagramme en barres", r"Un diagramme circulaire", r"Une courbe", r"Un tableau"],
        "explication": r"""1. **Comparer des catégories** : les barres côte à côte montrent quel club a le plus d'adhérents ; **partager un total** : le disque entier est le budget, chaque secteur une part (figure).
2. **Suivre le temps** : la masse du chiot évolue semaine après semaine : une courbe montre la hausse.
3. **Des valeurs exactes** : seul un tableau donne chaque note sans la lire sur un dessin.

::: resultat
Les adhérents des clubs : un diagramme en barres ; le budget : un diagramme circulaire ; la masse du chiot : une courbe ; les notes exactes : un tableau.
:::

::: attention Erreur fréquente
Choisir un diagramme circulaire pour les clubs : un disque montre des parts d'un même total, pas une comparaison de quatre nombres indépendants.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un axe qui exagère",
        "partie": _P[6],
        "enonce": r"Le journal du club de football montre ce diagramme des buts marqués par l'équipe (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Sur le dessin, la barre de $2025$ est deux fois plus haute que celle de $2024$.",
                  r"L'équipe a marqué $6$ buts de plus en $2025$ qu'en $2024$.",
                  r"L'axe vertical ne commence pas à $0$.",
                  r"L'équipe a marqué deux fois plus de buts en $2025$ qu'en $2024$.",
                  r"Avec un axe qui commence à $0$, la barre de $2025$ serait deux fois plus haute que celle de $2024$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire l'axe** : il commence à $40$, pas à $0$ ; on lit $46$ buts en $2024$ et $52$ en $2025$ (figure).
2. **Ce que montre le dessin** : au-dessus de $40$, les barres montent de $46 - 40 = 6$ et de $52 - 40 = 12$ : la seconde paraît deux fois plus haute.
3. **Ce que disent les nombres** : $52 - 46 = 6$ buts de plus ; le double de $46$ est $92$, loin de $52$ : sur un axe partant de $0$, les deux barres seraient presque de même hauteur.

::: resultat
Justes : sur le dessin, la barre de $2025$ est deux fois plus haute ; l'équipe a marqué $6$ buts de plus ; l'axe vertical ne commence pas à $0$.
:::

::: attention Erreur fréquente
Croire le dessin sans lire l'axe : un axe qui ne part pas de $0$ fait paraître une petite hausse énorme.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Barres, disques et courbes",
        "intro": "Lire un diagramme en barres et son pas, un diagramme circulaire et ses angles, une courbe et ses variations.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Tableaux, proportions et esprit critique",
        "intro": "Lire un tableau, choisir une représentation, comparer des proportions, passer d'un diagramme à un tableau, repérer un axe trompeur.",
        "duree": 6,
        "parties": _P[3:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
