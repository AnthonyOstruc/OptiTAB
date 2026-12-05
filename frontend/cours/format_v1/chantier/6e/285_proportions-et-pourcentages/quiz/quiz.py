# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Proportions et pourcentages » (6e, notion 285).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (grilles de 100 et de 25 cases, choristes, bandes de 100 %, étiquettes de prix,
schémas « de quoi ? », tableaux).
Vérifications : verif_quiz.py (calculs exacts, égalités des corrigés et des schémas recalculées, ordres testés,
appariements uniques, choix justes et faux recalculés, cases et parts des figures recomptées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_285", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 285,
    "titre": "Proportions et pourcentages",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : pour cent, proportions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une grille de 100 cases",
        "partie": _P[0],
        "enonce": r"Quel pourcentage du carré est colorié (figure) ?",
        "figure": "a1_enonce",
        "choix": [r"$43\,\%$", r"$57\,\%$", r"$4{,}3\,\%$", r"$0{,}43\,\%$"],
        "bonne": 0,
        "explication": r"""1. **Compter** : le carré a $100$ cases ; $4$ colonnes complètes de $10$ cases, puis $3$ cases : $4 \times 10 + 3 = 43$ cases coloriées (figure).
2. **Écrire la fraction** : $43$ cases sur $100$ : $\dfrac{43}{100}$ du carré.
3. **Lire le pourcentage** : $\dfrac{43}{100} = 43\,\%$ ; les cases blanches font $100 - 43 = 57$ cases, soit $57\,\%$ du carré.

::: resultat
$43\,\%$ du carré est colorié.
:::

::: attention Erreur fréquente
Donner la part blanche ($57\,\%$), ou mélanger les écritures : $43\,\% = 0{,}43$, ce n'est ni $4{,}3\,\%$ ni $0{,}43\,\%$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une grille de 25 cases",
        "partie": _P[0],
        "enonce": r"La grille est partagée en $25$ cases égales, dont $13$ sont coloriées (figure). La partie coloriée représente $52\,\%$ de la grille.",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **La fraction** : $13$ cases sur $25$ : $\dfrac{13}{25}$ de la grille (figure).
2. **Dénominateur $100$** : $25 \times 4 = 100$, donc $\dfrac{13}{25} = \dfrac{13 \times 4}{25 \times 4} = \dfrac{52}{100}$.
3. **Lire le pourcentage** : $\dfrac{52}{100} = 52\,\%$ ; chaque case vaut $4\,\%$ de la grille, et $13 \times 4 = 52$.

::: resultat
Vrai : $\dfrac{13}{25} = \dfrac{52}{100} = 52\,\%$.
:::

::: attention Erreur fréquente
Croire que $13$ cases font $13\,\%$ : la grille n'a pas $100$ cases mais $25$, et chaque case vaut $4\,\%$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les filles de la chorale",
        "partie": _P[1],
        "enonce": r"Dans une chorale de $40$ choristes, $26$ sont des filles (figure). Quel pourcentage des choristes sont des filles ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["65"],
        "acceptees": ["65"],
        "refusees": ["26", "35", "154", "6,5"],
        "placeholder": "pourcentage",
        "unite": "%",
        "explication": r"""1. **Partie sur tout** : $26$ filles sur $40$ choristes : $\dfrac{26}{40}$.
2. **Simplifier, puis viser $100$** : $\dfrac{26}{40} = \dfrac{13}{20}$, et $20 \times 5 = 100$ : $\dfrac{13}{20} = \dfrac{65}{100}$ (figure).
3. **Lire et contrôler** : $65\,\%$ de filles ; les $14$ garçons font $35\,\%$, et $65 + 35 = 100$.

::: resultat
$65\,\%$ des choristes sont des filles.
:::

::: attention Erreur fréquente
Répondre $26\,\%$ : $26$ est un nombre de filles, pas un pourcentage ; ou écrire $\dfrac{40}{26}$, le tout sur la partie.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Pourcentages et fractions",
        "partie": _P[0],
        "enonce": r"Associer chaque pourcentage à la fraction simplifiée qui lui est égale.",
        "gauche": [r"$20\,\%$", r"$4\,\%$", r"$28\,\%$", r"$64\,\%$"],
        "droite": [r"$\dfrac{1}{5}$", r"$\dfrac{1}{25}$", r"$\dfrac{7}{25}$", r"$\dfrac{16}{25}$"],
        "explication": r"""1. **Écrire sur $100$** : $20\,\% = \dfrac{20}{100}$ ; $4\,\% = \dfrac{4}{100}$ ; $28\,\% = \dfrac{28}{100}$ ; $64\,\% = \dfrac{64}{100}$ (figure).
2. **Simplifier** : $\dfrac{20}{100} = \dfrac{1}{5}$ (par $20$) ; $\dfrac{4}{100} = \dfrac{1}{25}$ (par $4$) ; $\dfrac{28}{100} = \dfrac{7}{25}$ (par $4$) ; $\dfrac{64}{100} = \dfrac{16}{25}$ (par $4$).
3. **Contrôler** : $25 \times 4 = 100$, donc $\dfrac{7}{25} = \dfrac{28}{100}$ et $\dfrac{16}{25} = \dfrac{64}{100}$ ; et $5 \times 20 = 100$, donc $\dfrac{1}{5} = \dfrac{20}{100}$.

::: resultat
$20\,\% = \dfrac{1}{5}$ ; $4\,\% = \dfrac{1}{25}$ ; $28\,\% = \dfrac{7}{25}$ ; $64\,\% = \dfrac{16}{25}$.
:::

::: attention Erreur fréquente
Confondre $4\,\%$ et $\dfrac{1}{4}$ : $\dfrac{1}{4} = \dfrac{25}{100} = 25\,\%$, alors que $4\,\% = \dfrac{1}{25}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le club d'équitation",
        "partie": _P[1],
        "enonce": r"Un club d'équitation compte $25$ cavaliers : $17$ filles et $8$ garçons ; $6$ cavaliers ont moins de $10$ ans (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"$68\,\%$ des cavaliers sont des filles.",
                  r"Les garçons représentent $8\,\%$ du club.",
                  r"La proportion de filles s'écrit $\dfrac{25}{17}$.",
                  r"$24\,\%$ des cavaliers ont moins de $10$ ans.",
                  r"Filles et garçons représentent ensemble $100\,\%$ du club."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Partie sur tout** : le tout, ce sont les $25$ cavaliers : filles $\dfrac{17}{25}$, garçons $\dfrac{8}{25}$, moins de $10$ ans $\dfrac{6}{25}$ ; $\dfrac{25}{17}$ serait le tout sur la partie.
2. **Dénominateur $100$** : $25 \times 4 = 100$ : $\dfrac{17}{25} = \dfrac{68}{100}$ ; $\dfrac{8}{25} = \dfrac{32}{100}$ ; $\dfrac{6}{25} = \dfrac{24}{100}$ (figure).
3. **Lire et contrôler** : $68\,\%$ de filles, $32\,\%$ de garçons (et non $8\,\%$), $24\,\%$ de moins de $10$ ans ; $68 + 32 = 100$ : filles et garçons forment tout le club.

::: resultat
Justes : $68\,\%$ des cavaliers sont des filles ; $24\,\%$ ont moins de $10$ ans ; filles et garçons font ensemble $100\,\%$ du club.
:::

::: attention Erreur fréquente
Prendre un effectif pour un pourcentage : $8$ garçons sur $25$ cavaliers, ce n'est pas $8\,\%$, mais $32\,\%$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : appliquer, comparer, nommer le tout
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La salle de spectacle",
        "partie": _P[2],
        "enonce": r"Une salle de spectacle de $260$ places est remplie à $30\,\%$ (figure). Combien de places sont occupées ?",
        "figure": "b1_enonce",
        "choix": [r"$78$", r"$182$", r"$230$", r"$7{,}8$"],
        "bonne": 0,
        "explication": r"""1. **Passer par $10\,\%$** : $10\,\%$ de $260$, c'est $260 \div 10 = 26$ places (figure).
2. **Multiplier** : $30\,\% = 3 \times 10\,\%$, donc $3 \times 26 = 78$ places.
3. **Contrôler** : $30\,\%$ est un peu moins que le tiers, et le tiers de $260$ vaut environ $87$ : $78$ est cohérent.

::: resultat
$78$ places sont occupées.
:::

::: attention Erreur fréquente
Enlever $30$ places ($260 - 30 = 230$) au lieu de prendre $30\,\%$, ou calculer les places vides : $70\,\%$, soit $182$ places.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le sac à dos soldé",
        "partie": _P[2],
        "enonce": r"Un sac à dos coûte $36\ \text{€}$. Il est soldé avec une remise de $25\,\%$ (figure). Avec la remise, on le paie $9\ \text{€}$.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **La remise** : $25\,\%$, c'est le quart : $36 \div 4 = 9\ \text{€}$ de remise (figure).
2. **Le prix payé** : $36 - 9 = 27\ \text{€}$ ; on paie $75\,\%$ du prix.
3. **Conclure** : $9\ \text{€}$ est le montant de la remise, pas le prix payé.

::: resultat
Faux : on paie $27\ \text{€}$ ; les $9\ \text{€}$ sont la remise.
:::

::: attention Erreur fréquente
Confondre la remise et le prix payé : avec une remise de $25\,\%$, on paie $75\,\%$ du prix.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les fraises du smoothie",
        "partie": _P[2],
        "enonce": r"Un smoothie de $360\ \text{g}$ contient $15\,\%$ de fraises (figure). Quelle masse de fraises contient-il ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["54"],
        "acceptees": ["54"],
        "refusees": ["5,4", "306", "345", "36"],
        "placeholder": "masse",
        "unite": "g",
        "explication": r"""1. **$10\,\%$** : $360 \div 10 = 36\ \text{g}$ (figure).
2. **$5\,\%$** : la moitié de $10\,\%$ : $36 \div 2 = 18\ \text{g}$.
3. **Additionner** : $15\,\% = 10\,\% + 5\,\%$, donc $36 + 18 = 54\ \text{g}$. Contrôle : $360 \times 15 \div 100 = 54$.

::: resultat
Le smoothie contient $54\ \text{g}$ de fraises.
:::

::: attention Erreur fréquente
Enlever $15\ \text{g}$ ($360 - 15 = 345$) au lieu de prendre $15\,\%$, ou s'arrêter à $10\,\%$ ($36\ \text{g}$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre équipes de handball",
        "partie": _P[3],
        "enonce": r"Quatre équipes de handball n'ont pas joué le même nombre de matchs (figure). Ranger les équipes de la plus grande part de victoires à la plus petite.",
        "figure": "b4_enonce",
        "etapes": [
            r"Équipe C : $8$ victoires sur $10$ matchs.",
            r"Équipe A : $27$ victoires sur $36$ matchs.",
            r"Équipe B : $14$ victoires sur $20$ matchs.",
            r"Équipe D : $11$ victoires sur $25$ matchs.",
        ],
        "explication": r"""1. **La part de victoires de chaque équipe** : C : $\dfrac{8}{10} = \dfrac{80}{100}$ ; A : $\dfrac{27}{36} = \dfrac{3}{4} = \dfrac{75}{100}$ ; B : $\dfrac{14}{20} = \dfrac{70}{100}$ ; D : $\dfrac{11}{25} = \dfrac{44}{100}$ (figure).
2. **Comparer les pourcentages** : $80\,\% > 75\,\% > 70\,\% > 44\,\%$.
3. **Ne pas comparer les victoires** : l'équipe A a le plus de victoires ($27$), mais elle a aussi joué le plus de matchs ; c'est l'équipe C qui a la plus grande part de victoires.

::: resultat
C ($80\,\%$), puis A ($75\,\%$), puis B ($70\,\%$), puis D ($44\,\%$).
:::

::: attention Erreur fréquente
Ranger selon le nombre de victoires ($27$, $14$, $11$, $8$) : des équipes qui n'ont pas joué le même nombre de matchs se comparent avec des pourcentages.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le menu végétarien",
        "partie": _P[4],
        "enonce": r"Un collège compte $440$ élèves, dont $220$ demi-pensionnaires. Le lundi, $60\,\%$ des demi-pensionnaires choisissent le menu végétarien (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Les demi-pensionnaires représentent $50\,\%$ des élèves.",
                  r"$132$ élèves choisissent le menu végétarien le lundi.",
                  r"$264$ élèves choisissent le menu végétarien le lundi.",
                  r"Le lundi, $60\,\%$ des élèves du collège mangent végétarien.",
                  r"Le lundi, $30\,\%$ des élèves du collège mangent végétarien."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Premier tout, les $440$ élèves** : $\dfrac{220}{440} = \dfrac{1}{2} = 50\,\%$ de demi-pensionnaires (figure).
2. **Second tout, les $220$ demi-pensionnaires** : $10\,\%$ de $220$, c'est $22$ ; $60\,\%$, c'est $6 \times 22 = 132$ élèves. Le nombre $264$ correspond à $60\,\%$ des $440$ élèves, ce qui n'est pas la question.
3. **Revenir au premier tout** : $\dfrac{132}{440} = \dfrac{3}{10} = \dfrac{30}{100}$ : $30\,\%$ des élèves du collège, et non $60\,\%$.

::: resultat
Justes : les demi-pensionnaires font $50\,\%$ des élèves ; $132$ élèves mangent végétarien le lundi ; c'est $30\,\%$ des élèves du collège.
:::

::: attention Erreur fréquente
Oublier de quoi l'on parle : $60\,\%$ des demi-pensionnaires, ce n'est pas $60\,\%$ des élèves du collège.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Pourcentages et proportions",
        "intro": "Comprendre « pour cent », passer d'un pourcentage à une fraction et calculer une proportion « partie sur tout ».",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Appliquer et comparer des pourcentages",
        "intro": "Calculer un pourcentage d'une quantité, une remise, comparer des groupes de tailles différentes et toujours nommer le tout.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
