# -*- coding: utf-8 -*-
"""Quiz du chapitre « Effet Doppler » (physique-chimie Terminale, notion 454).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (fronts d'onde calculés, crêtes à l'échelle, courbes f_R(v_E), niveau sonore en 1/d²,
spectres zoomés, droites de décalage, barres d'incertitude). Vérifications : verif_quiz.py. Parties = sections du
cours (cours_455.txt). Données différentes du cours (sirène 440 Hz et ambulance 25 m/s, cycliste 10 m/s, buzzer
1 000 → 1 030 Hz, radar 24,125 GHz, Hα 656,3 nm, galaxie 3 000 km/s, échographie 5,0 MHz et 0,40 m/s, chariot
1 m/s et buzzers 4 000 / 8 000 Hz) et des exercices (moto 200 Hz, klaxon 476 / 410 Hz, radar 4,0 kHz, échographie
à 60°, galaxie 662,9 nm, avion à 440 Hz, train miniature 2 500 Hz, radar météo 2,8 GHz, 51 Pegasi) : voiturette
à 1 500 Hz, scooter, cloche, camion de glaces, police à 635 Hz et 81 km/h, bateau et corne de brume à 504 Hz,
raie à 486,1 nm vue à 485,9 et 490,0 nm, radar à 34,7 GHz et limite de 70 km/h, sonde à 7,5 MHz, buzzers de
400 et 6 000 Hz, passage à niveau à 1 200 Hz, programme à 800 Hz, buzzer de 3 430 Hz, drone de livraison.
"""

_CHAPITRE = {
    "notion": 454,
    "titre": "Effet Doppler",
    "parties": [
        "Le constat",
        "Établir l’expression du décalage",
        "Des applications variées",
        "Mesurer un décalage Doppler au lycée",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le constat et l'expression
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Plus proche, plus aigu ?",
        "partie": "Le constat",
        "enonce": r"Une voiturette radiocommandée porte un buzzer de $1\,500\ \mathrm{Hz}$ et roule en ligne droite, à vitesse constante, vers un micro fixe placé dans l'axe de son mouvement (figure). Pendant toute l'approche, la fréquence enregistrée par le micro augmente à mesure que la voiturette se rapproche.",
        "figure": "a1_enonce",
        "reponse": False,
        "explication": r"""1. **Ce qui fixe la fréquence perçue** : pour un émetteur qui s'approche, $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v - v_{\mathrm{E}}}$ ; elle ne dépend que des vitesses, pas de la distance.
2. **Calcul** ($v = 340\ \mathrm{m\cdot s^{-1}}$) : $f_{\mathrm{R}} = 1\,500 \times \dfrac{340}{340 - 4{,}0} \approx 1\,518\ \mathrm{Hz}$, du début à la fin de l'approche (figure, en haut).
3. **Ce qui augmente** : le niveau sonore. L'intensité varie comme $\dfrac{1}{d^{2}}$ : le son devient plus **fort** (figure, en bas), pas plus aigu.

::: resultat
Faux : la fréquence perçue reste constante, un peu au-dessus de $1\,500\ \mathrm{Hz}$, pendant toute l'approche ; seul le niveau sonore augmente.
:::

::: attention Erreur fréquente
Confondre hauteur et intensité : un son qui se rapproche paraît « monter » parce qu'il devient plus fort. La fréquence perçue ne change que si le mouvement relatif change, par exemple au passage de l'émetteur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Plus aigu que le son émis ?",
        "partie": "Le constat",
        "enonce": r"Dans quelles situations le son perçu est-il plus aigu que le son émis ? (L'air est immobile.)",
        "choix": [
            r"Un piéton immobile entend le klaxon d'un scooter qui roule vers lui.",
            r"Le pilote du scooter entend son propre klaxon.",
            r"Un cycliste roule vers une cloche d'église qui sonne.",
            r"Un passant immobile entend la musique d'un camion de glaces qui s'éloigne de lui.",
            r"Un conducteur entend le klaxon de la voiture qui le précède ; les deux voitures roulent à la même vitesse.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Critère** : le son perçu est plus aigu quand l'émetteur et le récepteur se **rapprochent**, plus grave quand ils s'éloignent ; sans mouvement relatif, il n'y a aucun décalage (figure).
2. **Scooter et piéton** : la distance diminue, le son est plus aigu. **Cycliste et cloche** : c'est le récepteur qui bouge, mais la distance diminue aussi : plus aigu.
3. **Camion de glaces** : la distance augmente, le son est plus grave.
4. **Pilote** et **voitures à la même vitesse** : la distance entre l'émetteur et le récepteur reste constante : aucun décalage.

::: resultat
Plus aigu : le piéton qui voit arriver le scooter et le cycliste qui roule vers la cloche.
:::

::: attention Erreur fréquente
Croire qu'il suffit qu'il y ait du mouvement : seul compte le mouvement **relatif** de l'émetteur et du récepteur. Le pilote se déplace avec son klaxon et l'entend toujours à la même hauteur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Les fronts d'onde d'un émetteur en mouvement",
        "partie": "Le constat",
        "enonce": r"Un émetteur (point orange) se déplace vers la droite à vitesse constante, inférieure à la vitesse de l'onde (flèche). Les cercles représentent des crêtes émises à intervalles de temps réguliers. Quelle figure est correcte ?",
        "choix_figures": ["a3_a", "a3_b", "a3_c", "a3_d"],
        "bonne": 0,
        "explication": r"""1. **Construction** : chaque crête est un cercle centré sur la position qu'occupait l'émetteur **au moment où il l'a émise** ; la plus ancienne est la plus grande.
2. **Mouvement vers la droite** : plus une crête est ancienne, plus son centre est loin à gauche, derrière l'émetteur (figure, petits points).
3. **Conséquence** : devant l'émetteur, les crêtes sont resserrées ; derrière lui, elles sont espacées. Comme $v_{\mathrm{E}} \lt v$, l'émetteur reste à l'intérieur de toutes les crêtes.
4. **Les autres figures** : des cercles concentriques correspondent à un émetteur immobile ; des crêtes resserrées à gauche, à un émetteur qui irait vers la gauche ; des cercles qui se touchent tous au niveau de l'émetteur, au cas limite $v_{\mathrm{E}} = v$ (« mur du son »).

::: resultat
La figure où les crêtes sont resserrées devant l'émetteur, à droite, et espacées derrière lui, l'émetteur restant à l'intérieur de tous les cercles.
:::

::: attention Erreur fréquente
Centrer toutes les crêtes sur la position **actuelle** de l'émetteur : on obtient des cercles concentriques, comme s'il était immobile. Chaque crête garde pour centre son point d'émission.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La sirène de police",
        "partie": "Établir l’expression du décalage",
        "enonce": r"Une voiture de police roule à $81\ \mathrm{km\cdot h^{-1}}$ vers un piéton immobile ; sa sirène émet un son de fréquence $f_{\mathrm{E}} = 635\ \mathrm{Hz}$ (figure). La vitesse du son vaut $v = 340\ \mathrm{m\cdot s^{-1}}$. Calculer la fréquence $f_{\mathrm{R}}$ perçue par le piéton, en hertz.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["680"],
        "placeholder": "en Hz",
        "tolerance": 1,
        "acceptees": ["680", "680,0", "679.9"],
        "refusees": ["596", "834", "635"],
        "explication": r"""1. **Conversion** : $v_{\mathrm{E}} = \dfrac{81}{3{,}6} = 22{,}5\ \mathrm{m\cdot s^{-1}}$.
2. **Expression** : la sirène s'approche du piéton, donc $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v - v_{\mathrm{E}}}$.
3. **Calcul** : $f_{\mathrm{R}} = 635 \times \dfrac{340}{340 - 22{,}5} = 635 \times \dfrac{340}{317{,}5} = 680\ \mathrm{Hz}$.
4. **Interprétation** (figure) : devant la voiture, les crêtes ne sont plus espacées que de $\lambda_{\mathrm{R}} = (v - v_{\mathrm{E}})\,T_{\mathrm{E}} = \dfrac{317{,}5}{635} = 0{,}500\ \mathrm{m}$, au lieu de $0{,}535\ \mathrm{m}$ à l'arrêt : elles arrivent plus souvent.
5. **Contrôle** : $680 \gt 635$ : à l'approche, le son est bien plus aigu.

::: resultat
$f_{\mathrm{R}} = 680\ \mathrm{Hz}$.
:::

::: attention Erreur fréquente
Laisser la vitesse en $\mathrm{km\cdot h^{-1}}$ : $635 \times \dfrac{340}{340 - 81} \approx 834\ \mathrm{Hz}$, un décalage beaucoup trop grand. Se tromper de signe donne $596\ \mathrm{Hz}$, un son plus grave : impossible à l'approche.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le bateau qui s'éloigne",
        "partie": "Établir l’expression du décalage",
        "enonce": r"Un bateau de sauvetage s'éloigne du quai en ligne droite, à vitesse constante, en actionnant sa corne de brume, qui émet un son de fréquence $f_{\mathrm{E}} = 504\ \mathrm{Hz}$. Sur le quai, une personne immobile perçoit $f_{\mathrm{R}} = 480\ \mathrm{Hz}$ (figure). La vitesse du son vaut $v = 340\ \mathrm{m\cdot s^{-1}}$. Calculer la vitesse $v_{\mathrm{E}}$ du bateau, en $\mathrm{m\cdot s^{-1}}$.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["17"],
        "placeholder": "en m/s",
        "tolerance": 0.2,
        "acceptees": ["17", "17,0", "17.0"],
        "refusees": ["16.2", "16,2", "61", "24"],
        "explication": r"""1. **Expression** : le bateau s'éloigne, donc $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v + v_{\mathrm{E}}}$.
2. **Isoler** $v + v_{\mathrm{E}}$ : $f_{\mathrm{R}}\,(v + v_{\mathrm{E}}) = f_{\mathrm{E}}\,v$, donc $v + v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{E}}}{f_{\mathrm{R}}}$ et $v_{\mathrm{E}} = v\left(\dfrac{f_{\mathrm{E}}}{f_{\mathrm{R}}} - 1\right)$.
3. **Calcul** : $v_{\mathrm{E}} = 340 \times \left(\dfrac{504}{480} - 1\right) = 340 \times 0{,}05 = 17{,}0\ \mathrm{m\cdot s^{-1}}$.
4. **Contrôle** (figure) : sur la courbe de l'éloignement, $480\ \mathrm{Hz}$ correspond bien à $17\ \mathrm{m\cdot s^{-1}}$, soit environ $61\ \mathrm{km\cdot h^{-1}}$ : la vitesse d'un bateau rapide.

::: resultat
$v_{\mathrm{E}} = 17{,}0\ \mathrm{m\cdot s^{-1}}$ (environ $61\ \mathrm{km\cdot h^{-1}}$).
:::

::: attention Erreur fréquente
Diviser par la mauvaise fréquence : $v\,\dfrac{f_{\mathrm{E}} - f_{\mathrm{R}}}{f_{\mathrm{E}}} \approx 16{,}2\ \mathrm{m\cdot s^{-1}}$. On isole $v + v_{\mathrm{E}}$ à partir de l'expression de l'éloignement, au lieu d'adapter de mémoire la formule de l'approche.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : des applications variées
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une raie déplacée",
        "partie": "Des applications variées",
        "enonce": r"Au laboratoire, une raie de l'hydrogène a pour longueur d'onde $486{,}1\ \mathrm{nm}$. Dans la lumière d'une étoile, on l'observe à $485{,}9\ \mathrm{nm}$. On peut en conclure que l'étoile s'éloigne de la Terre.",
        "reponse": False,
        "explication": r"""1. **Comparaison** : $485{,}9\ \mathrm{nm} \lt 486{,}1\ \mathrm{nm}$ : la raie est décalée vers les **courtes** longueurs d'onde, c'est-à-dire vers le bleu (figure).
2. **Interprétation** : une longueur d'onde plus courte correspond à une fréquence perçue plus grande : la source et l'observateur se rapprochent.
3. **Ordre de grandeur** : $\dfrac{v}{c} = \dfrac{0{,}2}{486{,}1} \approx 4 \times 10^{-4}$, d'où $v \approx 1{,}2 \times 10^{5}\ \mathrm{m\cdot s^{-1}}$, soit environ $120\ \mathrm{km\cdot s^{-1}}$.

::: resultat
Faux : la raie est décalée vers le bleu, l'étoile **s'approche** de la Terre.
:::

::: attention Erreur fréquente
Associer automatiquement « astre » et « décalage vers le rouge » : ce décalage concerne les galaxies lointaines, qui s'éloignent. Une étoile peut aussi bien s'approcher ; sa raie est alors décalée vers le bleu.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Quelle expression pour quelle situation ?",
        "partie": "Des applications variées",
        "enonce": r"Associer chaque situation à l'expression qui lui convient ($u$ : vitesse de l'objet en mouvement ; $v$ : vitesse du son dans l'air ; $v_{\mathrm{us}}$ : vitesse des ultrasons dans les tissus ; $c$ : vitesse de la lumière).",
        "gauche": [
            r"Radar routier : décalage de l'onde réfléchie par une voiture",
            r"Échographie Doppler : décalage des ultrasons réfléchis par le sang, dans l'axe de l'écoulement",
            r"Galaxie qui s'éloigne : décalage relatif d'une raie de son spectre",
            r"Sirène qui s'approche d'un piéton immobile : fréquence perçue",
        ],
        "droite": [
            r"$\Delta f = \dfrac{2\,f_{\mathrm{E}}\,u}{c}$",
            r"$|\Delta f| = \dfrac{2\,f_{\mathrm{E}}\,u}{v_{\mathrm{us}}}$",
            r"$\dfrac{\Delta\lambda}{\lambda} = \dfrac{u}{c}$",
            r"$f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v - u}$",
        ],
        "explication": r"""1. **Vitesse de l'onde** : le radar et la lumière sont des ondes électromagnétiques, qui se propagent à $c$ ; les ultrasons se propagent à $v_{\mathrm{us}}$ dans les tissus ; le son de la sirène, à $v$ dans l'air.
2. **Réflexion sur un objet mobile** (radar, échographie) : l'effet Doppler joue deux fois, l'objet étant d'abord récepteur puis émetteur : d'où le facteur $2$.
3. **Lumière d'un astre** : la source elle-même se déplace, le décalage n'a lieu qu'une fois : $\dfrac{\Delta\lambda}{\lambda} = \dfrac{u}{c}$.
4. **Sirène** : émetteur mobile qui s'approche d'un récepteur fixe : $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v - u}$.

::: resultat
Radar : $\Delta f = \dfrac{2 f_{\mathrm{E}} u}{c}$ ; échographie : $|\Delta f| = \dfrac{2 f_{\mathrm{E}} u}{v_{\mathrm{us}}}$ ; galaxie : $\dfrac{\Delta\lambda}{\lambda} = \dfrac{u}{c}$ ; sirène : $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v}{v - u}$.
:::

::: attention Erreur fréquente
Mettre un facteur $2$ pour la galaxie : il n'apparaît que pour une onde **réfléchie** par l'objet en mouvement, décalée une fois à la réception et une fois au renvoi.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Excès de vitesse ?",
        "partie": "Des applications variées",
        "enonce": r"Un radar émet une onde de fréquence $f_{\mathrm{E}} = 34{,}7\ \mathrm{GHz}$ vers une voiture qui s'approche (figure). L'onde réfléchie revient décalée de $\Delta f = 4{,}90\ \mathrm{kHz}$. Le décalage vaut $\Delta f = \dfrac{2\,f_{\mathrm{E}}\,u}{c}$, où $u$ est la vitesse de la voiture et $c = 3{,}00 \times 10^{8}\ \mathrm{m\cdot s^{-1}}$. La vitesse est limitée à $70\ \mathrm{km\cdot h^{-1}}$. Calculer la vitesse de la voiture, en $\mathrm{km\cdot h^{-1}}$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["76"],
        "placeholder": "en km/h",
        "tolerance": 1,
        "acceptees": ["76", "76,2", "76.3"],
        "refusees": ["21.2", "153", "38", "70"],
        "explication": r"""1. **Isoler** $u$ : $u = \dfrac{\Delta f\,c}{2\,f_{\mathrm{E}}}$.
2. **Calcul en unités SI** : $u = \dfrac{4{,}90 \times 10^{3} \times 3{,}00 \times 10^{8}}{2 \times 34{,}7 \times 10^{9}} \approx 21{,}2\ \mathrm{m\cdot s^{-1}}$.
3. **Conversion** : $21{,}2 \times 3{,}6 \approx 76\ \mathrm{km\cdot h^{-1}}$.
4. **Conclusion** (figure) : à $70\ \mathrm{km\cdot h^{-1}}$, le décalage ne serait que de $4{,}50\ \mathrm{kHz}$ ; avec $4{,}90\ \mathrm{kHz}$, la voiture dépasse la limite.

::: resultat
$u \approx 76\ \mathrm{km\cdot h^{-1}}$ : la voiture est en excès de vitesse.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ : on trouve $153\ \mathrm{km\cdot h^{-1}}$. L'onde est décalée une première fois quand la voiture la reçoit, une seconde fois quand elle la renvoie. Oublier la conversion donne $21{,}2$, une valeur en $\mathrm{m\cdot s^{-1}}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "La vitesse d'une galaxie",
        "partie": "Des applications variées",
        "enonce": r"Dans le spectre d'une galaxie, la raie de l'hydrogène de longueur d'onde $486{,}1\ \mathrm{nm}$ au laboratoire est observée à $490{,}0\ \mathrm{nm}$ (figure). Avec $\dfrac{\Delta\lambda}{\lambda} = \dfrac{v}{c}$ et $c = 3{,}00 \times 10^{5}\ \mathrm{km\cdot s^{-1}}$, que peut-on dire de cette galaxie ?",
        "figure": "b4_enonce",
        "choix": [
            r"Elle s'éloigne de nous à environ $2{,}4 \times 10^{3}\ \mathrm{km\cdot s^{-1}}$.",
            r"Elle s'approche de nous à environ $2{,}4 \times 10^{3}\ \mathrm{km\cdot s^{-1}}$.",
            r"Elle s'éloigne de nous à environ $2{,}4 \times 10^{6}\ \mathrm{km\cdot s^{-1}}$.",
            r"Elle s'éloigne de nous à environ $3{,}7 \times 10^{7}\ \mathrm{km\cdot s^{-1}}$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Décalage** : $\Delta\lambda = 490{,}0 - 486{,}1 = 3{,}9\ \mathrm{nm}$. Il est positif : la raie est décalée vers les grandes longueurs d'onde, vers le rouge ; la galaxie s'éloigne (figure).
2. **Vitesse** : $v = c\,\dfrac{\Delta\lambda}{\lambda} = 3{,}00 \times 10^{5} \times \dfrac{3{,}9}{486{,}1} \approx 2{,}4 \times 10^{3}\ \mathrm{km\cdot s^{-1}}$.
3. **Contrôle** : $v \ll c$, l'expression approchée est valable ; les deux valeurs supérieures à $c$ sont impossibles.
4. **Les autres réponses** : $2{,}4 \times 10^{6}$ est la vitesse en $\mathrm{m\cdot s^{-1}}$ recopiée avec la mauvaise unité ; $3{,}7 \times 10^{7}$ vient du rapport $\dfrac{\lambda}{\Delta\lambda}$ écrit à l'envers.

::: resultat
La galaxie s'éloigne de nous à environ $2{,}4 \times 10^{3}\ \mathrm{km\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Inverser le rapport ou mélanger $\mathrm{m\cdot s^{-1}}$ et $\mathrm{km\cdot s^{-1}}$ : une vitesse supérieure à $c = 3{,}00 \times 10^{5}\ \mathrm{km\cdot s^{-1}}$ doit alerter aussitôt. (Diviser par la longueur d'onde observée au lieu de celle du laboratoire ne change presque rien : $2{,}39 \times 10^{3}\ \mathrm{km\cdot s^{-1}}$.)
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "L'échographie Doppler",
        "partie": "Des applications variées",
        "enonce": r"Une sonde d'échographie émet des ultrasons de fréquence $f_{\mathrm{E}} = 7{,}5\ \mathrm{MHz}$ dans l'axe d'une artère. Les ultrasons réfléchis par les globules rouges reviennent avec un décalage $\Delta f = -6{,}0\ \mathrm{kHz}$. Les ultrasons se propagent à $v_{\mathrm{us}} = 1\,540\ \mathrm{m\cdot s^{-1}}$ dans les tissus, et $|\Delta f| = \dfrac{2\,f_{\mathrm{E}}\,u}{v_{\mathrm{us}}}$. Calculer la vitesse $u$ du sang, en $\mathrm{m\cdot s^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0.62"],
        "placeholder": "en m/s",
        "tolerance": 0.01,
        "acceptees": ["0,62", "0.616", "0,616"],
        "refusees": ["1.23", "0.14", "1,2"],
        "explication": r"""1. **Isoler** $u$ : $u = \dfrac{|\Delta f|\,v_{\mathrm{us}}}{2\,f_{\mathrm{E}}}$.
2. **Calcul** : $u = \dfrac{6{,}0 \times 10^{3} \times 1\,540}{2 \times 7{,}5 \times 10^{6}} \approx 0{,}62\ \mathrm{m\cdot s^{-1}}$.
3. **Sens** : $\Delta f \lt 0$, la fréquence reçue est plus basse : les globules rouges s'éloignent de la sonde. L'onde est décalée deux fois, à la réception par le globule puis à son renvoi (figure).
4. **Contrôle** : moins de $1\ \mathrm{m\cdot s^{-1}}$, c'est bien l'ordre de grandeur de la vitesse du sang.

::: resultat
$u \approx 0{,}62\ \mathrm{m\cdot s^{-1}}$ ; le sang s'éloigne de la sonde.
:::

::: attention Erreur fréquente
Prendre la vitesse du son dans l'air, $340\ \mathrm{m\cdot s^{-1}}$ : on trouve $0{,}14\ \mathrm{m\cdot s^{-1}}$. Les ultrasons se propagent dans les tissus, à $1\,540\ \mathrm{m\cdot s^{-1}}$. Oublier le facteur $2$ donne $1{,}2\ \mathrm{m\cdot s^{-1}}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : calculer et mesurer un décalage
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Buzzer grave ou aigu ?",
        "partie": "Mesurer un décalage Doppler au lycée",
        "enonce": r"Pour mesurer par effet Doppler la vitesse d'un chariot qui roule à environ $0{,}80\ \mathrm{m\cdot s^{-1}}$, avec une application qui donne les fréquences à $1\ \mathrm{Hz}$ près, il vaut mieux fixer sur le chariot un buzzer de $400\ \mathrm{Hz}$ plutôt qu'un buzzer de $6\,000\ \mathrm{Hz}$.",
        "reponse": False,
        "explication": r"""1. **Ordre de grandeur du décalage** : $|\Delta f| \approx f_{\mathrm{E}}\,\dfrac{v_{\mathrm{E}}}{v}$ ($v = 343\ \mathrm{m\cdot s^{-1}}$) : il est proportionnel à la fréquence émise.
2. **Buzzer de $400\ \mathrm{Hz}$** : $\Delta f \approx 400 \times \dfrac{0{,}80}{343} \approx 0{,}9\ \mathrm{Hz}$, plus petit que l'incertitude de $1\ \mathrm{Hz}$ (figure, en haut).
3. **Buzzer de $6\,000\ \mathrm{Hz}$** : $\Delta f \approx 14\ \mathrm{Hz}$, quinze fois plus ; l'incertitude relative n'est plus que d'environ $\dfrac{1}{14} \approx 7\ \%$ (figure, en bas).

::: resultat
Faux : il faut le buzzer **aigu** de $6\,000\ \mathrm{Hz}$ ; avec $400\ \mathrm{Hz}$, le décalage est noyé dans l'incertitude.
:::

::: attention Erreur fréquente
Penser qu'un son grave « porte mieux » et se mesure donc mieux : c'est le décalage, proportionnel à $f_{\mathrm{E}}$, qui doit être grand devant l'incertitude de mesure.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le protocole au smartphone",
        "partie": "Mesurer un décalage Doppler au lycée",
        "enonce": r"On veut mesurer la vitesse du chariot par effet Doppler, puis la contrôler (figure). Remettre les étapes dans l'ordre.",
        "figure": "c2_enonce",
        "etapes": [
            r"Enregistrer le buzzer immobile et relever le pic du spectre : $f_{\mathrm{E}}$",
            r"Lancer ensuite le chariot vers le smartphone et attendre qu'il roule à vitesse constante",
            r"Pendant l'approche à vitesse constante, relever le pic du spectre : $f_{\mathrm{R}}$",
            r"Calculer $v_{\mathrm{E}} = v\left(1 - \dfrac{f_{\mathrm{E}}}{f_{\mathrm{R}}}\right)$ avec la vitesse du son à la température de la salle",
            r"Comparer à la vitesse $\dfrac{AB}{\Delta t}$ obtenue en chronométrant le passage entre les repères A et B",
        ],
        "explication": r"""1. **Fréquence émise** : on la mesure buzzer immobile, sans aucun décalage : c'est la référence.
2. **Mise en mouvement** : on attend la vitesse constante ; pendant l'accélération, la fréquence perçue varie.
3. **Fréquence reçue** : relevée pendant l'approche, à vitesse constante.
4. **Calcul** : $v_{\mathrm{E}} = v\left(1 - \dfrac{f_{\mathrm{E}}}{f_{\mathrm{R}}}\right)$, avec $v$ à la température de la salle ($343\ \mathrm{m\cdot s^{-1}}$ à $20\ \mathrm{^\circ C}$).
5. **Contrôle** : une mesure indépendante, $\dfrac{AB}{\Delta t}$, valide le résultat.

::: resultat
$f_{\mathrm{E}}$ à l'arrêt, mise en mouvement, $f_{\mathrm{R}}$ à vitesse constante, calcul de $v_{\mathrm{E}}$, comparaison au chronométrage.
:::

::: attention Erreur fréquente
Relever $f_{\mathrm{R}}$ dès le départ du chariot : il accélère encore, sa vitesse n'est pas constante et la fréquence relevée ne correspond à aucune vitesse précise.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un récepteur en mouvement",
        "partie": "Établir l’expression du décalage",
        "enonce": r"Un automobiliste roule, vitre ouverte, à $45\ \mathrm{km\cdot h^{-1}}$ vers un passage à niveau dont la sonnerie fixe émet un son de fréquence $f_{\mathrm{E}} = 1\,200\ \mathrm{Hz}$ (figure). Pour un récepteur qui s'approche d'un émetteur fixe, $f_{\mathrm{R}} = f_{\mathrm{E}}\,\dfrac{v + v_{\mathrm{R}}}{v}$, avec $v = 340\ \mathrm{m\cdot s^{-1}}$. Calculer la fréquence perçue par l'automobiliste, en hertz.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["1 244"],
        "placeholder": "en Hz",
        "tolerance": 1,
        "acceptees": ["1244", "1 244", "1244,1"],
        "refusees": ["1246", "1359", "1200"],
        "explication": r"""1. **Conversion** : $v_{\mathrm{R}} = \dfrac{45}{3{,}6} = 12{,}5\ \mathrm{m\cdot s^{-1}}$.
2. **Calcul** : $f_{\mathrm{R}} = 1\,200 \times \dfrac{340 + 12{,}5}{340} \approx 1\,244\ \mathrm{Hz}$.
3. **Interprétation** (figure, à l'échelle) : en $10\ \mathrm{ms}$, une voiture arrêtée recevrait les crêtes contenues dans $3{,}40\ \mathrm{m}$, soit $12$ longueurs d'onde ; en roulant, elle va au-devant d'elles et balaie $3{,}525\ \mathrm{m}$, soit $12{,}44$ longueurs d'onde : $1\,244$ crêtes par seconde.
4. **Contrôle** : l'automobiliste s'approche de la sonnerie, le son perçu est plus aigu.

::: resultat
$f_{\mathrm{R}} \approx 1\,244\ \mathrm{Hz}$.
:::

::: attention Erreur fréquente
Utiliser l'expression de l'émetteur mobile : $1\,200 \times \dfrac{340}{340 - 12{,}5} \approx 1\,246\ \mathrm{Hz}$. Aux faibles vitesses l'écart est petit, mais les deux situations sont différentes : on utilise l'expression fournie. Oublier la conversion donne $1\,359\ \mathrm{Hz}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Le programme Python",
        "partie": "Établir l’expression du décalage",
        "enonce": r"""Un buzzer de $800\ \mathrm{Hz}$ s'approche d'un micro ; la vitesse du son vaut $343\ \mathrm{m\cdot s^{-1}}$. Le programme suivant affiche, pour trois vitesses, l'écart entre la fréquence perçue et la fréquence émise. Quelle est la dernière ligne affichée ?

```python
fE, v = 800, 343
for vE in [5, 15, 25]:
    fa = fE * v / (v - vE)
    print(vE, round(fa - fE))
```""",
        "choix": [r"`25 63`", r"`25 58`", r"`25 -54`", r"`25 863`"],
        "bonne": 0,
        "explication": r"""1. **La boucle** calcule, pour chaque vitesse, $f_{\mathrm{a}} = f_{\mathrm{E}}\,\dfrac{v}{v - v_{\mathrm{E}}}$ (émetteur qui s'approche), puis affiche l'écart $f_{\mathrm{a}} - f_{\mathrm{E}}$ arrondi à l'unité.
2. **Dernier passage** ($v_{\mathrm{E}} = 25$) : $f_{\mathrm{a}} = 800 \times \dfrac{343}{318} \approx 862{,}9\ \mathrm{Hz}$, d'où un écart de $62{,}9$, arrondi à $63$.
3. **Les trois lignes** : `5 12`, `15 37`, `25 63` (figure : les points sont sur la courbe exacte, au-dessus de la droite de l'approximation).
4. **Les autres réponses** : $58$ est l'approximation $f_{\mathrm{E}}\,\dfrac{v_{\mathrm{E}}}{v}$, que le programme ne calcule pas ; $-54$ correspond à l'éloignement ; $863$ est $f_{\mathrm{a}}$ lui-même.

::: resultat
La dernière ligne affichée est `25 63`.
:::

::: attention Erreur fréquente
Croire le décalage exactement proportionnel à la vitesse : pour $5\ \mathrm{m\cdot s^{-1}}$ on obtient $12$, mais pour une vitesse cinq fois plus grande on obtient $63$, et non $5 \times 12 = 60$ ; à l'approche, l'écart grandit plus vite que la vitesse.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La précision de la mesure",
        "partie": "Mesurer un décalage Doppler au lycée",
        "enonce": r"Un chariot roule à environ $0{,}50\ \mathrm{m\cdot s^{-1}}$ vers un smartphone ; il porte un buzzer de $3\,430\ \mathrm{Hz}$. L'application donne la fréquence reçue à $1\ \mathrm{Hz}$ près ; $v = 343\ \mathrm{m\cdot s^{-1}}$. Estimer l'incertitude relative sur la vitesse mesurée, en pourcentage.",
        "nature": "nombre",
        "reponses": ["20"],
        "placeholder": "en %",
        "tolerance": 1,
        "acceptees": ["20", "20,0", "20.0"],
        "refusees": ["0.03", "5", "2"],
        "explication": r"""1. **Décalage attendu** : $\Delta f \approx f_{\mathrm{E}}\,\dfrac{v_{\mathrm{E}}}{v} = 3\,430 \times \dfrac{0{,}50}{343} = 5{,}0\ \mathrm{Hz}$ (le calcul exact donne $5{,}01\ \mathrm{Hz}$).
2. **Proportionnalité** : aux faibles vitesses, $v_{\mathrm{E}} \approx v\,\dfrac{\Delta f}{f_{\mathrm{E}}}$ : l'erreur relative sur $\Delta f$ se retrouve sur $v_{\mathrm{E}}$.
3. **Incertitude relative** : $\dfrac{1}{5{,}0} = 0{,}20$, soit $20\ \%$ : $v_{\mathrm{E}}$ est seulement connue entre $0{,}40$ et $0{,}60\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
Environ $20\ \%$ : la mesure est peu précise ; un buzzer plus aigu ou un chariot plus rapide l'améliorerait.
:::

::: attention Erreur fréquente
Rapporter l'incertitude à la fréquence elle-même : $\dfrac{1}{3\,430} \approx 0{,}03\ \%$ semble excellent, mais c'est le **décalage** de $5\ \mathrm{Hz}$ qu'il faut mesurer, et $1\ \mathrm{Hz}$ sur $5\ \mathrm{Hz}$, c'est $20\ \%$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice454", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le constat et l'expression du décalage",
        "intro": "Sens du décalage, fronts d'onde, fréquence perçue à l'approche et vitesse d'un émetteur qui s'éloigne.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Des applications variées",
        "intro": "Spectres des étoiles et des galaxies, radar routier, échographie Doppler : choisir et utiliser la bonne expression.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculer et mesurer un décalage",
        "intro": "Protocole au smartphone, choix du buzzer et précision, récepteur en mouvement, programme Python.",
        "duree": 8,
        "parties": [_P[1], _P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
