# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Proportionnalité et pourcentages » (5e, notion 271).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (tableaux de proportionnalité, tableau des situations, barres de pourcentage, grille de
tomates, carte graduée, plan du parc).
Vérifications : verif_quiz.py (quotients, quatrièmes proportionnelles, pourcentages et échelles recalculés ; égalités
des corrigés et des figures recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à IV du cours (cours_266.txt) ; quiz _P[0:2] et _P[2:4].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_271", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 271,
    "titre": "Proportionnalité et pourcentages",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : reconnaître, quatrième proportionnelle
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le prix des noix",
        "partie": _P[0],
        "enonce": r"Ce tableau donne le prix de noix en fonction de leur masse (figure). C’est un tableau de proportionnalité.",
        "figure": "a1_enonce",
        "reponse": True,
        "explication": r"""1. **La méthode** : dans chaque colonne, on calcule « prix $\div$ masse » (figure).
2. **Les quotients** : $13 \div 2 = 6{,}5$ ; $19{,}5 \div 3 = 6{,}5$ ; $32{,}5 \div 5 = 6{,}5$.
3. **Conclure** : les quotients sont tous égaux : c’est un tableau de proportionnalité, de coefficient $6{,}5$ ; les noix coûtent $6{,}50$ € le kg.

::: resultat
Vrai : le coefficient de proportionnalité est $6{,}5$.
:::

::: attention Erreur fréquente
Vérifier une seule colonne : tous les quotients doivent être égaux ; un seul différent suffit à refuser la proportionnalité.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le prix des croissants",
        "partie": _P[1],
        "enonce": r"$6$ croissants coûtent $6{,}60$ €. Le prix est proportionnel au nombre de croissants. Combien coûtent $10$ croissants ?",
        "choix": [r"$11$ €", r"$10{,}60$ €", r"$13{,}20$ €", r"$1{,}10$ €"],
        "bonne": 0,
        "explication": r"""1. **Passer par l’unité** : un croissant coûte $6{,}60 \div 6 = 1{,}10$ € (figure).
2. **Multiplier** : $10$ croissants coûtent $10 \times 1{,}10 = 11$ €.
3. **Contrôler** : $10$ croissants, c’est un peu moins que le double de $6$ ; et $11$ € est un peu moins que $2 \times 6{,}60 = 13{,}20$ €.

::: resultat
$11$ €
:::

::: attention Erreur fréquente
Ajouter $4$ aux deux lignes, ce qui donne $6{,}60 + 4 = 10{,}60$ € : on multiplie par le prix d’un croissant, on n’ajoute pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Proportionnel ou non ?",
        "partie": _P[0],
        "enonce": r"Cocher toutes les situations de proportionnalité.",
        "choix": [
            r"Le prix de gommes vendues $0{,}80$ € pièce, en fonction du nombre de gommes.",
            r"La taille d’un enfant en fonction de son âge.",
            r"Le prix d’une course en VTC : $3$ € de prise en charge, puis $1{,}50$ € par km.",
            r"Le périmètre d’un carré en fonction de la longueur de son côté.",
            r"La distance parcourue par un cycliste qui roule toujours à $15$ km/h, en fonction de la durée.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Chercher un même coefficient** : passe-t-on toujours d’une grandeur à l’autre en multipliant par un même nombre ? (figure)
2. **Les situations proportionnelles** : prix $= 0{,}80 \times$ nombre de gommes ; périmètre $= 4 \times$ côté ; distance $= 15 \times$ durée en heures.
3. **Les autres** : la taille ne double pas quand l’âge double ; le VTC coûte $4{,}50$ € pour $1$ km mais $6$ € pour $2$ km, à cause des $3$ € fixes.

::: resultat
Vraies : les gommes ; le périmètre du carré ; le cycliste à vitesse constante.
:::

::: attention Erreur fréquente
Choisir le VTC parce que le prix augmente avec la distance : un montant fixe empêche la proportionnalité.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le débit d’un robinet",
        "partie": _P[1],
        "enonce": r"Un robinet verse $18$ L d’eau en $4$ min, toujours au même débit (figure). Quel volume verse-t-il en $10$ min ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["45"],
        "placeholder": "volume en L",
        "unite": "L",
        "acceptees": ["45"],
        "refusees": ["24", "72", "40"],
        "explication": r"""1. **Le volume en une minute** : $18 \div 4 = 4{,}5$ L (figure).
2. **Pour $10$ min** : $10 \times 4{,}5 = 45$ L.
3. **Autre chemin** : $8$ min donnent $2 \times 18 = 36$ L et $2$ min donnent $18 \div 2 = 9$ L ; en $8 + 2 = 10$ min, on obtient $36 + 9 = 45$ L.

::: resultat
$45$ L
:::

::: attention Erreur fréquente
Ajouter $6$ des deux côtés, ce qui donne $18 + 6 = 24$ L : on passe de $4$ à $10$ min en multipliant par $2{,}5$, pas en ajoutant $6$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Combiner des colonnes",
        "partie": _P[1],
        "enonce": r"$3$ bouteilles de jus coûtent $4{,}20$ € et $5$ bouteilles coûtent $7$ €. Le prix est proportionnel au nombre de bouteilles. Associer chaque quantité à son prix.",
        "gauche": [r"$8$ bouteilles", r"$2$ bouteilles", r"$15$ bouteilles", r"$10$ bouteilles"],
        "droite": [r"$11{,}20$ €", r"$2{,}80$ €", r"$21$ €", r"$14$ €"],
        "explication": r"""1. **Additionner ou soustraire des colonnes** : $8 = 3 + 5$, donc $4{,}20 + 7 = 11{,}20$ € ; $2 = 5 - 3$, donc $7 - 4{,}20 = 2{,}80$ € (figure).
2. **Multiplier une colonne** : $15 = 3 \times 5$, donc $3 \times 7 = 21$ € ; $10 = 2 \times 5$, donc $2 \times 7 = 14$ €.
3. **Contrôler par l’unité** : une bouteille coûte $7 \div 5 = 1{,}40$ € ; $8 \times 1{,}40 = 11{,}20$ ; $2 \times 1{,}40 = 2{,}80$ ; $15 \times 1{,}40 = 21$ ; $10 \times 1{,}40 = 14$.

::: resultat
$8$ bouteilles : $11{,}20$ € ; $2$ bouteilles : $2{,}80$ € ; $15$ bouteilles : $21$ € ; $10$ bouteilles : $14$ €.
:::

::: attention Erreur fréquente
Additionner les prix quand les quantités se multiplient : $15$ bouteilles, c’est $3$ fois $5$ bouteilles, donc $3 \times 7 = 21$ €, et non $4{,}20 + 7$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : pourcentages et échelles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les tomates mûres",
        "partie": _P[2],
        "enonce": r"Sur les $20$ tomates d’une cagette, $13$ sont mûres. Quelle est la proportion de tomates mûres, en pourcentage ?",
        "choix": [r"$65\,\%$", r"$13\,\%$", r"$35\,\%$", r"$20\,\%$"],
        "bonne": 0,
        "explication": r"""1. **La proportion** : partie sur total, $\dfrac{13}{20}$ (figure).
2. **Dénominateur $100$** : $\dfrac{13}{20} = \dfrac{13 \times 5}{20 \times 5} = \dfrac{65}{100}$.
3. **Conclure** : $\dfrac{65}{100} = 65\,\%$ ; les $7$ autres tomates font $35\,\%$.

::: resultat
$65\,\%$
:::

::: attention Erreur fréquente
Répondre $13\,\%$ : $13$ tomates sur $20$, ce n’est pas $13$ sur $100$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les trois quarts",
        "partie": _P[2],
        "enonce": r"$75\,\%$ de $48$ €, c’est $12$ €.",
        "reponse": False,
        "explication": r"""1. **$75\,\%$, ce sont les trois quarts** : on partage $48$ € en $4$ quarts de $48 \div 4 = 12$ € (figure).
2. **Prendre trois quarts** : $3 \times 12 = 36$ €.
3. **Conclure** : $75\,\%$ de $48$ € font $36$ € ; $12$ € n’en est que le quart, soit $25\,\%$.

::: resultat
Faux : $75\,\%$ de $48$ € font $36$ €.
:::

::: attention Erreur fréquente
Confondre le quart ($25\,\%$) et les trois quarts ($75\,\%$) ; contrôle : $48 \times \dfrac{75}{100} = 36$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un vélo plus cher",
        "partie": _P[2],
        "enonce": r"Un vélo coûte $240$ €. Son prix augmente de $5\,\%$. Quel est son nouveau prix ?",
        "nature": "nombre",
        "reponses": ["252"],
        "placeholder": "prix en €",
        "unite": "€",
        "acceptees": ["252"],
        "refusees": ["12", "245", "228"],
        "explication": r"""1. **Le montant de la hausse** : $240 \times \dfrac{5}{100} = 12$ € (figure).
2. **Mentalement** : $10\,\%$ de $240$ €, c’est $24$ € ; $5\,\%$ en est la moitié, $12$ €.
3. **Ajouter** : c’est une augmentation : $240 + 12 = 252$ €.

::: resultat
$252$ €
:::

::: attention Erreur fréquente
Répondre $12$ € (la hausse seule) ou ajouter $5$ € : $5\,\%$, c’est $5$ € pour $100$ €, donc $12$ € pour $240$ €.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L’échelle d’une carte",
        "partie": _P[3],
        "enonce": r"Sur une carte, une piste cyclable de $6$ km mesure $12$ cm. Remettre dans l’ordre les étapes pour trouver l’échelle de la carte.",
        "etapes": [
            r"Convertir la longueur réelle en cm : $6 \text{ km} = 600\,000 \text{ cm}.$",
            r"Chercher ce que représente $1$ cm de la carte : $600\,000 \div 12 = 50\,000.$",
            r"Conclure : l’échelle est $\dfrac{1}{50\,000}.$",
            r"Contrôler : $12 \times 50\,000 = 600\,000.$",
        ],
        "explication": r"""1. **La même unité** : $6$ km $= 600\,000$ cm (figure).
2. **Ce que représente $1$ cm** : $600\,000 \div 12 = 50\,000$ cm : l’échelle est $\dfrac{1}{50\,000}$.
3. **Contrôler** : $12 \times 50\,000 = 600\,000$ cm, soit bien $6$ km.

::: resultat
$\dfrac{1}{50\,000}$
:::

::: attention Erreur fréquente
Diviser $6$ par $12$ sans convertir : l’échelle compare deux longueurs exprimées dans la même unité.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La maquette du voilier",
        "partie": _P[3],
        "enonce": r"Une maquette de voilier est à l’échelle $\dfrac{1}{40}$. Elle mesure $30$ cm de long. Cocher toutes les affirmations justes.",
        "choix": [
            r"Le vrai voilier mesure $12$ m de long.",
            r"$1$ cm de la maquette représente $40$ m.",
            r"Le mât réel, haut de $16$ m, mesure $40$ cm sur la maquette.",
            r"Les longueurs de la maquette sont proportionnelles aux longueurs réelles.",
            r"La maquette est $40$ fois plus grande que le voilier.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Lire l’échelle** : $1$ cm de la maquette représente $40$ cm réels (figure).
2. **Calculer** : voilier : $30 \times 40 = 1\,200$ cm, soit $12$ m ; mât : $16$ m $= 1\,600$ cm et $1\,600 \div 40 = 40$ cm.
3. **Les erreurs** : $1$ cm représente $40$ cm, et non $40$ m ; la maquette est $40$ fois plus petite, pas plus grande.

::: resultat
Vraies : le voilier mesure $12$ m ; le mât mesure $40$ cm sur la maquette ; les longueurs sont proportionnelles.
:::

::: attention Erreur fréquente
Changer d’unité en cours de route : l’échelle $\dfrac{1}{40}$ relie deux longueurs dans la même unité, $1$ cm pour $40$ cm.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et calculer",
        "intro": "Reconnaître un tableau ou une situation de proportionnalité, calculer une quatrième proportionnelle.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Pourcentages et échelles",
        "intro": "Exprimer une proportion en pourcentage, appliquer un pourcentage, lire et trouver une échelle.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
