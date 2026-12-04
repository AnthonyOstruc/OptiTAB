# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Couleurs et vision » (notion 496).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La vitrine du fleuriste : projecteur à trois diodes (rouge, verte, bleue) ; roses rouges, tulipes jaunes, iris bleus,
lys blancs, feuillage vert. Cônes de l'œil, éclairage jaune, végétaux inchangés en lumière jaune (3), fond bleu avec
deux gélatines (cyan et magenta), végétaux en lumière bleue, lys magenta (diodes rouge et bleue), film jaune sur la
vitre, programme Python des synthèses additive (max) et soustractive (produit). Vérifications : verif_quiz.py.
"""

_I = "La perception des couleurs"
_A = "La synthèse additive"
_S = "La synthèse soustractive"
_O = "La couleur des objets"
_PY = "Couleurs et programmation"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la vitrine du fleuriste",
    "intro": "Une épreuve en 8 questions : vision des couleurs, éclairage par un projecteur à trois diodes, filtres, couleur des fleurs selon l'éclairage, programme Python.",
    "duree": 30,
    "parties": [_I, _A, _S, _O, _PY],
    "contexte": r"""Un fleuriste éclaire sa vitrine avec un projecteur à trois diodes, rouge, verte et bleue, que l'on peut allumer séparément. Dans la vitrine : des roses rouges, des tulipes jaunes, des iris bleus, des lys blancs et du feuillage vert (figure, couleurs en lumière blanche).

Modèle : en lumière blanche, chaque végétal diffuse les composantes de sa couleur et absorbe les autres (rouge : R ; jaune : R et V ; bleu : B ; blanc : R, V et B ; vert : V).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les cellules de la vision des couleurs",
            "partie": _I,
            "enonce": r"Grâce à quelles cellules de la rétine un passant distingue-t-il les couleurs des fleurs ?",
            "choix": [
                "Les bâtonnets, très sensibles à la lumière",
                "Les cônes, de trois types, sensibles surtout au bleu, au vert et au rouge",
                "Un seul type de cônes, sensible à toutes les couleurs",
                "Les cellules du cristallin",
            ],
            "bonne": 1,
            "explication": r"""1. **Les cellules sensibles** : la rétine contient des bâtonnets et des cônes ; le cristallin n'est qu'une lentille, il ne perçoit rien.
2. **Les couleurs** : les bâtonnets ne distinguent pas les couleurs ; ce sont les cônes, de trois types, sensibles surtout au bleu, au vert et au rouge (figure).
3. **La trichromie** : la couleur perçue dépend de la stimulation de chacun des trois types.

::: resultat
Les cônes, de trois types.
:::

::: attention Erreur fréquente
Attribuer la vision des couleurs aux bâtonnets : ils assurent la vision en lumière faible, en nuances de gris.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un éclairage jaune",
            "partie": _A,
            "enonce": r"Avec les diodes rouge et verte allumées et la diode bleue éteinte, le projecteur éclaire la vitrine en lumière jaune.",
            "reponse": True,
            "explication": r"""1. **Le modèle** : les lumières des diodes se superposent : synthèse additive.
2. **La règle** : rouge $+$ vert $=$ jaune (figure).
3. **Vérification** : le jaune est complémentaire du bleu, la seule diode éteinte.

::: resultat
Vrai : rouge $+$ vert donne une lumière jaune.
:::

::: attention Erreur fréquente
Appliquer les règles de la peinture et annoncer du marron : pour des lumières, rouge et vert donnent du jaune.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les végétaux en lumière jaune",
            "partie": _O,
            "enonce": r"La vitrine est éclairée en lumière jaune. Parmi les cinq sortes de végétaux (roses, tulipes, iris, lys, feuillage), combien gardent la couleur qu'ils ont en lumière blanche ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["4", "5", "2"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "nombre de végétaux",
            "explication": r"""1. **Méthode** : la lumière jaune contient R et V ; un végétal renvoie les composantes à la fois reçues et diffusées.
2. **Inchangés** : roses (R → rouge), tulipes (R et V → jaune), feuillage (V → vert) (figure).
3. **Changés** : iris (B absent de l'éclairage → noir) ; lys (R et V → jaune au lieu de blanc).

::: resultat
$3$ végétaux gardent leur couleur : les roses, les tulipes et le feuillage.
:::

::: attention Erreur fréquente
Compter les lys : ils diffusent tout ce qu'ils reçoivent, donc ils prennent la couleur de l'éclairage et paraissent jaunes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Un fond bleu avec deux gélatines",
            "partie": _S,
            "enonce": r"Pour le fond de la vitrine, le fleuriste veut une lumière bleue. Il ne dispose que d'un spot blanc et de gélatines (filtres) cyan, magenta et jaune. Quelles gélatines doit-il superposer devant le spot ?",
            "choix": ["Cyan et jaune", "Cyan et magenta", "Magenta et jaune", "Les trois gélatines"],
            "bonne": 1,
            "explication": r"""1. **But** : ne garder que B, donc retirer R et V.
2. **Rôle des gélatines** : le cyan absorbe le rouge, le magenta absorbe le vert, le jaune absorbe le bleu.
3. **Choix** : cyan puis magenta retirent R puis V : il ne reste que le bleu (figure). Cyan et jaune donnent du vert, magenta et jaune du rouge, les trois du noir.

::: resultat
Il superpose les gélatines cyan et magenta.
:::

::: attention Erreur fréquente
Chercher une gélatine « qui contient du bleu » en raisonnant comme en peinture : il faut retirer, l'une après l'autre, les composantes à éliminer.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Les végétaux en lumière bleue",
            "partie": _O,
            "enonce": r"Le soir, seule la diode bleue reste allumée. Cocher les affirmations justes.",
            "choix": [
                "Les iris paraissent bleus",
                "Les roses paraissent noires",
                "Les lys paraissent blancs",
                "Les tulipes paraissent vertes",
                "Le feuillage paraît noir",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Méthode** : l'éclairage ne contient que B ; un végétal paraît bleu s'il diffuse le bleu, noir sinon.
2. **Bleus** : les iris (B) et les lys, qui diffusent tout : les lys paraissent bleus, pas blancs (figure).
3. **Noirs** : les roses (R seul), les tulipes (R et V) et le feuillage (V) ne diffusent pas le bleu.

::: resultat
Justes : les iris bleus, les roses noires, le feuillage noir.
:::

::: attention Erreur fréquente
Mélanger le jaune des tulipes et le bleu de l'éclairage comme deux peintures (« vert ») : les tulipes absorbent le bleu, elles paraissent noires.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Des lys magenta",
            "partie": _O,
            "enonce": r"Pour une fête, le fleuriste veut que les lys paraissent magenta, tout en gardant les roses rouges et les iris bleus. Quelles diodes doit-il allumer ?",
            "choix": ["La rouge et la verte", "La verte et la bleue", "La rouge et la bleue", "Les trois diodes"],
            "bonne": 2,
            "explication": r"""1. **Lys magenta** : les lys renvoient tout ce qu'ils reçoivent ; pour qu'ils paraissent magenta, la lumière doit être magenta $=$ rouge $+$ bleu.
2. **Contrôle** : sous rouge $+$ bleu, les roses renvoient R (rouges) et les iris renvoient B (bleus) : les conditions sont remplies (figure).
3. **Conséquences** : les tulipes ne renvoient que R et paraissent rouges ; le feuillage, qui ne diffuse que V, paraît noir.

::: resultat
Il allume les diodes rouge et bleue.
:::

::: attention Erreur fréquente
Allumer les trois diodes « pour garder toutes les couleurs » : en lumière blanche, les lys restent blancs.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le film jaune sur la vitre",
            "partie": _S,
            "enonce": r"Pour protéger les fleurs du soleil, le fleuriste colle sur la vitre un film jaune, qui se comporte comme un filtre jaune. La vitrine est éclairée en lumière blanche. Vus de la rue, à travers la vitre, comment paraissent les lys et les iris ?",
            "choix": [
                "Lys blancs et iris verts",
                "Lys jaunes et iris bleus",
                "Lys blancs et iris noirs",
                "Lys jaunes et iris noirs",
            ],
            "bonne": 3,
            "explication": r"""1. **Le film** : jaune $=$ rouge $+$ vert : il transmet R et V et absorbe B.
2. **Lys** : ils renvoient R, V et B ; le film ne laisse passer que R et V : ils paraissent jaunes (figure).
3. **Iris** : ils ne renvoient que B, absorbé par le film : rien ne traverse, ils paraissent noirs.

::: resultat
Les lys paraissent jaunes et les iris noirs.
:::

::: attention Erreur fréquente
« Mélanger » le bleu des iris et le jaune du film pour obtenir du vert : un filtre retire des composantes, il n'en ajoute pas.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Modéliser le projecteur en Python",
            "partie": _PY,
            "enonce": r"""On modélise le projecteur et une gélatine verte placée devant lui. Chaque lumière est une liste $[R, V, B]$ de $0$ et de $1$.

```python
def ajoute(L1, L2):
    return [max(a, b) for a, b
            in zip(L1, L2)]

def filtre(L, f):
    return [a*b for a, b
            in zip(L, f)]

rouge = [1, 0, 0]
vert = [0, 1, 0]
L = ajoute(rouge, vert)
print(L, filtre(L, vert))
```

Il affiche `[1, 1, 0] [0, 1, 0]`. Quelle interprétation est juste ?""",
            "choix": [
                "`ajoute` modélise un filtre et `filtre` la superposition de deux lumières",
                "La gélatine verte ajoute du vert à la lumière jaune, qui devient plus verte",
                "`ajoute` modélise la synthèse additive : les diodes rouge et verte donnent du jaune ; la gélatine verte ne laisse passer que le vert",
                "Un filtre vert transmet toute la lumière jaune, puisque le jaune contient du vert",
            ],
            "bonne": 2,
            "explication": r"""1. **`ajoute`** : une composante est présente si elle l'est dans l'une **ou** l'autre lumière (`max`) : c'est la superposition de lumières, la synthèse additive. `ajoute(rouge, vert)` donne `[1, 1, 0]`, du jaune.
2. **`filtre`** : une composante sort si elle est présente **et** transmise (produit) : c'est la synthèse soustractive (figure).
3. **Affichage** : la gélatine verte `[0, 1, 0]` retire le rouge de la lumière jaune : il reste `[0, 1, 0]`, du vert.

::: resultat
`ajoute` modélise la synthèse additive (jaune), `filtre` la synthèse soustractive : il sort du vert.
:::

::: attention Erreur fréquente
Croire qu'un filtre vert laisse passer le jaune « parce qu'il contient du vert » : il ne transmet que la composante verte, le rouge est absorbé.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
