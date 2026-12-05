# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les constituants de l'atome » (PC 3e, notion 519).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le zinc d'une gouttière : zinc Zn, Z = 30 ; atome étudié : zinc 66 (isotope réel, environ 28 % du zinc naturel),
donc 36 neutrons ; diamètre de l'atome ≈ 2,7 × 10⁻¹⁰ m (rayon métallique 134 pm) ; diamètre du noyau ≈ 1 × 10⁻¹⁴ m
(2 × 1,2 fm × 66^(1/3) ≈ 9,7 fm) ; masse d'un nucléon 1,67 × 10⁻²⁷ kg ; ion zinc Zn²⁺ (28 électrons).
Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Un modèle de l’atome",
    "Les particules et leurs charges",
    "Numéro atomique et nombre de nucléons",
    "Un atome presque vide",
    "La masse de l’atome",
    "Vers les ions",
]
_MOD, _CH, _ZA, _VIDE, _MASSE, _ION = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le zinc d’une gouttière",
    "intro": "Une épreuve en 8 questions : modèle de l’atome, charges, numéro atomique et nucléons, taille, masse et ion.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Les gouttières de nombreux toits sont en zinc, un métal gris-bleu qui résiste bien à la pluie. On étudie l’un de ses atomes, un atome de zinc 66. Avec le temps, à la surface de la gouttière, certains atomes de zinc perdent $2$ électrons et deviennent des ions zinc $\text{Zn}^{2+}$.

Les données sont dans le tableau (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le modèle de l’atome de zinc",
            "partie": _MOD,
            "enonce": r"Quelle description d’un atome de zinc correspond au modèle actuel de l’atome ?",
            "choix": [
                r"Un noyau de protons et de neutrons, entouré d’électrons.",
                r"Une petite bille pleine, sans aucune structure.",
                r"Une pâte chargée positivement dans laquelle sont noyés les électrons.",
                r"Un noyau d’électrons, entouré de protons et de neutrons.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le modèle actuel** : un noyau minuscule au centre, formé de protons et de neutrons, et des électrons répartis autour (figure).
2. **Les modèles anciens** : la bille pleine (Dalton) et la pâte positive (Thomson) ont été abandonnés quand Rutherford a découvert le noyau, en $1911$.
3. **Le piège** : les électrons ne sont jamais dans le noyau, ils sont autour.

::: resultat
Un atome de zinc est formé d’un noyau de protons et de neutrons, entouré d’électrons.
:::

::: attention Erreur fréquente
Placer les électrons dans le noyau : le noyau ne contient que des protons et des neutrons.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un atome neutre",
            "partie": _CH,
            "enonce": r"Affirmation : « Un atome de zinc est électriquement neutre : ses $30$ électrons compensent exactement la charge de ses $30$ protons. »",
            "reponse": True,
            "explication": r"""1. **Les protons** : $Z = 30$, donc $30$ protons, de charge totale $30 \times (+e) = +30\,e$ (figure).
2. **Les électrons** : l’atome en a autant que de protons, $30$, de charge totale $-30\,e$.
3. **Le total** : $+30\,e - 30\,e = 0$ ; les $36$ neutrons ne portent aucune charge. L’affirmation est vraie.

::: resultat
Vrai : $+30\,e - 30\,e = 0$, l’atome de zinc est neutre.
:::

::: attention Erreur fréquente
Faire intervenir les neutrons dans la charge : ils sont neutres, seuls les protons et les électrons comptent.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les neutrons du zinc 66",
            "partie": _ZA,
            "enonce": r"Combien de neutrons le noyau d’un atome de zinc 66 contient-il ?",
            "nature": "nombre",
            "reponses": ["36"],
            "acceptees": ["36"],
            "refusees": ["66", "30", "96"],
            "placeholder": "nombre de neutrons",
            "explication": r"""1. **Lire les données** : zinc 66 signifie $A = 66$ nucléons ; le zinc a pour numéro atomique $Z = 30$ (figure).
2. **Appliquer la relation** : $N = A - Z$.
3. **Calculer** : $66 - 30 = 36$ neutrons.

::: resultat
Le noyau d’un atome de zinc 66 contient $36$ neutrons.
:::

::: attention Erreur fréquente
Répondre $66$ : c’est le nombre de nucléons $A$, protons compris ; les neutrons sont $A - Z$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Écrire la notation",
            "partie": _ZA,
            "enonce": r"Quelle écriture représente cet atome de zinc 66 ?",
            "choix": [
                r"${}^{66}_{30}\text{Zn}$",
                r"${}^{30}_{66}\text{Zn}$",
                r"${}^{36}_{30}\text{Zn}$",
                r"${}^{66}_{36}\text{Zn}$",
            ],
            "bonne": 0,
            "explication": r"""1. **La notation** ${}^{A}_{Z}\text{X}$ : le nombre de nucléons $A$ en haut, le numéro atomique $Z$ en bas (figure).
2. **Les données** : $A = 66$ et $Z = 30$, d’où ${}^{66}_{30}\text{Zn}$.
3. **Écarter les pièges** : les deux nombres inversés, ou le nombre de neutrons ($36$), qui n’apparaît pas dans la notation.

::: resultat
L’atome de zinc 66 se note ${}^{66}_{30}\text{Zn}$.
:::

::: attention Erreur fréquente
Écrire le nombre de neutrons en haut : le nombre du haut compte tous les nucléons, protons et neutrons.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Atome et noyau",
            "partie": _VIDE,
            "enonce": r"D’après les données, combien de fois le diamètre de l’atome de zinc est-il plus grand que celui de son noyau ?",
            "nature": "nombre",
            "reponses": ["27 000"],
            "acceptees": ["27000", "27 000"],
            "refusees": ["2,7", "27", "270000", "2700"],
            "placeholder": "nombre de fois",
            "explication": r"""1. **Écrire les deux diamètres** en mètres : $2{,}7 \times 10^{-10}$ m pour l’atome, $1 \times 10^{-14}$ m pour le noyau (figure).
2. **Diviser** le plus grand par le plus petit, en soustrayant les exposants : $\dfrac{2{,}7 \times 10^{-10}}{10^{-14}} = 2{,}7 \times 10^{-10-(-14)} = 2{,}7 \times 10^{4}$.
3. **Interpréter** : $2{,}7 \times 10^{4} = 27\,000$ ; entre le noyau et les électrons, il n’y a que du vide.

::: resultat
L’atome de zinc est environ $27\,000$ fois plus grand que son noyau.
:::

::: attention Erreur fréquente
Se tromper de signe sur les exposants : $-10 - (-14) = +4$, pas $-24$ ni $-4$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La masse d’un atome de zinc",
            "partie": _MASSE,
            "enonce": r"Quelle est la masse approchée d’un atome de zinc 66 ?",
            "choix": [
                r"$1{,}10 \times 10^{-25}$ kg",
                r"$5{,}0 \times 10^{-26}$ kg",
                r"$1{,}67 \times 10^{-27}$ kg",
                r"$6{,}0 \times 10^{-26}$ kg",
            ],
            "bonne": 0,
            "explication": r"""1. **La masse est dans le noyau** : les électrons, environ $1\,800$ fois plus légers qu’un nucléon, sont négligés (figure).
2. **Multiplier** la masse d’un nucléon par les $66$ nucléons : $66 \times 1{,}67 \times 10^{-27} \approx 110{,}2 \times 10^{-27}$ kg.
3. **Écrire en notation scientifique** : $110{,}2 \times 10^{-27} = 1{,}102 \times 10^{-25}$ kg.

::: resultat
$m \approx 1{,}10 \times 10^{-25}$ kg.
:::

::: attention Erreur fréquente
Ne compter que les $30$ protons ($5{,}0 \times 10^{-26}$ kg) : les neutrons ont presque la même masse que les protons.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les électrons de l’ion zinc",
            "partie": _ION,
            "enonce": r"Combien d’électrons un ion zinc $\text{Zn}^{2+}$ possède-t-il ?",
            "nature": "nombre",
            "reponses": ["28"],
            "acceptees": ["28"],
            "refusees": ["32", "30", "2", "64"],
            "placeholder": "nombre d’électrons",
            "explication": r"""1. **L’atome neutre** : $30$ protons et $30$ électrons (figure).
2. **Le signe $2+$** : l’atome a perdu $2$ électrons ; il a deux charges $+$ de plus que de charges $-$.
3. **Calculer** : $30 - 2 = 28$ électrons ; vérification : $+30\,e - 28\,e = +2\,e$.

::: resultat
L’ion zinc $\text{Zn}^{2+}$ possède $28$ électrons.
:::

::: attention Erreur fréquente
Ajouter $2$ électrons ($32$) : le signe $+$ indique des électrons perdus, pas gagnés.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L’ion zinc",
            "partie": _ION,
            "enonce": r"Cocher les affirmations justes sur l’ion $\text{Zn}^{2+}$ formé à partir d’un atome de zinc 66.",
            "choix": [
                r"Son noyau contient toujours $30$ protons et $36$ neutrons.",
                r"Sa charge vaut $+30\,e - 28\,e = +2\,e$.",
                r"C’est un ion négatif, car il a perdu des électrons.",
                r"Sa masse est pratiquement égale à celle de l’atome de zinc 66.",
                r"Il s’est formé en perdant $2$ protons.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le noyau ne change pas** : l’ion garde ses $30$ protons et ses $36$ neutrons ; c’est toujours du zinc. Il n’a pas perdu de protons (figure).
2. **La charge** : $+30\,e - 28\,e = +2\,e$ ; ayant perdu des électrons, l’ion est positif, pas négatif.
3. **La masse** : $2$ électrons de moins ne changent pratiquement rien, la masse est dans le noyau.

::: resultat
Vraies : le noyau est inchangé ($30$ protons, $36$ neutrons) ; la charge vaut $+2\,e$ ; la masse est pratiquement celle de l’atome.
:::

::: attention Erreur fréquente
Associer « perdre des électrons » à une charge négative : on perd des charges $-$, l’ion devient positif.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
