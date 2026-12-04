# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Repérer, comparer et arrondir » (6e, notion 130).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (demi-droites graduées et agrandissements, décimaux alignés virgule sous virgule avec
la colonne qui décide, tableaux d'arrondis et d'ordres de grandeur).
Vérifications : verif_quiz.py (lectures d'abscisses, comparaisons et rangements, encadrements, arrondis « au plus
proche » et troncatures, sommes exactes et ordres de grandeur, recalculés en nombres décimaux exacts).
Parties = sections I à V du cours (cours_133.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_130", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 130,
    "titre": "Repérer, comparer et arrondir",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : repérer, comparer, encadrer
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une abscisse",
        "partie": _P[0],
        "enonce": r"Quelle est l'abscisse du point $A$ sur la demi-droite graduée (figure) ?",
        "figure": "a1_enonce",
        "choix": [r"$2{,}6$", r"$2{,}3$", r"$2{,}8$", r"$2{,}03$"],
        "bonne": 0,
        "explication": r"""1. **Valeur d'un intervalle** : entre $2$ et $3$, l'écart $1$ est partagé en $5$ intervalles, donc un intervalle vaut $1 \div 5 = 0{,}2$ (figure).
2. **Compter les intervalles** : depuis $2$, le point $A$ est à $3$ intervalles.
3. **Calculer** : $2 + 3 \times 0{,}2 = 2 + 0{,}6 = 2{,}6$.

::: resultat
$A(2{,}6)$.
:::

::: attention Erreur fréquente
Croire qu'un intervalle vaut toujours $0{,}1$ (on trouve $2{,}3$) : il faut d'abord diviser l'écart par le nombre d'intervalles.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux décimaux",
        "partie": _P[1],
        "enonce": r"$13{,}08 < 13{,}2$.",
        "reponse": True,
        "explication": r"""1. **Les parties entières** sont égales : $13$ et $13$.
2. **Les dixièmes décident** : $0$ dixième pour $13{,}08$, $2$ dixièmes pour $13{,}2 = 13{,}20$ (figure).
3. **Conclure** : $0 < 2$, donc $13{,}08 < 13{,}20$.

::: resultat
Vrai : $13{,}08 < 13{,}2$.
:::

::: attention Erreur fréquente
Comparer $08$ et $2$ comme des entiers : $8$ centièmes, c'est moins que $20$ centièmes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger dans l'ordre croissant",
        "partie": _P[1],
        "enonce": r"Ranger ces nombres dans l'ordre croissant, du plus petit au plus grand.",
        "etapes": [r"$5{,}099$", r"$5{,}1$", r"$5{,}109$", r"$5{,}19$", r"$5{,}9$"],
        "explication": r"""1. **Compléter avec des zéros** pour avoir trois chiffres après la virgule : $5{,}099$ ; $5{,}100$ ; $5{,}109$ ; $5{,}190$ ; $5{,}900$ (figure).
2. **Comparer les dixièmes**, la partie entière étant la même : $0$ pour $5{,}099$, $1$ pour trois nombres, $9$ pour $5{,}9$.
3. **Départager ceux qui ont $1$ dixième** : $5{,}100 < 5{,}109 < 5{,}190$.

::: resultat
$5{,}099 < 5{,}1 < 5{,}109 < 5{,}19 < 5{,}9$.
:::

::: attention Erreur fréquente
Ranger d'après le nombre de chiffres ($5{,}9$ en premier parce qu'il est « court ») : on compare rang par rang, en complétant avec des zéros.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Encadrer au centième",
        "partie": _P[2],
        "enonce": r"On encadre $12{,}736$ au centième : $12{,}73 < 12{,}736 < \ldots$ Quelle est la borne de droite ?",
        "nature": "nombre",
        "reponses": ["12,74"],
        "acceptees": ["12,74", "12.74", "12,740"],
        "refusees": ["12,8", "12,737", "12,73", "12,7"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Garder les chiffres jusqu'aux centièmes** : $12{,}73$, c'est la borne de gauche.
2. **Ajouter $1$ au chiffre des centièmes** : $12{,}73 + 0{,}01 = 12{,}74$, c'est la borne de droite (figure).
3. **Contrôle** : $12{,}730 < 12{,}736 < 12{,}740$.

::: resultat
$12{,}73 < 12{,}736 < 12{,}74$ : la borne de droite est $12{,}74$.
:::

::: attention Erreur fréquente
Ajouter $1$ au dernier chiffre du nombre ($12{,}737$) ou au chiffre des dixièmes ($12{,}8$) : on ajoute $1$ au rang demandé, ici les centièmes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Intercaler",
        "partie": _P[2],
        "enonce": r"Cocher les nombres qui peuvent compléter $2{,}4 < \ldots < 2{,}5$.",
        "choix": [r"$2{,}45$", r"$2{,}409$", r"$2{,}5$", r"$2{,}39$", r"$2{,}499$"],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Écrire les bornes avec trois chiffres après la virgule** : $2{,}400$ et $2{,}500$.
2. **Comparer chaque nombre aux bornes** : $2{,}450$, $2{,}409$ et $2{,}499$ sont plus grands que $2{,}400$ et plus petits que $2{,}500$ (figure).
3. **Les autres** : $2{,}5$ est égal à la borne de droite, pas plus petit ; $2{,}39$ est plus petit que $2{,}4$.

::: resultat
Justes : $2{,}45$, $2{,}409$ et $2{,}499$.
:::

::: attention Erreur fréquente
Penser qu'il n'y a pas de nombre entre $2{,}4$ et $2{,}5$ : en ajoutant un chiffre après la virgule, on en trouve autant qu'on veut.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : arrondir, ordre de grandeur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Arrondir au dixième",
        "partie": _P[3],
        "enonce": r"Quel est l'arrondi au dixième de $9{,}274$ ?",
        "choix": [r"$9{,}3$", r"$9{,}2$", r"$9{,}27$", r"$9$"],
        "bonne": 0,
        "explication": r"""1. **Encadrer au dixième** : $9{,}2 < 9{,}274 < 9{,}3$.
2. **Regarder le chiffre qui suit les dixièmes** : c'est $7$, entre $5$ et $9$ ; $9{,}274$ est après le milieu $9{,}25$ (figure).
3. **Prendre la borne supérieure** : $9{,}3$.

::: resultat
L'arrondi au dixième de $9{,}274$ est $9{,}3$.
:::

::: attention Erreur fréquente
Couper après les dixièmes ($9{,}2$) : c'est une troncature ; l'arrondi est le nombre **le plus proche**.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Arrondir à l'unité",
        "partie": _P[3],
        "enonce": r"L'arrondi à l'unité de $5{,}48$ est $6$.",
        "reponse": False,
        "explication": r"""1. **Encadrer à l'unité** : $5 < 5{,}48 < 6$ ; le milieu est $5{,}5$.
2. **Regarder le chiffre qui suit les unités** : c'est le chiffre des dixièmes, $4$, entre $0$ et $4$ ; $5{,}48$ est avant le milieu (figure).
3. **Prendre la borne inférieure** : $5$.

::: resultat
Faux : l'arrondi à l'unité de $5{,}48$ est $5$.
:::

::: attention Erreur fréquente
Arrondir en deux fois : $5{,}48 \approx 5{,}5$ au dixième, puis $5{,}5 \approx 6$. On regarde seulement le chiffre qui suit le rang demandé.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arrondir avec une retenue",
        "partie": _P[3],
        "enonce": r"Arrondir $0{,}596$ au centième.",
        "nature": "nombre",
        "reponses": ["0,60"],
        "acceptees": ["0,60", "0,6", "0.60"],
        "refusees": ["0,59", "0,5", "0,597", "0,61"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Encadrer au centième** : $0{,}59 < 0{,}596 < 0{,}60$ ; la borne de droite vient de $0{,}59 + 0{,}01 = 0{,}60$, avec une retenue.
2. **Regarder le chiffre qui suit les centièmes** : c'est $6$, entre $5$ et $9$ (figure).
3. **Prendre la borne supérieure** : $0{,}60$, qu'on peut écrire $0{,}6$.

::: resultat
L'arrondi au centième de $0{,}596$ est $0{,}60$.
:::

::: attention Erreur fréquente
Écrire $0{,}510$ ou $0{,}5$ en ajoutant $1$ au $9$ sans retenue : $59$ centièmes plus $1$ centième font $60$ centièmes.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Arrondis et troncature",
        "partie": _P[3],
        "enonce": r"Associer chaque demande, pour le nombre $47{,}352$, à son résultat.",
        "gauche": [r"arrondi à l'unité", r"arrondi au dixième", r"arrondi au centième", r"tronqué au dixième"],
        "droite": [r"$47$", r"$47{,}4$", r"$47{,}35$", r"$47{,}3$"],
        "explication": r"""1. **Arrondi à l'unité** : le chiffre qui suit est $3$, on garde $47$ ; **au dixième** : le chiffre qui suit est $5$, on passe à $47{,}4$ (figure).
2. **Arrondi au centième** : le chiffre qui suit est $2$, on garde $47{,}35$.
3. **Tronqué au dixième** : on coupe simplement après les dixièmes, $47{,}3$, sans regarder la suite.

::: resultat
Unité : $47$ ; dixième : $47{,}4$ ; centième : $47{,}35$ ; tronqué au dixième : $47{,}3$.
:::

::: attention Erreur fréquente
Confondre l'arrondi au dixième et la troncature : ils diffèrent dès que le chiffre qui suit vaut $5$ ou plus.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ordre de grandeur d'un total",
        "partie": _P[4],
        "enonce": r"Léa achète trois articles à $4{,}95$ €, $11{,}2$ € et $7{,}89$ €. Cocher les affirmations justes.",
        "choix": [
            r"Un ordre de grandeur du total est $5 + 11 + 8 = 24$ €.",
            r"Le total exact est $24{,}04$ €.",
            r"Un total de $240{,}4$ € serait vraisemblable.",
            r"Avec $24$ €, Léa peut payer les trois articles.",
            r"Avec $30$ €, Léa peut payer : l'ordre de grandeur suffit pour le savoir.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Arrondir à l'unité et calculer de tête** : $4{,}95 \approx 5$, $11{,}2 \approx 11$, $7{,}89 \approx 8$, et $5 + 11 + 8 = 24$ (figure).
2. **Le total exact** : $4{,}95 + 11{,}2 + 7{,}89 = 24{,}04$, proche de $24$ ; $240{,}4$ est environ dix fois trop grand.
3. **Payer** : $24{,}04 > 24$, donc $24$ € ne suffisent pas ; près de la limite, il faut le total exact. Avec $30$ €, on est loin au-dessus de $24$ : l'estimation suffit.

::: resultat
Justes : l'ordre de grandeur $24$ € ; le total exact $24{,}04$ € ; avec $30$ €, l'ordre de grandeur suffit.
:::

::: attention Erreur fréquente
Conclure avec l'ordre de grandeur quand on est près d'une limite : $24$ € « environ » ne dit pas si $24$ € suffisent.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Repérer, comparer, encadrer",
        "intro": "Lire une abscisse, comparer et ranger des décimaux, encadrer et intercaler.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Arrondir et estimer",
        "intro": "Arrondir à l'unité, au dixième, au centième, ne pas confondre avec couper, ordre de grandeur d'un total.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
