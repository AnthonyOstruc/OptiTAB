# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Longueurs et périmètres » (6e, notion 135).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (échelle des unités, conversions fléchées, règles graduées, triangles et polygones
cotés, demi-droites graduées avec les côtés reportés au compas, pentagone avec son côté manquant, plan de la
salle avec la porte).
Vérifications : verif_quiz.py (conversions et périmètres recalculés en fractions exactes, graduations relues dans
les figures, triangle constructible et tracé à l'échelle, rangement et appariements uniques).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_135", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 135,
    "titre": "Longueurs et périmètres",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : unités, conversions, mesures
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Unités voisines",
        "partie": _P[0],
        "enonce": r"Combien de centimètres y a-t-il dans $1$ dam ?",
        "choix": [r"$1\,000$", r"$10$", r"$100$", r"$10\,000$"],
        "bonne": 0,
        "explication": r"""1. **Du décamètre au mètre** : $1$ dam $= 10$ m (figure).
2. **Du mètre au centimètre** : $1$ m $= 100$ cm, donc $10$ m $= 10 \times 100 = 1\,000$ cm.
3. **Compter les unités** : de dam à cm, on descend de $3$ unités ; $10 \times 10 \times 10 = 1\,000$.

::: resultat
$1$ dam $= 1\,000$ cm.
:::

::: attention Erreur fréquente
Confondre dam (décamètre, $10$ m) et dm (décimètre, un dixième de mètre) : $1$ dm ne fait que $10$ cm.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Unités mélangées",
        "partie": _P[1],
        "enonce": r"$5$ m $7$ cm $= 5{,}7$ m.",
        "reponse": False,
        "explication": r"""1. **Convertir les centimètres** : $100$ cm $= 1$ m, donc $7$ cm $= 0{,}07$ m (figure).
2. **Ajouter** : $5$ m $+ 0{,}07$ m $= 5{,}07$ m.
3. **Comparer** : $5{,}7$ m $= 570$ cm, alors que $5$ m $7$ cm $= 507$ cm.

::: resultat
Faux : $5$ m $7$ cm $= 5{,}07$ m.
:::

::: attention Erreur fréquente
Écrire les centimètres juste après la virgule : $7$ cm sont $7$ centièmes de mètre, le $7$ va au rang des centièmes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Vers une unité plus grande",
        "partie": _P[1],
        "enonce": r"Convertir $83$ mm en mètres.",
        "nature": "nombre",
        "reponses": ["0,083"],
        "acceptees": ["0,083", "0.083"],
        "refusees": ["8,3", "0,83", "83000", "0,0083"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **La relation** : $1\,000$ mm $= 1$ m (figure).
2. **Vers une unité plus grande, on divise** : $83 \div 1\,000 = 0{,}083$.
3. **Contrôler** : $83$ mm, c'est un peu plus de $8$ cm, moins d'un dixième de mètre ; $0{,}083 < 0{,}1$.

::: resultat
$83$ mm $= 0{,}083$ m.
:::

::: attention Erreur fréquente
Diviser par $100$ ($0{,}83$ m) : il y a $1\,000$ mm dans un mètre, pas $100$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des longueurs",
        "partie": _P[2],
        "enonce": r"Ranger ces longueurs de la plus courte à la plus longue.",
        "etapes": [r"$1{,}04\ \text{m}$", r"$110\ \text{cm}$", r"$1\,120\ \text{mm}$", r"$11{,}3\ \text{dm}$", r"$0{,}0012\ \text{km}$"],
        "explication": r"""1. **Tout écrire en centimètres** : $1{,}04$ m $= 104$ cm ; $1\,120$ mm $= 112$ cm ; $11{,}3$ dm $= 113$ cm ; $0{,}0012$ km $= 120$ cm (figure).
2. **Comparer les nombres** : $104 < 110 < 112 < 113 < 120$.
3. **Revenir aux longueurs données**, dans cet ordre.

::: resultat
$1{,}04$ m $< 110$ cm $< 1\,120$ mm $< 11{,}3$ dm $< 0{,}0012$ km.
:::

::: attention Erreur fréquente
Ranger les nombres sans convertir : $0{,}0012$ paraît tout petit, mais $0{,}0012$ km $= 1{,}2$ m, la plus grande de ces longueurs.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Mesurer avec une règle",
        "partie": _P[2],
        "enonce": r"Une règle graduée en centimètres est posée le long du segment $[PQ]$ (figure). Cocher les égalités justes.",
        "figure": "a5_enonce",
        "choix": [r"$PQ = 6{,}2$ cm", r"$PQ = 62$ mm", r"$PQ = 0{,}062$ m", r"$PQ = 7{,}6$ cm", r"$PQ = 9$ cm"],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire les deux graduations** : $P$ est en face de $1{,}4$ et $Q$ en face de $7{,}6$ (figure).
2. **Faire la différence** : $PQ = 7{,}6 - 1{,}4 = 6{,}2$, soit $6{,}2$ cm.
3. **Convertir** : $6{,}2$ cm $= 62$ mm $= 0{,}062$ m.

::: resultat
Justes : $PQ = 6{,}2$ cm ; $PQ = 62$ mm ; $PQ = 0{,}062$ m.
:::

::: attention Erreur fréquente
Lire seulement la graduation de $Q$ ($7{,}6$ cm), ou additionner les deux graduations ($9$ cm) : le segment ne commence pas au $0$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : périmètres, compas, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Périmètre d'un triangle",
        "partie": _P[3],
        "enonce": r"Le triangle $DEF$ (figure) a pour côtés $DE = 5{,}2$ cm, $EF = 38$ mm et $FD = 0{,}7$ dm. Quel est son périmètre ?",
        "figure": "b1_enonce",
        "choix": [r"$16$ cm", r"$43{,}9$ cm", r"$9{,}7$ cm", r"$160$ cm"],
        "bonne": 0,
        "explication": r"""1. **Même unité** : $EF = 38$ mm $= 3{,}8$ cm ; $FD = 0{,}7$ dm $= 7$ cm (figure).
2. **Additionner les côtés** : $5{,}2 + 3{,}8 + 7 = 16$.
3. **Répondre avec l'unité** : le périmètre est $16$ cm.

::: resultat
Le périmètre du triangle $DEF$ est $16$ cm.
:::

::: attention Erreur fréquente
Additionner les nombres sans convertir ($5{,}2 + 38 + 0{,}7 = 43{,}9$) : on n'additionne que des longueurs écrites dans la même unité.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Côtés de même longueur",
        "partie": _P[3],
        "enonce": r"Un triangle dont les trois côtés mesurent $4{,}6$ cm a un périmètre de $13{,}8$ cm.",
        "reponse": True,
        "explication": r"""1. **Trois côtés de même longueur** : codés de la même façon, ils mesurent chacun $4{,}6$ cm (figure).
2. **Additionner** : $4{,}6 + 4{,}6 + 4{,}6 = 3 \times 4{,}6 = 13{,}8$.
3. **Conclure** : le périmètre est bien $13{,}8$ cm.

::: resultat
Vrai : le périmètre est $13{,}8$ cm.
:::

::: attention Erreur fréquente
Multiplier par $4$ comme pour un carré ($18{,}4$ cm) : un triangle n'a que $3$ côtés.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Reporter au compas",
        "partie": _P[4],
        "enonce": r"Max reporte au compas les trois côtés d'un triangle, bout à bout, sur une demi-droite graduée en centimètres d'origine $O$ (figure). Quel est le périmètre du triangle, en cm ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["9,5"],
        "acceptees": ["9,5", "9.5", "9,50"],
        "refusees": ["2,5", "17,5", "4", "10", "5,5"],
        "placeholder": "nombre de cm",
        "explication": r"""1. **Le principe** : chaque côté est reporté à la suite du précédent, sans changer l'écartement du compas (figure).
2. **Lire le dernier arc** : les trois côtés bout à bout vont de $O$ à la graduation $9{,}5$.
3. **Contrôler** : les côtés mesurent $2{,}5$ cm, $5{,}5 - 2{,}5 = 3$ cm et $9{,}5 - 5{,}5 = 4$ cm ; $2{,}5 + 3 + 4 = 9{,}5$.

::: resultat
Le périmètre du triangle est $9{,}5$ cm.
:::

::: attention Erreur fréquente
Additionner les graduations des arcs ($2{,}5 + 5{,}5 + 9{,}5$) : chaque arc marque déjà la somme des côtés reportés avant lui.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Périmètres de polygones",
        "partie": _P[3],
        "enonce": r"Associer chaque polygone à son périmètre.",
        "gauche": [
            r"Un carré de côté $2{,}5$ m",
            r"Un triangle aux trois côtés de $4$ m",
            r"Un hexagone aux six côtés de $1{,}7$ m",
            r"Un rectangle de $5{,}5$ m sur $2$ m",
        ],
        "droite": [r"$10$ m", r"$12$ m", r"$10{,}2$ m", r"$15$ m"],
        "explication": r"""1. **Compter les côtés** : $4$ pour le carré et le rectangle, $3$ pour le triangle, $6$ pour l'hexagone (figure).
2. **Côtés égaux** : $4 \times 2{,}5 = 10$ ; $3 \times 4 = 12$ ; $6 \times 1{,}7 = 10{,}2$.
3. **Le rectangle** : $5{,}5 + 2 + 5{,}5 + 2 = 15$.

::: resultat
Carré : $10$ m ; triangle : $12$ m ; hexagone : $10{,}2$ m ; rectangle : $15$ m.
:::

::: attention Erreur fréquente
Pour le rectangle, n'additionner que deux côtés ($7{,}5$ m) : le contour en compte quatre.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un côté manquant",
        "partie": _P[5],
        "enonce": r"Un enclos a la forme d'un pentagone de périmètre $64$ m. Quatre de ses côtés mesurent $14$ m, $10{,}5$ m, $1\,200$ cm et $0{,}011$ km. Cocher les affirmations justes.",
        "choix": [
            r"Le cinquième côté mesure $16{,}5$ m",
            r"$1\,200$ cm $= 12$ m",
            r"Avec une entrée de $2$ m, il faut $62$ m de clôture",
            r"$0{,}011$ km $= 110$ m",
            r"Le cinquième côté mesure $47{,}5$ m",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Convertir en mètres** : $1\,200$ cm $= 12$ m ; $0{,}011$ km $= 0{,}011 \times 1\,000$ m $= 11$ m (figure).
2. **Le côté manquant** : $14 + 10{,}5 + 12 + 11 = 47{,}5$ ; $64 - 47{,}5 = 16{,}5$ m ; contrôle : $47{,}5 + 16{,}5 = 64$.
3. **Avec une entrée de $2$ m** : la clôture fait $64 - 2 = 62$ m.

::: resultat
Justes : le cinquième côté mesure $16{,}5$ m ; $1\,200$ cm $= 12$ m ; avec une entrée de $2$ m, $62$ m de clôture.
:::

::: attention Erreur fréquente
Prendre la somme des quatre côtés connus ($47{,}5$ m) pour le cinquième côté : il faut la retrancher du périmètre.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Unités, conversions, mesures",
        "intro": "Relier les unités, convertir, ranger des longueurs, mesurer un segment avec une règle.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Périmètres, compas, problèmes",
        "intro": "Calculer un périmètre, utiliser des côtés égaux, reporter au compas, retrouver un côté manquant.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
