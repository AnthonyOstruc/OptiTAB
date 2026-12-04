# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Émission et perception d’un son » (physique-chimie Seconde, notion 511).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à IV du cours (cours_513.txt) ; quiz _P[0:2], _P[2:3], _P[3:4].
Données différentes du cours, des exercices et de la fiche : djembé et grains de sable ; 1 km en 3 s ; écho dans une
grotte (0,30 s → 51 m) ; harpe, flûte de Pan, xylophone, moustique ; rail en acier (850 m, 5 100 m/s) ; harmonica ;
125 Hz → 8,0 ms ; 0,2 ms/div, 4 périodes sur 8,0 div (2 500 Hz) ; tuba (5 ms/div, 3 périodes sur 7,2 div, 83 Hz) ;
sons A et B (0,25 ms/div, 1 250 Hz et 800 Hz) ; éolienne (12 Hz) ; aspirateurs (72 → 75 dB) ; volcan 3 Hz, piano
27,5 Hz et 4 186 Hz, dauphin 120 kHz ; clarinette et diapason (2 ms/div, 196 Hz et 294 Hz).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_511", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 511,
    "titre": "Émission et perception d’un son",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : émission et propagation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sable sur le djembé",
        "partie": _P[0],
        "enonce": r"On frappe la peau tendue d'un djembé sur laquelle on a posé quelques grains de sable : les grains sautillent pendant que le son retentit (figure). Qu'en déduit-on ?",
        "figure": "a1_enonce",
        "choix": [
            "la peau vibre : c'est elle qui émet le son",
            "le sable produit le son en retombant",
            "le son est fait de matière qui soulève le sable",
            "la peau reste immobile ; seul l'air du djembé vibre",
        ],
        "bonne": 0,
        "explication": r"""1. **Observer** : les grains sautillent : la peau sur laquelle ils sont posés monte et descend très vite ; elle vibre (figure).
2. **La source du son** : un son est toujours émis par un objet qui vibre ; ici, la peau frappée.
3. **Vers l'air** : en vibrant, la peau comprime puis dilate l'air voisin ; cette perturbation se propage jusqu'à l'oreille.

::: resultat
La peau vibre : c'est elle qui émet le son.
:::

::: attention Erreur fréquente
Croire que le sable ou l'air « fabrique » le son : le sable ne fait que révéler la vibration ; quand la peau cesse de vibrer, le son s'arrête.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un kilomètre en trois secondes",
        "partie": _P[1],
        "enonce": r"Dans l'air, le son se propage à environ $340$ m/s. Il lui faut donc environ $3$ s pour parcourir $1$ km.",
        "reponse": True,
        "explication": r"""1. **La formule** : la durée de propagation est $\Delta t = \dfrac{d}{v}$, avec $d$ en m et $v$ en m/s (figure).
2. **Calculer** : $\Delta t = \dfrac{1\,000}{340} \approx 2{,}9$ s, soit environ $3$ s.
3. **Conclure** : en $1$ s, le son parcourt $340$ m ; il lui faut un peu moins de $3$ s pour $1\,000$ m. L'affirmation est vraie.

::: resultat
Vrai : $\Delta t = \dfrac{1\,000}{340} \approx 2{,}9$ s, soit environ $3$ s.
:::

::: attention Erreur fréquente
Oublier de convertir $1$ km en $1\,000$ m : $\dfrac{1}{340}$ donnerait une durée mille fois trop petite.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un écho dans une grotte",
        "partie": _P[1],
        "enonce": r"Dans une grotte, une spéléologue crie face à une paroi rocheuse ; elle entend l'écho $0{,}30$ s après son cri (figure). Le son se propage à $340$ m/s. Calculer la distance entre la spéléologue et la paroi, en m.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["51"],
        "acceptees": ["51", "51,0"],
        "refusees": ["102", "1133", "567"],
        "tolerance": 1,
        "unite": "m",
        "placeholder": "distance",
        "explication": r"""1. **Le trajet** : l'écho est le son réfléchi par la paroi : il fait l'aller puis le retour, soit $2d$ en $0{,}30$ s (figure).
2. **La distance parcourue** : $2d = v \times \Delta t = 340 \times 0{,}30 = 102$ m.
3. **La distance à la paroi** : $d = \dfrac{102}{2} = 51$ m.

::: resultat
$d = 51$ m.
:::

::: attention Erreur fréquente
Répondre $102$ m : c'est la distance totale, aller et retour ; pour un écho, on divise toujours par $2$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ce qui vibre",
        "partie": _P[0],
        "enonce": r"Associer chaque source sonore à ce qui vibre pour produire le son.",
        "gauche": [
            "une harpe",
            "une flûte de Pan",
            "un xylophone",
            "un moustique en vol",
        ],
        "droite": [
            "des cordes pincées",
            "l'air contenu dans des tubes",
            "des lames frappées",
            "des ailes qui battent très vite",
        ],
        "explication": r"""1. **Le principe** : tout son est émis par un objet qui vibre ; il faut chercher la partie mise en mouvement (figure).
2. **Les instruments** : la harpe fait vibrer des cordes pincées, le xylophone des lames frappées ; dans la flûte de Pan, c'est l'air des tubes qui vibre quand on souffle sur leur bord.
3. **Le moustique** : ses ailes battent plusieurs centaines de fois par seconde ; elles font vibrer l'air : c'est le bourdonnement.

::: resultat
Harpe : cordes pincées ; flûte de Pan : air des tubes ; xylophone : lames frappées ; moustique : ailes qui battent.
:::

::: attention Erreur fréquente
Croire que, dans une flûte, c'est le tube qui vibre : c'est la colonne d'air qu'il contient ; la longueur du tube fixe la hauteur de la note.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'oreille contre le rail",
        "partie": _P[1],
        "enonce": r"Une promeneuse colle son oreille contre un rail en acier. À $850$ m de là, un ouvrier frappe ce rail avec un marteau (figure). Le son se propage à $340$ m/s dans l'air et à environ $5\,100$ m/s dans l'acier du rail. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "La promeneuse entend deux coups : le premier par le rail, le second par l'air.",
            r"Par l'air, le son met $2{,}5$ s pour lui parvenir.",
            r"Par le rail, le son met environ $6$ s, car l'acier est un milieu plus dense que l'air.",
            r"Les deux coups sont séparés d'environ $2{,}3$ s.",
            "Sans air autour du rail, le son ne pourrait plus passer par le rail.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Par l'air** : $\Delta t_{\text{air}} = \dfrac{850}{340} = 2{,}5$ s (vrai) (figure).
2. **Par le rail** : $\Delta t_{\text{rail}} = \dfrac{850}{5\,100} \approx 0{,}17$ s, et non $6$ s (faux) ; le son arrive d'abord par le rail, puis par l'air : deux coups (vrai), séparés de $2{,}5 - 0{,}17 \approx 2{,}3$ s (vrai).
3. **Le milieu** : le rail est un solide, donc un milieu matériel : le son s'y propage même sans air autour (faux).

::: resultat
Vraies : la promeneuse entend deux coups, d'abord par le rail puis par l'air ; par l'air, le son met $2{,}5$ s ; les deux coups sont séparés d'environ $2{,}3$ s.
:::

::: attention Erreur fréquente
Penser que le son est ralenti dans les solides : il s'y propage beaucoup plus vite que dans l'air ; c'est pourquoi on l'entend d'abord par le rail.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : signaux sonores périodiques
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un signal périodique",
        "partie": _P[2],
        "enonce": r"Un microphone enregistre une note tenue d'harmonica (figure). Ce signal est périodique car :",
        "figure": "b1_enonce",
        "choix": [
            "il se reproduit identique à lui-même à intervalles de temps égaux",
            "il a la forme d'une sinusoïde",
            "son amplitude diminue au cours du temps",
            "il est enregistré par un microphone",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : un signal est périodique s'il se reproduit identique à lui-même à intervalles de temps égaux (figure).
2. **Le motif** : sur l'oscillogramme, le même motif revient régulièrement ; sa durée est la période $T$.
3. **La forme** : ce motif n'est pas une sinusoïde ; un signal périodique peut avoir une forme quelconque.

::: resultat
Il se reproduit identique à lui-même à intervalles de temps égaux.
:::

::: attention Erreur fréquente
Croire qu'un signal périodique est forcément sinusoïdal : seul un son pur, celui d'un diapason par exemple, l'est ; la plupart des sons périodiques ont une forme plus complexe.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "De la fréquence à la période",
        "partie": _P[2],
        "enonce": r"Un son de fréquence $125$ Hz a une période de $8{,}0$ ms.",
        "reponse": True,
        "explication": r"""1. **La relation** : $T = \dfrac{1}{f}$, avec $f$ en Hz et $T$ en s (figure).
2. **Calculer** : $T = \dfrac{1}{125} = 0{,}008$ s.
3. **Convertir** : $0{,}008$ s $= 8{,}0$ ms. L'affirmation est vraie.

::: resultat
Vrai : $T = \dfrac{1}{125} = 0{,}008$ s $= 8{,}0$ ms.
:::

::: attention Erreur fréquente
Écrire $T = 125$ ou multiplier au lieu de diviser : la période est l'inverse de la fréquence ; le facteur $1\,000$ ne sert qu'à passer des secondes aux millisecondes.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un oscillogramme",
        "partie": _P[2],
        "enonce": r"Sur l'oscillogramme d'un son (figure), la base de temps vaut $0{,}2$ ms par division ; $4$ périodes occupent $8{,}0$ divisions. Calculer la fréquence de ce son, en Hz.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["2500"],
        "acceptees": ["2500", "2,5×10^3", "2,50×10^3"],
        "refusees": ["625", "0,4", "1250"],
        "tolerance": 20,
        "unite": "Hz",
        "placeholder": "fréquence",
        "explication": r"""1. **La durée de $4$ périodes** : $4T = 8{,}0 \times 0{,}2 = 1{,}6$ ms (figure).
2. **La période** : $T = \dfrac{1{,}6}{4} = 0{,}40$ ms $= 4{,}0 \times 10^{-4}$ s.
3. **La fréquence** : $f = \dfrac{1}{T} = \dfrac{1}{4{,}0 \times 10^{-4}} = 2\,500$ Hz.

::: resultat
$f = 2\,500$ Hz.
:::

::: attention Erreur fréquente
Calculer $\dfrac{1}{1{,}6 \times 10^{-3}} = 625$ Hz : $1{,}6$ ms est la durée de $4$ périodes, pas d'une seule ; il faut d'abord diviser par $4$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer une fréquence",
        "partie": _P[2],
        "enonce": r"Pour déterminer la fréquence d'une note de tuba à partir de son oscillogramme (figure), remettre les étapes dans l'ordre.",
        "figure": "b4_enonce",
        "etapes": [
            "Repérer un motif qui se répète identique à lui-même.",
            "Compter les divisions occupées par plusieurs périodes successives.",
            "Multiplier ce nombre de divisions par la base de temps : on obtient leur durée.",
            "Diviser cette durée par le nombre de périodes : on obtient la période T.",
            "Convertir T en secondes, puis calculer la fréquence, inverse de la période.",
        ],
        "explication": r"""1. **Mesurer plusieurs périodes** : on repère le motif, puis on compte les divisions de $3$ périodes : $7{,}2$ divisions (figure).
2. **La durée, puis la période** : $3T = 7{,}2 \times 5 = 36$ ms, donc $T = \dfrac{36}{3} = 12$ ms $= 0{,}012$ s.
3. **La fréquence** : $f = \dfrac{1}{T} = \dfrac{1}{0{,}012} \approx 83$ Hz.

::: resultat
Motif → divisions de plusieurs périodes → durée (× base de temps) → période (÷ nombre de périodes) → $f = \dfrac{1}{T}$, avec $T$ en secondes.
:::

::: attention Erreur fréquente
Diviser le nombre de divisions par la base de temps : la base de temps est une durée par division ; nombre de divisions × base de temps = durée.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux sons comparés",
        "partie": _P[2],
        "enonce": r"Deux sons A et B sont enregistrés avec la même base de temps, $0{,}25$ ms par division (figure). Pour A, $2$ périodes occupent $6{,}4$ divisions ; pour B, $1$ période occupe $5{,}0$ divisions. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"La période de A vaut $0{,}80$ ms.",
            r"La fréquence de B vaut $800$ Hz.",
            "La fréquence de A est plus petite que celle de B.",
            r"En $10$ ms, le signal A effectue $12{,}5$ périodes.",
            "B ayant la plus grande amplitude, il a aussi la plus grande fréquence.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **A** : $2T_A = 6{,}4 \times 0{,}25 = 1{,}6$ ms, donc $T_A = 0{,}80$ ms (vrai) et $f_A = \dfrac{1}{0{,}80 \times 10^{-3}} = 1\,250$ Hz (figure).
2. **B** : $T_B = 5{,}0 \times 0{,}25 = 1{,}25$ ms, donc $f_B = \dfrac{1}{1{,}25 \times 10^{-3}} = 800$ Hz (vrai) ; $1\,250 > 800$ : c'est A qui a la plus grande fréquence (faux).
3. **Compter et comparer** : en $10$ ms, A effectue $\dfrac{10}{0{,}80} = 12{,}5$ périodes (vrai) ; l'amplitude, lue verticalement, ne renseigne pas sur la fréquence, lue horizontalement (faux).

::: resultat
Vraies : la période de A vaut $0{,}80$ ms ; la fréquence de B vaut $800$ Hz ; en $10$ ms, A effectue $12{,}5$ périodes.
:::

::: attention Erreur fréquente
Croire que la période la plus longue donne la fréquence la plus grande : $f = \dfrac{1}{T}$ ; plus la période est longue, plus la fréquence est petite.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : perception d'un son
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Grave ou aigu",
        "partie": _P[3],
        "enonce": r"Un son est d'autant plus aigu que :",
        "choix": [
            "sa fréquence est grande",
            "son amplitude est grande",
            "sa période est longue",
            "son niveau d'intensité sonore est élevé",
        ],
        "bonne": 0,
        "explication": r"""1. **La hauteur** : la hauteur d'un son, grave ou aigu, est liée à sa fréquence (figure).
2. **Le sens** : plus la fréquence est grande, plus le son est aigu ; une grande fréquence correspond à une période courte.
3. **Ne pas confondre** : l'amplitude et le niveau en décibels indiquent si le son est fort ou faible, pas s'il est aigu.

::: resultat
Sa fréquence est grande.
:::

::: attention Erreur fréquente
Confondre aigu et fort : un son peut être aigu et faible, comme celui d'un moustique, ou grave et fort, comme celui d'une corne de brume.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le son d'une éolienne",
        "partie": _P[3],
        "enonce": r"Une éolienne émet, entre autres, un son de fréquence $12$ Hz. Ce son est un ultrason.",
        "reponse": False,
        "explication": r"""1. **Les domaines** : l'oreille humaine perçoit les sons de $20$ Hz à $20$ kHz ; en dessous, ce sont des infrasons ; au-dessus, des ultrasons (figure).
2. **Situer** : $12$ Hz $< 20$ Hz : ce son est dans le domaine des infrasons.
3. **Conclure** : c'est un infrason, inaudible pour l'être humain, et non un ultrason. L'affirmation est fausse.

::: resultat
Faux : $12$ Hz $< 20$ Hz : c'est un infrason.
:::

::: attention Erreur fréquente
Associer « inaudible » à « ultrason » : un son inaudible peut être trop grave (infrason, moins de $20$ Hz) ou trop aigu (ultrason, plus de $20$ kHz).
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Deux aspirateurs",
        "partie": _P[3],
        "enonce": r"Un aspirateur produit, seul, un niveau d'intensité sonore de $72$ dB à l'endroit où l'on se trouve. Quel niveau mesure-t-on au même endroit lorsque deux aspirateurs identiques, placés côte à côte, fonctionnent ensemble ? (en dB)",
        "nature": "nombre",
        "reponses": ["75"],
        "acceptees": ["75"],
        "refusees": ["144", "74", "72"],
        "tolerance": 0.5,
        "unite": "dB",
        "placeholder": "niveau",
        "explication": r"""1. **L'intensité** : deux aspirateurs identiques envoient deux fois plus d'énergie sonore : l'intensité sonore double (figure).
2. **La règle** : quand l'intensité double, le niveau d'intensité sonore augmente d'environ $3$ dB.
3. **Calculer** : $72 + 3 = 75$ dB.

::: resultat
$L \approx 75$ dB.
:::

::: attention Erreur fréquente
Doubler le niveau ($72 \times 2 = 144$ dB) : l'échelle des décibels n'est pas proportionnelle ; doubler l'intensité n'ajoute qu'environ $3$ dB.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Domaines de fréquences",
        "partie": _P[3],
        "enonce": r"Associer chaque son à son domaine de fréquences.",
        "gauche": [
            r"$3$ Hz : grondement d'un volcan",
            r"$27{,}5$ Hz : note la plus grave d'un piano",
            r"$4\,186$ Hz : note la plus aiguë d'un piano",
            r"$120$ kHz : clic d'un dauphin",
        ],
        "droite": [
            "infrason",
            "son audible, grave",
            "son audible, aigu",
            "ultrason",
        ],
        "explication": r"""1. **Les limites** : l'oreille humaine entend de $20$ Hz à $20$ kHz, soit $20\,000$ Hz (figure).
2. **Les extrêmes** : $3$ Hz $< 20$ Hz : infrason ; $120$ kHz $> 20$ kHz : ultrason.
3. **Les notes du piano** : $27{,}5$ Hz et $4\,186$ Hz sont comprises entre $20$ Hz et $20$ kHz : elles sont audibles ; la plus petite fréquence donne la note grave, la plus grande la note aiguë.

::: resultat
Volcan : infrason ; $27{,}5$ Hz : audible, grave ; $4\,186$ Hz : audible, aigu ; dauphin : ultrason.
:::

::: attention Erreur fréquente
Oublier de convertir les kilohertz : $120$ kHz $= 120\,000$ Hz, bien au-dessus de $20\,000$ Hz.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Hauteur, timbre et force",
        "partie": _P[3],
        "enonce": r"Une clarinette (A) et un diapason (B) jouent la même note ; une clarinette (C) joue une autre note. Les trois sons sont enregistrés dans les mêmes conditions, avec $2$ ms par division (figure) : pour A et B, $2$ périodes occupent $5{,}1$ divisions ; pour C, $3$ périodes occupent $5{,}1$ divisions. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            "A et B ont la même hauteur.",
            "A et B ont le même timbre.",
            "C est plus aigu que A.",
            "C a une période plus longue que A.",
            "B, d'amplitude plus petite, est perçu moins fort que A.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La hauteur** : A et B ont la même période, $T = \dfrac{5{,}1 \times 2}{2} = 5{,}1$ ms, donc la même fréquence, environ $196$ Hz : même hauteur (vrai) (figure).
2. **Le son C** : $T_C = \dfrac{5{,}1 \times 2}{3} = 3{,}4$ ms, plus courte que celle de A (faux) ; $f_C \approx 294$ Hz $> 196$ Hz : C est plus aigu (vrai).
3. **Timbre et force** : A et B n'ont pas la même forme de signal : leurs timbres diffèrent (faux) ; l'amplitude de B est plus petite : il est perçu moins fort (vrai).

::: resultat
Vraies : A et B ont la même hauteur ; C est plus aigu que A ; B est perçu moins fort que A.
:::

::: attention Erreur fréquente
Croire que deux sons de même hauteur sont identiques : la hauteur ne dépend que de la fréquence ; c'est la forme du signal, le timbre, qui permet de distinguer les instruments.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Émission et propagation d’un son",
        "intro": "Reconnaître ce qui vibre, expliquer la propagation et calculer une distance ou une durée.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les signaux sonores périodiques",
        "intro": "Lire un oscillogramme, mesurer une période et calculer une fréquence.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La perception d’un son",
        "intro": "Relier hauteur, timbre et force au signal, situer les domaines de fréquences et utiliser les décibels.",
        "duree": 7,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
