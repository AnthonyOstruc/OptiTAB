# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Stratégies de synthèse organique » (notion 443) : l'arôme de jasmin.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Éthanoate de benzyle : 10,8 g d'alcool benzylique (0,100 mol, limitant) + 0,30 mol d'acide éthanoïque, H2SO4, reflux ;
11,4 g d'ester (M = 150) -> m_max = 15,0 g, η = 76 % ; économie d'atomes 150/168 ≈ 89 % ; CCM R_f(ester) ≈ 0,62.
Vérifications : verif_quiz.py (équation équilibrée, calculs refaits, programme Python exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'arôme de jasmin",
    "intro": "Une épreuve type bac en 8 questions : catalyseur, reflux, réactif limitant, rendement, contrôle par CCM, programme Python et chimie verte.",
    "duree": 25,
    "parties": [
        "Optimiser la vitesse de formation d’un produit",
        "Optimiser le rendement",
        "Synthèses écoresponsables",
    ],
    "contexte": r"""L'éthanoate de benzyle, à l'odeur de jasmin, est utilisé en parfumerie. On le prépare par estérification :
$$\ce{CH3COOH + C6H5CH2OH}$$
$$\ce{<=> CH3COOCH2C6H5 + H2O}$$
Dans le ballon (figure) : $10{,}8\ \mathrm{g}$ d'alcool benzylique, $0{,}30\ \mathrm{mol}$ d'acide éthanoïque et quelques gouttes d'acide sulfurique ; chauffage à reflux pendant $1\ \mathrm{h}$. Après traitement, on obtient $11{,}4\ \mathrm{g}$ d'ester.

Données, en $\mathrm{g\cdot mol^{-1}}$ : acide éthanoïque $60{,}0$ ; alcool benzylique $108{,}0$ ; éthanoate de benzyle $150{,}0$ ; eau $18{,}0$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Rôle de l'acide sulfurique",
            "partie": "Optimiser la vitesse de formation d’un produit",
            "enonce": r"Quel est le rôle de l'acide sulfurique ?",
            "choix": [
                r"Catalyseur : il accélère l'estérification sans être consommé",
                r"Réactif : il apporte les atomes de l'ester",
                r"Il augmente le rendement final",
                r"Il retire l'eau formée",
            ],
            "bonne": 0,
            "explication": r"""Il n'apparaît pas dans l'équation : c'est un catalyseur, qui fait atteindre l'équilibre plus vite sans le déplacer.

::: resultat
Catalyseur.
:::

::: attention Erreur fréquente
Lui attribuer une hausse du rendement : un catalyseur agit sur la vitesse, pas sur l'état final.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Chauffage à reflux",
            "partie": "Optimiser la vitesse de formation d’un produit",
            "enonce": r"Le chauffage à reflux permet de chauffer longtemps à ébullition sans perdre de matière.",
            "reponse": True,
            "explication": r"""Les vapeurs se condensent dans le réfrigérant et retombent dans le ballon.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Réactif limitant",
            "partie": "Optimiser le rendement",
            "enonce": r"Quel est le réactif limitant ?",
            "choix": [
                r"l'alcool benzylique ($0{,}100\ \mathrm{mol}$)",
                r"l'acide éthanoïque ($0{,}30\ \mathrm{mol}$)",
                r"aucun : le mélange est stœchiométrique",
                r"l'acide sulfurique",
            ],
            "bonne": 0,
            "explication": r"""$n(\text{alcool}) = \dfrac{10{,}8}{108{,}0} = 0{,}100\ \mathrm{mol}$. Les réactifs réagissent mole à mole et $0{,}100 < 0{,}30$.

::: resultat
L'alcool benzylique.
:::

::: attention Erreur fréquente
Comparer des masses ($10{,}8\ \mathrm{g}$ et $18\ \mathrm{g}$) au lieu des quantités de matière, ou oublier les nombres stœchiométriques.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse maximale",
            "partie": "Optimiser le rendement",
            "enonce": r"Calculer la masse maximale d'ester que l'on peut obtenir, en grammes.",
            "nature": "nombre",
            "reponses": ["15"],
            "placeholder": "un nombre",
            "tolerance": 0.1,
            "acceptees": ["15,0", "0,1*150"],
            "refusees": ["45", "10,8", "1,5", "16,8"],
            "explication": r"""Une transformation totale consommerait tout l'alcool : $n_{\max} = 0{,}100\ \mathrm{mol}$.
$$m_{\max} = 0{,}100 \times 150{,}0$$

::: resultat
$m_{\max} = 15{,}0\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Partir de l'acide, en excès ($45\ \mathrm{g}$) : la quantité maximale se calcule avec le réactif limitant.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Rendement",
            "partie": "Optimiser le rendement",
            "enonce": r"Calculer le rendement de la synthèse, en pourcentage.",
            "nature": "nombre",
            "reponses": ["76"],
            "placeholder": "un pourcentage",
            "tolerance": 0.6,
            "acceptees": ["76,0", "11,4/15*100"],
            "refusees": ["25", "0,76", "100", "24"],
            "explication": r"""$$\eta = \dfrac{m_{\text{obtenue}}}{m_{\max}} = \dfrac{11{,}4}{15{,}0}$$

::: resultat
$\eta = 0{,}76$, soit $76\ \%$.
:::

::: attention Erreur fréquente
Donner $0{,}76$ alors qu'on demande un pourcentage, ou diviser par $45\ \mathrm{g}$ ($25\ \%$).
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Contrôle de pureté",
            "partie": "Optimiser le rendement",
            "enonce": r"On contrôle le produit par CCM (figure) : le front de l'éluant est à $6{,}0\ \mathrm{cm}$ de la ligne de dépôt et la tache de l'ester pur à $3{,}7\ \mathrm{cm}$. Cocher les affirmations **vraies**.",
            "figure": "x6_enonce",
            "choix": [
                r"Le produit brut P1 contient encore de l'alcool benzylique.",
                r"Le produit purifié P2 contient encore de l'alcool benzylique.",
                r"Le rapport frontal de l'ester vaut environ $0{,}62$.",
                r"L'alcool benzylique et l'ester ont le même rapport frontal.",
                r"P2 ne donne qu'une tache, à la hauteur de E : le traitement a éliminé l'alcool.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- P1 a une tache à la hauteur de B.
- Faux : P2 n'a pas de tache à la hauteur de B.
- $R_f = \dfrac{3{,}7}{6{,}0} \approx 0{,}62$.
- Faux : leurs taches sont à des hauteurs différentes.
- Une seule tache, celle de l'ester.

::: resultat
Vraies : alcool dans P1, $R_f \approx 0{,}62$, P2 pur.
:::

::: attention Erreur fréquente
Conclure à la pureté parce que P1 contient la tache de l'ester : un produit pur ne donne **qu'une** tache.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Programme Python",
            "partie": "Synthèses écoresponsables",
            "enonce": r"""Qu'affiche le programme suivant ?

```python
M = {"acide": 60.0, "alcool": 108.0, "ester": 150.0}
EA = M["ester"] / (M["acide"] + M["alcool"])
n_max = min(10.8 / M["alcool"], 0.30)
eta = 11.4 / (n_max * M["ester"])
print(round(EA, 2), round(eta, 2))
```""",
            "choix": [r"`0.89 0.76`", r"`0.89 0.25`", r"`1.12 0.76`", r"`0.76 0.89`"],
            "bonne": 0,
            "explication": r"""`EA` vaut $\dfrac{150{,}0}{168{,}0} \approx 0{,}89$. `min` choisit le réactif limitant : `n_max` vaut $0{,}100$ et `eta` $\dfrac{11{,}4}{15{,}0} = 0{,}76$. Le programme affiche d'abord `EA`, puis `eta`.

::: resultat
Le programme affiche `0.89 0.76`.
:::

::: attention Erreur fréquente
Penser que `min` prend la plus grande valeur : avec `max`, on obtiendrait `0.89 0.25`.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Améliorer la synthèse",
            "partie": "Synthèses écoresponsables",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Éliminer l'eau au fur et à mesure (montage de Dean-Stark) augmenterait le rendement.",
                r"Doubler la quantité d'acide sulfurique augmenterait le rendement final.",
                r"L'économie d'atomes vaut environ $89\ \%$ ; l'eau est le seul sous-produit.",
                r"Un rendement de $76\ \%$ signifie que $24\ \%$ de la masse des réactifs devient de l'eau.",
                r"Remplacer cette estérification par une voie en trois étapes augmenterait le rendement global.",
            ],
            "bonnes": [0, 2],
            "explication": r"""- Retirer un produit maintient $Q_{\mathrm{r}} < K$ : l'estérification se poursuit.
- Faux : un catalyseur ne change pas l'état final.
- $\mathrm{EA} = \dfrac{150{,}0}{60{,}0 + 108{,}0} \approx 0{,}89$.
- Faux : rendement et économie d'atomes sont deux grandeurs différentes.
- Faux : avec trois étapes, les rendements se multiplient ; une voie courte est préférable.

::: resultat
Vraies : le montage de Dean-Stark et l'économie d'atomes de $89\ \%$.
:::

::: attention Erreur fréquente
Confondre rendement (produit obtenu / produit attendu) et économie d'atomes (masse du produit / masse des réactifs).
:::""",
        },
    ],
}
