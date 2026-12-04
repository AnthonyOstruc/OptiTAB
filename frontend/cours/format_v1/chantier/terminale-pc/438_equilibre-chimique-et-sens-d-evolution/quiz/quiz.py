# -*- coding: utf-8 -*-
"""Quiz du chapitre « Équilibre chimique et sens d'évolution » (physique-chimie Terminale, notion 438).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections du cours (cours_439.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 438,
    "titre": "Équilibre chimique et sens d'évolution",
    "parties": [
        "Transformations totales et non totales",
        "L'équilibre dynamique",
        "Quotient de réaction et constante d'équilibre",
        "Critère d'évolution spontanée",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : non totale, équilibre dynamique
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Taux d'avancement final",
        "partie": "Transformations totales et non totales",
        "enonce": r"Un taux d'avancement final $\tau = 1$ signifie que la transformation est :",
        "choix": [r"totale", r"non totale", r"à l'équilibre, les deux réactions ayant la même vitesse", r"impossible"],
        "bonne": 0,
        "explication": r"""$\tau = \dfrac{x_\mathrm{f}}{x_{\max}} = 1$ : l'avancement final atteint l'avancement maximal, le réactif limitant a entièrement disparu.

::: resultat
La transformation est totale.
:::

::: attention Erreur fréquente
Confondre $\tau$ et $K$ : une constante d'équilibre peut valoir bien plus que $1$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "État final d'une transformation non totale",
        "partie": "Transformations totales et non totales",
        "enonce": r"Dans l'état final d'une transformation non totale, tous les réactifs et tous les produits coexistent.",
        "reponse": True,
        "explication": r"""Aucun réactif n'a disparu : on ajoute un peu d'un réactif et le système évolue de nouveau, preuve que l'autre réactif était encore là.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Taux d'avancement par le pH",
        "partie": "Transformations totales et non totales",
        "enonce": r"Une solution d'acide fluorhydrique $\ce{HF}$ de concentration apportée $c = 1{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ a un pH de $2{,}64$. Pour $\ce{HF + H2O <=> F- + H3O+}$, calculer le taux d'avancement final $\tau$.",
        "nature": "nombre",
        "reponses": ["0.229"],
        "placeholder": "un nombre",
        "tolerance": 0.003,
        "acceptees": ["0,229", "0,23", "10^(-2,64)/0,01"],
        "refusees": ["2,64", "0,0229", "1", "0,77"],
        "explication": r"""$[\ce{H3O+}]_\mathrm{f} = 10^{-2{,}64} \approx 2{,}29 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$ ; l'acide est limitant, $x_{\max}$ correspond à $c$ :

$$\tau = \frac{[\ce{H3O+}]_\mathrm{f}}{c} = \frac{2{,}29 \times 10^{-3}}{1{,}0 \times 10^{-2}}$$

::: resultat
$\tau \approx 0{,}23$ : seulement $23\ \%$ de l'acide a réagi, la transformation est non totale.
:::

::: attention Erreur fréquente
Prendre $[\ce{H3O+}] = 10^{2{,}64}$ : le pH est l'opposé du logarithme, $[\ce{H3O+}] = 10^{-\mathrm{pH}}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Équilibre dynamique",
        "partie": "L'équilibre dynamique",
        "enonce": r"La figure montre les vitesses des réactions directe ($v_1$) et inverse ($v_2$) d'une transformation non totale. À partir de $t \approx 17\ \mathrm{s}$ :",
        "figure": "a4_enonce",
        "choix": [
            r"la composition n'évolue plus, mais les deux réactions continuent",
            r"les deux réactions s'arrêtent",
            r"seule la réaction inverse continue",
            r"la réaction directe devient plus rapide que la réaction inverse",
        ],
        "bonne": 0,
        "explication": r"""$v_1 = v_2$ : chaque seconde, la réaction directe forme autant de produit que la réaction inverse en détruit. La composition est constante à l'échelle macroscopique, mais les deux réactions se poursuivent à l'échelle microscopique.

::: resultat
Équilibre dynamique : composition constante, réactions continues.
:::

::: attention Erreur fréquente
Croire que « plus rien ne se passe » : un traceur radioactif montre que les échanges continuent.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Non totale et équilibre",
        "partie": "L'équilibre dynamique",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Dans l'état d'équilibre, les vitesses des réactions directe et inverse sont égales.",
            r"Dans l'état d'équilibre, plus aucune réaction n'a lieu à l'échelle microscopique.",
            r"Si un ajout de réactif fait de nouveau évoluer un système qui n'évoluait plus, la transformation n'était pas totale.",
            r"Si $\tau = 0{,}23$, il reste $77\ \%$ du réactif limitant dans l'état final.",
            r"Une transformation non totale s'écrit avec une simple flèche $\to$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Définition de l'équilibre dynamique.
- Faux : les deux réactions continuent, à la même vitesse.
- L'autre réactif était encore présent.
- $1 - 0{,}23 = 0{,}77$.
- Faux : on utilise le symbole $\rightleftharpoons$.

::: resultat
Vraies : les vitesses égales, l'ajout qui relance l'évolution, et les $77\ \%$ restants.
:::""",
    },

    # ================================================================ quiz 2 : quotient de réaction, constante d'équilibre
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un quotient de réaction",
        "partie": "Quotient de réaction et constante d'équilibre",
        "enonce": r"Pour la réaction $\ce{Cu^2+ + Fe(s) <=> Cu(s) + Fe^2+}$, le quotient de réaction s'écrit :",
        "choix": [
            r"$Q_\mathrm{r} = \dfrac{[\ce{Fe^2+}]}{[\ce{Cu^2+}]}$",
            r"$Q_\mathrm{r} = \dfrac{[\ce{Cu}]\,[\ce{Fe^2+}]}{[\ce{Cu^2+}]\,[\ce{Fe}]}$",
            r"$Q_\mathrm{r} = \dfrac{[\ce{Cu^2+}]}{[\ce{Fe^2+}]}$",
            r"$Q_\mathrm{r} = [\ce{Fe^2+}] - [\ce{Cu^2+}]$",
        ],
        "bonne": 0,
        "explication": r"""Produits dissous au numérateur, réactifs dissous au dénominateur ; les solides n'apparaissent pas.

::: resultat
$Q_\mathrm{r} = \dfrac{[\ce{Fe^2+}]}{[\ce{Cu^2+}]}$.
:::

::: attention Erreur fréquente
Écrire les solides dans $Q_\mathrm{r}$ : seules les espèces dissoutes y figurent.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Constante d'équilibre",
        "partie": "Quotient de réaction et constante d'équilibre",
        "enonce": r"La constante d'équilibre $K$ dépend de la composition initiale du système.",
        "reponse": False,
        "explication": r"""$K$ ne dépend que de la réaction et de la température. Le taux d'avancement final, lui, dépend de l'état initial.

::: resultat
Faux.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Constante de la réaction inverse",
        "partie": "Quotient de réaction et constante d'équilibre",
        "enonce": r"Une réaction a pour constante d'équilibre $K = 4{,}0 \times 10^{-4}$. Quelle est la constante $K'$ de la réaction écrite dans l'autre sens ?",
        "nature": "nombre",
        "reponses": ["2500"],
        "placeholder": "un nombre",
        "tolerance": 5,
        "acceptees": ["2500", "2,5*10^3", "1/(4*10^(-4))"],
        "refusees": ["-0,0004", "0,0004", "4000", "250"],
        "explication": r"""Écrire la réaction dans l'autre sens échange numérateur et dénominateur de $Q_\mathrm{r}$ :

$$K' = \frac{1}{K} = \frac{1}{4{,}0 \times 10^{-4}}$$

::: resultat
$K' = 2{,}5 \times 10^{3}$.
:::

::: attention Erreur fréquente
Prendre l'opposé ($-K$) : c'est l'**inverse** de $K$.
:::""",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quotients de réaction",
        "partie": "Quotient de réaction et constante d'équilibre",
        "enonce": r"Associer chaque réaction à son quotient de réaction.",
        "gauche": [
            r"$\ce{NH3 + H2O <=> NH4+ + HO-}$",
            r"$\ce{Ag+ + Cl- <=> AgCl(s)}$",
            r"$\ce{2 Fe^3+ + Sn^2+ <=> 2 Fe^2+ + Sn^4+}$",
            r"$\ce{HCOOH + H2O <=> HCOO- + H3O+}$",
        ],
        "droite": [
            r"$\dfrac{[\ce{NH4+}]\,[\ce{HO-}]}{[\ce{NH3}]}$",
            r"$\dfrac{1}{[\ce{Ag+}]\,[\ce{Cl-}]}$",
            r"$\dfrac{[\ce{Fe^2+}]^2\,[\ce{Sn^4+}]}{[\ce{Fe^3+}]^2\,[\ce{Sn^2+}]}$",
            r"$\dfrac{[\ce{HCOO-}]\,[\ce{H3O+}]}{[\ce{HCOOH}]}$",
        ],
        "explication": r"""Règles : produits au numérateur, réactifs au dénominateur, nombres stœchiométriques en exposants ; ni l'eau solvant ni les solides.

::: resultat
Ammoniac ; chlorure d'argent ($1$ au numérateur, le solide n'apparaît pas) ; ions du fer et de l'étain ; acide méthanoïque.
:::

::: attention Erreur fréquente
Oublier les exposants $2$ pour les ions du fer.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "K et taux d'avancement",
        "partie": "Quotient de réaction et constante d'équilibre",
        "enonce": r"Pour $\ce{HF + H2O <=> F- + H3O+}$, $K = 6{,}8 \times 10^{-4}$ à $25\ ^\circ\mathrm{C}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Diluer la solution augmente le taux d'avancement final.",
            r"La réaction inverse a pour constante $6{,}8 \times 10^{4}$.",
            r"Pour $c = 1{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$, $Q_\mathrm{r,éq}$ vaut encore $6{,}8 \times 10^{-4}$.",
            r"Une réaction de constante $K = 10^{7}$ peut être considérée comme totale.",
            r"Une réaction de constante $K = 10^{-6}$ est quasi totale.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $\tau \approx 0{,}23$ à $10^{-2}$, $\tau \approx 0{,}55$ à $10^{-3}\ \mathrm{mol\cdot L^{-1}}$ (figure).
- Faux : $K' = \dfrac{1}{6{,}8 \times 10^{-4}} \approx 1{,}5 \times 10^{3}$.
- $K$ ne dépend que de la température.
- $K \gt 10^{4}$ : réaction totale en pratique.
- Faux : $K \lt 10^{-4}$, la réaction est quasi inexistante.

::: resultat
Vraies : l'effet de la dilution, $K$ inchangée, et la réaction de constante $10^{7}$ totale.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : critère d'évolution spontanée
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Critère d'évolution",
        "partie": "Critère d'évolution spontanée",
        "enonce": r"Un système a un quotient de réaction initial $Q_\mathrm{r,i}$ inférieur à $K$. Il évolue :",
        "choix": [r"dans le sens direct", r"dans le sens inverse", r"il n'évolue pas", r"dans les deux sens, jusqu'à $Q_\mathrm{r} = 0$"],
        "bonne": 0,
        "explication": r"""Le système évolue pour que $Q_\mathrm{r}$ tende vers $K$. Dans le sens direct, les produits se forment : $Q_\mathrm{r}$ augmente jusqu'à $K$.

::: resultat
Sens direct.
:::

::: attention Erreur fréquente
Inverser le critère : $Q_\mathrm{r,i} \lt K$, c'est « pas assez de produits », donc on en forme.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter un produit",
        "partie": "Critère d'évolution spontanée",
        "enonce": r"Ajouter un produit à un système à l'équilibre le fait évoluer dans le sens direct.",
        "reponse": False,
        "explication": r"""L'ajout d'un produit augmente le numérateur : $Q_\mathrm{r} \gt K$, le système évolue dans le **sens inverse**.

::: resultat
Faux.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un quotient initial",
        "partie": "Critère d'évolution spontanée",
        "enonce": r"Pour $\ce{I2 + I- <=> I3-}$ ($K = 7{,}1 \times 10^{2}$ à $25\ ^\circ\mathrm{C}$), on prépare un mélange où $[\ce{I3-}] = 0{,}020$, $[\ce{I2}] = 1{,}0 \times 10^{-3}$ et $[\ce{I-}] = 0{,}010\ \mathrm{mol\cdot L^{-1}}$. Calculer $Q_\mathrm{r,i}$.",
        "nature": "nombre",
        "reponses": ["2000"],
        "placeholder": "un nombre",
        "tolerance": 20,
        "acceptees": ["2000", "2*10^3", "0,02/(0,001*0,01)"],
        "refusees": ["0,0005", "20", "200", "710"],
        "explication": r"""$$Q_\mathrm{r,i} = \frac{[\ce{I3-}]_\mathrm{i}}{[\ce{I2}]_\mathrm{i}\,[\ce{I-}]_\mathrm{i}} = \frac{0{,}020}{1{,}0 \times 10^{-3} \times 0{,}010}$$

::: resultat
$Q_\mathrm{r,i} = 2{,}0 \times 10^{3} \gt K$ : le système évolue dans le sens inverse.
:::

::: attention Erreur fréquente
Écrire le quotient à l'envers ($5 \times 10^{-4}$) et conclure au mauvais sens.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Prévoir le sens d'évolution",
        "partie": "Critère d'évolution spontanée",
        "enonce": r"Remettre dans l'ordre la méthode qui prévoit le sens d'évolution spontanée d'un système.",
        "etapes": [
            r"Écrire l'expression du quotient de réaction $Q_\mathrm{r}$",
            r"Calculer $Q_\mathrm{r,i}$ avec les concentrations de l'état initial",
            r"Comparer $Q_\mathrm{r,i}$ à la constante d'équilibre $K$",
            r"Conclure : sens direct si $Q_\mathrm{r,i} \lt K$, sens inverse si $Q_\mathrm{r,i} \gt K$",
        ],
        "explication": r"""On ne peut calculer $Q_\mathrm{r,i}$ qu'après avoir écrit son expression, et conclure qu'après la comparaison.

::: resultat
Expression, calcul, comparaison, conclusion.
:::

::: attention Erreur fréquente
Utiliser les concentrations à l'équilibre au lieu de celles de l'état initial.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Perturber un équilibre",
        "partie": "Critère d'évolution spontanée",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Éliminer un produit (par distillation) fait évoluer le système dans le sens direct.",
            r"Changer la température modifie la valeur de $K$.",
            r"Diluer une solution ne modifie jamais $Q_\mathrm{r}$.",
            r"Un système dont $Q_\mathrm{r,i} = K$ n'évolue pas.",
            r"Dans le sens direct, $Q_\mathrm{r}$ diminue.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Le numérateur diminue : $Q_\mathrm{r} \lt K$, sens direct.
- $K$ dépend de la température.
- Faux : les concentrations changent, donc $Q_\mathrm{r}$ aussi (sauf cas particulier).
- Il est déjà à l'équilibre.
- Faux : les produits se forment, $Q_\mathrm{r}$ augmente vers $K$.

::: resultat
Vraies : l'élimination d'un produit, l'effet de la température, et $Q_\mathrm{r,i} = K$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice438", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Non totale et équilibre dynamique",
        "intro": "Taux d'avancement final, coexistence des espèces, vitesses des réactions opposées.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Quotient de réaction et constante",
        "intro": "Écrire un quotient de réaction, constante d'équilibre, réaction inverse et dilution.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Sens d'évolution spontanée",
        "intro": "Comparer le quotient initial à la constante, perturber un équilibre.",
        "duree": 7,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
