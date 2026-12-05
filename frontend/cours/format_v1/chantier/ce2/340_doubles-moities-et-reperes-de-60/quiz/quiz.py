# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Doubles, moitiés et repères de 60 » (CE2, notion 340).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes à l'échelle : deux parts égales, partages successifs ; arbres « par parties » :
le nombre, ses parties, leurs doubles ou leurs moitiés, puis la réunion ; droites graduées de 25 en 25 avec leurs
bonds ; jetons en paquets ; tableau des doubles et moitiés).
Vérifications : verif_quiz.py (chaque double et chaque moitié refaits, parties recomposées, bonds de 25 recomptés,
paquets et reste recomptés ; pièges recalculés : ajouter deux, partie oubliée, double au lieu de moitié, paire
de 60 inexistante).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) ; le double de la partie III
est un fait du tableau à mémoriser, présent dans le cours.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Doubler et partager en deux",
    "Doubler et partager par parties",
    "Les faits à mémoriser dans les deux sens",
    "Les multiples de 25",
    "Les produits qui donnent 60",
]

_CHAPITRE = {
    "notion": 340,
    "titre": "Doubles, moitiés et repères de 60",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : doubler et partager
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le double",
        "partie": _P[0],
        "enonce": r"Quel est le double de $34$ ?",
        "choix": [r"$68$", r"$36$", r"$17$", r"$102$"],
        "bonne": 0,
        "explication": r"""1. **Le sens du mot** : le double de $34$, c'est deux fois $34$ : deux parts égales de $34$ (figure).
2. **Calculer** : $34 + 34 = 68$, c'est-à-dire $2 \times 34 = 68$.
3. **Contrôler** : la moitié de $68$ redonne $34$, car $68$ est formé de deux parts de $34$.

::: resultat
Le double de $34$ est $68$.
:::

::: attention Erreur fréquente
Ajouter deux au lieu de doubler : $34 + 2 = 36$ n'est pas le double de $34$.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La moitié",
        "partie": _P[0],
        "enonce": r"La moitié de $58$ est $29$.",
        "reponse": True,
        "explication": r"""1. **Le sens du mot** : la moitié de $58$, c'est chacune des deux parts égales qui forment $58$ (figure).
2. **Contrôler en doublant** : $29 + 29 = 58$ ; les deux parts sont égales et redonnent $58$.
3. **Conclure** : $29$ est bien la moitié de $58$.

::: resultat
Vrai : $29 + 29 = 58$, donc la moitié de $58$ est $29$.
:::

::: attention Erreur fréquente
Partager en deux parts inégales, par exemple $30$ et $28$ : ce ne sont pas deux moitiés.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Par parties simples",
        "partie": _P[1],
        "enonce": r"Calculer chaque double ou chaque moitié en séparant le nombre en parties simples, puis l'associer à son résultat.",
        "gauche": [r"le double de $38$", r"la moitié de $96$", r"le double de $135$", r"la moitié de $520$"],
        "droite": [r"$76$", r"$48$", r"$270$", r"$260$"],
        "explication": r"""1. **Séparer** : $38 = 30 + 8$ ; $96 = 80 + 16$ ; $135 = 100 + 35$ ; $520 = 500 + 20$ (figure).
2. **Doubler ou partager chaque partie** : $60 + 16 = 76$ ; $40 + 8 = 48$ ; $200 + 70 = 270$ ; $250 + 10 = 260$.
3. **Contrôler** : $48 + 48 = 96$ et $260 + 260 = 520$ ; les moitiés redonnent les nombres de départ.

::: resultat
Le double de $38$ : $76$ ; la moitié de $96$ : $48$ ; le double de $135$ : $270$ ; la moitié de $520$ : $260$.
:::

::: attention Erreur fréquente
Doubler seulement une partie : pour $38$, $60 + 8 = 68$ ; il faut doubler aussi le $8$.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Ne rien oublier",
        "partie": _P[1],
        "enonce": r"Pour la moitié de $680$, Tom sépare $600$ et $80$, puis calcule $300 + 80 = 380$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Les parties** : $680 = 600 + 80$ ; il faut partager les deux parties (figure).
2. **Partager chaque partie** : la moitié de $600$ est $300$, la moitié de $80$ est $40$ : $300 + 40 = 340$.
3. **Contrôler** : $340 + 340 = 680$ ; avec le résultat de Tom, $380 + 380 = 760$, trop.

::: resultat
Faux : la moitié de $680$ est $340$.
:::

::: attention Erreur fréquente
Oublier de partager une partie : Tom a gardé $80$ en entier au lieu de prendre sa moitié, $40$.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plusieurs découpages",
        "partie": _P[1],
        "enonce": r"On cherche la moitié de $430$. Cocher les calculs justes.",
        "choix": [r"$430 = 400 + 30$, puis $200 + 15 = 215$.",
                  r"$430 = 420 + 10$, puis $210 + 5 = 215$.",
                  r"On vérifie en doublant : $215 + 215 = 430$.",
                  r"$430 = 400 + 30$, puis $200 + 30 = 230$.",
                  r"La moitié de $430$ est $860$, car $430 + 430 = 860$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Un découpage** : $430 = 400 + 30$ ; moitiés $200$ et $15$ ; $200 + 15 = 215$ (figure).
2. **Un autre découpage** : $430 = 420 + 10$ ; moitiés $210$ et $5$ ; on trouve encore $215$.
3. **Vérifier** : $215 + 215 = 430$ ; $230$ garde le $30$ sans le partager, et $860$ est le double, pas la moitié.

::: resultat
Justes : $430 = 400 + 30$, puis $200 + 15 = 215$ ; $430 = 420 + 10$, puis $210 + 5 = 215$ ; on vérifie en doublant : $215 + 215 = 430$.
:::

::: attention Erreur fréquente
Doubler au lieu de partager : la moitié est plus petite que le nombre, le double est plus grand.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : repères à connaître
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dans les deux sens",
        "partie": _P[2],
        "enonce": r"Le double de $19$ est $38$ ; donc la moitié de $38$ est $19$.",
        "reponse": True,
        "explication": r"""1. **Le double** : $19 + 19 = 38$ (figure).
2. **Lire dans l'autre sens** : $38$ est formé de deux parts égales de $19$ : la moitié de $38$ est $19$.
3. **Conclure** : un double connu donne aussitôt une moitié.

::: resultat
Vrai : $19 + 19 = 38$, donc la moitié de $38$ est $19$.
:::

::: attention Erreur fréquente
Apprendre les doubles dans un seul sens : chaque fait se lit aussi de droite à gauche, comme une moitié.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter de 25 en 25",
        "partie": _P[3],
        "enonce": r"Combien de groupes de $25$ faut-il pour faire $125$ ?",
        "choix": [r"$5$", r"$4$", r"$6$", r"$50$"],
        "bonne": 0,
        "explication": r"""1. **Compter de $25$ en $25$** : $25$ ; $50$ ; $75$ ; $100$ ; $125$ (figure).
2. **Compter les bonds** : on a fait $5$ bonds de $25$ : $5 \times 25 = 125$.
3. **Avec les repères** : $4 \times 25 = 100$, puis encore $25$ : $100 + 25 = 125$.

::: resultat
Il faut $5$ groupes de $25$ : $5 \times 25 = 125$.
:::

::: attention Erreur fréquente
S'arrêter à $100$ : $4$ groupes de $25$ font $100$, il en faut un de plus pour $125$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Partager 60",
        "partie": _P[4],
        "enonce": r"On range $60$ crayons dans $4$ pots, autant dans chaque pot. Remettre les étapes dans l'ordre.",
        "etapes": [r"Écrire $4 \times \ldots = 60$ : on cherche le contenu d'un pot.",
                   r"Partager $60$ en deux : $30$ crayons pour deux pots.",
                   r"Partager $30$ en deux : $15$ crayons par pot.",
                   r"Vérifier : $4 \times 15 = 60$, il ne reste aucun crayon."],
        "explication": r"""1. **Écrire le partage** : $4$ pots égaux, on cherche $4 \times \ldots = 60$ (figure).
2. **Partager deux fois en deux** : quatre parts, c'est la moitié de la moitié : $60$, puis $30$, puis $15$.
3. **Vérifier** : $15 + 15 + 15 + 15 = 60$ ; $4 \times 15$ est l'une des six paires de $60$.

::: resultat
Écrire $4 \times \ldots = 60$ ; partager en deux ; partager encore en deux ; vérifier : $15$ crayons par pot.
:::

::: attention Erreur fréquente
Partager une seule fois en deux : $30$ crayons, c'est la part de deux pots, pas d'un seul.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les six paires",
        "partie": _P[4],
        "enonce": r"Avec $60$ jetons, on peut faire $8$ paquets égaux, sans jeton de reste.",
        "reponse": False,
        "explication": r"""1. **Essayer avec $8$** : $8 \times 7 = 56$ et $8 \times 8 = 64$ : aucun produit par $8$ ne donne $60$ (figure).
2. **Le reste** : avec $8$ paquets de $7$, il reste $60 - 56 = 4$ jetons.
3. **Les six paires** : $60 = 1 \times 60 = 2 \times 30 = 3 \times 20 = 4 \times 15 = 5 \times 12 = 6 \times 10$ ; $8$ n'y figure pas.

::: resultat
Faux : $8 \times 7 = 56$ et $8 \times 8 = 64$ ; on ne peut pas faire $8$ paquets égaux de $60$ jetons.
:::

::: attention Erreur fréquente
Croire que $60$ se partage en n'importe quel nombre de paquets : seuls $1$, $2$, $3$, $4$, $5$, $6$, $10$, $12$, $15$, $20$, $30$ et $60$ conviennent.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des groupes de 25",
        "partie": _P[3],
        "enonce": r"Une boîte contient $25$ perles. Combien de perles y a-t-il dans $7$ boîtes ?",
        "nature": "nombre",
        "reponses": ["175"],
        "acceptees": ["175"],
        "refusees": ["150", "200", "32"],
        "placeholder": "nombre",
        "unite": "perles",
        "explication": r"""1. **Séparer les boîtes** : $7 = 4 + 3$ ; on utilise les repères $4 \times 25 = 100$ et $3 \times 25 = 75$ (figure).
2. **Réunir** : $100 + 75 = 175$, donc $7 \times 25 = 175$.
3. **Contrôler en comptant de $25$ en $25$** : $25$, $50$, $75$, $100$, $125$, $150$, $175$ : sept bonds.

::: resultat
Il y a $175$ perles dans les $7$ boîtes.
:::

::: attention Erreur fréquente
Ajouter le nombre de boîtes au contenu d'une boîte, $25 + 7 = 32$ : il faut $7$ groupes de $25$.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Doubler et partager",
        "intro": "Calculer un double et une moitié, séparer un nombre en parties simples, vérifier une moitié en la doublant.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Doubles, 25 et 60",
        "intro": "Lire un double dans les deux sens, compter de 25 en 25 et utiliser les six paires de facteurs de 60.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
