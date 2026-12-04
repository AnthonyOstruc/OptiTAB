# -*- coding: utf-8 -*-
"""Quiz du chapitre « Diffraction et interférences » (physique-chimie Terminale, notion 453).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (éclairements sinc² et sinc² × cos² calculés, montages, haut-parleurs à l'échelle,
signaux en opposition et en quadrature). Vérifications : verif_quiz.py. Parties = sections du cours (cours_454.txt).
Données différentes du cours (houle 50 m et port 80 m, son 500 Hz, laser 633 nm et fente 0,10 mm, fil à 650 nm,
haut-parleurs 1 700 Hz, Wi-Fi 2,4 GHz, laser vert 532 nm, 11 franges sur 4,4 cm, a = 0,10 mm et b = 0,40 mm) et des
exercices (houle 20 m, porte 0,90 m, 850 Hz, fentes de 40 à 120 µm, cheveu, b = 0,25 et 0,30 mm, cuve à 20 Hz,
lumière blanche, laser à identifier avec b = 0,200 mm) : fentes de 0,30 et 0,06 mm, passe de 60 m, trou de 5,0 mm,
fente horizontale, laser 450 nm et fente de 75 µm, fil de nylon, 425 Hz, micro à 4,00 et 4,50 m, δ = 1,25 λ,
bourdonnement de 250 Hz, b = 0,44 et 0,22 mm, lasers 640 et 480 nm, laser 594 nm, photographie de 7 franges sur
18,0 mm, a = 0,060 mm et b = 0,18 mm, plaque à deux fentes b = 0,350 mm.
"""

_CHAPITRE = {
    "notion": 453,
    "titre": "Diffraction et interférences",
    "parties": [
        "La diffraction",
        "Les interférences",
        "Les fentes d’Young",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la diffraction
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fente plus fine",
        "partie": "La diffraction",
        "enonce": r"On éclaire une fente de largeur $0{,}30\ \mathrm{mm}$ avec un laser, puis on la remplace par une fente de $0{,}06\ \mathrm{mm}$, sans rien changer d'autre. La tache centrale de diffraction observée sur l'écran devient plus étroite.",
        "reponse": False,
        "explication": r"""1. **Relation** : la largeur de la tache centrale vaut $L = \dfrac{2\,\lambda\,D}{a}$ ; elle est inversement proportionnelle à la largeur $a$ de la fente.
2. **Rapport des largeurs** : $\dfrac{0{,}30}{0{,}06} = 5$ : la nouvelle fente est $5$ fois plus fine.
3. **Conséquence** : avec $\lambda$ et $D$ inchangés, $L$ est multipliée par $5$ (figure).

::: resultat
Faux : la tache devient $5$ fois plus **large** ; plus l'ouverture est fine, plus la diffraction est marquée.
:::

::: attention Erreur fréquente
Penser qu'une fente plus fine donne « un faisceau plus fin » : c'est le raisonnement de l'optique géométrique. Pour une ouverture de quelques centièmes de millimètre, la diffraction étale d'autant plus la lumière que la fente est étroite.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Diffraction nette ou non ?",
        "partie": "La diffraction",
        "enonce": r"La diffraction est nette quand la taille $a$ de l'ouverture est inférieure à environ $100$ fois la longueur d'onde $\lambda$. Dans quelles situations est-elle nette ?",
        "choix": [
            r"Une houle de longueur d'onde $35\ \mathrm{m}$ franchit une passe de $70\ \mathrm{m}$ de large.",
            r"Un son de fréquence $340\ \mathrm{Hz}$ traverse une porte de $0{,}80\ \mathrm{m}$ de large ($v = 340\ \mathrm{m\cdot s^{-1}}$).",
            r"La lumière du jour ($\lambda \approx 0{,}5\ \mathrm{\mu m}$) traverse une fenêtre de $1{,}0\ \mathrm{m}$ de large.",
            r"Un laser de longueur d'onde $500\ \mathrm{nm}$ éclaire une fente de $25\ \mathrm{\mu m}$.",
            r"Un laser de longueur d'onde $520\ \mathrm{nm}$ traverse un trou de $5{,}0\ \mathrm{mm}$ de diamètre.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Méthode** : écrire $a$ et $\lambda$ dans la même unité, puis calculer le rapport $\dfrac{a}{\lambda}$.
2. **Houle** : $\dfrac{70}{35} = 2{,}0$. **Son** : $\lambda = \dfrac{v}{f} = \dfrac{340}{340} = 1{,}0\ \mathrm{m}$, d'où $\dfrac{0{,}80}{1{,}0} = 0{,}8$.
3. **Fente** : $\dfrac{25 \times 10^{-6}}{500 \times 10^{-9}} = 50$. **Trou** : $\dfrac{5{,}0 \times 10^{-3}}{520 \times 10^{-9}} \approx 9{,}6 \times 10^{3}$. **Fenêtre** : $\dfrac{1{,}0}{0{,}5 \times 10^{-6}} = 2 \times 10^{6}$.
4. **Tri** (figure, échelle logarithmique) : seuls la houle, le son et la fente donnent $\dfrac{a}{\lambda} \lt 100$ ; à travers le trou de $5\ \mathrm{mm}$, le faisceau ressort presque sans s'étaler.

::: resultat
Diffraction nette : la houle, le son, et le laser à travers la fente de $25\ \mathrm{\mu m}$.
:::

::: attention Erreur fréquente
Comparer les nombres sans convertir : $25\ \mathrm{\mu m}$ et $500\ \mathrm{nm}$ ne se comparent qu'une fois écrits dans la même unité ($2{,}5 \times 10^{-5}\ \mathrm{m}$ et $5{,}0 \times 10^{-7}\ \mathrm{m}$).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Une fente horizontale",
        "partie": "La diffraction",
        "enonce": r"Un faisceau laser traverse une fente **horizontale** très fine (figure). Quelle figure observe-t-on sur un écran placé loin derrière la fente, vu de face ?",
        "figure": "a3_enonce",
        "choix_figures": ["a3_a", "a3_b", "a3_c", "a3_d"],
        "bonne": 1,
        "explication": r"""1. **Principe** : la diffraction étale la lumière dans la direction où l'ouverture est **étroite**.
2. **Fente horizontale** : elle est longue horizontalement (pas de diffraction notable dans ce sens) et très fine verticalement : la lumière s'étale verticalement.
3. **Figure** : une tache centrale allongée verticalement, entourée de taches plus petites et moins lumineuses, alignées verticalement ; la tache centrale est deux fois plus large que les autres.
4. **Les autres figures** : les taches alignées horizontalement sont obtenues avec une fente verticale ; le simple point correspond à l'absence de diffraction (ouverture large) ; les anneaux sont la figure d'un petit trou circulaire.

::: resultat
La figure aux taches alignées verticalement : la diffraction étale la lumière perpendiculairement à la fente.
:::

::: attention Erreur fréquente
Croire que la figure a la même orientation que la fente : c'est la dimension la plus **petite** de l'ouverture qui diffracte le plus, donc la figure s'étale perpendiculairement à la fente.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Laser bleu et fente fine",
        "partie": "La diffraction",
        "enonce": r"Un laser bleu de longueur d'onde $\lambda = 450\ \mathrm{nm}$ éclaire une fente de largeur $a = 75\ \mathrm{\mu m}$. L'écran est à $D = 3{,}0\ \mathrm{m}$ de la fente (figure). Calculer la largeur $L$ de la tache centrale, en millimètres.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["36"],
        "placeholder": "en mm",
        "tolerance": 0.3,
        "acceptees": ["36", "36,0", "36.0"],
        "refusees": ["18", "6", "0.036", "3.6"],
        "explication": r"""1. **Conversions** : $\lambda = 450 \times 10^{-9}\ \mathrm{m}$ ; $a = 75 \times 10^{-6}\ \mathrm{m}$.
2. **Angle caractéristique** : $\theta = \dfrac{\lambda}{a} = \dfrac{450 \times 10^{-9}}{75 \times 10^{-6}} = 6{,}0 \times 10^{-3}\ \mathrm{rad}$.
3. **Géométrie** (figure) : $\tan\theta = \dfrac{L/2}{D}$ ; pour un petit angle, $\tan\theta \approx \theta$, donc $L = 2\,D\,\theta$.
4. **Calcul** : $L = 2 \times 3{,}0 \times 6{,}0 \times 10^{-3} = 3{,}6 \times 10^{-2}\ \mathrm{m}$.

::: resultat
$L = 36\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ ($18\ \mathrm{mm}$) : $\theta$ est la **demi**-largeur angulaire de la tache ; $D\,\theta$ n'en donne que la moitié.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le diamètre d'un fil de nylon",
        "partie": "La diffraction",
        "enonce": r"Un fil de nylon très fin est tendu dans le faisceau d'un laser rouge de longueur d'onde $\lambda = 635\ \mathrm{nm}$. Sur un écran à $D = 2{,}40\ \mathrm{m}$, la tache centrale de diffraction mesure $L = 3{,}81\ \mathrm{cm}$ (figure). Un fil donne la même figure qu'une fente de même largeur. Calculer le diamètre $a$ du fil, en micromètres.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["80"],
        "placeholder": "en µm",
        "tolerance": 1,
        "acceptees": ["80", "80,0", "79.5"],
        "refusees": ["40", "160", "0.08", "0.8"],
        "explication": r"""1. **Deux expressions de l'angle** : $\theta = \dfrac{\lambda}{a}$ (diffraction) et $\theta = \dfrac{L}{2D}$ (géométrie, petit angle).
2. **Égalité** : $\dfrac{\lambda}{a} = \dfrac{L}{2D}$, donc $a = \dfrac{2\,\lambda\,D}{L}$.
3. **Calcul** : $a = \dfrac{2 \times 635 \times 10^{-9} \times 2{,}40}{3{,}81 \times 10^{-2}} = 8{,}00 \times 10^{-5}\ \mathrm{m}$.
4. **Ordre de grandeur** : $80\ \mathrm{\mu m}$, un peu moins que l'épaisseur d'une feuille de papier ; le fil est difficile à mesurer directement, alors que la tache de près de $4\ \mathrm{cm}$ se mesure facilement.

::: resultat
$a = 80\ \mathrm{\mu m}$, soit $0{,}080\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Garder $L$ en centimètres avec $\lambda$ et $D$ en mètres : on trouve $0{,}8\ \mathrm{\mu m}$, un résultat $100$ fois trop petit. Toutes les longueurs doivent être en mètres avant le calcul.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les interférences
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Renforcé ou affaibli ?",
        "partie": "Les interférences",
        "enonce": r"Deux haut-parleurs alimentés par le même générateur émettent en phase un son de fréquence $425\ \mathrm{Hz}$ ($v = 340\ \mathrm{m\cdot s^{-1}}$). En un point situé à $1{,}20\ \mathrm{m}$ de plus de l'un que de l'autre, le son est renforcé.",
        "reponse": False,
        "explication": r"""1. **Longueur d'onde** : $\lambda = \dfrac{v}{f} = \dfrac{340}{425} = 0{,}80\ \mathrm{m}$.
2. **Rapport** : $\dfrac{\delta}{\lambda} = \dfrac{1{,}20}{0{,}80} = 1{,}5$ : la différence de marche vaut une longueur d'onde et demie.
3. **Conclusion** : $\delta = \left(k + \dfrac{1}{2}\right)\lambda$ avec $k = 1$ : les deux ondes arrivent en opposition de phase et se compensent (figure).

::: resultat
Faux : les interférences sont destructives, le son y est très faible.
:::

::: attention Erreur fréquente
Croire que deux sources en phase se renforcent partout : elles sont en phase **au départ**, mais l'onde qui parcourt $\delta$ de plus arrive avec un retard ; tout dépend du rapport $\dfrac{\delta}{\lambda}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Les conditions pour interférer",
        "partie": "Les interférences",
        "enonce": r"Quelles conditions sont **indispensables** pour observer en un point des interférences stables entre deux ondes ?",
        "choix": [
            r"Les deux ondes ont la même fréquence.",
            r"Le déphasage entre les deux ondes reste constant au cours du temps.",
            r"Les deux ondes ont la même amplitude.",
            r"Il suffit de deux lampes identiques allumées en même temps.",
            r"Le point d'observation est à égale distance des deux sources.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Définition** : deux ondes donnent des interférences stables si elles ont la **même fréquence** et un **déphasage constant** : les sources sont cohérentes.
2. **Amplitudes** : des amplitudes égales donnent une extinction totale aux points d'interférences destructives, mais ce n'est pas indispensable ; avec des amplitudes différentes, les maxima et les minima existent encore, moins contrastés.
3. **Deux lampes** : leurs phases changent au hasard des millions de fois par seconde ; le déphasage n'est pas constant, rien de stable n'apparaît.
4. **Position du point** : les interférences existent partout où les deux ondes se superposent ; l'égalité des distances n'est qu'un cas particulier (interférences constructives).

::: resultat
Indispensables : la même fréquence et un déphasage constant.
:::

::: attention Erreur fréquente
Croire que deux sources « identiques » sont cohérentes : deux lampes de même modèle ne le sont pas. On obtient deux sources cohérentes à partir d'une seule (un laser et deux fentes, un générateur et deux haut-parleurs).
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le micro dans une zone de silence",
        "partie": "Les interférences",
        "enonce": r"Deux haut-parleurs $S_1$ et $S_2$, alimentés par le même générateur, émettent en phase. Un micro $M$ est à $d_1 = 4{,}00\ \mathrm{m}$ de $S_1$ et à $d_2 = 4{,}50\ \mathrm{m}$ de $S_2$ (figure). Quelle est la plus petite fréquence pour laquelle les interférences sont destructives en $M$ ? On prendra $v = 340\ \mathrm{m\cdot s^{-1}}$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["340"],
        "placeholder": "en Hz",
        "tolerance": 2,
        "acceptees": ["340", "340,0"],
        "refusees": ["680", "170", "1020"],
        "explication": r"""1. **Différence de marche** : $\delta = d_2 - d_1 = 4{,}50 - 4{,}00 = 0{,}50\ \mathrm{m}$.
2. **Condition** : interférences destructives si $\delta = \left(k + \dfrac{1}{2}\right)\lambda$, soit $\lambda = \dfrac{\delta}{k + 1/2}$.
3. **Plus petite fréquence** : $f = \dfrac{v}{\lambda}$ est la plus petite quand $\lambda$ est la plus grande, donc pour $k = 0$ : $\lambda = 2\,\delta = 1{,}00\ \mathrm{m}$.
4. **Calcul** : $f = \dfrac{340}{1{,}00} = 340\ \mathrm{Hz}$. Les fréquences $1\,020\ \mathrm{Hz}$ ($k = 1$), $1\,700\ \mathrm{Hz}$ ($k = 2$)… conviennent aussi, mais elles sont plus grandes.

::: resultat
$f = 340\ \mathrm{Hz}$.
:::

::: attention Erreur fréquente
Écrire $\delta = \lambda$ ($680\ \mathrm{Hz}$) : c'est la condition d'interférences **constructives**. Pour des interférences destructives, la différence de marche vaut une demi-longueur d'onde, plus un nombre entier de longueurs d'onde.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Différence de marche et programme Python",
        "partie": "Les interférences",
        "enonce": r"Deux ondes sonores de même amplitude $1$ et de longueur d'onde $\lambda = 0{,}56\ \mathrm{m}$, émises en phase, arrivent en un point avec une différence de marche $\delta = 0{,}70\ \mathrm{m}$. La fonction amplitude(phi) du programme Python du cours calcule l'amplitude de leur somme. Quelle valeur affiche-t-elle pour le déphasage correspondant ?",
        "choix": [
            r"$2{,}0$ : interférences constructives",
            r"$1{,}41$",
            r"$0{,}0$ : interférences destructives",
            r"$1{,}25$",
        ],
        "bonne": 1,
        "explication": r"""1. **Rapport** : $\dfrac{\delta}{\lambda} = \dfrac{0{,}70}{0{,}56} = 1{,}25$ : ni entier, ni entier plus un demi ; les interférences sont intermédiaires.
2. **Déphasage** : $\varphi = \dfrac{2\pi\,\delta}{\lambda} = 2\pi \times 1{,}25 = 2\pi + \dfrac{\pi}{2}$.
3. **Réduction** : un tour complet ($2\pi$) ne change rien ; tout se passe comme pour $\varphi = \dfrac{\pi}{2}$.
4. **Lecture** : pour $\varphi = \dfrac{\pi}{2}$ ($1{,}57$), le programme affiche $1{,}41$ (figure : l'amplitude de la somme est comprise entre $0$ et $2$).

::: resultat
Le programme affiche $1{,}41$ : la somme a une amplitude $1{,}41$ fois plus grande que celle d'une seule onde.
:::

::: attention Erreur fréquente
Prendre le rapport $\dfrac{\delta}{\lambda} = 1{,}25$ pour l'amplitude, ou arrondir à « constructives » : seuls les rapports entiers donnent $2{,}0$, et seuls les rapports « entier plus un demi » donnent $0{,}0$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Annuler un bourdonnement",
        "partie": "Les interférences",
        "enonce": r"Pour atténuer un bourdonnement sinusoïdal de fréquence $250\ \mathrm{Hz}$, on lui superpose une copie de même amplitude, retardée d'une durée $\tau$. Quelle est la plus petite valeur de $\tau$, en millisecondes, qui donne des interférences destructives ?",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "en ms",
        "tolerance": 0.02,
        "acceptees": ["2", "2,0", "2.0"],
        "refusees": ["4", "1", "0.002", "8"],
        "explication": r"""1. **Période** : $T = \dfrac{1}{f} = \dfrac{1}{250} = 4{,}0 \times 10^{-3}\ \mathrm{s} = 4{,}0\ \mathrm{ms}$.
2. **Déphasage dû au retard** : un retard d'une période correspond à un tour complet ($2\pi$), donc $\varphi = 2\pi\,\dfrac{\tau}{T}$.
3. **Condition** : interférences destructives si les signaux sont en opposition de phase, $\varphi = \pi + 2k\pi$ ; le plus petit retard vérifie $2\pi\,\dfrac{\tau}{T} = \pi$, soit $\tau = \dfrac{T}{2}$.
4. **Calcul** : $\tau = \dfrac{4{,}0}{2} = 2{,}0\ \mathrm{ms}$ ; chaque maximum de l'un tombe sur un minimum de l'autre (figure). Les retards $6{,}0\ \mathrm{ms}$, $10\ \mathrm{ms}$… conviennent aussi.

::: resultat
$\tau = 2{,}0\ \mathrm{ms}$.
:::

::: attention Erreur fréquente
Retarder d'une période entière ($4{,}0\ \mathrm{ms}$) : la copie retombe exactement en phase avec le bourdonnement, qui est alors **renforcé** (amplitude doublée).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : les fentes d'Young
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des fentes plus rapprochées",
        "partie": "Les fentes d’Young",
        "enonce": r"Avec le même laser et le même écran, on remplace des fentes d'Young distantes de $b = 0{,}44\ \mathrm{mm}$ par des fentes distantes de $b = 0{,}22\ \mathrm{mm}$. Les franges se resserrent.",
        "reponse": False,
        "explication": r"""1. **Interfrange** : $i = \dfrac{\lambda\,D}{b}$ ; il est inversement proportionnel à la distance $b$ entre les fentes.
2. **Rapport** : $b$ est divisée par $2$ ($0{,}44 \to 0{,}22\ \mathrm{mm}$) ; $\lambda$ et $D$ ne changent pas.
3. **Conséquence** : $i$ est multiplié par $2$ : les franges s'écartent (figure).

::: resultat
Faux : les franges sont deux fois plus espacées.
:::

::: attention Erreur fréquente
Penser que des fentes plus proches donnent des franges plus proches : c'est l'inverse. Comme pour la diffraction, une petite dimension sur la plaque donne une grande dimension sur l'écran.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Que devient l'interfrange ?",
        "partie": "Les fentes d’Young",
        "enonce": r"Une expérience de fentes d'Young est réalisée avec un laser rouge de $640\ \mathrm{nm}$. Associer chaque modification, faite seule, à son effet sur l'interfrange $i$.",
        "gauche": [
            r"On double la distance $D$ entre les fentes et l'écran.",
            r"On double la distance $b$ entre les fentes.",
            r"On remplace le laser par un laser bleu de $480\ \mathrm{nm}$.",
            r"On double la largeur $a$ de chaque fente.",
        ],
        "droite": [
            r"$i$ est multiplié par $2$",
            r"$i$ est divisé par $2$",
            r"$i$ est multiplié par $0{,}75$",
            r"$i$ ne change pas",
        ],
        "explication": r"""1. **Relation** : $i = \dfrac{\lambda\,D}{b}$ ; $i$ est proportionnel à $\lambda$ et à $D$, inversement proportionnel à $b$.
2. **$D$ et $b$** : doubler $D$ double $i$ ; doubler $b$ divise $i$ par $2$.
3. **Longueur d'onde** : $\dfrac{480}{640} = 0{,}75$ ; $i$ est multiplié par $0{,}75$.
4. **Largeur $a$** : $a$ n'apparaît pas dans $i$ ; elle fixe seulement la tache de diffraction de chaque fente, deux fois plus étroite, qui contient alors moins de franges (figure).

::: resultat
$D \times 2$ : $i \times 2$ ; $b \times 2$ : $i \div 2$ ; laser bleu : $i \times 0{,}75$ ; $a \times 2$ : $i$ inchangé.
:::

::: attention Erreur fréquente
Confondre la largeur $a$ d'une fente et la distance $b$ entre les fentes : $a$ règle la largeur de la tache de diffraction, $L = \dfrac{2\lambda D}{a}$ ; $b$ règle l'interfrange.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'interfrange d'un laser orange",
        "partie": "Les fentes d’Young",
        "enonce": r"Un laser orange de longueur d'onde $\lambda = 594\ \mathrm{nm}$ éclaire deux fentes fines distantes de $b = 0{,}27\ \mathrm{mm}$. L'écran est à $D = 1{,}75\ \mathrm{m}$ des fentes (figure). Calculer l'interfrange $i$, en millimètres.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["3.85"],
        "placeholder": "en mm",
        "tolerance": 0.06,
        "acceptees": ["3.85", "3,85", "3.9"],
        "refusees": ["7.7", "1.9", "0.00385", "38.5"],
        "explication": r"""1. **Relation** : $i = \dfrac{\lambda\,D}{b}$, toutes les longueurs en mètres.
2. **Conversions** : $\lambda = 594 \times 10^{-9}\ \mathrm{m}$ ; $b = 0{,}27 \times 10^{-3}\ \mathrm{m}$.
3. **Calcul** : $i = \dfrac{594 \times 10^{-9} \times 1{,}75}{0{,}27 \times 10^{-3}} = 3{,}85 \times 10^{-3}\ \mathrm{m}$.
4. **Vérification** : quelques millimètres, l'ordre de grandeur habituel des franges d'Young (figure).

::: resultat
$i \approx 3{,}9\ \mathrm{mm}$ ($3{,}85\ \mathrm{mm}$ avant arrondi).
:::

::: attention Erreur fréquente
Utiliser la formule de la tache de diffraction, $\dfrac{2\lambda D}{a}$, et trouver $7{,}7\ \mathrm{mm}$ : l'interfrange ne contient pas de facteur $2$, et c'est la distance $b$ entre les fentes qui intervient.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Identifier un laser sur une photographie",
        "partie": "Les fentes d’Young",
        "enonce": r"Sur la photographie en noir et blanc d'une figure de fentes d'Young, la distance entre les centres de la première et de la septième frange brillante vaut $18{,}0\ \mathrm{mm}$ (figure). Les fentes sont distantes de $b = 0{,}24\ \mathrm{mm}$ et l'écran est à $D = 1{,}35\ \mathrm{m}$. Calculer la longueur d'onde du laser, en nanomètres.",
        "figure": "c4_enonce",
        "nature": "nombre",
        "reponses": ["533"],
        "placeholder": "en nm",
        "tolerance": 4,
        "acceptees": ["533", "533,3", "530"],
        "refusees": ["457", "640", "5.33"],
        "explication": r"""1. **Compter les intervalles** : entre la première et la septième frange brillante, il y a $7 - 1 = 6$ interfranges (figure).
2. **Interfrange** : $i = \dfrac{18{,}0}{6} = 3{,}00\ \mathrm{mm}$.
3. **Longueur d'onde** : $i = \dfrac{\lambda\,D}{b}$ donne $\lambda = \dfrac{i\,b}{D} = \dfrac{3{,}00 \times 10^{-3} \times 0{,}24 \times 10^{-3}}{1{,}35} \approx 5{,}33 \times 10^{-7}\ \mathrm{m}$.
4. **Identification** : $533\ \mathrm{nm}$, c'est un laser vert.

::: resultat
$\lambda \approx 533\ \mathrm{nm}$ : un laser vert.
:::

::: attention Erreur fréquente
Diviser par le nombre de franges ($7$) au lieu du nombre d'intervalles ($6$) : on trouverait $457\ \mathrm{nm}$, un laser bleu. Entre $n$ franges, il y a $n - 1$ interfranges.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Combien de franges dans la tache ?",
        "partie": "Les fentes d’Young",
        "enonce": r"Deux fentes de largeur $a = 0{,}060\ \mathrm{mm}$, distantes de $b = 0{,}18\ \mathrm{mm}$, sont éclairées par un laser de longueur d'onde $635\ \mathrm{nm}$ ; l'écran est à $D = 2{,}2\ \mathrm{m}$. Combien de franges brillantes observe-t-on dans la tache centrale de diffraction ?",
        "choix": [r"$5$", r"$6$", r"$7$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Tache de diffraction** de chaque fente : $L = \dfrac{2\,\lambda\,D}{a}$ ; elle s'étend de $-\dfrac{\lambda D}{a}$ à $+\dfrac{\lambda D}{a}$, soit de $-23{,}3$ à $+23{,}3\ \mathrm{mm}$.
2. **Interfrange** : $i = \dfrac{\lambda\,D}{b} \approx 7{,}76\ \mathrm{mm}$.
3. **Rapport** : $\dfrac{L}{i} = \dfrac{2\,b}{a} = \dfrac{2 \times 0{,}18}{0{,}060} = 6$ ($\lambda$ et $D$ se simplifient) : la tache contient $6$ interfranges, $3$ de chaque côté du centre.
4. **Comptage** : les franges brillantes sont en $x = k\,i$ ; celles d'ordre $\pm 3$ tombent exactement sur le bord sombre de la tache et disparaissent ; il reste $k = -2, -1, 0, 1, 2$ (figure).

::: resultat
$5$ franges brillantes.
:::

::: attention Erreur fréquente
Répondre $7$ en comptant les franges d'ordre $\pm 3$ : elles tombent sur un éclairement nul de la diffraction et sont éteintes. Répondre $6$, c'est confondre le nombre d'interfranges et le nombre de franges.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice453", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La diffraction",
        "intro": "Quand la diffraction est nette, orientation de la figure, angle caractéristique et largeur de la tache.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les interférences",
        "intro": "Sources cohérentes, différence de marche, interférences constructives et destructives, déphasage.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les fentes d'Young",
        "intro": "Interfrange, lecture d'une photographie, rôle de a et de b, franges dans la tache de diffraction.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
