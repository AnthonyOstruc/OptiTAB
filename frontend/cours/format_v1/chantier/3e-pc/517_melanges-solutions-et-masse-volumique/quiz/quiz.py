# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mélanges, solutions et masse volumique » (physique-chimie 3e, notion 517).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les cinq sections du cours ; quiz _P[0:1] (corps purs et mélanges),
_P[1:3] (solutions, séparation), _P[3:5] (masse volumique, flotter ou couler).
Données différentes du cours (eau distillée, eau minérale, vinaigrette, jus d'orange, air, 10 g de sel dans 200 g
d'eau, 50 g et 100 g de sel dans 0,20 L, éthanol 80,0 mL, aluminium, lingot, chêne 750 kg/m³, bougie, œuf, glace,
mer Morte), de la fiche et des exercices (Noah, Emma, pièce métallique, Léo, salle de classe, eau boueuse, tour de
liquides, statuette, eau de mer, glycérol, boisson de Sofia) : fil de cuivre ; eau de source évaporée ; eau gazeuse ;
pétrole, sable, farine, sucre ; permanganate ; 12 g de sucre dans 160 g d'eau ; 60 g de sel dans 0,15 L ; sel et
sable ; distillation de l'eau de mer ; grenadine 39,0 g pour 30,0 mL ; figurine en étain 36,5 g, 22,0 → 27,0 mL ;
sapin 450 kg/m³ ; plastiques PP et PET. Épreuve : la saumure de Lucie (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_517", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 517,
    "titre": "Mélanges, solutions et masse volumique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : corps purs et mélanges
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un corps pur",
        "partie": _P[0],
        "enonce": r"Lequel de ces quatre exemples est un corps pur ?",
        "choix": [
            r"Le cuivre pur d’un fil électrique.",
            r"L’eau du robinet.",
            r"Un soda.",
            r"L’air d’un pneu de vélo.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : un corps pur est constitué d’une seule espèce chimique ; un mélange, de plusieurs (figure).
2. **Le fil de cuivre pur** ne contient que du cuivre : c’est un corps pur.
3. **Les autres sont des mélanges** : l’eau du robinet contient des sels dissous, le soda de l’eau, du sucre et du gaz, l’air du diazote, du dioxygène et d’autres gaz.

::: resultat
Le cuivre pur du fil est un corps pur ; les trois autres sont des mélanges.
:::

::: attention Erreur fréquente
Prendre l’eau du robinet pour un corps pur parce qu’elle est limpide : elle contient des sels minéraux dissous.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une eau de source évaporée",
        "partie": _P[0],
        "enonce": r"On fait évaporer quelques gouttes d’une eau de source, parfaitement limpide, dans une coupelle chauffée : il reste un léger dépôt blanc. Affirmation : « Cette eau de source est un mélange. »",
        "reponse": True,
        "explication": r"""1. **Ce que l’on observe** : quand toute l’eau s’est évaporée, un dépôt solide reste dans la coupelle (figure).
2. **Ce que cela prouve** : ce dépôt était dissous dans l’eau ; l’eau de source contient donc plusieurs espèces chimiques.
3. **Conclure** : c’est un mélange, homogène puisqu’il est limpide ; l’affirmation est vraie.

::: resultat
Vrai : le dépôt montre que l’eau de source contient des espèces dissoutes ; c’est un mélange homogène.
:::

::: attention Erreur fréquente
Juger à l’œil qu’un liquide limpide est pur : seule une expérience, comme cette évaporation, permet de trancher.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Homogène ou hétérogène ?",
        "partie": _P[0],
        "enonce": r"Cocher les mélanges homogènes.",
        "choix": [
            r"Du thé sucré, bien mélangé.",
            r"Une soupe avec des morceaux de légumes.",
            r"Du vinaigre blanc mélangé à de l’eau.",
            r"Une salade de fruits.",
            r"Une eau gazeuse pleine de bulles.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **La méthode** : on regarde si l’on distingue au moins deux constituants à l’œil nu ; si oui, le mélange est hétérogène (figure).
2. **Le thé sucré et l’eau vinaigrée** : on ne voit qu’un seul liquide ; ils sont homogènes.
3. **La soupe, la salade de fruits et l’eau gazeuse** : on voit des morceaux, des fruits ou des bulles de gaz ; elles sont hétérogènes.

::: resultat
Vraies : le thé sucré et le vinaigre mélangé à de l’eau.
:::

::: attention Erreur fréquente
Oublier les bulles : dans une eau gazeuse qui pétille, on distingue le gaz du liquide, le mélange est hétérogène.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le test au sulfate de cuivre anhydre",
        "partie": _P[0],
        "enonce": r"On dépose quelques gouttes d’un liquide incolore sur du sulfate de cuivre anhydre, une poudre blanche : la poudre devient bleue. Que peut-on conclure ?",
        "choix": [
            r"Le liquide contient de l’eau.",
            r"Le liquide est de l’eau pure.",
            r"Le liquide ne contient pas d’eau.",
            r"Le liquide est un mélange hétérogène.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le test** : le sulfate de cuivre anhydre, blanc, devient bleu au contact de l’eau (figure).
2. **Ce qu’il prouve** : la présence d’eau, et seulement cela ; une eau salée ou sucrée le fait aussi bleuir.
3. **Conclure** : le liquide contient de l’eau ; on ne sait pas s’il est pur, ni s’il est homogène ou non.

::: resultat
Le liquide contient de l’eau, pure ou mélangée à d’autres espèces.
:::

::: attention Erreur fréquente
Conclure « c’est de l’eau pure » : le test montre la présence d’eau, pas l’absence d’autres espèces.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Ce que l’on observe dans le verre",
        "partie": _P[0],
        "enonce": r"On verse chaque constituant dans un verre d’eau et on agite. Associer chaque mélange à ce que l’on observe juste après.",
        "gauche": [r"Eau et pétrole", r"Eau et sable", r"Eau et farine", r"Eau et sucre en poudre"],
        "droite": [
            r"Deux couches : le pétrole au-dessus",
            r"Un dépôt au fond du verre",
            r"Un liquide trouble, aux grains en suspension",
            r"Un seul liquide limpide",
        ],
        "explication": r"""1. **Le pétrole** ne se mélange pas à l’eau (non miscible) et il est moins dense : il forme une couche au-dessus (figure).
2. **Le sable**, insoluble et dense, tombe au fond ; **la farine**, insoluble en grains très fins, reste en suspension et trouble l’eau.
3. **Le sucre** se dissout : on obtient une solution, un seul liquide limpide, homogène.

::: resultat
Pétrole : deux couches ; sable : dépôt au fond ; farine : liquide trouble ; sucre : un seul liquide limpide.
:::

::: attention Erreur fréquente
Croire que le sucre « disparaît » : il est dissous, invisible mais toujours présent ; on le sent au goût.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : solutions et séparation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Soluté, solvant, solution",
        "partie": _P[1],
        "enonce": r"On verse des cristaux violets de permanganate de potassium dans de l’eau et on agite : on obtient un liquide violet et limpide. Quelle phrase est juste ?",
        "choix": [
            r"Le permanganate est le soluté, l’eau le solvant, le liquide violet la solution.",
            r"L’eau est le soluté, le permanganate le solvant, le liquide violet la solution.",
            r"Le liquide violet est le soluté, l’eau le solvant.",
            r"Le permanganate est le solvant, le liquide violet le soluté.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le soluté** est l’espèce que l’on dissout : les cristaux de permanganate (figure).
2. **Le solvant** est le liquide qui dissout : l’eau.
3. **La solution** est le mélange homogène obtenu : le liquide violet et limpide.

::: resultat
Permanganate : soluté ; eau : solvant ; liquide violet : solution.
:::

::: attention Erreur fréquente
Confondre soluté et solvant : le solvant est le liquide qui accueille, le soluté ce qu’on y dissout.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse d’une eau sucrée",
        "partie": _P[1],
        "enonce": r"On dissout entièrement $12$ g de sucre dans $160$ g d’eau. Quelle est la masse de l’eau sucrée obtenue, en grammes ?",
        "nature": "nombre",
        "reponses": ["172"],
        "acceptees": ["172", "172,0"],
        "refusees": ["160", "148", "12", "1920"],
        "placeholder": "masse en g",
        "explication": r"""1. **La masse se conserve** lors d’une dissolution : le sucre est toujours là, dispersé dans l’eau (figure).
2. **La relation** : $m_{\text{solution}} = m_{\text{solvant}} + m_{\text{soluté}}$.
3. **Calculer** : $160 + 12 = 172$ g.

::: resultat
L’eau sucrée a une masse de $172$ g.
:::

::: attention Erreur fréquente
Répondre $160$ g en pensant que le sucre dissous ne pèse plus rien : sa masse s’ajoute à celle de l’eau.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une solution saturée",
        "partie": _P[1],
        "enonce": r"La solubilité du sel dans l’eau est de $360$ g/L à $20$ °C. On verse $60$ g de sel dans $0{,}15$ L d’eau à $20$ °C et on agite longtemps. Affirmation : « Tout le sel se dissout. »",
        "reponse": False,
        "explication": r"""1. **Calculer la masse maximale dissoute** : $360 \times 0{,}15 = 54$ g (figure).
2. **Comparer** : $60$ g $> 54$ g ; on a versé plus que ce que l’eau peut dissoudre.
3. **Conclure** : $60 - 54 = 6$ g de sel restent au fond ; la solution est saturée. L’affirmation est fausse.

::: resultat
Faux : seuls $54$ g se dissolvent, $6$ g restent au fond ; la solution est saturée.
:::

::: attention Erreur fréquente
Croire qu’en agitant plus longtemps tout finira par se dissoudre : au-delà de la solubilité, l’excès reste solide.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Récupérer le sel d’un mélange de sel, de sable et d’eau",
        "partie": _P[2],
        "enonce": r"Un mélange contient de l’eau, du sel dissous et du sable. Remettre dans l’ordre les étapes qui permettent de récupérer le sel.",
        "etapes": [
            r"Laisser reposer : le sable se dépose au fond (décantation).",
            r"Verser le liquide du dessus sur un filtre (filtration).",
            r"Verser le filtrat limpide dans une coupelle.",
            r"Chauffer la coupelle : l’eau s’évapore.",
            r"Récupérer le sel resté dans la coupelle.",
        ],
        "explication": r"""1. **Retirer le sable d’abord** : la décantation fait tomber le plus gros, la filtration retient les grains restants (figure).
2. **Le filtrat** est limpide mais salé : le sel dissous traverse le filtre.
3. **L’évaporation** chasse l’eau ; le sel, solide, reste dans la coupelle.

::: resultat
Décanter, filtrer, verser le filtrat dans une coupelle, chauffer, récupérer le sel.
:::

::: attention Erreur fréquente
Chauffer avant de filtrer : on récupérerait un mélange de sel et de sable.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "De l’eau douce à partir d’eau de mer",
        "partie": _P[2],
        "enonce": r"Un navigateur veut obtenir de l’eau douce, sans sel, à partir d’eau de mer. Quelle technique choisir ?",
        "choix": [
            r"La distillation : on vaporise l’eau, puis on la liquéfie dans un autre récipient.",
            r"La filtration : le filtre retient le sel.",
            r"La décantation : le sel tombe au fond.",
            r"L’évaporation dans une coupelle : il reste l’eau douce.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le mélange est homogène** : le sel est dissous ; ni la décantation ni la filtration ne peuvent l’arrêter (figure).
2. **La distillation** : on chauffe, l’eau se vaporise ; la vapeur, refroidie dans le réfrigérant, se liquéfie dans un autre récipient ; le sel reste dans le ballon.
3. **L’évaporation simple** récupère le sel, mais l’eau part dans l’air : il ne reste pas d’eau à boire.

::: resultat
La distillation : vaporisation puis liquéfaction ; l’eau recueillie ne contient plus de sel.
:::

::: attention Erreur fréquente
Croire qu’un filtre arrête le sel : une espèce dissoute traverse le filtre avec l’eau.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : masse volumique, flotter ou couler
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La masse volumique d’un sirop",
        "partie": _P[3],
        "enonce": r"On mesure le volume et la masse d’un sirop de grenadine (figure). Quelle est sa masse volumique ?",
        "choix": [r"$1{,}30$ g/mL", r"$0{,}77$ g/mL", r"$9{,}0$ g/mL", r"$1\,170$ g/mL"],
        "bonne": 0,
        "explication": r"""1. **Lire les mesures** : $V = 30{,}0$ mL et $m = 39{,}0$ g, masse du sirop seul (figure).
2. **La formule** : $\rho = \dfrac{m}{V}$.
3. **Calculer** : $\rho = \dfrac{39{,}0}{30{,}0} = 1{,}30$ g/mL.

::: resultat
Le sirop a une masse volumique de $1{,}30$ g/mL.
:::

::: attention Erreur fréquente
Diviser le volume par la masse ($30{,}0 \div 39{,}0 \approx 0{,}77$) : c’est la masse que l’on divise par le volume.
:::""",
        "figure": "c1_enonce",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse volumique d’une figurine",
        "partie": _P[3],
        "enonce": r"Une petite figurine métallique a une masse de $36{,}5$ g. On la plonge dans une éprouvette graduée contenant de l’eau (figure). Quelle est la masse volumique de son métal, en g/cm³ ?",
        "nature": "nombre",
        "reponses": ["7,3"],
        "acceptees": ["7,3", "7,30", "7.3"],
        "refusees": ["1,35", "1,66", "182,5", "0,14"],
        "placeholder": "en g/cm³",
        "explication": r"""1. **Le volume de la figurine** : différence des niveaux, $V = 27{,}0 - 22{,}0 = 5{,}0$ mL, soit $5{,}0$ cm³ (figure).
2. **La formule** : $\rho = \dfrac{m}{V}$.
3. **Calculer** : $\rho = \dfrac{36{,}5}{5{,}0} = 7{,}3$ g/cm³.

::: resultat
Le métal a une masse volumique de $7{,}3$ g/cm³ (c’est celle de l’étain).
:::

::: attention Erreur fréquente
Diviser par le niveau final ($27{,}0$ mL) : le volume de l’objet est la montée du niveau, pas le niveau lu.
:::""",
        "figure": "c2_enonce",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Ce que l’on sait de la masse volumique",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [
            r"Un fil de cuivre et une casserole en cuivre ont la même masse volumique.",
            r"Un bloc de polystyrène et un bloc d’acier de même volume ont la même masse.",
            r"$1$ g/cm³ $= 1$ kg/L.",
            r"$1$ g/mL $= 1$ kg/m³.",
            r"Si l’on connaît $\rho$ et $V$, on calcule la masse par $m = \rho \times V$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La masse volumique dépend de la matière**, pas de la taille de l’objet : le fil et la casserole, en cuivre tous les deux, ont la même (vrai) ; le polystyrène et l’acier, matières différentes, n’ont pas la même : à volume égal, leurs masses diffèrent (faux) (figure).
2. **Les conversions** : $1$ g/cm³ $= 1$ kg/L (vrai) ; $1$ g/mL $= 1\,000$ kg/m³, pas $1$ kg/m³ (faux).
3. **La formule** $\rho = \dfrac{m}{V}$ donne aussi $m = \rho \times V$ (vrai).

::: resultat
Vraies : même matière, même masse volumique ; $1$ g/cm³ $= 1$ kg/L ; $m = \rho \times V$.
:::

::: attention Erreur fréquente
Oublier le facteur $1\,000$ entre g/mL et kg/m³ : un mètre cube, c’est $1\,000$ litres.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une planche de sapin",
        "partie": _P[4],
        "enonce": r"Le bois de sapin a une masse volumique de $450$ kg/m³. Affirmation : « Une planche de sapin coule dans l’eau, car $450$ est plus grand que $1{,}00$. »",
        "reponse": False,
        "explication": r"""1. **Mettre dans la même unité** : $450$ kg/m³ $= 0{,}45$ g/cm³ (on divise par $1\,000$) (figure).
2. **Comparer** : $0{,}45 < 1{,}00$ ; le sapin est moins dense que l’eau.
3. **Conclure** : la planche flotte ; le raisonnement compare deux nombres exprimés dans des unités différentes. L’affirmation est fausse.

::: resultat
Faux : $0{,}45$ g/cm³ $< 1{,}00$ g/cm³, la planche flotte.
:::

::: attention Erreur fréquente
Comparer des kg/m³ à des g/cm³ : avant de comparer deux masses volumiques, on les exprime dans la même unité.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Trier deux plastiques broyés",
        "partie": _P[4],
        "enonce": r"Dans un centre de recyclage, on doit séparer des paillettes de deux plastiques : le PP ($0{,}91$ g/cm³) et le PET ($1{,}38$ g/cm³). Dans quel liquide les verser pour que l’un flotte et l’autre coule ?",
        "choix": [
            r"Dans de l’eau ($1{,}00$ g/cm³).",
            r"Dans de l’éthanol ($0{,}79$ g/cm³).",
            r"Dans une solution très dense ($1{,}60$ g/cm³).",
            r"Dans n’importe quel liquide : il suffit d’agiter fort.",
        ],
        "bonne": 0,
        "explication": r"""1. **La condition** : il faut un liquide plus dense que le PP, pour qu’il flotte, et moins dense que le PET, pour qu’il coule ; sa masse volumique doit être entre $0{,}91$ et $1{,}38$ g/cm³ (figure).
2. **Tester chaque liquide** : l’eau ($1{,}00$) convient ; dans l’éthanol ($0{,}79$), les deux plastiques coulent ; dans la solution à $1{,}60$, les deux flottent.
3. **Conclure** : dans l’eau, le PP flotte et le PET coule ; on les récupère séparément. Agiter ne change pas les masses volumiques.

::: resultat
Dans l’eau : le PP flotte, le PET coule.
:::

::: attention Erreur fréquente
Choisir le liquide le plus dense « pour que ça flotte » : si tout flotte, on ne sépare rien.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Corps purs et mélanges",
        "intro": "Corps pur ou mélange, homogène ou hétérogène, test de l’eau au sulfate de cuivre anhydre.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Solutions et séparation des mélanges",
        "intro": "Soluté, solvant, solution, masse conservée, solubilité, décantation, filtration, évaporation, distillation.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Masse volumique, flotter ou couler",
        "intro": "Calculer une masse volumique, mesurer un volume par déplacement d’eau, convertir, prévoir si un objet flotte.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
