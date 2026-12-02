# -*- coding: utf-8 -*-
"""Quiz du chapitre « Combinatoire et dénombrement » (Terminale, notion 95) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>
Parties = sections du cours (cours_94.txt) : I, II, III, IV, V + VI. Autres situations que le cours.
"""

_CHAPITRE = {
    "notion": 95,
    "titre": "Combinatoire et dénombrement",
    "parties": [
        "Principes de dénombrement",
        "k-uplets et parties d'un ensemble",
        "Arrangements et permutations",
        "Combinaisons et triangle de Pascal",
        "Choisir le bon modèle",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : principes, k-uplets, arrangements
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Principe multiplicatif",
        "partie": "Principes de dénombrement",
        "enonce": r"Un restaurant propose $4$ entrées, $5$ plats et $3$ desserts. Combien de menus « entrée, plat, dessert » peut-on composer ?",
        "nature": "nombre",
        "reponses": ["60"],
        "placeholder": "un nombre",
        "acceptees": ["60", "4*5*3"],
        "refusees": ["12", "20", "15", "120"],
        "explication": r"""Un menu est une suite de trois choix indépendants : on **multiplie** les nombres de possibilités.

$$4 \times 5 \times 3 = 60$$

::: resultat
On peut composer $60$ menus.
:::

::: attention Erreur fréquente
Additionner ($4 + 5 + 3 = 12$) : on additionne pour un choix **ou** un autre, on multiplie pour un choix **et** un autre.
:::""",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "k-uplets",
        "partie": "k-uplets et parties d'un ensemble",
        "enonce": r"Combien de « mots » de $3$ lettres (sens ou non) peut-on écrire avec les $26$ lettres de l'alphabet, les répétitions étant permises ?",
        "choix": [r"$26^{3} = 17\,576$", r"$26 \times 25 \times 24 = 15\,600$", r"$\binom{26}{3} = 2\,600$", r"$3 \times 26 = 78$"],
        "bonne": 0,
        "explication": r"""L'ordre compte (« ABC » $\neq$ « CBA ») et les répétitions sont permises : on compte des $3$-uplets d'un ensemble à $26$ éléments, soit $n^{k}$.

::: resultat
$26^{3} = 17\,576$ mots.
:::

::: attention Erreur fréquente
Prendre $26 \times 25 \times 24$ : ce calcul interdit les répétitions (« AAB » ne serait pas compté).
:::""",
    },
    {
        "id": "a3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Nombre de parties",
        "partie": "k-uplets et parties d'un ensemble",
        "enonce": r"Un ensemble à $6$ éléments possède $64$ parties (la partie vide et l'ensemble lui-même comprises).",
        "reponse": True,
        "explication": r"""Pour chacun des $6$ éléments, on décide s'il appartient ou non à la partie : $2$ choix à chaque fois, d'où $2^{6}$ parties.

::: resultat
Vrai : $2^{6} = 64$.
:::

::: attention Erreur fréquente
Répondre $6^{2} = 36$ ou $12$ : c'est $2$ (oui ou non) puissance le nombre d'éléments.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arrangements",
        "partie": "Arrangements et permutations",
        "enonce": r"Un club de $12$ membres élit un président, un secrétaire et un trésorier (trois personnes différentes). Combien de bureaux sont possibles ?",
        "nature": "nombre",
        "reponses": ["1320"],
        "placeholder": "un nombre",
        "acceptees": ["1320", "12*11*10", "1 320"],
        "refusees": ["220", "1728", "36", "33"],
        "explication": r"""Les postes sont distincts (l'ordre compte) et une personne n'a qu'un poste (pas de répétition) : $3$-uplets d'éléments distincts.

$$12 \times 11 \times 10 = \frac{12!}{9!}$$

::: resultat
$1\,320$ bureaux possibles.
:::

::: attention Erreur fréquente
Compter $\binom{12}{3} = 220$ : ce nombre ignore **qui** occupe quel poste.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Factorielles et anagrammes",
        "partie": "Arrangements et permutations",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Le mot « NOMBRE » a $6! = 720$ anagrammes.",
            r"$0! = 0$.",
            r"Pour tout entier $n \ge 0$, $(n + 1)! = (n + 1) \times n!$.",
            r"$\dfrac{5!}{3!} = 20$.",
            r"Le mot « ELLE » a $4! = 24$ anagrammes.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- « NOMBRE » a $6$ lettres **distinctes** : ses anagrammes sont les permutations, $6! = 720$.
- Par convention, $0! = 1$.
- $(n + 1)! = 1 \times 2 \times \cdots \times n \times (n + 1)$.
- $\dfrac{5!}{3!} = 5 \times 4 = 20$.
- « ELLE » contient deux E et deux L identiques : $\dfrac{4!}{2! \times 2!} = 6$ anagrammes seulement.

::: resultat
Vraies : « NOMBRE » a $720$ anagrammes, $(n + 1)! = (n + 1) \times n!$, et $\frac{5!}{3!} = 20$.
:::

::: attention Erreur fréquente
Appliquer $n!$ à un mot dont des lettres se répètent : échanger deux lettres identiques ne crée pas un nouveau mot.
:::""",
    },

    # ================================================================ quiz 2 : combinaisons, Pascal
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer un coefficient binomial",
        "partie": "Combinaisons et triangle de Pascal",
        "enonce": r"$\dbinom{8}{2}$ est égal à :",
        "choix": [r"$28$", r"$56$", r"$16$", r"$64$"],
        "bonne": 0,
        "explication": r"""$$\binom{8}{2} = \frac{8 \times 7}{2} = \frac{56}{2}$$

::: resultat
$\dbinom{8}{2} = 28$ (le nombre de paires dans un ensemble de $8$ éléments).
:::

::: attention Erreur fréquente
Oublier de diviser par $2! = 2$ ($56$ compte les couples **ordonnés**).
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Symétrie",
        "partie": "Combinaisons et triangle de Pascal",
        "enonce": r"$\dbinom{12}{9} = \dbinom{12}{3}$.",
        "reponse": True,
        "explication": r"""Symétrie : $\binom{n}{k} = \binom{n}{n - k}$. Choisir les $9$ éléments que l'on prend revient à choisir les $3$ que l'on laisse.

::: resultat
Vrai : les deux valent $220$.
:::""",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Coefficients binomiaux",
        "partie": "Combinaisons et triangle de Pascal",
        "enonce": r"Associer chaque coefficient binomial à sa valeur.",
        "gauche": [r"$\dbinom{5}{2}$", r"$\dbinom{6}{3}$", r"$\dbinom{9}{1}$", r"$\dbinom{10}{0}$"],
        "droite": [r"$10$", r"$20$", r"$9$", r"$1$"],
        "explication": r"""- $\binom{5}{2} = \frac{5 \times 4}{2} = 10$ ;
- $\binom{6}{3} = \frac{6 \times 5 \times 4}{6} = 20$ (ou $10 + 10$ par la relation de Pascal) ;
- $\binom{9}{1} = 9$ : choisir un élément parmi $9$ ;
- $\binom{10}{0} = 1$ : une seule partie vide.

::: resultat
$10$ ; $20$ ; $9$ ; $1$.
:::

::: attention Erreur fréquente
Écrire $\binom{10}{0} = 0$ : il y a exactement **une** façon de ne rien choisir.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Chemins sur un quadrillage",
        "partie": "Combinaisons et triangle de Pascal",
        "enonce": r"On va de $O$ à $A$ sur le quadrillage (figure) par des pas d'une unité vers la droite (D) ou vers le haut (H). Combien y a-t-il de chemins ?",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "placeholder": "un nombre",
        "acceptees": ["15", "15,0"],
        "refusees": ["6", "8", "30", "36"],
        "explication": r"""Un chemin est un mot de $6$ lettres : $4$ lettres D et $2$ lettres H. Il est déterminé par les **positions** des $2$ lettres H parmi les $6$.

$$\binom{6}{2} = \frac{6 \times 5}{2} = 15$$

::: resultat
Il y a $15$ chemins de $O$ à $A$.
:::

::: attention Erreur fréquente
Compter $4 \times 2 = 8$ ou $6! = 720$ : les lettres D sont identiques entre elles, seules les places des H comptent.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Relation de Pascal",
        "partie": "Combinaisons et triangle de Pascal",
        "enonce": r"Remettre dans l'ordre la démonstration de la relation de Pascal $\dbinom{n}{k} = \dbinom{n - 1}{k - 1} + \dbinom{n - 1}{k}$.",
        "etapes": [
            r"On fixe un élément $a$ d'un ensemble $E$ à $n$ éléments.",
            r"Les parties de $E$ à $k$ éléments se répartissent en deux familles disjointes : celles qui contiennent $a$ et celles qui ne le contiennent pas.",
            r"Il y en a respectivement $\binom{n - 1}{k - 1}$ (on choisit les $k - 1$ autres éléments) et $\binom{n - 1}{k}$.",
            r"Par le principe additif, $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$.",
        ],
        "explication": r"""Démonstration par **double comptage** : on trie les parties selon qu'elles contiennent ou non un élément fixé, puis on additionne (familles disjointes).

::: resultat
Élément fixé → deux familles disjointes → les compter → principe additif.
:::

::: attention Erreur fréquente
Additionner sans vérifier que les deux familles sont **disjointes** : sinon des parties seraient comptées deux fois.
:::""",
    },

    # ================================================================ quiz 3 : choisir le bon modèle
    {
        "id": "c1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Reconnaître le modèle",
        "partie": "Choisir le bon modèle",
        "enonce": r"Associer chaque situation au nombre qui la dénombre.",
        "gauche": [
            "un code de 3 chiffres (répétitions permises)",
            "un podium (or, argent, bronze) parmi 7 coureurs",
            "le rangement de 6 livres sur une étagère",
            "une équipe de 4 joueurs parmi 9",
        ],
        "droite": [r"$10^{3}$", r"$7 \times 6 \times 5$", r"$6!$", r"$\dbinom{9}{4}$"],
        "explication": r"""Deux questions : l'ordre compte-t-il ? les répétitions sont-elles possibles ?

- Code : ordre, répétitions : $3$-uplets, $10^{3} = 1\,000$.
- Podium : ordre, sans répétition : arrangements, $210$.
- Rangement : tous les éléments dans un ordre : permutations, $6! = 720$.
- Équipe : sans ordre : combinaisons, $\binom{9}{4} = 126$.

::: resultat
Code $\to 10^{3}$ ; podium $\to 7 \times 6 \times 5$ ; rangement $\to 6!$ ; équipe $\to \binom{9}{4}$.
:::

::: attention Erreur fréquente
Utiliser $\binom{n}{k}$ pour un podium : dans un podium, la place de chacun compte.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Tirage simultané",
        "partie": "Choisir le bon modèle",
        "enonce": r"Une urne contient $6$ boules rouges et $4$ vertes. On tire simultanément $3$ boules. Quelle est la probabilité d'obtenir **exactement $2$ rouges** ?",
        "nature": "nombre",
        "reponses": ["1/2"],
        "placeholder": "une fraction",
        "acceptees": ["1/2", "0,5", "60/120"],
        "refusees": ["3/10", "1/3", "15/120", "2/3"],
        "explication": r"""Tirage simultané : combinaisons, équiprobables.

- Total : $\binom{10}{3} = 120$.
- Favorables : $2$ rouges parmi $6$ **et** $1$ verte parmi $4$ : $\binom{6}{2} \times \binom{4}{1} = 15 \times 4 = 60$.

$$P = \frac{60}{120}$$

::: resultat
$P = \dfrac{1}{2}$
:::

::: attention Erreur fréquente
Oublier de choisir la troisième boule (la verte) : « exactement $2$ rouges » impose aussi $1$ verte.
:::""",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Contrainte « au moins »",
        "partie": "Choisir le bon modèle",
        "enonce": r"On forme un comité de $4$ personnes parmi $6$ hommes et $5$ femmes. Combien de comités comprennent **au moins une femme** ?",
        "choix": [r"$315$", r"$330$", r"$600$", r"$15$"],
        "bonne": 0,
        "explication": r"""On passe au **complémentaire** : tous les comités, moins ceux sans femme.

$$\binom{11}{4} - \binom{6}{4} = 330 - 15$$

::: resultat
$315$ comités comprennent au moins une femme.
:::

::: attention Erreur fréquente
Compter « une femme parmi $5$, puis $3$ personnes parmi les $10$ autres » ($5 \times 120 = 600$) : un comité avec plusieurs femmes est alors compté plusieurs fois.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Équipes non distinguées",
        "partie": "Choisir le bon modèle",
        "enonce": r"De combien de façons peut-on répartir $8$ personnes en deux équipes de $4$, les deux équipes n'étant **pas distinguées** ?",
        "nature": "nombre",
        "reponses": ["35"],
        "placeholder": "un nombre",
        "acceptees": ["35", "70/2"],
        "refusees": ["70", "16", "1680", "140"],
        "explication": r"""Choisir la première équipe donne $\binom{8}{4} = 70$ choix, et la seconde est alors formée des $4$ autres.

Mais les équipes ne sont pas distinguées : choisir $\{A, B, C, D\}$ ou choisir $\{E, F, G, H\}$ donne la **même** répartition. Chaque répartition est comptée deux fois.

::: resultat
$\dfrac{70}{2} = 35$ répartitions.
:::

::: attention Erreur fréquente
Répondre $70$ : ce nombre compte les répartitions en une équipe « rouge » et une équipe « bleue », qui sont distinguées.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": "Choisir le bon modèle",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Le mot « RADAR » a $30$ anagrammes.",
            r"Il y a $9^{3}$ codes de $3$ chiffres tous distincts.",
            r"$\displaystyle\sum_{k=0}^{6} \binom{6}{k} = 64$.",
            r"Le nombre de mains de $4$ cartes parmi $32$ est $32 \times 31 \times 30 \times 29$.",
            r"Tirer successivement et sans remise $2$ boules parmi $5$ donne $20$ tirages.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- « RADAR » : $5$ lettres dont deux R et deux A : $\dfrac{5!}{2! \times 2!} = 30$.
- Codes à chiffres distincts : $10 \times 9 \times 8 = 720$, et non $9^{3} = 729$.
- Somme d'une ligne du triangle : $2^{6} = 64$.
- Une main n'est pas ordonnée : $\binom{32}{4} = 35\,960$ ; le produit compte les tirages ordonnés.
- Successifs sans remise : $5 \times 4 = 20$.

::: resultat
Vraies : « RADAR » a $30$ anagrammes, la somme vaut $64$, et il y a $20$ tirages successifs sans remise.
:::

::: attention Erreur fréquente
Mélanger les modèles : une main, un comité, un tirage simultané se comptent **sans ordre**.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice95", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Principes, listes et arrangements",
        "intro": "Additionner ou multiplier, compter des k-uplets, des parties, des arrangements et des anagrammes.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Combinaisons et triangle de Pascal",
        "intro": "Calculer « k parmi n », symétrie, chemins sur un quadrillage et relation de Pascal.",
        "duree": 7,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Choisir le bon modèle",
        "intro": "Ordre ou non, répétitions ou non : urnes, comités, équipes et vrai-faux du bac.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
