# -*- coding: utf-8 -*-
"""Quiz du chapitre « Trigonométrie » (mathématiques Première, notion 157).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (cercles trigonométriques calculés, essuie-glace, échelle, éolienne).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_157.txt).
Données différentes du cours (120°, π/5, 17π/3, 17π/6, cos t = 3/5, 5π/6, 7π/6, −3π/4, 5π/4, 11π/6, triangle de
8 cm, Archimède) et des exercices (5π/12 = 75°, 2cos x + √2 = 0, cos x = −2/5, grande roue de 12 m…) :
7π/9 = 140°, essuie-glace de 45 cm sur 100°, 23π/6, sin t = 5/13, cos 4π/3, sin 31π/4, sin²(π/8) + sin²(3π/8),
13π/3, sin x = −1/2, échelle de 5 m, point M(−2π/3), 2cos x + √3 = 0 ; épreuve : éolienne (moyeu à 60 m, pales de 30 m).
"""

_CHAPITRE = {
    "notion": 157,
    "titre": "Trigonométrie",
    "parties": [
        "Cercle trigonométrique et radian",
        "Cosinus et sinus d’un nombre réel",
        "Valeurs remarquables",
        "Angles associés",
        "Méthodes et automatismes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : cercle, radian, cosinus et sinus
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Conversion radians – degrés",
        "partie": "Cercle trigonométrique et radian",
        "enonce": r"Un angle de $\dfrac{7\pi}{9}$ radians mesure $140^\circ$.",
        "reponse": True,
        "explication": r"""1. **Méthode** : $\pi$ rad $= 180^\circ$ ; pour passer des radians aux degrés, on remplace $\pi$ par $180$ (on multiplie par $\dfrac{180}{\pi}$).
2. **Calcul** : $\dfrac{7\pi}{9}$ rad $= \dfrac{7 \times 180}{9}$ degrés $= 7 \times 20 = 140^\circ$.
3. **Contrôle** : $\dfrac{7\pi}{9}$ est un peu moins que $\pi$, et $140^\circ$ un peu moins que $180^\circ$ : c'est cohérent.

::: resultat
Vrai : $\dfrac{7\pi}{9}$ rad $= 140^\circ$.
:::

::: attention Erreur fréquente
Multiplier par $\dfrac{\pi}{180}$ au lieu de $\dfrac{180}{\pi}$ : on obtient un nombre sans sens. Repère simple : $\pi$ rad, c'est un demi-tour, $180^\circ$.
:::""",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Longueur d'arc",
        "partie": "Cercle trigonométrique et radian",
        "enonce": r"Le balai d'un essuie-glace mesure $45$ cm ; il tourne autour de son axe en balayant un angle de $100^\circ$ (figure). Quelle longueur parcourt l'extrémité du balai, en centimètres, arrondie au dixième ?",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["78,5"],
        "placeholder": "un nombre",
        "unite": "cm",
        "tolerance": 0.05,
        "acceptees": ["78,5", "25π", "25pi", "78,54"],
        "refusees": ["4500", "1,7", "157,1", "39,3", "78"],
        "explication": r"""1. **Convertir l'angle** : $100^\circ = 100 \times \dfrac{\pi}{180} = \dfrac{5\pi}{9}$ rad.
2. **Formule** : sur un cercle de rayon $R$, un angle de $\alpha$ radians intercepte un arc de longueur $\ell = R\alpha$.
3. **Calcul** : $\ell = 45 \times \dfrac{5\pi}{9} = 25\pi$.
4. **Arrondi** : $25\pi \approx 78{,}5$ cm (figure).

::: resultat
$\ell = 25\pi \approx 78{,}5$ cm.
:::

::: attention Erreur fréquente
Mettre l'angle en degrés dans $\ell = R\alpha$ ($45 \times 100 = 4\,500$) : la formule n'est valable qu'avec un angle en radians.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Point image d'un réel",
        "partie": "Cercle trigonométrique et radian",
        "enonce": r"Quel réel a le même point image que $\dfrac{23\pi}{6}$ sur le cercle trigonométrique ?",
        "choix": [r"$-\dfrac{\pi}{6}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{5\pi}{6}$", r"$-\dfrac{5\pi}{6}$"],
        "bonne": 0,
        "explication": r"""1. **Méthode** : deux réels ont le même point image lorsque leur différence est un multiple de $2\pi$ (un nombre entier de tours).
2. **Décomposer** : $\dfrac{23\pi}{6} = \dfrac{24\pi}{6} - \dfrac{\pi}{6} = 4\pi - \dfrac{\pi}{6}$.
3. **Retirer les tours** : $4\pi = 2 \times 2\pi$, deux tours complets ; donc $M\left(\dfrac{23\pi}{6}\right) = M\left(-\dfrac{\pi}{6}\right)$.
4. **Contrôle** : $\dfrac{23\pi}{6} - \left(-\dfrac{\pi}{6}\right) = \dfrac{24\pi}{6} = 4\pi$ (figure).

::: resultat
$-\dfrac{\pi}{6}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{\pi}{6}$ : $\dfrac{23\pi}{6}$ s'arrête $\dfrac{\pi}{6}$ **avant** $4\pi$, donc le point est obtenu en tournant de $\dfrac{\pi}{6}$ dans le sens indirect.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Signes du cosinus et du sinus",
        "partie": "Cosinus et sinus d’un nombre réel",
        "enonce": r"Soit $t$ un réel tel que $\dfrac{\pi}{2} \lt t \lt \pi$. Cocher les affirmations justes.",
        "choix": [
            r"$\cos t \lt 0$",
            r"$\sin t \lt 0$",
            r"$\cos^2 t + \sin^2 t = 1$",
            r"$M(t)$ est dans le deuxième quadrant",
            r"$\cos t \gt \sin t$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Placer le point** : pour $\dfrac{\pi}{2} \lt t \lt \pi$, $M(t)$ est dans le deuxième quadrant (en haut à gauche).
2. **Signes** : son abscisse est négative, donc $\cos t \lt 0$ ; son ordonnée est positive, donc $\sin t \gt 0$ et « $\sin t \lt 0$ » est faux.
3. **Relation fondamentale** : $\cos^2 t + \sin^2 t = 1$ est vraie pour tout réel $t$.
4. **Comparaison** : $\cos t \lt 0 \lt \sin t$, donc « $\cos t \gt \sin t$ » est faux (figure).

::: resultat
Justes : $\cos t \lt 0$, $\cos^2 t + \sin^2 t = 1$, $M(t)$ dans le deuxième quadrant.
:::

::: attention Erreur fréquente
Confondre les axes : le cosinus se lit sur l'axe des abscisses (horizontal), le sinus sur l'axe des ordonnées (vertical).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Cosinus connaissant le sinus",
        "partie": "Cosinus et sinus d’un nombre réel",
        "enonce": r"On sait que $\sin t = \dfrac{5}{13}$ et que $t \in \left[\dfrac{\pi}{2}\,;\pi\right]$. Donner la valeur exacte de $\cos t$.",
        "nature": "nombre",
        "reponses": ["-12/13"],
        "placeholder": "une fraction",
        "acceptees": ["-12/13", "−12/13", "-24/26"],
        "refusees": ["12/13", "144/169", "-5/13", "8/13"],
        "explication": r"""1. **Relation fondamentale** : $\cos^2 t = 1 - \sin^2 t = 1 - \dfrac{25}{169} = \dfrac{144}{169}$.
2. **Deux possibilités** : $\cos t = \dfrac{12}{13}$ ou $\cos t = -\dfrac{12}{13}$.
3. **Signe** : $t \in \left[\dfrac{\pi}{2}\,;\pi\right]$, le point $M(t)$ est dans le deuxième quadrant, donc $\cos t \le 0$.
4. **Conclusion** : $\cos t = -\dfrac{12}{13}$ (figure).

::: resultat
$\cos t = -\dfrac{12}{13}$.
:::

::: attention Erreur fréquente
Oublier le signe (répondre $\dfrac{12}{13}$) ou s'arrêter au carré ($\dfrac{144}{169}$) : on place toujours le point sur le cercle pour choisir le signe.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : valeurs remarquables, angles associés
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Valeur remarquable",
        "partie": "Valeurs remarquables",
        "enonce": r"$\cos\dfrac{\pi}{3} = \dfrac{\sqrt{3}}{2}$.",
        "reponse": False,
        "explication": r"""1. **Le point** : $M = M\left(\dfrac{\pi}{3}\right)$ ; le triangle $OIM$ est isocèle en $O$ avec un angle de $60^\circ$, donc équilatéral.
2. **Projeté** : le projeté $H$ de $M$ sur $(OI)$ est le milieu de $[OI]$, donc $OH = \dfrac{1}{2}$.
3. **Conclusion** : $\cos\dfrac{\pi}{3} = \dfrac{1}{2}$ ; c'est $\sin\dfrac{\pi}{3}$ qui vaut $\dfrac{\sqrt{3}}{2}$.
4. **Contrôle** : $\left(\dfrac{1}{2}\right)^2 + \left(\dfrac{\sqrt{3}}{2}\right)^2 = \dfrac{1}{4} + \dfrac{3}{4} = 1$ (figure).

::: resultat
Faux : $\cos\dfrac{\pi}{3} = \dfrac{1}{2}$ (et $\sin\dfrac{\pi}{3} = \dfrac{\sqrt{3}}{2}$).
:::

::: attention Erreur fréquente
Échanger cosinus et sinus : pour $\dfrac{\pi}{3}$, le point est plus haut que large ; son ordonnée $\dfrac{\sqrt{3}}{2}$ dépasse son abscisse $\dfrac{1}{2}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Coordonnées des points remarquables",
        "partie": "Valeurs remarquables",
        "enonce": r"Associer chaque réel aux coordonnées de son point image sur le cercle trigonométrique.",
        "gauche": [r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{2}$"],
        "droite": [
            r"$\left(\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$",
            r"$\left(\dfrac{\sqrt{2}}{2}\,;\dfrac{\sqrt{2}}{2}\right)$",
            r"$\left(\dfrac{1}{2}\,;\dfrac{\sqrt{3}}{2}\right)$",
            r"$(0\,;1)$",
        ],
        "explication": r"""1. **Méthode** : le point image de $t$ a pour coordonnées $(\cos t\,;\sin t)$.
2. **$\dfrac{\pi}{6}$** : point proche de $I$, abscisse grande, ordonnée petite : $\left(\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$.
3. **$\dfrac{\pi}{4}$** : point sur la droite $y = x$, coordonnées égales : $\left(\dfrac{\sqrt{2}}{2}\,;\dfrac{\sqrt{2}}{2}\right)$.
4. **$\dfrac{\pi}{3}$ et $\dfrac{\pi}{2}$** : le point monte : $\left(\dfrac{1}{2}\,;\dfrac{\sqrt{3}}{2}\right)$, puis le point $J(0\,;1)$ (figure).

::: resultat
$\dfrac{\pi}{6}$ : $\left(\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$ ; $\dfrac{\pi}{4}$ : $\left(\dfrac{\sqrt{2}}{2}\,;\dfrac{\sqrt{2}}{2}\right)$ ; $\dfrac{\pi}{3}$ : $\left(\dfrac{1}{2}\,;\dfrac{\sqrt{3}}{2}\right)$ ; $\dfrac{\pi}{2}$ : $(0\,;1)$.
:::

::: attention Erreur fréquente
Inverser les coordonnées de $\dfrac{\pi}{6}$ et de $\dfrac{\pi}{3}$ : sur $\left[0\,;\dfrac{\pi}{2}\right]$, plus le réel grandit, plus le point monte (le sinus augmente) et plus son abscisse diminue.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Angle associé π + x",
        "partie": "Angles associés",
        "enonce": r"Quelle est la valeur exacte de $\cos\dfrac{4\pi}{3}$ ?",
        "choix": [r"$-\dfrac{1}{2}$", r"$\dfrac{1}{2}$", r"$-\dfrac{\sqrt{3}}{2}$", r"$\dfrac{\sqrt{3}}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Décomposer** : $\dfrac{4\pi}{3} = \pi + \dfrac{\pi}{3}$.
2. **Angle associé** : $\cos(\pi + x) = -\cos x$ (symétrie de centre $O$).
3. **Calcul** : $\cos\dfrac{4\pi}{3} = -\cos\dfrac{\pi}{3} = -\dfrac{1}{2}$.
4. **Contrôle** : $\dfrac{4\pi}{3}$ est entre $\pi$ et $\dfrac{3\pi}{2}$ : troisième quadrant, cosinus négatif (figure).

::: resultat
$\cos\dfrac{4\pi}{3} = -\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Oublier le signe moins de l'angle associé ($\dfrac{1}{2}$), ou donner le sinus ($-\dfrac{\sqrt{3}}{2}$) au lieu du cosinus.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer une valeur exacte",
        "partie": "Angles associés",
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $\sin\dfrac{31\pi}{4}$.",
        "etapes": [
            r"Retirer des tours : $\dfrac{31\pi}{4} = 8\pi - \dfrac{\pi}{4} = 4 \times 2\pi - \dfrac{\pi}{4}$",
            r"Même point image : $\sin\dfrac{31\pi}{4} = \sin\left(-\dfrac{\pi}{4}\right)$",
            r"Angle associé : $\sin\left(-\dfrac{\pi}{4}\right) = -\sin\dfrac{\pi}{4}$",
            r"Valeur remarquable : $-\sin\dfrac{\pi}{4} = -\dfrac{\sqrt{2}}{2}$",
            r"Contrôle : le point est dans le quatrième quadrant, son ordonnée est négative",
        ],
        "explication": r"""1. **Tours** : $\dfrac{31\pi}{4} = \dfrac{32\pi}{4} - \dfrac{\pi}{4} = 8\pi - \dfrac{\pi}{4}$, et $8\pi$ représente quatre tours complets.
2. **Point image** : $M\left(\dfrac{31\pi}{4}\right) = M\left(-\dfrac{\pi}{4}\right)$, donc les sinus sont égaux.
3. **Angle associé** : $\sin(-x) = -\sin x$ (symétrie par rapport à l'axe des abscisses).
4. **Valeur remarquable** : $\sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2}$, d'où $\sin\dfrac{31\pi}{4} = -\dfrac{\sqrt{2}}{2}$.
5. **Contrôle** : $M\left(-\dfrac{\pi}{4}\right)$ est sous l'axe des abscisses : sinus négatif (figure).

::: resultat
Tours, point image, angle associé, valeur remarquable, contrôle : $\sin\dfrac{31\pi}{4} = -\dfrac{\sqrt{2}}{2}$.
:::

::: attention Erreur fréquente
Se tromper de formule : $\sin(-x) = -\sin x$ (le sinus change de signe), alors que $\cos(-x) = \cos x$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Angle associé π/2 − x",
        "partie": "Angles associés",
        "enonce": r"Calculer la valeur exacte de $\sin^2\dfrac{\pi}{8} + \sin^2\dfrac{3\pi}{8}$.",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "tolerance": 0,
        "acceptees": ["1", "1,0"],
        "refusees": ["0", "2", "1/2", "-1"],
        "explication": r"""1. **Repérer le lien** : $\dfrac{\pi}{8} + \dfrac{3\pi}{8} = \dfrac{\pi}{2}$, donc $\dfrac{3\pi}{8} = \dfrac{\pi}{2} - \dfrac{\pi}{8}$.
2. **Angle associé** : $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$, donc $\sin\dfrac{3\pi}{8} = \cos\dfrac{\pi}{8}$.
3. **Remplacer** : $\sin^2\dfrac{\pi}{8} + \sin^2\dfrac{3\pi}{8} = \sin^2\dfrac{\pi}{8} + \cos^2\dfrac{\pi}{8}$.
4. **Relation fondamentale** : la somme vaut $1$ (figure).

::: resultat
$\sin^2\dfrac{\pi}{8} + \sin^2\dfrac{3\pi}{8} = 1$.
:::

::: attention Erreur fréquente
Chercher la valeur de $\sin\dfrac{\pi}{8}$ (ce n'est pas une valeur remarquable), ou additionner les angles : $\sin^2 a + \sin^2 b$ n'est pas $\sin^2(a + b)$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : équations, méthodes et automatismes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Même point image",
        "partie": "Méthodes et automatismes",
        "enonce": r"Les réels $\dfrac{\pi}{3}$ et $\dfrac{13\pi}{3}$ ont le même point image sur le cercle trigonométrique.",
        "reponse": True,
        "explication": r"""1. **Méthode** : deux réels ont le même point image lorsque leur différence est un multiple de $2\pi$.
2. **Différence** : $\dfrac{13\pi}{3} - \dfrac{\pi}{3} = \dfrac{12\pi}{3} = 4\pi$.
3. **Tours** : $4\pi = 2 \times 2\pi$, soit deux tours complets.
4. **Conclusion** : $M\left(\dfrac{13\pi}{3}\right) = M\left(\dfrac{\pi}{3}\right)$.

::: resultat
Vrai : les deux réels diffèrent de $4\pi$, deux tours complets.
:::

::: attention Erreur fréquente
Exiger une différence de $2\pi$ exactement : tout multiple de $2\pi$ convient ($4\pi$, $-2\pi$…). En revanche, une différence de $\pi$ donne le point diamétralement opposé.
:::""",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Équation sin x = a",
        "partie": "Angles associés",
        "enonce": r"Dans l'intervalle ${]{-\pi}\,;\pi]}$, cocher les solutions de l'équation $\sin x = -\dfrac{1}{2}$.",
        "choix": [r"$-\dfrac{\pi}{6}$", r"$-\dfrac{5\pi}{6}$", r"$\dfrac{7\pi}{6}$", r"$\dfrac{\pi}{6}$", r"$-\dfrac{\pi}{3}$"],
        "bonnes": [0, 1],
        "explication": r"""1. **Méthode** : on trace la droite horizontale $y = -\dfrac{1}{2}$ ; elle coupe le cercle en deux points.
2. **Premier point** : $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$ et $\sin(-x) = -\sin x$, donc $\sin\left(-\dfrac{\pi}{6}\right) = -\dfrac{1}{2}$.
3. **Second point** : symétrique du premier par rapport à l'axe des ordonnées : $\pi + \dfrac{\pi}{6} = \dfrac{7\pi}{6}$, même point que $\dfrac{7\pi}{6} - 2\pi = -\dfrac{5\pi}{6}$.
4. **Tri** : $\dfrac{7\pi}{6}$ est hors de ${]{-\pi}\,;\pi]}$ ; $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$ et $\sin\left(-\dfrac{\pi}{3}\right) = -\dfrac{\sqrt{3}}{2}$ ne conviennent pas (figure).

::: resultat
Solutions dans ${]{-\pi}\,;\pi]}$ : $-\dfrac{\pi}{6}$ et $-\dfrac{5\pi}{6}$.
:::

::: attention Erreur fréquente
Ne trouver qu'une solution (sur un tour, $\sin x = a$ avec $-1 \lt a \lt 1$ en a deux), ou garder $\dfrac{7\pi}{6}$, qui donne le bon point mais n'est pas dans l'intervalle demandé.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Triangle rectangle",
        "partie": "Méthodes et automatismes",
        "enonce": r"Une échelle de $5$ m est appuyée contre un mur vertical ; elle fait avec le sol horizontal un angle de $\dfrac{\pi}{3}$ rad (figure). À quelle hauteur l'échelle touche-t-elle le mur ?",
        "figure": "c3_enonce",
        "choix": [r"$\dfrac{5\sqrt{3}}{2}$ m", r"$\dfrac{5}{2}$ m", r"$5\sqrt{3}$ m", r"$\dfrac{5\sqrt{2}}{2}$ m"],
        "bonne": 0,
        "explication": r"""1. **Triangle** : le sol, le mur et l'échelle forment un triangle rectangle au pied du mur ; l'échelle ($5$ m) en est l'hypoténuse.
2. **Rapport** : la hauteur $h$ est le côté opposé à l'angle $\dfrac{\pi}{3}$ : $\sin\dfrac{\pi}{3} = \dfrac{h}{5}$.
3. **Calcul** : $h = 5 \times \dfrac{\sqrt{3}}{2} = \dfrac{5\sqrt{3}}{2} \approx 4{,}33$ m.
4. **Contrôle** : $h \lt 5$, car un côté de l'angle droit est plus court que l'hypoténuse (figure).

::: resultat
$h = \dfrac{5\sqrt{3}}{2} \approx 4{,}33$ m.
:::

::: attention Erreur fréquente
Utiliser le cosinus : $5\cos\dfrac{\pi}{3} = \dfrac{5}{2}$ m est la distance entre le pied de l'échelle et le mur, pas la hauteur.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un point du cercle",
        "partie": "Méthodes et automatismes",
        "enonce": r"Sur le cercle trigonométrique de la figure, les graduations sont placées tous les $\dfrac{\pi}{6}$. Quel réel de ${]{-\pi}\,;\pi]}$ a pour point image le point $M$ ?",
        "figure": "c4_enonce",
        "nature": "nombre",
        "reponses": ["-2pi/3"],
        "placeholder": "par exemple pi/4",
        "acceptees": ["-2π/3", "-2pi/3", "−2π/3", "-2*pi/3", "-4π/6"],
        "refusees": ["2π/3", "-π/3", "4π/3", "-5π/6", "-120"],
        "explication": r"""1. **Méthode** : on part de $I$ et on compte les graduations ; un réel négatif se lit dans le sens indirect (sens des aiguilles d'une montre).
2. **Compter** : de $I$ à $M$, en descendant, on passe $4$ graduations de $\dfrac{\pi}{6}$.
3. **Réel** : $-4 \times \dfrac{\pi}{6} = -\dfrac{2\pi}{3}$, qui appartient bien à ${]{-\pi}\,;\pi]}$.
4. **Contrôle** : dans le sens direct, on compte $8$ graduations : $\dfrac{4\pi}{3} = -\dfrac{2\pi}{3} + 2\pi$, même point mais hors de l'intervalle (figure).

::: resultat
$M = M\left(-\dfrac{2\pi}{3}\right)$.
:::

::: attention Erreur fréquente
Compter dans le mauvais sens ($\dfrac{2\pi}{3}$ est le point symétrique par rapport à l'axe des abscisses), ou répondre $\dfrac{4\pi}{3}$, qui n'est pas dans ${]{-\pi}\,;\pi]}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Équation cos x = a",
        "partie": "Angles associés",
        "enonce": r"Résoudre dans $[0\,;2\pi[$ l'équation $2\cos x + \sqrt{3} = 0$. Donner la plus grande des solutions.",
        "nature": "nombre",
        "reponses": ["7pi/6"],
        "placeholder": "par exemple pi/4",
        "acceptees": ["7π/6", "7pi/6", "7*pi/6"],
        "refusees": ["5π/6", "-5π/6", "11π/6", "π/6"],
        "explication": r"""1. **Isoler le cosinus** : $2\cos x + \sqrt{3} = 0 \iff \cos x = -\dfrac{\sqrt{3}}{2}$.
2. **Premier point** : $\cos\dfrac{\pi}{6} = \dfrac{\sqrt{3}}{2}$ et $\cos(\pi - x) = -\cos x$, donc $\cos\dfrac{5\pi}{6} = -\dfrac{\sqrt{3}}{2}$.
3. **Second point** : symétrique par rapport à l'axe des abscisses : $-\dfrac{5\pi}{6}$, soit $-\dfrac{5\pi}{6} + 2\pi = \dfrac{7\pi}{6}$ dans $[0\,;2\pi[$.
4. **Conclusion** : les solutions sont $\dfrac{5\pi}{6}$ et $\dfrac{7\pi}{6}$ ; la plus grande est $\dfrac{7\pi}{6}$ (figure).

::: resultat
$S = \left\{\dfrac{5\pi}{6}\,;\dfrac{7\pi}{6}\right\}$ ; la plus grande solution est $\dfrac{7\pi}{6}$.
:::

::: attention Erreur fréquente
Répondre $-\dfrac{5\pi}{6}$, qui n'est pas dans $[0\,;2\pi[$, ou oublier la seconde solution et répondre $\dfrac{5\pi}{6}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_157", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Cercle trigonométrique, cosinus et sinus",
        "intro": "Conversion radians – degrés, longueur d'arc, point image d'un réel, signes du cosinus et du sinus, relation fondamentale.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Valeurs remarquables et angles associés",
        "intro": "Valeurs en π/6, π/4, π/3 et π/2, angles associés π + x, −x et π/2 − x, valeur exacte pas à pas.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations, méthodes et automatismes",
        "intro": "Même point image, équations sin x = a et cos x = a, triangle rectangle, lecture d'un point du cercle.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
