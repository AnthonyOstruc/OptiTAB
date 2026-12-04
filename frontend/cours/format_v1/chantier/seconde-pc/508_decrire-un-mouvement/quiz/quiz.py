# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décrire un mouvement » (physique-chimie Seconde, notion 508).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à V du cours (cours_510.txt) ; quiz _P[0:2], _P[1:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche : drone de livraison (50 cm, 4,0 km) ; télécabine ;
kayak (2,5 m/s sur l'eau, courant 1,5 m/s) ; satellite météo, comète de Halley, cycliste, ferry ; Terre, toupie,
camion, plongeur, paquebot ; aiguille des secondes ; Station spatiale ; trottinette (0,25 s, 1 cm pour 2,0 m,
0,8 cm) ; guépard (0,080 s, 1 cm pour 1,6 m, 1,5 cm) ; skieur (écarts 0,6 / 1,0 / 1,4 / 1,8 cm) ; service au
tennis (50 m/s) ; pale d'éolienne ; semi-marathon (21,1 km en 1 h 15 min) ; vélo électrique en Python (0,30 s).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_508", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 508,
    "titre": "Décrire un mouvement",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : système, modèle du point, référentiel
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un drone de livraison",
        "partie": _P[0],
        "enonce": r"Un drone de livraison de $50$ cm d'envergure parcourt $4{,}0$ km entre l'entrepôt et son client. Pour décrire ce trajet, on modélise le drone par un point. Quelle information perd-on ?",
        "figure": "a1_enonce",
        "choix": [
            "l'orientation du drone et la rotation de ses hélices",
            "la position du drone à chaque instant",
            "la trajectoire du drone",
            "la durée du trajet",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer les dimensions** : $50$ cm, soit $0{,}50$ m, contre $4\,000$ m : le trajet est $8\,000$ fois plus long que le drone (figure).
2. **Ce que garde le point** : la position à chaque instant, donc la trajectoire et la durée du trajet.
3. **Ce qu'il perd** : tout ce qui concerne le drone lui-même, son orientation et la rotation de ses hélices.

::: resultat
On perd l'orientation du drone et la rotation de ses hélices.
:::

::: attention Erreur fréquente
Croire que le modèle du point fait perdre la trajectoire : c'est précisément la trajectoire de ce point que l'on étudie.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dans une télécabine",
        "partie": _P[1],
        "enonce": r"Une passagère reste assise dans une télécabine qui monte vers le sommet. Elle est en mouvement dans le référentiel de la cabine.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Par rapport à la cabine** : la passagère reste assise à la même place ; sa position dans la cabine ne change pas (figure).
2. **Par rapport au sol** : la cabine monte le long du câble et emporte la passagère : elle est en mouvement dans le référentiel terrestre.
3. **Conclure** : dans le référentiel de la cabine, la passagère est immobile ; l'affirmation est fausse.

::: resultat
Faux : la passagère est immobile dans le référentiel de la cabine ; elle n'est en mouvement que dans le référentiel terrestre.
:::

::: attention Erreur fréquente
Répondre « en mouvement » parce que la cabine monte, sans regarder le référentiel imposé par la question : immobile ou en mouvement n'a de sens que par rapport à un référentiel précis.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un kayak sur la rivière",
        "partie": _P[1],
        "enonce": r"Un kayakiste descend une rivière. Il avance à $2{,}5$ m/s par rapport à l'eau, et l'eau s'écoule à $1{,}5$ m/s par rapport à la berge, dans le même sens. Quelle est sa vitesse par rapport à la berge, en m/s ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["4,0"],
        "acceptees": ["4,0", "4"],
        "refusees": ["1,0", "2,5", "1,5"],
        "tolerance": 0.05,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **Les deux référentiels** : $2{,}5$ m/s dans le référentiel de l'eau ; l'eau avance elle-même à $1{,}5$ m/s dans le référentiel de la berge (figure).
2. **Additionner** : chaque seconde, le kayak avance de $2{,}5$ m par rapport à l'eau, et l'eau de $1{,}5$ m par rapport à la berge, dans le même sens : $2{,}5 + 1{,}5 = 4{,}0$ m chaque seconde.
3. **Conclure** : $v = 4{,}0$ m/s dans le référentiel de la berge.

::: resultat
$v = 4{,}0$ m/s par rapport à la berge.
:::

::: attention Erreur fréquente
Soustraire les deux vitesses : $1{,}0$ m/s serait la vitesse d'un kayakiste qui remonte le courant ; ici, le courant l'aide, les vitesses s'ajoutent.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le bon référentiel",
        "partie": _P[1],
        "enonce": r"Associer chaque mouvement au référentiel le plus adapté pour le décrire simplement.",
        "gauche": [
            "Un satellite météo qui fait le tour de la Terre.",
            "La comète de Halley dans son voyage autour du Soleil.",
            "Un cycliste qui monte un col de montagne.",
            "Un passager qui marche sur le pont d'un ferry.",
        ],
        "droite": [
            "référentiel géocentrique",
            "référentiel héliocentrique",
            "référentiel terrestre",
            "référentiel du ferry",
        ],
        "explication": r"""1. **Autour d'un astre** : le satellite tourne autour de la Terre : référentiel géocentrique ; la comète tourne autour du Soleil : référentiel héliocentrique (figure).
2. **À la surface de la Terre** : le cycliste se déplace sur la route : référentiel terrestre.
3. **Sur un véhicule** : le passager marche sur le pont : son mouvement est simple dans le référentiel du ferry.

::: resultat
Satellite → géocentrique ; comète → héliocentrique ; cycliste → terrestre ; passager → référentiel du ferry.
:::

::: attention Erreur fréquente
Choisir le référentiel terrestre pour le satellite : la Terre tourne sur elle-même, et le mouvement du satellite y paraît compliqué ; dans le référentiel géocentrique, sa trajectoire est un simple cercle.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Modéliser par un point ?",
        "partie": _P[0],
        "enonce": r"Dans quels cas peut-on modéliser le système par un point pour l'étude indiquée ? Cocher les bonnes réponses.",
        "choix": [
            r"La Terre ($12\,700$ km de diamètre) dans son trajet d'environ $940$ millions de km autour du Soleil.",
            "Une toupie dont on veut décrire la rotation sur elle-même.",
            r"Un camion de $16$ m sur le trajet Lille–Marseille, d'environ $1\,000$ km.",
            "Un plongeur dont on veut décrire le saut périlleux.",
            r"Un paquebot de $300$ m qui traverse la Méditerranée de Marseille à Alger, environ $750$ km.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Comparer les tailles** : la Terre est environ $74\,000$ fois plus petite que son trajet, le camion $62\,500$ fois, le paquebot $2\,500$ fois : chacun est petit devant le trajet étudié (vrai) (figure).
2. **Quand la rotation compte** : pour la toupie et le plongeur, c'est justement la rotation que l'on veut décrire ; un point ne tourne pas sur lui-même (faux).
3. **Conclure** : le modèle du point convient quand le système est petit devant sa trajectoire et que sa rotation ne nous intéresse pas.

::: resultat
Vraies : la Terre autour du Soleil ; le camion sur le trajet Lille–Marseille ; le paquebot de Marseille à Alger.
:::

::: attention Erreur fréquente
Refuser le modèle du point pour la Terre parce qu'elle est immense : ce qui compte, c'est sa taille comparée à celle de sa trajectoire, pas sa taille dans l'absolu.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : référentiel, trajectoire, chronophotographie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'aiguille des secondes",
        "partie": _P[2],
        "enonce": r"On a repéré la pointe de l'aiguille des secondes d'une horloge toutes les $5$ s (figure). Dans le référentiel de l'horloge, sa trajectoire est :",
        "figure": "b1_enonce",
        "choix": [
            "circulaire",
            "rectiligne",
            "curviligne, ni droite ni cercle",
            "impossible à décrire sans connaître sa vitesse",
        ],
        "bonne": 0,
        "explication": r"""1. **Observer** : toutes les positions sont à la même distance de l'axe de l'aiguille (figure).
2. **Nommer** : les positions sont sur un cercle centré sur l'axe : la trajectoire est circulaire.
3. **Compléter** : les écarts entre positions successives sont égaux : le mouvement est circulaire uniforme.

::: resultat
La trajectoire est circulaire.
:::

::: attention Erreur fréquente
Répondre « curviligne » pour toute trajectoire courbe : ce mot est réservé aux courbes qui ne sont ni des droites ni des cercles.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dans la Station spatiale",
        "partie": _P[1],
        "enonce": r"Un astronaute flotte sans bouger au milieu de la Station spatiale internationale, qui tourne autour de la Terre. Il est immobile dans le référentiel géocentrique.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Par rapport à la station** : l'astronaute ne bouge pas : il est immobile dans le référentiel de la station (figure).
2. **Par rapport au centre de la Terre** : la station fait le tour de la Terre en $1$ h $30$ environ, à près de $28\,000$ km/h, et emporte l'astronaute avec elle.
3. **Conclure** : dans le référentiel géocentrique, l'astronaute est en mouvement ; l'affirmation est fausse.

::: resultat
Faux : l'astronaute est immobile par rapport à la station, mais en mouvement dans le référentiel géocentrique.
:::

::: attention Erreur fréquente
Juger le mouvement depuis l'intérieur de la station : ce que l'astronaute voit autour de lui décrit le référentiel de la station, pas le référentiel géocentrique.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une trottinette",
        "partie": _P[2],
        "enonce": r"Une chronophotographie d'une trottinette électrique est réalisée avec $\Delta t = 0{,}25$ s et l'échelle $1$ cm pour $2{,}0$ m. Sur le document, deux positions successives sont séparées de $0{,}8$ cm. Calculer la vitesse de la trottinette, en m/s.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["6,4"],
        "acceptees": ["6,4"],
        "refusees": ["3,2", "0,4", "1,6"],
        "tolerance": 0.05,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **Convertir avec l'échelle** : $0{,}8$ cm sur le document représentent $0{,}8 \times 2{,}0 = 1{,}6$ m en réalité (figure).
2. **Diviser par la durée** : $v = \dfrac{1{,}6}{0{,}25} = 6{,}4$ m/s.
3. **Contrôler** : $6{,}4 \times 3{,}6 \approx 23$ km/h, une vitesse normale pour une trottinette électrique.

::: resultat
$v = 6{,}4$ m/s.
:::

::: attention Erreur fréquente
Oublier l'échelle et diviser directement l'écart mesuré : $\dfrac{0{,}8}{0{,}25} = 3{,}2$ ; la distance doit d'abord être convertie en mètres réels.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La vitesse d'un guépard",
        "partie": _P[2],
        "enonce": r"Sur la chronophotographie d'un guépard qui court en ligne droite ($\Delta t = 0{,}080$ s ; $1$ cm pour $1{,}6$ m), on veut calculer sa vitesse. Remettre les étapes du calcul dans l'ordre.",
        "figure": "b4_enonce",
        "etapes": [
            r"Mesurer l'écart $\mathrm{M_{2}M_{3}} = 1{,}5$ cm sur le document.",
            r"Convertir avec l'échelle : $1{,}5 \times 1{,}6 = 2{,}4$ m.",
            r"Diviser par la durée : $v = \dfrac{2{,}4}{0{,}080} = 30$ m/s.",
            r"Convertir en km/h : $30 \times 3{,}6 = 108$ km/h.",
            r"Comparer à l'ordre de grandeur : un guépard dépasse $100$ km/h en pointe.",
        ],
        "explication": r"""1. **Mesurer puis convertir** : l'écart lu sur le document, $1{,}5$ cm, devient $2{,}4$ m avec l'échelle (figure).
2. **Calculer** : la distance réelle divisée par $\Delta t$ donne $30$ m/s, puis $108$ km/h en multipliant par $3{,}6$.
3. **Contrôler** : la comparaison avec un ordre de grandeur connu vient en dernier ; chaque étape utilise le résultat de la précédente.

::: resultat
Mesurer l'écart, convertir avec l'échelle, diviser par $\Delta t$, convertir en km/h, comparer à l'ordre de grandeur.
:::

::: attention Erreur fréquente
Diviser l'écart mesuré en centimètres par $\Delta t$ avant de le convertir : on obtiendrait des « centimètres du document par seconde », qui ne sont pas une vitesse réelle.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un skieur qui s'élance",
        "partie": _P[2],
        "enonce": r"Un skieur s'élance sur une piste droite. Sur sa chronophotographie, les écarts entre positions successives valent $0{,}6$ cm, $1{,}0$ cm, $1{,}4$ cm puis $1{,}8$ cm (figure). Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "Le mouvement du skieur est rectiligne.",
            "Le mouvement du skieur est uniforme.",
            "La vitesse du skieur augmente au cours de la descente.",
            r"La vitesse moyenne entre $\mathrm{M_3}$ et $\mathrm{M_4}$ est trois fois plus grande qu'entre $\mathrm{M_0}$ et $\mathrm{M_1}$.",
            "Dans le référentiel du skieur, le skieur se déplace à grande vitesse.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La trajectoire** : les positions sont alignées sur la pente : le mouvement est rectiligne (vrai) (figure).
2. **Les écarts** : ils augmentent, pendant des durées égales : le mouvement est accéléré, pas uniforme (faux), la vitesse augmente (vrai) ; $\dfrac{1{,}8}{0{,}6} = 3$ : la vitesse moyenne entre $\mathrm{M_3}$ et $\mathrm{M_4}$ est trois fois plus grande (vrai).
3. **Le référentiel du skieur** : par rapport à lui-même, le skieur ne bouge pas (faux).

::: resultat
Vraies : le mouvement est rectiligne ; la vitesse augmente ; elle est trois fois plus grande entre $\mathrm{M_3}$ et $\mathrm{M_4}$ qu'entre $\mathrm{M_0}$ et $\mathrm{M_1}$.
:::

::: attention Erreur fréquente
Conclure « uniforme » parce que la trajectoire est une droite : rectiligne décrit la forme de la trajectoire, uniforme décrit la vitesse ; ici, les écarts croissants montrent une vitesse qui augmente.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : vitesse, vecteur vitesse, Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un service au tennis",
        "partie": _P[3],
        "enonce": r"Une balle de tennis servie part à $50$ m/s. Sa vitesse en km/h vaut :",
        "choix": [
            r"$180$ km/h",
            r"$14$ km/h",
            r"$50$ km/h",
            r"$18$ km/h",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : $1$ m/s $= 3{,}6$ km/h ; pour passer des m/s aux km/h, on multiplie par $3{,}6$ (figure).
2. **Calculer** : $50 \times 3{,}6 = 180$ km/h.
3. **Contrôler** : le nombre exprimé en km/h est toujours plus grand que celui exprimé en m/s ; $180$ km/h est bien l'ordre de grandeur d'un service puissant.

::: resultat
$180$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ : $\dfrac{50}{3{,}6} \approx 14$ km/h, l'allure d'un cycliste tranquille ; on multiplie pour passer des m/s aux km/h.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pale d'une éolienne",
        "partie": _P[3],
        "enonce": r"L'extrémité d'une pale d'éolienne tourne régulièrement, à vitesse constante. Son vecteur vitesse est donc constant.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **La norme** : la vitesse est constante : la longueur du vecteur vitesse reste la même (figure).
2. **La direction** : le vecteur vitesse est tangent au cercle décrit par l'extrémité de la pale ; sa direction change à chaque instant.
3. **Conclure** : un vecteur constant garde sa direction, son sens et sa norme ; ici la direction change : le vecteur vitesse n'est pas constant.

::: resultat
Faux : la norme du vecteur vitesse est constante, mais sa direction change sans cesse ; le vecteur vitesse n'est pas constant.
:::

::: attention Erreur fréquente
Confondre vitesse constante et vecteur vitesse constant : le vecteur vitesse n'est constant que dans un mouvement rectiligne uniforme.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un semi-marathon",
        "partie": _P[3],
        "enonce": r"Une coureuse boucle un semi-marathon de $21{,}1$ km en $1$ h $15$ min. Calculer sa vitesse moyenne, en m/s, arrondie au dixième.",
        "nature": "nombre",
        "reponses": ["4,7"],
        "acceptees": ["4,7", "4,69"],
        "refusees": ["16,9", "0,28", "5,1"],
        "tolerance": 0.05,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **Convertir** : $d = 21{,}1$ km $= 21\,100$ m ; $\Delta t = 1$ h $15$ min $= 75$ min $= 75 \times 60 = 4\,500$ s (figure).
2. **Calculer** : $v = \dfrac{d}{\Delta t} = \dfrac{21\,100}{4\,500} \approx 4{,}7$ m/s.
3. **Contrôler** : $4{,}7 \times 3{,}6 \approx 17$ km/h, l'allure d'une très bonne coureuse.

::: resultat
$v \approx 4{,}7$ m/s.
:::

::: attention Erreur fréquente
Écrire $1$ h $15$ min $= 1{,}15$ h : $15$ min font un quart d'heure, soit $1{,}25$ h ; le plus sûr est de tout convertir en secondes.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Vecteurs vitesse et mouvements",
        "partie": _P[3],
        "enonce": r"On suit le vecteur vitesse d'un système au cours du temps. Associer chaque description au mouvement correspondant.",
        "gauche": [
            "Il garde la même direction, le même sens et la même longueur.",
            "Il garde sa direction et son sens ; sa longueur augmente.",
            "Il garde sa direction et son sens ; sa longueur diminue.",
            "Sa longueur reste la même ; sa direction tourne régulièrement.",
        ],
        "droite": [
            "rectiligne uniforme",
            "rectiligne accéléré",
            "rectiligne ralenti",
            "circulaire uniforme",
        ],
        "explication": r"""1. **La direction** : si elle ne change pas, le système avance en ligne droite : mouvement rectiligne ; si elle tourne régulièrement, avec une longueur constante, le mouvement est circulaire uniforme (figure).
2. **La longueur** : elle représente la vitesse ; constante, le mouvement est uniforme ; croissante, il est accéléré ; décroissante, il est ralenti.
3. **Conclure** : la direction renseigne sur la trajectoire, la longueur sur la vitesse.

::: resultat
Vecteur constant → rectiligne uniforme ; longueur qui augmente → rectiligne accéléré ; longueur qui diminue → rectiligne ralenti ; direction qui tourne → circulaire uniforme.
:::

::: attention Erreur fréquente
Associer « circulaire uniforme » à un vecteur vitesse constant : sa longueur est constante, mais sa direction tourne ; le vecteur lui-même n'est pas constant.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un vélo électrique en Python",
        "partie": _P[4],
        "enonce": r"""Un vélo électrique démarre en ligne droite. Ses positions $x$, en mètres, ont été relevées toutes les $0{,}30$ s (figure). Le programme suivant calcule sa vitesse sur chaque intervalle, en m/s.

```python
dt = 0.30
x = [0, 0.6, 1.5, 2.7, 4.2]
for i in range(len(x) - 1):
    v = (x[i+1] - x[i]) / dt
    print(round(v, 1))
```

Cocher les affirmations vraies.""",
        "figure": "c5_enonce",
        "choix": [
            "La première valeur affichée est `0.6`.",
            "Le programme affiche quatre valeurs.",
            "Le mouvement du vélo est uniforme.",
            r"La vitesse augmente de $1{,}0$ m/s d'un intervalle au suivant.",
            "La dernière valeur affichée est `5.0`.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Les affichages** : `2.0`, `3.0`, `4.0` puis `5.0` : quatre valeurs, une par intervalle entre deux positions (vrai) ; la dernière est `5.0` (vrai) ; la première n'est pas `0.6`, qui est un écart en mètres, pas une vitesse (faux) (figure).
2. **L'évolution** : la vitesse passe de $2{,}0$ à $3{,}0$, $4{,}0$ puis $5{,}0$ m/s : elle augmente de $1{,}0$ m/s à chaque intervalle (vrai).
3. **Conclure** : la vitesse change, le mouvement n'est pas uniforme ; il est rectiligne accéléré (faux).

::: resultat
Vraies : le programme affiche quatre valeurs ; la vitesse augmente de $1{,}0$ m/s d'un intervalle au suivant ; la dernière valeur affichée est `5.0`.
:::

::: attention Erreur fréquente
Oublier la division par `dt` : l'écart `x[i+1] - x[i]` est une distance en mètres ; c'est en le divisant par la durée que l'on obtient une vitesse.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Système, modèle du point et référentiel",
        "intro": "Modéliser un système par un point, choisir un référentiel et comparer des vitesses d'un référentiel à l'autre.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Trajectoires et chronophotographies",
        "intro": "Reconnaître une trajectoire, juger un mouvement selon le référentiel et exploiter une chronophotographie.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Vitesse et vecteur vitesse",
        "intro": "Convertir une vitesse, calculer une vitesse moyenne, lire un vecteur vitesse et un programme Python.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
