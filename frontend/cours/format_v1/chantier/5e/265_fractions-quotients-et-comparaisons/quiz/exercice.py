# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Fractions, quotients et comparaisons » (5e, notion 265).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le potager de Zoé : un rectangle de 24 carrés égaux (6 × 4) ; tomates 9 carrés, salades 6, fraises 4, herbes 2,
allée 3. Salades 6/24 ; 9/24 ≠ 10/25 ; fraises 4/24 = 1/6 > allée 3/24 = 1/8 ; en vingt-quatrièmes
1/12 < 1/6 < 1/4 < 3/8 ; tuteur à 14/3 m, entre 4 et 5 ; allée graduée en tiers : R(1/3), S(8/3), T(13/3), tuteur au-delà de T ;
3/8 de 96 m² = 36 m² ; 60 kg de tomates : 5/12 donnés (25 kg), 1/3 vendu (20 kg), reste 15 kg.
Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Une fraction est un quotient",
    "Fractions égales",
    "Comparer et ranger des fractions",
    "Placer une fraction sur une droite graduée",
    "Prendre une fraction d'une quantité",
]
_QUOT, _EGAL, _COMP, _DROITE, _QTE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le potager de Zoé",
    "intro": "Une épreuve en 8 questions : fraction d’un partage, fractions égales, comparaison et rangement, droite graduée, fraction d’une quantité.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Zoé cultive un potager rectangulaire partagé en carrés égaux (figure) : des tomates, des salades, des fraises, des herbes aromatiques, et une allée pour circuler.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La part des salades",
            "partie": _QUOT,
            "enonce": r"Quelle fraction du potager est occupée par les salades ?",
            "choix": [r"$\dfrac{6}{24}$", r"$\dfrac{6}{18}$", r"$\dfrac{24}{6}$", r"$\dfrac{1}{6}$"],
            "bonne": 0,
            "explication": r"""1. **Le dénominateur** : le potager est partagé en $6 \times 4 = 24$ carrés égaux (figure).
2. **Le numérateur** : les salades occupent $6$ de ces carrés.
3. **La fraction** : $6$ parts sur $24$ parts égales : $\dfrac{6}{24}$ du potager.

::: resultat
$\dfrac{6}{24}$ du potager.
:::

::: attention Erreur fréquente
Prendre pour dénominateur les autres carrés ($18$) : le dénominateur compte **toutes** les parts du potager, salades comprises.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La part des tomates",
            "partie": _EGAL,
            "enonce": r"Les tomates occupent $\dfrac{9}{24}$ du potager. En ajoutant $1$ aux deux termes, Zoé écrit : $\dfrac{9}{24} = \dfrac{10}{25}$.",
            "reponse": False,
            "explication": r"""1. **La règle** : on obtient une fraction égale en **multipliant** ou en **divisant** les deux termes par un même nombre, jamais en ajoutant (figure).
2. **Le calcul juste** : $\dfrac{9}{24} = \dfrac{9 \div 3}{24 \div 3} = \dfrac{3}{8}$.
3. **La comparaison** : $\dfrac{10}{25} = \dfrac{2}{5}$ ; les bandes de $\dfrac{3}{8}$ et de $\dfrac{2}{5}$ n’ont pas la même longueur : l’affirmation est fausse.

::: resultat
Faux : $\dfrac{9}{24} = \dfrac{3}{8}$, et $\dfrac{10}{25}$ est une autre fraction.
:::

::: attention Erreur fréquente
Ajouter le même nombre en haut et en bas : cela change la fraction ; seules la multiplication et la division conviennent.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Fraises ou allée",
            "partie": _COMP,
            "enonce": r"Les fraises occupent $\dfrac{1}{6}$ du potager et l’allée $\dfrac{1}{8}$. Les fraises occupent une plus grande part du potager que l’allée.",
            "reponse": True,
            "explication": r"""1. **Un dénominateur commun** : $24$ est un multiple de $6$ et de $8$ (figure).
2. **En vingt-quatrièmes** : $\dfrac{1}{6} = \dfrac{4}{24}$ et $\dfrac{1}{8} = \dfrac{3}{24}$ : $4$ carrés contre $3$.
3. **La comparaison** : $\dfrac{4}{24} > \dfrac{3}{24}$, donc $\dfrac{1}{6} > \dfrac{1}{8}$ : l’affirmation est vraie.

::: resultat
Vrai : $\dfrac{1}{6} > \dfrac{1}{8}$.
:::

::: attention Erreur fréquente
Croire $\dfrac{1}{8}$ plus grand « car $8 > 6$ » : plus le dénominateur est grand, plus les parts sont petites.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Ranger les cultures",
            "partie": _COMP,
            "enonce": r"Les tomates occupent $\dfrac{3}{8}$ du potager, les salades $\dfrac{1}{4}$, les fraises $\dfrac{1}{6}$ et les herbes $\dfrac{1}{12}$. Quel est l’ordre croissant de ces fractions ?",
            "choix": [
                r"$\dfrac{1}{12} < \dfrac{1}{6} < \dfrac{1}{4} < \dfrac{3}{8}$",
                r"$\dfrac{3}{8} < \dfrac{1}{4} < \dfrac{1}{6} < \dfrac{1}{12}$",
                r"$\dfrac{1}{4} < \dfrac{1}{6} < \dfrac{3}{8} < \dfrac{1}{12}$",
                r"$\dfrac{1}{12} < \dfrac{1}{4} < \dfrac{1}{6} < \dfrac{3}{8}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le même dénominateur** : $24$ est un multiple de $8$, $4$, $6$ et $12$ (figure).
2. **En vingt-quatrièmes** : $\dfrac{3}{8} = \dfrac{9}{24}$ ; $\dfrac{1}{4} = \dfrac{6}{24}$ ; $\dfrac{1}{6} = \dfrac{4}{24}$ ; $\dfrac{1}{12} = \dfrac{2}{24}$.
3. **Ranger les numérateurs** : $2 < 4 < 6 < 9$, donc $\dfrac{1}{12} < \dfrac{1}{6} < \dfrac{1}{4} < \dfrac{3}{8}$.

::: resultat
$\dfrac{1}{12} < \dfrac{1}{6} < \dfrac{1}{4} < \dfrac{3}{8}$
:::

::: attention Erreur fréquente
Ranger selon les dénominateurs ($4$, $6$, $8$, $12$) : il faut d’abord écrire les fractions avec le même dénominateur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le tuteur",
            "partie": _DROITE,
            "enonce": r"Le long de l’allée, Zoé a planté un piquet tous les mètres ($0$ m, $1$ m, $2$ m…). Elle plante un tuteur à $\dfrac{14}{3}$ m du début de l’allée. Entre quels piquets se trouve-t-il ?",
            "choix": [r"Entre les piquets de $4$ m et de $5$ m", r"Entre les piquets de $3$ m et de $4$ m",
                      r"Entre les piquets de $1$ m et de $2$ m", r"Entre les piquets de $14$ m et de $15$ m"],
            "bonne": 0,
            "explication": r"""1. **Décomposer** : $14 = 12 + 2$, donc $\dfrac{14}{3} = \dfrac{12}{3} + \dfrac{2}{3} = 4 + \dfrac{2}{3}$ (figure).
2. **Encadrer** : $\dfrac{2}{3}$ est entre $0$ et $1$, donc $\dfrac{14}{3}$ est entre $4$ et $5$.
3. **Sur l’allée** : en tiers de mètre, on compte $14$ intervalles depuis $0$ : on dépasse le piquet de $4$ m ($12$ intervalles) de $2$ intervalles.

::: resultat
Entre les piquets de $4$ m et de $5$ m.
:::

::: attention Erreur fréquente
Lire le numérateur comme une longueur ($14$ m) : $\dfrac{14}{3}$, c’est $14$ tiers de mètre, soit un peu moins de $5$ m.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les repères de l’allée",
            "partie": _DROITE,
            "enonce": r"Zoé repère trois points $R$, $S$ et $T$ de l’allée sur une droite graduée en mètres (figure). Cocher toutes les affirmations justes.",
            "figure": "x_allee",
            "choix": [
                r"$S$ a pour abscisse $\dfrac{8}{3}$.",
                r"$R$ a pour abscisse $1$.",
                r"$T$ a pour abscisse $\dfrac{13}{3}$.",
                r"Entre $R$ et $T$, il y a $12$ intervalles.",
                r"Le tuteur, planté à $\dfrac{14}{3}$ m, est entre $S$ et $T$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Un intervalle** : chaque unité est partagée en $3$ : un intervalle vaut $\dfrac{1}{3}$ (figure).
2. **Les abscisses** : $R$ est à $1$ intervalle de $0$, $R\left(\dfrac{1}{3}\right)$ et non $1$ ; $S$ à $8$ intervalles, $S\left(\dfrac{8}{3}\right)$ ; $T$ à $13$ intervalles, $T\left(\dfrac{13}{3}\right)$ ; entre $R$ et $T$ : $13 - 1 = 12$ intervalles.
3. **Le tuteur** : il est à $14$ intervalles de $0$, donc après $T$ ($\dfrac{14}{3} > \dfrac{13}{3}$) : il n’est pas entre $S$ et $T$.

::: resultat
Vraies : $S\left(\dfrac{8}{3}\right)$ ; $T\left(\dfrac{13}{3}\right)$ ; $12$ intervalles entre $R$ et $T$.
:::

::: attention Erreur fréquente
Donner le nombre d’intervalles comme abscisse ($R$ d’abscisse $1$) : chaque intervalle ne vaut que $\dfrac{1}{3}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’aire des tomates",
            "partie": _QTE,
            "enonce": r"Le potager a une aire de $96$ m². Les tomates en occupent les $\dfrac{3}{8}$. Quelle aire, en m², occupent-elles ?",
            "nature": "nombre",
            "reponses": ["36"],
            "placeholder": "aire en m²",
            "unite": "m²",
            "acceptees": ["36", "36,0"],
            "refusees": ["12", "32", "256"],
            "explication": r"""1. **Une part** : on partage l’aire en $8$ : $96 \div 8 = 12$ m² (figure).
2. **Trois parts** : $3 \times 12 = 36$ m².
3. **Le contrôle** : $\dfrac{3}{8}$ est un peu moins de la moitié, et $36$ est un peu moins que $48$, la moitié de $96$.

::: resultat
$36$ m²
:::

::: attention Erreur fréquente
Diviser par le numérateur ($96 \div 3 = 32$) : on divise par le dénominateur $8$, puis on multiplie par $3$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La récolte",
            "partie": _QTE,
            "enonce": r"Zoé récolte $60$ kg de tomates. Elle en donne les $\dfrac{5}{12}$ à ses voisins et en vend $\dfrac{1}{3}$. Combien de kilogrammes lui reste-t-il ?",
            "choix": [r"$15$ kg", r"$35$ kg", r"$40$ kg", r"$5$ kg"],
            "bonne": 0,
            "explication": r"""1. **Les tomates données** : $60 \div 12 = 5$, puis $5 \times 5 = 25$ kg (figure).
2. **Les tomates vendues** : $60 \div 3 = 20$ kg.
3. **Le reste** : $60 - 25 - 20 = 15$ kg.

::: resultat
$15$ kg
:::

::: attention Erreur fréquente
Oublier une des deux parts : $60 - 25 = 35$ kg ne tient pas compte des tomates vendues.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
