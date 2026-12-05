# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Gravitation et poids » (physique-chimie 3e, notion 525).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (interaction gravitationnelle,
poids), _P[2:4] (masse et poids, autres astres), _P[4:6] (mouvements des astres, situations concrètes).
Données différentes du cours (Terre-Lune, Soleil-Terre, deux élèves, fil à plomb, cartable, élève de 50 kg, sac de
147 N, pomme, astronaute de 150 kg, rover de 1 025 kg, grue, neige, bombardier d'eau, sauteur) et des exercices
(sac de 2 kg, cartable, balles, masses marquées, astronaute, rover, grue, abri, sonde, bombardier, saut à
l'élastique) : satellite, poire, Hubble, ballon de basket ; paquet de farine, smartphone, sac de billes, gourde,
sac, casque, caisse, station météo ; satellite météo, étagère et cartons, camion de sable, hélicoptère et bloc.
Épreuve : le robot lunaire (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_525", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 525,
    "titre": "Gravitation et poids",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : interaction gravitationnelle, poids
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La Terre et un satellite",
        "partie": _P[0],
        "enonce": r"La Terre et un satellite qui tourne autour d’elle s’attirent. Comment est cette interaction ?",
        "choix": [
            r"À distance et attractive.",
            r"De contact et attractive.",
            r"À distance et répulsive.",
            r"Elle n’existe que si le satellite touche l’atmosphère.",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : deux objets qui ont une masse s’attirent toujours : c’est l’interaction gravitationnelle (figure).
2. **À distance** : la Terre agit sur le satellite sans le toucher, à des centaines de kilomètres.
3. **Attractive** : chaque force est dirigée vers l’autre objet ; elles sont opposées et de même valeur.

::: resultat
L’interaction gravitationnelle entre la Terre et le satellite est à distance et attractive.
:::

::: attention Erreur fréquente
Croire qu’il faut un contact (l’air, l’atmosphère) pour que la Terre agisse : la gravitation agit aussi dans le vide.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La poire accrochée",
        "partie": _P[1],
        "enonce": r"Une poire est accrochée à une branche par sa tige. Affirmation : « Le point d’application du poids de la poire est le point où la tige est attachée à la poire. »",
        "reponse": False,
        "explication": r"""1. **La règle** : le poids d’un objet a pour point d’application son centre de gravité G (figure).
2. **La poire** : G est à l’intérieur de la poire, au centre de sa partie la plus grosse ; le poids part de G, vertical, vers le bas.
3. **La tige** : elle exerce une autre force, de contact, à son point d’attache ; ce n’est pas le poids. L’affirmation est fausse.

::: resultat
Faux : le poids de la poire part de son centre de gravité G.
:::

::: attention Erreur fréquente
Confondre le poids avec l’action du support (tige, fil, table) : le poids est l’action à distance de la Terre, appliquée en G.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ce qui fait varier la force",
        "partie": _P[0],
        "enonce": r"Deux objets s’attirent avec une force $F = G \times \dfrac{m_A \times m_B}{d^2}$. Associer chaque changement à son effet sur $F$.",
        "gauche": [
            r"On double la masse $m_A$ de l’un des objets.",
            r"On double la distance $d$.",
            r"On divise la distance $d$ par $2$.",
            r"On triple la distance $d$.",
        ],
        "droite": [r"$F$ est multipliée par $2$.", r"$F$ est divisée par $4$.", r"$F$ est multipliée par $4$.", r"$F$ est divisée par $9$."],
        "explication": r"""1. **La masse** : elle est au numérateur ; doubler $m_A$ double le produit $m_A \times m_B$, donc $F$ est multipliée par $2$ (figure).
2. **La distance** : elle est au carré, au dénominateur ; doubler $d$ multiplie $d^2$ par $4$ ($F$ divisée par $4$), la diviser par $2$ divise $d^2$ par $4$ ($F$ multipliée par $4$).
3. **Tripler $d$** : $d^2$ est multiplié par $3 \times 3 = 9$, donc $F$ est divisée par $9$.

::: resultat
Masse doublée : $F \times 2$ ; distance doublée : $F \div 4$ ; distance divisée par $2$ : $F \times 4$ ; distance triplée : $F \div 9$.
:::

::: attention Erreur fréquente
Oublier le carré : doubler la distance ne divise pas la force par $2$, mais par $4$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’attraction de la Terre sur Hubble",
        "partie": _P[0],
        "enonce": r"Le télescope spatial Hubble, de masse $m = 1{,}1 \times 10^{4}$ kg, tourne autour de la Terre à $d = 6{,}91 \times 10^{6}$ m de son centre. Données : $m_T = 5{,}97 \times 10^{24}$ kg ; $G = 6{,}67 \times 10^{-11}$. On calcule l’attraction de la Terre sur Hubble et l’on trouve $F = \ldots \times 10^{4}$ N. Quel nombre manque, arrondi au dixième ?",
        "nature": "nombre",
        "reponses": ["9,2"],
        "acceptees": ["9,2"],
        "refusees": ["1,4", "6,3", "10,8", "6,6"],
        "placeholder": "nombre arrondi au dixième",
        "explication": r"""1. **Le produit des masses** : $m_T \times m = 5{,}97 \times 10^{24} \times 1{,}1 \times 10^{4} \approx 6{,}57 \times 10^{28}$ (figure).
2. **Le carré de la distance** : $d^2 = (6{,}91 \times 10^{6})^2 \approx 4{,}77 \times 10^{13}$.
3. **Calculer** : $F = 6{,}67 \times 10^{-11} \times \dfrac{6{,}57 \times 10^{28}}{4{,}77 \times 10^{13}} \approx 9{,}2 \times 10^{4}$ N.

::: resultat
$F \approx 9{,}2 \times 10^{4}$ N : le nombre manquant est $9{,}2$.
:::

::: attention Erreur fréquente
Diviser par $d$ au lieu de $d^2$ : on trouve environ $6{,}3 \times 10^{11}$ N, un résultat faux de plusieurs puissances de dix.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le ballon de basket en vol",
        "partie": _P[1],
        "enonce": r"Une joueuse lance un ballon de basket de masse $0{,}60$ kg ; le ballon est en vol (figure). Donnée : $g = 9{,}8$ N/kg. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Pendant le vol, le ballon est soumis à son poids, bien qu’il ne touche pas la Terre.",
            r"Le poids du ballon est dirigé le long de sa trajectoire.",
            r"Le poids part du centre du ballon ; il est vertical, vers le bas.",
            r"Le poids du ballon est exercé par la main de la joueuse, qui l’a lancé.",
            r"Le poids du ballon vaut environ $5{,}9$ N.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Une action à distance** : la Terre attire le ballon sans le toucher, pendant tout le vol ; la main ne le touche plus et n’agit plus sur lui (figure).
2. **Les caractéristiques** : le poids part du centre de gravité G (le centre du ballon), il est vertical et vers le bas, quelle que soit la trajectoire.
3. **La valeur** : $P = m \times g = 0{,}60 \times 9{,}8 \approx 5{,}9$ N.

::: resultat
Vraies : le ballon en vol est soumis à son poids ; le poids part du centre du ballon, vertical, vers le bas ; il vaut environ $5{,}9$ N.
:::

::: attention Erreur fréquente
Dessiner le poids le long de la trajectoire : le poids est toujours vertical, vers le bas, même quand le ballon monte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : masse et poids, autres astres
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le paquet de farine",
        "partie": _P[2],
        "enonce": r"Sur un paquet de farine, on lit « $1$ kg ». Que désigne cette valeur ?",
        "choix": [
            r"La masse du paquet.",
            r"Le poids du paquet.",
            r"Le poids du paquet, seulement sur Terre.",
            r"Le volume du paquet.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’unité** : le kilogramme (kg) est l’unité de masse ; un poids s’exprime en newtons (N) (figure).
2. **L’instrument** : une balance mesure une masse, en kg ; un dynamomètre mesure un poids, en N.
3. **Conclure** : « $1$ kg » est la masse du paquet ; sur Terre, son poids vaut $1 \times 9{,}8 = 9{,}8$ N.

::: resultat
« $1$ kg » désigne la masse du paquet de farine.
:::

::: attention Erreur fréquente
Dire « le paquet pèse $1$ kg » en physique : un poids s’exprime en newtons ; $1$ kg est une masse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le poids d’un smartphone",
        "partie": _P[2],
        "enonce": r"Un smartphone a une masse de $190$ g. Quel est son poids sur Terre, en N, arrondi au dixième ? Donnée : $g = 9{,}8$ N/kg.",
        "nature": "nombre",
        "reponses": ["1,9"],
        "acceptees": ["1,9"],
        "refusees": ["1862", "0,19", "19", "190"],
        "placeholder": "poids en N",
        "explication": r"""1. **Convertir** : la masse doit être en kg : $190$ g $= 0{,}190$ kg (figure).
2. **La relation** : $P = m \times g = 0{,}190 \times 9{,}8 = 1{,}862$ N.
3. **Arrondir** : $P \approx 1{,}9$ N.

::: resultat
Le poids du smartphone vaut environ $1{,}9$ N.
:::

::: attention Erreur fréquente
Garder la masse en grammes : $190 \times 9{,}8 = 1\,862$, un poids mille fois trop grand.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sac de billes",
        "partie": _P[2],
        "enonce": r"Sur Terre, un sac de billes accroché à un dynamomètre lui fait indiquer $29{,}4$ N. Donnée : $g = 9{,}8$ N/kg. Affirmation : « La masse du sac de billes vaut $3$ kg. »",
        "reponse": True,
        "explication": r"""1. **Ce que mesure le dynamomètre** : le poids du sac, $P = 29{,}4$ N (figure).
2. **La relation** : $P = m \times g$, donc $m = \dfrac{P}{g}$.
3. **Calculer** : $m = \dfrac{29{,}4}{9{,}8} = 3$ kg : l’affirmation est vraie.

::: resultat
Vrai : la masse du sac de billes vaut $3$ kg.
:::

::: attention Erreur fréquente
Multiplier le poids par $g$ ($29{,}4 \times 9{,}8$) : pour trouver une masse, on divise le poids par $g$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre objets, quatre astres",
        "partie": _P[3],
        "enonce": r"Données : $g_{\text{Terre}} = 9{,}8$ N/kg ; $g_{\text{Lune}} = 1{,}6$ N/kg ; $g_{\text{Mars}} = 3{,}7$ N/kg ; $g_{\text{Jupiter}} = 24{,}8$ N/kg. Ranger ces objets du plus petit poids au plus grand : une gourde de $0{,}8$ kg sur la Terre, un sac de $3$ kg sur la Lune, un casque de $0{,}4$ kg sur Jupiter, une caisse de $2$ kg sur Mars.",
        "etapes": [r"Le sac de 3 kg sur la Lune", r"La caisse de 2 kg sur Mars", r"La gourde de 0,8 kg sur la Terre", r"Le casque de 0,4 kg sur Jupiter"],
        "explication": r"""1. **La méthode** : $P = m \times g$, avec le $g$ de l’astre où se trouve chaque objet (figure).
2. **Calculer** : sac $3 \times 1{,}6 = 4{,}8$ N ; caisse $2 \times 3{,}7 = 7{,}4$ N ; gourde $0{,}8 \times 9{,}8 = 7{,}84$ N ; casque $0{,}4 \times 24{,}8 = 9{,}92$ N.
3. **Ranger** : $4{,}8 < 7{,}4 < 7{,}84 < 9{,}92$.

::: resultat
Le sac sur la Lune, la caisse sur Mars, la gourde sur la Terre, le casque sur Jupiter.
:::

::: attention Erreur fréquente
Ranger d’après les masses : le sac, le plus massif, a ici le plus petit poids, et le casque, le plus léger, le plus grand.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une station météo sur Mars",
        "partie": _P[3],
        "enonce": r"Une station météo automatique de masse $60$ kg est installée sur Mars. Données : $g_{\text{Terre}} = 9{,}8$ N/kg ; $g_{\text{Mars}} = 3{,}7$ N/kg ; $g_{\text{Lune}} = 1{,}6$ N/kg. Cocher les affirmations justes.",
        "choix": [
            r"Sur Mars, la masse de la station vaut toujours $60$ kg.",
            r"Sur Mars, son poids vaut $60 \times 9{,}8 = 588$ N.",
            r"Sur Mars, son poids vaut $60 \times 3{,}7 = 222$ N.",
            r"Son poids est plus grand sur Mars que sur Terre.",
            r"Sur la Lune, son poids vaudrait $96$ N.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La masse** : elle ne dépend pas du lieu : $60$ kg sur Terre, sur Mars et sur la Lune (figure).
2. **Le poids sur Mars** : $P = 60 \times 3{,}7 = 222$ N ; $588$ N est le poids sur Terre ($g = 9{,}8$ N/kg) : il est plus petit sur Mars.
3. **Sur la Lune** : $P = 60 \times 1{,}6 = 96$ N.

::: resultat
Vraies : la masse reste $60$ kg ; sur Mars, le poids vaut $222$ N ; sur la Lune, il vaudrait $96$ N.
:::

::: attention Erreur fréquente
Utiliser $g_{\text{Terre}}$ pour un objet posé sur un autre astre : on prend toujours le $g$ de l’astre où se trouve l’objet.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mouvements des astres, situations concrètes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le satellite météo",
        "partie": _P[4],
        "enonce": r"Un satellite météo tourne autour de la Terre sur une orbite presque circulaire. Qu’est-ce qui le maintient sur cette orbite ?",
        "choix": [
            r"L’attraction gravitationnelle de la Terre.",
            r"Ses moteurs, allumés en permanence.",
            r"Rien : dans l’espace, aucune force ne s’exerce.",
            r"L’attraction de la Lune.",
        ],
        "bonne": 0,
        "explication": r"""1. **La force** : la Terre attire le satellite ; cette force est dirigée vers le centre de la Terre (figure).
2. **Sans elle** : le satellite partirait en ligne droite, à vitesse constante.
3. **Avec elle** : elle courbe sans cesse la trajectoire, qui devient presque circulaire : le satellite « tombe » vers la Terre sans jamais l’atteindre.

::: resultat
C’est l’attraction gravitationnelle de la Terre qui maintient le satellite sur son orbite.
:::

::: attention Erreur fréquente
Penser que l’espace est « sans gravité » : l’attraction de la Terre s’exerce aussi loin d’elle ; elle diminue avec la distance mais ne s’annule jamais.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Si la Terre n’attirait plus la Lune",
        "partie": _P[4],
        "enonce": r"Affirmation : « Si l’attraction de la Terre disparaissait brusquement, la Lune continuerait en ligne droite, à vitesse constante. »",
        "reponse": True,
        "explication": r"""1. **Sans force** : un objet sur lequel aucune force n’agit (ou dont les forces se compensent) a un mouvement rectiligne uniforme (figure).
2. **La Lune** : à l’instant où l’attraction disparaît, elle garde sa vitesse, tangente à l’orbite.
3. **Conclure** : elle partirait en ligne droite, à vitesse constante ; l’affirmation est vraie.

::: resultat
Vrai : sans l’attraction de la Terre, la Lune partirait en ligne droite, à vitesse constante.
:::

::: attention Erreur fréquente
Croire que la Lune tomberait sur la Terre : c’est justement l’attraction de la Terre qui la fait « tomber » vers elle ; sans attraction, elle s’éloignerait.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’étagère et les cartons",
        "partie": _P[5],
        "enonce": r"Une étagère supporte au maximum un poids de $300$ N. On veut y poser des cartons de livres de $8$ kg chacun. Donnée : $g = 9{,}8$ N/kg. Combien de cartons peut-on poser au maximum ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["4", "37", "38", "30"],
        "placeholder": "nombre de cartons",
        "explication": r"""1. **Le poids d’un carton** : $P = 8 \times 9{,}8 = 78{,}4$ N (figure).
2. **Comparer** : $3$ cartons pèsent $235{,}2$ N, moins que $300$ N ; $4$ cartons pèsent $313{,}6$ N, plus que $300$ N.
3. **Conclure** : on peut poser au plus $3$ cartons.

::: resultat
On peut poser au maximum $3$ cartons sur l’étagère.
:::

::: attention Erreur fréquente
Diviser $300$ par la masse ($300 \div 8 \approx 37$) : on compare des poids entre eux, en newtons, pas un poids et une masse.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le camion de sable",
        "partie": _P[5],
        "enonce": r"Un camion a une masse à vide de $4{,}5$ t. Il transporte $1\,300$ kg de sable. Donnée : $g = 9{,}8$ N/kg. Quel est le poids du camion chargé ?",
        "choix": [
            r"$56\,840$ N",
            r"$45\,400$ N",
            r"$12\,784$ N",
            r"$5\,800$ N",
        ],
        "bonne": 0,
        "explication": r"""1. **Convertir** : $4{,}5$ t $= 4\,500$ kg (figure).
2. **Additionner les masses** : $4\,500 + 1\,300 = 5\,800$ kg.
3. **Calculer le poids** : $P = 5\,800 \times 9{,}8 = 56\,840$ N.

::: resultat
Le poids du camion chargé vaut $56\,840$ N.
:::

::: attention Erreur fréquente
Ajouter une masse à un poids ($4\,500 \times 9{,}8 + 1\,300 = 45\,400$) : on additionne d’abord les masses, puis on calcule le poids total.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’hélicoptère et le bloc de béton",
        "partie": _P[5],
        "enonce": r"Un hélicoptère maintient immobile, au bout d’un câble vertical, un bloc de béton de masse $600$ kg (figure). Le câble supporte au maximum une force de $10\,500$ N. Donnée : $g = 9{,}8$ N/kg. Cocher les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"Le poids du bloc vaut $5\,880$ N.",
            r"Le câble exerce sur le bloc une force de $600$ N.",
            r"Le bloc étant immobile, la force du câble compense son poids.",
            r"Le câble pourrait tenir un bloc de $1\,100$ kg sans casser.",
            r"Le câble pourrait tenir un bloc de $950$ kg sans casser.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le poids** : $P = 600 \times 9{,}8 = 5\,880$ N ; $600$ est la masse, en kg, pas une force (figure).
2. **Immobile** : les forces se compensent ; le câble tire vers le haut avec $5\,880$ N, moins que $10\,500$ N : il tient.
3. **Les autres blocs** : $1\,100 \times 9{,}8 = 10\,780$ N, plus que $10\,500$ N (le câble casserait) ; $950 \times 9{,}8 = 9\,310$ N, moins que $10\,500$ N (il tient).

::: resultat
Vraies : le poids du bloc vaut $5\,880$ N ; la force du câble compense ce poids ; le câble tiendrait un bloc de $950$ kg.
:::

::: attention Erreur fréquente
Comparer une masse à la charge maximale du câble : on calcule d’abord le poids, en newtons, puis on le compare à $10\,500$ N.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’interaction gravitationnelle et le poids",
        "intro": "Attraction à distance, ce qui fait varier la force, calcul avec la formule, caractéristiques du poids.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Masse et poids, le poids sur d’autres astres",
        "intro": "Kilogrammes ou newtons, conversion des grammes, retrouver une masse, comparer des poids d’un astre à l’autre.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les mouvements des astres et le poids au quotidien",
        "intro": "Satellites et Lune retenus par l’attraction, charge maximale, additionner des masses, câble qui tient ou qui casse.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
