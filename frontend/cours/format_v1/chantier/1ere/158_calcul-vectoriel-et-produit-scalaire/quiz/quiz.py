# -*- coding: utf-8 -*-
"""Quiz du chapitre « Calcul vectoriel et produit scalaire » (mathématiques Première, notion 158).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (vecteurs, triangles et hexagone à l'échelle, projetés calculés, quadrillages).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_158.txt).
Données différentes du cours (triangle équilatéral de côté 4, carré de côté 3, normes 3, 4 et 6, u(2;−1)·v(3;6),
angle de 45° avec u(1;2) et v(3;1), Al-Kashi 5, 8, 60° et 7, 8, 13, médiane 5, 7, 6, MA·MB = 7 avec AB = 6) et
des exercices (u(3;4), m et k inconnus, carré et rectangle, randonneuse à 3 km et 5 km…) : ‖u‖ = 2 et ‖v‖ = 9 à
2π/3, triangle 6 – 5√2 – 45°, projeté extérieur (5 et 2), hexagone régulier de côté 2, angle de 150°, normes 5 et
12, polarisation 2 – 5 – 4, (2u + v)·(u − 3v), u(5;1) et v(−3;2), C(k;7), u(7;−2) et v(4;14), Al-Kashi 7 – 4√2 –
45°, MA·MB = −27 avec AB = 12, médiane 7 – 9 – 8 ; épreuve : régate entre trois bouées A(1;1), B(9;7), C(5;9).
"""

_CHAPITRE = {
    "notion": 158,
    "titre": "Calcul vectoriel et produit scalaire",
    "parties": [
        "Définition du produit scalaire",
        "Produit scalaire et projection orthogonale",
        "Règles de calcul",
        "Dans un repère orthonormé",
        "Applications au triangle et au cercle",
        "Automatismes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définition et projection orthogonale
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Normes et angle",
        "partie": "Définition du produit scalaire",
        "enonce": r"Si $\|\vec{u}\| = 2$, $\|\vec{v}\| = 9$ et $(\vec{u}, \vec{v}) = \dfrac{2\pi}{3}$, alors $\vec{u} \cdot \vec{v} = 9$.",
        "reponse": False,
        "explication": r"""1. **Formule** : $\vec{u} \cdot \vec{v} = \|\vec{u}\| \times \|\vec{v}\| \times \cos(\vec{u}, \vec{v})$.
2. **Valeur remarquable** : $\cos\dfrac{2\pi}{3} = -\dfrac{1}{2}$ (angle de $120^\circ$, obtus).
3. **Calcul** : $\vec{u} \cdot \vec{v} = 2 \times 9 \times \left(-\dfrac{1}{2}\right) = -9$.
4. **Contrôle du signe** : l'angle est obtus, le produit scalaire est donc négatif (figure).

::: resultat
Faux : $\vec{u} \cdot \vec{v} = -9$.
:::

::: attention Erreur fréquente
Oublier le signe du cosinus : $\cos\dfrac{2\pi}{3}$ vaut $-\dfrac{1}{2}$ et non $\dfrac{1}{2}$. Un angle obtus donne toujours un produit scalaire négatif.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Produit scalaire dans un triangle",
        "partie": "Définition du produit scalaire",
        "enonce": r"Dans le triangle $ABC$ de la figure, $AB = 6$, $AC = 5\sqrt{2}$ et $\widehat{BAC} = 45^\circ$. Calculer $\overrightarrow{AB} \cdot \overrightarrow{AC}$.",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["30"],
        "placeholder": "un nombre",
        "acceptees": ["30", "30,0", "60/2"],
        "refusees": ["15", "-30", "42,4", "60", "21,2"],
        "explication": r"""1. **Formule** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AC \times \cos\widehat{BAC}$.
2. **Valeur remarquable** : $\cos 45^\circ = \dfrac{\sqrt{2}}{2}$.
3. **Calcul** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = 6 \times 5\sqrt{2} \times \dfrac{\sqrt{2}}{2} = 6 \times 5 \times \dfrac{2}{2} = 30$.
4. **Contrôle par projection** : le projeté $H$ de $C$ sur $(AB)$ vérifie $AH = 5\sqrt{2} \times \dfrac{\sqrt{2}}{2} = 5$, et $AB \times AH = 6 \times 5 = 30$ (figure).

::: resultat
$\overrightarrow{AB} \cdot \overrightarrow{AC} = 30$.
:::

::: attention Erreur fréquente
Multiplier seulement les longueurs ($6 \times 5\sqrt{2} \approx 42{,}4$) en oubliant le cosinus : le produit scalaire tient compte de l'angle entre les deux vecteurs.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Projeté de l'autre côté",
        "partie": "Produit scalaire et projection orthogonale",
        "enonce": r"Sur la figure, $H$ est le projeté orthogonal de $C$ sur la droite $(AB)$, avec $AB = 5$ et $AH = 2$. Que vaut $\overrightarrow{AB} \cdot \overrightarrow{AC}$ ?",
        "figure": "a3_enonce",
        "choix": [r"$-10$", r"$10$", r"$0$", r"$-7$"],
        "bonne": 0,
        "explication": r"""1. **Méthode** : on remplace $C$ par son projeté $H$ : $\overrightarrow{AB} \cdot \overrightarrow{AC} = \overrightarrow{AB} \cdot \overrightarrow{AH}$.
2. **Position de $H$** : $H$ est de l'autre côté de $A$ par rapport à $B$ ; $\overrightarrow{AH}$ et $\overrightarrow{AB}$ sont de sens contraires (angle $\widehat{BAC}$ obtus).
3. **Calcul** : $\overrightarrow{AB} \cdot \overrightarrow{AC} = -AB \times AH = -5 \times 2 = -10$ (figure).

::: resultat
$\overrightarrow{AB} \cdot \overrightarrow{AC} = -10$.
:::

::: attention Erreur fréquente
Oublier le signe moins ($10$) : quand le projeté tombe de l'autre côté de $A$, l'angle est obtus et le produit scalaire est négatif.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Projections dans un hexagone",
        "partie": "Produit scalaire et projection orthogonale",
        "enonce": r"$ABCDEF$ est un hexagone régulier de côté $2$ (figure). Cocher les égalités justes.",
        "figure": "a4_enonce",
        "choix": [
            r"$\overrightarrow{AB} \cdot \overrightarrow{AE} = 0$",
            r"$\overrightarrow{AB} \cdot \overrightarrow{AF} = -2$",
            r"$\overrightarrow{AB} \cdot \overrightarrow{AD} = 8$",
            r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = 6$",
            r"$\overrightarrow{AB} \cdot \overrightarrow{AB} = 2$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Méthode** : on projette chaque sommet sur la droite $(AB)$ et on mesure depuis $A$ (abscisse $0$), $B$ étant à l'abscisse $2$.
2. **$E$ et $F$** : $E$ se projette en $A$, donc $\overrightarrow{AB} \cdot \overrightarrow{AE} = 0$ ; $F$ se projette à l'abscisse $-1$, de l'autre côté de $A$, donc $\overrightarrow{AB} \cdot \overrightarrow{AF} = -2 \times 1 = -2$.
3. **$C$ et $D$** : $C$ se projette à l'abscisse $3$, donc $\overrightarrow{AB} \cdot \overrightarrow{AC} = 2 \times 3 = 6$ ; $D$ se projette en $B$, donc $\overrightarrow{AB} \cdot \overrightarrow{AD} = 2 \times 2 = 4$, et non $8$.
4. **Carré scalaire** : $\overrightarrow{AB} \cdot \overrightarrow{AB} = AB^2 = 4$, et non $2$ (figure).

::: resultat
Justes : $\overrightarrow{AB} \cdot \overrightarrow{AE} = 0$, $\overrightarrow{AB} \cdot \overrightarrow{AF} = -2$ et $\overrightarrow{AB} \cdot \overrightarrow{AC} = 6$.
:::

::: attention Erreur fréquente
Écrire $\overrightarrow{AB} \cdot \overrightarrow{AD} = AB \times AD = 2 \times 4 = 8$ : ce produit des longueurs n'est valable que pour deux vecteurs colinéaires de même sens. On projette d'abord $D$ sur $(AB)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Retrouver l'angle",
        "partie": "Définition du produit scalaire",
        "enonce": r"On sait que $\|\vec{u}\| = 4$, $\|\vec{v}\| = 3$ et $\vec{u} \cdot \vec{v} = -6\sqrt{3}$. Quelle est la mesure, en degrés, de l'angle $(\vec{u}, \vec{v})$, comprise entre $0^\circ$ et $180^\circ$ ?",
        "nature": "nombre",
        "reponses": ["150"],
        "placeholder": "un nombre",
        "unite": "°",
        "acceptees": ["150", "150,0"],
        "refusees": ["30", "120", "-150", "60", "135"],
        "explication": r"""1. **Isoler le cosinus** : $\cos(\vec{u}, \vec{v}) = \dfrac{\vec{u} \cdot \vec{v}}{\|\vec{u}\| \times \|\vec{v}\|} = \dfrac{-6\sqrt{3}}{4 \times 3} = -\dfrac{\sqrt{3}}{2}$.
2. **Signe** : le cosinus est négatif, l'angle est obtus.
3. **Valeur remarquable** : $\cos 30^\circ = \dfrac{\sqrt{3}}{2}$, donc $\cos 150^\circ = -\dfrac{\sqrt{3}}{2}$.
4. **Conclusion** : $(\vec{u}, \vec{v}) = 150^\circ$, soit $\dfrac{5\pi}{6}$ rad (figure).

::: resultat
L'angle $(\vec{u}, \vec{v})$ mesure $150^\circ$.
:::

::: attention Erreur fréquente
Répondre $30^\circ$ en oubliant le signe moins : un cosinus négatif correspond à un angle obtus, entre $90^\circ$ et $180^\circ$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : règles de calcul, repère orthonormé
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Norme d'une somme",
        "partie": "Règles de calcul",
        "enonce": r"Si $\|\vec{u}\| = 5$ et $\|\vec{v}\| = 12$, alors on a forcément $\|\vec{u} + \vec{v}\| = 13$.",
        "reponse": False,
        "explication": r"""1. **Identité remarquable** : $\|\vec{u} + \vec{v}\|^2 = \|\vec{u}\|^2 + 2\,\vec{u} \cdot \vec{v} + \|\vec{v}\|^2 = 169 + 2\,\vec{u} \cdot \vec{v}$.
2. **Cas particulier** : on obtient $13^2 = 169$ seulement si $\vec{u} \cdot \vec{v} = 0$, c'est-à-dire si $\vec{u}$ et $\vec{v}$ sont orthogonaux (Pythagore).
3. **Contre-exemple** : avec un angle de $60^\circ$, $\vec{u} \cdot \vec{v} = 5 \times 12 \times \dfrac{1}{2} = 30$ et $\|\vec{u} + \vec{v}\| = \sqrt{229} \approx 15{,}1$ (figure).

::: resultat
Faux : $\|\vec{u} + \vec{v}\|$ dépend de l'angle ; elle vaut $13$ seulement si $\vec{u} \perp \vec{v}$.
:::

::: attention Erreur fréquente
Oublier le double produit $2\,\vec{u} \cdot \vec{v}$ : en général, $\|\vec{u} + \vec{v}\|^2 \neq \|\vec{u}\|^2 + \|\vec{v}\|^2$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Produit scalaire avec les normes",
        "partie": "Règles de calcul",
        "enonce": r"On sait que $\|\vec{u}\| = 2$, $\|\vec{v}\| = 5$ et $\|\vec{u} - \vec{v}\| = 4$. Calculer $\vec{u} \cdot \vec{v}$.",
        "nature": "nombre",
        "reponses": ["13/2"],
        "placeholder": "un nombre ou une fraction",
        "acceptees": ["13/2", "6,5", "6.5", "26/4"],
        "refusees": ["-13/2", "13", "45/2", "-6,5", "5/2"],
        "explication": r"""1. **Identité remarquable** : $\|\vec{u} - \vec{v}\|^2 = \|\vec{u}\|^2 - 2\,\vec{u} \cdot \vec{v} + \|\vec{v}\|^2$.
2. **Remplacer** : $16 = 4 - 2\,\vec{u} \cdot \vec{v} + 25$, soit $2\,\vec{u} \cdot \vec{v} = 29 - 16 = 13$.
3. **Conclure** : $\vec{u} \cdot \vec{v} = \dfrac{13}{2} = 6{,}5$.
4. **Contrôle** : la formule $\vec{u} \cdot \vec{v} = \dfrac{1}{2}\left(\|\vec{u}\|^2 + \|\vec{v}\|^2 - \|\vec{u} - \vec{v}\|^2\right)$ donne bien $\dfrac{4 + 25 - 16}{2} = \dfrac{13}{2}$ (figure).

::: resultat
$\vec{u} \cdot \vec{v} = \dfrac{13}{2} = 6{,}5$.
:::

::: attention Erreur fréquente
Se tromper de signe ou oublier le facteur $\dfrac{1}{2}$ (répondre $-\dfrac{13}{2}$ ou $13$) : avec $\vec{u} - \vec{v}$, le double produit est précédé d'un signe moins.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Développer par bilinéarité",
        "partie": "Règles de calcul",
        "enonce": r"On sait que $\|\vec{u}\| = 3$, $\|\vec{v}\| = 1$ et $\vec{u} \cdot \vec{v} = 2$. Remettre dans l'ordre les étapes du calcul de $(2\vec{u} + \vec{v}) \cdot (\vec{u} - 3\vec{v})$.",
        "etapes": [
            r"Développer : $2\,\vec{u} \cdot \vec{u} - 6\,\vec{u} \cdot \vec{v} + \vec{v} \cdot \vec{u} - 3\,\vec{v} \cdot \vec{v}$",
            r"Regrouper avec $\vec{v} \cdot \vec{u} = \vec{u} \cdot \vec{v}$ : $2\|\vec{u}\|^2 - 5\,\vec{u} \cdot \vec{v} - 3\|\vec{v}\|^2$",
            r"Remplacer : $2 \times 9 - 5 \times 2 - 3 \times 1$",
            r"Conclure : $(2\vec{u} + \vec{v}) \cdot (\vec{u} - 3\vec{v}) = 5$",
        ],
        "explication": r"""1. **Développer** (distributivité) : $(2\vec{u} + \vec{v}) \cdot (\vec{u} - 3\vec{v}) = 2\,\vec{u} \cdot \vec{u} - 6\,\vec{u} \cdot \vec{v} + \vec{v} \cdot \vec{u} - 3\,\vec{v} \cdot \vec{v}$.
2. **Regrouper** (symétrie et carrés scalaires) : $\vec{v} \cdot \vec{u} = \vec{u} \cdot \vec{v}$, $\vec{u} \cdot \vec{u} = \|\vec{u}\|^2$ et $\vec{v} \cdot \vec{v} = \|\vec{v}\|^2$, d'où $2\|\vec{u}\|^2 - 5\,\vec{u} \cdot \vec{v} - 3\|\vec{v}\|^2$.
3. **Remplacer** : $\|\vec{u}\|^2 = 9$, $\vec{u} \cdot \vec{v} = 2$ et $\|\vec{v}\|^2 = 1$ : $2 \times 9 - 5 \times 2 - 3 \times 1$.
4. **Conclure** : $18 - 10 - 3 = 5$.

::: resultat
Développer, regrouper, remplacer, conclure : $(2\vec{u} + \vec{v}) \cdot (\vec{u} - 3\vec{v}) = 5$.
:::

::: attention Erreur fréquente
Remplacer $\vec{u} \cdot \vec{u}$ par $\|\vec{u}\| = 3$ au lieu de $\|\vec{u}\|^2 = 9$, ou oublier le terme $\vec{v} \cdot \vec{u}$ en développant.
:::""",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Angle avec les coordonnées",
        "partie": "Dans un repère orthonormé",
        "enonce": r"Dans un repère orthonormé, on donne $\vec{u}\,(5\,;1)$ et $\vec{v}\,(-3\,;2)$. Quelle est la mesure de l'angle $(\vec{u}, \vec{v})$ ?",
        "choix": [r"$135^\circ$", r"$45^\circ$", r"$120^\circ$", r"$90^\circ$"],
        "bonne": 0,
        "explication": r"""1. **Produit scalaire** : $\vec{u} \cdot \vec{v} = 5 \times (-3) + 1 \times 2 = -13$.
2. **Normes** : $\|\vec{u}\| = \sqrt{25 + 1} = \sqrt{26}$ et $\|\vec{v}\| = \sqrt{9 + 4} = \sqrt{13}$.
3. **Cosinus** : $\cos(\vec{u}, \vec{v}) = \dfrac{-13}{\sqrt{26} \times \sqrt{13}} = \dfrac{-13}{13\sqrt{2}} = -\dfrac{\sqrt{2}}{2}$, car $\sqrt{26 \times 13} = \sqrt{2 \times 169} = 13\sqrt{2}$.
4. **Angle** : $\cos 135^\circ = -\dfrac{\sqrt{2}}{2}$, donc $(\vec{u}, \vec{v}) = 135^\circ$ (figure).

::: resultat
$(\vec{u}, \vec{v}) = 135^\circ$.
:::

::: attention Erreur fréquente
Répondre $45^\circ$ en oubliant le signe du produit scalaire : $\vec{u} \cdot \vec{v} = -13 \lt 0$, l'angle est obtus.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Triangle rectangle en coordonnées",
        "partie": "Dans un repère orthonormé",
        "enonce": r"Dans un repère orthonormé, $A(2\,;1)$, $B(5\,;3)$ et $C(k\,;7)$ (figure). Pour quelle valeur du réel $k$ le triangle $ABC$ est-il rectangle en $A$ ?",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["-2"],
        "placeholder": "un nombre",
        "acceptees": ["-2", "−2", "-4/2"],
        "refusees": ["2", "-6", "0", "6", "-14/3"],
        "explication": r"""1. **Traduire** : $ABC$ est rectangle en $A$ si et seulement si $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$.
2. **Coordonnées** : $\overrightarrow{AB}\,(5 - 2\,;3 - 1) = (3\,;2)$ et $\overrightarrow{AC}\,(k - 2\,;7 - 1) = (k - 2\,;6)$.
3. **Équation** : $3(k - 2) + 2 \times 6 = 0 \iff 3k - 6 + 12 = 0 \iff 3k = -6 \iff k = -2$.
4. **Contrôle** : avec $C(-2\,;7)$, $\overrightarrow{AC}\,(-4\,;6)$ et $3 \times (-4) + 2 \times 6 = 0$ (figure).

::: resultat
$k = -2$.
:::

::: attention Erreur fréquente
Utiliser les coordonnées des points au lieu de celles des vecteurs : on calcule d'abord $\overrightarrow{AB}$ et $\overrightarrow{AC}$ (extrémité moins origine). Attention aussi au signe : $3(k - 2) = 3k - 6$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : triangle, cercle et automatismes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Orthogonalité en coordonnées",
        "partie": "Automatismes et erreurs fréquentes",
        "enonce": r"Dans un repère orthonormé, les vecteurs $\vec{u}\,(7\,;-2)$ et $\vec{v}\,(4\,;14)$ sont orthogonaux.",
        "reponse": True,
        "explication": r"""1. **Critère** : dans un repère orthonormé, $\vec{u} \perp \vec{v} \iff xx' + yy' = 0$.
2. **Calcul** : $\vec{u} \cdot \vec{v} = 7 \times 4 + (-2) \times 14 = 28 - 28 = 0$.
3. **Conclusion** : le produit scalaire est nul, les vecteurs sont orthogonaux.

::: resultat
Vrai : $\vec{u} \cdot \vec{v} = 0$.
:::

::: attention Erreur fréquente
Multiplier « en croix » ($7 \times 14$ et $-2 \times 4$) : ces produits croisés servent au critère de colinéarité $xy' - yx'$ ; le produit scalaire multiplie les abscisses entre elles et les ordonnées entre elles.
:::""",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculs flash",
        "partie": "Automatismes et erreurs fréquentes",
        "enonce": r"Repère et base orthonormés. Associer chaque calcul à son résultat.",
        "gauche": [
            r"$\vec{u} \cdot \vec{v}$ avec $\vec{u}\,(6\,;-5)$ et $\vec{v}\,(4\,;3)$",
            r"$\|\vec{w}\|$ avec $\vec{w}\,(-5\,;12)$",
            r"$\vec{u} \cdot \vec{v}$ avec $\|\vec{u}\| = 10$, $\|\vec{v}\| = 3$, $(\vec{u}, \vec{v}) = \dfrac{\pi}{3}$",
            r"$\vec{u} \cdot (\vec{i} + \vec{j})$ avec $\vec{u} = 4\vec{i} - 9\vec{j}$",
        ],
        "droite": [r"$9$", r"$13$", r"$15$", r"$-5$"],
        "explication": r"""1. **Coordonnées** : $\vec{u} \cdot \vec{v} = 6 \times 4 + (-5) \times 3 = 24 - 15 = 9$.
2. **Norme** : $\|\vec{w}\| = \sqrt{(-5)^2 + 12^2} = \sqrt{169} = 13$.
3. **Normes et angle** : $\vec{u} \cdot \vec{v} = 10 \times 3 \times \cos\dfrac{\pi}{3} = 30 \times \dfrac{1}{2} = 15$.
4. **Base orthonormée** : $\vec{u} \cdot \vec{i} = 4$ et $\vec{u} \cdot \vec{j} = -9$, donc $\vec{u} \cdot (\vec{i} + \vec{j}) = 4 - 9 = -5$.

::: resultat
$9$ ; $13$ ; $15$ ; $-5$, dans l'ordre des calculs.
:::

::: attention Erreur fréquente
Oublier la racine carrée dans la norme ($169$ au lieu de $13$), ou prendre $\cos\dfrac{\pi}{3} = \dfrac{\sqrt{3}}{2}$ au lieu de $\dfrac{1}{2}$.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Formule d'Al-Kashi",
        "partie": "Applications au triangle et au cercle",
        "enonce": r"Dans le triangle $ABC$ de la figure, $AB = 7$, $AC = 4\sqrt{2}$ et $\widehat{BAC} = 45^\circ$. Calculer la longueur $BC$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un nombre",
        "acceptees": ["5", "5,0", "√25"],
        "refusees": ["25", "9", "√81", "√137", "7"],
        "explication": r"""1. **Formule d'Al-Kashi** : $BC^2 = AB^2 + AC^2 - 2 \times AB \times AC \times \cos\widehat{BAC}$.
2. **Remplacer** : $BC^2 = 49 + 32 - 2 \times 7 \times 4\sqrt{2} \times \dfrac{\sqrt{2}}{2}$.
3. **Calculer** : $2 \times 7 \times 4\sqrt{2} \times \dfrac{\sqrt{2}}{2} = 7 \times 4 \times 2 = 56$, donc $BC^2 = 81 - 56 = 25$ et $BC = 5$.
4. **Contrôle** : le projeté $H$ de $C$ sur $(AB)$ donne $AH = CH = 4$ et $HB = 3$, et $\sqrt{4^2 + 3^2} = 5$ (figure).

::: resultat
$BC = 5$.
:::

::: attention Erreur fréquente
Oublier le terme $-2bc\cos\widehat{A}$ (on trouve $\sqrt{81} = 9$) ou s'arrêter à $BC^2 = 25$ sans prendre la racine.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Ensemble de points",
        "partie": "Applications au triangle et au cercle",
        "enonce": r"$A$ et $B$ sont deux points tels que $AB = 12$, et $I$ est le milieu de $[AB]$. Quel est l'ensemble des points $M$ du plan tels que $\overrightarrow{MA} \cdot \overrightarrow{MB} = -27$ ?",
        "choix": [
            r"Le cercle de centre $I$ et de rayon $3$",
            r"Le cercle de diamètre $[AB]$",
            r"Le cercle de centre $I$ et de rayon $9$",
            r"L'ensemble vide, car $-27 \lt 0$",
        ],
        "bonne": 0,
        "explication": r"""1. **Formule de la médiane** : $\overrightarrow{MA} \cdot \overrightarrow{MB} = MI^2 - \dfrac{AB^2}{4} = MI^2 - \dfrac{144}{4} = MI^2 - 36$.
2. **Équation** : $MI^2 - 36 = -27 \iff MI^2 = 9$.
3. **Conclusion** : $9 \gt 0$, donc $MI = 3$ : les points $M$ forment le cercle de centre $I$ et de rayon $3$ (figure).

::: resultat
Le cercle de centre $I$ et de rayon $3$.
:::

::: attention Erreur fréquente
Conclure à l'ensemble vide parce que $k = -27$ est négatif : c'est le signe de $k + \dfrac{AB^2}{4} = 9$ qui décide, pas celui de $k$. Autre piège : prendre $MI = 9$ en oubliant la racine carrée.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Longueur d'une médiane",
        "partie": "Applications au triangle et au cercle",
        "enonce": r"Dans le triangle $MAB$ de la figure, $MA = 7$, $MB = 9$ et $AB = 8$ ; $I$ est le milieu de $[AB]$. Calculer la longueur de la médiane $MI$.",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "un nombre",
        "acceptees": ["7", "7,0", "√49"],
        "refusees": ["49", "8", "√57", "4", "√98"],
        "explication": r"""1. **Formule de la médiane** : $MA^2 + MB^2 = 2MI^2 + \dfrac{AB^2}{2}$.
2. **Remplacer** : $49 + 81 = 2MI^2 + \dfrac{64}{2}$, soit $130 = 2MI^2 + 32$.
3. **Résoudre** : $2MI^2 = 98$, donc $MI^2 = 49$ et $MI = 7$ (une longueur est positive).
4. **Contrôle** : $MI$ est compris entre les côtés $MA = 7$ et $MB = 9$, ce qui est cohérent (figure).

::: resultat
$MI = 7$.
:::

::: attention Erreur fréquente
Diviser $AB^2$ par $4$ au lieu de $2$ dans cette formule (on trouve $MI^2 = 57$), ou oublier de diviser par $2$ à la fin ($MI^2 = 98$).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_158", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Définition et projection orthogonale",
        "intro": "Produit scalaire avec les normes et l'angle, signe, projeté orthogonal (même sens ou sens contraires), retrouver un angle.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Règles de calcul et coordonnées",
        "intro": "Identités remarquables, produit scalaire avec les normes, développement, angle et orthogonalité dans un repère orthonormé.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Triangle, cercle et automatismes",
        "intro": "Orthogonalité, calculs flash, formule d'Al-Kashi, ensemble des points M tels que MA·MB = k, longueur d'une médiane.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
