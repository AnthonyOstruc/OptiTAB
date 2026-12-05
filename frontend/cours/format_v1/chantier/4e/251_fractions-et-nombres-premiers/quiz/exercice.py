# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Fractions et nombres premiers » (4e, notion 251).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La kermesse du collège : 264 sablés (2³ × 3 × 11) et 168 madeleines (2³ × 3 × 7) ; 168/264 = 7/11 (24 sachets
de 11 sablés et 7 madeleines) ; matin 5/11 des sablés (120) et 5/12 des madeleines (70) ; après-midi 1/3 des
sablés (88) : 26/33 vendus ; 3/5 des sablés du matin au chocolat : 3/11 (72) ; pâte à madeleines 21/5 kg,
1/40 kg par madeleine : 168 ; 3/4 des sablés invendus (7/33, soit 56) donnés : 7/44, soit 42.
Les sept parties du cours dans l'ordre (VI deux fois). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Divisibilité et nombres premiers",
    "Décomposition en produit de facteurs premiers",
    "Fractions égales et fractions irréductibles",
    "Comparer des fractions",
    "Additionner et soustraire",
    "Multiplier et diviser",
    "Fractions et problèmes",
]
_DIV, _DEC, _IRR, _COMP, _ADD, _MUL, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la kermesse du collège",
    "intro": "Une épreuve en 8 questions : divisibilité, décomposition, fraction irréductible, comparaison, somme, produit et quotient de fractions, puis la part d'un reste.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour la kermesse du collège, des élèves préparent $264$ sablés et $168$ madeleines.

Ils veulent les répartir dans des sachets tous identiques, sans qu'il en reste, puis ils tiennent un stand de vente toute la journée.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les diviseurs de 264",
            "partie": _DIV,
            "enonce": r"Par lequel de ces nombres $264$ n'est-il pas divisible ?",
            "choix": [
                r"$9$",
                r"$2$",
                r"$3$",
                r"$4$",
            ],
            "bonne": 0,
            "explication": r"""1. **Par $2$ et par $4$** : le chiffre des unités $4$ est pair ; le nombre $64$ formé par les deux derniers chiffres vaut $4 \times 16$ (figure).
2. **Par $3$** : la somme des chiffres vaut $2 + 6 + 4 = 12$, un multiple de $3$.
3. **Par $9$** : $12$ n'est pas un multiple de $9$, donc $264$ n'est pas divisible par $9$.

::: resultat
$264$ n'est pas divisible par $9$.
:::

::: attention Erreur fréquente
Croire qu'un nombre divisible par $3$ l'est aussi par $9$ : il faut que la somme des chiffres soit un multiple de $9$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Décomposer 168",
            "partie": _DEC,
            "enonce": r"La décomposition de $168$ en produit de facteurs premiers est $2^3 \times 3 \times 7$.",
            "reponse": True,
            "explication": r"""1. **Diviser par $2$ tant que c'est possible** : $168 = 2 \times 84$, $84 = 2 \times 42$, $42 = 2 \times 21$ (figure).
2. **Continuer** : $21 = 3 \times 7$, et $7$ est premier : on s'arrête.
3. **Rassembler** : $168 = 2 \times 2 \times 2 \times 3 \times 7 = 2^3 \times 3 \times 7$ ; contrôle : $8 \times 21 = 168$. L'affirmation est vraie.

::: resultat
Vrai : $168 = 2^3 \times 3 \times 7$.
:::

::: attention Erreur fréquente
S'arrêter à $168 = 2^3 \times 21$ : $21 = 3 \times 7$ n'est pas premier, la décomposition n'est pas terminée.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Des sachets identiques",
            "partie": _IRR,
            "enonce": r"Les élèves rendent irréductible la fraction $\dfrac{168}{264}$ (madeleines sur sablés) pour faire le plus grand nombre possible de sachets identiques. Combien de sablés chaque sachet contient-il ?",
            "nature": "nombre",
            "reponses": ["11"],
            "acceptees": ["11"],
            "refusees": ["7", "24", "33"],
            "unite": "sablés",
            "placeholder": "nombre de sablés",
            "explication": r"""1. **Décomposer** : $168 = 2^3 \times 3 \times 7$ et $264 = 2^3 \times 3 \times 11$ (figure).
2. **Simplifier par tous les facteurs communs** : $2^3 \times 3 = 24$, donc $\dfrac{168}{264} = \dfrac{7}{11}$ ; $7$ et $11$ sont premiers et différents, la fraction est irréductible.
3. **Interpréter** : on fait $24$ sachets identiques, chacun avec $7$ madeleines et $11$ sablés ; contrôle : $24 \times 11 = 264$.

::: resultat
Chaque sachet contient $11$ sablés (et $7$ madeleines).
:::

::: attention Erreur fréquente
Simplifier seulement par $8$ : $\dfrac{168}{264} = \dfrac{21}{33}$ donne $8$ sachets de $33$ sablés, alors qu'il reste le facteur commun $3$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Comparer deux ventes",
            "partie": _COMP,
            "enonce": r"Le matin, le stand vend les $\dfrac{5}{11}$ des sablés et les $\dfrac{5}{12}$ des madeleines. Comparer ces deux fractions.",
            "choix": [
                r"$\dfrac{5}{11} > \dfrac{5}{12}$",
                r"$\dfrac{5}{11} < \dfrac{5}{12}$",
                r"$\dfrac{5}{11} = \dfrac{5}{12}$",
                r"On ne peut pas comparer deux fractions de dénominateurs différents.",
            ],
            "bonne": 0,
            "explication": r"""1. **Un même dénominateur** : $132 = 11 \times 12$ est un multiple de $11$ et de $12$ (figure).
2. **Transformer** : $\dfrac{5}{11} = \dfrac{60}{132}$ et $\dfrac{5}{12} = \dfrac{55}{132}$.
3. **Comparer les numérateurs** : $60 > 55$, donc $\dfrac{5}{11} > \dfrac{5}{12}$ ; avec le même numérateur, la part la plus grande est celle du plus petit dénominateur.

::: resultat
$\dfrac{5}{11} > \dfrac{5}{12}$.
:::

::: attention Erreur fréquente
Penser que $\dfrac{5}{12}$ est plus grand parce que $12 > 11$ : partager en plus de parts donne des parts plus petites.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les sablés vendus dans la journée",
            "partie": _ADD,
            "enonce": r"L'après-midi, le stand vend encore le tiers des sablés préparés. Quelle fraction des sablés a été vendue dans la journée ?",
            "choix": [
                r"$\dfrac{26}{33}$",
                r"$\dfrac{6}{14}$",
                r"$\dfrac{5}{33}$",
                r"$\dfrac{6}{33}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Poser la somme** : $\dfrac{5}{11} + \dfrac{1}{3}$ ; $33$ est un multiple de $11$ et de $3$ (figure).
2. **Même dénominateur** : $\dfrac{5}{11} = \dfrac{15}{33}$ et $\dfrac{1}{3} = \dfrac{11}{33}$.
3. **Additionner les numérateurs** : $\dfrac{15 + 11}{33} = \dfrac{26}{33}$, irréductible ($26 = 2 \times 13$, $33 = 3 \times 11$).

::: resultat
Les $\dfrac{26}{33}$ des sablés ont été vendus.
:::

::: attention Erreur fréquente
Additionner les numérateurs et les dénominateurs : $\dfrac{5 + 1}{11 + 3} = \dfrac{6}{14}$ ; on n'additionne jamais les dénominateurs.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les sablés au chocolat",
            "partie": _MUL,
            "enonce": r"Les $\dfrac{3}{5}$ des sablés vendus le matin sont au chocolat. Cocher les affirmations vraies.",
            "choix": [
                r"La fraction des sablés préparés qui sont des sablés au chocolat vendus le matin est $\dfrac{3}{5} \times \dfrac{5}{11}$.",
                r"Cette fraction est $\dfrac{3}{5} + \dfrac{5}{11}$.",
                r"$\dfrac{3}{5} \times \dfrac{5}{11} = \dfrac{3}{11}$.",
                r"Cela représente $36$ sablés.",
                r"Cela représente $72$ sablés.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Une fraction d'une fraction** : « les $\dfrac{3}{5}$ des $\dfrac{5}{11}$ » se calcule par un produit, pas par une somme (figure).
2. **Simplifier avant de multiplier** : $\dfrac{3}{5} \times \dfrac{5}{11} = \dfrac{3 \times 5}{5 \times 11} = \dfrac{3}{11}$.
3. **En nombre** : $\dfrac{3}{11} \times 264 = 3 \times 24 = 72$ sablés, et non $36$.

::: resultat
Vraies : la fraction cherchée est $\dfrac{3}{5} \times \dfrac{5}{11}$ ; ce produit vaut $\dfrac{3}{11}$ ; cela représente $72$ sablés.
:::

::: attention Erreur fréquente
Additionner les deux fractions : « les $\dfrac{3}{5}$ de » se traduit toujours par une multiplication.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La pâte à madeleines",
            "partie": _MUL,
            "enonce": r"Pour les madeleines, les élèves ont préparé $\dfrac{21}{5}$ kg de pâte, et chaque madeleine en utilise $\dfrac{1}{40}$ kg. Combien de madeleines peuvent-ils faire ?",
            "nature": "nombre",
            "reponses": ["168"],
            "acceptees": ["168"],
            "refusees": ["21/200", "1/168", "840"],
            "unite": "madeleines",
            "placeholder": "nombre de madeleines",
            "explication": r"""1. **Une division** : on cherche combien de fois $\dfrac{1}{40}$ kg est contenu dans $\dfrac{21}{5}$ kg : $\dfrac{21}{5} \div \dfrac{1}{40}$ (figure).
2. **Multiplier par l'inverse** : l'inverse de $\dfrac{1}{40}$ est $40$, donc $\dfrac{21}{5} \times 40 = \dfrac{21 \times 40}{5}$.
3. **Simplifier** : $40 = 5 \times 8$, donc $21 \times 8 = 168$ madeleines : c'est bien le nombre de madeleines préparées.

::: resultat
Ils peuvent faire $168$ madeleines.
:::

::: attention Erreur fréquente
Multiplier les deux fractions : $\dfrac{21}{5} \times \dfrac{1}{40} = \dfrac{21}{200}$ ; pour savoir « combien de fois », on divise.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les sablés donnés",
            "partie": _PB,
            "enonce": r"En fin de journée, les élèves donnent à une association les $\dfrac{3}{4}$ des sablés qui n'ont pas été vendus. Combien de sablés donnent-ils ?",
            "choix": [
                r"$42$",
                r"$198$",
                r"$56$",
                r"$14$",
            ],
            "bonne": 0,
            "explication": r"""1. **Le reste** : il reste $1 - \dfrac{26}{33} = \dfrac{7}{33}$ des sablés, soit $\dfrac{7}{33} \times 264 = 7 \times 8 = 56$ sablés (figure).
2. **Le tout de référence** : on donne les $\dfrac{3}{4}$ de ces $56$ sablés, et non les $\dfrac{3}{4}$ des $264$.
3. **Calculer** : $56 \div 4 = 14$ et $3 \times 14 = 42$ sablés ; il en reste $14$.

::: resultat
Ils donnent $42$ sablés.
:::

::: attention Erreur fréquente
Prendre les $\dfrac{3}{4}$ du total : $\dfrac{3}{4} \times 264 = 198$ ; il s'agit des $\dfrac{3}{4}$ du reste.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
