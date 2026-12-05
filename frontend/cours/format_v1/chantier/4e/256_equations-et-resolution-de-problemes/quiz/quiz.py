# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Équations et résolution de problèmes » (4e, notion 256).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les quatre sections du cours ; quiz _P[0:2] (solution, règles de la balance), _P[2:3] (résoudre),
_P[3:4] (mettre un problème en équation).
Données différentes du cours, des exercices et de la fiche : 5x + 2 = 3x − 6 ; x² = 4x + 12 (6 et −2) ;
x − 9 = −4, −6x = 42, x/4 = −3, x + 11 = 2 ; balance 4x + 6 = x + 21 ; 2x − 7 = 9 ; 9x − 4 = 5x + 16 ;
5(x − 4) = 5x − 20 ; 3(2x − 1) = 4(x + 2) + 1 ; 9 − 4x = 2x − 15 ; 0,3x + 1,5 = 0,1x + 2,7 ; 3x + 8 = 50 ;
rectangle de périmètre 72 cm ; ruban de 130 cm ; quadruple de x augmenté de 9 ; théâtre (30 personnes, 12 € et 7 €,
300 €).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_256", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 256,
    "titre": "Équations et résolution de problèmes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solution et règles de la balance
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver la solution",
        "partie": _P[0],
        "enonce": r"Parmi ces nombres, lequel est solution de l'équation $5x + 2 = 3x - 6$ ?",
        "choix": [
            r"$-4$",
            r"$4$",
            r"$-2$",
            r"$0$",
        ],
        "bonne": 0,
        "explication": r"""1. **Calculer le membre de gauche** pour chaque nombre : pour $-4$, $5 \times (-4) + 2 = -20 + 2 = -18$ (figure).
2. **Calculer le membre de droite, séparément** : pour $-4$, $3 \times (-4) - 6 = -12 - 6 = -18$.
3. **Comparer** : seul $-4$ donne deux membres égaux ; pour $4$, on trouve $22$ et $6$ ; pour $-2$, $-8$ et $-12$ ; pour $0$, $2$ et $-6$.

::: resultat
$-4$ est solution de $5x + 2 = 3x - 6$.
:::

::: attention Erreur fréquente
Oublier les parenthèses autour de $-4$ et calculer $5 \times 4 + 2 = 22$ : un nombre négatif se remplace toujours entre parenthèses.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tester une équation avec un carré",
        "partie": _P[0],
        "enonce": r"Le nombre $6$ est solution de l'équation $x^2 = 4x + 12$.",
        "reponse": True,
        "explication": r"""1. **Membre de gauche** : $6^2 = 6 \times 6 = 36$ (figure).
2. **Membre de droite, séparément** : $4 \times 6 + 12 = 24 + 12 = 36$.
3. **Comparer** : les deux membres valent $36$, donc $6$ est solution. L'affirmation est vraie ; $-2$ est aussi solution, car $(-2)^2 = 4$ et $4 \times (-2) + 12 = 4$.

::: resultat
Vrai : pour $x = 6$, les deux membres valent $36$.
:::

::: attention Erreur fréquente
Calculer $6^2$ comme $6 \times 2 = 12$ : $6^2$ signifie $6 \times 6$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une seule opération",
        "partie": _P[1],
        "enonce": r"Associer chaque équation à l'opération à faire sur ses deux membres pour trouver $x$.",
        "gauche": [
            r"$x - 9 = -4$",
            r"$-6x = 42$",
            r"$\dfrac{x}{4} = -3$",
            r"$x + 11 = 2$",
        ],
        "droite": [r"ajouter $9$", r"diviser par $-6$", r"multiplier par $4$", r"soustraire $11$"],
        "explication": r"""1. **Une soustraction ou une addition à défaire** : $x - 9 = -4$ donne $x = -4 + 9 = 5$ ; $x + 11 = 2$ donne $x = 2 - 11 = -9$ (figure).
2. **Un produit à défaire** : $-6x = 42$ donne $x = 42 \div (-6) = -7$, en divisant par le coefficient, signe compris.
3. **Un quotient à défaire** : $\dfrac{x}{4} = -3$ donne $x = -3 \times 4 = -12$.

::: resultat
$x - 9 = -4$ : ajouter $9$ ; $-6x = 42$ : diviser par $-6$ ; $\dfrac{x}{4} = -3$ : multiplier par $4$ ; $x + 11 = 2$ : soustraire $11$.
:::

::: attention Erreur fréquente
Diviser $-6x = 42$ par $6$ au lieu de $-6$ : on trouverait $-x = 7$, et non la valeur de $x$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse d'une boîte",
        "partie": _P[1],
        "enonce": r"La balance est en équilibre : à gauche, $4$ boîtes de masse $x$ g et une masse de $6$ g ; à droite, $1$ boîte et une masse de $21$ g. Quelle est la masse d'une boîte, en grammes ?",
        "figure": "a4",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5", "5,0"],
        "refusees": ["15", "9"],
        "unite": "g",
        "placeholder": "une masse en grammes",
        "explication": r"""1. **Enlever une boîte sur chaque plateau** : $4x + 6 = x + 21$ devient $3x + 6 = 21$ (figure).
2. **Enlever $6$ g sur chaque plateau** : il reste $3x = 15$.
3. **Garder le tiers de chaque plateau** : $x = 15 \div 3 = 5$ ; vérification : $4 \times 5 + 6 = 26$ et $5 + 21 = 26$.

::: resultat
Une boîte pèse $5$ g.
:::

::: attention Erreur fréquente
S'arrêter à $3x = 15$ et répondre $15$ : c'est la masse de trois boîtes, il faut encore diviser par $3$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les mêmes solutions",
        "partie": _P[1],
        "enonce": r"On part de l'équation $2x - 7 = 9$. Cocher les équations qui ont les mêmes solutions qu'elle.",
        "choix": [
            r"$2x = 16$",
            r"$4x - 14 = 18$",
            r"$2x = 2$",
            r"$2x - 7 + 3x = 9 + 3x$",
            r"$0 \times (2x - 7) = 0 \times 9$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Ajouter ou soustraire** : ajouter $7$ aux deux membres donne $2x = 16$ (et non $2x = 2$) ; ajouter $3x$ aux deux membres est aussi permis (figure).
2. **Multiplier par un nombre non nul** : multiplier les deux membres par $2$ donne $4x - 14 = 18$, qui a la même solution $x = 8$.
3. **Jamais par $0$** : multiplier par $0$ donne $0 = 0$, vrai pour tous les nombres ; les solutions ont changé.

::: resultat
Vraies : $2x = 16$ ; $4x - 14 = 18$ ; $2x - 7 + 3x = 9 + 3x$.
:::

::: attention Erreur fréquente
Soustraire $7$ au lieu de l'ajouter ($2x = 2$) : pour faire disparaître $-7$, on ajoute $7$ aux deux membres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : résoudre une équation du premier degré
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'inconnue des deux côtés",
        "partie": _P[2],
        "enonce": r"Résoudre l'équation $9x - 4 = 5x + 16$.",
        "choix": [
            r"$x = 5$",
            r"$x = 3$",
            r"$x = 20$",
            r"$x = \dfrac{6}{7}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Regrouper les $x$** : on soustrait $5x$ aux deux membres, d'où $4x - 4 = 16$ (figure).
2. **Isoler et diviser** : on ajoute $4$, d'où $4x = 20$, puis on divise par $4$ : $x = 5$.
3. **Vérifier** : $9 \times 5 - 4 = 41$ et $5 \times 5 + 16 = 41$.

::: resultat
La solution est $x = 5$.
:::

::: attention Erreur fréquente
Soustraire $4$ au lieu de l'ajouter : $4x = 16 - 4 = 12$ donnerait $x = 3$, et la vérification échoue ($23 \neq 31$).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Quand les x disparaissent",
        "partie": _P[2],
        "enonce": r"L'équation $5(x - 4) = 5x - 20$ n'a aucune solution.",
        "reponse": False,
        "explication": r"""1. **Développer** : $5(x - 4) = 5x - 20$, l'équation devient $5x - 20 = 5x - 20$ (figure).
2. **Soustraire $5x$ aux deux membres** : il reste $-20 = -20$.
3. **Lire l'égalité obtenue** : elle est toujours vraie, donc tous les nombres sont solutions. L'affirmation est fausse.

::: resultat
Faux : tous les nombres sont solutions de $5(x - 4) = 5x - 20$.
:::

::: attention Erreur fréquente
Conclure « aucune solution » dès que les $x$ disparaissent : il faut regarder si l'égalité restante est vraie ou fausse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Avec des parenthèses",
        "partie": _P[2],
        "enonce": r"Résoudre l'équation $3(2x - 1) = 4(x + 2) + 1$. Quelle est sa solution ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6", "6,0"],
        "refusees": ["5", "3", "12"],
        "unite": "",
        "placeholder": "la valeur de x",
        "explication": r"""1. **Développer chaque membre** : $3(2x - 1) = 6x - 3$ et $4(x + 2) + 1 = 4x + 8 + 1 = 4x + 9$ (figure).
2. **Résoudre** $6x - 3 = 4x + 9$ : on soustrait $4x$, on ajoute $3$ : $2x = 12$, puis $x = 6$.
3. **Vérifier** : $3 \times (12 - 1) = 33$ et $4 \times (6 + 2) + 1 = 33$.

::: resultat
La solution est $x = 6$.
:::

::: attention Erreur fréquente
Ne multiplier que le premier terme de la parenthèse ($6x - 1$ ou $4x + 2$) : le facteur multiplie chaque terme.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un coefficient négatif",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de la résolution de $9 - 4x = 2x - 15$.",
        "etapes": [
            r"Ajouter $4x$ aux deux membres : $9 = 6x - 15$",
            r"Ajouter $15$ aux deux membres : $24 = 6x$",
            r"Diviser les deux membres par $6$ : $x = 4$",
            r"Vérifier : $9 - 4 \times 4 = -7$ et $2 \times 4 - 15 = -7$",
        ],
        "explication": r"""1. **Regrouper les $x$ du côté où le coefficient reste positif** : ajouter $4x$ donne $9 = 6x - 15$ (figure).
2. **Isoler le terme en $x$** : ajouter $15$ donne $24 = 6x$, puis diviser par $6$ donne $x = 4$.
3. **Vérifier dans l'équation de départ** : $9 - 16 = -7$ et $8 - 15 = -7$.

::: resultat
Ordre : ajouter $4x$ ; ajouter $15$ ; diviser par $6$ ; vérifier. La solution est $4$.
:::

::: attention Erreur fréquente
Diviser avant d'avoir isolé le terme en $x$ : on divise seulement quand il reste « nombre $\times\, x$ = nombre ».
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des coefficients décimaux",
        "partie": _P[2],
        "enonce": r"On veut résoudre $0{,}3x + 1{,}5 = 0{,}1x + 2{,}7$. Cocher les affirmations vraies.",
        "choix": [
            r"En multipliant les deux membres par $10$, on obtient $3x + 1{,}5 = x + 2{,}7$.",
            r"En multipliant les deux membres par $10$, on obtient $3x + 15 = x + 27$.",
            r"La solution est $0{,}6$.",
            r"La solution est $6$.",
            r"Pour $x = 6$, chaque membre vaut $3{,}3$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Supprimer les virgules** : on multiplie chaque terme des deux membres par $10$, d'où $3x + 15 = x + 27$ (figure).
2. **Résoudre** : on soustrait $x$ et $15$ : $2x = 12$, puis $x = 6$.
3. **Vérifier dans l'équation de départ** : $0{,}3 \times 6 + 1{,}5 = 3{,}3$ et $0{,}1 \times 6 + 2{,}7 = 3{,}3$.

::: resultat
Vraies : on obtient $3x + 15 = x + 27$ ; la solution est $6$ ; pour $x = 6$, chaque membre vaut $3{,}3$.
:::

::: attention Erreur fréquente
Ne multiplier que les termes en $x$ par $10$ : chaque terme des deux membres doit être multiplié, les nombres aussi.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mettre un problème en équation
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire une phrase",
        "partie": _P[3],
        "enonce": r"En ajoutant $8$ au triple de $x$, on trouve $50$. Quelle équation traduit cette phrase ?",
        "choix": [
            r"$3x + 8 = 50$",
            r"$3(x + 8) = 50$",
            r"$3x = 50 + 8$",
            r"$x + 8 = 3 \times 50$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le triple de $x$** : $3x$ (figure).
2. **Ajouter $8$ à ce triple** : $3x + 8$ ; on multiplie d'abord, puis on ajoute.
3. **Écrire l'égalité** : $3x + 8 = 50$ ; elle donne $3x = 42$, puis $x = 14$ ; contrôle : $3 \times 14 + 8 = 50$.

::: resultat
L'équation est $3x + 8 = 50$ (sa solution est $14$).
:::

::: attention Erreur fréquente
Écrire $3(x + 8)$, qui est le triple de « $x + 8$ » : ici, on ajoute $8$ après avoir triplé.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le périmètre d'un rectangle",
        "partie": _P[3],
        "enonce": r"Un rectangle a une largeur de $x$ cm, une longueur égale au double de sa largeur et un périmètre de $72$ cm. L'équation qui traduit ce problème est $x + 2x = 72$.",
        "reponse": False,
        "explication": r"""1. **Exprimer les côtés** : largeur $x$, longueur $2x$ (figure).
2. **Le périmètre fait le tour** : $x + 2x + x + 2x = 6x$, d'où l'équation $6x = 72$, et non $x + 2x = 72$, qui ne compte que la moitié du tour. L'affirmation est fausse.
3. **Résoudre et vérifier** : $x = 12$ ; largeur $12$ cm, longueur $24$ cm, et $2 \times (12 + 24) = 72$.

::: resultat
Faux : l'équation est $2(x + 2x) = 72$, soit $6x = 72$ ; la largeur mesure $12$ cm.
:::

::: attention Erreur fréquente
N'additionner que deux côtés : $x + 2x$ est le demi-périmètre ; le périmètre compte les quatre côtés.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un ruban en trois morceaux",
        "partie": _P[3],
        "enonce": r"Un ruban de $130$ cm est coupé en trois morceaux. Le deuxième mesure $10$ cm de plus que le premier, et le troisième mesure le double du deuxième. Quelle est la longueur du premier morceau, en cm ?",
        "nature": "nombre",
        "reponses": ["25"],
        "acceptees": ["25", "25,0"],
        "refusees": ["30", "100"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Choisir l'inconnue et exprimer les morceaux** : soit $x$ la longueur du premier morceau ; le deuxième mesure $x + 10$ et le troisième $2(x + 10)$ (figure).
2. **Écrire et résoudre l'équation** : $x + (x + 10) + 2(x + 10) = 130$, soit $4x + 30 = 130$, puis $4x = 100$ et $x = 25$.
3. **Vérifier et conclure** : $25 + 35 + 70 = 130$ ; le premier morceau mesure $25$ cm.

::: resultat
Le premier morceau mesure $25$ cm (puis $35$ cm et $70$ cm).
:::

::: attention Erreur fréquente
Prendre « le double du premier » ($2x$) au lieu du double du deuxième : on écrirait $4x + 10 = 130$ et on trouverait $30$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Traduire en expressions",
        "partie": _P[3],
        "enonce": r"Associer chaque phrase à l'expression qui la traduit.",
        "gauche": [
            r"le quadruple de $x$, augmenté de $9$",
            r"le quadruple de la somme de $x$ et de $9$",
            r"$13$ de moins que $x$",
            r"ce qui reste de $60$ billes après en avoir donné $x$",
        ],
        "droite": [r"$4x + 9$", r"$4(x + 9)$", r"$x - 13$", r"$60 - x$"],
        "explication": r"""1. **Repérer la dernière opération** : « le quadruple de $x$, augmenté de $9$ » finit par une addition, $4x + 9$ ; « le quadruple de la somme » finit par une multiplication, $4(x + 9)$ (figure).
2. **Le sens de la soustraction** : « $13$ de moins que $x$ » part de $x$ : $x - 13$ ; « ce qui reste de $60$ » part de $60$ : $60 - x$.
3. **Contrôler avec $x = 20$** : $89$ ; $116$ ; $7$ ; $40$, des valeurs bien différentes.

::: resultat
$4x + 9$ ; $4(x + 9)$ ; $x - 13$ ; $60 - x$, dans l'ordre des phrases.
:::

::: attention Erreur fréquente
Écrire $13 - x$ pour « $13$ de moins que $x$ » : on enlève $13$ au nombre $x$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les places de théâtre",
        "partie": _P[3],
        "enonce": r"Un groupe de $30$ personnes va au théâtre. Une place adulte coûte $12$ € et une place enfant $7$ € ; le groupe paie $300$ € en tout. On note $x$ le nombre d'adultes. Cocher les affirmations vraies.",
        "choix": [
            r"Le nombre d'enfants est $30 - x$.",
            r"L'équation $12x + 7(30 - x) = 300$ se réduit en $5x + 210 = 300$.",
            r"L'équation du problème est $12x + 7x = 300$.",
            r"Il y a $18$ enfants dans le groupe.",
            r"Si le groupe avait payé $302$ €, ce problème n'aurait eu aucune solution.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Exprimer les quantités** : $x$ adultes, donc $30 - x$ enfants ; prix payé : $12x + 7(30 - x)$ euros (figure).
2. **Résoudre** : $12x + 210 - 7x = 300$, soit $5x + 210 = 300$, puis $5x = 90$ et $x = 18$ : $18$ adultes et $12$ enfants ; contrôle : $216 + 84 = 300$.
3. **Une solution doit avoir un sens** : avec $302$ €, on aurait $5x = 92$, soit $x = 18{,}4$ adultes ; ce n'est pas un entier, le problème n'a pas de solution.

::: resultat
Vraies : il y a $30 - x$ enfants ; l'équation se réduit en $5x + 210 = 300$ ; avec $302$ €, aucune solution.
:::

::: attention Erreur fréquente
Écrire $7x$ pour le prix des enfants : $x$ compte les adultes, les enfants sont $30 - x$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solutions et règles de la balance",
        "intro": "Tester si un nombre est solution, choisir la bonne opération sur les deux membres et lire une balance.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Résoudre une équation",
        "intro": "Résoudre une équation du premier degré, avec des parenthèses, un coefficient négatif ou des décimaux, et reconnaître les cas particuliers.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Mettre un problème en équation",
        "intro": "Traduire des phrases, choisir l'inconnue, écrire l'équation d'un problème, la résoudre et vérifier que la solution a un sens.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
