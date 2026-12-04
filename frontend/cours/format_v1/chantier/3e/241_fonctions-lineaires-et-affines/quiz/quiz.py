# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fonctions linéaires et affines » (3e, notion 241).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:1] (fonctions linéaires et pourcentages), _P[1:3] (fonctions
affines, représentation graphique), _P[3:5] (déterminer une fonction affine, comparer deux tarifs).
Données différentes du cours, des exercices et de la fiche : 0,6x ; f(5) = 12 ; baisse de 35 % jusqu'à 52 € ;
8 % et 80 % ; f(−3) = 12 ; g(x) = 5 − 0,5x ; h(x) = 3x + 4 ; droite de 0,5x − 2 ; f(x) = 2x − 5 ; droites de
2x − 1, 2x + 2 et −1,5x ; A(2 ; 7) et B(6 ; 19) ; piscine 21 + 2n et 5n ; taxi 12,20 € pour 4 km et 23 € pour 10 km ;
salle de sport 9n et 60 + 4n.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_241", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 241,
    "titre": "Fonctions linéaires et affines",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : fonctions linéaires, pourcentages
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une fonction linéaire",
        "partie": _P[0],
        "enonce": r"Laquelle de ces fonctions est linéaire ?",
        "choix": [r"$f(x) = 0{,}6x$", r"$g(x) = 0{,}6x + 1$", r"$h(x) = 6x^2$", r"$k(x) = \dfrac{6}{x}$"],
        "bonne": 0,
        "explication": r"""1. **La forme attendue** : une fonction linéaire s'écrit $x \longmapsto ax$, un nombre fixe $a$ multiplié par $x$ (figure).
2. **Tester chaque fonction** : $f(x) = 0{,}6x$ a cette forme, avec $a = 0{,}6$ ; $g(x) = 0{,}6x + 1$ a un terme $+1$ en plus, elle est affine sans être linéaire.
3. **Écarter les autres** : dans $6x^2$, $x$ est élevé au carré, et dans $\dfrac{6}{x}$, $x$ est au dénominateur : ni l'une ni l'autre n'est de la forme $ax$.

::: resultat
La fonction linéaire est $f(x) = 0{,}6x$, de coefficient $0{,}6$.
:::

::: attention Erreur fréquente
Choisir $g$ parce qu'elle contient $0{,}6x$ : avec le $+1$, on a $g(0) = 1 \neq 0$, donc $g$ n'est pas linéaire.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retrouver le coefficient",
        "partie": _P[0],
        "enonce": r"Affirmation : « Si $f$ est une fonction linéaire telle que $f(5) = 12$, alors $f(x) = 2{,}4x$. »",
        "reponse": True,
        "explication": r"""1. **Écrire la forme** : $f$ est linéaire, donc $f(x) = ax$ et $f(5) = 5a$ (figure).
2. **Calculer $a$** : $5a = 12$, donc $a = \dfrac{12}{5} = 2{,}4$, et $f(x) = 2{,}4x$.
3. **Contrôler** : $f(5) = 2{,}4 \times 5 = 12$ ; l'affirmation est vraie.

::: resultat
Vrai : $f(x) = 2{,}4x$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{5}{12}$ au lieu de $\dfrac{12}{5}$ : le coefficient est l'image divisée par le nombre de départ.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver un prix avant une baisse",
        "partie": _P[0],
        "enonce": r"Après une baisse de $35\,\%$, un manteau coûte $52$ €. Quel était son prix avant la baisse, en € ?",
        "nature": "nombre",
        "reponses": ["80"],
        "acceptees": ["80"],
        "refusees": ["70,2", "33,8", "87"],
        "unite": "€",
        "placeholder": "prix",
        "explication": r"""1. **Coefficient multiplicateur** : baisser de $35\,\%$, c'est multiplier par $1 - \dfrac{35}{100} = 0{,}65$ ; donc prix avant $\times\, 0{,}65 = 52$ (figure).
2. **Revenir en arrière** : on divise par $0{,}65$ : $\dfrac{52}{0{,}65} = 80$.
3. **Contrôler** : $80 \times 0{,}65 = 52$, et la baisse vaut $80 - 52 = 28$ €, soit $35\,\%$ de $80$.

::: resultat
Avant la baisse, le manteau coûtait $80$ €.
:::

::: attention Erreur fréquente
Augmenter $52$ € de $35\,\%$ ($52 \times 1{,}35 = 70{,}2$) : les $35\,\%$ portent sur l'ancien prix, pas sur $52$ €.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Évolutions et coefficients",
        "partie": _P[0],
        "enonce": r"Associer chaque évolution au calcul qui la traduit.",
        "gauche": [
            r"Augmenter de $8\,\%$",
            r"Diminuer de $8\,\%$",
            r"Augmenter de $80\,\%$",
            r"Diminuer de $80\,\%$",
        ],
        "droite": [r"Multiplier par $1{,}08$", r"Multiplier par $0{,}92$", r"Multiplier par $1{,}8$", r"Multiplier par $0{,}2$"],
        "explication": r"""1. **Les deux règles** : augmenter de $t\,\%$, c'est multiplier par $1 + \dfrac{t}{100}$ ; diminuer de $t\,\%$, c'est multiplier par $1 - \dfrac{t}{100}$ (figure).
2. **Pour $8\,\%$** : $\dfrac{8}{100} = 0{,}08$, donc $1 + 0{,}08 = 1{,}08$ et $1 - 0{,}08 = 0{,}92$.
3. **Pour $80\,\%$** : $\dfrac{80}{100} = 0{,}8$, donc $1 + 0{,}8 = 1{,}8$ et $1 - 0{,}8 = 0{,}2$.

::: resultat
Augmenter de $8\,\%$ : $\times\, 1{,}08$ ; diminuer de $8\,\%$ : $\times\, 0{,}92$ ; augmenter de $80\,\%$ : $\times\, 1{,}8$ ; diminuer de $80\,\%$ : $\times\, 0{,}2$.
:::

::: attention Erreur fréquente
Écrire $\times\, 1{,}8$ pour une hausse de $8\,\%$ : $8\,\% = 0{,}08$, et non $0{,}8$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une fonction linéaire et ses images",
        "partie": _P[0],
        "enonce": r"Soit $f$ la fonction linéaire telle que $f(-3) = 12$. Cocher les affirmations vraies.",
        "choix": [
            r"$f(x) = -4x$.",
            r"L'antécédent de $28$ par $f$ est $7$.",
            r"$f(2) = -8$.",
            r"$f(3) = 12$.",
            r"$f(5) = f(2) + f(3)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le coefficient** : $a = \dfrac{12}{-3} = -4$, donc $f(x) = -4x$ (vrai) ; $f(2) = -8$ (vrai) et $f(3) = -12$, pas $12$ (faux) (figure).
2. **L'antécédent de $28$** : on résout $-4x = 28$, donc $x = \dfrac{28}{-4} = -7$, et non $7$ (faux).
3. **La proportionnalité** : $f(2) + f(3) = -8 + (-12) = -20$ et $f(5) = -20$ : les images s'additionnent comme les nombres de départ (vrai).

::: resultat
Vraies : $f(x) = -4x$ ; $f(2) = -8$ ; $f(5) = f(2) + f(3)$.
:::

::: attention Erreur fréquente
Oublier le signe du coefficient : avec $a = -4$, un nombre positif a une image négative, et l'antécédent de $28$ est négatif.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fonctions affines, représentation graphique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Coefficient directeur et ordonnée à l'origine",
        "partie": _P[1],
        "enonce": r"Pour la fonction affine $g(x) = 5 - 0{,}5x$, quels sont le coefficient directeur $a$ et l'ordonnée à l'origine $b$ ?",
        "choix": [r"$a = -0{,}5$ et $b = 5$", r"$a = 5$ et $b = -0{,}5$", r"$a = 0{,}5$ et $b = 5$", r"$a = -0{,}5$ et $b = 0$"],
        "bonne": 0,
        "explication": r"""1. **Remettre dans l'ordre** : $g(x) = 5 - 0{,}5x = -0{,}5x + 5$, de la forme $ax + b$ (figure).
2. **Lire $a$ et $b$** : $a$ multiplie $x$, avec son signe : $a = -0{,}5$ ; $b$ est le nombre seul : $b = 5$.
3. **Contrôler** : $g(0) = 5 = b$, et quand $x$ augmente de $2$, $g(x)$ diminue de $1$ : la droite descend.

::: resultat
$a = -0{,}5$ et $b = 5$.
:::

::: attention Erreur fréquente
Prendre le premier nombre écrit pour $a$ : $a$ est le nombre qui multiplie $x$, quelle que soit sa place, avec son signe.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Affine n'est pas proportionnel",
        "partie": _P[1],
        "enonce": r"Affirmation : « Pour $h(x) = 3x + 4$, on a $h(1) = 7$, donc $h(3) = 3 \times 7 = 21$. »",
        "reponse": False,
        "explication": r"""1. **Calculer directement** : $h(3) = 3 \times 3 + 4 = 13$ (figure).
2. **Comparer** : $13 \neq 21$ ; tripler le nombre de départ ne triple pas l'image.
3. **Expliquer** : $h$ est affine avec $b = 4 \neq 0$, elle ne traduit pas une situation de proportionnalité.

::: resultat
Faux : $h(3) = 13$, et non $21$.
:::

::: attention Erreur fréquente
Utiliser la proportionnalité avec une fonction affine : cela ne marche que si $b = 0$, c'est-à-dire pour une fonction linéaire.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un coefficient directeur",
        "partie": _P[2],
        "enonce": r"La droite de la figure représente une fonction affine $f$. Lire le coefficient directeur de $f$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["0,5"],
        "acceptees": ["0,5", "1/2"],
        "refusees": ["2", "-2", "-0,5"],
        "unite": "",
        "placeholder": "a",
        "explication": r"""1. **Choisir deux points de la droite sur le quadrillage** : $(0\ ;\ -2)$ et $(2\ ;\ -1)$ (figure).
2. **Mesurer les déplacements** : on avance de $2$ vers la droite et on monte de $1$.
3. **Calculer** : $a = \dfrac{1}{2} = 0{,}5$ ; pour une avancée de $1$, on monte de $0{,}5$, la droite monte donc $a > 0$.

::: resultat
Le coefficient directeur de $f$ est $0{,}5$.
:::

::: attention Erreur fréquente
Inverser les déplacements ($\dfrac{2}{1} = 2$), ou répondre $-2$ : c'est l'ordonnée à l'origine $b$, pas le coefficient directeur.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer une droite",
        "partie": _P[2],
        "enonce": r"On veut tracer la droite représentant la fonction $f(x) = 2x - 5$. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Placer le point $(0\ ;\ -5)$, car l'ordonnée à l'origine est $-5$.",
            r"Calculer une autre image : $f(3) = 2 \times 3 - 5 = 1$.",
            r"Placer le point $(3\ ;\ 1)$.",
            r"Tracer la droite passant par ces deux points.",
            r"Contrôler : $f(1) = -3$, et le point $(1\ ;\ -3)$ est bien sur la droite.",
        ],
        "explication": r"""1. **Un premier point sans calcul** : la droite coupe l'axe des ordonnées en $b = -5$, au point $(0\ ;\ -5)$ (figure).
2. **Un deuxième point** : $f(3) = 1$ donne le point $(3\ ;\ 1)$ ; deux points suffisent pour tracer une droite.
3. **Un troisième point pour contrôler** : $f(1) = 2 - 5 = -3$ ; le point $(1\ ;\ -3)$ doit être sur la droite tracée.

::: resultat
Point $(0\ ;\ -5)$ → calcul de $f(3) = 1$ → point $(3\ ;\ 1)$ → tracé → contrôle avec $(1\ ;\ -3)$.
:::

::: attention Erreur fréquente
Placer deux points très proches, comme $(0\ ;\ -5)$ et $(1\ ;\ -3)$, sans contrôle : une petite erreur de placement fausse toute la droite.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois droites",
        "partie": _P[2],
        "enonce": r"Les droites $(d_1)$, $(d_2)$ et $(d_3)$ de la figure représentent trois fonctions affines. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"$(d_1)$ et $(d_2)$ représentent deux fonctions de même coefficient directeur.",
            r"$(d_3)$ représente une fonction linéaire.",
            r"La fonction représentée par $(d_1)$ a pour ordonnée à l'origine $1$.",
            r"La fonction représentée par $(d_3)$ a un coefficient directeur positif.",
            r"La fonction $f$ représentée par $(d_2)$ vérifie $f(1) = 4$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Parallèles** : $(d_1)$ et $(d_2)$ sont parallèles ; pour chacune, quand on avance de $1$, on monte de $2$ : même coefficient directeur, $2$ (vrai) (figure).
2. **Ordonnées à l'origine** : $(d_1)$ coupe l'axe des ordonnées en $-1$, pas en $1$ (faux) ; $(d_3)$ passe par l'origine, elle représente une fonction linéaire (vrai).
3. **Sens et lecture** : $(d_3)$ descend, son coefficient directeur est négatif (faux) ; $(d_2)$ passe par le point $(1\ ;\ 4)$, donc $f(1) = 4$ (vrai).

::: resultat
Vraies : $(d_1)$ et $(d_2)$ ont le même coefficient directeur ; $(d_3)$ représente une fonction linéaire ; $f(1) = 4$ pour la fonction de $(d_2)$.
:::

::: attention Erreur fréquente
Lire l'ordonnée à l'origine ailleurs que sur l'axe des ordonnées : c'est la hauteur du point de la droite d'abscisse $0$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : déterminer une fonction affine, comparer deux tarifs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une fonction affine par deux points",
        "partie": _P[3],
        "enonce": r"La droite représentant une fonction affine $f$ passe par $A(2\ ;\ 7)$ et $B(6\ ;\ 19)$. Quelle est l'expression de $f(x)$ ?",
        "choix": [r"$f(x) = 3x + 1$", r"$f(x) = 3x + 7$", r"$f(x) = -3x + 13$", r"$f(x) = \dfrac{1}{3}x + \dfrac{19}{3}$"],
        "bonne": 0,
        "explication": r"""1. **Le coefficient directeur** : $a = \dfrac{19 - 7}{6 - 2} = \dfrac{12}{4} = 3$ (figure).
2. **L'ordonnée à l'origine** : avec $A$, $3 \times 2 + b = 7$, donc $b = 1$ ; ainsi $f(x) = 3x + 1$.
3. **Contrôler avec $B$** : $f(6) = 18 + 1 = 19$, c'est bien l'ordonnée de $B$.

::: resultat
$f(x) = 3x + 1$.
:::

::: attention Erreur fréquente
Prendre l'ordonnée de $A$ pour $b$ ($3x + 7$) : $b$ est l'image de $0$, et $A$ a pour abscisse $2$, pas $0$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux offres de piscine",
        "partie": _P[4],
        "enonce": r"Une piscine propose deux offres pour $n$ entrées : offre A, une carte à $21$ € puis $2$ € par entrée ; offre B, $5$ € par entrée. Affirmation : « Pour $10$ entrées, l'offre A est la moins chère. »",
        "reponse": True,
        "explication": r"""1. **Écrire les deux tarifs** : $A(n) = 21 + 2n$ et $B(n) = 5n$ (figure).
2. **Calculer pour $10$ entrées** : $A(10) = 21 + 20 = 41$ € et $B(10) = 50$ €.
3. **Comparer** : $41 < 50$, l'offre A est la moins chère ; l'affirmation est vraie.

::: resultat
Vrai : pour $10$ entrées, A coûte $41$ € et B coûte $50$ €.
:::

::: attention Erreur fréquente
Choisir l'offre sans carte parce qu'elle « ne coûte rien au départ » : il faut calculer les deux prix pour le nombre d'entrées demandé.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nombre d'entrées où tout bascule",
        "partie": _P[4],
        "enonce": r"Avec les offres de la piscine, $A(n) = 21 + 2n$ et $B(n) = 5n$, pour combien d'entrées les deux offres coûtent-elles le même prix ?",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["3", "4,2", "10,5"],
        "unite": "entrées",
        "placeholder": "n",
        "explication": r"""1. **Écrire l'équation** : $21 + 2n = 5n$ (figure).
2. **Résoudre** : $21 = 5n - 2n = 3n$, donc $n = 7$.
3. **Contrôler et conclure** : $A(7) = 21 + 14 = 35$ et $B(7) = 35$ ; en dessous de $7$ entrées B est moins chère, au-delà A l'est.

::: resultat
Pour $7$ entrées, les deux offres coûtent $35$ €.
:::

::: attention Erreur fréquente
Additionner les prix par entrée ($21 \div 7 = 3$) au lieu de les soustraire : on regroupe les termes en $n$ d'un même côté, $5n - 2n = 3n$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le tarif d'un taxi",
        "partie": _P[3],
        "enonce": r"Un taxi applique un tarif affine : $12{,}20$ € pour $4$ km et $23$ € pour $10$ km. Ranger dans l'ordre les étapes du calcul de son tarif $f(x)$, pour $x$ km.",
        "etapes": [
            r"$a = \dfrac{23 - 12{,}2}{10 - 4} = \dfrac{10{,}8}{6} = 1{,}8$ € par km.",
            r"$1{,}8 \times 4 + b = 12{,}2$, soit $7{,}2 + b = 12{,}2$.",
            r"$b = 5$ € : c'est la prise en charge.",
            r"$f(x) = 1{,}8x + 5$.",
            r"Contrôle : $f(10) = 18 + 5 = 23$.",
        ],
        "explication": r"""1. **Le prix d'un kilomètre** : de $4$ à $10$ km ($+6$ km), le prix augmente de $10{,}80$ € ; $a = \dfrac{10{,}8}{6} = 1{,}8$ € par km (figure).
2. **La prise en charge** : $1{,}8 \times 4 + b = 12{,}2$, donc $b = 12{,}2 - 7{,}2 = 5$ € ; $f(x) = 1{,}8x + 5$.
3. **Contrôler avec l'autre course** : $f(10) = 18 + 5 = 23$ €.

::: resultat
Calcul de $a$ → équation en $b$ → $b = 5$ → $f(x) = 1{,}8x + 5$ → contrôle avec $f(10) = 23$.
:::

::: attention Erreur fréquente
Diviser une course par sa distance ($12{,}2 \div 4 = 3{,}05$) : ce calcul oublie la prise en charge ; on utilise l'écart entre les deux courses.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux formules de salle de sport",
        "partie": _P[4],
        "enonce": r"Une salle de sport propose deux formules pour $n$ séances : « Liberté », à $9$ € la séance, et « Club », avec un abonnement de $60$ € plus $4$ € la séance. Cocher les affirmations vraies.",
        "choix": [
            r"Pour $10$ séances, la formule Liberté est la moins chère.",
            r"Pour $12$ séances, les deux formules coûtent $108$ €.",
            r"La formule Club est toujours la moins chère, car son prix par séance est plus bas.",
            r"Pour $15$ séances, la formule Club coûte $120$ €.",
            r"La droite qui représente la formule Liberté ne passe pas par l'origine du repère.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les deux tarifs** : Liberté $L(n) = 9n$, linéaire, dont la droite passe par l'origine (faux) ; Club $C(n) = 60 + 4n$ (figure).
2. **Le point d'équilibre** : $9n = 60 + 4n$ donne $5n = 60$, soit $n = 12$, et $L(12) = C(12) = 108$ € (vrai).
3. **De part et d'autre** : $L(10) = 90 < C(10) = 100$ (vrai), donc Club n'est pas toujours la moins chère (faux) ; $C(15) = 60 + 60 = 120$ € (vrai).

::: resultat
Vraies : pour $10$ séances, Liberté est la moins chère ; pour $12$ séances, les deux coûtent $108$ € ; pour $15$ séances, Club coûte $120$ €.
:::

::: attention Erreur fréquente
Comparer seulement les prix par séance : tant que l'abonnement n'est pas « remboursé », la formule sans abonnement reste la moins chère.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fonctions linéaires et pourcentages",
        "intro": "Reconnaître une fonction linéaire, retrouver son coefficient et utiliser les coefficients multiplicateurs.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fonctions affines et droites",
        "intro": "Lire le coefficient directeur et l'ordonnée à l'origine, tracer une droite et lire des droites.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Retrouver une fonction affine, comparer des tarifs",
        "intro": "Calculer une fonction affine à partir de deux valeurs, puis comparer deux offres par le calcul.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
