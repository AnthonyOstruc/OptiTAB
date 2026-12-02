# -*- coding: utf-8 -*-
"""Quiz du chapitre « Orthogonalité et distances dans l'espace » (Terminale, notion 92) : 3 quiz de 5 questions + épreuve.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (schémas 3D contrôlés). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_101.txt) : I, II, III, IV, V. Le repère est orthonormé partout.
"""

_CHAPITRE = {
    "notion": 92,
    "titre": "Orthogonalité et distances dans l'espace",
    "parties": [
        "Produit scalaire dans l'espace",
        "Orthogonalité",
        "Équation cartésienne d'un plan",
        "Projeté orthogonal et distance",
        "Méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : produit scalaire, orthogonalité
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Produit scalaire en coordonnées",
        "partie": "Produit scalaire dans l'espace",
        "enonce": r"Dans un repère orthonormé, $\vec{u}\,(2\,;-1\,;3)$ et $\vec{v}\,(1\,;4\,;2)$. Calculer $\vec{u} \cdot \vec{v}$.",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "un nombre",
        "acceptees": ["4", "2-4+6"],
        "refusees": ["12", "-4", "0", "8"],
        "explication": r"""En repère orthonormé : $\vec{u} \cdot \vec{v} = xx' + yy' + zz'$.

$$\vec{u} \cdot \vec{v} = 2 \times 1 + (-1) \times 4 + 3 \times 2 = 2 - 4 + 6$$

::: resultat
$\vec{u} \cdot \vec{v} = 4$
:::

::: attention Erreur fréquente
Oublier le signe de $-1$ (on trouve $12$) : on multiplie les coordonnées **avec leur signe**.
:::""",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Norme",
        "partie": "Produit scalaire dans l'espace",
        "enonce": r"Dans un repère orthonormé, la norme de $\vec{u}\,(2\,;-1\,;2)$ est :",
        "choix": [r"$3$", r"$9$", r"$\sqrt{5}$", r"$5$"],
        "bonne": 0,
        "explication": r"""$\|\vec{u}\| = \sqrt{x^{2} + y^{2} + z^{2}} = \sqrt{4 + 1 + 4} = \sqrt{9}$.

::: resultat
$\|\vec{u}\| = 3$
:::

::: attention Erreur fréquente
Oublier la racine (on trouve $9$, c'est $\|\vec{u}\|^{2} = \vec{u} \cdot \vec{u}$).
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Droites orthogonales",
        "partie": "Orthogonalité",
        "enonce": r"Dans le cube $ABCDEFGH$ (figure), les droites $(AE)$ et $(BC)$ sont :",
        "figure": "a3_enonce",
        "choix": [
            r"orthogonales, mais pas sécantes",
            r"perpendiculaires",
            r"parallèles",
            r"ni orthogonales ni parallèles",
        ],
        "bonne": 0,
        "explication": r"""$(BC)$ est parallèle à $(AD)$, et $(AE) \perp (AD)$ (face $ADHE$ carrée) : donc $(AE)$ et $(BC)$ sont **orthogonales**.

Mais elles n'ont aucun point commun : $(AE)$ est l'arête verticale avant gauche, $(BC)$ l'arête du bas de la face de droite.

::: resultat
$(AE)$ et $(BC)$ sont orthogonales, non sécantes : elles ne sont donc **pas** perpendiculaires.
:::

::: attention Erreur fréquente
Confondre orthogonales et perpendiculaires : « perpendiculaires » veut dire orthogonales **et** sécantes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Droite orthogonale à un plan",
        "partie": "Orthogonalité",
        "enonce": r"Cube $ABCDEFGH$ d'arête $1$, repère $\left(A\,;\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AE}\right)$. La droite $(DF)$ est orthogonale au plan $(BEG)$.",
        "figure": "a4_enonce",
        "reponse": True,
        "explication": r"""$D(0\,;1\,;0)$, $F(1\,;0\,;1)$, $B(1\,;0\,;0)$, $E(0\,;0\,;1)$, $G(1\,;1\,;1)$, donc $\overrightarrow{DF}\,(1\,;-1\,;1)$, $\overrightarrow{BE}\,(-1\,;0\,;1)$ et $\overrightarrow{BG}\,(0\,;1\,;1)$.

$$
\begin{aligned}
\overrightarrow{DF} \cdot \overrightarrow{BE} &= -1 + 0 + 1 = 0 \\
\overrightarrow{DF} \cdot \overrightarrow{BG} &= 0 - 1 + 1 = 0
\end{aligned}
$$

$\overrightarrow{BE}$ et $\overrightarrow{BG}$ ne sont pas colinéaires : $(DF)$ est orthogonale à deux droites sécantes du plan $(BEG)$.

::: resultat
Vrai : $(DF)$ est orthogonale au plan $(BEG)$ ; elle le coupe en $K\left(\frac{2}{3}\,;\frac{1}{3}\,;\frac{2}{3}\right)$.
:::

::: attention Erreur fréquente
Ne tester qu'**une** droite du plan : il en faut deux, sécantes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Angle et produit scalaire",
        "partie": "Produit scalaire dans l'espace",
        "enonce": r"On considère $A(1\,;0\,;0)$, $B(2\,;1\,;0)$ et $C(1\,;1\,;1)$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = 1$",
            r"$\cos\widehat{BAC} = \dfrac{1}{2}$",
            r"$\widehat{BAC} = 60°$",
            r"$(AB) \perp (AC)$",
            r"$AB = 2$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""$\overrightarrow{AB}\,(1\,;1\,;0)$ et $\overrightarrow{AC}\,(0\,;1\,;1)$.

- $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0 + 1 + 0 = 1$, non nul : pas d'orthogonalité.
- $AB = AC = \sqrt{2}$, donc $\cos\widehat{BAC} = \dfrac{1}{\sqrt{2} \times \sqrt{2}} = \dfrac{1}{2}$, d'où $\widehat{BAC} = 60°$.

::: resultat
Vraies : le produit scalaire vaut $1$, $\cos\widehat{BAC} = \frac{1}{2}$ et $\widehat{BAC} = 60°$.
:::

::: attention Erreur fréquente
Oublier de diviser par $AB \times AC$ : le produit scalaire seul n'est pas le cosinus.
:::""",
    },

    # ================================================================ quiz 2 : équation cartésienne d'un plan
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Vecteur normal",
        "partie": "Équation cartésienne d'un plan",
        "enonce": r"Un vecteur normal au plan d'équation $3x - y + 2z - 5 = 0$ est :",
        "choix": [r"$\vec{n}\,(3\,;-1\,;2)$", r"$\vec{n}\,(3\,;-1\,;-5)$", r"$\vec{n}\,(-1\,;2\,;-5)$", r"$\vec{n}\,(1\,;3\,;0)$"],
        "bonne": 0,
        "explication": r"""Le plan d'équation $ax + by + cz + d = 0$ a pour vecteur normal $\vec{n}\,(a\,;b\,;c)$ : on lit les coefficients de $x$, $y$ et $z$.

::: resultat
$\vec{n}\,(3\,;-1\,;2)$ est normal au plan.
:::

::: attention Erreur fréquente
Prendre la constante $d = -5$ comme coordonnée : elle ne joue aucun rôle dans la direction normale.
:::""",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Calculer d",
        "partie": "Équation cartésienne d'un plan",
        "enonce": r"Le plan $\mathcal{P}$ passe par $A(1\,;-2\,;3)$ et a pour vecteur normal $\vec{n}\,(2\,;1\,;-1)$. Il a une équation $2x + y - z + d = 0$. Donner $d$.",
        "nature": "nombre",
        "reponses": ["3"],
        "placeholder": "un nombre",
        "acceptees": ["3", "3,0"],
        "refusees": ["-3", "0", "1", "7"],
        "explication": r"""$A$ appartient au plan : ses coordonnées vérifient l'équation.

$$2 \times 1 + (-2) - 3 + d = 0 \iff -3 + d = 0$$

::: resultat
$d = 3$ : $\mathcal{P} : 2x + y - z + 3 = 0$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » devant $z$ : on remplace $z$ par $3$ dans $-z$, ce qui donne $-3$.
:::""",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Positions relatives",
        "partie": "Équation cartésienne d'un plan",
        "enonce": r"$\mathcal{P}$ a pour équation $x + 2y - z = 1$. Associer chaque objet à sa position par rapport à $\mathcal{P}$.",
        "gauche": [
            r"le plan $2x + 4y - 2z + 3 = 0$",
            r"le plan $x - y - z = 0$",
            r"une droite dirigée par $\vec{u}\,(1\,;2\,;-1)$",
            r"une droite dirigée par $\vec{u}\,(1\,;0\,;1)$",
        ],
        "droite": [r"plan parallèle à $\mathcal{P}$", r"plan perpendiculaire à $\mathcal{P}$", r"droite orthogonale à $\mathcal{P}$", r"droite parallèle à $\mathcal{P}$"],
        "explication": r"""On compare avec $\vec{n}\,(1\,;2\,;-1)$, vecteur normal de $\mathcal{P}$.

- $(2\,;4\,;-2) = 2\vec{n}$ : normaux colinéaires, plans **parallèles** (distincts, car $3 \neq -2$).
- $(1\,;-1\,;-1) \cdot \vec{n} = 1 - 2 + 1 = 0$ : plans **perpendiculaires**.
- $(1\,;2\,;-1) = \vec{n}$ : la droite est **orthogonale** à $\mathcal{P}$.
- $(1\,;0\,;1) \cdot \vec{n} = 1 + 0 - 1 = 0$ : la droite est **parallèle** à $\mathcal{P}$ (ou contenue dans $\mathcal{P}$).

::: resultat
Parallèle ; perpendiculaire ; droite orthogonale ; droite parallèle.
:::

::: attention Erreur fréquente
Inverser les deux cas pour une droite : vecteur directeur **colinéaire** à $\vec{n}$ = orthogonale ; **orthogonal** à $\vec{n}$ = parallèle.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Équation du plan (ABC)",
        "partie": "Équation cartésienne d'un plan",
        "enonce": r"Remettre dans l'ordre la recherche d'une équation du plan $(ABC)$, avec $A(1\,;0\,;0)$, $B(0\,;2\,;0)$ et $C(0\,;0\,;3)$.",
        "etapes": [
            r"$\overrightarrow{AB}\,(-1\,;2\,;0)$ et $\overrightarrow{AC}\,(-1\,;0\,;3)$ ne sont pas colinéaires.",
            r"$\vec{n}\,(a\,;b\,;c)$ est normal si $-a + 2b = 0$ et $-a + 3c = 0$.",
            r"Avec $a = 6$ : $b = 3$ et $c = 2$, donc $\vec{n}\,(6\,;3\,;2)$.",
            r"Équation $6x + 3y + 2z + d = 0$ ; $A$ donne $6 + d = 0$, d'où $6x + 3y + 2z - 6 = 0$.",
        ],
        "explication": r"""Méthode : deux vecteurs non colinéaires du plan, un vecteur normal par un système de deux équations (on choisit une valeur de $a$), puis $d$ avec un point.

Contrôle avec $B$ : $6 - 6 = 0$ ; avec $C$ : $6 - 6 = 0$.

::: resultat
$(ABC) : 6x + 3y + 2z - 6 = 0$
:::

::: attention Erreur fréquente
Chercher un vecteur normal orthogonal à **un seul** vecteur du plan : il en faut deux, non colinéaires.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plan médiateur",
        "partie": "Équation cartésienne d'un plan",
        "enonce": r"$A(1\,;2\,;0)$ et $B(3\,;0\,;4)$. Cocher les affirmations **vraies** sur le plan médiateur $\mathcal{M}$ de $[AB]$.",
        "choix": [
            r"Le point $I(2\,;1\,;2)$ appartient à $\mathcal{M}$.",
            r"$\vec{n}\,(1\,;-1\,;2)$ est normal à $\mathcal{M}$.",
            r"$\mathcal{M}$ a pour équation $x - y + 2z - 5 = 0$.",
            r"L'origine $O$ est équidistante de $A$ et de $B$.",
            r"$\mathcal{M}$ passe par $A$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""Le plan médiateur passe par le milieu $I$ de $[AB]$ et a pour vecteur normal $\overrightarrow{AB}\,(2\,;-2\,;4) = 2\,(1\,;-1\,;2)$.

- $I\left(\frac{1 + 3}{2}\,;\frac{2 + 0}{2}\,;\frac{0 + 4}{2}\right) = (2\,;1\,;2)$.
- Équation $x - y + 2z + d = 0$ ; $I$ donne $2 - 1 + 4 + d = 0$, soit $d = -5$.
- $OA^{2} = 1 + 4 = 5$ et $OB^{2} = 9 + 16 = 25$ : $O$ n'est pas équidistant ($O$ donne $-5 \neq 0$).
- $A$ donne $1 - 2 + 0 - 5 = -6 \neq 0$.

::: resultat
Vraies : $I \in \mathcal{M}$, $\vec{n}\,(1\,;-1\,;2)$ normal, $\mathcal{M} : x - y + 2z - 5 = 0$.
:::

::: attention Erreur fréquente
Prendre $A$ comme point du plan médiateur : c'est le **milieu** $I$ qui y appartient.
:::""",
    },

    # ================================================================ quiz 3 : projeté, distance, méthodes du bac
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Projeté sur un plan de coordonnées",
        "partie": "Projeté orthogonal et distance",
        "enonce": r"Le projeté orthogonal du point $M(3\,;-1\,;5)$ sur le plan d'équation $z = 0$ est $H(3\,;-1\,;0)$.",
        "reponse": True,
        "explication": r"""Le plan $z = 0$ a pour vecteur normal $\vec{k}\,(0\,;0\,;1)$. $\overrightarrow{MH}\,(0\,;0\,;-5) = -5\vec{k}$ est colinéaire à $\vec{k}$, et $H$ vérifie $z = 0$.

::: resultat
Vrai : $H(3\,;-1\,;0)$, et la distance de $M$ au plan vaut $MH = 5$.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Distance à un plan",
        "partie": "Projeté orthogonal et distance",
        "enonce": r"Calculer la distance du point $M(2\,;1\,;4)$ au plan $\mathcal{P} : x + y + z - 1 = 0$ (valeur exacte).",
        "nature": "nombre",
        "reponses": ["2sqrt(3)"],
        "placeholder": "valeur exacte",
        "acceptees": ["2sqrt(3)", "2√3", "sqrt(12)", "2*sqrt(3)"],
        "refusees": ["6", "2", "sqrt(3)", "12", "3"],
        "explication": r"""On cherche $H$ tel que $\overrightarrow{MH} = t\,\vec{n}$ avec $\vec{n}\,(1\,;1\,;1)$ : $H(2 + t\,;1 + t\,;4 + t)$.

$H \in \mathcal{P}$ : $(2 + t) + (1 + t) + (4 + t) - 1 = 0$, soit $3t + 6 = 0$, donc $t = -2$ et $H(0\,;-1\,;2)$.

$$MH = |t| \times \|\vec{n}\| = 2\sqrt{3}$$

::: resultat
La distance de $M$ à $\mathcal{P}$ vaut $2\sqrt{3} \approx 3{,}46$.
:::

::: attention Erreur fréquente
Répondre $6$ en remplaçant $M$ dans l'équation : il faut passer par le projeté, et le facteur $\|\vec{n}\| = \sqrt{3}$ compte.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Projeté sur une droite",
        "partie": "Projeté orthogonal et distance",
        "enonce": r"$d$ passe par $B(1\,;0\,;0)$ et est dirigée par $\vec{u}\,(1\,;1\,;0)$. Remettre dans l'ordre la recherche du projeté $H$ de $M(3\,;3\,;2)$ sur $d$.",
        "etapes": [
            r"$H \in d$ : $\overrightarrow{BH} = t\,\vec{u}$, donc $H(1 + t\,;t\,;0)$.",
            r"$\overrightarrow{MH}\,(t - 2\,;t - 3\,;-2)$.",
            r"$\overrightarrow{MH} \cdot \vec{u} = (t - 2) + (t - 3) = 2t - 5 = 0$, donc $t = \frac{5}{2}$.",
            r"$H\left(\frac{7}{2}\,;\frac{5}{2}\,;0\right)$.",
        ],
        "explication": r"""Le projeté $H$ est le point de $d$ tel que $\overrightarrow{MH}$ soit orthogonal à $\vec{u}$ : on paramètre $H$ sur $d$, puis on écrit $\overrightarrow{MH} \cdot \vec{u} = 0$.

Distance : $MH = \sqrt{\frac{1}{4} + \frac{1}{4} + 4} = \dfrac{3\sqrt{2}}{2}$.

::: resultat
$H\left(\frac{7}{2}\,;\frac{5}{2}\,;0\right)$
:::

::: attention Erreur fréquente
Écrire $\overrightarrow{MH} = t\,\vec{u}$ : c'est $\overrightarrow{BH}$ qui est colinéaire à $\vec{u}$, et $\overrightarrow{MH}$ qui lui est orthogonal.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Volume d'un tétraèdre",
        "partie": "Méthodes du bac",
        "enonce": r"$O(0\,;0\,;0)$, $A(3\,;0\,;0)$, $B(0\,;3\,;0)$ et $C(0\,;0\,;6)$. Calculer le volume du tétraèdre $OABC$.",
        "nature": "nombre",
        "reponses": ["9"],
        "placeholder": "un nombre",
        "acceptees": ["9", "9,0", "27/3"],
        "refusees": ["27", "54", "18", "4,5"],
        "explication": r"""Base $OAB$ : triangle rectangle en $O$, d'aire $\dfrac{3 \times 3}{2} = \dfrac{9}{2}$. Hauteur issue de $C$ : $OC = 6$, car $(OC)$ est orthogonale au plan $(OAB)$.

$$V = \frac{1}{3} \times \frac{9}{2} \times 6$$

::: resultat
$V = 9$ unités de volume.
:::

::: attention Erreur fréquente
Oublier le $\frac{1}{3}$ ($27$) ou prendre l'aire du carré $3 \times 3$ au lieu de celle du triangle.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": "Méthodes du bac",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Deux droites orthogonales de l'espace sont toujours sécantes.",
            r"$\vec{n}\,(2\,;0\,;-1)$ est normal au plan d'équation $2x - z + 7 = 0$.",
            r"La formule $\vec{u} \cdot \vec{v} = xx' + yy' + zz'$ est valable dans n'importe quel repère.",
            r"Une droite orthogonale à deux droites sécantes d'un plan est orthogonale à ce plan.",
            r"Un plan a une seule équation cartésienne.",
        ],
        "bonnes": [1, 3],
        "explication": r"""- Faux : dans un cube, $(AE)$ et $(BC)$ sont orthogonales sans se couper.
- Vrai : l'équation s'écrit $2x + 0y - z + 7 = 0$.
- Faux : seulement dans un repère **orthonormé**.
- Vrai : c'est le théorème du cours.
- Faux : en multipliant par un réel non nul, on obtient une autre équation du même plan.

::: resultat
Vraies : $\vec{n}\,(2\,;0\,;-1)$ est normal au plan, et le théorème des deux droites sécantes.
:::

::: attention Erreur fréquente
Oublier le $0$ devant $y$ : l'absence de $y$ dans l'équation donne une coordonnée nulle, pas une coordonnée manquante.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice92", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Produit scalaire et orthogonalité",
        "intro": "Calculer un produit scalaire, une norme, un angle ; reconnaître des droites orthogonales.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équation cartésienne d'un plan",
        "intro": "Vecteur normal, équation d'un plan, positions relatives et plan médiateur.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Projetés, distances et volumes",
        "intro": "Projeté sur un plan ou une droite, distance, volume d'un tétraèdre et vrai-faux du bac.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
