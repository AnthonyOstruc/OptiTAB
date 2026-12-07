# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer et placer jusqu’à 1 000 » (CE1, notion 372).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (tableaux centaines, dizaines, unités ; étiquettes ; signes < et > ; lignes graduées de
1 en 1 et de 10 en 10, bonds numérotés).
Vérifications : verif_quiz.py (comparaisons et rangements recalculés ; encadrements ; lecture des lignes graduées :
pas, intervalles et points recalculés depuis le code des figures ; erreurs des élèves retrouvées).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Comparer deux nombres",
    "Les signes",
    "Ranger des nombres",
    "Encadrer et intercaler",
    "La ligne graduée",
]

_CHAPITRE = {
    "notion": 372,
    "titre": "Comparer et placer jusqu’à 1 000",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer, les signes, ranger
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le plus grand",
        "partie": _P[0],
        "enonce": r"Quel est le plus grand de ces quatre nombres ?",
        "figure": "g1_enonce",
        "choix": [r"$815$", r"$581$", r"$518$", r"$185$"],
        "bonne": 0,
        "explication": r"""1. **Les centaines d'abord** : $8$, $5$, $5$ et $1$ centaines (figure).
2. **Le plus de centaines** : $815$ en a $8$, plus que tous les autres.
3. **Conclure** : $815$ est le plus grand ; inutile de regarder les dizaines.

::: resultat
$815$.
:::

::: attention Erreur fréquente
Regarder le dernier chiffre : on compare d'abord les centaines.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux ou trois chiffres",
        "partie": _P[0],
        "enonce": r"$96$ est plus grand que $102$, car $9$ est plus grand que $1$.",
        "figure": "g2_enonce",
        "reponse": False,
        "explication": r"""1. **Les centaines** : $96$ n'a aucune centaine ; $102$ en a $1$ (figure).
2. **Comparer** : $0$ centaine, c'est moins que $1$ centaine.
3. **Conclure** : $96 < 102$ ; un nombre de deux chiffres est plus petit qu'un nombre de trois chiffres.

::: resultat
Faux : $96$ est plus petit que $102$.
:::

::: attention Erreur fréquente
Comparer les premiers chiffres écrits, $9$ et $1$ : ils ne sont pas au même rang.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ranger quatre étiquettes",
        "partie": _P[2],
        "enonce": r"On range ces étiquettes du plus petit au plus grand. Associer chaque nombre à sa place.",
        "figure": "g3_enonce",
        "gauche": [r"$38$", r"$308$", r"$380$", r"$803$"],
        "droite": ["le plus petit", "juste après le plus petit", "juste avant le plus grand", "le plus grand"],
        "explication": r"""1. **Le plus petit** : $38$ n'a que deux chiffres (figure).
2. **Trois centaines** : $308$ et $380$ ; $0$ dizaine contre $8$ dizaines, donc $308 < 380$.
3. **Le plus grand** : $803$ a $8$ centaines : $38 < 308 < 380 < 803$.

::: resultat
$38$ : le plus petit ; $308$ : juste après ; $380$ : juste avant le plus grand ; $803$ : le plus grand.
:::

::: attention Erreur fréquente
Se fier aux chiffres $3$, $0$, $8$ sans regarder leur place : $38$ et $803$ n'ont pas du tout la même taille.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Lire le signe",
        "partie": _P[1],
        "enonce": r"$638 < 683$ se lit : « $638$ est plus petit que $683$ ».",
        "figure": "g4_enonce",
        "reponse": True,
        "explication": r"""1. **Le signe** : la pointe de $<$ montre le nombre de gauche, $638$ (figure).
2. **Vérifier** : $6$ centaines de chaque côté ; $3$ dizaines contre $8$ dizaines.
3. **Conclure** : $638$ est bien le plus petit : $638 < 683$.

::: resultat
Vrai : $<$ se lit « plus petit que ».
:::

::: attention Erreur fréquente
Tourner la pointe vers le plus grand nombre : la pointe montre toujours le plus petit.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cinq étiquettes",
        "partie": _P[2],
        "enonce": r"Noé a écrit ces cinq nombres sur des cartes. Cocher les phrases justes.",
        "figure": "g5_enonce",
        "choix": [r"Le plus petit est $257$.", r"Le plus grand est $572$.", r"Dans l'ordre croissant : $257$, $275$, $527$, $572$, $725$.",
                  r"$275 > 527$", r"$725$ vient juste après $572$ dans l'ordre croissant."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les centaines** : $257$ et $275$ en ont $2$ ; $527$ et $572$ en ont $5$ ; $725$ en a $7$ (figure).
2. **Les dizaines** : $257 < 275$ et $527 < 572$.
3. **Ranger** : $257 < 275 < 527 < 572 < 725$ ; le plus grand est $725$.

::: resultat
Justes : le plus petit est $257$ ; l'ordre croissant $257$, $275$, $527$, $572$, $725$ ; $725$ vient juste après $572$.
:::

::: attention Erreur fréquente
Choisir $572$ comme le plus grand parce que son $7$ est grand : les centaines comptent d'abord.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : encadrer, intercaler, la ligne graduée
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Encadrer",
        "partie": _P[3],
        "enonce": r"$463$ est entre $460$ et $470$.",
        "figure": "h1_enonce",
        "reponse": True,
        "explication": r"""1. **Les dizaines** : $463$ a $46$ dizaines (figure).
2. **Les dizaines voisines** : juste avant, $460$ ; juste après, $470$.
3. **Conclure** : $460 < 463 < 470$.

::: resultat
Vrai : $460 < 463 < 470$.
:::

::: attention Erreur fréquente
Encadrer par les centaines, $400$ et $500$, quand on demande les dizaines.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un point",
        "partie": _P[4],
        "enonce": r"Quel nombre est au point A ?",
        "figure": "h2_enonce",
        "choix": [r"$740$", r"$704$", r"$750$", r"$800$"],
        "bonne": 0,
        "explication": r"""1. **Le pas** : de $700$ à $710$, on avance de $10$ (figure).
2. **Les intervalles** : A est à $4$ intervalles de $700$.
3. **Le nombre** : $700$, $710$, $720$, $730$, $740$.

::: resultat
$740$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles, ce qui donne $750$, ou avancer de $1$ en $1$.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lire une ligne graduée",
        "partie": _P[4],
        "enonce": r"Pour lire le nombre du point B, ranger les étapes dans l'ordre.",
        "figure": "h3_enonce",
        "etapes": ["Repérer deux traits voisins dont on connaît les nombres.",
                   "Calculer leur différence : c'est le pas.",
                   "Compter les intervalles jusqu'au point B.",
                   "Ajouter un pas pour chaque intervalle."],
        "explication": r"""1. **Deux traits voisins** : $600$ et $610$ ; le pas est $610 - 600 = 10$ (figure).
2. **Les intervalles** : B est à $3$ intervalles après $610$.
3. **Le nombre** : $610 + 10 + 10 + 10 = 640$.

::: resultat
Deux traits voisins, le pas, les intervalles, puis ajouter les pas : B est à $640$.
:::

::: attention Erreur fréquente
Compter les intervalles avant de connaître le pas : on ne sait pas encore ce que vaut chacun.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Traits et intervalles",
        "partie": _P[4],
        "enonce": r"Sur cette ligne, de $500$ à $540$, il y a $5$ intervalles.",
        "figure": "h4_enonce",
        "reponse": False,
        "explication": r"""1. **Les traits** : $500$, $510$, $520$, $530$, $540$ : il y a $5$ traits (figure).
2. **Les intervalles** : les espaces entre deux traits voisins : il y en a $4$.
3. **Vérifier** : $4$ intervalles de $10$ : $10 + 10 + 10 + 10 = 40$, et $500 + 40 = 540$.

::: resultat
Faux : il y a $4$ intervalles.
:::

::: attention Erreur fréquente
Compter les traits au lieu des espaces : il y a toujours un trait de plus que d'intervalles.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Intercaler",
        "partie": _P[3],
        "enonce": r"Combien de nombres peut-on écrire entre $596$ et $603$ ?",
        "figure": "h5_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["7", "8"],
        "unite": "nombres",
        "placeholder": "nombre",
        "explication": r"""1. **Avancer de 1** : après $596$ viennent $597$, $598$, $599$ (figure).
2. **Passer la centaine** : puis $600$, $601$, $602$ ; ensuite vient $603$, qui n'est pas « entre ».
3. **Compter** : $597$, $598$, $599$, $600$, $601$, $602$ : $6$ nombres.

::: resultat
$6$ nombres.
:::

::: attention Erreur fréquente
Compter aussi $596$ et $603$ : « entre » ne prend pas les deux bornes.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer et ranger",
        "intro": "Comparer en commençant par les centaines, lire les signes < et >, ranger des étiquettes.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Encadrer et placer",
        "intro": "Encadrer, intercaler, lire une ligne graduée en comptant les intervalles.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
