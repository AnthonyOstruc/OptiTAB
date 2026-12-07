# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solutions acides, neutres et basiques » (physique-chimie 5e, notion 554).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (pH-mètre, échelle de pH, tableau de six solutions, matériel du pH-mètre, papier pH et
nuancier, jus de chou rouge, dilution, pictogramme « corrosif », bassine d'eau de Javel, étiquette, cahier, stand).
Vérifications : verif_quiz.py (natures recalculées à partir du pH, comptages, proportionnalité, effet de la dilution,
égalités recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_556.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_554", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 554,
    "titre": "Solutions acides, neutres et basiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : le pH, l'échelle, la mesure
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La tisane de Yanis",
        "partie": _P[0],
        "enonce": r"Yanis mesure le pH d’une tisane à la menthe avec un pH-mètre : l’afficheur indique $6{,}2$ (figure). Que peut-on dire de cette tisane ?",
        "figure": "a1_enonce",
        "choix": [r"Elle est légèrement acide, car $6{,}2$ est inférieur à $7$.",
                  r"Elle est neutre, car $6{,}2$ est proche de $7$.",
                  r"Elle est très acide, car son pH est inférieur à $7$.",
                  r"On ne peut pas conclure sans papier pH."],
        "bonne": 0,
        "explication": r"""1. **Lire** : le pH-mètre indique $6{,}2$ (figure).
2. **Comparer à $7$** : $6{,}2$ est inférieur à $7$, mais très proche.
3. **Conclure** : la tisane est acide, légèrement, puisque son pH est proche de $7$ ; le pH-mètre suffit, il est même plus précis que le papier pH.

::: resultat
La tisane est légèrement acide : $6{,}2 < 7$.
:::

::: attention Erreur fréquente
Dire qu’une solution de pH proche de $7$ est neutre : seule une solution de pH égal à $7$ est neutre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Café et eau de chaux",
        "partie": _P[1],
        "enonce": r"Chloé place sur l’échelle de pH un café (pH $5{,}1$) et l’eau de chaux (pH $12{,}4$) (figure). Elle affirme : « Ces deux solutions sont acides. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Repérer $7$** : à gauche de $7$, les solutions acides ; à droite, les solutions basiques (figure).
2. **Le café** : $5{,}1 < 7$ : il est acide.
3. **L’eau de chaux** : $12{,}4 > 7$ : elle est basique, et même très basique.

::: resultat
Faux : le café est acide, mais l’eau de chaux est basique.
:::

::: attention Erreur fréquente
Confondre les deux côtés de l’échelle : acide en dessous de $7$, basique au-dessus.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les six solutions de Timéo",
        "partie": _P[0],
        "enonce": r"Au laboratoire, Timéo a mesuré au pH-mètre le pH de six solutions numérotées (figure). Combien de ces solutions sont acides ?",
        "figure": "a3_enonce",
        "reponses": ["3"],
        "nature": "nombre",
        "unite": "",
        "acceptees": ["3"],
        "refusees": ["4", "2", "6"],
        "explication": r"""1. **La règle** : une solution est acide si son pH est inférieur à $7$, neutre s’il est égal à $7$, basique s’il est supérieur à $7$ (figure).
2. **Trier** : les solutions n°1 ($6{,}8$), n°4 ($1{,}7$) et n°6 ($4{,}9$) sont acides ; la n°2 ($7{,}0$) est neutre ; les n°3 ($9{,}6$) et n°5 ($7{,}3$) sont basiques.
3. **Compter** : $3$ solutions acides, $1$ neutre et $2$ basiques, soit bien $6$ solutions.

::: resultat
$3$ solutions sont acides.
:::

::: attention Erreur fréquente
Oublier la solution n°1 : $6{,}8$ est proche de $7$, mais inférieur à $7$ : elle est légèrement acide.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le pH-mètre d’Elsa",
        "partie": _P[2],
        "enonce": r"Elsa veut mesurer le pH d’un jus d’ananas avec un pH-mètre (figure). Remettre les étapes dans l’ordre.",
        "figure": "a4_enonce",
        "etapes": [
            r"Rincer la sonde à l’eau distillée avant la mesure.",
            r"Plonger la sonde dans le jus d’ananas.",
            r"Attendre que la valeur affichée ne bouge plus, puis la lire.",
            r"Rincer de nouveau la sonde, puis la ranger.",
        ],
        "explication": r"""1. **Avant** : on rince la sonde à l’eau distillée pour qu’elle n’apporte pas une autre solution dans le jus (figure).
2. **Mesurer** : on plonge la sonde dans le jus et on attend que la valeur ne bouge plus avant de la lire, ici $3{,}6$.
3. **Après** : on rince de nouveau la sonde, puis on la range.

::: resultat
Rincer la sonde, la plonger dans le jus, lire une valeur stable, rincer et ranger.
:::

::: attention Erreur fréquente
Lire la valeur dès que la sonde touche le jus : il faut attendre que l’affichage ne bouge plus.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les trois tests de Gaspard",
        "partie": _P[2],
        "enonce": r"Gaspard teste un même jus de pamplemousse de trois façons : le papier pH indique $3$, le pH-mètre $3{,}1$, et quelques gouttes de jus de chou rouge y deviennent rouges (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Les trois tests montrent que le jus de pamplemousse est acide.",
            r"Le papier pH et le pH-mètre se contredisent, puisque $3$ est différent de $3{,}1$.",
            r"Le pH-mètre donne la valeur la plus précise.",
            r"Le jus de chou rouge permet de lire que le pH vaut $3$.",
            r"Le jus de chou rouge est un indicateur coloré : il indique seulement si la solution est acide, neutre ou basique.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Trois résultats acides** : $3 < 7$, $3{,}1 < 7$, et le jus de chou rouge devient rouge dans une solution acide (figure).
2. **Deux mesures d’accord** : le papier pH donne une valeur entière approchée, $3$ ; le pH-mètre, au dixième, donne $3{,}1$ : il est plus précis, et les deux valeurs sont d’accord.
3. **Le chou rouge** : sa couleur indique acide (rouge), neutre (violet) ou basique (vert), mais pas une valeur précise du pH.

::: resultat
Vraies : les trois tests montrent un jus acide ; le pH-mètre est le plus précis ; le chou rouge indique seulement acide, neutre ou basique.
:::

::: attention Erreur fréquente
Croire que deux mesures se contredisent dès qu’elles diffèrent un peu : le papier pH ne donne qu’une valeur entière approchée.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dilution, sécurité, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le citron de Nathan",
        "partie": _P[3],
        "enonce": r"Nathan mesure le pH d’un jus de citron pur : $2{,}4$. Il y ajoute beaucoup d’eau (figure). Que devient le pH ?",
        "figure": "b1_enonce",
        "choix": [r"Il augmente et se rapproche de $7$, sans le dépasser.",
                  r"Il diminue : la solution devient plus acide.",
                  r"Il reste égal à $2{,}4$ : l’eau ne change pas le pH.",
                  r"Il dépasse $7$ si l’on ajoute assez d’eau."],
        "bonne": 0,
        "explication": r"""1. **Diluer** : ajouter de l’eau à une solution, c’est la diluer (figure).
2. **Une solution acide diluée** : son pH augmente et se rapproche de $7$.
3. **La limite** : le pH ne dépasse jamais $7$ : le jus dilué est moins acide, mais il reste acide.

::: resultat
Le pH augmente et se rapproche de $7$, sans le dépasser.
:::

::: attention Erreur fréquente
Croire qu’en ajoutant énormément d’eau, un acide devient basique : son pH s’approche de $7$ mais ne le dépasse pas.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’étiquette de Maya",
        "partie": _P[4],
        "enonce": r"Sur l’étiquette d’un gel détartrant pour WC, Maya voit ce pictogramme (figure). Elle affirme : « Ce produit peut ronger la peau et les yeux : il faut le manipuler avec des gants et des lunettes. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Reconnaître le pictogramme** : dans un losange rouge, des gouttes tombent d’un tube et attaquent une surface : c’est le pictogramme « corrosif » (figure).
2. **Ce qu’il signifie** : le produit ronge la peau, les yeux et les matériaux ; un détartrant est très acide.
3. **Se protéger** : gants et lunettes de protection ; en cas de projection, rincer immédiatement et longuement à l’eau.

::: resultat
Vrai : un produit corrosif se manipule avec des gants et des lunettes.
:::

::: attention Erreur fréquente
Confondre « corrosif » et « irritant » (le point d’exclamation) : un produit corrosif ronge la peau, c’est plus grave.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La bassine d’Adam",
        "partie": _P[3],
        "enonce": r"Pour laver le sol d’un garage, la notice d’une eau de Javel conseille $25$ mL d’eau de Javel par litre d’eau. Adam remplit une bassine de $20$ L d’eau (figure). Quel volume d’eau de Javel doit-il y verser, en mL ?",
        "figure": "b3_enonce",
        "reponses": ["500"],
        "nature": "nombre",
        "unite": "mL",
        "acceptees": ["500"],
        "refusees": ["45", "0,8", "250"],
        "explication": r"""1. **Proportionnalité** : $25$ mL pour $1$ L d’eau ; pour $20$ L, il en faut $20$ fois plus (figure).
2. **Calculer** : $25 \times 20 = 500$ mL.
3. **Pourquoi diluer** : l’eau de Javel diluée est moins basique, donc moins agressive ; on verse l’eau de Javel dans l’eau, et non l’inverse, avec des gants.

::: resultat
Adam doit verser $500$ mL d’eau de Javel.
:::

::: attention Erreur fréquente
Additionner $25 + 20 = 45$ : il faut multiplier le volume conseillé pour $1$ L par le nombre de litres.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "L’affiche d’Anaïs",
        "partie": _P[4],
        "enonce": r"Anaïs prépare une affiche de sécurité sur les produits ménagers (figure). Associer chaque situation à la bonne règle.",
        "figure": "b4_enonce",
        "gauche": [r"On veut garder le reste d’un détartrant.",
                   r"On veut nettoyer plus fort en mélangeant de l’eau de Javel et un détartrant.",
                   r"Un enfant a avalé un produit ménager.",
                   r"On ouvre un produit que l’on ne connaît pas."],
        "droite": [r"Le laisser dans son emballage d’origine, hors de portée des enfants.",
                   r"Ne jamais mélanger : un gaz toxique peut se dégager.",
                   r"Appeler le $15$ ou un centre antipoison, en gardant l’emballage.",
                   r"Lire l’étiquette et repérer les pictogrammes avant de l’utiliser."],
        "explication": r"""1. **Ranger** : un produit dangereux reste dans son emballage d’origine, jamais dans une bouteille de boisson, et hors de portée des enfants (figure).
2. **Ne pas mélanger** : deux produits ménagers peuvent réagir ensemble et dégager un gaz toxique.
3. **Accident et prévention** : en cas d’ingestion, on appelle le $15$ ou un centre antipoison en gardant l’emballage ; avant d’utiliser un produit, on lit son étiquette.

::: resultat
Reste de détartrant : emballage d’origine ; mélange : jamais ; ingestion : le $15$ ou un centre antipoison ; produit inconnu : lire l’étiquette.
:::

::: attention Erreur fréquente
Verser un produit ménager dans une bouteille de boisson : quelqu’un pourrait le boire par erreur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Robin",
        "partie": _P[5],
        "enonce": r"Robin relit les phrases de son cahier (figure). Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Un déboucheur est basique, donc il est inoffensif.",
            r"Une solution de pH $6{,}9$ est légèrement acide.",
            r"En ajoutant beaucoup d’eau à du vinaigre, on peut obtenir une solution basique.",
            r"Avec du papier pH, on dépose une goutte de solution, sans tremper le papier.",
            r"On peut goûter une solution pour savoir si elle est acide, à condition d’en prendre très peu.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **Basique ne veut pas dire inoffensif** : un déboucheur, très basique, est corrosif (figure).
2. **Près de $7$ et dilution** : $6{,}9 < 7$, la solution est légèrement acide ; un vinaigre dilué se rapproche de $7$ sans le dépasser : il reste acide.
3. **Les bons gestes** : on dépose une goutte sur le papier pH sans le tremper ; on ne goûte jamais une solution pour connaître son pH.

::: resultat
Vraies : une solution de pH $6{,}9$ est légèrement acide ; on dépose une goutte sur le papier pH sans le tremper.
:::

::: attention Erreur fréquente
Goûter ou sentir une solution pour connaître son pH : c’est dangereux, et seuls le papier pH, le pH-mètre ou un indicateur coloré renseignent.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le pH, l’échelle et la mesure",
        "intro": "Classer une solution grâce à son pH, placer des liquides de la vie courante sur l’échelle et mesurer le pH avec le papier pH, le pH-mètre ou le jus de chou rouge.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dilution, sécurité et pièges",
        "intro": "Prévoir l’effet d’une dilution sur le pH, reconnaître le pictogramme « corrosif », appliquer les règles de sécurité et éviter les erreurs classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
