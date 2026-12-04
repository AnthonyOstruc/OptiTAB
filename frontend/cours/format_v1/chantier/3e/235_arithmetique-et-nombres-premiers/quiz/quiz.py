# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Arithmétique et nombres premiers » (3e, notion 235).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (diviseurs, nombres premiers), _P[2:4] (décomposition,
fractions irréductibles), _P[4:5] (partages et rencontres).
Données différentes du cours, des exercices et de la fiche : 158 ÷ 11 ; 117 ; diviseurs de 54 ; 161, 209, 221, 323 ;
89, 133, 203 ; 1 100 ; 65/132 ; 306/374 ; 1 518 ; N = 2² × 3 × 7² ; phares de 16 s et 20 s ; 46 crayons et 69 gommes ;
114 tulipes et 190 jonquilles ; navettes de 27 min et 45 min ; A = 2⁴ × 3² × 5 et B = 2³ × 3 × 5² × 7.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_235", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 235,
    "titre": "Arithmétique et nombres premiers",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : diviseurs et nombres premiers
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La division euclidienne",
        "partie": _P[0],
        "enonce": r"Quelle égalité traduit la division euclidienne de $158$ par $11$ ?",
        "choix": [r"$158 = 11 \times 14 + 4$", r"$158 = 11 \times 13 + 15$", r"$158 = 11 \times 15 - 7$", r"$158 = 12 \times 13 + 2$"],
        "bonne": 0,
        "explication": r"""1. **La forme attendue** : $158 = 11 \times q + r$, avec un reste entier $r$ tel que $0 \le r < 11$ (figure).
2. **Chercher $q$** : $11 \times 14 = 154 \le 158 < 165 = 11 \times 15$, donc $q = 14$ et $r = 158 - 154 = 4$.
3. **Écarter les autres** : un reste de $15$ dépasse $11$ ; on n'écrit pas de soustraction ; $12 \times 13$ ne fait pas apparaître le diviseur $11$.

::: resultat
$158 = 11 \times 14 + 4$ : le quotient est $14$, le reste $4$.
:::

::: attention Erreur fréquente
Accepter $158 = 11 \times 13 + 15$ : l'égalité est juste, mais le reste doit être strictement inférieur au diviseur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reconnaître un nombre premier",
        "partie": _P[1],
        "enonce": r"$117$ est un nombre premier.",
        "reponse": False,
        "explication": r"""1. **La somme des chiffres** : $1 + 1 + 7 = 9$, divisible par $3$ et par $9$ (figure).
2. **Écrire un produit** : $117 = 9 \times 13 = 3 \times 3 \times 13$ ; $117$ a d'autres diviseurs que $1$ et lui-même.
3. **Conclure** : $117$ n'est pas premier ; l'affirmation est fausse.

::: resultat
Faux : $117 = 3^2 \times 13$.
:::

::: attention Erreur fréquente
Croire qu'un nombre impair qui ne finit pas par $5$ est premier : il faut aussi tester $3$, $7$, $11$…
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lister les diviseurs",
        "partie": _P[0],
        "enonce": r"Combien le nombre $54$ a-t-il de diviseurs positifs ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["6", "4", "7"],
        "unite": "",
        "placeholder": "nombre de diviseurs",
        "explication": r"""1. **Chercher les paires** : $54 = 1 \times 54 = 2 \times 27 = 3 \times 18 = 6 \times 9$ (figure).
2. **Savoir s'arrêter** : $4$, $5$ et $7$ ne divisent pas $54$, et $8 \times 8 = 64 > 54$ : les paires se croisent, il n'y en a pas d'autre.
3. **Compter** : $1$, $2$, $3$, $6$, $9$, $18$, $27$, $54$, soit $8$ diviseurs.

::: resultat
$54$ a $8$ diviseurs : $1$, $2$, $3$, $6$, $9$, $18$, $27$ et $54$.
:::

::: attention Erreur fréquente
Oublier $1$ et $54$ (réponse $6$) ou compter les paires (réponse $4$) : chaque paire donne deux diviseurs.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des nombres qui semblent premiers",
        "partie": _P[1],
        "enonce": r"Associer chaque nombre à son écriture comme produit de deux nombres premiers.",
        "gauche": [r"$161$", r"$209$", r"$221$", r"$323$"],
        "droite": [r"$7 \times 23$", r"$11 \times 19$", r"$13 \times 17$", r"$17 \times 19$"],
        "explication": r"""1. **Les premiers tests** : $2$, $3$ et $5$ ne divisent aucun de ces quatre nombres ; on essaie $7$ : $161 = 7 \times 23$ (figure).
2. **Continuer** : $209 = 11 \times 19$ et $221 = 13 \times 17$.
3. **Contrôler** : $17 \times 19 = 323$ ; aucun de ces nombres n'est premier, même s'ils « en ont l'air ».

::: resultat
$161$ : $7 \times 23$ ; $209$ : $11 \times 19$ ; $221$ : $13 \times 17$ ; $323$ : $17 \times 19$.
:::

::: attention Erreur fréquente
Conclure trop vite qu'un nombre est premier : on teste les nombres premiers $p$ tant que $p \times p$ ne dépasse pas le nombre ($17 \times 17 = 289 \le 323$).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Prouver qu'un nombre est premier",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$89$ est un nombre premier.",
            r"$1$ est un nombre premier.",
            r"$133$ est un nombre premier.",
            r"$7$ est un diviseur de $203$.",
            r"Pour prouver que $89$ est premier, il suffit de tester $2$, $3$, $5$ et $7$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Le nombre $89$** : $2$, $3$, $5$ et $7$ ne le divisent pas, et $11 \times 11 = 121 > 89$ : on peut s'arrêter, $89$ est premier (vrai, vrai) (figure).
2. **Les pièges** : $1$ n'a qu'un seul diviseur, il n'est pas premier (faux) ; $133 = 7 \times 19$ n'est pas premier (faux).
3. **Un diviseur** : $203 = 7 \times 29$, donc $7$ divise $203$ (vrai).

::: resultat
Vraies : $89$ est premier ; $7$ divise $203$ ; pour $89$, tester $2$, $3$, $5$ et $7$ suffit.
:::

::: attention Erreur fréquente
Tester tous les nombres jusqu'à $89$ : on s'arrête dès que $p \times p$ dépasse le nombre ; ici $11 \times 11 = 121 > 89$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : décomposition et fractions irréductibles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Décomposer un entier",
        "partie": _P[2],
        "enonce": r"Quelle est la décomposition en produit de facteurs premiers de $1\,100$ ?",
        "choix": [r"$2^2 \times 5^2 \times 11$", r"$4 \times 25 \times 11$", r"$2^2 \times 5 \times 55$", r"$2^3 \times 5^2 \times 11$"],
        "bonne": 0,
        "explication": r"""1. **Diviser par $2$** : $1\,100 = 2 \times 550 = 2 \times 2 \times 275$, et $275$ est impair (figure).
2. **Diviser par $5$** : $275 = 5 \times 55 = 5 \times 5 \times 11$, et $11$ est premier.
3. **Regrouper et contrôler** : $1\,100 = 2^2 \times 5^2 \times 11$ ; $4 \times 25 \times 11 = 1\,100$.

::: resultat
$1\,100 = 2^2 \times 5^2 \times 11$.
:::

::: attention Erreur fréquente
S'arrêter à $4 \times 25 \times 11$ ou à $2^2 \times 5 \times 55$ : $4$, $25$ et $55$ ne sont pas premiers ; une décomposition ne contient que des nombres premiers.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reconnaître une fraction irréductible",
        "partie": _P[3],
        "enonce": r"La fraction $\dfrac{65}{132}$ est irréductible.",
        "reponse": True,
        "explication": r"""1. **Décomposer** : $65 = 5 \times 13$ et $132 = 2^2 \times 3 \times 11$ (figure).
2. **Comparer** : aucun facteur premier n'apparaît dans les deux décompositions.
3. **Conclure** : $1$ est le seul diviseur positif commun ; la fraction est irréductible, l'affirmation est vraie.

::: resultat
Vrai : $65 = 5 \times 13$ et $132 = 2^2 \times 3 \times 11$ n'ont aucun facteur premier commun.
:::

::: attention Erreur fréquente
Croire qu'une fraction n'est irréductible que si ses deux termes sont premiers : $65$ et $132$ ne sont pas premiers, mais ils n'ont aucun facteur commun.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Rendre une fraction irréductible",
        "partie": _P[3],
        "enonce": r"On écrit $\dfrac{306}{374}$ sous la forme irréductible $\dfrac{a}{b}$. Quelle est la valeur de $b$ ?",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["187", "22", "374"],
        "unite": "",
        "placeholder": "b = …",
        "explication": r"""1. **Décomposer** : $306 = 2 \times 153 = 2 \times 9 \times 17 = 2 \times 3^2 \times 17$ et $374 = 2 \times 187 = 2 \times 11 \times 17$ (figure).
2. **Simplifier par tous les facteurs communs** : $2$ et $17$ : $\dfrac{306}{374} = \dfrac{3^2}{11} = \dfrac{9}{11}$.
3. **Contrôler** : $9 = 3^2$ et $11$ n'ont aucun facteur commun ; donc $a = 9$ et $b = 11$.

::: resultat
$\dfrac{306}{374} = \dfrac{9}{11}$ : $b = 11$.
:::

::: attention Erreur fréquente
Simplifier seulement par $2$ ($\dfrac{153}{187}$) ou seulement par $17$ ($\dfrac{18}{22}$) : on simplifie par tous les facteurs premiers communs.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Décomposer pas à pas",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de la décomposition de $1\,518$ en produit de facteurs premiers.",
        "etapes": [
            r"$1\,518$ est pair : $1\,518 = 2 \times 759$.",
            r"$7 + 5 + 9 = 21$ est divisible par $3$ : $759 = 3 \times 253$.",
            r"$253$ n'est divisible ni par $3$, ni par $5$, ni par $7$ : on essaie $11$.",
            r"$253 = 11 \times 23$, et $23$ est premier.",
            r"$1\,518 = 2 \times 3 \times 11 \times 23$ ; contrôle : $6 \times 253 = 1\,518$.",
        ],
        "explication": r"""1. **Dans l'ordre des nombres premiers** : on divise par $2$, puis par $3$, $5$, $7$, $11$… tant que c'est possible (figure).
2. **Les critères** : $1\,518$ finit par $8$, il est pair ; la somme des chiffres de $759$ vaut $21$, divisible par $3$ ; $2 + 5 + 3 = 10$ ne l'est pas.
3. **Finir et contrôler** : $253 = 11 \times 23$ ; $1\,518 = 2 \times 3 \times 11 \times 23$, et $2 \times 3 \times 253 = 1\,518$.

::: resultat
Diviser par $2$ → par $3$ → tester $3$, $5$, $7$ → $253 = 11 \times 23$ → $1\,518 = 2 \times 3 \times 11 \times 23$.
:::

::: attention Erreur fréquente
Croire $253$ premier après avoir testé $2$, $3$, $5$ et $7$ : il faut continuer tant que $p \times p \le 253$ ($11 \times 11 = 121$).
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une décomposition",
        "partie": _P[2],
        "enonce": r"On donne $N = 2^2 \times 3 \times 7^2$. Cocher les affirmations vraies.",
        "choix": [
            r"$N = 588$",
            r"$14$ est un diviseur de $N$.",
            r"$9$ est un diviseur de $N$.",
            r"$N$ est un multiple de $147$.",
            r"La décomposition de $N$ en produit de facteurs premiers est $4 \times 3 \times 49$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Recomposer** : $N = 4 \times 3 \times 49 = 588$ (vrai) ; mais $4 \times 3 \times 49$ n'est pas une décomposition en facteurs premiers, car $4$ et $49$ ne sont pas premiers (faux) (figure).
2. **Un diviseur** utilise des facteurs de $N$, sans dépasser leurs exposants : $14 = 2 \times 7$ divise $N$ (vrai) ; $9 = 3^2$ demande deux facteurs $3$, et $N$ n'en a qu'un (faux).
3. **Un multiple** : $147 = 3 \times 7^2$ et $N = 2^2 \times 147$, donc $N$ est un multiple de $147$ (vrai).

::: resultat
Vraies : $N = 588$ ; $14$ est un diviseur de $N$ ; $N$ est un multiple de $147$.
:::

::: attention Erreur fréquente
Croire que $9$ divise $N$ parce que $3$ le divise : il faudrait $3^2$ dans la décomposition de $N$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : partages et rencontres
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux phares",
        "partie": _P[4],
        "enonce": r"Deux phares s'allument ensemble, puis le premier toutes les $16$ s et le second toutes les $20$ s. Au bout de combien de secondes se rallument-ils ensemble pour la première fois ?",
        "choix": [r"$80$ s", r"$320$ s", r"$4$ s", r"$36$ s"],
        "bonne": 0,
        "explication": r"""1. **Un multiple commun** : les phares se rallument ensemble au bout d'un multiple commun de $16$ et de $20$ ; on cherche le plus petit (figure).
2. **Décomposer** : $16 = 2^4$ et $20 = 2^2 \times 5$ ; tous les facteurs, avec le plus grand exposant : $2^4 \times 5 = 80$.
3. **Contrôler** : $80 = 16 \times 5 = 20 \times 4$ ; $16 \times 20 = 320$ est aussi un multiple commun, mais pas le premier.

::: resultat
Les phares se rallument ensemble au bout de $80$ s.
:::

::: attention Erreur fréquente
Répondre $4$ s, le plus grand diviseur commun : une rencontre de phénomènes qui se répètent se calcule avec un multiple commun.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des trousses identiques",
        "partie": _P[4],
        "enonce": r"Avec $46$ crayons et $69$ gommes, on peut préparer au plus $23$ trousses identiques, en utilisant tous les crayons et toutes les gommes.",
        "reponse": True,
        "explication": r"""1. **La condition** : le nombre de trousses doit diviser $46$ et $69$ (figure).
2. **Décomposer** : $46 = 2 \times 23$ et $69 = 3 \times 23$ ; le plus grand diviseur commun est $23$.
3. **Conclure** : $23$ trousses de $2$ crayons et $3$ gommes ; $2$ et $3$ n'ont aucun facteur commun, on ne peut pas faire mieux : l'affirmation est vraie.

::: resultat
Vrai : $23$ trousses, chacune de $2$ crayons et $3$ gommes.
:::

::: attention Erreur fréquente
Additionner les stocks ($46 + 69 = 115$ objets) et chercher les diviseurs de $115$ : le nombre de trousses doit diviser chaque stock séparément.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des massifs de fleurs",
        "partie": _P[4],
        "enonce": r"Un jardinier a $114$ bulbes de tulipes et $190$ bulbes de jonquilles. Il veut faire le plus grand nombre possible de massifs identiques, en plantant tous les bulbes. Combien de massifs fera-t-il ?",
        "nature": "nombre",
        "reponses": ["38"],
        "acceptees": ["38"],
        "refusees": ["2", "19", "570"],
        "unite": "",
        "placeholder": "nombre de massifs",
        "explication": r"""1. **Décomposer** : $114 = 2 \times 3 \times 19$ et $190 = 2 \times 5 \times 19$ (figure).
2. **Le plus grand diviseur commun** : les facteurs communs sont $2$ et $19$, soit $2 \times 19 = 38$ massifs.
3. **Composer et justifier** : chaque massif a $114 \div 38 = 3$ tulipes et $190 \div 38 = 5$ jonquilles ; $3$ et $5$ n'ont aucun facteur commun.

::: resultat
$38$ massifs, de $3$ tulipes et $5$ jonquilles chacun.
:::

::: attention Erreur fréquente
Ne garder qu'un des facteurs communs ($2$ ou $19$) : le plus grand diviseur commun est le produit de tous les facteurs premiers communs.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Deux navettes",
        "partie": _P[4],
        "enonce": r"Deux navettes partent ensemble d'un aéroport à 8 h 00. La navette A repart toutes les $27$ min, la navette B toutes les $45$ min. Ranger dans l'ordre les étapes pour trouver l'heure de leur prochain départ commun.",
        "etapes": [
            r"Décomposer : $27 = 3^3$ et $45 = 3^2 \times 5$.",
            r"Prendre tous les facteurs premiers, avec le plus grand exposant : $3^3$ et $5$.",
            r"Le plus petit multiple commun vaut $3^3 \times 5 = 135$.",
            r"Convertir : $135$ min $= 2$ h $15$ min.",
            r"Les deux navettes repartent ensemble à 10 h 15.",
        ],
        "explication": r"""1. **Un multiple commun** : la navette A part aux multiples de $27$ min, la B aux multiples de $45$ min (figure).
2. **Le plus petit** : $3^3 \times 5 = 135$ ; contrôle : $135 = 27 \times 5 = 45 \times 3$, et $5$ et $3$ n'ont aucun facteur commun.
3. **L'heure** : $135$ min $= 120 + 15$ min $= 2$ h $15$ min ; 8 h 00 + 2 h 15 min = 10 h 15.

::: resultat
Décomposer → tous les facteurs avec le plus grand exposant → $135$ min → $2$ h $15$ min → 10 h 15.
:::

::: attention Erreur fréquente
Ne garder que les facteurs communs ($3^2 = 9$ min) : c'est le plus grand diviseur commun ; pour une rencontre, on prend tous les facteurs, avec le plus grand exposant.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Diviseur et multiple communs",
        "partie": _P[4],
        "enonce": r"On donne $A = 2^4 \times 3^2 \times 5$ et $B = 2^3 \times 3 \times 5^2 \times 7$. Cocher les affirmations vraies.",
        "choix": [
            r"Le plus grand diviseur commun de $A$ et $B$ est $2^3 \times 3 \times 5$.",
            r"Le plus grand diviseur commun de $A$ et $B$ est $2^3 \times 3 \times 5 \times 7$.",
            r"Le plus petit multiple commun de $A$ et $B$ est $2^4 \times 3^2 \times 5^2 \times 7$.",
            r"Le plus petit multiple commun de $A$ et $B$ est $A \times B$.",
            r"La fraction $\dfrac{A}{B}$ s'écrit $\dfrac{2 \times 3}{5 \times 7}$ sous forme irréductible.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Diviseur commun** : facteurs communs $2$, $3$ et $5$, avec le plus petit exposant : $2^3 \times 3 \times 5$ (vrai) ; $7$ ne divise pas $A$ (faux) (figure).
2. **Multiple commun** : tous les facteurs, avec le plus grand exposant : $2^4 \times 3^2 \times 5^2 \times 7$ (vrai) ; $A \times B = 2^7 \times 3^3 \times 5^3 \times 7$ est un multiple commun, mais pas le plus petit (faux).
3. **La fraction** : on simplifie par $2^3 \times 3 \times 5$ : $\dfrac{A}{B} = \dfrac{2 \times 3}{5 \times 7} = \dfrac{6}{35}$ (vrai).

::: resultat
Vraies : le plus grand diviseur commun est $2^3 \times 3 \times 5$ ; le plus petit multiple commun est $2^4 \times 3^2 \times 5^2 \times 7$ ; $\dfrac{A}{B} = \dfrac{2 \times 3}{5 \times 7}$.
:::

::: attention Erreur fréquente
Confondre les exposants : plus petit exposant des facteurs communs pour le diviseur, plus grand exposant de tous les facteurs pour le multiple.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Diviseurs et nombres premiers",
        "intro": "Écrire une division euclidienne, lister les diviseurs d'un entier et prouver qu'un nombre est premier ou non.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Décomposition et fractions irréductibles",
        "intro": "Décomposer un entier en produit de facteurs premiers, lire ses diviseurs et rendre une fraction irréductible.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Partages et rencontres",
        "intro": "Choisir entre plus grand diviseur commun et plus petit multiple commun, le calculer avec les décompositions et justifier.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
