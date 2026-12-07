# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Puissances et notation scientifique » (4e, notion 252).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:1] (puissances d'un relatif), _P[1:3] (puissances de 10, préfixes),
_P[3:5] (notation scientifique, ordres de grandeur).
Données différentes du cours, des exercices et de la fiche : (−5)³ ; 3⁻² ; −6², (−6)², (−1)⁷, 6⁰ ; 6 − 2 × (−3)³ ;
(−7)¹⁰, (−7)⁹, 2⁻⁴, (−9)⁰ ; 10⁸ × 10⁻⁵ ; 10⁻⁴ / 10⁻⁶ ; 4 GW, 4 MW, 4 mW, 4 µW ; 25 µm en mm ;
10³ × (10⁻²)⁴ / 10⁻⁷ ; 0,000 49 ; 9 × 10⁵ × 6 × 10⁻⁸ ; 7,5 × 10⁻⁴, 9,6 × 10⁻³, 8,1 × 10⁻², 2,3 × 10⁻¹ ;
éléphant 6 × 10³ kg ; coccinelle 8 mm et immeuble 20 m ; culture de bactéries (épreuve).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_252", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 252,
    "titre": "Puissances et notation scientifique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : puissances d'un nombre relatif
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La puissance d'un nombre négatif",
        "partie": _P[0],
        "enonce": r"Calculer $(-5)^3$.",
        "choix": [
            r"$-125$",
            r"$125$",
            r"$-15$",
            r"$15$",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : $(-5)^3 = (-5) \times (-5) \times (-5)$, trois facteurs égaux à $-5$ (figure).
2. **Le signe** : il y a $3$ facteurs négatifs ; l'exposant $3$ est impair, donc le résultat est négatif.
3. **La valeur** : $5 \times 5 \times 5 = 25 \times 5 = 125$, donc $(-5)^3 = -125$.

::: resultat
$(-5)^3 = -125$.
:::

::: attention Erreur fréquente
Multiplier par l'exposant : $(-5) \times 3 = -15$ ; l'exposant compte les facteurs, ce n'est pas un facteur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un exposant négatif",
        "partie": _P[0],
        "enonce": r"Le nombre $3^{-2}$ est négatif.",
        "reponse": False,
        "explication": r"""1. **La définition** : $3^{-2}$ est l'inverse de $3^{2}$ : $3^{-2} = \dfrac{1}{3^{2}}$ (figure).
2. **Calculer** : $3^{2} = 9$, donc $3^{-2} = \dfrac{1}{9}$.
3. **Le signe** : $\dfrac{1}{9}$ est positif, compris entre $0$ et $1$. L'affirmation est fausse.

::: resultat
Faux : $3^{-2} = \dfrac{1}{9}$, un nombre positif.
:::

::: attention Erreur fréquente
Croire que l'exposant négatif rend le nombre négatif ($-9$) : il indique un inverse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Parenthèses, signe et exposant nul",
        "partie": _P[0],
        "enonce": r"Associer chaque expression à sa valeur.",
        "gauche": [
            r"$-6^2$",
            r"$(-6)^2$",
            r"$(-1)^{7}$",
            r"$6^{0}$",
        ],
        "droite": [r"$-36$", r"$36$", r"$-1$", r"$1$"],
        "explication": r"""1. **Sans parenthèses, l'exposant ne porte que sur le nombre juste devant** : $-6^2 = -(6 \times 6) = -36$ ; avec parenthèses, $(-6)^2 = (-6) \times (-6) = 36$ (figure).
2. **Le signe** : $(-1)^{7}$ est un produit de $7$ facteurs égaux à $-1$ ; $7$ est impair, donc $(-1)^{7} = -1$.
3. **L'exposant nul** : par convention, $a^{0} = 1$ pour tout $a \neq 0$, donc $6^{0} = 1$.

::: resultat
$-6^2 = -36$ ; $(-6)^2 = 36$ ; $(-1)^{7} = -1$ ; $6^{0} = 1$.
:::

::: attention Erreur fréquente
Écrire $6^{0} = 0$ : une puissance d'exposant $0$ vaut $1$, pas $0$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Priorités avec une puissance",
        "partie": _P[0],
        "enonce": r"Calculer $E = 6 - 2 \times (-3)^3$.",
        "nature": "nombre",
        "reponses": ["60"],
        "acceptees": ["60"],
        "refusees": ["-108", "-48", "24"],
        "unite": "",
        "placeholder": "un nombre",
        "explication": r"""1. **La puissance d'abord** : $(-3)^3 = (-3) \times (-3) \times (-3) = -27$ (figure).
2. **Puis la multiplication** : $2 \times (-27) = -54$, donc $E = 6 - (-54)$.
3. **Enfin la soustraction** : soustraire $-54$, c'est ajouter $54$ : $E = 6 + 54 = 60$.

::: resultat
$E = 6 - 2 \times (-27) = 6 - (-54) = 60$.
:::

::: attention Erreur fréquente
Calculer d'abord $6 - 2 = 4$ : la puissance, puis la multiplication, passent avant la soustraction.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Signe et valeur d'une puissance",
        "partie": _P[0],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$(-7)^{10}$ est un nombre positif.",
            r"$(-7)^{9}$ est un nombre positif.",
            r"$2^{-4} = \dfrac{1}{16}$.",
            r"$2^{-4} = -16$.",
            r"$(-9)^{0} = 1$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le signe d'une puissance d'un négatif** : l'exposant $10$ est pair, donc $(-7)^{10}$ est positif ; l'exposant $9$ est impair, donc $(-7)^{9}$ est négatif (figure).
2. **L'exposant négatif** : $2^{-4} = \dfrac{1}{2^{4}} = \dfrac{1}{16}$, un nombre positif, et non $-16$.
3. **L'exposant nul** : $-9 \neq 0$, donc $(-9)^{0} = 1$.

::: resultat
Vraies : $(-7)^{10}$ est un nombre positif ; $2^{-4} = \dfrac{1}{16}$ ; $(-9)^{0} = 1$.
:::

::: attention Erreur fréquente
Croire qu'une puissance d'un nombre négatif est toujours négative : le signe dépend de la parité de l'exposant.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : puissances de 10 et préfixes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le produit de deux puissances de 10",
        "partie": _P[1],
        "enonce": r"Écrire $10^{8} \times 10^{-5}$ sous la forme d'une seule puissance de $10$.",
        "choix": [
            r"$10^{3}$",
            r"$10^{13}$",
            r"$10^{-40}$",
            r"$10^{-3}$",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle du produit** : $10^{n} \times 10^{p} = 10^{n + p}$ ; on additionne les exposants (figure).
2. **Additionner** : $8 + (-5) = 3$, donc $10^{8} \times 10^{-5} = 10^{3}$.
3. **Contrôler** : multiplier par $10^{-5}$, c'est diviser par $10^{5}$ : $100\,000\,000 \div 100\,000 = 1\,000 = 10^{3}$.

::: resultat
$10^{8} \times 10^{-5} = 10^{3}$.
:::

::: attention Erreur fréquente
Multiplier les exposants ($8 \times (-5) = -40$) ou oublier le signe « $-$ » ($8 + 5 = 13$).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le quotient de deux puissances de 10",
        "partie": _P[1],
        "enonce": r"$\dfrac{10^{-4}}{10^{-6}} = 10^{2}$.",
        "reponse": True,
        "explication": r"""1. **La règle du quotient** : $\dfrac{10^{n}}{10^{p}} = 10^{n - p}$ ; on soustrait l'exposant du bas (figure).
2. **Soustraire** : $-4 - (-6) = -4 + 6 = 2$.
3. **Conclure** : $\dfrac{10^{-4}}{10^{-6}} = 10^{2}$ ; en effet $0{,}000\,1 \div 0{,}000\,001 = 100$. L'affirmation est vraie.

::: resultat
Vrai : $\dfrac{10^{-4}}{10^{-6}} = 10^{-4 - (-6)} = 10^{2}$.
:::

::: attention Erreur fréquente
Calculer $-4 - 6 = -10$ : soustraire un nombre négatif revient à ajouter son opposé.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les préfixes en watts",
        "partie": _P[2],
        "enonce": r"Associer chaque valeur à son écriture en watts (W).",
        "gauche": [
            r"$4$ GW",
            r"$4$ MW",
            r"$4$ mW",
            r"$4$ µW",
        ],
        "droite": [r"$4 \times 10^{9}$ W", r"$4 \times 10^{6}$ W", r"$4 \times 10^{-3}$ W", r"$4 \times 10^{-6}$ W"],
        "explication": r"""1. **Reconnaître le préfixe** : G pour giga, M pour méga, m pour milli, µ pour micro (figure).
2. **Le remplacer par sa puissance de $10$** : giga $= 10^{9}$, méga $= 10^{6}$, milli $= 10^{-3}$, micro $= 10^{-6}$.
3. **Écrire la valeur** : $4$ GW $= 4 \times 10^{9}$ W, et de même pour les autres ; d'un préfixe au suivant, on change de $10^{3}$.

::: resultat
$4$ GW $= 4 \times 10^{9}$ W ; $4$ MW $= 4 \times 10^{6}$ W ; $4$ mW $= 4 \times 10^{-3}$ W ; $4$ µW $= 4 \times 10^{-6}$ W.
:::

::: attention Erreur fréquente
Confondre M (méga, $10^{6}$) et m (milli, $10^{-3}$) : la majuscule compte.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du micromètre au millimètre",
        "partie": _P[2],
        "enonce": r"Un grain de pollen mesure $25$ µm. Donner sa longueur en millimètres, en écriture décimale.",
        "nature": "nombre",
        "reponses": ["0,025"],
        "acceptees": ["0,025", "25/1000", "1/40"],
        "refusees": ["25000", "0,25", "0,0025", "2,5"],
        "unite": "mm",
        "placeholder": "un nombre décimal",
        "explication": r"""1. **Remplacer le préfixe** : micro $= 10^{-6}$, donc $25$ µm $= 25 \times 10^{-6}$ m (figure).
2. **Passer en millimètres** : $1$ m $= 10^{3}$ mm, donc $25 \times 10^{-6}$ m $= 25 \times 10^{-6} \times 10^{3}$ mm $= 25 \times 10^{-3}$ mm.
3. **L'écriture décimale** : multiplier par $10^{-3}$ décale la virgule de $3$ rangs vers la gauche : $25 \times 10^{-3} = 0{,}025$.

::: resultat
$25$ µm $= 0{,}025$ mm.
:::

::: attention Erreur fréquente
Multiplier par $1\,000$ au lieu de diviser ($25\,000$) : un micromètre est plus petit qu'un millimètre, le nombre de millimètres est donc plus petit.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Un calcul en plusieurs règles",
        "partie": _P[1],
        "enonce": r"Ranger dans l'ordre les étapes du calcul de $F = \dfrac{10^{3} \times \left(10^{-2}\right)^{4}}{10^{-7}}$.",
        "etapes": [
            r"$\left(10^{-2}\right)^{4} = 10^{-8}$",
            r"$10^{3} \times 10^{-8} = 10^{-5}$",
            r"$F = \dfrac{10^{-5}}{10^{-7}}$",
            r"$F = 10^{-5 - (-7)} = 10^{2}$",
        ],
        "explication": r"""1. **La puissance d'une puissance** : $\left(10^{-2}\right)^{4} = 10^{-2 \times 4} = 10^{-8}$ (figure).
2. **Le produit au numérateur** : $10^{3} \times 10^{-8} = 10^{3 + (-8)} = 10^{-5}$, donc $F = \dfrac{10^{-5}}{10^{-7}}$.
3. **Le quotient** : $F = 10^{-5 - (-7)} = 10^{-5 + 7} = 10^{2}$.

::: resultat
$\left(10^{-2}\right)^{4} = 10^{-8}$, puis $10^{3} \times 10^{-8} = 10^{-5}$, puis $F = \dfrac{10^{-5}}{10^{-7}} = 10^{2}$.
:::

::: attention Erreur fréquente
Additionner les exposants dans $\left(10^{-2}\right)^{4}$ ($-2 + 4 = 2$) : pour une puissance d'une puissance, on les multiplie.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : notation scientifique et ordres de grandeur
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un petit nombre en notation scientifique",
        "partie": _P[3],
        "enonce": r"Quelle est la notation scientifique de $0{,}000\,49$ ?",
        "choix": [
            r"$4{,}9 \times 10^{-4}$",
            r"$49 \times 10^{-5}$",
            r"$4{,}9 \times 10^{4}$",
            r"$4{,}9 \times 10^{-3}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le premier facteur** : il doit être compris entre $1$ et $10$ ; on place la virgule après le premier chiffre non nul : $4{,}9$ (figure).
2. **Compter les rangs** : pour passer de $0{,}000\,49$ à $4{,}9$, la virgule avance de $4$ rangs vers la droite.
3. **L'exposant** : le nombre est inférieur à $1$, l'exposant est négatif : $0{,}000\,49 = 4{,}9 \times 10^{-4}$.

::: resultat
$0{,}000\,49 = 4{,}9 \times 10^{-4}$.
:::

::: attention Erreur fréquente
Proposer $49 \times 10^{-5}$ : l'égalité est juste, mais $49$ n'est pas compris entre $1$ et $10$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un produit en notation scientifique",
        "partie": _P[3],
        "enonce": r"On calcule $G = 9 \times 10^{5} \times 6 \times 10^{-8}$ et on écrit le résultat en notation scientifique $5{,}4 \times 10^{n}$. Donner l'entier $n$.",
        "nature": "nombre",
        "reponses": ["-2"],
        "acceptees": ["-2"],
        "refusees": ["-3", "-40", "13"],
        "unite": "",
        "placeholder": "un nombre entier",
        "explication": r"""1. **Regrouper** : les nombres ensemble, $9 \times 6 = 54$ ; les puissances de $10$ ensemble, $10^{5} \times 10^{-8} = 10^{-3}$ (figure).
2. **Le résultat brut** : $G = 54 \times 10^{-3}$, mais $54$ n'est pas compris entre $1$ et $10$.
3. **Corriger le premier facteur** : $54 = 5{,}4 \times 10^{1}$, donc $G = 5{,}4 \times 10^{1} \times 10^{-3} = 5{,}4 \times 10^{-2}$.

::: resultat
$n = -2$ : $G = 5{,}4 \times 10^{-2}$.
:::

::: attention Erreur fréquente
Répondre $-3$ : on a oublié de corriger $54 \times 10^{-3}$, qui n'est pas une notation scientifique.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des nombres en notation scientifique",
        "partie": _P[3],
        "enonce": r"Ranger ces nombres du plus petit au plus grand.",
        "etapes": [
            r"$7{,}5 \times 10^{-4}$",
            r"$9{,}6 \times 10^{-3}$",
            r"$8{,}1 \times 10^{-2}$",
            r"$2{,}3 \times 10^{-1}$",
        ],
        "explication": r"""1. **Comparer d'abord les exposants** : ils valent $-4$, $-3$, $-2$ et $-1$, tous différents (figure).
2. **Ranger les exposants** : $-4 < -3 < -2 < -1$ ; le plus petit exposant donne le plus petit nombre.
3. **Contrôler en écriture décimale** : $0{,}000\,75 < 0{,}009\,6 < 0{,}081 < 0{,}23$.

::: resultat
$7{,}5 \times 10^{-4} < 9{,}6 \times 10^{-3} < 8{,}1 \times 10^{-2} < 2{,}3 \times 10^{-1}$.
:::

::: attention Erreur fréquente
Ranger selon les premiers facteurs ($2{,}3 < 7{,}5 < 8{,}1 < 9{,}6$) : en notation scientifique, l'exposant décide d'abord.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L'ordre de grandeur d'une masse",
        "partie": _P[4],
        "enonce": r"Un éléphant d'Afrique a une masse d'environ $6 \times 10^{3}$ kg. Quel est l'ordre de grandeur de cette masse ?",
        "choix": [
            r"$10^{4}$ kg",
            r"$10^{3}$ kg",
            r"$10^{6}$ kg",
            r"$10^{18}$ kg",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : pour $a \times 10^{n}$ en notation scientifique, l'ordre de grandeur est $10^{n}$ si $a < 5$ et $10^{n + 1}$ si $a \geq 5$ (figure).
2. **Appliquer** : ici $a = 6$ et $n = 3$ ; comme $6 \geq 5$, l'ordre de grandeur est $10^{3 + 1} = 10^{4}$.
3. **Contrôler** : $6\,000$ est plus proche de $10\,000$ (écart $4\,000$) que de $1\,000$ (écart $5\,000$).

::: resultat
L'ordre de grandeur de la masse de l'éléphant est $10^{4}$ kg.
:::

::: attention Erreur fréquente
Garder seulement l'exposant ($10^{3}$ kg) sans regarder le premier facteur : $6 \geq 5$, on passe à $10^{4}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer deux tailles",
        "partie": _P[4],
        "enonce": r"Une coccinelle mesure $8$ mm et un immeuble mesure $20$ m de haut. Cocher les affirmations vraies.",
        "choix": [
            r"L'ordre de grandeur de la longueur de la coccinelle est $10^{-2}$ m.",
            r"L'ordre de grandeur de la longueur de la coccinelle est $10^{-3}$ m.",
            r"L'ordre de grandeur de la hauteur de l'immeuble est $10^{1}$ m.",
            r"L'immeuble est environ $10^{3}$ fois plus haut que la coccinelle.",
            r"L'immeuble est environ $10^{-1}$ fois plus haut que la coccinelle.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les ordres de grandeur** : $8$ mm $= 8 \times 10^{-3}$ m et $8 \geq 5$, donc $10^{-2}$ m ; $20$ m $= 2 \times 10^{1}$ m et $2 < 5$, donc $10^{1}$ m (figure).
2. **Comparer en divisant** : $\dfrac{10^{1}}{10^{-2}} = 10^{1 - (-2)} = 10^{3}$ ; l'immeuble est environ $1\,000$ fois plus haut.
3. **Contrôler** : $20 \div 0{,}008 = 2\,500$, de l'ordre de $10^{3}$ ; écrire $10^{-1}$ reviendrait à dire que l'immeuble est plus petit.

::: resultat
Vraies : l'ordre de grandeur de la coccinelle est $10^{-2}$ m ; celui de l'immeuble est $10^{1}$ m ; l'immeuble est environ $10^{3}$ fois plus haut que la coccinelle.
:::

::: attention Erreur fréquente
Additionner les exposants ($1 + (-2) = -1$) pour comparer : on divise les ordres de grandeur, donc on soustrait.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Puissances d'un nombre relatif",
        "intro": "Calculer une puissance d'un nombre relatif, trouver son signe, respecter les priorités et comprendre l'exposant négatif.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Puissances de 10 et préfixes",
        "intro": "Appliquer les règles de calcul sur les puissances de 10, puis convertir avec les préfixes de nano à giga.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Notation scientifique et ordres de grandeur",
        "intro": "Écrire, ranger et multiplier en notation scientifique, puis utiliser les ordres de grandeur pour comparer des tailles.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
