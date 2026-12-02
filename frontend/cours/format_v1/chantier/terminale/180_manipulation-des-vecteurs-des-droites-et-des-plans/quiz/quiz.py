# -*- coding: utf-8 -*-
"""Quiz du chapitre « Manipulation des vecteurs, des droites et des plans de l'espace » (Terminale, notion 180).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (schémas 3D contrôlés). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_167.txt) : I, II, III, IV, V + VI. Autres données que le cours.
"""

_CHAPITRE = {
    "notion": 180,
    "titre": "Manipulation des vecteurs, des droites et des plans de l'espace",
    "parties": [
        "Vecteurs de l'espace",
        "Droites, plans et vecteurs coplanaires",
        "Bases et repères",
        "Positions relatives et théorème du toit",
        "Sections et méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vecteurs, coplanarité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Relation de Chasles",
        "partie": "Vecteurs de l'espace",
        "enonce": r"Dans le cube $ABCDEFGH$ (figure), $\overrightarrow{EF} + \overrightarrow{FG} + \overrightarrow{GC}$ est égal à :",
        "figure": "a1_enonce",
        "choix": [r"$\overrightarrow{EC}$", r"$\overrightarrow{EG}$", r"$\overrightarrow{CE}$", r"$\overrightarrow{AC}$"],
        "bonne": 0,
        "explication": r"""Relation de Chasles : on enchaîne les vecteurs bout à bout, de $E$ à $F$, puis à $G$, puis à $C$.

$$\overrightarrow{EF} + \overrightarrow{FG} + \overrightarrow{GC} = \overrightarrow{EC}$$

::: resultat
La somme est $\overrightarrow{EC}$ : elle va du point de départ $E$ au point d'arrivée $C$, en suivant une grande diagonale du cube.
:::

::: attention Erreur fréquente
Répondre $\overrightarrow{CE}$ : le vecteur somme part du **premier** point et arrive au **dernier**. S'arrêter à $\overrightarrow{EG}$ oublie le dernier vecteur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vecteurs égaux",
        "partie": "Vecteurs de l'espace",
        "enonce": r"Dans le cube $ABCDEFGH$, $\overrightarrow{EH} = \overrightarrow{BC}$.",
        "reponse": True,
        "explication": r"""$[EH]$ et $[BC]$ sont deux arêtes parallèles, de même longueur et de même sens (toutes deux égales à $\overrightarrow{AD}$) : $EHCB$ est un parallélogramme.

::: resultat
Vrai : $\overrightarrow{EH} = \overrightarrow{BC} = \overrightarrow{AD}$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Combinaison linéaire",
        "partie": "Droites, plans et vecteurs coplanaires",
        "enonce": r"$\vec{u}\,(1\,;2\,;0)$, $\vec{v}\,(0\,;1\,;1)$ et $\vec{w}\,(2\,;5\,;1)$. On cherche $a$ et $b$ tels que $\vec{w} = a\vec{u} + b\vec{v}$. Donner $b$.",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "1,0", "5-4"],
        "refusees": ["2", "5", "0", "3"],
        "explication": r"""On écrit les trois coordonnées :

$$
\begin{cases}
a = 2 \\
2a + b = 5 \\
b = 1
\end{cases}
$$

La première et la troisième donnent $a = 2$ et $b = 1$ ; la deuxième est vérifiée ($4 + 1 = 5$).

::: resultat
$b = 1$ : $\vec{w} = 2\vec{u} + \vec{v}$, donc $\vec{u}$, $\vec{v}$, $\vec{w}$ sont coplanaires.
:::

::: attention Erreur fréquente
Ne pas vérifier la troisième équation : c'est elle qui décide de la coplanarité.
:::""",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vecteurs non coplanaires",
        "partie": "Droites, plans et vecteurs coplanaires",
        "enonce": r"$\vec{u}\,(1\,;0\,;2)$, $\vec{v}\,(0\,;1\,;1)$ et $\vec{w}\,(1\,;2\,;5)$. Remettre dans l'ordre la démonstration : ces vecteurs ne sont pas coplanaires.",
        "etapes": [
            r"On cherche deux réels $a$ et $b$ tels que $\vec{w} = a\vec{u} + b\vec{v}$.",
            r"Abscisses : $a = 1$ ; ordonnées : $b = 2$.",
            r"Cotes : $2a + b = 4$, alors que la cote de $\vec{w}$ vaut $5$.",
            r"La troisième équation est fausse : $\vec{u}$, $\vec{v}$, $\vec{w}$ ne sont pas coplanaires.",
        ],
        "explication": r"""Méthode : $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires ; on résout avec deux coordonnées, puis on **teste la troisième**.

::: resultat
Pas de couple $(a\,;b)$ : $(\vec{u}, \vec{v}, \vec{w})$ est même une base de l'espace.
:::

::: attention Erreur fréquente
Conclure dès que l'on trouve $a$ et $b$ avec deux équations, sans tester la troisième.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plans et coplanarité",
        "partie": "Droites, plans et vecteurs coplanaires",
        "enonce": r"Cocher les affirmations **vraies** ($ABCDEFGH$ est un cube).",
        "choix": [
            r"Trois points non alignés définissent un unique plan.",
            r"Si $\vec{w} = 3\vec{u} - 2\vec{v}$, alors $\vec{u}$, $\vec{v}$, $\vec{w}$ sont coplanaires.",
            r"Deux vecteurs colinéaires suffisent à diriger un plan.",
            r"$\overrightarrow{EF}$, $\overrightarrow{EH}$ et $\overrightarrow{EG}$ sont coplanaires.",
            r"$\overrightarrow{EF}$, $\overrightarrow{EH}$ et $\overrightarrow{EA}$ sont coplanaires.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Trois points non alignés : le plan $(ABC)$, dirigé par $\overrightarrow{AB}$ et $\overrightarrow{AC}$.
- $\vec{w}$ est une combinaison linéaire de $\vec{u}$ et $\vec{v}$.
- Un plan est dirigé par deux vecteurs **non** colinéaires.
- $\overrightarrow{EG} = \overrightarrow{EF} + \overrightarrow{EH}$ : les trois sont dans le plan $(EFG)$.
- $A$ n'est pas dans le plan $(EFG)$ : $\overrightarrow{EF}$, $\overrightarrow{EH}$, $\overrightarrow{EA}$ forment une base.

::: resultat
Vraies : trois points non alignés, la combinaison linéaire, et $\overrightarrow{EF}$, $\overrightarrow{EH}$, $\overrightarrow{EG}$ coplanaires.
:::""",
    },

    # ================================================================ quiz 2 : coordonnées, positions relatives
    {
        "id": "b1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Milieu",
        "partie": "Bases et repères",
        "enonce": r"$A(1\,;4\,;-2)$ et $B(3\,;0\,;4)$. Donner la cote $z$ du milieu de $[AB]$.",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "(-2+4)/2", "2/2"],
        "refusees": ["2", "3", "6", "-1"],
        "explication": r"""La cote du milieu est la moyenne des cotes : $\dfrac{-2 + 4}{2}$.

::: resultat
Le milieu est $(2\,;2\,;1)$ : sa cote vaut $1$.
:::

::: attention Erreur fréquente
Calculer la différence au lieu de la moyenne ($4 - (-2) = 6$ est une coordonnée de $\overrightarrow{AB}$).
:::""",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Points alignés",
        "partie": "Bases et repères",
        "enonce": r"$A(1\,;0\,;2)$, $B(2\,;1\,;1)$ et $C(4\,;3\,;-1)$. Ces trois points sont :",
        "choix": [r"alignés", r"non alignés", r"confondus", r"on ne peut pas savoir"],
        "bonne": 0,
        "explication": r"""$\overrightarrow{AB}\,(1\,;1\,;-1)$ et $\overrightarrow{AC}\,(3\,;3\,;-3) = 3\,\overrightarrow{AB}$ : les vecteurs sont colinéaires.

::: resultat
$A$, $B$, $C$ sont alignés.
:::

::: attention Erreur fréquente
Ne comparer que deux coordonnées : la proportionnalité doit valoir pour les **trois**.
:::""",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculs en coordonnées",
        "partie": "Bases et repères",
        "enonce": r"$P(1\,;2\,;3)$ et $Q(2\,;0\,;5)$. Associer chaque objet à ses coordonnées.",
        "gauche": [r"$\overrightarrow{PQ}$", r"le milieu de $[PQ]$", r"$2\,\overrightarrow{PQ}$", r"$\overrightarrow{QP}$"],
        "droite": [r"$(1\,;-2\,;2)$", r"$(1{,}5\,;1\,;4)$", r"$(2\,;-4\,;4)$", r"$(-1\,;2\,;-2)$"],
        "explication": r"""- $\overrightarrow{PQ}\,(2 - 1\,;0 - 2\,;5 - 3) = (1\,;-2\,;2)$ ;
- milieu : $\left(\frac{1 + 2}{2}\,;\frac{2 + 0}{2}\,;\frac{3 + 5}{2}\right) = (1{,}5\,;1\,;4)$ ;
- $2\,\overrightarrow{PQ}$ : on double chaque coordonnée ;
- $\overrightarrow{QP} = -\overrightarrow{PQ}$.

::: resultat
$(1\,;-2\,;2)$ ; $(1{,}5\,;1\,;4)$ ; $(2\,;-4\,;4)$ ; $(-1\,;2\,;-2)$.
:::

::: attention Erreur fréquente
Calculer $\overrightarrow{PQ}$ par « départ moins arrivée » : c'est **arrivée moins départ**.
:::""",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Deux droites de l'espace",
        "partie": "Positions relatives et théorème du toit",
        "enonce": r"Dans le cube $ABCDEFGH$ (figure), les droites $(EF)$ et $(CG)$ sont :",
        "figure": "b4_enonce",
        "choix": [r"non coplanaires", r"parallèles", r"sécantes", r"confondues"],
        "bonne": 0,
        "explication": r"""- Pas parallèles : $\overrightarrow{EF} = \overrightarrow{AB}$ et $\overrightarrow{CG} = \overrightarrow{AE}$ ne sont pas colinéaires.
- Pas sécantes : $(EF)$ est l'arête avant du dessus, $(CG)$ l'arête verticale arrière droite ; elles n'ont aucun point commun.

::: resultat
$(EF)$ et $(CG)$ sont non coplanaires.
:::

::: attention Erreur fréquente
Se fier à la figure : en perspective, deux droites peuvent **sembler** se couper sans avoir de point commun.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Positions relatives",
        "partie": "Positions relatives et théorème du toit",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Deux droites de l'espace qui ne sont pas parallèles sont sécantes.",
            r"Deux plans distincts qui ont un point commun sont sécants suivant une droite.",
            r"Si deux plans sécants contiennent deux droites parallèles, leur droite d'intersection est parallèle à ces droites.",
            r"Si $d$ est dirigée par $\vec{w}$ et $\mathcal{P}$ par $\vec{u}$, $\vec{v}$, avec $\vec{u}$, $\vec{v}$, $\vec{w}$ non coplanaires, alors $d$ et $\mathcal{P}$ sont sécants.",
            r"Deux droites parallèles à un même plan sont parallèles entre elles.",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""- Faux : elles peuvent être non coplanaires.
- Vrai : deux plans parallèles distincts n'ont aucun point commun.
- Vrai : c'est le théorème du toit.
- Vrai : $\vec{w}$ n'est pas dans la direction du plan.
- Faux : dans un cube, $(AB)$ et $(AD)$ sont parallèles au plan $(EFG)$ mais sécantes en $A$.

::: resultat
Vraies : deux plans distincts sécants, le théorème du toit, et la droite sécante au plan.
:::""",
    },

    # ================================================================ quiz 3 : sections, méthodes du bac
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Faces parallèles",
        "partie": "Sections et méthodes du bac",
        "enonce": r"Dans la section d'un cube par un plan, deux côtés situés sur deux faces parallèles sont parallèles.",
        "reponse": True,
        "explication": r"""Un plan qui coupe deux plans parallèles les coupe suivant deux droites parallèles.

::: resultat
Vrai : c'est la règle qui permet de construire une section.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Section d'un cube",
        "partie": "Sections et méthodes du bac",
        "enonce": r"$I$ et $J$ sont les milieux de $[AB]$ et de $[AD]$ (figure). La section du cube par le plan $(IJE)$ est :",
        "figure": "c2_enonce",
        "choix": [r"un triangle", r"un rectangle", r"un trapèze", r"un hexagone"],
        "bonne": 0,
        "explication": r"""Les trois points sont sur trois faces qui se rejoignent en $A$ : $[EI]$ sur la face $ABFE$, $[IJ]$ sur la face $ABCD$, $[JE]$ sur la face $ADHE$. Le plan coupe le « coin » du cube en $A$.

::: resultat
La section est le triangle $IJE$ ($[IJ]$ et $[JE]$, sur des faces cachées, sont en pointillés).
:::

::: attention Erreur fréquente
Chercher un quatrième sommet : le plan ne coupe aucune autre face du cube.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Point d'un plan",
        "partie": "Sections et méthodes du bac",
        "enonce": r"$A(0\,;0\,;0)$, $B(1\,;2\,;0)$ et $C(0\,;1\,;1)$. Pour quelle valeur de $z$ le point $D(2\,;5\,;z)$ appartient-il au plan $(ABC)$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "1,0"],
        "refusees": ["0", "2", "5", "3"],
        "explication": r"""On cherche $\overrightarrow{AD} = a\overrightarrow{AB} + b\overrightarrow{AC}$ :

$$
\begin{cases}
a = 2 \\
2a + b = 5 \\
b = z
\end{cases}
$$

Les deux premières donnent $a = 2$ et $b = 1$ ; la troisième impose alors $z = 1$.

::: resultat
$D(2\,;5\,;1) \in (ABC)$ : $z = 1$.
:::

::: attention Erreur fréquente
Prendre $z = a = 2$ : la cote de $\overrightarrow{AD}$ vaut $0 \times a + 1 \times b = b$.
:::""",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Théorème du toit",
        "partie": "Positions relatives et théorème du toit",
        "enonce": r"Remettre dans l'ordre la démonstration du théorème du toit.",
        "etapes": [
            r"$\mathcal{P}_1$ et $\mathcal{P}_2$ sont sécants suivant $\Delta$, et contiennent deux droites parallèles $d_1 \subset \mathcal{P}_1$ et $d_2 \subset \mathcal{P}_2$.",
            r"Soit $\vec{u}$ un vecteur directeur commun à $d_1$ et $d_2$, $A$ un point de $\Delta$ et $\delta$ la droite passant par $A$ dirigée par $\vec{u}$.",
            r"$A$ est dans les deux plans et $\vec{u}$ dirige $d_1 \subset \mathcal{P}_1$ et $d_2 \subset \mathcal{P}_2$ : $\delta$ est incluse dans $\mathcal{P}_1$ et dans $\mathcal{P}_2$.",
            r"Donc $\delta \subset \mathcal{P}_1 \cap \mathcal{P}_2 = \Delta$ : $\Delta$ est dirigée par $\vec{u}$, parallèle à $d_1$ et à $d_2$.",
        ],
        "explication": r"""Hypothèses, construction d'une droite $\delta$ par un point de l'intersection, inclusion dans les deux plans, conclusion.

::: resultat
Hypothèses → droite $\delta$ → incluse dans les deux plans → $\delta = \Delta$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": "Sections et méthodes du bac",
        "enonce": r"Cocher les affirmations **vraies** ($ABCDEFGH$ est un cube).",
        "choix": [
            r"La section d'un cube par un plan peut être un hexagone.",
            r"La section d'un cube par un plan peut être un cercle.",
            r"$(EG)$ est parallèle à $(AC)$.",
            r"Si $\overrightarrow{AD} = 2\overrightarrow{AB} + \overrightarrow{AC}$, alors $A$, $B$, $C$, $D$ sont coplanaires.",
            r"Deux droites coplanaires sont toujours sécantes.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Un plan peut couper les six faces : section hexagonale (par exemple le plan médiateur d'une grande diagonale).
- Les faces sont planes : une section a des côtés **droits**, jamais un cercle.
- $\overrightarrow{EG} = \overrightarrow{AC}$.
- $\overrightarrow{AD}$ est une combinaison linéaire de $\overrightarrow{AB}$ et $\overrightarrow{AC}$.
- Elles peuvent être parallèles.

::: resultat
Vraies : l'hexagone, $(EG) \parallel (AC)$, et les quatre points coplanaires.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice180", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vecteurs et coplanarité",
        "intro": "Relation de Chasles, combinaisons linéaires, vecteurs coplanaires ou non.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Coordonnées et positions relatives",
        "intro": "Milieu, points alignés, calculs en coordonnées, droites et plans de l'espace.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Sections et méthodes du bac",
        "intro": "Section d'un cube, point d'un plan, théorème du toit et vrai-faux.",
        "duree": 7,
        "parties": [_P[3], _P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
