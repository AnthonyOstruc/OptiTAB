# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Masse et volume » (physique-chimie 5e, notion 548).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (balance et melon, gourde, partie agrandie d'une éprouvette, figurine plongée, recette de
crêpes, trois cubes de même taille, feuille d'aluminium froissée, tableaux de proportionnalité, liquide inconnu, pesée
sans tare, atelier savon de Lina).
Vérifications : verif_quiz.py (conversions recalculées, lectures d'éprouvette relues sur les graduations dessinées,
V2 − V1, surfaces des objets immergés, masses des cubes, proportionnalité, tare, égalités des corrigés et des figures
recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_550.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_548", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 548,
    "titre": "Masse et volume",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : la masse, le volume et leur mesure
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le melon de Yanis",
        "partie": _P[0],
        "enonce": r"Yanis pose un melon sur la balance de la cuisine : l’écran affiche $1{,}35$ kg (figure). Quelle est la masse du melon en grammes ?",
        "figure": "a1_enonce",
        "choix": [r"$1~350$ g", r"$135$ g", r"$13~500$ g", r"$0{,}00135$ g"],
        "bonne": 0,
        "explication": r"""1. **Les unités** : $1$ kg $= 1~000$ g ; on passe des kilogrammes aux grammes, une unité plus petite (figure).
2. **Multiplier** : pour passer à une unité plus petite, on multiplie : $1{,}35 \times 1~000$.
3. **Calculer** : on décale la virgule de trois rangs vers la droite : $1{,}35 \times 1~000 = 1~350$.

::: resultat
La masse du melon est $1~350$ g.
:::

::: attention Erreur fréquente
Diviser par $1~000$ au lieu de multiplier, ou ne décaler la virgule que d’un ou deux rangs : $135$ g ou $0{,}00135$ g ne valent pas $1{,}35$ kg.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La gourde de Chloé",
        "partie": _P[1],
        "enonce": r"Chloé remplit d’eau sa gourde de $75$ cL (figure). Elle affirme : « Ma gourde contient $750$ cm$^3$ d’eau. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Les centilitres** : $1$ L $= 100$ cL $= 1~000$ mL, donc $1$ cL $= 10$ mL (figure).
2. **Convertir** : $75$ cL $= 75 \times 10 = 750$ mL.
3. **L’équivalence** : $1$ mL $= 1$ cm$^3$ ; on obtient $750$ mL, soit $750$ cm$^3$.

::: resultat
Vrai : $75$ cL $= 750$ mL $= 750$ cm$^3$.
:::

::: attention Erreur fréquente
Croire que $1$ cL $= 1$ mL : on trouverait $75$ cm$^3$, dix fois trop peu.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une éprouvette",
        "partie": _P[1],
        "enonce": r"Adam a versé de l’eau dans une éprouvette graduée. La figure montre la partie agrandie autour de la surface de l’eau. Quel volume d’eau lit-il, en mL ?",
        "figure": "a3_enonce",
        "reponses": ["38"],
        "nature": "nombre",
        "unite": "mL",
        "acceptees": ["38"],
        "refusees": ["34", "40", "39"],
        "explication": r"""1. **L’écart entre deux traits** : entre $30$ et $40$, on compte $5$ intervalles ; chaque intervalle vaut $10 \div 5 = 2$ mL (figure).
2. **Le bas du ménisque** : l’œil à sa hauteur, on lit le bas du ménisque, quatre traits au-dessus de $30$.
3. **Calculer** : $30 + 4 \times 2 = 38$ ; on obtient $38$ mL.

::: resultat
Adam lit $38$ mL.
:::

::: attention Erreur fréquente
Compter $1$ mL par trait : on lirait $34$ mL. On calcule toujours l’écart entre deux traits avant de lire.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "La figurine d’Emma",
        "partie": _P[2],
        "enonce": r"Pour mesurer le volume d’une figurine en métal, Emma lit $62$ mL d’eau dans l’éprouvette, puis $78$ mL après y avoir fait glisser la figurine (figure). Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"Le volume de la figurine est $16$ mL, soit $16$ cm$^3$.",
            r"La figurine doit être entièrement sous l’eau.",
            r"Le volume de la figurine est $78$ mL.",
            r"La même méthode donnerait le volume d’un bouchon de liège, qui flotte.",
            r"Le niveau monte parce que la figurine prend la place d’une partie de l’eau.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le déplacement d’eau** : la figurine prend la place d’une partie de l’eau, qui monte de $V_1 = 62$ mL à $V_2 = 78$ mL (figure).
2. **Calculer** : $V = V_2 - V_1 = 78 - 62 = 16$ mL, soit $16$ cm$^3$ ; $78$ mL est le volume de l’eau et de la figurine ensemble.
3. **Les conditions** : l’objet doit être entièrement sous l’eau ; un bouchon qui flotte reste en partie hors de l’eau, la méthode ne convient pas.

::: resultat
Vraies : le volume est $16$ mL, soit $16$ cm$^3$ ; la figurine doit être entièrement sous l’eau ; le niveau monte car elle prend la place d’une partie de l’eau.
:::

::: attention Erreur fréquente
Donner $V_2 = 78$ mL comme volume de l’objet : il faut retirer le volume d’eau du départ, $V = V_2 - V_1$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "La recette de Maëlle",
        "partie": _P[0],
        "enonce": r"Pour la fête de la classe, Maëlle prépare une pâte à crêpes avec la recette de la figure. Associer chaque quantité de la recette à la quantité qui lui est égale.",
        "figure": "a5_enonce",
        "gauche": [r"$0{,}4$ L de lait", r"$0{,}25$ kg de farine", r"$7~500$ mg de sucre vanillé", r"$2$ cL d’eau de fleur d’oranger"],
        "droite": [r"$400$ mL", r"$250$ g", r"$7{,}5$ g", r"$20$ cm$^3$"],
        "explication": r"""1. **Les masses** : $1$ kg $= 1~000$ g et $1$ g $= 1~000$ mg ; $0{,}25 \times 1~000 = 250$ g et $7~500 \div 1~000 = 7{,}5$ g (figure).
2. **Les volumes** : $1$ L $= 1~000$ mL, donc $0{,}4$ L $= 400$ mL ; $1$ cL $= 10$ mL, donc $2$ cL $= 20$ mL.
3. **L’équivalence** : $1$ mL $= 1$ cm$^3$, donc $2$ cL d’eau de fleur d’oranger occupent $20$ cm$^3$.

::: resultat
Lait : $400$ mL ; farine : $250$ g ; sucre vanillé : $7{,}5$ g ; eau de fleur d’oranger : $20$ cm$^3$.
:::

::: attention Erreur fréquente
Associer une masse à un volume : des grammes ne s’égalent pas à des millilitres. On convertit les masses entre elles et les volumes entre eux.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : comparer masse et volume
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois cubes de même taille",
        "partie": _P[3],
        "enonce": r"Trois cubes ont exactement la même taille : $2$ cm de côté. L’un est en bois, un autre en aluminium, le troisième en cuivre ; on les pèse (figure). Quelle affirmation est juste ?",
        "figure": "b1_enonce",
        "choix": [r"Ils ont le même volume, mais des masses différentes.", r"Ils ont la même masse, car ils ont la même taille.",
                  r"Le cube de cuivre a le plus grand volume, car il a la plus grande masse.",
                  r"Le cube de bois a le plus petit volume, car il a la plus petite masse."],
        "bonne": 0,
        "explication": r"""1. **Le volume** : les trois cubes ont $2$ cm de côté, donc le même volume : $2 \times 2 \times 2 = 8$ cm$^3$ chacun (figure).
2. **Les masses** : les balances affichent $5{,}6$ g, $21{,}6$ g et $71{,}7$ g : les masses sont différentes.
3. **Conclure** : à volume égal, la masse dépend de la matière ; masse et volume sont deux grandeurs différentes.

::: resultat
Ils ont le même volume, $8$ cm$^3$, mais des masses différentes.
:::

::: attention Erreur fréquente
Croire que l’objet le plus lourd est forcément le plus gros : ici, les trois cubes occupent exactement la même place.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La boule d’aluminium",
        "partie": _P[3],
        "enonce": r"Léna pèse une feuille d’aluminium : $12$ g (figure). Elle la froisse en une petite boule, sans rien enlever. Elle affirme : « La boule a une masse plus petite que la feuille, car elle prend moins de place. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **La quantité de matière** : Léna ne fait que changer la forme de la feuille, sans rien ajouter ni enlever (figure).
2. **La masse** : la masse indique la quantité de matière ; elle ne dépend pas de la forme : la boule a encore une masse de $12$ g.
3. **Conclure** : la boule paraît plus petite, mais sa masse n’a pas changé ; l’affirmation est fausse.

::: resultat
Faux : la boule a la même masse que la feuille, $12$ g.
:::

::: attention Erreur fréquente
Confondre la place occupée et la quantité de matière : un objet froissé, aplati ou coupé garde la même masse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le lait d’Inaya",
        "partie": _P[4],
        "enonce": r"Inaya mesure que $100$ mL de lait ont une masse de $103$ g (figure). Quelle est la masse de $250$ mL de ce même lait, en g ?",
        "figure": "b3_enonce",
        "reponses": ["257,5"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["257,5", "257.5"],
        "refusees": ["250", "206", "353"],
        "explication": r"""1. **La proportionnalité** : pour une même substance, la masse est proportionnelle au volume (figure).
2. **Le coefficient** : on passe de $100$ mL à $250$ mL en multipliant par $250 \div 100 = 2{,}5$.
3. **Calculer** : $103 \times 2{,}5 = 257{,}5$ ; on obtient $257{,}5$ g.

::: resultat
$250$ mL de ce lait ont une masse de $257{,}5$ g.
:::

::: attention Erreur fréquente
Utiliser les valeurs de l’eau ($250$ mL, donc $250$ g) : la règle « $1$ mL a une masse de $1$ g » ne vaut que pour l’eau.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le liquide inconnu",
        "partie": _P[4],
        "enonce": r"Un flacon sans étiquette contient un liquide incolore : de l’eau, de l’éthanol ou de l’eau salée. Le tableau donne la masse de $100$ mL de chacun (figure). Remettre dans l’ordre les étapes pour reconnaître ce liquide.",
        "figure": "b4_enonce",
        "etapes": [
            r"Mesurer $40$ mL du liquide avec l’éprouvette graduée.",
            r"Verser ces $40$ mL dans un bécher posé sur la balance tarée : elle affiche $31{,}6$ g.",
            r"Calculer la masse de $100$ mL : $31{,}6 \times 100 \div 40 = 79$ g.",
            r"Comparer avec le tableau : $79$ g pour $100$ mL, c’est de l’éthanol.",
        ],
        "explication": r"""1. **Mesurer un volume** : on prélève d’abord un volume connu, $40$ mL, lu au bas du ménisque (figure).
2. **Peser, puis calculer** : la balance tarée avec le bécher vide affiche la masse du liquide seul, $31{,}6$ g ; on calcule ensuite la masse de $100$ mL par proportionnalité : $31{,}6 \times 100 \div 40 = 79$ g.
3. **Comparer** : le tableau donne des masses de $100$ mL ; $79$ g, c’est la valeur de l’éthanol.

::: resultat
Mesurer $40$ mL, les peser sur la balance tarée, calculer la masse de $100$ mL, puis comparer : c’est de l’éthanol.
:::

::: attention Erreur fréquente
Comparer directement $31{,}6$ g aux valeurs du tableau : elles sont données pour $100$ mL, il faut d’abord calculer la masse de $100$ mL.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La pesée de Tom",
        "partie": _P[5],
        "enonce": r"Tom pèse un bécher vide : $60$ g. Sans appuyer sur TARE, il y verse $50$ mL d’huile : l’écran affiche $106$ g (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’écran affiche la masse du bécher et de l’huile ensemble.",
            r"La masse de l’huile est $106$ g.",
            r"La masse de l’huile est $106 - 60 = 46$ g.",
            r"$50$ mL d’huile ont forcément une masse de $50$ g, comme $50$ mL d’eau.",
            r"Avec la touche TARE, l’écran aurait affiché directement $46$ g.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Sans la tare** : la balance pèse tout ce qui est posé sur le plateau, le bécher et l’huile : $106$ g (figure).
2. **La masse de l’huile** : on retire la masse du bécher vide : $m = 106 - 60 = 46$ g ; avec la touche TARE, l’écran aurait affiché directement $46$ g.
3. **Huile et eau** : $50$ mL d’huile ont une masse de $46$ g, et non de $50$ g ; la règle « $1$ mL a une masse de $1$ g » ne vaut que pour l’eau.

::: resultat
Vraies : l’écran affiche la masse du bécher et de l’huile ; la masse de l’huile est $106 - 60 = 46$ g ; avec la tare, l’écran aurait affiché $46$ g.
:::

::: attention Erreur fréquente
Oublier la tare et prendre $106$ g pour la masse de l’huile : on compte alors aussi les $60$ g du bécher.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La masse, le volume et leur mesure",
        "intro": "Convertir des masses et des volumes, lire une éprouvette graduée et mesurer le volume d’un solide par déplacement d’eau.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Comparer la masse et le volume",
        "intro": "Distinguer la masse et le volume, utiliser la proportionnalité pour une même substance et éviter les erreurs de mesure.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
