# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Dénombrement » (MPSI, notion 473).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (numérotation des entiers pairs, diagramme de deux ensembles, couples de deux dés,
cardinaux d'applications et de parties, principe des tiroirs ; quatre étapes de choix, parties et complémentaires,
comité en deux étapes, listes d'un même trio, vérifications chiffrées ; modèles de tirage, cornets de glace,
complémentaire de « au moins un 7 », paires classées par cas, recomptages justes ; épreuve : pairs et multiples de
3, applications dans {0, 1}, parties de somme paire, listes et parties, antécédents de A ↦ |A|, recomptages,
classement selon le plus grand élément, intersection forcée).
Vérifications : verif_quiz.py (tous les nombres recalculés par énumération complète avec itertools, et par les
formules).
Parties = sections I à IV du cours (cours_474.txt) ; quiz _P[0:2], _P[2:3], _P[3:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_473", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 473,
    "titre": "Dénombrement",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : cardinaux, applications et parties
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter, c'est numéroter",
        "partie": _P[0],
        "enonce": r"Combien y a-t-il d'entiers pairs $k$ tels que $18 \le k \le 96$ ?",
        "choix": [r"$40$", r"$39$", r"$78$", r"$79$"],
        "bonne": 0,
        "explication": r"""1. **Écrire les entiers pairs** : $k = 2j$, et $18 \le 2j \le 96$ équivaut à $9 \le j \le 48$.
2. **Numéroter** : $k \mapsto \frac{k}{2} - 8$ est une bijection de l'ensemble cherché sur $\{1, \dots, 40\}$ ; $18$ reçoit le numéro $1$ et $96$ le numéro $40$ (figure).
3. **Compter les $j$** : de $9$ à $48$ inclus, il y a $48 - 9 + 1 = 40$ entiers.

::: resultat
Il y a $40$ entiers pairs entre $18$ et $96$ inclus.
:::

::: attention Erreur fréquente
Calculer $\frac{96 - 18}{2} = 39$ : on compte les intervalles entre deux pairs consécutifs, pas les pairs eux-mêmes ; il manque le premier.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Cardinal d'une réunion",
        "partie": _P[0],
        "enonce": r"Si $A$ et $B$ sont deux ensembles finis avec $|A| = 12$, $|B| = 9$ et $|A \cup B| = 17$, alors $|A \cap B| = 4$.",
        "reponse": True,
        "explication": r"""1. **La formule** : $|A \cup B| = |A| + |B| - |A \cap B|$, pour deux ensembles finis quelconques.
2. **Isoler l'intersection** : $|A \cap B| = |A| + |B| - |A \cup B| = 12 + 9 - 17 = 4$.
3. **Les trois zones** : $A$ seul contient $12 - 4 = 8$ éléments, $B$ seul $9 - 4 = 5$, et $8 + 4 + 5 = 17$ (figure).

::: resultat
Vrai : $|A \cap B| = 12 + 9 - 17 = 4$.
:::

::: attention Erreur fréquente
Écrire $|A \cup B| = |A| + |B|$ sans vérifier que $A$ et $B$ sont disjoints : on trouverait $21$, et les $4$ éléments communs seraient comptés deux fois.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Produit cartésien et réunion",
        "partie": _P[0],
        "enonce": r"On lance deux dés à six faces et l'on note le couple $(a, b)$ des résultats. Combien de couples contiennent au moins un $6$ ou ont une somme égale à $7$ ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["17", "13", "11"],
        "tolerance": 0,
        "placeholder": "nombre",
        "explication": r"""1. **Au moins un $6$** : on passe au complémentaire dans $\{1, \dots, 6\}^2$, qui a $36$ éléments ; sans aucun $6$, il reste $5^2 = 25$ couples, d'où $|A| = 36 - 25 = 11$.
2. **Somme $7$ et intersection** : $B = \{(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)\}$, donc $|B| = 6$, et $A \cap B = \{(1, 6), (6, 1)\}$ (figure).
3. **Réunion** : $|A \cup B| = 11 + 6 - 2 = 15$.

::: resultat
$15$ couples contiennent au moins un $6$ ou ont une somme égale à $7$.
:::

::: attention Erreur fréquente
Compter « au moins un $6$ » par $6 + 6 = 12$ : le couple $(6, 6)$ serait compté deux fois.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Applications et parties",
        "partie": _P[1],
        "enonce": r"Soient $E$ et $F$ deux ensembles avec $|E| = 3$ et $|F| = 6$. Associer chaque ensemble à son cardinal.",
        "gauche": [
            r"les applications de $E$ dans $F$",
            r"les applications de $F$ dans $E$",
            r"les injections de $E$ dans $F$",
            r"les parties de $F$",
        ],
        "droite": [r"$216$", r"$729$", r"$120$", r"$64$"],
        "explication": r"""1. **Applications** : on choisit l'image de chaque élément de l'ensemble de départ : $6^3 = 216$ applications de $E$ dans $F$, et $3^6 = 729$ de $F$ dans $E$.
2. **Injections** : les images des trois éléments de $E$ doivent être distinctes : $6$, puis $5$, puis $4$ possibilités, soit $6 \times 5 \times 4 = 120$ (figure).
3. **Parties** : pour chacun des $6$ éléments de $F$, on décide s'il est dans la partie ou non : $2^6 = 64$.

::: resultat
$E$ dans $F$ : $216$ ; $F$ dans $E$ : $729$ ; injections de $E$ dans $F$ : $120$ ; parties de $F$ : $64$.
:::

::: attention Erreur fréquente
Écrire $3^6$ pour les applications de $E$ dans $F$ : l'exposant est le cardinal de l'ensemble de **départ**.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cardinaux et applications",
        "partie": _P[1],
        "enonce": r"Soient $E$ et $F$ deux ensembles finis et $f : E \to F$ une application. Cocher les affirmations vraies.",
        "choix": [
            r"Si $|E| = |F|$ et si $f$ est surjective, alors $f$ est injective.",
            r"Si $f$ est injective, alors $|E| \le |F|$.",
            r"Si $|E| \le |F|$, alors $f$ est injective.",
            r"Si $|E| = 10$ et $|F| = 3$, alors un élément de $F$ a au moins $4$ antécédents.",
            r"Si chaque élément de $F$ a exactement $3$ antécédents et si $|E| = 21$, alors $|F| = 6$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les théorèmes** : entre deux ensembles finis de même cardinal, surjective équivaut à injective ; une injection donne $|E| = |f(E)| \le |F|$.
2. **Tiroirs et bergers** : si chacun des $3$ éléments de $F$ avait au plus $3$ antécédents, $E$ aurait au plus $9$ éléments, or $|E| = 10$ (figure) ; avec exactement $3$ antécédents chacun, $|E| = 3\,|F|$, donc $|F| = 7$, et non $6$.
3. **Réciproque fausse** : une application constante de $\{1, 2\}$ dans $\{1, 2, 3\}$ n'est pas injective, bien que $2 \le 3$.

::: resultat
Justes : même cardinal et surjective entraînent injective ; injective entraîne $|E| \le |F|$ ; $10$ éléments pour $3$ images donnent une image à au moins $4$ antécédents.
:::

::: attention Erreur fréquente
Lire le théorème à l'envers : $|E| \le |F|$ est une condition **nécessaire** pour qu'il existe une injection, pas une garantie que $f$ en soit une.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : listes et combinaisons
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Listes",
        "partie": _P[2],
        "enonce": r"Combien de mots de $4$ lettres (ayant un sens ou non) peut-on écrire avec les $7$ lettres A, B, C, D, E, F, G, une même lettre pouvant être répétée ?",
        "choix": [r"$2401$", r"$840$", r"$35$", r"$16\,384$"],
        "bonne": 0,
        "explication": r"""1. **Le modèle** : un mot est une liste de $4$ lettres ; l'ordre compte (AB n'est pas BA) et les répétitions sont permises.
2. **Principe multiplicatif** : $7$ choix pour la première lettre, puis $7$ pour chacune des trois suivantes (figure).
3. **Calcul** : $7^4 = 2401$.

::: resultat
On peut écrire $7^4 = 2401$ mots.
:::

::: attention Erreur fréquente
Interdire les répétitions ($7 \times 6 \times 5 \times 4 = 840$) ou inverser l'exposant ($4^7 = 16\,384$) : c'est la longueur du mot qui est en exposant.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Symétrie des coefficients binomiaux",
        "partie": _P[2],
        "enonce": r"Un ensemble à $12$ éléments a autant de parties à $3$ éléments que de parties à $9$ éléments.",
        "reponse": True,
        "explication": r"""1. **Une bijection** : l'application $A \mapsto E \setminus A$ envoie les parties à $3$ éléments sur les parties à $12 - 3 = 9$ éléments, et elle est sa propre réciproque (figure).
2. **Égalité des cardinaux** : deux ensembles finis en bijection ont le même cardinal, donc $\binom{12}{3} = \binom{12}{9}$.
3. **Calcul** : $\binom{12}{3} = \frac{12 \times 11 \times 10}{6} = 220$.

::: resultat
Vrai : il y en a $220$ de chaque sorte.
:::

::: attention Erreur fréquente
Croire qu'il y a plus de parties à $9$ éléments « parce que $9 \gt 3$ » : choisir les $3$ éléments gardés revient à choisir les $9$ écartés.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Parties et principe multiplicatif",
        "partie": _P[2],
        "enonce": r"Un comité de $4$ personnes est choisi dans un groupe de $7$ femmes et $5$ hommes. Combien de comités comptent exactement $2$ femmes ?",
        "nature": "nombre",
        "reponses": ["210"],
        "acceptees": ["210"],
        "refusees": ["495", "420", "31"],
        "tolerance": 0,
        "placeholder": "nombre",
        "explication": r"""1. **Le modèle** : un comité est une partie (ni ordre, ni répétition) ; avec exactement $2$ femmes, il compte aussi $2$ hommes.
2. **Par étapes** : je choisis les $2$ femmes parmi $7$ ($\binom{7}{2} = 21$ façons), puis les $2$ hommes parmi $5$ ($\binom{5}{2} = 10$ façons) ; chaque comité est obtenu une seule fois (figure).
3. **Multiplier** : $21 \times 10 = 210$.

::: resultat
$210$ comités comptent exactement $2$ femmes.
:::

::: attention Erreur fréquente
Additionner $21 + 10$ : les deux choix se font l'un **puis** l'autre, on multiplie.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Principe des bergers",
        "partie": _P[2],
        "enonce": r"Un club compte $11$ joueurs. Remettre dans l'ordre les étapes qui comptent les trios (groupes de $3$ joueurs, sans ordre) par le principe des bergers.",
        "etapes": [
            r"Compter les listes de $3$ joueurs distincts : $11 \times 10 \times 9 = 990.$",
            r"Associer à chaque liste $(a, b, c)$ le trio $\{a, b, c\}.$",
            r"Compter les listes qui donnent un même trio : ses rangements, au nombre de $3! = 6.$",
            r"Diviser (principe des bergers) : $\dfrac{990}{6} = 165.$",
        ],
        "explication": r"""1. **Compter un ensemble plus facile** : les listes d'éléments distincts se comptent par choix successifs, $11$, puis $10$, puis $9$.
2. **Regrouper selon le trio** : l'application « liste $\mapsto$ ensemble de ses éléments » arrive dans l'ensemble des trios, et chaque trio a exactement $3! = 6$ antécédents (figure).
3. **Diviser** : $990 = 6 \times (\text{nombre de trios})$, d'où $165 = \binom{11}{3}$.

::: resultat
Listes, regroupement, antécédents, division : il y a $165$ trios.
:::

::: attention Erreur fréquente
Diviser par $3$ au lieu de $3! = 6$ : un trio se range de $6$ façons, pas de $3$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Listes, permutations, combinaisons",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un ensemble à $5$ éléments a $32$ parties, dont $10$ ont $2$ éléments.",
            r"On peut ranger $5$ livres distincts sur une étagère de $5^5$ façons.",
            r"Pour $1 \le p \le n$, $p\dbinom{n}{p} = n\dbinom{n-1}{p-1}$.",
            r"Il y a $\dbinom{7}{3}$ listes de $3$ éléments distincts de $\{1, \dots, 7\}$.",
            r"$\displaystyle\sum_{k=0}^{8} \binom{8}{k} = 256$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Parties** : $2^5 = 32$ parties, dont $\binom{5}{2} = 10$ à deux éléments ; en classant les parties d'un ensemble à $8$ éléments selon leur cardinal, $\sum_{k=0}^{8} \binom{8}{k} = 2^8 = 256$.
2. **Double comptage** : $p\binom{n}{p}$ compte les comités de $p$ membres munis d'un capitaine (le comité, puis le capitaine) ; $n\binom{n-1}{p-1}$ compte les mêmes objets (le capitaine, puis les $p - 1$ autres membres) (figure).
3. **Ordre et répétitions** : un rangement de $5$ livres est une permutation, $5! = 120 \ne 5^5$ ; les listes de $3$ éléments distincts de $\{1, \dots, 7\}$ sont $7 \times 6 \times 5 = 210$, six fois plus que $\binom{7}{3} = 35$.

::: resultat
Justes : $32$ parties dont $10$ à deux éléments ; $p\binom{n}{p} = n\binom{n-1}{p-1}$ ; $\sum_{k=0}^{8} \binom{8}{k} = 256$.
:::

::: attention Erreur fréquente
Confondre listes d'éléments distincts et parties : une partie à $p$ éléments correspond à $p!$ listes.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : méthodes de dénombrement
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Choisir le bon modèle",
        "partie": _P[3],
        "enonce": r"Une urne contient $14$ boules numérotées. On en tire $3$ simultanément. Combien y a-t-il de tirages possibles ?",
        "choix": [r"$364$", r"$2744$", r"$2184$", r"$42$"],
        "bonne": 0,
        "explication": r"""1. **Les deux questions** : l'ordre ne compte pas (tirage simultané) et il n'y a pas de répétition : un tirage est une partie à $3$ éléments (figure).
2. **Formule** : $\binom{14}{3} = \frac{14 \times 13 \times 12}{3!}$.
3. **Calcul** : $\frac{2184}{6} = 364$.

::: resultat
Il y a $\binom{14}{3} = 364$ tirages.
:::

::: attention Erreur fréquente
Compter des tirages successifs : $14^3 = 2744$ avec remise, $14 \times 13 \times 12 = 2184$ sans remise ; un tirage simultané n'a pas d'ordre.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sans ordre, avec répétitions",
        "partie": _P[3],
        "enonce": r"Un glacier propose $4$ parfums. Il y a $\dbinom{4}{2} = 6$ façons de composer un cornet de $2$ boules, deux boules du même parfum étant permises et l'ordre des boules ne comptant pas.",
        "reponse": False,
        "explication": r"""1. **Le modèle** : sans ordre, mais **avec** répétitions ; aucune formule du programme, on distingue des cas.
2. **Deux parfums différents** : $\binom{4}{2} = 6$ cornets ; **un seul parfum** : $4$ cornets (figure).
3. **Total** : $6 + 4 = 10$ cornets, et non $6$.

::: resultat
Faux : il y a $10$ cornets possibles.
:::

::: attention Erreur fréquente
Appliquer $\binom{n}{p}$ dès que l'ordre ne compte pas : ce coefficient compte des parties, sans répétition.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Passer au complémentaire",
        "partie": _P[3],
        "enonce": r"Combien de codes de $5$ chiffres (de $00000$ à $99999$) contiennent au moins un $7$ ?",
        "nature": "nombre",
        "reponses": ["40951"],
        "acceptees": ["40951", "40 951"],
        "refusees": ["59049", "50000", "32805"],
        "tolerance": 0,
        "placeholder": "nombre",
        "explication": r"""1. **Le total** : un code est une liste de $5$ chiffres, d'où $10^5 = 100\,000$ codes.
2. **Le contraire, « aucun $7$ »** : chaque chiffre est pris parmi les $9$ autres, d'où $9^5 = 59\,049$ codes (figure).
3. **Soustraire** : $100\,000 - 59\,049 = 40\,951$.

::: resultat
$40\,951$ codes contiennent au moins un $7$.
:::

::: attention Erreur fréquente
Compter « le $7$ à une place, puis n'importe quoi ailleurs » : $5 \times 10^4 = 50\,000$ compte plusieurs fois les codes qui contiennent plusieurs $7$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Double comptage",
        "partie": _P[3],
        "enonce": r"Un groupe compte $n$ garçons et $n$ filles, avec $n \ge 2$. Remettre dans l'ordre les étapes qui démontrent $\dbinom{2n}{2} = 2\dbinom{n}{2} + n^2$ par double comptage.",
        "etapes": [
            r"Compter d'une première façon les paires d'élèves du groupe : $\dbinom{2n}{2}.$",
            r"Classer ces paires selon leur nombre de filles : $0$, $1$ ou $2.$",
            r"Compter chaque cas : $\dbinom{n}{2}$, $n \times n$ et $\dbinom{n}{2}.$",
            r"Additionner les cas et égaler les deux décomptes : $\dbinom{2n}{2} = 2\dbinom{n}{2} + n^2.$",
        ],
        "explication": r"""1. **Un ensemble, deux décomptes** : l'ensemble des paires d'élèves parmi $2n$ a $\binom{2n}{2}$ éléments.
2. **Découper en cas disjoints** : deux garçons ($\binom{n}{2}$), un garçon et une fille ($n$ choix, puis $n$ choix), deux filles ($\binom{n}{2}$) ; pour $n = 3$ : $3 + 9 + 3 = 15 = \binom{6}{2}$ (figure).
3. **Égaler** : le principe additif donne $\binom{2n}{2} = 2\binom{n}{2} + n^2$, sans aucun calcul de factorielles.

::: resultat
Compter, classer, compter chaque cas, additionner : $\dbinom{2n}{2} = 2\dbinom{n}{2} + n^2$.
:::

::: attention Erreur fréquente
Compter les paires mixtes par $\binom{n}{1}\binom{n}{1}$ puis les doubler « pour l'ordre » : une paire n'a pas d'ordre, il y en a $n^2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les pièges du double comptage",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour choisir $3$ élèves dont au moins une fille dans une classe de $12$ filles et $15$ garçons, le calcul $12 \times \dbinom{26}{2}$ compte certains groupes plusieurs fois.",
            r"Il y a $5! = 120$ façons d'asseoir $6$ personnes autour d'une table ronde, deux placements qui se déduisent l'un de l'autre par une rotation étant confondus.",
            r"Le mot ELLE a $4! = 24$ anagrammes.",
            r"Il y a $\dbinom{6}{2}\dbinom{4}{2}\dbinom{2}{2} = 90$ façons de répartir $6$ élèves en $3$ binômes.",
            r"Avec $4$ droites horizontales et $5$ droites verticales, on forme $\dbinom{4}{2}\dbinom{5}{2} = 60$ rectangles.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Objets obtenus plusieurs fois** : « une fille, puis $2$ élèves parmi les $26$ autres » obtient deux fois un groupe à deux filles, trois fois un groupe à trois filles : $3900$ au lieu de $\binom{27}{3} - \binom{15}{3} = 2925 - 455 = 2470$ ; les $3$ binômes sont numérotés dans le calcul $90$, d'où $\frac{90}{3!} = 15$ répartitions (figure).
2. **Diviser par le nombre de répétitions** : chacun des placements à rotation près provient de $6$ placements numérotés, d'où $\frac{6!}{6} = 120$ ; dans ELLE, échanger les deux E ou les deux L ne change rien : $\frac{4!}{2!\,2!} = 6$ anagrammes.
3. **Choix sans recouvrement** : un rectangle est déterminé par ses deux côtés horizontaux, puis ses deux côtés verticaux, et réciproquement : $6 \times 10 = 60$.

::: resultat
Justes : le calcul $12 \times \binom{26}{2}$ recompte des groupes ; $120$ placements à rotation près ; $60$ rectangles.
:::

::: attention Erreur fréquente
Multiplier sans vérifier que l'objet obtenu permet de retrouver les choix qui l'ont produit : si plusieurs suites de choix donnent le même objet, il faut diviser ou changer de méthode.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Cardinaux, applications et parties",
        "intro": "Compter en numérotant, cardinal d'une réunion, produit cartésien, nombre d'applications, d'injections et de parties, principe des tiroirs.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Listes et combinaisons",
        "intro": "Listes, symétrie des coefficients binomiaux, comités, principe des bergers, identités combinatoires.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Méthodes de dénombrement",
        "intro": "Choisir le bon modèle, sans ordre avec répétitions, passage au complémentaire, double comptage et ses pièges.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
