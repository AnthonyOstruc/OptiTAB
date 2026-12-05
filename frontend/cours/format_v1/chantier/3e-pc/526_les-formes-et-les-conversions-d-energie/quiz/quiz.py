# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les formes et les conversions d'énergie » (physique-chimie 3e, notion 526).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (formes, sources), _P[2:4]
(conversions, conservation et rendement), _P[4:6] (énergie de position et cinétique, centrale hydraulique).
Données différentes du cours (voiture, lac, pile, thé, moteur de 1 000 J, panneau solaire, lampes, bille de
57 g, perchiste, balle, montagnes russes, centrale de 400 m à 90 %) et des exercices : skateboard, bûche,
rocher, bouillotte, phare, lave-linge de 0,9 kWh ; ventilateur, grille-pain, perceuse 750 J, bouilloire
160 000 J, scooter 2 400 J ; pomme de pin, pot, livre, seau, sac, plongeur de 55 kg, barrage de 45 m à 82 %.
Épreuve : le vélo à assistance électrique (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_526", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 526,
    "titre": "Les formes et les conversions d’énergie",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : formes et sources d'énergie
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le skateboard qui roule",
        "partie": _P[0],
        "enonce": r"Un skateboard roule sur un sol horizontal. Quelle forme d’énergie est liée à son mouvement ?",
        "choix": [
            r"L’énergie cinétique.",
            r"L’énergie de position.",
            r"L’énergie chimique.",
            r"L’énergie lumineuse.",
        ],
        "bonne": 0,
        "explication": r"""1. **La question à se poser** : l’objet bouge-t-il ? Oui, le skateboard roule (figure).
2. **La forme** : l’énergie d’un objet en mouvement s’appelle l’énergie cinétique.
3. **Les autres formes** : sur un sol horizontal, sa hauteur ne change pas ; il ne contient ni carburant ni pile, et n’éclaire pas.

::: resultat
Le mouvement du skateboard correspond à de l’énergie cinétique.
:::

::: attention Erreur fréquente
Confondre énergie cinétique et énergie de position : l’énergie de position dépend de la hauteur, l’énergie cinétique du mouvement.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le gaz naturel",
        "partie": _P[1],
        "enonce": r"Affirmation : « Le gaz naturel est une source d’énergie renouvelable. »",
        "reponse": False,
        "explication": r"""1. **La définition** : une source est renouvelable si elle se reconstitue rapidement à l’échelle humaine (figure).
2. **Le gaz naturel** : il s’est formé en des millions d’années, comme le pétrole et le charbon ; ses réserves s’épuisent.
3. **Conclure** : le gaz naturel est une source non renouvelable ; l’affirmation est fausse.

::: resultat
Faux : le gaz naturel est une source d’énergie non renouvelable.
:::

::: attention Erreur fréquente
Se fier au mot « naturel » : une source peut être naturelle et pourtant non renouvelable, car ses réserves mettent des millions d’années à se former.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre objets, quatre formes",
        "partie": _P[0],
        "enonce": r"Associer chaque objet à la forme d’énergie qu’il possède surtout.",
        "gauche": [
            r"Une bûche de bois sec",
            r"Un rocher en haut d’une falaise",
            r"Une bouillotte chaude",
            r"Le faisceau d’un phare",
        ],
        "droite": [r"Énergie chimique", r"Énergie de position", r"Énergie thermique", r"Énergie lumineuse"],
        "explication": r"""1. **La bûche** : le bois est un combustible : il stocke de l’énergie chimique, libérée quand il brûle (figure).
2. **Le rocher** : il est en hauteur : il possède de l’énergie de position ; s’il tombe, elle devient de l’énergie cinétique.
3. **La bouillotte et le phare** : l’eau chaude de la bouillotte possède de l’énergie thermique ; le faisceau du phare transporte de l’énergie lumineuse.

::: resultat
Bûche : chimique ; rocher : de position ; bouillotte : thermique ; faisceau du phare : lumineuse.
:::

::: attention Erreur fréquente
Répondre « thermique » pour la bûche : elle ne chauffe qu’en brûlant ; avant, son énergie est stockée sous forme chimique.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un lavage en joules",
        "partie": _P[0],
        "enonce": r"Un lavage en machine consomme $0{,}9$ kWh d’énergie électrique. Donnée : $1$ kWh $= 3{,}6 \times 10^{6}$ J. Cette énergie s’écrit $\ldots \times 10^{6}$ J : quel nombre manque ?",
        "nature": "nombre",
        "reponses": ["3,24"],
        "acceptees": ["3,24"],
        "refusees": ["0,25", "3,6", "32,4", "0,9"],
        "placeholder": "nombre devant 10⁶",
        "explication": r"""1. **La conversion** : $1$ kWh $= 3{,}6 \times 10^{6}$ J (figure).
2. **Multiplier** : $0{,}9$ kWh $= 0{,}9 \times 3{,}6 \times 10^{6}$ J.
3. **Calculer** : $0{,}9 \times 3{,}6 = 3{,}24$, donc $0{,}9$ kWh $= 3{,}24 \times 10^{6}$ J.

::: resultat
Le lavage consomme $3{,}24 \times 10^{6}$ J : le nombre manquant est $3{,}24$.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ ($0{,}9 \div 3{,}6 = 0{,}25$) : le joule est une unité bien plus petite que le kilowattheure, il faut donc multiplier.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Renouvelable ou non",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes sur les sources d’énergie.",
        "choix": [
            r"L’énergie géothermique (la chaleur de la Terre) est renouvelable.",
            r"Le charbon est renouvelable, car il vient d’anciennes plantes.",
            r"Le bois est renouvelable si l’on replante les forêts.",
            r"L’uranium se reconstitue en quelques années.",
            r"L’énergie des marées est renouvelable.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le critère** : une source est renouvelable si elle se reconstitue rapidement à l’échelle humaine (figure).
2. **Renouvelables** : la chaleur de la Terre et les marées ne s’épuisent pas ; le bois l’est si les forêts sont replantées au rythme où on les coupe.
3. **Non renouvelables** : le charbon s’est formé en des millions d’années, même s’il vient de plantes ; l’uranium est un minerai dont les réserves s’épuisent.

::: resultat
Vraies : l’énergie géothermique est renouvelable ; le bois l’est si l’on replante les forêts ; l’énergie des marées est renouvelable.
:::

::: attention Erreur fréquente
Classer le charbon parmi les sources renouvelables parce qu’il vient de plantes : il a mis des millions d’années à se former, ses réserves ne se reconstituent pas à l’échelle humaine.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conversions, conservation, rendement
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le ventilateur",
        "partie": _P[2],
        "enonce": r"Un ventilateur branché sur une prise brasse l’air d’une pièce. Quelle est son énergie utile ?",
        "choix": [
            r"L’énergie cinétique.",
            r"L’énergie électrique.",
            r"L’énergie thermique.",
            r"L’énergie lumineuse.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’énergie utile** : c’est celle pour laquelle on utilise l’appareil (figure).
2. **Le ventilateur** : on l’utilise pour brasser l’air ; ses pales tournent : c’est de l’énergie cinétique.
3. **Le diagramme** : électrique (reçue) → cinétique (utile) + thermique (perdue : le moteur chauffe un peu).

::: resultat
L’énergie utile du ventilateur est de l’énergie cinétique.
:::

::: attention Erreur fréquente
Répondre « électrique » : c’est l’énergie que le ventilateur reçoit de la prise, pas celle qu’il cède.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le grille-pain",
        "partie": _P[2],
        "enonce": r"Affirmation : « Pour un grille-pain, l’énergie utile est de l’énergie thermique. »",
        "reponse": True,
        "explication": r"""1. **L’énergie utile** : c’est celle pour laquelle on utilise l’appareil (figure).
2. **Le grille-pain** : on l’utilise pour chauffer et dorer le pain : son énergie utile est thermique.
3. **Le diagramme** : électrique (reçue) → thermique (utile) + lumineuse (perdue : les résistances rougissent). L’affirmation est vraie.

::: resultat
Vrai : pour un grille-pain, l’énergie utile est de l’énergie thermique.
:::

::: attention Erreur fréquente
Croire que l’énergie thermique est toujours perdue : elle l’est pour un moteur ou une lampe, mais elle est utile pour un appareil fait pour chauffer.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La perceuse",
        "partie": _P[3],
        "enonce": r"Une perceuse reçoit $750$ J d’énergie électrique et cède $525$ J d’énergie cinétique (rotation du foret). Quelle énergie perd-elle sous forme thermique, en J ?",
        "nature": "nombre",
        "reponses": ["225"],
        "acceptees": ["225"],
        "refusees": ["1275", "525", "750", "70"],
        "placeholder": "énergie en J",
        "explication": r"""1. **La conservation** : $E_{\text{reçue}} = E_{\text{utile}} + E_{\text{perdue}}$ (figure).
2. **Isoler l’énergie perdue** : $E_{\text{perdue}} = E_{\text{reçue}} - E_{\text{utile}}$.
3. **Calculer** : $E_{\text{perdue}} = 750 - 525 = 225$ J.

::: resultat
La perceuse perd $225$ J sous forme thermique.
:::

::: attention Erreur fréquente
Additionner ($750 + 525 = 1\,275$ J) : l’énergie perdue est une partie de l’énergie reçue, elle ne peut pas la dépasser.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La bouilloire",
        "partie": _P[3],
        "enonce": r"Une bouilloire reçoit $160\,000$ J d’énergie électrique ; l’eau en reçoit $148\,800$ J. Quel est le rendement de la bouilloire ?",
        "choix": [
            r"$93\ \%$",
            r"$7\ \%$",
            r"$108\ \%$",
            r"$0{,}93\ \%$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les énergies** : la bouilloire sert à chauffer l’eau : $E_{\text{utile}} = 148\,800$ J ; $E_{\text{reçue}} = 160\,000$ J (figure).
2. **Calculer** : $\eta = \dfrac{148\,800}{160\,000} = 0{,}93$.
3. **En pourcentage** : $0{,}93 = 93\ \%$ ; les $11\,200$ J restants chauffent la bouilloire elle-même et l’air.

::: resultat
Le rendement de la bouilloire vaut $93\ \%$.
:::

::: attention Erreur fréquente
Écrire « $0{,}93\ \%$ » : $0{,}93$ est le rendement sous forme décimale ; pour l’écrire en pourcentage, on le multiplie par $100$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le moteur du scooter",
        "partie": _P[3],
        "enonce": r"Le moteur d’un scooter fonctionne à l’essence. Le schéma donne ce qu’il reçoit et ce qu’il cède pendant une courte durée (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’énergie reçue par le moteur est de l’énergie chimique.",
            r"Le rendement du moteur vaut $25\ \%$.",
            r"L’énergie perdue vaut $2\,400$ J.",
            r"Le moteur crée $600$ J d’énergie cinétique.",
            r"$2\,400$ J $= 600$ J $+ 1\,800$ J : l’énergie se conserve.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les formes** : l’essence est un carburant : le moteur reçoit de l’énergie chimique ; la roue qui tourne correspond à l’énergie cinétique utile, le moteur chaud à l’énergie thermique perdue (figure).
2. **La conservation** : $2\,400 = 600 + 1\,800$ : l’énergie perdue vaut $1\,800$ J ; le moteur ne crée pas d’énergie, il la convertit.
3. **Le rendement** : $\eta = \dfrac{600}{2\,400} = 0{,}25 = 25\ \%$.

::: resultat
Vraies : l’énergie reçue est chimique ; le rendement vaut $25\ \%$ ; $2\,400 = 600 + 1\,800$, l’énergie se conserve.
:::

::: attention Erreur fréquente
Prendre l’énergie reçue pour l’énergie perdue : l’énergie perdue est ce qui reste quand on retire l’énergie utile, $2\,400 - 600 = 1\,800$ J.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : position, cinétique, centrale hydraulique
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La pomme de pin qui tombe",
        "partie": _P[4],
        "enonce": r"Une pomme de pin se détache d’une branche et tombe. Pendant la chute, quelle conversion d’énergie a lieu ?",
        "choix": [
            r"De l’énergie de position en énergie cinétique.",
            r"De l’énergie cinétique en énergie de position.",
            r"De l’énergie chimique en énergie cinétique.",
            r"De l’énergie thermique en énergie de position.",
        ],
        "bonne": 0,
        "explication": r"""1. **Au départ (A)** : la pomme de pin est en hauteur et immobile : elle possède de l’énergie de position (figure).
2. **Pendant la chute** : sa hauteur diminue (l’énergie de position diminue) et sa vitesse augmente (l’énergie cinétique augmente).
3. **Conclure** : l’énergie de position est convertie en énergie cinétique.

::: resultat
Pendant la chute, l’énergie de position est convertie en énergie cinétique.
:::

::: attention Erreur fréquente
Inverser le sens : c’est en montant, comme une balle lancée vers le haut, que l’énergie cinétique devient de l’énergie de position.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre objets en hauteur",
        "partie": _P[4],
        "enonce": r"Données : $E_{pp} = m \times g \times h$ ; $g = 9{,}8$ N/kg pour tous. Ranger ces objets de la plus petite énergie de position à la plus grande : un livre de $0{,}5$ kg à $10$ m de hauteur, un sac de $3$ kg à $1$ m, un pot de $2$ kg à $3$ m, un seau de $8$ kg à $0{,}5$ m.",
        "etapes": [r"Le sac de 3 kg à 1 m", r"Le seau de 8 kg à 0,5 m", r"Le livre de 0,5 kg à 10 m", r"Le pot de 2 kg à 3 m"],
        "explication": r"""1. **La méthode** : $E_{pp} = m \times g \times h$, à calculer pour chaque objet (figure).
2. **Calculer** : sac $3 \times 9{,}8 \times 1 = 29{,}4$ J ; seau $8 \times 9{,}8 \times 0{,}5 = 39{,}2$ J ; livre $0{,}5 \times 9{,}8 \times 10 = 49$ J ; pot $2 \times 9{,}8 \times 3 = 58{,}8$ J.
3. **Ranger** : $29{,}4 < 39{,}2 < 49 < 58{,}8$.

::: resultat
Le sac, le seau, le livre, le pot.
:::

::: attention Erreur fréquente
Ranger d’après la masse seule ou la hauteur seule : le seau, le plus lourd, et le livre, le plus haut, n’ont pas la plus grande énergie de position ; il faut le produit $m \times g \times h$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le plongeur",
        "partie": _P[4],
        "enonce": r"Un plongeur de $55$ kg se tient en haut d’un plongeoir, à $5{,}0$ m au-dessus de l’eau. Calculer son énergie de position par rapport à la surface de l’eau, en J. Donnée : $g = 9{,}8$ N/kg.",
        "nature": "nombre",
        "reponses": ["2695"],
        "acceptees": ["2695"],
        "refusees": ["275", "26950", "539"],
        "placeholder": "énergie en J",
        "explication": r"""1. **La relation** : $E_{pp} = m \times g \times h$, avec $h$ mesurée depuis la surface de l’eau (figure).
2. **Les valeurs** : $m = 55$ kg ; $g = 9{,}8$ N/kg ; $h = 5{,}0$ m.
3. **Calculer** : $E_{pp} = 55 \times 9{,}8 \times 5{,}0 = 2\,695$ J.

::: resultat
Le plongeur possède $2\,695$ J d’énergie de position.
:::

::: attention Erreur fréquente
Oublier $g$ ($55 \times 5 = 275$) : sans $g$, le résultat n’est pas une énergie en joules.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le rôle de l’alternateur",
        "partie": _P[5],
        "enonce": r"Affirmation : « Dans une centrale hydraulique, c’est l’alternateur qui convertit l’énergie cinétique en énergie électrique. »",
        "reponse": True,
        "explication": r"""1. **Le lac et la conduite** : l’eau du lac possède de l’énergie de position ; en descendant dans la conduite forcée, elle acquiert de l’énergie cinétique (figure).
2. **La turbine** : l’eau la fait tourner, et la turbine entraîne l’alternateur.
3. **L’alternateur** : il reçoit cette énergie cinétique et la convertit en énergie électrique. L’affirmation est vraie.

::: resultat
Vrai : l’alternateur convertit l’énergie cinétique en énergie électrique.
:::

::: attention Erreur fréquente
Attribuer la production d’électricité à la turbine : la turbine tourne, mais c’est l’alternateur, entraîné par elle, qui produit l’énergie électrique.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’eau d’un barrage",
        "partie": _P[5],
        "enonce": r"Dans une centrale hydraulique, $1{,}3$ m$^3$ d’eau descend du lac jusqu’à la turbine (figure). Données : $1$ m$^3$ d’eau a une masse de $1\,000$ kg ; $g = 9{,}8$ N/kg ; rendement de la centrale : $82\ \%$. Cocher les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"La centrale en tire $573\,300$ J d’énergie électrique.",
            r"La masse de cette eau vaut $1\,300$ kg.",
            r"Son énergie de position perdue vaut $573\,300$ J.",
            r"Pour calculer $E_{pp}$, on prend $h = 18$ m, la profondeur du lac.",
            r"Environ $103\,000$ J sont perdus, surtout sous forme thermique.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **La masse et la hauteur** : $1{,}3$ m$^3$ d’eau ont une masse de $1{,}3 \times 1\,000 = 1\,300$ kg ; $h$ est la hauteur de chute, $45$ m, et non la profondeur du lac (figure).
2. **Les énergies** : $E_{pp} = 1\,300 \times 9{,}8 \times 45 = 573\,300$ J ; l’énergie électrique vaut $0{,}82 \times 573\,300 = 470\,106$ J, pas $573\,300$ J.
3. **L’énergie perdue** : $573\,300 - 470\,106 = 103\,194$ J, soit environ $103\,000$ J, cédés surtout sous forme thermique.

::: resultat
Vraies : la masse d’eau vaut $1\,300$ kg ; son énergie de position perdue vaut $573\,300$ J ; environ $103\,000$ J sont perdus, surtout sous forme thermique.
:::

::: attention Erreur fréquente
Prendre la profondeur du lac pour $h$ : dans $E_{pp} = m \times g \times h$, $h$ est la hauteur de chute de l’eau, du lac jusqu’à la turbine.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les formes et les sources d’énergie",
        "intro": "Reconnaître une forme d’énergie, passer des kilowattheures aux joules, distinguer sources renouvelables et non renouvelables.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conversions, conservation et rendement",
        "intro": "Énergie utile et énergie perdue, diagrammes de conversion, conservation de l’énergie, calcul d’un rendement.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Énergie de position et centrale hydraulique",
        "intro": "Chute d’un objet, calcul et comparaison d’énergies de position, rôle de l’alternateur, énergie et rendement d’une centrale.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
