# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Résoudre des problèmes de géométrie » (mathématiques Seconde, notion 169).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (projeté orthogonal, triangles rectangles à l'échelle, cercle et diamètre,
configuration de Thalès, cône et pavés en perspective avec arêtes cachées en pointillés, carré dans un repère,
paraboles d'optimisation, enclos dans un angle de murs). Vérifications : verif_quiz.py. Parties = sections I à VII
du cours (cours_223.txt) ; 7 parties → quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche : triplets 20-21-29, 7-24-25, 12-35-37, 9-40-41 (le
cours et les exercices utilisent 3-4-5, 6-8-10 et 5-12-13), rampe de 6°, Thalès 4 / 10 / 7,5, cornet de glace,
carré A(2 ; 1) B(5 ; 2) C(4 ; 5) D(1 ; 4), pavé 6 × 3 × 3 réduit, 72 − 2(x − 6)², 30 − (x − 10)²/4 sur [0 ; 8],
enclos dans un angle de murs ; épreuve : une tente en forme de prisme (triplet 8-15-17).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_169", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 169,
    "titre": "Résoudre des problèmes de géométrie",
    "parties": [
        "Projeté orthogonal et distance d’un point à une droite",
        "Le triangle rectangle",
        "Configurations utiles",
        "Aires et volumes",
        "Problèmes d’optimisation",
        "Démarche de résolution",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : projeté orthogonal, triangle rectangle
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La distance d'un point à une droite",
        "partie": _P[0],
        "enonce": r"Sur la figure, $H$ est le pied de la perpendiculaire à la droite $d$ passant par $M$ ; $N$ et $P$ sont deux autres points de $d$. Quelle longueur est la distance du point $M$ à la droite $d$ ?",
        "figure": "a1_enonce",
        "choix": [r"$MH$", r"$MN$", r"$MP$", r"$\dfrac{MN + MP}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Définition** : la distance de $M$ à $d$ est la longueur $MH$, où $H$ est le projeté orthogonal de $M$ sur $d$, c'est-à-dire le pied de la perpendiculaire.
2. **Le point le plus proche** : le triangle $MHN$ est rectangle en $H$, donc $MN^{2} = MH^{2} + HN^{2} \gt MH^{2}$ ; de même pour $P$. Sur la figure, $MH = 3$, $MN = 5$ et $MP = \sqrt{13} \approx 3{,}6$.
3. **Conclusion** : $H$ est le point de $d$ le plus proche de $M$ (figure).

::: resultat
La distance de $M$ à la droite $d$ est $MH$.
:::

::: attention Erreur fréquente
Prendre la longueur d'un segment oblique, comme $MN$ : il est toujours plus long que la perpendiculaire $[MH]$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une distance par deux calculs d'aire",
        "partie": _P[0],
        "enonce": r"Le triangle $RST$ est rectangle en $R$, avec $RS = 20$ et $RT = 21$. La distance du point $R$ à la droite $(ST)$ est égale à $\dfrac{420}{29}$.",
        "reponse": True,
        "explication": r"""1. **Hypoténuse** : $ST^{2} = 20^{2} + 21^{2} = 400 + 441 = 841$, donc $ST = 29$.
2. **Aire avec les côtés de l'angle droit** : $\mathcal{A} = \dfrac{20 \times 21}{2} = 210$.
3. **Aire avec la base $[ST]$** : $\mathcal{A} = \dfrac{29 \times RK}{2}$, où $K$ est le projeté orthogonal de $R$ sur $(ST)$ ; donc $29 \times RK = 420$ et $RK = \dfrac{420}{29} \approx 14{,}48$ (figure).

::: resultat
Vrai : la distance vaut $\dfrac{420}{29} \approx 14{,}48$.
:::

::: attention Erreur fréquente
Prendre $RS$ ou $RT$ pour la distance à $(ST)$ : la distance se mesure perpendiculairement à $(ST)$, le long de la hauteur $[RK]$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La longueur d'une rampe",
        "partie": _P[1],
        "enonce": r"Une rampe d'accès rectiligne fait un angle de $6°$ avec le sol horizontal et permet de monter de $0{,}5$ m. Quelle est sa longueur, en m, arrondie au centième ?",
        "nature": "nombre",
        "reponses": ["4,78"],
        "acceptees": ["4,78", "4.78"],
        "refusees": ["4,76", "0,05", "8,33", "0,5"],
        "tolerance": 0.006,
        "unite": "m",
        "placeholder": "longueur de la rampe",
        "explication": r"""1. **Triangle rectangle** : la rampe est l'hypoténuse ; la hauteur $0{,}5$ m est le côté opposé à l'angle de $6°$.
2. **Formule** : $\sin 6° = \dfrac{0{,}5}{L}$, donc $L = \dfrac{0{,}5}{\sin 6°}$.
3. **Calcul** (calculatrice en mode degrés) : $\sin 6° \approx 0{,}1045$, donc $L \approx 4{,}78$ m (figure).

::: resultat
$L \approx 4{,}78$ m.
:::

::: attention Erreur fréquente
Utiliser la tangente : $\dfrac{0{,}5}{\tan 6°} \approx 4{,}76$ m est la longueur au sol (côté adjacent), pas celle de la rampe. Autre piège : la calculatrice réglée en radians.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Cosinus, sinus, tangente",
        "partie": _P[1],
        "enonce": r"Le triangle $KLM$ est rectangle en $L$ et $\alpha$ est l'angle en $K$ (figure). Associer chaque expression à celle qui lui est égale.",
        "figure": "a4_enonce",
        "gauche": [r"$\cos\alpha$", r"$\sin\alpha$", r"$\tan\alpha$", r"$\cos^{2}\alpha + \sin^{2}\alpha$"],
        "droite": [r"$\dfrac{KL}{KM}$", r"$\dfrac{LM}{KM}$", r"$\dfrac{LM}{KL}$", r"$1$"],
        "explication": r"""1. **Repérer les côtés** : l'hypoténuse est $[KM]$, face à l'angle droit ; pour l'angle $\alpha$ en $K$, le côté adjacent est $[KL]$ et le côté opposé est $[LM]$ (figure).
2. **Définitions** : $\cos\alpha = \dfrac{KL}{KM}$, $\sin\alpha = \dfrac{LM}{KM}$ et $\tan\alpha = \dfrac{LM}{KL}$.
3. **Relation** : $\cos^{2}\alpha + \sin^{2}\alpha = \dfrac{KL^{2} + LM^{2}}{KM^{2}} = 1$, d'après le théorème de Pythagore.

::: resultat
$\cos\alpha = \dfrac{KL}{KM}$ ; $\sin\alpha = \dfrac{LM}{KM}$ ; $\tan\alpha = \dfrac{LM}{KL}$ ; $\cos^{2}\alpha + \sin^{2}\alpha = 1$.
:::

::: attention Erreur fréquente
Nommer les côtés sans regarder l'angle : le côté opposé à $\alpha$ est celui qui ne touche pas le sommet $K$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Du cosinus au sinus",
        "partie": _P[1],
        "enonce": r"$\alpha$ est un angle aigu tel que $\cos\alpha = \dfrac{7}{25}$. Cocher les affirmations vraies.",
        "choix": [
            r"$\sin\alpha = \dfrac{24}{25}$",
            r"$\tan\alpha = \dfrac{24}{7}$",
            r"$\sin\alpha = \dfrac{18}{25}$",
            r"$\alpha \gt 60°$",
            r"$\cos\alpha + \sin\alpha = 1$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Sinus** : $\sin^{2}\alpha = 1 - \left(\dfrac{7}{25}\right)^{2} = 1 - \dfrac{49}{625} = \dfrac{576}{625}$ et $\sin\alpha \gt 0$, donc $\sin\alpha = \dfrac{24}{25}$ : vrai. $\dfrac{18}{25}$ vient de $1 - \dfrac{7}{25}$ : faux.
2. **Tangente** : $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{24}{25} \times \dfrac{25}{7} = \dfrac{24}{7}$ : vrai.
3. **Comparer à $60°$** : $\cos 60° = \dfrac{1}{2}$ et $\dfrac{7}{25} \lt \dfrac{1}{2}$ ; plus un angle aigu est grand, plus son cosinus est petit, donc $\alpha \gt 60°$ (la calculatrice donne $\alpha \approx 73{,}7°$) : vrai.
4. **Somme** : $\dfrac{7}{25} + \dfrac{24}{25} = \dfrac{31}{25} \neq 1$ ; c'est la somme des **carrés** qui vaut $1$ : faux (figure : triangle de côtés $7$, $24$ et $25$).

::: resultat
Vraies : $\sin\alpha = \dfrac{24}{25}$ ; $\tan\alpha = \dfrac{24}{7}$ ; $\alpha \gt 60°$.
:::

::: attention Erreur fréquente
Écrire $\sin\alpha = 1 - \cos\alpha$ : la relation porte sur les carrés, $\cos^{2}\alpha + \sin^{2}\alpha = 1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : configurations, aires et volumes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un triangle inscrit dans un demi-cercle",
        "partie": _P[2],
        "enonce": r"Le point $C$ appartient au cercle de diamètre $[AB]$, avec $AB = 37$ cm et $AC = 12$ cm (figure). Combien mesure $BC$ ?",
        "figure": "b1_enonce",
        "choix": [r"$35$ cm", r"$\sqrt{1\,513} \approx 38{,}9$ cm", r"$25$ cm", r"$49$ cm"],
        "bonne": 0,
        "explication": r"""1. **Configuration** : $C$ est sur le cercle de diamètre $[AB]$, distinct de $A$ et de $B$, donc le triangle $ABC$ est rectangle en $C$ ; son hypoténuse est le diamètre $[AB]$.
2. **Pythagore** : $AB^{2} = AC^{2} + BC^{2}$, donc $BC^{2} = 37^{2} - 12^{2} = 1\,369 - 144 = 1\,225$.
3. **Racine** : $BC = \sqrt{1\,225} = 35$ cm (figure).

::: resultat
$BC = 35$ cm.
:::

::: attention Erreur fréquente
Additionner les carrés comme si $[BC]$ était l'hypoténuse : $\sqrt{37^{2} + 12^{2}} = \sqrt{1\,513}$. L'hypoténuse est le diamètre $[AB]$, face à l'angle droit en $C$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le théorème de Thalès",
        "partie": _P[2],
        "enonce": r"Dans un triangle $ABC$, $D$ est sur $[AB]$, $E$ est sur $[AC]$ et $(DE) \parallel (BC)$, avec $AD = 4$ cm, $AB = 10$ cm et $BC = 7{,}5$ cm. Alors $DE = 3$ cm.",
        "reponse": True,
        "explication": r"""1. **Configuration de Thalès** : $D$ est sur $[AB]$, $E$ sur $[AC]$ et $(DE) \parallel (BC)$.
2. **Rapports égaux** : $\dfrac{AD}{AB} = \dfrac{DE}{BC}$, soit $\dfrac{4}{10} = \dfrac{DE}{7{,}5}$.
3. **Calcul** : $DE = 0{,}4 \times 7{,}5 = 3$ cm (figure).

::: resultat
Vrai : $DE = 3$ cm.
:::

::: attention Erreur fréquente
Prendre le rapport $\dfrac{AD}{DB} = \dfrac{4}{6}$, ce qui donne $5$ cm : on compare les côtés du petit triangle $ADE$ à ceux du grand triangle $ABC$, tous issus du sommet $A$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d'un cône",
        "partie": _P[3],
        "enonce": r"Un cornet de glace a la forme d'un cône de rayon $2{,}5$ cm et de hauteur $12$ cm. Quel est son volume, en cm³, arrondi à l'unité ?",
        "nature": "nombre",
        "reponses": ["79"],
        "acceptees": ["79"],
        "refusees": ["236", "94", "314", "25"],
        "tolerance": 0.5,
        "unite": "cm³",
        "placeholder": "volume du cône",
        "explication": r"""1. **Formule** : pour un cône, $V = \dfrac{1}{3} \times \pi r^{2} \times h$.
2. **Valeur exacte** : $V = \dfrac{1}{3} \times \pi \times 2{,}5^{2} \times 12 = \dfrac{1}{3} \times \pi \times 6{,}25 \times 12 = 25\pi$.
3. **Arrondi** : $25\pi \approx 78{,}5$, soit environ $79$ cm³ (figure).

::: resultat
$V = 25\pi \approx 79$ cm³.
:::

::: attention Erreur fréquente
Oublier le $\dfrac{1}{3}$ : $75\pi \approx 236$ cm³ est le volume du cylindre de même base et de même hauteur, trois fois plus grand.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Prouver qu'un quadrilatère est un carré",
        "partie": _P[2],
        "enonce": r"Dans un repère orthonormé, $A(2\,;1)$, $B(5\,;2)$, $C(4\,;5)$ et $D(1\,;4)$ (figure). Remettre dans l'ordre les étapes qui prouvent que $ABCD$ est un carré.",
        "figure": "b4_enonce",
        "etapes": [
            r"Les diagonales $[AC]$ et $[BD]$ ont le même milieu $(3\,;3)$",
            r"Donc $ABCD$ est un parallélogramme",
            r"$AB^{2} + BC^{2} = 10 + 10 = 20 = AC^{2}$ : l'angle en $B$ est droit",
            r"Donc le parallélogramme $ABCD$ est un rectangle",
            r"$AB = BC = \sqrt{10}$ : deux côtés consécutifs égaux, $ABCD$ est un carré",
        ],
        "explication": r"""1. **Parallélogramme** : le milieu de $[AC]$ est $\left(\dfrac{2 + 4}{2}\,;\,\dfrac{1 + 5}{2}\right) = (3\,;3)$, comme celui de $[BD]$ : $ABCD$ est un parallélogramme.
2. **Angle droit** : $AB^{2} = 3^{2} + 1^{2} = 10$, $BC^{2} = (-1)^{2} + 3^{2} = 10$ et $AC^{2} = 2^{2} + 4^{2} = 20 = AB^{2} + BC^{2}$ ; d'après la réciproque du théorème de Pythagore, l'angle en $B$ est droit : $ABCD$ est un rectangle.
3. **Côtés consécutifs égaux** : $AB = BC = \sqrt{10}$, donc le rectangle $ABCD$ est aussi un losange : c'est un carré (figure).

::: resultat
$ABCD$ est un carré de côté $\sqrt{10}$.
:::

::: attention Erreur fréquente
Conclure « carré » dès que les quatre côtés sont égaux : ce n'est alors qu'un losange ; il faut aussi un angle droit.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Réduire un solide",
        "partie": _P[3],
        "enonce": r"Un pavé droit de dimensions $6$ cm, $3$ cm et $3$ cm est réduit : toutes ses longueurs sont divisées par $3$. Cocher les affirmations vraies.",
        "choix": [
            r"L'aire de chaque face est divisée par $9$",
            r"Le volume est divisé par $27$",
            r"Le volume est divisé par $3$",
            r"Le pavé réduit a pour volume $2$ cm³",
            r"L'aire totale des faces est divisée par $3$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Coefficient** : les longueurs sont multipliées par $k = \dfrac{1}{3}$ ; le pavé réduit mesure $2$ cm, $1$ cm et $1$ cm (figure).
2. **Aires** : elles sont multipliées par $k^{2} = \dfrac{1}{9}$ : chaque face, et donc l'aire totale, est divisée par $9$ ; par exemple, la face de $6 \times 3 = 18$ cm² devient $2 \times 1 = 2$ cm².
3. **Volume** : il est multiplié par $k^{3} = \dfrac{1}{27}$ : $6 \times 3 \times 3 = 54$ cm³ devient $\dfrac{54}{27} = 2$ cm³, qui est bien $2 \times 1 \times 1$.

::: resultat
Vraies : chaque face divisée par $9$ ; volume divisé par $27$ ; volume réduit de $2$ cm³.
:::

::: attention Erreur fréquente
Diviser les aires ou le volume par le même nombre que les longueurs : les aires suivent $k^{2}$ et les volumes $k^{3}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : optimisation, démarche, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un maximum",
        "partie": _P[4],
        "enonce": r"Pour un enclos, on a établi que l'aire vaut $\mathcal{A}(x) = 72 - 2(x - 6)^{2}$, en m², pour $0 \lt x \lt 12$. Quelle est l'aire maximale, et pour quelle valeur de $x$ est-elle atteinte ?",
        "choix": [r"$72$ m², pour $x = 6$", r"$72$ m², pour $x = -6$", r"$70$ m², pour $x = 6$", r"$6$ m², pour $x = 72$"],
        "bonne": 0,
        "explication": r"""1. **Signe** : $(x - 6)^{2} \geq 0$, donc $2(x - 6)^{2} \geq 0$ et $\mathcal{A}(x) \leq 72$.
2. **Égalité** : $\mathcal{A}(x) = 72$ quand $(x - 6)^{2} = 0$, c'est-à-dire pour $x = 6$, qui est bien une valeur possible ($0 \lt 6 \lt 12$).
3. **Lecture** : le sommet de la parabole est le point $(6\,;72)$ (figure).

::: resultat
L'aire maximale vaut $72$ m², atteinte pour $x = 6$.
:::

::: attention Erreur fréquente
Lire $x = -6$ dans $(x - 6)^{2}$ : le carré s'annule quand $x - 6 = 0$, soit $x = 6$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les valeurs possibles de x",
        "partie": _P[4],
        "enonce": r"Un point $M$ se déplace sur un segment $[AB]$ de longueur $8$ cm et on pose $x = AM$. Une aire vaut $g(x) = 30 - \dfrac{(x - 10)^{2}}{4}$, en cm². La plus grande valeur de cette aire est $30$ cm².",
        "reponse": False,
        "explication": r"""1. **Valeurs possibles** : $M$ est sur $[AB]$, donc $0 \leq x \leq 8$.
2. **Le sommet est hors d'atteinte** : $g$ vaudrait $30$ pour $x = 10$, mais $10 \gt 8$ : cette position est impossible.
3. **Sur $[0\,;8]$** : plus $x$ se rapproche de $10$, plus $(x - 10)^{2}$ est petit ; le maximum est atteint pour $x = 8$ : $g(8) = 30 - \dfrac{4}{4} = 29$ cm² (figure).

::: resultat
Faux : l'aire maximale vaut $29$ cm², pour $x = 8$.
:::

::: attention Erreur fréquente
Oublier les valeurs possibles de $x$ : la longueur $AM$ ne peut pas dépasser $AB = 8$ cm.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un enclos dans un angle de murs",
        "partie": _P[4],
        "enonce": r"Dans l'angle droit formé par deux murs, on clôture un enclos rectangulaire avec $30$ m de grillage : seuls les deux côtés qui ne longent pas les murs sont grillagés (figure). On note $x$ la longueur d'un côté grillagé, en m. Quelle est l'aire maximale de l'enclos, en m² ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["225"],
        "acceptees": ["225"],
        "refusees": ["900", "200", "56,25", "15"],
        "tolerance": 0,
        "unite": "m²",
        "placeholder": "aire maximale",
        "explication": r"""1. **Variable** : les deux côtés grillagés mesurent $x$ et $30 - x$, avec $0 \lt x \lt 30$ ; l'aire vaut $\mathcal{A}(x) = x(30 - x) = 30x - x^{2}$.
2. **Forme qui montre le maximum** : $225 - (x - 15)^{2} = 225 - x^{2} + 30x - 225 = 30x - x^{2}$, donc $\mathcal{A}(x) = 225 - (x - 15)^{2}$.
3. **Maximum** : $(x - 15)^{2} \geq 0$, donc $\mathcal{A}(x) \leq 225$, avec égalité pour $x = 15$ : un enclos carré de $15$ m de côté (figure).

::: resultat
$225$ m², pour un enclos carré de $15$ m sur $15$ m.
:::

::: attention Erreur fréquente
Donner la valeur de $x$ ($15$) au lieu de l'aire, ou compter $30$ m pour les quatre côtés ($7{,}5^{2} = 56{,}25$) alors que deux côtés sont des murs.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir l'outil",
        "partie": _P[5],
        "enonce": r"Associer chaque situation à l'outil le plus adapté.",
        "gauche": [
            "Calculer l'hypoténuse d'un triangle rectangle dont on connaît les deux autres côtés",
            "Calculer un angle aigu d'un triangle rectangle dont on connaît deux côtés",
            "Calculer une longueur avec deux droites parallèles qui coupent deux sécantes",
            "Calculer la distance d'un sommet au côté opposé quand on connaît l'aire",
        ],
        "droite": [
            "le théorème de Pythagore",
            "la trigonométrie",
            "le théorème de Thalès",
            r"la formule $h = \dfrac{2\mathcal{A}}{\text{base}}$",
        ],
        "explication": r"""1. **Trois côtés d'un triangle rectangle** : le théorème de Pythagore relie leurs longueurs.
2. **Un angle** : cosinus, sinus ou tangente relient un angle aigu à deux côtés ; la calculatrice donne l'angle.
3. **Parallèles et sécantes** : la configuration de Thalès donne des rapports de longueurs égaux.
4. **Distance et aire** : $\mathcal{A} = \dfrac{\text{base} \times h}{2}$ donne $h = \dfrac{2\mathcal{A}}{\text{base}}$ (figure).

::: resultat
Pythagore ; trigonométrie ; Thalès ; $h = \dfrac{2\mathcal{A}}{\text{base}}$.
:::

::: attention Erreur fréquente
Utiliser Pythagore ou la trigonométrie hors d'un triangle rectangle : on vérifie d'abord la configuration avant de choisir l'outil.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Dans un triangle rectangle, $\tan\alpha = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$",
            r"Si $\alpha$ est aigu et $\cos\alpha = 0{,}28$, alors $\sin\alpha = 0{,}72$",
            r"Un triangle de côtés $9$, $40$ et $41$ est rectangle",
            r"Si $AB^{2} = 45$, alors $AB = 45$",
            r"Le cosinus d'un angle se calcule ainsi dans n'importe quel triangle",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Tangente** : opposé sur adjacent : vrai.
2. **Carrés** : $\sin^{2}\alpha = 1 - 0{,}28^{2} = 1 - 0{,}0784 = 0{,}9216$, donc $\sin\alpha = 0{,}96$ : faux.
3. **Réciproque de Pythagore** : le plus grand côté mesure $41$ ; $41^{2} = 1\,681$ et $9^{2} + 40^{2} = 81 + 1\,600 = 1\,681$ : vrai.
4. **Racine oubliée** : $AB = \sqrt{45} = 3\sqrt{5} \approx 6{,}71$ : faux.
5. **Triangle rectangle obligatoire** : les définitions du cosinus, du sinus et de la tangente ne valent que dans un triangle rectangle : faux (figure).

::: resultat
Vraies : $\tan\alpha = \dfrac{\text{opposé}}{\text{adjacent}}$ ; le triangle $9$, $40$, $41$ est rectangle.
:::

::: attention Erreur fréquente
Appliquer une formule sans vérifier ses conditions : la trigonométrie du cours exige un triangle rectangle, et Pythagore donne un carré dont il faut prendre la racine.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Projeté orthogonal et triangle rectangle",
        "intro": "Distance d'un point à une droite, distance par les aires, une rampe, cosinus-sinus-tangente, du cosinus au sinus.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Configurations, aires et volumes",
        "intro": "Triangle dans un demi-cercle, Thalès, volume d'un cône, prouver un carré, réduire un solide.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Optimisation, démarche et réflexes",
        "intro": "Lire un maximum, les valeurs possibles de x, un enclos dans un angle de murs, choisir l'outil, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
