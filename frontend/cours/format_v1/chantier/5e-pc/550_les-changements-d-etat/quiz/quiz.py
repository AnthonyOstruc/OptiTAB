# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les changements d'état » (physique-chimie 5e, notion 550).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (bougie, bol qui se vide, courbe de refroidissement, quatre observations, marmite et
torchon, pot de chocolat pesé, test de l'eau, bloc de glace, cahier de Maëlle, camping de Lila).
Vérifications : verif_quiz.py (palier lu sur la courbe dessinée, courbe de chauffage de la neige cohérente avec les
capacités thermiques et la chaleur de fusion, proportionnalité 100 mL → 109 cm³, masse conservée, égalités
recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_552.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_550", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 550,
    "titre": "Les changements d’état",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : nommer et repérer les changements d'état
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La bougie d’Inès",
        "partie": _P[0],
        "enonce": r"Inès observe une bougie allumée : près de la mèche, la cire solide devient liquide (figure). Comment s’appelle ce changement d’état ?",
        "figure": "a1_enonce",
        "choix": [r"La fusion.", r"La solidification.", r"La vaporisation.", r"La liquéfaction."],
        "bonne": 0,
        "explication": r"""1. **Les états** : au départ, la cire est solide ; à l’arrivée, elle est liquide (figure).
2. **Le nom** : le passage de l’état solide à l’état liquide s’appelle la fusion.
3. **Vérifier** : pour une fusion, il faut chauffer ; c’est bien la flamme qui chauffe la cire.

::: resultat
C’est une fusion : solide $\to$ liquide.
:::

::: attention Erreur fréquente
Répondre « solidification » : la solidification va dans l’autre sens, du liquide vers le solide, quand on refroidit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le bol oublié",
        "partie": _P[1],
        "enonce": r"Nina pose un bol d’eau sur une étagère de sa chambre, à $20$ °C. Quatre jours plus tard, le niveau a baissé, alors que personne n’y a touché (figure). Elle affirme : « L’eau s’est évaporée, même si elle est restée loin de $100$ °C. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Ce qui s’est passé** : une partie de l’eau liquide est devenue de la vapeur d’eau, un gaz invisible, qui s’est mélangée à l’air (figure).
2. **L’évaporation** : c’est une vaporisation lente, qui se fait à la surface du liquide, à n’importe quelle température.
3. **Conclure** : l’eau n’a pas besoin d’atteindre $100$ °C pour s’évaporer ; l’affirmation est vraie.

::: resultat
Vrai : l’eau s’évapore à toute température, ici à $20$ °C.
:::

::: attention Erreur fréquente
Croire qu’il faut $100$ °C pour que l’eau devienne de la vapeur : $100$ °C est la température d’ébullition, pas celle de l’évaporation.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le refroidissement de Yanis",
        "partie": _P[2],
        "enonce": r"Au laboratoire, Yanis laisse refroidir un tube d’acide stéarique liquide, un corps pur, et relève sa température (figure). Pendant combien de minutes dure le palier ?",
        "figure": "a3_enonce",
        "reponses": ["10"],
        "nature": "nombre",
        "unite": "min",
        "acceptees": ["10"],
        "refusees": ["14", "4", "70"],
        "explication": r"""1. **Repérer le palier** : c’est la partie horizontale de la courbe, où la température ne change pas : ici à $70$ °C (figure).
2. **Lire les durées** : le palier commence à $4$ min et finit à $14$ min.
3. **Calculer** : $14 - 4 = 10$ ; pendant ces $10$ min, l’acide stéarique se solidifie.

::: resultat
Le palier dure $10$ min.
:::

::: attention Erreur fréquente
Répondre $14$ min, l’instant où le palier finit : une durée se calcule par une soustraction, fin moins début.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre observations",
        "partie": _P[0],
        "enonce": r"Hugo a noté quatre observations (figure). Associer chaque observation au changement d’état qu’elle montre.",
        "figure": "a4_enonce",
        "gauche": [r"Le gel hydroalcoolique étalé sur les mains disparaît en quelques secondes.",
                   r"Une nuit glaciale, du givre se dépose sur une toile d’araignée, sans passer par l’état liquide.",
                   r"La lave d’un volcan refroidit et devient de la roche.",
                   r"Un bloc de glace carbonique rapetisse sans jamais laisser de liquide."],
        "droite": [r"Vaporisation.", r"Condensation.", r"Solidification.", r"Sublimation."],
        "explication": r"""1. **Repérer les états** : pour chaque observation, on note l’état de départ et l’état d’arrivée (figure).
2. **Le gel et la lave** : le gel liquide devient un gaz : vaporisation ; la lave liquide devient une roche solide : solidification.
3. **Le givre et la glace carbonique** : la vapeur d’eau, un gaz, devient du givre solide : condensation ; la glace carbonique solide devient directement un gaz : sublimation.

::: resultat
Gel : vaporisation ; givre : condensation ; lave : solidification ; glace carbonique : sublimation.
:::

::: attention Erreur fréquente
Confondre condensation et liquéfaction : la condensation donne un solide (le givre), la liquéfaction donne un liquide (la buée).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La marmite et le torchon",
        "partie": _P[1],
        "enonce": r"Au bord de la mer, Elsa fait bouillir de l’eau dans une marmite pour cuire du riz, et suspend un torchon mouillé dehors (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Dans la marmite, des bulles se forment dans tout le liquide : c’est l’ébullition.",
            r"L’ébullition se fait seulement à la surface de l’eau.",
            r"Le torchon sèche plus vite s’il y a du vent.",
            r"Les grosses bulles qui montent dans la marmite sont des bulles d’air.",
            r"Au bord de la mer, l’eau de la marmite bout à environ $100$ °C.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La marmite** : l’eau bout ; des bulles de vapeur d’eau se forment dans tout le liquide et montent : c’est l’ébullition, à environ $100$ °C au niveau de la mer (figure).
2. **Le torchon** : l’eau s’en va par évaporation, lentement, à la surface ; le vent renouvelle l’air autour du torchon et accélère l’évaporation.
3. **Les pièges** : l’ébullition ne se fait pas seulement en surface, c’est l’évaporation qui se fait en surface ; les bulles contiennent de la vapeur d’eau, pas de l’air.

::: resultat
Vraies : des bulles se forment dans tout le liquide, c’est l’ébullition ; le torchon sèche plus vite avec du vent ; au bord de la mer, l’eau bout à environ $100$ °C.
:::

::: attention Erreur fréquente
Croire que les bulles de l’eau qui bout sont de l’air : ce sont des bulles de vapeur d’eau, formées dans le liquide.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : masse, volume et test de l'eau
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le pot de Noé",
        "partie": _P[3],
        "enonce": r"Noé pèse un pot fermé rempli de pépites de chocolat : $350$ g. Il fait fondre le chocolat au bain-marie, sans ouvrir le pot, l’essuie et le pèse de nouveau (figure). Que lit-il ?",
        "figure": "b1_enonce",
        "choix": [r"$350$ g, car la masse ne change pas.", r"Moins de $350$ g, car un liquide est plus léger qu’un solide.",
                  r"Plus de $350$ g, car le chocolat fondu prend plus de place.", r"Moins de $350$ g, car une partie du chocolat a disparu en fondant."],
        "bonne": 0,
        "explication": r"""1. **Le pot est fermé** : rien n’entre et rien ne sort ; le chocolat change seulement d’état (figure).
2. **La masse** : pendant un changement d’état, la masse se conserve ; la quantité de matière reste la même.
3. **Conclure** : la balance affiche toujours $350$ g.

::: resultat
Noé lit $350$ g : la masse ne change pas.
:::

::: attention Erreur fréquente
Penser qu’un liquide pèse moins qu’un solide : en changeant d’état, la matière garde sa masse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La couleur du test",
        "partie": _P[4],
        "enonce": r"Clémence prépare le test de l’eau (figure). Elle affirme : « Le sulfate de cuivre anhydre est bleu ; il devient blanc au contact de l’eau. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Le réactif** : le sulfate de cuivre anhydre, c’est-à-dire sans eau, est une poudre blanche (figure).
2. **Le test** : au contact d’un liquide qui contient de l’eau, la poudre devient bleue.
3. **Conclure** : Clémence inverse les couleurs ; l’affirmation est fausse.

::: resultat
Faux : le sulfate de cuivre anhydre est blanc, et il devient bleu en présence d’eau.
:::

::: attention Erreur fréquente
Inverser les couleurs : blanc sans eau, bleu avec de l’eau.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le bloc de glace de Romane",
        "partie": _P[3],
        "enonce": r"Romane laisse fondre un bloc de glace de $327$ cm$^3$ dans un pichet (figure). Sachant que $100$ mL d’eau liquide donnent environ $109$ cm$^3$ de glace, quel volume d’eau liquide obtient-elle, en mL ?",
        "figure": "b3_enonce",
        "reponses": ["300"],
        "nature": "nombre",
        "unite": "mL",
        "acceptees": ["300"],
        "refusees": ["327", "318", "336"],
        "explication": r"""1. **La proportionnalité** : $109$ cm$^3$ de glace donnent $100$ mL d’eau liquide ; on cherche combien de fois $109$ il y a dans $327$ (figure).
2. **Calculer** : $327 \div 109 = 3$, donc l’eau liquide occupe $100 \times 3 = 300$ mL.
3. **Interpréter** : en fondant, la glace donne un volume d’eau liquide plus petit ; la masse, elle, ne change pas.

::: resultat
Romane obtient environ $300$ mL d’eau liquide.
:::

::: attention Erreur fréquente
Répondre $327$ mL, comme si le volume ne changeait pas : seule la masse se conserve, le volume diminue à la fusion.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le test de Théo",
        "partie": _P[4],
        "enonce": r"Théo veut savoir si un liquide incolore contient de l’eau. Il dispose du matériel de la figure. Remettre les étapes du test dans l’ordre.",
        "figure": "b4_enonce",
        "etapes": [
            r"Déposer un peu de sulfate de cuivre anhydre dans une coupelle.",
            r"Ajouter quelques gouttes du liquide à tester sur la poudre.",
            r"Observer la couleur de la poudre.",
            r"Conclure : si la poudre est devenue bleue, le liquide contient de l’eau.",
        ],
        "explication": r"""1. **Préparer** : on dépose d’abord la poudre blanche de sulfate de cuivre anhydre dans une coupelle (figure).
2. **Tester** : on ajoute ensuite quelques gouttes du liquide, puis on observe la couleur de la poudre.
3. **Conclure** : on ne conclut qu’après l’observation ; une poudre bleue montre la présence d’eau, une poudre restée blanche son absence.

::: resultat
Poudre dans la coupelle, gouttes du liquide, observation de la couleur, conclusion.
:::

::: attention Erreur fréquente
Conclure avant d’avoir observé la couleur : la conclusion vient toujours en dernier.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Maëlle",
        "partie": _P[5],
        "enonce": r"Maëlle a écrit cinq phrases dans son cahier à propos des trois situations de la figure. Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La buée sur une vitre, c’est de la vapeur d’eau.",
            r"La vapeur d’eau est invisible.",
            r"Un glaçon qui fond dans un bocal fermé perd de la masse.",
            r"Le « nuage » blanc au-dessus d’une casserole qui bout est fait de gouttelettes d’eau liquide.",
            r"En fondant, la glace donne un volume d’eau liquide plus grand.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **La vapeur et la buée** : la vapeur d’eau est un gaz invisible ; la buée et le « nuage » blanc au-dessus de la casserole sont faits de gouttelettes d’eau liquide (figure).
2. **La masse** : dans un bocal fermé, la masse se conserve pendant la fusion du glaçon.
3. **Le volume** : en fondant, la glace donne un volume d’eau liquide plus petit, puisque l’eau prend plus de place en gelant.

::: resultat
Vraies : la vapeur d’eau est invisible ; le « nuage » blanc au-dessus d’une casserole qui bout est fait de gouttelettes d’eau liquide.
:::

::: attention Erreur fréquente
Appeler « vapeur » tout ce qui est blanc et flotte : ce qu’on voit, ce sont des gouttelettes d’eau liquide ; la vapeur, elle, ne se voit pas.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nommer et repérer les changements d’état",
        "intro": "Nommer les six changements d’état, distinguer évaporation et ébullition, et lire un palier sur une courbe de température.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Masse, volume et test de l’eau",
        "intro": "Prévoir la masse et le volume pendant un changement d’état, tester la présence d’eau et éviter les pièges classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
