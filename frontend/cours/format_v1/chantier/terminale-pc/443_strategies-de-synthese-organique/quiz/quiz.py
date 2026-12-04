# -*- coding: utf-8 -*-
"""Quiz du chapitre « Stratégies de synthèse organique » (physique-chimie Terminale, notion 443).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (reflux, Dean-Stark, CCM, quantités, courbe du rendement, voies de synthèse).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_444.txt) ; données différentes du cours et des exercices
(propanoate de 2-méthylpropyle, 1-bromobutane, alcool doublé, éthanoate de benzyle pour l'épreuve).
"""

_CHAPITRE = {
    "notion": 443,
    "titre": "Stratégies de synthèse organique",
    "parties": [
        "Optimiser la vitesse de formation d’un produit",
        "Optimiser le rendement",
        "Les grandes catégories de réactions",
        "Stratégie de synthèse multi-étapes",
        "Synthèses écoresponsables",
    ],
}
_P = _CHAPITRE["parties"]

_PROTOCOLE = (r"Synthèse du propanoate de 2-méthylpropyle (arôme de rhum) : dans un ballon, on verse $22\ \mathrm{mL}$ d'acide "
              r"propanoïque pur ($0{,}300\ \mathrm{mol}$), $14\ \mathrm{mL}$ de 2-méthylpropan-1-ol pur ($0{,}150\ \mathrm{mol}$), "
              r"$1\ \mathrm{mL}$ d'acide sulfurique concentré et quelques grains de pierre ponce ; on chauffe à reflux "
              r"pendant $45\ \mathrm{min}$.")

_LISTE = [
    # ================================================================ quiz 1 : vitesse, rendement, traitement
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Chauffage à reflux",
        "partie": "Optimiser la vitesse de formation d’un produit",
        "enonce": r"Dans le montage de chauffage à reflux représenté, quel est le rôle du réfrigérant à eau ?",
        "figure": "a1_enonce",
        "choix": [
            r"Condenser les vapeurs, qui retombent dans le ballon",
            r"Refroidir le mélange pour ralentir la réaction",
            r"Retirer l'eau formée par la réaction",
            r"Augmenter le rendement final de la synthèse",
        ],
        "bonne": 0,
        "explication": r"""Le mélange bout : ses vapeurs montent dans le réfrigérant, s'y condensent au contact des parois froides et retombent dans le ballon. On peut chauffer longtemps, à la température d'ébullition, sans perdre de matière.

::: resultat
Il condense les vapeurs, qui retombent dans le ballon.
:::

::: attention Erreur fréquente
Croire que le réfrigérant refroidit le mélange : le ballon reste à ébullition, seules les vapeurs sont refroidies.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Catalyseur et rendement",
        "partie": "Optimiser le rendement",
        "enonce": r"Ajouter davantage de catalyseur augmente le rendement final d'une estérification.",
        "reponse": False,
        "explication": r"""Un catalyseur accélère la transformation : l'équilibre est atteint plus vite, mais il n'est pas déplacé. Le rendement final reste le même.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Leviers cinétiques d'un protocole",
        "partie": "Optimiser la vitesse de formation d’un produit",
        "enonce": _PROTOCOLE + r" Cocher les choix du protocole qui **accélèrent** la formation de l'ester.",
        "choix": [
            r"Le chauffage à reflux",
            r"L'acide sulfurique",
            r"L'emploi de réactifs purs, non dilués",
            r"La pierre ponce",
            r"Le réfrigérant, qui refroidit le mélange",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Une température élevée accélère la transformation.
- L'acide sulfurique est le catalyseur de l'estérification.
- Sans dilution, les concentrations sont maximales.
- Faux : la pierre ponce régularise l'ébullition (elle évite les projections), elle ne change pas la vitesse.
- Faux : le réfrigérant condense les vapeurs ; le mélange reste à ébullition.

::: resultat
Le chauffage à reflux, l'acide sulfurique et les réactifs purs.
:::

::: attention Erreur fréquente
Penser que chaque ingrédient du protocole agit sur la vitesse : il faut se demander quel est le rôle de chacun.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calcul d'un rendement",
        "partie": "Optimiser le rendement",
        "enonce": r"Dans la synthèse précédente ($0{,}150\ \mathrm{mol}$ d'alcool, $0{,}300\ \mathrm{mol}$ d'acide, réaction mole à mole), on obtient $14{,}4\ \mathrm{g}$ d'ester, de masse molaire $M = 130\ \mathrm{g\cdot mol^{-1}}$. Calculer le rendement, en pourcentage.",
        "nature": "nombre",
        "reponses": ["73.8"],
        "placeholder": "un pourcentage",
        "tolerance": 1,
        "acceptees": ["74", "73,8", "14,4/19,5*100"],
        "refusees": ["37", "0,74", "100", "50"],
        "explication": r"""Réactif limitant : l'alcool ($0{,}150 < 0{,}300$). Masse maximale d'ester :
$$m_{\max} = 0{,}150 \times 130 = 19{,}5\ \mathrm{g}$$
$$\eta = \dfrac{14{,}4}{19{,}5}$$

::: resultat
$\eta \approx 0{,}74$, soit $74\ \%$.
:::

::: attention Erreur fréquente
Calculer $m_{\max}$ avec l'acide, en excès ($39\ \mathrm{g}$, soit $37\ \%$) : c'est le réactif **limitant** qui fixe la quantité maximale de produit.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Isoler, purifier, identifier",
        "partie": "Optimiser le rendement",
        "enonce": r"Après le chauffage, remettre dans l'ordre les opérations qui permettent d'obtenir l'ester pur et de vérifier sa pureté.",
        "etapes": [
            r"Arrêter le chauffage et laisser refroidir le ballon",
            r"Verser le mélange dans une ampoule à décanter avec de l'eau ; garder la phase organique",
            r"Laver la phase organique avec une solution d'hydrogénocarbonate de sodium",
            r"Distiller la phase organique",
            r"Mesurer la température d'ébullition et réaliser une CCM",
        ],
        "explication": r"""On refroidit avant de manipuler ; la séparation isole la phase organique, que l'on lave (l'acide en excès passe dans l'eau sous forme d'ions), puis que l'on purifie par distillation. L'identification se fait sur le produit purifié.

::: resultat
Refroidir, séparer, laver, distiller, identifier.
:::

::: attention Erreur fréquente
Identifier le produit avant de le purifier : la CCM montrerait alors les impuretés, pas la qualité du produit final.
:::""",
        "figure_corrige": "a5_corrige",
    },

    # ================================================================ quiz 2 : équilibre, CCM, catégories
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Montage de Dean-Stark",
        "partie": "Optimiser le rendement",
        "enonce": r"Lors d'une estérification, le montage de Dean-Stark représenté retire du milieu, au fur et à mesure :",
        "figure": "b1_enonce",
        "choix": [
            r"l'eau formée",
            r"l'ester formé",
            r"le catalyseur",
            r"l'alcool en excès",
        ],
        "bonne": 0,
        "explication": r"""L'eau, plus dense que le cyclohexane et non miscible avec lui, tombe au fond du tube gradué et ne revient pas dans le ballon. Un produit est retiré : $Q_{\mathrm{r}}$ reste inférieur à $K$ et la transformation continue.

::: resultat
L'eau formée.
:::

::: attention Erreur fréquente
Penser que le montage retire l'ester : c'est l'eau, le liquide le plus dense, qui reste piégée dans le tube.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Excès de réactif",
        "partie": "Optimiser le rendement",
        "enonce": r"On ajoute de l'alcool à un mélange d'estérification à l'équilibre : $Q_{\mathrm{r}}$ devient inférieur à $K$ et de l'ester se forme.",
        "reponse": True,
        "explication": r"""$Q_{\mathrm{r}} = \dfrac{n_{\text{ester}}\,n_{\text{eau}}}{n_{\text{acide}}\,n_{\text{alcool}}}$ : augmenter $n_{\text{alcool}}$ diminue $Q_{\mathrm{r}}$. Le système évolue dans le sens direct jusqu'à ce que $Q_{\mathrm{r}}$ redevienne égal à $K$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Contrôle par CCM",
        "partie": "Optimiser le rendement",
        "enonce": r"On contrôle l'ester préparé au quiz précédent par CCM (figure). Le front de l'éluant est à $6{,}0\ \mathrm{cm}$ de la ligne de dépôt ; les taches de l'ester et de l'alcool sont à $3{,}3\ \mathrm{cm}$ et $1{,}8\ \mathrm{cm}$. Cocher les affirmations **vraies**.",
        "figure": "b3_enonce",
        "choix": [
            r"Le produit brut contient encore de l'alcool.",
            r"Le produit brut est pur.",
            r"Le rapport frontal de l'ester vaut $0{,}55$.",
            r"Le rapport frontal de l'alcool vaut $0{,}30$.",
            r"Plus une tache monte haut, plus le produit est pur.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- B donne une tache à la hauteur de A (l'alcool) : il en reste.
- Faux : un produit pur ne donne qu'une tache.
- $R_f = \dfrac{3{,}3}{6{,}0} = 0{,}55$.
- $R_f = \dfrac{1{,}8}{6{,}0} = 0{,}30$.
- Faux : la hauteur caractérise une espèce, pas sa pureté.

::: resultat
Vraies : il reste de l'alcool ; $R_f = 0{,}55$ pour l'ester et $0{,}30$ pour l'alcool.
:::

::: attention Erreur fréquente
Calculer $R_f$ avec la hauteur de la plaque au lieu de celle du front de l'éluant.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Catégories de réactions",
        "partie": "Les grandes catégories de réactions",
        "enonce": r"Associer chaque transformation à sa catégorie.",
        "gauche": [
            r"$\ce{CH3-CH2-CH2-I + HO-}$ $\ce{-> CH3-CH2-CH2-OH + I-}$",
            r"$\ce{CH2=CH-CH2-CH3 + HCl}$ $\ce{-> CH3-CHCl-CH2-CH3}$",
            r"$\ce{CH3-CH(OH)-CH2-CH3}$ $\ce{-> CH3-CH=CH-CH3 + H2O}$",
            r"$\ce{CH3-CH2-COOH + HO-}$ $\ce{-> CH3-CH2-COO- + H2O}$",
        ],
        "droite": [r"substitution", r"addition", r"élimination", r"acide-base"],
        "explication": r"""- L'iode est remplacé par un groupe $\ce{OH}$ : deux réactifs, deux produits, substitution.
- Deux réactifs, un seul produit, la double liaison s'ouvre : addition.
- Un réactif, deux produits dont l'un a une nouvelle double liaison : élimination.
- Un ion $\ce{H+}$ passe de l'acide à l'ion hydroxyde : acide-base.

::: resultat
Substitution, addition, élimination, acide-base.
:::

::: attention Erreur fréquente
Classer la dernière en substitution : seul un ion $\ce{H+}$ est transféré, c'est une réaction acide-base.
:::""",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Rendement avec un réactif en excès",
        "partie": "Optimiser le rendement",
        "enonce": r"Pour une estérification de constante $K = 4{,}0$, on mélange $1{,}0\ \mathrm{mol}$ d'acide et $2{,}0\ \mathrm{mol}$ d'alcool. L'avancement final $x$ (en mol) vérifie $\dfrac{x^2}{(1{,}0 - x)(2{,}0 - x)} = 4{,}0$. Calculer le rendement par rapport à l'acide, en pourcentage.",
        "nature": "nombre",
        "reponses": ["84.5"],
        "placeholder": "un pourcentage",
        "tolerance": 0.6,
        "acceptees": ["84,5", "85"],
        "refusees": ["67", "90", "100", "0,845"],
        "explication": r"""$x^2 = 4{,}0\,(2{,}0 - 3{,}0\,x + x^2)$, soit $3\,x^2 - 12\,x + 8{,}0 = 0$. La seule racine inférieure à $1{,}0$ est
$$x = \dfrac{12 - \sqrt{48}}{6} \approx 0{,}845\ \mathrm{mol}$$
L'acide est limitant : $\eta = \dfrac{0{,}845}{1{,}0}$.

::: resultat
$\eta \approx 84{,}5\ \%$, contre $67\ \%$ pour un mélange équimolaire.
:::

::: attention Erreur fréquente
Garder l'autre racine ($x \approx 3{,}2\ \mathrm{mol}$) : l'avancement ne peut pas dépasser la quantité d'acide, $1{,}0\ \mathrm{mol}$.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : multi-étapes, chimie verte
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Rendement global",
        "partie": "Stratégie de synthèse multi-étapes",
        "enonce": r"Une synthèse compte trois étapes, de rendements $92\ \%$, $75\ \%$ et $88\ \%$. Quel est son rendement global ?",
        "choix": [r"environ $61\ \%$", r"environ $85\ \%$", r"$75\ \%$", r"$255\ \%$"],
        "bonne": 0,
        "explication": r"""Chaque étape ne transforme qu'une fraction de ce qu'elle reçoit : les rendements se multiplient.
$$\eta = 0{,}92 \times 0{,}75 \times 0{,}88$$

::: resultat
$\eta \approx 0{,}61$, soit environ $61\ \%$.
:::

::: attention Erreur fréquente
Faire la moyenne des rendements ($85\ \%$) : le rendement global est toujours **plus petit** que le plus faible des rendements.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Rendement et économie d'atomes",
        "partie": "Synthèses écoresponsables",
        "enonce": r"Une réaction de rendement $100\ \%$ a forcément une économie d'atomes de $100\ \%$.",
        "reponse": False,
        "explication": r"""Le rendement compare le produit obtenu au produit attendu ; l'économie d'atomes compare la masse du produit à celle des réactifs. Une substitution de rendement $100\ \%$ forme quand même un sous-produit : son économie d'atomes est inférieure à $100\ \%$.

::: resultat
Faux.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Économie d'atomes",
        "partie": "Synthèses écoresponsables",
        "enonce": r"On prépare le 1-bromobutane par la substitution $\ce{C4H9OH + HBr}$ $\ce{-> C4H9Br + H2O}$. Données : $M(\text{butan-1-ol}) = 74{,}0$ ; $M(\ce{HBr}) = 80{,}9$ ; $M(\text{1-bromobutane}) = 136{,}9\ \mathrm{g\cdot mol^{-1}}$. Calculer l'économie d'atomes, en pourcentage.",
        "nature": "nombre",
        "reponses": ["88.4"],
        "placeholder": "un pourcentage",
        "tolerance": 0.6,
        "acceptees": ["88,4", "88", "136,9/154,9*100"],
        "refusees": ["100", "113", "0,884", "11,6"],
        "explication": r"""$$\mathrm{EA} = \dfrac{M(\text{produit})}{\sum M(\text{réactifs})} = \dfrac{136{,}9}{74{,}0 + 80{,}9}$$

::: resultat
$\mathrm{EA} \approx 0{,}884$, soit $88{,}4\ \%$ : l'eau formée est un sous-produit.
:::

::: attention Erreur fréquente
Inverser le rapport ($113\ \%$) : une économie d'atomes ne dépasse jamais $100\ \%$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Protection d'un groupe",
        "partie": "Stratégie de synthèse multi-étapes",
        "enonce": r"La molécule représentée porte un groupe hydroxyle et un groupe aldéhyde. On veut transformer **seulement** l'aldéhyde en acide carboxylique, mais l'oxydant disponible oxyderait aussi l'alcool. Remettre la séquence dans l'ordre.",
        "figure": "c4_enonce",
        "etapes": [
            r"Protéger le groupe hydroxyle : le transformer en un groupe que l'oxydant n'attaque pas",
            r"Oxyder le groupe aldéhyde en groupe carboxyle",
            r"Déprotéger : retrouver le groupe hydroxyle",
            r"Isoler et purifier l'acide obtenu",
        ],
        "explication": r"""La protection doit précéder la réaction qui menacerait le groupe hydroxyle ; la déprotection vient après, pour retrouver ce groupe intact ; on purifie le produit final.

::: resultat
Protection, oxydation, déprotection, purification.
:::

::: attention Erreur fréquente
Oxyder avant de protéger : l'alcool serait déjà transformé. La protection ajoute deux étapes, qui font baisser le rendement global.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir une voie de synthèse",
        "partie": "Synthèses écoresponsables",
        "enonce": r"Deux voies mènent au même produit (figure). Cocher les affirmations **vraies**.",
        "figure": "c5_enonce",
        "choix": [
            r"La voie 2 a le meilleur rendement global.",
            r"Le rendement global de la voie 1 vaut $80\ \%$, la moyenne de ses étapes.",
            r"Remplacer un solvant chloré par l'eau rend la synthèse plus écoresponsable.",
            r"Le catalyseur de la voie 2 permet de travailler à température ambiante, ce qui économise de l'énergie.",
            r"Une voie plus longue produit en général moins de déchets.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Voie 1 : $0{,}90 \times 0{,}80 \times 0{,}70 \approx 0{,}50$ ; voie 2 : $0{,}85 \times 0{,}75 \approx 0{,}64$.
- Faux : les rendements se multiplient, $50\ \%$.
- L'eau n'est ni toxique ni inflammable.
- Moins de chauffage, moins d'énergie consommée.
- Faux : chaque étape ajoute des pertes, des solvants et des déchets.

::: resultat
Vraies : le meilleur rendement de la voie 2, le choix de l'eau, l'économie d'énergie.
:::

::: attention Erreur fréquente
Choisir la voie dont chaque étape semble bonne sans calculer le rendement global : la voie 1 a une étape à $90\ \%$, mais finit à $50\ \%$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice443", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vitesse, rendement et traitement",
        "intro": "Chauffage à reflux, catalyseur, calcul d'un rendement, étapes pour isoler et purifier un produit.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équilibre, contrôle et catégories",
        "intro": "Excès de réactif, montage de Dean-Stark, contrôle par CCM, substitution, addition, élimination.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Stratégie et chimie verte",
        "intro": "Rendement global, protection d'un groupe, économie d'atomes, choix d'une voie de synthèse.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
