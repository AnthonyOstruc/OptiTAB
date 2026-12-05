# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les combustions » (PC 4e, notion 538).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (triangle du feu, tests, tableaux de décompte, effet de serre).
Parties = les cinq sections de contenu du cours ; la section VI « Les erreurs à éviter » récapitule les pièges des
parties I à V : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (triangle du feu, carbone), _P[2:3] (méthane), _P[3:5] (incomplète, masse et climat).
Données différentes du cours (cheminée, gazinière, extincteurs ; charbon dans le dioxygène pur ; 12 + 32 = 44 ;
méthane et butane ; bec Bunsen ; 2 CH4 + 3 O2 → 2 CO + 4 H2O ; bougie 85,0 → 83,8 g ; essence 0,75 kg → 2,3 kg),
des exercices (feu de camp, huile en feu, lampe à alcool, charbon 3 + 8 g, gazinière 16 + 64 g, réchaud au butane,
becs Bunsen, salle de bain, bougie 152,0 → 147,0 g, voiture 250 km) et de la fiche :
incendie déclenché par un mégot ; débroussaillage, couverture anti-feu, feuilles mortes, fenêtres ouvertes ;
2,4 g de carbone + 6,4 g de dioxygène = 8,8 g ; brasero ; chaudière ; cuisinière ; 3 CH4 pour 6 O2 ;
4,8 + 19,2 = 24,0 g, 24,0 − 13,2 = 10,8 g d'eau ; octane 2 C8H18 + 25 O2 → 16 CO2 + 18 H2O ;
lampe à pétrole qui fume ; intoxication au monoxyde de carbone ; lampe à huile 412,5 → 409,7 g ;
2 C3H8 + 7 O2 → 6 CO + 8 H2O.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_538", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 538,
    "titre": "Les combustions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le triangle du feu, la combustion du carbone
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le comburant",
        "partie": _P[0],
        "enonce": r"Un mégot encore chaud, jeté dans des herbes sèches, déclenche un incendie. Quel est le comburant de cette combustion ?",
        "choix": [
            r"Le dioxygène de l’air.",
            r"Les herbes sèches.",
            r"Le mégot encore chaud.",
            r"La fumée de l’incendie.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le combustible** : ce qui brûle, ici les herbes sèches (figure).
2. **Le comburant** : le dioxygène de l’air, qui réagit avec les herbes ; c’est presque toujours lui.
3. **La source de chaleur** : le mégot, qui déclenche la combustion ; la fumée est un produit, pas un réactif.

::: resultat
Le dioxygène de l’air.
:::

::: attention Erreur fréquente
Prendre ce qui brûle pour le comburant : le combustible brûle, le comburant (le dioxygène) le fait brûler.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les trois conditions",
        "partie": _P[0],
        "enonce": r"Affirmation : « Pour qu’une combustion démarre, il suffit de mettre un combustible en contact avec du dioxygène. »",
        "reponse": False,
        "explication": r"""1. **Le triangle du feu** : il faut un combustible, un comburant et une source de chaleur (figure).
2. **Un exemple** : une feuille de papier posée sur une table baigne dans l’air, donc dans le dioxygène, et pourtant elle ne s’enflamme pas toute seule.
3. **La conclusion** : sans flamme, étincelle ou surface très chaude pour la déclencher, la combustion ne démarre pas. L’affirmation est fausse.

::: resultat
Faux : il faut aussi une source de chaleur.
:::

::: attention Erreur fréquente
Oublier la source de chaleur : c’est le troisième côté du triangle du feu.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Agir sur un feu",
        "partie": _P[0],
        "enonce": r"Associer chaque geste à son effet sur le feu.",
        "gauche": [
            r"Débroussailler autour d’une maison avant l’été",
            r"Étouffer une poubelle en feu sous une couverture anti-feu",
            r"Arroser d’eau un tas de feuilles mortes qui brûle",
            r"Ouvrir grand les fenêtres d’une pièce en feu",
        ],
        "droite": [
            r"On retire le combustible.",
            r"On prive le feu de dioxygène.",
            r"On refroidit ce qui brûle.",
            r"On apporte du dioxygène : le feu redouble.",
        ],
        "explication": r"""1. **Le principe** : un feu s’arrête dès qu’un côté du triangle du feu manque (figure).
2. **Les trois gestes utiles** : débroussailler retire ce qui pourrait brûler (le combustible) ; la couverture empêche l’air d’arriver (le dioxygène) ; l’eau refroidit les feuilles (la chaleur).
3. **Le piège** : ouvrir les fenêtres fait entrer de l’air frais, donc du dioxygène : le feu est alimenté et redouble.

::: resultat
Débroussailler : combustible retiré ; couverture : plus de dioxygène ; eau : refroidissement ; fenêtres ouvertes : dioxygène apporté.
:::

::: attention Erreur fréquente
Croire qu’il faut aérer une pièce en feu : l’air nourrit les flammes ; on ferme au contraire portes et fenêtres en sortant.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse de dioxyde de carbone",
        "partie": _P[1],
        "enonce": r"Au laboratoire, $2{,}4$ g de charbon de bois (du carbone) brûlent entièrement dans du dioxygène ; ils consomment $6{,}4$ g de dioxygène. Quelle masse de dioxyde de carbone se forme ? Donner la réponse en grammes.",
        "nature": "nombre",
        "reponses": ["8,8"],
        "acceptees": ["8,8", "8.8", "8,80"],
        "refusees": ["2,4", "6,4", "4,0"],
        "unite": "g",
        "placeholder": "masse en g",
        "explication": r"""1. **La conservation** : les atomes de carbone et d’oxygène se retrouvent tous dans le produit ; la masse des produits est égale à celle des réactifs (figure).
2. **Les réactifs** : $2{,}4 + 6{,}4 = 8{,}8$ g.
3. **Le produit** : $\mathrm{C + O_2 \rightarrow CO_2}$ n’a qu’un produit, le dioxyde de carbone : $8{,}8$ g.

::: resultat
$8{,}8$ g de dioxyde de carbone.
:::

::: attention Erreur fréquente
Oublier la masse du dioxygène, gaz invisible ($2{,}4$ g) ou soustraire les masses ($4{,}0$ g) : on additionne les masses des réactifs.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le brasero",
        "partie": _P[1],
        "enonce": r"Dans un brasero, des morceaux de charbon de bois (presque uniquement du carbone) brûlent. On ouvre la grille d’aération du bas : les braises rougeoient plus vivement et rapetissent. Cocher les affirmations vraies.",
        "choix": [
            r"Ouvrir la grille apporte plus de dioxygène : la combustion est plus vive.",
            r"Le principal produit est le dioxyde de carbone, qui trouble l’eau de chaux.",
            r"Les braises rapetissent car leurs atomes de carbone disparaissent.",
            r"Il se forme surtout de l’eau, car le charbon de bois contient beaucoup d’hydrogène.",
            r"L’équation $\mathrm{C + O_2 \rightarrow CO_2}$ compte $2$ atomes d’oxygène de chaque côté.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le dioxygène** : la grille ouverte laisse entrer plus d’air, donc plus de dioxygène : la combustion est plus vive (vrai) (figure).
2. **Le produit** : le charbon de bois est presque du carbone pur ; il donne du dioxyde de carbone, qui trouble l’eau de chaux (vrai) ; sans hydrogène, il ne forme pas d’eau (faux pour « surtout de l’eau ») ; ses atomes de carbone ne disparaissent pas, ils partent dans ce gaz invisible (faux pour « disparaissent »).
3. **L’équation** : $2$ atomes O dans $\mathrm{O_2}$ à gauche, $2$ dans $\mathrm{CO_2}$ à droite, et $1$ C de chaque côté (vrai).

::: resultat
Vraies : plus de dioxygène, combustion plus vive ; le dioxyde de carbone, principal produit ; $2$ atomes O de chaque côté.
:::

::: attention Erreur fréquente
Croire que le charbon « disparaît » : ses atomes de carbone se retrouvent dans le dioxyde de carbone, un gaz.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la combustion du méthane
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les produits",
        "partie": _P[2],
        "enonce": r"Le gaz naturel qui alimente une chaudière est surtout du méthane. Quand il brûle complètement, quels produits se forment ?",
        "choix": [
            r"Du dioxyde de carbone et de l’eau.",
            r"Du dioxyde de carbone seulement.",
            r"De l’eau seulement.",
            r"Du monoxyde de carbone et de la suie.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le bilan** : méthane $+$ dioxygène $\rightarrow$ dioxyde de carbone $+$ eau (figure).
2. **Les preuves** : la buée fait bleuir le sulfate de cuivre anhydre (eau) ; l’eau de chaux se trouble (dioxyde de carbone).
3. **Le piège** : monoxyde de carbone et suie n’apparaissent que si le dioxygène manque, lors d’une combustion incomplète.

::: resultat
Du dioxyde de carbone et de l’eau.
:::

::: attention Erreur fréquente
Oublier l’eau : elle s’échappe à l’état de vapeur avec les gaz chauds et ne se voit qu’en buée sur une paroi froide.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Identifier les produits",
        "partie": _P[2],
        "enonce": r"Pour identifier les produits de la combustion du méthane d’une cuisinière, remettre les étapes dans l’ordre.",
        "etapes": [
            r"Tenir un verre froid et sec retourné au-dessus de la flamme : de la buée apparaît.",
            r"Toucher la buée avec du sulfate de cuivre anhydre : il bleuit, c’est de l’eau.",
            r"Verser de l’eau de chaux dans le verre et agiter : elle se trouble, c’est du dioxyde de carbone.",
            r"Écrire le bilan : méthane $+$ dioxygène $\rightarrow$ dioxyde de carbone $+$ eau.",
        ],
        "explication": r"""1. **Recueillir** : la paroi froide du verre condense la vapeur d’eau produite : de la buée apparaît (figure).
2. **Tester l’eau d’abord** : le sulfate de cuivre anhydre doit toucher la buée avant qu’on verse un liquide dans le verre ; ensuite seulement, l’eau de chaux, agitée, révèle le dioxyde de carbone.
3. **Conclure** : le bilan s’écrit avec les deux produits identifiés.

::: resultat
Verre froid ; sulfate de cuivre anhydre ; eau de chaux ; bilan.
:::

::: attention Erreur fréquente
Verser l’eau de chaux avant le test au sulfate de cuivre : le verre est alors mouillé et le bleuissement ne prouve plus que l’eau vient de la flamme.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les proportions",
        "partie": _P[2],
        "enonce": r"La combustion complète du méthane a pour équation $\mathrm{CH_4 + 2\,O_2 \rightarrow CO_2 + 2\,H_2O}$. Affirmation : « Pour brûler complètement $3$ molécules de méthane, il faut $6$ molécules de dioxygène. »",
        "reponse": True,
        "explication": r"""1. **Lire l’équation** : $1$ molécule de méthane réagit avec $2$ molécules de dioxygène (figure).
2. **La proportion** : trois fois plus de méthane demande trois fois plus de dioxygène : $3 \times 2 = 6$.
3. **La conclusion** : il faut bien $6$ molécules de dioxygène ; il se forme alors $3$ molécules de dioxyde de carbone et $6$ molécules d’eau. L’affirmation est vraie.

::: resultat
Vrai : $3 \times 2 = 6$ molécules de dioxygène.
:::

::: attention Erreur fréquente
Additionner ($3 + 2 = 5$) au lieu de multiplier : les nombres de molécules de l’équation varient dans la même proportion.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse d’eau",
        "partie": _P[2],
        "enonce": r"$4{,}8$ g de méthane brûlent complètement avec $19{,}2$ g de dioxygène ; il se forme $13{,}2$ g de dioxyde de carbone. Quelle masse d’eau se forme ? Donner la réponse en grammes.",
        "nature": "nombre",
        "reponses": ["10,8"],
        "acceptees": ["10,8", "10.8", "10,80"],
        "refusees": ["24,0", "6,0", "8,4"],
        "unite": "g",
        "placeholder": "masse en g",
        "explication": r"""1. **La conservation** : les atomes se conservent, donc la masse des produits est égale à celle des réactifs (figure).
2. **Les réactifs** : $4{,}8 + 19{,}2 = 24{,}0$ g ; les produits pèsent donc aussi $24{,}0$ g.
3. **L’eau** : on retire le dioxyde de carbone : $24{,}0 - 13{,}2 = 10{,}8$ g.

::: resultat
$10{,}8$ g d’eau.
:::

::: attention Erreur fréquente
Oublier le dioxygène ($13{,}2 - 4{,}8 = 8{,}4$ g) : sa masse fait partie des réactifs.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "D’où viennent les atomes ?",
        "partie": _P[2],
        "enonce": r"L’octane, $\mathrm{C_8H_{18}}$, est l’un des constituants de l’essence. Sa combustion complète a pour équation $\mathrm{2\,C_8H_{18} + 25\,O_2 \rightarrow 16\,CO_2 + 18\,H_2O}$. Cocher les affirmations vraies.",
        "choix": [
            r"Les atomes de carbone du dioxyde de carbone viennent tous de l’octane.",
            r"Le dioxygène n’apporte que des atomes d’oxygène.",
            r"Les atomes d’hydrogène de l’eau viennent du dioxygène.",
            r"On compte $36$ atomes d’hydrogène de chaque côté de l’équation.",
            r"L’octane ne contient pas d’oxygène : il ne peut donc pas former d’eau.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Ce qu’apporte le dioxygène** : $\mathrm{O_2}$ ne contient que de l’oxygène (vrai) ; le carbone et l’hydrogène des produits viennent donc de l’octane (vrai pour le carbone, faux pour « l’hydrogène vient du dioxygène ») (figure).
2. **L’eau** : son hydrogène vient de l’octane, son oxygène du dioxygène : l’octane forme bien de l’eau (faux pour « ne peut pas former d’eau »).
3. **Le décompte de l’hydrogène** : à gauche $2 \times 18 = 36$ H ; à droite $18 \times 2 = 36$ H (vrai).

::: resultat
Vraies : le carbone vient de l’octane ; le dioxygène n’apporte que de l’oxygène ; $36$ H de chaque côté.
:::

::: attention Erreur fréquente
Croire qu’un combustible doit contenir de l’oxygène pour former de l’eau : cet oxygène est fourni par le dioxygène.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : combustion incomplète, masse et climat
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La lampe qui fume",
        "partie": _P[3],
        "enonce": r"La mèche d’une lampe à pétrole est sortie trop haut : la flamme, très grande, fume et un dépôt noir couvre le verre de la lampe. Que montrent la fumée et le dépôt noir ?",
        "choix": [
            r"Le dioxygène manque : la combustion est incomplète.",
            r"La combustion est complète : le pétrole brûle entièrement.",
            r"Le dépôt noir est de la vapeur d’eau condensée.",
            r"Le dioxyde de carbone formé noircit le verre.",
        ],
        "bonne": 0,
        "explication": r"""1. **Trop de combustible** : la mèche trop haute fait brûler beaucoup de pétrole ; l’air qui arrive n’apporte pas assez de dioxygène pour tout ce combustible (figure).
2. **Les signes** : fumée et dépôt noir de suie, c’est-à-dire de carbone qui n’a pas brûlé : la combustion est incomplète.
3. **Les autres choix** : l’eau condensée forme une buée transparente ; le dioxyde de carbone est un gaz incolore, qui ne noircit rien.

::: resultat
Le dioxygène manque : la combustion est incomplète.
:::

::: attention Erreur fréquente
Croire qu’une grande flamme qui fume brûle mieux : elle signale un manque de dioxygène, avec aussi du monoxyde de carbone.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Face au monoxyde de carbone",
        "partie": _P[3],
        "enonce": r"Dans une maison chauffée au gaz, plusieurs personnes ont mal à la tête et des vertiges : on soupçonne une intoxication au monoxyde de carbone. Remettre les gestes dans l’ordre.",
        "etapes": [
            r"Ouvrir portes et fenêtres pour aérer.",
            r"Arrêter, si possible, les appareils à combustion.",
            r"Sortir de la maison.",
            r"Appeler les secours, le $18$ ou le $112$, une fois dehors.",
        ],
        "explication": r"""1. **Aérer d’abord** : l’air frais fait baisser la quantité de monoxyde de carbone, gaz incolore et inodore qu’on ne peut pas repérer soi-même (figure).
2. **Couper la source** : on arrête l’appareil qui le produit (chaudière, poêle, chauffe-eau), si on peut le faire tout de suite.
3. **Sortir, puis appeler** : on quitte la maison, puis on prévient les secours depuis l’extérieur, sans y retourner.

::: resultat
Aérer ; arrêter les appareils ; sortir ; appeler le $18$ ou le $112$.
:::

::: attention Erreur fréquente
Attendre que les maux de tête passent : ce sont déjà les premiers signes de l’intoxication, il faut agir tout de suite.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La lampe sur la balance",
        "partie": _P[4],
        "enonce": r"Une lampe à huile allumée est posée sur une balance ; l’affichage passe de $412{,}5$ g à $409{,}7$ g. Affirmation : « Les gaz produits par la flamme ont une masse supérieure à $2{,}8$ g. »",
        "reponse": True,
        "explication": r"""1. **L’huile brûlée** : $412{,}5 - 409{,}7 = 2{,}8$ g d’huile ont brûlé (figure).
2. **Les réactifs** : ces $2{,}8$ g d’huile, plus le dioxygène de l’air consommé, qui n’était pas sur la balance.
3. **Les produits** : dioxyde de carbone et eau ont la masse des réactifs, soit $2{,}8$ g plus la masse du dioxygène : plus de $2{,}8$ g. L’affirmation est vraie.

::: resultat
Vrai : les produits contiennent aussi les atomes d’oxygène du dioxygène.
:::

::: attention Erreur fréquente
Croire que les produits pèsent exactement $2{,}8$ g : on oublie le dioxygène, un réactif que la balance ne pèse pas.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’effet de serre",
        "partie": _P[4],
        "enonce": r"Pourquoi le dioxyde de carbone rejeté par les combustions contribue-t-il à réchauffer la Terre ?",
        "choix": [
            r"Il renvoie vers le sol une partie du rayonnement infrarouge émis par le sol.",
            r"Il sort très chaud des cheminées et réchauffe directement l’air.",
            r"Il empêche la lumière du Soleil d’atteindre le sol.",
            r"Il détruit le dioxygène de l’air.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le sol chauffé** : la lumière du Soleil traverse l’atmosphère et chauffe le sol, qui émet alors un rayonnement infrarouge (figure).
2. **Le rôle du dioxyde de carbone** : comme les autres gaz à effet de serre, il renvoie vers le sol une partie de cet infrarouge : la Terre se réchauffe.
3. **Les autres choix** : la lumière du Soleil n’est pas arrêtée par ce gaz ; la chaleur des gaz rejetés est négligeable ; le dioxygène n’est pas détruit.

::: resultat
Il renvoie vers le sol une partie de l’infrarouge émis par le sol.
:::

::: attention Erreur fréquente
Croire que les gaz à effet de serre bloquent la lumière du Soleil : ils laissent passer la lumière et renvoient l’infrarouge du sol.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le propane qui manque d’air",
        "partie": _P[3],
        "enonce": r"Dans un local mal aéré, du propane brûle de façon incomplète : $\mathrm{2\,C_3H_8 + 7\,O_2 \rightarrow 6\,CO + 8\,H_2O}$. Cocher les affirmations vraies.",
        "choix": [
            r"La molécule de monoxyde de carbone contient deux atomes d’oxygène.",
            r"L’équation est ajustée : on compte $14$ atomes d’oxygène de chaque côté.",
            r"Cette combustion se produit quand le dioxygène manque.",
            r"Le monoxyde de carbone, inodore, ne présente pas de danger.",
            r"La flamme est jaune et peut déposer de la suie.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le décompte** : à gauche $7 \times 2 = 14$ O ; à droite $6 \times 1 + 8 \times 1 = 14$ O ; avec $6$ C et $16$ H de chaque côté, l’équation est ajustée (vrai) (figure).
2. **Le monoxyde de carbone** : $\mathrm{CO}$ n’a qu’un atome d’oxygène (faux pour « deux ») ; incolore, inodore et très toxique, il est d’autant plus dangereux qu’on ne le sent pas (faux pour « sans danger »).
3. **Les conditions** : le dioxygène manque (vrai) ; la flamme est jaune et peut déposer de la suie (vrai).

::: resultat
Vraies : $14$ atomes O de chaque côté ; le dioxygène manque ; flamme jaune et suie.
:::

::: attention Erreur fréquente
Confondre $\mathrm{CO}$, le monoxyde de carbone toxique, et $\mathrm{CO_2}$, le dioxyde de carbone : un seul atome d’oxygène les sépare.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le triangle du feu et la combustion du carbone",
        "intro": "Combustible, comburant et source de chaleur, éteindre un feu, la combustion du carbone et sa masse.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La combustion du méthane",
        "intro": "Les produits et leurs tests, l’équation et ses proportions, la masse d’eau, l’origine des atomes.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Combustion incomplète, masse et climat",
        "intro": "Reconnaître une combustion incomplète, réagir face au monoxyde de carbone, masse des produits et effet de serre.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
