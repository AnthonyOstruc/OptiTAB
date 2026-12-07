# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Sources, formes et conversions d'énergie » (PC 4e, notion 542).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (formes d'énergie, sources, chaînes énergétiques avec réservoir en ellipse et
convertisseurs en rectangles, bilans reçue = utile + perdue, E = P × t).
Parties = les cinq sections de contenu du cours ; la section VI « Les erreurs à éviter » récapitule les pièges des
parties I à V : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (formes, sources), _P[2:3] (conversions), _P[3:5] (conservation, E = P × t).
Données différentes du cours (vélo, barrage, pile, pomme, radiateur, ballon lancé, éolienne, panneau solaire, lampe,
moteur 100 J / 80 J, radiateur 1 500 W 3 h, lampe 10 W 60 s, veille 5 W), des exercices (bouilloire, sèche-cheveux,
pile et lampe…) et de la fiche : boule de bowling, pot de fleurs sur un balcon, bille, tablette de chocolat,
bouillotte, valise sur une armoire, fioul, marées, kérosène, géothermie, ventilateur, perceuse sans fil, dynamo,
grille-pain, tondeuse à essence, phare, plaque de cuisson, trottinette électrique, skateur, mixeur 750 J / 540 J,
console 140 W 2 h 30, aspirateur 1 800 W 10 min, box 15 W 24 h, ballon d'eau chaude 2,2 kW 3 h à 0,25 €,
biogaz de la ferme (650 / 270 / 240 kJ, 250 kW, 20 h, 0,18 €).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_542", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 542,
    "titre": "Sources, formes et conversions d’énergie",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : formes et sources d'énergie
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La boule de bowling",
        "partie": _P[0],
        "enonce": r"Une boule de bowling roule sur la piste. Quelle forme d’énergie possède-t-elle parce qu’elle se déplace ?",
        "figure": "a1_enonce",
        "choix": [
            r"De l’énergie de mouvement.",
            r"De l’énergie de position.",
            r"De l’énergie lumineuse.",
            r"De l’énergie électrique.",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce qu’on observe** : la boule se déplace le long de la piste (figure).
2. **La forme d’énergie** : un objet qui se déplace possède de l’énergie de mouvement.
3. **La conclusion** : la boule possède de l’énergie de mouvement ; elle la transfère aux quilles en les percutant.

::: resultat
De l’énergie de mouvement.
:::

::: attention Erreur fréquente
Répondre « énergie de position » : celle-ci concerne un objet en hauteur ; ici, c’est le déplacement de la boule qui compte.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le pot de fleurs du balcon",
        "partie": _P[0],
        "enonce": r"Un pot de fleurs posé sur le rebord d’un balcon, au troisième étage, possède de l’énergie de position.",
        "reponse": True,
        "explication": r"""1. **La situation** : le pot est immobile, mais il est en hauteur, à plusieurs mètres du sol (figure).
2. **La forme d’énergie** : un objet en hauteur possède de l’énergie de position.
3. **La conclusion** : s’il tombait, cette énergie de position se convertirait en énergie de mouvement ; l’affirmation est vraie.

::: resultat
Vrai : le pot est en hauteur, il possède de l’énergie de position.
:::

::: attention Erreur fréquente
Penser qu’un objet immobile n’a aucune énergie : immobile, il n’a pas d’énergie de mouvement, mais il peut avoir de l’énergie de position.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître les formes",
        "partie": _P[0],
        "enonce": r"Associer chaque situation à la forme d’énergie qui la décrit.",
        "gauche": [
            r"Une bille qui roule sur le sol",
            r"Une valise posée en haut d’une armoire",
            r"Une tablette de chocolat",
            r"Une bouillotte remplie d’eau chaude",
        ],
        "droite": [
            r"Énergie de mouvement",
            r"Énergie de position",
            r"Énergie chimique",
            r"Énergie thermique",
        ],
        "explication": r"""1. **Le mouvement et la hauteur** : la bille se déplace (énergie de mouvement) ; la valise est en hauteur (énergie de position) (figure).
2. **L’énergie stockée** : le chocolat, comme tous les aliments, contient de l’énergie chimique.
3. **La température** : la bouillotte chaude possède de l’énergie thermique, qu’elle transfère au lit.

::: resultat
Bille → mouvement ; valise → position ; chocolat → chimique ; bouillotte → thermique.
:::

::: attention Erreur fréquente
Associer la tablette de chocolat à l’énergie thermique : l’énergie des aliments est chimique, même s’ils peuvent ensuite nous réchauffer.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le fioul",
        "partie": _P[1],
        "enonce": r"Le fioul, brûlé dans certaines chaudières, est fabriqué à partir du pétrole. Comment classer cette source d’énergie ?",
        "choix": [
            r"Non renouvelable : les réserves de pétrole s’épuisent.",
            r"Renouvelable : on peut en acheter chaque année.",
            r"Renouvelable : le pétrole vient d’êtres vivants.",
            r"Renouvelable : il chauffe sans rien rejeter.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’origine** : le fioul vient du pétrole, formé en des millions d’années (figure).
2. **Le critère** : une source est renouvelable si elle se reconstitue rapidement, à l’échelle d’une vie humaine ; le pétrole ne se reforme pas à cette échelle.
3. **La conclusion** : le fioul est une source non renouvelable, comme le pétrole dont il est tiré.

::: resultat
Non renouvelable : les réserves de pétrole s’épuisent.
:::

::: attention Erreur fréquente
Croire qu’une source est renouvelable parce qu’on peut encore en acheter : c’est la vitesse de reconstitution qui compte, pas la disponibilité aujourd’hui.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Sources et environnement",
        "partie": _P[1],
        "enonce": r"Cocher toutes les affirmations justes.",
        "choix": [
            r"L’énergie des marées est une source renouvelable.",
            r"Une source renouvelable n’a aucun effet sur l’environnement.",
            r"Le kérosène brûlé par les avions rejette du dioxyde de carbone.",
            r"La chaleur du sous-sol (géothermie) est une source renouvelable.",
            r"L’uranium des centrales nucléaires est une source renouvelable.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les sources renouvelables** : les marées reviennent deux fois par jour et la chaleur du sous-sol se renouvelle en permanence (figure).
2. **Les sources non renouvelables** : le kérosène vient du pétrole, combustible fossile qui rejette du dioxyde de carbone en brûlant ; l’uranium ne se reforme pas, il n’est pas renouvelable.
3. **L’environnement** : une usine marémotrice ou une éolienne modifient aussi les paysages et les milieux naturels ; « renouvelable » ne veut pas dire « sans effet ».

::: resultat
Vraies : marées renouvelables ; le kérosène rejette du dioxyde de carbone ; géothermie renouvelable.
:::

::: attention Erreur fréquente
Classer l’uranium parmi les sources renouvelables parce que les centrales nucléaires rejettent peu de dioxyde de carbone : ses réserves s’épuisent.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conversions d'énergie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le ventilateur",
        "partie": _P[2],
        "enonce": r"Un ventilateur est branché sur une prise. Quelle conversion d’énergie réalise son moteur ?",
        "choix": [
            r"Énergie électrique → énergie de mouvement.",
            r"Énergie de mouvement → énergie électrique.",
            r"Énergie chimique → énergie lumineuse.",
            r"Énergie thermique → énergie électrique.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’énergie reçue** : le ventilateur reçoit de l’énergie électrique par la prise (figure).
2. **L’énergie utile** : les pales tournent et mettent l’air en mouvement : c’est de l’énergie de mouvement.
3. **La conclusion** : le moteur convertit l’énergie électrique en énergie de mouvement ; une partie est perdue sous forme thermique.

::: resultat
Énergie électrique → énergie de mouvement.
:::

::: attention Erreur fréquente
Inverser le sens : l’énergie de mouvement en électrique, c’est ce que fait un alternateur ou une dynamo, pas un moteur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La perceuse sans fil",
        "partie": _P[2],
        "enonce": r"Remettre dans l’ordre la chaîne énergétique d’une perceuse sans fil, du réservoir aux sorties.",
        "etapes": [
            r"La batterie : le réservoir d’énergie.",
            r"Le transfert d’énergie électrique de la batterie vers le moteur.",
            r"Le moteur : le convertisseur.",
            r"Les sorties : énergie de mouvement du foret (utile) et énergie thermique (perdue).",
        ],
        "explication": r"""1. **Le réservoir** : l’énergie vient de la batterie (figure).
2. **Le transfert et le convertisseur** : la batterie transfère de l’énergie électrique au moteur, qui la convertit.
3. **Les sorties** : le foret tourne (énergie de mouvement utile) et le moteur chauffe (énergie thermique perdue).

::: resultat
Batterie, transfert électrique, moteur, sorties utile et perdue.
:::

::: attention Erreur fréquente
Arrêter la chaîne à l’énergie utile : l’énergie perdue, thermique, fait partie de la chaîne.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des convertisseurs",
        "partie": _P[2],
        "enonce": r"Associer chaque convertisseur à la conversion qu’il réalise.",
        "gauche": [
            r"La dynamo d’un vélo",
            r"Un grille-pain",
            r"Une tondeuse à essence",
            r"Le phare d’une voiture",
        ],
        "droite": [
            r"De mouvement → électrique",
            r"Électrique → thermique",
            r"Chimique → de mouvement",
            r"Électrique → lumineuse",
        ],
        "explication": r"""1. **La dynamo** : la roue qui tourne la met en mouvement ; elle fournit de l’énergie électrique à la lampe du vélo (figure).
2. **Le grille-pain et le phare** : ils reçoivent de l’énergie électrique ; le grille-pain fournit de l’énergie thermique (utile), le phare de l’énergie lumineuse.
3. **La tondeuse** : son moteur brûle l’essence (énergie chimique) et fait tourner la lame (énergie de mouvement).

::: resultat
Dynamo → de mouvement en électrique ; grille-pain → électrique en thermique ; tondeuse → chimique en de mouvement ; phare → électrique en lumineuse.
:::

::: attention Erreur fréquente
Penser que la tondeuse à essence reçoit de l’énergie électrique : son réservoir est l’essence, de l’énergie chimique.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La plaque de cuisson",
        "partie": _P[2],
        "enonce": r"Pour une plaque de cuisson électrique, l’énergie thermique qu’elle fournit est de l’énergie perdue.",
        "reponse": False,
        "explication": r"""1. **Le but de l’appareil** : une plaque de cuisson sert à chauffer la casserole et les aliments (figure).
2. **L’énergie utile** : l’énergie utile est celle que l’on veut obtenir ; ici, c’est l’énergie thermique.
3. **La conclusion** : l’énergie thermique transférée à la casserole est utile ; seule la chaleur qui part dans l’air de la cuisine est perdue. L’affirmation est fausse.

::: resultat
Faux : pour une plaque de cuisson, l’énergie thermique est l’énergie utile.
:::

::: attention Erreur fréquente
Classer toujours l’énergie thermique en « perdue » : cela dépend de l’appareil ; pour un appareil de chauffage, elle est utile.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La trottinette électrique",
        "partie": _P[2],
        "enonce": r"La batterie d’une trottinette électrique alimente un moteur qui fait tourner la roue. Cocher toutes les affirmations justes.",
        "choix": [
            r"La batterie est le réservoir d’énergie.",
            r"Le moteur convertit l’énergie électrique en énergie de mouvement.",
            r"L’énergie thermique du moteur est l’énergie utile.",
            r"La batterie transfère de l’énergie de mouvement au moteur.",
            r"Une partie de l’énergie est perdue sous forme thermique.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le réservoir** : la batterie stocke l’énergie ; elle transfère de l’énergie électrique au moteur, pas de l’énergie de mouvement (figure).
2. **Le convertisseur** : le moteur convertit l’énergie électrique en énergie de mouvement, l’énergie utile.
3. **Les pertes** : le moteur chauffe ; cette énergie thermique est perdue, elle n’est pas utile.

::: resultat
Vraies : la batterie est le réservoir ; le moteur convertit l’énergie électrique en énergie de mouvement ; une partie est perdue sous forme thermique.
:::

::: attention Erreur fréquente
Légender la flèche entre la batterie et le moteur « énergie de mouvement » : c’est le moteur qui produit le mouvement, il reçoit de l’énergie électrique.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : conservation et E = P × t
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le skateur freine",
        "partie": _P[3],
        "enonce": r"Un skateur freine en frottant sa chaussure sur le sol : il ralentit. Que devient son énergie de mouvement ?",
        "choix": [
            r"Elle est convertie, surtout en énergie thermique.",
            r"Elle disparaît.",
            r"Elle est convertie en énergie électrique.",
            r"Elle redevient de l’énergie chimique dans ses muscles.",
        ],
        "bonne": 0,
        "explication": r"""1. **La conservation** : l’énergie ne disparaît pas et n’apparaît pas ; elle se transforme (figure).
2. **Le frottement** : la semelle et le sol chauffent pendant le freinage.
3. **La conclusion** : l’énergie de mouvement est convertie, surtout en énergie thermique (et un peu en son).

::: resultat
Elle est convertie, surtout en énergie thermique.
:::

::: attention Erreur fréquente
Dire que l’énergie « disparaît » quand un objet s’arrête : elle change de forme.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le mixeur",
        "partie": _P[3],
        "enonce": r"Un mixeur reçoit $750$ J d’énergie électrique et fournit $540$ J d’énergie de mouvement aux lames. Quelle énergie perd-il, en J ?",
        "nature": "nombre",
        "reponses": ["210"],
        "placeholder": "énergie en J",
        "acceptees": ["210"],
        "refusees": ["1290", "540", "750"],
        "explication": r"""1. **La conservation** : énergie reçue $=$ énergie utile $+$ énergie perdue (figure).
2. **Le calcul** : énergie perdue $= 750 - 540 = 210$ J.
3. **Le contrôle** : $540 + 210 = 750$ J, l’énergie reçue.

::: resultat
$210$ J
:::

::: attention Erreur fréquente
Additionner l’énergie reçue et l’énergie utile ($1~290$ J) : l’énergie perdue est la différence entre les deux.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La console de jeux",
        "partie": _P[4],
        "enonce": r"Une console de jeux de puissance $140$ W fonctionne pendant $2$ h $30$ min. Quelle énergie convertit-elle, en kWh ?",
        "nature": "nombre",
        "reponses": ["0,35"],
        "placeholder": "énergie en kWh",
        "acceptees": ["0,35", "0.35"],
        "refusees": ["350", "0,28", "21000", "1260000", "0,042"],
        "explication": r"""1. **Les unités** : pour des kWh, il faut $P$ en kW et $t$ en h : $140$ W $= 0{,}14$ kW et $2$ h $30$ min $= 2{,}5$ h (figure).
2. **Le calcul** : $E = P \times t = 0{,}14 \times 2{,}5 = 0{,}35$ kWh.
3. **Le contrôle** : $140 \times 2{,}5 = 350$ Wh, soit $0{,}35$ kWh.

::: resultat
$E = 0{,}35$ kWh
:::

::: attention Erreur fréquente
Écrire $2$ h $30$ min $= 2{,}3$ h : $30$ min, c’est une demi-heure, donc $2{,}5$ h.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Aspirateur ou box internet",
        "partie": _P[4],
        "enonce": r"Un aspirateur de $1~800$ W utilisé $10$ min consomme plus d’énergie qu’une box internet de $15$ W allumée $24$ h.",
        "reponse": False,
        "explication": r"""1. **L’aspirateur** : $1{,}8$ kW pendant $10$ min, soit $\dfrac{1}{6}$ h : $E = 1{,}8 \times \dfrac{1}{6} = 0{,}3$ kWh.
2. **La box** : $0{,}015$ kW pendant $24$ h : $E = 0{,}015 \times 24 = 0{,}36$ kWh.
3. **La comparaison** : $0{,}3 \lt 0{,}36$ : la box, peu puissante mais allumée longtemps, consomme plus (figure). L’affirmation est fausse.

::: resultat
Faux : l’aspirateur consomme $0{,}3$ kWh et la box $0{,}36$ kWh.
:::

::: attention Erreur fréquente
Comparer les puissances au lieu des énergies : l’énergie dépend aussi de la durée de fonctionnement.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le ballon d’eau chaude",
        "partie": _P[4],
        "enonce": r"Un ballon d’eau chaude électrique de puissance $2{,}2$ kW chauffe $3$ h par jour. Le kWh coûte $0{,}25$ €. Cocher toutes les affirmations justes.",
        "choix": [
            r"Il consomme $6{,}6$ kWh par jour.",
            r"Il consomme $2{,}2 \times 3 \times 60 = 396$ kWh par jour.",
            r"Sur $30$ jours, son fonctionnement coûte $49{,}50$ €.",
            r"Sa puissance, $2{,}2$ kW, est l’énergie qu’il consomme chaque jour.",
            r"Chaque jour, il consomme $6{,}6 \times 3~600~000$ J.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’énergie d’un jour** : $E = 2{,}2 \times 3 = 6{,}6$ kWh ($P$ en kW, $t$ en h) ; multiplier par $60$ mélangerait heures et minutes (figure).
2. **Le coût sur 30 jours** : $6{,}6 \times 30 = 198$ kWh, puis $198 \times 0{,}25 = 49{,}50$ €.
3. **Les unités** : $1$ kWh $= 3~600~000$ J, donc $6{,}6$ kWh $= 6{,}6 \times 3~600~000$ J ; la puissance (en kW) n’est pas une énergie.

::: resultat
Vraies : $6{,}6$ kWh par jour ; $49{,}50$ € sur $30$ jours ; $6{,}6 \times 3~600~000$ J par jour.
:::

::: attention Erreur fréquente
Confondre puissance et énergie : $2{,}2$ kW indique l’énergie convertie chaque seconde, l’énergie d’une journée dépend de la durée.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Formes et sources d’énergie",
        "intro": "Mouvement, position, thermique, lumineuse, électrique, chimique ; sources renouvelables ou non.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conversions et chaînes énergétiques",
        "intro": "Réservoir, convertisseurs, transferts ; énergie utile et énergie perdue.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Conservation de l’énergie et E = P × t",
        "intro": "Reçue = utile + perdue ; calculer une énergie en J ou en kWh, puis son coût.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
