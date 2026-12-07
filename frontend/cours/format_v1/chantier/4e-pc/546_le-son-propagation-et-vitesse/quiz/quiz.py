# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le son : propagation et vitesse » (PC 4e, notion 546).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (source qui vibre, propagation de proche en proche, aller-retour de l'écho, échelle des
fréquences et des niveaux sonores ; réponses en vert, énoncés sans réponse).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (production, propagation), _P[2:4] (vitesse, orage-écho-sonar), _P[4:6] (fréquence, niveau).
Données différentes du cours (diapason 440 Hz, 2 s → 680 m, 170 m → 0,5 s, 1,7 km → 5 s, orage 6 s, écho 3 s → 510 m,
sonar 0,080 s, 100 dB → 15 min) et des exercices (guitare, haut-parleur, tambour, cloche, sons de 10 à 40 000 Hz,
orage 4,5 s et 9,0 s, concert 170 m, plongeur 300 m, rail 1 000 m, falaise 2,0 s et 1,2 s, sonar 0,020 s, tableau
85 → 100 dB) : règle qui claque, bille sur une membrane, violon, table en bois, baleine 4 s, orage 7 s, immeuble
0,7 s, chauve-souris 0,06 s, 50 et 5 000 Hz, sifflet 30 000 Hz, xylophone 2 640 vibrations en 3 s, 96 dB, 103 dB,
feu d'artifice de Zoé (900 m sous l'eau, 2,5 s, colline 2,2 s, 12 / 4 000 / 25 000 Hz, 106 dB).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_546", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 546,
    "titre": "Le son : propagation et vitesse",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : production et propagation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La règle qui claque",
        "partie": _P[0],
        "enonce": r"On fait dépasser une règle en plastique du bord d’une table, puis on la fait claquer : elle produit un son. Pourquoi ?",
        "choix": [
            r"Elle vibre : elle fait des allers-retours rapides autour de sa position de repos.",
            r"Elle se déplace jusqu’à l’oreille.",
            r"Elle chauffe en frottant contre la table.",
            r"Elle aspire l’air qui l’entoure.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’observation** : après le claquement, l’extrémité de la règle fait des allers-retours très rapides de part et d’autre de sa position de repos (figure).
2. **La définition** : un objet qui vibre produit un son ; c’est une source sonore.
3. **La conclusion** : la règle produit un son parce qu’elle vibre ; quand elle s’immobilise, le son s’arrête.

::: resultat
Elle vibre.
:::

::: attention Erreur fréquente
Penser que c’est le seul choc contre la table qui fait le son : le son dure tant que la règle vibre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La bille qui sautille",
        "partie": _P[0],
        "enonce": r"On pose une petite bille sur la membrane d’un haut-parleur tourné vers le haut : quand il émet un son fort, la bille sautille. Cette expérience montre que la membrane vibre.",
        "reponse": True,
        "explication": r"""1. **L’observation** : la bille est soulevée puis retombe sans cesse : la membrane qui la porte bouge (figure).
2. **L’interprétation** : la membrane fait des allers-retours rapides : elle vibre.
3. **La conclusion** : un haut-parleur qui émet un son vibre ; l’affirmation est vraie.

::: resultat
Vrai : la membrane vibre.
:::

::: attention Erreur fréquente
Croire que la bille saute sans que la membrane bouge : c’est la vibration de la membrane, la source sonore, qui la fait sautiller.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du violon à l’oreille",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes du trajet du son, du violon jusqu’à l’oreille d’un auditeur.",
        "etapes": [
            r"L’archet frotte la corde, qui se met à vibrer.",
            r"La caisse du violon et l’air voisin se mettent à vibrer.",
            r"La vibration se transmet dans l’air, de proche en proche.",
            r"Le tympan de l’auditeur se met à vibrer.",
        ],
        "explication": r"""1. **La source** : la corde frottée vibre ; elle fait vibrer la caisse du violon, qui fait vibrer l’air voisin (figure).
2. **Le milieu** : chaque couche d’air fait vibrer la suivante ; la vibration se propage de proche en proche.
3. **Le récepteur** : la vibration atteint l’oreille et fait vibrer le tympan.

::: resultat
Corde → caisse et air voisin → propagation dans l’air → tympan.
:::

::: attention Erreur fréquente
Placer la propagation dans l’air avant la vibration de la source : rien ne se propage tant qu’aucun objet ne vibre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’oreille sur la table",
        "partie": _P[1],
        "enonce": r"Un élève colle son oreille contre une longue table en bois ; à l’autre bout, un camarade gratte doucement la table avec un ongle. L’élève l’entend nettement, alors qu’il l’entend à peine sans coller l’oreille. Pourquoi ?",
        "choix": [
            r"Le son se propage dans le bois de la table, souvent mieux que dans l’air.",
            r"Le son ne peut se propager que dans les solides.",
            r"Le bois produit lui-même un son plus fort que l’ongle.",
            r"Le son voyage dans le vide qui se trouve à l’intérieur du bois.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les milieux** : le son se propage dans les gaz, les liquides et les solides (figure).
2. **Le solide** : dans le bois, la vibration se transmet de proche en proche, souvent mieux que dans l’air.
3. **La conclusion** : l’oreille collée reçoit le son par le bois : elle l’entend nettement.

::: resultat
Le son se propage dans le bois, mieux que dans l’air.
:::

::: attention Erreur fréquente
Croire que le son ne passe que par l’air : il traverse aussi les solides et les liquides.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le son d’une enceinte",
        "partie": _P[1],
        "enonce": r"Une enceinte diffuse de la musique dans une salle (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Les molécules d’air vibrent sur place, en se serrant puis en s’écartant.",
            r"Les molécules d’air voyagent de l’enceinte jusqu’à l’oreille.",
            r"C’est la vibration qui se propage, pas la matière.",
            r"Si l’on retirait tout l’air entre l’enceinte et l’oreille, le son ne parviendrait plus à l’oreille.",
            r"Le son ne se propage que dans les gaz.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le modèle** : la membrane de l’enceinte fait vibrer les molécules d’air voisines ; chacune vibre sur place et fait vibrer les suivantes : des zones serrées et des zones espacées se propagent (figure).
2. **Ce qui voyage** : la vibration, pas l’air ; dans le vide, sans molécules à faire vibrer, le son ne se propage pas.
3. **Les autres milieux** : le son se propage aussi dans les liquides et dans les solides.

::: resultat
Vraies : les molécules vibrent sur place ; la vibration se propage, pas la matière ; sans air, plus de son.
:::

::: attention Erreur fréquente
Croire que l’air « coule » de l’enceinte vers l’oreille : il n’y a aucun courant d’air, seulement une vibration.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : vitesse, orage, écho, sonar
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Vitesses du son",
        "partie": _P[2],
        "enonce": r"Associer chaque milieu à la vitesse du son dans ce milieu.",
        "gauche": [
            r"L’air",
            r"L’eau",
            r"L’acier",
            r"Le vide",
        ],
        "droite": [
            r"Environ $340$ m/s",
            r"Environ $1~500$ m/s",
            r"Environ $5~000$ m/s",
            r"Le son ne s’y propage pas",
        ],
        "explication": r"""1. **Les gaz** : dans l’air, le son va à environ $340$ m/s (figure).
2. **Liquides et solides** : il va plus vite dans l’eau, environ $1~500$ m/s, et encore plus dans l’acier, environ $5~000$ m/s.
3. **Le vide** : sans molécules à faire vibrer, le son ne s’y propage pas.

::: resultat
Air → $340$ m/s ; eau → $1~500$ m/s ; acier → $5~000$ m/s ; vide → pas de son.
:::

::: attention Erreur fréquente
Penser que le son est plus rapide dans l’air que dans l’eau ou l’acier : c’est l’inverse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le chant de la baleine",
        "partie": _P[2],
        "enonce": r"Le chant d’une baleine met $4$ s pour parvenir, à travers l’eau, à un micro sous-marin, un hydrophone (figure). On prend $1~500$ m/s pour la vitesse du son dans l’eau. À quelle distance, en mètres, se trouve la baleine ?",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["6000"],
        "placeholder": "distance en m",
        "acceptees": ["6000", "6 000"],
        "refusees": ["1360", "375", "6", "0,0027"],
        "explication": r"""1. **La relation** : $d = v \times t$, avec $v$ en m/s et $t$ en s (figure).
2. **Le milieu** : le chant traverse l’eau : $v = 1~500$ m/s.
3. **Le calcul** : $d = 1~500 \times 4 = 6~000$ m, soit $6$ km.

::: resultat
$d = 6~000$ m
:::

::: attention Erreur fréquente
Prendre la vitesse du son dans l’air ($340 \times 4 = 1~360$ m) : le chant se propage dans l’eau.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Un orage",
        "partie": _P[3],
        "enonce": r"Pendant un orage, Malik compte $7$ s entre l’éclair et le tonnerre (figure). À quelle distance se trouve l’orage ?",
        "figure": "b3_enonce",
        "choix": [
            r"$2~380$ m, soit environ $2{,}4$ km",
            r"Environ $49$ m",
            r"Environ $21$ km",
            r"$2~380$ km",
        ],
        "bonne": 0,
        "explication": r"""1. **La lumière et le son** : l’éclair est vu presque aussitôt ; les $7$ s mesurent le trajet du tonnerre dans l’air (figure).
2. **Le calcul** : $d = 340 \times 7 = 2~380$ m, soit environ $2{,}4$ km.
3. **Le contrôle** : avec la règle pratique de $3$ s par kilomètre, $7 \div 3 \approx 2{,}3$ km, ce qui concorde.

::: resultat
$d = 2~380$ m, environ $2{,}4$ km.
:::

::: attention Erreur fréquente
Multiplier par $3$ au lieu de diviser ($21$ km) : la règle pratique compte $3$ secondes pour $1$ kilomètre.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’écho de l’immeuble",
        "partie": _P[3],
        "enonce": r"Face à un grand immeuble, Lou frappe dans ses mains et entend l’écho $0{,}7$ s plus tard (figure). L’immeuble est à $238$ m de Lou.",
        "figure": "b4_enonce",
        "reponse": False,
        "explication": r"""1. **L’aller-retour** : le son va jusqu’à l’immeuble puis revient ; en $0{,}7$ s, il parcourt $340 \times 0{,}7 = 238$ m (figure).
2. **La distance** : $238$ m est la distance aller-retour ; l’immeuble est à $238 \div 2 = 119$ m.
3. **La conclusion** : l’affirmation est fausse.

::: resultat
Faux : l’immeuble est à $119$ m.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ : dans un écho, le son parcourt deux fois la distance.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La chauve-souris",
        "partie": _P[3],
        "enonce": r"Dans le noir, une chauve-souris émet un ultrason ; son écho, renvoyé par un insecte, lui revient $0{,}06$ s plus tard (figure). On prend $340$ m/s pour la vitesse du son dans l’air. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’insecte est à $20{,}4$ m de la chauve-souris.",
            r"L’ultrason a parcouru $20{,}4$ m en tout, aller et retour.",
            r"L’insecte est à $10{,}2$ m de la chauve-souris.",
            r"Il faut faire le calcul avec $1~500$ m/s, car il s’agit d’ultrasons.",
            r"La chauve-souris utilise le même principe que le sonar d’un bateau.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **L’aller-retour** : en $0{,}06$ s, l’ultrason parcourt $340 \times 0{,}06 = 20{,}4$ m, aller et retour (figure).
2. **La distance de l’insecte** : $20{,}4 \div 2 = 10{,}2$ m.
3. **La vitesse et le principe** : l’ultrason se propage ici dans l’air, à $340$ m/s comme les autres sons ; émettre un son et écouter son écho, c’est le principe du sonar.

::: resultat
Vraies : $20{,}4$ m aller-retour ; insecte à $10{,}2$ m ; même principe que le sonar.
:::

::: attention Erreur fréquente
Changer de vitesse parce qu’il s’agit d’ultrasons : la vitesse du son dépend du milieu, ici l’air.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : fréquence, niveau sonore
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Grave ou aigu",
        "partie": _P[4],
        "enonce": r"Un son a une fréquence de $50$ Hz, un autre de $5~000$ Hz. Lequel est le plus aigu ?",
        "choix": [
            r"Celui de $5~000$ Hz : sa source vibre plus vite.",
            r"Celui de $50$ Hz : sa source vibre plus lentement.",
            r"Ils sont aussi aigus l’un que l’autre.",
            r"On ne peut pas le savoir avec les fréquences.",
        ],
        "bonne": 0,
        "explication": r"""1. **La fréquence** : c’est le nombre de vibrations par seconde de la source, en hertz (figure).
2. **Grave ou aigu** : un son aigu a une grande fréquence, un son grave une petite fréquence.
3. **La comparaison** : $5~000$ Hz $> 50$ Hz : le son de $5~000$ Hz est le plus aigu ; les deux sont audibles.

::: resultat
Le son de $5~000$ Hz.
:::

::: attention Erreur fréquente
Confondre aigu et fort : la fréquence dit si un son est grave ou aigu, le niveau sonore dit s’il est faible ou fort.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sifflet pour chien",
        "partie": _P[4],
        "enonce": r"Un sifflet pour chien émet un son de fréquence $30~000$ Hz : c’est un ultrason, que l’oreille humaine n’entend pas.",
        "reponse": True,
        "explication": r"""1. **Le domaine audible** : l’oreille humaine entend de $20$ Hz à $20~000$ Hz (figure).
2. **La comparaison** : $30~000$ Hz $> 20~000$ Hz : ce son est au-delà du domaine audible ; c’est un ultrason.
3. **La conclusion** : l’humain ne l’entend pas, le chien oui : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Croire que tout son produit est entendu : en dessous de $20$ Hz ou au-delà de $20~000$ Hz, l’oreille humaine ne perçoit rien.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La lame de xylophone",
        "partie": _P[4],
        "enonce": r"Une lame de xylophone effectue $2~640$ vibrations en $3$ s. Quelle est, en hertz, la fréquence du son qu’elle produit ?",
        "nature": "nombre",
        "reponses": ["880"],
        "placeholder": "fréquence en Hz",
        "acceptees": ["880"],
        "refusees": ["7920", "2640", "2643", "0,0011"],
        "explication": r"""1. **La définition** : la fréquence est le nombre de vibrations par seconde ; $1$ Hz correspond à une vibration par seconde (figure).
2. **Le calcul** : $2~640 \div 3 = 880$ vibrations par seconde.
3. **La conclusion** : $f = 880$ Hz, un son audible, compris entre $20$ Hz et $20~000$ Hz.

::: resultat
$f = 880$ Hz
:::

::: attention Erreur fréquente
Garder $2~640$ Hz : ces vibrations sont comptées sur $3$ s, il faut les ramener à une seconde.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le sonomètre du spectacle",
        "partie": _P[5],
        "enonce": r"Pendant un spectacle, un sonomètre affiche $96$ dB (figure). Que faut-il en conclure ?",
        "figure": "c4_enonce",
        "choix": [
            r"L’oreille risque d’être abîmée, d’autant plus que l’écoute est longue : il faut se protéger.",
            r"Aucun risque : le son ne devient dangereux qu’à partir de $120$ dB.",
            r"Aucun risque tant que le son n’est pas douloureux.",
            r"Le risque ne dépend pas de la durée d’écoute.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le seuil de risque** : à partir de $85$ dB, l’oreille risque d’être abîmée ; $96$ dB dépasse ce seuil (figure).
2. **La durée** : plus l’exposition est longue, plus le risque est grand ; vers $120$ dB, le son devient même douloureux.
3. **La conclusion** : il faut se protéger : faire des pauses, s’éloigner des enceintes, porter des bouchons d’oreilles.

::: resultat
Il y a un risque pour l’oreille : il faut se protéger.
:::

::: attention Erreur fréquente
Attendre que le son fasse mal pour se protéger : l’oreille est abîmée bien avant le seuil de douleur.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le DJ et ses enceintes",
        "partie": _P[5],
        "enonce": r"Un DJ travaille près de ses enceintes, où le niveau sonore atteint $103$ dB. Règle du cours : à $85$ dB, $8$ h par jour au plus, et cette durée est divisée par $2$ chaque fois que le niveau augmente de $3$ dB. Cocher toutes les affirmations justes.",
        "choix": [
            r"$103$ dB dépasse le seuil de risque de $85$ dB.",
            r"À $103$ dB, la durée maximale conseillée est de $7{,}5$ min par jour.",
            r"Rester $1$ h par jour à ce niveau est sans risque.",
            r"Des bouchons d’oreilles diminuent le niveau sonore qui parvient à ses oreilles.",
            r"Les lésions de l’oreille guérissent toujours en quelques jours.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les paliers** : de $85$ à $103$ dB, le niveau augmente de $18$ dB, soit $18 \div 3 = 6$ paliers de $3$ dB (figure).
2. **La durée** : $8$ h $= 480$ min, divisée $6$ fois par $2$ : $480 \div 64 = 7{,}5$ min ; $1$ h par jour dépasse très largement cette durée.
3. **La protection** : des bouchons d’oreilles ou un casque anti-bruit réduisent le niveau reçu ; les lésions de l’oreille sont souvent définitives.

::: resultat
Vraies : $103$ dB dépasse le seuil ; $7{,}5$ min par jour au plus ; les bouchons protègent.
:::

::: attention Erreur fréquente
Diviser $8$ h par $6$ : la durée est divisée par $2$ à chaque palier, donc par $64$ en six paliers.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La production et la propagation du son",
        "intro": "Un objet qui vibre, la propagation de proche en proche, le son dans les solides, aucun son dans le vide.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La vitesse du son, l’orage et l’écho",
        "intro": "Vitesses dans l’air, l’eau et l’acier, d = v × t, distance d’un orage, aller-retour de l’écho.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Fréquences et niveau sonore",
        "intro": "Grave ou aigu, domaine audible, infrasons et ultrasons, décibels et protection de l’oreille.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
