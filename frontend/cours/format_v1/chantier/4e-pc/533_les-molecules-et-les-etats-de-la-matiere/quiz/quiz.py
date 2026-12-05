# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les molécules et les états de la matière » (PC 4e, notion 533).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (modèle particulaire, seringue, balance et courbes repris du cours).
Parties = les cinq sections de contenu du cours ; la section VI « Les erreurs à éviter » récapitule les pièges des
parties I à V : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (échelles, états), _P[2:3] (température et agitation), _P[3:5] (changements d'état, corps pur).
Données différentes du cours (goutte 0,05 mL et 1,7 × 10²¹ ; 3 × 10⁻¹⁰ m ; seringue 60 → 30 mL ; colorant 10 °C et
60 °C ; glaçon 20,0 g et flacon 54,3 g ; 1 L → 1,09 L, 100 mL → 109 mL ; tableau eau, éthanol, cyclohexane, fer ;
palier à 6,5 °C), des exercices (goutte ; cuisine 15 g ; seringues 60 mL de Théo ; cire 46,0 g, 59 → 51 mL ;
glaçons 2-8-16 min ; parfum 52,4 → 51,8 g ; buée −2 °C ; sel 10 g, −10 °C, −21 °C, −25 °C ; casserole 500 → 430 g,
mont Blanc 85 °C ; carboglace 200 g, 0,55 L, 130 cm³) et de la fiche.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_533", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 533,
    "titre": "Les molécules et les états de la matière",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : échelles et états
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Macroscopique ou microscopique",
        "partie": _P[0],
        "enonce": r"Noa décrit l’eau d’un verre. Laquelle de ses phrases se place à l’échelle microscopique ?",
        "choix": [
            r"Les molécules d’eau glissent les unes sur les autres.",
            r"Le verre contient $25$ cL d’eau.",
            r"L’eau du verre est à $18$ °C.",
            r"L’eau du verre a une masse de $250$ g.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’échelle macroscopique** : c’est ce que l’on voit et ce que l’on mesure : un volume ($25$ cL), une température ($18$ °C), une masse ($250$ g) (figure).
2. **L’échelle microscopique** : c’est celle des molécules, beaucoup trop petites pour être vues.
3. **La phrase microscopique** : « les molécules d’eau glissent les unes sur les autres » décrit les molécules ; c’est la seule.

::: resultat
« Les molécules d’eau glissent les unes sur les autres » se place à l’échelle microscopique.
:::

::: attention Erreur fréquente
Croire qu’une mesure précise est microscopique : un volume, une masse ou une température, même mesurés finement, restent des grandeurs macroscopiques.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reconnaître un état",
        "partie": _P[1],
        "enonce": r"La figure représente un échantillon avec le modèle des molécules. Affirmation : « C’est un gaz, car ses molécules sont en désordre. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Ce que montre le dessin** : les molécules sont en désordre, mais au contact les unes des autres et posées au fond du récipient (figure).
2. **Le gaz** : ses molécules sont très éloignées les unes des autres et occupent tout le récipient ; ce n’est pas le cas ici.
3. **La conclusion** : au contact et en désordre, c’est un liquide ; l’affirmation est fausse.

::: resultat
Faux : le dessin représente un liquide.
:::

::: attention Erreur fréquente
Reconnaître un gaz au seul désordre : le liquide aussi est en désordre ; ce qui distingue le gaz, c’est l’écartement des molécules.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Expliquer avec les molécules",
        "partie": _P[1],
        "enonce": r"Associer chaque observation à son explication par le modèle des molécules.",
        "gauche": [
            r"Le miel prend la forme du pot.",
            r"Un bloc de cuivre garde sa forme.",
            r"L’hélium occupe tout le ballon.",
            r"L’huile d’une seringue bouchée ne se comprime pas.",
        ],
        "droite": [
            r"Les molécules glissent les unes sur les autres.",
            r"Les molécules restent à leur place et vibrent.",
            r"Les molécules, très éloignées, se déplacent partout.",
            r"Les molécules sont déjà au contact.",
        ],
        "explication": r"""1. **Le miel, un liquide** : ses molécules sont au contact mais glissent les unes sur les autres ; il s’étale et prend la forme du pot (figure).
2. **Le cuivre, un solide** : ses molécules restent à leur place, rangées, et vibrent ; le bloc garde sa forme.
3. **L’hélium et l’huile** : les molécules d’un gaz sont très éloignées et se déplacent dans tout l’espace offert ; celles d’un liquide sont déjà au contact, on ne peut pas les rapprocher.

::: resultat
Miel : glissent ; cuivre : restent à leur place ; hélium : éloignées, partout ; huile : déjà au contact.
:::

::: attention Erreur fréquente
Expliquer qu’un liquide ne se comprime pas parce que ses molécules ne bougent pas : elles bougent, mais elles sont déjà au contact.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Aligner des molécules",
        "partie": _P[0],
        "enonce": r"Une molécule de vitamine C mesure environ $6 \times 10^{-10}$ m. Combien de molécules faut-il aligner pour obtenir une longueur de $3$ mm ? Donner la réponse en millions.",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5", "5,0"],
        "refusees": ["0,5", "50", "2", "18"],
        "unite": "millions",
        "placeholder": "nombre de millions",
        "explication": r"""1. **Même unité** : $3$ mm $= 3 \times 10^{-3}$ m (figure).
2. **Le nombre de molécules** : $\dfrac{3 \times 10^{-3}}{6 \times 10^{-10}} = 0{,}5 \times 10^{7} = 5 \times 10^{6}$.
3. **En millions** : $5 \times 10^{6} = 5\,000\,000$, soit $5$ millions de molécules.

::: resultat
Il faut aligner environ $5$ millions de molécules.
:::

::: attention Erreur fréquente
Diviser sans convertir les millimètres en mètres : les deux longueurs doivent être dans la même unité avant la division.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "On comprime de l’air",
        "partie": _P[1],
        "enonce": r"Une seringue bouchée contient $45$ mL d’air. On pousse le piston jusqu’à $15$ mL (figure). Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Le nombre de molécules d’air ne change pas.",
            r"Les molécules d’air deviennent plus petites.",
            r"La masse d’air enfermée ne change pas.",
            r"Le volume occupé par l’air est divisé par $3$.",
            r"Avec de l’eau à la place de l’air, le piston descendrait aussi jusqu’à $15$ mL.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les molécules** : la seringue est bouchée, aucune molécule n’entre ni ne sort ; elles sont les mêmes, en même nombre (vrai), et la masse ne change pas (vrai) (figure).
2. **Le volume** : $\dfrac{45}{15} = 3$, le volume est divisé par $3$ (vrai) ; les molécules ne rétrécissent pas, elles se rapprochent dans le vide qui les séparait (faux pour « plus petites »).
3. **Avec de l’eau** : ses molécules sont déjà au contact, l’eau est pratiquement incompressible ; le piston ne s’enfoncerait presque pas (faux).

::: resultat
Vraies : même nombre de molécules ; même masse ; volume divisé par $3$.
:::

::: attention Erreur fréquente
Croire que l’air « disparaît » en partie quand on le comprime : les molécules sont toutes là, seulement plus serrées.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : température et agitation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Chauffer un gaz",
        "partie": _P[2],
        "enonce": r"On chauffe l’air enfermé dans un bocal fermé. Que font ses molécules ?",
        "choix": [
            r"Elles se déplacent plus vite.",
            r"Elles deviennent plus grosses.",
            r"Elles deviennent plus nombreuses.",
            r"Elles s’arrêtent de bouger.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’agitation** : les molécules d’un gaz se déplacent sans arrêt dans tout le récipient (figure).
2. **La température** : plus la température est élevée, plus les molécules sont agitées, c’est-à-dire plus elles bougent vite.
3. **Ce qui ne change pas** : le bocal est fermé, le nombre de molécules ne change pas ; leur taille non plus.

::: resultat
Les molécules se déplacent plus vite.
:::

::: attention Erreur fréquente
Penser que le chauffage ajoute des molécules : dans un récipient fermé, seules leur vitesse et leur agitation changent.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Classer selon l’agitation",
        "partie": _P[2],
        "enonce": r"Ranger ces échantillons d’eau, des molécules les moins agitées aux plus agitées.",
        "etapes": [
            r"un glaçon à $-18$ °C",
            r"l’eau d’une carafe à $12$ °C",
            r"le thé d’une tasse à $65$ °C",
            r"la vapeur d’eau d’une bouilloire à $100$ °C",
        ],
        "explication": r"""1. **Le critère** : plus la température est élevée, plus les molécules sont agitées ; il suffit de ranger les températures (figure).
2. **Les températures dans l’ordre** : $-18$ °C $< 12$ °C $< 65$ °C $< 100$ °C.
3. **Les états** : les molécules de la glace vibrent sur place, celles de l’eau liquide glissent, celles de la vapeur se déplacent très vite dans tout l’espace.

::: resultat
Glaçon à $-18$ °C ; carafe à $12$ °C ; thé à $65$ °C ; vapeur à $100$ °C.
:::

::: attention Erreur fréquente
Croire que les molécules de la glace sont immobiles : même à $-18$ °C, elles vibrent sur place, moins fort qu’à $0$ °C.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux glaçons",
        "partie": _P[2],
        "enonce": r"Deux glaçons sont l’un à $-5$ °C, l’autre à $-18$ °C. Affirmation : « Les molécules du glaçon à $-5$ °C vibrent plus fort que celles du glaçon à $-18$ °C. »",
        "reponse": True,
        "explication": r"""1. **Dans un solide** : les molécules restent à leur place, mais elles vibrent sur place (figure).
2. **La température** : $-5$ °C est une température plus élevée que $-18$ °C ; plus la température est élevée, plus les molécules sont agitées.
3. **La conclusion** : les molécules du glaçon à $-5$ °C vibrent plus fort ; l’affirmation est vraie.

::: resultat
Vrai : à $-5$ °C, les molécules vibrent plus fort qu’à $-18$ °C.
:::

::: attention Erreur fréquente
Comparer les nombres sans leur signe : $-5$ °C est plus chaud que $-18$ °C.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vitesse d’une molécule",
        "partie": _P[2],
        "enonce": r"À $20$ °C, une molécule de diazote de l’air se déplace en moyenne à environ $470$ m/s. Convertir cette vitesse en km/h.",
        "nature": "nombre",
        "reponses": ["1692"],
        "acceptees": ["1692", "1 692", "1692,0"],
        "refusees": ["130,6", "28,2", "470"],
        "unite": "km/h",
        "placeholder": "vitesse en km/h",
        "explication": r"""1. **En une heure** : $1$ h $= 3\,600$ s, donc la molécule parcourrait $470 \times 3\,600 = 1\,692\,000$ m en une heure (figure).
2. **En kilomètres** : $1\,692\,000$ m $= 1\,692$ km.
3. **La vitesse** : $1\,692$ km/h, plus vite qu’un avion de ligne ; mais elle change sans cesse de direction en heurtant les autres molécules.

::: resultat
Environ $1\,692$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ au lieu de multiplier ($130{,}6$) : pour passer des m/s aux km/h, on multiplie par $3{,}6$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’encre dans trois verres",
        "partie": _P[2],
        "enonce": r"On dépose sans remuer une goutte d’encre au fond de trois verres d’eau, à $5$ °C, $25$ °C et $70$ °C (figure). La couleur devient uniforme au bout de $4$ min, $15$ min et $40$ min, dans le désordre. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"Dans le verre à $70$ °C, la couleur devient uniforme en $4$ min.",
            r"Sans remuer, l’encre ne se mélangerait jamais à l’eau.",
            r"Les molécules d’eau sont plus agitées dans le verre à $70$ °C.",
            r"Dans le verre à $5$ °C, les molécules d’encre sont immobiles.",
            r"Dans un verre à $50$ °C, il faudrait entre $4$ et $15$ min.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’agitation** : plus l’eau est chaude, plus ses molécules sont agitées (vrai pour $70$ °C) et plus l’encre se répand vite : $70$ °C → $4$ min (vrai), $25$ °C → $15$ min, $5$ °C → $40$ min (figure).
2. **Sans remuer** : les molécules bougent sans arrêt, même à $5$ °C ; l’encre finit toujours par se répartir, plus lentement dans l’eau froide (faux pour « jamais » et pour « immobiles »).
3. **À $50$ °C** : entre $25$ °C et $70$ °C, l’agitation est intermédiaire ; la durée est entre $4$ min et $15$ min (vrai).

::: resultat
Vraies : $4$ min à $70$ °C ; molécules plus agitées à $70$ °C ; entre $4$ et $15$ min à $50$ °C.
:::

::: attention Erreur fréquente
Croire qu’il faut remuer pour mélanger : l’agitation des molécules suffit, c’est la diffusion ; remuer ne fait que l’accélérer.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : changements d'état, corps pur et mélange
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La rosée du matin",
        "partie": _P[3],
        "enonce": r"Le matin, des gouttes de rosée couvrent l’herbe : la vapeur d’eau de l’air est devenue liquide. Comment s’appelle ce changement d’état ?",
        "choix": [r"La liquéfaction.", r"La condensation.", r"La vaporisation.", r"La solidification."],
        "bonne": 0,
        "explication": r"""1. **Les états** : la vapeur d’eau est un gaz ; la rosée est de l’eau liquide (figure).
2. **Le passage** : gaz → liquide, c’est une liquéfaction ; il se produit quand la vapeur est refroidie, au contact de l’herbe froide.
3. **Les autres noms** : la condensation est le passage gaz → solide, la vaporisation liquide → gaz, la solidification liquide → solide.

::: resultat
C’est une liquéfaction.
:::

::: attention Erreur fréquente
Dire « condensation » pour la rosée : en physique-chimie, la condensation désigne le passage gaz → solide, comme le givre.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une gourde au congélateur",
        "partie": _P[3],
        "enonce": r"Une gourde contient $330$ mL d’eau pure. Sachant que $1$ L d’eau liquide donne $1{,}09$ L de glace, quel volume de glace obtient-on en la mettant au congélateur ? Donner la réponse en mL.",
        "nature": "nombre",
        "reponses": ["359,7"],
        "acceptees": ["359,7", "359.7"],
        "refusees": ["330", "302,8", "339"],
        "unite": "mL",
        "placeholder": "volume en mL",
        "explication": r"""1. **La règle** : en gelant, l’eau voit son volume multiplié par $1{,}09$ (figure).
2. **Le calcul** : $330 \times 1{,}09 = 359{,}7$ mL.
3. **L’interprétation** : les molécules d’eau, rangées dans la glace, sont un peu plus espacées que dans l’eau liquide ; la masse, elle, ne change pas.

::: resultat
On obtient $359{,}7$ mL de glace.
:::

::: attention Erreur fréquente
Penser que l’eau rétrécit en gelant, comme la plupart des corps ($302{,}8$ mL) : l’eau est une exception, son volume augmente.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’acétone dans un flacon fermé",
        "partie": _P[3],
        "enonce": r"Un flacon fermé contenant quelques gouttes d’acétone liquide est posé sur une balance, qui affiche $128{,}4$ g (figure). Toute l’acétone passe à l’état gazeux. Affirmation : « La balance affiche alors moins de $128{,}4$ g. »",
        "figure": "c3_enonce",
        "reponse": False,
        "explication": r"""1. **Le changement d’état** : l’acétone liquide devient gazeuse, c’est une vaporisation (figure).
2. **Le flacon fermé** : aucune molécule ne sort ; les molécules d’acétone, maintenant éloignées et réparties dans tout le flacon, sont toujours là, en même nombre.
3. **La masse** : elle se conserve ; la balance affiche toujours $128{,}4$ g, l’affirmation est fausse.

::: resultat
Faux : la balance affiche toujours $128{,}4$ g.
:::

::: attention Erreur fréquente
Croire qu’un gaz ne pèse rien parce qu’on ne le voit pas : les molécules de gaz ont une masse, et elles sont toutes restées dans le flacon.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Identifier un solide blanc",
        "partie": _P[4],
        "enonce": r"On chauffe un solide blanc et on trace sa courbe de température (figure). À l’aide du tableau, de quoi s’agit-il ?",
        "figure": "c4_enonce",
        "choix": [r"De l’acide stéarique.", r"De l’acide palmitique.", r"Du naphtalène.", r"De la paraffine."],
        "bonne": 0,
        "explication": r"""1. **Le palier** : la courbe est horizontale à $69$ °C, de $t = 3$ à $t = 9$ min ; pendant ce temps, le solide fond (figure).
2. **Corps pur** : un palier pendant le changement d’état montre que c’est un corps pur ; la paraffine, mélange qui fond entre $50$ et $60$ °C sans palier, est exclue.
3. **Le tableau** : l’espèce qui fond à $69$ °C est l’acide stéarique.

::: resultat
C’est de l’acide stéarique.
:::

::: attention Erreur fréquente
Lire la température de fin de courbe au lieu de celle du palier : c’est la température du palier qui identifie le corps pur.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux courbes de refroidissement",
        "partie": _P[4],
        "enonce": r"On refroidit deux liquides A et B jusqu’à leur solidification complète et on trace leurs courbes de température (figure). Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"Le liquide A est un corps pur.",
            r"Pendant le palier, A est à la fois liquide et solide.",
            r"Le liquide B est un corps pur, car il finit par devenir solide.",
            r"Pendant le palier, on a cessé de refroidir A.",
            r"Le liquide B contient plusieurs sortes de molécules.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La courbe A** : elle a un palier à $17$ °C, de $t = 4$ à $t = 12$ min : A est un corps pur (vrai) ; pendant le palier, il se solidifie peu à peu, liquide et solide coexistent (vrai) (figure).
2. **Le palier** : on continue de refroidir pendant tout le palier ; la température reste constante parce que le changement d’état a lieu (faux pour « on a cessé »).
3. **La courbe B** : sa température baisse sans cesse, sans palier ; B est un mélange (faux pour « corps pur »), formé de plusieurs sortes de molécules (vrai).

::: resultat
Vraies : A est un corps pur ; pendant le palier, A est liquide et solide ; B contient plusieurs sortes de molécules.
:::

::: attention Erreur fréquente
Conclure « corps pur » parce que le liquide finit par se solidifier : un mélange se solidifie aussi ; seul le palier permet de conclure.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les molécules et les trois états",
        "intro": "Distinguer les deux échelles, compter des molécules, représenter et expliquer les états avec le modèle.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Température et agitation",
        "intro": "Relier la température à l’agitation des molécules, expliquer la diffusion, estimer leur vitesse.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Changements d’état, corps pur et mélange",
        "intro": "Nommer un changement d’état, calculer un volume, conserver la masse, reconnaître un corps pur à son palier.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
