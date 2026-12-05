# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Soustraire en colonnes » (CE2, notion 337).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (soustractions posées dans un support en colonnes M, C, D, U : chiffres barrés en orange
quand ils donnent un groupe, nouveaux nombres de groupes écrits au-dessus en orange, différence en vert ; additions
de contrôle posées avec leurs retenues ; tableau d'estimation).
Vérifications : verif_quiz.py (chaque soustraction posée refaite colonne par colonne, échanges recalculés, y compris
à travers les zéros ; additions de contrôle refaites ; pièges recalculés : chiffres inversés, groupe ouvert sans
diminuer le rang qui le donne, estimations).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Poser la soustraction",
    "Quand il faut échanger",
    "Vérifier par une addition",
    "Estimer et calculer de tête",
]

_CHAPITRE = {
    "notion": 337,
    "titre": "Soustraire en colonnes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser et échanger
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aligner par la droite",
        "partie": _P[0],
        "enonce": r"Pour poser $5\,786 - 243$, sous quel chiffre de $5\,786$ place-t-on le $2$ de $243$ ?",
        "choix": [r"sous le $7$", r"sous le $5$", r"sous le $8$", r"sous le $6$"],
        "bonne": 0,
        "explication": r"""1. **Aligner par la droite** : les unités sous les unités ; le $3$ de $243$ va sous le $6$ de $5\,786$ (figure).
2. **Les centaines** : le $2$ de $243$ compte des centaines ; il va sous le $7$, chiffre des centaines de $5\,786$.
3. **Calculer** : $6 - 3 = 3$, $8 - 4 = 4$, $7 - 2 = 5$ et les $5$ milliers restent : $5\,786 - 243 = 5\,543$.

::: resultat
Le $2$ se place sous le $7$, chiffre des centaines de $5\,786$.
:::

::: attention Erreur fréquente
Aligner par la gauche, le $2$ sous le $5$ : on retirerait $2\,430$ au lieu de $243$.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sans échange",
        "partie": _P[0],
        "enonce": r"On pose $6\,947 - 2\,315$ : aucun échange n'est nécessaire et la différence est $4\,632$.",
        "reponse": True,
        "explication": r"""1. **Comparer chaque colonne** : $7$ et $5$, $4$ et $1$, $9$ et $3$, $6$ et $2$ : le chiffre du haut est toujours le plus grand, il n'y a aucun échange (figure).
2. **Retirer rang par rang** : $7 - 5 = 2$, $4 - 1 = 3$, $9 - 3 = 6$, $6 - 2 = 4$.
3. **Contrôler** : $4\,632 + 2\,315 = 6\,947$, on retrouve le premier terme.

::: resultat
Vrai : sans échange, $6\,947 - 2\,315 = 4\,632$.
:::

::: attention Erreur fréquente
Commencer par les milliers : quand une colonne demande un échange, il faut alors revenir corriger les chiffres déjà écrits.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer avec des échanges",
        "partie": _P[1],
        "enonce": r"Poser chaque soustraction, puis l'associer à sa différence.",
        "gauche": [r"$3\,652 - 1\,427$", r"$5\,384 - 2\,591$", r"$7\,206 - 3\,148$", r"$4\,513 - 1\,876$"],
        "droite": [r"$2\,225$", r"$2\,793$", r"$4\,058$", r"$2\,637$"],
        "explication": r"""1. **Poser** : on aligne les unités et l'on calcule de droite à gauche ; chaque chiffre barré a donné un groupe au rang de droite (figure).
2. **Les échanges** : dans $3\,652 - 1\,427$, il manque des unités : on ouvre une dizaine, $12 - 7 = 5$ ; dans $7\,206 - 3\,148$, il n'y a pas de dizaine : on ouvre une centaine, puis une dizaine, $16 - 8 = 8$.
3. **Les différences** : $3\,652 - 1\,427 = 2\,225$ ; $5\,384 - 2\,591 = 2\,793$ ; $7\,206 - 3\,148 = 4\,058$ ; $4\,513 - 1\,876 = 2\,637$.

::: resultat
$3\,652 - 1\,427$ : $2\,225$ ; $5\,384 - 2\,591$ : $2\,793$ ; $7\,206 - 3\,148$ : $4\,058$ ; $4\,513 - 1\,876$ : $2\,637$.
:::

::: attention Erreur fréquente
Ouvrir un groupe sans diminuer le chiffre qui l'a donné : pour $5\,384 - 2\,591$, on trouverait $3\,893$ au lieu de $2\,793$.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Ne pas inverser les chiffres",
        "partie": _P[1],
        "enonce": r"Hugo calcule $7\,342 - 2\,815$ en colonnes et trouve $5\,533$.",
        "reponse": False,
        "explication": r"""1. **Les unités** : il manque des unités, on ouvre une dizaine : $12 - 5 = 7$ et il reste $3$ dizaines (figure).
2. **Les autres rangs** : $3 - 1 = 2$ ; il manque des centaines, on ouvre un millier : $13 - 8 = 5$ ; puis $6 - 2 = 4$.
3. **Conclure** : $7\,342 - 2\,815 = 4\,527$ ; Hugo a retiré le petit chiffre du grand dans chaque colonne, sans faire d'échange.

::: resultat
Faux : $7\,342 - 2\,815 = 4\,527$.
:::

::: attention Erreur fréquente
Retourner une colonne, « $5$ moins $2$ » au lieu de « $2$ moins $5$ » : on retire le mauvais nombre ; quand le chiffre du haut est trop petit, on ouvre un groupe.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Échanger à travers des zéros",
        "partie": _P[1],
        "enonce": r"On pose $6\,005 - 2\,738$. Cocher les affirmations justes.",
        "choix": [r"La différence est $3\,267$.",
                  r"Pour avoir assez d'unités, on ouvre un millier.",
                  r"Aux unités, on calcule $15 - 8 = 7$.",
                  r"La différence est $4\,267$.",
                  r"Après les échanges, le chiffre des milliers est encore $6$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Traverser les zéros** : il manque des unités et il n'y a ni dizaine ni centaine : on ouvre un millier, puis une centaine, puis une dizaine (figure).
2. **Les groupes obtenus** : $5$ milliers, $9$ centaines, $9$ dizaines et $15$ unités ; on retire : $15 - 8 = 7$, $9 - 3 = 6$, $9 - 7 = 2$, $5 - 2 = 3$.
3. **Contrôler** : $3\,267 + 2\,738 = 6\,005$ : on retrouve le premier terme.

::: resultat
Justes : la différence est $3\,267$ ; pour avoir assez d'unités, on ouvre un millier ; aux unités, on calcule $15 - 8 = 7$.
:::

::: attention Erreur fréquente
Oublier de diminuer le millier ouvert : on garde $6$ milliers et l'on trouve $4\,267$ au lieu de $3\,267$.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : vérifier et estimer
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'addition de contrôle",
        "partie": _P[2],
        "enonce": r"Pour contrôler $5\,274 - 1\,836 = 3\,438$, on calcule $3\,438 + 1\,836$ : on retrouve $5\,274$, donc la différence est juste.",
        "reponse": True,
        "explication": r"""1. **La règle** : différence + second terme = premier terme (figure).
2. **Calculer l'addition** : $8 + 6 = 14$, on écrit $4$ et on retient $1$ ; $3 + 3 + 1 = 7$ ; $4 + 8 = 12$, on écrit $2$ et on retient $1$ ; $3 + 1 + 1 = 5$.
3. **Conclure** : $3\,438 + 1\,836 = 5\,274$, le premier terme : la différence $3\,438$ est juste.

::: resultat
Vrai : $3\,438 + 1\,836 = 5\,274$.
:::

::: attention Erreur fréquente
Ajouter la différence au premier terme, $3\,438 + 5\,274$ : on doit ajouter le nombre retiré, $1\,836$.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Estimer une différence",
        "partie": _P[3],
        "enonce": r"Quelle estimation convient pour $7\,912 - 3\,087$ ?",
        "choix": [r"environ $4\,800$", r"environ $4\,000$", r"environ $480$", r"environ $11\,000$"],
        "bonne": 0,
        "explication": r"""1. **Arrondir les termes** : $7\,912$ est proche de $7\,900$ et $3\,087$ de $3\,100$ (figure).
2. **Calculer de tête** : $7\,900 - 3\,100 = 4\,800$.
3. **Contrôler** : la différence exacte est $7\,912 - 3\,087 = 4\,825$, bien proche de $4\,800$.

::: resultat
La différence vaut environ $4\,800$.
:::

::: attention Erreur fréquente
Additionner les arrondis, $7\,900 + 3\,100 = 11\,000$ : on cherche ce qui reste, pas le total.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier pas à pas",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes qui vérifient $3\,402 - 1\,765 = 1\,637$.",
        "etapes": [r"Poser $1\,637 + 1\,765$ : la différence plus le second terme.",
                   r"Unités : $7 + 5 = 12$, on écrit $2$ et on retient $1$ dizaine.",
                   r"Dizaines : $3 + 6 + 1 = 10$, on écrit $0$ et on retient $1$ centaine.",
                   r"Centaines : $6 + 7 + 1 = 14$, on écrit $4$ et on retient $1$ millier.",
                   r"Milliers : $1 + 1 + 1 = 3$ ; on retrouve $3\,402$, la différence est juste."],
        "explication": r"""1. **Choisir l'addition** : on ajoute la différence $1\,637$ et le second terme $1\,765$ (figure).
2. **Calculer de droite à gauche** : trois colonnes donnent une retenue : $12$ unités, $10$ dizaines, $14$ centaines.
3. **Comparer** : la somme $3\,402$ est le premier terme ; la différence $1\,637$ est juste.

::: resultat
Poser ; unités ; dizaines ; centaines ; milliers : $1\,637 + 1\,765 = 3\,402$.
:::

::: attention Erreur fréquente
Commencer l'addition par les milliers : les retenues des autres colonnes arrivent trop tard et le contrôle devient faux.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une vérification qui détecte une erreur",
        "partie": _P[2],
        "enonce": r"Pour $6\,103 - 2\,476$, Malo trouve $4\,627$. L'addition $4\,627 + 2\,476$ redonne $6\,103$.",
        "reponse": False,
        "explication": r"""1. **Contrôler** : $4\,627 + 2\,476 = 7\,103$, et non $6\,103$ : il y a $1\,000$ de trop (figure).
2. **Trouver l'erreur** : Malo a ouvert un millier sans diminuer le chiffre des milliers de $6\,103$.
3. **Refaire le calcul** : $5$ milliers, $10$ centaines, $9$ dizaines, $13$ unités ; $13 - 6 = 7$, $9 - 7 = 2$, $10 - 4 = 6$, $5 - 2 = 3$ : $6\,103 - 2\,476 = 3\,627$.

::: resultat
Faux : $4\,627 + 2\,476 = 7\,103$ ; la bonne différence est $3\,627$.
:::

::: attention Erreur fréquente
Ouvrir un millier et oublier de le retirer des milliers : la différence a $1\,000$ de trop ; l'addition de contrôle le montre.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un problème de retrait",
        "partie": _P[3],
        "enonce": r"Une bibliothèque possède $3\,050$ livres. Elle en prête $1\,286$. Combien de livres reste-t-il à la bibliothèque ?",
        "nature": "nombre",
        "reponses": ["1764"],
        "acceptees": ["1764", "1 764"],
        "refusees": ["2236", "2764", "4336"],
        "placeholder": "nombre",
        "unite": "livres",
        "explication": r"""1. **Choisir l'opération** : des livres partent, on cherche ce qui reste : $3\,050 - 1\,286$ (figure).
2. **Poser avec des échanges** : on ouvre une dizaine, $10 - 6 = 4$ ; il manque des dizaines et il n'y a pas de centaine : on ouvre un millier, $14 - 8 = 6$ ; $9 - 2 = 7$ ; $2 - 1 = 1$.
3. **Contrôler de tête** : $3\,000 - 1\,300 = 1\,700$, proche du résultat ; par bonds de $1\,286$ à $3\,050$ : $14 + 1\,700 + 50 = 1\,764$.

::: resultat
Il reste $1\,764$ livres à la bibliothèque.
:::

::: attention Erreur fréquente
Calculer « $6$ moins $0$ » aux unités en inversant les chiffres : on trouverait $2\,236$.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser et échanger",
        "intro": "Aligner les nombres par la droite, retirer rang par rang et ouvrir un groupe quand il manque, même à travers des zéros.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Vérifier et estimer",
        "intro": "Contrôler une différence par une addition, estimer avec des nombres ronds et résoudre un problème de retrait.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
