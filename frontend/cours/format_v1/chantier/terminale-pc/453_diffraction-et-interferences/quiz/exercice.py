# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Diffraction et interférences » (notion 453).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Plaque à deux fentes : b = 0,350 mm, a = 70 µm (inconnue), D = 2,10 m, laser bleu de 450 nm (étiquette effacée) ;
i = λD/b = 2,70 mm ; 9 franges brillantes dans la tache centrale, 8 interfranges = 21,6 mm ; ordres ±5 éteints car
λD/a = 5 i (2b/a = 10) ; tache d'une fente seule : L = 2λD/a = 27,0 mm ; point P à 4,05 mm : δ = 675 nm = 1,5 λ.
La photographie de l'énoncé est en noir et blanc pour ne pas donner la couleur du laser. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la plaque à deux fentes",
    "intro": "Une épreuve type bac en 8 questions : relations de la diffraction et des interférences, interfrange, identification d'un laser, différence de marche, largeur des fentes et tache de diffraction.",
    "duree": 25,
    "parties": [
        "La diffraction",
        "Les interférences",
        "Les fentes d’Young",
    ],
    "contexte": r"""Au laboratoire, une plaque porte deux fentes identiques, de largeur $a$ inconnue, dont les centres sont distants de $b = 0{,}350\ \mathrm{mm}$. On l'éclaire avec un laser dont l'étiquette est effacée ; l'écran est à $D = 2{,}10\ \mathrm{m}$ de la plaque (figure).

- **Observation** : des franges équidistantes apparaissent à l'intérieur d'une tache de diffraction. Dans la tache centrale, on compte $9$ franges brillantes ; la distance entre les centres des deux franges extrêmes vaut $21{,}6\ \mathrm{mm}$. Les franges brillantes suivantes, d'ordre $\pm 5$, sont absentes.
- **Document** : lasers du laboratoire : violet $405\ \mathrm{nm}$ ; bleu $450\ \mathrm{nm}$ ; vert $520\ \mathrm{nm}$ ; rouge $635\ \mathrm{nm}$.
- Au point de l'écran d'abscisse $x$ (mesurée depuis le centre), la différence de marche vaut $\delta = \dfrac{b\,x}{D}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "associer",
            "niveau": "Découverte",
            "theme": "Les bonnes relations",
            "partie": "Les fentes d’Young",
            "enonce": r"Associer chaque grandeur à son expression ($\lambda$ : longueur d'onde ; $a$ : largeur d'une fente ; $b$ : distance entre les fentes ; $D$ : distance des fentes à l'écran ; $k$ : entier).",
            "gauche": [
                r"Largeur $L$ de la tache centrale de diffraction d'une fente",
                r"Interfrange $i$",
                r"Angle caractéristique de diffraction $\theta$",
                r"Abscisse $x_k$ de la frange brillante d'ordre $k$",
            ],
            "droite": [
                r"$\dfrac{2\,\lambda\,D}{a}$",
                r"$\dfrac{\lambda\,D}{b}$",
                r"$\dfrac{\lambda}{a}$",
                r"$k\,\dfrac{\lambda\,D}{b}$",
            ],
            "explication": r"""1. **Diffraction par une fente** : l'angle caractéristique vaut $\theta = \dfrac{\lambda}{a}$ ; la demi-tache est vue sous cet angle depuis la fente, d'où $\dfrac{L}{2} = D\,\theta$ et $L = \dfrac{2\,\lambda\,D}{a}$.
2. **Franges brillantes** : $\delta = \dfrac{b\,x}{D} = k\,\lambda$ donne $x_k = k\,\dfrac{\lambda\,D}{b}$.
3. **Interfrange** : écart entre deux franges brillantes voisines, $i = x_{k+1} - x_k = \dfrac{\lambda\,D}{b}$.

::: resultat
$L$ : $\dfrac{2\lambda D}{a}$ ; $i$ : $\dfrac{\lambda D}{b}$ ; $\theta$ : $\dfrac{\lambda}{a}$ ; $x_k$ : $k\,\dfrac{\lambda D}{b}$.
:::

::: attention Erreur fréquente
Mettre $a$ dans l'interfrange ou $b$ dans la tache de diffraction : $a$, la largeur d'une fente, règle la diffraction ; $b$, la distance entre les fentes, règle les interférences.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La frange centrale",
            "partie": "Les interférences",
            "enonce": r"Au centre $O$ de l'écran, sur la médiatrice des deux fentes, la frange est brillante, quelle que soit la longueur d'onde du laser.",
            "reponse": True,
            "explication": r"""1. **Distances** : $O$ est sur la médiatrice des deux fentes $S_1$ et $S_2$ ; il est à la même distance des deux : $d_1 = d_2$ (figure).
2. **Différence de marche** : $\delta = d_2 - d_1 = 0$ ; c'est aussi $\delta = \dfrac{b\,x}{D}$ pour $x = 0$.
3. **Condition** : $\delta = 0 = 0 \times \lambda$ : interférences constructives, d'ordre $k = 0$, pour **toutes** les longueurs d'onde.

::: resultat
Vrai : la frange centrale, d'ordre $0$, est toujours brillante.
:::

::: attention Erreur fréquente
Croire que la nature de la frange centrale dépend de $\lambda$ : seules les autres franges changent de place avec la longueur d'onde. C'est pourquoi, en lumière blanche, la frange centrale est blanche.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La démarche de mesure",
            "partie": "Les fentes d’Young",
            "enonce": r"Remettre dans l'ordre les étapes qui permettent de trouver la longueur d'onde du laser.",
            "etapes": [
                r"Mesurer la distance entre les centres des franges brillantes extrêmes et compter les interfranges qui les séparent",
                r"Diviser cette distance par le nombre d'interfranges : on obtient $i$",
                r"Exprimer $\lambda$ à partir de $i = \dfrac{\lambda\,D}{b}$ et calculer $\lambda = \dfrac{i\,b}{D}$, toutes les longueurs en mètres",
                r"Convertir le résultat en nanomètres",
                r"Comparer la valeur obtenue aux longueurs d'onde du document",
            ],
            "explication": r"""1. **Mesure sur l'écran** : on mesure la plus grande longueur possible, entre les franges extrêmes, et on compte les intervalles.
2. **Interfrange** : on divise par le nombre d'**intervalles**, ce qui divise aussi l'erreur de lecture.
3. **Calcul** : $i = \dfrac{\lambda D}{b}$ donne $\lambda = \dfrac{i\,b}{D}$, en mètres.
4. **Conversion** : les longueurs d'onde du document sont en nanomètres ($1\ \mathrm{nm} = 10^{-9}\ \mathrm{m}$).
5. **Conclusion** : la comparaison au document identifie le laser.

::: resultat
Mesure et comptage, puis $i$, puis $\lambda = \dfrac{i\,b}{D}$, puis conversion en nanomètres, puis comparaison au document.
:::

::: attention Erreur fréquente
Mesurer une seule interfrange : l'erreur de lecture de la règle, environ $0{,}5\ \mathrm{mm}$, serait comparable à $i$ ; en mesurant sur plusieurs interfranges, elle est divisée par leur nombre.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'interfrange",
            "partie": "Les fentes d’Young",
            "enonce": r"Calculer l'interfrange $i$, en millimètres, à partir de l'observation de l'écran.",
            "nature": "nombre",
            "reponses": ["2.70"],
            "placeholder": "en mm",
            "tolerance": 0.02,
            "acceptees": ["2.7", "2,70", "2.70"],
            "refusees": ["2.4", "3.09", "21.6", "5.4"],
            "explication": r"""1. **Compter les intervalles** : $9$ franges brillantes délimitent $9 - 1 = 8$ interfranges (figure).
2. **Interfrange** : $i = \dfrac{21{,}6}{8} = 2{,}70\ \mathrm{mm}$.
3. **Intérêt** : mesurer $8$ interfranges d'un coup divise par $8$ l'erreur de lecture.

::: resultat
$i = 2{,}70\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Diviser par le nombre de franges ($9$) : on trouve $2{,}40\ \mathrm{mm}$, une valeur fausse de plus de $10\ \%$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Quel laser ?",
            "partie": "Les fentes d’Young",
            "enonce": r"Quelle est la longueur d'onde du laser, et de quel laser du document s'agit-il ?",
            "choix": [
                r"$450\ \mathrm{nm}$ : le laser bleu",
                r"$400\ \mathrm{nm}$ : le laser violet",
                r"$900\ \mathrm{nm}$ : aucun, c'est de l'infrarouge",
                r"$3{,}6\ \mathrm{\mu m}$ : aucun, c'est de l'infrarouge lointain",
            ],
            "bonne": 0,
            "explication": r"""1. **Relation** : $i = \dfrac{\lambda\,D}{b}$, donc $\lambda = \dfrac{i\,b}{D}$.
2. **Calcul** : $\lambda = \dfrac{2{,}70 \times 10^{-3} \times 0{,}350 \times 10^{-3}}{2{,}10} = 4{,}50 \times 10^{-7}\ \mathrm{m}$, soit $450\ \mathrm{nm}$.
3. **Identification** : c'est exactement la longueur d'onde du laser bleu du document (figure).
4. **Les autres valeurs** : $400\ \mathrm{nm}$ vient d'un interfrange faux ($2{,}40\ \mathrm{mm}$) ; $900\ \mathrm{nm}$ d'un facteur $2$ ajouté à tort ; $3{,}6\ \mathrm{\mu m}$ de la distance de $21{,}6\ \mathrm{mm}$ utilisée sans la diviser par $8$.

::: resultat
$\lambda = 450\ \mathrm{nm}$ : c'est le laser bleu.
:::

::: attention Erreur fréquente
Ajouter un facteur $2$ par analogie avec la tache de diffraction ($900\ \mathrm{nm}$) : l'interfrange vaut $\dfrac{\lambda D}{b}$, sans facteur $2$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un point entre deux franges",
            "partie": "Les interférences",
            "enonce": r"Un point $P$ de l'écran est à $x = 4{,}05\ \mathrm{mm}$ du centre. Calculer la différence de marche $\delta$ en $P$, en nanomètres.",
            "nature": "nombre",
            "reponses": ["675"],
            "placeholder": "en nm",
            "tolerance": 3,
            "acceptees": ["675", "675,0"],
            "refusees": ["6750", "1350", "0.675", "1.5"],
            "explication": r"""1. **Relation** : $\delta = \dfrac{b\,x}{D}$, toutes les longueurs en mètres.
2. **Calcul** : $\delta = \dfrac{0{,}350 \times 10^{-3} \times 4{,}05 \times 10^{-3}}{2{,}10} = 6{,}75 \times 10^{-7}\ \mathrm{m}$, soit $675\ \mathrm{nm}$.
3. **Nature** : $\dfrac{\delta}{\lambda} = \dfrac{675}{450} = 1{,}5$ ; $\delta = \left(1 + \dfrac{1}{2}\right)\lambda$ : interférences destructives.
4. **Contrôle** : $x = 4{,}05\ \mathrm{mm} = 1{,}5\,i$, à mi-chemin entre les franges brillantes d'ordre $1$ et $2$ (figure).

::: resultat
$\delta = 675\ \mathrm{nm} = 1{,}5\,\lambda$ : $P$ est au milieu d'une frange sombre.
:::

::: attention Erreur fréquente
Laisser $b$ et $x$ en millimètres avec $D$ en mètres : on obtient $0{,}675$, un nombre sans unité cohérente. On convertit d'abord toutes les longueurs en mètres.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La largeur des fentes",
            "partie": "Les fentes d’Young",
            "enonce": r"Les franges brillantes d'ordre $\pm 5$ manquent parce qu'elles tombent exactement sur le bord sombre de la tache centrale de diffraction de chaque fente. En déduire la largeur $a$ des fentes, en micromètres.",
            "nature": "nombre",
            "reponses": ["70"],
            "placeholder": "en µm",
            "tolerance": 1,
            "acceptees": ["70", "70,0"],
            "refusees": ["35", "140", "350", "0.07"],
            "explication": r"""1. **Bord de la tache** : la tache centrale de diffraction s'étend jusqu'à $x = \dfrac{L}{2} = \dfrac{\lambda\,D}{a}$.
2. **Frange d'ordre 5** : elle serait en $x_5 = 5\,i = 5\,\dfrac{\lambda\,D}{b}$.
3. **Égalité** : $\dfrac{\lambda\,D}{a} = 5\,\dfrac{\lambda\,D}{b}$ ; $\lambda$ et $D$ se simplifient : $a = \dfrac{b}{5}$.
4. **Calcul** : $a = \dfrac{0{,}350}{5} = 0{,}070\ \mathrm{mm}$ (figure).

::: resultat
$a = 70\ \mathrm{\mu m}$.
:::

::: attention Erreur fréquente
Égaler la **largeur entière** $L = \dfrac{2\lambda D}{a}$ à $5\,i$ : on trouve $a = 140\ \mathrm{\mu m}$. Le bord de la tache est à $\dfrac{L}{2}$ du centre, comme la frange d'ordre $5$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "On masque une fente",
            "partie": "La diffraction",
            "enonce": r"On masque l'une des deux fentes. Calculer la largeur $L$ de la tache centrale de diffraction observée sur l'écran, en millimètres.",
            "nature": "nombre",
            "reponses": ["27"],
            "placeholder": "en mm",
            "tolerance": 0.2,
            "acceptees": ["27", "27,0", "27.0"],
            "refusees": ["13.5", "5.4", "2.7", "54"],
            "explication": r"""1. **Relation** : $L = \dfrac{2\,\lambda\,D}{a}$, avec $\lambda = 450\ \mathrm{nm}$ et $a = 70\ \mathrm{\mu m}$.
2. **Calcul** : $L = \dfrac{2 \times 450 \times 10^{-9} \times 2{,}10}{70 \times 10^{-6}} = 2{,}70 \times 10^{-2}\ \mathrm{m}$.
3. **Contrôle** : $L = 10\,i$ ; la tache s'étend de $-13{,}5$ à $+13{,}5\ \mathrm{mm}$, exactement là où manquaient les franges d'ordre $\pm 5$. Sans la seconde fente, les franges disparaissent et il ne reste que la tache de diffraction (figure).

::: resultat
$L = 27{,}0\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ ($13{,}5\ \mathrm{mm}$) : c'est la demi-largeur, distance du centre au bord de la tache.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
