# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer, ranger et graduer » (CE2, notion 335).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux M, C, D, U pour comparer rang par rang, rangement en cases, graduations
avec bonds comptés, encadrement et intercalation sur une graduation de pas 1, demi-droite depuis l'origine).
Vérifications : verif_quiz.py (comparaisons recalculées, premier rang différent, rangement, pas des graduations,
points lus, entiers intercalés).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Comparer deux nombres",
    "Ranger des nombres",
    "Encadrer et intercaler",
    "Lire le pas d'une graduation",
    "Le nombre et la distance depuis zéro",
]

_CHAPITRE = {
    "notion": 335,
    "titre": "Comparer, ranger et graduer",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer et ranger
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le plus grand",
        "partie": _P[0],
        "enonce": r"Quel est le plus grand de ces quatre nombres ?",
        "choix": [r"$8\,190$", r"$8\,099$", r"$8\,109$", r"$8\,091$"],
        "bonne": 0,
        "explication": r"""1. **Les milliers** : les quatre nombres ont $4$ chiffres et le même chiffre des milliers, $8$ (figure).
2. **Les centaines** : $8\,190$ et $8\,109$ ont $1$ centaine, les deux autres $0$ ; on garde $8\,190$ et $8\,109$.
3. **Les dizaines** : $9 > 0$, donc $8\,190 > 8\,109$.

::: resultat
Le plus grand est $8\,190$.
:::

::: attention Erreur fréquente
Choisir $8\,099$ parce qu'il a deux chiffres $9$ : les chiffres de droite ne décident que si les rangs de gauche sont égaux.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le premier rang différent",
        "partie": _P[0],
        "enonce": r"$3\,502 < 3\,520$",
        "reponse": True,
        "explication": r"""1. **Aligner les rangs** : $3\,502$ et $3\,520$ ont $4$ chiffres ; on compare depuis la gauche (figure).
2. **Le premier rang différent** : milliers égaux, centaines égales ; aux dizaines, $0 < 2$.
3. **Conclure** : le rang des dizaines décide : $3\,502 < 3\,520$.

::: resultat
Vrai : $3\,502$ est inférieur à $3\,520$.
:::

::: attention Erreur fréquente
Regarder d'abord les unités ($2 > 0$) : c'est le premier rang différent, en partant de la gauche, qui décide.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le rang qui décide",
        "partie": _P[0],
        "enonce": r"Pour comparer chaque paire de nombres, quel rang décide ? Associer chaque paire au rang qui décide.",
        "gauche": [r"$5\,384$ et $6\,384$", r"$2\,750$ et $2\,570$", r"$8\,416$ et $8\,461$", r"$3\,207$ et $3\,209$"],
        "droite": [r"les milliers", r"les centaines", r"les dizaines", r"les unités"],
        "explication": r"""1. **Partir de la gauche** : pour chaque paire, on compare les milliers, puis les centaines, les dizaines et les unités (figure).
2. **Le premier rang différent** : $5 < 6$ aux milliers ; $7 > 5$ aux centaines ; $1 < 6$ aux dizaines ; $7 < 9$ aux unités.
3. **Conclure** : $5\,384 < 6\,384$ ; $2\,750 > 2\,570$ ; $8\,416 < 8\,461$ ; $3\,207 < 3\,209$.

::: resultat
$5\,384$ et $6\,384$ : les milliers ; $2\,750$ et $2\,570$ : les centaines ; $8\,416$ et $8\,461$ : les dizaines ; $3\,207$ et $3\,209$ : les unités.
:::

::: attention Erreur fréquente
Chercher le rang où l'écart entre les chiffres est le plus grand : c'est le premier rang différent, en partant de la gauche, qui décide.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les gros chiffres à droite",
        "partie": _P[0],
        "enonce": r"Tom dit : « $2\,989$ est plus grand que $3\,001$, car il a plus de chiffres $9$. »",
        "reponse": False,
        "explication": r"""1. **Le nombre de chiffres** : $2\,989$ et $3\,001$ ont tous les deux $4$ chiffres (figure).
2. **Le rang de gauche** : aux milliers, $2 < 3$ ; ce rang décide tout de suite.
3. **Conclure** : $2\,989 < 3\,001$ ; les chiffres $9$ de droite ne comptent pas.

::: resultat
Faux : $2\,989$ est plus petit que $3\,001$.
:::

::: attention Erreur fréquente
Juger un nombre à ses gros chiffres : les $9$ des centaines et des dizaines valent moins qu'un millier de plus.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ordre décroissant",
        "partie": _P[1],
        "enonce": r"On range ces nombres dans l'ordre décroissant : $7\,610$ ; $7\,061$ ; $7\,160$ ; $7\,601$ ; $7\,106$. Cocher les affirmations justes.",
        "choix": [r"Le rangement commence par $7\,610$.",
                  r"Le rangement finit par $7\,061$.",
                  r"$7\,160$ vient juste après $7\,601$.",
                  r"$7\,106$ vient avant $7\,160$.",
                  r"Le rangement commence par $7\,061$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Décroissant** : du plus grand au plus petit ; tous ont $7$ milliers, on compare les centaines (figure).
2. **Les centaines** : $6$ pour $7\,610$ et $7\,601$, $1$ pour $7\,160$ et $7\,106$, $0$ pour $7\,061$.
3. **Départager** : $7\,610 > 7\,601$ et $7\,160 > 7\,106$ ; le rangement est $7\,610$ ; $7\,601$ ; $7\,160$ ; $7\,106$ ; $7\,061$.

::: resultat
Justes : le rangement commence par $7\,610$ ; il finit par $7\,061$ ; $7\,160$ vient juste après $7\,601$.
:::

::: attention Erreur fréquente
Ranger dans l'ordre croissant au lieu de l'ordre décroissant : l'ordre décroissant commence par le plus grand.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : encadrer et graduer
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Encadrer à la dizaine",
        "partie": _P[2],
        "enonce": r"$5\,830 < 5\,836 < 5\,840$ encadre $5\,836$ entre deux dizaines qui se suivent.",
        "reponse": True,
        "explication": r"""1. **Les dizaines voisines** : $5\,836$ se trouve entre $5\,830$ et $5\,840$ (figure).
2. **Deux dizaines qui se suivent** : $5\,830 + 10 = 5\,840$.
3. **Les signes** : $5\,830 < 5\,836$ et $5\,836 < 5\,840$ sont justes.

::: resultat
Vrai : c'est l'encadrement de $5\,836$ à la dizaine.
:::

::: attention Erreur fréquente
Encadrer entre $5\,800$ et $5\,900$ : c'est un encadrement à la centaine, pas à la dizaine.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver le pas",
        "partie": _P[3],
        "enonce": r"Les intervalles de cette graduation sont égaux. Quel est son pas ?",
        "figure": "f2_enonce",
        "choix": [r"$50$", r"$40$", r"$100$", r"$200$"],
        "bonne": 0,
        "explication": r"""1. **L'écart entre les repères** : $1\,400 - 1\,200 = 200$ (figure).
2. **Compter les intervalles** : il y a $5$ traits, mais $4$ intervalles.
3. **Le pas** : $200$ partagé en $4$ intervalles égaux donne $50$ ; vérification : $4 \times 50 = 200$.

::: resultat
Le pas de cette graduation est $50$.
:::

::: attention Erreur fréquente
Partager $200$ par le nombre de traits, $5$ : on trouve $40$, mais ce sont les intervalles qu'il faut compter.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Intercaler",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre croissant tous les entiers strictement compris entre $3\,996$ et $4\,002$.",
        "etapes": [r"$3\,997$", r"$3\,998$", r"$3\,999$", r"$4\,000$", r"$4\,001$"],
        "explication": r"""1. **Exclure les bornes** : « strictement » : on ne prend ni $3\,996$ ni $4\,002$ (figure).
2. **Avancer de un en un** : $3\,997$ ; $3\,998$ ; $3\,999$ ; puis $3\,999 + 1 = 4\,000$ : on change de millier.
3. **S'arrêter avant la borne** : $4\,001$, car $4\,001 + 1 = 4\,002$ est la borne.

::: resultat
$3\,997$ ; $3\,998$ ; $3\,999$ ; $4\,000$ ; $4\,001$.
:::

::: attention Erreur fréquente
Ajouter les bornes $3\,996$ et $4\,002$ : « strictement compris » les exclut.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Traits ou intervalles",
        "partie": _P[3],
        "enonce": r"Léa compte les traits à partir de $8\,000$ : « 1, 2, 3, 4 ». Elle dit que le point A est à $8\,400$.",
        "figure": "f4_enonce",
        "reponse": False,
        "explication": r"""1. **Le pas** : de $8\,000$ à $8\,500$, il y a $5$ intervalles ; $500$ partagé en $5$ donne un pas de $100$ (figure).
2. **Compter les intervalles** : de $8\,000$ jusqu'à A, il y a $3$ intervalles, pas $4$.
3. **Lire A** : trois pas de $100$ après $8\,000$ : $8\,300$.

::: resultat
Faux : le point A est à $8\,300$.
:::

::: attention Erreur fréquente
Compter le trait de départ comme un pas : on compte les intervalles, pas les traits.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Depuis l'origine",
        "partie": _P[4],
        "enonce": r"Sur cette demi-droite, l'origine est $0$ et chaque intervalle représente $500$ unités. À combien d'unités de l'origine se trouve le point M ?",
        "figure": "f5_enonce",
        "nature": "nombre",
        "reponses": ["3500"],
        "acceptees": ["3500", "3 500"],
        "refusees": ["7", "3000", "4000"],
        "placeholder": "nombre",
        "unite": "unités",
        "explication": r"""1. **Compter les intervalles** : de l'origine jusqu'à M, il y a $7$ intervalles (figure).
2. **Un intervalle, $500$ unités** : $7$ intervalles représentent $7$ fois $500$ unités.
3. **Calculer** : $7 \times 500 = 3\,500$.

::: resultat
Le point M est à $3\,500$ unités de l'origine.
:::

::: attention Erreur fréquente
Répondre $7$, le nombre d'intervalles : chaque intervalle représente $500$ unités, pas $1$.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer et ranger",
        "intro": "Comparer rang par rang depuis la gauche, utiliser les signes, ranger dans l'ordre croissant ou décroissant.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Encadrer et graduer",
        "intro": "Encadrer et intercaler, trouver le pas d'une graduation, lire un point depuis l'origine.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
