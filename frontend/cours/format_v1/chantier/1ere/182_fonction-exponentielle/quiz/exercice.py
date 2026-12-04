# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonction exponentielle » (notion 182).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Médicament : C(t) = 5t·e^{−0,5t} sur [0 ; 10] ; C'(t) = (5 − 2,5t)e^{−0,5t} ; maximum C(2) = 10e^{−1} ≈ 3,68 ;
C(t) = 0 ⟺ t = 0 ; seuil d'efficacité 2 mg/L : C(t) ⩾ 2 pour t entre ≈ 0,52 et ≈ 5,09 (≈ 4,6 h) ; boucle while au pas
0,1 depuis t = 2 → 5,1 ; tangente en 0 : y = 5t ; C(1) = 5e^{−0,5} ≈ 3,03 ≠ C(4) = 20e^{−2} ≈ 2,71 ; C'(4) = −5e^{−2}.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la concentration d'un médicament",
    "intro": "Une épreuve en 8 questions : dériver, étudier les variations, trouver le maximum, résoudre une équation, programmer un seuil et interpréter.",
    "duree": 30,
    "parties": [
        "Signe, variations et courbe",
        "Équations et inéquations",
        r"Les fonctions $t \mapsto e^{kt}$ et $t \mapsto e^{-kt}$",
        "Modéliser une croissance ou une décroissance exponentielle",
        "Automatismes et erreurs fréquentes",
    ],
    "contexte": r"""Après la prise d'un comprimé, la concentration du médicament dans le sang, en mg/L, est modélisée par
$$C(t) = 5t\,e^{-0{,}5t},$$
où $t$ est le temps écoulé, en heures, avec $t \in [0\,;10]$ (figure). Le médicament est **efficace** lorsque sa concentration est supérieure ou égale à $2$ mg/L.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dériver $e^{-0{,}5t}$",
            "partie": r"Les fonctions $t \mapsto e^{kt}$ et $t \mapsto e^{-kt}$",
            "enonce": r"Quelle est la dérivée de la fonction $t \mapsto e^{-0{,}5t}$ ?",
            "choix": [r"$t \mapsto -0{,}5\,e^{-0{,}5t}$", r"$t \mapsto e^{-0{,}5t}$", r"$t \mapsto -0{,}5\,e^{-1{,}5t}$", r"$t \mapsto 0{,}5\,e^{-0{,}5t}$"],
            "bonne": 0,
            "explication": r"""1. **Règle** : pour tout réel $a$, $\left(e^{at}\right)' = a\,e^{at}$.
2. **Application** : avec $a = -0{,}5$, la dérivée est $t \mapsto -0{,}5\,e^{-0{,}5t}$.
3. **Contrôle** : elle est négative, ce qui correspond à une fonction décroissante ; en $0$, la tangente a pour coefficient directeur $-0{,}5$ (figure).

::: resultat
$\left(e^{-0{,}5t}\right)' = -0{,}5\,e^{-0{,}5t}$.
:::

::: attention Erreur fréquente
Oublier le facteur $a$ et recopier $e^{-0{,}5t}$ : seule l'exponentielle $e^t$ est égale à sa dérivée.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Dérivée d'un produit",
            "partie": r"Les fonctions $t \mapsto e^{kt}$ et $t \mapsto e^{-kt}$",
            "enonce": r"Pour tout $t$ de $[0\,;10]$, $C'(t)$ est égal à :",
            "choix": [r"$(5 - 2{,}5t)\,e^{-0{,}5t}$", r"$5\,e^{-0{,}5t}$", r"$-2{,}5\,e^{-0{,}5t}$", r"$(5 + 2{,}5t)\,e^{-0{,}5t}$"],
            "bonne": 0,
            "explication": r"""1. **Forme produit** : $C = u \times v$ avec $u(t) = 5t$ et $v(t) = e^{-0{,}5t}$ ; $u'(t) = 5$ et $v'(t) = -0{,}5\,e^{-0{,}5t}$.
2. **Formule** : $C' = u'v + uv'$, donc $C'(t) = 5e^{-0{,}5t} + 5t \times \left(-0{,}5\,e^{-0{,}5t}\right) = 5e^{-0{,}5t} - 2{,}5t\,e^{-0{,}5t}$.
3. **Factorisation par l'exponentielle** : $C'(t) = (5 - 2{,}5t)\,e^{-0{,}5t}$.

::: resultat
$C'(t) = (5 - 2{,}5t)\,e^{-0{,}5t}$.
:::

::: attention Erreur fréquente
Multiplier les dérivées ($5 \times (-0{,}5)\,e^{-0{,}5t} = -2{,}5\,e^{-0{,}5t}$) : la dérivée d'un produit est $u'v + uv'$, pas $u'v'$.
:::""",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Signe, variations et courbe",
            "enonce": r"Remettre dans l'ordre les étapes de l'étude des variations de $C$ sur $[0\,;10]$.",
            "etapes": [
                r"Écrire la dérivée factorisée : $C'(t) = (5 - 2{,}5t)\,e^{-0{,}5t}$",
                r"Comme $e^{-0{,}5t} > 0$, $C'(t)$ a le signe de $5 - 2{,}5t$",
                r"Résoudre : $5 - 2{,}5t > 0 \iff t < 2$ ; la dérivée s'annule en $t = 2$",
                r"Conclure : $C$ est croissante sur $[0\,;2]$ et décroissante sur $[2\,;10]$",
            ],
            "explication": r"""1. **Dérivée** : on part de la forme factorisée par l'exponentielle (question 2).
2. **Signe** : l'exponentielle est strictement positive ; le signe de $C'(t)$ est celui de $5 - 2{,}5t$.
3. **Changement de signe** : $5 - 2{,}5t$ est positif pour $t < 2$, nul en $t = 2$, négatif pour $t > 2$.
4. **Variations** : $C$ croît sur $[0\,;2]$ puis décroît sur $[2\,;10]$ (tableau de variations de la figure).

::: resultat
Ordre : dérivée factorisée → signe de $5 - 2{,}5t$ → annulation en $t = 2$ → croissante sur $[0\,;2]$, décroissante sur $[2\,;10]$.
:::

::: attention Erreur fréquente
Étudier le signe de $e^{-0{,}5t}$, que l'on croit négatif à cause du signe « $-$ » de l'exposant : une exponentielle est toujours strictement positive, quel que soit son exposant.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Concentration maximale",
            "partie": "Signe, variations et courbe",
            "enonce": r"Quelle est la concentration maximale, en mg/L ? Donner la valeur arrondie au centième.",
            "nature": "nombre",
            "reponses": ["3,68"],
            "placeholder": "un nombre",
            "tolerance": 0.005,
            "acceptees": ["3,68", "3.68", "10/e", "10e^(-1)"],
            "refusees": ["10", "2", "3,03", "3,7"],
            "explication": r"""1. **Où est le maximum ?** D'après la question 3, $C$ croît puis décroît : le maximum est atteint en $t = 2$.
2. **Valeur exacte** : $C(2) = 5 \times 2 \times e^{-0{,}5 \times 2} = 10\,e^{-1} = \dfrac{10}{e}$.
3. **Arrondi** : $\dfrac{10}{e} \approx 3{,}6788$, soit $3{,}68$ mg/L, deux heures après la prise (figure).

::: resultat
La concentration maximale est $C(2) = \dfrac{10}{e} \approx 3{,}68$ mg/L.
:::

::: attention Erreur fréquente
Répondre $2$, l'instant du maximum, au lieu de la valeur $C(2)$ ; ou oublier l'exponentielle et écrire $C(2) = 10$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Équation produit",
            "partie": "Équations et inéquations",
            "enonce": r"L'équation $C(t) = 0$ a deux solutions dans $[0\,;10]$.",
            "reponse": False,
            "explication": r"""1. **Produit nul** : $5t\,e^{-0{,}5t} = 0 \iff 5t = 0$ ou $e^{-0{,}5t} = 0$.
2. **Le facteur exponentiel** : $e^{-0{,}5t} > 0$, il ne s'annule jamais.
3. **Conclusion** : $C(t) = 0 \iff t = 0$ ; il n'y a qu'une solution. Pour $t > 0$, la concentration reste strictement positive, même si elle devient très faible : $C(10) \approx 0{,}34$ (figure).

::: resultat
Faux : l'unique solution est $t = 0$.
:::

::: attention Erreur fréquente
Croire que la courbe finit par toucher l'axe parce que la concentration devient petite : $e^{-0{,}5t}$ n'est jamais nul, $C(t) > 0$ pour tout $t > 0$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Programmer un seuil",
            "partie": "Modéliser une croissance ou une décroissance exponentielle",
            "enonce": r"""Pour savoir quand le médicament cesse d'être efficace, on exécute :

```python
from math import exp

t = 2
while 5*t*exp(-0.5*t) >= 2:
    t = t + 0.1
print(round(t, 1))
```

Quelle valeur affiche ce programme ?""",
            "nature": "nombre",
            "reponses": ["5,1"],
            "placeholder": "un nombre",
            "acceptees": ["5,1", "5.1"],
            "refusees": ["5", "0,5", "0,6", "2"],
            "explication": r"""1. **Départ** : on part de $t = 2$, l'instant du maximum ; ensuite $C$ décroît.
2. **Boucle** : tant que $C(t) \geqslant 2$, on avance de $0{,}1$ h. On a $C(5) \approx 2{,}052 \geqslant 2$, puis $C(5{,}1) \approx 1{,}991 < 2$ : la boucle s'arrête à $t = 5{,}1$ (figure).
3. **Interprétation** : le médicament cesse d'être efficace entre $5$ h et $5{,}1$ h après la prise.

::: resultat
Le programme affiche `5.1`.
:::

::: attention Erreur fréquente
Répondre $5$, la dernière valeur pour laquelle le test est vrai : la boucle s'arrête à la **première** valeur qui ne vérifie plus $C(t) \geqslant 2$, c'est-à-dire $5{,}1$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Interpréter le modèle",
            "partie": "Modéliser une croissance ou une décroissance exponentielle",
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                r"$C(t) > 0$ pour tout $t$ de $]0\,;10]$",
                r"La concentration est maximale deux heures après la prise",
                r"$C(4) = C(1)$",
                r"Pour $t$ proche de $0$, $C(t) \approx 5t$",
                r"Le médicament reste efficace pendant plus de $5$ heures",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Signe** : pour $t > 0$, $5t > 0$ et $e^{-0{,}5t} > 0$, donc $C(t) > 0$ : juste.
2. **Maximum** : atteint en $t = 2$ (question 3) : juste.
3. **Valeurs** : $C(1) = 5e^{-0{,}5} \approx 3{,}03$ et $C(4) = 20e^{-2} \approx 2{,}71$ : faux ; la courbe n'est pas symétrique.
4. **Tangente en $0$** : $C(0) = 0$ et $C'(0) = 5$, d'où la tangente $y = 5t$ et l'approximation $C(t) \approx 5t$ (figure) : juste.
5. **Durée d'efficacité** : $C(t) \geqslant 2$ pour $t$ entre environ $0{,}52$ h et $5{,}09$ h, soit environ $4{,}6$ h : faux.

::: resultat
Affirmations justes : $C(t) > 0$ sur $]0\,;10]$ ; maximum à $2$ h ; $C(t) \approx 5t$ pour $t$ proche de $0$.
:::

::: attention Erreur fréquente
Confondre l'instant où le médicament cesse d'agir ($\approx 5{,}09$ h) avec la durée d'efficacité : il ne devient efficace qu'à partir de $0{,}52$ h environ.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Valeurs exactes",
            "partie": "Automatismes et erreurs fréquentes",
            "enonce": r"Associer chaque nombre à sa valeur exacte.",
            "gauche": [r"$C(2)$", r"$C'(0)$", r"$C(4)$", r"$C'(4)$"],
            "droite": [r"$10\,e^{-1}$", r"$5$", r"$20\,e^{-2}$", r"$-5\,e^{-2}$"],
            "explication": r"""1. **$C(2)$** : $5 \times 2 \times e^{-1} = 10\,e^{-1}$.
2. **$C'(0)$** : $(5 - 0)\,e^{0} = 5$.
3. **$C(4)$** : $5 \times 4 \times e^{-2} = 20\,e^{-2}$.
4. **$C'(4)$** : $(5 - 2{,}5 \times 4)\,e^{-2} = -5\,e^{-2}$ ; négatif, car $C$ décroît après $t = 2$.

::: resultat
$C(2)$ → $10\,e^{-1}$ ; $C'(0)$ → $5$ ; $C(4)$ → $20\,e^{-2}$ ; $C'(4)$ → $-5\,e^{-2}$.
:::

::: attention Erreur fréquente
Écrire $e^{-0{,}5 \times 4} = e^{-0{,}5} \times 4$ : on calcule d'abord l'exposant, $-0{,}5 \times 4 = -2$, puis $e^{-2}$.
:::""",
        },
    ],
}
