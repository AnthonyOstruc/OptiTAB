# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les transformations chimiques » (physique-chimie 5e, notion 553).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (solide jaune qui apparaît, flacon de dioxygène, pesées de la coquille, montage à tube à
dégagement, charbon dans l'air et dans le dioxygène, rondelles de banane, chaîne rouillée, six situations, quatre
observations, cahier, forge).
Vérifications : verif_quiz.py (masses recalculées, bilans dans le bon sens, classement des situations, égalités
recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_555.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_553", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 553,
    "titre": "Les transformations chimiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : signes, réactifs et produits, combustion du carbone
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le tube de Clara",
        "partie": _P[0],
        "enonce": r"En cours, Clara verse une solution incolore dans une autre solution incolore : aussitôt, le mélange se trouble et un solide jaune apparaît (figure). Que peut-on en conclure ?",
        "figure": "a1_enonce",
        "choix": [r"Une nouvelle substance est apparue : c’est une transformation chimique.",
                  r"C’est une dissolution, puisque Clara a mélangé deux liquides.",
                  r"C’est un changement d’état, puisqu’un solide apparaît.",
                  r"Il ne s’est rien passé de chimique, puisqu’aucune bulle ne s’est formée."],
        "bonne": 0,
        "explication": r"""1. **Observer** : avant, deux liquides incolores et limpides ; après, un solide jaune qui trouble le mélange (figure).
2. **Le signe** : un solide qui apparaît dans un liquide est un signe de transformation chimique ; ce solide jaune n’existait pas avant : c’est une nouvelle substance.
3. **Écarter les pièges** : une dissolution ne fait pas apparaître de solide ; un changement d’état ne change pas la substance ; et une transformation chimique ne fait pas toujours des bulles.

::: resultat
Une nouvelle substance, le solide jaune, est apparue : c’est une transformation chimique.
:::

::: attention Erreur fréquente
Croire qu’une transformation chimique fait toujours des bulles : un solide qui apparaît ou un changement de couleur en sont aussi des signes.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le bilan de Malik",
        "partie": _P[2],
        "enonce": r"Malik écrit le bilan de la combustion du charbon de bois dans le dioxygène (figure) : « dioxyde de carbone $+$ dioxygène $\to$ carbone ». Il affirme que ce bilan est juste.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les réactifs** : au départ, il y a le carbone du charbon de bois et le dioxygène ; ils sont consommés (figure).
2. **Le produit** : la combustion forme du dioxyde de carbone, que l’on met en évidence avec l’eau de chaux.
3. **Écrire le bilan** : réactifs à gauche, produit à droite : carbone $+$ dioxygène $\to$ dioxyde de carbone ; le bilan de Malik est faux.

::: resultat
Faux : le bilan juste est carbone $+$ dioxygène $\to$ dioxyde de carbone.
:::

::: attention Erreur fréquente
Placer un produit à gauche de la flèche : à gauche, les réactifs (au départ) ; à droite, les produits (à l’arrivée).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La coquille de Romain",
        "partie": _P[1],
        "enonce": r"Romain pèse une coquille d’œuf sèche, faite surtout de calcaire : $3{,}2$ g. Il la plonge une nuit dans du vinaigre : des bulles se forment. Le lendemain, il la rince et la sèche : elle ne pèse plus que $1{,}4$ g (figure). Quelle masse de coquille a été consommée, en g ?",
        "figure": "a3_enonce",
        "reponses": ["1,8"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["1,8", "1.8"],
        "refusees": ["3,2", "1,4", "4,6"],
        "explication": r"""1. **Un réactif consommé** : le calcaire de la coquille est un réactif : il est consommé et se transforme en dioxyde de carbone et en substances dissoutes ; la coquille diminue (figure).
2. **Calculer** : masse consommée $= 3{,}2 - 1{,}4 = 1{,}8$ g.
3. **Vérifier** : $1{,}4 + 1{,}8 = 3{,}2$ g ; on retrouve la masse de départ.

::: resultat
$1{,}8$ g de coquille ont été consommés.
:::

::: attention Erreur fréquente
Répondre $1{,}4$ g : c’est la masse de coquille qui reste, pas celle qui a été consommée.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le gaz de Sacha",
        "partie": _P[1],
        "enonce": r"Sacha veut savoir quel gaz se forme quand on verse du vinaigre sur du bicarbonate de soude (figure). Remettre les étapes de son expérience dans l’ordre.",
        "figure": "a4_enonce",
        "etapes": [
            r"Mettre une pincée de bicarbonate de soude dans un tube à essai.",
            r"Verser un peu de vinaigre, puis boucher aussitôt avec le bouchon muni du tube à dégagement.",
            r"Faire barboter le gaz qui se dégage dans un tube d’eau de chaux.",
            r"Observer l’eau de chaux et conclure.",
        ],
        "explication": r"""1. **Réaliser la transformation** : on met les réactifs, le bicarbonate de soude puis le vinaigre, dans le tube, que l’on bouche aussitôt pour récupérer le gaz (figure).
2. **Conduire le gaz** : le tube à dégagement amène le gaz dans l’eau de chaux.
3. **Conclure** : l’eau de chaux se trouble : le gaz formé est du dioxyde de carbone, un produit de la transformation.

::: resultat
Bicarbonate dans le tube ; vinaigre, puis bouchon ; gaz dans l’eau de chaux ; observation et conclusion.
:::

::: attention Erreur fréquente
Attendre la fin de l’effervescence pour boucher le tube : le gaz s’est déjà échappé dans l’air et le test ne marche plus.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dans l’air ou dans le dioxygène",
        "partie": _P[2],
        "enonce": r"Le professeur de Gabriel fait brûler deux morceaux identiques de charbon de bois : l’un dans l’air, l’autre dans un flacon de dioxygène. Ensuite, il verse de l’eau de chaux dans le flacon et agite : elle se trouble (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Le charbon de bois brûle plus vivement dans l’air que dans le dioxygène.",
            r"Le carbone et le dioxygène sont les réactifs de cette combustion.",
            r"L’eau de chaux troublée montre qu’il s’est formé du dioxyde de carbone.",
            r"Le dioxygène est un produit de la combustion.",
            r"Le charbon de bois est consommé : il diminue peu à peu.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Air ou dioxygène** : l’air ne contient qu’environ un cinquième de dioxygène ; dans le dioxygène, le charbon brûle beaucoup plus vivement, avec une lumière éclatante (figure).
2. **Réactifs et produit** : le carbone et le dioxygène sont consommés : ce sont les réactifs ; le dioxyde de carbone, qui trouble l’eau de chaux, est le produit.
3. **Le bilan** : carbone $+$ dioxygène $\to$ dioxyde de carbone ; le charbon de bois, consommé, diminue peu à peu.

::: resultat
Vraies : le carbone et le dioxygène sont les réactifs ; l’eau de chaux troublée montre la formation de dioxyde de carbone ; le charbon est consommé.
:::

::: attention Erreur fréquente
Prendre le dioxygène pour un produit : il est présent au départ et il est consommé, c’est un réactif.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : classer, vie courante, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La banane de Valentin",
        "partie": _P[4],
        "enonce": r"Valentin coupe une banane en rondelles et les laisse à l’air : en une heure, la chair jaune pâle devient brune (figure). Que se passe-t-il ?",
        "figure": "b1_enonce",
        "choix": [r"Une nouvelle substance brune se forme : c’est une transformation chimique.",
                  r"La banane fond au contact de l’air : c’est un changement d’état.",
                  r"La banane se dissout dans l’air : c’est un mélange.",
                  r"La couleur change, mais aucune nouvelle substance n’apparaît."],
        "bonne": 0,
        "explication": r"""1. **Observer** : la chair, d’abord jaune pâle, devient brune au contact de l’air (figure).
2. **Le signe** : un changement de couleur est un signe de transformation chimique ; la substance brune n’existait pas avant : c’est une nouvelle substance.
3. **Comparer** : comme une pomme coupée, la banane brunit à l’air, et l’on ne peut pas lui rendre sa couleur d’origine.

::: resultat
Une nouvelle substance brune se forme : c’est une transformation chimique.
:::

::: attention Erreur fréquente
Croire qu’un changement de couleur ne change rien : ici, la couleur change parce qu’une nouvelle substance est apparue.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le vélo d’Agathe",
        "partie": _P[4],
        "enonce": r"Agathe a laissé son vélo dehors tout l’hiver : la chaîne en fer est couverte d’une couche orange qui s’effrite (figure). Elle affirme : « La rouille est une nouvelle substance : la chaîne a subi une transformation chimique. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Observer** : le fer, gris et brillant, s’est couvert d’une couche orange qui s’effrite (figure).
2. **La nouvelle substance** : la rouille n’a ni la couleur ni les propriétés du fer : c’est une nouvelle substance, formée à partir du fer, au contact de l’eau et de l’air.
3. **Conclure** : une partie du fer a disparu et une nouvelle substance est apparue : c’est une transformation chimique ; l’affirmation est vraie.

::: resultat
Vrai : la rouille est une nouvelle substance, le fer a subi une transformation chimique.
:::

::: attention Erreur fréquente
Croire que la rouille est une simple saleté posée sur le fer : elle s’est formée à partir du fer lui-même.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les six situations d’Ethan",
        "partie": _P[3],
        "enonce": r"Ethan a noté six situations (figure). Combien sont des transformations chimiques ?",
        "figure": "b3_enonce",
        "reponses": ["3"],
        "nature": "nombre",
        "unite": "",
        "acceptees": ["3"],
        "refusees": ["6", "4", "5"],
        "explication": r"""1. **La question à se poser** : pour chaque situation, une nouvelle substance apparaît-elle (figure) ?
2. **Les trois transformations chimiques** : le feu d’artifice (lumière, fumées), la pâte à pizza qui dore (nouvelle substance brune) et l’allumette qui s’enflamme (combustion).
3. **Les trois autres** : la flaque qui s’évapore et le sorbet qui fond sont des changements d’état ; la grenadine dans l’eau est un mélange : aucune nouvelle substance n’apparaît.

::: resultat
$3$ situations sont des transformations chimiques.
:::

::: attention Erreur fréquente
Compter le sorbet qui fond parce qu’il change d’aspect : il reste du sorbet, seul son état change. Un changement d’aspect ne suffit pas, il faut une nouvelle substance.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les observations de Jade",
        "partie": _P[3],
        "enonce": r"Jade a fait quatre observations (figure). Associer chacune à ce qu’elle montre.",
        "figure": "b4_enonce",
        "gauche": [r"Un gaz qui trouble l’eau de chaux.",
                   r"Une poudre blanche de sulfate de cuivre anhydre qui devient bleue.",
                   r"Des bulles qui montent dans une casserole d’eau posée sur le feu.",
                   r"Une tache orange qui s’étend sur une clôture en fer."],
        "droite": [r"Du dioxyde de carbone est présent.", r"De l’eau est présente.",
                   r"De la vapeur d’eau : aucune nouvelle substance.", r"De la rouille : une nouvelle substance s’est formée."],
        "explication": r"""1. **Les deux tests** : l’eau de chaux se trouble au contact du dioxyde de carbone ; le sulfate de cuivre anhydre bleuit au contact de l’eau (figure).
2. **Les bulles de l’ébullition** : ce sont des bulles de vapeur d’eau ; l’eau reste de l’eau : c’est un changement d’état.
3. **La rouille** : la tache orange est une nouvelle substance formée à partir du fer : c’est une transformation chimique.

::: resultat
Eau de chaux troublée : dioxyde de carbone ; sulfate de cuivre bleui : eau ; bulles de l’eau qui bout : vapeur d’eau ; tache orange : rouille.
:::

::: attention Erreur fréquente
Voir une transformation chimique dans toutes les bulles : celles de l’eau qui bout sont faites de vapeur d’eau, la même substance que l’eau liquide.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Lucas",
        "partie": _P[5],
        "enonce": r"Lucas relit les phrases de son cahier (figure). Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Toutes les bulles sont le signe d’une transformation chimique.",
            r"Le sucre dissous dans l’eau est toujours du sucre : ce n’est pas une transformation chimique.",
            r"Dans un bilan, les produits s’écrivent à gauche de la flèche.",
            r"L’eau de chaux se trouble au contact du dioxyde de carbone, sans devenir du dioxyde de carbone.",
            r"Quand du charbon de bois brûle, sa matière disparaît sans rien former.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **Bulles et dissolution** : l’eau qui bout fait des bulles de vapeur d’eau, sans nouvelle substance ; le sucre dissous reste du sucre (figure).
2. **Le bilan et l’eau de chaux** : les réactifs s’écrivent à gauche de la flèche, les produits à droite ; l’eau de chaux se trouble au contact du dioxyde de carbone, elle ne se transforme pas en ce gaz.
3. **La matière** : elle ne disparaît pas ; le charbon de bois qui brûle se transforme surtout en dioxyde de carbone, qui part dans l’air.

::: resultat
Vraies : le sucre dissous reste du sucre ; l’eau de chaux se trouble au contact du dioxyde de carbone, sans en devenir.
:::

::: attention Erreur fréquente
Croire qu’une substance qui « disparaît » n’existe plus : elle s’est transformée en d’autres substances, parfois invisibles comme un gaz.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Signes, réactifs, produits et combustion",
        "intro": "Reconnaître une transformation chimique à ses signes, nommer réactifs et produits, identifier le dioxyde de carbone et écrire le bilan de la combustion du carbone.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Classer les situations, vie courante et pièges",
        "intro": "Distinguer transformation chimique, changement d’état et mélange, reconnaître les transformations de la vie courante et éviter les pièges classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
