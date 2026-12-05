# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fractions et nombres premiers » (4e, notion 251).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les sept sections du cours ; quiz _P[0:2] (nombres premiers, décomposition), _P[2:4] (fractions égales,
irréductibles, comparaison), _P[4:7] (opérations, problèmes).
Données différentes du cours, des exercices et de la fiche : 67, 69, 77, 85 ; 2 754 ; 396 = 2² × 3² × 11 ;
132, 140, 98, 195 ; 87, 89 ; 6/11 et 18/33 ; 65/143 ; 156/228 (diviser par 12) ; −11/20 et −17/30 ; 5/9 et 8/15 ;
7/30 + 2/15 ; inverse de −3/11 ; 5/14 − 4/21 ; −9/14 ÷ 15/28 ; 144 tulipes (5/12 puis 2/3 du reste).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_251", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 251,
    "titre": "Fractions et nombres premiers",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nombres premiers et décomposition
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un nombre premier",
        "partie": _P[0],
        "enonce": r"Lequel de ces nombres est un nombre premier ?",
        "choix": [
            r"$67$",
            r"$69$",
            r"$77$",
            r"$85$",
        ],
        "bonne": 0,
        "explication": r"""1. **Écarter les nombres qui ont un autre diviseur** : $69 = 3 \times 23$ ($6 + 9 = 15$), $77 = 7 \times 11$ et $85 = 5 \times 17$ (finit par $5$).
2. **Tester $67$** : il n'est divisible ni par $2$ (impair), ni par $3$ ($6 + 7 = 13$), ni par $5$, ni par $7$ ($7 \times 9 = 63$, reste $4$) (figure).
3. **S'arrêter** : $11 \times 11 = 121 > 67$, il est inutile de tester $11$ ; $67$ n'a que deux diviseurs, $1$ et $67$.

::: resultat
$67$ est un nombre premier.
:::

::: attention Erreur fréquente
Croire qu'un nombre impair qui ne finit pas par $5$ est premier : $77 = 7 \times 11$ n'est pas premier.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le critère de divisibilité par 4",
        "partie": _P[0],
        "enonce": r"Le nombre $2\,754$ est divisible par $4$.",
        "reponse": False,
        "explication": r"""1. **Le critère** : un nombre est divisible par $4$ si le nombre formé par ses deux derniers chiffres l'est.
2. **Les deux derniers chiffres** : $54$ ; or $4 \times 13 = 52$ et $4 \times 14 = 56$, donc $54$ n'est pas un multiple de $4$ (figure).
3. **Conclure** : $2\,754$ est pair, donc divisible par $2$, mais pas par $4$. L'affirmation est fausse.

::: resultat
Faux : $2\,754$ n'est pas divisible par $4$.
:::

::: attention Erreur fréquente
Croire qu'un nombre pair est toujours divisible par $4$ : il faut regarder le nombre formé par les deux derniers chiffres.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Décomposer 396",
        "partie": _P[1],
        "enonce": r"Ranger dans l'ordre les étapes de la décomposition de $396$ en produit de facteurs premiers.",
        "etapes": [
            r"$396 = 2 \times 198$",
            r"$396 = 2 \times 2 \times 99$",
            r"$396 = 2 \times 2 \times 3 \times 33$",
            r"$396 = 2^2 \times 3^2 \times 11$",
        ],
        "explication": r"""1. **Diviser par $2$ tant que c'est possible** : $396 = 2 \times 198$ puis $198 = 2 \times 99$ ; $99$ est impair (figure).
2. **Passer à $3$** : $9 + 9 = 18$, donc $99 = 3 \times 33$, puis $33 = 3 \times 11$, et $11$ est premier.
3. **Regrouper avec des puissances** : $2 \times 2 \times 3 \times 3 \times 11 = 2^2 \times 3^2 \times 11$ ; contrôle : $4 \times 9 \times 11 = 396$.

::: resultat
$396 = 2 \times 198 = 2 \times 2 \times 99 = 2 \times 2 \times 3 \times 33 = 2^2 \times 3^2 \times 11$.
:::

::: attention Erreur fréquente
S'arrêter à $396 = 2^2 \times 99$ : $99 = 9 \times 11$ et $9$ n'est pas premier, il faut continuer.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre décompositions",
        "partie": _P[1],
        "enonce": r"Associer chaque nombre à sa décomposition en produit de facteurs premiers.",
        "gauche": [
            r"$132$",
            r"$140$",
            r"$98$",
            r"$195$",
        ],
        "droite": [
            r"$2^2 \times 3 \times 11$",
            r"$2^2 \times 5 \times 7$",
            r"$2 \times 7^2$",
            r"$3 \times 5 \times 13$",
        ],
        "explication": r"""1. **Les nombres pairs** : $132 = 4 \times 33 = 2^2 \times 3 \times 11$ ; $140 = 4 \times 35 = 2^2 \times 5 \times 7$ ; $98 = 2 \times 49 = 2 \times 7^2$ (figure).
2. **Le nombre impair** : $195$ finit par $5$ : $195 = 5 \times 39 = 5 \times 3 \times 13$.
3. **Contrôler en multipliant** : $4 \times 33 = 132$, $4 \times 35 = 140$, $2 \times 49 = 98$, $15 \times 13 = 195$.

::: resultat
$132 = 2^2 \times 3 \times 11$ ; $140 = 2^2 \times 5 \times 7$ ; $98 = 2 \times 7^2$ ; $195 = 3 \times 5 \times 13$.
:::

::: attention Erreur fréquente
Confondre $2 \times 7^2 = 98$ et $2^2 \times 7 = 28$ : l'exposant ne porte que sur le nombre juste devant lui.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux sur les nombres premiers",
        "partie": _P[0],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$1$ n'est pas un nombre premier.",
            r"$87$ est un nombre premier.",
            r"$2$ est le seul nombre premier pair.",
            r"Tout nombre impair est premier.",
            r"Pour savoir si $89$ est premier, il suffit de tester les divisions par $2$, $3$, $5$ et $7$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les définitions** : un nombre premier a exactement deux diviseurs, $1$ et lui-même ; $1$ n'en a qu'un, il n'est pas premier ; tout nombre pair autre que $2$ est divisible par $2$ (figure).
2. **Des contre-exemples** : $8 + 7 = 15$, donc $87 = 3 \times 29$ n'est pas premier ; $9 = 3 \times 3$ est impair et n'est pas premier.
3. **Jusqu'où tester** : $7 \times 7 = 49 < 89 < 121 = 11 \times 11$ ; un diviseur de $89$ autre que $1$ et $89$ serait associé à un diviseur au plus égal à $9$, donc tester $2$, $3$, $5$ et $7$ suffit.

::: resultat
Vraies : $1$ n'est pas premier ; $2$ est le seul nombre premier pair ; pour $89$, tester $2$, $3$, $5$ et $7$ suffit.
:::

::: attention Erreur fréquente
Penser que « impair » veut dire « premier » : $9$, $15$, $21$ ou $87$ sont impairs et ne sont pas premiers.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fractions égales, irréductibles, comparaison
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une fraction égale",
        "partie": _P[2],
        "enonce": r"Quelle fraction est égale à $\dfrac{6}{11}$ ?",
        "choix": [
            r"$\dfrac{18}{33}$",
            r"$\dfrac{8}{13}$",
            r"$\dfrac{12}{17}$",
            r"$\dfrac{6}{22}$",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : on obtient une fraction égale en multipliant le numérateur et le dénominateur par un même nombre non nul.
2. **Tester** : $\dfrac{6 \times 3}{11 \times 3} = \dfrac{18}{33}$ ; la même part de la barre est coloriée (figure).
3. **Écarter les autres** : $\dfrac{8}{13}$ ajoute $2$ en haut et en bas ; $\dfrac{12}{17}$ et $\dfrac{6}{22}$ ne multiplient pas les deux termes par le même nombre.

::: resultat
$\dfrac{6}{11} = \dfrac{18}{33}$.
:::

::: attention Erreur fréquente
Ajouter un même nombre au numérateur et au dénominateur : $\dfrac{8}{13} \neq \dfrac{6}{11}$ ; seules la multiplication et la division conservent la fraction.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Simplifier par un facteur caché",
        "partie": _P[2],
        "enonce": r"$\dfrac{65}{143} = \dfrac{5}{11}$.",
        "reponse": True,
        "explication": r"""1. **Décomposer** : $65 = 5 \times 13$ et $143 = 11 \times 13$ (figure).
2. **Simplifier** : le facteur commun $13$ se simplifie : $\dfrac{65}{143} = \dfrac{5 \times 13}{11 \times 13} = \dfrac{5}{11}$.
3. **Contrôler par les produits en croix** : $65 \times 11 = 715$ et $143 \times 5 = 715$. L'affirmation est vraie.

::: resultat
Vrai : $\dfrac{65}{143} = \dfrac{5}{11}$.
:::

::: attention Erreur fréquente
Conclure que $\dfrac{65}{143}$ est irréductible parce que ni $2$, ni $3$, ni $5$ ne divisent les deux termes : il faut aussi tester $7$, $11$, $13$…
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Simplifier en une seule fois",
        "partie": _P[2],
        "enonce": r"Par quel nombre entier faut-il diviser le numérateur et le dénominateur de $\dfrac{156}{228}$ pour obtenir directement sa forme irréductible ?",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["2", "4", "6"],
        "unite": "",
        "placeholder": "un nombre entier",
        "explication": r"""1. **Décomposer** : $156 = 2^2 \times 3 \times 13$ et $228 = 2^2 \times 3 \times 19$ (figure).
2. **Rassembler tous les facteurs communs** : $2^2 \times 3 = 12$.
3. **Diviser** : $156 \div 12 = 13$ et $228 \div 12 = 19$, d'où $\dfrac{156}{228} = \dfrac{13}{19}$, irréductible car $13$ et $19$ sont premiers et différents.

::: resultat
On divise par $12$ : $\dfrac{156}{228} = \dfrac{13}{19}$.
:::

::: attention Erreur fréquente
Diviser seulement par $4$ : $\dfrac{39}{57}$ se simplifie encore par $3$ ($3 + 9 = 12$ et $5 + 7 = 12$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Comparer deux fractions négatives",
        "partie": _P[3],
        "enonce": r"Comparer $-\dfrac{11}{20}$ et $-\dfrac{17}{30}$.",
        "choix": [
            r"$-\dfrac{17}{30} < -\dfrac{11}{20}$",
            r"$-\dfrac{11}{20} < -\dfrac{17}{30}$",
            r"$-\dfrac{11}{20} = -\dfrac{17}{30}$",
            r"On ne peut pas comparer deux fractions de dénominateurs différents.",
        ],
        "bonne": 0,
        "explication": r"""1. **Un dénominateur commun** : $60$ est un multiple de $20$ et de $30$ : $\dfrac{11}{20} = \dfrac{33}{60}$ et $\dfrac{17}{30} = \dfrac{34}{60}$.
2. **Comparer les distances à zéro** : $\dfrac{34}{60} > \dfrac{33}{60}$, donc $\dfrac{17}{30} > \dfrac{11}{20}$.
3. **Les nombres négatifs** : le plus loin de zéro est le plus petit : $-\dfrac{34}{60} < -\dfrac{33}{60}$ (figure).

::: resultat
$-\dfrac{17}{30} < -\dfrac{11}{20}$.
:::

::: attention Erreur fréquente
Garder l'ordre des distances à zéro : pour deux nombres négatifs, l'ordre s'inverse.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux fractions proches",
        "partie": _P[3],
        "enonce": r"On compare $\dfrac{5}{9}$ et $\dfrac{8}{15}$. Cocher les affirmations vraies.",
        "choix": [
            r"$\dfrac{5}{9} = \dfrac{25}{45}$ et $\dfrac{8}{15} = \dfrac{24}{45}$.",
            r"$\dfrac{5}{9} < \dfrac{8}{15}$, car $9 < 15$.",
            r"$\dfrac{5}{9} > \dfrac{8}{15}$.",
            r"$-\dfrac{5}{9} > -\dfrac{8}{15}$.",
            r"$-\dfrac{5}{9} < -\dfrac{8}{15}$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Même dénominateur** : $45 = 9 \times 5 = 15 \times 3$, donc $\dfrac{5}{9} = \dfrac{25}{45}$ et $\dfrac{8}{15} = \dfrac{24}{45}$ (figure).
2. **Comparer les positifs** : $25 > 24$, donc $\dfrac{5}{9} > \dfrac{8}{15}$ ; comparer seulement les dénominateurs ne prouve rien.
3. **Comparer les opposés** : l'ordre s'inverse, $-\dfrac{5}{9} < -\dfrac{8}{15}$.

::: resultat
Vraies : $\dfrac{5}{9} = \dfrac{25}{45}$ et $\dfrac{8}{15} = \dfrac{24}{45}$ ; $\dfrac{5}{9} > \dfrac{8}{15}$ ; $-\dfrac{5}{9} < -\dfrac{8}{15}$.
:::

::: attention Erreur fréquente
Comparer les fractions par leurs dénominateurs alors que les numérateurs sont différents : il faut d'abord un dénominateur commun.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : opérations et problèmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner deux fractions",
        "partie": _P[4],
        "enonce": r"Calculer $\dfrac{7}{30} + \dfrac{2}{15}$.",
        "choix": [
            r"$\dfrac{11}{30}$",
            r"$\dfrac{9}{45}$",
            r"$\dfrac{9}{30}$",
            r"$\dfrac{11}{15}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Un dénominateur commun** : $30 = 15 \times 2$, donc $\dfrac{2}{15} = \dfrac{4}{30}$ (figure).
2. **Additionner les numérateurs** : $\dfrac{7}{30} + \dfrac{4}{30} = \dfrac{11}{30}$ ; le dénominateur reste $30$.
3. **Simplifier si possible** : $11$ est premier et ne divise pas $30$, la fraction est irréductible.

::: resultat
$\dfrac{7}{30} + \dfrac{2}{15} = \dfrac{11}{30}$.
:::

::: attention Erreur fréquente
Changer le dénominateur sans multiplier le numérateur : $\dfrac{2}{15}$ n'est pas égal à $\dfrac{2}{30}$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Inverse ou opposé",
        "partie": _P[5],
        "enonce": r"L'inverse de $-\dfrac{3}{11}$ est $\dfrac{3}{11}$.",
        "reponse": False,
        "explication": r"""1. **La définition** : l'inverse d'un nombre est le nombre par lequel il faut le multiplier pour obtenir $1$ (figure).
2. **Tester** : $-\dfrac{3}{11} \times \dfrac{3}{11} = -\dfrac{9}{121} \neq 1$ ; en revanche $-\dfrac{3}{11} + \dfrac{3}{11} = 0$ : $\dfrac{3}{11}$ est l'opposé.
3. **Trouver l'inverse** : on échange numérateur et dénominateur en gardant le signe : $-\dfrac{3}{11} \times \left(-\dfrac{11}{3}\right) = 1$. L'affirmation est fausse.

::: resultat
Faux : l'inverse de $-\dfrac{3}{11}$ est $-\dfrac{11}{3}$ ; $\dfrac{3}{11}$ est son opposé.
:::

::: attention Erreur fréquente
Confondre inverse et opposé : l'opposé donne une somme nulle, l'inverse donne un produit égal à $1$ et garde le signe.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Soustraire deux fractions",
        "partie": _P[4],
        "enonce": r"Calculer $\dfrac{5}{14} - \dfrac{4}{21}$.",
        "nature": "nombre",
        "reponses": ["1/6"],
        "acceptees": ["1/6", "7/42"],
        "refusees": ["1/7", "-1/7", "9/35"],
        "unite": "",
        "placeholder": "fraction a/b",
        "explication": r"""1. **Le plus petit dénominateur commun** : $14 = 2 \times 7$ et $21 = 3 \times 7$, donc $2 \times 3 \times 7 = 42$ (figure).
2. **Transformer** : $\dfrac{5}{14} = \dfrac{15}{42}$ et $\dfrac{4}{21} = \dfrac{8}{42}$, puis $\dfrac{15 - 8}{42} = \dfrac{7}{42}$.
3. **Simplifier** : $\dfrac{7}{42} = \dfrac{7 \times 1}{7 \times 6} = \dfrac{1}{6}$.

::: resultat
$\dfrac{5}{14} - \dfrac{4}{21} = \dfrac{7}{42} = \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Soustraire les numérateurs entre eux et les dénominateurs entre eux : $\dfrac{5 - 4}{21 - 14} = \dfrac{1}{7}$ est faux.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Diviser par une fraction",
        "partie": _P[5],
        "enonce": r"Ranger dans l'ordre les étapes du calcul de $Q = -\dfrac{9}{14} \div \dfrac{15}{28}$.",
        "etapes": [
            r"$Q = -\dfrac{9}{14} \times \dfrac{28}{15}$",
            r"$Q = -\dfrac{9 \times 28}{14 \times 15}$",
            r"$Q = -\dfrac{3 \times 3 \times 2 \times 14}{14 \times 3 \times 5}$",
            r"$Q = -\dfrac{6}{5}$",
        ],
        "explication": r"""1. **Diviser, c'est multiplier par l'inverse** : l'inverse de $\dfrac{15}{28}$ est $\dfrac{28}{15}$, donc $Q = -\dfrac{9}{14} \times \dfrac{28}{15}$ (figure).
2. **Un seul trait de fraction** : $Q = -\dfrac{9 \times 28}{14 \times 15}$, puis on décompose $9 = 3 \times 3$, $28 = 2 \times 14$ et $15 = 3 \times 5$.
3. **Simplifier avant de calculer** : on simplifie par $14$ et par $3$ : $Q = -\dfrac{3 \times 2}{5} = -\dfrac{6}{5}$.

::: resultat
$Q = -\dfrac{9}{14} \times \dfrac{28}{15} = -\dfrac{9 \times 28}{14 \times 15} = -\dfrac{6}{5}$.
:::

::: attention Erreur fréquente
Prendre l'inverse de la première fraction au lieu de la seconde : on multiplie par l'inverse du diviseur $\dfrac{15}{28}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les tulipes du fleuriste",
        "partie": _P[6],
        "enonce": r"Un fleuriste a $144$ tulipes. Le matin, il vend les $\dfrac{5}{12}$ de ses tulipes ; l'après-midi, il vend les $\dfrac{2}{3}$ de celles qui restent. Cocher les affirmations vraies.",
        "choix": [
            r"Le matin, il vend $60$ tulipes.",
            r"La fraction des tulipes qui restent le soir est $1 - \dfrac{5}{12} - \dfrac{2}{3}$.",
            r"L'après-midi, il vend $56$ tulipes.",
            r"L'après-midi, il vend $96$ tulipes.",
            r"Le soir, il reste les $\dfrac{7}{36}$ des tulipes.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le matin** : $\dfrac{5}{12} \times 144 = 5 \times 12 = 60$ tulipes ; il en reste $144 - 60 = 84$, soit les $\dfrac{7}{12}$ (figure).
2. **L'après-midi** : les $\dfrac{2}{3}$ du reste, pas du total : $\dfrac{2}{3} \times 84 = 56$ tulipes (et non $\dfrac{2}{3} \times 144 = 96$).
3. **Le soir** : il reste le tiers du reste, $\dfrac{1}{3} \times \dfrac{7}{12} = \dfrac{7}{36}$ des tulipes, soit $84 - 56 = 28$ tulipes ; $1 - \dfrac{5}{12} - \dfrac{2}{3}$ serait négatif.

::: resultat
Vraies : il vend $60$ tulipes le matin ; il en vend $56$ l'après-midi ; il reste les $\dfrac{7}{36}$ des tulipes.
:::

::: attention Erreur fréquente
Prendre les $\dfrac{2}{3}$ du total au lieu des $\dfrac{2}{3}$ du reste : il faut toujours repérer de quel tout on prend la fraction.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nombres premiers et décomposition",
        "intro": "Reconnaître un nombre premier, utiliser les critères de divisibilité et décomposer un nombre en produit de facteurs premiers.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fractions égales et comparaison",
        "intro": "Reconnaître des fractions égales, rendre une fraction irréductible et comparer des fractions, y compris négatives.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculer avec des fractions",
        "intro": "Additionner, soustraire, multiplier et diviser des fractions, distinguer inverse et opposé, puis résoudre un problème de reste.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
