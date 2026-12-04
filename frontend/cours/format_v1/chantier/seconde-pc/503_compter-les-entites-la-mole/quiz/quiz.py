# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Compter les entités : la mole » (physique-chimie Seconde, notion 503).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à VI du cours (cours_505.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche : dioxyde de soufre SO2 ; ion magnésium et masse de
l'électron ; ruban de magnésium de 1,50 g ; échantillons de 2,0 g d'hélium, magnésium, titane et argent ; vitamine C
(comprimé de 250 mg) ; ballon de 9,03e23 atomes d'hélium ; protoxyde d'azote N2O ; plaque de zinc de 4,36 g ;
médaille de 0,15 mol d'argent ; caféine (tasse de 80 mg) ; néon ; plomb et aluminium ; éthane C2H6 ; H2, He, N2 et Ar ;
programme du silicium (masses de 0,5, 1 et 2 mol).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_503", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 503,
    "titre": "Compter les entités : la mole",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : masse d'une entité, nombre d'entités
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Masse d'une molécule",
        "partie": _P[0],
        "enonce": r"Les volcans rejettent du dioxyde de soufre $\text{SO}_2$ (figure). Quelle est la masse d'une molécule de dioxyde de soufre ? Données : $m_{\text{S}} = 5{,}32 \times 10^{-26}$ kg ; $m_{\text{O}} = 2{,}66 \times 10^{-26}$ kg.",
        "figure": "a1_enonce",
        "choix": [
            r"$1{,}06 \times 10^{-25}$ kg",
            r"$7{,}98 \times 10^{-26}$ kg",
            r"$1{,}33 \times 10^{-25}$ kg",
            r"$1{,}06 \times 10^{-26}$ kg",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire la formule** : $\text{SO}_2$ contient $1$ atome de soufre et $2$ atomes d'oxygène (figure).
2. **Additionner les masses** : $m = 5{,}32 \times 10^{-26} + 2 \times 2{,}66 \times 10^{-26} = 10{,}64 \times 10^{-26}$ kg.
3. **Écriture scientifique** : $10{,}64 \times 10^{-26} = 1{,}064 \times 10^{-25}$ kg, soit $1{,}06 \times 10^{-25}$ kg avec trois chiffres significatifs.

::: resultat
$m(\text{SO}_2) = 1{,}06 \times 10^{-25}$ kg.
:::

::: attention Erreur fréquente
Écrire $1{,}06 \times 10^{-26}$ : en déplaçant la virgule vers la gauche, il faut augmenter l'exposant de $1$ ; on passe de $10^{-26}$ à $10^{-25}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Masse d'un ion",
        "partie": _P[0],
        "enonce": r"Un ion magnésium $\text{Mg}^{2+}$ a perdu deux électrons : sa masse est donc nettement plus petite que celle d'un atome de magnésium. Données : $m_{\text{Mg}} = 4{,}04 \times 10^{-26}$ kg ; masse d'un électron : $9{,}11 \times 10^{-31}$ kg.",
        "reponse": False,
        "explication": r"""1. **La masse perdue** : deux électrons, soit $2 \times 9{,}11 \times 10^{-31} = 1{,}82 \times 10^{-30}$ kg.
2. **Comparer** : $\dfrac{1{,}82 \times 10^{-30}}{4{,}04 \times 10^{-26}} = 4{,}5 \times 10^{-5}$ : l'ion est plus léger de $0{,}0045\,\%$ seulement (figure).
3. **Conclure** : la masse des électrons est négligeable ; l'ion et l'atome ont pratiquement la même masse, $4{,}04 \times 10^{-26}$ kg.

::: resultat
Faux : la masse d'un ion $\text{Mg}^{2+}$ est pratiquement celle de l'atome de magnésium.
:::

::: attention Erreur fréquente
Penser qu'un ion change beaucoup de masse : presque toute la masse d'un atome est dans son noyau, qui ne change pas quand l'atome devient un ion.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter des atomes",
        "partie": _P[1],
        "enonce": r"Un ruban de magnésium a une masse de $1{,}50$ g (figure). Combien d'atomes de magnésium contient-il ? Donnée : $m_{\text{Mg}} = 4{,}04 \times 10^{-26}$ kg. Écrire le résultat sous la forme $N = \ldots \times 10^{22}$ et saisir le nombre qui précède $\times 10^{22}$.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["3,71"],
        "acceptees": ["3,71", "3,7"],
        "refusees": ["2,69", "6,06", "0,371", "37,1"],
        "tolerance": 0.02,
        "unite": "× 10²² atomes",
        "placeholder": "nombre",
        "explication": r"""1. **Convertir** : $m = 1{,}50$ g $= 1{,}50 \times 10^{-3}$ kg, la même unité que la masse d'un atome.
2. **Diviser** : $N = \dfrac{m}{m_{\text{Mg}}} = \dfrac{1{,}50 \times 10^{-3}}{4{,}04 \times 10^{-26}}$ (figure).
3. **Calculer** : $N = 3{,}71 \times 10^{22}$ atomes, un nombre sans unité.

::: resultat
Le ruban contient $N = 3{,}71 \times 10^{22}$ atomes de magnésium.
:::

::: attention Erreur fréquente
Diviser la masse d'un atome par celle du ruban : on trouverait $2{,}69 \times 10^{-23}$, un nombre plus petit que $1$, absurde pour un nombre d'atomes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Même masse, autant d'atomes ?",
        "partie": _P[1],
        "enonce": r"On dispose de quatre échantillons de $2{,}0$ g chacun. Masses des atomes : hélium $6{,}65 \times 10^{-27}$ kg ; magnésium $4{,}04 \times 10^{-26}$ kg ; titane $7{,}95 \times 10^{-26}$ kg ; argent $1{,}79 \times 10^{-25}$ kg. Associer chaque échantillon au nombre d'atomes qu'il contient.",
        "gauche": ["$2{,}0$ g d'hélium", "$2{,}0$ g de magnésium", "$2{,}0$ g de titane", "$2{,}0$ g d'argent"],
        "droite": [
            r"$3{,}0 \times 10^{23}$ atomes",
            r"$5{,}0 \times 10^{22}$ atomes",
            r"$2{,}5 \times 10^{22}$ atomes",
            r"$1{,}1 \times 10^{22}$ atomes",
        ],
        "explication": r"""1. **Convertir** : chaque échantillon a une masse $m = 2{,}0 \times 10^{-3}$ kg.
2. **Diviser par la masse d'un atome** : hélium $\dfrac{2{,}0 \times 10^{-3}}{6{,}65 \times 10^{-27}} = 3{,}0 \times 10^{23}$ ; magnésium $5{,}0 \times 10^{22}$ ; titane $2{,}5 \times 10^{22}$ ; argent $1{,}1 \times 10^{22}$ (figure).
3. **Contrôler le sens** : plus l'atome est lourd, moins il y en a dans $2{,}0$ g ; l'argent, le plus lourd, donne le plus petit nombre.

::: resultat
Hélium → $3{,}0 \times 10^{23}$ ; magnésium → $5{,}0 \times 10^{22}$ ; titane → $2{,}5 \times 10^{22}$ ; argent → $1{,}1 \times 10^{22}$.
:::

::: attention Erreur fréquente
Penser que des échantillons de même masse contiennent le même nombre d'atomes : ce nombre dépend de la masse de chaque atome.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un comprimé de vitamine C",
        "partie": _P[1],
        "enonce": r"Un comprimé contient $250$ mg de vitamine C, de formule $\text{C}_6\text{H}_8\text{O}_6$. Données : $m_{\text{C}} = 1{,}99 \times 10^{-26}$ kg ; $m_{\text{H}} = 1{,}67 \times 10^{-27}$ kg ; $m_{\text{O}} = 2{,}66 \times 10^{-26}$ kg. Cocher les affirmations vraies.",
        "choix": [
            "Une molécule de vitamine C contient $20$ atomes.",
            r"Une molécule de vitamine C a une masse de $2{,}92 \times 10^{-25}$ kg.",
            "Pour obtenir le nombre de molécules, on divise $250$ par la masse d'une molécule.",
            r"Le comprimé contient environ $8{,}55 \times 10^{20}$ molécules de vitamine C.",
            "Les $8$ atomes d'hydrogène font plus de la moitié de la masse de la molécule.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La molécule** : $6 + 8 + 6 = 20$ atomes (vrai) ; $m = 6 \times 1{,}99 \times 10^{-26} + 8 \times 1{,}67 \times 10^{-27} + 6 \times 2{,}66 \times 10^{-26} = 2{,}92 \times 10^{-25}$ kg (vrai) (figure).
2. **Le nombre de molécules** : il faut d'abord convertir, $250$ mg $= 2{,}50 \times 10^{-4}$ kg ; diviser $250$ directement est faux. Puis $N = \dfrac{2{,}50 \times 10^{-4}}{2{,}92 \times 10^{-25}} = 8{,}55 \times 10^{20}$ (vrai).
3. **La part de l'hydrogène** : $8 \times 1{,}67 \times 10^{-27} = 1{,}34 \times 10^{-26}$ kg, moins de $5\,\%$ de la masse : les atomes d'hydrogène sont nombreux mais très légers (faux).

::: resultat
Vraies : $20$ atomes ; une masse de $2{,}92 \times 10^{-25}$ kg ; environ $8{,}55 \times 10^{20}$ molécules dans le comprimé.
:::

::: attention Erreur fréquente
Garder les milligrammes : $250$ mg valent $2{,}50 \times 10^{-4}$ kg ; sans conversion, le résultat serait un million de fois trop grand.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la mole, masse et quantité de matière
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des atomes aux moles",
        "partie": _P[2],
        "enonce": r"Un gros ballon de fête contient $9{,}03 \times 10^{23}$ atomes d'hélium. Quelle quantité de matière d'hélium contient-il ? Donnée : $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.",
        "choix": [
            r"$1{,}50$ mol",
            r"$0{,}667$ mol",
            r"$5{,}44 \times 10^{47}$ mol",
            r"$9{,}03 \times 10^{23}$ mol",
        ],
        "bonne": 0,
        "explication": r"""1. **La relation** : $n = \dfrac{N}{N_A}$ ; on compte combien de « paquets » de $6{,}02 \times 10^{23}$ atomes contient le ballon.
2. **Calculer** : $n = \dfrac{9{,}03 \times 10^{23}}{6{,}02 \times 10^{23}} = 1{,}50$ mol (figure).
3. **Contrôler** : le ballon contient plus de $6{,}02 \times 10^{23}$ atomes, donc plus d'une mole : $1{,}50$ mol est cohérent.

::: resultat
$n(\text{He}) = 1{,}50$ mol.
:::

::: attention Erreur fréquente
Multiplier par $N_A$ au lieu de diviser : on obtiendrait $5{,}44 \times 10^{47}$ mol, un résultat absurde ; on divise pour passer des entités aux moles.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les atomes d'une mole de molécules",
        "partie": _P[2],
        "enonce": r"Une mole de protoxyde d'azote $\text{N}_2\text{O}$, un gaz utilisé en anesthésie, contient $6{,}02 \times 10^{23}$ atomes d'azote.",
        "reponse": False,
        "explication": r"""1. **Les molécules** : une mole de $\text{N}_2\text{O}$ contient $6{,}02 \times 10^{23}$ molécules.
2. **Les atomes d'azote** : chaque molécule en porte $2$ ; une mole de molécules contient donc $2$ mol d'atomes d'azote (figure).
3. **Calculer** : $2 \times 6{,}02 \times 10^{23} = 1{,}20 \times 10^{24}$ atomes d'azote.

::: resultat
Faux : une mole de $\text{N}_2\text{O}$ contient $1{,}20 \times 10^{24}$ atomes d'azote, soit $2$ mol.
:::

::: attention Erreur fréquente
Oublier l'indice : $6{,}02 \times 10^{23}$ est le nombre de **molécules** ; le nombre d'atomes d'azote est deux fois plus grand.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "De la masse aux moles",
        "partie": _P[3],
        "enonce": r"Une petite plaque de zinc, fixée sur une pièce en acier pour la protéger de la rouille, a une masse de $4{,}36$ g. Quelle quantité de matière de zinc contient-elle, en mol ? Données : $m_{\text{Zn}} = 1{,}09 \times 10^{-25}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.",
        "nature": "nombre",
        "reponses": ["0,0664"],
        "acceptees": ["0,0664", "0,066", "6,64×10^(-2)"],
        "refusees": ["66,4", "4,0×10^22", "15,1", "0,664"],
        "tolerance": 0.0006,
        "unite": "mol",
        "placeholder": "quantité",
        "explication": r"""1. **Convertir** : $m = 4{,}36$ g $= 4{,}36 \times 10^{-3}$ kg.
2. **Le nombre d'atomes** : $N = \dfrac{4{,}36 \times 10^{-3}}{1{,}09 \times 10^{-25}} = 4{,}00 \times 10^{22}$ (figure).
3. **La quantité de matière** : $n = \dfrac{4{,}00 \times 10^{22}}{6{,}02 \times 10^{23}} = 6{,}64 \times 10^{-2}$ mol, soit $0{,}0664$ mol.

::: resultat
$n(\text{Zn}) = 0{,}0664$ mol.
:::

::: attention Erreur fréquente
Laisser la masse en grammes : on trouverait $66{,}4$ mol, mille fois trop ; quelques grammes de métal correspondent à quelques centièmes de mole.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des moles à la masse",
        "partie": _P[3],
        "enonce": r"Une médaille contient $0{,}15$ mol d'argent. Remettre dans l'ordre les étapes du calcul de sa masse d'argent.",
        "etapes": [
            r"Relever les données : $n = 0{,}15$ mol et $m_{\text{Ag}} = 1{,}79 \times 10^{-25}$ kg",
            r"Calculer le nombre d'atomes : $N = n \times N_A$",
            r"Calculer la masse : $m = N \times m_{\text{Ag}}$, en kg",
            "Convertir la masse en grammes",
            "Contrôler l'ordre de grandeur : quelques grammes",
        ],
        "explication": r"""1. **Des moles aux atomes** : $N = 0{,}15 \times 6{,}02 \times 10^{23} = 9{,}03 \times 10^{22}$ atomes (figure).
2. **Des atomes à la masse** : $m = 9{,}03 \times 10^{22} \times 1{,}79 \times 10^{-25} = 1{,}62 \times 10^{-2}$ kg, puis $m = 16$ g.
3. **Contrôler** : $16$ g pour une médaille, c'est plausible ; un résultat en tonnes ou en microgrammes signalerait une erreur.

::: resultat
Relever, calculer $N$, calculer $m$ en kg, convertir en g, contrôler : la médaille contient $16$ g d'argent.
:::

::: attention Erreur fréquente
Multiplier directement $n$ par la masse d'un atome : on oublie $N_A$ et l'on trouve $2{,}7 \times 10^{-26}$ kg, la masse de quelques atomes seulement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La caféine d'une tasse",
        "partie": _P[3],
        "enonce": r"Une tasse de café contient environ $80$ mg de caféine $\text{C}_8\text{H}_{10}\text{N}_4\text{O}_2$. Une molécule de caféine a une masse de $3{,}22 \times 10^{-25}$ kg ; une molécule d'eau, $2{,}99 \times 10^{-26}$ kg. Cocher les affirmations vraies.",
        "choix": [
            "Une molécule de caféine contient $24$ atomes.",
            r"La masse de caféine vaut $m = 8{,}0 \times 10^{-2}$ kg.",
            r"La tasse contient environ $4{,}1 \times 10^{-4}$ mol de caféine.",
            "$80$ mg d'eau contiennent moins de molécules que $80$ mg de caféine.",
            "Une mole de caféine contient $4$ mol d'atomes d'azote.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La molécule** : $8 + 10 + 4 + 2 = 24$ atomes (vrai) ; chaque molécule porte $4$ atomes d'azote, donc une mole de caféine contient $4$ mol d'atomes d'azote (vrai).
2. **La quantité de matière** : $80$ mg $= 8{,}0 \times 10^{-5}$ kg, et non $8{,}0 \times 10^{-2}$ kg (faux) ; $N = \dfrac{8{,}0 \times 10^{-5}}{3{,}22 \times 10^{-25}} = 2{,}5 \times 10^{20}$ et $n = \dfrac{2{,}5 \times 10^{20}}{6{,}02 \times 10^{23}} = 4{,}1 \times 10^{-4}$ mol (vrai) (figure).
3. **Comparer avec l'eau** : une molécule d'eau est environ $11$ fois plus légère ; dans la même masse, il y en a $11$ fois plus (faux).

::: resultat
Vraies : $24$ atomes ; environ $4{,}1 \times 10^{-4}$ mol de caféine ; $4$ mol d'atomes d'azote par mole de caféine.
:::

::: attention Erreur fréquente
Convertir $80$ mg en $8{,}0 \times 10^{-2}$ kg : $1$ mg $= 10^{-3}$ g $= 10^{-6}$ kg ; donc $80$ mg $= 8{,}0 \times 10^{-5}$ kg.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : masse d'une mole et Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Masse d'une mole d'atomes",
        "partie": _P[4],
        "enonce": r"Les tubes lumineux de certaines enseignes contiennent du néon. Quelle est la masse d'une mole d'atomes de néon ? Données : $m_{\text{Ne}} = 3{,}35 \times 10^{-26}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.",
        "choix": [
            "$20{,}2$ g",
            r"$2{,}02 \times 10^{-2}$ g",
            r"$3{,}35 \times 10^{-26}$ g",
            r"$5{,}56 \times 10^{-50}$ g",
        ],
        "bonne": 0,
        "explication": r"""1. **La relation** : la masse d'une mole est $N_A \times m_{\text{entité}}$ : on additionne $6{,}02 \times 10^{23}$ fois la masse d'un atome.
2. **Calculer** : $6{,}02 \times 10^{23} \times 3{,}35 \times 10^{-26} = 2{,}02 \times 10^{-2}$ kg (figure).
3. **Convertir** : $2{,}02 \times 10^{-2}$ kg $= 20{,}2$ g.

::: resultat
Une mole de néon a une masse de $20{,}2$ g.
:::

::: attention Erreur fréquente
Écrire $2{,}02 \times 10^{-2}$ g : le calcul avec $m_{\text{Ne}}$ en kilogrammes donne des kilogrammes ; il reste à multiplier par $1\,000$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une mole n'est pas une masse",
        "partie": _P[4],
        "enonce": r"Une mole de plomb a une masse de $207$ g, une mole d'aluminium $27{,}0$ g : la mole de plomb contient donc plus d'atomes.",
        "reponse": False,
        "explication": r"""1. **La définition** : une mole contient toujours $6{,}02 \times 10^{23}$ entités, quelle que soit l'espèce.
2. **Les deux échantillons** : une mole de plomb et une mole d'aluminium contiennent chacune $6{,}02 \times 10^{23}$ atomes (figure).
3. **Expliquer l'écart de masse** : un atome de plomb ($3{,}44 \times 10^{-25}$ kg) est environ $8$ fois plus lourd qu'un atome d'aluminium ($4{,}48 \times 10^{-26}$ kg) ; la mole de plomb est donc environ $8$ fois plus lourde.

::: resultat
Faux : les deux moles contiennent le même nombre d'atomes, $6{,}02 \times 10^{23}$ ; seuls les atomes de plomb sont plus lourds.
:::

::: attention Erreur fréquente
Confondre la mole avec une masse : une mole est un nombre d'entités ; sa masse change d'une espèce à l'autre.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse d'une mole de molécules",
        "partie": _P[4],
        "enonce": r"Le gaz naturel contient un peu d'éthane $\text{C}_2\text{H}_6$ (figure). Calculer la masse d'une mole d'éthane, en grammes. Données : $m_{\text{C}} = 1{,}99 \times 10^{-26}$ kg ; $m_{\text{H}} = 1{,}67 \times 10^{-27}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["30,0"],
        "acceptees": ["30,0", "30", "29,99"],
        "refusees": ["0,030", "25,0", "24,0", "84,3"],
        "tolerance": 0.15,
        "unite": "g",
        "placeholder": "masse",
        "explication": r"""1. **Masse d'une molécule** : $2 \times 1{,}99 \times 10^{-26} + 6 \times 1{,}67 \times 10^{-27} = 3{,}98 \times 10^{-26} + 1{,}00 \times 10^{-26} = 4{,}98 \times 10^{-26}$ kg (figure).
2. **Masse d'une mole** : $6{,}02 \times 10^{23} \times 4{,}98 \times 10^{-26} = 3{,}00 \times 10^{-2}$ kg.
3. **Convertir** : $3{,}00 \times 10^{-2}$ kg $= 30{,}0$ g.

::: resultat
Une mole d'éthane a une masse de $30{,}0$ g.
:::

::: attention Erreur fréquente
Compter un seul atome d'hydrogène : on trouverait $25{,}0$ g ; l'indice $6$ indique six atomes H dans chaque molécule.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des gaz et leurs moles",
        "partie": _P[4],
        "enonce": r"Masses des atomes : H $1{,}67 \times 10^{-27}$ kg ; He $6{,}65 \times 10^{-27}$ kg ; N $2{,}33 \times 10^{-26}$ kg ; Ar $6{,}63 \times 10^{-26}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$. Associer chaque gaz à la masse d'une mole de ses entités.",
        "gauche": [r"dihydrogène $\text{H}_2$", r"hélium $\text{He}$", r"diazote $\text{N}_2$", r"argon $\text{Ar}$"],
        "droite": ["$2{,}01$ g", "$4{,}00$ g", "$28{,}1$ g", "$39{,}9$ g"],
        "explication": r"""1. **Les entités** : le dihydrogène et le diazote sont formés de molécules de $2$ atomes ; l'hélium et l'argon d'atomes isolés.
2. **Masse d'une mole** : $N_A \times m_{\text{entité}}$ ; par exemple $6{,}02 \times 10^{23} \times 2 \times 1{,}67 \times 10^{-27} = 2{,}01 \times 10^{-3}$ kg $= 2{,}01$ g pour $\text{H}_2$ (figure).
3. **Les autres** : hélium $4{,}00$ g ; diazote $6{,}02 \times 10^{23} \times 2 \times 2{,}33 \times 10^{-26}$ kg $= 28{,}1$ g ; argon $39{,}9$ g.

::: resultat
$\text{H}_2$ → $2{,}01$ g ; $\text{He}$ → $4{,}00$ g ; $\text{N}_2$ → $28{,}1$ g ; $\text{Ar}$ → $39{,}9$ g.
:::

::: attention Erreur fréquente
Oublier le $2$ de $\text{H}_2$ ou de $\text{N}_2$ : on trouverait $1{,}01$ g pour le dihydrogène et $14{,}0$ g pour le diazote, deux fois trop peu.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des moles aux grammes en Python",
        "partie": _P[5],
        "enonce": r"""Le silicium des puces électroniques est formé d'atomes de masse $4{,}66 \times 10^{-26}$ kg. On exécute ce programme.

```python
NA = 6.02e23
m_atome = 4.66e-26
for n in [0.5, 1, 2]:
    N = n * NA
    m = N * m_atome
    print(n, round(m * 1000, 1))
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme calcule des masses à partir de quantités de matière.",
            "Pour `n = 0.5`, il affiche `0.5 14.0`.",
            "Les masses affichées sont en kilogrammes.",
            "Les lignes `1 28.1` et `2 56.1` montrent que la masse double quand la quantité de matière double.",
            "Pour `n = 1`, la valeur affichée est le nombre d'atomes d'une mole de silicium.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Ce que calcule la boucle** : pour chaque quantité `n`, elle calcule `N = n * NA` puis `m = N * m_atome` : des masses à partir de quantités de matière (vrai).
2. **Les affichages** : `m` est en kg ; `m * 1000` la convertit en grammes, arrondie au dixième ; les masses affichées sont donc en grammes, pas en kilogrammes (faux). On lit `0.5 14.0`, `1 28.1` et `2 56.1` (vrai) (figure).
3. **Interpréter** : $56{,}1 \approx 2 \times 28{,}1$ : la masse est proportionnelle à la quantité de matière (vrai) ; pour `n = 1`, `28.1` est la masse d'une mole en grammes, pas un nombre d'atomes (faux).

::: resultat
Vraies : le programme calcule des masses à partir de quantités de matière ; il affiche `0.5 14.0` ; la masse double quand $n$ double.
:::

::: attention Erreur fréquente
Prendre `round(m * 1000, 1)` pour une masse en kilogrammes : le facteur `1000` convertit les kilogrammes en grammes.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Masse d'une entité, nombre d'entités",
        "intro": "Masse d'une molécule et d'un ion, nombre d'atomes ou de molécules dans un échantillon.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La mole, de la masse à la quantité de matière",
        "intro": "Constante d'Avogadro, atomes d'une mole de molécules, masse et quantité de matière dans les deux sens.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Masse d'une mole et Python",
        "intro": "Combien de grammes pour une mole d'atomes ou de molécules, et un programme qui passe des moles aux grammes.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
