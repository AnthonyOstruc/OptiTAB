# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Proportions et pourcentages » (6e, notion 285).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 3). La journée du cross du collège : le parcours déjà
couru (fraction → pourcentage), les arrivées d'une classe, la remise sur les sweats, quatre classes qualifiées, les
filles de 6e parmi tous les coureurs (étapes), la moyenne des pourcentages (piège), des écritures égales, les 5e qui
ont amélioré leur temps (pourcentage d'un pourcentage).
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Comprendre « pour cent »",
    "Calculer une proportion",
    "Appliquer un pourcentage",
    "Comparer avec des pourcentages",
    "Toujours nommer le tout",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la journée du cross",
    "intro": "Une épreuve en 8 questions : proportions, pourcentages appliqués, comparaisons et « pourcentage de quoi ? » autour du cross.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Le collège organise son cross annuel : $320$ élèves y participent. Zoé et Ilan aident les professeurs d'éducation physique : ils suivent les coureurs sur le parcours, comptent les arrivées et les qualifiés de chaque classe, commandent les sweats du club et affichent les résultats en pourcentages.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le parcours de Zoé",
            "partie": _I,
            "enonce": r"Zoé a déjà couru les $\dfrac{19}{20}$ du parcours (figure). Quel pourcentage du parcours a-t-elle couru ?",
            "figure": "x1_enonce",
            "choix": [r"$95\,\%$", r"$19\,\%$", r"$5\,\%$", r"$38\,\%$"],
            "bonne": 0,
            "explication": r"""1. **Viser le dénominateur $100$** : $20 \times 5 = 100$ ; on multiplie le numérateur et le dénominateur par $5$ (figure).
2. **Calculer** : $\dfrac{19}{20} = \dfrac{19 \times 5}{20 \times 5} = \dfrac{95}{100}$.
3. **Lire le pourcentage** : $\dfrac{95}{100} = 95\,\%$ ; il lui reste $5\,\%$ du parcours à courir.

::: resultat
Zoé a couru $95\,\%$ du parcours.
:::

::: attention Erreur fréquente
Recopier le numérateur ($19\,\%$) : un pourcentage est une fraction de dénominateur $100$, et ici le dénominateur est $20$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les arrivées de la 6e C",
            "partie": _II,
            "enonce": r"Dans la 6e C, $23$ des $25$ élèves ont terminé le cross (figure). Les élèves qui ont terminé représentent $92\,\%$ de la classe.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Partie sur tout** : $23$ élèves sur $25$ : $\dfrac{23}{25}$ (figure).
2. **Dénominateur $100$** : $25 \times 4 = 100$, donc $\dfrac{23}{25} = \dfrac{23 \times 4}{25 \times 4} = \dfrac{92}{100}$.
3. **Lire et contrôler** : $\dfrac{92}{100} = 92\,\%$ ; les $2$ élèves qui n'ont pas terminé font $8\,\%$, et $92 + 8 = 100$.

::: resultat
Vrai : $\dfrac{23}{25} = \dfrac{92}{100} = 92\,\%$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{25}{23}$ (le tout sur la partie) : le tout, les $25$ élèves de la classe, se met au dénominateur.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La remise sur les sweats",
            "partie": _III,
            "enonce": r"Un sweat du club de cross coûte $32\ \text{€}$. Le club obtient une remise de $15\,\%$ (figure). Quel prix paie-t-il pour un sweat ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["27,2"],
            "acceptees": ["27,2", "27,20"],
            "refusees": ["4,8", "17", "28,8", "36,8"],
            "placeholder": "prix",
            "unite": "€",
            "explication": r"""1. **Passer par $10\,\%$** : $10\,\%$ de $32\ \text{€}$, c'est $32 \div 10 = 3{,}2\ \text{€}$ ; $5\,\%$ en est la moitié : $1{,}6\ \text{€}$ (figure).
2. **La remise** : $15\,\% = 10\,\% + 5\,\%$, donc la remise vaut $3{,}2 + 1{,}6 = 4{,}8\ \text{€}$.
3. **Le prix payé** : $32 - 4{,}8 = 27{,}2\ \text{€}$. Contrôle : on paie $85\,\%$ du prix, et $32 \times 85 \div 100 = 27{,}2$.

::: resultat
Le club paie $27{,}20\ \text{€}$ par sweat.
:::

::: attention Erreur fréquente
Donner la remise ($4{,}80\ \text{€}$) au lieu du prix payé, ou enlever $15\ \text{€}$ au lieu de $15\,\%$ du prix.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Les classes qualifiées",
            "partie": _IV,
            "enonce": r"Le tableau donne, pour quatre classes, le nombre de coureurs et le nombre de qualifiés pour la finale (figure). Associer chaque classe à son pourcentage de qualifiés.",
            "figure": "x4_enonce",
            "gauche": [r"6e E", r"6e F", r"6e G", r"6e H"],
            "droite": [r"$75\,\%$", r"$40\,\%$", r"$35\,\%$", r"$65\,\%$"],
            "explication": r"""1. **Partie sur tout** : 6e E : $\dfrac{9}{12}$ ; 6e F : $\dfrac{14}{35}$ ; 6e G : $\dfrac{7}{20}$ ; 6e H : $\dfrac{13}{20}$ (figure).
2. **Simplifier si besoin** : $\dfrac{9}{12} = \dfrac{3}{4}$ et $\dfrac{14}{35} = \dfrac{2}{5}$.
3. **Dénominateur $100$** : $\dfrac{3}{4} = \dfrac{75}{100}$ ; $\dfrac{2}{5} = \dfrac{40}{100}$ ; $\dfrac{7}{20} = \dfrac{35}{100}$ ; $\dfrac{13}{20} = \dfrac{65}{100}$.

::: resultat
6e E : $75\,\%$ ; 6e F : $40\,\%$ ; 6e G : $35\,\%$ ; 6e H : $65\,\%$.
:::

::: attention Erreur fréquente
Comparer les nombres de qualifiés : la 6e F en a le plus ($14$), mais c'est sur $35$ coureurs, soit seulement $40\,\%$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les filles de 6e",
            "partie": _V,
            "enonce": r"Parmi les $320$ coureurs, $40\,\%$ sont des élèves de 6e, et la moitié des élèves de 6e sont des filles (figure). Ilan cherche quel pourcentage de tous les coureurs représentent les filles de 6e. Remettre les étapes de son calcul dans l'ordre.",
            "figure": "x5_enonce",
            "etapes": [
                r"Les élèves de 6e : $10\,\%$ de $320$, c'est $32$ ; donc $40\,\%$, c'est $4 \times 32 = 128$ élèves.",
                r"Les filles de 6e : la moitié de $128$, soit $64$ coureuses.",
                r"Le tout est l'ensemble des $320$ coureurs : la proportion cherchée est $\dfrac{64}{320}.$",
                r"Simplifier : $\dfrac{64}{320} = \dfrac{1}{5} = \dfrac{20}{100}.$",
                r"Conclure : les filles de 6e représentent $20\,\%$ des coureurs.",
            ],
            "explication": r"""1. **Calculer les quantités** : $40\,\%$ de $320$ : $128$ élèves de 6e ; la moitié : $64$ filles de 6e (figure).
2. **Nommer le tout** : on veut un pourcentage de **tous** les coureurs : la proportion est $\dfrac{64}{320}$, et non $\dfrac{64}{128}$.
3. **Simplifier, puis conclure** : $\dfrac{64}{320} = \dfrac{1}{5} = \dfrac{20}{100} = 20\,\%$.

::: resultat
Ordre : élèves de 6e, filles de 6e, proportion sur les $320$ coureurs, simplification, conclusion : $20\,\%$ des coureurs.
:::

::: attention Erreur fréquente
Répondre $50\,\%$ : c'est la part des filles parmi les élèves de 6e, pas parmi tous les coureurs.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Deux classes réunies",
            "partie": _IV,
            "enonce": r"La 6e E compte $24$ élèves, dont $25\,\%$ sont venus au cross à vélo ; la 6e F compte $16$ élèves, dont $75\,\%$ sont venus à vélo (figure). Dans les deux classes réunies, $50\,\%$ des élèves sont venus à vélo, car c'est la moyenne de $25\,\%$ et de $75\,\%$.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Revenir aux effectifs** : 6e E : $25\,\%$ de $24$, c'est le quart : $6$ élèves ; 6e F : $75\,\%$ de $16$, c'est les trois quarts : $12$ élèves (figure).
2. **Le nouveau tout** : les deux classes réunies comptent $24 + 16 = 40$ élèves, dont $6 + 12 = 18$ sont venus à vélo.
3. **La proportion** : $\dfrac{18}{40} = \dfrac{45}{100} = 45\,\%$, et non $50\,\%$ : la 6e E, plus nombreuse, pèse davantage.

::: resultat
Faux : $45\,\%$ des élèves des deux classes sont venus à vélo, pas $50\,\%$.
:::

::: attention Erreur fréquente
Faire la moyenne des deux pourcentages : elle ne tient pas compte des effectifs, qui sont différents ($24$ et $16$).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des écritures égales",
            "partie": _I,
            "enonce": r"Pour afficher les résultats, Zoé convertit des écritures (figure). Cocher les égalités justes.",
            "figure": "x7_enonce",
            "choix": [r"$0{,}4 = 4\,\%$", r"$\dfrac{3}{25} = 12\,\%$", r"$1\,\% = 0{,}01$", r"$\dfrac{1}{8} = 12{,}5\,\%$", r"$\dfrac{1}{20} = 20\,\%$"],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **Pourcentage → décimal** : $t\,\% = \dfrac{t}{100}$ : $1\,\% = \dfrac{1}{100} = 0{,}01$ ; mais $4\,\% = 0{,}04$, alors que $0{,}4 = \dfrac{40}{100} = 40\,\%$ (figure).
2. **Fraction → pourcentage** : $\dfrac{3}{25} = \dfrac{12}{100} = 12\,\%$ ; $\dfrac{1}{20} = \dfrac{5}{100} = 5\,\%$, et non $20\,\%$.
3. **Quand le dénominateur ne divise pas $100$** : $\dfrac{1}{8} = 1 \div 8 = 0{,}125 = 12{,}5\,\%$.

::: resultat
Justes : $\dfrac{3}{25} = 12\,\%$ ; $1\,\% = 0{,}01$ ; $\dfrac{1}{8} = 12{,}5\,\%$.
:::

::: attention Erreur fréquente
Recopier les chiffres sans tenir compte des centièmes : $0{,}4$ vaut $40\,\%$, pas $4\,\%$ ; et $\dfrac{1}{20}$ vaut $5\,\%$, pas $20\,\%$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les 5e qui progressent",
            "partie": _V,
            "enonce": r"Parmi les $320$ coureurs, $25\,\%$ sont des élèves de 5e. Parmi ces élèves de 5e, $35\,\%$ ont amélioré leur temps de l'an dernier (figure). Combien d'élèves de 5e ont amélioré leur temps ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["28"],
            "acceptees": ["28"],
            "refusees": ["112", "80", "192", "35"],
            "placeholder": "nombre d'élèves",
            "explication": r"""1. **Le premier tout** : les $320$ coureurs ; $25\,\%$, c'est le quart : $320 \div 4 = 80$ élèves de 5e (figure).
2. **Le second tout** : les $80$ élèves de 5e ; $35\,\% = 3 \times 10\,\% + 5\,\%$ : $3 \times 8 + 4 = 28$.
3. **Contrôler** : $35\,\%$ est un peu plus que le tiers, et le tiers de $80$ vaut environ $27$ : $28$ est cohérent.

::: resultat
$28$ élèves de 5e ont amélioré leur temps.
:::

::: attention Erreur fréquente
Prendre $35\,\%$ des $320$ coureurs ($112$) : les $35\,\%$ portent sur les élèves de 5e, pas sur tous les coureurs.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
