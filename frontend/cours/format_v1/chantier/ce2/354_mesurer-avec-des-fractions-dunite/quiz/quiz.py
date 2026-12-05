# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mesurer avec des fractions d’unité » (CE2, notion 354).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (règles graduées en quarts, cinquièmes, huitièmes et dixièmes, rubans alignés sur le
zéro avec leur trait de lecture, intervalles numérotés, accolades « unités entières » et « fraction d'unité »,
quadrillage de dix carreaux par unité, pliages successifs).
Vérifications : verif_quiz.py (chaque ruban relu sur sa règle : unités entières, parts de l'unité suivante, fin
entre deux traits ; intervalles comptés ; pliages recalculés ; pièges recalculés : traits comptés au lieu des
intervalles, unités entières oubliées ou unité commencée comptée, trait le plus proche pris pour la mesure).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Fabriquer une règle",
    "Lire une longueur",
    "Tracer une longueur",
    "Encadrer une longueur",
]

_CHAPITRE = {
    "notion": 354,
    "titre": "Mesurer avec des fractions d’unité",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : fabriquer une règle et lire
    {
        "id": "y1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La lettre u",
        "partie": _P[0],
        "enonce": r"Comment se lit la longueur $\dfrac{5}{8}u$ ?",
        "choix": [r"Cinq huitièmes d'unité", r"Cinq unités et huit parts", r"Huit cinquièmes d'unité", r"Cinq huitièmes de centimètre"],
        "bonne": 0,
        "explication": r"""1. **La lettre $u$** : elle veut dire « unité », la longueur choisie pour mesurer (figure).
2. **Le dénominateur** : l'unité est partagée en $8$ parts égales, des huitièmes.
3. **Le numérateur** : on prend $5$ de ces parts : cinq huitièmes d'unité.

::: resultat
$\dfrac{5}{8}u$ se lit « cinq huitièmes d'unité ».
:::

::: attention Erreur fréquente
Lire $u$ comme un centimètre : l'unité est une longueur choisie, elle n'est pas forcément de $1$ cm.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Plier pour partager",
        "partie": _P[0],
        "enonce": r"Pour partager une bande unité en huitièmes, on la plie en deux, puis encore en deux, puis encore en deux, en superposant bien les bords.",
        "reponse": True,
        "explication": r"""1. **Un pli** : la bande est partagée en $2$ parts égales (figure).
2. **Deux plis** : chaque moitié est partagée en deux : $2 \times 2 = 4$ parts.
3. **Trois plis** : chaque quart est partagé en deux : $4 \times 2 = 8$ parts égales, des huitièmes.

::: resultat
Vrai : trois plis en deux donnent $2 \times 2 \times 2 = 8$ parts égales.
:::

::: attention Erreur fréquente
Plier sans superposer les bords : les parts deviennent inégales et toutes les mesures sont fausses.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire des rubans",
        "partie": _P[1],
        "enonce": r"Les quatre rubans partent du zéro d'une règle partagée en huitièmes. Associer chaque ruban à sa longueur.",
        "figure": "y3_enonce",
        "gauche": [r"Ruban A", r"Ruban B", r"Ruban C", r"Ruban D"],
        "droite": [r"$1u+\dfrac{7}{8}u$", r"$1u+\dfrac{1}{8}u$", r"$\dfrac{7}{8}u$", r"$\dfrac{3}{8}u$"],
        "explication": r"""1. **Les unités entières** : les rubans A et B dépassent le repère $1$ : ils couvrent $1$ unité entière ; C et D s'arrêtent avant (figure).
2. **Les parts de l'unité suivante** : on compte les huitièmes après le dernier repère dépassé : $7$ pour A, $1$ pour B, $7$ pour C, $3$ pour D.
3. **Écrire** : unités entières, puis fraction d'unité, chacune suivie de $u$.

::: resultat
A : $1u+\dfrac{7}{8}u$ ; B : $1u+\dfrac{1}{8}u$ ; C : $\dfrac{7}{8}u$ ; D : $\dfrac{3}{8}u$.
:::

::: attention Erreur fréquente
Oublier l'unité entière : les rubans A et C finissent tous deux sept huitièmes après un repère, mais A a déjà couvert une unité.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Compter les intervalles",
        "partie": _P[0],
        "enonce": r"Entre le trait $0$ et le trait $1$ de sa règle, Ilan compte $6$ traits en tout, régulièrement espacés. Il dit : « Chaque petite part mesure $\dfrac{1}{6}u$. »",
        "reponse": False,
        "explication": r"""1. **Traits et intervalles** : $6$ traits, en comptant le trait $0$ et le trait $1$, délimitent $5$ intervalles (figure).
2. **Le partage** : l'unité est donc partagée en $5$ parts égales, des cinquièmes.
3. **Conclure** : chaque petite part mesure $\dfrac{1}{5}u$, et non $\dfrac{1}{6}u$.

::: resultat
Faux : $6$ traits font $5$ intervalles ; chaque part mesure $\dfrac{1}{5}u$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles : ce sont les parts entre deux traits que l'on compte.
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Au-delà de trois unités",
        "partie": _P[1],
        "enonce": r"Un ruban part du zéro d'une règle graduée en quarts et s'arrête au premier petit trait après le repère $3$. Cocher les affirmations justes.",
        "choix": [r"Sa longueur est $3u+\dfrac{1}{4}u$.",
                  r"Le ruban mesure plus de $3$ unités, mais moins de $4$ unités.",
                  r"Le ruban couvre $13$ quarts d'unité en tout.",
                  r"Sa longueur est $4u+\dfrac{1}{4}u$.",
                  r"Sa longueur est $\dfrac{1}{4}u$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les unités entières** : le ruban dépasse le repère $3$ : il couvre $3$ unités entières (figure).
2. **La fraction d'unité** : il avance encore d'un quart : $3u+\dfrac{1}{4}u$, entre $3u$ et $4u$.
3. **En quarts** : chaque unité contient $4$ quarts : $3 \times 4 + 1 = 13$ quarts.

::: resultat
Justes : $3u+\dfrac{1}{4}u$ ; entre $3$ et $4$ unités ; $13$ quarts d'unité en tout.
:::

::: attention Erreur fréquente
Compter l'unité commencée comme une unité entière ($4u+\dfrac{1}{4}u$), ou oublier les unités entières ($\dfrac{1}{4}u$).
:::""",
        "figure_corrige": "y5_corrige",
    },
    # ================================================================ quiz 2 : tracer et encadrer
    {
        "id": "z1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Partir du trait 0",
        "partie": _P[2],
        "enonce": r"Pour tracer $\dfrac{4}{5}u$, Zoé place son crayon sur le trait $0$ de sa règle en cinquièmes, et non sur le bord de la règle, puis elle avance de $4$ petites parts.",
        "reponse": True,
        "explication": r"""1. **Le départ** : on part du trait $0$, pas du bord de la règle (figure).
2. **Le partage** : la règle est en cinquièmes : chaque petite part mesure $\dfrac{1}{5}u$.
3. **Avancer** : $4$ petites parts donnent $\dfrac{4}{5}u$.

::: resultat
Vrai : du trait $0$ jusqu'au quatrième cinquième, le segment mesure $\dfrac{4}{5}u$.
:::

::: attention Erreur fréquente
Partir du bord de la règle : le segment devient trop long, car le bord n'est pas au zéro.
:::""",
        "figure_corrige": "z1_corrige",
    },
    {
        "id": "z2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Unités entières, puis fraction",
        "partie": _P[2],
        "enonce": r"Sur une règle en huitièmes, on trace $2u+\dfrac{5}{8}u$ depuis le zéro. Où le segment s'arrête-t-il ?",
        "choix": [r"Au cinquième petit trait après le repère $2$",
                  r"Au cinquième petit trait après le repère $0$",
                  r"Au cinquième petit trait après le repère $3$",
                  r"Au cinquième petit trait après le repère $1$"],
        "bonne": 0,
        "explication": r"""1. **Les unités entières** : on reporte d'abord $2$ unités : du repère $0$ au repère $2$ (figure).
2. **La fraction d'unité** : on avance ensuite de $5$ huitièmes dans l'unité suivante.
3. **L'arrivée** : le cinquième petit trait après le repère $2$, avant le repère $3$.

::: resultat
Au cinquième petit trait après le repère $2$ : le segment mesure $2u+\dfrac{5}{8}u$.
:::

::: attention Erreur fréquente
Oublier les unités entières et s'arrêter dans la première unité : on obtient seulement $\dfrac{5}{8}u$.
:::""",
        "figure_corrige": "z2_corrige",
    },
    {
        "id": "z3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer sur un quadrillage",
        "partie": _P[2],
        "enonce": r"On veut tracer $1u+\dfrac{7}{10}u$ sur du papier quadrillé, avec une unité de $10$ carreaux. Remettre les étapes dans l'ordre.",
        "etapes": [r"Choisir l'unité : $10$ carreaux du quadrillage.",
                   r"Placer le crayon sur le trait $0$ de la règle.",
                   r"Reporter une unité entière : $10$ carreaux.",
                   r"Avancer encore de $7$ carreaux, soit $\dfrac{7}{10}u.$"],
        "explication": r"""1. **L'unité** : $10$ carreaux font une unité, donc un carreau vaut $\dfrac{1}{10}u$ (figure).
2. **Le départ et l'unité entière** : depuis le trait $0$, on reporte d'abord $10$ carreaux.
3. **La fraction** : on avance encore de $7$ carreaux : $10 + 7 = 17$ carreaux en tout.

::: resultat
Choisir l'unité, partir du trait $0$, reporter une unité, puis avancer de $7$ carreaux.
:::

::: attention Erreur fréquente
Changer la longueur de l'unité en cours de route : on garde toujours $10$ carreaux pour une unité.
:::""",
        "figure_corrige": "z3_corrige",
    },
    {
        "id": "z4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Pas le trait le plus proche",
        "partie": _P[3],
        "enonce": r"Une bande alignée sur le zéro dépasse le trait $\dfrac{1}{4}u$ sans atteindre le trait $\dfrac{2}{4}u$, mais elle en est tout près. Paul dit : « Elle mesure exactement $\dfrac{2}{4}u$. »",
        "reponse": False,
        "explication": r"""1. **Le trait dépassé** : la bande dépasse $\dfrac{1}{4}u$ (figure).
2. **Le trait suivant** : elle n'atteint pas $\dfrac{2}{4}u$ : sa fin tombe entre les deux traits.
3. **Encadrer** : $\dfrac{1}{4}u < \text{longueur} < \dfrac{2}{4}u$.

::: resultat
Faux : la longueur n'est pas exacte, elle est entre $\dfrac{1}{4}u$ et $\dfrac{2}{4}u$.
:::

::: attention Erreur fréquente
Choisir le trait le plus proche : quand la fin tombe entre deux traits, on donne un encadrement.
:::""",
        "figure_corrige": "z4_corrige",
    },
    {
        "id": "z5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le dernier trait dépassé",
        "partie": _P[3],
        "enonce": r"La bande part du zéro d'une règle en dixièmes. Sa longueur est comprise entre $1u+\dfrac{a}{10}u$ et le trait suivant. Combien vaut $a$ ?",
        "figure": "z5_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["9", "18"],
        "placeholder": "nombre",
        "explication": r"""1. **Les unités entières** : la bande dépasse le repère $1$ sans atteindre le repère $2$ : $1$ unité entière (figure).
2. **Les traits voisins** : après le repère $1$, elle dépasse $8$ petits traits ; elle n'atteint pas le neuvième.
3. **Encadrer** : $1u+\dfrac{8}{10}u < \text{longueur} < 1u+\dfrac{9}{10}u$.

::: resultat
$a = 8$ : la bande mesure entre $1u+\dfrac{8}{10}u$ et $1u+\dfrac{9}{10}u$.
:::

::: attention Erreur fréquente
Prendre le trait le plus proche ($9$), ou compter les dixièmes depuis le zéro ($18$) alors que l'unité entière est déjà écrite.
:::""",
        "figure_corrige": "z5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fabriquer une règle et lire",
        "intro": "Partager l'unité en parts égales, compter les intervalles et lire une longueur en unités et fraction d'unité.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
    {
        "titre": "Tracer et encadrer",
        "intro": "Tracer une longueur depuis le zéro, puis encadrer une longueur dont la fin tombe entre deux traits.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("z1", "z2", "z3", "z4", "z5")],
    },
]}
