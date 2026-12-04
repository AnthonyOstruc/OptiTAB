# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Automatismes : calcul, proportions, géométrie et données » (mathématiques Seconde, notion 569).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (bandes de fractions, tableau de position, étapes d'une équation, carré découpé de
(x + 6)², chaîne des coefficients multiplicateurs, tableau de conversion des aires, triangle 7-24-25, chaîne km/h →
m/s, tableau des volumes, configuration de Thalès, courbes dans un repère, urne, moyenne pondérée, tableau de
verdicts). Vérifications : verif_quiz.py (fractions exactes, développements contrôlés en plusieurs valeurs,
lectures graphiques recalculées). Parties = sections I à VIII du cours (cours_571.txt) ; 8 parties → quiz _P[0:3],
_P[3:5], _P[5:8].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 5/8 + 1/6, 0,000 35,
7x − 4 = 3x + 10, (x ± 6), 140 € et 15 %, 3,7 m², triangle 7-24-25, 252 km/h, solides de rayon 2 ou 3, Thalès
4-10-15, f(x) = 2x² − 5, urne 4-6-2, notes 14-8-11, f(x) = −(x − 1)² + 6 ; épreuve : la course solidaire.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_569", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 569,
    "titre": "Automatismes : calcul, proportions, géométrie et données",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : calcul, équations, pourcentages
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner deux fractions",
        "partie": _P[0],
        "enonce": r"Sans calculatrice, combien vaut $\dfrac{5}{8} + \dfrac{1}{6}$ ?",
        "choix": [r"$\dfrac{19}{24}$", r"$\dfrac{3}{7}$", r"$\dfrac{1}{8}$", r"$\dfrac{3}{4}$"],
        "bonne": 0,
        "explication": r"""1. **Un dénominateur commun** : $24$ est un multiple de $8$ et de $6$ ($24 = 8 \times 3 = 6 \times 4$).
2. **Réécrire les fractions** : $\dfrac{5}{8} = \dfrac{15}{24}$ et $\dfrac{1}{6} = \dfrac{4}{24}$ (figure).
3. **Additionner les numérateurs** : $\dfrac{15}{24} + \dfrac{4}{24} = \dfrac{19}{24}$ ; $19$ est premier, la fraction est irréductible.

::: resultat
$\dfrac{5}{8} + \dfrac{1}{6} = \dfrac{19}{24}$.
:::

::: attention Erreur fréquente
Additionner les numérateurs entre eux et les dénominateurs entre eux : $\dfrac{5 + 1}{8 + 6} = \dfrac{3}{7}$, qui est même plus petit que $\dfrac{5}{8}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écriture scientifique",
        "partie": _P[0],
        "enonce": r"L'écriture scientifique de $0{,}000\,35$ est $3{,}5 \times 10^{-4}$.",
        "reponse": True,
        "explication": r"""1. **Le nombre $a$** : on garde un seul chiffre non nul avant la virgule : $a = 3{,}5$, et $1 \le 3{,}5 \lt 10$.
2. **La puissance** : pour passer de $0{,}000\,35$ à $3{,}5$, la virgule avance de $4$ rangs vers la droite (figure) ; on compense par $10^{-4}$.
3. **Contrôle** : $3{,}5 \times 10^{-4} = 3{,}5 \div 10\,000 = 0{,}000\,35$.

::: resultat
Vrai : $0{,}000\,35 = 3{,}5 \times 10^{-4}$.
:::

::: attention Erreur fréquente
Compter seulement les zéros après la virgule ($3$) et écrire $3{,}5 \times 10^{-3}$, qui vaut $0{,}003\,5$ : on compte les rangs dont avance la virgule.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation du premier degré",
        "partie": _P[1],
        "enonce": r"Résoudre l'équation $7x - 4 = 3x + 10$. Donner la solution.",
        "nature": "nombre",
        "reponses": ["3,5"],
        "acceptees": ["3,5", "7/2"],
        "refusees": ["1,5", "2,5", "14", "6"],
        "tolerance": 0,
        "placeholder": "x = …",
        "explication": r"""1. **Regrouper les $x$** : on soustrait $3x$ aux deux membres : $4x - 4 = 10$ (figure).
2. **Isoler $4x$** : on ajoute $4$ aux deux membres : $4x = 14$.
3. **Conclure** : on divise par $4$ : $x = \dfrac{14}{4} = 3{,}5$ ; contrôle : $7 \times 3{,}5 - 4 = 20{,}5$ et $3 \times 3{,}5 + 10 = 20{,}5$.

::: resultat
La solution est $x = 3{,}5$.
:::

::: attention Erreur fréquente
Faire passer $-4$ de l'autre côté sans changer d'opération : $4x = 10 - 4 = 6$, d'où $x = 1{,}5$ ; on **ajoute** $4$ aux deux membres.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Développer avec les identités",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à sa forme développée.",
        "gauche": [r"$(x - 6)^2$", r"$(x + 6)(x - 6)$", r"$(x + 6)^2$", r"$x(x - 6)$"],
        "droite": [r"$x^2 - 12x + 36$", r"$x^2 - 36$", r"$x^2 + 12x + 36$", r"$x^2 - 6x$"],
        "explication": r"""1. **Carrés** : $(a + b)^2 = a^2 + 2ab + b^2$, donc $(x + 6)^2 = x^2 + 12x + 36$ ; de même $(x - 6)^2 = x^2 - 12x + 36$. Le terme $12x$ est le **double produit** $2 \times x \times 6$ (figure).
2. **Somme par différence** : $(a + b)(a - b) = a^2 - b^2$, donc $(x + 6)(x - 6) = x^2 - 36$.
3. **Distributivité simple** : $x(x - 6) = x \times x - x \times 6 = x^2 - 6x$.

::: resultat
$(x - 6)^2 = x^2 - 12x + 36$ ; $(x + 6)(x - 6) = x^2 - 36$ ; $(x + 6)^2 = x^2 + 12x + 36$ ; $x(x - 6) = x^2 - 6x$.
:::

::: attention Erreur fréquente
Écrire $(x + 6)^2 = x^2 + 36$ : il manque le double produit $12x$, comme le montrent les deux rectangles $6x$ du carré.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Évolutions successives",
        "partie": _P[2],
        "enonce": r"Un vélo coûte $140$ €. Son prix augmente de $15\,\%$, puis le nouveau prix baisse de $15\,\%$. Cocher les affirmations vraies.",
        "choix": [
            r"Le prix final est de nouveau $140$ €",
            r"Le coefficient multiplicateur global est $0{,}977\,5$",
            r"Le prix baisse globalement de $2{,}25\,\%$",
            r"Après la hausse seule, le prix est $161$ €",
            r"Pour revenir à $140$ € juste après la hausse, il faudrait une baisse de $15\,\%$",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""1. **Les coefficients** : hausse de $15\,\%$, $\times 1{,}15$ ; baisse de $15\,\%$, $\times 0{,}85$. Après la hausse : $140 \times 1{,}15 = 161$ € (vrai ; figure).
2. **Le coefficient global** : $1{,}15 \times 0{,}85 = 0{,}977\,5$ (vrai) ; le prix final est $140 \times 0{,}977\,5 = 136{,}85$ € (faux : ce n'est pas $140$ €), soit une baisse de $1 - 0{,}977\,5 = 0{,}022\,5$, c'est-à-dire $2{,}25\,\%$ (vrai).
3. **Revenir au départ** : il faut multiplier $161$ par $\dfrac{140}{161} \approx 0{,}87$, soit une baisse d'environ $13\,\%$, et non de $15\,\%$ (faux).

::: resultat
Vraies : le coefficient global $0{,}977\,5$ ; la baisse globale de $2{,}25\,\%$ ; le prix de $161$ € après la hausse.
:::

::: attention Erreur fréquente
Additionner les pourcentages ($+15\,\% - 15\,\% = 0$) : les deux pourcentages ne portent pas sur la même valeur ; on multiplie les coefficients.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : unités et géométrie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Convertir une aire",
        "partie": _P[3],
        "enonce": r"Combien vaut $3{,}7\ \mathrm{m^2}$ en $\mathrm{cm^2}$ ?",
        "choix": [r"$37\,000\ \mathrm{cm^2}$", r"$370\ \mathrm{cm^2}$", r"$3\,700\ \mathrm{cm^2}$", r"$370\,000\ \mathrm{cm^2}$"],
        "bonne": 0,
        "explication": r"""1. **La règle des aires** : d'une unité d'aire à la suivante, on multiplie par $100$ ; du $\mathrm{m^2}$ au $\mathrm{cm^2}$, on passe deux unités, donc on multiplie par $100 \times 100 = 10\,000$.
2. **Le tableau** : chaque unité d'aire occupe deux colonnes ; on place $3{,}7$ puis l'on complète par des zéros jusqu'aux $\mathrm{cm^2}$ (figure).
3. **Le calcul** : $3{,}7 \times 10\,000 = 37\,000$.

::: resultat
$3{,}7\ \mathrm{m^2} = 37\,000\ \mathrm{cm^2}$.
:::

::: attention Erreur fréquente
Multiplier par $100$ comme pour des longueurs ($370\ \mathrm{cm^2}$) : $1\ \mathrm{m} = 100\ \mathrm{cm}$, mais $1\ \mathrm{m^2} = 10\,000\ \mathrm{cm^2}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Réciproque de Pythagore",
        "partie": _P[4],
        "enonce": r"Le triangle dont les côtés mesurent $7$ cm, $24$ cm et $25$ cm est rectangle.",
        "reponse": True,
        "explication": r"""1. **Le plus long côté** : $25$ cm ; s'il y a un angle droit, il lui est opposé.
2. **Comparer les carrés** : $25^2 = 625$ et $7^2 + 24^2 = 49 + 576 = 625$ (figure).
3. **Conclure** : les deux résultats sont égaux ; d'après la réciproque du théorème de Pythagore, le triangle est rectangle, l'angle droit étant opposé au côté de $25$ cm.

::: resultat
Vrai : $7^2 + 24^2 = 25^2$, le triangle est rectangle.
:::

::: attention Erreur fréquente
Additionner les longueurs ($7 + 24 = 31 \neq 25$) et conclure « non » : la réciproque de Pythagore compare les **carrés** des longueurs.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Convertir une vitesse",
        "partie": _P[3],
        "enonce": r"Un train roule à $252$ km/h. Quelle est sa vitesse en m/s ?",
        "nature": "nombre",
        "reponses": ["70"],
        "acceptees": ["70"],
        "refusees": ["907,2", "4,2", "25,2", "252"],
        "tolerance": 0,
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **Revenir aux unités** : $252$ km/h, c'est $252\,000$ m parcourus en $3\,600$ s (figure).
2. **Diviser** : $\dfrac{252\,000}{3\,600} = 70$ m/s.
3. **Le raccourci** : passer des km/h aux m/s, c'est diviser par $3{,}6$ : $252 \div 3{,}6 = 70$.

::: resultat
$252$ km/h $= 70$ m/s.
:::

::: attention Erreur fréquente
Multiplier par $3{,}6$ au lieu de diviser ($907{,}2$) : un nombre de mètres par **seconde** est forcément plus petit que le nombre de kilomètres par **heure**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Volumes des solides",
        "partie": _P[4],
        "enonce": r"Les longueurs sont en cm. Associer chaque solide à son volume en $\mathrm{cm^3}$.",
        "gauche": [
            r"Cylindre de rayon $2$ et de hauteur $5$",
            r"Cône de rayon $3$ et de hauteur $4$",
            r"Boule de rayon $3$",
            r"Pyramide de hauteur $5$ à base carrée de côté $6$",
        ],
        "droite": [r"$20\pi$", r"$12\pi$", r"$36\pi$", r"$60$"],
        "explication": r"""1. **Cylindre** : $V = \pi r^2 h = \pi \times 2^2 \times 5 = 20\pi$ (figure).
2. **Cône et pyramide** : $V = \dfrac{1}{3}\mathcal{B} \times h$ ; cône : $\dfrac{1}{3} \times \pi \times 3^2 \times 4 = 12\pi$ ; pyramide : $\dfrac{1}{3} \times 6^2 \times 5 = 60$.
3. **Boule** : $V = \dfrac{4}{3}\pi r^3 = \dfrac{4}{3} \times \pi \times 27 = 36\pi$.

::: resultat
Cylindre : $20\pi$ ; cône : $12\pi$ ; boule : $36\pi$ ; pyramide : $60$ (en $\mathrm{cm^3}$).
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{1}{3}$ du cône et de la pyramide : on trouverait $36\pi$ pour le cône et $180$ pour la pyramide.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Théorème de Thalès",
        "partie": _P[4],
        "enonce": r"Dans le triangle $ABC$, $D$ est sur $[AB]$, $E$ sur $[AC]$ et $(DE) \parallel (BC)$, avec $AD = 4$ cm, $AB = 10$ cm et $BC = 15$ cm (figure). Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"$DE = 6$ cm",
            r"$\dfrac{AD}{AB} = \dfrac{DE}{BC}$",
            r"$\dfrac{AD}{DB} = \dfrac{DE}{BC}$",
            r"Si $AE = 3$ cm, alors $AC = 7{,}5$ cm",
            r"Le triangle $ADE$ est un agrandissement du triangle $ABC$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les rapports de Thalès** : $(DE) \parallel (BC)$, donc $\dfrac{AD}{AB} = \dfrac{AE}{AC} = \dfrac{DE}{BC}$ (vrai) ; ils comparent les côtés du petit triangle $ADE$ à ceux du grand $ABC$. Le rapport $\dfrac{AD}{DB} = \dfrac{4}{6}$ mélange deux morceaux de $[AB]$ (faux).
2. **Les calculs** : $\dfrac{AD}{AB} = \dfrac{4}{10} = 0{,}4$ ; $DE = 0{,}4 \times 15 = 6$ cm (vrai) ; si $AE = 3$, $AC = \dfrac{3}{0{,}4} = 7{,}5$ cm (vrai ; figure).
3. **Réduction** : le rapport $0{,}4$ est inférieur à $1$ : $ADE$ est une **réduction** de $ABC$, pas un agrandissement (faux).

::: resultat
Vraies : $DE = 6$ cm ; $\dfrac{AD}{AB} = \dfrac{DE}{BC}$ ; $AC = 7{,}5$ cm si $AE = 3$ cm.
:::

::: attention Erreur fréquente
Utiliser $DB$ au lieu de $AB$ : les longueurs d'un même rapport doivent se correspondre, côté du petit triangle sur côté du grand.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : graphiques, données, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un point sur une courbe",
        "partie": _P[5],
        "enonce": r"On considère la fonction $f$ définie par $f(x) = 2x^2 - 5$. Lequel de ces points appartient à sa courbe ?",
        "choix": [r"$(-3\,;13)$", r"$(-3\,;-23)$", r"$(13\,;-3)$", r"$(3\,;1)$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : le point $M(a\,;b)$ est sur la courbe de $f$ si et seulement si $f(a) = b$.
2. **Calculer $f(-3)$** : $(-3)^2 = 9$, donc $f(-3) = 2 \times 9 - 5 = 13$ : le point $(-3\,;13)$ est sur la courbe (figure).
3. **Les autres points** : $f(13) = 333 \neq -3$ et $f(3) = 13 \neq 1$ ; et $(-3\,;-23)$ vient de l'erreur $(-3)^2 = -9$.

::: resultat
Le point $(-3\,;13)$ appartient à la courbe de $f$.
:::

::: attention Erreur fréquente
Calculer $(-3)^2 = -9$ : le carré d'un nombre négatif est positif, $(-3)^2 = (-3) \times (-3) = 9$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Probabilité dans une urne",
        "partie": _P[6],
        "enonce": r"Une urne contient $4$ boules rouges, $6$ boules bleues et $2$ boules blanches, indiscernables au toucher. On tire une boule au hasard : la probabilité qu'elle soit rouge est $\dfrac{1}{2}$.",
        "reponse": False,
        "explication": r"""1. **Les issues possibles** : $4 + 6 + 2 = 12$ boules, toutes ayant la même probabilité d'être tirées.
2. **Les issues favorables** : les $4$ boules rouges (figure).
3. **La probabilité** : $P(\text{rouge}) = \dfrac{4}{12} = \dfrac{1}{3}$, et non $\dfrac{1}{2}$.

::: resultat
Faux : la probabilité de tirer une boule rouge est $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Diviser le nombre de boules rouges par le nombre des **autres** boules ($\dfrac{4}{8} = \dfrac{1}{2}$) : on divise par le nombre **total** d'issues.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Moyenne pondérée",
        "partie": _P[6],
        "enonce": r"Un élève obtient $14$ (coefficient $3$), $8$ (coefficient $2$) et $11$ (coefficient $1$). Quelle est sa moyenne ?",
        "nature": "nombre",
        "reponses": ["11,5"],
        "acceptees": ["11,5", "23/2"],
        "refusees": ["11", "23", "69", "11,1"],
        "tolerance": 0,
        "placeholder": "moyenne",
        "explication": r"""1. **Les produits** : chaque note est multipliée par son coefficient : $14 \times 3 = 42$, $8 \times 2 = 16$, $11 \times 1 = 11$ (figure).
2. **Les sommes** : somme des produits, $42 + 16 + 11 = 69$ ; somme des coefficients, $3 + 2 + 1 = 6$.
3. **La moyenne** : $\dfrac{69}{6} = 11{,}5$.

::: resultat
La moyenne de l'élève est $11{,}5$.
:::

::: attention Erreur fréquente
Diviser par le nombre de notes ($\dfrac{69}{3} = 23$, plus que la meilleure note) ou oublier les coefficients ($\dfrac{14 + 8 + 11}{3} = 11$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lire des antécédents",
        "partie": _P[5],
        "enonce": r"La courbe ci-dessous est celle d'une fonction $f$. On veut lire les antécédents de $2$ par $f$. Remettre les étapes dans l'ordre.",
        "figure": "c4_enonce",
        "etapes": [
            r"Repérer la valeur $2$ sur l'axe des ordonnées",
            r"Tracer la droite horizontale d'équation $y = 2$",
            r"Marquer les points où cette droite coupe la courbe",
            r"Lire les abscisses de ces points",
            r"Conclure : les antécédents de $2$ par $f$ sont $-1$ et $3$",
        ],
        "explication": r"""1. **Partir de la bonne valeur** : un antécédent de $2$ est un nombre dont l'image vaut $2$ ; le $2$ se repère donc sur l'axe **vertical**.
2. **Tracer et marquer** : la droite d'équation $y = 2$ coupe la courbe en deux points (figure).
3. **Lire et conclure** : leurs abscisses, $-1$ et $3$, sont les antécédents ; contrôle : $f(-1) = f(3) = 2$.

::: resultat
Ordre : repérer $2$ en ordonnée ; tracer $y = 2$ ; marquer les points ; lire les abscisses ; conclure ($-1$ et $3$).
:::

::: attention Erreur fréquente
Partir de $2$ sur l'axe des abscisses : on lirait l'**image** de $2$, $f(2) = 5$, et non ses antécédents.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[7],
        "enonce": r"Cocher les égalités ou affirmations vraies.",
        "choix": [
            r"$\dfrac{3}{5} + \dfrac{1}{2} = \dfrac{4}{7}$",
            r"$(x - 7)^2 = x^2 - 14x + 49$",
            r"$2{,}1$ h $= 2$ h $6$ min",
            r"$250\ \mathrm{cm^3} = 0{,}25\ \mathrm{L}$",
            r"Deux hausses successives de $10\,\%$ font une hausse de $20\,\%$",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""1. **Fraction et identité** : $\dfrac{3}{5} + \dfrac{1}{2} = \dfrac{6}{10} + \dfrac{5}{10} = \dfrac{11}{10}$ (faux) ; $(x - 7)^2 = x^2 - 2 \times 7 \times x + 49 = x^2 - 14x + 49$ (vrai).
2. **Unités** : $0{,}1$ h $= 0{,}1 \times 60 = 6$ min (vrai) ; $1\ \mathrm{L} = 1\ \mathrm{dm^3} = 1\,000\ \mathrm{cm^3}$, donc $250\ \mathrm{cm^3} = 0{,}25\ \mathrm{L}$ (vrai ; figure).
3. **Évolutions** : $1{,}1 \times 1{,}1 = 1{,}21$, soit une hausse de $21\,\%$ et non de $20\,\%$ (faux).

::: resultat
Vraies : $(x - 7)^2 = x^2 - 14x + 49$ ; $2{,}1$ h $= 2$ h $6$ min ; $250\ \mathrm{cm^3} = 0{,}25\ \mathrm{L}$.
:::

::: attention Erreur fréquente
Lire $2{,}1$ h comme « $2$ h $10$ min » : la partie décimale d'une durée en heures se multiplie par $60$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Calcul, équations et pourcentages",
        "intro": "Fractions, écriture scientifique, équation du premier degré, identités remarquables et évolutions successives, sans calculatrice.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Unités et géométrie",
        "intro": "Convertir des aires et des vitesses, reconnaître un triangle rectangle, calculer des volumes, appliquer le théorème de Thalès.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Graphiques, données et réflexes",
        "intro": "Un point sur une courbe, des antécédents lus sur un graphique, une probabilité, une moyenne pondérée et les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
