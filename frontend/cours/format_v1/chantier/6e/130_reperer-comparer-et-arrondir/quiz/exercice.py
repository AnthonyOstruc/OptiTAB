# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Repérer, comparer et arrondir » (6e, notion 130).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour d'un concours de lancer : comparer et
classer des longueurs, lire une abscisse sur un agrandissement, arrondir, encadrer et intercaler, ordre de
grandeur d'une somme et contrôle d'un résultat, arrondi qui cache une différence.
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Repérer sur une demi-droite graduée",
    "Comparer et ranger",
    "Encadrer et intercaler",
    "Arrondir",
    "Ordre de grandeur",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le concours de lancer",
    "intro": "Une épreuve en 8 questions autour d'un concours de lancer : comparer et classer, lire une abscisse, arrondir, encadrer, intercaler, estimer une somme.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Au concours de lancer du collège, les longueurs sont mesurées en mètres, au millimètre près :

Noé $18{,}07$ ; Maya $18{,}7$ ; Sacha $17{,}96$ ; Lou $18{,}075$ ; Adam $18{,}69$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Comparer des décimaux",
            "partie": _II,
            "enonce": r"Qui a réussi le lancer le plus long ?",
            "choix": ["Maya", "Adam", "Lou", "Noé"],
            "bonne": 0,
            "explication": r"""1. **Comparer les parties entières** : $17$ pour Sacha, $18$ pour les quatre autres ; Sacha est le plus court.
2. **Comparer les dixièmes des quatre autres** : $18{,}7$ et $18{,}69$ ont $7$ et $6$ dixièmes, $18{,}07$ et $18{,}075$ en ont $0$ (figure).
3. **Départager Maya et Adam** : $18{,}7 = 18{,}70$ ; aux dixièmes, $7 > 6$, donc $18{,}70 > 18{,}69$.

::: resultat
Maya a réussi le lancer le plus long : $18{,}7$ m.
:::

::: attention Erreur fréquente
Choisir Lou ou Adam parce que $18{,}075$ et $18{,}69$ ont plus de chiffres : le nombre de chiffres ne compte pas, c'est le premier chiffre différent qui décide.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Comparer au millième",
            "partie": _II,
            "enonce": r"Lou, avec $18{,}075$ m, a lancé plus loin que Noé, avec $18{,}07$ m.",
            "reponse": True,
            "explication": r"""1. **Compléter avec un zéro** : $18{,}07 = 18{,}070$ ; les deux nombres ont alors trois chiffres après la virgule (figure).
2. **Comparer rang par rang** : mêmes unités, mêmes dixièmes ($0$), mêmes centièmes ($7$) ; aux millièmes, $5 > 0$.
3. **Conclure** : $18{,}075 > 18{,}070$ ; l'écart n'est que de $5$ millimètres.

::: resultat
Vrai : $18{,}075 > 18{,}07$.
:::

::: attention Erreur fréquente
Croire que les deux lancers sont égaux parce que les premiers chiffres sont les mêmes : un seul rang différent suffit.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Lire une abscisse sur un agrandissement",
            "partie": _I,
            "enonce": r"Le lancer de Paul est marqué par le point $P$ sur l'agrandissement de la demi-droite graduée entre $18$ et $18{,}1$ (figure). Quelle est la longueur de ce lancer, en mètres ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["18,04"],
            "acceptees": ["18,04", "18.04", "18,040"],
            "refusees": ["18,4", "18,05", "18,004", "18,03"],
            "placeholder": "nombre à virgule",
            "explication": r"""1. **Valeur d'un intervalle** : l'écart $18{,}1 - 18 = 0{,}1$ est partagé en $10$ intervalles, donc un intervalle vaut $0{,}1 \div 10 = 0{,}01$ (figure).
2. **Compter les intervalles depuis $18$** : le point $P$ est à $4$ intervalles.
3. **Calculer** : $18 + 4 \times 0{,}01 = 18{,}04$.

::: resultat
Le lancer de Paul mesure $18{,}04$ m.
:::

::: attention Erreur fréquente
Prendre un intervalle pour $0{,}1$ (on trouve $18{,}4$) ou compter les traits au lieu des intervalles (on trouve $18{,}05$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Arrondir",
            "partie": _IV,
            "enonce": r"Associer chaque arrondi demandé à son résultat.",
            "gauche": [
                r"Sacha, $17{,}96$, au dixième",
                r"Lou, $18{,}075$, au centième",
                r"Adam, $18{,}69$, à l'unité",
                r"Noé, $18{,}07$, au dixième",
            ],
            "droite": [r"$18{,}0$", r"$18{,}08$", r"$19$", r"$18{,}1$"],
            "explication": r"""1. **Encadrer au rang demandé** : $17{,}9 < 17{,}96 < 18{,}0$ ; $18{,}07 < 18{,}075 < 18{,}08$ ; $18 < 18{,}69 < 19$ ; $18{,}0 < 18{,}07 < 18{,}1$ (figure).
2. **Regarder le chiffre qui suit** : $6$, $5$, $6$ et $7$, tous entre $5$ et $9$.
3. **Prendre la borne supérieure à chaque fois** : $18{,}0$ (avec retenue), $18{,}08$, $19$ et $18{,}1$.

::: resultat
Sacha : $18{,}0$ ; Lou : $18{,}08$ ; Adam : $19$ ; Noé : $18{,}1$.
:::

::: attention Erreur fréquente
Couper au lieu d'arrondir : tronqué au dixième, $17{,}96$ donne $17{,}9$, mais il est plus proche de $18{,}0$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Encadrer et intercaler",
            "partie": _III,
            "enonce": r"Cocher les encadrements justes.",
            "choix": [
                r"$18{,}07 < 18{,}075 < 18{,}08$",
                r"$18 < 17{,}96 < 19$",
                r"$18{,}6 < 18{,}69 < 18{,}7$",
                r"$18{,}69 < 18{,}695 < 18{,}7$",
                r"$18{,}7 < 18{,}69 < 18{,}8$",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Encadrements au centième et au dixième** : $18{,}075$ est entre $18{,}07$ et $18{,}08$ ; $18{,}69$ est entre $18{,}6$ et $18{,}7$ (figure).
2. **Intercaler** : en ajoutant un chiffre, $18{,}690 < 18{,}695 < 18{,}700$ ; un lancer de $18{,}695$ m se placerait entre Adam et Maya.
3. **Les encadrements faux** : $17{,}96$ est plus petit que $18$, et $18{,}69$ est plus petit que $18{,}7$ ; la borne de gauche doit être la plus petite.

::: resultat
Justes : $18{,}07 < 18{,}075 < 18{,}08$ ; $18{,}6 < 18{,}69 < 18{,}7$ ; $18{,}69 < 18{,}695 < 18{,}7$.
:::

::: attention Erreur fréquente
Écrire $18{,}7 < 18{,}69$ en comparant $69$ et $7$ : $69$ centièmes, c'est moins que $70$ centièmes.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Ordre de grandeur d'une somme",
            "partie": _V,
            "enonce": r"On arrondit chacun des cinq lancers à l'unité, puis on additionne. Quel ordre de grandeur de la somme des cinq lancers obtient-on ?",
            "nature": "nombre",
            "reponses": ["92"],
            "acceptees": ["92"],
            "refusees": ["90", "91,495", "91", "93"],
            "placeholder": "nombre entier",
            "explication": r"""1. **Arrondir chaque lancer à l'unité** : $18{,}07 \approx 18$ ; $18{,}7 \approx 19$ ; $17{,}96 \approx 18$ ; $18{,}075 \approx 18$ ; $18{,}69 \approx 19$ (figure).
2. **Additionner de tête** : $18 + 19 + 18 + 18 + 19 = 92$.
3. **Contrôle** : la somme exacte, $91{,}495$, est bien proche de $92$.

::: resultat
Un ordre de grandeur de la somme est $92$ m.
:::

::: attention Erreur fréquente
Arrondir tous les lancers à $18$ (on trouve $90$) : $18{,}7$ et $18{,}69$ sont plus proches de $19$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Contrôler un résultat",
            "partie": _V,
            "enonce": r"Un élève tape la somme exacte des cinq lancers sur sa calculatrice. Quel affichage est vraisemblable ?",
            "choix": [r"$91{,}495$", r"$914{,}95$", r"$9{,}149\,5$", r"$9\,149{,}5$"],
            "bonne": 0,
            "explication": r"""1. **L'ordre de grandeur** : la somme est proche de $92$ (question précédente).
2. **Comparer chaque affichage à $92$** : $91{,}495$ en est très proche ; $914{,}95$ est environ dix fois trop grand, $9{,}149\,5$ dix fois trop petit, $9\,149{,}5$ cent fois trop grand (figure).
3. **Conclure** : seul $91{,}495$ est vraisemblable ; les autres viennent d'une virgule mal placée.

::: resultat
L'affichage vraisemblable est $91{,}495$.
:::

::: attention Erreur fréquente
Recopier un résultat de calculatrice sans le contrôler : une virgule oubliée change tout, et l'ordre de grandeur permet de la repérer.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Arrondi et comparaison",
            "partie": _IV,
            "enonce": r"Arrondis au dixième, les lancers de Noé et de Lou sont égaux ; Noé et Lou sont donc ex aequo.",
            "reponse": False,
            "explication": r"""1. **Les arrondis au dixième** : $18{,}07 \approx 18{,}1$ et $18{,}075 \approx 18{,}1$ ; ils sont bien égaux (figure).
2. **Les valeurs exactes** : $18{,}075 > 18{,}070$ ; Lou a lancé $5$ mm plus loin.
3. **Conclure** : un arrondi est une valeur approchée ; deux nombres différents peuvent avoir le même arrondi, il faut comparer les valeurs exactes.

::: resultat
Faux : les arrondis sont égaux, mais $18{,}075 > 18{,}07$ ; Lou est devant Noé.
:::

::: attention Erreur fréquente
Comparer des arrondis pour départager : on perd les chiffres qui font la différence.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
