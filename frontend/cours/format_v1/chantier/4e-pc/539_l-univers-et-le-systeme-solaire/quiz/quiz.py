# -*- coding: utf-8 -*-
r"""Quiz du chapitre « L'Univers et le système solaire » (PC 4e, notion 539).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (axes de distances à l'échelle, échelles de puissances de dix, trajets de la lumière).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (système solaire, UA), _P[2:4] (lumière, galaxies), _P[4:6] (puissances de dix, passé).
Données différentes du cours (Lune, Soleil 1 392 000 km, Jupiter 5,2 UA, Neptune 30 UA, 8 min 20 s, Proxima 4,2 al,
Andromède 2,5 millions d'al, atome et Voie lactée), des exercices (Terre-Lune, atome, grain de sable, Soleil-Mars,
Soleil-Jupiter, Soleil-Neptune, maquette, Voyager 1) et de la fiche :
planète gazeuse Uranus ; Vénus, Mars, Saturne, Uranus ; Cérès 2,8 UA = 420 millions de km ; Éris 10 200 millions de
km = 68 UA ; robot sur Mars à 90 millions de km (5 min) ; Grand Nuage de Magellan 160 000 al ; Sirius 8,6 al ;
Mars 6,8 × 10^6 m ; virus, pollen, fourmi, Everest ; Altaïr 16,7 al ; galaxie du Triangle 2,7 millions d'al.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_539", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 539,
    "titre": "L’Univers et le système solaire",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le système solaire, les distances
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les deux familles",
        "partie": _P[0],
        "enonce": r"Laquelle de ces planètes est une planète gazeuse (géante) ?",
        "choix": [
            r"Uranus.",
            r"Mars.",
            r"Vénus.",
            r"Mercure.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’ordre des planètes** : Mercure, Vénus, Terre, Mars, puis Jupiter, Saturne, Uranus, Neptune (figure).
2. **Les rocheuses** : les quatre premières, petites et proches du Soleil : Mercure, Vénus et Mars en font partie.
3. **Les gazeuses** : les quatre suivantes, très grosses et éloignées : Uranus en fait partie.

::: resultat
Uranus.
:::

::: attention Erreur fréquente
Classer une planète d’après sa couleur ou sa célébrité : la famille dépend de sa place, rocheuse avant la ceinture d’astéroïdes, gazeuse après.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le Soleil",
        "partie": _P[0],
        "enonce": r"Affirmation : « Le Soleil est la plus grosse planète du système solaire. »",
        "reponse": False,
        "explication": r"""1. **Une étoile** : le Soleil est une énorme boule de gaz très chaude qui produit sa propre lumière (figure).
2. **Les planètes** : elles tournent autour de lui et ne produisent pas de lumière ; la plus grosse est Jupiter.
3. **La conclusion** : le Soleil n’est pas une planète, c’est une étoile. L’affirmation est fausse.

::: resultat
Faux : le Soleil est une étoile.
:::

::: attention Erreur fréquente
Confondre étoile et planète : l’étoile produit sa lumière, la planète renvoie celle de l’étoile.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L’ordre des planètes",
        "partie": _P[0],
        "enonce": r"Ranger ces planètes de la plus proche à la plus éloignée du Soleil.",
        "etapes": [
            r"Vénus",
            r"Mars",
            r"Saturne",
            r"Uranus",
        ],
        "explication": r"""1. **L’ordre complet** : Mercure, Vénus, Terre, Mars, Jupiter, Saturne, Uranus, Neptune (figure).
2. **Les rocheuses d’abord** : Vénus (deuxième), puis Mars (quatrième).
3. **Les gazeuses ensuite** : Saturne (sixième), puis Uranus (septième).

::: resultat
Vénus ; Mars ; Saturne ; Uranus.
:::

::: attention Erreur fréquente
Inverser Saturne et Uranus : la phrase « Me Voici Tout Mouillé, J’ai Suivi Un Nuage » donne l’ordre (S avant U).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Cérès en kilomètres",
        "partie": _P[1],
        "enonce": r"Cérès, une planète naine de la ceinture d’astéroïdes, est à environ $2{,}8$ UA du Soleil. Quelle est cette distance en millions de kilomètres ?",
        "nature": "nombre",
        "reponses": ["420"],
        "acceptees": ["420"],
        "refusees": ["152,8", "42", "4200"],
        "unite": "millions de km",
        "placeholder": "millions de km",
        "explication": r"""1. **L’unité astronomique** : $1$ UA $\approx 150$ millions de km, la distance Terre-Soleil (figure).
2. **La conversion** : pour passer des UA aux kilomètres, on multiplie par $150$ millions de km.
3. **Le calcul** : $2{,}8 \times 150 = 420$ millions de km.

::: resultat
$420$ millions de km.
:::

::: attention Erreur fréquente
Additionner ($2{,}8 + 150$) ou mal placer la virgule ($42$) : $2{,}8$ UA, c’est un peu moins de $3$ fois $150$ millions de km.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La planète naine Éris",
        "partie": _P[1],
        "enonce": r"La planète naine Éris est en moyenne à environ $10~200$ millions de km du Soleil. Cocher les affirmations vraies.",
        "choix": [
            r"Cette distance vaut environ $68$ UA.",
            r"Pour la convertir en UA, on multiplie $10~200$ par $150$.",
            r"Éris est plus loin du Soleil que Neptune, située à $30$ UA.",
            r"Éris est environ $68$ fois plus proche du Soleil que la Terre.",
            r"En UA, on obtient un nombre bien plus simple qu’en kilomètres.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La conversion** : des kilomètres aux UA, on divise par $150$ (faux pour « multiplie ») : $10~200 \div 150 = 68$ UA (vrai) (figure).
2. **La comparaison** : $68$ UA, c’est $68$ fois la distance Terre-Soleil : Éris est $68$ fois plus loin, pas plus proche (faux) ; et $68 > 30$ : elle est plus loin que Neptune (vrai).
3. **L’intérêt de l’UA** : $68$ est un nombre bien plus parlant que $10~200$ millions de km (vrai).

::: resultat
Vraies : environ $68$ UA ; plus loin que Neptune ; un nombre plus simple en UA.
:::

::: attention Erreur fréquente
Se tromper de sens dans la conversion : une UA est très grande, donc une distance compte bien moins d’UA que de millions de km.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la lumière, l'année-lumière, les galaxies
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’année-lumière",
        "partie": _P[2],
        "enonce": r"Qu’est-ce qu’une année-lumière ?",
        "choix": [
            r"La distance parcourue par la lumière, dans le vide, en une année.",
            r"La durée que met la lumière du Soleil pour arriver sur la Terre.",
            r"Une année pendant laquelle le Soleil brille plus fort.",
            r"La vitesse de la lumière dans le vide.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : l’année-lumière est la distance que parcourt la lumière dans le vide en une année (figure).
2. **Sa valeur** : $1$ al $\approx 9{,}46 \times 10^{12}$ km, soit environ $9~460$ milliards de km.
3. **Son usage** : c’est une unité de longueur, adaptée aux distances entre les étoiles ; ce n’est ni une durée ni une vitesse.

::: resultat
La distance parcourue par la lumière, dans le vide, en une année.
:::

::: attention Erreur fréquente
Se laisser tromper par le mot « année » : l’année-lumière est une distance, pas une durée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un message pour Mars",
        "partie": _P[2],
        "enonce": r"Un robot explore la surface de Mars. Ce jour-là, Mars est à $90$ millions de km de la Terre. Un message radio voyage à la vitesse de la lumière, $300~000$ km/s. Combien de minutes met-il pour atteindre le robot ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["300", "3", "30"],
        "unite": "min",
        "placeholder": "durée en min",
        "explication": r"""1. **La distance en km** : $90$ millions de km $= 90~000~000$ km (figure).
2. **La durée en secondes** : $90~000~000 \div 300~000 = 300$ s.
3. **En minutes** : $300 \div 60 = 5$ min.

::: resultat
$5$ min.
:::

::: attention Erreur fréquente
Répondre $300$ : c’est la durée en secondes ; il faut encore diviser par $60$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le Grand Nuage de Magellan",
        "partie": _P[3],
        "enonce": r"La Voie lactée mesure environ $100~000$ al de diamètre. Le Grand Nuage de Magellan, un ensemble de milliards d’étoiles, est à environ $160~000$ al de nous. Affirmation : « Le Grand Nuage de Magellan est en dehors de la Voie lactée. »",
        "reponse": True,
        "explication": r"""1. **La taille de notre galaxie** : $100~000$ al d’un bord à l’autre (figure).
2. **La comparaison** : même depuis un bord, aucun point de la Voie lactée n’est à plus de $100~000$ al ; or $160~000$ al $> 100~000$ al.
3. **La conclusion** : le Grand Nuage de Magellan est hors de notre galaxie : c’est une autre galaxie, petite et proche. L’affirmation est vraie.

::: resultat
Vrai : $160~000$ al dépasse la taille de la Voie lactée.
:::

::: attention Erreur fréquente
Croire que tout ce qu’on voit dans le ciel appartient à notre galaxie : quelques galaxies voisines sont visibles, comme des taches floues.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "De l’étoile à l’Univers",
        "partie": _P[3],
        "enonce": r"Associer chaque astre ou ensemble à sa description.",
        "gauche": [
            r"Une étoile comme Sirius",
            r"Le système solaire",
            r"La Voie lactée",
            r"L’Univers",
        ],
        "droite": [
            r"Une boule de gaz très chaude qui produit sa lumière",
            r"Le Soleil, huit planètes et des petits corps",
            r"Plus de $100$ milliards d’étoiles, dont le Soleil",
            r"Des centaines de milliards de galaxies",
        ],
        "explication": r"""1. **Du plus petit au plus grand** : une étoile, puis le système solaire (une étoile et ce qui tourne autour), puis une galaxie, puis l’Univers (figure).
2. **Le système solaire** : le Soleil, ses huit planètes, des planètes naines, des astéroïdes et des comètes.
3. **Galaxie et Univers** : la Voie lactée compte plus de $100$ milliards d’étoiles ; l’Univers contient des centaines de milliards de galaxies.

::: resultat
Étoile : boule de gaz qui produit sa lumière ; système solaire : le Soleil et huit planètes ; Voie lactée : plus de $100$ milliards d’étoiles ; Univers : des centaines de milliards de galaxies.
:::

::: attention Erreur fréquente
Confondre système solaire et galaxie : le système solaire n’a qu’une étoile, la galaxie en compte des milliards.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’étoile Sirius",
        "partie": _P[2],
        "enonce": r"Sirius, l’étoile la plus brillante du ciel nocturne, est à $8{,}6$ années-lumière de nous ($1$ al $\approx 9{,}46 \times 10^{12}$ km). Cocher les affirmations vraies.",
        "choix": [
            r"$8{,}6$ al est une durée de $8{,}6$ ans.",
            r"Cette distance vaut environ $8{,}1 \times 10^{13}$ km.",
            r"Sirius est environ deux fois plus loin de nous que Proxima du Centaure, à $4{,}2$ al.",
            r"Pour l’exprimer en km, on multiplie $8{,}6$ par $300~000$.",
            r"La lumière de Sirius voyage à la même vitesse que celle du Soleil.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Une distance** : l’année-lumière est une longueur (faux pour « durée ») ; en km : $8{,}6 \times 9{,}46 \times 10^{12} \approx 81 \times 10^{12} = 8{,}1 \times 10^{13}$ km (vrai) ; multiplier par $300~000$ ne convertit rien (faux) (figure).
2. **La comparaison** : $8{,}6 \div 4{,}2 \approx 2$ : Sirius est environ deux fois plus loin que Proxima du Centaure (vrai).
3. **La vitesse** : toute lumière se propage dans le vide à $300~000$ km/s, d’où qu’elle vienne (vrai).

::: resultat
Vraies : environ $8{,}1 \times 10^{13}$ km ; deux fois plus loin que Proxima du Centaure ; même vitesse que la lumière du Soleil.
:::

::: attention Erreur fréquente
Convertir des al en km avec $300~000$ : c’est une vitesse en km par seconde ; une année-lumière vaut $9{,}46 \times 10^{12}$ km.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : puissances de dix, voir dans le passé
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La notation scientifique",
        "partie": _P[4],
        "enonce": r"Le diamètre de Mars vaut environ $6~800~000$ m. Quelle est son écriture en notation scientifique ?",
        "choix": [
            r"$6{,}8 \times 10^{6}$ m",
            r"$68 \times 10^{5}$ m",
            r"$6{,}8 \times 10^{5}$ m",
            r"$0{,}68 \times 10^{7}$ m",
        ],
        "bonne": 0,
        "explication": r"""1. **La forme attendue** : $a \times 10^{n}$, avec $a$ compris entre $1$ et $10$ ($10$ exclu) (figure).
2. **Le déplacement de la virgule** : de $6~800~000$ à $6{,}8$, la virgule recule de $6$ rangs : l’exposant est $6$.
3. **Les autres écritures** : $68$ et $0{,}68$ ne sont pas entre $1$ et $10$ ; $6{,}8 \times 10^{5}$ ne vaut que $680~000$.

::: resultat
$6{,}8 \times 10^{6}$ m.
:::

::: attention Erreur fréquente
Écrire $68 \times 10^{5}$ : la valeur est juste, mais ce n’est pas une notation scientifique.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du plus petit au plus grand",
        "partie": _P[4],
        "enonce": r"Ranger ces longueurs de la plus petite à la plus grande.",
        "etapes": [
            r"un virus : $1 \times 10^{-7}$ m",
            r"un grain de pollen : $3 \times 10^{-5}$ m",
            r"une fourmi : $0{,}005$ m",
            r"le mont Everest : $8~849$ m",
        ],
        "explication": r"""1. **Tout écrire avec une puissance de dix** : $0{,}005$ m $= 5 \times 10^{-3}$ m et $8~849$ m $\approx 8{,}8 \times 10^{3}$ m (figure).
2. **Comparer les exposants** : $-7 < -5 < -3 < 3$ ; plus l’exposant est petit, plus la longueur est petite.
3. **L’ordre** : virus, pollen, fourmi, Everest.

::: resultat
Virus ; pollen ; fourmi ; Everest.
:::

::: attention Erreur fréquente
Croire que $10^{-7}$ est plus grand que $10^{-5}$ parce que $7 > 5$ : avec un exposant négatif, $10^{-7} = 0{,}000\,000\,1$ est plus petit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du virus à la planète",
        "partie": _P[4],
        "enonce": r"Un virus mesure de l’ordre de $10^{-7}$ m et le diamètre de Mars est de l’ordre de $10^{7}$ m. Combien de puissances de dix séparent ces deux ordres de grandeur ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["0", "49", "7"],
        "unite": "",
        "placeholder": "nombre de puissances",
        "explication": r"""1. **Les exposants** : $-7$ pour le virus, $7$ pour Mars (figure).
2. **L’écart** : $7 - (-7) = 7 + 7 = 14$.
3. **Le sens** : Mars est environ $10^{14}$ fois plus grand qu’un virus, soit cent mille milliards de fois.

::: resultat
$14$ puissances de dix.
:::

::: attention Erreur fréquente
Calculer $7 - 7 = 0$ : soustraire un nombre négatif revient à ajouter son opposé.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’étoile Altaïr",
        "partie": _P[5],
        "enonce": r"L’étoile Altaïr est à $16{,}7$ al de la Terre. Affirmation : « Si Altaïr cessait de briller aujourd’hui, on continuerait de la voir pendant encore $16{,}7$ ans. »",
        "reponse": True,
        "explication": r"""1. **Le trajet de la lumière** : à $16{,}7$ al, la lumière d’Altaïr met $16{,}7$ ans pour nous parvenir (figure).
2. **La lumière déjà partie** : celle émise pendant les $16{,}7$ dernières années est encore en route vers nous.
3. **La conclusion** : on verrait Altaïr briller encore $16{,}7$ ans après son extinction. L’affirmation est vraie.

::: resultat
Vrai : sa dernière lumière mettrait $16{,}7$ ans à arriver.
:::

::: attention Erreur fréquente
Croire qu’on voit les étoiles « en direct » : on les voit telles qu’elles étaient quand leur lumière est partie.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La galaxie du Triangle",
        "partie": _P[5],
        "enonce": r"La galaxie du Triangle est à environ $2{,}7$ millions d’al de nous. Cocher les affirmations vraies.",
        "choix": [
            r"La lumière qu’on en reçoit aujourd’hui est partie il y a environ $2{,}7$ millions d’années.",
            r"On la voit telle qu’elle est aujourd’hui.",
            r"Si elle avait changé d’aspect il y a un million d’années, on ne pourrait pas encore le voir.",
            r"Elle est un peu plus loin de nous que la galaxie d’Andromède, à $2{,}5$ millions d’al.",
            r"C’est une étoile de la Voie lactée.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le temps de trajet** : à $2{,}7$ millions d’al, sa lumière a voyagé $2{,}7$ millions d’années (vrai) ; on la voit telle qu’elle était alors, pas aujourd’hui (faux) (figure).
2. **Un changement récent** : la lumière d’il y a un million d’années est encore en route ; elle n’arrivera que dans $1{,}7$ million d’années (vrai).
3. **Sa place** : $2{,}7 > 2{,}5$ : un peu plus loin qu’Andromède (vrai) ; bien au-delà des $100~000$ al de la Voie lactée, c’est une autre galaxie, pas une étoile (faux).

::: resultat
Vraies : lumière partie il y a $2{,}7$ millions d’années ; un changement récent ne se voit pas encore ; un peu plus loin qu’Andromède.
:::

::: attention Erreur fréquente
Croire qu’un télescope montre l’Univers tel qu’il est maintenant : plus on regarde loin, plus on voit loin dans le passé.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le système solaire et ses distances",
        "intro": "Étoile et planètes, les deux familles, l’ordre des planètes, l’unité astronomique et les conversions.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La lumière, les étoiles et les galaxies",
        "intro": "L’année-lumière, la durée du trajet de la lumière, la Voie lactée, les galaxies et l’Univers.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Puissances de dix et voir dans le passé",
        "intro": "Notation scientifique, ordres de grandeur, et pourquoi voir loin, c’est voir dans le passé.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
