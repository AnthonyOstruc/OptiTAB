# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Réactions d'oxydoréduction » (notion 480).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Cémentation : de la ferraille (fer) plongée dans une eau de mine contenant des ions cuivre(II) ;
Fe + Cu²⁺ → Fe²⁺ + Cu ; 2,0 L à 0,050 mol/L → n(Cu²⁺) = 0,10 mol → m(Fe) = 5,58 g au minimum, m(Cu) = 6,35 g ;
test à la soude : précipité vert (Fe²⁺) ; à l'air, O2 oxyde lentement Fe²⁺ en Fe³⁺.
Vérifications : verif_quiz.py.
"""

_OR = "Oxydants et réducteurs"
_EQ = "L’équation d’une réaction d’oxydoréduction"
_RE = "Reconnaître une oxydoréduction"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : récupérer le cuivre avec du fer",
    "intro": "Une épreuve en 8 questions : rôles des espèces, test d'identification, équation, quantités, masses et conclusions.",
    "duree": 30,
    "parties": [_OR, _EQ, _RE],
    "contexte": r"""Les eaux qui ruissellent dans certaines mines contiennent des ions cuivre(II) $\ce{Cu^2+}$. Pour récupérer ce cuivre, on y plonge de la **ferraille** : c'est la **cémentation**, un procédé utilisé depuis l'Antiquité.

Au laboratoire, on reproduit l'expérience avec $V = 2{,}0\ \mathrm{L}$ d'une solution bleue d'ions cuivre(II) de concentration $c = 0{,}050\ \mathrm{mol\cdot L^{-1}}$, dans laquelle on ajoute de la paille de fer en excès (figure).

- Après quelques heures, le fer est recouvert d'un dépôt rouge et la solution est devenue **vert pâle**.
- Avec la soude, un prélèvement de la solution finale donne un **précipité vert**.

Couples : $\ce{Cu^2+}/\ce{Cu}$ et $\ce{Fe^2+}/\ce{Fe}$. Données : $M(\ce{Fe}) = 55{,}8$ ; $M(\ce{Cu}) = 63{,}5\ \mathrm{g\cdot mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Rôle des ions cuivre(II)",
            "partie": _OR,
            "enonce": r"Dans cette transformation, les ions cuivre(II) $\ce{Cu^2+}$ :",
            "choix": [
                "captent des électrons : ce sont les oxydants",
                "cèdent des électrons : ce sont les réducteurs",
                "captent des électrons : ce sont les réducteurs",
                "ne participent pas à la réaction",
            ],
            "bonne": 0,
            "explication": r"""1. **Observation** : un dépôt rouge de cuivre métallique apparaît : les ions $\ce{Cu^2+}$ deviennent des atomes $\ce{Cu}$.
2. **Électrons** : $\ce{Cu^2+ + 2 e- = Cu}$ : chaque ion capte deux électrons (figure).
3. **Rôle** : une espèce qui capte des électrons est un oxydant ; elle est réduite.

::: resultat
Les ions cuivre(II) captent des électrons : ce sont les **oxydants**.
:::

::: attention Erreur fréquente
Penser que le cuivre « apparaît » sans échange : le dépôt de métal vient des ions, qui ont gagné les électrons cédés par le fer.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Interpréter le test",
            "partie": _RE,
            "enonce": r"Le précipité vert obtenu avec la soude montre que la solution finale contient :",
            "choix": [r"des ions fer(II) $\ce{Fe^2+}$", r"des ions fer(III) $\ce{Fe^3+}$", r"des ions cuivre(II) $\ce{Cu^2+}$", r"du cuivre métallique $\ce{Cu}$"],
            "bonne": 0,
            "explication": r"""1. **Test** : avec la soude, les ions fer(II) donnent un précipité vert (les ions fer(III) un précipité rouille, les ions cuivre(II) un précipité bleu).
2. **Origine** : ces ions viennent du fer, qui a cédé des électrons : $\ce{Fe = Fe^2+ + 2 e-}$ (figure).
3. **Couleur de la solution** : le vert pâle est celui des ions fer(II) ; le bleu des ions cuivre(II) a disparu.

::: resultat
La solution contient des ions **fer(II)** $\ce{Fe^2+}$, formés par oxydation du fer.
:::

::: attention Erreur fréquente
Conclure à des ions fer(III) : ils donneraient un précipité **rouille** ; le vert signe les ions fer(II).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'équation de la réaction",
            "partie": _EQ,
            "enonce": r"L'équation de la réaction est :",
            "choix": [
                r"$\ce{Fe + Cu^2+ -> Fe^2+ + Cu}$",
                r"$\ce{Fe + Cu^2+ + 2 e- -> Fe^2+ + Cu}$",
                r"$\ce{2 Fe + 3 Cu^2+ -> 2 Fe^3+ + 3 Cu}$",
                r"$\ce{Fe^2+ + Cu -> Fe + Cu^2+}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Demi-équations** : réduction $\ce{Cu^2+ + 2 e- = Cu}$ ; oxydation $\ce{Fe = Fe^2+ + 2 e-}$.
2. **Électrons** : deux de chaque côté, il n'y a rien à multiplier ; on additionne et les électrons disparaissent (figure).
3. **Vérification** : un fer et un cuivre de chaque côté ; charge $+2$ de chaque côté.

::: resultat
$\ce{Fe + Cu^2+ -> Fe^2+ + Cu}$.
:::

::: attention Erreur fréquente
Écrire des ions fer(III) alors que le test montre des ions fer(II), ou laisser des électrons dans l'équation : l'équation doit décrire **ce qui est observé**, sans électron.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Quantité d'ions cuivre(II)",
            "partie": _EQ,
            "enonce": r"Calculer la quantité de matière d'ions cuivre(II) contenue dans la solution de départ.",
            "nature": "nombre",
            "reponses": ["0,1"],
            "placeholder": "quantité",
            "unite": "mol",
            "tolerance": 0.0005,
            "acceptees": ["0,1", "0,10", "0,05*2"],
            "refusees": ["0,025", "40", "0,05", "1"],
            "explication": r"""1. **Relation** : $n = c \times V$.
2. **Calcul** : $n(\ce{Cu^2+}) = 0{,}050 \times 2{,}0 = 0{,}10\ \mathrm{mol}$ (figure).
3. **Unités** : $c$ en $\mathrm{mol\cdot L^{-1}}$ et $V$ en litres donnent $n$ en moles.

::: resultat
$n(\ce{Cu^2+}) = 0{,}10\ \mathrm{mol}$.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier ($\dfrac{0{,}050}{2{,}0} = 0{,}025$) : une concentration est une quantité **par litre** ; pour $2{,}0$ litres, on multiplie.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse de fer minimale",
            "partie": _EQ,
            "enonce": r"Quelle masse minimale de fer faut-il pour réduire **tous** les ions cuivre(II) ?",
            "nature": "nombre",
            "reponses": ["5,58"],
            "placeholder": "masse",
            "unite": "g",
            "tolerance": 0.03,
            "acceptees": ["5,58", "5,6", "0,1*55,8"],
            "refusees": ["6,35", "2,79", "11,2", "558"],
            "explication": r"""1. **Coefficients** : l'équation donne $1$ atome de fer pour $1$ ion cuivre(II) : $n(\ce{Fe}) = n(\ce{Cu^2+}) = 0{,}10\ \mathrm{mol}$ (figure).
2. **Masse** : $m = n \times M = 0{,}10 \times 55{,}8 = 5{,}58\ \mathrm{g}$, soit environ $5{,}6\ \mathrm{g}$.
3. **En pratique** : on met le fer en excès pour être sûr que tous les ions cuivre(II) réagissent.

::: resultat
$m(\ce{Fe}) = 5{,}58\ \mathrm{g}$ au minimum.
:::

::: attention Erreur fréquente
Utiliser la masse molaire du cuivre ($6{,}35\ \mathrm{g}$) : on calcule une masse de **fer**, avec $M(\ce{Fe}) = 55{,}8\ \mathrm{g\cdot mol^{-1}}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Masse de cuivre récupérée",
            "partie": _EQ,
            "enonce": r"Quelle masse de cuivre récupère-t-on au maximum ?",
            "choix": [r"$6{,}35\ \mathrm{g}$", r"$3{,}18\ \mathrm{g}$", r"$12{,}7\ \mathrm{g}$", r"$5{,}58\ \mathrm{g}$"],
            "bonne": 0,
            "explication": r"""1. **Coefficients** : $1$ atome de cuivre formé par ion cuivre(II) réduit : $n(\ce{Cu}) = 0{,}10\ \mathrm{mol}$.
2. **Masse** : $m = 0{,}10 \times 63{,}5 = 6{,}35\ \mathrm{g}$ (figure).
3. **Bilan** : avec $5{,}58\ \mathrm{g}$ de fer, on récupère $6{,}35\ \mathrm{g}$ de cuivre, un métal plus précieux.

::: resultat
$m(\ce{Cu}) = 6{,}35\ \mathrm{g}$ au maximum.
:::

::: attention Erreur fréquente
Diviser ou multiplier par $2$ à cause des « deux électrons » ($3{,}18$ ou $12{,}7\ \mathrm{g}$) : les électrons ne comptent plus ; seuls les coefficients de l'équation, ici $1$ et $1$, donnent les proportions.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Lire la couleur de la solution",
            "partie": _RE,
            "enonce": r"Le passage de la solution du bleu au vert pâle suffit à montrer que des ions cuivre(II) ont été consommés et que des ions fer(II) se sont formés.",
            "reponse": True,
            "explication": r"""1. **Bleu** : c'est la couleur des ions cuivre(II) ; sa disparition montre qu'ils ont été consommés.
2. **Vert pâle** : c'est la couleur des ions fer(II) en solution (figure).
3. **Confirmation** : le test à la soude (précipité vert) confirme la présence des ions fer(II).

::: resultat
Vrai : la couleur montre la disparition de $\ce{Cu^2+}$ et l'apparition de $\ce{Fe^2+}$ ; le test à la soude le confirme.
:::

::: attention Erreur fréquente
Oublier le dépôt rouge : il montre l'autre moitié de la réaction, la formation de cuivre métallique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan et prolongements",
            "partie": _EQ,
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                "Le fer est oxydé : chaque atome cède deux électrons",
                "Les électrons échangés apparaissent dans l'équation de la réaction",
                "Avec du zinc à la place du fer, on récupérerait aussi le cuivre",
                "Du cuivre plongé dans une solution d'ions fer(II) se couvrirait de fer",
                "Laissée à l'air, la solution finale jaunit : le dioxygène oxyde les ions fer(II) en ions fer(III)",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Fer** : $\ce{Fe = Fe^2+ + 2 e-}$ : perte de deux électrons, c'est une oxydation : juste.
2. **Électrons** : ceux que cède le fer sont tous captés par les ions cuivre(II) ; ils n'apparaissent pas : faux.
3. **Zinc** : métal réducteur, il réduit lui aussi les ions cuivre(II) : $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$ (figure) : juste.
4. **Sens inverse** : le cuivre ne réduit pas les ions fer(II) ; aucune réaction : faux.
5. **À l'air** : $\ce{4 Fe^2+ + O2 + 4 H+ -> 4 Fe^3+ + 2 H2O}$ : la solution jaunit lentement : juste.

::: resultat
Justes : le fer cède deux électrons ; le zinc récupérerait aussi le cuivre ; à l'air, les ions fer(II) s'oxydent en ions fer(III).
:::

::: attention Erreur fréquente
Croire qu'une réaction d'oxydoréduction peut se faire dans les deux sens : le fer réduit les ions cuivre(II), mais le cuivre ne réduit pas les ions fer(II).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
