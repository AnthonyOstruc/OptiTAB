# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mesurer et comparer des longueurs » (CE2, notion 356).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (règles graduées en millimètres avec segments posés au-dessus ; fourmi sur la règle ;
deux crayons à la même échelle ; bandes de décimètres ; double graduation kilomètres et mètres ; barres à l'échelle
pour comparer et pour la ficelle coupée deux fois).
Vérifications : verif_quiz.py (chaque segment relu sur sa règle ; chaque échange d'unités et chaque calcul refaits ;
pièges recalculés : unité oubliée, centimètres et millimètres inversés ou ajoutés, arrivée lue sans retirer le départ,
comparaison sans unité commune, partie coupée prise pour le reste, seconde coupe oubliée).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Choisir une unité",
    "Mesurer et tracer",
    "Échanger les unités",
    "Comparer et calculer",
]

_CHAPITRE = {
    "notion": 356,
    "titre": "Mesurer et comparer des longueurs",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : choisir une unité, mesurer et tracer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une unité pour une fourmi",
        "partie": _P[0],
        "enonce": r"Quelle unité choisir pour mesurer la longueur d'une fourmi ?",
        "choix": ["le millimètre", "le décimètre", "le mètre", "le kilomètre"],
        "bonne": 0,
        "explication": r"""1. **Estimer** : une fourmi est bien plus petite qu'un centimètre de règle (figure).
2. **Comparer aux unités** : un décimètre vaut $10$ cm ; le mètre et le kilomètre sont encore bien plus grands.
3. **Choisir** : pour une très petite longueur, on prend le millimètre : la fourmi mesure environ $7$ mm.

::: resultat
Le millimètre.
:::

::: attention Erreur fréquente
Choisir une grande unité : en mètres, la fourmi mesurerait « presque rien », ce qui ne dit pas sa longueur.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écrire l'unité",
        "partie": _P[0],
        "enonce": r"Mila écrit : « Mon crayon mesure $14$. » Sa phrase donne bien la longueur du crayon.",
        "reponse": False,
        "explication": r"""1. **Un nombre seul** : $14$ ne dit pas ce que l'on compte (figure).
2. **Deux longueurs très différentes** : $14$ mm, c'est un tout petit bout de crayon ; $14$ cm, c'est un vrai crayon.
3. **Conclure** : il manque l'unité ; Mila doit écrire « $14$ cm ».

::: resultat
Faux : il faut écrire l'unité avec le nombre, ici $14$ cm.
:::

::: attention Erreur fréquente
Oublier l'unité : le même nombre peut désigner des longueurs très différentes.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire des segments sur une règle",
        "partie": _P[1],
        "enonce": r"Les quatre segments partent du zéro de la règle. Associer chaque segment à sa longueur.",
        "figure": "c3_enonce",
        "gauche": ["Segment K", "Segment L", "Segment M", "Segment N"],
        "droite": [r"$4$ cm et $3$ mm", r"$34$ mm", r"$2$ cm et $7$ mm", r"$18$ mm"],
        "explication": r"""1. **Lire la fin** : chaque segment part du zéro ; on lit le trait où il s'arrête (figure).
2. **Compter** : les centimètres entiers, puis les millimètres : K s'arrête au troisième millimètre après $4$ cm.
3. **Écrire de deux façons** : $40 + 3 = 43$, donc K mesure $43$ mm ; L mesure $34$ mm, soit $3$ cm et $4$ mm.

::: resultat
K : $4$ cm et $3$ mm ; L : $34$ mm ; M : $2$ cm et $7$ mm ; N : $18$ mm.
:::

::: attention Erreur fréquente
Inverser centimètres et millimètres : $34$ mm, c'est $3$ cm et $4$ mm, pas $4$ cm et $3$ mm.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un départ qui n'est pas au zéro",
        "partie": _P[1],
        "enonce": r"Un segment commence au repère $15$ mm d'une règle et finit au repère $41$ mm. Il mesure $26$ mm.",
        "reponse": True,
        "explication": r"""1. **Le départ n'est pas au zéro** : on ne lit pas seulement l'arrivée (figure).
2. **Retirer le départ** : arrivée moins départ : $41 - 15 = 26$.
3. **Vérifier** : $15 + 26 = 41$ : on retrouve l'arrivée.

::: resultat
Vrai : le segment mesure $26$ mm.
:::

::: attention Erreur fréquente
Lire seulement l'arrivée ($41$ mm) : le segment ne part pas du zéro.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tracer une longueur",
        "partie": _P[1],
        "enonce": r"Pour tracer un segment de $7$ cm et $4$ mm avec une vraie règle, cocher les affirmations justes.",
        "choix": [r"On place le crayon sur le trait $0$ de la règle.",
                  r"On s'arrête au quatrième millimètre après le repère $7$ cm.",
                  r"Le segment tracé mesure $74$ mm.",
                  r"Le segment tracé mesure $11$ mm.",
                  r"On s'arrête au septième millimètre après le repère $4$ cm."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Partir du zéro** : le crayon se place sur le trait $0$, pas sur le bord de la règle (figure).
2. **Compter** : $7$ cm, puis encore $4$ petits intervalles : on s'arrête au quatrième millimètre après le repère $7$.
3. **Écrire en millimètres** : $7$ cm font $70$ mm, et $70 + 4 = 74$.

::: resultat
Justes : on part du trait $0$ ; on s'arrête au quatrième millimètre après $7$ cm ; le segment mesure $74$ mm.
:::

::: attention Erreur fréquente
Ajouter $7$ et $4$ ($11$ mm), ou inverser les centimètres et les millimètres.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : échanger, comparer et calculer
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des décimètres en centimètres",
        "partie": _P[2],
        "enonce": r"$8$ dm, c'est $80$ cm.",
        "reponse": True,
        "explication": r"""1. **La relation** : $1\,\text{dm}=10\,\text{cm}$ (figure).
2. **Multiplier** : $8$ fois $10$ cm : $8 \times 10 = 80$.
3. **Contrôler** : vers une unité plus petite, le nombre devient plus grand : $80 > 8$.

::: resultat
Vrai : $8\,\text{dm}=80\,\text{cm}$.
:::

::: attention Erreur fréquente
Multiplier par $100$ : c'est le mètre qui vaut $100$ cm, pas le décimètre.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des kilomètres en mètres",
        "partie": _P[2],
        "enonce": r"Combien de mètres font $3$ km ?",
        "choix": [r"$3\,000$ m", r"$300$ m", r"$30$ m", r"$3$ m"],
        "bonne": 0,
        "explication": r"""1. **La relation** : $1\,\text{km}=1\,000\,\text{m}$ (figure).
2. **Multiplier** : $3$ fois $1\,000$ m : $3 \times 1\,000 = 3\,000$.
3. **Contrôler** : l'unité est plus petite, donc le nombre est plus grand : $3\,000 > 3$.

::: resultat
$3\,\text{km}=3\,000\,\text{m}$.
:::

::: attention Erreur fréquente
Multiplier par $100$ ou par $10$ : il y a $1\,000$ m dans un kilomètre.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer dans une unité commune",
        "partie": _P[3],
        "enonce": r"On compare $2$ m et $35$ cm avec $218$ cm. Remettre les étapes dans l'ordre.",
        "etapes": [r"Choisir une unité commune : le centimètre.",
                   r"Échanger les mètres : $2$ m font $200$ cm.",
                   r"Ajouter les centimètres : $200 + 35 = 235$, soit $235$ cm.",
                   r"Comparer : $235 > 218$, donc la première longueur est la plus longue."],
        "explication": r"""1. **Une unité commune** : $218$ cm est en centimètres ; on écrit l'autre longueur en centimètres aussi (figure).
2. **Échanger, puis ajouter** : $2 \times 100 = 200$, puis $200 + 35 = 235$.
3. **Comparer** : $235 > 218$.

::: resultat
Unité commune, échange, ajout, comparaison : $2$ m et $35$ cm font $235$ cm, plus que $218$ cm.
:::

::: attention Erreur fréquente
Comparer $2$ ou $35$ avec $218$ : ces nombres ne sont pas dans la même unité.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer sans unité commune",
        "partie": _P[3],
        "enonce": r"Hugo dit : « $6$ cm, c'est plus court que $58$ mm, car $6$ est plus petit que $58$. »",
        "reponse": False,
        "explication": r"""1. **Une unité commune** : on écrit $6$ cm en millimètres (figure).
2. **Échanger** : $6 \times 10 = 60$, donc $6$ cm font $60$ mm.
3. **Comparer** : $60 > 58$ : $6$ cm, c'est plus long que $58$ mm.

::: resultat
Faux : $6\,\text{cm}=60\,\text{mm}$, plus long que $58$ mm.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : $6$ et $58$ ne comptent pas la même chose.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une ficelle coupée deux fois",
        "partie": _P[3],
        "enonce": r"Une ficelle mesure $2$ m. On en coupe $64$ cm, puis encore $47$ cm. Quelle longueur de ficelle reste-t-il, en centimètres ?",
        "figure": "d5_enonce",
        "nature": "nombre",
        "reponses": ["89"],
        "acceptees": ["89"],
        "refusees": ["111", "136"],
        "placeholder": "nombre",
        "unite": "cm",
        "explication": r"""1. **Une unité commune** : $2$ m font $200$ cm (figure).
2. **Retirer les deux morceaux** : $200 - 64 = 136$, puis $136 - 47 = 89$.
3. **Vérifier** : $64 + 47 + 89 = 200$ : on retrouve la ficelle entière.

::: resultat
Il reste $89$ cm de ficelle.
:::

::: attention Erreur fréquente
Répondre $111$ cm, la longueur coupée et non le reste, ou oublier la seconde coupe ($136$ cm).
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Choisir une unité, mesurer et tracer",
        "intro": "Choisir l'unité adaptée, lire une règle et tracer une longueur.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Échanger, comparer et calculer",
        "intro": "Changer d'unité, comparer dans une unité commune et calculer un reste.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
