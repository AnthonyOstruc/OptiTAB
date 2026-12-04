# -*- coding: utf-8 -*-
"""Quiz du chapitre « Transferts thermiques et bilans » (physique-chimie Terminale, notion 451).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (parois à l'échelle, profils de température calculés depuis R = e/(λS), courbes de
Newton calculées, bilans radiatifs à l'échelle). Vérifications : verif_quiz.py. Parties = sections du cours
(cours_452.txt).
Données différentes du cours (mur en béton de 10 m², laine de verre de 10 cm, carrelage, café de 0,25 kg, Euler,
Soleil, Terre 340 / 238 / 255 K) et des exercices (manche, radiateur, cheminée, mur de briques, polystyrène, thé,
corps humain, maison la nuit, albédo des glaces, bouteille isotherme) : doudoune, lampe chauffante, astronaute,
quatre parois de 1 m², vitre simple, double vitrage, canette, bouillotte, pièce en aluminium, brasero, neige et
toundra, Mars, refuge de montagne.
"""

_CHAPITRE = {
    "notion": 451,
    "titre": "Transferts thermiques et bilans",
    "parties": [
        "Les trois modes de transfert thermique",
        "Flux thermique et résistance thermique",
        "Évolution de la température d’un système",
        "Bilan d’énergie de la Terre",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : modes de transfert, flux et résistance
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pourquoi une doudoune tient chaud",
        "partie": "Les trois modes de transfert thermique",
        "enonce": r"Une doudoune ne produit aucune énergie : elle tient chaud parce que l'air emprisonné entre les plumes, immobile, conduit très mal la chaleur et ne peut pas l'emporter par convection.",
        "reponse": True,
        "explication": r"""1. **Sens du transfert** : le corps, à $33\ ^\circ\mathrm{C}$ en surface, cède de l'énergie à l'air froid ; un vêtement ne crée pas d'énergie, il **ralentit** ce transfert.
2. **Convection supprimée** : l'air est emprisonné dans de petites cellules entre les plumes ; il ne peut pas circuler, donc il n'emporte pas l'énergie par déplacement de matière (figure).
3. **Conduction très faible** : l'air immobile est un très mauvais conducteur ($\lambda \approx 0{,}025\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$) ; le flux qui traverse la doudoune est donc faible.

::: resultat
Vrai : la doudoune est un isolant ; elle diminue le flux thermique cédé par le corps, sans produire d'énergie.
:::

::: attention Erreur fréquente
Dire qu'un vêtement « donne de la chaleur » : il ne fait que freiner le transfert thermique du corps, plus chaud, vers l'extérieur, plus froid.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Reconnaître le rayonnement",
        "partie": "Les trois modes de transfert thermique",
        "enonce": r"Dans quelles situations l'énergie est-elle transférée **principalement par rayonnement** ?",
        "choix": [
            r"Une lampe chauffante infrarouge réchauffe la peau d'une personne placée à un mètre",
            r"Une cuillère en métal plongée dans une soupe chaude devient brûlante au bout du manche",
            r"L'air soufflé par un sèche-cheveux réchauffe les cheveux",
            r"Un astronaute en sortie dans l'espace est réchauffé du côté éclairé par le Soleil",
            r"Un fer à repasser chaud défroisse une chemise",
        ],
        "bonnes": [0, 3],
        "explication": r"""On applique la méthode du cours, question par question.
1. **Déplacement de fluide ?** L'air chaud du sèche-cheveux transporte l'énergie en se déplaçant : **convection**.
2. **Contact ou solide traversé ?** La cuillère conduit l'énergie de proche en proche jusqu'au manche ; le fer touche la chemise : **conduction**.
3. **À distance, sans contact ?** La lampe chauffe la peau à un mètre, sans que l'air serve d'intermédiaire ; l'astronaute est dans le vide, où ni conduction ni convection ne sont possibles : **rayonnement**.

::: resultat
Rayonnement : la lampe chauffante et l'astronaute éclairé par le Soleil.
:::

::: attention Erreur fréquente
Croire qu'il faut de l'air pour transmettre la chaleur : le rayonnement, onde électromagnétique, se propage même dans le vide ; c'est ainsi que l'énergie du Soleil nous parvient.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Quelle paroi laisse passer le plus grand flux ?",
        "partie": "Flux thermique et résistance thermique",
        "enonce": r"Quatre parois de même surface $S = 1\ \mathrm{m^2}$ séparent les mêmes températures. Laquelle laisse passer le plus grand flux thermique ? (Conductivités en $\mathrm{W\cdot m^{-1}\cdot K^{-1}}$.)",
        "choix": [
            r"Un mur en béton de $25\ \mathrm{cm}$ ($\lambda = 1{,}75$)",
            r"Une vitre de $4\ \mathrm{mm}$ ($\lambda = 1{,}0$)",
            r"Une cloison en bois de $5\ \mathrm{cm}$ ($\lambda = 0{,}15$)",
            r"Un panneau de laine de verre de $8\ \mathrm{cm}$ ($\lambda = 0{,}040$)",
        ],
        "bonne": 1,
        "explication": r"""1. **Formule** : $\Phi = \dfrac{T_1 - T_2}{R_{\mathrm{th}}}$ avec $R_{\mathrm{th}} = \dfrac{e}{\lambda\,S}$, donc $\Phi = \dfrac{\lambda\,S}{e}\,(T_1 - T_2)$.
2. **Comparer $\dfrac{\lambda}{e}$** (même $S$, même écart), épaisseurs en mètres :
   - béton : $\dfrac{1{,}75}{0{,}25} = 7\ \mathrm{W\cdot K^{-1}}$ ;
   - vitre : $\dfrac{1{,}0}{0{,}004} = 250\ \mathrm{W\cdot K^{-1}}$ ;
   - bois : $\dfrac{0{,}15}{0{,}05} = 3\ \mathrm{W\cdot K^{-1}}$ ;
   - laine de verre : $\dfrac{0{,}040}{0{,}08} = 0{,}5\ \mathrm{W\cdot K^{-1}}$.
3. **Conclusion** : la vitre, très mince, a la plus petite résistance thermique (figure, épaisseurs à l'échelle).

::: resultat
La vitre de $4\ \mathrm{mm}$ : $250\ \mathrm{W}$ par kelvin d'écart, 35 fois plus que le mur en béton.
:::

::: attention Erreur fréquente
Ne regarder que la conductivité : le béton conduit mieux que le verre, mais il est plus de 60 fois plus épais. Le flux dépend du rapport $\dfrac{\lambda}{e}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le flux à travers une vitre",
        "partie": "Flux thermique et résistance thermique",
        "enonce": r"Une vitre simple ($S = 1{,}5\ \mathrm{m^2}$, épaisseur $e = 4{,}0\ \mathrm{mm}$, $\lambda = 1{,}0\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$) a sa face intérieure à $9{,}0\ ^\circ\mathrm{C}$ et sa face extérieure à $8{,}5\ ^\circ\mathrm{C}$ (figure). Calculer le flux thermique qui la traverse, en watts.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["188"],
        "placeholder": "en W",
        "tolerance": 2,
        "acceptees": ["187,5", "188", "187"],
        "refusees": ["1.9", "0.19", "125"],
        "explication": r"""1. **Convertir** : $e = 4{,}0\ \mathrm{mm} = 4{,}0 \times 10^{-3}\ \mathrm{m}$.
2. **Résistance thermique** : $R_{\mathrm{th}} = \dfrac{e}{\lambda\,S} = \dfrac{4{,}0 \times 10^{-3}}{1{,}0 \times 1{,}5} \approx 2{,}67 \times 10^{-3}\ \mathrm{K\cdot W^{-1}}$.
3. **Flux** : $\Phi = \dfrac{T_1 - T_2}{R_{\mathrm{th}}} = \dfrac{9{,}0 - 8{,}5}{2{,}67 \times 10^{-3}} \approx 188\ \mathrm{W}$, de l'intérieur vers l'extérieur (figure).
4. **Interpréter** : un demi-degré d'écart suffit, tant la vitre est mince ; les faces de la vitre sont presque à la même température, et l'essentiel de l'écart entre la pièce et le dehors se fait dans l'air proche des faces.

::: resultat
$\Phi \approx 188\ \mathrm{W}$ (exactement $187{,}5\ \mathrm{W}$).
:::

::: attention Erreur fréquente
Laisser l'épaisseur en millimètres ($0{,}19\ \mathrm{W}$) ou en centimètres ($1{,}9\ \mathrm{W}$) : $R_{\mathrm{th}} = \dfrac{e}{\lambda S}$ s'utilise avec $e$ en mètres. Oublier la surface donne $125\ \mathrm{W}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Où se fait la chute de température dans un double vitrage ?",
        "partie": "Flux thermique et résistance thermique",
        "enonce": r"Un double vitrage de surface $S = 1{,}5\ \mathrm{m^2}$ est formé de deux vitres de $4\ \mathrm{mm}$ ($\lambda = 1{,}0\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$) séparées par $16\ \mathrm{mm}$ d'air immobile ($\lambda = 0{,}025\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$). Sa face intérieure est à $18\ ^\circ\mathrm{C}$, sa face extérieure à $2\ ^\circ\mathrm{C}$ (figure). Calculer l'écart de température entre les deux faces de la lame d'air, en kelvins.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["15.8"],
        "placeholder": "en K",
        "tolerance": 0.25,
        "acceptees": ["15,8", "15.8", "16"],
        "refusees": ["5.3", "37", "1.2", "0.1"],
        "explication": r"""1. **Résistance de chaque couche** (épaisseurs en mètres) :
   - une vitre : $R_{\mathrm{v}} = \dfrac{0{,}004}{1{,}0 \times 1{,}5} \approx 2{,}67 \times 10^{-3}\ \mathrm{K\cdot W^{-1}}$ ;
   - la lame d'air : $R_{\mathrm{a}} = \dfrac{0{,}016}{0{,}025 \times 1{,}5} \approx 0{,}427\ \mathrm{K\cdot W^{-1}}$.
2. **Couches accolées** : les résistances s'ajoutent, $R = 2\,R_{\mathrm{v}} + R_{\mathrm{a}} \approx 0{,}432\ \mathrm{K\cdot W^{-1}}$.
3. **Flux** (le même dans les trois couches) : $\Phi = \dfrac{18 - 2}{0{,}432} \approx 37\ \mathrm{W}$.
4. **Écart dans l'air** : $\Delta T_{\mathrm{a}} = R_{\mathrm{a}}\,\Phi \approx 0{,}427 \times 37{,}0 \approx 15{,}8\ \mathrm{K}$ ; chaque vitre ne porte que $0{,}1\ \mathrm{K}$ (figure).

::: resultat
$\Delta T_{\mathrm{air}} \approx 15{,}8\ \mathrm{K}$ : presque toute la chute de température se fait dans la lame d'air, qui joue le rôle d'isolant.
:::

::: attention Erreur fréquente
Partager l'écart en trois parts égales ($5{,}3\ \mathrm{K}$) : l'écart se répartit comme les résistances, $\Delta T_i = R_i\,\Phi$, et la lame d'air a une résistance 160 fois plus grande que celle d'une vitre.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : évolution de la température
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Que se passe-t-il au bout de τ ?",
        "partie": "Évolution de la température d’un système",
        "enonce": r"Un objet chaud refroidit dans l'air selon la loi de Newton, avec une constante de temps $\tau$. Au bout de la durée $\tau$, sa température est égale à celle de l'air.",
        "reponse": False,
        "explication": r"""1. **Loi d'évolution** : $T(t) = T_{\mathrm{ext}} + (T_0 - T_{\mathrm{ext}})\,\mathrm{e}^{-t/\tau}$.
2. **À $t = \tau$** : l'écart à l'air vaut $(T_0 - T_{\mathrm{ext}})\,\mathrm{e}^{-1} \approx 0{,}37\,(T_0 - T_{\mathrm{ext}})$ : il reste $37\ \%$ de l'écart initial (figure).
3. **Équilibre** : l'exponentielle ne s'annule jamais ; en pratique, on considère l'équilibre atteint au bout de $5\,\tau$ (il reste moins de $1\ \%$ de l'écart).

::: resultat
Faux : au bout de $\tau$, l'écart initial a seulement diminué de $63\ \%$.
:::

::: attention Erreur fréquente
Confondre la constante de temps avec la durée du refroidissement : $\tau$ donne l'échelle de temps ; il faut environ $5\,\tau$ pour atteindre l'équilibre.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La courbe d'une canette qui se réchauffe",
        "partie": "Évolution de la température d’un système",
        "enonce": r"Une canette sortie du réfrigérateur à $5\ ^\circ\mathrm{C}$ est posée dans une pièce à $25\ ^\circ\mathrm{C}$. Elle se réchauffe selon la loi de Newton, avec $\tau = 12\ \mathrm{min}$. Quelle courbe représente l'évolution de sa température ?",
        "choix_figures": ["b2_a", "b2_b", "b2_c", "b2_d"],
        "bonne": 1,
        "explication": r"""1. **Loi** : $\theta(t) = 25 + (5 - 25)\,\mathrm{e}^{-t/12} = 25 - 20\,\mathrm{e}^{-t/12}$, $t$ en minutes.
2. **Allure** : la température part de $5\ ^\circ\mathrm{C}$, augmente de plus en plus lentement et tend vers $25\ ^\circ\mathrm{C}$ sans la dépasser ; la pente est la plus forte au début, quand l'écart est le plus grand.
3. **Vérification** : la tangente à l'origine atteint $25\ ^\circ\mathrm{C}$ à $t = \tau = 12\ \mathrm{min}$ (figure).
4. **Les autres courbes** : la droite dépasse $25\ ^\circ\mathrm{C}$ ; la courbe qui démarre à plat ne respecte pas « flux maximal quand l'écart est maximal » ; la courbe décroissante refroidit la canette, alors que la pièce est plus chaude.

::: resultat
La courbe exponentielle qui part de $5\ ^\circ\mathrm{C}$ et tend vers $25\ ^\circ\mathrm{C}$.
:::

::: attention Erreur fréquente
Choisir la droite : le flux reçu, $h\,S\,(T_{\mathrm{ext}} - T)$, diminue à mesure que la canette se réchauffe ; la température ne peut donc pas augmenter à vitesse constante.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La constante de temps d'une bouillotte",
        "partie": "Évolution de la température d’un système",
        "enonce": r"Une bouillotte contient $1{,}5\ \mathrm{kg}$ d'eau ($c = 4\,180\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$). Glissée dans un lit, elle échange de l'énergie avec son environnement avec $h\,S = 0{,}60\ \mathrm{W\cdot K^{-1}}$ (on néglige l'enveloppe). Calculer sa constante de temps, en heures.",
        "nature": "nombre",
        "reponses": ["2.9"],
        "placeholder": "en h",
        "tolerance": 0.05,
        "acceptees": ["2,9", "2.90"],
        "refusees": ["10450", "174", "0.00010"],
        "explication": r"""1. **Formule** : $\tau = \dfrac{m\,c}{h\,S}$.
2. **Calcul** : $\tau = \dfrac{1{,}5 \times 4\,180}{0{,}60} = 10\,450\ \mathrm{s}$.
3. **Conversion** : $\tau = \dfrac{10\,450}{3\,600} \approx 2{,}9\ \mathrm{h}$.
4. **Interpréter** : la grande masse d'eau (forte capacité thermique) et le faible échange sous les couvertures donnent une constante de temps de plusieurs heures.

::: resultat
$\tau \approx 2{,}9\ \mathrm{h}$ (soit $10\,450\ \mathrm{s}$).
:::

::: attention Erreur fréquente
Donner $10\,450$ sans convertir, ou diviser par $60$ seulement ($174$, ce sont des minutes) : une heure vaut $3\,600\ \mathrm{s}$.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La température de la bouillotte au matin",
        "partie": "Évolution de la température d’un système",
        "enonce": r"La bouillotte précédente ($\tau = 2{,}9\ \mathrm{h}$) est remplie à $70\ ^\circ\mathrm{C}$ et la chambre reste à $18\ ^\circ\mathrm{C}$. Calculer sa température au bout de $4{,}0\ \mathrm{h}$, en degrés Celsius.",
        "nature": "nombre",
        "reponses": ["31.1"],
        "placeholder": "en °C",
        "tolerance": 0.2,
        "acceptees": ["31,1", "31"],
        "refusees": ["17.6", "56.9", "18"],
        "explication": r"""1. **Loi** : $T(t) = T_{\mathrm{ext}} + (T_0 - T_{\mathrm{ext}})\,\mathrm{e}^{-t/\tau}$, avec $t$ et $\tau$ dans la même unité (ici en heures).
2. **Écart initial** : $T_0 - T_{\mathrm{ext}} = 70 - 18 = 52\ \mathrm{K}$.
3. **Calcul** : $T(4{,}0) = 18 + 52\,\mathrm{e}^{-4{,}0/2{,}9} \approx 18 + 52 \times 0{,}252 \approx 31{,}1\ ^\circ\mathrm{C}$ (figure).

::: resultat
$T \approx 31\ ^\circ\mathrm{C}$ au bout de $4{,}0\ \mathrm{h}$ : la bouillotte est encore tiède.
:::

::: attention Erreur fréquente
Écrire $70\,\mathrm{e}^{-t/\tau}$ ($17{,}6\ ^\circ\mathrm{C}$, moins que la chambre : absurde) : c'est l'**écart** à la température extérieure qui décroît exponentiellement, pas la température elle-même.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Combien de temps pour refroidir ?",
        "partie": "Évolution de la température d’un système",
        "enonce": r"Une pièce en aluminium sort d'un four à $200\ ^\circ\mathrm{C}$ et refroidit dans l'air à $20\ ^\circ\mathrm{C}$, avec $\tau = 8{,}0\ \mathrm{min}$. Au bout de combien de minutes atteint-elle $50\ ^\circ\mathrm{C}$, température à laquelle on peut la manipuler ?",
        "nature": "nombre",
        "reponses": ["14.3"],
        "placeholder": "en min",
        "tolerance": 0.1,
        "acceptees": ["14,3", "14.33"],
        "refusees": ["11.1", "48", "1.8"],
        "explication": r"""1. **Écrire la condition** : $20 + 180\,\mathrm{e}^{-t/\tau} = 50$, donc $\mathrm{e}^{-t/\tau} = \dfrac{30}{180} = \dfrac{1}{6}$.
2. **Logarithme** : $-\dfrac{t}{\tau} = \ln\dfrac{1}{6}$, soit $t = \tau\,\ln 6$.
3. **Calcul** : $t = 8{,}0 \times \ln 6 \approx 8{,}0 \times 1{,}79 \approx 14{,}3\ \mathrm{min}$ (figure).
4. **Contrôle** : $14{,}3\ \mathrm{min}$ est compris entre $\tau$ et $2\,\tau$ ; à $\tau$, il reste $37\ \%$ de l'écart (environ $86\ ^\circ\mathrm{C}$), à $2\,\tau$, $14\ \%$ (environ $44\ ^\circ\mathrm{C}$) : $50\ ^\circ\mathrm{C}$ est bien atteint entre les deux.

::: resultat
$t = \tau \ln 6 \approx 14{,}3\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Oublier la température de l'air et écrire $\mathrm{e}^{-t/\tau} = \dfrac{50}{200}$ ($11{,}1\ \mathrm{min}$) : on compare les **écarts** à $20\ ^\circ\mathrm{C}$, $30$ et $180\ \mathrm{K}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : bilan d'énergie de la Terre
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Stefan-Boltzmann et les unités",
        "partie": "Bilan d’énergie de la Terre",
        "enonce": r"Pour calculer la puissance rayonnée par un mur de surface $S$ dont la face est à $27\ ^\circ\mathrm{C}$, on peut écrire $P = \sigma\,S \times 27^4$.",
        "reponse": False,
        "explication": r"""1. **Loi de Stefan-Boltzmann** : $P = \sigma\,S\,T^4$, où $T$ est la température **absolue**, en kelvins.
2. **Conversion** : $T = 27 + 273{,}15 \approx 300\ \mathrm{K}$.
3. **Ordre de grandeur de l'erreur** : $\left(\dfrac{300}{27}\right)^4 \approx 1{,}5 \times 10^{4}$ ; avec des degrés Celsius, on trouverait une puissance environ quinze mille fois trop petite.

::: resultat
Faux : il faut écrire $P = \sigma\,S \times 300^4$, avec la température en kelvins.
:::

::: attention Erreur fréquente
Utiliser des degrés Celsius dans $\sigma T^4$ : avec la puissance quatrième, l'erreur est énorme ; un objet à $0\ ^\circ\mathrm{C}$ rayonne, alors que $0^4 = 0$.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quand la neige fond",
        "partie": "Bilan d’énergie de la Terre",
        "enonce": r"Au printemps, dans le Grand Nord, la neige fraîche (albédo $0{,}85$) fond et laisse apparaître la toundra (albédo $0{,}20$). Pour un même éclairement solaire de $500\ \mathrm{W\cdot m^{-2}}$, la puissance absorbée par mètre carré de sol est :",
        "choix": [
            r"divisée par environ $4$",
            r"multipliée par environ $5$",
            r"inchangée, car l'éclairement est le même",
            r"augmentée de $65\ \%$",
        ],
        "bonne": 1,
        "explication": r"""1. **Albédo** : fraction **réfléchie** ; la fraction absorbée vaut $1 - A$.
2. **Neige** : $(1 - 0{,}85) \times 500 = 75\ \mathrm{W\cdot m^{-2}}$ absorbés.
3. **Toundra** : $(1 - 0{,}20) \times 500 = 400\ \mathrm{W\cdot m^{-2}}$ absorbés.
4. **Rapport** : $\dfrac{400}{75} \approx 5{,}3$ (figure, barres à l'échelle). Le sol absorbe davantage, se réchauffe et fait fondre la neige voisine : la fonte s'emballe.

::: resultat
Multipliée par environ $5$ : de $75$ à $400\ \mathrm{W\cdot m^{-2}}$.
:::

::: attention Erreur fréquente
Prendre l'albédo pour la fraction absorbée (on trouverait « divisée par 4 ») : l'albédo est la part **réfléchie** ; une surface claire a un albédo élevé et absorbe peu.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La puissance rayonnée par un brasero",
        "partie": "Bilan d’énergie de la Terre",
        "enonce": r"La paroi en acier d'un brasero de jardin, de surface $S = 1{,}2\ \mathrm{m^2}$, est à $250\ ^\circ\mathrm{C}$. En l'assimilant à un corps noir, calculer la puissance qu'elle émet par rayonnement, en kilowatts. Donnée : $\sigma = 5{,}67 \times 10^{-8}\ \mathrm{W\cdot m^{-2}\cdot K^{-4}}$.",
        "nature": "nombre",
        "reponses": ["5.10"],
        "placeholder": "en kW",
        "tolerance": 0.05,
        "acceptees": ["5,1", "5.10", "5.1"],
        "refusees": ["0.266", "5096", "0.27"],
        "explication": r"""1. **Kelvins** : $T = 250 + 273{,}15 = 523{,}15\ \mathrm{K}$.
2. **Loi de Stefan-Boltzmann** : $P = \sigma\,S\,T^4 = 5{,}67 \times 10^{-8} \times 1{,}2 \times 523{,}15^4$.
3. **Calcul** : $523{,}15^4 \approx 7{,}49 \times 10^{10}\ \mathrm{K^4}$, donc $P \approx 5{,}10 \times 10^{3}\ \mathrm{W} = 5{,}10\ \mathrm{kW}$.
4. **Interpréter** : c'est la puissance **émise** ; le jardin, beaucoup plus froid, renvoie au brasero un rayonnement bien plus faible.

::: resultat
$P \approx 5{,}1\ \mathrm{kW}$.
:::

::: attention Erreur fréquente
Garder $250$ dans $T^4$ : on trouve $0{,}27\ \mathrm{kW}$, vingt fois trop peu. La température doit être en kelvins.
:::""",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Comprendre l'effet de serre",
        "partie": "Bilan d’énergie de la Terre",
        "enonce": r"Quelles affirmations sur l'effet de serre sont exactes ?",
        "choix": [
            r"L'atmosphère laisse passer l'essentiel du rayonnement visible du Soleil",
            r"Les gaz à effet de serre absorbent une partie de l'infrarouge émis par le sol et en renvoient une partie vers lui",
            r"L'effet de serre est dû au trou dans la couche d'ozone",
            r"Sans aucun effet de serre, la surface de la Terre serait en moyenne plus froide d'environ $30\ \mathrm{K}$",
            r"Une baisse de l'albédo de la Terre, par exemple par la fonte des glaces, la refroidit",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Visible** : l'atmosphère est presque transparente au rayonnement visible, qui atteint le sol (figure).
2. **Infrarouge** : le sol, plus froid que le Soleil, émet dans l'infrarouge ; la vapeur d'eau, le dioxyde de carbone et le méthane en absorbent une grande partie et en renvoient une partie vers le sol, qui reçoit ainsi plus d'énergie.
3. **Ordre de grandeur** : sans effet de serre, l'équilibre radiatif donnerait environ $255\ \mathrm{K}$ ; la température moyenne réelle est d'environ $288\ \mathrm{K}$, soit $33\ \mathrm{K}$ de plus.
4. **Fausses** : le trou d'ozone concerne l'ultraviolet, pas l'effet de serre ; une baisse d'albédo fait absorber **plus** d'énergie, donc réchauffe.

::: resultat
Exactes : le visible traverse l'atmosphère, les gaz à effet de serre renvoient de l'infrarouge vers le sol, et sans eux la Terre serait plus froide d'environ $30\ \mathrm{K}$.
:::

::: attention Erreur fréquente
Penser que l'effet de serre est entièrement nuisible : l'effet de serre **naturel** rend la Terre habitable ; c'est son **renforcement** par les activités humaines qui pose problème.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La température d'équilibre de Mars",
        "partie": "Bilan d’énergie de la Terre",
        "enonce": r"À la distance de Mars, la puissance solaire reçue par mètre carré perpendiculaire aux rayons vaut $\mathcal{C} = 586\ \mathrm{W\cdot m^{-2}}$ ; l'albédo moyen de Mars est $A = 0{,}25$. En négligeant toute atmosphère, calculer la température moyenne d'équilibre radiatif de la planète, en kelvins. Donnée : $\sigma = 5{,}67 \times 10^{-8}\ \mathrm{W\cdot m^{-2}\cdot K^{-4}}$.",
        "nature": "nombre",
        "reponses": ["210"],
        "placeholder": "en K",
        "tolerance": 1,
        "acceptees": ["209.8", "209,8", "210"],
        "refusees": ["296.7", "225.5", "-63"],
        "explication": r"""1. **Puissance reçue en moyenne** : la planète intercepte le rayonnement sur un disque mais le répartit sur toute sa sphère, d'où $\dfrac{\mathcal{C}}{4} = \dfrac{586}{4} = 146{,}5\ \mathrm{W\cdot m^{-2}}$.
2. **Puissance absorbée** : $(1 - A)\,\dfrac{\mathcal{C}}{4} = 0{,}75 \times 146{,}5 \approx 109{,}9\ \mathrm{W\cdot m^{-2}}$.
3. **Équilibre** : $\sigma\,T^4 = 109{,}9$, donc $T = \left(\dfrac{109{,}9}{5{,}67 \times 10^{-8}}\right)^{1/4} \approx 210\ \mathrm{K}$ (figure).
4. **Interpréter** : environ $-63\ ^\circ\mathrm{C}$ ; l'atmosphère de Mars, très ténue, ne crée presque pas d'effet de serre, et la température moyenne mesurée en est proche.

::: resultat
$T \approx 210\ \mathrm{K}$.
:::

::: attention Erreur fréquente
Oublier le facteur $4$ ($297\ \mathrm{K}$) ou l'albédo ($226\ \mathrm{K}$) : la puissance absorbée par mètre carré de surface est $(1 - A)\,\dfrac{\mathcal{C}}{4}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice451", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Modes de transfert et résistance thermique",
        "intro": "Conduction, convection, rayonnement, isolants, flux thermique, résistance thermique et couches accolées.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Évolution de la température",
        "intro": "Loi de Newton, constante de temps, lecture de courbes, température à un instant donné et durée de refroidissement.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Rayonnement et bilan de la Terre",
        "intro": "Loi de Stefan-Boltzmann, albédo, effet de serre et température d'équilibre radiatif d'une planète.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
