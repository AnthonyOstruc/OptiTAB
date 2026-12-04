# -*- coding: utf-8 -*-
"""Quiz du chapitre « Modèle du gaz parfait » (physique-chimie Terminale, notion 449).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (molécules et vitesses comme le cours, forces pressantes à l'échelle, barres en kelvins,
graphiques tracés depuis pV = nRT, cube de gaz et bouteille à la même échelle).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_450.txt).
Données différentes du cours (litre d'air, vitre, pièce, pompe, pneu 15 → 45 °C, air chaud, bulle, diazote et Z,
liquéfaction du diazote) et des exercices (seringue, bouteille de 10 L, masse volumique en altitude, Mariotte,
plongée, ballon-sonde, zéro absolu, aérosol, airbag) : boîtes A et B, flacon au soleil, bocal de confiture,
27 → 54 °C, isotherme 2,0 L / 3,0 bar, ballon de football, sachet de chips en avion, gaz de gazéificateur,
réservoir de dihydrogène à 700 bar, bouteille de propane, ballons d'hélium d'une fête.
"""

_CHAPITRE = {
    "notion": 449,
    "titre": "Modèle du gaz parfait",
    "parties": [
        "Un gaz vu à l’échelle microscopique",
        "Le modèle du gaz parfait",
        "Limites du modèle",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le gaz à l'échelle microscopique
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Masse volumique et nombre de molécules",
        "partie": "Un gaz vu à l’échelle microscopique",
        "enonce": r"Les deux boîtes de la figure ont le même volume et contiennent le même gaz, à la même température ; chaque disque représente une molécule. La masse volumique du gaz est plus grande dans la boîte B que dans la boîte A.",
        "figure": "a1_enonce",
        "reponse": True,
        "explication": r"""1. **Définition** : $\rho = \dfrac{m}{V}$ ; la masse du gaz est la somme des masses de ses molécules, toutes identiques ici.
2. **Comptage** : la boîte B contient $10$ molécules, la boîte A en contient $5$ (figure) : deux fois plus de masse dans le même volume.
3. **Conclusion** : $\rho_{\mathrm{B}} = 2\,\rho_{\mathrm{A}}$. À la même température, la pression est aussi plus grande dans B : les chocs sur les parois y sont deux fois plus nombreux.

::: resultat
Vrai : deux fois plus de molécules identiques dans le même volume donnent une masse volumique deux fois plus grande.
:::

::: attention Erreur fréquente
Croire que la masse volumique dépend de la vitesse des molécules : elle ne dépend que du nombre de molécules par unité de volume et de la masse de chacune.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Interpréter les grandeurs macroscopiques",
        "partie": "Un gaz vu à l’échelle microscopique",
        "enonce": r"Associer chaque grandeur ou notion à son interprétation à l'échelle des molécules.",
        "gauche": [
            r"La pression du gaz",
            r"La température du gaz",
            r"La masse volumique du gaz",
            r"Le zéro absolu, $0\ \mathrm{K}$",
        ],
        "droite": [
            r"Les chocs des molécules sur les parois",
            r"L'agitation thermique des molécules",
            r"Le nombre et la masse des molécules par unité de volume",
            r"L'arrêt de l'agitation thermique",
        ],
        "explication": r"""1. **Pression** : chaque choc d'une molécule sur une paroi exerce une petite force ; l'ensemble de ces chocs donne la force pressante $F = p\,S$.
2. **Température** : elle mesure l'agitation thermique : plus elle est élevée, plus les molécules vont vite en moyenne. Au zéro absolu, $T = 0\ \mathrm{K}$ ($-273{,}15\ ^\circ\mathrm{C}$), cette agitation cesserait.
3. **Masse volumique** : elle compte la masse présente dans un volume donné, donc le nombre de molécules par unité de volume et la masse de chacune.

::: resultat
Pression : chocs sur les parois ; température : agitation thermique ; masse volumique : nombre et masse des molécules par unité de volume ; zéro absolu : arrêt de l'agitation.
:::

::: attention Erreur fréquente
Associer la température au nombre de molécules : on peut chauffer un gaz sans ajouter de molécules ; c'est leur vitesse moyenne qui augmente.
:::""",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Chauffer un gaz enfermé",
        "partie": "Un gaz vu à l’échelle microscopique",
        "enonce": r"Un flacon de verre rigide, bien bouché, contient de l'air. On le laisse au soleil et l'air qu'il contient se réchauffe. Quelles affirmations sont exactes ?",
        "choix": [
            r"Les molécules d'air se déplacent plus vite, en moyenne.",
            r"Les molécules d'air se dilatent : chacune devient plus grosse.",
            r"Les chocs des molécules sur la paroi sont plus fréquents et plus violents.",
            r"La masse volumique de l'air du flacon augmente.",
            r"La pression de l'air du flacon augmente.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Ce qui change** : la température, donc l'agitation thermique : les molécules vont plus vite en moyenne (figure). Leur nombre ne change pas (flacon bouché), ni le volume qui leur est offert (verre rigide).
2. **Chocs** : plus rapides, les molécules frappent la paroi plus souvent et plus fort : la pression augmente.
3. **Ce qui ne change pas** : la même masse d'air occupe le même volume, donc la masse volumique est inchangée ; une molécule ne « grossit » pas quand on la chauffe.

::: resultat
Exactes : molécules plus rapides, chocs plus fréquents et plus violents, pression plus grande.
:::

::: attention Erreur fréquente
Expliquer l'effet du chauffage par des molécules qui se dilatent : ce sont leurs mouvements, plus rapides, qui changent, pas leur taille.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Force pressante sur un couvercle",
        "partie": "Un gaz vu à l’échelle microscopique",
        "enonce": r"Un bocal de confiture a été fermé à chaud ; une fois refroidi, l'air enfermé sous le couvercle est à $p_{\mathrm{int}} = 700\ \mathrm{hPa}$ et l'air extérieur à $p_{\mathrm{ext}} = 1\,013\ \mathrm{hPa}$. L'ouverture, circulaire, a un diamètre $d = 8{,}0\ \mathrm{cm}$ (figure). Calculer l'intensité de la force pressante résultante que l'air exerce sur le couvercle, en newtons.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["157"],
        "placeholder": "en N",
        "tolerance": 3,
        "acceptees": ["157,3", "156", "160"],
        "refusees": ["1.57", "509", "629"],
        "explication": r"""1. **Surface** : $S = \pi\,\left(\dfrac{d}{2}\right)^2 = \pi \times 0{,}040^2 \approx 5{,}03 \times 10^{-3}\ \mathrm{m^2}$.
2. **Deux forces opposées** (figure, à l'échelle) : l'air extérieur pousse le couvercle vers le bas avec $F_{\mathrm{ext}} = p_{\mathrm{ext}}\,S \approx 509\ \mathrm{N}$ ; l'air enfermé le pousse vers le haut avec $F_{\mathrm{int}} = p_{\mathrm{int}}\,S \approx 352\ \mathrm{N}$.
3. **Résultante** : $F = (p_{\mathrm{ext}} - p_{\mathrm{int}})\,S = 3{,}13 \times 10^{4} \times 5{,}03 \times 10^{-3} \approx 157\ \mathrm{N}$, vers le bas.

::: resultat
$F \approx 157\ \mathrm{N}$, dirigée vers le bas : c'est le poids d'une masse d'environ $16\ \mathrm{kg}$, d'où la difficulté à ouvrir le bocal.
:::

::: attention Erreur fréquente
Oublier de convertir les hectopascals ($1\ \mathrm{hPa} = 100\ \mathrm{Pa}$), ce qui donne $1{,}57\ \mathrm{N}$, ou prendre le diamètre pour le rayon ($629\ \mathrm{N}$).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un rapport de températures",
        "partie": "Un gaz vu à l’échelle microscopique",
        "enonce": r"Un élève affirme : « En chauffant un gaz de $27\ ^\circ\mathrm{C}$ à $54\ ^\circ\mathrm{C}$, on double sa température. » Par combien la température thermodynamique $T$ de ce gaz est-elle réellement multipliée ? Donner le résultat avec trois chiffres significatifs.",
        "nature": "nombre",
        "reponses": ["1.09"],
        "placeholder": "facteur",
        "tolerance": 0.005,
        "acceptees": ["1,09", "1,090"],
        "refusees": ["2", "0.92", "1.1"],
        "explication": r"""1. **Conversion** : $T_1 = 27 + 273{,}15 = 300{,}15\ \mathrm{K}$ et $T_2 = 54 + 273{,}15 = 327{,}15\ \mathrm{K}$.
2. **Rapport** : $\dfrac{T_2}{T_1} = \dfrac{327{,}15}{300{,}15} \approx 1{,}09$.
3. **Sens physique** : l'agitation thermique se mesure à partir du zéro absolu ; les $27\ \mathrm{K}$ ajoutés ne représentent que $9~\%$ de plus (figure, barres à l'échelle). Le « double » de l'élève ne concerne que l'écart à $0\ ^\circ\mathrm{C}$, une origine arbitraire.

::: resultat
$T$ est multipliée par $1{,}09$ seulement : la température n'a pas doublé.
:::

::: attention Erreur fréquente
Faire un rapport de températures en degrés Celsius : seul le kelvin, dont le zéro est le zéro absolu, permet de comparer des températures par un rapport. Une **variation**, elle, est la même dans les deux unités ($+27\ ^\circ\mathrm{C}$, soit $+27\ \mathrm{K}$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : l'équation d'état
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire une isotherme",
        "partie": "Le modèle du gaz parfait",
        "enonce": r"Le graphique donne la pression $p$ d'une même quantité d'air en fonction de son volume $V$, à température constante ; on y lit $p = 3{,}0\ \mathrm{bar}$ pour $V = 2{,}0\ \mathrm{L}$. Si l'on triple le volume ($V = 6{,}0\ \mathrm{L}$), la pression est divisée par $3$.",
        "figure": "b1_enonce",
        "reponse": True,
        "explication": r"""1. **Loi** : à $n$ et $T$ fixés, le produit $p\,V = n\,R\,T$ est constant : la courbe $p(V)$ est une hyperbole.
2. **Calcul** : $p\,V = 3{,}0 \times 2{,}0 = 6{,}0\ \mathrm{bar\cdot L}$ ; pour $V = 6{,}0\ \mathrm{L}$, $p = \dfrac{6{,}0}{6{,}0} = 1{,}0\ \mathrm{bar}$.
3. **Lecture** : le point de la courbe d'abscisse $6\ \mathrm{L}$ a bien pour ordonnée $1\ \mathrm{bar}$ (figure).

::: resultat
Vrai : volume multiplié par $3$, pression divisée par $3$ (de $3{,}0$ à $1{,}0\ \mathrm{bar}$).
:::

::: attention Erreur fréquente
Croire que la pression baisse « de la même quantité » que le volume augmente : la courbe n'est pas une droite, c'est le **produit** $p\,V$ qui reste constant.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Utiliser l'équation d'état",
        "partie": "Le modèle du gaz parfait",
        "enonce": r"Un ballon de football contient $V = 5{,}6\ \mathrm{L}$ d'air sous la pression $p = 1{,}9 \times 10^{5}\ \mathrm{Pa}$, à $\theta = 20\ ^\circ\mathrm{C}$. Quelle quantité de matière d'air contient-il ? Donnée : $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$.",
        "choix": [
            r"$0{,}44\ \mathrm{mol}$",
            r"$4{,}4 \times 10^{2}\ \mathrm{mol}$",
            r"$6{,}4\ \mathrm{mol}$",
            r"$4{,}4 \times 10^{-6}\ \mathrm{mol}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Unités du système international** : $p = 1{,}9 \times 10^{5}\ \mathrm{Pa}$ ; $V = 5{,}6 \times 10^{-3}\ \mathrm{m^3}$ ; $T = 20 + 273{,}15 = 293{,}15\ \mathrm{K}$.
2. **Équation d'état** : $p\,V = n\,R\,T$, donc $n = \dfrac{p\,V}{R\,T}$.
3. **Calcul** : $n = \dfrac{1{,}9 \times 10^{5} \times 5{,}6 \times 10^{-3}}{8{,}314 \times 293{,}15} = \dfrac{1\,064}{2\,437} \approx 0{,}44\ \mathrm{mol}$.

::: resultat
$n \approx 0{,}44\ \mathrm{mol}$ d'air, soit environ $13\ \mathrm{g}$ ($M_{\mathrm{air}} \approx 29\ \mathrm{g\cdot mol^{-1}}$).
:::

::: attention Erreur fréquente
Laisser le volume en litres ($4{,}4 \times 10^{2}\ \mathrm{mol}$), la température en degrés Celsius ($6{,}4\ \mathrm{mol}$) ou la pression en bars ($4{,}4 \times 10^{-6}\ \mathrm{mol}$) : dans $p\,V = n\,R\,T$, tout s'écrit en pascals, en $\mathrm{m^3}$ et en kelvins.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Pression et température en degrés Celsius",
        "partie": "Le modèle du gaz parfait",
        "enonce": r"Un gaz, assimilé à un gaz parfait, est enfermé dans un récipient rigide et fermé. On trace sa pression $p$ en fonction de sa température $\theta$, exprimée en degrés Celsius. Quelle courbe obtient-on ?",
        "choix_figures": ["b3_a", "b3_b", "b3_c", "b3_d"],
        "bonne": 1,
        "explication": r"""1. **Équation d'état** : $n$ et $V$ sont fixés, donc $p = \dfrac{n\,R}{V}\,T$ : $p$ est proportionnelle à la température **thermodynamique** $T$.
2. **En degrés Celsius** : $T = \theta + 273{,}15$, donc $p = \dfrac{n\,R}{V}\,(\theta + 273{,}15)$ : c'est une fonction affine de $\theta$, croissante, qui ne s'annule pas à $0\ ^\circ\mathrm{C}$.
3. **Prolongement** : la droite coupe l'axe $p = 0$ en $\theta = -273{,}15\ ^\circ\mathrm{C}$, c'est-à-dire au zéro absolu (figure).

::: resultat
Une droite croissante qui ne passe pas par l'origine : à $0\ ^\circ\mathrm{C}$, la pression n'est pas nulle.
:::

::: attention Erreur fréquente
Choisir la droite qui passe par l'origine : $p$ est proportionnelle à $T$ en kelvins, pas à $\theta$ en degrés Celsius. Une courbe décroissante ou horizontale contredirait l'agitation thermique, qui augmente avec la température.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Comparer deux états d'un même gaz",
        "partie": "Le modèle du gaz parfait",
        "enonce": r"Un sachet de chips, souple et fermé, contient $V_1 = 1{,}2\ \mathrm{L}$ de diazote au sol, sous $p_1 = 1\,013\ \mathrm{hPa}$, à $\theta_1 = 25\ ^\circ\mathrm{C}$. Dans la cabine d'un avion en vol, la pression n'est plus que $p_2 = 800\ \mathrm{hPa}$ et la température vaut $\theta_2 = 22\ ^\circ\mathrm{C}$ (figure). Calculer le volume $V_2$ du gaz du sachet en vol, en litres ; on suppose que l'emballage ne limite pas le gonflement.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["1.50"],
        "placeholder": "en L",
        "tolerance": 0.015,
        "acceptees": ["1,50", "1,5", "1.504"],
        "refusees": ["1.34", "0.94", "1.2"],
        "explication": r"""1. **Même gaz** : le sachet est fermé, $n$ ne change pas, donc $\dfrac{p_1\,V_1}{T_1} = \dfrac{p_2\,V_2}{T_2}$ (figure).
2. **Expression** : $V_2 = V_1 \times \dfrac{p_1}{p_2} \times \dfrac{T_2}{T_1}$, avec $T_1 = 298{,}15\ \mathrm{K}$ et $T_2 = 295{,}15\ \mathrm{K}$ ; les pressions peuvent rester en hPa, car seul leur rapport intervient.
3. **Calcul** : $V_2 = 1{,}2 \times \dfrac{1\,013}{800} \times \dfrac{295{,}15}{298{,}15} \approx 1{,}50\ \mathrm{L}$.

::: resultat
$V_2 \approx 1{,}50\ \mathrm{L}$ : le sachet gonfle d'un quart, surtout à cause de la baisse de pression.
:::

::: attention Erreur fréquente
Faire le rapport des températures en degrés Celsius ($\dfrac{22}{25}$, d'où $1{,}34\ \mathrm{L}$) ou inverser le rapport des pressions ($0{,}94\ \mathrm{L}$) : quand la pression baisse, le volume augmente.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Identifier un gaz par sa masse molaire",
        "partie": "Le modèle du gaz parfait",
        "enonce": r"Pour identifier le gaz d'une cartouche de gazéificateur d'eau, on pèse un flacon de $250\ \mathrm{mL}$ vidé de son air, puis rempli de ce gaz à $1{,}013 \times 10^{5}\ \mathrm{Pa}$ et $25\ ^\circ\mathrm{C}$ (figure). En déduire la masse molaire $M$ du gaz, en $\mathrm{g\cdot mol^{-1}}$. Donnée : $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["44"],
        "placeholder": "en g/mol",
        "tolerance": 0.6,
        "acceptees": ["44,0", "44,05", "44.1"],
        "refusees": ["3.7", "0.044", "28"],
        "explication": r"""1. **Masse du gaz** : $m = 85{,}662 - 85{,}212 = 0{,}450\ \mathrm{g}$ (figure).
2. **Quantité de matière** : $n = \dfrac{p\,V}{R\,T} = \dfrac{1{,}013 \times 10^{5} \times 2{,}50 \times 10^{-4}}{8{,}314 \times 298{,}15} \approx 1{,}02 \times 10^{-2}\ \mathrm{mol}$.
3. **Masse molaire** : $M = \dfrac{m}{n} = \dfrac{0{,}450}{1{,}022 \times 10^{-2}} \approx 44{,}0\ \mathrm{g\cdot mol^{-1}}$ : c'est celle du dioxyde de carbone, $\mathrm{CO_2}$ ($12{,}0 + 2 \times 16{,}0$), le gaz des eaux gazeuses.

::: resultat
$M \approx 44\ \mathrm{g\cdot mol^{-1}}$ : le gaz est du dioxyde de carbone.
:::

::: attention Erreur fréquente
Garder la température en degrés Celsius ($3{,}7\ \mathrm{g\cdot mol^{-1}}$) ou le volume en litres ($0{,}044$) ; et peser le flacon **vidé** de son air : sinon, la masse de l'air chassé fausse la mesure.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : limites du modèle
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compression et modèle",
        "partie": "Limites du modèle",
        "enonce": r"Plus on comprime un gaz, c'est-à-dire plus sa pression est grande, mieux il est décrit par le modèle du gaz parfait.",
        "reponse": False,
        "explication": r"""1. **Hypothèses du modèle** : des molécules ponctuelles, sans interaction entre elles ; c'est réaliste quand elles sont très éloignées les unes des autres, donc à faible pression.
2. **Compression** : les molécules se rapprochent ; leur volume propre et leurs interactions ne sont plus négligeables (figure).
3. **Mesure de l'écart** : le facteur $Z = \dfrac{p\,V}{n\,R\,T}$ s'éloigne de $1$ aux hautes pressions.

::: resultat
Faux : le modèle du gaz parfait convient à **faible** pression ; il s'en écarte d'autant plus que la pression est élevée.
:::

::: attention Erreur fréquente
Penser qu'un gaz très comprimé, aux molécules « bien rangées », serait plus simple à décrire : c'est justement là que les hypothèses du modèle tombent.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Le modèle convient-il ?",
        "partie": "Limites du modèle",
        "enonce": r"Dans quelles situations le modèle du gaz parfait décrit-il le fluide à quelques pour cent près ?",
        "choix": [
            r"L'air d'un pneu de vélo gonflé à $6\ \mathrm{bar}$, à $20\ ^\circ\mathrm{C}$",
            r"L'hélium d'un ballon de baudruche, à température ambiante",
            r"Le dihydrogène d'un réservoir sous $700\ \mathrm{bar}$",
            r"Le butane liquide d'un briquet",
            r"L'air d'une salle de classe",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Critères** (méthode du cours) : une pression inférieure à quelques dizaines de bars et un gaz loin de sa liquéfaction.
2. **Situations favorables** : l'air du pneu ($6\ \mathrm{bar}$), l'hélium du ballon et l'air de la salle (environ $1\ \mathrm{bar}$) sont à basse pression et loin de leur liquéfaction.
3. **Situations défavorables** : à $700\ \mathrm{bar}$, le dihydrogène s'écarte nettement du modèle (question suivante) ; le butane du briquet est **liquide** : aucune équation de gaz ne le décrit.

::: resultat
Le modèle convient pour l'air du pneu, l'hélium du ballon et l'air de la salle ; pas pour le dihydrogène à $700\ \mathrm{bar}$ ni pour le butane liquide.
:::

::: attention Erreur fréquente
Exclure le pneu parce qu'il est « sous pression » : $6\ \mathrm{bar}$ reste une pression faible pour ce critère, et l'écart au modèle y est inférieur à $1~\%$.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer le facteur Z",
        "partie": "Limites du modèle",
        "enonce": r"Le réservoir rigide d'une voiture à hydrogène, de volume $V = 100\ \mathrm{L}$, contient $m = 4{,}0\ \mathrm{kg}$ de dihydrogène sous $p = 700\ \mathrm{bar}$, à $\theta = 15\ ^\circ\mathrm{C}$ (figure). Calculer le facteur $Z = \dfrac{p\,V}{n\,R\,T}$ de ce gaz. Données : $M(\mathrm{H_2}) = 2{,}016\ \mathrm{g\cdot mol^{-1}}$ ; $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ ; $1\ \mathrm{bar} = 10^{5}\ \mathrm{Pa}$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["1.47"],
        "placeholder": "valeur de Z",
        "tolerance": 0.015,
        "acceptees": ["1,47", "1,473"],
        "refusees": ["0.68", "1", "28.3"],
        "explication": r"""1. **Quantité de matière** : $n = \dfrac{m}{M} = \dfrac{4{,}0 \times 10^{3}}{2{,}016} \approx 1{,}98 \times 10^{3}\ \mathrm{mol}$.
2. **Unités SI** : $p = 7{,}00 \times 10^{7}\ \mathrm{Pa}$ ; $V = 0{,}100\ \mathrm{m^3}$ ; $T = 288{,}15\ \mathrm{K}$.
3. **Calcul** : $Z = \dfrac{7{,}00 \times 10^{7} \times 0{,}100}{1{,}98 \times 10^{3} \times 8{,}314 \times 288{,}15} = \dfrac{7{,}00 \times 10^{6}}{4{,}75 \times 10^{6}} \approx 1{,}47$.

::: resultat
$Z \approx 1{,}47$ : à $700\ \mathrm{bar}$, le dihydrogène s'écarte de $47~\%$ du gaz parfait ; ce modèle prévoirait $5{,}9\ \mathrm{kg}$ dans le réservoir au lieu de $4{,}0\ \mathrm{kg}$ (figure).
:::

::: attention Erreur fréquente
Oublier de convertir les bars en pascals ou les kilogrammes en grammes, ou calculer $\dfrac{n\,R\,T}{p\,V}$ ($0{,}68$) au lieu de $\dfrac{p\,V}{n\,R\,T}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Pourquoi Z est-il supérieur à 1 ?",
        "partie": "Limites du modèle",
        "enonce": r"À $700\ \mathrm{bar}$, le dihydrogène du réservoir a un facteur $Z \approx 1{,}47$, supérieur à $1$. Quelle en est l'explication ?",
        "choix": [
            r"Les molécules, très serrées, occupent elles-mêmes une part notable du volume, qui n'est plus disponible pour leur mouvement",
            r"Les molécules s'attirent fortement, ce qui augmente la pression",
            r"Les molécules vont plus vite que dans un gaz parfait à la même température",
            r"Le dihydrogène est en partie liquéfié dans le réservoir",
        ],
        "bonne": 0,
        "explication": r"""1. **Volume disponible** : dans le modèle, les molécules sont ponctuelles et tout le volume $V$ est offert à leur mouvement. À $700\ \mathrm{bar}$, leur volume propre n'est plus négligeable : l'espace libre est plus petit que $V$.
2. **Conséquence** : à quantité égale, les chocs sur les parois sont plus fréquents que prévu ; la pression réelle dépasse $\dfrac{n\,R\,T}{V}$, d'où $Z > 1$.
3. **Fausses pistes** : les attractions entre molécules **réduisent** les chocs et donnent $Z < 1$, aux pressions moyennes ; la vitesse moyenne ne dépend que de la température ; le dihydrogène ne peut être liquide qu'en dessous de $-240\ ^\circ\mathrm{C}$ : à $15\ ^\circ\mathrm{C}$, il reste gazeux.

::: resultat
Le volume propre des molécules, qui n'est plus petit devant le volume du réservoir, explique $Z > 1$.
:::

::: attention Erreur fréquente
Attribuer $Z > 1$ aux attractions entre molécules : elles ont l'effet inverse ; c'est l'encombrement des molécules qui l'emporte aux très hautes pressions.
:::""",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Liquéfaction : la bouteille de propane",
        "partie": "Limites du modèle",
        "enonce": r"Une bouteille de camping contient $m = 13\ \mathrm{kg}$ de propane ($M = 44{,}1\ \mathrm{g\cdot mol^{-1}}$), liquide sous pression. Quel volume ce propane occuperait-il sous forme gazeuse, à $1{,}013 \times 10^{5}\ \mathrm{Pa}$ et $15\ ^\circ\mathrm{C}$, en le supposant parfait ? Répondre en $\mathrm{m^3}$. Donnée : $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$.",
        "nature": "nombre",
        "reponses": ["7.0"],
        "placeholder": "en m³",
        "tolerance": 0.1,
        "acceptees": ["7,0", "6,97", "7"],
        "refusees": ["0.36", "0.007", "0.0255"],
        "explication": r"""1. **Quantité de matière** : $n = \dfrac{m}{M} = \dfrac{13 \times 10^{3}}{44{,}1} \approx 295\ \mathrm{mol}$.
2. **Équation d'état**, valable pour ce gaz dilué à pression atmosphérique : $V = \dfrac{n\,R\,T}{p} = \dfrac{295 \times 8{,}314 \times 288{,}15}{1{,}013 \times 10^{5}} \approx 6{,}97\ \mathrm{m^3}$.
3. **Comparaison** : le propane liquide ($0{,}51\ \mathrm{kg\cdot L^{-1}}$) n'occupe que $\dfrac{13}{0{,}51} \approx 25{,}5\ \mathrm{L}$, environ $270$ fois moins (figure, à l'échelle).

::: resultat
$V \approx 7{,}0\ \mathrm{m^3}$ : liquéfié, le même propane tient dans une bouteille de quelques dizaines de litres.
:::

::: attention Erreur fréquente
Appliquer $p\,V = n\,R\,T$ au propane **liquide** de la bouteille : le modèle du gaz parfait ne décrit pas un liquide, seulement le gaz dilué. Autre piège : garder la masse en kilogrammes avec $M$ en $\mathrm{g\cdot mol^{-1}}$ ($0{,}007\ \mathrm{m^3}$).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice449", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le gaz à l'échelle microscopique",
        "intro": "Masse volumique, pression et température vues par les molécules, force pressante, kelvins.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L'équation d'état du gaz parfait",
        "intro": "Lire une isotherme, utiliser pV = nRT, comparer deux états, identifier un gaz par sa masse molaire.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les limites du modèle",
        "intro": "Hautes pressions, facteur Z, liquéfaction : savoir quand le modèle du gaz parfait convient.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
