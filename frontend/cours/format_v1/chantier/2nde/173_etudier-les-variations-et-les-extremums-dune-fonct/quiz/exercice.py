# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Étudier les variations et les extremums d'une fonction » (notion 173).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Dans une plaque de carton de 16 cm sur 10 cm, on découpe aux quatre coins un carré de côté x cm et l'on relève
les bords : boîte sans couvercle de volume V(x) = x(16 − 2x)(10 − 2x) cm³, pour x ∈ [0 ; 5].
Domaine (10 − 2x ≥ 0) ; V non monotone sur [0 ; 5] ; maximum sur [3 ; 5] = V(3) = 120 ; longueur du fond
L(x) = 16 − 2x affine (m = −2) ; balayage de pas 0,5 → 144.0 ; démonstration 144 − V(x) = 4(x − 2)²(9 − x) ≥ 0 ;
comparer V(1,5) et V(2,5) (pas dans un même intervalle de monotonie) ; bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Sens de variation",
    "Tableau de variations et extremums",
    "Fonctions affines",
    "Variations des fonctions de référence",
    "Approcher un maximum avec Python",
    "Problèmes d’optimisation",
    "Longueur approchée d’une courbe",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la boîte sans couvercle",
    "intro": "Une épreuve en 8 questions : domaine, sens de variation, extremum sur un intervalle, fonction affine, balayage en Python, démonstration d'un maximum, comparaison d'images, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _V, _VI, _VIII],
    "contexte": r"""Dans une plaque de carton rectangulaire de $16$ cm sur $10$ cm, on découpe aux quatre coins un carré de côté $x$ cm, puis on relève les bords pour obtenir une boîte sans couvercle (figure). Son volume, en cm$^3$, est $V(x) = x(16 - 2x)(10 - 2x)$, pour $x \in [0\,;5]$. La courbe de $V$ est tracée sous le patron.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le domaine d'étude",
            "partie": _VI,
            "enonce": r"Pourquoi le côté $x$ des carrés est-il pris dans $[0\,;5]$ ?",
            "choix": [
                r"Le fond mesure $10 - 2x$ cm de large, longueur qui doit rester positive ou nulle",
                r"Le fond mesure $16 - 2x$ cm de long, longueur qui doit rester positive ou nulle",
                r"Le volume de la boîte ne peut pas dépasser $5$ cm$^3$",
                r"Il faut que $16 - 2x \ge 10 - 2x$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les dimensions du fond** : on retire $x$ de chaque côté, donc le fond mesure $16 - 2x$ sur $10 - 2x$ (figure).
2. **Les contraintes** : $x \ge 0$ (une longueur) ; $10 - 2x \ge 0 \iff x \le 5$ ; $16 - 2x \ge 0 \iff x \le 8$.
3. **La plus forte** : $x \le 5$ entraîne $x \le 8$ ; c'est donc la largeur $10 - 2x$ qui limite $x$.

::: resultat
$x \in [0\,;5]$ parce que la largeur du fond, $10 - 2x$, doit rester positive ou nulle.
:::

::: attention Erreur fréquente
Ne regarder que la grande dimension : $16 - 2x \ge 0$ donne seulement $x \le 8$, et pour $x = 6$ la largeur serait $-2$ cm.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Lire le sens de variation",
            "partie": _I,
            "enonce": r"D'après la courbe, la fonction $V$ est croissante sur $[0\,;5]$.",
            "reponse": False,
            "explication": r"""1. **Lecture** : la courbe monte de $x = 0$ à $x = 2$, puis descend de $x = 2$ à $x = 5$ (figure).
2. **Contre-exemple** : $2 \lt 3$ mais $V(2) = 2 \times 12 \times 6 = 144$ et $V(3) = 3 \times 10 \times 4 = 120$, donc $V(2) \gt V(3)$.
3. **Conclusion** : $V$ est croissante sur $[0\,;2]$ et décroissante sur $[2\,;5]$, pas croissante sur tout $[0\,;5]$.

::: resultat
Faux : $V$ est croissante sur $[0\,;2]$, puis décroissante sur $[2\,;5]$.
:::

::: attention Erreur fréquente
Conclure à partir des seules bornes : $V(0) = V(5) = 0$ ne dit rien du sens de variation entre les deux.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Un maximum sur un intervalle",
            "partie": _II,
            "enonce": r"On admet que $V$ est croissante sur $[0\,;2]$ et décroissante sur $[2\,;5]$. Quel est le maximum de $V$ sur l'intervalle $[3\,;5]$ ?",
            "nature": "nombre",
            "reponses": ["120"],
            "acceptees": ["120"],
            "refusees": ["144", "3", "0", "5"],
            "tolerance": 0,
            "unite": "cm³",
            "placeholder": "maximum",
            "explication": r"""1. **Sens de variation sur $[3\,;5]$** : $[3\,;5]$ est contenu dans $[2\,;5]$, où $V$ est décroissante.
2. **Où est le maximum** : une fonction décroissante est la plus grande à la borne de gauche, ici en $x = 3$ (figure).
3. **Calcul** : $V(3) = 3 \times (16 - 6) \times (10 - 6) = 3 \times 10 \times 4 = 120$.

::: resultat
Sur $[3\,;5]$, le maximum de $V$ est $120$ cm$^3$, atteint en $x = 3$.
:::

::: attention Erreur fréquente
Répondre $144$, le maximum sur $[0\,;5]$ : il est atteint en $2$, qui n'est pas dans $[3\,;5]$. Un extremum dépend de l'intervalle.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Une fonction affine",
            "partie": _III,
            "enonce": r"La longueur du fond, $L(x) = 16 - 2x$, est une fonction affine de $x$ : quand $x$ augmente de $1$ cm, $L(x)$ diminue de $2$ cm.",
            "reponse": True,
            "explication": r"""1. **Forme affine** : $L(x) = -2x + 16$, de la forme $mx + p$ avec $m = -2$ et $p = 16$.
2. **Taux d'accroissement** : quand $x$ augmente de $1$, $L(x)$ varie de $m = -2$ : par exemple $L(1) = 14$ et $L(2) = 12$ (figure).
3. **Sens de variation** : $m = -2 \lt 0$, donc $L$ est strictement décroissante, de $L(0) = 16$ à $L(5) = 6$.

::: resultat
Vrai : $L$ est affine de coefficient directeur $-2$, elle diminue de $2$ cm quand $x$ augmente de $1$ cm.
:::

::: attention Erreur fréquente
Croire que $L$ diminue de $1$ : on découpe un carré à chaque bout de la longueur, donc $x$ est retiré deux fois.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Un balayage en Python",
            "partie": _V,
            "enonce": r"""On cherche le volume maximal avec ce programme :

```python
def V(x):
    return x*(16-2*x)*(10-2*x)

m = V(0)
for k in range(1, 11):
    x = k / 2
    if V(x) > m:
        m = V(x)
print(m)
```

Qu'affiche le programme ?""",
            "choix": [r"`144.0`", r"`2.0`", r"`137.5`", r"`120.0`"],
            "bonne": 0,
            "explication": r"""1. **Valeurs testées** : $x = \dfrac{k}{2}$ pour $k$ de $1$ à $10$, soit $0{,}5$ ; $1$ ; $1{,}5$ ; … ; $5$ (pas $0{,}5$), en plus de $0$.
2. **Plus grande image** : $V(1{,}5) = 136{,}5$, $V(2) = 144$, $V(2{,}5) = 137{,}5$ ; aucune autre ne dépasse $144$ (figure).
3. **Affichage** : `m` garde la plus grande image rencontrée, $144$, écrite `144.0` car `k / 2` est un nombre décimal.

::: resultat
Le programme affiche `144.0` ; ici le balayage tombe sur $x = 2$, il donne donc le maximum exact.
:::

::: attention Erreur fréquente
Répondre `2.0` : le programme mémorise la plus grande **image** `m`, pas la valeur de $x$ où elle est atteinte.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Démontrer le maximum",
            "partie": _VI,
            "enonce": r"On admet que, pour tout réel $x$, $144 - V(x) = 4(x - 2)^2(9 - x)$. Remettre dans l'ordre la démonstration du volume maximal.",
            "etapes": [
                r"Variable et domaine : $x$, côté des carrés, dans $[0\,;5]$",
                r"Grandeur à optimiser : $V(x) = x(16 - 2x)(10 - 2x)$",
                r"Comparaison à $144$ : sur $[0\,;5]$, $(x - 2)^2 \ge 0$ et $9 - x \gt 0$, donc $144 - V(x) \ge 0$",
                r"Égalité : $144 - V(x) = 0$ seulement pour $x = 2$, et $V(2) = 2 \times 12 \times 6 = 144$",
                r"Conclusion : le volume maximal est $144$ cm$^3$, pour des carrés de $2$ cm de côté",
            ],
            "explication": r"""1. **Modéliser** : on fixe la variable $x \in [0\,;5]$, puis on exprime le volume $V(x)$.
2. **Majorer** : un carré est positif et $9 - x \ge 4 \gt 0$ sur $[0\,;5]$ ; le produit $4(x - 2)^2(9 - x)$ est positif, donc $V(x) \le 144$ (figure).
3. **Atteindre et conclure** : la majoration est une égalité pour $x = 2$ seulement ; on donne la valeur de $x$ **et** le volume.

::: resultat
Ordre : variable et domaine, volume $V(x)$, comparaison à $144$, égalité en $x = 2$, conclusion ($144$ cm$^3$ pour $x = 2$ cm).
:::

::: attention Erreur fréquente
S'arrêter à $V(x) \le 144$ : il faut aussi montrer que $144$ est **atteint** ($V(2) = 144$), sinon ce n'est qu'un majorant.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Comparer deux images",
            "partie": _II,
            "enonce": r"Que peut-on dire de $V(1{,}5)$ et de $V(2{,}5)$ ?",
            "choix": [
                r"Le tableau de variations ne permet pas de conclure ; le calcul donne $V(1{,}5) \lt V(2{,}5)$",
                r"$V(1{,}5) \lt V(2{,}5)$, car $V$ est croissante et $1{,}5 \lt 2{,}5$",
                r"$V(1{,}5) = V(2{,}5)$, car $1{,}5$ et $2{,}5$ sont à égale distance de $2$",
                r"$V(1{,}5) \gt V(2{,}5)$, car $V$ est décroissante sur $[2\,;5]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le tableau** : $1{,}5$ est dans $[0\,;2]$ (croissante) et $2{,}5$ dans $[2\,;5]$ (décroissante) ; ils ne sont pas dans un même intervalle de monotonie, le tableau ne suffit pas.
2. **Le calcul** : $V(1{,}5) = 1{,}5 \times 13 \times 7 = 136{,}5$ et $V(2{,}5) = 2{,}5 \times 11 \times 5 = 137{,}5$ (figure).
3. **Conclusion** : $V(1{,}5) \lt V(2{,}5)$, de peu : la courbe n'est pas symétrique autour de $x = 2$.

::: resultat
Le tableau ne permet pas de conclure ; le calcul donne $V(1{,}5) = 136{,}5 \lt V(2{,}5) = 137{,}5$.
:::

::: attention Erreur fréquente
Supposer la courbe symétrique autour du sommet, comme une parabole : $V$ n'est pas une fonction du second degré.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur la boîte",
            "partie": _VIII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le volume maximal de la boîte est $144$ cm$^3$, atteint pour $x = 2$",
                r"Le maximum de $V$ sur $[0\,;5]$ est $2$",
                r"$V$ est décroissante sur $[2\,;5]$",
                r"Un balayage de pas $0{,}3$ à partir de $0$ aurait aussi affiché exactement $144$",
                r"Sur $[0\,;5]$, le minimum de $V$ est $0$, atteint en $0$ et en $5$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Maximum** : $V(x) \le 144$ et $V(2) = 144$ : le maximum est $144$ (une valeur de $V$), atteint en $x = 2$ (une valeur de $x$) ; « le maximum est $2$ » est faux.
2. **Variations** : $V$ est décroissante sur $[2\,;5]$ : vrai (figure).
3. **Balayage de pas $0{,}3$** : $2$ n'est pas un multiple de $0{,}3$ ; les valeurs les plus proches donnent $V(1{,}8) = 142{,}848$ et $V(2{,}1) = 143{,}724$, moins que $144$ : faux.
4. **Minimum** : $V(x) \ge 0$ sur $[0\,;5]$ et $V(0) = V(5) = 0$ : vrai.

::: resultat
Vraies : volume maximal $144$ cm$^3$ pour $x = 2$ ; $V$ décroissante sur $[2\,;5]$ ; minimum $0$, atteint en $0$ et en $5$.
:::

::: attention Erreur fréquente
Confondre le maximum (une valeur de $V$) et l'endroit où il est atteint (une valeur de $x$).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
