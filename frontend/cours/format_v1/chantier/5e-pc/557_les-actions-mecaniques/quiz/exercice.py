# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les actions mécaniques » (physique-chimie 5e, notion 557).
Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La pêche aux canards (figure x_contexte) : bassine d'eau posée sur une table, canards en plastique à anneau de métal,
canne à pêche terminée par un aimant ; métaux attirés dans figures.METAUX, diagrammes dans figures.DOI (relus par
verif_quiz.py).
"""
PARTIES = [
    "Acteur et receveur",
    "Action de contact ou action à distance",
    "Les effets d’une action mécanique",
    "Deux actions à distance",
    "Le diagramme objet-interactions",
    "Les erreurs à éviter",
]
_ACT, _CON, _EFF, _DIS, _DOI, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la pêche aux canards",
    "intro": "Une épreuve en 8 questions : trouver l’acteur et le receveur, classer les actions, reconnaître leurs effets, utiliser l’attraction de la Terre et des aimants, construire des diagrammes objet-interactions et éviter les pièges classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour son anniversaire, Sami installe une pêche aux canards (schéma). Des canards en plastique flottent dans une bassine d’eau posée sur une table ; une petite pompe fait tourner l’eau. Chaque canard porte sur la tête un petit anneau de métal. Pour pêcher, on tient une canne au bout de laquelle pend un aimant, accroché à un fil.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Qui soulève le canard ?",
            "partie": _ACT,
            "enonce": r"L’aimant de la canne soulève un canard hors de l’eau. Dans cette action, quel objet est l’acteur ?",
            "choix": [r"L’aimant", r"Le canard", r"L’eau de la bassine", r"Sami, qui tient la canne"],
            "bonne": 0,
            "explication": r"""1. **Le receveur** : l’objet qui subit l’effet est le canard : il quitte l’eau et monte (figure).
2. **L’acteur** : l’objet responsable de cet effet est l’aimant, qui attire l’anneau de métal du canard.
3. **Conclure** : « l’aimant exerce une action sur le canard » ; on obtient : l’acteur est l’aimant.
::: resultat
L’acteur est l’aimant ; le receveur est le canard.
:::
::: attention Erreur fréquente
Désigner Sami : il agit sur la canne, mais ce n’est pas lui qui agit directement sur le canard.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L’eau sous le canard",
            "partie": _CON,
            "enonce": r"Sami affirme : « L’eau qui porte un canard exerce sur lui une action de contact répartie. »",
            "reponse": True,
            "explication": r"""1. **Contact ou distance** : l’eau touche le canard : c’est une action de contact (figure).
2. **Localisée ou répartie** : l’eau touche tout le dessous du canard, une grande surface : l’action est répartie.
3. **Conclure** : on obtient une affirmation juste : Sami a raison.
::: resultat
Vrai : l’eau touche tout le dessous du canard ; c’est une action de contact répartie.
:::
::: attention Erreur fréquente
Croire que l’eau n’agit pas parce que le canard reste immobile : sans l’action de l’eau, il coulerait.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le bord de la bassine",
            "partie": _EFF,
            "enonce": r"Entraîné par l’eau qui tourne, un canard heurte le bord de la bassine et repart dans une autre direction. Quel est l’effet de l’action du bord sur le canard ?",
            "choix": [r"Elle modifie sa trajectoire", r"Elle le déforme", r"Elle le met en mouvement",
                      r"Aucun : le bord est immobile, il ne peut pas agir"],
            "bonne": 0,
            "explication": r"""1. **Avant l’action** : le canard avance en ligne droite vers le bord (figure).
2. **Après l’action** : il repart dans une autre direction ; il était déjà en mouvement, et il garde sa forme.
3. **Nommer le changement** : la direction change ; on obtient : l’action du bord modifie la trajectoire du canard.
::: resultat
L’action du bord modifie la trajectoire du canard.
:::
::: attention Erreur fréquente
Penser qu’un objet immobile ne peut pas agir : le bord, fixe, change pourtant la direction du canard.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Quels canards pêcher ?",
            "partie": _DIS,
            "enonce": r"Les cinq canards ont des anneaux de métaux différents : fer, aluminium, acier, cuivre et nickel. Combien de canards peut-on pêcher avec l’aimant ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["5", "2", "4", "1"],
            "placeholder": "nombre de canards",
            "explication": r"""1. **La règle** : un aimant attire le fer, l’acier et le nickel ; il n’attire ni l’aluminium ni le cuivre (figure).
2. **Trier les anneaux** : fer, oui ; aluminium, non ; acier, oui ; cuivre, non ; nickel, oui.
3. **Compter** : on obtient $3$ canards : ceux aux anneaux de fer, d’acier et de nickel.
::: resultat
On peut pêcher $3$ canards : ceux dont l’anneau est en fer, en acier ou en nickel.
:::
::: attention Erreur fréquente
Répondre $5$ en pensant que tous les métaux sont attirés : l’aluminium et le cuivre ne le sont pas.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le canard qui retombe",
            "partie": _DIS,
            "enonce": r"Un canard soulevé se décroche de l’aimant et retombe dans la bassine. Ranger les étapes dans l’ordre.",
            "etapes": [r"L’aimant soulève le canard hors de l’eau.",
                       r"Le canard se décroche de l’aimant.",
                       r"La Terre attire le canard : il tombe de plus en plus vite.",
                       r"L’eau freine le canard, qui se remet à flotter."],
            "explication": r"""1. **Le départ** : l’aimant soulève le canard, puis le canard se décroche (figure).
2. **La chute** : plus rien ne le retient ; la Terre l’attire à distance vers le sol : sa vitesse augmente.
3. **L’arrivée** : l’eau, par contact, diminue sa vitesse jusqu’à ce qu’il flotte ; on obtient l’ordre : soulevé, décroché, chute, freiné par l’eau.
::: resultat
Ordre : soulevé par l’aimant, décroché, attiré par la Terre (il accélère), freiné par l’eau.
:::
::: attention Erreur fréquente
Croire que le canard tombe « tout seul » : c’est la Terre qui l’attire, à distance.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le diagramme du canard",
            "partie": _DOI,
            "enonce": r"Un canard flotte au milieu de la bassine, sans toucher le bord ; Sami tient l’aimant juste au-dessus de lui, sans le toucher. Pour le diagramme objet-interactions du canard, cocher toutes les affirmations justes.",
            "choix": [
                r"L’eau est reliée au canard par un trait plein.",
                r"La Terre est reliée au canard par des pointillés.",
                r"L’aimant est relié au canard par des pointillés.",
                r"La bassine est reliée au canard par un trait plein.",
                r"La Terre est reliée au canard par un trait plein, car elle porte la bassine.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Les objets qui touchent le canard** : l’eau et l’air ; chacun est relié par un trait plein ; la bassine ne le touche pas (figure).
2. **Les actions à distance** : la Terre et l’aimant agissent sans toucher le canard : pointillés.
3. **Le piège** : la Terre ne touche pas le canard ; elle agit toujours à distance ; on obtient trois affirmations justes.
::: resultat
Vraies : l’eau est reliée par un trait plein ; la Terre et l’aimant sont reliés par des pointillés.
:::
::: attention Erreur fréquente
Relier un objet qui ne touche pas le canard (la bassine) par un trait plein : on ne relie que les objets qui agissent sur lui.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le diagramme de la bassine",
            "partie": _DOI,
            "enonce": r"Les canards flottent sans toucher les parois de la bassine. Dans le diagramme objet-interactions de la bassine, combien de traits pleins faut-il tracer ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["4", "2", "1", "5"],
            "placeholder": "nombre de traits pleins",
            "explication": r"""1. **Les objets qui touchent la bassine** : la table, sur laquelle elle est posée ; l’eau, à l’intérieur ; l’air, tout autour (figure).
2. **Les actions à distance** : la Terre attire la bassine sans la toucher : pointillés, pas de trait plein ; les canards ne la touchent pas.
3. **Compter** : table, eau, air ; on obtient $3$ traits pleins.
::: resultat
Il faut $3$ traits pleins : la table, l’eau et l’air ; la Terre est reliée par des pointillés.
:::
::: attention Erreur fréquente
Compter la Terre parmi les traits pleins, ou oublier l’air : l’air touche la bassine, c’est une action de contact.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Un aimant plus gros ?",
            "partie": _ERR,
            "enonce": r"Sami affirme : « Pour pêcher le canard à l’anneau d’aluminium, il suffit de prendre un aimant plus gros. »",
            "reponse": False,
            "explication": r"""1. **La règle** : un aimant attire le fer, l’acier et le nickel, mais pas l’aluminium (figure).
2. **Un aimant plus gros** : il attire plus fort les objets en fer, en acier ou en nickel, mais l’aluminium n’est toujours pas attiré.
3. **Conclure** : un aimant plus gros ne change rien ; on obtient une affirmation fausse.
::: resultat
Faux : l’aluminium n’est pas attiré par un aimant, quelle que soit sa taille.
:::
::: attention Erreur fréquente
Penser que tous les métaux sont attirés par un aimant : l’aluminium et le cuivre ne le sont pas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
