# -*- coding: utf-8 -*-
"""Quiz du chapitre « Mécanismes réactionnels » (physique-chimie Terminale, notion 436).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (schémas de Lewis et flèches courbes, sommes d'actes, cycle, chocs, profil d'énergie).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_437.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 436,
    "titre": "Mécanismes réactionnels",
    "parties": [
        "Du bilan au mécanisme réactionnel",
        "Sites donneurs et accepteurs de doublets d'électrons",
        "Flèches courbes",
        "Catalyse et mécanisme",
        "Interprétation microscopique des facteurs cinétiques",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : mécanisme, intermédiaires, sites
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Intermédiaire réactionnel",
        "partie": "Du bilan au mécanisme réactionnel",
        "enonce": r"Un intermédiaire réactionnel est une entité :",
        "choix": [
            r"formée au cours d'un acte élémentaire, puis consommée au cours d'un acte suivant",
            r"présente dès le début, consommée puis régénérée",
            r"qui apparaît dans l'équation de la réaction",
            r"qui ne participe à aucun acte élémentaire",
        ],
        "bonne": 0,
        "explication": r"""Formé puis consommé, l'intermédiaire disparaît quand on additionne les actes : il n'apparaît pas dans l'équation de la réaction.

::: resultat
Formée puis consommée.
:::

::: attention Erreur fréquente
Le confondre avec un catalyseur, présent dès le début, d'abord consommé puis régénéré.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Acte élémentaire",
        "partie": "Du bilan au mécanisme réactionnel",
        "enonce": r"L'équation $\ce{4 HBr + O2 -> 2 H2O + 2 Br2}$ peut être celle d'un acte élémentaire.",
        "reponse": False,
        "explication": r"""Un acte élémentaire met en jeu une ou deux entités. Ici, $4 + 1 = 5$ entités devraient se heurter en même temps : c'est impossible. Cette équation résume plusieurs actes.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Repérer les intermédiaires",
        "partie": "Du bilan au mécanisme réactionnel",
        "enonce": r"""La décomposition du pentaoxyde de diazote est modélisée par trois actes élémentaires :
- acte 1 : $\ce{N2O5 -> NO2 + NO3}$
- acte 2 : $\ce{NO2 + NO3 -> NO + O2 + NO2}$
- acte 3 : $\ce{NO + NO3 -> 2 NO2}$

Les intermédiaires réactionnels sont :""",
        "choix": [r"$\ce{NO3}$ et $\ce{NO}$", r"$\ce{NO2}$ seulement", r"$\ce{N2O5}$ et $\ce{O2}$", r"$\ce{NO3}$ seulement"],
        "bonne": 0,
        "explication": r"""$\ce{NO3}$ est formé à l'acte 1 et consommé aux actes 2 et 3 ; $\ce{NO}$ est formé à l'acte 2 et consommé à l'acte 3. En comptant l'acte 1 deux fois et en simplifiant, on obtient le bilan $\ce{2 N2O5 -> 4 NO2 + O2}$.

::: resultat
$\ce{NO3}$ et $\ce{NO}$.
:::

::: attention Erreur fréquente
Choisir $\ce{NO2}$ parce qu'il apparaît des deux côtés de l'acte 2 : il reste un **produit** du bilan.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Établir l'équation",
        "partie": "Du bilan au mécanisme réactionnel",
        "enonce": r"Pour le mécanisme de la question précédente, remettre dans l'ordre l'établissement de l'équation de la réaction.",
        "etapes": [
            r"Multiplier l'acte 1 par $2$, pour que $\ce{NO3}$ formé compense $\ce{NO3}$ consommé",
            r"Additionner les trois actes membre à membre",
            r"Simplifier les entités présentes des deux côtés",
            r"Vérifier que $\ce{2 N2O5 -> 4 NO2 + O2}$ conserve les éléments",
        ],
        "explication": r"""On ajuste d'abord les nombres d'actes pour que les intermédiaires se compensent, puis on additionne, on simplifie, et on vérifie le bilan : $4$ atomes d'azote et $10$ d'oxygène de chaque côté.

::: resultat
Multiplier, additionner, simplifier, vérifier.
:::

::: attention Erreur fréquente
Additionner sans multiplier l'acte 1 : $\ce{NO3}$ ne se simplifie pas, et le bilan est faux.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Sites donneurs et accepteurs",
        "partie": "Sites donneurs et accepteurs de doublets d'électrons",
        "enonce": r"Électronégativités : $\chi(\mathrm{H}) = 2{,}20$ ; $\chi(\mathrm{C}) = 2{,}55$ ; $\chi(\mathrm{O}) = 3{,}44$ ; $\chi(\mathrm{Br}) = 2{,}96$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Dans le bromoéthane $\ce{CH3-CH2-Br}$, $\Delta\chi = 0{,}41$ : le carbone lié au brome porte $\delta^+$.",
            r"Dans le bromoéthane, le carbone lié au brome est un site donneur.",
            r"La double liaison $\mathrm{C{=}C}$ du propène est un site donneur.",
            r"Dans l'eau, un atome d'hydrogène porte $\delta^+$ : c'est un site accepteur.",
            r"La liaison $\mathrm{C{-}H}$ est fortement polarisée.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $\Delta\chi = 2{,}96 - 2{,}55 = 0{,}41 \geq 0{,}4$ : $\delta^+$ sur le carbone.
- Faux : un atome $\delta^+$ est un site **accepteur**.
- Une liaison multiple, riche en électrons, est un site donneur.
- $\Delta\chi(\mathrm{O{-}H}) = 1{,}24$ : $\mathrm{H}$ porte $\delta^+$.
- Faux : $\Delta\chi = 0{,}35 \lt 0{,}4$.

::: resultat
Vraies : le $\delta^+$ du carbone, la double liaison donneuse, et l'hydrogène accepteur de l'eau.
:::""",
    },

    # ================================================================ quiz 2 : flèches courbes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Départ d'une flèche courbe",
        "partie": "Flèches courbes",
        "enonce": r"Une flèche courbe part toujours :",
        "choix": [r"d'un doublet d'électrons", r"d'un atome d'hydrogène $\delta^+$", r"de l'atome accepteur", r"d'un ion positif"],
        "bonne": 0,
        "explication": r"""Elle représente le déplacement d'un doublet : elle part de ce doublet (non liant, ou d'une liaison) et pointe vers l'atome qui le reçoit.

::: resultat
D'un doublet d'électrons.
:::

::: attention Erreur fréquente
Faire partir la flèche de l'hydrogène $\delta^+$ vers la base : c'est l'inverse, le doublet de la base va vers $\mathrm{H}$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Site donneur",
        "partie": "Sites donneurs et accepteurs de doublets d'électrons",
        "enonce": r"Dans l'éthylamine $\ce{CH3-CH2-NH2}$, l'atome d'azote est un site donneur de doublet d'électrons.",
        "reponse": True,
        "explication": r"""L'azote porte un doublet non liant (et une charge partielle $\delta^-$) : il peut le donner, par exemple à un ion $\ce{H+}$.

::: resultat
Vrai.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Tracer les flèches courbes",
        "partie": "Flèches courbes",
        "enonce": r"Acte élémentaire : $\ce{HO- + CH3-CH2-Cl}$ $\ce{-> CH3-CH2-OH + Cl-}$ (schémas de Lewis ci-dessous). Quelles flèches courbes le représentent ?",
        "figure": "b3_enonce",
        "choix": [
            r"Du doublet de $\mathrm{O}$ vers $\mathrm{C}$, et de la liaison $\mathrm{C{-}Cl}$ vers $\mathrm{Cl}$",
            r"De $\mathrm{C}$ vers $\mathrm{O}$, et de $\mathrm{Cl}$ vers la liaison $\mathrm{C{-}Cl}$",
            r"Du doublet de $\mathrm{O}$ vers $\mathrm{C}$ seulement",
            r"De la liaison $\mathrm{C{-}Cl}$ vers $\mathrm{C}$, et de $\mathrm{O}$ vers $\mathrm{H}$",
        ],
        "bonne": 0,
        "explication": r"""$\Delta\chi(\mathrm{C{-}Cl}) = 0{,}61$ : le carbone porte $\delta^+$, c'est le site accepteur ; l'oxygène de $\ce{HO-}$ est le site donneur. Le carbone ne peut pas avoir cinq liaisons : la liaison $\mathrm{C{-}Cl}$ se rompt, son doublet part sur le chlore.

::: resultat
Deux flèches : doublet de $\mathrm{O}$ vers $\mathrm{C}$, liaison $\mathrm{C{-}Cl}$ vers $\mathrm{Cl}$.
:::

::: attention Erreur fréquente
Oublier la seconde flèche : le carbone aurait cinq liaisons.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode des flèches courbes",
        "partie": "Flèches courbes",
        "enonce": r"Remettre dans l'ordre la représentation de l'acte $\ce{HO- + CH3-CH2-Cl}$ $\ce{-> CH3-CH2-OH + Cl-}$.",
        "etapes": [
            r"Repérer le site donneur ($\mathrm{O}$ de $\ce{HO-}$) et le site accepteur ($\mathrm{C}$, $\delta^+$)",
            r"Tracer la flèche du doublet de $\mathrm{O}$ vers $\mathrm{C}$",
            r"Tracer la flèche de la liaison $\mathrm{C{-}Cl}$ vers $\mathrm{Cl}$",
            r"Écrire les produits : $\ce{CH3-CH2-OH}$ et $\ce{Cl-}$",
            r"Vérifier la charge : $-1$ avant et $-1$ après",
        ],
        "explication": r"""On repère d'abord les sites grâce aux charges et aux électronégativités ; la première flèche forme la nouvelle liaison, la seconde rompt la liaison en trop ; on écrit les produits puis on contrôle la charge.

::: resultat
Sites, flèche de formation, flèche de rupture, produits, charges.
:::

::: attention Erreur fréquente
Tracer les flèches avant d'avoir repéré les sites : on risque de les orienter à l'envers.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Acte acide-base",
        "partie": "Flèches courbes",
        "enonce": r"Acte élémentaire : $\ce{H2O + HBr -> H3O+ + Br-}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Une flèche part d'un doublet non liant de l'oxygène et pointe vers l'hydrogène de $\ce{HBr}$.",
            r"Une flèche part de la liaison $\mathrm{H{-}Br}$ et pointe vers le brome.",
            r"Une flèche part de l'hydrogène de $\ce{HBr}$ et pointe vers l'oxygène.",
            r"La charge totale vaut $0$ avant l'acte et $+1 - 1 = 0$ après.",
            r"Le brome devient un ion $\ce{Br+}$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- L'oxygène de l'eau (doublets non liants) est le donneur ; l'hydrogène $\delta^+$ de $\ce{HBr}$ est l'accepteur.
- L'hydrogène ne peut garder qu'une liaison : $\mathrm{H{-}Br}$ se rompt et son doublet part sur le brome, plus électronégatif.
- Faux : une flèche ne part jamais d'un atome accepteur.
- La charge se conserve.
- Faux : le brome garde le doublet, il devient $\ce{Br-}$.

::: resultat
Vraies : la flèche de $\mathrm{O}$ vers $\mathrm{H}$, celle de $\mathrm{H{-}Br}$ vers $\mathrm{Br}$, et la conservation de la charge.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : catalyse, chocs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Catalyseur dans un mécanisme",
        "partie": "Catalyse et mécanisme",
        "enonce": r"Dans un mécanisme réactionnel, un catalyseur est :",
        "choix": [
            r"consommé au cours d'un acte, puis régénéré au cours d'un acte suivant",
            r"formé au cours d'un acte, puis consommé au cours d'un acte suivant",
            r"écrit dans l'équation de la réaction, du côté des réactifs",
            r"une espèce qui modifie l'état final",
        ],
        "bonne": 0,
        "explication": r"""Présent dès le début, il entre dans un acte puis est reformé : il ne figure pas dans l'équation et ne change pas l'état final. Il ouvre un autre chemin, formé d'actes plus faciles.

::: resultat
Consommé puis régénéré.
:::

::: attention Erreur fréquente
Le confondre avec un intermédiaire, qui est d'abord **formé** puis consommé.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Température et chocs",
        "partie": "Interprétation microscopique des facteurs cinétiques",
        "enonce": r"Quand la température augmente, l'effet principal est l'augmentation de la proportion de chocs efficaces.",
        "reponse": True,
        "explication": r"""Les chocs deviennent un peu plus fréquents, mais surtout plus énergétiques : beaucoup plus d'entre eux ont l'énergie suffisante pour être efficaces.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Rôles dans un mécanisme catalysé",
        "partie": "Catalyse et mécanisme",
        "enonce": r"""Dans la haute atmosphère, le monoxyde d'azote participe à la destruction de l'ozone :
- acte 1 : $\ce{NO + O3 -> NO2 + O2}$
- acte 2 : $\ce{NO2 + O -> NO + O2}$

Associer chaque entité à son rôle.""",
        "gauche": [r"$\ce{O3}$", r"$\ce{NO}$", r"$\ce{NO2}$", r"$\ce{O2}$"],
        "droite": [r"réactif", r"catalyseur", r"intermédiaire réactionnel", r"produit"],
        "explication": r"""En additionnant : $\ce{O3 + O -> 2 O2}$. $\ce{NO}$, présent au début, est consommé à l'acte 1 et régénéré à l'acte 2 : catalyseur. $\ce{NO2}$, formé puis consommé : intermédiaire.

::: resultat
$\ce{O3}$ réactif ; $\ce{NO}$ catalyseur ; $\ce{NO2}$ intermédiaire ; $\ce{O2}$ produit.
:::

::: attention Erreur fréquente
Inverser catalyseur et intermédiaire : regarder lequel est présent **avant** le premier acte.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration et fréquence des chocs",
        "partie": "Interprétation microscopique des facteurs cinétiques",
        "enonce": r"Un acte élémentaire se produit lors d'un choc entre une entité A et une entité B. On dilue le mélange $4$ fois. Par quel nombre la fréquence des chocs A–B est-elle divisée ?",
        "nature": "nombre",
        "reponses": ["16"],
        "placeholder": "un nombre",
        "tolerance": 0.01,
        "acceptees": ["16", "4*4"],
        "refusees": ["4", "8", "2", "0,25"],
        "explication": r"""La fréquence des chocs est proportionnelle au produit des concentrations. Chacune est divisée par $4$ :

$$4 \times 4 = 16$$

::: resultat
La fréquence des chocs est divisée par $16$.
:::

::: attention Erreur fréquente
Répondre $4$ : les **deux** concentrations sont divisées par $4$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Chocs, température et catalyse",
        "partie": "Interprétation microscopique des facteurs cinétiques",
        "enonce": r"On admet que la fréquence des chocs est proportionnelle à $\sqrt{T}$ ($T$ en kelvins). Cocher les affirmations **vraies**.",
        "choix": [
            r"Chauffer de $20\ ^\circ\mathrm{C}$ à $80\ ^\circ\mathrm{C}$ ne multiplie la fréquence des chocs que par environ $1{,}10$.",
            r"Diluer $5$ fois les deux réactifs divise la fréquence des chocs par $25$.",
            r"Un choc est efficace dès que les deux entités se touchent.",
            r"Un catalyseur remplace un acte difficile par des actes plus faciles.",
            r"Un catalyseur agit en augmentant la fréquence des chocs entre les réactifs.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $\sqrt{\dfrac{353{,}15}{293{,}15}} \approx 1{,}10$ : seulement $10\ \%$ de chocs en plus, alors que la vitesse augmente beaucoup plus.
- $5 \times 5 = 25$.
- Faux : il faut une énergie suffisante et une orientation favorable.
- Il ouvre un chemin aux « bosses » d'énergie plus basses (figure).
- Faux : il modifie le mécanisme, pas la fréquence des chocs.

::: resultat
Vraies : le facteur $1{,}10$, la division par $25$, et le chemin plus facile.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice436", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Actes, intermédiaires et sites",
        "intro": "Acte élémentaire, intermédiaire réactionnel, bilan d'un mécanisme et sites donneurs ou accepteurs.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Flèches courbes",
        "intro": "Départ et arrivée d'une flèche courbe, substitution et réaction acide-base, conservation de la charge.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Catalyse et chocs",
        "intro": "Catalyseur dans un mécanisme, fréquence et efficacité des chocs.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
