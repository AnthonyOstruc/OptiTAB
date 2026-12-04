# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Modéliser le hasard, calculer des probabilités » (mathématiques Seconde, notion 175).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (urne numérotée, diagrammes d'ensembles, tableaux de lois, tableaux à double entrée,
barres de probabilités, tableau croisé, arbres pondérés et arbre d'effectifs, roue et urnes). Vérifications :
verif_quiz.py. Parties = sections I à X du cours (cours_222.txt) ; 10 parties → quiz _P[0:3], _P[3:6], _P[6:10].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 12 boules et les multiples
de 4, le dé (≤ 2 ; multiple de 3), la loi 0,1 ; 0,15 ; 0,2 ; 0,1 ; 0,15 ; ?, les 8 cartes (impair ; ≥ 5), les lois
à trois issues, le lancer franc 0,72, les sommes 4 et 10, 0,45 ; 0,3 ; 0,12 (sport et musique), le sac de 5 jetons et le dé à 6 faces
et le produit, 140 six sur 500 lancers, le cinéma (pop-corn), l'arbre 0,6 / 0,7 / 0,2, les bulbes (0,7 ; 0,8 ;
0,9), le test (5 % ; 96 % ; 92 % ; 2 000 personnes) ; épreuve : le jeu de la kermesse.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_175", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 175,
    "titre": "Modéliser le hasard, calculer des probabilités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : univers, événements, loi
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un événement",
        "partie": _P[0],
        "enonce": r"Une urne contient $12$ boules numérotées de $1$ à $12$ ; on en tire une au hasard. Quel est l'événement $A$ « obtenir un multiple de $4$ » ?",
        "choix": [r"$A = \{4\,;8\,;12\}$", r"$A = \{4\,;8\}$", r"$A = \{1\,;2\,;4\}$", r"$A = \{4\,;8\,;12\,;16\}$"],
        "bonne": 0,
        "explication": r"""1. **L'univers** : $\Omega = \{1\,;2\,;\ldots\,;12\}$, les $12$ numéros possibles.
2. **Les multiples de $4$** : $4 = 4 \times 1$, $8 = 4 \times 2$, $12 = 4 \times 3$ ; le suivant, $16$, n'est pas dans $\Omega$.
3. **L'événement** : $A$ est l'ensemble des issues qui conviennent, $A = \{4\,;8\,;12\}$ (figure).

::: resultat
$A = \{4\,;8\,;12\}$.
:::

::: attention Erreur fréquente
Confondre multiples et diviseurs ($\{1\,;2\,;4\}$) ou écrire une issue qui n'est pas dans l'univers ($16$).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux événements incompatibles",
        "partie": _P[1],
        "enonce": r"On lance un dé équilibré à six faces. Soit $A$ « obtenir un nombre inférieur ou égal à $2$ » et $B$ « obtenir un multiple de $3$ ». Les événements $A$ et $B$ sont incompatibles.",
        "reponse": True,
        "explication": r"""1. **Les deux événements** : $A = \{1\,;2\}$ et $B = \{3\,;6\}$.
2. **L'intersection** : aucune issue n'est à la fois dans $A$ et dans $B$, donc $A \cap B = \varnothing$ (figure).
3. **Conclusion** : $A$ et $B$ ne peuvent pas se réaliser en même temps : ils sont incompatibles.

::: resultat
Vrai : $A \cap B = \varnothing$.
:::

::: attention Erreur fréquente
Confondre « incompatibles » et « contraires » : $A$ et $B$ sont incompatibles sans être contraires, car $4$ et $5$ ne sont ni dans $A$ ni dans $B$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compléter une loi et l'utiliser",
        "partie": _P[2],
        "enonce": r"Un dé à six faces est truqué ; sa loi de probabilité est donnée dans le tableau (figure), où la probabilité de la face $6$ a été effacée. Quelle est la probabilité d'obtenir un nombre pair ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["0,55"],
        "acceptees": ["0,55", "11/20", "0,15+0,1+0,3"],
        "refusees": ["0,3", "0,5", "0,25", "0,45"],
        "tolerance": 0,
        "placeholder": "probabilité",
        "explication": r"""1. **La face $6$** : la somme des probabilités vaut $1$, donc $P(\{6\}) = 1 - (0{,}1 + 0{,}15 + 0{,}2 + 0{,}1 + 0{,}15) = 1 - 0{,}7 = 0{,}3$.
2. **L'événement** : « pair » $= \{2\,;4\,;6\}$ (figure).
3. **La somme** : $P = 0{,}15 + 0{,}1 + 0{,}3 = 0{,}55$.

::: resultat
La probabilité d'obtenir un nombre pair est $0{,}55$.
:::

::: attention Erreur fréquente
Répondre $0{,}5$ comme pour un dé équilibré : le dé est truqué, on additionne les probabilités des issues de l'événement.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Intersection, réunion, contraire",
        "partie": _P[1],
        "enonce": r"On tire au hasard une carte parmi $8$ cartes numérotées de $1$ à $8$. Soit $A$ « le nombre est impair » et $B$ « le nombre est supérieur ou égal à $5$ ». Associer chaque événement à ses issues.",
        "gauche": [r"$A \cap B$", r"$A \cup B$", r"$\overline{A}$", r"$\overline{A \cup B}$"],
        "droite": [r"$\{5\,;7\}$", r"$\{1\,;3\,;5\,;6\,;7\,;8\}$", r"$\{2\,;4\,;6\,;8\}$", r"$\{2\,;4\}$"],
        "explication": r"""1. **Les événements** : $A = \{1\,;3\,;5\,;7\}$ et $B = \{5\,;6\,;7\,;8\}$ (figure).
2. **« Et », « ou »** : $A \cap B = \{5\,;7\}$ (dans les deux) ; $A \cup B = \{1\,;3\,;5\,;6\,;7\,;8\}$ (dans l'un au moins).
3. **Contraires** : $\overline{A} = \{2\,;4\,;6\,;8\}$ ; $\overline{A \cup B}$ contient les issues qui ne sont ni dans $A$ ni dans $B$ : $\{2\,;4\}$.

::: resultat
$A \cap B = \{5\,;7\}$ ; $A \cup B = \{1\,;3\,;5\,;6\,;7\,;8\}$ ; $\overline{A} = \{2\,;4\,;6\,;8\}$ ; $\overline{A \cup B} = \{2\,;4\}$.
:::

::: attention Erreur fréquente
Prendre « ou » au sens exclusif et retirer $5$ et $7$ de $A \cup B$ : en probabilités, « $A$ ou $B$ » contient les issues communes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reconnaître une loi de probabilité",
        "partie": _P[2],
        "enonce": r"L'univers est $\Omega = \{a\,;b\,;c\}$. Cocher les lignes qui définissent une loi de probabilité ($p_a$ ; $p_b$ ; $p_c$).",
        "choix": [
            r"$0{,}2$ ; $0{,}5$ ; $0{,}3$",
            r"$0{,}4$ ; $0{,}4$ ; $0{,}4$",
            r"$\dfrac{1}{2}$ ; $\dfrac{1}{3}$ ; $\dfrac{1}{6}$",
            r"$0{,}7$ ; $-0{,}1$ ; $0{,}4$",
            r"$0$ ; $1$ ; $0$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Deux conditions** : chaque $p_i$ est entre $0$ et $1$, et la somme vaut $1$.
2. **Sommes** : $0{,}2 + 0{,}5 + 0{,}3 = 1$ ; $\dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{6} = \dfrac{3 + 2 + 1}{6} = 1$ ; $0 + 1 + 0 = 1$ : trois lois (figure).
3. **Les pièges** : $0{,}4 \times 3 = 1{,}2 \ne 1$ ; $0{,}7 - 0{,}1 + 0{,}4 = 1$ mais $-0{,}1 \lt 0$ n'est pas une probabilité.

::: resultat
Lois de probabilité : $0{,}2$ ; $0{,}5$ ; $0{,}3$, puis $\dfrac{1}{2}$ ; $\dfrac{1}{3}$ ; $\dfrac{1}{6}$, et $0$ ; $1$ ; $0$.
:::

::: attention Erreur fréquente
Ne vérifier que la somme : une « probabilité » négative est impossible, même si le total fait $1$ ; une probabilité nulle, elle, est permise.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculs, deux épreuves, modèle
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'événement contraire",
        "partie": _P[3],
        "enonce": r"Un joueur de basket réussit un lancer franc avec la probabilité $0{,}72$. Quelle est la probabilité qu'il manque son prochain lancer franc ?",
        "choix": [r"$0{,}28$", r"$0{,}72$", r"$1{,}72$", r"$0{,}5$"],
        "bonne": 0,
        "explication": r"""1. **Le contraire** : « manquer » est le contraire de « réussir ».
2. **La formule** : $P(\overline{A}) = 1 - P(A)$.
3. **Le calcul** : $1 - 0{,}72 = 0{,}28$ (figure).

::: resultat
La probabilité de manquer le lancer franc est $0{,}28$.
:::

::: attention Erreur fréquente
Répondre $0{,}5$ parce qu'il n'y a que deux résultats : réussir et manquer ne sont pas équiprobables.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sommes de deux dés",
        "partie": _P[4],
        "enonce": r"On lance deux dés équilibrés à six faces et on additionne les deux faces. La somme $4$ et la somme $10$ ont la même probabilité.",
        "reponse": True,
        "explication": r"""1. **Les issues** : le tableau à double entrée compte $6 \times 6 = 36$ couples équiprobables (figure).
2. **Somme $4$** : $(1\,;3)$, $(2\,;2)$, $(3\,;1)$, soit $3$ cases ; **somme $10$** : $(4\,;6)$, $(5\,;5)$, $(6\,;4)$, soit $3$ cases.
3. **Les probabilités** : toutes deux valent $\dfrac{3}{36} = \dfrac{1}{12}$.

::: resultat
Vrai : $P(\text{« somme } 4\text{ »}) = P(\text{« somme } 10\text{ »}) = \dfrac{3}{36} = \dfrac{1}{12}$.
:::

::: attention Erreur fréquente
Oublier un couple, par exemple ne compter qu'une fois $(1\,;3)$ et $(3\,;1)$ : les deux dés sont distincts, ces deux cases sont deux issues.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Probabilité d'une réunion",
        "partie": _P[3],
        "enonce": r"On choisit un élève au hasard dans un lycée. On note $S$ « il fait du sport en club » et $M$ « il joue d'un instrument de musique ». On sait que $P(S) = 0{,}45$, $P(M) = 0{,}3$ et $P(S \cap M) = 0{,}12$. Calculer $P(S \cup M)$.",
        "nature": "nombre",
        "reponses": ["0,63"],
        "acceptees": ["0,63", "0,45+0,3-0,12"],
        "refusees": ["0,75", "0,87", "0,12", "0,37"],
        "tolerance": 0,
        "placeholder": "probabilité",
        "explication": r"""1. **La formule** : $P(S \cup M) = P(S) + P(M) - P(S \cap M)$.
2. **Le calcul** : $0{,}45 + 0{,}3 - 0{,}12 = 0{,}63$.
3. **Lecture sur le diagramme** : $0{,}33 + 0{,}12 + 0{,}18 = 0{,}63$, et $0{,}37$ pour les élèves qui ne font ni l'un ni l'autre (figure).

::: resultat
$P(S \cup M) = 0{,}63$.
:::

::: attention Erreur fréquente
Additionner $0{,}45 + 0{,}3 = 0{,}75$ : les élèves qui font les deux sont alors comptés deux fois.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un tableau à double entrée",
        "partie": _P[4],
        "enonce": r"On tire au hasard un jeton dans un sac contenant $5$ jetons numérotés de $1$ à $5$, puis on lance un dé équilibré à $6$ faces ; on multiplie les deux nombres obtenus. Remettre dans l'ordre le calcul de la probabilité que le produit soit pair.",
        "etapes": [
            r"Tableau à double entrée : $5 \times 6 = 30$ issues équiprobables",
            r"Contraire : le produit est impair si les deux nombres sont impairs",
            r"Issues du contraire : $3 \times 3 = 9$",
            r"$P(\text{« impair »}) = \dfrac{9}{30} = \dfrac{3}{10}$",
            r"$P(\text{« pair »}) = 1 - \dfrac{3}{10} = \dfrac{7}{10}$",
        ],
        "explication": r"""1. **Les issues** : chaque case du tableau ($5$ lignes pour le jeton, $6$ colonnes pour le dé) est un couple, soit $30$ issues équiprobables (figure).
2. **Passer par le contraire** : un produit est impair seulement si ses deux facteurs sont impairs : $3$ jetons ($1$, $3$ ou $5$) et $3$ faces ($1$, $3$ ou $5$), soit $3 \times 3 = 9$ cases.
3. **Conclusion** : $P(\text{« impair »}) = \dfrac{9}{30} = \dfrac{3}{10}$, donc $P(\text{« pair »}) = 1 - \dfrac{3}{10} = \dfrac{7}{10}$.

::: resultat
La probabilité que le produit soit pair est $\dfrac{7}{10} = 0{,}7$.
:::

::: attention Erreur fréquente
Croire que « pair » et « impair » sont équiprobables ($\dfrac{1}{2}$) : il suffit d'un facteur pair pour que le produit soit pair.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Modèle et réalité",
        "partie": _P[5],
        "enonce": r"On lance $500$ fois un dé à six faces et l'on obtient $140$ fois la face $6$. Cocher les affirmations vraies.",
        "choix": [
            r"La fréquence observée de la face $6$ est $0{,}28$",
            r"La probabilité d'obtenir $6$ avec ce dé vaut exactement $0{,}28$",
            r"Ces résultats laissent penser que le dé n'est pas équilibré",
            r"Avec un dé équilibré, on obtiendrait toujours exactement une face $6$ sur six lancers",
            r"Sur $500$ nouveaux lancers, on peut obtenir une fréquence différente de $0{,}28$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Fréquence** : $\dfrac{140}{500} = 0{,}28$ : vrai ; c'est une observation, qui peut servir à **estimer** la probabilité, pas à la connaître exactement : faux.
2. **Comparer au modèle équilibré** : $\dfrac{1}{6} \approx 0{,}17$, soit environ $83$ faces $6$ sur $500$ lancers ; $140$, c'est beaucoup plus sur un grand nombre de lancers : le dé semble truqué (figure).
3. **Variabilité** : une fréquence change d'une série à l'autre (vrai) ; même avec un dé équilibré, six lancers ne donnent pas toujours exactement un $6$ (faux).

::: resultat
Vraies : la fréquence est $0{,}28$ ; le dé semble ne pas être équilibré ; une autre série peut donner une autre fréquence.
:::

::: attention Erreur fréquente
Prendre une fréquence observée pour la probabilité exacte : la fréquence est une valeur mesurée, la probabilité une valeur du modèle.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : conditionnelles, arbres, tests, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Probabilité sachant un événement",
        "partie": _P[6],
        "enonce": r"Le tableau (figure) répartit les $400$ spectateurs d'une séance de cinéma. On choisit au hasard un spectateur **parmi les enfants**. Quelle est la probabilité qu'il ait acheté du pop-corn ?",
        "figure": "c1_enonce",
        "choix": [r"$0{,}6$", r"$0{,}225$", r"$0{,}5625$", r"$0{,}375$"],
        "bonne": 0,
        "explication": r"""1. **La population de référence** : « parmi les enfants » : on se place dans la ligne des $150$ enfants (figure).
2. **Les cas favorables** : $90$ enfants ont acheté du pop-corn.
3. **Le calcul** : $P_E(\text{pop-corn}) = \dfrac{90}{150} = 0{,}6$.

::: resultat
La probabilité cherchée est $0{,}6$.
:::

::: attention Erreur fréquente
Diviser par l'effectif total ($\dfrac{90}{400} = 0{,}225$) ou par le nombre d'acheteurs de pop-corn ($\dfrac{90}{160} = 0{,}5625$) au lieu du nombre d'enfants.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La probabilité d'un chemin",
        "partie": _P[7],
        "enonce": r"On considère l'arbre pondéré de la figure. Alors $P(A \cap B) = 0{,}42$.",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Le chemin** : $A \cap B$ correspond au chemin qui passe par $A$ puis par $B$ (figure).
2. **Les poids** : $P(A) = 0{,}6$ et $P_A(B) = 0{,}7$.
3. **Règle du chemin** : $P(A \cap B) = P(A) \times P_A(B) = 0{,}6 \times 0{,}7 = 0{,}42$.

::: resultat
Vrai : $P(A \cap B) = 0{,}6 \times 0{,}7 = 0{,}42$.
:::

::: attention Erreur fréquente
Additionner les poids ($0{,}6 + 0{,}7 = 1{,}3$) ou répondre $P_A(B) = 0{,}7$ : sur un chemin, on multiplie.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Additionner deux chemins",
        "partie": _P[7],
        "enonce": r"Un jardinier plante des bulbes : $70\,\%$ sont des tulipes, les autres des jonquilles. Parmi les tulipes, $80\,\%$ fleurissent ; parmi les jonquilles, $90\,\%$ fleurissent. On choisit un bulbe au hasard. Quelle est la probabilité qu'il fleurisse ?",
        "nature": "nombre",
        "reponses": ["0,83"],
        "acceptees": ["0,83", "0,7*0,8+0,3*0,9"],
        "refusees": ["0,85", "1,7", "0,56", "0,27", "0,72"],
        "tolerance": 0,
        "placeholder": "probabilité",
        "explication": r"""1. **L'arbre** : premier niveau $T$ ($0{,}7$) et $J$ ($0{,}3$) ; second niveau $P_T(F) = 0{,}8$ et $P_J(F) = 0{,}9$, complétés par $0{,}2$ et $0{,}1$ (figure).
2. **Les chemins qui mènent à $F$** : $0{,}7 \times 0{,}8 = 0{,}56$ et $0{,}3 \times 0{,}9 = 0{,}27$.
3. **On additionne** ces deux chemins, qui ne peuvent pas se produire en même temps : $0{,}56 + 0{,}27 = 0{,}83$.

::: resultat
La probabilité qu'un bulbe fleurisse est $0{,}83$.
:::

::: attention Erreur fréquente
Faire la moyenne de $0{,}8$ et $0{,}9$ ($0{,}85$) : il y a plus de tulipes que de jonquilles, chaque chemin compte avec son poids.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Un test de dépistage",
        "partie": _P[8],
        "enonce": r"Une maladie touche $5\,\%$ d'une population de $2\,000$ personnes. Un test a une sensibilité de $96\,\%$ et une spécificité de $92\,\%$. Associer chaque grandeur à sa valeur.",
        "gauche": [r"Nombre de faux positifs", r"Nombre de faux négatifs", r"Nombre de tests positifs", r"$P_T(M)$, arrondie au centième"],
        "droite": [r"$152$", r"$4$", r"$248$", r"$0{,}39$"],
        "explication": r"""1. **Malades** : $0{,}05 \times 2\,000 = 100$ ; la sensibilité donne $0{,}96 \times 100 = 96$ tests positifs, donc $4$ faux négatifs (figure).
2. **Non-malades** : $1\,900$ ; la spécificité donne $0{,}92 \times 1\,900 = 1\,748$ tests négatifs, donc $152$ faux positifs.
3. **Parmi les positifs** : $96 + 152 = 248$ tests positifs, dont $96$ chez des malades : $P_T(M) = \dfrac{96}{248} \approx 0{,}39$.

::: resultat
$152$ faux positifs ; $4$ faux négatifs ; $248$ tests positifs ; $P_T(M) \approx 0{,}39$.
:::

::: attention Erreur fréquente
Confondre la sensibilité $P_M(T) = 0{,}96$ et $P_T(M) \approx 0{,}39$ : comme la maladie est rare, les faux positifs sont plus nombreux que les vrais positifs.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[9],
        "enonce": r"On suppose $P(A) = 0{,}5$, $P(B) = 0{,}4$ et $P(A \cap B) = 0{,}2$. Cocher les affirmations vraies.",
        "choix": [
            r"$P_A(B) = 0{,}4$",
            r"$P_B(A) = 0{,}4$",
            r"$P(A \cup B) = 0{,}9$",
            r"$P_A(\overline{B}) = 0{,}6$",
            r"Si deux événements $C$ et $D$ sont incompatibles, avec $P(C) \ne 0$, alors $P_C(D) = 0$",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Les deux conditionnements** : $P_A(B) = \dfrac{0{,}2}{0{,}5} = 0{,}4$ : vrai ; $P_B(A) = \dfrac{0{,}2}{0{,}4} = 0{,}5$ : faux (figure).
2. **Réunion et contraire** : $P(A \cup B) = 0{,}5 + 0{,}4 - 0{,}2 = 0{,}7$, pas $0{,}9$ : faux ; $P_A(\overline{B}) = 1 - P_A(B) = 0{,}6$ : vrai.
3. **Incompatibles** : $C \cap D = \varnothing$, donc $P(C \cap D) = 0$ et $P_C(D) = \dfrac{0}{P(C)} = 0$ : vrai.

::: resultat
Vraies : $P_A(B) = 0{,}4$ ; $P_A(\overline{B}) = 0{,}6$ ; $P_C(D) = 0$ si $C$ et $D$ sont incompatibles.
:::

::: attention Erreur fréquente
Inverser le conditionnement : $P_A(B)$ divise par $P(A)$, $P_B(A)$ divise par $P(B)$ ; ici $0{,}4 \ne 0{,}5$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Univers, événements et loi de probabilité",
        "intro": "Écrire un événement, utiliser « et », « ou » et le contraire, compléter et reconnaître une loi de probabilité.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculs, expériences à deux épreuves et modèles",
        "intro": "Utiliser le contraire et la réunion, compter avec un tableau à double entrée, comparer fréquence et probabilité.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Probabilités conditionnelles, arbres et tests",
        "intro": "Calculer une probabilité « parmi », utiliser un arbre pondéré, interpréter un test de dépistage, éviter les pièges.",
        "duree": 8,
        "parties": _P[6:10],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
