# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les signaux sonores » (PC 3e, notion 531).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La sirène de la mairie : essai mensuel, Maëlle à 1,7 km enregistre le son (six motifs en 9,6 ms), sonomètre à 118 dB
près de la sirène et 72 dB chez Maëlle, écho sur le mur d'une carrière (0,8 s). Les cinq parties du cours dans
l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La production d’un son",
    "La propagation du son",
    "Fréquence et hauteur d’un son",
    "Le niveau sonore",
    "L’écho et ses applications",
]
_PROD, _PROP, _FREQ, _NIV, _ECHO = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sirène de la mairie",
    "intro": "Une épreuve en 8 questions : production du son, durée du trajet, fréquence lue sur un enregistrement, sons audibles, niveaux sonores et écho.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le premier mercredi de chaque mois, à midi, on teste la sirène électronique installée sur le toit de la mairie. Maëlle habite à $1{,}7$ km de la mairie ; elle enregistre le son de la sirène avec un microphone relié à un oscilloscope (figure). Un sonomètre placé près de la sirène indique $118$ dB ; chez Maëlle, il indique $72$ dB. Dans l’air, le son se propage à $340$ m/s.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La naissance du son",
            "partie": _PROD,
            "enonce": r"Comment la sirène électronique produit-elle le son ?",
            "choix": [
                r"La membrane de son haut-parleur vibre et fait vibrer l’air.",
                r"Elle envoie un courant d’air jusqu’aux oreilles des habitants.",
                r"Elle émet de la lumière que l’oreille transforme en son.",
                r"Elle produit des ondes qui ont besoin du vide pour se propager.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’émetteur** : dans la sirène, la membrane d’un haut-parleur vibre (figure).
2. **La transmission** : cette vibration fait vibrer l’air voisin, qui fait vibrer l’air suivant, de proche en proche jusqu’à Maëlle.
3. **Les autres propositions** : l’air ne voyage pas de la mairie jusque chez Maëlle, seule la vibration se propage ; et le son ne se propage pas dans le vide.

::: resultat
La membrane du haut-parleur vibre et fait vibrer l’air.
:::

::: attention Erreur fréquente
Imaginer que l’air se déplace de la sirène jusqu’à l’oreille, comme un vent : chaque tranche d’air vibre sur place et transmet la vibration à la suivante.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le trajet jusque chez Maëlle",
            "partie": _PROP,
            "enonce": r"Affirmation : « Le son de la sirène parvient chez Maëlle moins d’une seconde après avoir été émis. »",
            "reponse": False,
            "explication": r"""1. **Les données** : $d = 1{,}7$ km $= 1\,700$ m et $v = 340$ m/s (figure).
2. **La relation** : $d = v \times t$, donc $t = \dfrac{d}{v}$.
3. **Calculer** : $t = \dfrac{1\,700}{340} = 5$ s, bien plus d’une seconde : l’affirmation est fausse.

::: resultat
Faux : le son met $5$ s pour parvenir chez Maëlle.
:::

::: attention Erreur fréquente
Oublier de convertir les kilomètres en mètres : avec $1{,}7$ et $340$, on trouverait $0{,}005$ s, beaucoup trop peu.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fréquence de la sirène",
            "partie": _FREQ,
            "enonce": r"Sur l’enregistrement de Maëlle (schéma du contexte), six motifs durent $9{,}6$ ms. Calculer la fréquence du son de la sirène, en Hz.",
            "nature": "nombre",
            "reponses": ["625"],
            "acceptees": ["625"],
            "refusees": ["0,625", "1,6", "104,2"],
            "placeholder": "fréquence en Hz",
            "explication": r"""1. **La période** : un motif dure $T = 9{,}6 \div 6 = 1{,}6$ ms (figure).
2. **Convertir** : $T = 1{,}6$ ms $= 0{,}001\,6$ s.
3. **Calculer** : $f = \dfrac{1}{T} = \dfrac{1}{0{,}001\,6} = 625$ Hz.

::: resultat
La fréquence du son de la sirène vaut $625$ Hz.
:::

::: attention Erreur fréquente
Prendre la durée des six motifs pour la période ($\dfrac{1}{0{,}009\,6} \approx 104$ Hz) : on divise d’abord par le nombre de motifs, puis on convertit en secondes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Un son audible ?",
            "partie": _FREQ,
            "enonce": r"Le son de la sirène est-il audible par l’oreille humaine ?",
            "choix": [
                r"Oui : sa fréquence, $625$ Hz, est comprise entre $20$ Hz et $20\,000$ Hz.",
                r"Non : c’est un ultrason, car sa fréquence dépasse $20$ Hz.",
                r"Non : c’est un infrason, car sa fréquence est inférieure à $20\,000$ Hz.",
                r"Oui, mais seulement parce que son niveau sonore dépasse $85$ dB.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les limites** : l’oreille humaine perçoit les sons de $20$ Hz à $20\,000$ Hz (figure).
2. **Comparer** : $20 < 625 < 20\,000$.
3. **Conclure** : le son de la sirène est audible ; c’est sa fréquence qui le décide, pas son niveau sonore.

::: resultat
Oui : $625$ Hz est compris entre $20$ Hz et $20\,000$ Hz.
:::

::: attention Erreur fréquente
Inverser les limites : un infrason a une fréquence inférieure à $20$ Hz, un ultrason une fréquence supérieure à $20\,000$ Hz.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Près de la sirène",
            "partie": _NIV,
            "enonce": r"Pendant l’essai, un agent municipal reste près de la sirène, là où le sonomètre indique $118$ dB. Que faut-il en conclure ?",
            "choix": [
                r"Ce niveau dépasse le seuil de danger et approche celui de douleur : l’agent doit s’éloigner ou protéger ses oreilles.",
                r"Il n’y a aucun danger : l’oreille n’est abîmée qu’au-delà de $130$ dB.",
                r"Le son est dangereux parce que la sirène émet un son aigu.",
                r"Il n’y a aucun danger, car l’essai ne dure que quelques minutes.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les seuils** : à partir de $85$ dB, une exposition prolongée est dangereuse ; vers $120$ dB, le son devient douloureux (figure).
2. **Comparer** : $118$ dB dépasse largement $85$ dB et frôle $120$ dB : même une exposition courte est risquée.
3. **Se protéger** : s’éloigner de la sirène, porter un casque antibruit ou des bouchons d’oreille, limiter la durée d’exposition.

::: resultat
$118$ dB dépasse le seuil de danger : l’agent doit s’éloigner ou protéger ses oreilles.
:::

::: attention Erreur fréquente
Confondre la hauteur et le niveau sonore : le danger vient de la force du son, mesurée en décibels, pas de sa fréquence.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le son chez Maëlle",
            "partie": _NIV,
            "enonce": r"Chez Maëlle, le sonomètre indique $72$ dB. Cocher les affirmations justes.",
            "choix": [
                r"Le son s’est affaibli en se propageant de la mairie jusque chez Maëlle.",
                r"Chez Maëlle, le niveau sonore reste sous le seuil de danger.",
                r"Si deux sirènes identiques sonnaient ensemble, Maëlle mesurerait $144$ dB.",
                r"Près de la sirène, des bouchons d’oreille feraient baisser de $20$ à $30$ dB le niveau reçu par l’agent.",
                r"Le son est moins fort chez Maëlle, il y est donc plus grave.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L’affaiblissement** : le niveau passe de $118$ dB près de la sirène à $72$ dB chez Maëlle : le son s’affaiblit en se propageant (figure) ; $72$ dB $< 85$ dB, donc pas de danger chez elle.
2. **Les décibels ne s’additionnent pas** : deux sources identiques n’ajoutent qu’environ $3$ dB, soit environ $75$ dB et non $144$ dB ; des bouchons d’oreille retirent, eux, de $20$ à $30$ dB.
3. **La hauteur ne change pas** : elle dépend de la fréquence ($625$ Hz), qui reste la même tout au long du trajet ; seul le niveau sonore diminue.

::: resultat
Vraies : le son s’est affaibli en se propageant de la mairie jusque chez Maëlle ; chez Maëlle, le niveau sonore reste sous le seuil de danger ; près de la sirène, des bouchons d’oreille feraient baisser de $20$ à $30$ dB le niveau reçu par l’agent.
:::

::: attention Erreur fréquente
Additionner les décibels comme des longueurs : doubler la source ne double pas le niveau sonore, qui n’augmente que d’environ $3$ dB.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’écho de la carrière",
            "partie": _ECHO,
            "enonce": r"Un soir, Maëlle se place face au mur de l’ancienne carrière, derrière chez elle, frappe deux pierres l’une contre l’autre et entend l’écho $0{,}8$ s plus tard. Calculer la distance entre Maëlle et le mur, en m.",
            "nature": "nombre",
            "reponses": ["136"],
            "acceptees": ["136"],
            "refusees": ["272", "425", "600"],
            "placeholder": "distance en m",
            "explication": r"""1. **Le trajet** : pendant $0{,}8$ s, le son va jusqu’au mur et revient : il parcourt $2d$ (figure).
2. **La relation** : $d = \dfrac{v \times t}{2}$, avec $v = 340$ m/s dans l’air.
3. **Calculer** : $d = \dfrac{340 \times 0{,}8}{2} = \dfrac{272}{2} = 136$ m.

::: resultat
Le mur de la carrière est à $136$ m de Maëlle.
:::

::: attention Erreur fréquente
Oublier la division par $2$ ($272$ m) : la durée mesurée est celle de l’aller et du retour.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le retard de l’écho",
            "partie": _ECHO,
            "enonce": r"Le mur de la carrière, à $136$ m de Maëlle, est aligné avec la mairie et Maëlle, du côté opposé à la mairie. Pendant l’essai, la sirène émet un coup bref : Maëlle l’entend directement, puis une seconde fois après réflexion sur le mur. Quel est le retard de l’écho sur le son direct ?",
            "choix": [
                r"$0{,}8$ s",
                r"$0{,}4$ s",
                r"$5{,}8$ s",
                r"$5$ s",
            ],
            "bonne": 0,
            "explication": r"""1. **Les deux trajets** : le son direct parcourt $1\,700$ m ; l’écho dépasse Maëlle, va jusqu’au mur et revient : il parcourt $1\,700 + 2 \times 136$ m (figure).
2. **Le détour** : $2 \times 136 = 272$ m de plus que le son direct.
3. **Le retard** : $t = \dfrac{272}{340} = 0{,}8$ s ; l’écho arrive $5{,}8$ s après l’émission, soit $0{,}8$ s après le son direct.

::: resultat
L’écho arrive $0{,}8$ s après le son direct.
:::

::: attention Erreur fréquente
Ne compter le détour qu’une fois ($136 \div 340 = 0{,}4$ s), ou donner la durée totale depuis l’émission ($5{,}8$ s) au lieu du retard sur le son direct.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
