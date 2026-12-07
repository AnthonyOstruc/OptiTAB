# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « La lumière : propagation et vitesse » (PC 4e, notion 547).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
La soirée d'astronomie de Lina : Jupiter diffuse la lumière du Soleil ; étoile cachée par une branche puis revue
après un pas de côté ; Jupiter à 630 millions de km : 630 000 000 / 300 000 = 2 100 s = 35 min ; Saturne, lumière
en 1 h 20 min = 4 800 s : 300 000 × 4 800 = 1 440 millions de km ; Arcturus à 37 a.l. : lumière partie il y a 37 ans ;
galaxie du Triangle à 2,7 millions d'a.l. ≈ 2,6 × 10^19 km ; caméra thermique (infrarouges) ; éclipse : lunettes
homologuées ou projection. Six parties du cours, dans l'ordre (P0, P1, P2, P2, P3, P3, P4, P5).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Sources de lumière et objets diffusants",
    "La propagation rectiligne de la lumière",
    "La vitesse de la lumière",
    "L’année-lumière",
    "Les lumières invisibles",
    "Les dangers de la lumière",
]
_SRC, _PROPA, _VIT, _AL, _INVIS, _DANGER = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la soirée d’astronomie de Lina",
    "intro": "Une épreuve en 8 questions : voir un astre, propagation rectiligne, durées et distances parcourues par la lumière, année-lumière, infrarouges et observation sans danger.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un soir d’été, Lina participe à une soirée d’observation du ciel organisée par un club d’astronomie, loin des lumières de la ville (figure). Elle observe la Lune, la planète Jupiter et des étoiles ; l’animateur répond aux questions du groupe. On prend $300~000$ km/s pour la vitesse de la lumière et $1$ a.l. $\approx 9{,}46 \times 10^{12}$ km.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Jupiter dans le ciel",
            "partie": _SRC,
            "enonce": r"Jupiter brille dans le ciel comme une étoile très lumineuse. Pourquoi Lina peut-elle la voir ?",
            "choix": [
                r"Jupiter renvoie vers la Terre une partie de la lumière qu’elle reçoit du Soleil.",
                r"Jupiter produit sa propre lumière, comme une étoile.",
                r"Les yeux de Lina envoient une lumière qui éclaire Jupiter.",
                r"La Lune éclaire Jupiter pendant la nuit.",
            ],
            "bonne": 0,
            "explication": r"""1. **Source ou objet diffusant** : une planète ne produit pas de lumière ; seule une source primaire, comme le Soleil ou une étoile, en produit (figure).
2. **Le trajet de la lumière** : Jupiter reçoit la lumière du Soleil et en renvoie une partie dans toutes les directions, notamment vers la Terre.
3. **Voir Jupiter** : cette lumière diffusée entre dans l’œil de Lina : elle voit la planète.

::: resultat
Jupiter est un objet diffusant : elle renvoie la lumière du Soleil.
:::

::: attention Erreur fréquente
Croire qu’un astre qui brille la nuit produit forcément sa lumière : les planètes, comme la Lune, diffusent la lumière du Soleil.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L’étoile cachée par une branche",
            "partie": _PROPA,
            "enonce": r"Depuis sa place, Lina ne voit pas une étoile, cachée par une branche d’arbre. Elle fait un pas de côté et la voit de nouveau. Cela s’explique ainsi : la lumière de l’étoile se propage en ligne droite, et la branche, opaque, l’arrêtait.",
            "reponse": True,
            "explication": r"""1. **La propagation** : dans l’air, transparent et homogène, la lumière de l’étoile se propage en ligne droite (figure).
2. **À la première place** : la droite qui va de l’étoile à l’œil de Lina rencontre la branche opaque, qui arrête la lumière : l’étoile est cachée.
3. **Après le pas de côté** : la droite qui va de l’étoile à l’œil passe à côté de la branche ; la lumière entre dans l’œil : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Croire que la lumière peut contourner un obstacle opaque : elle va en ligne droite et s’arrête sur la branche.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La lumière de Jupiter",
            "partie": _VIT,
            "enonce": r"Ce soir-là, Jupiter est à environ $630$ millions de km de la Terre. Combien de temps la lumière renvoyée par Jupiter met-elle pour parvenir à Lina ?",
            "choix": [
                r"$2~100$ s, soit $35$ min",
                r"$2{,}1$ s",
                r"$2~100$ min",
                r"$0{,}002~1$ s",
            ],
            "bonne": 0,
            "explication": r"""1. **La relation** : $t = d \div v$, avec $d$ en km et $v$ en km/s (figure).
2. **Les données** : $630$ millions de km $= 630~000~000$ km ; $v = 300~000$ km/s.
3. **Le calcul** : $t = 630~000~000 \div 300~000 = 2~100$ s ; $2~100 \div 60 = 35$ min.

::: resultat
$t = 2~100$ s $= 35$ min
:::

::: attention Erreur fréquente
Diviser des kilomètres par $3 \times 10^{8}$ m/s ($2{,}1$ s) : avec une distance en km, il faut la vitesse en km/s.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La lumière de Saturne",
            "partie": _VIT,
            "enonce": r"Lina observe ensuite Saturne au télescope. L’animateur indique que la lumière de Saturne met $1$ h $20$ min pour parvenir jusqu’à la Terre. À quelle distance de la Terre se trouve Saturne, en millions de kilomètres ?",
            "nature": "nombre",
            "reponses": ["1440"],
            "placeholder": "distance en millions de km",
            "acceptees": ["1440", "1 440"],
            "refusees": ["24", "1,44", "4800", "62,5"],
            "explication": r"""1. **La durée en secondes** : $1$ h $20$ min $= 60 + 20 = 80$ min, et $80 \times 60 = 4~800$ s (figure).
2. **La relation** : $d = v \times t = 300~000 \times 4~800 = 1~440~000~000$ km.
3. **En millions de km** : $1~440~000~000$ km $= 1~440$ millions de km.

::: resultat
$d = 1~440$ millions de km
:::

::: attention Erreur fréquente
Multiplier par $80$ sans convertir les minutes en secondes ($24$ millions de km) : avec $300~000$ km/s, la durée doit être en secondes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’étoile Arcturus",
            "partie": _AL,
            "enonce": r"L’animateur montre Arcturus, une étoile orangée située à environ $37$ années-lumière. Quand est partie la lumière d’Arcturus que Lina reçoit ce soir ?",
            "choix": [
                r"Il y a environ $37$ ans.",
                r"Il y a $37$ secondes.",
                r"À l’instant même.",
                r"Il y a $37$ jours.",
            ],
            "bonne": 0,
            "explication": r"""1. **La définition** : $1$ a.l. est la distance parcourue par la lumière en une année (figure).
2. **Le trajet** : à $37$ a.l., la lumière d’Arcturus met $37$ années pour arriver jusqu’à nous.
3. **La conclusion** : la lumière reçue ce soir est partie il y a environ $37$ ans ; Lina voit l’étoile telle qu’elle était à ce moment-là.

::: resultat
Il y a environ $37$ ans.
:::

::: attention Erreur fréquente
Penser que l’on voit les étoiles « en direct » : leur lumière met des années à nous parvenir ; regarder loin, c’est voir dans le passé.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La galaxie du Triangle",
            "partie": _AL,
            "enonce": r"Au télescope, Lina aperçoit une petite tache floue : la galaxie du Triangle, située à environ $2{,}7$ millions d’années-lumière. Cocher toutes les affirmations justes.",
            "choix": [
                r"La lumière reçue ce soir a quitté cette galaxie il y a environ $2{,}7$ millions d’années.",
                r"Cette lumière a mis $2{,}7$ millions de secondes pour nous parvenir.",
                r"La galaxie est à environ $2{,}6 \times 10^{19}$ km de la Terre.",
                r"Cette galaxie est plus proche de nous qu’Arcturus.",
                r"Un changement qui se produirait aujourd’hui dans cette galaxie ne serait vu depuis la Terre que dans environ $2{,}7$ millions d’années.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La durée du trajet** : à $2{,}7$ millions d’a.l., la lumière met $2{,}7$ millions d’années pour arriver : on voit la galaxie telle qu’elle était il y a $2{,}7$ millions d’années (figure).
2. **La distance en km** : $d \approx 2{,}7 \times 10^{6} \times 9{,}46 \times 10^{12} \approx 25{,}5 \times 10^{18}$ km, soit environ $2{,}6 \times 10^{19}$ km : bien plus loin qu’Arcturus, à $37$ a.l.
3. **Ce qui se passe aujourd’hui** : la lumière émise maintenant par la galaxie n’arrivera sur Terre que dans $2{,}7$ millions d’années.

::: resultat
Vraies : lumière partie il y a $2{,}7$ millions d’années ; environ $2{,}6 \times 10^{19}$ km ; un changement d’aujourd’hui ne sera vu que dans $2{,}7$ millions d’années.
:::

::: attention Erreur fréquente
Confondre années et secondes : une année-lumière correspond à une année entière de trajet de la lumière, soit environ $9{,}46 \times 10^{12}$ km.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La caméra thermique",
            "partie": _INVIS,
            "enonce": r"Un membre du club filme le groupe avec une caméra thermique : sur l’écran, Lina apparaît nettement, alors qu’il fait nuit noire. Pourquoi ?",
            "choix": [
                r"Le corps de Lina, chaud, émet des infrarouges, invisibles pour l’œil, que la caméra capte.",
                r"La caméra capte la lumière visible renvoyée par Lina, trop faible pour l’œil.",
                r"Le corps de Lina émet des ultraviolets.",
                r"Les infrarouges font partie de la lumière visible ; la caméra les rend plus lumineux.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les objets chauds** : les infrarouges sont émis par les objets chauds, comme le corps humain (figure).
2. **L’œil et la caméra** : les infrarouges, situés au-delà du rouge, sont invisibles pour l’œil ; la caméra thermique les capte et en fait une image.
3. **La conclusion** : même dans le noir complet, le corps chaud de Lina émet des infrarouges : la caméra la montre nettement.

::: resultat
Le corps de Lina émet des infrarouges, captés par la caméra.
:::

::: attention Erreur fréquente
Croire que la caméra thermique capte une lumière visible trop faible : elle capte des infrarouges, invisibles pour l’œil.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L’éclipse annoncée",
            "partie": _DANGER,
            "enonce": r"L’animateur annonce une éclipse partielle de Soleil pour le mois suivant. Cocher toutes les façons sûres de l’observer.",
            "choix": [
                r"Porter des lunettes spéciales pour éclipse, homologuées.",
                r"Porter de bonnes lunettes de soleil.",
                r"Projeter l’image du Soleil sur un écran et regarder l’écran.",
                r"Regarder le Soleil à l’œil nu, quelques secondes seulement.",
                r"Regarder dans un télescope sans filtre spécial.",
            ],
            "bonnes": [0, 2],
            "explication": r"""1. **Le danger** : la lumière du Soleil, concentrée sur la rétine, peut la brûler sans aucune douleur, même pendant une éclipse (figure).
2. **Ce qui ne protège pas** : des lunettes de soleil filtrent beaucoup trop peu ; un télescope sans filtre concentre encore davantage la lumière ; quelques secondes suffisent pour une lésion.
3. **Les méthodes sûres** : des lunettes spéciales homologuées, ou l’image du Soleil projetée sur un écran.

::: resultat
Vraies : lunettes spéciales homologuées ; projection sur un écran.
:::

::: attention Erreur fréquente
Croire que des lunettes de soleil suffisent, ou qu’un coup d’œil rapide est sans risque : la rétine peut être brûlée sans qu’on le sente.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
