# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Suites numériques » (notion 153).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Lycée à 480 MWh en 2025 ; plan A : − 15 MWh par an (a_n = 480 − 15n) ; plan B : − 4 % par an (b_n = 480 × 0,96^n).
a_10 = 330 ; b_10 ≈ 319,1 ; croisement entre n = 13 (a = 285 > b ≈ 282,3) et n = 14 (a = 270 < b ≈ 271,0) ;
somme A 2025-2034 = 4 125 ; somme B ≈ 4 022 ; seuil 300 MWh du plan B en 2037 (b_11 ≈ 306,4 ; b_12 ≈ 294,1) ;
a_32 = 0 (2057) puis négatif ; b_n > 0 et se rapproche de 0. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : deux plans d'économies d'énergie",
    "intro": "Une épreuve en 8 questions : reconnaître les modèles, calculer des termes et des sommes, comparer les deux plans, lire un algorithme de seuil et interpréter le comportement à long terme.",
    "duree": 25,
    "parties": [
        "Sens de variation",
        "Suites arithmétiques",
        "Suites géométriques",
        "Comportement quand $n$ devient grand",
    ],
    "contexte": r"""En $2025$, un lycée a consommé $480\ \mathrm{MWh}$ d'électricité. Le conseil d'administration hésite entre deux plans d'économies (figure) :

- **Plan A** : réduire la consommation de $15\ \mathrm{MWh}$ chaque année ;
- **Plan B** : réduire la consommation de $4\,\%$ chaque année.

On note $a_n$ et $b_n$ la consommation, en $\mathrm{MWh}$, prévue l'année $2025 + n$ avec le plan A et avec le plan B ; ainsi $a_0 = b_0 = 480$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Reconnaître les modèles",
            "partie": "Suites arithmétiques",
            "enonce": r"Quelle est la nature des suites $(a_n)$ et $(b_n)$ ?",
            "choix": [
                r"$(a_n)$ est arithmétique de raison $-15$ et $(b_n)$ est géométrique de raison $0{,}96$.",
                r"$(a_n)$ est arithmétique de raison $15$ et $(b_n)$ est géométrique de raison $0{,}04$.",
                r"$(a_n)$ est géométrique de raison $-15$ et $(b_n)$ est arithmétique de raison $-4$.",
                r"$(a_n)$ est arithmétique de raison $-15$ et $(b_n)$ est géométrique de raison $-0{,}04$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Plan A** : chaque année, on retire $15\ \mathrm{MWh}$ : $a_{n+1} = a_n - 15$. On ajoute toujours le même nombre $-15$ : suite arithmétique de raison $-15$.
2. **Plan B** : une baisse de $4\,\%$ multiplie par $1 - \dfrac{4}{100} = 0{,}96$ : $b_{n+1} = 0{,}96\,b_n$, suite géométrique de raison $0{,}96$.
3. **Formules explicites** : $a_n = 480 - 15n$ et $b_n = 480 \times 0{,}96^n$.
4. **Contrôle** : $a_1 = 465$ et $b_1 = 480 \times 0{,}96 = 460{,}8$, comme sur la figure.

::: resultat
$(a_n)$ est arithmétique de raison $-15$, $(b_n)$ est géométrique de raison $0{,}96$ ; les deux ont pour premier terme $480$.
:::

::: attention Erreur fréquente
Prendre $0{,}04$ ou $-0{,}04$ comme raison de $(b_n)$ : le taux de baisse n'est pas le coefficient multiplicateur. Baisser de $4\,\%$, c'est garder $96\,\%$, donc multiplier par $0{,}96$.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Terme d'une suite arithmétique",
            "partie": "Suites arithmétiques",
            "enonce": r"Avec le plan A, quelle consommation est prévue en $2035$ ? Donner la réponse en $\mathrm{MWh}$.",
            "nature": "nombre",
            "reponses": ["330"],
            "placeholder": "en MWh",
            "tolerance": 0,
            "acceptees": ["330", "330,0"],
            "refusees": ["345", "315", "150", "465"],
            "explication": r"""1. **Rang** : $2035 = 2025 + 10$ ; on cherche donc $a_{10}$.
2. **Formule** : $a_n = a_0 + nr = 480 - 15n$.
3. **Calcul** : $a_{10} = 480 - 15 \times 10 = 330$.

::: resultat
$a_{10} = 330\ \mathrm{MWh}$.
:::

::: attention Erreur fréquente
Utiliser $a_0 + (n - 1)r$ avec le premier terme $a_0$ : on obtiendrait $a_9 = 345$. Le rang $n$ correspond à l'année $2025 + n$, et $a_n = a_0 + nr$.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Terme d'une suite géométrique",
            "partie": "Suites géométriques",
            "enonce": r"Avec le plan B, quelle consommation est prévue en $2035$ ? Arrondir au $\mathrm{MWh}$.",
            "nature": "nombre",
            "reponses": ["319.12"],
            "placeholder": "en MWh",
            "tolerance": 0.5,
            "acceptees": ["319", "319,1", "319,12"],
            "refusees": ["288", "332", "306", "192"],
            "explication": r"""1. **Rang** : on cherche $b_{10}$.
2. **Formule** : $b_n = b_0 \times q^n = 480 \times 0{,}96^n$.
3. **Calcul** : $0{,}96^{10} \approx 0{,}664\,8$, donc $b_{10} \approx 480 \times 0{,}664\,8 \approx 319{,}1$, soit environ $319\ \mathrm{MWh}$.
4. **Comparaison** : en $2035$, le plan B ($319\ \mathrm{MWh}$) fait mieux que le plan A ($330\ \mathrm{MWh}$).

::: resultat
$b_{10} \approx 319\ \mathrm{MWh}$.
:::

::: attention Erreur fréquente
Retirer dix fois $4\,\%$ de $480$, soit $480 - 10 \times 19{,}2 = 288$ : chaque année, les $4\,\%$ s'appliquent à une consommation qui a déjà baissé. On multiplie par $0{,}96$ à chaque fois.
:::""",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Comparer les deux plans",
            "partie": "Sens de variation",
            "enonce": r"Cocher les affirmations exactes.",
            "choix": [
                r"Les suites $(a_n)$ et $(b_n)$ sont strictement décroissantes.",
                r"En $2026$ et en $2027$, le plan B prévoit une consommation plus faible que le plan A.",
                r"Le plan B prévoit toujours une consommation plus faible que le plan A.",
                r"À partir de $2039$, le plan A prévoit une consommation plus faible que le plan B.",
                r"Chaque année, le plan B fait baisser la consommation de $19{,}2\ \mathrm{MWh}$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Variations** : $(a_n)$ est arithmétique de raison $-15 \lt 0$ ; $(b_n)$ est géométrique de premier terme positif et de raison $0{,}96$, comprise entre $0$ et $1$. Les deux sont strictement décroissantes : exact.
2. **Premières années** : $a_1 = 465 \gt b_1 = 460{,}8$ et $a_2 = 450 \gt b_2 \approx 442{,}4$ : exact.
3. **Croisement** : $a_{13} = 285 \gt b_{13} \approx 282{,}3$, mais $a_{14} = 270 \lt b_{14} \approx 271{,}0$ ; le plan B n'est donc pas toujours le meilleur : faux (figure).
4. **À partir de $2039$** : $2039 = 2025 + 14$. Dès $n = 14$, $a_n \lt b_n$, et l'écart ne fait que grandir : le plan A retire toujours $15\ \mathrm{MWh}$, alors que la baisse du plan B ($4\,\%$ d'une consommation inférieure à $375\ \mathrm{MWh}$) est plus petite que $15\ \mathrm{MWh}$ : exact.
5. **Baisse du plan B** : $19{,}2\ \mathrm{MWh}$ ($4\,\%$ de $480$) seulement la première année ; la deuxième, $b_1 - b_2 = 18{,}432\ \mathrm{MWh}$ : faux.

::: resultat
Sont exactes : les deux suites sont strictement décroissantes ; le plan B est meilleur en $2026$ et $2027$ ; le plan A est meilleur à partir de $2039$.
:::

::: attention Erreur fréquente
Généraliser une comparaison faite sur les premières années. Une baisse à taux constant est forte au début puis de plus en plus faible : une baisse constante finit toujours par la dépasser.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Somme de termes arithmétiques",
            "partie": "Suites arithmétiques",
            "enonce": r"Avec le plan A, quelle serait la consommation totale du lycée sur les dix années de $2025$ à $2034$ incluses ? Donner la réponse en $\mathrm{MWh}$.",
            "nature": "nombre",
            "reponses": ["4125"],
            "placeholder": "en MWh",
            "tolerance": 0,
            "acceptees": ["4125", "4 125", "4125,0"],
            "refusees": ["4455", "3795", "8250", "4800"],
            "explication": r"""1. **Termes concernés** : de $2025$ à $2034$, ce sont $a_0$, $a_1$, …, $a_9$, soit $10$ termes.
2. **Dernier terme** : $a_9 = 480 - 15 \times 9 = 345$.
3. **Formule** : $S = N \times \dfrac{a + b}{2} = 10 \times \dfrac{480 + 345}{2} = 10 \times 412{,}5$.
4. **Calcul** : $S = 4\,125\ \mathrm{MWh}$.

::: resultat
$a_0 + a_1 + \cdots + a_9 = 4\,125\ \mathrm{MWh}$.
:::

::: attention Erreur fréquente
Se tromper dans le nombre de termes : de $a_0$ à $a_9$, il y en a $9 - 0 + 1 = 10$. En allant jusqu'en $2035$ ($11$ termes), on trouverait $4\,455$.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Somme de termes géométriques",
            "partie": "Suites géométriques",
            "enonce": r"Avec le plan B, quelle serait la consommation totale sur ces mêmes dix années ? Arrondir au $\mathrm{MWh}$.",
            "nature": "nombre",
            "reponses": ["4022.01"],
            "placeholder": "en MWh",
            "tolerance": 0.5,
            "acceptees": ["4022", "4 022", "4022,0"],
            "refusees": ["3690", "4341", "4125", "103"],
            "explication": r"""1. **Termes** : $b_0 + b_1 + \cdots + b_9$, soit $10$ termes d'une suite géométrique de raison $q = 0{,}96$.
2. **Formule** : $b_0 + \cdots + b_9 = b_0 \times \dfrac{1 - q^{10}}{1 - q} = 480 \times \dfrac{1 - 0{,}96^{10}}{1 - 0{,}96}$.
3. **Calcul** : $\dfrac{1 - 0{,}664\,8}{0{,}04} \approx 8{,}379$, donc la somme vaut environ $480 \times 8{,}379 \approx 4\,022\ \mathrm{MWh}$.
4. **Comparaison** : sur ces dix années, le plan B consomme environ $4\,125 - 4\,022 = 103\ \mathrm{MWh}$ de moins que le plan A.

::: resultat
Environ $4\,022\ \mathrm{MWh}$ : sur ces dix années, le plan B est le plus économe.
:::

::: attention Erreur fréquente
Mettre l'exposant $9$ (rang du dernier terme) au lieu de $10$ (nombre de termes) : on trouverait environ $3\,690\ \mathrm{MWh}$. La formule $\dfrac{1 - q^{n+1}}{1 - q}$ porte sur $n + 1$ termes.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Algorithme de seuil",
            "partie": "Comportement quand $n$ devient grand",
            "enonce": r"""Le lycée veut savoir en quelle année le plan B fera passer sa consommation sous $300\ \mathrm{MWh}$. Qu'affiche le programme suivant ?

```python
b = 480
annee = 2025
while b >= 300:
    b = 0.96 * b
    annee = annee + 1
print(annee)
```""",
            "choix": [
                r"$2036$",
                r"$2037$",
                r"$2038$",
                r"$12$",
            ],
            "bonne": 1,
            "explication": r"""1. **Rôle du programme** : tant que la consommation est d'au moins $300\ \mathrm{MWh}$, on passe à l'année suivante en multipliant `b` par $0{,}96$.
2. **Valeurs utiles** : $b_{11} = 480 \times 0{,}96^{11} \approx 306{,}4 \ge 300$, puis $b_{12} \approx 294{,}1 \lt 300$.
3. **Arrêt** : la boucle s'arrête après $12$ passages, avec `annee` égal à $2025 + 12 = 2037$.
4. **Interprétation** : avec le plan B, la consommation passe sous $300\ \mathrm{MWh}$ en $2037$.

::: resultat
Le programme affiche $2037$.
:::

::: attention Erreur fréquente
Répondre $12$ (le rang) au lieu de l'année, ou $2036$ (dernière année au-dessus du seuil). La variable `annee` part de $2025$ et augmente de $1$ à chaque passage dans la boucle.
:::""",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Comportement à long terme",
            "partie": "Comportement quand $n$ devient grand",
            "enonce": r"Affirmation : si l'on prolongeait les deux plans, le plan A conduirait à une consommation nulle en $2057$, puis négative, ce qui est impossible ; le plan B donnerait des consommations toujours positives, qui se rapprochent de $0$.",
            "reponse": True,
            "explication": r"""1. **Plan A** : $a_n = 0 \iff 480 - 15n = 0 \iff n = 32$, soit l'année $2025 + 32 = 2057$. Ensuite $a_{33} = -15$ : une consommation négative n'a pas de sens, le modèle n'est plus valable.
2. **Plan B** : $b_n = 480 \times 0{,}96^n$ est un produit de nombres positifs, donc toujours strictement positif.
3. **Comportement** : $0 \lt 0{,}96 \lt 1$, donc $0{,}96^n$ se rapproche de $0$, et $b_n$ aussi (figure).
4. **Bilan** : une baisse constante finit par rendre le modèle absurde ; une baisse à taux constant ne fait jamais tomber la consommation à $0$.

::: resultat
Vrai : $a_{32} = 0$ (en $2057$), puis $a_n \lt 0$ ; $b_n \gt 0$ pour tout $n$ et se rapproche de $0$.
:::

::: attention Erreur fréquente
Penser qu'une suite décroissante finit toujours par devenir négative, ou qu'elle « atteint » $0$ : $(b_n)$ décroît et se rapproche de $0$ sans jamais l'atteindre.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
