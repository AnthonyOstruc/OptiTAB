# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Probabilités » (4e, notion 281).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (vocabulaire, probabilité), _P[2:3] (événement contraire),
_P[3:5] (fréquence, deux épreuves).
Données différentes du cours, des exercices et de la fiche : 15 tickets numérotés de 1 à 15 ; bocal de 12 billes
(6 bleues, 4 rouges, 2 blanches) ; roue à secteurs de 135°, 90° et 135° ; dé à 12 faces ; roue à 10 secteurs
égaux ; P(A) = 0,35 ; 28 élèves dont 7 à lunettes ; tombola de 250 billets dont 30 gagnants ; bouchon lancé
50 fois (18 fois debout) ; roue à 4 secteurs égaux ; une pièce puis un dé à 4 faces ; tableur sur 800 lignes,
136 fois le 1.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_281", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 281,
    "titre": "Probabilités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire et probabilité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un événement impossible",
        "partie": _P[0],
        "enonce": r"On tire au hasard un ticket parmi $15$ tickets numérotés de $1$ à $15$. Lequel de ces événements est impossible ?",
        "choix": [
            r"Obtenir un nombre supérieur à $15$.",
            r"Obtenir un multiple de $7$.",
            r"Obtenir un nombre pair.",
            r"Obtenir un nombre inférieur à $16$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Rappeler la définition** : un événement impossible n'est réalisé par **aucune** issue (figure).
2. **Lister les issues** : les numéros $1$, $2$, …, $15$ ; aucun n'est supérieur à $15$.
3. **Écarter les autres** : « multiple de $7$ » est réalisé par $7$ et $14$, « pair » par $2$, $4$, …, $14$, et « inférieur à $16$ » par tous les tickets : c'est un événement certain.

::: resultat
L'événement impossible est « obtenir un nombre supérieur à $15$ ».
:::

::: attention Erreur fréquente
Confondre « peu probable » et « impossible » : « multiple de $7$ » n'a que $2$ issues favorables, mais il peut se réaliser.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les issues favorables",
        "partie": _P[0],
        "enonce": r"Avec les mêmes $15$ tickets, l'événement « obtenir un multiple de $5$ » a pour issues favorables $5$, $10$ et $15$.",
        "reponse": True,
        "explication": r"""1. **Rappeler la définition** : les issues favorables sont les issues qui réalisent l'événement (figure).
2. **Chercher les multiples de $5$** entre $1$ et $15$ : $5 \times 1 = 5$, $5 \times 2 = 10$, $5 \times 3 = 15$ ; $5 \times 4 = 20$ dépasse $15$.
3. **Conclure** : il y en a exactement trois, $5$, $10$ et $15$. L'affirmation est vraie.

::: resultat
Vrai : les issues favorables sont $5$, $10$ et $15$.
:::

::: attention Erreur fréquente
Oublier $15$ (le dernier ticket) ou ajouter $0$, qui n'est pas un numéro de ticket : on liste les issues une par une.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des probabilités dans un bocal",
        "partie": _P[1],
        "enonce": r"Un bocal contient $12$ billes indiscernables au toucher : $6$ bleues, $4$ rouges et $2$ blanches. On tire une bille au hasard. Associer chaque événement à sa probabilité.",
        "gauche": [
            r"tirer une bille bleue",
            r"tirer une bille rouge",
            r"tirer une bille blanche",
            r"tirer une bille noire",
        ],
        "droite": [r"$\dfrac{1}{2}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{6}$", r"$0$"],
        "explication": r"""1. **Justifier l'équiprobabilité** : les $12$ billes sont indiscernables et tirées au hasard, chacune a la même chance (figure).
2. **Écrire chaque quotient** : $P(\text{bleue}) = \dfrac{6}{12} = \dfrac{1}{2}$ ; $P(\text{rouge}) = \dfrac{4}{12} = \dfrac{1}{3}$ ; $P(\text{blanche}) = \dfrac{2}{12} = \dfrac{1}{6}$.
3. **L'événement impossible** : il n'y a aucune bille noire, $P(\text{noire}) = \dfrac{0}{12} = 0$.

::: resultat
Bleue : $\dfrac{1}{2}$ ; rouge : $\dfrac{1}{3}$ ; blanche : $\dfrac{1}{6}$ ; noire : $0$.
:::

::: attention Erreur fréquente
Donner $\dfrac{1}{3}$ à chaque couleur : les couleurs ne sont pas équiprobables, on compte les **billes**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une roue à secteurs inégaux",
        "partie": _P[1],
        "enonce": r"La roue ci-dessous est partagée en trois secteurs : rouge ($135^\circ$), bleu ($90^\circ$) et jaune ($135^\circ$). On la fait tourner. Quelle est la probabilité que la flèche désigne le secteur rouge ? Donner un nombre décimal ou une fraction.",
        "figure": "a4",
        "nature": "nombre",
        "reponses": ["0,375"],
        "acceptees": ["0,375", "0.375", "3/8", "135/360"],
        "refusees": ["1/3", "0,135", "135", "3/4"],
        "placeholder": "une probabilité",
        "explication": r"""1. **Remarquer** : les secteurs n'ont pas le même angle, ils ne sont pas équiprobables ; la probabilité est proportionnelle à l'angle (figure).
2. **Écrire le quotient** : $P(\text{rouge}) = \dfrac{135}{360}$.
3. **Simplifier** : $\dfrac{135}{360} = \dfrac{3 \times 45}{8 \times 45} = \dfrac{3}{8} = 0{,}375$ ; contrôle : $\dfrac{135 + 90 + 135}{360} = 1$.

::: resultat
$P(\text{rouge}) = \dfrac{3}{8} = 0{,}375$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{3}$ parce qu'il y a $3$ secteurs : des secteurs d'angles différents n'ont pas la même chance.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ce que vaut une probabilité",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Une probabilité ne peut pas être égale à $1{,}2$.",
            r"Un sac contient des jetons de $3$ couleurs, donc chaque couleur a une probabilité de $\dfrac{1}{3}$.",
            r"Avec un dé équilibré à $12$ faces, chaque face a une probabilité de $\dfrac{1}{12}$.",
            r"Une probabilité de $25\ \%$ est plus petite qu'une probabilité de $0{,}2$.",
            r"Une expérience a trois issues $A$, $B$ et $C$. Si $P(A) = 0{,}5$ et $P(B) = 0{,}3$, alors $P(C) = 0{,}2$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Une probabilité est entre $0$ et $1$** : $1{,}2 > 1$ est impossible ; et $25\ \% = 0{,}25 > 0{,}2$ (figure).
2. **Équiprobabilité** : les $12$ faces d'un dé équilibré ont la même chance, $\dfrac{1}{12}$ chacune ; en revanche, $3$ couleurs ne font pas $\dfrac{1}{3}$ chacune si les nombres de jetons diffèrent.
3. **Somme des probabilités** : $P(A) + P(B) + P(C) = 1$, donc $P(C) = 1 - 0{,}5 - 0{,}3 = 0{,}2$.

::: resultat
Vraies : une probabilité ne vaut jamais $1{,}2$ ; $\dfrac{1}{12}$ pour chaque face du dé à $12$ faces ; $P(C) = 0{,}2$.
:::

::: attention Erreur fréquente
Comparer $25\ \%$ et $0{,}2$ sans les écrire de la même façon : $25\ \% = 0{,}25$, qui est plus grand que $0{,}2$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : événement contraire
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Décrire l'événement contraire",
        "partie": _P[2],
        "enonce": r"Une roue est partagée en $10$ secteurs de même angle, numérotés de $1$ à $10$. Quel est l'événement contraire de « obtenir un nombre inférieur à $4$ » ?",
        "choix": [
            r"Obtenir un nombre supérieur ou égal à $4$.",
            r"Obtenir un nombre supérieur à $4$.",
            r"Obtenir le nombre $4$.",
            r"Obtenir un nombre inférieur ou égal à $4$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lister les issues favorables** : « inférieur à $4$ » est réalisé par $1$, $2$ et $3$ (figure).
2. **Prendre toutes les autres issues** : $4$, $5$, $6$, $7$, $8$, $9$ et $10$.
3. **Décrire ces issues** : ce sont les nombres supérieurs ou égaux à $4$ ; contrôle : $3 + 7 = 10$ issues en tout.

::: resultat
Le contraire est « obtenir un nombre supérieur ou égal à $4$ ».
:::

::: attention Erreur fréquente
Oublier le $4$ en écrivant « supérieur à $4$ » : chaque issue doit réaliser soit l'événement, soit son contraire.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La probabilité du contraire",
        "partie": _P[2],
        "enonce": r"Un événement $A$ a pour probabilité $P(A) = 0{,}45$. Alors $P(\text{non } A) = 0{,}65$.",
        "reponse": False,
        "explication": r"""1. **Utiliser la propriété** : $P(\text{non } A) = 1 - P(A)$ (figure).
2. **Calculer** : $1 - 0{,}45 = 0{,}55$.
3. **Comparer** : $0{,}55 \neq 0{,}65$ ; d'ailleurs $0{,}45 + 0{,}65 = 1{,}1$ dépasse $1$. L'affirmation est fausse.

::: resultat
Faux : $P(\text{non } A) = 0{,}55$.
:::

::: attention Erreur fréquente
Mal poser la soustraction $1 - 0{,}45$ : on vérifie toujours que $P(A) + P(\text{non } A) = 1$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un élève sans lunettes",
        "partie": _P[2],
        "enonce": r"Dans une classe de $28$ élèves, $7$ portent des lunettes. On tire au sort un élève. Quelle est la probabilité qu'il ne porte pas de lunettes ? Donner un nombre décimal ou une fraction.",
        "nature": "nombre",
        "reponses": ["0,75"],
        "acceptees": ["0,75", "0.75", "3/4", "21/28"],
        "refusees": ["0,25", "1/4", "21", "7/28"],
        "placeholder": "une probabilité",
        "explication": r"""1. **Calculer la probabilité de l'événement** : $P(\text{lunettes}) = \dfrac{7}{28} = \dfrac{1}{4}$ (figure).
2. **Passer au contraire** : $P(\text{pas de lunettes}) = 1 - \dfrac{1}{4} = \dfrac{3}{4}$.
3. **Contrôler en comptant** : $28 - 7 = 21$ élèves sans lunettes, et $\dfrac{21}{28} = \dfrac{3}{4} = 0{,}75$.

::: resultat
La probabilité est $\dfrac{3}{4} = 0{,}75$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{7}{28}$ : c'est la probabilité de porter des lunettes, pas celle de son contraire.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un billet perdant",
        "partie": _P[2],
        "enonce": r"Une tombola compte $250$ billets, dont $30$ gagnants. On achète un billet au hasard et on cherche la probabilité qu'il soit perdant en passant par le contraire. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Repérer le contraire : un billet perdant est un billet qui n'est pas gagnant.",
            r"Calculer $P(\text{gagnant}) = \dfrac{30}{250} = 0{,}12$.",
            r"Appliquer $P(\text{perdant}) = 1 - P(\text{gagnant})$.",
            r"Conclure : $P(\text{perdant}) = 0{,}88$.",
        ],
        "explication": r"""1. **Repérer le contraire** : « perdant » et « gagnant » se partagent les $250$ billets (figure).
2. **Calculer** : $P(\text{gagnant}) = \dfrac{30}{250} = 0{,}12$, puis $P(\text{perdant}) = 1 - 0{,}12$.
3. **Conclure et contrôler** : $P(\text{perdant}) = 0{,}88$ ; en comptant, $250 - 30 = 220$ billets perdants, et $\dfrac{220}{250} = 0{,}88$.

::: resultat
Ordre : repérer le contraire ; $P(\text{gagnant}) = 0{,}12$ ; $1 - P(\text{gagnant})$ ; $P(\text{perdant}) = 0{,}88$.
:::

::: attention Erreur fréquente
Appliquer la formule avant d'avoir calculé $P(\text{gagnant})$ : on calcule d'abord la probabilité de l'événement le plus simple.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Raisonner avec le contraire",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"On lance deux fois un dé. Le contraire de « obtenir au moins un $6$ » est « obtenir deux $6$ ».",
            r"Pour tout événement $A$, on a $P(A) + P(\text{non } A) = 1$.",
            r"On peut avoir $P(A) = 0{,}3$ et $P(\text{non } A) = 0{,}6$.",
            r"Si un événement $A$ est impossible, alors l'événement « non $A$ » est certain.",
            r"Avec un dé à $6$ faces, le contraire de « obtenir au moins $3$ » est « obtenir $1$ ou $2$ ».",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **La somme vaut $1$** : un événement et son contraire se partagent toutes les issues, donc $P(A) + P(\text{non } A) = 1$ ; $0{,}3 + 0{,}6 = 0{,}9$ est impossible (figure).
2. **Impossible et certain** : si $P(A) = 0$, alors $P(\text{non } A) = 1 - 0 = 1$ : « non $A$ » est certain.
3. **Décrire le contraire** : « au moins $3$ » ($3$ à $6$) a pour contraire « $1$ ou $2$ » ; « au moins un $6$ » a pour contraire « aucun $6$ », pas « deux $6$ ».

::: resultat
Vraies : $P(A) + P(\text{non } A) = 1$ ; si $A$ est impossible, « non $A$ » est certain ; le contraire de « au moins $3$ » est « $1$ ou $2$ ».
:::

::: attention Erreur fréquente
Prendre pour contraire un événement « opposé » mais incomplet : le contraire contient **toutes** les issues qui ne réalisent pas l'événement.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : fréquence et deux épreuves
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une fréquence",
        "partie": _P[3],
        "enonce": r"On lance $50$ fois un bouchon de liège ; il retombe debout $18$ fois. Quelle est la fréquence de l'événement « le bouchon retombe debout » ?",
        "choix": [
            r"$0{,}36$",
            r"$18$",
            r"$0{,}18$",
            r"$0{,}5$",
        ],
        "bonne": 0,
        "explication": r"""1. **Rappeler la définition** : fréquence $=$ nombre de fois où l'événement se réalise $\div$ nombre d'essais (figure).
2. **Écrire le quotient** : $f = \dfrac{18}{50}$.
3. **Calculer** : $\dfrac{18}{50} = \dfrac{36}{100} = 0{,}36$.

::: resultat
La fréquence est $0{,}36$, soit $36\ \%$.
:::

::: attention Erreur fréquente
Donner l'effectif $18$, ou $0{,}18$ comme si l'on avait fait $100$ lancers : on divise par le nombre d'essais, $50$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le hasard n'a pas de mémoire",
        "partie": _P[3],
        "enonce": r"Une roue est partagée en $4$ secteurs de même angle, dont un rouge. Le rouge n'est pas sorti depuis $12$ tours : il a maintenant plus d'une chance sur $4$ de sortir au tour suivant.",
        "reponse": False,
        "explication": r"""1. **Regarder la roue** : elle est la même à chaque tour, avec $4$ secteurs de même angle (figure).
2. **Calculer la probabilité** : à chaque tour, $P(\text{rouge}) = \dfrac{1}{4}$, quels que soient les tours précédents.
3. **Conclure** : le hasard n'a pas de mémoire, les $12$ tours sans rouge ne changent rien. L'affirmation est fausse.

::: resultat
Faux : la probabilité reste $\dfrac{1}{4}$ à chaque tour.
:::

::: attention Erreur fréquente
Croire qu'un résultat « en retard » doit sortir : chaque tour recommence avec les mêmes chances.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une pièce puis un dé à 4 faces",
        "partie": _P[4],
        "enonce": r"On lance une pièce équilibrée (pile ou face), puis un dé équilibré à $4$ faces numérotées de $1$ à $4$. Associer chaque événement à sa probabilité.",
        "gauche": [
            r"obtenir pile puis $4$",
            r"obtenir pile puis un nombre inférieur ou égal à $3$",
            r"obtenir face",
            r"ne pas obtenir « pile puis $1$ »",
        ],
        "droite": [r"$\dfrac{1}{8}$", r"$\dfrac{3}{8}$", r"$\dfrac{1}{2}$", r"$\dfrac{7}{8}$"],
        "explication": r"""1. **Construire l'arbre** : $2$ branches pour la pièce, puis $4$ pour le dé, soit $2 \times 4 = 8$ chemins équiprobables (figure).
2. **Compter les chemins** : « pile puis $4$ » : $1$ chemin ; « pile puis au plus $3$ » : $3$ chemins ; « face » : $4$ chemins.
3. **Passer au contraire** : « pile puis $1$ » a pour probabilité $\dfrac{1}{8}$, donc son contraire $1 - \dfrac{1}{8} = \dfrac{7}{8}$.

::: resultat
Pile puis $4$ : $\dfrac{1}{8}$ ; pile puis au plus $3$ : $\dfrac{3}{8}$ ; face : $\dfrac{4}{8} = \dfrac{1}{2}$ ; pas « pile puis $1$ » : $\dfrac{7}{8}$.
:::

::: attention Erreur fréquente
Compter $2 + 4 = 6$ issues : chaque face de la pièce se combine avec chaque face du dé, il y a $2 \times 4 = 8$ chemins.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une simulation au tableur",
        "partie": _P[3],
        "enonce": r"Dans un tableur, la formule `=ALEA.ENTRE.BORNES(1;6)` est recopiée sur $800$ lignes, de A1 à A800. La formule `=NB.SI(A1:A800;1)` affiche $136$. Quelle est la fréquence du $1$ dans cette simulation ?",
        "nature": "nombre",
        "reponses": ["0,17"],
        "acceptees": ["0,17", "0.17", "136/800", "17/100"],
        "refusees": ["136", "0,136", "1/6", "1,36"],
        "placeholder": "une fréquence",
        "explication": r"""1. **Lire la simulation** : $800$ lancers d'un dé simulés ; `NB.SI` compte les cellules égales à $1$ : $136$ (figure).
2. **Écrire la fréquence** : $f = \dfrac{136}{800}$.
3. **Calculer** : $136 \div 800 = 0{,}17$ ; c'est proche de la probabilité $\dfrac{1}{6} \approx 0{,}167$.

::: resultat
La fréquence du $1$ est $0{,}17$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{6}$ : c'est la probabilité ; la fréquence est ce qu'on a observé, $\dfrac{136}{800}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fréquence et probabilité",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Sur $10$ lancers d'un dé, on a obtenu quatre fois le $6$ : la probabilité d'obtenir $6$ avec ce dé est donc $0{,}4$.",
            r"Plus on fait d'essais, plus la fréquence a de chances d'être proche de la probabilité.",
            r"Pour estimer la probabilité qu'un bouchon retombe debout, on le lance un grand nombre de fois.",
            r"La fréquence d'un événement est la même pour toutes les séries d'essais.",
            r"Un tableur permet de simuler une expérience aléatoire des milliers de fois.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Petit nombre d'essais** : sur $10$ lancers, la fréquence peut être loin de la probabilité ; $0{,}4$ ne permet pas de conclure (figure).
2. **Grand nombre d'essais** : la fréquence se stabilise autour de la probabilité ; on s'en sert pour **estimer** une probabilité qu'on ne peut pas calculer (bouchon, punaise…), en faisant ou en simulant des milliers d'essais.
3. **D'une série à l'autre** : la fréquence change, la probabilité reste fixe.

::: resultat
Vraies : plus d'essais rapprochent la fréquence de la probabilité ; on lance le bouchon un grand nombre de fois ; un tableur simule des milliers d'essais.
:::

::: attention Erreur fréquente
Prendre la fréquence de quelques essais pour la probabilité : il faut un **grand** nombre d'essais.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire et calcul de probabilités",
        "intro": "Reconnaître issues, événements certains et impossibles, puis calculer une probabilité avec des objets équiprobables ou une roue à secteurs inégaux.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L'événement contraire",
        "intro": "Décrire l'événement contraire, calculer sa probabilité avec 1 − P(A) et choisir quand passer par le contraire.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Fréquences et expériences à deux épreuves",
        "intro": "Calculer une fréquence, la comparer à une probabilité, lire une simulation au tableur et compter les issues d'une expérience à deux épreuves.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
