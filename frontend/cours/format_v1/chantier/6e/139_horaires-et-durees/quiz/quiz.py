# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Horaires et durées » (6e, notion 139).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (horloges aux aiguilles placées exactement : 30° par heure et 0,5° par minute pour la
petite, 6° par minute pour la grande ; frises chronologiques avec les étapes par les heures rondes ; barres de durées
à l'échelle ; tableaux des conversions ; fiche horaire de navettes).
Vérifications : verif_quiz.py (lectures d'horloge recalculées à partir des angles dessinés ; durées, horaires et
conversions recalculés en minutes ou en secondes, en fractions exactes ; passage de minuit ; fiche horaire relue).
Unités écrites dans les formules ($19\ \text{h}\ 40$, $2\ \text{h}\ 55\ \text{min}$) : l'unité ne passe jamais seule à
la ligne.
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_139", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 139,
    "titre": "Horaires et durées",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : horaires, horloges et unités
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une horloge",
        "partie": _P[0],
        "enonce": r"Le matin, Inaya regarde l'horloge de la cuisine (figure). Quelle heure est-il ?",
        "figure": "a1_enonce",
        "choix": [r"$5\ \text{h}\ 40$", r"$6\ \text{h}\ 40$", r"$8\ \text{h}\ 28$", r"$5\ \text{h}\ 08$"],
        "bonne": 0,
        "explication": r"""1. **La petite aiguille** donne les heures : elle est entre le $5$ et le $6$ ; le dernier nombre dépassé est le $5$, donc $5\ \text{h}$ (figure).
2. **La grande aiguille** donne les minutes : elle est sur le $8$, et on compte $5$ minutes d'un nombre au suivant : $8 \times 5 = 40\ \text{min}$.
3. **Lire l'heure** : $5\ \text{h}$ et $40\ \text{min}$, soit $5\ \text{h}\ 40$.

::: resultat
Il est $5\ \text{h}\ 40$.
:::

::: attention Erreur fréquente
Lire « $6\ \text{h}$ » parce que la petite aiguille est plus près du $6$ : elle n'a pas encore atteint le $6$, il est donc toujours $5$ heures passées.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Horaire ou durée",
        "partie": _P[0],
        "enonce": r"Dans la phrase « Le marché ouvre à $7\ \text{h}\ 30$ », l'information $7\ \text{h}\ 30$ est une durée.",
        "reponse": False,
        "explication": r"""1. **Poser la bonne question** : la phrase répond à « à quelle heure le marché ouvre-t-il ? » (figure).
2. **Un horaire** est un instant : un point sur la frise du temps.
3. **Une durée** est un temps écoulé entre deux instants, elle répond à « combien de temps ? » ; ce n'est pas le cas ici.

::: resultat
Faux : $7\ \text{h}\ 30$ est un horaire, l'instant où le marché ouvre.
:::

::: attention Erreur fréquente
Penser qu'une écriture avec « h » est toujours une durée : il faut regarder si on parle d'un instant ou d'un temps écoulé.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fractions d'heure",
        "partie": _P[1],
        "enonce": r"Combien de secondes y a-t-il dans trois quarts d'heure ?",
        "nature": "nombre",
        "reponses": ["2700"],
        "acceptees": ["2700"],
        "refusees": ["45", "75", "4500", "7500"],
        "placeholder": "nombre de secondes",
        "unite": "s",
        "explication": r"""1. **Trois quarts d'heure en minutes** : un quart d'heure dure $15\ \text{min}$, donc $3 \times 15 = 45\ \text{min}$ (figure).
2. **La relation** : $1\ \text{min} = 60\ \text{s}$.
3. **En secondes** : $45 \times 60 = 2\,700\ \text{s}$.

::: resultat
Trois quarts d'heure durent $2\,700$ secondes.
:::

::: attention Erreur fréquente
S'arrêter aux minutes ($45$), ou compter $100$ secondes par minute ($4\,500$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Relations entre les unités",
        "partie": _P[1],
        "enonce": r"Associer chaque durée à la durée qui lui est égale.",
        "gauche": [r"$11\ \text{min}$", r"$7\ \text{h}$", r"$3$ jours", r"$6$ semaines"],
        "droite": [r"$660\ \text{s}$", r"$420\ \text{min}$", r"$72\ \text{h}$", r"$42$ jours"],
        "explication": r"""1. **Les relations** : $1\ \text{min} = 60\ \text{s}$ ; $1\ \text{h} = 60\ \text{min}$ ; $1$ jour $= 24\ \text{h}$ ; $1$ semaine $= 7$ jours (figure).
2. **Multiplier** : $11 \times 60 = 660$ ; $7 \times 60 = 420$ ; $3 \times 24 = 72$ ; $6 \times 7 = 42$.
3. **Associer** : chaque durée va avec le résultat calculé dans la bonne unité.

::: resultat
$11\ \text{min} = 660\ \text{s}$ ; $7\ \text{h} = 420\ \text{min}$ ; $3$ jours $= 72\ \text{h}$ ; $6$ semaines $= 42$ jours.
:::

::: attention Erreur fréquente
Multiplier toujours par $60$ : on passe des jours aux heures avec $24$, et des semaines aux jours avec $7$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'heure du soir",
        "partie": _P[0],
        "enonce": r"Sacha rentre de l'entraînement de judo le soir. L'horloge de l'entrée indique l'heure de son retour (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"La petite aiguille a dépassé le $6$",
            r"La grande aiguille indique $55$ minutes",
            r"Sacha rentre à $18\ \text{h}\ 55$",
            r"Sacha rentre à $19\ \text{h}\ 55$",
            r"Sacha rentre à $18\ \text{h}\ 11$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La petite aiguille** : elle a dépassé le $6$ et elle est presque sur le $7$ ; le dernier nombre dépassé est le $6$ (figure).
2. **La grande aiguille** : elle est sur le $11$, soit $11 \times 5 = 55\ \text{min}$ ; l'horloge indique $6\ \text{h}\ 55$.
3. **Le soir** : on ajoute $12\ \text{h}$ : $6 + 12 = 18$, Sacha rentre à $18\ \text{h}\ 55$.

::: resultat
Justes : la petite aiguille a dépassé le $6$ ; la grande aiguille indique $55$ minutes ; Sacha rentre à $18\ \text{h}\ 55$.
:::

::: attention Erreur fréquente
Prendre le nombre le plus proche de la petite aiguille ($7$, d'où $19\ \text{h}\ 55$), ou lire le nombre montré par la grande aiguille comme des minutes ($11$ au lieu de $55$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : convertir et calculer
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des heures en minutes",
        "partie": _P[2],
        "enonce": r"Combien de minutes y a-t-il dans $4\ \text{h}\ 45\ \text{min}$ ?",
        "choix": [r"$285\ \text{min}$", r"$445\ \text{min}$", r"$49\ \text{min}$", r"$240\ \text{min}$"],
        "bonne": 0,
        "explication": r"""1. **Vers une unité plus petite, on multiplie** : $1\ \text{h} = 60\ \text{min}$ (figure).
2. **Les heures en minutes** : $4 \times 60 = 240\ \text{min}$.
3. **Ajouter les minutes** : $240 + 45 = 285\ \text{min}$.

::: resultat
$4\ \text{h}\ 45\ \text{min} = 285\ \text{min}$.
:::

::: attention Erreur fréquente
Écrire $445\ \text{min}$ comme si une heure valait $100$ minutes, ou oublier les $45\ \text{min}$ ($240$).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un horaire de fin",
        "partie": _P[3],
        "enonce": r"Un atelier commence à $13\ \text{h}\ 25$ et dure $1\ \text{h}\ 40\ \text{min}$. Il se termine à $15\ \text{h}\ 05$.",
        "reponse": True,
        "explication": r"""1. **Fin = début + durée** : $13\ \text{h}\ 25 + 1\ \text{h}\ 40\ \text{min} = 14\ \text{h}\ 65\ \text{min}$ (figure).
2. **Convertir** : $65\ \text{min} = 1\ \text{h}\ 5\ \text{min}$, donc $14\ \text{h}\ 65\ \text{min} = 15\ \text{h}\ 05$.
3. **Vérifier sur la frise** : $35\ \text{min}$ jusqu'à $14\ \text{h}$, $1\ \text{h}$ jusqu'à $15\ \text{h}$, puis $5\ \text{min}$ : en tout $1\ \text{h}\ 40\ \text{min}$.

::: resultat
Vrai : l'atelier se termine à $15\ \text{h}\ 05$.
:::

::: attention Erreur fréquente
Laisser $14\ \text{h}\ 65$ : un horaire a toujours moins de $60$ minutes, on convertit $60\ \text{min}$ en $1\ \text{h}$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des paquets de 60",
        "partie": _P[2],
        "enonce": r"Une vidéo dure $1\,000$ secondes. Combien de minutes complètes contient-elle ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16"],
        "refusees": ["10", "17", "16,7", "100"],
        "placeholder": "nombre de minutes",
        "unite": "min",
        "explication": r"""1. **Vers une unité plus grande** : on fait des paquets de $60$ secondes, avec la division euclidienne par $60$ (figure).
2. **Diviser** : $16 \times 60 = 960$ et $17 \times 60 = 1\,020$ ; donc $1\,000 = 16 \times 60 + 40$.
3. **Lire** : le quotient $16$ donne les minutes complètes ; le reste $40$ donne les secondes en plus.

::: resultat
La vidéo contient $16$ minutes complètes ($1\,000\ \text{s} = 16\ \text{min}\ 40\ \text{s}$).
:::

::: attention Erreur fréquente
Diviser par $100$ ($10$) : une minute compte $60$ secondes ; ou arrondir à $17$ alors que la $17^\text{e}$ minute n'est pas complète.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des durées",
        "partie": _P[2],
        "enonce": r"Ranger ces durées de la plus courte à la plus longue.",
        "etapes": [
            r"$1{,}1\ \text{h}$",
            r"$1\ \text{h}\ 8\ \text{min}$",
            r"$4\,140\ \text{s}$",
            r"$71\ \text{min}$",
            r"$1{,}35\ \text{h}$",
        ],
        "explication": r"""1. **Une seule unité, la minute** : on convertit chaque durée en minutes (figure).
2. **Convertir** : $1{,}1\ \text{h} = 60 + 0{,}1 \times 60 = 66\ \text{min}$ ; $1\ \text{h}\ 8\ \text{min} = 68\ \text{min}$ ; $4\,140 \div 60 = 69\ \text{min}$ ; $1{,}35\ \text{h} = 60 + 0{,}35 \times 60 = 81\ \text{min}$.
3. **Ranger** : $66 < 68 < 69 < 71 < 81$.

::: resultat
$1{,}1\ \text{h} < 1\ \text{h}\ 8\ \text{min} < 4\,140\ \text{s} < 71\ \text{min} < 1{,}35\ \text{h}$.
:::

::: attention Erreur fréquente
Lire $1{,}1\ \text{h}$ comme $1\ \text{h}\ 10\ \text{min}$ : $0{,}1\ \text{h} = 0{,}1 \times 60 = 6\ \text{min}$, donc $1{,}1\ \text{h}$ est la plus courte.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La fiche horaire des navettes",
        "partie": _P[3],
        "enonce": r"Voici la fiche horaire des navettes qui vont de la mairie au stade (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le trajet de la mairie au stade dure $39\ \text{min}$",
            r"Les navettes partent de la mairie toutes les $45\ \text{min}$",
            r"Pour arriver au stade avant $15\ \text{h}\ 30$, il faut partir de la mairie au plus tard à $14\ \text{h}\ 37$",
            r"Le trajet de la mairie au stade dure $79\ \text{min}$",
            r"La navette qui part de la mairie à $15\ \text{h}\ 22$ arrive au stade avant $16\ \text{h}$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire la fiche** : une ligne par arrêt, une colonne par navette ; la navette 1 part de la mairie à $13\ \text{h}\ 52$ et arrive au stade à $14\ \text{h}\ 31$ (figure).
2. **La durée du trajet** : $8\ \text{min}$ jusqu'à $14\ \text{h}$, puis $31\ \text{min}$ : $39\ \text{min}$ (de même pour les autres navettes) ; entre deux départs : $13\ \text{h}\ 52 \to 14\ \text{h}\ 37 \to 15\ \text{h}\ 22$, soit $45\ \text{min}$ chaque fois.
3. **Choisir une navette** : celle de $14\ \text{h}\ 37$ arrive à $15\ \text{h}\ 16$, avant $15\ \text{h}\ 30$ ; celle de $15\ \text{h}\ 22$ arrive à $16\ \text{h}\ 01$, trop tard, et après $16\ \text{h}$.

::: resultat
Justes : le trajet de la mairie au stade dure $39\ \text{min}$ ; les navettes partent de la mairie toutes les $45\ \text{min}$ ; pour arriver avant $15\ \text{h}\ 30$, il faut partir au plus tard à $14\ \text{h}\ 37$.
:::

::: attention Erreur fréquente
Soustraire les horaires comme des nombres ($1\,431 - 1\,352 = 79$) : on avance jusqu'à l'heure ronde, puis on ajoute les étapes.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Horaires, horloges et unités",
        "intro": "Distinguer un horaire et une durée, lire l'heure sur une horloge, connaître les unités de durée et les fractions d'heure.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Convertir et calculer",
        "intro": "Convertir des durées (paquets de 60, écriture décimale), calculer un horaire de fin, ranger des durées et lire une fiche horaire.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
