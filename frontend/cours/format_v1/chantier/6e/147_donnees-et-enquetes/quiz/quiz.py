# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Données et enquêtes » (6e, notion 147).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (tableaux de données et d'effectifs, tableaux à double entrée, diagrammes en barres
dessinés sur leur graduation, droite graduée des critères, cartes des réponses, schémas du vocabulaire).
Vérifications : verif_quiz.py (sommes et cases effacées recalculées, conversions d'unités, filtrages refaits critère
par critère, défauts des diagrammes retrouvés sur leurs graduations, hauteurs des barres relues, appariements uniques).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_147", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 147,
    "titre": "Données et enquêtes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire, préparation, recueil
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Qu'est-ce qu'un individu ?",
        "partie": _P[0],
        "enonce": r"Au club de théâtre, Malik demande à chacun des $17$ membres combien de livres il a lus pendant les vacances ; il note les réponses dans un tableau (figure). Dans cette enquête, qu'est-ce qu'un **individu** ?",
        "figure": "a1_enonce",
        "choix": [r"Un membre du club de théâtre", r"Les $17$ membres du club", r"Le nombre de livres lus",
                  r"La réponse de Jade : $4$ livres"],
        "bonne": 0,
        "explication": r"""1. **La population** : ce sont tous ceux sur qui porte l'enquête, les $17$ membres du club (figure).
2. **Un individu** : c'est un seul élément de la population, un membre du club ; dans le tableau, il occupe une ligne.
3. **Les autres mots** : le nombre de livres lus est le caractère étudié ; « $4$ livres », la réponse de Jade, est une donnée.

::: resultat
Un individu est un membre du club de théâtre.
:::

::: attention Erreur fréquente
Confondre l'individu avec la population : les $17$ membres forment la population ; un individu, c'est un seul membre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un numéro de dossard",
        "partie": _P[0],
        "enonce": r"Lors d'un cross, les organisateurs relèvent le numéro de dossard de chaque coureur (figure). Ce numéro de dossard est un caractère quantitatif.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Quantitatif** : un caractère est quantitatif quand ses valeurs sont des quantités, que l'on peut additionner ou comparer (figure).
2. **Le dossard** : il s'écrit avec des chiffres, mais $208 + 315$ ne veut rien dire ; ce numéro sert seulement à reconnaître le coureur, comme un nom.
3. **Conclure** : c'est un caractère qualitatif.

::: resultat
Faux : le numéro de dossard est un caractère qualitatif ; additionner deux numéros n'a pas de sens.
:::

::: attention Erreur fréquente
Croire qu'un caractère est quantitatif dès qu'il s'écrit avec des chiffres : il faut que ce soit une quantité.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Plusieurs réponses permises",
        "partie": _P[1],
        "enonce": r"Au centre de loisirs, on demande aux $23$ enfants d'un groupe quels jeux de société ils aiment ; chacun coche **un ou deux** jeux. Le tableau donne le nombre de réponses pour chaque jeu (figure). Combien d'enfants ont coché deux jeux ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["31", "23", "54"],
        "placeholder": "nombre d'enfants",
        "unite": "enfants",
        "explication": r"""1. **Compter les réponses** : $6 + 5 + 9 + 11 = 31$ réponses, plus que les $23$ enfants : on compte des réponses, pas des enfants (figure).
2. **Une réponse par enfant** : chaque enfant a coché au moins un jeu, ce qui fait déjà $23$ réponses.
3. **Les réponses en plus** : $31 - 23 = 8$ ; chacune vient d'un enfant qui a coché un deuxième jeu.

::: resultat
$8$ enfants ont coché deux jeux.
:::

::: attention Erreur fréquente
Prendre la somme des réponses, $31$, pour le nombre d'enfants : quand plusieurs réponses sont permises, un enfant peut être compté deux fois.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des questions mal écrites",
        "partie": _P[1],
        "enonce": r"Ces questions d'enquête sont mal écrites. Associer chacune à son défaut.",
        "gauche": [r"« Lis-tu beaucoup ? »",
                   r"« Combien de temps dors-tu ? »",
                   r"« Quel est ton fruit préféré : pomme ou banane ? »",
                   r"« Quel sport pratiques-tu : football, judo, danse, natation, autre ? »"],
        "droite": [r"La réponse attendue n'est pas claire : « beaucoup » ne veut pas dire la même chose pour tous",
                   r"Il manque l'unité du nombre attendu",
                   r"Il manque des réponses prévues, avec une case « autre »",
                   r"On ne sait pas si l'on peut donner plusieurs réponses"],
        "explication": r"""1. **Une réponse claire** : *beaucoup* ne veut pas dire la même chose pour tous ; on demande plutôt « Combien de livres as-tu lus ce mois-ci ? » (figure).
2. **Le nombre et les réponses prévues** : pour le sommeil, on précise l'unité et ce que l'on mesure, « la nuit dernière, en heures et minutes » ; pour les fruits, deux réponses ne suffisent pas : on en prévoit d'autres et une case *autre*.
3. **Une ou plusieurs réponses** : un élève peut faire du judo et de la natation ; on écrit « une seule réponse » ou « plusieurs réponses possibles ».

::: resultat
*Lis-tu beaucoup ?* : réponse pas claire ; *Combien de temps dors-tu ?* : unité manquante ; *pomme ou banane* : réponses prévues manquantes ; *Quel sport pratiques-tu ?* : une ou plusieurs réponses ?
:::

::: attention Erreur fréquente
Croire qu'une liste de réponses suffit : il faut aussi dire si l'on peut en cocher plusieurs, sinon on ne sait plus si l'on compte des élèves ou des réponses.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le carnet du pluviomètre",
        "partie": _P[2],
        "enonce": r"Pendant cinq jours, la classe de Nora relève chaque matin à $8\ \text{h}$ le même pluviomètre et note la hauteur de pluie tombée (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"Mardi, il est tombé $7\ \text{mm}$ de pluie.",
                  r"Jeudi, il est tombé $1\ \text{mm}$ de moins que mercredi.",
                  r"En tout, il est tombé $40\ \text{mm}$ de pluie.",
                  r"Mardi est le jour le moins pluvieux.",
                  r"En tout, il est tombé $23{,}8\ \text{mm}$ de pluie."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Une seule unité** : deux relevés sont en centimètres ; $1\ \text{cm} = 10\ \text{mm}$, donc $0{,}7\ \text{cm} = 7\ \text{mm}$ et $1{,}1\ \text{cm} = 11\ \text{mm}$ (figure).
2. **Comparer** : en millimètres, $4$ ; $7$ ; $12$ ; $11$ ; $6$ : le jour le moins pluvieux est lundi ($4\ \text{mm}$), le plus pluvieux mercredi ($12\ \text{mm}$), et $12 - 11 = 1$.
3. **Le total** : $4 + 7 + 12 + 11 + 6 = 40\ \text{mm}$. Additionner les nombres du carnet sans convertir donne $23{,}8$, qui ne veut rien dire.

::: resultat
Justes : mardi, il est tombé $7\ \text{mm}$ ; jeudi, $1\ \text{mm}$ de moins que mercredi ; en tout, $40\ \text{mm}$ de pluie.
:::

::: attention Erreur fréquente
Comparer $0{,}7$ et $4$ sans regarder les unités : $0{,}7\ \text{cm}$ font $7\ \text{mm}$, plus que les $4\ \text{mm}$ de lundi.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : organiser, filtrer, présenter
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une case",
        "partie": _P[3],
        "enonce": r"Dans un centre de loisirs, les enfants des groupes Castors et Loutres ont choisi une activité : danse ou judo. Le tableau croise le groupe et l'activité (figure). Combien d'enfants du groupe Loutres ont choisi le judo ?",
        "figure": "b1_enonce",
        "choix": [r"$5$", r"$12$", r"$9$", r"$14$"],
        "bonne": 0,
        "explication": r"""1. **La ligne** : on choisit la ligne du groupe Loutres (figure).
2. **La colonne** : on choisit la colonne « judo ».
3. **Lire à l'intersection** : la case commune contient $5$. Contrôle : $12 + 5 = 17$, le total du groupe Loutres.

::: resultat
$5$ enfants du groupe Loutres ont choisi le judo.
:::

::: attention Erreur fréquente
Lire le total de la colonne, $14$ : il compte les enfants des deux groupes qui ont choisi le judo.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Au plus",
        "partie": _P[4],
        "enonce": r"Pour la soirée cinéma, on garde les films qui durent **au plus** $90\ \text{min}$. Le film « Le phare », qui dure exactement $90\ \text{min}$, est gardé.",
        "reponse": True,
        "explication": r"""1. **Le critère** : « au plus $90\ \text{min}$ » veut dire « $90\ \text{min}$ ou moins » (figure).
2. **Le film** : il dure $90\ \text{min}$ ; $90$ fait bien partie de « $90$ ou moins ».
3. **Comparer avec « moins de »** : le critère « moins de $90\ \text{min}$ » l'aurait exclu, car il demande une durée strictement plus petite que $90\ \text{min}$.

::: resultat
Vrai : « au plus $90\ \text{min}$ » accepte $90\ \text{min}$ ; le film est gardé.
:::

::: attention Erreur fréquente
Lire « au plus » comme « moins de » et exclure la valeur $90$ elle-même.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Regrouper des valeurs",
        "partie": _P[3],
        "enonce": r"On a demandé à $15$ élèves combien de minutes ils ont lu hier. Réponses : $25$ ; $5$ ; $40$ ; $15$ ; $30$ ; $10$ ; $45$ ; $20$ ; $0$ ; $35$ ; $15$ ; $50$ ; $20$ ; $10$ ; $30$. On les regroupe en trois catégories : moins de $15\ \text{min}$, de $15$ à $29\ \text{min}$, $30\ \text{min}$ ou plus. Quel est l'effectif de la catégorie « $30\ \text{min}$ ou plus » ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["4", "5", "15"],
        "placeholder": "effectif",
        "unite": "élèves",
        "explication": r"""1. **Le critère de la catégorie** : « $30\ \text{min}$ ou plus » contient $30$ lui-même (figure).
2. **Lire les réponses une à une** : $40$, $30$, $45$, $35$, $50$ et $30$ conviennent ; cela fait $6$ élèves.
3. **Contrôler** : moins de $15\ \text{min}$ : $5$, $10$, $0$ et $10$, soit $4$ élèves ; de $15$ à $29\ \text{min}$ : $25$, $15$, $20$, $15$ et $20$, soit $5$ élèves ; $4 + 5 + 6 = 15$, le nombre de réponses.

::: resultat
L'effectif de la catégorie « $30\ \text{min}$ ou plus » est $6$.
:::

::: attention Erreur fréquente
Oublier les deux réponses égales à $30$ et trouver $4$ : « $30$ ou plus » les contient.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Vérifier un diagramme",
        "partie": _P[5],
        "enonce": r"Quatre élèves ont représenté les mêmes données, les voix obtenues par trois projets A, B et C, par un diagramme en barres (figure). Associer chaque diagramme à ce que l'on peut en dire.",
        "figure": "b4_enonce",
        "gauche": [r"Le diagramme 1", r"Le diagramme 2", r"Le diagramme 3", r"Le diagramme 4"],
        "droite": [r"La graduation ne part pas de $0$",
                   r"Rien à corriger",
                   r"Il manque le titre de l'axe : on ne sait pas ce qui est compté",
                   r"La graduation n'est pas régulière"],
        "explication": r"""1. **Ce qu'il faut toujours** : un titre pour l'axe (ce que l'on compte) et une graduation régulière qui part de $0$ (figure).
2. **Vérifier chaque diagramme** : le diagramme 1 commence à $2$ ; le diagramme 3 n'a pas de titre d'axe ; dans le diagramme 4, les nombres $0$, $1$, $2$, $4$, $6$ sont à égale distance alors que leurs écarts sont $1$, $1$, $2$ et $2$.
3. **Le diagramme 2** : un titre d'axe et une graduation $0$, $2$, $4$, $6$ régulière : rien à corriger.

::: resultat
Diagramme 1 : la graduation ne part pas de $0$ ; diagramme 2 : rien à corriger ; diagramme 3 : il manque le titre de l'axe ; diagramme 4 : la graduation n'est pas régulière.
:::

::: attention Erreur fréquente
Ne regarder que la hauteur des barres : il faut lire les nombres de l'axe, leur point de départ et leurs écarts.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir une randonnée",
        "partie": _P[4],
        "enonce": r"Pour la sortie du club de marche, on cherche une randonnée d'**au plus** $12\ \text{km}$, qui dure **moins de** $4\ \text{h}$ et qui fait une boucle (retour au point de départ). Voici les six randonnées proposées, désignées par leur lieu (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Après le critère de longueur, il reste $5$ randonnées.",
                  r"La randonnée des Sapins est gardée.",
                  r"À la fin, il reste $3$ randonnées.",
                  r"La randonnée de la Cascade est gardée.",
                  r"La randonnée du Vallon est gardée."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Longueur d'au plus $12\ \text{km}$** : on barre les Crêtes ($14\ \text{km}$) ; la Cascade et les Sapins ($12\ \text{km}$) restent ; il reste $5$ randonnées (figure).
2. **Les critères suivants, sur les lignes restantes** : moins de $4\ \text{h}$ : on barre la Cascade, qui dure $4\ \text{h}$ pile ; en boucle : on barre le Vallon.
3. **Ce qui reste** : le Moulin, les Étangs et les Sapins, soit $3$ randonnées.

::: resultat
Justes : après le critère de longueur, il reste $5$ randonnées ; la randonnée des Sapins est gardée ; à la fin, il reste $3$ randonnées.
:::

::: attention Erreur fréquente
Garder la Cascade : « moins de $4\ \text{h}$ » exclut $4\ \text{h}$ pile, alors que « au plus $12\ \text{km}$ » accepte $12\ \text{km}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire, préparation et recueil d'une enquête",
        "intro": "Reconnaître population, individu, caractère et donnée, écrire une bonne question d'enquête, recueillir des mesures comparables.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Organiser, filtrer, présenter et conclure",
        "intro": "Lire un tableau à double entrée, regrouper des valeurs, filtrer selon des critères, vérifier un diagramme en barres.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
