# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Additionner et soustraire des fractions » (5e, notion 266).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La fresque de Nils : un mur de 32 m² partagé en 16 panneaux égaux (8 colonnes × 2 rangées, 4 blocs de 4 = 4 quarts).
Lundi 3/16, mardi 5/16 (en tout 8/16 ; 2/16 de plus mardi) ; mercredi 1/4 = 4/16 (en tout 12/16 = 3/4) ;
une proposition de 5/16 de plus donnerait 17/16 = 1 + 1/16 (impossible) ; jeudi : reste 1/4 = 8 m² (panneau 2 m²) ;
la moitié du reste peinte jeudi matin : il reste 2/16 = 1/8 ; budget 96 € : 5/8 + 1/4 = 7/8 dépensés, reste 12 €.
Quatre parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Fractions de même dénominateur",
    "Un dénominateur multiple de l'autre",
    "Simplifier le résultat et le contrôler",
    "Problèmes de partage",
]
_MEME, _MULT, _SIMPL, _PART = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la fresque de Nils",
    "intro": "Une épreuve en 8 questions : même dénominateur, dénominateur multiple de l’autre, simplification et contrôle, problèmes de partage.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""La classe de Nils peint une fresque sur un mur de $32$ m², partagé en $16$ panneaux égaux (figure). Chaque jour, une équipe en peint une partie.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lundi et mardi",
            "partie": _MEME,
            "enonce": r"Lundi, une équipe peint $\dfrac{3}{16}$ de la fresque ; mardi, une autre en peint $\dfrac{5}{16}$. Quelle fraction de la fresque est peinte après ces deux jours ?",
            "choix": [r"$\dfrac{8}{16}$", r"$\dfrac{8}{32}$", r"$\dfrac{15}{16}$", r"$\dfrac{2}{16}$"],
            "bonne": 0,
            "explication": r"""1. **Le même dénominateur** : les deux fractions sont des seizièmes, c’est-à-dire des panneaux de même taille (figure).
2. **Additionner les numérateurs** : $3 + 5 = 8$ panneaux, on garde $16$ : $\dfrac{3}{16} + \dfrac{5}{16} = \dfrac{8}{16}$.
3. **Le contrôle** : $8$ panneaux sur $16$, c’est la moitié du mur : $\dfrac{8}{16} = \dfrac{1}{2}$.

::: resultat
$\dfrac{8}{16}$ de la fresque, soit la moitié.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs ($\dfrac{8}{32}$) : des seizièmes plus des seizièmes donnent des seizièmes.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Mardi contre lundi",
            "partie": _MEME,
            "enonce": r"Mardi, l’équipe a peint $\dfrac{2}{16}$ de la fresque de plus que lundi.",
            "reponse": True,
            "explication": r"""1. **Une différence** : « de plus que » se calcule par une soustraction : $\dfrac{5}{16} - \dfrac{3}{16}$ (figure).
2. **Le calcul** : même dénominateur, on soustrait les numérateurs : $\dfrac{5 - 3}{16} = \dfrac{2}{16}$.
3. **Sur le mur** : mardi $5$ panneaux, lundi $3$ : $2$ panneaux de plus, soit $\dfrac{2}{16}$ ; l’affirmation est vraie.

::: resultat
Vrai : $\dfrac{5}{16} - \dfrac{3}{16} = \dfrac{2}{16}$.
:::

::: attention Erreur fréquente
Soustraire aussi les dénominateurs : on obtiendrait $16 - 16 = 0$ en bas, ce qui n’a pas de sens ; on garde le dénominateur commun $16$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Après mercredi",
            "partie": _MULT,
            "enonce": r"Mercredi, l’équipe peint $\dfrac{1}{4}$ de la fresque. Quelle fraction de la fresque est peinte après lundi, mardi et mercredi ? Donner une fraction.",
            "nature": "nombre",
            "reponses": ["12/16"],
            "placeholder": "une fraction",
            "acceptees": ["12/16", "3/4"],
            "refusees": ["9/20", "9/16", "4/16"],
            "explication": r"""1. **Le plus grand dénominateur** : $16 = 4 \times 4$ : on écrit $\dfrac{1}{4}$ en seizièmes (figure).
2. **Transformer** : $\dfrac{1}{4} = \dfrac{1 \times 4}{4 \times 4} = \dfrac{4}{16}$, soit un bloc de $4$ panneaux.
3. **La somme** : $\dfrac{8}{16} + \dfrac{4}{16} = \dfrac{12}{16}$.

::: resultat
$\dfrac{12}{16}$ de la fresque, soit $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Ne changer que le dénominateur de $\dfrac{1}{4}$ (on écrit $\dfrac{1}{16}$ et on trouve $\dfrac{9}{16}$) : on multiplie aussi le numérateur par $4$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Simplifier la part peinte",
            "partie": _SIMPL,
            "enonce": r"Nils affirme : « $\dfrac{12}{16}$ ne se simplifie pas, car $16$ n’est pas un multiple de $12$. »",
            "reponse": False,
            "explication": r"""1. **Un diviseur commun** : $12 = 4 \times 3$ et $16 = 4 \times 4$ : $4$ divise les deux termes (figure).
2. **Simplifier** : $\dfrac{12}{16} = \dfrac{12 \div 4}{16 \div 4} = \dfrac{3}{4}$.
3. **Sur le mur** : les $16$ panneaux forment $4$ blocs de $4$ ; $12$ panneaux font $3$ blocs : l’affirmation est fausse.

::: resultat
Faux : $\dfrac{12}{16} = \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Chercher si un terme est un multiple de l’autre : pour simplifier, il suffit d’un diviseur commun aux deux termes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une proposition de trop",
            "partie": _SIMPL,
            "enonce": r"Après mercredi, $\dfrac{3}{4}$ de la fresque sont peints. Une équipe propose de peindre encore $\dfrac{5}{16}$ de la fresque. Que vaut $\dfrac{3}{4} + \dfrac{5}{16}$, et que peut-on en conclure ?",
            "choix": [
                r"$\dfrac{17}{16} = 1 + \dfrac{1}{16}$ : c’est plus que la fresque entière, impossible.",
                r"$\dfrac{8}{20}$ : il resterait plus de la moitié de la fresque à peindre.",
                r"$\dfrac{8}{16}$ : la fresque ne serait pas finie.",
                r"$\dfrac{17}{16}$ : la fresque serait juste terminée.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le même dénominateur** : $\dfrac{3}{4} = \dfrac{3 \times 4}{4 \times 4} = \dfrac{12}{16}$ (figure).
2. **La somme** : $\dfrac{12}{16} + \dfrac{5}{16} = \dfrac{17}{16}$ ; le numérateur dépasse le dénominateur : $\dfrac{17}{16} = \dfrac{16}{16} + \dfrac{1}{16} = 1 + \dfrac{1}{16}$.
3. **Conclure** : la fresque entière vaut $1$ ; il faudrait un panneau de plus que le mur n’en a : c’est impossible.

::: resultat
$\dfrac{17}{16} = 1 + \dfrac{1}{16}$ : plus que la fresque entière, c’est impossible.
:::

::: attention Erreur fréquente
Lire $\dfrac{17}{16}$ comme « à peu près $1$ » : dès que le numérateur dépasse le dénominateur, la fraction dépasse $1$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les surfaces peintes",
            "partie": _PART,
            "enonce": r"Jeudi, une dernière équipe peint tout ce qui reste. Le mur mesure $32$ m². Cocher toutes les affirmations justes.",
            "choix": [
                r"Il reste $\dfrac{1}{4}$ de la fresque à peindre jeudi.",
                r"Lundi, l’équipe a peint $3$ m².",
                r"Mardi, l’équipe a peint $10$ m².",
                r"Jeudi, l’équipe peint $4$ m².",
                r"Lundi et mardi, les équipes ont peint $16$ m² en tout.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La part restante** : $1 - \dfrac{12}{16} = \dfrac{16}{16} - \dfrac{12}{16} = \dfrac{4}{16} = \dfrac{1}{4}$ (figure).
2. **Un panneau** : $32 \div 16 = 2$ m² ; lundi $3 \times 2 = 6$ m², mardi $5 \times 2 = 10$ m², lundi et mardi $8 \times 2 = 16$ m².
3. **Jeudi** : $4$ panneaux restants, soit $4 \times 2 = 8$ m² ; contrôle : $6 + 10 + 8 + 8 = 32$ m².

::: resultat
Vraies : il reste $\dfrac{1}{4}$ de la fresque pour jeudi ; mardi, $10$ m² ; lundi et mardi, $16$ m² en tout.
:::

::: attention Erreur fréquente
Confondre panneaux et mètres carrés ($3$ m² lundi, $4$ m² jeudi) : chaque panneau mesure $2$ m².
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La moitié du reste",
            "partie": _PART,
            "enonce": r"Finalement, jeudi matin, l’équipe ne peint que la moitié de ce qui restait après mercredi. Quelle fraction de la fresque reste-t-il à peindre jeudi après-midi ? Donner une fraction.",
            "nature": "nombre",
            "reponses": ["1/8"],
            "placeholder": "une fraction",
            "acceptees": ["1/8", "2/16"],
            "refusees": ["1/4", "1/2", "5/4"],
            "explication": r"""1. **Le bon tout** : « la moitié de ce qui restait » porte sur le reste, $\dfrac{4}{16}$ de la fresque ($4$ panneaux), pas sur la fresque entière (figure).
2. **La moitié du reste** : la moitié de $4$ panneaux, c’est $2$ panneaux, soit $\dfrac{2}{16}$ de la fresque peints jeudi matin.
3. **Ce qui reste** : $\dfrac{4}{16} - \dfrac{2}{16} = \dfrac{2}{16} = \dfrac{1}{8}$ de la fresque.

::: resultat
$\dfrac{2}{16} = \dfrac{1}{8}$ de la fresque.
:::

::: attention Erreur fréquente
Ajouter $\dfrac{1}{2}$ à $\dfrac{3}{4}$ : ce demi porte sur le reste, pas sur la fresque entière ; on dépasserait d’ailleurs $1$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le budget de la fresque",
            "partie": _PART,
            "enonce": r"La classe dispose de $96$ € pour la fresque. Elle dépense les $\dfrac{5}{8}$ de cette somme pour la peinture et $\dfrac{1}{4}$ pour les pinceaux. Combien d’euros lui reste-t-il ?",
            "choix": [r"$12$ €", r"$84$ €", r"$36$ €", r"$24$ €"],
            "bonne": 0,
            "explication": r"""1. **La fraction dépensée** : $\dfrac{1}{4} = \dfrac{2}{8}$, donc $\dfrac{5}{8} + \dfrac{2}{8} = \dfrac{7}{8}$ de la somme (figure).
2. **La fraction restante** : $1 - \dfrac{7}{8} = \dfrac{8}{8} - \dfrac{7}{8} = \dfrac{1}{8}$.
3. **En euros** : $96 \div 8 = 12$ € ; contrôle : peinture $5 \times 12 = 60$ €, pinceaux $2 \times 12 = 24$ €, et $60 + 24 + 12 = 96$ €.

::: resultat
$12$ €
:::

::: attention Erreur fréquente
Oublier une dépense : $96 - 60 = 36$ € ne tient pas compte des pinceaux.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
