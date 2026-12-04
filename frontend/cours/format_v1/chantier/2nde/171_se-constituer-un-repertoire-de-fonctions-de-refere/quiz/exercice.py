# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Se constituer un répertoire de fonctions de référence » (notion 171).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Des boîtes cubiques d'arête a (dm, a > 0) : aire d'une face a², volume a³, prix P(a) = 4a + 1, contrôle
|a − 2| ≤ 0,05. Prix > 13 € ⟺ a > 3 ; face de 6,25 dm² → a = 2,5 (on écarte −2,5) ; volume 0,343 → a = 0,7 ;
a = 0,8 : volume 0,512 < aire 0,64 ; plus petite arête acceptée 1,95 ; encadrement 3,8025 ≤ a² ≤ 4,2025 ;
balayage de √6 → (2,4 ; 2,5) ; bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Les fonctions affines",
    "La fonction carré",
    "La fonction inverse",
    "La fonction valeur absolue",
    "Pour aller plus loin : la fonction racine carrée",
    "Pour aller plus loin : la fonction cube",
    r"Comparer des images, résoudre $f(x) = k$ et $f(x) \lt k$",
    r"Comparer $x$, $x^2$ et $x^3$ pour $x \ge 0$",
    r"Algorithme : encadrer $\sqrt{2}$ par balayage",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX, _X = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les boîtes cubiques",
    "intro": "Une épreuve en 8 questions : prix affine, aire et volume, arête, contrôle de qualité, encadrement, balayage, bilan.",
    "duree": 30,
    "parties": [_I, _II, _IV, _VI, _VII, _VIII, _IX, _X],
    "contexte": r"""Une entreprise fabrique des boîtes cubiques en carton. On note $a$ l'arête d'une boîte, en dm ($a \gt 0$) : une face a pour aire $a^2$ (en dm$^2$) et la boîte a pour volume $a^3$ (en dm$^3$) (figure). Le prix de vente d'une boîte est $P(a) = 4a + 1$ euros. Une boîte est acceptée au contrôle lorsque $\lvert a - 2 \rvert \le 0{,}05$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le prix de vente",
            "partie": _I,
            "enonce": r"Pour quelles arêtes le prix de vente dépasse-t-il $13$ € ?",
            "choix": [r"$a \gt 3$", r"$a \lt 3$", r"$a \gt 3{,}5$", r"$a \gt 12$"],
            "bonne": 0,
            "explication": r"""1. **Inéquation** : $P(a) \gt 13 \iff 4a + 1 \gt 13 \iff 4a \gt 12$.
2. **Division** : on divise par $4 \gt 0$, le sens ne change pas : $a \gt 3$.
3. **Contrôle** : $P(3) = 13$ et $P$ est croissante ($m = 4 \gt 0$) : au-delà de $3$ dm, le prix dépasse $13$ € (figure).

::: resultat
$a \gt 3$ : une arête de plus de $3$ dm.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu de le retrancher : $\dfrac{13 + 1}{4} = 3{,}5$ est faux ; on isole d'abord $4a$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'arête à partir de l'aire d'une face",
            "partie": _II,
            "enonce": r"Une boîte dont une face a pour aire $6{,}25$ dm$^2$ a pour arête $2{,}5$ dm.",
            "reponse": True,
            "explication": r"""1. **Équation** : $a^2 = 6{,}25$ a deux solutions, $-2{,}5$ et $2{,}5$, car $2{,}5^2 = 6{,}25$.
2. **Contexte** : une arête est positive ($a \gt 0$), on garde $a = 2{,}5$.
3. **Lecture** : sur la parabole tracée pour $a \ge 0$, la droite $y = 6{,}25$ est atteinte en $a = 2{,}5$ (figure).

::: resultat
Vrai : $a = 2{,}5$ dm.
:::

::: attention Erreur fréquente
Diviser l'aire par $2$ ($3{,}125$) : l'aire d'un carré est le carré du côté, pas son double.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'arête à partir du volume",
            "partie": _VI,
            "enonce": r"Une boîte a pour volume $0{,}343$ dm$^3$. Quelle est son arête, en dm ?",
            "nature": "nombre",
            "reponses": ["0,7"],
            "acceptees": ["0,7", "0,70"],
            "refusees": ["0,343", "0,07", "0,114", "7"],
            "tolerance": 0,
            "unite": "dm",
            "placeholder": "arête en dm",
            "explication": r"""1. **Équation** : $a^3 = 0{,}343$ ; la fonction cube est croissante sur $\mathbb{R}$, l'équation a une seule solution.
2. **Recherche** : $7^3 = 343$, donc $0{,}7^3 = \dfrac{343}{1\,000} = 0{,}343$.
3. **Conclusion** : $a = 0{,}7$ dm, soit $7$ cm (figure).

::: resultat
$a = 0{,}7$ dm.
:::

::: attention Erreur fréquente
Diviser le volume par $3$ ($\approx 0{,}114$) : le volume est le cube de l'arête, pas son triple.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Volume et aire d'une petite boîte",
            "partie": _VIII,
            "enonce": r"Pour une boîte d'arête $0{,}8$ dm, le nombre qui mesure le volume (en dm$^3$) est plus grand que celui qui mesure l'aire d'une face (en dm$^2$).",
            "reponse": False,
            "explication": r"""1. **Comparer $a^3$ et $a^2$** : $a^3 - a^2 = a^2(a - 1)$ a le signe de $a - 1$, car $a^2 \gt 0$.
2. **Pour $a = 0{,}8$** : $a - 1 \lt 0$, donc $a^3 \lt a^2$ : $0{,}8^3 = 0{,}512 \lt 0{,}8^2 = 0{,}64$.
3. **Bilan** : le volume dépasse l'aire d'une face seulement pour $a \gt 1$ ; la courbe de $a^3$ passe au-dessus de celle de $a^2$ après le point $(1\,;1)$ (figure).

::: resultat
Faux : $0{,}512 \lt 0{,}64$.
:::

::: attention Erreur fréquente
Croire qu'une puissance plus grande donne toujours un nombre plus grand : sur $[0\,;1]$, c'est l'inverse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le contrôle de qualité",
            "partie": _IV,
            "enonce": r"Quelle est la plus petite arête, en dm, d'une boîte acceptée au contrôle ?",
            "nature": "nombre",
            "reponses": ["1,95"],
            "acceptees": ["1,95"],
            "refusees": ["2,05", "0,05", "1,5", "2"],
            "tolerance": 0,
            "unite": "dm",
            "placeholder": "arête en dm",
            "explication": r"""1. **Distance** : $\lvert a - 2 \rvert \le 0{,}05$ signifie que $a$ est à distance au plus $0{,}05$ de $2$.
2. **Intervalle** : $2 - 0{,}05 \le a \le 2 + 0{,}05$, soit $1{,}95 \le a \le 2{,}05$.
3. **Conclusion** : la plus petite arête acceptée est $1{,}95$ dm (figure).

::: resultat
$1{,}95$ dm : les boîtes acceptées ont une arête dans $[1{,}95\,;2{,}05]$.
:::

::: attention Erreur fréquente
Répondre $0{,}05$, qui est l'écart toléré, ou $2{,}05$, qui est la plus grande arête acceptée.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Encadrer l'aire d'une face",
            "partie": _VII,
            "enonce": r"On veut encadrer l'aire d'une face d'une boîte acceptée. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"Une boîte acceptée vérifie $1{,}95 \le a \le 2{,}05$",
                r"Ces nombres sont dans $[0\,;+\infty[$, où la fonction carré est croissante",
                r"Elle conserve l'ordre : $1{,}95^2 \le a^2 \le 2{,}05^2$",
                r"L'aire d'une face vérifie $3{,}8025 \le a^2 \le 4{,}2025$ (en dm$^2$)",
            ],
            "explication": r"""1. **Encadrement de $a$** : d'après le contrôle, $1{,}95 \le a \le 2{,}05$.
2. **Variations** : sur $[0\,;+\infty[$, la fonction carré est croissante, elle conserve l'ordre.
3. **Calcul** : $1{,}95^2 = 3{,}8025$ et $2{,}05^2 = 4{,}2025$ (figure).

::: resultat
$3{,}8025 \le a^2 \le 4{,}2025$ : l'aire d'une face est comprise entre $3{,}8025$ et $4{,}2025$ dm$^2$.
:::

::: attention Erreur fréquente
Élever au carré un encadrement sans vérifier le signe des nombres : avec des nombres négatifs, l'ordre s'inverse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un balayage pour l'arête",
            "partie": _IX,
            "enonce": r"""Pour trouver l'arête d'une boîte dont une face a pour aire $6$ dm$^2$, on lance ce balayage :

```python
a = 2
while a**2 < 6:
    a = a + 0.1
b = round(a - 0.1, 1)
print(b, round(a, 1))
```

Qu'affiche le programme ?""",
            "choix": [r"$2{,}4$ et $2{,}5$", r"$2{,}5$ et $2{,}6$", r"$2{,}3$ et $2{,}4$", r"$2{,}44$ et $2{,}45$"],
            "bonne": 0,
            "explication": r"""1. **Tours de boucle** : $2{,}3^2 = 5{,}29 \lt 6$ et $2{,}4^2 = 5{,}76 \lt 6$, la boucle continue jusqu'à $a = 2{,}5$.
2. **Arrêt** : $2{,}5^2 = 6{,}25 \ge 6$, la boucle s'arrête à $a = 2{,}5$.
3. **Affichage** : $a - 0{,}1 = 2{,}4$ puis $a = 2{,}5$, donc $2{,}4 \lt \sqrt{6} \lt 2{,}5$ (figure).

::: resultat
Le programme affiche $2{,}4$ et $2{,}5$ : l'arête est comprise entre $2{,}4$ et $2{,}5$ dm.
:::

::: attention Erreur fréquente
Prendre pour borne inférieure la valeur qui arrête la boucle : c'est la borne supérieure ; la borne inférieure est la valeur précédente.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur les boîtes",
            "partie": _X,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Une boîte de volume $1{,}728$ dm$^3$ a pour arête $1{,}2$ dm",
                r"Une boîte acceptée au contrôle coûte au plus $9{,}20$ €",
                r"Doubler l'arête double le volume",
                r"Une face d'aire $4$ dm$^2$ correspond à une arête de $2$ dm ou de $-2$ dm",
                r"Une boîte d'arête $2{,}08$ dm est acceptée au contrôle",
            ],
            "bonnes": [0, 1],
            "explication": r"""1. **Volume** : $1{,}2^3 = 1{,}728$ et l'équation $a^3 = 1{,}728$ a une seule solution : vrai.
2. **Prix** : $P$ est croissante ($m = 4 \gt 0$) et $a \le 2{,}05$, donc $P(a) \le P(2{,}05) = 4 \times 2{,}05 + 1 = 9{,}2$ : vrai.
3. **Doubler l'arête** : $(2a)^3 = 8a^3$, le volume est multiplié par $8$ : faux.
4. **Face d'aire $4$** : $a^2 = 4$ donne $a = -2$ ou $a = 2$, mais une arête est positive : seule $a = 2$ convient, faux.
5. **Contrôle** : $\lvert 2{,}08 - 2 \rvert = 0{,}08 \gt 0{,}05$, la boîte est refusée : faux (figure).

::: resultat
Vraies : arête $1{,}2$ dm pour un volume de $1{,}728$ dm$^3$ ; prix au plus $9{,}20$ €.
:::

::: attention Erreur fréquente
Penser que le volume est proportionnel à l'arête : il varie comme son cube.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
