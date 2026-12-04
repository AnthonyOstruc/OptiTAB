# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Corps purs et mélanges » (physique-chimie Seconde, notion 499).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à IV du cours (cours_501.txt) ; quiz _P[0:1], _P[1:2], _P[2:4].
Données différentes du cours, des exercices et de la fiche : sable dans l'eau, glace d'eau distillée, liste de six
produits (diamant, extincteur), diazote liquide, eau et pétrole, eau et acétone, dichlorométhane (1,33 g/mL) ; lest
en plomb (56,5 g ; 40,0 → 45,0 mL) ; chromatogramme d'une encre noire (D = 8,0 cm) ; 350 L d'air ; confiture
(270 g dans 450 g) ; pièce de 10 centimes (4,10 g, 89 % de cuivre) ; quatre pourcentages ; programme sur l'air.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_499", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 499,
    "titre": "Corps purs et mélanges",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : corps purs et mélanges
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Mélange hétérogène",
        "partie": _P[0],
        "enonce": r"Lequel de ces mélanges est hétérogène ?",
        "choix": ["du sable dans de l'eau", "de l'eau salée", "du sirop de grenadine dilué dans l'eau", "l'air sec"],
        "bonne": 0,
        "explication": r"""1. **La définition** : un mélange est hétérogène quand on y distingue au moins deux constituants à l'œil nu.
2. **Le sable dans l'eau** : les grains restent visibles et tombent au fond du récipient (figure).
3. **Les autres** : le sel et le sirop se dissolvent dans l'eau, et les gaz de l'air se mélangent ; on n'y distingue rien, ce sont des mélanges homogènes.

::: resultat
Le sable dans l'eau est un mélange hétérogène.
:::

::: attention Erreur fréquente
Croire qu'un mélange coloré, comme le sirop dilué, est hétérogène : la couleur est uniforme dans tout le verre, on n'y distingue pas les constituants ; il est homogène.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Corps pur et état physique",
        "partie": _P[0],
        "enonce": r"La glace obtenue en congelant de l'eau distillée est un corps pur.",
        "reponse": True,
        "explication": r"""1. **Le point de départ** : l'eau distillée est un corps pur, constitué d'une seule espèce chimique, l'eau $\ce{H2O}$.
2. **La congélation** : c'est un changement d'état ; les molécules d'eau s'immobilisent les unes contre les autres, mais restent des molécules d'eau (figure).
3. **Conclure** : la glace ne contient toujours qu'une seule espèce chimique ; c'est un corps pur, à l'état solide.

::: resultat
Vrai : la glace d'eau distillée est un corps pur.
:::

::: attention Erreur fréquente
Croire qu'un changement d'état crée une nouvelle espèce : l'état (solide, liquide, gaz) change, pas les molécules.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Reconnaître les corps purs",
        "partie": _P[0],
        "enonce": r"Combien de corps purs compte cette liste : eau distillée, air, diamant (carbone), eau de mer, dioxyde de carbone d'un extincteur, vinaigre ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "4", "6", "1"],
        "tolerance": 0,
        "placeholder": "nombre de corps purs",
        "explication": r"""1. **Le critère** : un corps pur ne contient qu'une seule espèce chimique.
2. **Les corps purs** : l'eau distillée (eau), le diamant (carbone) et le dioxyde de carbone de l'extincteur ; soit $3$ (figure).
3. **Les mélanges** : l'air (diazote, dioxygène, argon…), l'eau de mer (eau, sels dissous…) et le vinaigre (eau, acide éthanoïque…).

::: resultat
La liste compte $3$ corps purs.
:::

::: attention Erreur fréquente
Compter l'air ou l'eau de mer parce qu'ils sont « naturels » ou d'aspect homogène : pour le chimiste, « pur » veut dire « une seule espèce chimique », pas « naturel ».
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Classer des échantillons",
        "partie": _P[0],
        "enonce": r"Associer chaque échantillon à sa description.",
        "gauche": [
            "le diazote liquide d'un flacon isotherme",
            "l'air d'un pneu",
            "de l'eau et du pétrole",
            "de l'eau et de l'acétone",
        ],
        "droite": [
            "corps pur",
            "mélange homogène de gaz",
            "mélange hétérogène : deux couches",
            "mélange homogène de deux liquides miscibles",
        ],
        "explication": r"""1. **Une ou plusieurs espèces** : le diazote liquide ne contient que du diazote $\ce{N2}$, c'est un corps pur ; l'air est un mélange de gaz (diazote, dioxygène, argon…), homogène.
2. **Deux liquides** : le pétrole n'est pas miscible avec l'eau, il forme une couche au-dessus ; l'acétone se mélange à l'eau en une seule phase, ces liquides sont miscibles (figure).
3. **Conclure** : corps pur ; mélange homogène de gaz ; mélange hétérogène ; mélange homogène de liquides miscibles.

::: resultat
Diazote liquide → corps pur ; air → mélange homogène de gaz ; eau et pétrole → deux couches ; eau et acétone → liquides miscibles.
:::

::: attention Erreur fréquente
Croire que le diazote liquide est un mélange parce qu'il vient de l'air : on l'a séparé des autres gaz ; le flacon ne contient plus qu'une seule espèce.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux liquides non miscibles",
        "partie": _P[0],
        "enonce": r"Dans une ampoule à décanter, on verse de l'eau ($1{,}00$ g/mL) et du dichlorométhane ($1{,}33$ g/mL), un liquide incolore non miscible avec l'eau, puis on agite. Cocher les affirmations vraies.",
        "choix": [
            "Le dichlorométhane forme la couche du bas.",
            "Après agitation, le mélange reste homogène.",
            "Pour repérer la couche d'eau, on peut ajouter quelques gouttes d'eau : elles rejoignent cette couche.",
            "Un liquide limpide et incolore est forcément un corps pur.",
            "Au repos, les deux liquides se séparent de nouveau en deux couches.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La position des couches** : le liquide le plus dense se place en dessous ; $1{,}33 > 1{,}00$, donc le dichlorométhane forme la couche du bas (vrai) (figure).
2. **Non miscibles** : l'agitation ne fait que disperser des gouttes ; au repos, les deux couches se reforment (vrai), et le mélange est hétérogène (faux). Les gouttes d'eau ajoutées rejoignent la couche aqueuse (vrai).
3. **L'aspect ne suffit pas** : l'eau et le dichlorométhane sont tous deux limpides et incolores ; un mélange homogène aussi peut l'être (faux).

::: resultat
Vraies : le dichlorométhane forme la couche du bas ; les gouttes d'eau ajoutées rejoignent la couche d'eau ; au repos, les deux couches se reforment.
:::

::: attention Erreur fréquente
Placer l'eau en dessous « parce que l'eau est toujours au fond » : c'est la masse volumique qui décide ; ici, l'eau est la moins dense des deux et flotte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : identifier une espèce chimique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Test d'un gaz",
        "partie": _P[1],
        "enonce": r"On approche une bûchette incandescente (sans flamme) de l'ouverture d'un tube rempli d'un gaz incolore : elle se rallume. Quel est ce gaz ?",
        "choix": ["le dioxygène", "le dioxyde de carbone", "le dihydrogène", "le diazote"],
        "bonne": 0,
        "explication": r"""1. **Le test** : le dioxygène entretient les combustions ; une bûchette incandescente s'y rallume (figure).
2. **Les autres gaz** : le dioxyde de carbone se reconnaît à l'eau de chaux, qu'il trouble ; le dihydrogène produit une petite détonation à l'approche d'une flamme.
3. **Conclure** : le gaz du tube est du dioxygène.

::: resultat
C'est le dioxygène.
:::

::: attention Erreur fréquente
Penser au dihydrogène parce qu'il « brûle » : son test se fait avec une flamme et donne une détonation ; la bûchette qui se rallume caractérise le dioxygène.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Palier de changement d'état",
        "partie": _P[1],
        "enonce": r"Pendant toute sa solidification, la température d'un liquide passe de $-1$ °C à $-6$ °C. Ce liquide est un corps pur.",
        "reponse": False,
        "explication": r"""1. **La propriété** : sous une pression donnée, un corps pur se solidifie à température constante ; sa courbe de refroidissement présente un palier.
2. **Ici** : la température baisse de $5$ °C pendant la solidification ; il n'y a pas de palier (figure).
3. **Conclure** : ce liquide est un mélange, et non un corps pur.

::: resultat
Faux : sans palier de température, c'est un mélange.
:::

::: attention Erreur fréquente
Croire que tout liquide qui gèle est un corps pur : un mélange gèle aussi, mais sa température continue de varier pendant la solidification.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse volumique d'un solide",
        "partie": _P[1],
        "enonce": r"Un lest de plongée a une masse de $56{,}5$ g. Plongé dans une éprouvette contenant $40{,}0$ mL d'eau, il fait monter le niveau à $45{,}0$ mL. Calculer sa masse volumique, en g/cm³.",
        "nature": "nombre",
        "reponses": ["11,3"],
        "acceptees": ["11,3", "11,30", "56,5/5"],
        "refusees": ["1,41", "1,26", "0,0885", "5", "282,5"],
        "tolerance": 0.05,
        "unite": "g/cm³",
        "placeholder": "masse volumique",
        "explication": r"""1. **Le volume du lest** : c'est le volume d'eau déplacé, $V = 45{,}0 - 40{,}0 = 5{,}0$ mL, soit $5{,}0$ cm³ (figure).
2. **Le calcul** : $\rho = \dfrac{m}{V} = \dfrac{56{,}5}{5{,}0} = 11{,}3$ g/cm³.
3. **Interpréter** : c'est la masse volumique du plomb, le métal habituel des lests de plongée.

::: resultat
$\rho = 11{,}3$ g/cm³.
:::

::: attention Erreur fréquente
Diviser par le niveau lu sur l'éprouvette ($\frac{56{,}5}{45{,}0} \approx 1{,}26$) : le volume du solide est la **différence** des deux niveaux, pas le niveau final.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Protocole de chromatographie",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les étapes d'une chromatographie sur couche mince.",
        "etapes": [
            "Tracer au crayon la ligne de dépôt, à environ 1 cm du bas de la plaque.",
            "Déposer une petite goutte de chaque échantillon sur la ligne de dépôt.",
            "Placer la plaque dans la cuve fermée, l'éluant restant sous la ligne de dépôt.",
            "Retirer la plaque avant que l'éluant n'atteigne le haut, et marquer le front.",
            "Révéler les taches incolores sous une lampe ultraviolette et les entourer.",
        ],
        "explication": r"""1. **Préparer la plaque** : on trace d'abord la ligne de dépôt au crayon (l'encre d'un stylo migrerait), puis on y dépose les échantillons (figure).
2. **Éluer** : la plaque va dans la cuve, ligne de dépôt **au-dessus** de l'éluant ; on la retire quand l'éluant approche du haut, et l'on marque aussitôt le front, qui sèche vite.
3. **Révéler** : on fait apparaître les taches incolores, sous ultraviolet ou dans des vapeurs de diiode.

::: resultat
Tracer → déposer → éluer → marquer le front → révéler.
:::

::: attention Erreur fréquente
Plonger la ligne de dépôt dans l'éluant : les dépôts se dissolvent dans la cuve au lieu de migrer sur la plaque.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un chromatogramme",
        "partie": _P[1],
        "enonce": r"On a réalisé la chromatographie de l'encre N d'un feutre noir et de trois encres pures : jaune J, rouge R et bleue B (figure). L'éluant a parcouru $D = 8{,}0$ cm ; les taches de N sont à $2{,}0$ cm et à $6{,}0$ cm de la ligne de dépôt. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "L'encre N est un mélange.",
            "L'encre N contient l'encre rouge R.",
            r"Le rapport frontal de la tache haute de N vaut $0{,}75$.",
            r"Le rapport frontal de la tache basse de N vaut $4{,}0$.",
            "L'encre N contient les encres J et B.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Compter les taches** : le dépôt N donne deux taches ; N contient au moins deux espèces, c'est un mélange (vrai).
2. **Comparer les hauteurs** : ses taches sont à la hauteur de celles de J et de B, pas de celle de R ; N contient J et B (vrai), pas R (faux) (figure).
3. **Les rapports frontaux** : $R_f = \dfrac{d}{D}$, soit $\dfrac{6{,}0}{8{,}0} = 0{,}75$ pour la tache haute (vrai) et $\dfrac{2{,}0}{8{,}0} = 0{,}25$ pour la tache basse ; $4{,}0$ est l'inverse, impossible pour un $R_f$ (faux).

::: resultat
Vraies : l'encre N est un mélange ; le rapport frontal de sa tache haute vaut $0{,}75$ ; elle contient les encres J et B.
:::

::: attention Erreur fréquente
Comparer les taches de deux plaques différentes, ou mesurer depuis le bas de la plaque : les distances se mesurent depuis la ligne de dépôt, et l'on ne compare des hauteurs que sur une même plaque.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : composition d'un mélange, Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Composition de l'air",
        "partie": _P[2],
        "enonce": r"Quel volume de diazote contiennent $350$ L d'air ?",
        "choix": [r"$273$ L", r"$73{,}5$ L", r"$78$ L", r"$449$ L"],
        "bonne": 0,
        "explication": r"""1. **La composition de l'air** : environ $78\ \%$ de diazote, $21\ \%$ de dioxygène et $1\ \%$ d'autres gaz, en volume.
2. **Le calcul** : $V = 350 \times \dfrac{78}{100} = 273$ L (figure).
3. **Contrôle** : le diazote occupe un peu plus des trois quarts du volume, et $273$ L est bien un peu plus que $\frac{3}{4} \times 350 \approx 263$ L.

::: resultat
$350$ L d'air contiennent $273$ L de diazote.
:::

::: attention Erreur fréquente
Prendre le pourcentage du dioxygène ($73{,}5$ L) : le gaz majoritaire de l'air est le diazote, pas le dioxygène.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pourcentage en masse",
        "partie": _P[2],
        "enonce": r"Un pot de $450$ g de confiture contient $270$ g de sucre. Le pourcentage en masse de sucre de cette confiture vaut $60\ \%$.",
        "reponse": True,
        "explication": r"""1. **La formule** : $w = \dfrac{m_{\text{sucre}}}{m_{\text{confiture}}} \times 100$, les deux masses dans la même unité.
2. **Le calcul** : $w = \dfrac{270}{450} \times 100 = 60\ \%$ (figure).
3. **Contrôle** : le reste de la confiture (fruits, eau…) représente $450 - 270 = 180$ g, soit $40\ \%$ ; $60 + 40 = 100$.

::: resultat
Vrai : $w = 60\ \%$.
:::

::: attention Erreur fréquente
Diviser la masse de sucre par la masse du reste ($\frac{270}{180} = 150\ \%$) : on divise toujours par la masse du **mélange entier**.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse d'un constituant",
        "partie": _P[2],
        "enonce": r"Une pièce de $10$ centimes d'euro a une masse de $4{,}10$ g. Son alliage contient $89\ \%$ de cuivre en masse. Calculer la masse de cuivre de la pièce, en grammes (à $0{,}01$ g près).",
        "nature": "nombre",
        "reponses": ["3,65"],
        "acceptees": ["3,65", "3,649", "4,1*0,89"],
        "refusees": ["4,61", "0,45", "365", "0,89", "364,9"],
        "tolerance": 0.01,
        "unite": "g",
        "placeholder": "masse de cuivre",
        "explication": r"""1. **La relation** : $m_{\text{cuivre}} = m_{\text{pièce}} \times \dfrac{w}{100}$.
2. **Le calcul** : $m_{\text{cuivre}} = 4{,}10 \times \dfrac{89}{100} \approx 3{,}65$ g (figure).
3. **Contrôle** : les autres métaux de l'alliage (aluminium, zinc, étain) représentent $11\ \%$, soit $4{,}10 - 3{,}65 = 0{,}45$ g.

::: resultat
La pièce contient environ $3{,}65$ g de cuivre.
:::

::: attention Erreur fréquente
Multiplier par $89$ au lieu de $\dfrac{89}{100}$ ($365$ g) : la masse d'un constituant ne peut pas dépasser celle du mélange.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer des pourcentages",
        "partie": _P[2],
        "enonce": r"Associer chaque mélange au pourcentage du constituant cité.",
        "gauche": [
            r"$24$ g de sel dans $300$ g d'eau salée (en masse)",
            r"$9$ L de dioxygène dans $30$ L d'un mélange gazeux (en volume)",
            r"$0{,}24$ kg d'étain dans $2{,}0$ kg de bronze (en masse)",
            r"$6{,}25$ mL d'éthanol dans $125$ mL de cidre (en volume)",
        ],
        "droite": [r"$8\ \%$", r"$30\ \%$", r"$12\ \%$", r"$5\ \%$"],
        "explication": r"""1. **Masses** : $\dfrac{24}{300} \times 100 = 8\ \%$ ; pour le bronze, les deux masses sont en kilogrammes, $\dfrac{0{,}24}{2{,}0} \times 100 = 12\ \%$.
2. **Volumes** : $\dfrac{9}{30} \times 100 = 30\ \%$ et $\dfrac{6{,}25}{125} \times 100 = 5\ \%$ (figure).
3. **Contrôle** : chaque pourcentage est inférieur à $100\ \%$, puisque le constituant fait partie du mélange.

::: resultat
Sel → $8\ \%$ ; dioxygène → $30\ \%$ ; étain → $12\ \%$ ; éthanol → $5\ \%$.
:::

::: attention Erreur fréquente
Mélanger les unités : $\frac{0{,}24}{2\,000}$ (kilogrammes divisés par grammes) donnerait $0{,}012\ \%$ ; les deux grandeurs doivent être dans la même unité.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un programme sur l'air",
        "partie": _P[3],
        "enonce": r"""On considère le programme suivant.

```python
volumes = {"diazote": 390.0,
           "dioxygène": 105.0,
           "argon": 5.0}
total = sum(volumes.values())
for nom in volumes:
    x = volumes[nom] / total * 100
    print(nom, round(x, 1))
```

Cocher les affirmations vraies.""",
        "choix": [
            r"La variable `total` vaut $500{,}0$.",
            r"Le programme affiche `dioxygène 21.0`.",
            r"Le programme calcule des pourcentages en masse.",
            r"La somme des trois valeurs affichées vaut $100$.",
            r"Si l'on remplace `105.0` par `110.0`, le pourcentage de diazote affiché ne change pas.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le total** : `sum` additionne les valeurs du dictionnaire, $390{,}0 + 105{,}0 + 5{,}0 = 500{,}0$ (vrai).
2. **Les affichages** : $\frac{390{,}0}{500{,}0} \times 100 = 78{,}0$, $\frac{105{,}0}{500{,}0} \times 100 = 21{,}0$ (vrai) et $\frac{5{,}0}{500{,}0} \times 100 = 1{,}0$, dont la somme vaut $100$ (vrai) : on retrouve la composition de l'air (figure). Ce sont des **volumes** divisés par un volume total : des pourcentages en volume (faux).
3. **Une modification** : avec `110.0`, le total devient $505{,}0$ et le diazote ne représente plus que $\frac{390{,}0}{505{,}0} \times 100 \approx 77{,}2$ ; tous les pourcentages changent (faux).

::: resultat
Vraies : `total` vaut $500{,}0$ ; le programme affiche `dioxygène 21.0` ; la somme des trois valeurs affichées vaut $100$.
:::

::: attention Erreur fréquente
Croire qu'en changeant une seule valeur, seul son pourcentage change : le total change aussi, donc tous les pourcentages.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Corps purs et mélanges",
        "intro": "Corps pur ou mélange, homogène ou hétérogène, liquides miscibles ou non.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Identifier une espèce chimique",
        "intro": "Test d'un gaz, palier de changement d'état, masse volumique, chromatographie sur couche mince.",
        "duree": 7,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Composition d'un mélange",
        "intro": "Composition de l'air, pourcentages en masse et en volume, un programme Python.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
