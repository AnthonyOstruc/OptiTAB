# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Schémas de Lewis, géométrie et polarité » (notion 483).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
L'eau oxygénée : H2O2, atomes enchaînés H–O–O–H ; 14 électrons de valence, 7 doublets (3 liants, 4 non liants) ;
octet pour chaque O ; coudée autour de chaque O ; O–H polarisée (Δχ = 1,24), O–O non (Δχ = 0) ; molécule non plane
(« livre ouvert », angle dièdre ≈ 111°) : G+ (milieu des H) distinct de G− (milieu de O–O) : polaire.
Ion HO2⁻ : 14 électrons, 7 doublets (2 liants, 5 non liants), charge − sur l'oxygène terminal.
Vérifications : verif_quiz.py.
"""

_VA = "Électrons de valence et liaison covalente"
_LE = "Schémas de Lewis des molécules et des ions"
_GE = "Géométrie des molécules"
_PO = "Électronégativité et polarité"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'eau oxygénée",
    "intro": "Une épreuve en 8 questions : électrons de valence, schéma de Lewis, octet, géométrie, liaisons polarisées, polarité et un ion dérivé.",
    "duree": 30,
    "parties": [_VA, _LE, _GE, _PO],
    "contexte": r"""L'**eau oxygénée**, utilisée pour désinfecter les petites plaies, est une solution de peroxyde d'hydrogène $\ce{H2O2}$. Dans la molécule, les atomes sont enchaînés dans l'ordre H, O, O, H.

La molécule n'est pas plane : on la compare à un livre entrouvert. La figure la représente en Cram : la liaison O–O dans le plan de la feuille, une liaison O–H vers l'avant, l'autre vers l'arrière ; les deux atomes d'hydrogène sont du même côté de la liaison O–O.

Données : numéros atomiques $Z(\mathrm{H}) = 1$ et $Z(\mathrm{O}) = 8$ ; électronégativités $\chi(\mathrm{H}) = 2{,}20$ et $\chi(\mathrm{O}) = 3{,}44$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Électrons de valence",
            "partie": _VA,
            "enonce": r"Combien d'électrons de valence compte la molécule $\ce{H2O2}$ au total ?",
            "nature": "nombre",
            "reponses": ["14"],
            "acceptees": ["14", "2+12", "2*1+2*6"],
            "refusees": ["18", "7", "10", "16", "8"],
            "tolerance": 0,
            "unite": "électrons",
            "placeholder": "nombre d'électrons",
            "explication": r"""1. **Hydrogène** : $Z = 1$, $1$ électron de valence.
2. **Oxygène** : $Z = 8$, structure $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^4$ : $6$ électrons de valence.
3. **Total** : $2 \times 1 + 2 \times 6 = 14$ électrons, soit $7$ doublets (figure).

::: resultat
La molécule compte $14$ électrons de valence.
:::

::: attention Erreur fréquente
Compter les $8$ électrons de l'oxygène ($2 + 16 = 18$) : seuls les électrons de la couche **externe** sont des électrons de valence.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Pourquoi deux liaisons ?",
            "partie": _VA,
            "enonce": r"Chaque atome d'oxygène forme deux liaisons parce qu'il possède deux électrons de valence.",
            "reponse": False,
            "explication": r"""1. **Électrons de valence** : l'oxygène en a $6$, pas $2$.
2. **Ce qui manque** : pour l'octet, il lui faut $8 - 6 = 2$ électrons de plus.
3. **Liaisons** : il forme donc $2$ liaisons et garde $2$ doublets non liants (figure).

::: resultat
Faux : l'oxygène forme $2$ liaisons parce qu'il lui **manque** $2$ électrons pour l'octet.
:::

::: attention Erreur fréquente
Confondre le nombre d'électrons de valence et le nombre de liaisons : ils ne sont égaux que pour H et C.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les doublets non liants",
            "partie": _LE,
            "enonce": r"Dans le schéma de Lewis de $\ce{H2O2}$, combien de doublets non liants porte chaque atome d'oxygène ?",
            "choix": ["2", "1", "3", "0"],
            "bonne": 0,
            "explication": r"""1. **Doublets** : $14 / 2 = 7$ doublets.
2. **Liants** : H–O, O–O et O–H : $3$ doublets liants.
3. **Non liants** : $7 - 3 = 4$, répartis à raison de $2$ par oxygène (figure).

::: resultat
Chaque atome d'oxygène porte $2$ doublets non liants.
:::

::: attention Erreur fréquente
Écrire une double liaison O=O : chaque oxygène aurait alors $3$ liaisons, soit $10$ électrons avec ses doublets ; une liaison simple suffit.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Octet et duet",
            "partie": _LE,
            "enonce": r"Dans ce schéma de Lewis, chaque atome d'oxygène respecte la règle de l'octet et chaque atome d'hydrogène celle du duet.",
            "reponse": True,
            "explication": r"""1. **Oxygène** : $2$ doublets liants et $2$ non liants : $4 \times 2 = 8$ électrons.
2. **Hydrogène** : $1$ doublet liant : $2$ électrons.
3. **Contrôle** : $3$ doublets liants $+ 4$ non liants $= 7$ doublets, comme calculé (figure).

::: resultat
Vrai : octet pour chaque oxygène, duet pour chaque hydrogène.
:::

::: attention Erreur fréquente
Compter le doublet liant O–O pour un seul des deux oxygènes : un doublet liant compte dans l'entourage des **deux** atomes qu'il relie.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Autour de chaque oxygène",
            "partie": _GE,
            "enonce": r"Autour de chaque atome d'oxygène, la géométrie est :",
            "choix": ["coudée", "linéaire", "pyramidale", "tétraédrique"],
            "bonne": 0,
            "explication": r"""1. **Directions** : $2$ liaisons et $2$ doublets non liants : $4$ directions, vers les sommets d'un tétraèdre.
2. **Atomes** : deux directions seulement portent un atome (H et l'autre O).
3. **Forme** : autour de chaque oxygène, l'enchaînement est coudé, comme dans l'eau (figure).

::: resultat
La géométrie est **coudée** autour de chaque atome d'oxygène.
:::

::: attention Erreur fréquente
Répondre « linéaire » d'après le schéma H–O–O–H écrit en ligne : les doublets non liants écartent les liaisons, l'enchaînement est coudé.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les liaisons polarisées",
            "partie": _PO,
            "enonce": r"Quelles liaisons de la molécule sont polarisées ?",
            "choix": [
                "les deux liaisons O–H seulement",
                "les trois liaisons",
                "la liaison O–O seulement",
                "aucune liaison",
            ],
            "bonne": 0,
            "explication": r"""1. **O–H** : $\Delta\chi = 3{,}44 - 2{,}20 = 1{,}24 \geq 0{,}4$ : polarisée, $\delta-$ sur O.
2. **O–O** : deux atomes identiques : $\Delta\chi = 0$ : non polarisée.
3. **Bilan** : seules les deux liaisons O–H sont polarisées (figure).

::: resultat
Seules les deux liaisons O–H sont polarisées.
:::

::: attention Erreur fréquente
Croire que toute liaison contenant de l'oxygène est polarisée : une liaison entre deux atomes **identiques** ne l'est jamais.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Polaire ou apolaire ?",
            "partie": _PO,
            "enonce": r"D'après la figure, la molécule $\ce{H2O2}$ est :",
            "choix": [
                r"polaire : $G_+$, au milieu des deux H, n'est pas confondu avec $G_-$, au milieu de la liaison O–O",
                "apolaire : ses deux liaisons O–H sont identiques",
                "apolaire : la liaison O–O n'est pas polarisée",
                "polaire, car elle contient une liaison O–O",
            ],
            "bonne": 0,
            "explication": r"""1. **Charges partielles** : $\delta-$ sur chaque O, $\delta+$ sur chaque H.
2. **Barycentres** : $G_-$ est au milieu de la liaison O–O ; $G_+$ est au milieu des deux H.
3. **Géométrie** : les deux H sont du même côté de la liaison O–O : $G_+$ est décalé de $G_-$ ; la molécule est polaire (figure).

::: resultat
$\ce{H2O2}$ est **polaire** : $G_+$ et $G_-$ sont distincts.
:::

::: attention Erreur fréquente
Conclure « apolaire » parce que les liaisons O–H sont identiques : seule une disposition symétrique, où $G_+$ et $G_-$ coïncident, compense les polarisations.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'ion hydroperoxyde",
            "partie": _LE,
            "enonce": r"En milieu basique, l'eau oxygénée donne l'ion hydroperoxyde $\ce{HO2-}$, d'enchaînement H, O, O. Quelles affirmations sur son schéma de Lewis sont justes ?",
            "choix": [
                "La charge − est portée par l'oxygène lié à l'hydrogène",
                r"L'ion compte $14$ électrons de valence",
                r"Le schéma compte $7$ doublets, dont $2$ liants",
                "L'ion présente une lacune électronique",
                r"L'oxygène terminal porte $3$ doublets non liants",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Électrons** : $1 + 2 \times 6 + 1 = 14$ (un électron ajouté pour la charge $-$) : juste.
2. **Doublets** : $7$ doublets ; $2$ liants (H–O et O–O), donc $5$ non liants : juste.
3. **Répartition** : l'oxygène central en porte $2$, l'oxygène terminal $3$ : juste ; chacun a son octet, pas de lacune : faux.
4. **Charge** : l'oxygène terminal compte $1 + 3 \times 2 = 7$ électrons au lieu de $6$ : c'est lui qui porte la charge $-$, pas l'oxygène lié à H : faux (figure).

::: resultat
Justes : $14$ électrons de valence ; $7$ doublets dont $2$ liants ; $3$ doublets non liants sur l'oxygène terminal.
:::

::: attention Erreur fréquente
Placer la charge au hasard : on la met sur l'atome qui compte un électron de plus (ou de moins) qu'à l'état isolé, en comptant **un** électron par doublet liant et **deux** par doublet non liant.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
