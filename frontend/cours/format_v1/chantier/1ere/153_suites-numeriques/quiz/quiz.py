# -*- coding: utf-8 -*-
"""Quiz du chapitre « Suites numériques » (mathématiques Première, notion 153).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (nuages de points, escaliers, somme écrite deux fois, taux réciproque, barres).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_153.txt).
Données différentes du cours (n² − 4n, v_{n+1} = 3v_n − 1, 5 − 2n, capital à 3 %, n² − 6n + 5, 0,5u_n + 2, seuil 2 000)
et des exercices : u_n = 4n − 1, w_{n+1} = 2w_n − 4, n² − 5n + 4, f(x) = 0,5x + 1 avec u_0 = 6, u_{n+1} = u_n + 2n − 8,
7 − 4n, u_3 = 11 et u_10 = 32, baisse de 15 %, 5 + 9 + … + 81, cycliste 200 km et + 10 %, 3 − 2 × 0,5^n,
escalier de 0,6x + 2, seuil de 2u − 10, abonnement / abeilles / médicament / citerne, 0,75u_n + 6 ; épreuve sur la
consommation d'électricité d'un lycée (480 MWh, − 15 MWh ou − 4 % par an).
"""

_CHAPITRE = {
    "notion": 153,
    "titre": "Suites numériques",
    "parties": [
        "Généralités",
        "Sens de variation",
        "Suites arithmétiques",
        "Suites géométriques",
        "Comportement quand $n$ devient grand",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : générer une suite, sens de variation
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Terme suivant",
        "partie": "Généralités",
        "enonce": r"La suite $(u_n)$ est définie pour tout entier naturel $n$ par $u_n = 4n - 1$. Affirmation : pour tout $n$, $u_{n+1} = u_n + 1$.",
        "reponse": False,
        "explication": r"""1. **Calculer $u_{n+1}$** : on remplace $n$ par $n + 1$ dans la formule : $u_{n+1} = 4(n + 1) - 1 = 4n + 3$.
2. **Calculer $u_n + 1$** : $u_n + 1 = (4n - 1) + 1 = 4n$.
3. **Comparer** : $4n + 3 \neq 4n$. En revanche $u_{n+1} - u_n = (4n + 3) - (4n - 1) = 4$, donc $u_{n+1} = u_n + 4$.
4. **Contrôle** : $u_0 = -1$, $u_1 = 3$, $u_2 = 7$, $u_3 = 11$ : on ajoute $4$ d'un rang au suivant, pas $1$ (figure).

::: resultat
Faux : $u_{n+1} = 4n + 3 = u_n + 4$.
:::

::: attention Erreur fréquente
Confondre $u_{n+1}$, le terme de rang $n + 1$, et $u_n + 1$, le terme de rang $n$ augmenté de $1$. Pour obtenir $u_{n+1}$, c'est $n$ que l'on remplace par $n + 1$ dans la formule.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Relation de récurrence",
        "partie": "Généralités",
        "enonce": r"La suite $(w_n)$ est définie par $w_0 = 5$ et, pour tout entier naturel $n$, $w_{n+1} = 2w_n - 4$. Calculer $w_3$.",
        "nature": "nombre",
        "reponses": ["12"],
        "placeholder": "w₃ = …",
        "tolerance": 0,
        "acceptees": ["12", "12,0"],
        "refusees": ["2", "8", "6", "20"],
        "explication": r"""1. **Principe** : une relation de récurrence donne chaque terme à partir du précédent ; on calcule donc $w_1$, puis $w_2$, puis $w_3$.
2. **Rang $1$** : $w_1 = 2w_0 - 4 = 2 \times 5 - 4 = 6$.
3. **Rang $2$** : $w_2 = 2w_1 - 4 = 2 \times 6 - 4 = 8$.
4. **Rang $3$** : $w_3 = 2w_2 - 4 = 2 \times 8 - 4 = 12$.

::: resultat
$w_3 = 12$.
:::

::: attention Erreur fréquente
Remplacer $n$ par $3$ comme dans une formule explicite ($2 \times 3 - 4 = 2$), ou s'arrêter à $w_2 = 8$. Avec une récurrence, on part de $w_0$ et on calcule tous les termes jusqu'au rang demandé.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire un nuage de points",
        "partie": "Généralités",
        "enonce": r"Le nuage de points représente les premiers termes d'une suite $(u_n)$ (figure). Parmi les formules suivantes, laquelle peut définir cette suite ?",
        "figure": "a3_enonce",
        "choix": [
            r"$u_n = n^2 - 5n + 4$",
            r"$u_n = n^2 - 4n + 4$",
            r"$u_n = -n^2 + 5n + 4$",
            r"$u_n = 4 - 2n$",
        ],
        "bonne": 0,
        "explication": r"""1. **Lecture du nuage** : $u_0 = 4$, $u_1 = 0$, $u_2 = -2$, $u_3 = -2$, $u_4 = 0$, $u_5 = 4$, $u_6 = 10$.
2. **Premier tri** : les quatre formules donnent $u_0 = 4$ ; ce point ne permet pas de choisir, il faut tester d'autres rangs.
3. **Rang $1$** : $1 - 4 + 4 = 1$, $-1 + 5 + 4 = 8$ et $4 - 2 = 2$ ne valent pas $0$ ; seule $1^2 - 5 \times 1 + 4 = 0$ convient.
4. **Vérification** : avec $u_n = n^2 - 5n + 4$, on trouve $u_2 = 4 - 10 + 4 = -2$, $u_3 = 9 - 15 + 4 = -2$, $u_6 = 36 - 30 + 4 = 10$ : tous les points sont retrouvés. Ils sont sur la parabole de la fonction $x \mapsto x^2 - 5x + 4$ (en pointillés), mais la suite n'est formée que des points d'abscisse entière (figure).

::: resultat
$u_n = n^2 - 5n + 4$.
:::

::: attention Erreur fréquente
Valider une formule sur un seul point : ici, les quatre formules donnent $u_0 = 4$. Une formule se contrôle sur plusieurs rangs, et une seule valeur fausse suffit à l'éliminer.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Récurrence et variations",
        "partie": "Sens de variation",
        "enonce": r"On pose $f(x) = 0{,}5x + 1$. La suite $(u_n)$ est définie par $u_0 = 6$ et, pour tout entier naturel $n$, $u_{n+1} = f(u_n)$. Cocher les affirmations exactes.",
        "choix": [
            r"La fonction $f$ est croissante sur $\mathbb{R}$.",
            r"$u_1 = 4$ et $u_2 = 3$.",
            r"Comme $f$ est croissante, la suite $(u_n)$ est croissante.",
            r"La suite $(u_n)$ est décroissante.",
            r"La suite $(u_n)$ est arithmétique de raison $0{,}5$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La fonction** : $f$ est affine de coefficient $0{,}5 \gt 0$, donc croissante sur $\mathbb{R}$ : exact.
2. **Premiers termes** : $u_1 = 0{,}5 \times 6 + 1 = 4$, $u_2 = 0{,}5 \times 4 + 1 = 3$, puis $u_3 = 2{,}5$ : exact.
3. **Le piège** : $u_0 \gt u_1 \gt u_2 \gt u_3$ alors que $f$ est croissante. Pour une suite définie par $u_{n+1} = f(u_n)$, les variations de $f$ ne donnent pas celles de la suite : affirmation fausse (figure : l'escalier descend).
4. **Décroissance** : $u_{n+1} - u_n = 0{,}5u_n + 1 - u_n = 0{,}5(2 - u_n)$. Or $u_{n+1} - 2 = 0{,}5(u_n - 2)$ : l'écart à $2$ est multiplié par $0{,}5$ à chaque rang et vaut $4$ au départ, donc $u_n - 2 = 4 \times 0{,}5^n \gt 0$. Ainsi $u_{n+1} - u_n \lt 0$ : la suite est décroissante, exact.
5. **Arithmétique ?** $u_1 - u_0 = -2$ mais $u_2 - u_1 = -1$ : la différence n'est pas constante, affirmation fausse.

::: resultat
Sont exactes : $f$ est croissante ; $u_1 = 4$ et $u_2 = 3$ ; la suite $(u_n)$ est décroissante.
:::

::: attention Erreur fréquente
Appliquer « $f$ croissante, donc suite croissante » à une suite définie par récurrence. Cette méthode ne vaut que pour une forme explicite $u_n = f(n)$ ; ici $f$ est croissante et la suite décroît.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Plus petit terme",
        "partie": "Sens de variation",
        "enonce": r"La suite $(u_n)$ est définie par $u_0 = 10$ et, pour tout entier naturel $n$, $u_{n+1} = u_n + 2n - 8$. Quel est le plus petit terme de la suite ?",
        "nature": "nombre",
        "reponses": ["-10"],
        "placeholder": "valeur du terme",
        "tolerance": 0,
        "acceptees": ["-10", "−10", "-10,0"],
        "refusees": ["4", "10", "-8", "0"],
        "explication": r"""1. **Signe de la différence** : $u_{n+1} - u_n = 2n - 8$ est négatif pour $n \lt 4$, nul pour $n = 4$ et positif pour $n \gt 4$.
2. **Variations** : la suite décroît de $u_0$ à $u_4$, puis $u_5 = u_4$, puis elle croît. Le plus petit terme est donc $u_4$ (égal à $u_5$).
3. **Calcul** : $u_1 = 10 - 8 = 2$, $u_2 = 2 - 6 = -4$, $u_3 = -4 - 4 = -8$, $u_4 = -8 - 2 = -10$, $u_5 = -10 + 0 = -10$.
4. **Contrôle** : $u_6 = -10 + 2 = -8$ et $u_7 = -8 + 4 = -4$ : les termes remontent (figure).

::: resultat
Le plus petit terme est $u_4 = u_5 = -10$.
:::

::: attention Erreur fréquente
Répondre le rang ($4$) au lieu de la valeur du terme, ou conclure que la suite est décroissante au vu des premiers termes : le signe de $2n - 8$ change à partir de $n = 4$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : suites arithmétiques et géométriques
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Raison d'une suite arithmétique",
        "partie": "Suites arithmétiques",
        "enonce": r"La suite définie pour tout entier naturel $n$ par $u_n = 7 - 4n$ est arithmétique de raison $7$.",
        "reponse": False,
        "explication": r"""1. **Méthode** : on calcule $u_{n+1} - u_n$ pour un entier $n$ quelconque.
2. **Calcul** : $u_{n+1} - u_n = 7 - 4(n + 1) - (7 - 4n) = -4$.
3. **Conclusion** : la différence ne dépend pas de $n$ : la suite est arithmétique de **raison $-4$** et de **premier terme** $u_0 = 7$. Comme $-4 \lt 0$, elle est strictement décroissante.
4. **Contrôle** : $u_0 = 7$, $u_1 = 3$, $u_2 = -1$ : on retire $4$ à chaque rang.

::: resultat
Faux : la raison est $-4$ ; $7$ est le premier terme $u_0$.
:::

::: attention Erreur fréquente
Confondre premier terme et raison. Dans $u_n = u_0 + nr$, la raison est le coefficient de $n$ (ici $-4$) et le nombre seul est $u_0$ (ici $7$).
:::""",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Terme général",
        "partie": "Suites arithmétiques",
        "enonce": r"$(u_n)$ est une suite arithmétique telle que $u_3 = 11$ et $u_{10} = 32$. Calculer $u_{25}$.",
        "nature": "nombre",
        "reponses": ["77"],
        "placeholder": "u₂₅ = …",
        "tolerance": 0,
        "acceptees": ["77", "77,0"],
        "refusees": ["107", "74", "80", "75"],
        "explication": r"""1. **Raison** : de $u_3$ à $u_{10}$, on ajoute $10 - 3 = 7$ fois la raison : $u_{10} = u_3 + 7r$, donc $7r = 32 - 11 = 21$ et $r = 3$.
2. **Formule** : $u_n = u_p + (n - p)r$ avec $p = 10$ : $u_{25} = u_{10} + 15r$.
3. **Calcul** : $u_{25} = 32 + 15 \times 3 = 77$.
4. **Contrôle** : $u_0 = u_3 - 3r = 11 - 9 = 2$, et $u_0 + 25r = 2 + 75 = 77$ (figure).

::: resultat
$u_{25} = 77$.
:::

::: attention Erreur fréquente
Écrire $u_{25} = u_{10} + 25r$, ce qui donne $107$, ou diviser $21$ par $10$ au lieu de $7$ : entre les rangs $p$ et $n$, il y a $n - p$ pas.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Taux réciproque",
        "partie": "Suites géométriques",
        "enonce": r"Le prix d'un casque audio baisse de $15\,\%$ pendant les soldes. Quelle hausse faudrait-il ensuite appliquer pour qu'il revienne à son prix de départ ?",
        "choix": [
            r"Une hausse de $15\,\%$",
            r"Une hausse d'environ $17{,}6\,\%$",
            r"Une hausse d'environ $13{,}0\,\%$",
            r"Une hausse de $85\,\%$",
        ],
        "bonne": 1,
        "explication": r"""1. **Coefficient de la baisse** : baisser de $15\,\%$, c'est multiplier par $k = 1 - \dfrac{15}{100} = 0{,}85$.
2. **Taux réciproque** : pour revenir au prix de départ, on multiplie par $\dfrac{1}{k} = \dfrac{1}{0{,}85} \approx 1{,}176$.
3. **Traduction** : multiplier par $1{,}176$, c'est augmenter d'environ $17{,}6\,\%$ (figure, avec un prix de départ de $100$ €).
4. **Contrôle** : une hausse de $15\,\%$ ne suffit pas, car $0{,}85 \times 1{,}15 = 0{,}977\,5$ : le prix resterait $2{,}25\,\%$ en dessous du prix de départ.

::: resultat
Une hausse d'environ $17{,}6\,\%$.
:::

::: attention Erreur fréquente
Croire qu'une hausse de $15\,\%$ compense une baisse de $15\,\%$. Les coefficients se multiplient, les pourcentages ne s'ajoutent pas ; la hausse s'applique à un prix plus petit, il faut donc un pourcentage plus grand.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Somme de termes consécutifs",
        "partie": "Suites arithmétiques",
        "enonce": r"Calculer la somme $S = 5 + 9 + 13 + \cdots + 81$, dans laquelle chaque terme s'obtient en ajoutant $4$ au précédent.",
        "nature": "nombre",
        "reponses": ["860"],
        "placeholder": "S = …",
        "tolerance": 0,
        "acceptees": ["860", "860,0"],
        "refusees": ["817", "903", "1720", "4800"],
        "explication": r"""1. **Nature** : on ajoute toujours $4$ ; ce sont des termes consécutifs d'une suite arithmétique de raison $4$, de premier terme $5$ et de dernier terme $81$.
2. **Nombre de termes** : de $5$ à $81$, on ajoute $4$ exactement $\dfrac{81 - 5}{4} = 19$ fois ; il y a donc $19 + 1 = 20$ termes.
3. **Formule** : $S = N \times \dfrac{a + b}{2} = 20 \times \dfrac{5 + 81}{2} = 20 \times 43$.
4. **Calcul** : $S = 860$. La figure montre pourquoi : écrite à l'endroit puis à l'envers, la somme forme $20$ colonnes qui valent toutes $86$, donc $2S = 20 \times 86 = 1\,720$.

::: resultat
$S = 860$.
:::

::: attention Erreur fréquente
Compter $19$ termes au lieu de $20$ (on oublie le premier), ce qui donne $817$. Le nombre de termes vaut « nombre de pas $+ 1$ ».
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Somme de termes géométriques",
        "partie": "Suites géométriques",
        "enonce": r"Un cycliste parcourt $200\ \mathrm{km}$ le premier mois de son entraînement, puis il augmente sa distance de $10\,\%$ chaque mois. On note $u_0 = 200$ la distance du premier mois et $u_n$ celle du mois numéro $n + 1$. Quelle distance totale aura-t-il parcourue sur les $8$ premiers mois ? Arrondir au kilomètre.",
        "nature": "nombre",
        "reponses": ["2287.18"],
        "placeholder": "en km",
        "tolerance": 0.5,
        "acceptees": ["2287", "2 287", "2287,2", "2287,18"],
        "refusees": ["1897", "2716", "1600", "390", "222"],
        "explication": r"""1. **Modèle** : une hausse de $10\,\%$ multiplie par $1{,}1$ ; $(u_n)$ est géométrique de raison $q = 1{,}1$ et de premier terme $u_0 = 200$.
2. **Nombre de termes** : les $8$ premiers mois correspondent à $u_0$, $u_1$, …, $u_7$, soit $8$ termes.
3. **Formule** : $u_0 + u_1 + \cdots + u_7 = u_0 \times \dfrac{1 - q^{8}}{1 - q} = 200 \times \dfrac{1 - 1{,}1^8}{1 - 1{,}1}$.
4. **Calcul** : $1{,}1^8 \approx 2{,}143\,6$, donc la somme vaut $200 \times \dfrac{-1{,}143\,6}{-0{,}1} \approx 2\,287{,}2$, soit environ $2\,287\ \mathrm{km}$ (figure : les huit distances mensuelles).

::: resultat
Environ $2\,287\ \mathrm{km}$.
:::

::: attention Erreur fréquente
Mettre l'exposant $7$ (rang du dernier terme) au lieu de $8$ (nombre de termes), ce qui donne environ $1\,897\ \mathrm{km}$, ou prendre $q = 0{,}1$ au lieu de $1{,}1$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : comportement, algorithmes, méthodes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Conjecturer un comportement",
        "partie": "Comportement quand $n$ devient grand",
        "enonce": r"La suite $(u_n)$ est définie pour tout entier naturel $n$ par $u_n = 3 - 2 \times 0{,}5^n$. Affirmation : quand $n$ devient grand, les termes $u_n$ se rapprochent de $3$.",
        "reponse": True,
        "explication": r"""1. **Puissances** : $0 \lt 0{,}5 \lt 1$, donc les termes $0{,}5^n$ se rapprochent de $0$ quand $n$ devient grand.
2. **Conséquence** : $2 \times 0{,}5^n$ se rapproche aussi de $0$, donc $u_n = 3 - 2 \times 0{,}5^n$ se rapproche de $3$.
3. **Tableau de valeurs** : $u_0 = 1$, $u_1 = 2$, $u_2 = 2{,}5$, $u_5 = 2{,}937\,5$, $u_{10} \approx 2{,}998$ (figure).
4. **Précision** : on retire toujours un nombre positif à $3$ ; les termes restent donc inférieurs à $3$, mais s'en approchent autant qu'on veut.

::: resultat
Vrai : les termes se rapprochent de $3$, en restant inférieurs à $3$.
:::

::: attention Erreur fréquente
Penser que $u_n$ se rapproche de $0$, comme $0{,}5^n$ : c'est $2 \times 0{,}5^n$ qui devient petit, pas $u_n$. En Première, ce comportement est conjecturé à partir des valeurs ; il n'est pas démontré.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Représentation en escalier",
        "partie": "Comportement quand $n$ devient grand",
        "enonce": r"On veut représenter en « escalier » les premiers termes de la suite définie par $u_0 = 0$ et $u_{n+1} = 0{,}6u_n + 2$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Tracer la droite représentant $f(x) = 0{,}6x + 2$ et la droite d'équation $y = x$",
            r"Placer $u_0 = 0$ sur l'axe des abscisses",
            r"Monter verticalement jusqu'à la courbe de $f$ : l'ordonnée obtenue est $u_1 = 2$",
            r"Se déplacer horizontalement jusqu'à la droite $y = x$",
            r"Lire $u_1$ sur l'axe des abscisses, puis remonter jusqu'à la courbe de $f$ pour obtenir $u_2$",
        ],
        "explication": r"""1. **Les deux tracés** : la courbe de $f$ sert à calculer $f(u_n)$ ; la droite $y = x$ sert à reporter un nombre de l'axe des ordonnées sur l'axe des abscisses.
2. **Départ** : $u_0 = 0$ est placé sur l'axe des abscisses.
3. **Image** : en montant jusqu'à la courbe, on lit $u_1 = f(u_0) = 2$ en ordonnée.
4. **Report** : en allant horizontalement jusqu'à $y = x$, on arrive au point d'abscisse $2$ : $u_1$ passe en abscisse.
5. **On recommence** : depuis ce point, on remonte jusqu'à la courbe : $u_2 = 3{,}2$, puis $u_3 = 3{,}92$… Les marches se resserrent vers $5$, abscisse du point d'intersection : $0{,}6x + 2 = x \iff x = 5$ (figure).

::: resultat
Tracer les deux droites, placer $u_0$, monter jusqu'à la courbe, aller horizontalement jusqu'à $y = x$, lire $u_1$ et recommencer.
:::

::: attention Erreur fréquente
Oublier la droite $y = x$ et redescendre directement depuis la courbe : on retomberait sur $u_0$. C'est le passage par $y = x$ qui transforme l'ordonnée $u_1$ en abscisse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Algorithme de seuil",
        "partie": "Comportement quand $n$ devient grand",
        "enonce": r"""On exécute le programme suivant. Qu'affiche-t-il ?

```python
u = 50
n = 0
while u < 200:
    u = 2 * u - 10
    n = n + 1
print(n, u)
```""",
        "choix": [
            r"`3 330`",
            r"`2 170`",
            r"`4 650`",
            r"`3 170`",
        ],
        "bonne": 0,
        "explication": r"""1. **Rôle de la boucle** : tant que $u \lt 200$, on remplace $u$ par $2u - 10$ et on augmente $n$ de $1$.
2. **Déroulé** : le couple $(n\,;u)$ prend successivement les valeurs $(0\,;50)$, $(1\,;90)$, $(2\,;170)$, $(3\,;330)$.
3. **Arrêt** : comme $330 \ge 200$, la condition $u \lt 200$ devient fausse ; la boucle s'arrête avec $n = 3$ et $u = 330$.
4. **Interprétation** : $3$ est le premier rang pour lequel $u_n \ge 200$, avec $u_0 = 50$ et $u_{n+1} = 2u_n - 10$.

::: resultat
Le programme affiche `3 330`.
:::

::: attention Erreur fréquente
Répondre la dernière valeur inférieure au seuil ($170$, au rang $2$). La boucle fait encore un passage tant que la condition est vraie : c'est le premier terme qui atteint le seuil qui est affiché.
:::""",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître le bon modèle",
        "partie": "Méthodes et erreurs fréquentes",
        "enonce": r"Dans chaque situation, $u_n$ désigne la quantité au bout de $n$ périodes. Associer chaque situation à la relation qui la modélise.",
        "gauche": [
            r"Un abonnement coûte $25$ € de plus chaque année",
            r"Une population d'abeilles augmente de $1{,}5\,\%$ chaque année",
            r"La quantité d'un médicament dans le sang diminue de $6\,\%$ chaque heure",
            r"Une citerne perd $6$ litres d'eau chaque jour",
        ],
        "droite": [
            r"$u_{n+1} = u_n + 25$",
            r"$u_{n+1} = 1{,}015\,u_n$",
            r"$u_{n+1} = 0{,}94\,u_n$",
            r"$u_{n+1} = u_n - 6$",
        ],
        "explication": r"""1. **Abonnement** : on ajoute toujours $25$ € : accroissement constant, suite arithmétique de raison $25$.
2. **Abeilles** : une hausse de $1{,}5\,\%$ multiplie par $1 + \dfrac{1{,}5}{100} = 1{,}015$ : suite géométrique de raison $1{,}015$.
3. **Médicament** : une baisse de $6\,\%$ multiplie par $1 - \dfrac{6}{100} = 0{,}94$ : suite géométrique de raison $0{,}94$.
4. **Citerne** : on retire toujours $6$ litres : suite arithmétique de raison $-6$.

::: resultat
Abonnement : $u_{n+1} = u_n + 25$ ; abeilles : $u_{n+1} = 1{,}015\,u_n$ ; médicament : $u_{n+1} = 0{,}94\,u_n$ ; citerne : $u_{n+1} = u_n - 6$.
:::

::: attention Erreur fréquente
Traduire une baisse de $6\,\%$ par $u_n - 6$ ou par $0{,}06\,u_n$. Un pourcentage constant donne une suite **géométrique** de raison $1 \pm \dfrac{t}{100}$ ; une quantité constante donne une suite **arithmétique**.
:::""",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Valeur d'équilibre",
        "partie": "Comportement quand $n$ devient grand",
        "enonce": r"La suite $(u_n)$ est définie par $u_0 = 4$ et, pour tout entier naturel $n$, $u_{n+1} = 0{,}75u_n + 6$. Ses termes se rapprochent d'un nombre $\ell$ quand $n$ devient grand. Conjecturer la valeur de $\ell$.",
        "nature": "nombre",
        "reponses": ["24"],
        "placeholder": "ℓ = …",
        "tolerance": 0,
        "acceptees": ["24", "24,0"],
        "refusees": ["6", "8", "0", "4"],
        "explication": r"""1. **Premiers termes** : $u_1 = 0{,}75 \times 4 + 6 = 9$, $u_2 = 12{,}75$, $u_3 = 15{,}562\,5$ : la suite croît et les écarts entre termes diminuent.
2. **Méthode de l'escalier** : les termes se rapprochent de l'abscisse du point d'intersection de la droite $y = 0{,}75x + 6$ et de la droite $y = x$.
3. **Équation** : $0{,}75x + 6 = x \iff 6 = 0{,}25x \iff x = 24$.
4. **Contrôle** : $u_{n+1} - 24 = 0{,}75(u_n - 24)$ ; l'écart à $24$ est multiplié par $0{,}75$ à chaque rang et vaut $-20$ au départ, donc $u_n = 24 - 20 \times 0{,}75^n$, qui se rapproche bien de $24$ (figure ; $u_{15} \approx 23{,}73$).

::: resultat
Les termes se rapprochent de $\ell = 24$.
:::

::: attention Erreur fréquente
Répondre $6$ en pensant que le terme $0{,}75u_n$ « disparaît » : c'est l'écart $u_n - 24$ qui est multiplié par $0{,}75$ et se rapproche de $0$, pas le terme $u_n$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_153", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Générer une suite, sens de variation",
        "intro": "Terme suivant, relation de récurrence, lecture d'un nuage de points, variations d'une suite récurrente et plus petit terme.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Suites arithmétiques et géométriques",
        "intro": "Raison et premier terme, terme général, taux réciproque, somme de termes arithmétiques et géométriques.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Comportement, algorithmes et méthodes",
        "intro": "Conjecturer un comportement, construire un escalier, algorithme de seuil, reconnaître un modèle et valeur d'équilibre.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
