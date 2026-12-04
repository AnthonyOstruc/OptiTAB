# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Manipuler les nombres réels » (mathématiques Seconde, notion 165).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (ensembles emboîtés, droites graduées, intervalles avec crochets, distances, zooms
pour encadrer et arrondir). Vérifications : verif_quiz.py. Parties = sections I à V du cours (cours_160.txt) ;
5 parties → quiz _P[0:2], _P[2:4], _P[3:5].
Données différentes du cours et des exercices : 21/28, 9/40, 0,135135…, intersections et réunions de [−2 ; 3],
]0 ; 5[, ]−∞ ; 1[, [1 ; 4], intervalle ]−2 ; 3,5], distance entre −2,5 et 4, |x + 4| = −2, |x + 3| < 2,5,
|x + 2,5| ≥ 1,5, √7, 0,030 40, rationnels et décimaux, randonneur 12,4 km en 3 h 10 min, 2/7, programme sur 5/3 ;
épreuve : la chambre froide (|θ + 18| ≤ 2,5).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_165", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 165,
    "titre": "Manipuler les nombres réels",
    "parties": [
        "Les ensembles de nombres",
        "Les intervalles",
        "Valeur absolue et distance",
        "Encadrer et arrondir",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : ensembles de nombres et intervalles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La nature de 21/28",
        "partie": _P[0],
        "enonce": r"Quel est le plus petit des ensembles $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{D}$, $\mathbb{Q}$ qui contient le nombre $\dfrac{21}{28}$ ?",
        "choix": [r"$\mathbb{Z}$", r"$\mathbb{D}$", r"$\mathbb{Q}$, car ce n'est pas un décimal", "Aucun : c'est un irrationnel"],
        "bonne": 1,
        "explication": r"""1. **Simplifier** : $21 = 7 \times 3$ et $28 = 7 \times 4$, donc $\dfrac{21}{28} = \dfrac{3}{4}$, fraction irréductible.
2. **Dénominateur** : $4 = 2^{2}$ n'a pas d'autre facteur premier que $2$ : la fraction est décimale ; en effet $\dfrac{3}{4} = 0{,}75$.
3. **Plus petit ensemble** : $0{,}75$ n'est pas entier, il est décimal : il est dans $\mathbb{D}$ mais pas dans $\mathbb{Z}$ (figure).

::: resultat
$\dfrac{21}{28} = 0{,}75 \in \mathbb{D}$.
:::

::: attention Erreur fréquente
Conclure sur $28 = 2^{2} \times 7$ sans simplifier : le facteur $7$ disparaît avec le numérateur ; on regarde le dénominateur de la fraction **irréductible**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fraction décimale",
        "partie": _P[0],
        "enonce": r"Le nombre $\dfrac{9}{40}$ est un nombre décimal.",
        "reponse": True,
        "explication": r"""1. **Fraction irréductible** : $9 = 3^{2}$ et $40 = 2^{3} \times 5$ n'ont aucun facteur commun.
2. **Critère** : le dénominateur $40$ n'a que $2$ et $5$ comme facteurs premiers : la fraction est décimale.
3. **Vérification** : on complète le dénominateur en $1\,000$ : $\dfrac{9}{40} = \dfrac{9 \times 25}{40 \times 25} = \dfrac{225}{1\,000} = 0{,}225$ (figure).

::: resultat
Vrai : $\dfrac{9}{40} = 0{,}225$.
:::

::: attention Erreur fréquente
Croire qu'une fraction dont le dénominateur n'est pas $10$, $100$ ou $1\,000$ ne peut pas être décimale : il suffit qu'on puisse l'y ramener, ce qui est possible quand seuls $2$ et $5$ divisent le dénominateur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une écriture périodique",
        "partie": _P[0],
        "enonce": r"On pose $x = 0{,}135\,135\,135\ldots$ (le bloc $135$ se répète indéfiniment). On écrit $x$ sous forme de fraction irréductible $\dfrac{p}{q}$. Quelle est la valeur de $q$ ?",
        "nature": "nombre",
        "reponses": ["37"],
        "acceptees": ["37"],
        "refusees": ["999", "1000", "27", "135"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "dénominateur q",
        "explication": r"""1. **Décaler la période** : le bloc a $3$ chiffres, on multiplie par $1\,000$ : $1\,000x = 135{,}135\,135\ldots$
2. **Soustraire** : $1\,000x - x = 135$, donc $999x = 135$ et $x = \dfrac{135}{999}$ (figure).
3. **Simplifier** : $135 = 27 \times 5$ et $999 = 27 \times 37$, donc $x = \dfrac{5}{37}$.

::: resultat
$x = \dfrac{5}{37}$ : $q = 37$.
:::

::: attention Erreur fréquente
Multiplier par $10$ ou $100$ : il faut décaler d'une période entière ($3$ chiffres, donc $\times 1\,000$) pour que les parties décimales s'annulent ; et ne pas oublier de simplifier $\dfrac{135}{999}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Intersections et réunions",
        "partie": _P[1],
        "enonce": r"Associer chaque ensemble à son écriture simplifiée.",
        "gauche": [
            r"$[-2\,;3] \cap {]0\,;5[}$",
            r"$[-2\,;3] \cup {]0\,;5[}$",
            r"${]{-\infty}\,;1[} \cap [1\,;4]$",
            r"${]{-\infty}\,;1]} \cup [1\,;4]$",
        ],
        "droite": [r"${]0\,;3]}$", r"${[-2\,;5[}$", r"$\varnothing$", r"${]{-\infty}\,;4]}$"],
        "explication": r"""1. **Intersection** (« et ») : on garde les réels communs aux deux intervalles ; $[-2\,;3] \cap {]0\,;5[} = {]0\,;3]}$ : $0$ est exclu par le second, $3$ est inclus dans les deux (figure).
2. **Réunion** (« ou ») : on garde les réels d'au moins un intervalle ; $[-2\,;3] \cup {]0\,;5[} = {[-2\,;5[}$.
3. **Aucun point commun** : ${]{-\infty}\,;1[}$ exclut $1$ et $[1\,;4]$ commence à $1$ : l'intersection est vide.
4. **Recollement** : ${]{-\infty}\,;1]}$ et $[1\,;4]$ se touchent en $1$ : leur réunion est ${]{-\infty}\,;4]}$.

::: resultat
${]0\,;3]}$ ; ${[-2\,;5[}$ ; $\varnothing$ ; ${]{-\infty}\,;4]}$.
:::

::: attention Erreur fréquente
Confondre « et » et « ou » : l'intersection est la partie **commune** (plus petite que chaque intervalle), la réunion **tout ce qui est couvert** (plus grande).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un intervalle sur une droite",
        "partie": _P[1],
        "enonce": r"La figure représente un intervalle $I$ sur une droite graduée. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"$-2$ appartient à $I$",
            r"$I = {]{-2}\,;3{,}5]}$",
            r"$\sqrt{10}$ appartient à $I$",
            r"$I$ contient exactement $6$ entiers relatifs",
            r"$\dfrac{7}{2}$ appartient à $I$",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Lecture des crochets** : en $-2$ le crochet est tourné vers l'extérieur, la borne est exclue ; en $3{,}5$ il est tourné vers la partie coloriée, la borne est incluse : $I = {]{-2}\,;3{,}5]}$, et $-2 \notin I$.
2. **Réels particuliers** : $3^{2} = 9 \lt 10 \lt 12{,}25 = 3{,}5^{2}$, donc $3 \lt \sqrt{10} \lt 3{,}5$ : $\sqrt{10} \in I$ ; $\dfrac{7}{2} = 3{,}5$ est la borne incluse : $\dfrac{7}{2} \in I$ (figure).
3. **Entiers** : $-1$, $0$, $1$, $2$ et $3$, soit $5$ entiers, car $-2$ est exclu et $4 \gt 3{,}5$.

::: resultat
Justes : $I = {]{-2}\,;3{,}5]}$, $\sqrt{10} \in I$ et $\dfrac{7}{2} \in I$.
:::

::: attention Erreur fréquente
Compter la borne exclue $-2$ parmi les entiers de l'intervalle : un crochet tourné vers l'extérieur signifie que la borne n'appartient pas à l'intervalle.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : valeur absolue, encadrement
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Distance entre deux réels",
        "partie": _P[2],
        "enonce": r"Quelle est la distance entre les réels $-2{,}5$ et $4$ ?",
        "choix": [r"$1{,}5$", r"$6{,}5$", r"$-6{,}5$", r"$4$"],
        "bonne": 1,
        "explication": r"""1. **Formule** : la distance entre $a$ et $b$ est $|b - a|$.
2. **Calcul** : $|4 - (-2{,}5)| = |4 + 2{,}5| = |6{,}5| = 6{,}5$ (figure).
3. **Contrôle sur la droite** : de $-2{,}5$ à $0$ il y a $2{,}5$ unités, de $0$ à $4$ il y en a $4$ : au total $6{,}5$.

::: resultat
La distance vaut $6{,}5$.
:::

::: attention Erreur fréquente
Calculer $4 - 2{,}5 = 1{,}5$ en oubliant le signe de $-2{,}5$, ou donner $-6{,}5$ : une distance n'est jamais négative.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une équation impossible",
        "partie": _P[2],
        "enonce": r"Il existe un réel $x$ tel que $|x + 4| = -2$.",
        "reponse": False,
        "explication": r"""1. **Traduction** : $|x + 4| = |x - (-4)|$ est la distance entre $x$ et $-4$.
2. **Signe** : une distance est toujours positive ou nulle : $|x + 4| \ge 0$ pour tout réel $x$ (figure).
3. **Conclusion** : $|x + 4|$ ne peut pas valoir $-2$ : l'équation n'a aucune solution.

::: resultat
Faux : l'équation $|x + 4| = -2$ n'a pas de solution.
:::

::: attention Erreur fréquente
Résoudre « mécaniquement » $x + 4 = -2$ ou $x + 4 = 2$ : avant toute chose, une valeur absolue égale à un nombre négatif est impossible.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Entiers proches de −3",
        "partie": _P[2],
        "enonce": r"Combien d'entiers relatifs $x$ vérifient $|x + 3| \lt 2{,}5$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["4", "6", "2", "3"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre d'entiers",
        "explication": r"""1. **Distance** : $|x + 3| = |x - (-3)|$ est la distance entre $x$ et $-3$ ; elle doit être strictement inférieure à $2{,}5$.
2. **Intervalle** : $-3 - 2{,}5 = -5{,}5$ et $-3 + 2{,}5 = -0{,}5$, donc $x \in {]{-5{,}5}\,;-0{,}5[}$ (figure).
3. **Entiers** : $-5$, $-4$, $-3$, $-2$ et $-1$ ; $-6$ et $0$ sont trop loin de $-3$.

::: resultat
$5$ entiers : $-5$, $-4$, $-3$, $-2$, $-1$.
:::

::: attention Erreur fréquente
Lire $|x + 3|$ comme la distance à $3$ : $x + 3 = x - (-3)$, le centre est $-3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre une inéquation avec une valeur absolue",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes de la résolution de $|x + 2{,}5| \ge 1{,}5$.",
        "etapes": [
            r"Écrire $|x + 2{,}5| = |x - (-2{,}5)|$",
            r"Traduire : la distance entre $x$ et $-2{,}5$ est supérieure ou égale à $1{,}5$",
            r"Calculer $-2{,}5 - 1{,}5 = -4$ et $-2{,}5 + 1{,}5 = -1$",
            r"Garder les réels situés à gauche de $-4$ ou à droite de $-1$, bornes comprises",
            r"Conclure : $x \in {]{-\infty}\,;-4]} \cup {[-1\,;+\infty[}$",
        ],
        "explication": r"""1. **Faire apparaître une différence** : $x + 2{,}5 = x - (-2{,}5)$, donc $|x + 2{,}5|$ est la distance entre $x$ et $-2{,}5$.
2. **Repères** : les réels à distance exactement $1{,}5$ de $-2{,}5$ sont $-4$ et $-1$.
3. **Sens de l'inégalité** : « au moins $1{,}5$ » : on s'éloigne du centre, des deux côtés (figure).
4. **Écriture** : réunion de deux intervalles, crochets fermés en $-4$ et $-1$ (inégalité large).

::: resultat
$x \in {]{-\infty}\,;-4]} \cup {[-1\,;+\infty[}$.
:::

::: attention Erreur fréquente
Répondre $[-4\,;-1]$ : cet intervalle contient les réels **proches** de $-2{,}5$, c'est la solution de $|x + 2{,}5| \le 1{,}5$, l'inégalité contraire.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrer et arrondir √7",
        "partie": _P[3],
        "enonce": r"La calculatrice affiche $\sqrt{7} \approx 2{,}645\,751\,311$. Cocher les affirmations justes.",
        "choix": [
            r"L'arrondi de $\sqrt{7}$ au centième est $2{,}65$",
            r"La troncature de $\sqrt{7}$ au centième est $2{,}65$",
            r"$2{,}645 \le \sqrt{7} \le 2{,}646$ est un encadrement d'amplitude $10^{-3}$",
            r"Arrondi à deux chiffres significatifs, $\sqrt{7}$ vaut $2{,}6$",
            r"$2{,}645\,751\,311$ est la valeur exacte de $\sqrt{7}$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Arrondi et troncature au centième** : la décimale suivante est $5$ : l'arrondi monte à $2{,}65$ ; la troncature garde $2{,}64$ sans rien changer (figure).
2. **Encadrement** : $2{,}645^{2} = 6{,}996\,025 \lt 7$ et $2{,}646^{2} = 7{,}001\,316 \gt 7$, donc $2{,}645 \le \sqrt{7} \le 2{,}646$, d'amplitude $0{,}001 = 10^{-3}$.
3. **Deux chiffres significatifs** : on garde $2{,}6$, car le chiffre suivant, $4$, ne fait pas monter.
4. **Valeur exacte** : $\sqrt{7}$ est irrationnel, son écriture décimale est illimitée ; l'écran n'en montre qu'une valeur approchée.

::: resultat
Justes : arrondi au centième $2{,}65$, encadrement d'amplitude $10^{-3}$, $2{,}6$ à deux chiffres significatifs.
:::

::: attention Erreur fréquente
Confondre troncature et arrondi : la troncature coupe sans regarder la suite ($2{,}64$), l'arrondi tient compte de la décimale suivante ($2{,}65$).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : arrondir, réflexes du chapitre
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les chiffres significatifs",
        "partie": _P[3],
        "enonce": r"Combien de chiffres significatifs le nombre $0{,}030\,40$ comporte-t-il ?",
        "choix": [r"$3$", r"$4$", r"$5$", r"$6$"],
        "bonne": 1,
        "explication": r"""1. **Point de départ** : on compte à partir du premier chiffre non nul, ici le $3$ ; les zéros de tête ($0{,}0$) ne comptent pas.
2. **Comptage** : $3$, $0$, $4$, $0$ : le zéro entre $3$ et $4$ compte, et le zéro final aussi, car il indique la précision (figure).
3. **Total** : $4$ chiffres significatifs.

::: resultat
$0{,}030\,40$ a $4$ chiffres significatifs.
:::

::: attention Erreur fréquente
Compter les zéros de tête ($6$) ou oublier le zéro final ($3$) : un zéro écrit à la fin d'un nombre décimal indique une précision, il est significatif.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Rationnel et décimal",
        "partie": _P[4],
        "enonce": r"Tout nombre rationnel est un nombre décimal.",
        "reponse": False,
        "explication": r"""1. **Inclusion** : $\mathbb{D} \subset \mathbb{Q}$ : tout décimal est rationnel, car $\dfrac{k}{10^{n}}$ est un quotient d'entiers.
2. **Contre-exemple** : $\dfrac{1}{3}$ est rationnel, mais pas décimal : son écriture décimale $0{,}333\ldots$ est illimitée (figure).
3. **Conclusion** : la réciproque de l'inclusion est fausse ; un seul contre-exemple suffit à le prouver.

::: resultat
Faux : $\dfrac{1}{3}$ est rationnel mais pas décimal.
:::

::: attention Erreur fréquente
Retourner une inclusion : « tout décimal est rationnel » est vrai, « tout rationnel est décimal » est faux.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vitesse d'un randonneur",
        "partie": _P[3],
        "enonce": r"Un randonneur parcourt $12{,}4$ km en $3$ h $10$ min. Calculer sa vitesse moyenne en km/h, en donnant le résultat avec trois chiffres significatifs, comme la distance.",
        "nature": "nombre",
        "reponses": ["3,92"],
        "acceptees": ["3,92"],
        "refusees": ["4", "3,91", "3,9", "4,00"],
        "tolerance": 0.004,
        "unite": "km/h",
        "placeholder": "vitesse moyenne",
        "explication": r"""1. **Durée en heures** : $10$ min $= \dfrac{10}{60}$ h $= \dfrac{1}{6}$ h, donc $3$ h $10$ min $= \dfrac{19}{6}$ h, et non $3{,}10$ h.
2. **Vitesse** : $v = 12{,}4 \div \dfrac{19}{6} = \dfrac{12{,}4 \times 6}{19} = \dfrac{74{,}4}{19} \approx 3{,}915\,8$ km/h (figure).
3. **Arrondi** : trois chiffres significatifs ; le chiffre suivant, $5$, fait monter : $3{,}92$ km/h.

::: resultat
$v \approx 3{,}92$ km/h.
:::

::: attention Erreur fréquente
Écrire $3$ h $10$ min $= 3{,}10$ h : une heure compte $60$ minutes, pas $100$ ; on trouverait $4{,}00$ km/h.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Troncatures et arrondis de 2/7",
        "partie": _P[3],
        "enonce": r"On a $\dfrac{2}{7} = 0{,}285\,714\,2\ldots$ Associer chaque demande à son résultat.",
        "gauche": [
            r"Troncature de $\dfrac{2}{7}$ au centième",
            r"Arrondi de $\dfrac{2}{7}$ au centième",
            r"Arrondi de $\dfrac{2}{7}$ au millième",
            r"Troncature de $\dfrac{2}{7}$ au millième",
        ],
        "droite": [r"$0{,}28$", r"$0{,}29$", r"$0{,}286$", r"$0{,}285$"],
        "explication": r"""1. **Troncatures** : on coupe sans rien changer : $0{,}28$ au centième, $0{,}285$ au millième.
2. **Arrondi au centième** : la décimale suivante est $5$ : on monte : $0{,}29$ (figure).
3. **Arrondi au millième** : la décimale suivante est $7$ : on monte : $0{,}286$.

::: resultat
Troncatures : $0{,}28$ et $0{,}285$ ; arrondis : $0{,}29$ et $0{,}286$.
:::

::: attention Erreur fréquente
Arrondir en deux temps ($0{,}2857 \to 0{,}286 \to 0{,}29$) : ici le résultat est le même, mais en général on arrondit directement à partir de la valeur complète.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Troncature et arrondi en Python",
        "partie": _P[4],
        "enonce": r"""On exécute ce programme.

```python
x = 5 / 3
t = int(x * 100) / 100
a = round(x, 2)
print(t, a)
```

Il affiche `1.66 1.67`. Cocher les affirmations justes.""",
        "choix": [
            r"`t` est la troncature de $\dfrac{5}{3}$ au centième",
            r"`a` est l'arrondi de $\dfrac{5}{3}$ au centième",
            r"Le programme prouve que $\dfrac{5}{3}$ est un nombre décimal",
            r"$t \le \dfrac{5}{3} \lt t + 0{,}01$",
            r"Pour tout nombre `x`, `a` est strictement plus grand que `t`",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Troncature** : `x * 100` vaut $166{,}66\ldots$ ; `int` garde la partie entière, $166$, puis on divise par $100$ : `t` $= 1{,}66$, la troncature au centième.
2. **Arrondi** : `round(x, 2)` donne le nombre à deux décimales le plus proche : $1{,}67$ (figure).
3. **Encadrement** : la troncature vérifie $1{,}66 \le \dfrac{5}{3} \lt 1{,}67$ : juste. L'affichage ne prouve rien sur la nature : $\dfrac{5}{3} = 1{,}666\ldots$ n'est pas décimal ($3$ au dénominateur).
4. **Cas d'égalité** : pour `x = 1.234`, troncature et arrondi au centième valent tous deux $1{,}23$ : l'affirmation « `a` est toujours strictement plus grand que `t` » est fausse.

::: resultat
Justes : `t` troncature, `a` arrondi au centième, $t \le \dfrac{5}{3} \lt t + 0{,}01$.
:::

::: attention Erreur fréquente
Prendre l'affichage d'un ordinateur pour une valeur exacte : un programme travaille avec des valeurs approchées, il ne montre jamais toutes les décimales d'un nombre comme $\dfrac{5}{3}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ensembles de nombres et intervalles",
        "intro": "Nature d'une fraction, un décimal caché, une écriture périodique, intersections et réunions, lire un intervalle.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Valeur absolue et encadrement",
        "intro": "Une distance, une équation impossible, des entiers proches de −3, une inéquation avec valeur absolue, encadrer √7.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Arrondir sans se tromper",
        "intro": "Chiffres significatifs, rationnel ou décimal, la vitesse d'un randonneur, troncatures et arrondis, un programme Python.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
