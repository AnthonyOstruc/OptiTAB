# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Utiliser les fractions » (CM1, notion 318).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (portions de demi-droite graduée sans zéro, tableaux de fractions égales et de
comparaisons, bandes de même longueur, pizza en sixièmes, bandes de quantités).
Vérifications : verif_quiz.py (abscisses relues sur les graduations, fractions égales recalculées, comparaisons
et sommes recalculées, ordre unique, fractions de quantités recalculées, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Une fraction sur une demi-droite",
    "Des fractions égales",
    "Comparer des fractions",
    "Additionner et soustraire",
    "Une fraction d'une quantité",
]

_CHAPITRE = {
    "notion": 318,
    "titre": "Utiliser les fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : repérer, fractions égales, comparer
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une portion sans zéro",
        "partie": _P[0],
        "enonce": r"Cette portion de demi-droite graduée commence à $2$ ; le zéro n'est pas dessiné (figure). Quelle est l'abscisse du point $B$ ?",
        "figure": "i1_enonce",
        "choix": [r"$\dfrac{18}{5}$", r"$\dfrac{8}{5}$", r"$\dfrac{13}{5}$", r"$\dfrac{3}{5}$"],
        "bonne": 0,
        "explication": r"""1. **La valeur d'un pas** : entre $2$ et $3$, il y a $5$ intervalles égaux : un pas vaut $\dfrac{1}{5}$ (figure).
2. **Compter depuis un entier écrit** : $B$ est $3$ pas après $3$ : son abscisse est $3 + \dfrac{3}{5}$.
3. **Une seule fraction** : $3$ unités font $3 \times 5 = 15$ cinquièmes ; $15 + 3 = 18$, donc $3 + \dfrac{3}{5} = \dfrac{18}{5}$.

::: resultat
L'abscisse de $B$ est $\dfrac{18}{5}$, soit $3 + \dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Prendre le premier trait pour $0$ : on compte $8$ pas et on trouve $\dfrac{8}{5}$ ; or ce trait vaut $2$.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un pas avant 3",
        "partie": _P[0],
        "enonce": r"$\dfrac{17}{6} = 3 - \dfrac{1}{6}$.",
        "reponse": True,
        "explication": r"""1. **Décomposer** : $17 = 6 \times 2 + 5$, donc $\dfrac{17}{6} = 2 + \dfrac{5}{6}$ : $5$ pas de $\dfrac{1}{6}$ après $2$ (figure).
2. **Regarder vers $3$** : de $2$ à $3$, il y a $6$ pas ; après $5$ pas, il en manque $1$ pour atteindre $3$.
3. **Conclure** : $\dfrac{17}{6}$ est un pas avant $3$ : $3 - \dfrac{1}{6} = \dfrac{18}{6} - \dfrac{1}{6} = \dfrac{17}{6}$.

::: resultat
Vrai : $\dfrac{17}{6} = 2 + \dfrac{5}{6} = 3 - \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Retirer le sixième au mauvais nombre et écrire $\dfrac{2}{6}$ : on enlève un seul sixième à $3$ unités entières.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des fractions égales",
        "partie": _P[1],
        "enonce": r"Associer chaque fraction à la fraction qui lui est égale.",
        "gauche": [r"$\dfrac{5}{3}$", r"$\dfrac{1}{6}$", r"$\dfrac{5}{2}$", r"$\dfrac{9}{5}$"],
        "droite": [r"$\dfrac{10}{6}$", r"$\dfrac{2}{12}$", r"$\dfrac{20}{8}$", r"$\dfrac{18}{10}$"],
        "explication": r"""1. **La règle** : on multiplie le numérateur **et** le dénominateur par le même nombre ; les parts deviennent plus petites, mais on en prend davantage (figure).
2. **Par $2$** : $\dfrac{5}{3} = \dfrac{10}{6}$ ; $\dfrac{1}{6} = \dfrac{2}{12}$ ; $\dfrac{9}{5} = \dfrac{18}{10}$.
3. **Par $4$** : une moitié fait $4$ huitièmes, donc $5$ moitiés font $5 \times 4 = 20$ huitièmes : $\dfrac{5}{2} = \dfrac{20}{8}$.

::: resultat
$\dfrac{5}{3} = \dfrac{10}{6}$ ; $\dfrac{1}{6} = \dfrac{2}{12}$ ; $\dfrac{5}{2} = \dfrac{20}{8}$ ; $\dfrac{9}{5} = \dfrac{18}{10}$.
:::

::: attention Erreur fréquente
Associer $\dfrac{5}{2}$ à $\dfrac{10}{6}$ en regardant seulement le numérateur : il faut le **même** multiplicateur en haut et en bas.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Ajouter n'est pas multiplier",
        "partie": _P[1],
        "enonce": r"Emma écrit $\dfrac{1}{3} = \dfrac{2}{4}$ : elle a ajouté $1$ au numérateur et au dénominateur.",
        "reponse": False,
        "explication": r"""1. **Comparer les longueurs** : sur des bandes identiques, $\dfrac{1}{3}$ et $\dfrac{2}{4}$ ne couvrent pas la même longueur (figure).
2. **Lire $\dfrac{2}{4}$** : deux quarts, c'est la moitié de la bande ; un tiers est plus petit qu'une moitié.
3. **La bonne méthode** : on multiplie en haut et en bas par $2$ : $\dfrac{1}{3} = \dfrac{2}{6}$.

::: resultat
Faux : $\dfrac{1}{3} = \dfrac{2}{6}$ ; ajouter le même nombre en haut et en bas ne donne pas une fraction égale.
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier : pour garder la même longueur, on multiplie le numérateur **et** le dénominateur par le même nombre.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir une méthode de comparaison",
        "partie": _P[2],
        "enonce": r"Cocher les comparaisons justes.",
        "choix": [r"$\dfrac{6}{7} > \dfrac{4}{7}$",
                  r"$\dfrac{2}{7} > \dfrac{2}{3}$",
                  r"$\dfrac{6}{5} < \dfrac{11}{10}$",
                  r"$\dfrac{11}{12} < 1$",
                  r"$\dfrac{13}{8} < \dfrac{7}{4}$"],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Mêmes parts ou même numérateur** : $\dfrac{6}{7} > \dfrac{4}{7}$ car $6 > 4$ ; un septième est plus petit qu'un tiers, donc $\dfrac{2}{7}$ est plus petit que $\dfrac{2}{3}$ (figure).
2. **Changer de partage** : $\dfrac{6}{5} = \dfrac{12}{10}$, plus grand que $\dfrac{11}{10}$ ; $\dfrac{7}{4} = \dfrac{14}{8}$, plus grand que $\dfrac{13}{8}$.
3. **Situer $1$** : $11 < 12$, le numérateur est plus petit que le dénominateur, donc $\dfrac{11}{12} < 1$.

::: resultat
Justes : $\dfrac{6}{7} > \dfrac{4}{7}$ ; $\dfrac{11}{12} < 1$ ; $\dfrac{13}{8} < \dfrac{7}{4}$.
:::

::: attention Erreur fréquente
Comparer les dénominateurs comme des entiers : $\dfrac{2}{7}$ a un plus grand dénominateur que $\dfrac{2}{3}$, mais ses parts sont plus petites.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : calculer, une fraction d'une quantité
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter des neuvièmes",
        "partie": _P[3],
        "enonce": r"$\dfrac{1}{9} + \dfrac{5}{9} = \dfrac{6}{18}$.",
        "reponse": False,
        "explication": r"""1. **Les mêmes parts** : les deux fractions comptent des neuvièmes de la même unité (figure).
2. **Ajouter les numérateurs** : $1 + 5 = 6$ neuvièmes, donc $\dfrac{1}{9} + \dfrac{5}{9} = \dfrac{6}{9}$ ; le dénominateur ne change pas.
3. **Contrôler** : $\dfrac{6}{18}$ compte des parts deux fois plus petites : $\dfrac{6}{18} = \dfrac{3}{9}$, c'est trop peu.

::: resultat
Faux : $\dfrac{1}{9} + \dfrac{5}{9} = \dfrac{6}{9}$.
:::

::: attention Erreur fréquente
Ajouter aussi les dénominateurs : le dénominateur dit la taille des parts, il ne s'ajoute pas.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un cinquième d'un sac",
        "partie": _P[4],
        "enonce": r"Un sac de terreau pèse $45$ kg. On en utilise un cinquième. Quelle masse de terreau utilise-t-on ?",
        "choix": [r"$9$ kg", r"$5$ kg", r"$15$ kg", r"$40$ kg"],
        "bonne": 0,
        "explication": r"""1. **Un cinquième** : on partage les $45$ kg en $5$ parts égales (figure).
2. **Diviser** : $45 \div 5 = 9$ kg dans chaque part.
3. **Contrôler** : $5$ parts de $9$ kg redonnent $5 \times 9 = 45$ kg.

::: resultat
On utilise $9$ kg de terreau.
:::

::: attention Erreur fréquente
Retirer $5$ à $45$ ($40$ kg) : prendre un cinquième, c'est **diviser** par $5$.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des résultats",
        "partie": _P[3],
        "enonce": r"Ranger ces calculs selon leur résultat, du plus petit au plus grand.",
        "etapes": [r"$\dfrac{1}{4} + \dfrac{1}{8}$", r"$\dfrac{1}{2} + \dfrac{1}{8}$", r"$1 - \dfrac{1}{8}$",
                   r"$\dfrac{3}{4} + \dfrac{3}{8}$", r"$\dfrac{3}{2} - \dfrac{1}{8}$"],
        "explication": r"""1. **Tout écrire en huitièmes** : $\dfrac{1}{4} = \dfrac{2}{8}$ ; $\dfrac{1}{2} = \dfrac{4}{8}$ ; $1 = \dfrac{8}{8}$ ; $\dfrac{3}{4} = \dfrac{6}{8}$ ; $\dfrac{3}{2} = \dfrac{12}{8}$ (figure).
2. **Calculer** : $\dfrac{2}{8} + \dfrac{1}{8} = \dfrac{3}{8}$ ; $\dfrac{4}{8} + \dfrac{1}{8} = \dfrac{5}{8}$ ; $\dfrac{8}{8} - \dfrac{1}{8} = \dfrac{7}{8}$ ; $\dfrac{6}{8} + \dfrac{3}{8} = \dfrac{9}{8}$ ; $\dfrac{12}{8} - \dfrac{1}{8} = \dfrac{11}{8}$.
3. **Comparer** : mêmes parts, on compare les numérateurs : $3 < 5 < 7 < 9 < 11$.

::: resultat
$\dfrac{1}{4} + \dfrac{1}{8}$ ; $\dfrac{1}{2} + \dfrac{1}{8}$ ; $1 - \dfrac{1}{8}$ ; $\dfrac{3}{4} + \dfrac{3}{8}$ ; $\dfrac{3}{2} - \dfrac{1}{8}$.
:::

::: attention Erreur fréquente
Ranger sans calculer : $1 - \dfrac{1}{8}$ paraît petit, mais il vaut $\dfrac{7}{8}$, plus que $\dfrac{1}{2} + \dfrac{1}{8}$.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un tiers et un sixième",
        "partie": _P[3],
        "enonce": r"Yanis mange $\dfrac{1}{3}$ d'une pizza et Lou en mange $\dfrac{1}{6}$. À eux deux, ils ont mangé la moitié de la pizza.",
        "reponse": True,
        "explication": r"""1. **Changer de partage** : un tiers, c'est $2$ sixièmes : $\dfrac{1}{3} = \dfrac{2}{6}$ (figure).
2. **Ajouter** : $\dfrac{2}{6} + \dfrac{1}{6} = \dfrac{3}{6}$.
3. **Comparer à la moitié** : $3$ parts sur $6$, c'est la moitié : $\dfrac{3}{6} = \dfrac{1}{2}$.

::: resultat
Vrai : $\dfrac{1}{3} + \dfrac{1}{6} = \dfrac{3}{6} = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Ajouter les numérateurs et les dénominateurs ($\dfrac{2}{9}$) : il faut d'abord écrire les deux fractions avec les mêmes parts.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une fraction de ce qui reste",
        "partie": _P[4],
        "enonce": r"Une citerne contient $40$ L d'eau. On utilise les $\dfrac{3}{8}$ de cette eau pour le jardin, puis le cinquième de l'eau qui reste pour laver la voiture. Combien de litres d'eau reste-t-il dans la citerne ?",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20"],
        "refusees": ["25", "17", "5"],
        "placeholder": "litres",
        "explication": r"""1. **Le jardin** : $40 \div 8 = 5$ L, puis $3 \times 5 = 15$ L ; il reste $40 - 15 = 25$ L (figure).
2. **La voiture** : le cinquième de ce qui reste : $25 \div 5 = 5$ L.
3. **Ce qui reste** : $25 - 5 = 20$ L ; contrôle : $15 + 5 + 20 = 40$ L.

::: resultat
Il reste $20$ L d'eau dans la citerne.
:::

::: attention Erreur fréquente
Prendre le cinquième des $40$ L ($8$ L) : on trouverait $17$ L ; ici, le cinquième porte sur l'eau **qui reste**, soit $25$ L.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Repérer, égaliser, comparer",
        "intro": "Lire une abscisse sur une demi-droite graduée, reconnaître des fractions égales, comparer des fractions.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Calculer avec des fractions",
        "intro": "Additionner et soustraire avec les mêmes parts, ranger des résultats, prendre une fraction d'une quantité.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
