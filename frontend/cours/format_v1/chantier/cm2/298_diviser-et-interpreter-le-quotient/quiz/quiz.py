# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Diviser et interpréter le quotient » (CM2, notion 298).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (boîtes remplies et reste à part, tableau des groupes, potence pas à pas, encadrement
du quotient, tableau de contrôle, partage exact rang par rang, barre partagée, chaîne de raisonnement).
Vérifications : verif_quiz.py (divisions euclidiennes recalculées, reste plus petit que le diviseur, potence relue
chiffre par chiffre, partages exacts refaits, pièges expliqués, appariement unique, ordre des étapes, données
absentes des sources).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager ou former des groupes ?",
    "Poser une division",
    "Continuer un partage exact",
    "Choisir une réponse qui a du sens",
]

_CHAPITRE = {
    "notion": 298,
    "titre": "Diviser et interpréter le quotient",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : division euclidienne et potence
    {
        "id": "q1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ranger des œufs",
        "partie": _P[0],
        "enonce": r"On range $44$ œufs dans des boîtes de $6$. Quelle égalité décrit ce rangement ?",
        "choix": [r"$44 = 6 \times 7 + 2$", r"$44 = 6 \times 6 + 8$", r"$44 = 6 \times 8 - 4$", r"$44 = 6 \times 7 + 3$"],
        "bonne": 0,
        "explication": r"""1. **Chercher les multiples de $6$ autour de $44$** : $6 \times 7 = 42$ et $6 \times 8 = 48$ ; $44$ est entre les deux (figure).
2. **Le quotient et le reste** : $7$ boîtes pleines, et $44 - 42 = 2$ œufs à part ; $2 < 6$.
3. **Écarter les autres** : $6 \times 6 + 8 = 44$ est juste, mais $8 > 6$ : on peut encore remplir une boîte ; $6 \times 7 + 3 = 45$ ; et une division euclidienne s'écrit avec un reste ajouté, pas retiré.

::: resultat
$44 = 6 \times 7 + 2$ : $7$ boîtes pleines et $2$ œufs à part.
:::

::: attention Erreur fréquente
Accepter un reste plus grand que le diviseur : avec $8$ œufs restants, on remplirait encore une boîte de $6$.
:::""",
        "figure_corrige": "q1_corrige",
    },
    {
        "id": "q2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une égalité juste ne suffit pas",
        "partie": _P[0],
        "enonce": r"$50 = 7 \times 6 + 8$ est la division euclidienne de $50$ par $7$.",
        "reponse": False,
        "explication": r"""1. **L'égalité est juste** : $7 \times 6 + 8 = 42 + 8 = 50$.
2. **Mais le reste est trop grand** : $8 > 7$ : on peut encore faire un groupe de $7$ (figure).
3. **Corriger** : $7 \times 7 = 49$, donc $50 = 7 \times 7 + 1$, avec $1 < 7$.

::: resultat
Faux : la division euclidienne de $50$ par $7$ est $50 = 7 \times 7 + 1$.
:::

::: attention Erreur fréquente
Se contenter d'une égalité juste : il faut aussi que le reste soit **plus petit que le diviseur**.
:::""",
        "figure_corrige": "q2_corrige",
    },
    {
        "id": "q3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un zéro au quotient",
        "partie": _P[1],
        "enonce": r"Dans la division euclidienne de $2\,742$ par $9$, quel est le quotient ?",
        "nature": "nombre",
        "reponses": ["304"],
        "acceptees": ["304"],
        "refusees": ["34", "305", "340"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Commencer par le bon rang** : $2$ milliers, c'est moins que $9$ ; on partage $27$ centaines : $27 = 9 \times 3$, on écrit $3$ au quotient, il reste $0$ (figure).
2. **Le rang des dizaines** : on abaisse le $4$ ; $4 < 9$, on écrit $0$ au quotient.
3. **Le rang des unités** : on abaisse le $2$ ; $42 = 9 \times 4 + 6$, on écrit $4$. Contrôle : $9 \times 304 + 6 = 2\,742$, avec $6 < 9$.

::: resultat
Le quotient est $304$ (et le reste est $6$).
:::

::: attention Erreur fréquente
Oublier le zéro des dizaines et écrire $34$ : un rang qui ne donne aucune part s'écrit quand même au quotient, avec un $0$.
:::""",
        "figure_corrige": "q3_corrige",
    },
    {
        "id": "q4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Estimer avant de poser",
        "partie": _P[1],
        "enonce": r"Sans poser la division, on peut savoir que le quotient de $3\,744 \div 8$ a trois chiffres.",
        "reponse": True,
        "explication": r"""1. **Encadrer par des produits simples** : $8 \times 100 = 800$ et $8 \times 1\,000 = 8\,000$ (figure).
2. **Situer le dividende** : $800 < 3\,744 < 8\,000$, donc le quotient est entre $100$ et $1\,000$ : il a trois chiffres.
3. **Le premier rang à partager** : $3$ milliers, c'est moins que $8$ ; on commence par $37$ centaines, qui donnent le chiffre des centaines. Le calcul complet donne $3\,744 \div 8 = 468$.

::: resultat
Vrai : le quotient est entre $100$ et $1\,000$ ; il vaut $468$.
:::

::: attention Erreur fréquente
Croire que le quotient a autant de chiffres que le dividende : $3\,744$ en a quatre, mais on commence par $37$ centaines, donc le quotient n'en a que trois.
:::""",
        "figure_corrige": "q4_corrige",
    },
    {
        "id": "q5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler des divisions",
        "partie": _P[1],
        "enonce": r"Léna a posé cinq divisions euclidiennes. Cocher celles qui sont justes.",
        "choix": [r"$1\,563 \div 7$ : quotient $223$, reste $2$",
                  r"$968 \div 4$ : quotient $242$, reste $0$",
                  r"$2\,105 \div 5$ : quotient $41$, reste $0$",
                  r"$730 \div 6$ : quotient $120$, reste $10$",
                  r"$4\,851 \div 9$ : quotient $539$, reste $0$"],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Contrôler chaque division** : le diviseur fois le quotient, plus le reste, doit redonner le dividende, et le reste doit être plus petit que le diviseur (figure).
2. **Les justes** : $7 \times 223 + 2 = 1\,563$ ; $4 \times 242 = 968$ ; $9 \times 539 = 4\,851$.
3. **Les fausses** : $5 \times 41 = 205$, pas $2\,105$ : il manque le zéro des dizaines, et $2\,105 \div 5 = 421$. Puis $6 \times 120 + 10 = 730$, mais $10 > 6$ : en fait $730 = 6 \times 121 + 4$.

::: resultat
Justes : $1\,563 \div 7$, quotient $223$, reste $2$ ; $968 \div 4$, quotient $242$, reste $0$ ; $4\,851 \div 9$, quotient $539$, reste $0$.
:::

::: attention Erreur fréquente
Ne contrôler que l'égalité : $6 \times 120 + 10$ fait bien $730$, mais un reste de $10$ contient encore un groupe de $6$.
:::""",
        "figure_corrige": "q5_corrige",
    },
    # ================================================================ quiz 2 : partage exact et sens du reste
    {
        "id": "r1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le reste n'est pas un chiffre après la virgule",
        "partie": _P[3],
        "enonce": r"$29 = 4 \times 7 + 1$, donc le partage exact de $29$ par $4$ donne $7{,}1$.",
        "reponse": False,
        "explication": r"""1. **Le reste compte des unités** : il reste $1$ unité entière, pas $1$ dixième (figure).
2. **Continuer le partage** : $1$ unité, c'est $10$ dixièmes ; $10 = 4 \times 2 + 2$ ; les $2$ dixièmes restants font $20$ centièmes, et $20 = 4 \times 5$.
3. **Conclure et contrôler** : $29 \div 4 = 7{,}25$ ; $7{,}25 \times 4 = 29$.

::: resultat
Faux : $29 \div 4 = 7{,}25$.
:::

::: attention Erreur fréquente
Écrire le reste après la virgule : le reste $1$ est une unité entière, qu'il faut encore partager en dixièmes, puis en centièmes.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Une division, quatre questions",
        "partie": _P[3],
        "enonce": r"On range $58$ crayons dans des boîtes de $6$. Associer chaque question à sa réponse.",
        "gauche": [r"Boîtes pleines", r"Boîtes pour ranger tous les crayons", r"Crayons hors des boîtes pleines",
                   r"Crayons qui manquent pour remplir une boîte de plus"],
        "droite": [r"$9$", r"$10$", r"$4$", r"$2$"],
        "explication": r"""1. **La division euclidienne** : $6 \times 9 = 54$ et $6 \times 10 = 60$ ; donc $58 = 6 \times 9 + 4$, avec $4 < 6$ (figure).
2. **Lire le quotient et le reste** : $9$ boîtes sont pleines ; $4$ crayons restent à part.
3. **Adapter à la question** : pour tout ranger, il faut une boîte de plus : $9 + 1 = 10$ ; pour la remplir, il manque $6 - 4 = 2$ crayons.

::: resultat
Boîtes pleines : $9$. Pour tout ranger : $10$. Hors des boîtes pleines : $4$. Crayons qui manquent : $2$.
:::

::: attention Erreur fréquente
Répondre $9$ pour ranger tous les crayons : les $4$ crayons restants ont eux aussi besoin d'une boîte.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un partage exact pas à pas",
        "partie": _P[2],
        "enonce": r"On répartit exactement $34\ \text{kg}$ de farine dans $8$ sacs identiques. Remettre dans l'ordre les étapes du partage.",
        "etapes": [r"Partager les unités : $34 = 8 \times 4 + 2.$",
                   r"Échanger le reste : $2$ unités font $20$ dixièmes.",
                   r"Partager les dixièmes : $20 = 8 \times 2 + 4.$",
                   r"Échanger le reste : $4$ dixièmes font $40$ centièmes.",
                   r"Partager les centièmes : $40 = 8 \times 5$, donc chaque sac contient $4{,}25\ \text{kg}.$"],
        "explication": r"""1. **Les unités d'abord** : $34 = 8 \times 4 + 2$ : $4\ \text{kg}$ par sac, il reste $2\ \text{kg}$ (figure).
2. **Échanger, puis partager les dixièmes** : $2$ unités, c'est $20$ dixièmes ; $20 = 8 \times 2 + 4$ ; on écrit la virgule, puis le chiffre $2$.
3. **Échanger, puis partager les centièmes** : $4$ dixièmes, c'est $40$ centièmes ; $40 = 8 \times 5$. Contrôle : $4{,}25 \times 8 = 34$.

::: resultat
Unités, échange, dixièmes, échange, centièmes : chaque sac contient $4{,}25\ \text{kg}$.
:::

::: attention Erreur fréquente
Partager un reste sans l'échanger : chaque reste doit d'abord être changé en unités dix fois plus petites (dixièmes, puis centièmes).
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Partager une somme d'argent",
        "partie": _P[2],
        "enonce": r"Quatre amis se partagent exactement $71\ \text{€}$. Chacun reçoit $17{,}75\ \text{€}$.",
        "reponse": True,
        "explication": r"""1. **Partager les euros** : $71 = 4 \times 17 + 3$ : $17\ \text{€}$ chacun, il reste $3\ \text{€}$ (figure).
2. **Continuer en dixièmes, puis en centièmes** : $3\ \text{€}$, c'est $30$ dixièmes d'euro, et $30 = 4 \times 7 + 2$ ; puis $2$ dixièmes font $20$ centièmes, et $20 = 4 \times 5$.
3. **Contrôler** : $17{,}75 \times 4 = 71$.

::: resultat
Vrai : chacun reçoit $17{,}75\ \text{€}$.
:::

::: attention Erreur fréquente
S'arrêter à $17\ \text{€}$ avec un reste : une somme d'argent se partage encore en centimes, il faut continuer le partage.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Asseoir tout le monde",
        "partie": _P[3],
        "enonce": r"Pour un repas, $214$ invités s'assoient à des tables de $9$ places. Combien de tables faut-il installer pour que tout le monde soit assis ?",
        "nature": "nombre",
        "reponses": ["24"],
        "acceptees": ["24"],
        "refusees": ["23", "7", "23,7"],
        "placeholder": "nombre de tables",
        "explication": r"""1. **La division euclidienne** : $9 \times 23 = 207$ et $9 \times 24 = 216$ ; donc $214 = 9 \times 23 + 7$ (figure).
2. **Lire le résultat** : $23$ tables sont complètes, et $7$ invités n'ont pas encore de place.
3. **Répondre à la question** : tout le monde doit être assis, il faut une table de plus : $23 + 1 = 24$.

::: resultat
Il faut $24$ tables ; la dernière accueille $7$ invités.
:::

::: attention Erreur fréquente
Répondre $23$ : ce sont les tables **complètes** ; les $7$ invités restants ont besoin d'une table de plus. Et le reste ne s'écrit pas après la virgule : $23{,}7$ n'a pas de sens ici.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Division euclidienne et potence",
        "intro": "Écrire une division euclidienne avec un reste plus petit que le diviseur, poser une division rang par rang, estimer le quotient et contrôler.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("q1", "q2", "q3", "q4", "q5")],
    },
    {
        "titre": "Partage exact et sens du reste",
        "intro": "Continuer un partage aux dixièmes et aux centièmes, et choisir quoi faire du quotient et du reste selon la question.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
