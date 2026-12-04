# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Manipuler les vecteurs du plan » (notion 168).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un drone part de l'entrepôt E(−2 ; 1), livre en L(4 ; 9) puis rejoint la borne B(10 ; 1) (unité : 1 km) :
EL(6 ; 8), EL = 10 km, EB = 12 km (et non 20), D(4 ; −7) tel que EL = DB, M(2,5 ; 7) aux trois quarts du
trajet, pylône Q(7 ; 13) aligné mais hors du segment, route (RS) parallèle et distincte, arguments à trier.
Vérifications : verif_quiz.py.
"""

_I = "Vecteurs, représentants et translations"
_II = "Somme de vecteurs"
_III = "Produit par un réel et colinéarité"
_IV = "Coordonnées dans une base orthonormée"
_V = "Déterminant et colinéarité"
_VI = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le drone de livraison",
    "intro": "Une épreuve en 8 questions : coordonnées, distance, somme de déplacements, parallélogramme, point aux trois quarts, alignement, parallélisme, raisonnements.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Dans un repère orthonormé d'unité $1$ km, un drone part de l'entrepôt $E(-2\,;1)$, livre un colis au point $L(4\,;9)$, puis rejoint la borne de recharge $B(10\,;1)$, en ligne droite à chaque étape (figure).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le vecteur déplacement",
            "partie": _IV,
            "enonce": r"Quelles sont les coordonnées du vecteur déplacement $\overrightarrow{EL}$ ?",
            "choix": [r"$(6\,;8)$", r"$(-6\,;-8)$", r"$(2\,;10)$", r"$(8\,;6)$"],
            "bonne": 0,
            "explication": r"""1. **Arrivée moins départ** : $\overrightarrow{EL}\,(x_L - x_E\,;\,y_L - y_E)$.
2. **Calcul** : $(4 - (-2)\,;\,9 - 1) = (6\,;8)$.
3. **Lecture** : sur le quadrillage, le drone se décale de $6$ vers la droite et de $8$ vers le haut (figure).

::: resultat
$\overrightarrow{EL}\,(6\,;8)$.
:::

::: attention Erreur fréquente
Calculer « départ moins arrivée » : $(-6\,;-8)$ est $\overrightarrow{LE}$, le trajet retour. Quant à $(2\,;10)$, il vient d'une addition des coordonnées de $E$ et de $L$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La longueur de la première étape",
            "partie": _IV,
            "enonce": r"Le trajet de $E$ à $L$ mesure $10$ km.",
            "reponse": True,
            "explication": r"""1. **Norme** : $EL = \|\overrightarrow{EL}\| = \sqrt{6^{2} + 8^{2}}$ (repère orthonormé).
2. **Calcul** : $\sqrt{36 + 64} = \sqrt{100} = 10$.
3. **Lecture** : c'est l'hypoténuse d'un triangle rectangle de côtés $6$ et $8$ (figure).

::: resultat
Vrai : $EL = 10$ km.
:::

::: attention Erreur fréquente
Écrire $EL = 6 + 8 = 14$ : on n'additionne pas le décalage horizontal et le décalage vertical ; le trajet en ligne droite est l'hypoténuse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Somme des deux déplacements",
            "partie": _II,
            "enonce": r"Quelle distance, en km, sépare l'entrepôt $E$ de la borne $B$ ?",
            "nature": "nombre",
            "reponses": ["12"],
            "acceptees": ["12", "12,0"],
            "refusees": ["20", "14", "8", "0"],
            "tolerance": 0,
            "unite": "km",
            "placeholder": "distance EB",
            "explication": r"""1. **Relation de Chasles** : $\overrightarrow{EL} + \overrightarrow{LB} = \overrightarrow{EB}$ : les deux étapes équivalent au déplacement direct de $E$ à $B$.
2. **Coordonnées** : $\overrightarrow{LB}\,(10 - 4\,;\,1 - 9) = (6\,;-8)$, donc $\overrightarrow{EB}\,(6 + 6\,;\,8 + (-8)) = (12\,;0)$.
3. **Distance** : $EB = \sqrt{12^{2} + 0^{2}} = 12$ km, alors que le trajet $E \to L \to B$ mesure $10 + 10 = 20$ km (figure).

::: resultat
$EB = 12$ km.
:::

::: attention Erreur fréquente
Additionner les longueurs : $20$ km est la longueur du trajet en deux étapes, pas la distance $EB$. En général, $\|\overrightarrow{EL} + \overrightarrow{LB}\| \neq EL + LB$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Compléter un parallélogramme",
            "partie": _I,
            "enonce": r"On place un point $D$ tel que $\overrightarrow{EL} = \overrightarrow{DB}$. Quelles sont ses coordonnées ?",
            "choix": [r"$D(4\,;-7)$", r"$D(16\,;9)$", r"$D(-8\,;9)$", r"$D(4\,;7)$"],
            "bonne": 0,
            "explication": r"""1. **Traduire** : $\overrightarrow{DB}\,(x_B - x_D\,;\,y_B - y_D)$ doit valoir $(6\,;8)$, donc $10 - x_D = 6$ et $1 - y_D = 8$.
2. **Résoudre** : $x_D = 10 - 6 = 4$ et $y_D = 1 - 8 = -7$.
3. **Contrôle** : $\overrightarrow{EL} = \overrightarrow{DB}$, donc $ELBD$ est un parallélogramme ; ses diagonales $[EB]$ et $[LD]$ ont bien le même milieu $(4\,;1)$ (figure).

::: resultat
$D(4\,;-7)$.
:::

::: attention Erreur fréquente
Inverser les lettres et résoudre $\overrightarrow{BD} = \overrightarrow{EL}$, ce qui donne $D(16\,;9)$. Dans $\overrightarrow{DB}$, $D$ est le départ et $B$ l'arrivée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Arrêt aux trois quarts",
            "partie": _III,
            "enonce": r"Batterie faible : sur le trajet de $E$ vers $L$, le drone s'arrête au point $M$ tel que $\overrightarrow{EM} = \dfrac{3}{4}\overrightarrow{EL}$. Quelles sont les coordonnées de $M$ ?",
            "choix": [r"$M(2{,}5\,;7)$", r"$M(4{,}5\,;6)$", r"$M(3\,;6{,}75)$", r"$M(1\,;5)$"],
            "bonne": 0,
            "explication": r"""1. **Produit par un réel** : $\dfrac{3}{4}\overrightarrow{EL}$ a pour coordonnées $\left(\dfrac{3}{4} \times 6\,;\,\dfrac{3}{4} \times 8\right) = (4{,}5\,;6)$.
2. **Partir de $E$** : $x_M = -2 + 4{,}5 = 2{,}5$ et $y_M = 1 + 6 = 7$.
3. **Contrôle** : $0 \lt \dfrac{3}{4} \lt 1$, donc $M$ est sur le segment $[EL]$, aux trois quarts du trajet (figure).

::: resultat
$M(2{,}5\,;7)$.
:::

::: attention Erreur fréquente
Donner les coordonnées du vecteur $\overrightarrow{EM}\,(4{,}5\,;6)$ comme celles du point $M$ : il faut partir de $E$. Autre piège : prendre les trois quarts des coordonnées de $L$, soit $(3\,;6{,}75)$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Le pylône",
            "partie": _V,
            "enonce": r"Un pylône est situé au point $Q(7\,;13)$. Pendant le trajet de $E$ à $L$, le drone passe au-dessus de ce pylône.",
            "reponse": False,
            "explication": r"""1. **Colinéarité** : $\overrightarrow{EQ}\,(9\,;12)$ et $\det(\overrightarrow{EL}, \overrightarrow{EQ}) = 6 \times 12 - 9 \times 8 = 72 - 72 = 0$ : $E$, $L$ et $Q$ sont alignés.
2. **Position** : $\overrightarrow{EQ} = \dfrac{3}{2}\overrightarrow{EL}$, avec $\dfrac{3}{2} \gt 1$ : $Q$ est sur la droite $(EL)$, mais au-delà de $L$.
3. **Conclusion** : le trajet $[EL]$ s'arrête en $L$ ; le drone ne survole pas $Q$ (figure).

::: resultat
Faux : $Q$ est aligné avec $E$ et $L$, mais en dehors du segment $[EL]$.
:::

::: attention Erreur fréquente
Confondre « aligné avec $E$ et $L$ » et « sur le segment $[EL]$ » : un déterminant nul place $Q$ sur la droite ; c'est le coefficient $k$ tel que $\overrightarrow{EQ} = k\overrightarrow{EL}$, compris ou non entre $0$ et $1$, qui dit s'il est sur le segment.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une route et le trajet",
            "partie": _V,
            "enonce": r"Une route rectiligne passe par $R(2\,;-1)$ et $S(-1\,;-5)$. Quelle est la position de la droite $(RS)$ par rapport à la droite $(EL)$ ?",
            "choix": [
                "Parallèle à $(EL)$ et distincte",
                "Confondue avec $(EL)$",
                "Sécante à $(EL)$",
                "On ne peut pas conclure sans figure",
            ],
            "bonne": 0,
            "explication": r"""1. **Directions** : $\overrightarrow{RS}\,(-3\,;-4)$ et $\det(\overrightarrow{EL}, \overrightarrow{RS}) = 6 \times (-4) - (-3) \times 8 = -24 + 24 = 0$ : les droites sont parallèles.
2. **Confondues ?** : $\overrightarrow{ER}\,(4\,;-2)$ et $\det(\overrightarrow{EL}, \overrightarrow{ER}) = 6 \times (-2) - 4 \times 8 = -44 \neq 0$ : $R$ n'est pas sur $(EL)$.
3. **Conclusion** : $(RS)$ est parallèle à $(EL)$ et distincte ; d'ailleurs $\overrightarrow{EL} = -2\overrightarrow{RS}$ (figure).

::: resultat
$(RS)$ est parallèle à $(EL)$ et distincte.
:::

::: attention Erreur fréquente
S'arrêter au premier déterminant : il prouve le parallélisme, mais deux droites parallèles peuvent être confondues. Un second test, avec un point, est nécessaire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Trier les arguments",
            "partie": _VI,
            "enonce": r"Des élèves ont rédigé ces arguments sur le trajet du drone. Cocher ceux qui sont corrects.",
            "choix": [
                r"Le trajet $E \to L \to B$ mesure $20$ km, donc $EB = 20$ km",
                r"$\overrightarrow{EL}\,(4 - (-2)\,;\,9 - 1)$, car on calcule « arrivée moins départ »",
                r"$\det(\overrightarrow{EL}, \overrightarrow{EQ}) = 0$, donc $Q$ est sur le segment $[EL]$",
                r"$\overrightarrow{EL} = \overrightarrow{DB}$, donc $ELBD$ est un parallélogramme",
                r"$\overrightarrow{EL}\,(6\,;8)$ et $\overrightarrow{LB}\,(6\,;-8)$ ont la même norme, donc ils sont égaux",
            ],
            "bonnes": [1, 3],
            "explication": r"""1. **Longueurs** : $EB = 12$ km (question 3) ; $20$ km est la longueur du trajet en deux étapes : incorrect.
2. **Coordonnées** : « arrivée moins départ » est la bonne règle : correct.
3. **Droite ou segment** : $\overrightarrow{EQ} = \dfrac{3}{2}\overrightarrow{EL}$, donc $Q$ est au-delà de $L$ : incorrect.
4. **Parallélogramme** : en suivant $E \to L \to B \to D$, les côtés $[EL]$ et $[DB]$ sont opposés, parallèles, de même longueur et de même sens : $ELBD$ est un parallélogramme : correct.
5. **Norme seule** : $(6\,;8)$ et $(6\,;-8)$ ont la même norme $10$, mais pas la même direction : incorrect (figure).

::: resultat
Corrects : $\overrightarrow{EL}\,(4 - (-2)\,;\,9 - 1)$ ; $\overrightarrow{EL} = \overrightarrow{DB}$ donne le parallélogramme $ELBD$.
:::

::: attention Erreur fréquente
Juger un vecteur par sa seule longueur : un vecteur, c'est une direction, un sens et une norme ; deux vecteurs ne sont égaux que si les trois coïncident.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
