# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Acides, bases et métaux » (physique-chimie 3e, notion 521).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (acide et fer, équations),
_P[2:4] (métaux attaqués ou non, pH pendant la réaction), _P[4:6] (neutralisation, sécurité).
Données différentes du cours (laine de fer, clou dans le vinaigre, zinc, aluminium, magnésium, canalisations,
pièces de monnaie, pluies acides, courbe 1,0 → 2,8 en 12 min, 10 mL / 10 mL, médicament, chaux, piscine,
boîtes de conserve) et des exercices (Hugo, tubes A à D, équations à ajuster, BBT, pictogrammes A à C, météorite,
gouttière, bouilloire, ballon, savonnière) : trombone, modèle de 6 ions H⁺ et 6 ions Cl⁻, 5 atomes de fer,
argent, potassium, hydroxyde, dioxygène, lame de fer et sulfate de cuivre ; chaînette en or, limaille de fer,
bague « en or massif », poudre de zinc (pH 1,3 → 2,3, palier à 15 min), acide de pH 0,6 ; soda (pH 2,5),
dilution, 15 mL / 12,5 mL de soude puis 30 mL, dilution d'un acide concentré.
Épreuve : le TP de magnésium (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_521", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 521,
    "titre": "Acides, bases et métaux",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : acide et fer, équations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le test à la soude",
        "partie": _P[0],
        "enonce": r"Un trombone en fer est resté une nuit dans de l’acide chlorhydrique : il a presque disparu. On prélève un peu de la solution et on ajoute quelques gouttes de soude : un précipité vert se forme. Quels ions ce test met-il en évidence ?",
        "choix": [
            r"Des ions fer II $\text{Fe}^{2+}$.",
            r"Des ions fer III $\text{Fe}^{3+}$.",
            r"Des ions cuivre $\text{Cu}^{2+}$.",
            r"Des ions chlorure $\text{Cl}^{-}$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire le test** : avec la soude, la couleur du précipité désigne l’ion métallique ; ici, il est vert (figure).
2. **Associer la couleur** : vert pour les ions fer II $\text{Fe}^{2+}$ ; un précipité rouille signalerait le fer III, un bleu le cuivre.
3. **Interpréter** : le fer du trombone a été attaqué par l’acide et s’est transformé en ions $\text{Fe}^{2+}$, passés dans la solution.

::: resultat
Le précipité vert révèle des ions fer II $\text{Fe}^{2+}$, formés par l’attaque du fer.
:::

::: attention Erreur fréquente
Penser aux ions chlorure : ils étaient déjà dans l’acide, et on les révèle au nitrate d’argent, pas à la soude.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les ions chlorure",
        "partie": _P[0],
        "enonce": r"Pendant l’attaque du fer par l’acide chlorhydrique, affirmation : « Les ions chlorure $\text{Cl}^{-}$ sont consommés en même temps que les ions $\text{H}^{+}$. »",
        "reponse": False,
        "explication": r"""1. **Compter avant** : dans ce modèle, au départ, $6$ ions $\text{H}^{+}$ et $6$ ions $\text{Cl}^{-}$ ; $2$ atomes de fer réagissent (figure).
2. **Les ions $\text{H}^{+}$** sont consommés : chaque atome de fer en prend $2$, il en reste $6 - 4 = 2$ ; il s’est formé $2$ ions $\text{Fe}^{2+}$.
3. **Les ions $\text{Cl}^{-}$** sont toujours $6$ : ils ne réagissent pas, ce sont des ions spectateurs. L’affirmation est fausse.

::: resultat
Faux : les ions chlorure sont spectateurs, leur nombre ne change pas.
:::

::: attention Erreur fréquente
Écrire $\text{Cl}^{-}$ dans l’équation de la réaction : on n’y écrit que les entités qui réagissent ou qui se forment.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les ions consommés",
        "partie": _P[1],
        "enonce": r"L’attaque du fer s’écrit $\ce{Fe + 2 H+ -> Fe^2+ + H2}$. Combien d’ions $\text{H}^{+}$ sont consommés quand $5$ atomes de fer réagissent ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["5", "7", "2", "3"],
        "placeholder": "nombre d’ions",
        "explication": r"""1. **Lire les coefficients** : $1$ atome de fer réagit avec $2$ ions $\text{H}^{+}$ (figure).
2. **Garder la proportion** : pour $5$ atomes de fer, il faut $5$ fois plus d’ions $\text{H}^{+}$.
3. **Calculer** : $5 \times 2 = 10$ ions $\text{H}^{+}$ ; il se forme aussi $5$ ions $\text{Fe}^{2+}$ et $5$ molécules $\text{H}_2$.

::: resultat
$10$ ions $\text{H}^{+}$ sont consommés.
:::

::: attention Erreur fréquente
Répondre $5$ ou $7$ : on oublie le coefficient $2$ devant $\text{H}^{+}$, ou on l’ajoute au lieu de multiplier par lui.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Atome, ion ou molécule ?",
        "partie": _P[1],
        "enonce": r"Associer chaque entité à sa sorte.",
        "gauche": [r"$\text{Ag}$ (argent)", r"$\text{K}^{+}$ (potassium)", r"$\text{HO}^{-}$ (hydroxyde)", r"$\text{O}_2$ (dioxygène)"],
        "droite": [r"Un atome.", r"Un ion positif.", r"Un ion négatif.", r"Une molécule."],
        "explication": r"""1. **Chercher une charge** : un signe $+$ ou $-$ en exposant indique un ion ; $\text{K}^{+}$ est positif, $\text{HO}^{-}$ est négatif (figure).
2. **Sans charge** : $\text{Ag}$, un seul symbole, est un atome ; $\text{O}_2$, deux atomes liés, est une molécule.
3. **Le cas de $\text{HO}^{-}$** : il contient deux atomes, mais il porte une charge : c’est un ion, pas une molécule.

::: resultat
$\text{Ag}$ : atome ; $\text{K}^{+}$ : ion positif ; $\text{HO}^{-}$ : ion négatif ; $\text{O}_2$ : molécule.
:::

::: attention Erreur fréquente
Classer $\text{HO}^{-}$ parmi les molécules parce qu’il contient plusieurs atomes : dès qu’il y a une charge, c’est un ion.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Du fer dans une solution de cuivre",
        "partie": _P[1],
        "enonce": r"Une lame de fer plongée dans une solution bleue de sulfate de cuivre se couvre d’un dépôt rouge de cuivre. La réaction s’écrit $\ce{Fe + Cu^2+ -> Fe^2+ + Cu}$. Cocher les affirmations justes.",
        "choix": [
            r"$\text{Fe}$ et $\text{Cu}$ sont des atomes ; $\text{Cu}^{2+}$ et $\text{Fe}^{2+}$ sont des ions.",
            r"Les atomes sont conservés : $1$ Fe et $1$ Cu de chaque côté.",
            r"La charge totale vaut $+4$ à gauche et $+2$ à droite.",
            r"Il se dégage du dihydrogène.",
            r"Les ions sulfate, absents de l’équation, sont des ions spectateurs.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Classer** : $\text{Fe}$ et $\text{Cu}$ sont seuls et neutres, ce sont des atomes ; $\text{Cu}^{2+}$ et $\text{Fe}^{2+}$ portent une charge, ce sont des ions (figure).
2. **Vérifier** : $1$ Fe et $1$ Cu de chaque côté ; charge $0 + 2 = +2$ à gauche et $+2 + 0 = +2$ à droite, et non $+4$. L’équation est ajustée.
3. **Ce qui n’apparaît pas** : aucun $\text{H}_2$ dans l’équation, donc pas de dihydrogène ; les ions sulfate ne réagissent pas, ils sont spectateurs.

::: resultat
Vraies : $\text{Fe}$ et $\text{Cu}$ sont des atomes, $\text{Cu}^{2+}$ et $\text{Fe}^{2+}$ des ions ; les atomes sont conservés ; les ions sulfate sont spectateurs.
:::

::: attention Erreur fréquente
Additionner les charges des deux ions ($+2 + 2 = +4$) : on compare la charge totale de gauche à celle de droite, et chacune vaut $+2$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : métaux, pH pendant la réaction
    {
        "id": "b1",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Quels métaux sont attaqués ?",
        "partie": _P[2],
        "enonce": r"On plonge chacun de ces objets dans de l’acide chlorhydrique dilué. Cocher ceux qui sont attaqués.",
        "choix": [
            r"Une chaînette en or.",
            r"Une plaque de zinc.",
            r"De la limaille de fer.",
            r"Un fil de cuivre.",
            r"Une feuille d’aluminium.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le critère** : un métal attaqué produit une effervescence (du dihydrogène) et disparaît peu à peu (figure).
2. **Attaqués** : le zinc, le fer et l’aluminium réagissent avec les ions $\text{H}^{+}$ de l’acide.
3. **Non attaqués** : le cuivre et l’or restent intacts, aucune bulle n’apparaît.

::: resultat
Vraies : la plaque de zinc, la limaille de fer et la feuille d’aluminium sont attaquées.
:::

::: attention Erreur fréquente
Croire que l’acide attaque tous les métaux : le cuivre, l’argent et l’or ne réagissent pas avec l’acide chlorhydrique.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une bague « en or massif »",
        "partie": _P[2],
        "enonce": r"On dépose une goutte d’acide chlorhydrique sur une bague vendue « en or massif » : de petites bulles apparaissent sur le métal. Affirmation : « La surface de cette bague n’est pas en or. »",
        "reponse": True,
        "explication": r"""1. **Ce que fait l’or** : l’acide chlorhydrique n’attaque pas l’or ; sur de l’or, la goutte ne donnerait aucune bulle (figure).
2. **Ce qu’on observe** : des bulles, donc un gaz se forme : un métal est attaqué par l’acide.
3. **Conclure** : le métal de la surface est attaqué par l’acide, ce n’est donc pas de l’or. L’affirmation est vraie.

::: resultat
Vrai : des bulles prouvent qu’un métal est attaqué, or l’or ne l’est pas.
:::

::: attention Erreur fréquente
Penser que les bulles viennent de l’acide seul : sans métal attaqué, une goutte d’acide ne forme pas de gaz.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La fin de la réaction",
        "partie": _P[3],
        "enonce": r"On place de la poudre de zinc dans de l’acide chlorhydrique et on mesure le pH toutes les $3$ minutes (figure). Au bout de combien de minutes la réaction est-elle terminée ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["24", "12", "18", "2,3"],
        "placeholder": "durée en minutes",
        "explication": r"""1. **Lire la courbe** : le pH passe de $1{,}3$ à $2{,}3$, puis il ne varie plus (figure).
2. **Repérer le palier** : la valeur $2{,}3$ est atteinte à $15$ min et reste la même à $18$, $21$ et $24$ min.
3. **Interpréter** : le pH ne varie plus, donc plus aucun ion $\text{H}^{+}$ n’est consommé : la réaction est terminée.

::: resultat
La réaction est terminée au bout de $15$ minutes.
:::

::: attention Erreur fréquente
Répondre $24$ min, la fin de l’enregistrement : la réaction s’arrête dès le début du palier.
:::""",
        "figure": "b3_enonce",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le réactif épuisé",
        "partie": _P[3],
        "enonce": r"À la fin de cette expérience, il ne reste plus de zinc et le pH vaut $2{,}3$ (figure). Quel réactif a été entièrement consommé ?",
        "choix": [
            r"Le zinc.",
            r"Les ions $\text{H}^{+}$.",
            r"Les ions chlorure $\text{Cl}^{-}$.",
            r"Le dihydrogène.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire le pH final** : $2{,}3$, inférieur à $7$ : la solution est encore acide (figure).
2. **En déduire** : une solution acide contient encore des ions $\text{H}^{+}$ ; ils ne sont donc pas épuisés.
3. **Conclure** : la réaction s’est arrêtée faute de zinc : c’est le zinc qui a été entièrement consommé.

::: resultat
Le zinc a été entièrement consommé ; il reste des ions $\text{H}^{+}$.
:::

::: attention Erreur fréquente
Croire que les ions $\text{H}^{+}$ sont épuisés parce que le pH a augmenté : il a monté, mais il est resté bien inférieur à $7$.
:::""",
        "figure": "b4_enonce",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un acide plus concentré",
        "partie": _P[3],
        "enonce": r"On refait l’expérience avec la même poudre de zinc et le même volume d’un acide chlorhydrique plus concentré, de pH $0{,}6$. Qu’observe-t-on ?",
        "choix": [
            r"L’effervescence est plus vive et le zinc disparaît plus vite.",
            r"L’effervescence est moins vive, car l’acide est trop concentré.",
            r"Le zinc n’est plus attaqué.",
            r"Le pH diminue pendant la réaction.",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer les pH** : $0{,}6 < 1{,}3$ : le nouvel acide contient plus d’ions $\text{H}^{+}$ dans le même volume (figure).
2. **Effet sur la réaction** : avec plus d’ions $\text{H}^{+}$ au contact du zinc, la réaction est plus rapide ; l’effervescence est plus vive.
3. **Ce qui ne change pas** : le zinc est toujours attaqué et le pH augmente toujours, puisque des ions $\text{H}^{+}$ sont consommés.

::: resultat
L’effervescence est plus vive et le zinc disparaît plus vite.
:::

::: attention Erreur fréquente
Penser que le pH baisse pendant la réaction parce que l’acide est concentré : les ions $\text{H}^{+}$ sont consommés, le pH monte.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : neutralisation, sécurité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bleu de bromothymol",
        "partie": _P[4],
        "enonce": r"On ajoute quelques gouttes de bleu de bromothymol à un soda, de pH $2{,}5$. Quelle couleur prend le mélange ?",
        "choix": [r"Jaune.", r"Vert.", r"Bleu.", r"Rouge."],
        "bonne": 0,
        "explication": r"""1. **Situer le pH** : $2{,}5 < 7$, le soda est acide (figure).
2. **Les teintes du bleu de bromothymol** : jaune en milieu acide, vert en milieu neutre, bleu en milieu basique.
3. **Conclure** : dans le soda acide, l’indicateur prend sa teinte acide, le jaune.

::: resultat
Le mélange devient jaune : le soda est acide.
:::

::: attention Erreur fréquente
Répondre « bleu » à cause du nom de l’indicateur : le bleu de bromothymol n’est bleu qu’en milieu basique.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Diluer ou neutraliser ?",
        "partie": _P[4],
        "enonce": r"Affirmation : « Ajouter beaucoup d’eau à un acide, c’est le neutraliser : les ions $\text{H}^{+}$ sont transformés en eau. »",
        "reponse": False,
        "explication": r"""1. **Diluer** : l’eau ajoutée ne réagit pas avec les ions $\text{H}^{+}$, elle les disperse dans un plus grand volume ; diluée $10$ fois, une solution d’acide chlorhydrique de pH $2$ passe à pH $3$, toujours inférieur à $7$ (figure).
2. **Neutraliser** : il faut une base, dont les ions $\text{HO}^{-}$ réagissent avec les ions $\text{H}^{+}$ : $\ce{H+ + HO- -> H2O}$ ; le pH peut alors atteindre $7$.
3. **Conclure** : la dilution rend l’acide moins acide sans transformer les ions $\text{H}^{+}$ ; l’affirmation est fausse.

::: resultat
Faux : diluer n’est pas neutraliser ; seule une base transforme les ions $\text{H}^{+}$ en eau.
:::

::: attention Erreur fréquente
Croire qu’en diluant assez on obtient une solution neutre : le pH d’un acide dilué reste inférieur à $7$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Neutraliser une solution acide",
        "partie": _P[4],
        "enonce": r"On veut neutraliser une solution d’acide chlorhydrique avec de la soude. Remettre les étapes dans l’ordre.",
        "etapes": [
            r"Verser la solution acide dans un bécher.",
            r"Ajouter quelques gouttes de bleu de bromothymol : le mélange devient jaune.",
            r"Verser la soude goutte à goutte, en agitant.",
            r"Arrêter l’ajout dès que le mélange devient vert.",
            r"Noter le volume de soude versé.",
        ],
        "explication": r"""1. **Préparer** : l’acide dans le bécher, puis l’indicateur coloré, qui prend la teinte jaune du milieu acide (figure).
2. **Ajouter la base lentement** : goutte à goutte et en agitant, pour ne pas dépasser la neutralité.
3. **S’arrêter au virage** : au vert, la solution est neutre ; on note alors le volume de soude versé.

::: resultat
Acide dans le bécher, bleu de bromothymol, soude goutte à goutte, arrêt au vert, lecture du volume de soude.
:::

::: attention Erreur fréquente
Verser la soude d’un coup : on dépasse le virage, et la solution devient bleue, donc basique.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Doubler le volume d’acide",
        "partie": _P[4],
        "enonce": r"Pour neutraliser $15$ mL d’une solution d’acide chlorhydrique, il a fallu $12{,}5$ mL de soude. Quel volume de cette soude, en mL, faut-il pour neutraliser $30$ mL de la même solution acide ?",
        "nature": "nombre",
        "reponses": ["25"],
        "acceptees": ["25", "25,0"],
        "refusees": ["12,5", "30", "27,5", "6,25"],
        "placeholder": "volume en mL",
        "explication": r"""1. **Le principe** : au virage, chaque ion $\text{H}^{+}$ a réagi avec un ion $\text{HO}^{-}$ (figure).
2. **Doubler l’acide** : $30$ mL $= 2 \times 15$ mL contiennent deux fois plus d’ions $\text{H}^{+}$ ; il faut deux fois plus d’ions $\text{HO}^{-}$.
3. **Calculer** : $2 \times 12{,}5 = 25$ mL de soude.

::: resultat
Il faut $25$ mL de soude.
:::

::: attention Erreur fréquente
Ajouter $15$ mL au volume de soude ($27{,}5$ mL) : la relation est une proportion, on multiplie par $2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Diluer un acide concentré",
        "partie": _P[5],
        "enonce": r"Le professeur prépare de l’acide chlorhydrique dilué à partir d’un acide concentré, de pH proche de $0$. Cocher les consignes justes.",
        "choix": [
            r"Porter des lunettes de protection et des gants.",
            r"Verser l’eau dans l’acide concentré.",
            r"Verser l’acide lentement dans l’eau.",
            r"Ces précautions sont inutiles pour la soude concentrée, qui n’est pas un acide.",
            r"En cas de projection sur la peau, rincer longuement à l’eau.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Se protéger** : l’acide concentré est corrosif ; les lunettes et les gants protègent les yeux et la peau (figure).
2. **Le sens de la dilution** : la dilution dégage de la chaleur ; on verse l’acide lentement dans l’eau, jamais l’eau dans l’acide, qui pourrait provoquer des projections.
3. **Les bases aussi** : la soude concentrée (pH proche de $14$) est aussi corrosive que l’acide ; en cas de projection, on rince longuement à l’eau.

::: resultat
Vraies : lunettes et gants ; l’acide versé lentement dans l’eau ; un long rinçage à l’eau en cas de projection.
:::

::: attention Erreur fréquente
Croire qu’une base est sans danger : la soude concentrée brûle la peau et les yeux comme un acide concentré.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’acide et le fer, les équations avec des ions",
        "intro": "Tester les produits, ions spectateurs, coefficients d’une équation, atome, ion ou molécule, conservation des charges.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les métaux attaqués et le pH pendant la réaction",
        "intro": "Métaux attaqués ou non, reconnaître l’or, lire une courbe de pH, réactif épuisé, effet de la concentration.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La neutralisation et la sécurité",
        "intro": "Bleu de bromothymol, diluer n’est pas neutraliser, protocole et volume de soude, diluer un acide concentré.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
