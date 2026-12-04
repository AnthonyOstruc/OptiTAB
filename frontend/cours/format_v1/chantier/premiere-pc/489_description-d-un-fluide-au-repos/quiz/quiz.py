# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Description d’un fluide au repos » (physique-chimie Première, notion 489).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (pressions, forces pressantes, loi de Mariotte et loi
de la statique recalculées ; longueurs des forces à l'échelle ; graphiques tracés à partir des valeurs).
Parties = sections I à IV du cours (cours_491.txt) ; 4 parties → quiz _P[0:2], _P[2:3], _P[3:4].
Situations différentes du cours et des exercices : ballon au soleil, aquarium, bouchon de champagne, cuve d'un
compresseur, pompe à vélo, sachet de chips en montagne, ballon de baudruche, trois vases, arrosoir, lac de montagne,
manomètre de la conduite de gaz ; épreuve : le bassin d'un aquarium public.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_489", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 489,
    "titre": "Description d’un fluide au repos",
    "parties": [
        "Deux échelles de description",
        "Pression et force pressante",
        "La loi de Mariotte",
        "La loi fondamentale de la statique des fluides",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : deux échelles, pression et force pressante
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un ballon au soleil",
        "partie": _P[0],
        "enonce": r"Un ballon de football bien gonflé, presque indéformable, reste une heure en plein soleil : la pression de son air augmente. À l'échelle microscopique, que s'est-il passé ?",
        "choix": [
            "Les molécules d'air ont grossi",
            "Les molécules d'air se déplacent plus vite en moyenne",
            "Le nombre de molécules d'air a augmenté",
            "Les molécules d'air se sont rapprochées des parois",
        ],
        "bonne": 1,
        "explication": r"""1. **Grandeur qui varie** : la température de l'air du ballon augmente ; son volume et sa quantité d'air ne changent pas.
2. **Échelle des entités** : la température traduit l'agitation thermique : les molécules se déplacent plus vite en moyenne ; leur nombre et leur taille ne changent pas.
3. **Conséquence** : elles heurtent la paroi plus souvent et plus violemment : la pression augmente (figure).

::: resultat
Les molécules d'air se déplacent **plus vite** en moyenne.
:::

::: attention Erreur fréquente
Croire que les molécules « chaudes » grossissent : leur taille ne change pas, seule leur vitesse moyenne augmente.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La vitre d'un aquarium",
        "partie": _P[1],
        "enonce": r"Un aquarium contient $50$ cm d'eau. La force pressante exercée par l'eau sur la vitre de devant, qui est verticale, est verticale et dirigée vers le bas, comme le poids de l'eau.",
        "reponse": False,
        "explication": r"""1. **Direction** : une force pressante est toujours perpendiculaire à la surface pressée ; la vitre est verticale, la force est donc horizontale.
2. **Sens** : elle est dirigée du fluide vers la surface : de l'eau vers la vitre, c'est-à-dire vers l'extérieur de l'aquarium.
3. **Valeur** : la pression de l'eau augmente avec la profondeur, de $49$ hPa sur $50$ cm : les forces sont à peine plus grandes en bas de la vitre (figure).

::: resultat
Faux : la force pressante sur la vitre est **horizontale**, dirigée de l'eau vers la vitre.
:::

::: attention Erreur fréquente
Confondre la force pressante avec le poids du liquide : sa direction ne dépend que de l'orientation de la surface pressée.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le bouchon d'une bouteille de champagne",
        "partie": _P[1],
        "enonce": r"Dans une bouteille de champagne fermée, le gaz est à la pression $P = 6{,}0 \times 10^{5}$ Pa. Le bas du bouchon, en contact avec le gaz, a une aire $S = 2{,}5\ \mathrm{cm^2}$. Quelle est la valeur de la force pressante exercée par le gaz sur le bouchon, en N ?",
        "nature": "nombre",
        "reponses": ["150"],
        "acceptees": ["150", "150,0"],
        "refusees": ["1500000", "15", "1,5", "0,15"],
        "tolerance": 1,
        "unite": "N",
        "placeholder": "force",
        "explication": r"""1. **Conversion** : $S = 2{,}5\ \mathrm{cm^2} = 2{,}5 \times 10^{-4}\ \mathrm{m^2}$, car $1\ \mathrm{cm^2} = 10^{-4}\ \mathrm{m^2}$.
2. **Calcul** : $F = P \times S = 6{,}0 \times 10^{5} \times 2{,}5 \times 10^{-4} = 150$ N.
3. **Représentation** : la force est perpendiculaire au bas du bouchon, dirigée du gaz vers le bouchon, donc vers le haut (figure).

::: resultat
$F = 150$ N, vers le haut : autant que le poids d'une masse d'environ $15$ kg.
:::

::: attention Erreur fréquente
Laisser l'aire en $\mathrm{cm^2}$ : on trouverait $1{,}5 \times 10^{6}$ N, $10\,000$ fois trop.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Deux échelles pour décrire un fluide",
        "partie": _P[0],
        "enonce": r"Associer chaque grandeur ou propriété d'un fluide, observée à notre échelle, à sa description à l'échelle des entités.",
        "gauche": [
            "La masse volumique",
            "La température",
            "La pression",
            "Un gaz se comprime facilement",
        ],
        "droite": [
            "Le nombre d'entités par unité de volume et leur masse",
            "La vitesse moyenne des entités",
            "Les chocs des entités sur les parois",
            "Les grands espaces vides entre les entités",
        ],
        "explication": r"""1. **Masse volumique** : $\rho = \dfrac{m}{V}$ dépend du nombre d'entités contenues dans chaque mètre cube et de la masse de chacune.
2. **Température** : elle traduit l'agitation thermique : plus les entités vont vite en moyenne, plus elle est élevée.
3. **Pression** : elle résulte des chocs des entités sur les parois : plus ils sont nombreux et violents, plus elle est grande.
4. **Compressibilité** : dans un gaz, les entités sont très éloignées, on peut les rapprocher ; dans un liquide, elles sont au contact (figure).

::: resultat
Masse volumique : nombre et masse des entités par unité de volume ; température : vitesse moyenne ; pression : chocs sur les parois ; gaz compressible : espaces vides entre les entités.
:::

::: attention Erreur fréquente
Relier la température à la taille des entités : seule leur vitesse moyenne change avec la température.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La cuve d'un compresseur",
        "partie": _P[1],
        "enonce": r"Le manomètre de la cuve d'un compresseur indique une surpression de $6{,}5$ bar. Un couvercle de visite d'aire $S = 50\ \mathrm{cm^2}$ ferme la cuve (figure). Donnée : $P_{\text{atm}} = 1{,}0$ bar $= 1{,}0 \times 10^{5}$ Pa. Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            r"La pression absolue de l'air de la cuve vaut $7{,}5$ bar",
            r"La pression absolue de l'air de la cuve vaut $5{,}5$ bar",
            r"L'air de la cuve exerce sur le couvercle une force de valeur $3{,}75 \times 10^{3}$ N",
            r"L'air de la cuve et l'air extérieur exercent ensemble sur le couvercle une force de $3{,}25 \times 10^{3}$ N, vers l'extérieur",
            "Ces forces seraient les mêmes avec un couvercle deux fois plus grand",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Pression absolue** : le manomètre indique l'écart avec la pression atmosphérique : $P = 6{,}5 + 1{,}0 = 7{,}5$ bar $= 7{,}5 \times 10^{5}$ Pa : juste ; $5{,}5$ bar vient d'une soustraction : faux.
2. **Force de l'air de la cuve** : $S = 50 \times 10^{-4} = 5{,}0 \times 10^{-3}\ \mathrm{m^2}$ ; $F_1 = 7{,}5 \times 10^{5} \times 5{,}0 \times 10^{-3} = 3{,}75 \times 10^{3}$ N, vers l'extérieur : juste.
3. **Bilan** : l'air extérieur exerce $F_2 = 1{,}0 \times 10^{5} \times 5{,}0 \times 10^{-3} = 500$ N, vers l'intérieur ; les deux forces sont opposées : $F_1 - F_2 = 3{,}25 \times 10^{3}$ N, vers l'extérieur : juste (figure).
4. **Aire** : $F = P \times S$ : avec un couvercle deux fois plus grand, les forces doubleraient : faux.

::: resultat
Justes : $P = 7{,}5$ bar, $F_1 = 3{,}75 \times 10^{3}$ N, force totale $3{,}25 \times 10^{3}$ N vers l'extérieur.
:::

::: attention Erreur fréquente
Prendre l'indication du manomètre pour la pression absolue : il mesure une surpression, qu'il faut ajouter à la pression atmosphérique.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la loi de Mariotte
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une seringue que l'on tire",
        "partie": _P[2],
        "enonce": r"L'embout d'une seringue contenant $12$ mL d'air à $1\,020$ hPa est bouché. On tire lentement le piston jusqu'à $36$ mL, sans changer la température. Quelle est alors la pression de l'air ?",
        "choix": [r"$3\,060$ hPa", r"$340$ hPa", r"$1\,020$ hPa", r"$113$ hPa"],
        "bonne": 1,
        "explication": r"""1. **Conditions** : l'embout est bouché (même quantité d'air) et la température ne change pas : la loi de Mariotte s'applique.
2. **Loi** : $P_1 V_1 = P_2 V_2$, d'où $P_2 = \dfrac{P_1 V_1}{V_2}$.
3. **Calcul** : $P_2 = \dfrac{1\,020 \times 12}{36} = 340$ hPa : le volume est multiplié par $3$, la pression est divisée par $3$ (figure).

::: resultat
$P_2 = 340$ hPa.
:::

::: attention Erreur fréquente
Multiplier la pression par $3$, comme le volume : à température constante, $P$ et $V$ varient en sens contraires.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pompe à vélo bouchée",
        "partie": _P[2],
        "enonce": r"On bouche la sortie d'une pompe à vélo et on enfonce lentement le piston : la température de l'air ne change pas et sa pression augmente. C'est parce que les molécules d'air se déplacent plus vite.",
        "reponse": False,
        "explication": r"""1. **Température** : elle ne change pas : la vitesse moyenne des molécules reste la même.
2. **Volume** : il diminue, alors que le nombre de molécules est le même : il y a plus de molécules par unité de volume.
3. **Chocs** : les molécules heurtent les parois plus souvent, avec la même violence : la pression augmente (figure).

::: resultat
Faux : les molécules vont **aussi vite** ; plus serrées, elles frappent les parois plus souvent.
:::

::: attention Erreur fréquente
Attribuer toute hausse de pression à un échauffement : à température constante, c'est la diminution du volume qui rend les chocs plus fréquents.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un sachet de chips en montagne",
        "partie": _P[2],
        "enonce": r"Un sachet de chips fermé contient $0{,}90$ L d'air à $1\,010$ hPa au bord de la mer. On l'emporte au sommet d'un col, où la pression vaut $700$ hPa : il gonfle. On suppose la température constante et le sachet bien fermé. Quel volume l'air occupe-t-il au col, en L ?",
        "nature": "nombre",
        "reponses": ["1,3"],
        "acceptees": ["1,3", "1,30", "1,298"],
        "refusees": ["0,62", "0,624", "0,90"],
        "tolerance": 0.01,
        "unite": "L",
        "placeholder": "volume",
        "explication": r"""1. **Conditions** : le sachet est fermé (même quantité d'air) et la température est supposée constante : loi de Mariotte.
2. **Loi** : $P_1 V_1 = P_2 V_2$, d'où $V_2 = \dfrac{P_1 V_1}{P_2}$, les deux pressions étant en hPa.
3. **Calcul** : $V_2 = \dfrac{1\,010 \times 0{,}90}{700} = 1{,}3$ L : la pression diminue, le volume augmente (figure).

::: resultat
$V_2 = 1{,}3$ L.
:::

::: attention Erreur fréquente
Inverser le rapport des pressions : $\dfrac{700 \times 0{,}90}{1\,010} = 0{,}62$ L donnerait un sachet qui se dégonfle, alors que la pression diminue.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un ballon au fond d'une fosse de plongée",
        "partie": _P[2],
        "enonce": r"On veut prévoir le volume d'un ballon de baudruche fermé, gonflé en surface, une fois descendu au fond d'une fosse de plongée où la pression est connue. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            "Vérifier que la quantité d'air et la température du ballon ne changent pas",
            r"Écrire l'égalité $P_1 V_1 = P_2 V_2$",
            r"Isoler l'inconnue : $V_2 = \dfrac{P_1 V_1}{P_2}$",
            "Calculer avec la même unité de pression des deux côtés",
        ],
        "explication": r"""1. **Conditions** : la loi ne vaut que pour la même quantité de gaz, à la même température : on le vérifie d'abord.
2. **Loi** : entre la surface (état 1) et le fond (état 2), $P_1 V_1 = P_2 V_2$.
3. **Inconnue** : on isole $V_2 = \dfrac{P_1 V_1}{P_2}$.
4. **Calcul** : les deux pressions doivent être dans la même unité ; $V_2$ sort alors dans l'unité de $V_1$ (figure).

::: resultat
Conditions, puis $P_1 V_1 = P_2 V_2$, puis $V_2 = \dfrac{P_1 V_1}{P_2}$, puis le calcul avec les mêmes unités.
:::

::: attention Erreur fréquente
Calculer sans vérifier les conditions : si le ballon fuit ou si sa température change, le produit $P V$ ne reste pas constant.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des mesures sur une seringue",
        "partie": _P[2],
        "enonce": r"Avec une seringue bouchée reliée à un capteur, on mesure : $V = 50$, $40$, $25$ et $20$ mL pour $P = 100$, $125$, $200$ et $250$ kPa. Le graphique représente $P$ en fonction de $\dfrac{1}{V}$ (figure). Quelles affirmations sont justes ?",
        "figure": "b5_enonce",
        "choix": [
            r"Le produit $P \times V$ vaut $5{,}0 \times 10^{3}\ \mathrm{kPa\cdot mL}$ pour les quatre mesures",
            "La pression est proportionnelle au volume",
            r"Pour $V = 12{,}5$ mL, on prévoit $P = 400$ kPa",
            r"La courbe de $P$ en fonction de $V$ serait elle aussi une droite passant par l'origine",
            "Si de l'air s'était échappé pendant les mesures, les points seraient restés sur la même droite",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Produits** : $50 \times 100 = 40 \times 125 = 25 \times 200 = 20 \times 250 = 5{,}0 \times 10^{3}\ \mathrm{kPa\cdot mL}$ : juste ; la loi de Mariotte est vérifiée.
2. **Proportionnalité** : $P$ est proportionnelle à $\dfrac{1}{V}$, pas à $V$ : quand $V$ diminue, $P$ augmente : faux ; la courbe de $P$ en fonction de $V$ est une branche d'hyperbole : faux.
3. **Prévision** : $P = \dfrac{5{,}0 \times 10^{3}}{12{,}5} = 400$ kPa ; sur le graphique, $\dfrac{1}{V} = 80\ \mathrm{L^{-1}}$ et le point est sur la droite : juste (figure).
4. **Fuite** : la quantité d'air diminuerait, le produit $P V$ aussi : les points s'écarteraient de la droite : faux.

::: resultat
Justes : $P V = 5{,}0 \times 10^{3}\ \mathrm{kPa\cdot mL}$ pour toutes les mesures, $P = 400$ kPa pour $V = 12{,}5$ mL.
:::

::: attention Erreur fréquente
Dire que $P$ est proportionnelle à $V$ parce que le graphique est une droite : l'abscisse est $\dfrac{1}{V}$, pas $V$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : la loi fondamentale de la statique des fluides
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois vases de formes différentes",
        "partie": _P[3],
        "enonce": r"Trois récipients de formes différentes contiennent de l'eau sur la même hauteur $h = 30$ cm (figure). Comment sont les pressions aux points $A$, $B$ et $C$ de leurs fonds ?",
        "figure": "c1_enonce",
        "choix": [
            r"$P_A > P_B > P_C$, car le récipient de gauche contient le plus d'eau",
            r"$P_A = P_B = P_C$",
            r"$P_C > P_B > P_A$, car l'eau est plus serrée dans le récipient étroit",
            "On ne peut pas conclure sans connaître la masse d'eau de chaque récipient",
        ],
        "bonne": 1,
        "explication": r"""1. **Loi** : $P_{\text{fond}} = P_{\text{atm}} + \rho g h$ : la pression ne dépend que de la profondeur sous la surface libre.
2. **Comparaison** : même liquide, même profondeur $h = 30$ cm, même pression atmosphérique à la surface : les trois pressions sont égales.
3. **Valeur** : $\rho g h = 1\,000 \times 9{,}8 \times 0{,}30 = 2{,}9 \times 10^{3}$ Pa de plus qu'en surface, dans les trois récipients (figure).

::: resultat
$P_A = P_B = P_C$ : la forme du récipient ne compte pas.
:::

::: attention Erreur fréquente
Croire que plus il y a d'eau, plus la pression au fond est grande : seule compte la hauteur de liquide au-dessus du point.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'arrosoir",
        "partie": _P[3],
        "enonce": r"Dans un arrosoir rempli d'eau et posé au repos, la surface de l'eau dans le bec est plus basse que dans le réservoir, parce que le bec est plus étroit.",
        "reponse": False,
        "explication": r"""1. **Vases communicants** : le réservoir et le bec sont reliés par le bas et contiennent la même eau, au repos.
2. **Loi** : la pression est la même sur un même plan horizontal d'un même liquide ; les deux surfaces libres sont à la pression atmosphérique : elles sont donc à la même hauteur.
3. **Largeur** : la loi ne fait intervenir que les hauteurs, pas les sections : le bec étroit se remplit jusqu'au même niveau (figure).

::: resultat
Faux : les surfaces libres du réservoir et du bec sont **au même niveau**.
:::

::: attention Erreur fréquente
Penser que la largeur d'une branche change le niveau : dans des vases communicants, seule la hauteur compte, pas la section.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un lac de montagne",
        "partie": _P[3],
        "enonce": r"À la surface d'un lac de montagne, la pression atmosphérique vaut $0{,}80 \times 10^{5}$ Pa. Données : eau, $\rho = 1\,000\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}8\ \mathrm{N\cdot kg^{-1}}$. Quelle est la pression de l'eau à $15$ m de profondeur, en $10^{5}$ Pa ?",
        "nature": "nombre",
        "reponses": ["2,27"],
        "acceptees": ["2,27", "2,3", "2,270"],
        "refusees": ["1,47", "2,48", "0,80", "-0,67"],
        "tolerance": 0.03,
        "unite": "× 10^5 Pa",
        "placeholder": "pression",
        "explication": r"""1. **Point de départ** : à la surface libre, $P_A = 0{,}80 \times 10^{5}$ Pa : en altitude, la pression atmosphérique est plus faible qu'au niveau de la mer.
2. **Loi** : avec $(Oz)$ vers le haut, $P_B = P_A + \rho g (z_A - z_B)$, avec $z_A - z_B = 15$ m.
3. **Calcul** : $P_B = 0{,}80 \times 10^{5} + 1\,000 \times 9{,}8 \times 15 = 0{,}80 \times 10^{5} + 1{,}47 \times 10^{5} = 2{,}27 \times 10^{5}$ Pa (figure).

::: resultat
$P_B = 2{,}27 \times 10^{5}$ Pa, soit environ $2{,}3$ bar.
:::

::: attention Erreur fréquente
Partir de $1{,}013 \times 10^{5}$ Pa par habitude : à la surface d'un lac d'altitude, la pression atmosphérique est plus faible.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Monter ou descendre dans un fluide",
        "partie": _P[3],
        "enonce": r"Données : $g = 9{,}8\ \mathrm{N\cdot kg^{-1}}$ ; masses volumiques, en $\mathrm{kg\cdot m^{-3}}$ : eau, $1\,000$ ; mercure, $13\,600$ ; huile, $920$ ; air, $1{,}2$. Associer chaque déplacement à la variation de pression correspondante.",
        "gauche": [
            r"Descendre de $10$ m dans l'eau",
            r"Descendre de $1{,}0$ m dans du mercure",
            r"Descendre de $2{,}0$ m dans de l'huile",
            r"Monter de $100$ m dans l'air",
        ],
        "droite": [r"$+9{,}8 \times 10^{4}$ Pa", r"$+1{,}3 \times 10^{5}$ Pa", r"$+1{,}8 \times 10^{4}$ Pa", r"$-1{,}2 \times 10^{3}$ Pa"],
        "explication": r"""1. **Loi** : la pression varie de $\rho g$ fois la différence de hauteur : elle augmente quand on descend, diminue quand on monte.
2. **Eau** : $1\,000 \times 9{,}8 \times 10 = 9{,}8 \times 10^{4}$ Pa ; **mercure** : $13\,600 \times 9{,}8 \times 1{,}0 = 1{,}3 \times 10^{5}$ Pa.
3. **Huile** : $920 \times 9{,}8 \times 2{,}0 = 1{,}8 \times 10^{4}$ Pa.
4. **Air** : $1{,}2 \times 9{,}8 \times 100 = 1{,}2 \times 10^{3}$ Pa, en moins puisqu'on monte : l'air, peu dense, fait peu varier la pression (figure).

::: resultat
Eau : $+9{,}8 \times 10^{4}$ Pa ; mercure : $+1{,}3 \times 10^{5}$ Pa ; huile : $+1{,}8 \times 10^{4}$ Pa ; air : $-1{,}2 \times 10^{3}$ Pa.
:::

::: attention Erreur fréquente
Oublier le signe : avec l'axe vers le haut, $P_B - P_A = \rho g (z_A - z_B)$ est négatif quand $B$ est au-dessus de $A$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le manomètre de la conduite de gaz",
        "partie": _P[3],
        "enonce": r"Un tube en U contenant de l'eau est relié par sa branche de gauche à une conduite de gaz de cuisine ; la branche de droite est ouverte sur l'air. À l'équilibre, la surface de l'eau à droite est $h = 22$ cm plus haut qu'à gauche (figure). Données : $\rho = 1\,000\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}8\ \mathrm{N\cdot kg^{-1}}$. Quelles affirmations sont justes ?",
        "figure": "c5_enonce",
        "choix": [
            "La pression du gaz est supérieure à la pression atmosphérique",
            r"La surpression du gaz vaut environ $22$ hPa",
            r"La surpression du gaz vaut $2{,}2 \times 10^{5}$ Pa",
            r"Avec du mercure à la place de l'eau, la dénivellation $h$ serait $13{,}6$ fois plus grande",
            "La dénivellation ne dépend pas de la section du tube",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Horizontale** : on trace l'horizontale qui passe par la surface de gauche, au point $A$ ; le point $B$ de la branche de droite, sur cette horizontale, est dans la même eau : $P_B = P_A = P_{\text{gaz}}$.
2. **Statique** : $B$ est $h$ plus bas que la surface libre de droite : $P_B = P_{\text{atm}} + \rho g h$, donc $P_{\text{gaz}} > P_{\text{atm}}$ : juste.
3. **Surpression** : $\rho g h = 1\,000 \times 9{,}8 \times 0{,}22 = 2{,}2 \times 10^{3}$ Pa, soit environ $22$ hPa : juste ; $2{,}2 \times 10^{5}$ Pa vient de $h$ laissée en centimètres : faux.
4. **Autre liquide** : $h = \dfrac{P_{\text{gaz}} - P_{\text{atm}}}{\rho g}$ : avec du mercure, $13{,}6$ fois plus dense, $h$ serait $13{,}6$ fois plus **petite** : faux ; la section n'intervient pas : juste (figure).

::: resultat
Justes : gaz en surpression, surpression d'environ $22$ hPa, $h$ indépendante de la section.
:::

::: attention Erreur fréquente
Laisser $h$ en centimètres : avec $h = 22$ au lieu de $0{,}22$ m, la surpression serait $100$ fois trop grande.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Deux échelles, pression et force pressante",
        "intro": "Un ballon au soleil, un aquarium, un bouchon de champagne, la cuve d'un compresseur.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La loi de Mariotte",
        "intro": "Une seringue, une pompe à vélo, un sachet de chips en montagne, des mesures à exploiter.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La loi fondamentale de la statique des fluides",
        "intro": "Trois vases, un arrosoir, un lac de montagne, le manomètre de la conduite de gaz.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
