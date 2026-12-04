# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Proportionnalité et échelles » (6e, notion 134).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (tableaux de proportionnalité avec flèches « fois plus, fois moins » et coefficient,
correspondances fléchées, tableau des règles, échelles graphiques, barres de prix à l'échelle).
Vérifications : verif_quiz.py (coefficients et valeurs manquantes recalculés en fractions exactes, tableaux des
figures relus, prix au kilogramme, échelles et conversions, appariements et rangement uniques).
Parties = sections I à VI du cours (cours_136.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_134", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 134,
    "titre": "Proportionnalité et échelles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : reconnaître et représenter
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le coefficient",
        "partie": _P[0],
        "enonce": r"Un robinet débite $12$ L d'eau par minute, toujours au même rythme. Combien de litres coulent en $5$ minutes ?",
        "choix": [r"$60$ L", r"$17$ L", r"$2{,}4$ L", r"$120$ L"],
        "bonne": 0,
        "explication": r"""1. **Le coefficient** : chaque minute, $12$ L coulent ; on multiplie la durée (en min) par $12$ (figure).
2. **Calculer** : $5 \times 12 = 60$ L.
3. **Fois plus** : $5$ minutes, c'est $5$ fois plus qu'une minute, donc $5$ fois plus d'eau.

::: resultat
En $5$ minutes, $60$ L coulent.
:::

::: attention Erreur fréquente
Additionner $12 + 5 = 17$ : les deux grandeurs sont proportionnelles, on **multiplie**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tester un tableau",
        "partie": _P[1],
        "enonce": r"Dans ce tableau (figure), le prix est proportionnel au nombre de carnets.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Le prix d'un carnet** : $4{,}60 \div 4 = 1{,}15$ € et $6{,}90 \div 6 = 1{,}15$ € (figure).
2. **Pour $10$ carnets** : $11 \div 10 = 1{,}10$ €, ce n'est plus $1{,}15$ €.
3. **Conclure** : le prix d'un carnet n'est pas toujours le même, le tableau n'est pas proportionnel.

::: resultat
Faux : pour être proportionnel, $10$ carnets devraient coûter $10 \times 1{,}15 = 11{,}50$ €.
:::

::: attention Erreur fréquente
S'arrêter aux colonnes de $4$ et de $6$ carnets : il faut vérifier **toutes** les colonnes du tableau.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fois plus",
        "partie": _P[0],
        "enonce": r"$4$ boîtes de thé identiques pèsent $360$ g. Combien de grammes pèsent $12$ boîtes ?",
        "nature": "nombre",
        "reponses": ["1080"],
        "acceptees": ["1080"],
        "refusees": ["368", "1440", "90", "4320"],
        "placeholder": "nombre de grammes",
        "explication": r"""1. **Le rapport** : $12$ boîtes, c'est $3$ fois plus que $4$ boîtes, car $4 \times 3 = 12$ (figure).
2. **Fois plus** : la masse est $3$ fois plus grande, $360 \times 3 = 1\,080$ g.
3. **Contrôler par l'unité** : une boîte pèse $360 \div 4 = 90$ g, et $12 \times 90 = 1\,080$ g.

::: resultat
$12$ boîtes pèsent $1\,080$ g.
:::

::: attention Erreur fréquente
Ajouter $8$ boîtes et $8$ g ($368$ g) : on multiplie les deux grandeurs par le même nombre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des flèches",
        "partie": _P[2],
        "enonce": r"Une imprimante imprime $18$ pages par minute. Associer chaque durée au nombre de pages imprimées.",
        "gauche": [r"$2$ min", r"$5$ min", r"$0{,}5$ min", r"$10$ min"],
        "droite": [r"$36$ pages", r"$90$ pages", r"$9$ pages", r"$180$ pages"],
        "explication": r"""1. **Le coefficient** : en $1$ min, $18$ pages ; pour chaque durée, on multiplie par $18$ (figure).
2. **Calculer** : $2 \times 18 = 36$ ; $5 \times 18 = 90$ ; $10 \times 18 = 180$.
3. **La demi-minute** : $0{,}5$ min, c'est $2$ fois moins qu'une minute, donc $18 \div 2 = 9$ pages.

::: resultat
$2$ min $\longrightarrow$ $36$ pages ; $5$ min $\longrightarrow$ $90$ pages ; $0{,}5$ min $\longrightarrow$ $9$ pages ; $10$ min $\longrightarrow$ $180$ pages.
:::

::: attention Erreur fréquente
Lire $0{,}5$ min comme $5$ min : une demi-minute donne moins de $18$ pages.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Proportionnel ou non ?",
        "partie": _P[1],
        "enonce": r"Cocher les situations où les deux grandeurs sont proportionnelles.",
        "choix": [
            r"Le prix et le nombre de litres d'essence, à $1{,}85$ € le litre",
            r"Le périmètre d'un carré et la longueur de son côté",
            r"La distance et la durée, pour un train qui roule toujours à $120$ km/h",
            r"Le prix et le nombre de films, avec un abonnement de $15$ € par mois plus $2$ € par film",
            r"Le prix et le nombre de tickets, quand un ticket coûte $1{,}70$ € et le carnet de $10$ tickets $14$ €",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Chercher une règle « toujours le même nombre »** : prix $= 1{,}85 \times$ litres ; périmètre $= 4 \times$ côté ; distance $= 120 \times$ durée en heures (figure).
2. **La somme fixe** : avec l'abonnement, $1$ film coûte $15 + 2 = 17$ € et $2$ films $19$ €, et non $34$ €.
3. **Le prix par lot** : $10$ tickets à l'unité coûtent $17$ €, mais le carnet coûte $14$ €.

::: resultat
Justes : l'essence à $1{,}85$ € le litre ; le périmètre du carré ; le train à $120$ km/h.
:::

::: attention Erreur fréquente
Croire que deux grandeurs qui augmentent ensemble sont proportionnelles : le prix de l'abonnement augmente avec le nombre de films, sans être proportionnel.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, échelles, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fois moins",
        "partie": _P[3],
        "enonce": r"$8$ cahiers identiques coûtent $14$ €. Combien coûtent $4$ cahiers ?",
        "choix": [r"$7$ €", r"$10$ €", r"$28$ €", r"$3{,}50$ €"],
        "bonne": 0,
        "explication": r"""1. **Le rapport** : $4$ cahiers, c'est $2$ fois moins que $8$ cahiers (figure).
2. **Fois moins** : le prix est $2$ fois plus petit, $14 \div 2 = 7$ €.
3. **Contrôler** : un cahier coûte $14 \div 8 = 1{,}75$ €, et $4 \times 1{,}75 = 7$ €.

::: resultat
$4$ cahiers coûtent $7$ €.
:::

::: attention Erreur fréquente
Soustraire $4$ aux deux lignes ($14 - 4 = 10$ €) : on divise les deux grandeurs par le même nombre.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire une échelle",
        "partie": _P[4],
        "enonce": r"Sur un plan, $1$ cm représente $40$ m. Une allée de $7$ cm sur le plan mesure $280$ m en réalité.",
        "reponse": True,
        "explication": r"""1. **Lire l'échelle** : $1$ cm sur le plan représente $40$ m en réalité (figure).
2. **Calculer** : $7$ cm représentent $7 \times 40 = 280$ m.
3. **Comparer** : on retrouve bien $280$ m.

::: resultat
Vrai : l'allée mesure $280$ m.
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier ($7 + 40 = 47$ m) : les longueurs réelles sont proportionnelles aux longueurs du plan.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Résoudre un problème",
        "partie": _P[5],
        "enonce": r"Une voiture consomme $6$ L d'essence pour $100$ km. Combien de litres consomme-t-elle pour $350$ km ?",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["35", "256", "2100", "58"],
        "placeholder": "nombre de litres",
        "explication": r"""1. **Les deux grandeurs** : la distance (en km) et l'essence (en L) sont proportionnelles (figure).
2. **Décomposer** : $350 = 3 \times 100 + 50$ ; pour $300$ km, $3 \times 6 = 18$ L ; pour $50$ km, $6 \div 2 = 3$ L.
3. **Additionner** : $18 + 3 = 21$ L.

::: resultat
Pour $350$ km, la voiture consomme $21$ L.
:::

::: attention Erreur fréquente
Retrancher $100$ à $350$ et $6$ aux litres : on garde le lien « $100$ km pour $6$ L » et on multiplie ou on divise les deux par le même nombre.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des prix",
        "partie": _P[3],
        "enonce": r"Ranger ces offres de farine, de la moins chère à la plus chère au kilogramme.",
        "etapes": [
            r"$4\ \text{kg} \longrightarrow 9{,}20\ \text{€}$",
            r"$2\ \text{kg} \longrightarrow 4{,}90\ \text{€}$",
            r"$500\ \text{g} \longrightarrow 1{,}25\ \text{€}$",
            r"$10\ \text{kg} \longrightarrow 26\ \text{€}$",
            r"$250\ \text{g} \longrightarrow 0{,}70\ \text{€}$",
        ],
        "explication": r"""1. **Revenir à $1$ kg** : $9{,}20 \div 4 = 2{,}30$ € ; $4{,}90 \div 2 = 2{,}45$ € ; $26 \div 10 = 2{,}60$ € (figure).
2. **Avec des grammes** : $1$ kg, c'est $2$ fois $500$ g, donc $1{,}25 \times 2 = 2{,}50$ € ; c'est $4$ fois $250$ g, donc $0{,}70 \times 4 = 2{,}80$ €.
3. **Ranger** : $2{,}30 < 2{,}45 < 2{,}50 < 2{,}60 < 2{,}80$.

::: resultat
$4$ kg pour $9{,}20$ € ; $2$ kg pour $4{,}90$ € ; $500$ g pour $1{,}25$ € ; $10$ kg pour $26$ € ; $250$ g pour $0{,}70$ €.
:::

::: attention Erreur fréquente
Comparer les prix affichés sans revenir à la même masse : $0{,}70$ € paraît bon marché, mais c'est le prix de $250$ g seulement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Utiliser une échelle",
        "partie": _P[4],
        "enonce": r"Sur une carte, $1$ cm représente $3$ km. Cocher les affirmations justes.",
        "choix": [
            r"$3{,}5$ cm sur la carte représentent $10{,}5$ km",
            r"$27$ km en réalité font $9$ cm sur la carte",
            r"L'échelle s'écrit $\dfrac{1}{300\,000}$",
            r"L'échelle s'écrit $\dfrac{1}{3}$",
            r"$5$ cm sur la carte représentent $8$ km",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Multiplier par $3$** : $3{,}5$ cm représentent $3{,}5 \times 3 = 10{,}5$ km ; $5$ cm représentent $15$ km, et non $8$ km (figure).
2. **Diviser par $3$** : $27$ km font $27 \div 3 = 9$ cm sur la carte.
3. **L'échelle en fraction** : $3$ km $= 300\,000$ cm ; $1$ cm représente $300\,000$ cm, l'échelle est $\dfrac{1}{300\,000}$.

::: resultat
Justes : $3{,}5$ cm pour $10{,}5$ km ; $27$ km pour $9$ cm ; l'échelle $\dfrac{1}{300\,000}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{3}$ en mélangeant centimètres et kilomètres : dans une échelle écrite en fraction, les deux longueurs sont dans la **même unité**.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et représenter",
        "intro": "Utiliser le coefficient, reconnaître une situation de proportionnalité, calculer par « fois plus », écrire des correspondances.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer, échelles, problèmes",
        "intro": "Calculer une valeur manquante, comparer des prix au kilogramme, utiliser une échelle, résoudre un problème.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
