# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Synthèses organiques » (physique-chimie Première, notion 486).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (formules brutes et masses molaires recalculées,
équations équilibrées, réactif limitant, masse maximale et rendement recalculés, masse récupérée après
recristallisation, position des phases depuis les densités, rapport frontal mesuré sur la plaque dessinée,
pureté jugée au banc Kofler, ordre des opérations).
Parties = sections I à VI du cours (cours_488.txt).
Espèces différentes du cours et des exercices : méthanoate d'éthyle (arôme de rhum), éthanoate de propyle (arôme de
poire), acétanilide (aniline + anhydride éthanoïque), benzoate de méthyle ; épreuve : le butanoate d'éthyle
(arôme d'ananas).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_486", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 486,
    "titre": "Synthèses organiques",
    "parties": [
        "Les quatre étapes d’une synthèse",
        "La transformation : le chauffage à reflux",
        "Isoler le produit brut",
        "Purifier le produit",
        "Analyser le produit",
        "Le rendement d’une synthèse",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : étapes et chauffage à reflux
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une filtration qui purifie",
        "partie": _P[0],
        "enonce": r"Lors de la synthèse du méthanoate d'éthyle (arôme de rhum), on ajoute du sulfate de magnésium anhydre à la phase organique déjà séparée de l'eau, puis on filtre. Cette opération appartient à l'étape :",
        "choix": ["de transformation", "d'isolement", "de purification", "d'analyse"],
        "bonne": 2,
        "explication": r"""1. **Ce que fait l'opération** : le sulfate de magnésium anhydre fixe les traces d'eau restées dans la phase organique ; la filtration retire ensuite ce solide.
2. **Ce qui est éliminé** : de l'eau, c'est-à-dire une impureté mêlée au produit déjà séparé du mélange réactionnel.
3. **Classement** : enlever une impureté au produit brut, c'est la purification (figure).

::: resultat
Sécher puis filtrer la phase organique appartient à l'étape de **purification**.
:::

::: attention Erreur fréquente
Répondre « isolement » parce qu'il y a une filtration : c'est le rôle de l'opération qui compte. Ici, le produit est déjà séparé du mélange ; on retire seulement l'eau qui reste.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le haut du réfrigérant",
        "partie": _P[1],
        "enonce": r"Pendant un chauffage à reflux, on bouche le haut du réfrigérant à boules pour qu'aucune vapeur ne s'échappe.",
        "reponse": False,
        "explication": r"""1. **Rôle du réfrigérant** : l'eau froide qui circule dans la double enveloppe condense les vapeurs, qui retombent dans le ballon : c'est cela qui évite les pertes.
2. **Si l'on bouchait** : le montage serait fermé ; en chauffant, la pression monterait et le verre pourrait éclater.
3. **Donc** : le haut du réfrigérant reste ouvert ; les vapeurs n'en sortent pas, car elles sont condensées avant d'y arriver (figure).

::: resultat
Faux : le haut du réfrigérant reste **ouvert**, pour que la pression ne monte pas.
:::

::: attention Erreur fréquente
Croire que c'est un bouchon qui retient les vapeurs : c'est la condensation par l'eau froide du réfrigérant.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le protocole de l'acétanilide",
        "partie": _P[0],
        "enonce": r"Voici quatre opérations de la synthèse de l'acétanilide, un solide blanc. Associer chacune à l'étape du protocole à laquelle elle appartient.",
        "gauche": [
            "Chauffer à reflux l'aniline avec l'anhydride éthanoïque",
            "Verser le mélange dans l'eau glacée, puis filtrer sous vide les cristaux formés",
            "Dissoudre les cristaux dans un minimum d'eau bouillante, laisser refroidir, filtrer",
            "Mesurer la température de fusion des cristaux secs au banc Kofler",
        ],
        "droite": ["transformation", "isolement", "purification", "analyse"],
        "explication": r"""1. **Chauffage à reflux** : les réactifs réagissent : transformation.
2. **Eau glacée et filtration sous vide** : on sépare le produit brut solide du mélange : isolement.
3. **Minimum d'eau bouillante, refroidissement, filtration** : c'est une recristallisation, qui élimine les impuretés : purification.
4. **Banc Kofler** : on mesure une propriété du produit pour l'identifier et contrôler sa pureté : analyse (figure).

::: resultat
Reflux : transformation ; eau glacée et filtration : isolement ; recristallisation : purification ; banc Kofler : analyse.
:::

::: attention Erreur fréquente
Classer la recristallisation en isolement parce qu'elle se termine par une filtration : elle part du produit brut déjà isolé et sert à le purifier.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lancer un chauffage à reflux",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les opérations pour réaliser un chauffage à reflux.",
        "etapes": [
            "Introduire les réactifs, le catalyseur et quelques grains de pierre ponce dans le ballon",
            "Adapter le réfrigérant à boules, vertical, sur le ballon",
            "Ouvrir l'eau : elle entre par le bas du réfrigérant et sort par le haut",
            "Mettre en marche le chauffe-ballon et chauffer pendant la durée prévue",
            "Abaisser le support élévateur pour arrêter le chauffage, puis laisser refroidir",
        ],
        "explication": r"""1. **Remplir le ballon d'abord** : réactifs, catalyseur et pierre ponce, avant d'y adapter le réfrigérant.
2. **Réfrigérant** : vertical sur le ballon, haut ouvert.
3. **Eau avant chauffage** : les premières vapeurs doivent déjà être condensées ; l'eau entre par le bas pour remplir la double enveloppe.
4. **Chauffer** : avec le chauffe-ballon, pendant la durée du protocole.
5. **Arrêter** : on abaisse le support élévateur, ce qui coupe le chauffage aussitôt (figure).

::: resultat
Remplir le ballon, adapter le réfrigérant, ouvrir l'eau, chauffer, abaisser le support et laisser refroidir.
:::

::: attention Erreur fréquente
Chauffer avant d'ouvrir l'eau : les premières vapeurs ne sont pas condensées et s'échappent par le haut du réfrigérant.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'arôme de poire à reflux",
        "partie": _P[1],
        "enonce": r"On synthétise l'éthanoate de propyle (arôme de poire, $T_{eb} = 102$ °C) en chauffant à reflux de l'acide éthanoïque, du propan-1-ol ($T_{eb} = 97$ °C), quelques gouttes d'acide sulfurique et des grains de pierre ponce. Quelles affirmations sont justes ?",
        "choix": [
            "L'acide sulfurique est consommé au cours de la transformation",
            "Le chauffage rend la transformation plus rapide",
            "Sans réfrigérant, une partie du propan-1-ol et de l'ester s'échapperait sous forme de vapeur",
            "La pierre ponce sert à fixer l'eau formée par la réaction",
            "On chauffe avec un chauffe-ballon, et non avec une flamme, car ces espèces organiques sont inflammables",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Acide sulfurique** : c'est un catalyseur : il accélère la transformation sans être consommé : faux.
2. **Chauffage** : la température est un facteur cinétique : juste.
3. **Réfrigérant** : l'alcool ($97$ °C) et l'ester ($102$ °C) se vaporisent ; le réfrigérant condense leurs vapeurs, qui retombent dans le ballon : juste.
4. **Pierre ponce** : elle régularise l'ébullition (pas de surchauffe, pas de projection) ; elle ne fixe pas l'eau : faux.
5. **Sécurité** : espèces organiques inflammables, donc jamais de flamme : juste (figure).

::: resultat
Justes : le chauffage accélère, le réfrigérant évite les pertes, le chauffe-ballon remplace la flamme.
:::

::: attention Erreur fréquente
Compter le catalyseur parmi les réactifs : il est présent au début et à la fin, il n'apparaît pas dans l'équation de la réaction.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : isoler et purifier
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Récupérer des cristaux",
        "partie": _P[2],
        "enonce": r"À la fin d'une synthèse, l'acétanilide ($T_f = 114$ °C), très peu soluble dans l'eau froide, a cristallisé dans le mélange refroidi dans un bain d'eau glacée. Pour l'isoler, on réalise :",
        "choix": ["une distillation", "une décantation", "une filtration sous vide", "un chauffage à reflux"],
        "bonne": 2,
        "explication": r"""1. **État physique** : à la température du bain, $0$ °C environ, bien en dessous de $114$ °C, l'acétanilide est solide.
2. **Milieu** : il est très peu soluble dans l'eau froide : on a un solide dans un liquide.
3. **Technique** : solide dans un liquide, on filtre ; sous vide, sur un Büchner, l'aspiration accélère la filtration et essore les cristaux (figure).

::: resultat
On isole l'acétanilide par **filtration sous vide** : les cristaux restent sur le filtre, le filtrat passe dans la fiole.
:::

::: attention Erreur fréquente
Choisir la décantation : elle sépare deux liquides non miscibles, pas un solide d'un liquide.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le relargage",
        "partie": _P[2],
        "enonce": r"Pour isoler le méthanoate d'éthyle (arôme de rhum, densité $0{,}92$), on verse le mélange réactionnel refroidi dans de l'eau salée, parce que cet ester est plus soluble dans l'eau salée que dans l'eau pure.",
        "reponse": False,
        "explication": r"""1. **Principe du relargage** : l'ester est **encore moins** soluble dans l'eau salée que dans l'eau pure.
2. **Conséquence** : presque tout l'ester se rassemble en une phase organique distincte de la phase aqueuse.
3. **Position** : sa densité, $0{,}92$, est plus petite que celle de l'eau salée : la phase organique est au-dessus, dans l'ampoule (figure).

::: resultat
Faux : on utilise l'eau salée parce que l'ester y est **moins** soluble ; il se sépare mieux.
:::

::: attention Erreur fréquente
Inverser le rôle du sel : on veut que l'ester quitte la phase aqueuse, pas qu'il s'y dissolve.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Recristalliser l'acétanilide",
        "partie": _P[3],
        "enonce": r"On recristallise $3{,}0$ g d'acétanilide brut dans $70$ mL d'eau bouillante, puis on refroidit à $0$ °C. Solubilité de l'acétanilide dans l'eau : $50$ g/L à $100$ °C ; $4{,}0$ g/L à $0$ °C. En négligeant la masse des impuretés, quelle masse maximale d'acétanilide récupère-t-on par filtration, en g ?",
        "nature": "nombre",
        "reponses": ["2,72"],
        "acceptees": ["2,72", "2,720", "3-0,28", "3-4*0,07"],
        "refusees": ["0,28", "3", "3,5", "3,22", "2,8"],
        "tolerance": 0.01,
        "unite": "g",
        "placeholder": "masse",
        "explication": r"""1. **À chaud, tout se dissout** : $70$ mL d'eau bouillante peuvent dissoudre jusqu'à $50 \times 0{,}070 = 3{,}5$ g, plus que les $3{,}0$ g.
2. **À froid, une partie reste dissoute** : $m_{\text{dissoute}} = 4{,}0 \times 0{,}070 = 0{,}28$ g.
3. **Le reste cristallise** : $m = 3{,}0 - 0{,}28 = 2{,}72$ g, recueillis sur le filtre (figure).

::: resultat
On récupère au plus $m \approx 2{,}72$ g d'acétanilide.
:::

::: attention Erreur fréquente
Répondre $0{,}28$ g : c'est la masse qui **reste dissoute** dans l'eau froide et passe dans le filtrat, donc celle que l'on perd.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir une technique",
        "partie": _P[2],
        "enonce": r"Associer chaque mélange, à la température ambiante, à la technique qui permet d'en séparer les constituants.",
        "gauche": [
            "Cristaux d'acétanilide dans de l'eau glacée",
            "Benzoate de méthyle et eau, deux liquides non miscibles",
            r"Cyclohexane ($T_{eb} = 81$ °C) et toluène ($T_{eb} = 111$ °C), liquides miscibles",
            "Phase organique contenant quelques traces d'eau",
        ],
        "droite": [
            "filtration sous vide",
            "décantation dans une ampoule",
            "distillation",
            "sulfate de magnésium anhydre, puis filtration",
        ],
        "explication": r"""1. **Solide dans un liquide** : filtration sous vide.
2. **Deux liquides non miscibles** : ils forment deux phases, que l'on sépare par décantation.
3. **Liquides miscibles** : une seule phase ; leurs températures d'ébullition sont éloignées ($81$ et $111$ °C) : distillation, le cyclohexane passe en premier.
4. **Traces d'eau** : on sèche avec un desséchant, puis on filtre (figure).

::: resultat
Cristaux : filtration ; deux liquides non miscibles : décantation ; liquides miscibles : distillation ; traces d'eau : séchage puis filtration.
:::

::: attention Erreur fréquente
Vouloir décanter deux liquides miscibles : ils ne forment qu'une phase, il n'y a rien à séparer dans l'ampoule.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Laver le benzoate de méthyle",
        "partie": _P[3],
        "enonce": r"Le benzoate de méthyle brut (densité $1{,}09$, très peu soluble dans l'eau) contient un peu d'acide benzoïque. On le lave dans une ampoule avec une solution d'hydrogénocarbonate de sodium (densité $1{,}03$). Quelles affirmations sont justes ?",
        "choix": [
            "L'acide benzoïque restant est transformé en ions benzoate, qui passent dans la phase aqueuse",
            "Le gaz qui se dégage pendant le lavage est du dihydrogène",
            "L'ester se trouve dans la phase inférieure",
            "On élimine la phase inférieure par le robinet et l'on garde la phase supérieure",
            "Après le lavage, on sèche l'ester avec du sulfate de magnésium anhydre, puis on filtre",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Réaction** : $\ce{C6H5COOH + HCO3^- -> C6H5COO^- + CO2 + H2O}$ ; l'ion benzoate, chargé, passe dans l'eau : juste.
2. **Le gaz** : c'est du dioxyde de carbone, $\ce{CO2}$, d'où l'effervescence ; on dégaze en ouvrant le robinet de l'ampoule retournée : faux.
3. **Position de l'ester** : $1{,}09 > 1{,}03$ : l'ester, plus dense, forme la phase inférieure : juste.
4. **Donc** : la phase à garder est celle du bas ; jeter la phase inférieure, ce serait jeter l'ester : faux.
5. **Séchage** : le lavage laisse des traces d'eau dans l'ester ; desséchant puis filtration : juste (figure).

::: resultat
Justes : l'acide passe dans l'eau sous forme d'ions benzoate, l'ester est en bas, on le sèche ensuite.
:::

::: attention Erreur fréquente
Croire qu'une phase organique est toujours au-dessus : seule la comparaison des densités décide ; ici l'ester est plus dense que la solution aqueuse.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : analyse et rendement
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'acétanilide au banc Kofler",
        "partie": _P[4],
        "enonce": r"L'acétanilide pur fond à $114$ °C. Au banc Kofler, étalonné, le solide synthétisé donne la limite de fusion de la figure. On conclut que :",
        "figure": "c1_enonce",
        "choix": [
            "le produit est pur",
            "le produit contient des impuretés : il faut le purifier",
            "le produit n'est pas de l'acétanilide",
            "le banc Kofler est déréglé",
        ],
        "bonne": 1,
        "explication": r"""1. **Lecture** : la limite entre la poudre et les gouttes est à $107$ °C.
2. **Comparaison** : $107$ °C est nettement plus bas que $114$ °C, la valeur de l'espèce pure.
3. **Interprétation** : un solide impur fond à une température plus basse ; le banc a été étalonné, la mesure est fiable (figure).

::: resultat
Le produit **contient des impuretés** : il faut le recristalliser, puis refaire la mesure.
:::

::: attention Erreur fréquente
Conclure que ce n'est pas de l'acétanilide : une température un peu plus basse signale d'abord des impuretés ; pour identifier l'espèce, on compare au produit pur ou on fait une CCM.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une tache de trop",
        "partie": _P[4],
        "enonce": r"Sur le chromatogramme de la figure, le produit synthétisé P donne une tache à la hauteur de la référence R. On peut donc affirmer que P est pur.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **Identification** : une tache de P est à la même hauteur que celle de R : P contient bien l'espèce de référence.
2. **Pureté** : P donne **deux** taches ; la seconde, plus haute, correspond à une autre espèce.
3. **Conclusion** : une espèce pure ne donne qu'une seule tache : P est impur (figure).

::: resultat
Faux : P contient l'espèce attendue, mais aussi une **impureté** : il n'est pas pur.
:::

::: attention Erreur fréquente
Conclure à la pureté parce qu'une tache est à la hauteur de la référence : il faut aussi qu'il n'y ait qu'**une seule** tache.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un rapport frontal",
        "partie": _P[4],
        "enonce": r"Sur une plaque de CCM, l'éluant a parcouru $H = 5{,}0$ cm depuis la ligne de dépôt, et la tache du produit se trouve à $h = 1{,}8$ cm de cette ligne (figure). Calculer le rapport frontal $R_f$ du produit.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0,36"],
        "acceptees": ["0,36", "0,360", "1,8/5", "1,8/5,0"],
        "refusees": ["2,78", "2,8", "3,2", "0,64", "36"],
        "tolerance": 0.005,
        "unite": "",
        "placeholder": "Rf (sans unité)",
        "explication": r"""1. **Définition** : $R_f = \dfrac{h}{H}$, les deux distances mesurées depuis la ligne de dépôt.
2. **Calcul** : $R_f = \dfrac{1{,}8}{5{,}0} = 0{,}36$.
3. **Contrôle** : $0 < 0{,}36 < 1$, et la tache est bien au-dessous du front de l'éluant (figure).

::: resultat
$R_f = 0{,}36$ (sans unité).
:::

::: attention Erreur fréquente
Calculer $\dfrac{H}{h} = 2{,}8$ : un rapport frontal est toujours compris entre $0$ et $1$, car la tache ne peut pas dépasser le front de l'éluant.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La méthode du rendement",
        "partie": _P[5],
        "enonce": r"Remettre dans l'ordre les étapes du calcul du rendement d'une synthèse.",
        "etapes": [
            r"Calculer la quantité initiale de chaque réactif, $n = \dfrac{m}{M}$",
            "Déterminer le réactif limitant à l'aide de l'équation",
            r"En déduire la quantité maximale de produit $n_{\max}$",
            r"Calculer la masse maximale $m_{\max} = n_{\max} \times M$",
            r"Calculer $\eta = \dfrac{m_{\text{exp}}}{m_{\max}}$",
        ],
        "explication": r"""1. **Quantités initiales** : on part des masses (ou de $m = \rho V$ pour un liquide).
2. **Réactif limitant** : il faut connaître toutes les quantités et les coefficients de l'équation.
3. **Quantité maximale** : elle est fixée par le réactif limitant.
4. **Masse maximale** : on multiplie par la masse molaire du **produit**.
5. **Rendement** : on compare la masse obtenue à cette masse maximale (figure).

::: resultat
Quantités initiales, réactif limitant, $n_{\max}$, $m_{\max}$, puis $\eta$.
:::

::: attention Erreur fréquente
Calculer $\eta$ avec la masse d'un réactif : on compare toujours la masse obtenue à la masse maximale **du même produit**.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le rendement de l'acétanilide",
        "partie": _P[5],
        "enonce": r"On fait réagir $5{,}0$ mL d'aniline ($\rho = 1{,}02$ g/mL, $M = 93{,}0$ g/mol) avec $8{,}0$ mL d'anhydride éthanoïque ($\rho = 1{,}08$ g/mL, $M = 102$ g/mol) : $\ce{C6H7N + C4H6O3 -> C8H9NO + C2H4O2}$. On obtient $5{,}25$ g d'acétanilide pur et sec ($M = 135$ g/mol). Quelles affirmations sont justes ?",
        "choix": [
            "L'aniline est le réactif limitant",
            "En fin de transformation, l'anhydride éthanoïque est entièrement consommé",
            r"La masse maximale d'acétanilide vaut environ $7{,}40$ g, et le rendement environ $71\ \%$",
            "Le rendement se calcule en divisant la masse obtenue par la masse totale des réactifs",
            r"Un rendement supérieur à $100\ \%$ signalerait, par exemple, un produit mal séché",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Quantités initiales** : aniline, $n_1 = \dfrac{1{,}02 \times 5{,}0}{93{,}0} = 5{,}48 \times 10^{-2}$ mol ; anhydride, $n_2 = \dfrac{1{,}08 \times 8{,}0}{102} = 8{,}47 \times 10^{-2}$ mol.
2. **Réactif limitant** : coefficients égaux à $1$ et $n_1 < n_2$ : l'aniline est limitante, l'anhydride reste en excès : juste, puis faux.
3. **Rendement** : $m_{\max} = 5{,}48 \times 10^{-2} \times 135 = 7{,}40$ g, et $\eta = \dfrac{5{,}25}{7{,}40} = 0{,}71$, soit $71\ \%$ : juste.
4. **Masse des réactifs** : on compare à la masse maximale du produit, pas aux réactifs : faux.
5. **Plus de $100\ \%$** : un produit humide ou impur pèse trop lourd : juste (figure).

::: resultat
Justes : l'aniline est limitante, $m_{\max} \approx 7{,}40$ g et $\eta \approx 71\ \%$, un rendement de plus de $100\ \%$ trahit un produit mal séché.
:::

::: attention Erreur fréquente
Désigner comme limitant le réactif de plus petit volume : on compare les **quantités de matière**, divisées par les coefficients.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les étapes et le chauffage à reflux",
        "intro": "Classer une opération, le haut du réfrigérant, un protocole à trier, lancer un reflux, le rôle de chaque élément.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Isoler et purifier le produit",
        "intro": "Une filtration sous vide, le relargage, une recristallisation, choisir une technique, laver un ester.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Analyser le produit et calculer le rendement",
        "intro": "Le banc Kofler, une tache de trop, un rapport frontal, la méthode du rendement, le rendement de l'acétanilide.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
