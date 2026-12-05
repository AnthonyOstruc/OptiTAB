# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Géométrie dans l'espace » (3e, notion 247).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La montgolfière du club : enveloppe assimilée à une sphère de centre O et de rayon 6,5 m ; bouche = cercle de centre H
obtenu en coupant la sphère par un plan horizontal, OH = 6 m (rayon de la bouche 2,5 m) ; agrandissement de rapport 1,2 ;
vol de D(47° N ; 0,4° O) à A(47° N ; 0,3° E).
Les six parties du cours, dans l'ordre (deux questions pour les volumes et aires, deux pour l'agrandissement).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les solides usuels",
    "Représenter un solide",
    "Volumes et aires",
    "Sections planes",
    "Agrandissement et réduction",
    "Se repérer dans l'espace",
]
_SOL, _REP, _VOL, _SEC, _AGR, _REPE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la montgolfière du club",
    "intro": "Une épreuve en 8 questions : sphère et boule, perspective, volume et aire, section d'une sphère, agrandissement et coordonnées géographiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un club de vol en ballon possède une petite montgolfière. Son enveloppe en tissu est assimilée à une **sphère** de centre $O$ et de rayon $6{,}5$ m.

La **bouche** est l'ouverture du bas, par laquelle le brûleur chauffe l'air : c'est un cercle de centre $H$, obtenu en coupant la sphère par un plan horizontal situé à $OH = 6$ m sous le centre $O$ (figure vue d'en dessous ; la nacelle n'est pas représentée).

Pour les calculs d'aire et de volume, on fait comme si la sphère était complète.""",
    "contexte_figure": "x_ballon",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Sphère ou boule ?",
            "partie": _SOL,
            "enonce": r"Le club veut savoir combien de tissu il faut pour fabriquer l'enveloppe. Que doit-on calculer ?",
            "choix": [
                r"L'aire de la sphère de rayon $6{,}5$ m.",
                r"Le volume de la boule de rayon $6{,}5$ m.",
                r"L'aire du disque de rayon $6{,}5$ m.",
                r"Le périmètre du cercle de rayon $6{,}5$ m.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le vocabulaire** : la sphère est la surface, formée des points à $6{,}5$ m de $O$ ; la boule est la sphère avec tout son intérieur (figure).
2. **Le tissu** : il recouvre seulement la surface, sans rien remplir : c'est la sphère qu'il faut mesurer, par une aire.
3. **L'air** : c'est lui qui remplit l'intérieur ; la boule et son volume serviront pour la quantité d'air chaud.

::: resultat
On calcule l'aire de la sphère de rayon $6{,}5$ m.
:::

::: attention Erreur fréquente
Confondre sphère et boule : une quantité de tissu se mesure en m² (une aire), une quantité d'air en m³ (un volume).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Lire un dessin en perspective",
            "partie": _REP,
            "enonce": r"Sur la figure, la bouche est dessinée comme une ellipse, une sorte de cercle aplati. Affirmation : en réalité, la bouche n'est donc pas un cercle.",
            "reponse": False,
            "explication": r"""1. **Ce que dit l'énoncé** : la bouche est obtenue en coupant la sphère par un plan : c'est un cercle de centre $H$.
2. **Ce que fait le dessin** : la bouche est horizontale et on la voit de biais, d'en dessous ; une perspective ne conserve ni toutes les longueurs ni tous les angles, et un cercle vu de biais est dessiné aplati (figure).
3. **La règle** : on raisonne avec les données de l'énoncé, jamais avec l'aspect du dessin.

::: resultat
Faux : la bouche est un cercle ; seul son dessin en perspective est aplati.
:::

::: attention Erreur fréquente
Mesurer ou juger la forme sur la perspective : une face carrée y devient un parallélogramme et un cercle une ellipse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le volume d'air chaud",
            "partie": _VOL,
            "enonce": r"On assimile l'air contenu dans l'enveloppe à une boule de rayon $6{,}5$ m. Calculer son volume, arrondi au m³.",
            "nature": "nombre",
            "reponses": ["1150"],
            "acceptees": ["1150", "1 150"],
            "refusees": ["863", "3451", "531"],
            "unite": "m³",
            "placeholder": "volume en m³",
            "explication": r"""1. **La formule** : le volume d'une boule de rayon $r$ est $V = \dfrac{4}{3}\pi r^3$, ici avec $r = 6{,}5$ m (figure).
2. **Le cube du rayon** : $6{,}5^3 = 6{,}5 \times 6{,}5 \times 6{,}5 = 274{,}625$.
3. **Le calcul** : $V = \dfrac{4}{3} \times \pi \times 274{,}625 \approx 1\,150{,}3$ m³ ; on garde $\pi$ jusqu'au bout, puis on arrondit.

::: resultat
$V \approx 1\,150$ m³.
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{4}{3}$ ($\pi \times 6{,}5^3 \approx 863$ m³) ou confondre avec l'aire $4\pi r^2 \approx 531$ m², qui s'exprime en m².
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "L'aire du tissu",
            "partie": _VOL,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de l'aire de tissu de l'enveloppe, arrondie au m².",
            "etapes": [
                r"Choisir la formule de l'aire d'une sphère : $\mathcal{A} = 4\pi r^2$.",
                r"Élever le rayon au carré : $6{,}5^2 = 42{,}25$.",
                r"Multiplier par $4\pi$ : $\mathcal{A} = 169\pi$ m².",
                r"Arrondir à la fin : $\mathcal{A} \approx 531$ m².",
            ],
            "explication": r"""1. **La formule** : le tissu forme une sphère ; son aire est $\mathcal{A} = 4\pi r^2$ avec $r = 6{,}5$ m (figure).
2. **Le calcul exact** : $6{,}5^2 = 42{,}25$, puis $4 \times 42{,}25 = 169$ : $\mathcal{A} = 169\pi$ m².
3. **L'arrondi** : $169\pi \approx 530{,}9$, soit environ $531$ m², arrondi seulement à la fin.

::: resultat
Formule, carré du rayon, multiplication par $4\pi$, arrondi : $\mathcal{A} = 169\pi \approx 531$ m².
:::

::: attention Erreur fréquente
Prendre le diamètre ($13$ m) à la place du rayon : on trouverait $4\pi \times 13^2 \approx 2\,124$ m², quatre fois trop.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le rayon de la bouche",
            "partie": _SEC,
            "enonce": r"On note $M$ un point de la bouche. Calculer le rayon $HM$ de la bouche.",
            "nature": "nombre",
            "reponses": ["2,5"],
            "acceptees": ["2,5", "2,50"],
            "refusees": ["6,25", "0,5", "8,8"],
            "unite": "m",
            "placeholder": "longueur en m",
            "explication": r"""1. **Le triangle** : $H$ est le pied de la perpendiculaire au plan de la bouche passant par $O$ ; le triangle $OHM$ est rectangle en $H$, avec $OM = 6{,}5$ m (un rayon de la sphère) et $OH = 6$ m (figure).
2. **Pythagore** : $HM^2 = OM^2 - OH^2 = 6{,}5^2 - 6^2 = 42{,}25 - 36 = 6{,}25$.
3. **La racine** : $HM = \sqrt{6{,}25} = 2{,}5$ m.

::: resultat
$HM = 2{,}5$ m : la bouche a un rayon de $2{,}5$ m.
:::

::: attention Erreur fréquente
S'arrêter à $HM^2 = 6{,}25$ sans prendre la racine carrée, ou additionner les carrés ($\sqrt{42{,}25 + 36} \approx 8{,}8$ m) alors que $[OM]$ est l'hypoténuse.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une montgolfière agrandie",
            "partie": _AGR,
            "enonce": r"Le club achète une deuxième montgolfière : un agrandissement de la première, de rapport $k = 1{,}2$. Cocher toutes les affirmations vraies.",
            "choix": [
                r"Le rayon de la nouvelle enveloppe est $7{,}8$ m.",
                r"Le volume d'air est multiplié par $3{,}6$.",
                r"L'aire de tissu est multipliée par $1{,}44$.",
                r"Le volume d'air est multiplié par $1{,}728$.",
                r"L'aire de tissu est multipliée par $2{,}4$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Les longueurs** sont multipliées par $k = 1{,}2$ : le rayon devient $6{,}5 \times 1{,}2 = 7{,}8$ m (vrai) (figure).
2. **Les aires** sont multipliées par $k^2 = 1{,}2^2 = 1{,}44$ (vrai), pas par $2 \times 1{,}2 = 2{,}4$ (faux).
3. **Les volumes** sont multipliés par $k^3 = 1{,}2^3 = 1{,}728$ (vrai), pas par $3 \times 1{,}2 = 3{,}6$ (faux).

::: resultat
Vraies : le rayon de $7{,}8$ m ; l'aire de tissu multipliée par $1{,}44$ ; le volume d'air multiplié par $1{,}728$.
:::

::: attention Erreur fréquente
Multiplier par $2k$ ou $3k$ au lieu d'élever au carré ou au cube : $k^2 = k \times k$ et $k^3 = k \times k \times k$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le tissu de la grande enveloppe",
            "partie": _AGR,
            "enonce": r"La première enveloppe a une aire de $169\pi$ m². Quelle est l'aire de tissu de la nouvelle enveloppe, agrandie de rapport $1{,}2$, arrondie au m² ?",
            "choix": [r"$765$ m²", r"$637$ m²", r"$917$ m²", r"$1\,062$ m²"],
            "bonne": 0,
            "explication": r"""1. **Le coefficient des aires** : $k^2 = 1{,}2^2 = 1{,}44$ (figure).
2. **La valeur exacte** : $169\pi \times 1{,}44 = 243{,}36\pi$ m².
3. **L'arrondi** : $243{,}36\pi \approx 764{,}5$, soit $765$ m² ; contrôle : $4\pi \times 7{,}8^2 = 4\pi \times 60{,}84 = 243{,}36\pi$, le même résultat.

::: resultat
La nouvelle enveloppe a une aire d'environ $765$ m².
:::

::: attention Erreur fréquente
Multiplier l'aire par $k = 1{,}2$ ($\approx 637$ m²) ou par $k^3 = 1{,}728$ ($\approx 917$ m²) : une aire se multiplie par $k^2$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le vol de la montgolfière",
            "partie": _REPE,
            "enonce": r"Lors d'un vol, la montgolfière décolle du point $D(47^\circ\ \text{N}\ ;\ 0{,}4^\circ\ \text{O})$ et se pose au point $A(47^\circ\ \text{N}\ ;\ 0{,}3^\circ\ \text{E})$. Cocher toutes les affirmations vraies.",
            "choix": [
                r"$D$ et $A$ sont sur le même parallèle.",
                r"$D$ et $A$ sont sur le même méridien.",
                r"Pendant le vol, la montgolfière a franchi le méridien de Greenwich.",
                r"L'écart de longitude entre $D$ et $A$ est de $0{,}7^\circ$.",
                r"L'écart de longitude entre $D$ et $A$ est de $0{,}1^\circ$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Les latitudes** : $D$ et $A$ ont la même latitude, $47^\circ$ N : ils sont sur le même parallèle (vrai) ; leurs longitudes diffèrent, donc pas sur le même méridien (faux) (figure).
2. **Le méridien de Greenwich** : $D$ est à l'Ouest ($0{,}4^\circ$ O) et $A$ à l'Est ($0{,}3^\circ$ E) : pour aller de l'un à l'autre, on traverse la longitude $0^\circ$ (vrai).
3. **L'écart de longitude** : de part et d'autre de Greenwich, on additionne : $0{,}4 + 0{,}3 = 0{,}7^\circ$ (vrai) ; $0{,}4 - 0{,}3 = 0{,}1^\circ$ est faux.

::: resultat
Vraies : même parallèle ; le méridien de Greenwich a été franchi ; l'écart de longitude est de $0{,}7^\circ$.
:::

::: attention Erreur fréquente
Soustraire deux longitudes situées de part et d'autre de Greenwich : on ne soustrait que si les deux points sont du même côté (tous deux E ou tous deux O).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
