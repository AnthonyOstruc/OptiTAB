# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mélanges et corps purs » (physique-chimie 5e, notion 551).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (lingot et mélanges, eau colorée, pesée du filtre, repos et filtration, deux eaux
limpides évaporées, eau salée, courbe sans palier, évaporation à sec, quatre mélanges, filtration d'eau salée, mare
du collège).
Vérifications : verif_quiz.py (masses et proportionnalités recalculées, palier du distillat, absence de palier de
l'eau salée, égalités recalculées, données absentes des sources).
Parties = sections I à VII du cours (cours_553.txt) ; quiz _P[0:3] et _P[3:7].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_551", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 551,
    "titre": "Mélanges et corps purs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : corps purs, mélanges et décantation, filtration
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’exposé de Pablo",
        "partie": _P[0],
        "enonce": r"Pour son exposé, Pablo doit citer un corps pur (figure). Quel exemple est juste ?",
        "figure": "a1_enonce",
        "choix": [r"Un lingot d’or pur, fait seulement d’or.", r"Une eau de source limpide.",
                  r"Un jus de raisin « $100$ % pur jus ».", r"Un sirop de fraise dilué dans de l’eau."],
        "bonne": 0,
        "explication": r"""1. **La définition** : un corps pur est fait d’une seule substance (figure).
2. **Examiner chaque exemple** : l’or pur ne contient que de l’or ; l’eau de source contient des sels dissous ; le jus contient de l’eau, des sucres, des vitamines ; le sirop dilué contient de l’eau, du sucre et des colorants.
3. **Conclure** : seul le lingot d’or pur est un corps pur.

::: resultat
Le lingot d’or pur est un corps pur.
:::

::: attention Erreur fréquente
Se fier au mot « pur » d’une publicité : un « pur jus » est un mélange ; en chimie, « pur » veut dire « une seule substance ».
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’eau bleue de Gaspard",
        "partie": _P[1],
        "enonce": r"Gaspard verse trois gouttes de colorant alimentaire bleu dans un verre d’eau et mélange : le liquide est bleu et limpide (figure). Il affirme : « C’est un mélange homogène, même s’il est coloré. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Observer à l’œil nu** : le liquide est bleu partout, sans grains, sans couches, sans dépôt ; on ne distingue qu’une seule partie (figure).
2. **La règle** : une seule partie visible, c’est un mélange homogène ; la couleur ne change rien.
3. **Conclure** : l’eau et le colorant forment un mélange homogène, coloré mais limpide ; l’affirmation est vraie.

::: resultat
Vrai : on ne distingue qu’une seule partie, c’est un mélange homogène.
:::

::: attention Erreur fréquente
Confondre coloré et trouble : un liquide coloré peut être limpide ; il est trouble s’il contient des grains en suspension.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La pesée de Capucine",
        "partie": _P[2],
        "enonce": r"Capucine filtre l’eau trouble d’un vase de fleurs. Le papier filtre sec pesait $1{,}3$ g ; après la filtration et le séchage, le filtre et le résidu pèsent ensemble $2{,}1$ g (figure). Quelle est la masse du résidu, en g ?",
        "figure": "a3_enonce",
        "reponses": ["0,8"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["0,8", "0.8"],
        "refusees": ["2,1", "1,3", "3,4"],
        "explication": r"""1. **Le résidu** : c’est ce que le papier filtre retient ; la seconde pesée compte le filtre et le résidu ensemble (figure).
2. **Calculer** : on retire la masse du filtre : $2{,}1 - 1{,}3 = 0{,}8$ g.
3. **Vérifier** : $1{,}3 + 0{,}8 = 2{,}1$ g ; on retrouve bien la seconde pesée.

::: resultat
Le résidu a une masse de $0{,}8$ g.
:::

::: attention Erreur fréquente
Répondre $2{,}1$ g : cette pesée compte aussi le papier filtre ; il faut retirer sa masse.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les mots de Malo",
        "partie": _P[2],
        "enonce": r"Malo laisse reposer de l’eau terreuse, puis la filtre (figure). Associer chaque description à son nom.",
        "figure": "a4_enonce",
        "gauche": [r"Les grains de terre restés sur le papier filtre.",
                   r"Le liquide limpide recueilli sous l’entonnoir.",
                   r"La couche de terre au fond du bocal, après le repos.",
                   r"Un liquide dans lequel on voit de petits grains en suspension."],
        "droite": [r"Le résidu.", r"Le filtrat.", r"Le dépôt.", r"Un liquide trouble."],
        "explication": r"""1. **Avant le repos** : l’eau terreuse contient des grains en suspension : c’est un liquide trouble (figure).
2. **La décantation** : au repos, les grains tombent au fond du bocal et forment un dépôt.
3. **La filtration** : le papier filtre retient les grains, le résidu ; le liquide limpide qui passe est le filtrat.

::: resultat
Grains sur le filtre : résidu ; liquide recueilli : filtrat ; couche au fond du bocal : dépôt ; grains en suspension : liquide trouble.
:::

::: attention Erreur fréquente
Confondre dépôt et résidu : le dépôt se forme au fond du récipient pendant la décantation, le résidu reste sur le filtre.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les deux eaux de Salomé",
        "partie": _P[1],
        "enonce": r"Salomé dispose de deux eaux limpides et incolores : une eau de source et une eau déminéralisée. Elle en fait évaporer un peu de chacune dans une coupelle : l’eau de source laisse un résidu blanc, l’autre ne laisse rien (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Avant l’expérience, les deux eaux sont limpides.",
            r"L’eau de source est un mélange homogène.",
            r"À l’œil nu, on pouvait savoir laquelle contenait des substances dissoutes.",
            r"Le résidu blanc montre que l’eau de source contenait des substances dissoutes.",
            r"Pour savoir laquelle est pure, il aurait suffi de les goûter.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Avant** : les deux eaux sont limpides et incolores ; à l’œil nu, rien ne permet de savoir si elles contiennent des substances dissoutes (figure).
2. **L’évaporation** : l’eau de source laisse un résidu blanc : elle contenait des substances dissoutes, invisibles ; c’est un mélange homogène.
3. **La méthode** : au laboratoire, on ne goûte jamais ; on fait une expérience, comme l’évaporation.

::: resultat
Vraies : les deux eaux sont limpides ; l’eau de source est un mélange homogène ; le résidu blanc montre qu’elle contenait des substances dissoutes.
:::

::: attention Erreur fréquente
Croire qu’une eau limpide est pure : seule une expérience, comme l’évaporation, permet de le savoir.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : évaporation, distillation, palier, choix et pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sel de Maxence",
        "partie": _P[3],
        "enonce": r"Maxence fait dissoudre du gros sel dans un verre d’eau : le liquide est limpide (figure). Il veut récupérer le sel. Quelle technique doit-il utiliser ?",
        "figure": "b1_enonce",
        "choix": [r"Faire évaporer l’eau.", r"Filtrer l’eau salée.", r"Laisser reposer pour que le sel forme un dépôt.",
                  r"Utiliser une ampoule à décanter."],
        "bonne": 0,
        "explication": r"""1. **Le mélange** : le sel est dissous, l’eau salée est un mélange homogène ; on ne voit plus le sel (figure).
2. **Écarter les pièges** : le sel dissous traverse le filtre et ne se dépose pas au repos ; l’ampoule à décanter sépare deux liquides qui ne se mélangent pas.
3. **La technique** : en chauffant doucement, l’eau s’évapore et le sel reste dans le récipient.

::: resultat
Maxence doit faire évaporer l’eau : le sel reste.
:::

::: attention Erreur fréquente
Penser que la filtration retient le sel : un solide dissous passe à travers le filtre avec l’eau.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’eau inconnue de Jeanne",
        "partie": _P[4],
        "enonce": r"Jeanne chauffe une eau limpide inconnue et relève sa température (figure) : pendant l’ébullition, la température continue de monter. Elle affirme : « Cette eau est un corps pur. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Lire la courbe** : l’eau commence à bouillir vers $101$ °C, puis sa température continue de monter ; il n’y a pas de palier (figure).
2. **La propriété** : un corps pur change d’état à température constante ; sa courbe présente un palier.
3. **Conclure** : sans palier, cette eau est un mélange, par exemple de l’eau salée ; l’affirmation est fausse.

::: resultat
Faux : sa température monte pendant l’ébullition, cette eau est un mélange.
:::

::: attention Erreur fréquente
Croire qu’une eau limpide est pure : c’est la courbe de chauffage, avec ou sans palier, qui permet de conclure.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’évaporation de Bastien",
        "partie": _P[3],
        "enonce": r"Bastien fait évaporer complètement $400$ mL d’eau salée, qui contient $30$ g de sel par litre (figure). Quelle masse de sel reste dans la coupelle, en g ?",
        "figure": "b3_enonce",
        "reponses": ["12"],
        "nature": "nombre",
        "unite": "g",
        "acceptees": ["12"],
        "refusees": ["30", "75", "120"],
        "explication": r"""1. **Convertir** : $400$ mL $= 0{,}4$ L (figure).
2. **Proportionnalité** : $1$ L contient $30$ g de sel, donc $0{,}4$ L en contient $30 \times 0{,}4 = 12$ g.
3. **Interpréter** : l’eau part dans l’air en s’évaporant ; tout le sel dissous reste dans la coupelle.

::: resultat
Il reste $12$ g de sel dans la coupelle.
:::

::: attention Erreur fréquente
Répondre $30$ g : cette masse vaut pour $1$ L ; ici, il n’y a que $0{,}4$ L d’eau salée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les quatre mélanges de Louna",
        "partie": _P[5],
        "enonce": r"Louna veut séparer quatre mélanges (figure). Associer chaque mélange à la technique qui convient.",
        "figure": "b4_enonce",
        "gauche": [r"Du riz cuit qu’on veut séparer de son eau de cuisson.",
                   r"De l’eau bleue de sulfate de cuivre dont on veut récupérer le solide dissous.",
                   r"De l’eau colorée par de l’encre dont on veut récupérer l’eau pure.",
                   r"De l’eau et de l’huile de colza, qui ne se mélangent pas."],
        "droite": [r"Une filtration.", r"Une évaporation.", r"Une distillation.", r"Une ampoule à décanter."],
        "explication": r"""1. **Les mélanges hétérogènes** : les grains de riz ne sont pas dissous, une filtration (une passoire) les retient ; l’eau et l’huile forment deux couches, l’ampoule à décanter les sépare (figure).
2. **Garder le solide dissous** : on fait évaporer l’eau ; le sulfate de cuivre reste dans la coupelle.
3. **Garder le liquide pur** : on distille l’eau colorée ; l’eau pure est recueillie, l’encre reste dans le ballon.

::: resultat
Riz : filtration ; sulfate de cuivre : évaporation ; encre : distillation ; eau et huile : ampoule à décanter.
:::

::: attention Erreur fréquente
Confondre évaporation et distillation : l’évaporation garde le solide, la distillation récupère le liquide pur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les affirmations de Yasmine",
        "partie": _P[6],
        "enonce": r"Yasmine filtre de l’eau salée et regarde l’étiquette d’un shampoing « $100$ % naturel » (figure). Elle écrit cinq affirmations. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Filtrer de l’eau salée permet d’obtenir de l’eau douce.",
            r"Le résidu est ce qui reste sur le papier filtre.",
            r"Une eau limpide peut contenir des substances dissoutes.",
            r"Un shampoing « $100$ % naturel » est un corps pur.",
            r"Au laboratoire, on goûte le filtrat pour savoir s’il est salé.",
        ],
        "bonnes": [1, 2],
        "explication": r"""1. **La filtration** : le sel dissous traverse le filtre avec l’eau ; le filtrat est encore salé ; le résidu, lui, reste sur le papier filtre (figure).
2. **Limpide et pur** : une eau limpide peut contenir des substances dissoutes ; un shampoing « naturel » mélange de nombreuses substances, ce n’est pas un corps pur.
3. **La sécurité** : on ne goûte jamais au laboratoire ; on fait évaporer un peu de filtrat pour voir s’il reste du sel.

::: resultat
Vraies : le résidu est ce qui reste sur le papier filtre ; une eau limpide peut contenir des substances dissoutes.
:::

::: attention Erreur fréquente
Penser que la filtration enlève le sel : elle ne sépare que ce qui n’est pas dissous.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Corps purs, mélanges et filtration",
        "intro": "Distinguer un corps pur d’un mélange, un mélange homogène d’un mélange hétérogène, et nommer ce que donnent la décantation et la filtration.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Évaporer, distiller, reconnaître un corps pur",
        "intro": "Récupérer un solide dissous ou un liquide pur, reconnaître un corps pur à son palier, choisir la bonne technique et éviter les pièges.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
