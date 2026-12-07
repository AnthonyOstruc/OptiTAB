# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Dissolution, solubilité et miscibilité » (physique-chimie 5e, notion 552).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (arrosoir et engrais, pesée avant et après, carafe tarée, trois béchers, seau de sirop,
quatre observations, citronnade, éprouvette d'huile sur balance, test de miscibilité, cahier, olives en saumure).
Vérifications : verif_quiz.py (masses recalculées, masses maximales et dépôts, masse d'un volume d'huile, égalités
recalculées, données absentes des sources).
Parties = sections I à VII du cours (cours_554.txt) ; quiz _P[0:3] et _P[3:7].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_552", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 552,
    "titre": "Dissolution, solubilité et miscibilité",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : soluté, solvant, masse et solubilité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’arrosoir de Nour",
        "partie": _P[0],
        "enonce": r"Pour nourrir ses plantes, Nour verse une cuillerée d’engrais en poudre dans un arrosoir d’eau et remue : l’eau devient bleue et limpide, on ne voit plus la poudre (figure). Quelle phrase est juste ?",
        "figure": "a1_enonce",
        "choix": [r"Le soluté est l’engrais et le solvant est l’eau.", r"Le soluté est l’eau et le solvant est l’engrais.",
                  r"Le soluté est l’eau bleue obtenue, puisque c’est le mélange final.",
                  r"Il n’y a plus de soluté, puisque l’engrais ne se voit plus."],
        "bonne": 0,
        "explication": r"""1. **Le soluté** : c’est la substance que l’on dissout, ajoutée en petite quantité et qui « disparaît » : l’engrais (figure).
2. **Le solvant** : c’est le liquide qui la reçoit : l’eau de l’arrosoir.
3. **La solution** : l’eau bleue et limpide obtenue est la solution ; l’engrais y est toujours présent, c’est lui qui colore l’eau.

::: resultat
Le soluté est l’engrais, le solvant est l’eau ; l’eau bleue obtenue est la solution.
:::

::: attention Erreur fréquente
Inverser soluté et solvant : le solvant est le liquide qui reçoit ; le soluté est ce que l’on y dissout.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pesée de Margaux",
        "partie": _P[1],
        "enonce": r"Margaux pose sur une balance un verre d’eau et un sachet de sucre : la balance affiche $268$ g. Elle verse le sucre dans l’eau, remue jusqu’à ce qu’il ne se voie plus, puis repose le sachet vide à côté du verre (figure). Elle affirme : « La balance va afficher moins de $268$ g, puisque le sucre a disparu. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Ce qui est pesé** : avant comme après, la balance porte le verre, l’eau, le sucre et le sachet ; seul le sucre a changé de place (figure).
2. **La règle** : lors d’une dissolution, la masse se conserve ; le sucre dissous est invisible, mais il est toujours là.
3. **Conclure** : la balance affichera toujours $268$ g ; l’affirmation est fausse.

::: resultat
Faux : la masse se conserve, la balance affiche toujours $268$ g.
:::

::: attention Erreur fréquente
Croire que le soluté disparaît : l’eau a un goût sucré, et le sucre réapparaît si l’on fait évaporer l’eau.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La carafe d’Ilyes",
        "partie": _P[1],
        "enonce": r"Ilyes pose une carafe vide sur une balance et appuie sur la touche TARE, puis verse de l’eau : la balance affiche $480$ g. Il ajoute du sucre et remue jusqu’à ce qu’il soit entièrement dissous : la balance affiche alors $517$ g (figure). Quelle masse de sucre a-t-il dissoute, en g ?",
        "figure": "a3_enonce",
        "reponses": ["37"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["37"],
        "refusees": ["517", "997", "480"],
        "explication": r"""1. **La tare** : la balance ne compte pas la carafe ; elle affiche la masse de l’eau, puis celle de l’eau sucrée (figure).
2. **La règle** : masse de la solution $=$ masse du solvant $+$ masse du soluté, donc masse du sucre $= 517 - 480 = 37$ g.
3. **Vérifier** : $480 + 37 = 517$ g ; on retrouve bien la seconde pesée.

::: resultat
Ilyes a dissous $37$ g de sucre.
:::

::: attention Erreur fréquente
Répondre $517$ g : c’est la masse de l’eau sucrée, pas celle du sucre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les trois béchers d’Elio",
        "partie": _P[2],
        "enonce": r"Elio verse un peu de sel, beaucoup de sel ou un peu de sable dans trois béchers contenant le même volume d’eau, puis agite longtemps chacun (figure). Associer chaque description à son nom.",
        "figure": "a4_enonce",
        "gauche": [r"Le liquide du bécher où tout le sel ajouté a disparu.",
                   r"Le liquide limpide situé au-dessus du sel resté au fond.",
                   r"Les grains de sel restés au fond malgré l’agitation.",
                   r"Le sable resté au fond, alors qu’Elio en a mis très peu."],
        "droite": [r"Une solution non saturée.", r"Une solution saturée.", r"Le soluté en trop, qui n’a pas pu se dissoudre.",
                   r"Un solide insoluble dans l’eau."],
        "explication": r"""1. **Un peu de sel** : tout le sel a disparu en agitant ; on pourrait encore en dissoudre : la solution n’est pas saturée (figure).
2. **Beaucoup de sel** : du sel reste au fond malgré l’agitation : c’est le soluté en trop ; le liquide limpide au-dessus est une solution saturée.
3. **Le sable** : même en très petite quantité, il ne se dissout pas : il est insoluble dans l’eau.

::: resultat
Tout le sel a disparu : solution non saturée ; liquide au-dessus du sel resté au fond : solution saturée ; grains de sel au fond : soluté en trop ; sable : solide insoluble.
:::

::: attention Erreur fréquente
Appeler « saturé » le dépôt lui-même : c’est le liquide au-dessus du dépôt qui est la solution saturée.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le sirop des abeilles",
        "partie": _P[2],
        "enonce": r"Pour nourrir ses abeilles, Joseph veut dissoudre $3$ kg de sucre dans $1{,}2$ L d’eau à $20$ °C (figure). Donnée : à $20$ °C, on peut dissoudre au plus $2~000$ g de sucre dans $1$ L d’eau. Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"À $20$ °C, Joseph peut dissoudre au plus $2~400$ g de sucre dans son eau.",
            r"En remuant assez longtemps, tout le sucre finira par se dissoudre à $20$ °C.",
            r"À $20$ °C, $600$ g de sucre resteront au fond du seau.",
            r"En chauffant l’eau, il pourrait dissoudre davantage de sucre.",
            r"Au-dessus du dépôt, le sirop obtenu à $20$ °C n’est pas saturé.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La masse maximale** : masse maximale $=$ solubilité $\times$ volume, soit $2~000 \times 1{,}2 = 2~400$ g de sucre au plus, à $20$ °C (figure).
2. **Comparer** : $3$ kg font $3~000$ g, plus que $2~400$ g ; $3~000 - 2~400 = 600$ g resteront au fond, même en remuant longtemps ; le sirop au-dessus du dépôt est saturé.
3. **La température** : le sucre se dissout beaucoup mieux dans l’eau chaude : en chauffant l’eau, Joseph pourrait dissoudre davantage de sucre.

::: resultat
Vraies : au plus $2~400$ g dissous à $20$ °C ; $600$ g restent au fond ; en chauffant l’eau, il pourrait en dissoudre davantage.
:::

::: attention Erreur fréquente
Oublier de convertir : $3$ kg font $3~000$ g ; on compare des masses exprimées dans la même unité.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : plus vite, dissolution ou fusion, deux liquides, pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les observations de Tiago",
        "partie": _P[4],
        "enonce": r"Tiago a noté quatre observations (figure). Laquelle est une dissolution ?",
        "figure": "b1_enonce",
        "choix": [r"Des cristaux de sel de bain qui disparaissent dans l’eau d’une bassine.",
                  r"Un bonhomme de neige qui devient de l’eau liquide au soleil.",
                  r"La cire d’une bougie allumée qui devient liquide près de la flamme.",
                  r"Des stalactites de glace, sous une gouttière, qui gouttent au soleil."],
        "bonne": 0,
        "explication": r"""1. **Les critères** : une dissolution fait intervenir deux substances et se fait sans chauffer ; une fusion concerne une seule substance qui, chauffée, passe de l’état solide à l’état liquide (figure).
2. **Examiner chaque cas** : la neige, la cire et la glace deviennent liquides en étant chauffées par le soleil ou la flamme, seules : ce sont des fusions.
3. **Conclure** : les cristaux de sel de bain se mélangent à l’eau, une autre substance, sans chauffer : c’est une dissolution.

::: resultat
Les cristaux de sel de bain qui disparaissent dans l’eau : c’est une dissolution.
:::

::: attention Erreur fréquente
Penser que tout ce qui « disparaît » ou « coule » fond : la fusion demande de la chaleur et une seule substance.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La citronnade d’Alice",
        "partie": _P[3],
        "enonce": r"Pour sucrer sa citronnade froide, Alice hésite entre un morceau de sucre de $6$ g et $6$ g de sucre en poudre (figure). Elle affirme : « Sans remuer, le sucre en poudre se dissoudra plus vite que le morceau. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Les moyens d’accélérer** : agiter, chauffer le solvant et utiliser le solide en poudre plutôt qu’en morceaux (figure).
2. **Comparer** : même masse, même citronnade, sans remuer dans les deux cas : seule la forme du sucre change ; la poudre se dissout plus vite.
3. **Conclure** : l’affirmation est vraie ; à la fin, les deux verres contiendront la même masse de sucre dissous.

::: resultat
Vrai : en poudre, le sucre se dissout plus vite qu’en morceau.
:::

::: attention Erreur fréquente
Croire que la poudre permet de dissoudre plus de sucre : elle permet seulement d’aller plus vite.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’huile de Kenza",
        "partie": _P[5],
        "enonce": r"Kenza verse $75$ mL d’huile de tournesol dans une éprouvette posée sur une balance tarée (figure). Sachant que $1$ mL d’huile a une masse de $0{,}92$ g, quelle masse la balance affiche-t-elle, en g ?",
        "figure": "b3_enonce",
        "reponses": ["69"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["69", "69,0"],
        "refusees": ["75", "81,5", "0,92"],
        "explication": r"""1. **Proportionnalité** : $1$ mL d’huile a une masse de $0{,}92$ g, donc $75$ mL ont une masse de $75 \times 0{,}92 = 69$ g (figure).
2. **Comparer à l’eau** : $75$ mL d’eau auraient une masse de $75$ g ; pour un même volume, l’huile est moins « lourde » que l’eau.
3. **Conséquence** : c’est pour cela que, versée sur de l’eau, l’huile forme une couche au-dessus.

::: resultat
La balance affiche $69$ g.
:::

::: attention Erreur fréquente
Répondre $75$ g, comme si $1$ mL d’huile avait une masse de $1$ g : c’est vrai pour l’eau, pas pour l’huile.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le test de Hana",
        "partie": _P[5],
        "enonce": r"Hana veut savoir si le sirop d’érable se mélange à l’eau (figure). Remettre les étapes de son test dans l’ordre.",
        "figure": "b4_enonce",
        "etapes": [
            r"Verser un peu d’eau dans un tube à essai, puis un peu de sirop d’érable.",
            r"Boucher le tube avec un bouchon.",
            r"Agiter le tube, puis le poser sur un support.",
            r"Laisser reposer, puis compter les phases visibles.",
        ],
        "explication": r"""1. **Verser puis boucher** : on met les deux liquides dans le tube, puis on le bouche pour pouvoir agiter sans renverser (figure).
2. **Agiter puis attendre** : on agite pour bien mélanger, puis on laisse reposer : deux liquides non miscibles se séparent à nouveau.
3. **Conclure** : une seule phase : les liquides sont miscibles ; deux phases : ils ne le sont pas. Ici, on observe une seule phase : le sirop d’érable est miscible avec l’eau.

::: resultat
Verser les deux liquides, boucher, agiter, laisser reposer et compter les phases.
:::

::: attention Erreur fréquente
Conclure sans agiter : versé doucement, le sirop, plus « lourd », forme d’abord une couche au fond, alors qu’il est miscible avec l’eau.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Rose",
        "partie": _P[6],
        "enonce": r"Rose relit les phrases de son cahier (figure). Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le sucre fond dans la tisane chaude.",
            r"Quand le sel est dissous, sa masse compte toujours dans celle de l’eau salée.",
            r"En agitant assez longtemps, on peut dissoudre autant de sel qu’on veut.",
            r"Agiter accélère la dissolution, sans augmenter la masse maximale dissoute.",
            r"Dans un tube contenant de l’eau et de l’huile, l’huile se place au fond.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **Dissolution et masse** : le sucre se dissout dans l’eau de la tisane, il ne fond pas ; un soluté dissous est toujours là, et sa masse compte (figure).
2. **Saturation et agitation** : au-delà de la solubilité, le solide en trop reste au fond ; agiter va plus vite, mais ne permet pas de dissoudre davantage.
3. **Deux liquides** : l’huile, moins « lourde » que l’eau pour un même volume, se place au-dessus.

::: resultat
Vraies : la masse du sel dissous compte toujours ; agiter accélère la dissolution sans augmenter la masse maximale dissoute.
:::

::: attention Erreur fréquente
Dire que le sucre « fond » dans une boisson chaude : il se dissout ; pour le faire fondre, il faudrait le chauffer seul, vers $186$ °C.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Soluté, solvant, masse et solubilité",
        "intro": "Nommer soluté, solvant et solution, utiliser la conservation de la masse, reconnaître une solution saturée et calculer une masse maximale dissoute.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dissoudre plus vite, fondre, mélanger deux liquides",
        "intro": "Accélérer une dissolution, la distinguer d’une fusion, tester la miscibilité de deux liquides, prévoir lequel se place au-dessus et éviter les pièges.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
