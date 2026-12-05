# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les signaux lumineux » (PC 3e, notion 532).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La route de nuit : Sacha rentre en voiture avec sa mère ; phares, cycliste à 54 m, piéton caché par un camion,
caméra infrarouge, radar anticollision (écho après 0,4 µs puis 0,3 µs). Les cinq parties du cours dans l'ordre.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Sources de lumière et vision",
    "La propagation de la lumière",
    "La vitesse de la lumière",
    "Couleurs et rayonnements invisibles",
    "Transmettre une information par la lumière",
]
_VIS, _PROP, _VIT, _COUL, _INFO = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la route de nuit",
    "intro": "Une épreuve en 8 questions : voir dans la nuit, ombre derrière un camion, durées de trajet de la lumière et du son, caméra infrarouge et radar anticollision.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Sacha rentre de nuit en voiture avec sa mère, sur une route de campagne sans éclairage. La voiture est équipée de phares, d’une caméra qui repère dans le noir les animaux au bord de la route, et d’un radar anticollision qui mesure la distance du véhicule qui la précède : le radar émet une brève impulsion d’ondes électromagnétiques et capte son écho (figure). Données : $c = 3{,}0 \times 10^{8}$ m/s ; vitesse du son dans l’air : $340$ m/s.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Voir le cycliste",
            "partie": _VIS,
            "enonce": r"Devant la voiture roule un cycliste sans éclairage, vêtu d’un gilet clair. Pourquoi Sacha le voit-il ?",
            "choix": [
                r"Les phares éclairent le cycliste, qui diffuse une partie de cette lumière vers les yeux de Sacha.",
                r"Les yeux de Sacha envoient de la lumière vers le cycliste.",
                r"Le gilet clair produit lui-même de la lumière, comme une lampe.",
                r"Dans le noir, on voit toujours les objets clairs, même sans lumière.",
            ],
            "bonne": 0,
            "explication": r"""1. **La source** : les phares sont des sources primaires ; leur lumière atteint le cycliste (figure).
2. **L’objet diffusant** : le gilet ne produit pas de lumière ; il diffuse dans toutes les directions une partie de la lumière reçue.
3. **La vision** : une partie de cette lumière diffusée entre dans les yeux de Sacha : il voit le cycliste.

::: resultat
Les phares éclairent le cycliste, qui diffuse une partie de la lumière vers les yeux de Sacha.
:::

::: attention Erreur fréquente
Croire que l’œil « envoie » le regard vers l’objet : l’œil est un récepteur, la lumière va de la source à l’objet, puis de l’objet à l’œil.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le piéton caché",
            "partie": _PROP,
            "enonce": r"Affirmation : « Un piéton qui se tient juste derrière un camion arrêté n’est pas éclairé par les phares de la voiture, car la lumière se propage en ligne droite. »",
            "reponse": True,
            "explication": r"""1. **La propagation** : dans l’air, la lumière des phares se propage en ligne droite (figure).
2. **L’obstacle** : le camion est opaque ; il arrête les rayons qui l’atteignent et crée derrière lui une zone d’ombre.
3. **Conclure** : aucun rayon ne peut contourner le camion pour atteindre le piéton : l’affirmation est vraie.

::: resultat
Vrai : le piéton est dans l’ombre portée du camion.
:::

::: attention Erreur fréquente
Imaginer que la lumière « contourne » les obstacles : elle va en ligne droite, c’est justement ce qui crée les ombres.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La lumière jusqu’au cycliste",
            "partie": _VIT,
            "enonce": r"Le cycliste roule $54$ m devant la voiture. Calculer la durée mise par la lumière des phares pour l’atteindre, en nanosecondes ($1$ ns $= 10^{-9}$ s).",
            "nature": "nombre",
            "reponses": ["180"],
            "acceptees": ["180"],
            "refusees": ["360", "0,18", "1,8"],
            "placeholder": "durée en ns",
            "explication": r"""1. **La relation** : $t = \dfrac{d}{c}$, avec $d = 54$ m et $c = 3{,}0 \times 10^{8}$ m/s (figure).
2. **Calculer** : $t = \dfrac{54}{3{,}0 \times 10^{8}} = 1{,}8 \times 10^{-7}$ s.
3. **Convertir** : $1{,}8 \times 10^{-7}$ s $= 180 \times 10^{-9}$ s $= 180$ ns.

::: resultat
La lumière met $180$ ns pour atteindre le cycliste.
:::

::: attention Erreur fréquente
Multiplier par $2$ comme pour un écho : ici la lumière ne fait qu’un aller, des phares au cycliste.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Phares et klaxon",
            "partie": _VIT,
            "enonce": r"Au même instant, la mère de Sacha fait un appel de phares et donne un coup de klaxon. Combien de temps après l’émission le cycliste entend-il le klaxon ?",
            "choix": [
                r"Environ $0{,}16$ s.",
                r"Environ $180$ ns, comme la lumière.",
                r"Environ $0{,}32$ s.",
                r"Environ $6{,}3$ s.",
            ],
            "bonne": 0,
            "explication": r"""1. **La vitesse du son** : le son du klaxon se propage à $340$ m/s dans l’air, bien moins vite que la lumière (figure).
2. **Calculer** : $t = \dfrac{d}{v} = \dfrac{54}{340} \approx 0{,}16$ s.
3. **Comparer** : la lumière arrive en $180$ ns, presque instantanément ; le son arrive environ $0{,}16$ s plus tard.

::: resultat
Le cycliste entend le klaxon environ $0{,}16$ s après l’émission.
:::

::: attention Erreur fréquente
Diviser la vitesse par la distance ($340 \div 54 \approx 6{,}3$) : la durée est la distance divisée par la vitesse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La caméra de nuit",
            "partie": _COUL,
            "enonce": r"Dans le noir complet, la caméra de la voiture repère un chevreuil au bord de la route. Quel rayonnement capte-t-elle ?",
            "choix": [
                r"L’infrarouge émis par le corps chaud du chevreuil.",
                r"L’ultraviolet émis par le chevreuil.",
                r"La lumière visible diffusée par le chevreuil.",
                r"Le son produit par le chevreuil.",
            ],
            "bonne": 0,
            "explication": r"""1. **Dans le noir** : le chevreuil n’est pas éclairé ; il ne diffuse donc presque pas de lumière visible (figure).
2. **Le rayonnement d’un corps chaud** : tout corps chaud émet de l’infrarouge, un rayonnement invisible situé au-delà du rouge.
3. **Conclure** : la caméra capte l’infrarouge émis par le chevreuil et le transforme en image.

::: resultat
La caméra capte l’infrarouge émis par le corps chaud du chevreuil.
:::

::: attention Erreur fréquente
Confondre infrarouge et ultraviolet : l’infrarouge est au-delà du rouge, c’est celui qu’émettent les corps chauds.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lumière et infrarouge",
            "partie": _COUL,
            "enonce": r"Cocher les affirmations justes sur la lumière des phares et sur l’infrarouge capté par la caméra.",
            "choix": [
                r"L’infrarouge et la lumière des phares sont de même nature : ce sont des ondes électromagnétiques.",
                r"L’infrarouge est situé au-delà du violet dans le spectre.",
                r"Le chevreuil émet de l’infrarouge même dans le noir complet.",
                r"Dans le vide, l’infrarouge se propage moins vite que la lumière visible.",
                r"La lumière blanche des phares est un mélange de lumières colorées.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Une même famille** : lumière visible, infrarouge, ultraviolet et ondes radio sont des ondes électromagnétiques ; elles se propagent toutes dans le vide à la même vitesse $c$ (figure).
2. **La place de l’infrarouge** : il se trouve au-delà du rouge, et non au-delà du violet (c’est l’ultraviolet) ; tout corps chaud en émet, même dans le noir.
3. **La lumière blanche** : celle des phares est un mélange de toutes les couleurs, du rouge au violet.

::: resultat
Vraies : l’infrarouge et la lumière des phares sont de même nature ; le chevreuil émet de l’infrarouge même dans le noir complet ; la lumière blanche des phares est un mélange de lumières colorées.
:::

::: attention Erreur fréquente
Penser qu’un rayonnement invisible est d’une autre nature que la lumière : l’infrarouge est une onde électromagnétique comme elle, simplement invisible pour l’œil.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La distance du camion",
            "partie": _INFO,
            "enonce": r"Sur la voie rapide, le radar mesure la distance du camion qui précède : l’écho revient $0{,}4$ µs après l’émission (schéma du contexte). Calculer cette distance, en m ($1$ µs $= 10^{-6}$ s).",
            "nature": "nombre",
            "reponses": ["60"],
            "acceptees": ["60"],
            "refusees": ["120", "0,06", "6"],
            "placeholder": "distance en m",
            "explication": r"""1. **Un aller-retour** : l’onde va jusqu’au camion et revient, donc $d = \dfrac{c \times t}{2}$ (figure).
2. **Convertir** : $t = 0{,}4$ µs $= 0{,}4 \times 10^{-6}$ s $= 4 \times 10^{-7}$ s.
3. **Calculer** : $d = \dfrac{3{,}0 \times 10^{8} \times 4 \times 10^{-7}}{2} = \dfrac{120}{2} = 60$ m.

::: resultat
Le camion est à $60$ m devant la voiture.
:::

::: attention Erreur fréquente
Oublier la division par $2$ ($120$ m) : la durée mesurée par le radar est celle de l’aller et du retour.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La distance diminue",
            "partie": _INFO,
            "enonce": r"Une seconde plus tard, l’écho revient $0{,}3$ µs après l’émission. Que peut-on en conclure ?",
            "choix": [
                r"Le camion n’est plus qu’à $45$ m : la distance a diminué de $15$ m en une seconde, la voiture se rapproche.",
                r"Le camion est à $90$ m : la voiture s’éloigne de lui.",
                r"L’écho revient plus vite, donc la distance a augmenté.",
                r"On ne peut rien conclure : la durée de l’écho ne dépend pas de la distance.",
            ],
            "bonne": 0,
            "explication": r"""1. **La nouvelle distance** : $d = \dfrac{3{,}0 \times 10^{8} \times 3 \times 10^{-7}}{2} = 45$ m (figure).
2. **Comparer** : la distance passe de $60$ m à $45$ m : elle diminue de $15$ m en une seconde.
3. **Conclure** : la voiture se rapproche du camion ; le radar peut alerter la conductrice pour qu’elle ralentisse.

::: resultat
Le camion n’est plus qu’à $45$ m : la voiture se rapproche de $15$ m par seconde.
:::

::: attention Erreur fréquente
Oublier la division par $2$ ($90$ m) ou croire qu’un écho plus rapide signifie un obstacle plus loin : plus l’écho revient vite, plus l’obstacle est proche.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
