# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Actions mécaniques et forces » (physique-chimie 3e, notion 524).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (actions, forces),
_P[2:4] (diagramme objet-interaction, actions réciproques), _P[4:6] (forces qui se compensent, poussée d'Archimède).
Données différentes du cours (footballeur, aimant et trombone, pomme, livre, raquette, bille d'acier, parachutiste,
cartable, lampe, deux aimants, nageur au virage, Alice et Bilal, fusée, luge, caisse, plongeur, montgolfière,
sous-marin) et des exercices (cerf-volant, dynamomètre) : balle de ping-pong, planche à voile, petite voiture,
pétanque, billard, arc, laisse, sac de courses, balançoire, parasol, déménageur ; oiseau, tableau accroché,
bowling, barque, camion et voiture ; ascenseur, calèche, voiture à vitesse constante, planche de natation, glaçon.
Épreuve : le voilier remorqué (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_524", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 524,
    "titre": "Actions mécaniques et forces",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : actions mécaniques, forces
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La balle de ping-pong",
        "partie": _P[0],
        "enonce": r"Une balle de ping-pong tombe vers le sol après avoir quitté la raquette. Quelle action s’exerce à distance sur la balle ?",
        "choix": [
            r"L’action de la Terre.",
            r"L’action de l’air.",
            r"L’action de la table.",
            r"L’action de la raquette.",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : une action est à distance lorsque l’acteur agit sans toucher la balle (figure).
2. **Les autres acteurs** : l’air touche toute la surface de la balle (action de contact) ; la raquette et la table ne touchent plus la balle pendant sa chute : elles n’agissent plus sur elle.
3. **La Terre** : elle attire la balle sans la toucher : c’est une action à distance, le poids.

::: resultat
L’action de la Terre (le poids de la balle) s’exerce à distance.
:::

::: attention Erreur fréquente
Classer l’action de l’air « à distance » parce que l’air est invisible : il touche la balle, c’est une action de contact.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le vent sur la voile",
        "partie": _P[0],
        "enonce": r"Sur une planche à voile, le vent pousse la voile. Affirmation : « L’action du vent sur la voile est une action à distance. »",
        "reponse": False,
        "explication": r"""1. **La règle** : une action est de contact lorsque l’acteur touche le receveur (figure).
2. **Le vent** : c’est de l’air en mouvement ; il touche toute la surface de la voile.
3. **Conclure** : l’action du vent sur la voile est une action de contact ; l’affirmation est fausse.

::: resultat
Faux : l’action du vent sur la voile est une action de contact.
:::

::: attention Erreur fréquente
Penser qu’une action est à distance parce que l’acteur ne se voit pas : l’air touche la voile.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les effets d’une action",
        "partie": _P[0],
        "enonce": r"Associer chaque situation à l’effet de l’action mécanique.",
        "gauche": [
            r"La main d’un enfant pousse une petite voiture immobile, qui démarre.",
            r"Le sable d’un terrain arrête une boule de pétanque.",
            r"La bande d’un billard renvoie une boule dans une autre direction.",
            r"La main d’un archer tire sur la corde de son arc, qui se courbe.",
        ],
        "droite": [r"Mettre en mouvement.", r"Arrêter.", r"Modifier la trajectoire.", r"Déformer."],
        "explication": r"""1. **Mettre en mouvement, arrêter** : la petite voiture, immobile, démarre ; la boule de pétanque, en mouvement, s’arrête dans le sable (figure).
2. **Modifier la trajectoire** : la boule de billard repart dans une autre direction après avoir touché la bande.
3. **Déformer** : la corde et l’arc changent de forme sous l’action de la main.

::: resultat
Petite voiture : mettre en mouvement ; boule de pétanque : arrêter ; boule de billard : modifier la trajectoire ; arc : déformer.
:::

::: attention Erreur fréquente
Croire qu’une action mécanique sert seulement à mettre en mouvement : elle peut aussi arrêter, dévier ou déformer.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre flèches, quatre échelles",
        "partie": _P[1],
        "enonce": r"Quatre forces sont représentées par des flèches, chacune à sa propre échelle : le poids d’un sac de courses, $3{,}4$ cm avec $1$ cm pour $25$ N ; le vent sur un parasol, $0{,}8$ cm avec $1$ cm pour $250$ N ; la laisse d’un chien, $5$ cm avec $1$ cm pour $15$ N ; la poussée d’un parent sur une balançoire, $2$ cm avec $1$ cm pour $65$ N. Ranger ces forces de la plus faible à la plus forte.",
        "etapes": [r"La laisse du chien", r"Le poids du sac de courses", r"La poussée sur la balançoire", r"Le vent sur le parasol"],
        "explication": r"""1. **La méthode** : valeur $=$ longueur $\times$ valeur représentée par $1$ cm (figure).
2. **Calculer** : chien $5 \times 15 = 75$ N ; sac $3{,}4 \times 25 = 85$ N ; balançoire $2 \times 65 = 130$ N ; parasol $0{,}8 \times 250 = 200$ N.
3. **Ranger** : $75 < 85 < 130 < 200$.

::: resultat
La laisse du chien, le poids du sac de courses, la poussée sur la balançoire, le vent sur le parasol.
:::

::: attention Erreur fréquente
Ranger les flèches d’après leur longueur : avec des échelles différentes, la flèche la plus longue (le chien) représente ici la force la plus faible.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La sangle du déménageur",
        "partie": _P[1],
        "enonce": r"Un déménageur tire un carton avec une sangle tendue, inclinée. La flèche représente la force $\vec{F}$ exercée par la sangle sur le carton ; elle mesure $4$ cm, à l’échelle $1$ cm pour $35$ N (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Le point d’application de $\vec{F}$ est le point d’attache de la sangle sur le carton.",
            r"$\vec{F}$ est verticale.",
            r"$\vec{F}$ vaut $140$ N.",
            r"$\vec{F}$ est une action à distance.",
            r"$\vec{F}$ est dirigée le long de la sangle, vers le haut et vers le déménageur.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Point d’application et direction** : la flèche part du point d’attache de la sangle et suit la sangle, inclinée : elle n’est ni verticale ni horizontale (figure).
2. **La valeur** : $4 \times 35 = 140$ N.
3. **Contact** : la sangle touche le carton : c’est une action de contact.

::: resultat
Vraies : le point d’application est le point d’attache de la sangle ; $\vec{F}$ vaut $140$ N ; elle est dirigée le long de la sangle, vers le haut et vers le déménageur.
:::

::: attention Erreur fréquente
Oublier l’échelle et répondre $4$ N : la longueur en cm doit être multipliée par la valeur que représente $1$ cm.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : diagramme objet-interaction, actions réciproques
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’oiseau et la Terre",
        "partie": _P[2],
        "enonce": r"Sur le diagramme objet-interaction d’un oiseau en vol, comment relie-t-on la bulle « oiseau » à la bulle « Terre » ?",
        "choix": [
            r"Par un trait en pointillés.",
            r"Par un trait plein.",
            r"On ne les relie pas, car la Terre ne touche pas l’oiseau.",
            r"Par une flèche vers le bas.",
        ],
        "bonne": 0,
        "explication": r"""1. **La convention** : trait plein pour une interaction de contact, trait en pointillés pour une interaction à distance (figure).
2. **L’oiseau et la Terre** : la Terre attire l’oiseau sans le toucher : c’est une interaction à distance.
3. **Conclure** : on relie les deux bulles par un trait en pointillés ; l’air, qui touche l’oiseau, est relié par un trait plein.

::: resultat
Un trait en pointillés relie l’oiseau à la Terre.
:::

::: attention Erreur fréquente
Oublier la Terre parce qu’elle ne touche pas l’oiseau : elle agit à distance, et on la relie toujours au système.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le tableau accroché",
        "partie": _P[2],
        "enonce": r"Un tableau est accroché à un clou par une ficelle ; son bord inférieur s’appuie contre le mur (figure). On néglige l’action de l’air. Combien de forces s’exercent sur le tableau ?",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "4", "1"],
        "placeholder": "nombre de forces",
        "explication": r"""1. **Les objets qui touchent le tableau** : la ficelle et le mur ; le clou touche la ficelle, pas le tableau (figure).
2. **L’action à distance** : celle de la Terre, le poids.
3. **Compter** : trois traits partent du tableau sur le diagramme objet-interaction : trois forces s’exercent sur lui.

::: resultat
Trois forces s’exercent sur le tableau : celle de la ficelle, celle du mur et son poids.
:::

::: attention Erreur fréquente
Compter le clou : il touche la ficelle, pas le tableau ; il n’agit sur le tableau que par l’intermédiaire de la ficelle.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La boule et la quille",
        "partie": _P[3],
        "enonce": r"Une boule de bowling percute une quille. Affirmation : « La quille exerce sur la boule une force de même valeur que celle de la boule sur la quille. »",
        "reponse": True,
        "explication": r"""1. **Le principe** : si la boule agit sur la quille, la quille agit sur la boule : ce sont des actions réciproques (figure).
2. **Leurs caractéristiques** : même direction, sens opposés, même valeur.
3. **Conclure** : les deux forces ont la même valeur ; l’affirmation est vraie, même si c’est la quille, bien plus légère, qui est projetée.

::: resultat
Vrai : les deux forces ont la même valeur, la même direction et des sens opposés.
:::

::: attention Erreur fréquente
Croire que la boule, plus lourde, exerce une force plus grande : la quille est plus projetée parce qu’elle est plus légère, mais les deux forces ont la même valeur.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le rameur",
        "partie": _P[3],
        "enonce": r"Dans une barque, un rameur pousse l’eau vers l’arrière avec ses rames. Quelle action fait avancer la barque ?",
        "choix": [
            r"L’action de l’eau sur les rames, vers l’avant.",
            r"L’action des rames sur l’eau, vers l’arrière.",
            r"L’action du rameur sur les rames.",
            r"Le poids de la barque.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’action du rameur** : les rames poussent l’eau vers l’arrière ; cette force s’exerce sur l’eau (figure).
2. **L’action réciproque** : l’eau exerce sur les rames une force de même valeur, dirigée vers l’avant.
3. **Conclure** : c’est l’action de l’eau sur les rames, transmise à la barque, qui la fait avancer.

::: resultat
L’action de l’eau sur les rames, dirigée vers l’avant, fait avancer la barque.
:::

::: attention Erreur fréquente
Choisir l’action des rames sur l’eau : elle s’exerce sur l’eau, pas sur la barque, et elle est dirigée vers l’arrière.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le camion et la voiture",
        "partie": _P[3],
        "enonce": r"Un camion percute une petite voiture à l’arrêt. Cocher les affirmations justes.",
        "choix": [
            r"La voiture exerce sur le camion une force de même valeur que celle du camion sur la voiture.",
            r"Le camion, plus lourd, exerce une force plus grande que celle de la voiture.",
            r"Les deux forces ont la même direction et des sens opposés.",
            r"Ces deux forces se compensent.",
            r"La force exercée par la voiture s’applique sur le camion.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Actions réciproques** : le camion agit sur la voiture, et la voiture agit sur le camion (figure).
2. **Leurs caractéristiques** : même direction, sens opposés, même valeur, quelle que soit la masse des véhicules.
3. **Pas de compensation** : les deux forces s’exercent sur deux objets différents, l’une sur la voiture, l’autre sur le camion : elles ne se compensent pas.

::: resultat
Vraies : les deux forces ont la même valeur ; elles ont la même direction et des sens opposés ; la force exercée par la voiture s’applique sur le camion.
:::

::: attention Erreur fréquente
Dire que deux actions réciproques se compensent : elles agissent sur deux objets différents, elles ne peuvent pas se compenser.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : forces qui se compensent, poussée d'Archimède
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’ascenseur",
        "partie": _P[4],
        "enonce": r"Un ascenseur monte en ligne droite, à vitesse constante. Que peut-on dire des forces qui s’exercent sur la cabine ?",
        "choix": [
            r"Elles se compensent.",
            r"La force du câble est plus grande que le poids.",
            r"Le poids est plus grand que la force du câble.",
            r"Aucune force ne s’exerce sur la cabine.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le mouvement** : en ligne droite et à vitesse constante, il est rectiligne uniforme (figure).
2. **La propriété** : un objet immobile ou en mouvement rectiligne uniforme est soumis à des forces qui se compensent.
3. **Conclure** : la force du câble, vers le haut, compense le poids, vers le bas : elles ont la même valeur.

::: resultat
Les forces se compensent : la force du câble a la même valeur que le poids de la cabine.
:::

::: attention Erreur fréquente
Croire que, pour monter, la force du câble doit être plus grande que le poids : c’est vrai au démarrage, quand l’ascenseur accélère, pas à vitesse constante.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La calèche",
        "partie": _P[4],
        "enonce": r"Un cheval tire une calèche en ligne droite, à vitesse constante. Les frottements qui freinent la calèche sont représentés par une flèche horizontale de $2{,}4$ cm, à l’échelle $1$ cm pour $250$ N. Quelle est la valeur de la force exercée par le cheval sur la calèche, en N ?",
        "nature": "nombre",
        "reponses": ["600"],
        "acceptees": ["600"],
        "refusees": ["2,4", "250", "104", "1200"],
        "placeholder": "valeur en N",
        "explication": r"""1. **La valeur des frottements** : $2{,}4 \times 250 = 600$ N (figure).
2. **Le mouvement** : rectiligne uniforme : les forces se compensent ; à l’horizontale, la force du cheval compense les frottements.
3. **Conclure** : la force du cheval a la même valeur que les frottements : $600$ N.

::: resultat
Le cheval exerce sur la calèche une force de $600$ N.
:::

::: attention Erreur fréquente
Répondre $2{,}4$ : c’est la longueur de la flèche, en cm ; la valeur s’obtient en la multipliant par $250$ N.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La voiture à vitesse constante",
        "partie": _P[4],
        "enonce": r"Une voiture roule sur une route droite, à vitesse constante. Affirmation : « La force qui la fait avancer est plus grande que les frottements qui la freinent. »",
        "reponse": False,
        "explication": r"""1. **Le mouvement** : route droite et vitesse constante : le mouvement est rectiligne uniforme (figure).
2. **La propriété** : les forces se compensent : la force motrice a la même valeur que les frottements.
3. **Conclure** : la force motrice n’est pas plus grande ; l’affirmation est fausse. Si elle l’était, la voiture accélérerait.

::: resultat
Faux : à vitesse constante, la force motrice et les frottements ont la même valeur.
:::

::: attention Erreur fréquente
Croire qu’il faut une force vers l’avant plus grande pour avancer : à vitesse constante, les forces se compensent ; une force non compensée fait accélérer.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La planche de natation",
        "partie": _P[5],
        "enonce": r"Un nageur maintient une planche de natation immobile sous l’eau. La planche a un poids de $3$ N et l’eau exerce sur elle une poussée d’Archimède de $24$ N. Quelle force verticale, vers le bas, sa main exerce-t-elle sur la planche, en N ?",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["27", "24", "3", "8"],
        "placeholder": "valeur en N",
        "explication": r"""1. **Les forces verticales** : vers le haut, la poussée ($24$ N) ; vers le bas, le poids ($3$ N) et la force de la main (figure).
2. **L’équilibre** : la planche est immobile, les forces se compensent : vers le bas, il faut au total $24$ N.
3. **Calculer** : force de la main $= 24 - 3 = 21$ N.

::: resultat
La main exerce sur la planche une force de $21$ N, vers le bas.
:::

::: attention Erreur fréquente
Additionner la poussée et le poids ($27$ N) : le poids tire déjà la planche vers le bas, il faut le soustraire.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le glaçon qui flotte",
        "partie": _P[5],
        "enonce": r"Un glaçon flotte, immobile, dans un verre d’eau. La figure représente son poids $\vec{P}$ et la poussée d’Archimède $\vec{A}$ exercée par l’eau, modélisés en G (figure). Cocher les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"La poussée d’Archimède est une action de contact, exercée par l’eau.",
            r"Le poids du glaçon est une action de contact.",
            r"Les deux forces se compensent, puisque le glaçon est immobile.",
            r"Si on enfonce le glaçon avec un doigt puis qu’on le lâche, il remonte : la poussée est alors plus grande que son poids.",
            r"$\vec{P}$ et $\vec{A}$ sont deux actions réciproques.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les acteurs** : la poussée est exercée par l’eau, qui touche le glaçon (contact) ; le poids, par la Terre (à distance) (figure).
2. **Immobile, puis lâché** : immobile, le glaçon est soumis à deux forces qui se compensent ; enfoncé puis lâché, il remonte : la poussée l’emporte alors sur le poids.
3. **Pas réciproques** : $\vec{P}$ et $\vec{A}$ s’exercent toutes deux sur le glaçon et ont deux acteurs différents ; l’action réciproque du poids est l’attraction du glaçon sur la Terre.

::: resultat
Vraies : la poussée est une action de contact de l’eau ; les deux forces se compensent ; enfoncé puis lâché, le glaçon remonte car la poussée est plus grande que son poids.
:::

::: attention Erreur fréquente
Confondre « forces qui se compensent » et « actions réciproques » : deux forces qui se compensent agissent sur le même objet, deux actions réciproques sur deux objets différents.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les actions mécaniques et les forces",
        "intro": "Contact ou à distance, effets d’une action, valeur d’une force à l’échelle, caractéristiques d’une force.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le diagramme objet-interaction et les actions réciproques",
        "intro": "Traits pleins ou en pointillés, nombre de forces, deux forces de même valeur et de sens opposés.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les forces qui se compensent et la poussée d’Archimède",
        "intro": "Immobile ou en mouvement rectiligne uniforme, force inconnue, objets qui flottent ou que l’on maintient sous l’eau.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
