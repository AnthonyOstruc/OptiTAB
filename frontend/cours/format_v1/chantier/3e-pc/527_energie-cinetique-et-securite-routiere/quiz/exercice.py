# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Énergie cinétique et sécurité routière » (PC 3e, notion 527).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le minibus et le tracteur : minibus de 3 200 kg à 24 m/s sur une route limitée à 80 km/h, tracteur arrêté à 75 m ;
t_R = 1 s (attentif), 2 s (téléphone) ; d_F ≈ v²/12 (route sèche) et v²/8 (route mouillée) pour ce minibus.
Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L’énergie cinétique",
    "Convertir les vitesses",
    "Influence de la masse et de la vitesse",
    "Le freinage : une conversion d’énergie",
    "La distance d’arrêt",
    "Les facteurs qui allongent la distance d’arrêt",
]
_EC, _VIT, _INFL, _FREIN, _ARRET, _FACT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le minibus et le tracteur",
    "intro": "Une épreuve en 8 questions : énergie cinétique, conversion de vitesse, effet d’un ralentissement, freinage, distance d’arrêt, téléphone, pluie et choix d’une vitesse sûre.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un minibus transporte une équipe de handball sur une route limitée à $80$ km/h. Avec ses passagers, sa masse est de $3\,200$ kg ; il roule à $24$ m/s. Soudain, le chauffeur aperçoit un tracteur arrêté sur la voie, $75$ m devant le minibus (figure). Données : $E_c = \dfrac{1}{2} \times m \times v^2$ ; temps de réaction d’un conducteur attentif : $t_R = 1$ s ; pour ce minibus, $d_F \approx \dfrac{v^2}{12}$ sur route sèche et $d_F \approx \dfrac{v^2}{8}$ sur route mouillée ($v$ en m/s, $d_F$ en m).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "De quoi dépend l’énergie cinétique",
            "partie": _EC,
            "enonce": r"De quelles grandeurs dépend l’énergie cinétique du minibus ?",
            "choix": [
                r"De sa masse et de sa vitesse.",
                r"De sa masse et de sa hauteur.",
                r"De sa vitesse seulement.",
                r"De la distance qu’il a parcourue.",
            ],
            "bonne": 0,
            "explication": r"""1. **La relation** : $E_c = \dfrac{1}{2} \times m \times v^2$ (figure).
2. **Les grandeurs** : la masse $m$, en kg, et la vitesse $v$, en m/s ; la hauteur et la distance parcourue n’y figurent pas.
3. **Pour le minibus** : $E_c = 0{,}5 \times 3\,200 \times 24^2 = 0{,}5 \times 3\,200 \times 576 = 921\,600$ J.

::: resultat
L’énergie cinétique dépend de la masse et de la vitesse du minibus.
:::

::: attention Erreur fréquente
Penser à la hauteur : elle intervient dans l’énergie de position, pas dans l’énergie cinétique, qui est l’énergie du mouvement.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La limitation de vitesse",
            "partie": _VIT,
            "enonce": r"Affirmation : « À $24$ m/s, le minibus dépasse la limitation de $80$ km/h. »",
            "reponse": True,
            "explication": r"""1. **Convertir** : de m/s en km/h, on multiplie par $3{,}6$ (figure).
2. **Calculer** : $24 \times 3{,}6 = 86{,}4$ km/h.
3. **Comparer** : $86{,}4 > 80$ : le minibus roule trop vite ; l’affirmation est vraie.

::: resultat
Vrai : $24$ m/s $= 86{,}4$ km/h, plus que $80$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ ($24 \div 3{,}6 \approx 6{,}7$ km/h) : une vitesse en km/h est toujours un nombre plus grand que la même vitesse en m/s.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Ralentir avant un virage",
            "partie": _INFL,
            "enonce": r"Un peu plus tôt, avant un virage, le chauffeur avait ralenti de $24$ m/s à $12$ m/s. Que devient alors l’énergie cinétique du minibus ?",
            "choix": [
                r"Elle est divisée par $4$ : elle passe à $230\,400$ J.",
                r"Elle est divisée par $2$ : elle passe à $460\,800$ J.",
                r"Elle est divisée par $8$ : elle passe à $115\,200$ J.",
                r"Elle ne change pas, car la masse ne change pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’énergie de départ** : $E_c = 0{,}5 \times 3\,200 \times 24^2 = 921\,600$ J (figure).
2. **La règle** : à masse égale, l’énergie cinétique est proportionnelle au carré de la vitesse ; vitesse divisée par $2$, énergie divisée par $2^2 = 4$.
3. **Vérifier** : $0{,}5 \times 3\,200 \times 12^2 = 230\,400$ J, et $921\,600 \div 4 = 230\,400$ J.

::: resultat
L’énergie cinétique est divisée par $4$ : elle passe à $230\,400$ J.
:::

::: attention Erreur fréquente
Diviser l’énergie par $2$ comme la vitesse : à cause du carré, elle est divisée par $4$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’énergie convertie par les freins",
            "partie": _FREIN,
            "enonce": r"Pendant ce ralentissement de $24$ m/s à $12$ m/s, quelle énergie les freins ont-ils convertie en énergie thermique ?",
            "choix": [
                r"$691\,200$ J",
                r"$230\,400$ J",
                r"$460\,800$ J",
                r"$921\,600$ J",
            ],
            "bonne": 0,
            "explication": r"""1. **Le principe** : les freins convertissent l’énergie cinétique perdue par le minibus en énergie thermique (figure).
2. **L’énergie perdue** : $921\,600 - 230\,400 = 691\,200$ J.
3. **Conclure** : les freins ont converti $691\,200$ J en énergie thermique, soit les trois quarts de l’énergie de départ.

::: resultat
Les freins ont converti $691\,200$ J en énergie thermique.
:::

::: attention Erreur fréquente
Répondre $230\,400$ J : c’est l’énergie cinétique qui reste au minibus, pas celle que les freins ont convertie.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La distance d’arrêt",
            "partie": _ARRET,
            "enonce": r"Le chauffeur, attentif, voit le tracteur. Sur route sèche, calculer la distance d’arrêt du minibus, en m.",
            "nature": "nombre",
            "reponses": ["72"],
            "acceptees": ["72"],
            "refusees": ["48", "24", "26"],
            "placeholder": "distance en m",
            "explication": r"""1. **La distance de réaction** : $d_R = v \times t_R = 24 \times 1 = 24$ m (figure).
2. **La distance de freinage** : $d_F = \dfrac{24^2}{12} = \dfrac{576}{12} = 48$ m.
3. **La distance d’arrêt** : $d_A = d_R + d_F = 24 + 48 = 72$ m.

::: resultat
Sur route sèche, la distance d’arrêt du minibus vaut $72$ m.
:::

::: attention Erreur fréquente
Oublier la distance de réaction (répondre $48$ m) : pendant la seconde de réaction, le minibus roule encore à $24$ m/s.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "S’arrêter à temps",
            "partie": _ARRET,
            "enonce": r"Route sèche, chauffeur attentif. Cocher les affirmations justes.",
            "choix": [
                r"Le minibus s’arrête $3$ m avant le tracteur.",
                r"Pendant la seconde de réaction, il parcourt $24$ m sans ralentir.",
                r"S’il roulait à $12$ m/s, sa distance de freinage serait de $24$ m, la moitié de $48$ m.",
                r"S’il roulait à $12$ m/s, sa distance d’arrêt serait de $24$ m.",
                r"La distance de freinage ne dépend que de la vitesse, pas de l’état de la route.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Comparer au tracteur** : $d_A = 72$ m, moins que $75$ m : le minibus s’arrête $75 - 72 = 3$ m avant ; pendant la réaction, il parcourt $24$ m à pleine vitesse (figure).
2. **À $12$ m/s** : $d_R = 12$ m et $d_F = \dfrac{12^2}{12} = 12$ m, quatre fois moins que $48$ m (et non la moitié) ; $d_A = 12 + 12 = 24$ m.
3. **L’état de la route** : sur route mouillée, $d_F$ passe de $\dfrac{v^2}{12}$ à $\dfrac{v^2}{8}$ : elle dépend aussi de la route.

::: resultat
Vraies : le minibus s’arrête $3$ m avant le tracteur ; il parcourt $24$ m sans ralentir pendant la réaction ; à $12$ m/s, sa distance d’arrêt serait de $24$ m.
:::

::: attention Erreur fréquente
Croire que la distance de freinage est proportionnelle à la vitesse : comme l’énergie cinétique, elle est proportionnelle au carré de la vitesse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La pluie et le téléphone",
            "partie": _FACT,
            "enonce": r"Un autre jour, sous la pluie, le chauffeur roule à $24$ m/s en lisant un message sur son téléphone : son temps de réaction passe à $2$ s. Calculer sa distance d’arrêt sur route mouillée, en m.",
            "nature": "nombre",
            "reponses": ["120"],
            "acceptees": ["120"],
            "refusees": ["96", "72", "48"],
            "placeholder": "distance en m",
            "explication": r"""1. **La réaction** : avec le téléphone, $t_R = 2$ s, donc $d_R = 24 \times 2 = 48$ m (figure).
2. **Le freinage** : sur route mouillée, $d_F = \dfrac{24^2}{8} = \dfrac{576}{8} = 72$ m.
3. **La distance d’arrêt** : $d_A = 48 + 72 = 120$ m, bien plus que les $75$ m qui le séparent du tracteur : le choc serait inévitable.

::: resultat
Sous la pluie, en téléphonant, la distance d’arrêt vaut $120$ m.
:::

::: attention Erreur fréquente
Ne tenir compte que de la pluie ou que du téléphone (on trouve $96$ m) : les deux effets s’additionnent, l’un allonge la réaction, l’autre le freinage.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une vitesse sûre sous la pluie",
            "partie": _FACT,
            "enonce": r"Sous la pluie, avec un chauffeur attentif ($t_R = 1$ s), quelle est la plus grande de ces vitesses qui permet au minibus de s’arrêter avant le tracteur, situé à $75$ m ?",
            "choix": [
                r"$20$ m/s",
                r"$22$ m/s",
                r"$24$ m/s",
                r"$18$ m/s",
            ],
            "bonne": 0,
            "explication": r"""1. **La méthode** : pour chaque vitesse, $d_A = v \times 1 + \dfrac{v^2}{8}$, à comparer à $75$ m (figure).
2. **Calculer** : $18$ m/s → $58{,}5$ m ; $20$ m/s → $70$ m ; $22$ m/s → $82{,}5$ m ; $24$ m/s → $96$ m.
3. **Conclure** : $20$ m/s est la plus grande vitesse qui donne moins de $75$ m ; $18$ m/s convient aussi, mais elle est plus petite.

::: resultat
$20$ m/s (soit $72$ km/h) : la distance d’arrêt vaut $70$ m, moins que $75$ m.
:::

::: attention Erreur fréquente
Garder la vitesse adaptée à la route sèche : sous la pluie, la distance de freinage augmente, il faut ralentir pour garder la même marge.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
