# -*- coding: utf-8 -*-
"""Quiz du chapitre « Structure des molécules organiques » (physique-chimie Terminale, notion 442).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (formules topologiques chemfig, chaînes numérotées, motifs de polymères).
Vérifications : verif_quiz.py (formules brutes, familles, noms et isomérie relus sur le code des dessins).
Parties = sections du cours (cours_443.txt) ; molécules différentes de celles du cours et des exercices.
"""

_CHAPITRE = {
    "notion": 442,
    "titre": "Structure des molécules organiques",
    "parties": [
        "Représenter une molécule organique",
        "Les familles fonctionnelles",
        "Nommer une molécule",
        "Isomérie de constitution",
        "Les polymères",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : représenter, familles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "De la formule topologique à la formule brute",
        "partie": "Représenter une molécule organique",
        "enonce": r"Quelle est la formule brute de la molécule représentée (un solvant de peintures) ?",
        "figure": "a1_enonce",
        "choix": [
            r"$\ce{C6H12O}$",
            r"$\ce{C6H14O}$",
            r"$\ce{C4H8O}$",
            r"$\ce{C5H10O}$",
        ],
        "bonne": 0,
        "explication": r"""Chaque extrémité et chaque sommet de la ligne brisée est un carbone : il y en a $6$. Chaque carbone porte assez d'hydrogènes pour former quatre liaisons : $3 + 0 + 2 + 1 + 3 + 3 = 12$.

::: resultat
$\ce{C6H12O}$.
:::

::: attention Erreur fréquente
Compter seulement les sommets ($\ce{C4H8O}$) : les extrémités de la ligne et de la ramification sont aussi des atomes de carbone.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écriture topologique",
        "partie": "Représenter une molécule organique",
        "enonce": r"Dans une formule topologique, l'atome d'hydrogène du groupe $\ce{-OH}$ n'est pas écrit.",
        "reponse": False,
        "explication": r"""Seuls les hydrogènes portés par les **carbones** sont sous-entendus. Les autres atomes ($\ce{O}$, $\ce{N}$, $\ce{Cl}$…) sont écrits avec les hydrogènes qu'ils portent : on écrit $\ce{OH}$, $\ce{NH2}$.

::: resultat
Faux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Familles fonctionnelles",
        "partie": "Les familles fonctionnelles",
        "enonce": r"Associer chaque molécule représentée à sa famille.",
        "figure": "a3_enonce",
        "gauche": [r"Molécule A", r"Molécule B", r"Molécule C", r"Molécule D"],
        "droite": [r"amide", r"amine", r"ester", r"halogénoalcane"],
        "explication": r"""On regarde d'abord s'il y a un $\ce{C=O}$, puis ce qui est lié au **même** carbone.
- A : $\ce{C=O}$ et $\ce{N}$ sur le même carbone, amide.
- B : un azote sans $\ce{C=O}$ voisin, amine.
- C : $\ce{C=O}$ et un $\ce{O}$ relié à un autre carbone, ester.
- D : un chlore sur un carbone tétragonal, halogénoalcane.

::: resultat
A amide, B amine, C ester, D halogénoalcane.
:::

::: attention Erreur fréquente
Classer A parmi les amines parce qu'il contient $\ce{NH2}$ : l'azote lié au carbone du $\ce{C=O}$ fait un **amide**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Une molécule à deux groupes",
        "partie": "Les familles fonctionnelles",
        "enonce": r"Le GABA est un messager chimique du cerveau. Cocher les affirmations **vraies**.",
        "figure": "a4_enonce",
        "choix": [
            r"Il possède un groupe carboxyle.",
            r"C'est un amide.",
            r"C'est une amine.",
            r"Sa formule brute est $\ce{C4H9NO2}$.",
            r"C'est un ester.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Le groupe $\ce{-COOH}$ (à droite) est un groupe carboxyle.
- Faux : l'azote est porté par un carbone qui n'a pas de $\ce{C=O}$.
- Le groupe $\ce{-NH2}$, loin du $\ce{C=O}$, en fait une amine.
- $4$ carbones ; $2 + 2 + 2 + 2 + 1 = 9$ hydrogènes ; $1$ azote ; $2$ oxygènes.
- Faux : un ester n'a pas de $\ce{H}$ sur l'oxygène lié au $\ce{C=O}$.

::: resultat
Vraies : le groupe carboxyle, la famille des amines, la formule $\ce{C4H9NO2}$.
:::

::: attention Erreur fréquente
Voir « amide » dès qu'une molécule contient $\ce{N}$ et $\ce{C=O}$ : il faut qu'ils soient liés au **même** carbone.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compter les hydrogènes",
        "partie": "Représenter une molécule organique",
        "enonce": r"Combien d'atomes d'hydrogène la molécule représentée compte-t-elle ?",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "placeholder": "un nombre entier",
        "tolerance": 0,
        "acceptees": ["8,0", "14-6"],
        "refusees": ["10", "12", "14", "6"],
        "explication": r"""Six carbones : l'alcane non cyclique $\ce{C6H14}$ aurait $2 \times 6 + 2 = 14$ hydrogènes. Le cycle, la liaison $\ce{C=C}$ et la liaison $\ce{C=O}$ en retirent chacun $2$.

$$14 - 3 \times 2 = 8$$

::: resultat
$8$ atomes d'hydrogène : $\ce{C6H8O}$.
:::

::: attention Erreur fréquente
Oublier le cycle ou la liaison $\ce{C=O}$ ($10$ hydrogènes) : on peut aussi compter carbone par carbone, $0 + 1 + 1 + 2 + 2 + 2 = 8$.
:::""",
        "figure_corrige": "a5_corrige",
    },

    # ================================================================ quiz 2 : nommer, isomérie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un alcool",
        "partie": "Nommer une molécule",
        "enonce": r"Quel est le nom de la molécule $\ce{CH3-CH(OH)-CH2-CH2-CH3}$ ?",
        "choix": [
            r"pentan-2-ol",
            r"pentan-4-ol",
            r"pentan-2-one",
            r"butan-2-ol",
        ],
        "bonne": 0,
        "explication": r"""Groupe $\ce{-OH}$ sur un carbone tétragonal : alcool, terminaison -ol. La chaîne compte $5$ carbones (« pentan »). On numérote à partir de l'extrémité la plus proche du groupe : il porte le numéro $2$.

::: resultat
pentan-2-ol.
:::

::: attention Erreur fréquente
Numéroter dans l'autre sens (« pentan-4-ol ») : le groupe caractéristique doit avoir le plus petit numéro.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nom d'un ester",
        "partie": "Nommer une molécule",
        "enonce": r"Dans le nom « éthanoate de propyle », la partie « éthanoate » désigne la chaîne qui porte le groupe $\ce{C=O}$.",
        "reponse": True,
        "explication": r"""Un ester se nomme « …oate de …yle » : la partie en « -oate » vient de la chaîne qui porte le $\ce{C=O}$ (l'acide), la partie en « -yle » de la chaîne liée à l'oxygène (l'alcool). Ici : $\ce{CH3-COO-CH2-CH2-CH3}$.

::: resultat
Vrai.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Formules et noms",
        "partie": "Nommer une molécule",
        "enonce": r"Associer chaque formule semi-développée à son nom.",
        "gauche": [
            r"$\ce{CH3-CH(NH2)-CH3}$",
            r"$\ce{CH3-CH(CH3)-CO-NH2}$",
            r"$\ce{CH3-CH2-COO-CH2-CH2-CH3}$",
            r"$\ce{CH2Br-CH(CH3)-CH3}$",
        ],
        "droite": [r"propan-2-amine", r"2-méthylpropanamide", r"propanoate de propyle", r"1-bromo-2-méthylpropane"],
        "explication": r"""- Amine sur le carbone central d'une chaîne de $3$ carbones : propan-2-amine.
- Amide : le carbone du groupe compte dans la chaîne ($3$ carbones), méthyle en $2$.
- Ester : $3$ carbones côté $\ce{C=O}$ (propanoate), $3$ côté oxygène (propyle).
- Halogène et méthyle en préfixes : le brome en $1$, le méthyle en $2$ ; ordre alphabétique (bromo avant méthyl).

::: resultat
propan-2-amine ; 2-méthylpropanamide ; propanoate de propyle ; 1-bromo-2-méthylpropane.
:::

::: attention Erreur fréquente
Écrire « 2-méthyl-1-bromopropane » : les préfixes se rangent dans l'ordre alphabétique, bromo avant méthyl.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Nommer pas à pas",
        "partie": "Nommer une molécule",
        "enonce": r"Remettre dans l'ordre les étapes qui permettent de nommer la molécule représentée.",
        "figure": "b4_enonce",
        "etapes": [
            r"Famille : un $\ce{C=O}$ entre deux carbones, c'est une cétone (terminaison -one)",
            r"Chaîne principale : la plus longue chaîne qui contient le carbone du $\ce{C=O}$, $5$ carbones (« pentan »)",
            r"Numérotation : depuis l'extrémité la plus proche du $\ce{C=O}$, qui porte le numéro $2$",
            r"Ramification : un méthyle sur le carbone $3$",
            r"Nom : 3-méthylpentan-2-one",
        ],
        "explication": r"""La famille fixe la terminaison et la chaîne doit contenir le groupe ; la numérotation dépend de la chaîne ; la position de la ramification dépend de la numérotation.

::: resultat
Famille, chaîne principale, numérotation, ramification, nom : 3-méthylpentan-2-one.
:::

::: attention Erreur fréquente
Choisir une chaîne de $4$ carbones qui passe par le méthyle (« 3-éthylbutan-2-one ») : la chaîne principale est la **plus longue**, ici $5$ carbones.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Types d'isomérie",
        "partie": "Isomérie de constitution",
        "enonce": r"On considère les quatre molécules représentées. Cocher les affirmations **vraies**.",
        "figure": "b5_enonce",
        "choix": [
            r"Le butanal et la butanone sont isomères de fonction.",
            r"Le butanal et le 2-méthylpropanal sont isomères de chaîne.",
            r"La butanone et le butan-2-ol sont isomères de position.",
            r"Ces quatre molécules ont la même formule brute.",
            r"Deux isomères de constitution ont la même température d'ébullition.",
        ],
        "bonnes": [0, 1],
        "explication": r"""- Même formule $\ce{C4H8O}$, familles différentes (aldéhyde, cétone) : isomères de fonction.
- Même formule, même famille, squelettes différents (linéaire, ramifié) : isomères de chaîne.
- Faux : le butan-2-ol a pour formule $\ce{C4H10O}$, ce n'est pas un isomère de la butanone.
- Faux, pour la même raison.
- Faux : ce sont des espèces différentes, aux propriétés physiques différentes.

::: resultat
Vraies : butanal et butanone (fonction), butanal et 2-méthylpropanal (chaîne).
:::

::: attention Erreur fréquente
Déclarer isomères deux molécules de même squelette sans comparer les formules brutes : une liaison $\ce{C=O}$ de plus retire deux hydrogènes.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : polymères
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Retrouver le monomère",
        "partie": "Les polymères",
        "enonce": r"La figure représente une portion de chaîne d'un polymère d'addition présent dans la gomme des chewing-gums. Quel est son monomère ?",
        "figure": "c1_enonce",
        "choix": [
            r"$\ce{CH2=C(CH3)2}$",
            r"$\ce{CH3-CH=CH-CH3}$",
            r"$\ce{CH2=CH-CH3}$",
            r"$\ce{CH3-CH(CH3)-CH3}$",
        ],
        "bonne": 0,
        "explication": r"""Le plus petit groupe qui se répète est $\ce{-CH2-C(CH3)2\bond{-}}$ : un carbone sans ramification, puis un carbone qui porte deux méthyles. On remet une double liaison entre ces deux carbones.

::: resultat
$\ce{CH2=C(CH3)2}$, le 2-méthylpropène.
:::

::: attention Erreur fréquente
Choisir le but-2-ène : il donnerait un méthyle sur **chaque** carbone de la chaîne, pas deux méthyles un carbone sur deux.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Masse molaire et polymère",
        "partie": "Les polymères",
        "enonce": r"Un polymère d'addition et son monomère ont la même masse molaire.",
        "reponse": False,
        "explication": r"""C'est le **motif** qui a la même masse molaire que le monomère (mêmes atomes). Une chaîne de $n$ motifs a une masse molaire $n$ fois plus grande.

::: resultat
Faux.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Degré de polymérisation",
        "partie": "Les polymères",
        "enonce": r"Une chaîne du polymère précédent, de motif $\ce{-CH2-C(CH3)2\bond{-}}$, a pour masse molaire $8{,}4 \times 10^{4}\ \mathrm{g\cdot mol^{-1}}$. Calculer son degré de polymérisation $n$. Données : $M(\ce{C}) = 12{,}0$ et $M(\ce{H}) = 1{,}0\ \mathrm{g\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["1500"],
        "placeholder": "un nombre entier",
        "tolerance": 5,
        "acceptees": ["1500,0", "84000/56"],
        "refusees": ["1750", "1448", "3000", "0,000667"],
        "explication": r"""Le motif a pour formule $\ce{C4H8}$ :
$$M_{\text{motif}} = 4 \times 12{,}0 + 8 \times 1{,}0 = 56{,}0\ \mathrm{g\cdot mol^{-1}}$$
$$n = \dfrac{8{,}4 \times 10^{4}}{56{,}0}$$

::: resultat
$n = 1\,500$.
:::

::: attention Erreur fréquente
Compter $10$ hydrogènes dans le motif (formule de l'alcane, $1\,448$) : le motif a la formule du monomère, $\ce{C4H8}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des chaînes",
        "partie": "Les polymères",
        "enonce": r"Ranger ces chaînes de polymères d'addition du **plus petit** au **plus grand** degré de polymérisation. Données : $M(\ce{C}) = 12{,}0$ ; $M(\ce{H}) = 1{,}0$ ; $M(\ce{O}) = 16{,}0\ \mathrm{g\cdot mol^{-1}}$.",
        "etapes": [
            r"poly(acétate de vinyle) : motif $\ce{C4H6O2}$, $M = 8{,}6 \times 10^{4}\ \mathrm{g\cdot mol^{-1}}$",
            r"polypropylène : motif $\ce{C3H6}$, $M = 6{,}3 \times 10^{4}\ \mathrm{g\cdot mol^{-1}}$",
            r"polyéthylène : motif $\ce{C2H4}$, $M = 5{,}6 \times 10^{4}\ \mathrm{g\cdot mol^{-1}}$",
            r"polyisobutylène : motif $\ce{C4H8}$, $M = 1{,}4 \times 10^{5}\ \mathrm{g\cdot mol^{-1}}$",
        ],
        "explication": r"""On calcule $n = \dfrac{M_{\text{chaîne}}}{M_{\text{motif}}}$ pour chaque chaîne :
- poly(acétate de vinyle) : $\dfrac{86\,000}{86} = 1\,000$ ;
- polypropylène : $\dfrac{63\,000}{42} = 1\,500$ ;
- polyéthylène : $\dfrac{56\,000}{28} = 2\,000$ ;
- polyisobutylène : $\dfrac{140\,000}{56} = 2\,500$.

::: resultat
Poly(acétate de vinyle), polypropylène, polyéthylène, polyisobutylène.
:::

::: attention Erreur fréquente
Ranger les chaînes par masse molaire : la plus légère (polyéthylène) n'est pas la plus courte, car son motif est aussi le plus léger.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un polyester biodégradable",
        "partie": "Les polymères",
        "enonce": r"Des bactéries fabriquent un plastique biodégradable, le PHB, en enchaînant des molécules d'acide 3-hydroxybutanoïque (figure). Cocher les affirmations **vraies**.",
        "figure": "c5_enonce",
        "choix": [
            r"Le monomère porte un groupe hydroxyle et un groupe carboxyle.",
            r"Le PHB est un polymère d'addition.",
            r"Les motifs sont reliés par des groupes ester : le PHB est un polyester.",
            r"La masse molaire du motif est égale à celle du monomère.",
            r"Une molécule d'eau est éliminée à chaque liaison formée entre deux monomères.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- Le monomère porte $\ce{-OH}$ (sur le carbone $3$) et $\ce{-COOH}$.
- Faux : le monomère n'a pas de liaison $\ce{C=C}$ ; c'est une condensation.
- Le $\ce{-OH}$ d'une molécule réagit avec le $\ce{-COOH}$ de la suivante : il se forme un groupe ester.
- Faux : motif $\ce{C4H6O2}$ ($86\ \mathrm{g\cdot mol^{-1}}$), monomère $\ce{C4H8O3}$ ($104\ \mathrm{g\cdot mol^{-1}}$).
- La différence, $18\ \mathrm{g\cdot mol^{-1}}$, est celle d'une molécule d'eau.

::: resultat
Vraies : les deux groupes du monomère, le polyester, l'eau éliminée.
:::

::: attention Erreur fréquente
Croire que le motif a toujours la formule du monomère : c'est vrai pour l'addition, pas pour la condensation.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice442", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Représenter et reconnaître",
        "intro": "Formules topologique, semi-développée et brute ; familles fonctionnelles, dont ester, amine, amide et halogénoalcane.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Nommer et repérer les isomères",
        "intro": "Chaîne principale, numérotation, nom d'un ester ; isomérie de chaîne, de position et de fonction.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les polymères",
        "intro": "Motif et monomère, degré de polymérisation, polymères d'addition et de condensation.",
        "duree": 8,
        "parties": [_P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
