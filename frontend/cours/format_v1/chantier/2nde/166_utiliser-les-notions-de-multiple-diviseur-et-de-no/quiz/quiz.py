# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Utiliser les notions de multiple, diviseur et de nombre premier » (mathématiques Seconde,
notion 166).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (sommes de chiffres, division euclidienne en barres, paires de diviseurs, tableaux de
valeurs, échelles de divisions, facteurs premiers communs, frises de rendez-vous, programme d'Euclide).
Vérifications : verif_quiz.py. Parties = sections I à V du cours (cours_163.txt) ; 5 parties → quiz _P[0:2],
_P[2:4], _P[3:5].
Données différentes du cours, des exercices et de la fiche : 4 815, 247 = 15 × 16 + 7, diviseurs de 196, parité de
4n + 2, (2n + 1)², n + 5, (2n)², n² − 1 multiple de 8, 127 premier, 2 + 3, 1 176, 330/462, arroseurs 18 et 24 min,
132 crayons et 88 gommes, divisible par 4 et 6, multiple de 37 sous 1 000, 52 et 78, affirmations pour tout n ;
épreuve : carreler une salle de 390 cm sur 270 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_166", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 166,
    "titre": "Utiliser les notions de multiple, diviseur et de nombre premier",
    "parties": [
        "Multiples et diviseurs",
        "Nombres pairs et impairs",
        "Pour aller plus loin : nombres premiers",
        "Applications",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : multiples, diviseurs et parité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un multiple de 9",
        "partie": _P[0],
        "enonce": r"Lequel de ces nombres est un multiple de $9$ ?",
        "choix": [r"$5\,271$", r"$4\,815$", r"$6\,344$", r"$4\,409$"],
        "bonne": 1,
        "explication": r"""1. **Critère** : un entier est divisible par $9$ lorsque la somme de ses chiffres l'est.
2. **Sommes des chiffres** : $5 + 2 + 7 + 1 = 15$ ; $4 + 8 + 1 + 5 = 18$ ; $6 + 3 + 4 + 4 = 17$ ; $4 + 4 + 0 + 9 = 17$ (figure).
3. **Conclusion** : seule la somme $18 = 9 \times 2$ est un multiple de $9$ ; on vérifie : $4\,815 = 9 \times 535$.

::: resultat
$4\,815 = 9 \times 535$ est un multiple de $9$.
:::

::: attention Erreur fréquente
Confondre les critères de $3$ et de $9$ : $5\,271$ est divisible par $3$ (somme $15$), mais pas par $9$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une division euclidienne",
        "partie": _P[0],
        "enonce": r"On a $247 = 15 \times 15 + 22$. Dans la division euclidienne de $247$ par $15$, le quotient vaut donc $15$ et le reste $22$.",
        "reponse": False,
        "explication": r"""1. **Condition sur le reste** : dans $a = bq + r$, le reste doit vérifier $0 \le r \lt b$, ici $r \lt 15$.
2. **Contrôle** : $22 \ge 15$ : l'égalité est juste, mais ce n'est pas la division euclidienne ; on peut encore former un groupe de $15$.
3. **Correction** : $247 = 15 \times 16 + 7$, avec $0 \le 7 \lt 15$ (figure).

::: resultat
Faux : le quotient vaut $16$ et le reste $7$.
:::

::: attention Erreur fréquente
Se contenter d'une égalité juste : il faut aussi vérifier que le reste est strictement inférieur au diviseur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les diviseurs de 196",
        "partie": _P[0],
        "enonce": r"Combien l'entier $196$ a-t-il de diviseurs positifs ?",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["10", "8", "18", "5"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre de diviseurs",
        "explication": r"""1. **Produits égaux à $196$** : $1 \times 196$, $2 \times 98$, $4 \times 49$, $7 \times 28$, $14 \times 14$ ; on s'arrête quand les deux facteurs se rejoignent (figure).
2. **Diviseurs** : $1$, $2$, $4$, $7$, $14$, $28$, $49$, $98$, $196$ ; $3$, $5$, $6$, $8$… ne divisent pas $196$.
3. **Comptage** : $4$ paires de diviseurs différents, plus $14$, compté une seule fois : $9$ diviseurs.

::: resultat
$196$ a $9$ diviseurs positifs.
:::

::: attention Erreur fréquente
Compter $14$ deux fois dans $14 \times 14$ (on trouverait $10$) : $196 = 14^{2}$ est un carré, son nombre de diviseurs est impair.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Parité d'expressions",
        "partie": _P[1],
        "enonce": r"Pour tout entier $n$, associer chaque nombre à sa nature.",
        "gauche": [r"$4n + 2$", r"$(2n + 1)^{2}$", r"$n + 5$", r"$(2n)^{2}$"],
        "droite": [
            r"Toujours pair, jamais multiple de $4$",
            r"Toujours impair",
            r"Pair ou impair selon $n$",
            r"Toujours multiple de $4$",
        ],
        "explication": r"""1. **$4n + 2 = 2(2n + 1)$** : c'est un nombre pair ; mais sa division par $4$ laisse le reste $2$ : jamais un multiple de $4$.
2. **$(2n + 1)^{2}$** : carré d'un nombre impair, donc impair : $4n^{2} + 4n + 1 = 2(2n^{2} + 2n) + 1$.
3. **$n + 5$** : pour $n = 0$ on obtient $5$, impair ; pour $n = 1$, $6$, pair : cela dépend de $n$ (figure).
4. **$(2n)^{2} = 4n^{2}$** : multiple de $4$ pour tout entier $n$.

::: resultat
$4n + 2$ : pair, jamais multiple de $4$ ; $(2n + 1)^{2}$ : impair ; $n + 5$ : selon $n$ ; $(2n)^{2}$ : multiple de $4$.
:::

::: attention Erreur fréquente
Conclure à partir d'une seule valeur : $n + 5$ est impair pour $n = 0$, mais pair pour $n = 1$ ; une propriété vraie « pour tout $n$ » se démontre en calculant avec la lettre $n$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Une démonstration sur les impairs",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les étapes de la démonstration : « si $n$ est impair, alors $n^{2} - 1$ est un multiple de $8$ ».",
        "etapes": [
            r"Écrire $n = 2k + 1$ avec $k$ entier",
            r"Développer : $n^{2} - 1 = 4k^{2} + 4k$",
            r"Factoriser : $n^{2} - 1 = 4k(k + 1)$",
            r"Remarquer que $k(k + 1)$, produit de deux entiers consécutifs, est pair : $k(k + 1) = 2k'$",
            r"Conclure : $n^{2} - 1 = 8k'$ avec $k'$ entier",
        ],
        "explication": r"""1. **Hypothèse** : $n$ impair s'écrit $n = 2k + 1$, avec $k$ entier.
2. **Calcul** : $n^{2} - 1 = 4k^{2} + 4k + 1 - 1 = 4k(k + 1)$.
3. **Parité** : parmi $k$ et $k + 1$, l'un est pair : $k(k + 1) = 2k'$ avec $k'$ entier, donc $n^{2} - 1 = 4 \times 2k' = 8k'$.
4. **Contrôle** : $3^{2} - 1 = 8$, $5^{2} - 1 = 24 = 8 \times 3$, $7^{2} - 1 = 48 = 8 \times 6$ (figure).

::: resultat
$n^{2} - 1 = 8k'$ avec $k'$ entier : c'est un multiple de $8$.
:::

::: attention Erreur fréquente
S'arrêter à $4k(k + 1)$ et conclure « multiple de $4$ » : il faut encore utiliser que $k(k + 1)$ est pair pour obtenir le facteur $8$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : nombres premiers et applications
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un nombre premier",
        "partie": _P[2],
        "enonce": r"Lequel de ces nombres est premier ?",
        "choix": [r"$119$", r"$133$", r"$127$", r"$143$"],
        "bonne": 2,
        "explication": r"""1. **Méthode** : on teste les nombres premiers $p$ tels que $p^{2} \le 127$ : $2$, $3$, $5$, $7$ et $11$, car $13^{2} = 169 \gt 127$.
2. **Divisions** : $127$ est impair, $1 + 2 + 7 = 10$ n'est pas un multiple de $3$, il ne se termine ni par $0$ ni par $5$, $127 = 7 \times 18 + 1$ et $127 = 11 \times 11 + 6$ : aucun ne divise $127$ (figure).
3. **Les autres** : $119 = 7 \times 17$, $133 = 7 \times 19$ et $143 = 11 \times 13$ ne sont pas premiers.

::: resultat
$127$ est premier.
:::

::: attention Erreur fréquente
Croire qu'un nombre impair qui n'est divisible ni par $3$ ni par $5$ est premier : $119$, $133$ et $143$ ne le sont pas, ils sont divisibles par $7$ ou par $11$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Somme de deux nombres premiers",
        "partie": _P[2],
        "enonce": r"La somme de deux nombres premiers est toujours paire.",
        "reponse": False,
        "explication": r"""1. **Cas de deux premiers impairs** : leur somme est paire, car impair $+$ impair $=$ pair : $3 + 5 = 8$, $7 + 11 = 18$.
2. **Le cas de $2$** : $2$ est le seul nombre premier pair ; $2 + 3 = 5$ est impair (figure).
3. **Conclusion** : un seul contre-exemple suffit : l'affirmation est fausse.

::: resultat
Faux : $2 + 3 = 5$ est impair.
:::

::: attention Erreur fréquente
Oublier que $2$ est premier : « premier » ne veut pas dire « impair ».
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Décomposer 1 176",
        "partie": _P[2],
        "enonce": r"On décompose $1\,176$ en produit de facteurs premiers : $1\,176 = 2^{a} \times 3 \times 7^{2}$. Quelle est la valeur de l'exposant $a$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "4", "1", "8"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "exposant a",
        "explication": r"""1. **Divisions par $2$** : $1\,176 = 2 \times 588 = 2^{2} \times 294 = 2^{3} \times 147$, et $147$ est impair (figure).
2. **Suite** : $147 = 3 \times 49 = 3 \times 7^{2}$.
3. **Décomposition** : $1\,176 = 2^{3} \times 3 \times 7^{2}$ ; contrôle : $8 \times 3 \times 49 = 1\,176$.

::: resultat
$a = 3$.
:::

::: attention Erreur fréquente
Écrire $2^{8}$ parce que $1\,176 = 8 \times 147$ : $8$ n'est pas premier, $8 = 2^{3}$, et l'exposant vaut $3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Rendre une fraction irréductible",
        "partie": _P[3],
        "enonce": r"On veut rendre irréductible la fraction $\dfrac{330}{462}$. Cocher les affirmations justes.",
        "choix": [
            r"$330$ et $462$ sont tous deux divisibles par $6$",
            r"$\dfrac{330}{462} = \dfrac{55}{77}$, et cette fraction est irréductible",
            r"Le plus grand diviseur commun de $330$ et $462$ est $66$",
            r"$\dfrac{330}{462} = \dfrac{5}{7}$",
            r"$\dfrac{330}{462}$ est un nombre décimal",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Critères** : $330$ et $462$ sont pairs, et $3 + 3 + 0 = 6$, $4 + 6 + 2 = 12$ : ils sont divisibles par $2$ et par $3$, donc par $6$ ; $\dfrac{330}{462} = \dfrac{55}{77}$.
2. **Continuer** : $55 = 5 \times 11$ et $77 = 7 \times 11$ : on simplifie encore par $11$ : $\dfrac{55}{77} = \dfrac{5}{7}$.
3. **Décompositions** : $330 = 2 \times 3 \times 5 \times 11$ et $462 = 2 \times 3 \times 7 \times 11$ : facteurs communs $2 \times 3 \times 11 = 66$ (figure).
4. **Nature** : $\dfrac{5}{7}$ est irréductible et son dénominateur $7$ n'est ni $2$ ni $5$ : ce n'est pas un nombre décimal.

::: resultat
Justes : divisibles par $6$ ; plus grand diviseur commun $66$ ; $\dfrac{330}{462} = \dfrac{5}{7}$.
:::

::: attention Erreur fréquente
S'arrêter après une première simplification ($\dfrac{55}{77}$) : on continue tant qu'il reste un diviseur commun, ici $11$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux arroseurs automatiques",
        "partie": _P[3],
        "enonce": r"Dans un jardin, un premier arroseur automatique se déclenche toutes les $18$ minutes et un second toutes les $24$ minutes. Ils viennent de se déclencher ensemble. Au bout de combien de minutes se déclencheront-ils de nouveau ensemble ?",
        "nature": "nombre",
        "reponses": ["72"],
        "acceptees": ["72"],
        "refusees": ["432", "6", "42", "144", "36"],
        "tolerance": 0,
        "unite": "min",
        "placeholder": "durée en minutes",
        "explication": r"""1. **Modéliser** : le premier se déclenche aux multiples de $18$, le second aux multiples de $24$ : on cherche le plus petit multiple commun.
2. **Multiples du plus grand** : $24$, $48$, $72$… ; $24 = 18 \times 1 + 6$ et $48 = 18 \times 2 + 12$ ne sont pas des multiples de $18$, mais $72 = 18 \times 4$ en est un (figure).
3. **Contrôle** : $72 = 24 \times 3 = 18 \times 4$.

::: resultat
Ils se déclenchent de nouveau ensemble au bout de $72$ minutes.
:::

::: attention Erreur fréquente
Calculer $18 \times 24 = 432$ : c'est un multiple commun, mais pas le plus petit, car $18$ et $24$ ont le diviseur commun $6$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : partages, rendez-vous et réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des lots identiques",
        "partie": _P[3],
        "enonce": r"Une association dispose de $132$ crayons et de $88$ gommes. Elle veut composer le plus grand nombre possible de lots identiques en utilisant tout le matériel. Combien de lots ?",
        "choix": [r"$44$", r"$22$", r"$264$", r"$11$"],
        "bonne": 0,
        "explication": r"""1. **Modéliser** : le nombre de lots doit diviser $132$ et $88$ ; on veut le plus grand : c'est le plus grand diviseur commun.
2. **Algorithme d'Euclide** : $132 = 88 \times 1 + 44$, puis $88 = 44 \times 2 + 0$ : le dernier reste non nul est $44$ (figure).
3. **Contenu d'un lot** : $132 = 44 \times 3$ et $88 = 44 \times 2$ : chaque lot contient $3$ crayons et $2$ gommes.

::: resultat
$44$ lots, chacun de $3$ crayons et $2$ gommes.
:::

::: attention Erreur fréquente
Donner un diviseur commun qui n'est pas le plus grand ($22$ ou $11$), ou le plus petit multiple commun ($264$) : pour partager, on cherche un **diviseur** commun, et le plus grand.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Divisible par 4 et par 6",
        "partie": _P[4],
        "enonce": r"Un entier divisible par $4$ et par $6$ est toujours divisible par $24$.",
        "reponse": False,
        "explication": r"""1. **Essayer un petit multiple commun** : $12 = 4 \times 3 = 6 \times 2$ est divisible par $4$ et par $6$.
2. **Contre-exemple** : $12$ n'est pas divisible par $24$ ; de même $36$ (figure).
3. **Explication** : $4 = 2^{2}$ et $6 = 2 \times 3$ ont le facteur $2$ en commun ; les multiples communs de $4$ et $6$ sont les multiples de $12$, pas de $24$.

::: resultat
Faux : $12$ est divisible par $4$ et par $6$, mais pas par $24$.
:::

::: attention Erreur fréquente
Multiplier les deux diviseurs ($4 \times 6 = 24$) : cela ne marche que s'ils n'ont aucun diviseur commun autre que $1$, comme $3$ et $4$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un multiple en Python",
        "partie": _P[3],
        "enonce": r"""On exécute ce programme.

```python
a = 37
b = 1000
m = (b // a) * a
print(m)
```

Quel nombre affiche-t-il ?""",
        "nature": "nombre",
        "reponses": ["999"],
        "acceptees": ["999"],
        "refusees": ["27", "1036", "1", "1000", "962"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre affiché",
        "explication": r"""1. **Quotient** : `b // a` est le quotient de la division euclidienne de $1\,000$ par $37$ : $1\,000 = 37 \times 27 + 1$, donc `b // a` vaut $27$.
2. **Multiple** : `m` vaut $27 \times 37 = 999$ : c'est le plus grand multiple de $37$ inférieur ou égal à $1\,000$ (figure).
3. **Contrôle** : le multiple suivant, $37 \times 28 = 1\,036$, dépasse $1\,000$.

::: resultat
Le programme affiche $999$.
:::

::: attention Erreur fréquente
Donner le quotient $27$ au lieu du multiple $27 \times 37$, ou confondre `//` (le quotient) et `%` (le reste, ici $1$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre situations avec 52 et 78",
        "partie": _P[3],
        "enonce": r"Les nombres $52$ et $78$ interviennent dans chaque situation. Associer chaque situation à sa réponse.",
        "gauche": [
            r"Plus grand nombre de paquets identiques faits avec $52$ billes et $78$ calots",
            r"Délai avant que deux alarmes, réglées sur $52$ min et $78$ min, sonnent de nouveau ensemble",
            r"Forme irréductible de $\dfrac{52}{78}$",
            r"Division euclidienne de $78$ par $52$",
        ],
        "droite": [r"$26$ paquets", r"$156$ minutes", r"$\dfrac{2}{3}$", r"$78 = 52 \times 1 + 26$"],
        "explication": r"""1. **Décompositions** : $52 = 2^{2} \times 13$ et $78 = 2 \times 3 \times 13$ (figure).
2. **Partage** : plus grand diviseur commun : $2 \times 13 = 26$ paquets, de $2$ billes et $3$ calots chacun.
3. **Rendez-vous** : plus petit multiple commun : $78$ n'est pas un multiple de $52$, mais $156 = 78 \times 2 = 52 \times 3$ en est un : $156$ minutes.
4. **Fraction et division** : $\dfrac{52}{78} = \dfrac{26 \times 2}{26 \times 3} = \dfrac{2}{3}$ ; $78 = 52 \times 1 + 26$, avec $26 \lt 52$.

::: resultat
Paquets : $26$ ; alarmes : $156$ minutes ; $\dfrac{2}{3}$ ; $78 = 52 \times 1 + 26$.
:::

::: attention Erreur fréquente
Confondre les deux outils : un **partage** se résout avec le plus grand diviseur commun, un **rendez-vous** avec le plus petit multiple commun.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai pour tout entier ?",
        "partie": _P[4],
        "enonce": r"Soit $n$ un entier naturel. Cocher les affirmations vraies pour **tout** entier naturel $n$.",
        "choix": [
            r"$n(n + 1)(n + 2)$ est un multiple de $3$",
            r"$2n + 1$ est un nombre premier",
            r"$n^{2} + 1$ est impair",
            r"$10n + 25$ est un multiple de $5$",
            r"$n^{3} - n$ est pair",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Trois entiers consécutifs** : le reste de $n$ dans la division par $3$ vaut $0$, $1$ ou $2$ ; alors $n$, $n + 2$ ou $n + 1$ est un multiple de $3$, et le produit aussi.
2. **Factoriser** : $10n + 25 = 5(2n + 5)$, avec $2n + 5$ entier ; $n^{3} - n = (n - 1)n(n + 1)$ contient deux entiers consécutifs : il est pair.
3. **Contre-exemples** : pour $n = 4$, $2n + 1 = 9 = 3 \times 3$ n'est pas premier (pour $n = 0$ non plus : $1$ n'est pas premier) ; pour $n = 1$, $n^{2} + 1 = 2$ est pair (figure).

::: resultat
Vraies pour tout $n$ : $n(n + 1)(n + 2)$ multiple de $3$, $10n + 25$ multiple de $5$, $n^{3} - n$ pair.
:::

::: attention Erreur fréquente
Valider une affirmation sur quelques exemples : $2n + 1$ est premier pour $n = 1$, $2$, $3$, mais pas pour $n = 4$ ; un seul contre-exemple suffit à la rejeter.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Multiples, diviseurs et parité",
        "intro": "Un critère de divisibilité, une division euclidienne, les diviseurs de 196, la parité d'expressions, une démonstration.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Nombres premiers et applications",
        "intro": "Reconnaître un nombre premier, le cas de 2, décomposer 1 176, simplifier une fraction, deux arroseurs automatiques.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Partages, rendez-vous et réflexes",
        "intro": "Des lots identiques, un faux critère, un programme Python, quatre situations avec 52 et 78, des affirmations pour tout entier.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
