# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La masse volumique » (PC 4e, notion 535).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (balance, éprouvettes, cubes, flottaison repris du cours).
Parties = les cinq sections de contenu du cours ; la section VI « Les erreurs à éviter » récapitule les pièges des
parties I à V : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (définition, unités), _P[2:3] (mesurer), _P[3:5] (calculer, flotter ou couler).
Données différentes du cours (cubes de 8 cm³ ; litre d'huile, d'eau, de miel ; air 1,2 g/L ; éthanol 50 mL ; caillou
60 → 75 mL ; 20 cm³ d'aluminium ; 2 L d'huile ; liège 24 %, glaçon 92 % ; vinaigrette ; hélium), des exercices (cubes
de 3 cm ; huile 40 mL ; œuf, eau très salée, mer Morte ; Inès 50 → 60 mL ; glycérine ; lingot 8 × 4 × 1,5 cm) et de la
fiche : zinc 7,1 g/cm³ (40 cm³ → 284 g) ; canette 13,5 g / 5 cm³ et cadre 1 620 g / 600 cm³ ; presse-papier en verre
75 g / 30 cm³ ; mercure 13,6 g/cm³ ; jus de pomme 80 mL ; sirop d'érable 70 mL / 93,1 g ; eau à 20 et 80 °C ; galet
45 → 57 mL, 31,2 g ; clé en laiton 35 → 41 mL, 51,0 g ; titane ; lingot d'argent 1 260 g ; bille de verre ; paraffine,
hêtre, balsa, polystyrène ; huile et eau salée 1,10 avec polypropylène, polyéthylène, nylon.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_535", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 535,
    "titre": "La masse volumique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définition et unités
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sens d’une masse volumique",
        "partie": _P[0],
        "enonce": r"La masse volumique du zinc vaut $7{,}1$ g/cm³. Que signifie cette valeur ?",
        "choix": [
            r"$1$ cm³ de zinc a une masse de $7{,}1$ g.",
            r"Tout objet en zinc a une masse de $7{,}1$ g.",
            r"Tout objet en zinc a un volume de $7{,}1$ cm³.",
            r"$7{,}1$ g de zinc occupent $1$ L.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : la masse volumique d’une matière est la masse d’un volume donné de cette matière, ici $1$ cm³ (figure).
2. **La lecture** : « $7{,}1$ g/cm³ » se lit « $7{,}1$ grammes par centimètre cube » : chaque cm³ de zinc a une masse de $7{,}1$ g.
3. **Un objet plus gros** : un morceau de $40$ cm³ a une masse de $40 \times 7{,}1 = 284$ g ; sa masse change avec sa taille, sa masse volumique reste $7{,}1$ g/cm³.

::: resultat
$1$ cm³ de zinc a une masse de $7{,}1$ g.
:::

::: attention Erreur fréquente
Prendre la masse volumique pour la masse d’un objet : la masse dépend de la taille de l’objet, la masse volumique ne dépend que de la matière.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La canette et le cadre",
        "partie": _P[0],
        "enonce": r"Une canette en aluminium a une masse de $13{,}5$ g pour un volume de $5$ cm³ ; un cadre de vélo en aluminium, une masse de $1\,620$ g pour $600$ cm³. Affirmation : « Le cadre a une masse volumique plus grande que la canette, puisqu’il est plus lourd. »",
        "reponse": False,
        "explication": r"""1. **La canette** : $\rho = \dfrac{m}{V} = \dfrac{13{,}5}{5} = 2{,}7$ g/cm³ (figure).
2. **Le cadre** : $\rho = \dfrac{1\,620}{600} = 2{,}7$ g/cm³ : la même valeur.
3. **La conclusion** : le cadre est plus lourd parce qu’il est plus gros ; la masse volumique, caractéristique de l’aluminium, est la même. L’affirmation est fausse.

::: resultat
Faux : les deux objets ont la même masse volumique, $2{,}7$ g/cm³.
:::

::: attention Erreur fréquente
Comparer les masses au lieu des masses volumiques : pour une même matière, un objet plus gros est plus lourd, mais sa masse volumique ne change pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le presse-papier en verre",
        "partie": _P[0],
        "enonce": r"Un presse-papier en verre a une masse de $75$ g et un volume de $30$ cm³. Calculer la masse volumique du verre, en g/cm³.",
        "nature": "nombre",
        "reponses": ["2,5"],
        "acceptees": ["2,5", "2.5", "2,50"],
        "refusees": ["0,4", "2250", "45"],
        "unite": "g/cm³",
        "placeholder": "masse volumique en g/cm³",
        "explication": r"""1. **Les données** : $m = 75$ g et $V = 30$ cm³ (figure).
2. **La relation** : $\rho = \dfrac{m}{V} = \dfrac{75}{30} = 2{,}5$.
3. **L’unité** : des grammes divisés par des cm³ donnent des g/cm³ ; le verre est $2{,}5$ fois plus dense que l’eau.

::: resultat
La masse volumique du verre vaut $2{,}5$ g/cm³.
:::

::: attention Erreur fréquente
Calculer $\dfrac{V}{m} = \dfrac{30}{75} = 0{,}4$ : la masse volumique est la masse divisée par le volume.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des écritures égales",
        "partie": _P[1],
        "enonce": r"Associer chaque masse volumique à la valeur qui lui est égale.",
        "gauche": [r"$0{,}8$ g/cm³", r"$4\,500$ kg/m³", r"$1{,}8$ g/L", r"$1{,}5$ kg/L"],
        "droite": [r"$800$ kg/m³", r"$4{,}5$ g/cm³", r"$1{,}8$ kg/m³", r"$1\,500$ kg/m³"],
        "explication": r"""1. **Les équivalences** : $1$ g/cm³ $= 1$ g/mL $= 1$ kg/L $= 1\,000$ kg/m³, et $1$ g/L $= 1$ kg/m³ (figure).
2. **Vers les kg/m³** : on multiplie par $1\,000$ : $0{,}8$ g/cm³ $= 800$ kg/m³ et $1{,}5$ kg/L $= 1\,500$ kg/m³ ; $1{,}8$ g/L $= 1{,}8$ kg/m³, même nombre.
3. **Vers les g/cm³** : on divise par $1\,000$ : $4\,500$ kg/m³ $= 4{,}5$ g/cm³.

::: resultat
$0{,}8$ g/cm³ et $800$ kg/m³ ; $4\,500$ kg/m³ et $4{,}5$ g/cm³ ; $1{,}8$ g/L et $1{,}8$ kg/m³ ; $1{,}5$ kg/L et $1\,500$ kg/m³.
:::

::: attention Erreur fréquente
Confondre le g/L et le g/cm³ : $1$ L vaut $1\,000$ cm³, donc $1{,}8$ g/L ne vaut que $0{,}0018$ g/cm³.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le mercure",
        "partie": _P[1],
        "enonce": r"Le mercure, un métal liquide, a une masse volumique de $13{,}6$ g/cm³. Cocher les affirmations vraies.",
        "choix": [
            r"$1$ mL de mercure a une masse de $13{,}6$ g.",
            r"$1$ L de mercure a une masse de $13{,}6$ g.",
            r"Sa masse volumique vaut $13\,600$ kg/m³.",
            r"Sa masse volumique vaut $13{,}6$ kg/L.",
            r"Sa masse volumique vaut $0{,}0136$ kg/m³.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le millilitre** : $1$ mL $= 1$ cm³, donc $13{,}6$ g/cm³ $= 13{,}6$ g/mL : $1$ mL de mercure a une masse de $13{,}6$ g (vrai) (figure).
2. **Le litre** : $1$ L contient $1\,000$ mL, soit $13\,600$ g $= 13{,}6$ kg ; donc $13{,}6$ kg/L (vrai), et non $13{,}6$ g par litre (faux).
3. **Le mètre cube** : de g/cm³ vers kg/m³, on multiplie par $1\,000$ : $13\,600$ kg/m³ (vrai) ; $0{,}0136$ correspond à une division (faux).

::: resultat
Vraies : $13{,}6$ g pour $1$ mL ; $13\,600$ kg/m³ ; $13{,}6$ kg/L.
:::

::: attention Erreur fréquente
Garder le même nombre en changeant une seule unité : passer du mL au L sans passer du g au kg change la valeur ($13{,}6$ g/mL $= 13\,600$ g/L).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : mesurer une masse volumique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Peser un liquide",
        "partie": _P[2],
        "enonce": r"Pour mesurer la masse volumique du jus de pomme, on doit peser le jus contenu dans un bécher. Que faut-il faire avant d’y verser le jus ?",
        "choix": [
            r"Poser le bécher vide sur la balance et appuyer sur « tare ».",
            r"Verser le jus directement sur le plateau de la balance.",
            r"Remplir le bécher de jus, puis appuyer sur « tare ».",
            r"Retourner le bécher sur la balance pour le vider.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le problème** : la balance pèserait le jus et le bécher ensemble (figure).
2. **La tare** : on pose le bécher vide et on appuie sur « tare » : la balance affiche $0$ ; elle ne compte plus la masse du bécher.
3. **La pesée** : on verse ensuite le jus, mesuré à l’éprouvette ; la balance affiche la masse du jus seul.

::: resultat
Il faut tarer la balance avec le bécher vide.
:::

::: attention Erreur fréquente
Appuyer sur « tare » après avoir versé le liquide : la balance afficherait $0$, la masse du jus serait perdue.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le sirop d’érable",
        "partie": _P[2],
        "enonce": r"On mesure $70$ mL de sirop d’érable à l’éprouvette, puis on les verse dans un bécher posé sur une balance tarée (figure). Calculer la masse volumique du sirop, en g/mL.",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["1,33"],
        "acceptees": ["1,33", "1.33", "1,330"],
        "refusees": ["0,75", "6517", "133"],
        "unite": "g/mL",
        "placeholder": "masse volumique en g/mL",
        "explication": r"""1. **Les mesures** : $V = 70$ mL (éprouvette) et $m = 93{,}1$ g (balance tarée avec le bécher vide) (figure).
2. **Le calcul** : $\rho = \dfrac{m}{V} = \dfrac{93{,}1}{70} = 1{,}33$ g/mL.
3. **La vérification** : $1{,}33 > 1{,}0$ : le sirop, très sucré, est plus dense que l’eau ; $70$ mL d’eau auraient une masse de $70$ g seulement.

::: resultat
La masse volumique du sirop d’érable vaut $1{,}33$ g/mL.
:::

::: attention Erreur fréquente
Calculer $\dfrac{70}{93{,}1} \approx 0{,}75$ : c’est le volume divisé par la masse, pas la masse volumique.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’eau chauffée",
        "partie": _P[2],
        "enonce": r"On chauffe de l’eau de $20$ °C à $80$ °C. Affirmation : « Sa masse volumique diminue un peu. »",
        "reponse": True,
        "explication": r"""1. **La masse** : en chauffant, on n’ajoute ni n’enlève d’eau : la masse ne change pas (figure).
2. **Le volume** : l’eau se dilate, son volume augmente un peu.
3. **La masse volumique** : $\rho = \dfrac{m}{V}$ avec la même masse et un volume plus grand : elle diminue, de $0{,}998$ g/cm³ à $20$ °C à $0{,}972$ g/cm³ à $80$ °C. L’affirmation est vraie.

::: resultat
Vrai : la masse volumique de l’eau diminue un peu quand elle chauffe.
:::

::: attention Erreur fréquente
Croire que la masse volumique ne change jamais : elle est caractéristique d’une matière à une température donnée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La masse volumique d’un galet",
        "partie": _P[2],
        "enonce": r"Remettre dans l’ordre les étapes pour mesurer la masse volumique d’un galet, qui doit être pesé bien sec.",
        "etapes": [
            r"Peser le galet sec sur la balance.",
            r"Verser de l’eau dans une éprouvette graduée et lire le volume $V_1$.",
            r"Plonger entièrement le galet dans l’éprouvette et lire le volume $V_2$.",
            r"Calculer $V = V_2 - V_1$, puis $\rho = \dfrac{m}{V}$.",
        ],
        "explication": r"""1. **La masse d’abord** : on pèse le galet sec ; mouillé, il emporterait de l’eau et paraîtrait plus lourd (figure).
2. **Le volume ensuite** : on lit $V_1$, puis on plonge entièrement le galet et on lit $V_2$ ; le galet a chassé un volume d’eau égal au sien.
3. **Le calcul à la fin** : $V = V_2 - V_1$, puis $\rho = \dfrac{m}{V}$.

::: resultat
Peser ; lire $V_1$ ; plonger le galet et lire $V_2$ ; calculer.
:::

::: attention Erreur fréquente
Prendre $V_2$ pour le volume du galet : il faut retirer le volume d’eau versé au départ, $V = V_2 - V_1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La clé en laiton",
        "partie": _P[2],
        "enonce": r"Pour mesurer la masse volumique d’une clé en laiton, on la pèse, puis on la plonge dans une éprouvette graduée (figure). Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"Le volume de la clé est de $41$ cm³.",
            r"Le volume de la clé est de $6$ cm³.",
            r"Sa masse volumique vaut $8{,}5$ g/cm³.",
            r"Sa masse volumique vaut environ $1{,}24$ g/cm³.",
            r"Une erreur de lecture de $1$ mL changerait nettement le résultat, car le volume mesuré est petit.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le volume** : $V = V_2 - V_1 = 41 - 35 = 6$ mL $= 6$ cm³ (vrai) ; $41$ cm³ est le volume d’eau et de clé ensemble (faux) (figure).
2. **La masse volumique** : $\rho = \dfrac{51{,}0}{6} = 8{,}5$ g/cm³ (vrai) ; $\dfrac{51{,}0}{41} \approx 1{,}24$ vient du mauvais volume (faux).
3. **La précision** : avec $5$ ou $7$ cm³, on trouverait $10{,}2$ ou environ $7{,}3$ g/cm³ ; sur un si petit volume, $1$ mL d’erreur change beaucoup le résultat (vrai).

::: resultat
Vraies : $6$ cm³ ; $8{,}5$ g/cm³ ; une erreur de $1$ mL changerait nettement le résultat.
:::

::: attention Erreur fréquente
Lire le niveau en haut des bords relevés de la surface : on lit au niveau du bas de la surface (le ménisque), l’œil à sa hauteur.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : calculer, flotter ou couler
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une masse",
        "partie": _P[3],
        "enonce": r"On connaît la masse volumique $\rho$ d’une matière et le volume $V$ d’un objet fait de cette matière. Quelle relation donne la masse $m$ de l’objet ?",
        "choix": [r"$m = \rho \times V$", r"$m = \dfrac{\rho}{V}$", r"$m = \dfrac{V}{\rho}$", r"$m = \rho + V$"],
        "bonne": 0,
        "explication": r"""1. **La relation de départ** : $\rho = \dfrac{m}{V}$ (figure).
2. **La transformation** : on multiplie les deux côtés par $V$ : $m = \rho \times V$ ; de même, $V = \dfrac{m}{\rho}$.
3. **Un exemple** : $10$ cm³ de titane ($4{,}5$ g/cm³) ont une masse $m = 4{,}5 \times 10 = 45$ g.

::: resultat
$m = \rho \times V$.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier : la masse grandit avec le volume, elle est donc le produit $\rho \times V$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le lingot d’argent",
        "partie": _P[3],
        "enonce": r"Un lingot d’argent a une masse de $1\,260$ g. La masse volumique de l’argent vaut $10{,}5$ g/cm³. Calculer le volume du lingot, en cm³.",
        "nature": "nombre",
        "reponses": ["120"],
        "acceptees": ["120", "120,0", "120.0"],
        "refusees": ["13230", "0,0083", "0,12"],
        "unite": "cm³",
        "placeholder": "volume en cm³",
        "explication": r"""1. **La forme utile** : on cherche un volume : $V = \dfrac{m}{\rho}$ (figure).
2. **Le calcul** : $V = \dfrac{1\,260}{10{,}5} = 120$ cm³ (des grammes divisés par des g/cm³ donnent des cm³).
3. **La vérification** : $10{,}5 \times 120 = 1\,260$ g, on retrouve bien la masse du lingot.

::: resultat
Le lingot a un volume de $120$ cm³.
:::

::: attention Erreur fréquente
Multiplier la masse par la masse volumique ($13\,230$) : pour trouver un volume, on divise la masse par la masse volumique.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La bille de verre",
        "partie": _P[4],
        "enonce": r"Une bille de verre ($2{,}5$ g/cm³) a une masse de $2$ g seulement. Affirmation : « Elle flotte sur l’eau, car elle est très légère. »",
        "reponse": False,
        "explication": r"""1. **La règle** : un objet plein flotte si sa masse volumique est plus petite que celle du liquide, et coule si elle est plus grande (figure).
2. **La comparaison** : verre $2{,}5$ g/cm³ $>$ eau $1{,}0$ g/cm³.
3. **La conclusion** : la bille coule, même si sa masse est petite ; l’affirmation est fausse.

::: resultat
Faux : la bille de verre coule, car $2{,}5 > 1{,}0$.
:::

::: attention Erreur fréquente
Penser que les objets légers flottent et les lourds coulent : ce n’est pas la masse qui compte, mais la masse volumique.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Plus ou moins enfoncés",
        "partie": _P[4],
        "enonce": r"Quatre blocs pleins de même forme flottent sur l’eau ($1{,}0$ g/cm³). Les ranger du plus enfoncé au moins enfoncé.",
        "etapes": [
            r"le bloc de paraffine ($0{,}90$ g/cm³)",
            r"le bloc de hêtre ($0{,}70$ g/cm³)",
            r"le bloc de balsa ($0{,}16$ g/cm³)",
            r"le bloc de polystyrène expansé ($0{,}03$ g/cm³)",
        ],
        "explication": r"""1. **La partie immergée** : un objet qui flotte s’enfonce d’autant plus que sa masse volumique est proche de celle du liquide ; ici, elle vaut $\dfrac{\rho}{1{,}0}$ de sa hauteur (figure).
2. **Les pourcentages** : paraffine $90$ %, hêtre $70$ %, balsa $16$ %, polystyrène expansé $3$ %.
3. **Le classement** : on range les masses volumiques de la plus grande à la plus petite.

::: resultat
Paraffine ; hêtre ; balsa ; polystyrène expansé.
:::

::: attention Erreur fréquente
Croire que le bloc le moins dense est le plus enfoncé : au contraire, plus un objet est léger pour son volume, plus il flotte haut.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le bocal à deux liquides",
        "partie": _P[4],
        "enonce": r"Dans un bocal, on verse de l’huile ($0{,}92$ g/cm³) et de l’eau salée ($1{,}10$ g/cm³), qui ne se mélangent pas. On y lâche un bouchon en polypropylène ($0{,}90$ g/cm³), une perle en polyéthylène ($0{,}96$ g/cm³) et un bouton en nylon ($1{,}14$ g/cm³). Cocher les affirmations vraies.",
        "choix": [
            r"L’huile forme la couche du haut.",
            r"Le bouchon en polypropylène flotte à la surface de l’huile.",
            r"Le bouton en nylon flotte sur l’eau salée, car il est plus dense que l’huile.",
            r"La perle en polyéthylène s’arrête entre l’huile et l’eau salée.",
            r"La perle en polyéthylène flotte à la surface de l’huile, car elle est légère.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les couches** : des liquides non miscibles se rangent du plus dense en bas au moins dense en haut : l’huile ($0{,}92$) au-dessus de l’eau salée ($1{,}10$) (vrai) (figure).
2. **Le bouchon et la perle** : $0{,}90 < 0{,}92$, le bouchon flotte sur l’huile (vrai) ; $0{,}92 < 0{,}96 < 1{,}10$, la perle traverse l’huile et flotte sur l’eau salée : elle s’arrête entre les deux (vrai), pas à la surface (faux).
3. **Le bouton** : $1{,}14 > 1{,}10$, il est plus dense que les deux liquides et tombe au fond (faux).

::: resultat
Vraies : l’huile en haut ; le bouchon à la surface de l’huile ; la perle entre l’huile et l’eau salée.
:::

::: attention Erreur fréquente
Ne comparer qu’à un seul liquide : un objet s’arrête au niveau du liquide dont la masse volumique est juste supérieure à la sienne.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Définition et unités",
        "intro": "Comprendre ce que mesure la masse volumique, la calculer avec ρ = m / V et passer d’une unité à l’autre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Mesurer une masse volumique",
        "intro": "Peser un liquide avec la tare, mesurer le volume d’un solide par déplacement d’eau, calculer et critiquer une mesure.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculer, flotter ou couler",
        "intro": "Calculer une masse ou un volume, prévoir si un objet flotte, ranger des liquides et des objets superposés.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
