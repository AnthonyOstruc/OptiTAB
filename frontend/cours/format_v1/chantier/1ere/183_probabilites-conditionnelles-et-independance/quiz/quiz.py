# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Probabilités conditionnelles et indépendance » (mathématiques Première, notion 183).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (arbres : outils/quiz_arbres.py). Vérifications : verif_quiz.py (fractions exactes,
programmes exécutés). Parties = sections I à VIII du cours (cours_171.txt).
Données différentes du cours (théâtre 200 élèves, bus de Léa 0,3/0,8/0,1, dépistage 2 %/95 %/5 %, dé 1 ou 2,
urne 3 R 2 B avec remise, basketteuse 0,7, Monte-Carlo), des exercices (salle de sport, internes 35 %, commandes
40 %/15 %/5 %, dépistage 1 %/98 %/97 %, jetons 1 à 4, lycée de 400 élèves) et de la fiche ; différentes aussi du
quiz de Terminale (179) : médiathèque 300 inscrits ; carte de fidélité ; arbre 0,45/0,2/0,6 ; trois fournisseurs ;
deux urnes 0,4/0,5/0,25 ; P_A(B) = P(B) ; dé à 12 faces ; filtre anti-spam 20 %/90 %/5 % ; P(A ∪ B) ;
urne 4 V 2 J sans remise ; QCM de deux questions ; essai() ; archer 0,4 ; ampoules 0,1 ; épreuve : vélos.
"""

_CHAPITRE = {
    "notion": 183,
    "titre": "Probabilités conditionnelles et indépendance",
    "parties": [
        "Probabilité conditionnelle",
        "Arbres pondérés",
        "Partition et probabilités totales",
        "Inverser un conditionnement : les tests",
        "Indépendance de deux événements",
        "Succession de deux épreuves indépendantes",
        "Simulation en Python",
        "Répétition d’épreuves de Bernoulli",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : conditionnelle, arbres, probabilités totales
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tableau croisé",
        "partie": _P[0],
        "enonce": r"""Une médiathèque compte $300$ inscrits, adultes ($A$) ou jeunes ($J$) ; $L$ : « l'inscrit emprunte des bandes dessinées ».

| | $L$ | $\overline{L}$ | Total |
|---|---|---|---|
| $A$ | $54$ | $126$ | $180$ |
| $J$ | $66$ | $54$ | $120$ |
| Total | $120$ | $180$ | $300$ |

On choisit un inscrit au hasard. La probabilité qu'un adulte emprunte des bandes dessinées est $P_A(L) = \dfrac{54}{120} = 0{,}45$.""",
        "reponse": False,
        "explication": r"""1. **La condition** : « un adulte » : on se place **parmi les adultes**, on ne lit que la ligne $A$ (figure).
2. **Calcul** : $P_A(L) = \dfrac{\text{effectif de } A \cap L}{\text{effectif de } A} = \dfrac{54}{180} = 0{,}3$.
3. **Le nombre $\dfrac{54}{120}$** : on a divisé par le total de la colonne $L$ ; c'est $P_L(A) = 0{,}45$, la proportion d'adultes parmi les emprunteurs de bandes dessinées.

::: resultat
Faux : $P_A(L) = \dfrac{54}{180} = 0{,}3$ ; le nombre $\dfrac{54}{120} = 0{,}45$ est $P_L(A)$.
:::

::: attention Erreur fréquente
Diviser par le mauvais total : pour $P_A(L)$, le dénominateur est l'effectif de la condition $A$, ici $180$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire une phrase",
        "partie": _P[0],
        "enonce": r"Dans un magasin, « parmi les clients qui paient par carte, $70\,\%$ possèdent la carte de fidélité ». On note $C$ : « le client paie par carte » et $F$ : « le client possède la carte de fidélité ». Cette phrase signifie :",
        "choix": [r"$P_C(F) = 0{,}7$", r"$P_F(C) = 0{,}7$", r"$P(C \cap F) = 0{,}7$", r"$P(F) = 0{,}7$"],
        "bonne": 0,
        "explication": r"""1. **Le mot « parmi »** : il annonce une probabilité conditionnelle ; la condition est ce qui suit « parmi » : les clients qui paient par carte ($C$).
2. **Ce que l'on mesure** : posséder la carte de fidélité ($F$).
3. **Notation** : $P_C(F) = 0{,}7$ ; dans un arbre, c'est le poids de la branche qui va de $C$ à $F$ (figure).

::: resultat
$P_C(F) = 0{,}7$.
:::

::: attention Erreur fréquente
Écrire $P(C \cap F) = 0{,}7$ : « parmi » n'est pas « et ». $P(C \cap F)$ serait la proportion, parmi **tous** les clients, de ceux qui paient par carte et ont la carte de fidélité.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Probabilité d'un chemin",
        "partie": _P[1],
        "enonce": r"On considère l'arbre pondéré de la figure. Calculer $P(\overline{A} \cap B)$.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["0,33"],
        "placeholder": "un nombre",
        "acceptees": ["0,33", "0.33", "0,55*0,6"],
        "refusees": ["0,27", "0,09", "0,6", "0,42"],
        "explication": r"""1. **Règle des nœuds** : les branches issues d'un même nœud ont une somme égale à $1$ : $P(\overline{A}) = 1 - 0{,}45 = 0{,}55$.
2. **Le chemin** : l'événement $\overline{A} \cap B$ correspond au chemin $\overline{A} \to B$ (figure).
3. **Produit** : $P(\overline{A} \cap B) = P(\overline{A}) \times P_{\overline{A}}(B) = 0{,}55 \times 0{,}6 = 0{,}33$.

::: resultat
$P(\overline{A} \cap B) = 0{,}33$.
:::

::: attention Erreur fréquente
Multiplier $0{,}6$ par $0{,}45$, le poids de la branche $A$ (on trouve $0{,}27$) : le chemin passe par $\overline{A}$, de probabilité $0{,}55$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Probabilités totales",
        "partie": _P[2],
        "enonce": r"Une entreprise achète ses pièces à trois fournisseurs : $50\,\%$ chez $F_1$, $30\,\%$ chez $F_2$ et $20\,\%$ chez $F_3$. Les proportions de pièces défectueuses sont $1\,\%$ chez $F_1$, $2\,\%$ chez $F_2$ et $5\,\%$ chez $F_3$. On choisit une pièce au hasard ; $D$ : « la pièce est défectueuse ». Remettre dans l'ordre le calcul de $P(D)$.",
        "etapes": [
            r"Remarquer que $F_1$, $F_2$ et $F_3$ forment une partition de l'univers",
            r"Écrire la formule des probabilités totales : $P(D) = P(F_1 \cap D) + P(F_2 \cap D) + P(F_3 \cap D)$",
            r"Calculer chaque chemin : $0{,}5 \times 0{,}01 = 0{,}005$ ; $0{,}3 \times 0{,}02 = 0{,}006$ ; $0{,}2 \times 0{,}05 = 0{,}01$",
            r"Ajouter : $P(D) = 0{,}005 + 0{,}006 + 0{,}01 = 0{,}021$",
        ],
        "explication": r"""1. **Partition** : chaque pièce vient d'un et d'un seul fournisseur : $F_1$, $F_2$, $F_3$ forment une partition de l'univers.
2. **Formule** : $P(D)$ est la somme des probabilités des trois chemins qui mènent à $D$ (figure).
3. **Chemins** : $P(F_1 \cap D) = 0{,}5 \times 0{,}01 = 0{,}005$ ; $P(F_2 \cap D) = 0{,}3 \times 0{,}02 = 0{,}006$ ; $P(F_3 \cap D) = 0{,}2 \times 0{,}05 = 0{,}01$.
4. **Somme** : $P(D) = 0{,}021$, soit $2{,}1\,\%$ de pièces défectueuses.

::: resultat
Ordre : partition → formule des probabilités totales → trois chemins → $P(D) = 0{,}021$.
:::

::: attention Erreur fréquente
Faire la moyenne des trois taux, $\dfrac{1 + 2 + 5}{3} \approx 2{,}7\,\%$ : les fournisseurs n'ont pas le même poids, chaque taux doit être multiplié par la part de son fournisseur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles des arbres",
        "partie": _P[1],
        "enonce": r"Un jeu : on choisit l'urne $U_1$ avec la probabilité $0{,}4$, sinon l'urne $U_2$. Avec $U_1$, on gagne ($G$) avec la probabilité $0{,}5$ ; avec $U_2$, avec la probabilité $0{,}25$. Cocher les affirmations justes.",
        "choix": [
            r"$P(G) = 0{,}35$",
            r"$P_{U_1}(G) = 0{,}2$",
            r"$P(U_2 \cap \overline{G}) = 0{,}45$",
            r"Les probabilités des quatre chemins de l'arbre ont pour somme $1$",
            r"$P(G) = 0{,}5 + 0{,}25 = 0{,}75$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Chemins vers $G$** : $P(U_1 \cap G) = 0{,}4 \times 0{,}5 = 0{,}2$ et $P(U_2 \cap G) = 0{,}6 \times 0{,}25 = 0{,}15$ (figure).
2. **Probabilités totales** : $P(G) = 0{,}2 + 0{,}15 = 0{,}35$ : juste. Additionner les poids $0{,}5$ et $0{,}25$ n'a pas de sens : faux.
3. **Branche et chemin** : $P_{U_1}(G) = 0{,}5$ est le poids de la branche ; $0{,}2$ est la probabilité du chemin $P(U_1 \cap G)$ : faux.
4. **Chemin $U_2 \to \overline{G}$** : $0{,}6 \times 0{,}75 = 0{,}45$ : juste. Les quatre chemins, $0{,}2 + 0{,}2 + 0{,}15 + 0{,}45 = 1$ : juste.

::: resultat
Affirmations justes : $P(G) = 0{,}35$ ; $P(U_2 \cap \overline{G}) = 0{,}45$ ; somme des chemins égale à $1$.
:::

::: attention Erreur fréquente
Ajouter les poids des branches de second niveau ($0{,}5 + 0{,}25$) : on additionne des **chemins**, c'est-à-dire des produits, et non des probabilités conditionnelles.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : inversion, indépendance
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Indépendance",
        "partie": _P[4],
        "enonce": r"On sait que $P(A) = 0{,}4$ et que $P_A(B) = P(B) = 0{,}7$. Les événements $A$ et $B$ sont indépendants.",
        "reponse": True,
        "explication": r"""1. **Intersection** : $P(A \cap B) = P(A) \times P_A(B) = 0{,}4 \times 0{,}7 = 0{,}28$.
2. **Produit** : $P(A) \times P(B) = 0{,}4 \times 0{,}7 = 0{,}28$.
3. **Conclusion** : $P(A \cap B) = P(A) \times P(B)$, donc $A$ et $B$ sont indépendants. Savoir que $A$ est réalisé ne change pas la probabilité de $B$ : dans l'arbre, les deux branches qui mènent à $B$ portent le même poids $0{,}7$ (figure).

::: resultat
Vrai : $P(A \cap B) = 0{,}28 = P(A) \times P(B)$.
:::

::: attention Erreur fréquente
Penser que des événements indépendants ne peuvent pas se produire ensemble : c'est la définition d'événements **incompatibles**. Ici $P(A \cap B) = 0{,}28 \neq 0$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Indépendants ou incompatibles",
        "partie": _P[4],
        "enonce": r"On lance un dé équilibré à $12$ faces numérotées de $1$ à $12$. $A$ : « le nombre est pair » ; $B$ : « le nombre est un multiple de $3$ ». Les événements $A$ et $B$ sont :",
        "choix": [
            "indépendants, mais pas incompatibles",
            "incompatibles",
            "ni indépendants ni incompatibles",
            "indépendants et incompatibles",
        ],
        "bonne": 0,
        "explication": r"""1. **Probabilités** : $P(A) = \dfrac{6}{12} = \dfrac{1}{2}$ ; $B = \{3\,;6\,;9\,;12\}$, donc $P(B) = \dfrac{4}{12} = \dfrac{1}{3}$.
2. **Intersection** : $A \cap B = \{6\,;12\}$ (figure), donc $P(A \cap B) = \dfrac{2}{12} = \dfrac{1}{6}$.
3. **Indépendance** : $P(A) \times P(B) = \dfrac{1}{2} \times \dfrac{1}{3} = \dfrac{1}{6} = P(A \cap B)$ : $A$ et $B$ sont indépendants.
4. **Incompatibilité** : $A \cap B$ n'est pas vide, donc $A$ et $B$ ne sont pas incompatibles.

::: resultat
$A$ et $B$ sont indépendants, mais pas incompatibles.
:::

::: attention Erreur fréquente
Confondre les deux notions : **incompatibles** signifie $A \cap B = \varnothing$ ; **indépendants** signifie $P(A \cap B) = P(A) \times P(B)$. Deux événements incompatibles de probabilités non nulles ne sont jamais indépendants.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Inverser un conditionnement",
        "partie": _P[3],
        "enonce": r"Sur une messagerie, $20\,\%$ des courriels reçus sont des spams ($S$). Le filtre classe en « indésirables » ($I$) $90\,\%$ des spams et $5\,\%$ des autres courriels. Remettre dans l'ordre le calcul de la probabilité qu'un courriel classé indésirable soit un spam.",
        "etapes": [
            r"Construire l'arbre : $P(S) = 0{,}2$, $P_S(I) = 0{,}9$ et $P_{\overline{S}}(I) = 0{,}05$",
            r"Calculer le chemin : $P(S \cap I) = 0{,}2 \times 0{,}9 = 0{,}18$",
            r"Probabilités totales : $P(I) = 0{,}18 + 0{,}8 \times 0{,}05 = 0{,}22$",
            r"Conclure : $P_I(S) = \dfrac{0{,}18}{0{,}22} = \dfrac{9}{11} \approx 0{,}818$",
        ],
        "explication": r"""1. **Arbre** : premier niveau $S$ ($0{,}2$) et $\overline{S}$ ($0{,}8$) ; second niveau $P_S(I) = 0{,}9$ et $P_{\overline{S}}(I) = 0{,}05$ (figure).
2. **Chemin** : $P(S \cap I) = 0{,}2 \times 0{,}9 = 0{,}18$.
3. **Probabilités totales** : $P(I) = P(S \cap I) + P(\overline{S} \cap I) = 0{,}18 + 0{,}04 = 0{,}22$.
4. **Inversion** : $P_I(S) = \dfrac{P(S \cap I)}{P(I)} = \dfrac{0{,}18}{0{,}22} = \dfrac{9}{11} \approx 0{,}818$.

::: resultat
Ordre : arbre → $P(S \cap I) = 0{,}18$ → $P(I) = 0{,}22$ → $P_I(S) = \dfrac{9}{11} \approx 0{,}818$.
:::

::: attention Erreur fréquente
Répondre $0{,}9$ : c'est $P_S(I)$, la probabilité qu'un spam soit classé ; la question porte sur $P_I(S)$, la probabilité qu'un courriel classé soit un spam.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Indépendance et réunion",
        "partie": _P[4],
        "enonce": r"Les événements $A$ et $B$ sont indépendants, avec $P(A) = 0{,}3$ et $P(B) = 0{,}8$. Calculer $P(A \cup B)$.",
        "nature": "nombre",
        "reponses": ["0,86"],
        "placeholder": "un nombre",
        "acceptees": ["0,86", "0.86", "1-0,7*0,2"],
        "refusees": ["1,1", "0,24", "0,14"],
        "explication": r"""1. **Indépendance** : $P(A \cap B) = P(A) \times P(B) = 0{,}3 \times 0{,}8 = 0{,}24$.
2. **Réunion** : $P(A \cup B) = P(A) + P(B) - P(A \cap B) = 0{,}3 + 0{,}8 - 0{,}24 = 0{,}86$.
3. **Contrôle par le contraire** : $\overline{A}$ et $\overline{B}$ sont aussi indépendants, donc $P(\overline{A} \cap \overline{B}) = 0{,}7 \times 0{,}2 = 0{,}14$ et $P(A \cup B) = 1 - 0{,}14 = 0{,}86$ (figure).

::: resultat
$P(A \cup B) = 0{,}86$.
:::

::: attention Erreur fréquente
Ajouter $P(A) + P(B) = 1{,}1$ : une probabilité ne dépasse jamais $1$ ; on a compté deux fois les issues de $A \cap B$, il faut retrancher $P(A \cap B) = 0{,}24$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Interpréter un test",
        "partie": _P[3],
        "enonce": r"On reprend le filtre anti-spam de la question 3 ($20\,\%$ de spams ; $90\,\%$ des spams et $5\,\%$ des autres courriels classés indésirables). Cocher les affirmations justes.",
        "choix": [
            r"$P_S(I) = 0{,}9$",
            r"$P_I(S) = 0{,}9$",
            r"$P(I) = 0{,}22$",
            r"Environ $18\,\%$ des courriels classés indésirables ne sont pas des spams",
            r"Un courriel qui n'est pas un spam est classé indésirable avec la probabilité $0{,}95$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Données** : $P_S(I) = 0{,}9$ (juste) et $P_{\overline{S}}(I) = 0{,}05$, et non $0{,}95$ (faux).
2. **Probabilités totales** : $P(I) = 0{,}2 \times 0{,}9 + 0{,}8 \times 0{,}05 = 0{,}22$ : juste.
3. **Inversion** : $P_I(S) = \dfrac{0{,}18}{0{,}22} = \dfrac{9}{11} \approx 0{,}818$, et non $0{,}9$ : faux.
4. **Sur $100$ courriels** : $22$ sont classés indésirables, dont $18$ spams et $4$ courriels normaux (figure) ; $\dfrac{4}{22} = \dfrac{2}{11} \approx 0{,}182$, soit environ $18\,\%$ : juste.

::: resultat
Affirmations justes : $P_S(I) = 0{,}9$ ; $P(I) = 0{,}22$ ; environ $18\,\%$ des courriels classés ne sont pas des spams.
:::

::: attention Erreur fréquente
Confondre $P_S(I)$ et $P_I(S)$ (« inversion du conditionnement ») : la fiabilité du filtre sur les spams ($0{,}9$) n'est pas la probabilité qu'un courriel classé soit un spam ($\approx 0{,}818$).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : épreuves indépendantes, simulation, Bernoulli
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tirages sans remise",
        "partie": _P[5],
        "enonce": r"Une urne contient $4$ boules vertes et $2$ boules jaunes. On tire une boule, on ne la remet **pas**, puis on tire une seconde boule. Les deux tirages sont des épreuves indépendantes.",
        "reponse": False,
        "explication": r"""1. **Premier tirage** : $P(V_1) = \dfrac{4}{6} = \dfrac{2}{3}$ et $P(J_1) = \dfrac{2}{6} = \dfrac{1}{3}$.
2. **Second tirage** : si la première boule est verte, il reste $3$ vertes sur $5$ boules : $P_{V_1}(V_2) = \dfrac{3}{5}$ ; si elle est jaune, il reste $4$ vertes sur $5$ : $P_{J_1}(V_2) = \dfrac{4}{5}$ (figure).
3. **Conclusion** : la probabilité d'obtenir une verte au second tirage dépend du résultat du premier : les deux tirages ne sont pas indépendants.

::: resultat
Faux : sans remise, $P_{V_1}(V_2) = \dfrac{3}{5}$ et $P_{J_1}(V_2) = \dfrac{4}{5}$ sont différents.
:::

::: attention Erreur fréquente
Oublier que la composition de l'urne change sans remise : ce n'est qu'**avec** remise que les branches du second niveau portent les mêmes probabilités.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Deux épreuves indépendantes",
        "partie": _P[5],
        "enonce": r"Un QCM comporte deux questions ; chacune propose $4$ réponses dont une seule est juste. Un élève répond au hasard aux deux questions, indépendamment. Quelle est la probabilité qu'il ait exactement une bonne réponse ?",
        "nature": "nombre",
        "reponses": ["0,375"],
        "placeholder": "un nombre",
        "acceptees": ["0,375", "3/8", "6/16"],
        "refusees": ["0,25", "0,1875", "0,0625", "0,5625", "0,5"],
        "explication": r"""1. **Une question** : une bonne réponse sur $4$ : $P(\text{juste}) = \dfrac{1}{4}$ et $P(\text{faux}) = \dfrac{3}{4}$.
2. **Deux épreuves indépendantes** : on multiplie. « Juste puis faux » : $\dfrac{1}{4} \times \dfrac{3}{4} = \dfrac{3}{16}$ ; « faux puis juste » : $\dfrac{3}{4} \times \dfrac{1}{4} = \dfrac{3}{16}$ (figure).
3. **Exactement une bonne réponse** : ces deux issues, d'où $\dfrac{3}{16} + \dfrac{3}{16} = \dfrac{6}{16} = \dfrac{3}{8} = 0{,}375$.

::: resultat
La probabilité vaut $\dfrac{3}{8} = 0{,}375$.
:::

::: attention Erreur fréquente
Oublier l'une des deux issues : la bonne réponse peut être à la première **ou** à la seconde question ; avec une seule issue, on trouve $\dfrac{3}{16} = 0{,}1875$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire une simulation",
        "partie": _P[6],
        "enonce": r"""On considère la fonction suivante :

```python
from random import random

def essai():
    a = random() < 0.3
    b = random() < 0.5
    return a and b
```

La fonction `essai()` renvoie `True` avec la probabilité :""",
        "choix": [r"$0{,}15$", r"$0{,}8$", r"$0{,}65$", r"$0{,}3$"],
        "bonne": 0,
        "explication": r"""1. **Chaque test** : `random() < 0.3` est vrai avec la probabilité $0{,}3$, et `random() < 0.5` avec la probabilité $0{,}5$.
2. **Deux tirages indépendants** : les deux appels à `random()` sont indépendants ; `a and b` est vrai quand les deux tests le sont : $0{,}3 \times 0{,}5 = 0{,}15$.
3. **Image** : le couple des deux nombres tirés est un point du carré de côté $1$ ; `a and b` est vrai quand ce point tombe dans le rectangle de côtés $0{,}3$ et $0{,}5$, d'aire $0{,}15$ (figure).

::: resultat
`essai()` renvoie `True` avec la probabilité $0{,}3 \times 0{,}5 = 0{,}15$.
:::

::: attention Erreur fréquente
Additionner les probabilités ($0{,}8$) : `and` correspond à l'intersection, donc au produit pour des épreuves indépendantes ; $0{,}65 = 0{,}3 + 0{,}5 - 0{,}15$ serait la probabilité de `a or b`.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Arbre de Bernoulli",
        "partie": _P[7],
        "enonce": r"Un archer atteint la cible avec la probabilité $0{,}4$ à chaque tir, indépendamment des autres tirs. Il tire $3$ fois. Associer chaque événement à sa probabilité.",
        "gauche": ["Les trois tirs atteignent la cible", "Aucun tir n'atteint la cible", "Exactement un tir atteint la cible", "Au moins un tir atteint la cible"],
        "droite": [r"$0{,}064$", r"$0{,}216$", r"$0{,}432$", r"$0{,}784$"],
        "explication": r"""1. **Arbre** : $3$ niveaux et $2^3 = 8$ chemins ; à chaque tir, succès $S$ ($0{,}4$) ou échec $E$ ($0{,}6$) (figure).
2. **Trois succès** : un seul chemin, $0{,}4^3 = 0{,}064$. **Aucun succès** : $0{,}6^3 = 0{,}216$.
3. **Exactement un succès** : trois chemins ($SEE$, $ESE$, $EES$), chacun de probabilité $0{,}4 \times 0{,}6^2 = 0{,}144$, d'où $3 \times 0{,}144 = 0{,}432$.
4. **Au moins un succès** : contraire de « aucun succès » : $1 - 0{,}216 = 0{,}784$.

::: resultat
Trois succès → $0{,}064$ ; aucun → $0{,}216$ ; exactement un → $0{,}432$ ; au moins un → $0{,}784$.
:::

::: attention Erreur fréquente
Ne compter qu'un chemin pour « exactement un succès » ($0{,}144$) : le tir réussi peut être le premier, le deuxième ou le troisième.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Au moins un succès",
        "partie": _P[7],
        "enonce": r"Un lot contient $4$ ampoules ; chacune est défectueuse avec la probabilité $0{,}1$, indépendamment des autres. Cocher les affirmations justes.",
        "choix": [
            r"La probabilité qu'aucune ampoule ne soit défectueuse est $0{,}9^4 \approx 0{,}656$",
            r"La probabilité qu'au moins une ampoule soit défectueuse est environ $0{,}344$",
            r"La probabilité qu'au moins une ampoule soit défectueuse est $4 \times 0{,}1 = 0{,}4$",
            r"La probabilité qu'exactement une ampoule soit défectueuse est $0{,}1 \times 0{,}9^3$",
            r"L'arbre de la situation compte $16$ chemins",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Épreuve de Bernoulli** : chaque ampoule est « défectueuse » (probabilité $0{,}1$) ou non ($0{,}9$) ; $4$ répétitions indépendantes, d'où un arbre à $2^4 = 16$ chemins : juste.
2. **Aucune défectueuse** : $0{,}9^4 = 0{,}6561 \approx 0{,}656$ : juste.
3. **Au moins une** : contraire de « aucune » : $1 - 0{,}6561 = 0{,}3439 \approx 0{,}344$ (figure) : juste ; $4 \times 0{,}1 = 0{,}4$ est faux.
4. **Exactement une** : $4$ chemins (l'ampoule défectueuse est la 1re, la 2e, la 3e ou la 4e), d'où $4 \times 0{,}1 \times 0{,}9^3 = 0{,}2916$ : l'affirmation avec un seul chemin est fausse.

::: resultat
Affirmations justes : aucune défectueuse $\approx 0{,}656$ ; au moins une $\approx 0{,}344$ ; $16$ chemins.
:::

::: attention Erreur fréquente
Multiplier $0{,}1$ par le nombre d'ampoules pour « au moins une » : on compterait plusieurs fois les cas à deux ampoules défectueuses ou plus ; on passe par le contraire, $1 - 0{,}9^4$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_183", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Probabilité conditionnelle, arbres et probabilités totales",
        "intro": "Tableau croisé, traduire une phrase, chemin d'un arbre, partition et probabilités totales, règles des arbres.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Inverser un conditionnement, indépendance",
        "intro": "Indépendance, indépendants ou incompatibles, filtre anti-spam, réunion d'événements indépendants.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Épreuves indépendantes, simulation et Bernoulli",
        "intro": "Tirages sans remise, deux épreuves indépendantes, lire une simulation Python, répétition d'épreuves de Bernoulli.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
