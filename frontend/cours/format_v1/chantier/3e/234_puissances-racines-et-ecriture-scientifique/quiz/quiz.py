# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Puissances, racines et écriture scientifique » (3e, notion 234).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les quatre sections du cours ; quiz _P[0:1] (puissances), _P[1:3] (puissances de 10, notation
scientifique), _P[3:4] (racine carrée).
Données différentes du cours, des exercices et de la fiche : (−4)³ ; 6⁻² ; 7⁹ × 7⁻⁴ ÷ 7⁶ ; 4⁻¹, (−3)³, −2⁴, 8⁰ ;
base 6 avec les exposants 9 et 4 ; feuille d'or de 170 nm ; 35 000 ; (6 × 10⁻³) × (7 × 10⁹) ; 0,000 48 ;
3 GW, 46 mm, 2 µs ; √0,64 ; x² = −20 ; carré de 59 cm² ; √0,49, √(25/36), (√13)², √((−6)²) ; √(36 + 64), √75.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_234", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 234,
    "titre": "Puissances, racines et écriture scientifique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : puissances d'un nombre
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La puissance d'un nombre négatif",
        "partie": _P[0],
        "enonce": r"Que vaut $(-4)^3$ ?",
        "choix": [r"$-64$", r"$64$", r"$-12$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Écrire le produit** : $(-4)^3 = (-4) \times (-4) \times (-4)$, trois facteurs égaux à $-4$ (figure).
2. **Calculer pas à pas** : $(-4) \times (-4) = 16$, puis $16 \times (-4) = -64$.
3. **Contrôler le signe** : l'exposant $3$ est impair, une puissance impaire d'un nombre négatif est négative.

::: resultat
$(-4)^3 = -64$.
:::

::: attention Erreur fréquente
Multiplier la base par l'exposant : $(-4) \times 3 = -12$ ; une puissance est un produit de facteurs égaux.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un exposant négatif",
        "partie": _P[0],
        "enonce": r"$6^{-2} = -36$",
        "reponse": False,
        "explication": r"""1. **La définition** : $a^{-n} = \dfrac{1}{a^n}$, l'inverse de $a^n$ (figure).
2. **Calculer** : $6^{-2} = \dfrac{1}{6^2} = \dfrac{1}{36}$.
3. **Conclure** : $\dfrac{1}{36}$ est un nombre positif, différent de $-36$ ; l'égalité est fausse.

::: resultat
Faux : $6^{-2} = \dfrac{1}{36}$, un nombre positif.
:::

::: attention Erreur fréquente
Croire qu'un exposant négatif rend le nombre négatif : il donne l'inverse, $6^{-2} = \dfrac{1}{36} \approx 0{,}028$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Règles de calcul sur les exposants",
        "partie": _P[0],
        "enonce": r"On écrit $B = \dfrac{7^9 \times 7^{-4}}{7^6}$ sous la forme $7^n$. Quelle est la valeur de $n$ ?",
        "nature": "nombre",
        "reponses": ["-1"],
        "acceptees": ["-1", "−1"],
        "refusees": ["7", "11", "-6"],
        "unite": "",
        "placeholder": "n = …",
        "explication": r"""1. **Le produit** : $7^9 \times 7^{-4} = 7^{9 + (-4)} = 7^5$ ; on additionne les exposants (figure).
2. **Le quotient** : $\dfrac{7^5}{7^6} = 7^{5 - 6} = 7^{-1}$ ; on soustrait les exposants.
3. **Conclure** : $B = 7^{-1} = \dfrac{1}{7}$, donc $n = -1$.

::: resultat
$B = 7^{-1}$ : $n = -1$.
:::

::: attention Erreur fréquente
Ajouter $4$ au lieu de $-4$ ($9 + 4 - 6 = 7$) : on additionne l'exposant avec son signe, $9 + (-4) = 5$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer des puissances",
        "partie": _P[0],
        "enonce": r"Associer chaque puissance à sa valeur.",
        "gauche": [r"$4^{-1}$", r"$(-3)^3$", r"$-2^4$", r"$8^0$"],
        "droite": [r"$\dfrac{1}{4}$", r"$-27$", r"$-16$", r"$1$"],
        "explication": r"""1. **Exposant négatif et exposant nul** : $4^{-1} = \dfrac{1}{4}$ et $8^0 = 1$, par convention (figure).
2. **Avec parenthèses** : $(-3)^3 = (-3) \times (-3) \times (-3) = -27$ ; l'exposant impair donne un résultat négatif.
3. **Sans parenthèses** : $-2^4 = -(2 \times 2 \times 2 \times 2) = -16$ ; l'exposant ne porte que sur $2$.

::: resultat
$4^{-1}$ : $\dfrac{1}{4}$ ; $(-3)^3$ : $-27$ ; $-2^4$ : $-16$ ; $8^0$ : $1$.
:::

::: attention Erreur fréquente
Lire $-2^4$ comme $(-2)^4 = 16$ : sans parenthèses, la puissance passe avant le signe moins.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les règles de calcul",
        "partie": _P[0],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$6^9 \times 6^4 = 6^{13}$",
            r"$(6^9)^4 = 6^{36}$",
            r"$6^9 + 6^4 = 6^{13}$",
            r"$\dfrac{6^9}{6^4} = 6^5$",
            r"$6^9 \times 6^4 = 36^{13}$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Produit** : $9 + 4 = 13$ facteurs égaux à $6$, donc $6^9 \times 6^4 = 6^{13}$ (vrai) ; la base reste $6$, pas $36$ (faux) (figure).
2. **Puissance de puissance** : $(6^9)^4 = 6^{9 \times 4} = 6^{36}$ (vrai) ; **quotient** : $\dfrac{6^9}{6^4} = 6^{9 - 4} = 6^5$ (vrai).
3. **Somme** : aucune règle ne regroupe $6^9 + 6^4$ ; comme $6^{13} = 6^9 \times 6^4$ est bien plus grand que $6^9 + 6^4$, l'égalité est fausse.

::: resultat
Vraies : $6^9 \times 6^4 = 6^{13}$ ; $(6^9)^4 = 6^{36}$ ; $\dfrac{6^9}{6^4} = 6^5$.
:::

::: attention Erreur fréquente
Appliquer les règles des exposants à une somme : elles ne valent que pour les produits et les quotients.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : puissances de 10, notation scientifique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un préfixe : nano",
        "partie": _P[1],
        "enonce": r"Une feuille d'or battu a une épaisseur d'environ $170$ nm ($1$ nm $= 10^{-9}$ m). Quelle est cette épaisseur en mètres ?",
        "choix": [
            r"$1{,}7 \times 10^{-7}$ m",
            r"$1{,}7 \times 10^{-9}$ m",
            r"$1{,}7 \times 10^{-11}$ m",
            r"$1{,}7 \times 10^{11}$ m",
        ],
        "bonne": 0,
        "explication": r"""1. **Remplacer le préfixe** : $170$ nm $= 170 \times 10^{-9}$ m (figure).
2. **Écrire $170$ avec une puissance de $10$** : $170 = 1{,}7 \times 10^2$.
3. **Additionner les exposants** : $1{,}7 \times 10^2 \times 10^{-9} = 1{,}7 \times 10^{2 + (-9)} = 1{,}7 \times 10^{-7}$ m.

::: resultat
$170$ nm $= 1{,}7 \times 10^{-7}$ m.
:::

::: attention Erreur fréquente
Oublier que $170 = 1{,}7 \times 10^2$ et écrire $1{,}7 \times 10^{-9}$ m : le résultat serait cent fois trop petit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reconnaître une notation scientifique",
        "partie": _P[2],
        "enonce": r"$0{,}35 \times 10^5$ est la notation scientifique de $35\,000$.",
        "reponse": False,
        "explication": r"""1. **La condition** : en notation scientifique $a \times 10^n$, il faut $1 \le a \lt 10$ (figure).
2. **Tester** : $0{,}35 \lt 1$ ; l'égalité $0{,}35 \times 10^5 = 35\,000$ est juste, mais ce n'est pas une notation scientifique.
3. **Corriger** : la virgule se place après le premier chiffre non nul : $35\,000 = 3{,}5 \times 10^4$.

::: resultat
Faux : la notation scientifique de $35\,000$ est $3{,}5 \times 10^4$.
:::

::: attention Erreur fréquente
Vérifier seulement l'égalité : une notation scientifique demande aussi un nombre $a$ entre $1$ (inclus) et $10$ (exclu).
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Multiplier en notation scientifique",
        "partie": _P[2],
        "enonce": r"Le produit $(6 \times 10^{-3}) \times (7 \times 10^9)$ s'écrit $a \times 10^n$ en notation scientifique. Quelle est la valeur de $n$ ?",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["6", "-27", "12"],
        "unite": "",
        "placeholder": "n = …",
        "explication": r"""1. **Regrouper** : $(6 \times 7) \times (10^{-3} \times 10^9) = 42 \times 10^{-3 + 9} = 42 \times 10^6$ (figure).
2. **Normaliser** : $42 \ge 10$, donc $42 = 4{,}2 \times 10^1$.
3. **Conclure** : $4{,}2 \times 10^1 \times 10^6 = 4{,}2 \times 10^7$, donc $n = 7$.

::: resultat
$(6 \times 10^{-3}) \times (7 \times 10^9) = 4{,}2 \times 10^7$ : $n = 7$.
:::

::: attention Erreur fréquente
Répondre $n = 6$ en s'arrêtant à $42 \times 10^6$ : ce n'est pas une notation scientifique, car $42 \ge 10$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire un petit nombre",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de l'écriture de $0{,}000\,48$ en notation scientifique.",
        "etapes": [
            r"On place la virgule juste après le premier chiffre non nul : $4{,}8$.",
            r"La virgule s'est déplacée de $4$ rangs.",
            r"Le nombre est plus petit que $1$ : l'exposant est négatif.",
            r"$0{,}000\,48 = 4{,}8 \times 10^{-4}$",
            r"Contrôle : $4{,}8 \times 10^{-4} = 4{,}8 \div 10\,000 = 0{,}000\,48$.",
        ],
        "explication": r"""1. **Trouver $a$** : la virgule se place après le premier chiffre non nul, le $4$ : $a = 4{,}8$ (figure).
2. **Trouver $n$** : la virgule a bougé de $4$ rangs, et le nombre est plus petit que $1$, donc $n = -4$.
3. **Contrôler** : multiplier par $10^{-4}$, c'est diviser par $10\,000$ ; on retrouve $0{,}000\,48$.

::: resultat
Chiffre non nul → nombre de rangs → signe de l'exposant → $4{,}8 \times 10^{-4}$ → contrôle.
:::

::: attention Erreur fréquente
Écrire $4{,}8 \times 10^4$ : pour un nombre plus petit que $1$, l'exposant est négatif.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Préfixes et puissances de 10",
        "partie": _P[1],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$3$ GW $= 3 \times 10^9$ W",
            r"$10^{-6} = 0{,}000\,01$",
            r"$10^4 \times 10^{-7} = 10^{-3}$",
            r"$46$ mm $= 4{,}6 \times 10^{-2}$ m",
            r"$2$ µs $= 2 \times 10^{-3}$ s",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les préfixes** : giga $= 10^9$, donc $3$ GW $= 3 \times 10^9$ W (vrai) ; micro $= 10^{-6}$, donc $2$ µs $= 2 \times 10^{-6}$ s (faux) (figure).
2. **Les puissances de $10$** : $10^{-6} = 0{,}000\,001$, avec $5$ zéros après la virgule (faux) ; $10^4 \times 10^{-7} = 10^{4 + (-7)} = 10^{-3}$ (vrai).
3. **Convertir** : $46$ mm $= 46 \times 10^{-3}$ m $= 4{,}6 \times 10^1 \times 10^{-3}$ m $= 4{,}6 \times 10^{-2}$ m (vrai).

::: resultat
Vraies : $3$ GW $= 3 \times 10^9$ W ; $10^4 \times 10^{-7} = 10^{-3}$ ; $46$ mm $= 4{,}6 \times 10^{-2}$ m.
:::

::: attention Erreur fréquente
Confondre milli ($10^{-3}$) et micro ($10^{-6}$) : le symbole µ désigne micro, un millionième.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : racine carrée
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La racine d'un décimal",
        "partie": _P[3],
        "enonce": r"Que vaut $\sqrt{0{,}64}$ ?",
        "choix": [r"$0{,}8$", r"$0{,}08$", r"$0{,}32$", r"$8$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : $\sqrt{0{,}64}$ est le nombre positif dont le carré vaut $0{,}64$ (figure).
2. **Chercher** : $8^2 = 64$, donc $0{,}8^2 = 0{,}64$.
3. **Écarter les pièges** : $0{,}08^2 = 0{,}0064$, $0{,}32$ est la moitié de $0{,}64$ et $8^2 = 64$.

::: resultat
$\sqrt{0{,}64} = 0{,}8$.
:::

::: attention Erreur fréquente
Répondre $0{,}08$ : on contrôle en élevant au carré, $0{,}08^2 = 0{,}0064 \neq 0{,}64$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une équation sans solution",
        "partie": _P[3],
        "enonce": r"L'équation $x^2 = -20$ n'a aucune solution.",
        "reponse": True,
        "explication": r"""1. **Le signe d'un carré** : pour tout nombre $x$, $x^2 \ge 0$ ; un carré n'est jamais négatif (figure).
2. **Comparer** : $-20 \lt 0$, aucun nombre n'a pour carré $-20$ ; l'affirmation est vraie.
3. **Contrôler les faux candidats** : $\left(\sqrt{20}\right)^2 = 20$ et $\left(-\sqrt{20}\right)^2 = 20$, pas $-20$.

::: resultat
Vrai : l'équation $x^2 = -20$ n'a aucune solution.
:::

::: attention Erreur fréquente
Répondre « $\sqrt{20}$ et $-\sqrt{20}$ » sans regarder le signe : la règle des deux solutions ne vaut que pour $x^2 = a$ avec $a \gt 0$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arrondir une racine",
        "partie": _P[3],
        "enonce": r"Une nappe carrée a une aire de $59$ dm². Quelle est la longueur de son côté, en décimètres, arrondie au dixième ?",
        "nature": "nombre",
        "reponses": ["7,7"],
        "acceptees": ["7,7", "7,70", "7,68"],
        "refusees": ["7,6", "29,5", "8"],
        "tolerance": 0.05,
        "unite": "dm",
        "placeholder": "côté arrondi",
        "explication": r"""1. **La valeur exacte** : le côté mesure $\sqrt{59}$ dm, et $49 \lt 59 \lt 64$ donne $7 \lt \sqrt{59} \lt 8$ (figure).
2. **Encadrer au dixième** : $7{,}6^2 = 57{,}76 \lt 59 \lt 59{,}29 = 7{,}7^2$, donc $7{,}6 \lt \sqrt{59} \lt 7{,}7$.
3. **Choisir l'arrondi** : $7{,}65^2 = 58{,}5225 \lt 59$, donc $\sqrt{59} \gt 7{,}65$ ; l'arrondi au dixième est $7{,}7$.

::: resultat
Le côté mesure $\sqrt{59} \approx 7{,}7$ dm.
:::

::: attention Erreur fréquente
Répondre $7{,}6$ en prenant la borne inférieure : c'est une troncature ; l'arrondi est la valeur la plus proche, ici $7{,}7$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer des racines",
        "partie": _P[3],
        "enonce": r"Associer chaque expression à sa valeur.",
        "gauche": [r"$\sqrt{0{,}49}$", r"$\sqrt{\dfrac{25}{36}}$", r"$\left(\sqrt{13}\right)^2$", r"$\sqrt{(-6)^2}$"],
        "droite": [r"$0{,}7$", r"$\dfrac{5}{6}$", r"$13$", r"$6$"],
        "explication": r"""1. **Un décimal** : $0{,}7^2 = 0{,}49$, donc $\sqrt{0{,}49} = 0{,}7$ (figure).
2. **Une fraction** : $\left(\dfrac{5}{6}\right)^2 = \dfrac{25}{36}$, donc $\sqrt{\dfrac{25}{36}} = \dfrac{5}{6}$.
3. **Carré et racine** : $\left(\sqrt{13}\right)^2 = 13$ par définition ; $\sqrt{(-6)^2} = \sqrt{36} = 6$, un nombre positif.

::: resultat
$\sqrt{0{,}49}$ : $0{,}7$ ; $\sqrt{\dfrac{25}{36}}$ : $\dfrac{5}{6}$ ; $\left(\sqrt{13}\right)^2$ : $13$ ; $\sqrt{(-6)^2}$ : $6$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{(-6)^2} = -6$ : une racine carrée est toujours positive ; $(-6)^2 = 36$ et $\sqrt{36} = 6$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Racine d'une somme, encadrement",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$\sqrt{36 + 64} = 10$",
            r"$\sqrt{36 + 64} = 6 + 8$",
            r"$8 \lt \sqrt{75} \lt 9$",
            r"$\sqrt{75} \approx 8{,}7$ au dixième près.",
            r"$\sqrt{-75}$ existe et vaut $-\sqrt{75}$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Racine d'une somme** : on calcule d'abord la somme, $\sqrt{36 + 64} = \sqrt{100} = 10$ (vrai) ; $6 + 8 = 14 \neq 10$ (faux) (figure).
2. **Encadrer** : $64 \lt 75 \lt 81$, donc $8 \lt \sqrt{75} \lt 9$ (vrai) ; $8{,}65^2 = 74{,}8225 \lt 75 \lt 75{,}69 = 8{,}7^2$, donc $\sqrt{75} \approx 8{,}7$ (vrai).
3. **Un nombre négatif** : $\sqrt{a}$ n'existe que pour $a \ge 0$ ; $\sqrt{-75}$ n'existe pas (faux).

::: resultat
Vraies : $\sqrt{36 + 64} = 10$ ; $8 \lt \sqrt{75} \lt 9$ ; $\sqrt{75} \approx 8{,}7$ au dixième près.
:::

::: attention Erreur fréquente
Écrire $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$ : c'est faux en général, comme le montre le triangle de côtés $6$, $8$ et $10$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Puissances d'un nombre",
        "intro": "Calculer une puissance, avec un exposant négatif ou nul, gérer les signes et appliquer les règles de calcul.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Puissances de 10 et notation scientifique",
        "intro": "Utiliser les préfixes de nano à giga, écrire un nombre en notation scientifique et calculer avec cette écriture.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Racine carrée",
        "intro": "Calculer une racine carrée, encadrer et arrondir une racine, résoudre x² = a et éviter les pièges.",
        "duree": 7,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
