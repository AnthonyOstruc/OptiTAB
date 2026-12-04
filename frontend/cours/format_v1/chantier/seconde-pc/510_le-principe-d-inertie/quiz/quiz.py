# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le principe d’inertie » (physique-chimie Seconde, notion 510).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à IV du cours (cours_512.txt) ; quiz _P[0:1], _P[1:2], _P[2:4].
Données différentes du cours, des exercices et de la fiche : ballon de rugby ; 35 N et 15 N opposées ; bouée poussée par
le vent et le courant (120 N et 50 N, 1 cm pour 40 N) ; sommes 12 N / 9 N / 11 N et 60 N ; sac de ciment de
25 kg sur une palette ; glaçon sur un plan lisse ; cycliste à 22 km/h ; montgolfière de 600 kg (frottement 360 N) ;
satellite en orbite circulaire ; trois mobiles A, B, C ; skieuse ; boule de bowling et balle de golf (Δt = 0,20 s) ;
tir au football (0,43 kg, 860 N, 0,010 s) ; train, balle lancée, grande roue, escalator ; caillou dans un puits
(Python, Δt = 0,06 s).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_510", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 510,
    "titre": "Le principe d’inertie",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : système et somme des forces
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un ballon modélisé par un point",
        "partie": _P[0],
        "enonce": r"Un ballon de rugby tourne sur lui-même pendant son vol (figure). Pour étudier sa trajectoire, on le modélise par un point. Lequel, et que perd-on ?",
        "figure": "a1_enonce",
        "choix": [
            "son centre de gravité G ; on ne décrit plus sa rotation sur lui-même",
            "son centre de gravité G ; on ne peut plus calculer sa vitesse",
            "le point frappé par le pied ; on ne décrit plus sa rotation",
            "sa pointe avant ; on ne décrit plus sa trajectoire",
        ],
        "bonne": 0,
        "explication": r"""1. **Le point choisi** : on modélise le ballon par son centre de gravité G, auquel on attribue toute sa masse (figure).
2. **Ce que l'on garde** : la trajectoire de G et sa vitesse : c'est le mouvement d'ensemble du ballon.
3. **Ce que l'on perd** : un point ne tourne pas sur lui-même : la rotation du ballon n'est plus décrite.

::: resultat
Son centre de gravité G ; on ne décrit plus sa rotation sur lui-même.
:::

::: attention Erreur fréquente
Choisir le point où le ballon a été frappé : ce point tourne avec le ballon et ne suit pas une courbe simple ; seul le centre de gravité représente le mouvement d'ensemble.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux forces opposées",
        "partie": _P[0],
        "enonce": r"Deux forces de même direction et de sens opposés, de normes $35$ N et $15$ N, s'exercent sur un même système. La norme de leur somme vaut $50$ N.",
        "reponse": False,
        "explication": r"""1. **Bout à bout** : on trace la force de $35$ N, puis on reporte celle de $15$ N à partir de son extrémité, en sens opposé (figure).
2. **La somme** : elle va du départ de la première flèche à l'extrémité de la seconde : $35 - 15 = 20$ N.
3. **Son sens** : celui de la plus grande force, la force de $35$ N. L'affirmation est fausse.

::: resultat
Faux : la somme vaut $20$ N, dans le sens de la force de $35$ N.
:::

::: attention Erreur fréquente
Additionner les normes sans regarder les sens : $35 + 15 = 50$ N n'est juste que si les deux forces ont la même direction et le même sens.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une bouée qui dérive",
        "partie": _P[0],
        "enonce": r"Une bouée, modélisée par un point G, est poussée par le vent avec une force $\vec{F}_1$ de $120$ N vers l'est, et par le courant avec une force $\vec{F}_2$ de $50$ N vers le nord (vue de dessus, figure). Calculer la norme de la somme $\vec{F}_1 + \vec{F}_2$, en N.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["130"],
        "acceptees": ["130", "130,0"],
        "refusees": ["170", "70", "109"],
        "tolerance": 1,
        "unite": "N",
        "placeholder": "norme",
        "explication": r"""1. **Construire** : avec $1$ cm pour $40$ N, $\vec{F}_1$ mesure $3{,}0$ cm et $\vec{F}_2$ $1{,}25$ cm ; on reporte $\vec{F}_2$ au bout de $\vec{F}_1$ (figure).
2. **Le triangle rectangle** : les deux forces sont perpendiculaires ; la somme est l'hypoténuse : $\sqrt{120^2 + 50^2} = \sqrt{16\,900}$.
3. **Le résultat** : $130$ N ; sa flèche mesure $\dfrac{130}{40} = 3{,}25$ cm.

::: resultat
$\|\vec{F}_1 + \vec{F}_2\| = 130$ N.
:::

::: attention Erreur fréquente
Écrire $120 + 50 = 170$ N : on additionne des vecteurs ; pour deux forces perpendiculaires, la norme de la somme se calcule avec le théorème de Pythagore.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La somme de deux forces",
        "partie": _P[0],
        "enonce": r"Associer chaque couple de forces, exercées sur un même système, à leur somme.",
        "gauche": [
            r"$12$ N et $9$ N, même direction, même sens",
            r"$12$ N et $9$ N, même direction, sens opposés",
            r"$12$ N et $12$ N, même direction, sens opposés",
            r"$11$ N et $60$ N, perpendiculaires",
        ],
        "droite": [
            r"$21$ N, dans le sens commun",
            r"$3$ N, dans le sens de la force de $12$ N",
            "le vecteur nul : elles se compensent",
            r"$61$ N",
        ],
        "explication": r"""1. **Même direction** : même sens, on additionne : $12 + 9 = 21$ N ; sens opposés, on soustrait : $12 - 9 = 3$ N, dans le sens de la plus grande (figure).
2. **Se compenser** : deux forces opposées de même norme ont une somme nulle : $\sum\vec{F} = \vec{0}$.
3. **Perpendiculaires** : $\sqrt{11^2 + 60^2} = \sqrt{3\,721} = 61$ N.

::: resultat
Même sens : $21$ N ; sens opposés : $3$ N vers la force de $12$ N ; deux fois $12$ N opposées : vecteur nul ; perpendiculaires : $61$ N.
:::

::: attention Erreur fréquente
Écrire $11 + 60 = 71$ N pour des forces perpendiculaires : la norme de la somme est toujours comprise entre la différence ($49$ N) et la somme ($71$ N) des normes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un sac de ciment posé",
        "partie": _P[0],
        "enonce": r"Un sac de ciment de $25$ kg est posé sur une palette (figure). Il subit son poids, de $245$ N, et la force exercée par la palette, verticale, vers le haut, de $245$ N. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "Ces deux forces se compensent : leur somme est le vecteur nul.",
            "Ces deux forces sont réciproques l'une de l'autre.",
            r"La norme de leur somme vaut $490$ N.",
            "Modélisé par un point, le sac est représenté par G, d'où partent les deux forces.",
            "La force réciproque de la force exercée par la palette sur le sac est la force exercée par le sac sur la palette.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Se compenser** : même direction, sens opposés, même norme : $\vec{P} + \vec{R} = \vec{0}$ (vrai) ; la norme de la somme est nulle, pas $490$ N (faux) (figure).
2. **Le modèle du point** : le sac est réduit à G, qui porte toute la masse ; les deux forces partent de G (vrai).
3. **Réciproques ?** Non : ces deux forces s'exercent sur le même système, le sac (faux) ; la réciproque de la force de la palette sur le sac est celle du sac sur la palette (vrai).

::: resultat
Vraies : les deux forces se compensent ; modélisé par un point, le sac est représenté par G, d'où partent les deux forces ; la réciproque de la force de la palette sur le sac est la force du sac sur la palette.
:::

::: attention Erreur fréquente
Confondre « se compenser » et « être réciproques » : des forces qui se compensent s'exercent sur un même système ; deux forces réciproques s'exercent sur deux systèmes différents.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : le principe d'inertie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un glaçon sur un plan lisse",
        "partie": _P[1],
        "enonce": r"Un glaçon, lancé d'une pichenette, glisse sur un plan horizontal parfaitement lisse : les frottements sont négligeables (figure). Son mouvement est :",
        "figure": "b1_enonce",
        "choix": [
            "rectiligne uniforme",
            "rectiligne ralenti, jusqu'à l'arrêt",
            "rectiligne accéléré",
            "circulaire uniforme",
        ],
        "bonne": 0,
        "explication": r"""1. **Le bilan des forces** : après la pichenette, le glaçon ne subit que son poids et l'action du plan, verticale ; sans frottements, elles se compensent (figure).
2. **Le principe d'inertie** : des forces qui se compensent donnent un système immobile ou en mouvement rectiligne uniforme.
3. **Conclure** : le glaçon, lancé, garde sa vitesse : son mouvement est rectiligne uniforme.

::: resultat
Rectiligne uniforme.
:::

::: attention Erreur fréquente
Penser que le glaçon ralentit « parce que la force de la pichenette s'épuise » : une fois lancé, plus rien ne le pousse, et il n'en a pas besoin pour avancer.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un cycliste à vitesse constante",
        "partie": _P[1],
        "enonce": r"Un cycliste roule en ligne droite à $22$ km/h constants. Les forces qui s'exercent sur lui et son vélo se compensent.",
        "reponse": True,
        "explication": r"""1. **Le mouvement** : trajectoire droite, vitesse constante : le mouvement est rectiligne uniforme (figure).
2. **Le principe d'inertie** : dans le référentiel terrestre, ce mouvement signifie que les forces se compensent.
3. **Le détail** : le poids est compensé par l'action de la route ; la force motrice, vers l'avant, est compensée par les frottements. L'affirmation est vraie.

::: resultat
Vrai : mouvement rectiligne uniforme, donc les forces se compensent.
:::

::: attention Erreur fréquente
Croire que la force motrice doit être plus grande que les frottements pour avancer : elle ne l'est que lorsque le cycliste accélère ; à vitesse constante, elles sont égales.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une montgolfière qui monte",
        "partie": _P[1],
        "enonce": r"Une montgolfière de $600$ kg (nacelle et passagers compris) monte verticalement à vitesse constante (figure). Elle subit son poids, la poussée de l'air, verticale, vers le haut, et une force de frottement de l'air de $360$ N, verticale, vers le bas. Avec $g = 9{,}8$ N/kg, calculer la norme de la poussée de l'air, en N.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["6240"],
        "acceptees": ["6240", "6,24×10^3"],
        "refusees": ["5880", "5520", "360"],
        "tolerance": 10,
        "unite": "N",
        "placeholder": "poussée",
        "explication": r"""1. **Le poids** : $P = m\,g = 600 \times 9{,}8 = 5\,880$ N, vers le bas (figure).
2. **Le principe d'inertie** : la montgolfière monte en ligne droite à vitesse constante : les forces se compensent ; vers le haut, la poussée équilibre tout ce qui est vers le bas.
3. **Calculer** : poussée $= P + f = 5\,880 + 360 = 6\,240$ N.

::: resultat
La poussée de l'air vaut $6\,240$ N.
:::

::: attention Erreur fréquente
Retrancher le frottement ($5\,880 - 360 = 5\,520$ N) : le frottement s'oppose au mouvement ; la montgolfière monte, il est donc dirigé vers le bas et s'ajoute au poids.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un satellite en orbite circulaire",
        "partie": _P[1],
        "enonce": r"Un satellite décrit autour de la Terre une orbite circulaire, à vitesse constante (figure). Remettre dans l'ordre le raisonnement qui montre que les forces qui s'exercent sur lui ne se compensent pas.",
        "figure": "b4_enonce",
        "etapes": [
            "Observer : la trajectoire est un cercle, parcouru à vitesse constante.",
            "Le mouvement n'est donc pas rectiligne uniforme, même si la vitesse est constante.",
            "Contraposée du principe d'inertie : les forces qui s'exercent sur le satellite ne se compensent pas.",
            "Seule l'attraction de la Terre agit : rien ne la compense, et elle courbe la trajectoire.",
        ],
        "explication": r"""1. **Observer** : la trajectoire est un cercle parcouru à vitesse constante ; le vecteur vitesse change de direction à chaque instant (figure).
2. **Le principe d'inertie et sa contraposée** : le mouvement n'est pas rectiligne uniforme, donc les forces ne se compensent pas.
3. **L'interprétation** : seule l'attraction de la Terre s'exerce ; dirigée vers le centre, elle courbe la trajectoire sans changer la valeur de la vitesse.

::: resultat
Cercle à vitesse constante → mouvement non rectiligne uniforme → forces qui ne se compensent pas → seule l'attraction de la Terre agit.
:::

::: attention Erreur fréquente
Conclure que les forces se compensent parce que la vitesse est constante : il faut aussi une trajectoire droite ; un virage, même à vitesse constante, exige une force non compensée.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois mobiles, trois mouvements",
        "partie": _P[1],
        "enonce": r"Trois mobiles A, B et C glissent sur une table horizontale ; leurs positions sont relevées toutes les $0{,}20$ s (vue de dessus, figure). Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "Les forces qui s'exercent sur A se compensent.",
            "Les forces qui s'exercent sur B se compensent, puisque sa trajectoire est droite.",
            "La vitesse de C est constante, donc les forces qui s'exercent sur C se compensent.",
            "Les forces qui s'exercent sur B ne se compensent pas, et celles qui s'exercent sur C non plus.",
            "Si les forces qui s'exercent sur A restent compensées, A continue en ligne droite à la même vitesse.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **A** : positions alignées, également espacées : mouvement rectiligne uniforme ; les forces se compensent (vrai), et A garde ce mouvement tant qu'elles restent compensées (vrai) (figure).
2. **B** : trajectoire droite, mais écarts croissants : la vitesse augmente ; les forces ne se compensent pas (faux pour « se compensent »).
3. **C** : écarts égaux, mais trajectoire courbe : le mouvement n'est pas rectiligne ; les forces ne se compensent pas (faux pour C compensé ; vrai pour « B et C non compensés »).

::: resultat
Vraies : les forces sur A se compensent ; celles sur B et sur C ne se compensent pas ; A continue en ligne droite à la même vitesse tant qu'elles restent compensées.
:::

::: attention Erreur fréquente
Ne regarder qu'un critère : pour que les forces se compensent, il faut à la fois une trajectoire droite et une vitesse constante (ou l'immobilité).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : variation du vecteur vitesse, chute libre
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une skieuse de plus en plus rapide",
        "partie": _P[2],
        "enonce": r"Une skieuse descend une piste rectiligne ; ses positions, relevées toutes les $0{,}50$ s, sont de plus en plus espacées (figure). Le vecteur $\Delta\vec{v}$ est :",
        "figure": "c1_enonce",
        "choix": [
            "parallèle à la piste, dans le sens du mouvement",
            "parallèle à la piste, opposé au mouvement",
            "perpendiculaire à la piste",
            "nul, car la trajectoire est droite",
        ],
        "bonne": 0,
        "explication": r"""1. **Les vecteurs vitesse** : ils sont tous parallèles à la piste et de plus en plus longs, puisque les écarts augmentent (figure).
2. **Construire** $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$ : on reporte $\vec{v}_1$ en $\mathrm{M_2}$ ; $\Delta\vec{v}$ va de l'extrémité de $\vec{v}_1$ à celle de $\vec{v}_2$, plus longue.
3. **Conclure** : $\Delta\vec{v}$ est parallèle à la piste, dans le sens du mouvement : la skieuse accélère.

::: resultat
Parallèle à la piste, dans le sens du mouvement.
:::

::: attention Erreur fréquente
Croire que $\Delta\vec{v}$ est nul parce que la trajectoire est droite : la direction de la vitesse ne change pas, mais sa valeur augmente.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lourd ou léger",
        "partie": _P[3],
        "enonce": r"Une boule de bowling de $7{,}0$ kg et une balle de golf de $46$ g sont lâchées ensemble ; l'air est négligeable. La boule, plus lourde, gagne plus de vitesse que la balle à chaque intervalle de $0{,}20$ s.",
        "reponse": False,
        "explication": r"""1. **La chute libre** : chaque objet ne subit que son poids ; $m\,\Delta v \approx m\,g\,\Delta t$, donc $\Delta v \approx g\,\Delta t$ (figure).
2. **Calculer** : $\Delta v \approx 9{,}8 \times 0{,}20 = 1{,}96$ m/s pour la boule comme pour la balle.
3. **Conclure** : la masse se simplifie ; les deux objets gagnent la même vitesse à chaque intervalle. L'affirmation est fausse.

::: resultat
Faux : les deux objets gagnent $1{,}96$ m/s toutes les $0{,}20$ s, quelle que soit leur masse.
:::

::: attention Erreur fréquente
Penser que le poids plus grand fait tomber plus vite : la boule subit un poids plus grand, mais sa masse, plus grande, rend sa vitesse plus difficile à modifier ; les deux effets se compensent exactement.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un tir au football",
        "partie": _P[2],
        "enonce": r"Un footballeur frappe un ballon de $0{,}43$ kg, immobile ; son pied exerce une force moyenne de $860$ N pendant $0{,}010$ s, les autres forces étant négligeables (figure). Estimer la vitesse du ballon juste après le tir, en m/s.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20", "20,0"],
        "refusees": ["2000", "8,6", "3,7"],
        "tolerance": 0.5,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **La somme des forces** : pendant le contact, $\sum F \approx 860$ N ; le poids, $0{,}43 \times 9{,}8 \approx 4{,}2$ N, est négligeable devant elle (figure).
2. **La relation approchée** : $m\,\Delta v \approx \sum F \times \Delta t$, d'où $\Delta v \approx \dfrac{860 \times 0{,}010}{0{,}43}$.
3. **Calculer** : $\Delta v \approx \dfrac{8{,}6}{0{,}43} = 20$ m/s ; le ballon partant de l'arrêt, sa vitesse vaut $20$ m/s, dans le sens de la force.

::: resultat
Environ $20$ m/s.
:::

::: attention Erreur fréquente
Oublier la durée du contact : $\dfrac{860}{0{,}43} = 2\,000$ ; la force ne modifie la vitesse que pendant le temps où elle agit.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le sens de la variation de vitesse",
        "partie": _P[2],
        "enonce": r"Associer chaque situation au vecteur $\Delta\vec{v}$ correspondant.",
        "gauche": [
            "Un train démarre sur une voie droite.",
            "Une balle lancée verticalement est en train de monter.",
            "Une nacelle de grande roue tourne à vitesse constante.",
            "Un escalator transporte un passager à vitesse constante.",
        ],
        "droite": [
            r"$\Delta\vec{v}$ dans le sens du mouvement",
            r"$\Delta\vec{v}$ opposé au mouvement",
            r"$\Delta\vec{v}$ perpendiculaire au mouvement",
            r"$\Delta\vec{v}$ nul",
        ],
        "explication": r"""1. **Accélérer ou ralentir** : le train accélère, $\Delta\vec{v}$ a le sens du mouvement ; la balle qui monte ralentit, $\Delta\vec{v}$ est vers le bas, opposé au mouvement (figure).
2. **Tourner** : la nacelle garde la même vitesse mais change de direction : $\Delta\vec{v}$ est perpendiculaire au mouvement, vers le centre de la roue.
3. **Rectiligne uniforme** : le passager de l'escalator garde le même vecteur vitesse, en ligne droite : $\Delta\vec{v} = \vec{0}$.

::: resultat
Train : dans le sens du mouvement ; balle qui monte : opposé ; nacelle : perpendiculaire ; escalator : nul.
:::

::: attention Erreur fréquente
Croire que $\Delta\vec{v}$ est vers le haut pour la balle qui monte : $\Delta\vec{v}$ indique comment la vitesse change, pas le sens du déplacement ; la balle ralentit, $\Delta\vec{v}$ est vers le bas.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un caillou dans un puits, en Python",
        "partie": _P[3],
        "enonce": r"""Un caillou est lâché sans vitesse dans un puits ; une vidéo donne ses positions (en m) toutes les $0{,}06$ s, sur un axe vertical orienté vers le bas.

```python
dt = 0.06
y = [0, 0.0176, 0.0706,
     0.1588, 0.2822]
v = []
for i in range(len(y) - 1):
    v.append((y[i+1] - y[i]) / dt)
for i in range(len(v) - 1):
    dv = v[i+1] - v[i]
    print(round(dv / dt, 1))
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme affiche trois fois `9.8`.",
            "La liste `v` contient cinq vitesses.",
            r"La valeur affichée, égale à $g$, montre que le caillou est en chute libre.",
            "Avec un caillou deux fois plus lourd, lâché de la même façon, le programme afficherait `19.6`.",
            "Les vitesses rangées dans `v` augmentent : le caillou tombe de plus en plus vite.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les listes** : $5$ positions donnent $4$ vitesses (faux pour cinq) : environ $0{,}29$ ; $0{,}88$ ; $1{,}47$ ; $2{,}06$ m/s, qui augmentent (vrai) ; puis $3$ variations (figure).
2. **L'affichage** : `dv / dt` vaut $\dfrac{0{,}59}{0{,}06} \approx 9{,}8$ à chaque fois : trois fois `9.8` (vrai).
3. **L'interprétation** : $m\,\dfrac{\Delta v}{\Delta t} \approx \sum F$ ; ici $\dfrac{\Delta v}{\Delta t} = g$, donc $\sum F = m\,g = P$ : seul le poids agit, c'est une chute libre (vrai) ; la masse n'intervient pas, un caillou plus lourd donnerait aussi `9.8` (faux).

::: resultat
Vraies : le programme affiche trois fois `9.8` ; cette valeur, égale à $g$, montre que le caillou est en chute libre ; les vitesses de `v` augmentent.
:::

::: attention Erreur fréquente
Croire que la variation de vitesse dépend de la masse : en chute libre, $\Delta v \approx g\,\Delta t$ pour tout objet ; seul l'air peut faire tomber un objet léger plus lentement.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Système et somme des forces",
        "intro": "Modéliser un système par un point, additionner des forces et reconnaître des forces qui se compensent.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le principe d’inertie",
        "intro": "Relier le mouvement d'un système aux forces qui s'exercent sur lui, dans les deux sens.",
        "duree": 7,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Variation de vitesse et chute libre",
        "intro": "Construire et interpréter le vecteur Δv, utiliser la relation approchée et étudier la chute libre.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
