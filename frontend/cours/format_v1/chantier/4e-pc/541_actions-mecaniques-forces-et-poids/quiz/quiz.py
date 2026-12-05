# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Actions mécaniques, forces et poids » (PC 4e, notion 541).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (situations, diagrammes objet-interactions, forces à l'échelle depuis leur point
d'application, poids depuis G, une couleur par force).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (actions, diagramme objet-interactions), _P[2:4] (force, poids), _P[4:6] (masse et poids,
objet immobile).
Données différentes du cours (doigt et boîte, livre et table, aimant et trombone, footballeur, ballon de baudruche,
skieur à la perche, caisse 150 N, 500 g, 250 g, pomme 100 g, élève 50 kg, astronaute 80 kg, lampe 0,4 kg), des
exercices (ballon, voile, pomme, lampe 400 g, caisse 100 N, sac à dos, voiture, astronaute 120 kg, dynamomètre,
seau 12 kg, robot 1 025 kg, élève sur sa chaise, pèse-personne) et de la fiche : pâte à modeler, peigne et filet
d'eau, chariot, luge, bille d'acier, goutte de pluie, cerf-volant, parachutiste, remorque de vélo, skieuse nautique
270 N (1 cm pour 60 N), réveil, melon 600 g, pot de peinture 3,5 kg, carottes 2 kg, foreuse 140 kg sur Mars,
citrouille, caisse d'échantillons, antenne, réservoir, assiettes sur un buffet, nichoir 1,5 kg, bac de briques 450 kg.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_541", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 541,
    "titre": "Actions mécaniques, forces et poids",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : actions et diagramme objet-interactions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La pâte à modeler",
        "partie": _P[0],
        "enonce": r"Nora presse une boule de pâte à modeler entre ses mains : la boule s’aplatit. Quel est l’effet de l’action des mains sur la boule ?",
        "choix": [
            r"Elle déforme la boule.",
            r"Elle met la boule en mouvement.",
            r"Elle dévie la boule.",
            r"Elle n’a aucun effet, car la boule reste sur place.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les effets possibles** : une action mécanique peut mettre un objet en mouvement, modifier son mouvement, le déformer ou le maintenir immobile (figure).
2. **Ce qu’on observe** : la boule ne se déplace pas, mais sa forme change : ronde avant, aplatie après.
3. **La conclusion** : l’action des mains déforme la boule.

::: resultat
Elle déforme la boule.
:::

::: attention Erreur fréquente
Croire qu’une action n’a d’effet que si l’objet se déplace : changer la forme d’un objet est aussi un effet.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le peigne et le filet d’eau",
        "partie": _P[0],
        "enonce": r"Malik frotte un peigne en plastique sur son pull, puis l’approche d’un mince filet d’eau qui coule du robinet, sans le toucher : le filet se courbe vers le peigne. Affirmation : « Le peigne agit sur le filet d’eau par une action de contact. »",
        "reponse": False,
        "explication": r"""1. **Le contact** : le peigne ne touche pas le filet d’eau ; il reste à quelques centimètres (figure).
2. **L’effet** : pourtant, le filet se courbe : son mouvement est dévié, il y a donc bien une action.
3. **La conclusion** : c’est une action à distance, de nature électrique (le peigne frotté s’est électrisé). L’affirmation est fausse.

::: resultat
Faux : c’est une action à distance, de nature électrique.
:::

::: attention Erreur fréquente
Penser qu’une action exige un contact : un aimant, la Terre ou un objet frotté agissent sans toucher.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Contact ou à distance",
        "partie": _P[0],
        "enonce": r"Associer chaque action à sa nature.",
        "gauche": [
            r"La main pousse un chariot par sa poignée",
            r"La neige soutient une luge arrêtée",
            r"Un aimant attire une bille d’acier posée à quelques centimètres",
            r"La Terre fait tomber une goutte de pluie",
        ],
        "droite": [
            r"De contact, localisée",
            r"De contact, répartie",
            r"À distance, magnétique",
            r"À distance, attraction de la Terre",
        ],
        "explication": r"""1. **Les actions de contact** : la main touche la poignée en un endroit précis : contact localisé ; la neige touche toute la surface des patins de la luge : contact réparti (figure).
2. **L’aimant** : il attire la bille sans la toucher : action à distance, magnétique.
3. **La Terre** : elle attire la goutte sans la toucher : action à distance, c’est l’attraction de la Terre.

::: resultat
Chariot : contact localisé ; luge : contact réparti ; bille : à distance, magnétique ; goutte : à distance, attraction de la Terre.
:::

::: attention Erreur fréquente
Classer la luge en contact localisé : la neige agit sur toute la surface des patins, l’action est répartie.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le cerf-volant",
        "partie": _P[1],
        "enonce": r"Un enfant fait voler un cerf-volant, retenu par une ficelle, dans le vent. Combien d’objets agissent directement sur le cerf-volant ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "4"],
        "placeholder": "nombre d’objets",
        "explication": r"""1. **La méthode** : on cherche tous les objets qui agissent directement sur le cerf-volant, par contact ou à distance (figure).
2. **Les actions** : la ficelle le tire et l’air (le vent) le pousse : actions de contact ; la Terre l’attire : action à distance.
3. **Le compte** : la ficelle, l’air et la Terre : $3$ objets. L’enfant n’agit pas directement sur le cerf-volant : il tire sur la ficelle.

::: resultat
$3$ objets : la ficelle, l’air et la Terre.
:::

::: attention Erreur fréquente
Compter l’enfant, qui agit sur la ficelle et non sur le cerf-volant, ou oublier la Terre, qui agit à distance.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le parachutiste",
        "partie": _P[1],
        "enonce": r"Voici le diagramme objet-interactions d’un parachutiste qui descend sous son parachute. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Le parachute agit à distance sur le parachutiste.",
            r"Trois objets agissent sur le parachutiste.",
            r"Le trait qui relie l’air au parachutiste devrait être en pointillés.",
            r"La Terre agit sur le parachutiste sans le toucher.",
            r"Le parachutiste agit lui aussi sur le parachute.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Les objets** : le parachute (par les sangles du harnais), l’air et la Terre : trois objets agissent sur le parachutiste (vrai) (figure).
2. **Les traits** : le parachute et l’air touchent le parachutiste : traits pleins, actions de contact (faux pour « à distance » et pour « pointillés ») ; la Terre l’attire sans le toucher : pointillés (vrai).
3. **L’interaction** : les actions vont par deux ; si le parachute agit sur le parachutiste, le parachutiste agit aussi sur le parachute (vrai).

::: resultat
Vraies : trois objets agissent sur le parachutiste ; la Terre agit sans le toucher ; le parachutiste agit aussi sur le parachute.
:::

::: attention Erreur fréquente
Relier l’air par des pointillés parce qu’on ne le voit pas : l’air touche le parachutiste, c’est une action de contact.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : modéliser une force, le poids
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La remorque du vélo",
        "partie": _P[2],
        "enonce": r"Un vélo tire une remorque à enfant grâce à une barre d’attelage fixée au point A de la remorque. Où se trouve le point d’application de la force exercée par la barre sur la remorque ?",
        "choix": [
            r"Au point A, où la barre est fixée à la remorque.",
            r"Au centre de gravité G de la remorque.",
            r"Au contact entre les roues et le sol.",
            r"Au milieu de la barre d’attelage.",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : pour une action de contact localisée, le point d’application est le point de contact entre les deux objets (figure).
2. **Le contact** : la barre ne touche la remorque qu’en A, là où elle est fixée.
3. **La conclusion** : la force part de A ; le centre de gravité G est le point d’application du poids, et le contact entre les roues et le sol concerne l’action du sol.

::: resultat
Au point A, où la barre est fixée à la remorque.
:::

::: attention Erreur fréquente
Placer toutes les forces au centre de gravité G : seul le poids s’y applique ; une action de contact localisée s’applique au point de contact.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La skieuse nautique",
        "partie": _P[2],
        "enonce": r"Une skieuse nautique est tirée par la corde du bateau avec une force de $270$ N. Avec l’échelle $1$ cm pour $60$ N, quelle longueur doit avoir la flèche qui représente cette force, en cm ?",
        "nature": "nombre",
        "reponses": ["4,5"],
        "acceptees": ["4,5", "4,50"],
        "refusees": ["0,22", "16200"],
        "unite": "cm",
        "placeholder": "longueur en cm",
        "explication": r"""1. **La règle** : longueur (cm) $=$ valeur (N) $\div$ nombre de newtons représentés par $1$ cm (figure).
2. **Le calcul** : $270 \div 60 = 4{,}5$ cm.
3. **Le contrôle** : $4{,}5$ cm représentent $4{,}5 \times 60 = 270$ N : c’est bien la valeur de la force.

::: resultat
$4{,}5$ cm.
:::

::: attention Erreur fréquente
Calculer $60 \div 270 \approx 0{,}22$ : on divise la valeur de la force par le nombre de newtons que représente $1$ cm.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le réveil",
        "partie": _P[3],
        "enonce": r"Affirmation : « Un réveil immobile, posé sur une table de nuit, a un poids, même s’il ne tombe pas. »",
        "reponse": True,
        "explication": r"""1. **La définition** : le poids est la force exercée à distance par la Terre sur un objet (figure).
2. **Toujours présent** : la Terre attire le réveil en permanence, qu’il bouge ou non ; son poids part de G, vertical, vers le bas.
3. **Pourquoi il ne tombe pas** : la table de nuit le soutient ; son poids existe bien. L’affirmation est vraie.

::: resultat
Vrai : le poids existe toujours, même quand l’objet est immobile.
:::

::: attention Erreur fréquente
Croire qu’un objet posé n’a plus de poids : il ne tombe pas parce que la table le soutient, pas parce que son poids a disparu.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le melon",
        "partie": _P[3],
        "enonce": r"Calculer le poids, sur la Terre, d’un melon de masse $600$ g.",
        "nature": "nombre",
        "reponses": ["5,88"],
        "acceptees": ["5,88", "5,880"],
        "refusees": ["5880", "61,2"],
        "unite": "N",
        "placeholder": "poids en N",
        "explication": r"""1. **Convertir** : la masse doit être en kilogrammes : $600$ g $= 0{,}6$ kg (figure).
2. **Multiplier par g** : $P = m \times g = 0{,}6 \times 9{,}8$.
3. **Écrire le résultat** : $P = 5{,}88$ N.

::: resultat
$P = 5{,}88$ N.
:::

::: attention Erreur fréquente
Calculer $600 \times 9{,}8 = 5~880$ N sans convertir les grammes en kilogrammes.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le pot de peinture",
        "partie": _P[3],
        "enonce": r"Le schéma représente le poids d’un pot de peinture de masse $3{,}5$ kg, avec l’échelle $1$ cm pour $10$ N. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"La flèche part du centre de gravité G du pot.",
            r"Le poids est une action de contact.",
            r"La valeur du poids est d’environ $34$ N.",
            r"La flèche doit mesurer environ $3{,}4$ cm.",
            r"La direction du poids est horizontale.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les caractéristiques** : le poids part de G (vrai), il est vertical (faux pour « horizontale ») et dirigé vers le bas ; c’est une action à distance de la Terre (faux pour « contact ») (figure).
2. **La valeur** : $P = 3{,}5 \times 9{,}8 = 34{,}3$ N, soit environ $34$ N (vrai).
3. **La longueur** : $34{,}3 \div 10 = 3{,}43$ cm, soit environ $3{,}4$ cm (vrai).

::: resultat
Vraies : la flèche part de G ; le poids vaut environ $34$ N ; la flèche mesure environ $3{,}4$ cm.
:::

::: attention Erreur fréquente
Prendre la masse pour la valeur du poids et tracer $3{,}5$ cm : il faut d’abord calculer $P = m \times g$, en newtons.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : masse et poids, objet immobile
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La balance du marchand",
        "partie": _P[4],
        "enonce": r"Au marché, un marchand pose des carottes sur sa balance, qui affiche $2$ kg. Quelle grandeur la balance mesure-t-elle ?",
        "choix": [
            r"La masse des carottes.",
            r"Le poids des carottes.",
            r"L’intensité de la pesanteur.",
            r"La force exercée par la Terre sur les carottes.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’unité** : la balance affiche des kilogrammes ; le kilogramme est l’unité de la masse (figure).
2. **Les instruments** : la masse se mesure avec une balance ; le poids, force exercée par la Terre, se mesure avec un dynamomètre, en newtons.
3. **La conclusion** : la balance mesure la masse des carottes, $2$ kg.

::: resultat
La masse des carottes.
:::

::: attention Erreur fréquente
Dire « les carottes pèsent $2$ kg » en pensant au poids : $2$ kg est une masse ; le poids correspondant vaut $2 \times 9{,}8 = 19{,}6$ N.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La foreuse sur Mars",
        "partie": _P[4],
        "enonce": r"Une foreuse de masse $140$ kg est envoyée sur Mars, où $g = 3{,}7$ N/kg. Calculer son poids sur Mars.",
        "nature": "nombre",
        "reponses": ["518"],
        "acceptees": ["518", "518,0"],
        "refusees": ["1372", "140", "37,8"],
        "unite": "N",
        "placeholder": "poids en N",
        "explication": r"""1. **La masse** : elle ne change pas avec le lieu : $m = 140$ kg sur Mars comme sur la Terre (figure).
2. **La relation** : $P = m \times g$, avec la valeur de $g$ sur Mars, $3{,}7$ N/kg.
3. **Le calcul** : $P = 140 \times 3{,}7 = 518$ N.

::: resultat
$P = 518$ N.
:::

::: attention Erreur fréquente
Prendre $g = 9{,}8$ N/kg : on obtient $1~372$ N, le poids de la foreuse sur la Terre, pas sur Mars.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des poids sur trois astres",
        "partie": _P[4],
        "enonce": r"Ranger ces objets du plus petit poids au plus grand poids. On donne $g = 9{,}8$ N/kg sur la Terre, $1{,}6$ N/kg sur la Lune et $3{,}7$ N/kg sur Mars.",
        "etapes": [
            r"Une citrouille de $3$ kg sur la Terre",
            r"Une caisse d’échantillons de $20$ kg sur la Lune",
            r"Une antenne de $9$ kg sur Mars",
            r"Un réservoir de $25$ kg sur la Lune",
        ],
        "explication": r"""1. **La méthode** : on compare des poids, pas des masses : on calcule $P = m \times g$ avec le $g$ de chaque astre (figure).
2. **Les calculs** : citrouille $3 \times 9{,}8 = 29{,}4$ N ; caisse $20 \times 1{,}6 = 32$ N ; antenne $9 \times 3{,}7 = 33{,}3$ N ; réservoir $25 \times 1{,}6 = 40$ N.
3. **Le classement** : $29{,}4 < 32 < 33{,}3 < 40$.

::: resultat
Citrouille ($29{,}4$ N) ; caisse ($32$ N) ; antenne ($33{,}3$ N) ; réservoir ($40$ N).
:::

::: attention Erreur fréquente
Ranger selon les masses : l’antenne de $9$ kg passerait avant la caisse de $20$ kg, alors que sur Mars elle pèse plus que la caisse sur la Lune.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les assiettes sur le buffet",
        "partie": _P[5],
        "enonce": r"Une pile d’assiettes est posée, immobile, sur un buffet. Affirmation : « L’action du buffet sur les assiettes est plus grande que leur poids. »",
        "reponse": False,
        "explication": r"""1. **Les deux forces** : le poids des assiettes, appliqué en G, vers le bas, et l’action du buffet, appliquée au centre de la surface de contact, vers le haut (figure).
2. **Immobile** : ces deux forces se compensent : même direction (la verticale), sens opposés, même valeur.
3. **La conclusion** : l’action du buffet a exactement la même valeur que le poids, ni plus ni moins. L’affirmation est fausse.

::: resultat
Faux : l’action du buffet a la même valeur que le poids des assiettes.
:::

::: attention Erreur fréquente
Penser que le support doit « pousser plus fort » pour tenir l’objet : s’il poussait plus fort que le poids, les assiettes ne resteraient pas immobiles.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le nichoir",
        "partie": _P[5],
        "enonce": r"Un nichoir de masse $1{,}5$ kg est suspendu, immobile, à une branche par une corde. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"La corde exerce sur le nichoir une force verticale, vers le haut.",
            r"La force exercée par la corde vaut $14{,}7$ N.",
            r"Le poids du nichoir s’applique au point d’attache de la corde.",
            r"Si l’on coupe la corde, le poids n’est plus compensé et le nichoir tombe.",
            r"Le poids et la force de la corde ont le même sens.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les deux forces** : le poids, appliqué en G (faux pour « au point d’attache »), vertical, vers le bas ; la force de la corde, appliquée au point d’attache, verticale, vers le haut (vrai) : leurs sens sont opposés (faux pour « même sens ») (figure).
2. **La valeur** : immobile, le nichoir reçoit deux forces qui se compensent : la corde exerce $P = 1{,}5 \times 9{,}8 = 14{,}7$ N (vrai).
3. **Sans la corde** : plus rien ne compense le poids : le nichoir tombe (vrai).

::: resultat
Vraies : la corde tire verticalement vers le haut ; elle exerce $14{,}7$ N ; sans la corde, le nichoir tombe.
:::

::: attention Erreur fréquente
Faire partir le poids du point d’attache de la corde : le poids part toujours du centre de gravité G.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Actions mécaniques et diagramme objet-interactions",
        "intro": "Effets d’une action, contact localisé ou réparti, action à distance ; construire et lire un diagramme objet-interactions.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Modéliser une force et calculer un poids",
        "intro": "Point d’application, direction, sens et valeur ; flèche à l’échelle ; P = m × g.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Masse, poids et objet immobile",
        "intro": "Masse ou poids, g selon l’astre ; deux forces qui se compensent sur un objet immobile.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
