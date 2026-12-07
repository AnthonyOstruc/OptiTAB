# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Opérations et priorités » (5e, notion 261).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le stand de crêpes de Noé à la kermesse : crêpe au sucre 1,50 €, au chocolat 2 €, ingrédients 38,40 €.
Matin 12 × 1,5 + 9 × 2 = 36 (une somme) ; après-midi 20 et 15 crêpes : B = [(12 + 20) × 1,5 + (9 + 15) × 2] − 38,4
= 57,6 ; (32 − 8) × 2 se lit « le produit de la différence de 32 et de 8 par 2 » ; tombola 99 × 3 = 297 ;
sachets de sucre glace à 1,20 € avec 20 € : 16 sachets ; buvette (45 + 63) ÷ (12 + 15) = 4 ; objectif 60 € : (60 + 38,4) ÷ 2 = 49,2,
donc 50 crêpes. Sept parties du cours, dans l'ordre (P0 … P6, P5 deux fois). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le vocabulaire des opérations",
    "Les priorités opératoires",
    "Parenthèses et crochets",
    "Arbre de calcul et traduction en phrase",
    "Calculer mentalement",
    "Ordre de grandeur, calculatrice et division décimale",
    "Résoudre un problème à étapes",
]
_VOC, _PRIO, _PAR, _ARBRE, _MENTAL, _CALC, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le stand de crêpes de Noé",
    "intro": "Une épreuve en 8 questions : nature d’une expression, priorités, crochets, lecture d’un calcul, calcul mental, division décimale, calculatrice et problème à étapes.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour la kermesse du collège, la classe de Noé tient un stand de crêpes (figure) : une crêpe au sucre coûte $1{,}50$ €, une crêpe au chocolat $2$ €. La classe a dépensé $38{,}40$ € pour les ingrédients. Noé tient les comptes du stand.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La recette du matin",
            "partie": _VOC,
            "enonce": r"Le matin, la classe vend $12$ crêpes au sucre et $9$ crêpes au chocolat. Noé écrit la recette ainsi : $12 \times 1{,}5 + 9 \times 2$. Quelle est la nature de cette expression ?",
            "choix": [
                r"Une somme",
                r"Un produit",
                r"Une différence",
                r"Un quotient",
            ],
            "bonne": 0,
            "explication": r"""1. **L’ordre des calculs** : on effectue d’abord les deux multiplications, $12 \times 1{,}5$ et $9 \times 2$ (figure).
2. **La dernière opération** : on ajoute ensuite les deux produits obtenus : l’addition est la dernière opération.
3. **La nature** : une expression porte le nom de sa dernière opération : c’est une somme.

::: resultat
Une somme.
:::

::: attention Erreur fréquente
Répondre « un produit » parce que l’expression contient des $\times$ : seule la dernière opération effectuée compte.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le calcul de Noé",
            "partie": _PRIO,
            "enonce": r"Noé calcule : $12 \times 1{,}5 + 9 \times 2 = 18 + 18 = 36$. La recette du matin est donc de $36$ €.",
            "reponse": True,
            "explication": r"""1. **Les priorités** : les multiplications passent avant l’addition (figure).
2. **Les produits** : $12 \times 1{,}5 = 18$ et $9 \times 2 = 18$.
3. **La somme** : $18 + 18 = 36$ : la recette du matin est de $36$ € ; l’affirmation est vraie.

::: resultat
Vrai : $36$ €.
:::

::: attention Erreur fréquente
Calculer de gauche à droite sans priorité : $(12 \times 1{,}5 + 9) \times 2 = 54$, ce qui est faux.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le bénéfice de la journée",
            "partie": _PAR,
            "enonce": r"L’après-midi, la classe vend encore $20$ crêpes au sucre et $15$ au chocolat. Noé calcule le bénéfice de la journée avec $B = \left[(12 + 20) \times 1{,}5 + (9 + 15) \times 2\right] - 38{,}4$. Quelle est la valeur de $B$ ?",
            "choix": [
                r"$57{,}6$",
                r"$96$",
                r"$42{,}6$",
                r"$134{,}4$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les parenthèses d’abord** : $12 + 20 = 32$ et $9 + 15 = 24$, donc $B = \left[32 \times 1{,}5 + 24 \times 2\right] - 38{,}4$ (figure).
2. **Dans les crochets** : $32 \times 1{,}5 = 48$ et $24 \times 2 = 48$, donc $B = \left[48 + 48\right] - 38{,}4 = 96 - 38{,}4$.
3. **La fin du calcul** : $B = 57{,}6$ : le bénéfice de la journée est de $57{,}60$ €.

::: resultat
$B = 57{,}6$
:::

::: attention Erreur fréquente
Oublier les parenthèses : $12 + 20 \times 1{,}5 + 9 + 15 \times 2 - 38{,}4 = 42{,}6$ ; les parenthèses obligent à faire les additions d’abord.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Lire un calcul",
            "partie": _ARBRE,
            "enonce": r"La classe avait préparé $32$ crêpes au chocolat et il en reste $8$. La somme encaissée pour ces crêpes s’écrit $(32 - 8) \times 2$. Cette expression se lit : « la différence entre $32$ et le produit de $8$ par $2$ ».",
            "reponse": False,
            "explication": r"""1. **La dernière opération** : on calcule d’abord la parenthèse, $32 - 8$, puis on multiplie par $2$ : le sommet de l’arbre est $\times$ (figure).
2. **Le premier mot** : la dernière opération donne le premier mot : c’est « le produit de… ».
3. **La bonne lecture** : « le produit de la différence de $32$ et de $8$ par $2$ » ; la phrase proposée décrit $32 - 8 \times 2$ : l’affirmation est fausse.

::: resultat
Faux : c’est le produit de la différence de $32$ et de $8$ par $2$.
:::

::: attention Erreur fréquente
Lire les opérations dans l’ordre où elles sont écrites : le premier mot de la phrase est toujours la dernière opération effectuée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La tombola",
            "partie": _MENTAL,
            "enonce": r"Au stand voisin, $99$ tickets de tombola ont été vendus à $3$ € l’un. Calculer mentalement la somme encaissée, en euros.",
            "nature": "nombre",
            "reponses": ["297"],
            "placeholder": "somme en €",
            "acceptees": ["297"],
            "refusees": ["299", "300", "303"],
            "explication": r"""1. **Un nombre proche et simple** : $99 = 100 - 1$, donc $99 \times 3 = (100 - 1) \times 3$ (figure).
2. **La distributivité** : $(100 - 1) \times 3 = 100 \times 3 - 1 \times 3 = 300 - 3$.
3. **Le résultat** : $300 - 3 = 297$ : la tombola a rapporté $297$ €.

::: resultat
$297$ €
:::

::: attention Erreur fréquente
Écrire $300 - 1 = 299$ : on a compté $1$ ticket de trop, qui vaut $3$ € ; il faut retirer $3$, pas $1$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le sucre glace",
            "partie": _CALC,
            "enonce": r"Avec $20$ €, Noé achète des sachets de sucre glace à $1{,}20$ € l’un. Combien de sachets peut-il acheter au maximum ?",
            "choix": [
                r"$16$ sachets",
                r"$17$ sachets",
                r"$24$ sachets",
                r"$166$ sachets",
            ],
            "bonne": 0,
            "explication": r"""1. **La division** : on rend le diviseur entier : $20 \div 1{,}2 = 200 \div 12 \approx 16{,}67$ (figure).
2. **Le nombre entier** : on n’achète pas une partie de sachet : on garde $16$, puisque $16 \times 1{,}2 = 19{,}2 \leqslant 20$.
3. **Le contrôle** : $17 \times 1{,}2 = 20{,}4 > 20$ : le $17^\text{e}$ sachet est de trop ; il reste $20 - 19{,}2 = 0{,}80$ €.

::: resultat
$16$ sachets (il reste $0{,}80$ €).
:::

::: attention Erreur fréquente
Arrondir $16{,}67$ à $17$ : il faudrait $20{,}40$ €, plus que les $20$ € disponibles.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La dépense moyenne à la buvette",
            "partie": _CALC,
            "enonce": r"La buvette a encaissé $45$ € auprès de $12$ clients le matin, et $63$ € auprès de $15$ clients l’après-midi. Pour obtenir la dépense moyenne par client, Noé veut calculer $\dfrac{45 + 63}{12 + 15}$ à la calculatrice. Cocher toutes les affirmations justes.",
            "choix": [
                r"Il peut taper $45 + 63 \div 12 + 15$.",
                r"Il doit taper $(45 + 63) \div (12 + 15)$.",
                r"Le résultat est $4$ € par client.",
                r"La saisie $45 + 63 \div 12 + 15$ affiche aussi $4$.",
                r"L’ordre de grandeur $110 \div 30 \approx 3{,}7$ rend un résultat proche de $4$ plausible.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Le trait de fraction** : il regroupe tout le haut et tout le bas ; à la calculatrice, qui respecte les priorités, il faut des parenthèses : $(45 + 63) \div (12 + 15)$ (figure).
2. **Le calcul** : $108 \div 27 = 4$ ; sans parenthèses, $45 + 63 \div 12 + 15 = 45 + 5{,}25 + 15 = 65{,}25$.
3. **Le contrôle** : $110 \div 30 \approx 3{,}7$, proche de $4$ : le résultat est plausible.

::: resultat
Vraies : saisie avec parenthèses ; $4$ € par client ; l’ordre de grandeur confirme.
:::

::: attention Erreur fréquente
Taper le calcul sans parenthèses : la calculatrice ferait la division d’abord et afficherait $65{,}25$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L’objectif de l’an prochain",
            "partie": _PB,
            "enonce": r"L’an prochain, la classe veut un bénéfice d’au moins $60$ €, en ne vendant que des crêpes au chocolat à $2$ € et avec encore $38{,}40$ € d’ingrédients. Combien de crêpes doit-elle vendre au minimum ?",
            "choix": [
                r"$50$ crêpes",
                r"$49$ crêpes",
                r"$30$ crêpes",
                r"$11$ crêpes",
            ],
            "bonne": 0,
            "explication": r"""1. **La somme à encaisser** : les ingrédients ne comptent qu’une fois ; il faut encaisser $60 + 38{,}4 = 98{,}4$ € (figure).
2. **Une seule expression** : $(60 + 38{,}4) \div 2 = 98{,}4 \div 2 = 49{,}2$ crêpes.
3. **Le nombre entier** : $49$ crêpes rapportent $98$ €, moins que $98{,}40$ € ; il en faut $50$, qui rapportent $100$ €.

::: resultat
$50$ crêpes au minimum.
:::

::: attention Erreur fréquente
Oublier les ingrédients ($60 \div 2 = 30$) ou les retirer au lieu de les ajouter ($11$) : pour gagner $60$ €, il faut d’abord rembourser les $38{,}40$ €.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
