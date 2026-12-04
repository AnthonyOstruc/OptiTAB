# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Lentilles minces et images » (notion 495).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le projecteur de théâtre à gobo : objectif de 15 cm, gobo de 2,0 cm de diamètre, mur à 6,0 m (gobo à 15,4 cm,
grandissement −39, étoile de 78 cm), mur à 9,0 m (gobo rapproché de 1,3 mm, étoile de 1,2 m), œil d'un spectateur à
20 m, programme Python des positions du gobo. Vérifications : verif_quiz.py.
"""

_L = "La lentille mince convergente"
_C = "Construire une image"
_R = "Les relations de conjugaison et de grandissement"
_O = "Le modèle de l’œil"
_PY = "Calculer des images avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le projecteur de théâtre",
    "intro": "Une épreuve en 8 questions : vergence de l'objectif, nature de l'image, position du gobo, taille de l'étoile projetée, nouveau réglage, œil d'un spectateur, programme Python.",
    "duree": 30,
    "parties": [_L, _C, _R, _O, _PY],
    "contexte": r"""Au théâtre, un projecteur dessine une étoile lumineuse sur le mur du fond de la scène. Une lampe puissante éclaire un **gobo**, petit disque de métal de $2{,}0$ cm de diamètre découpé en forme d'étoile ; l'objectif du projecteur en forme une image nette sur le mur (figure, sans échelle).

Données : l'objectif est modélisé par une lentille mince convergente de distance focale $f' = 15$ cm ; le mur est à $6{,}0$ m de la lentille ; le gobo est un objet réel placé avant la lentille.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La vergence de l'objectif",
            "partie": _L,
            "enonce": r"Quelle est la vergence de l'objectif du projecteur ?",
            "choix": [r"$0{,}067\ \delta$", r"$15\ \delta$", r"$6{,}7\ \delta$", r"$-6{,}7\ \delta$"],
            "bonne": 2,
            "explication": r"""1. **Relation** : $C = \dfrac{1}{f'}$, avec $f'$ en mètres : $f' = 15$ cm $= 0{,}15$ m.
2. **Calcul** : $C = \dfrac{1}{0{,}15} \approx 6{,}7\ \delta$ (figure).
3. **Signe** : la lentille est convergente : $f' > 0$ et $C > 0$.

::: resultat
$C \approx 6{,}7\ \delta$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{1}{15}$ avec $f'$ en centimètres : $0{,}067$ n'est pas une vergence en dioptries.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La nature de l'image",
            "partie": _C,
            "enonce": r"L'étoile qui apparaît sur le mur est une image virtuelle du gobo.",
            "reponse": False,
            "explication": r"""1. **Critère** : une image réelle est celle où les rayons émergents se croisent **réellement** ; on peut alors la recueillir sur un écran.
2. **Ici** : l'étoile se forme sur le mur, qui joue le rôle d'écran : la lumière y arrive vraiment (figure).
3. **Conclusion** : l'image est réelle ; une image virtuelle, comme celle d'une loupe, ne s'observe qu'à travers la lentille.

::: resultat
Faux : l'image recueillie sur le mur est réelle.
:::

::: attention Erreur fréquente
Croire qu'une image « projetée » ou très agrandie est virtuelle : toute image que l'on recueille sur un écran est réelle.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La position du gobo",
            "partie": _R,
            "enonce": r"À quelle distance de la lentille faut-il placer le gobo pour que l'image sur le mur soit nette ? Donner le résultat en centimètres.",
            "nature": "nombre",
            "reponses": ["15,4"],
            "acceptees": ["15,4", "15,38", "15,39"],
            "refusees": ["14,6", "14,63", "15", "0,154"],
            "tolerance": 0.1,
            "unite": "cm",
            "placeholder": "distance",
            "explication": r"""1. **Données algébriques** : l'image est sur le mur : $\overline{OA'} = +600$ cm ; $f' = 15$ cm ; on cherche $\overline{OA}$.
2. **Conjugaison** : $\dfrac{1}{\overline{OA}} = \dfrac{1}{\overline{OA'}} - \dfrac{1}{f'} = \dfrac{1}{600} - \dfrac{1}{15} = \dfrac{1 - 40}{600} = -\dfrac{39}{600}$.
3. **Inverse** : $\overline{OA} = -\dfrac{600}{39} \approx -15{,}4$ cm : le gobo est à $15{,}4$ cm de la lentille, juste avant le foyer objet (figure).

::: resultat
Le gobo est à environ $15{,}4$ cm de la lentille.
:::

::: attention Erreur fréquente
Additionner les inverses au lieu de les soustraire : $\dfrac{1}{15} + \dfrac{1}{600}$ donnerait $14{,}6$ cm, une position entre $F$ et $O$, où l'image serait virtuelle.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La taille de l'étoile projetée",
            "partie": _R,
            "enonce": r"Quel est le diamètre de l'étoile projetée sur le mur ? Donner le résultat en centimètres.",
            "nature": "nombre",
            "reponses": ["78"],
            "acceptees": ["78", "78,0"],
            "refusees": ["80", "39", "0,051", "2,0"],
            "tolerance": 0.5,
            "unite": "cm",
            "placeholder": "diamètre",
            "explication": r"""1. **Grandissement** : $\gamma = \dfrac{\overline{OA'}}{\overline{OA}} = \dfrac{600}{-600/39} = -39$.
2. **Taille** : $\overline{A'B'} = \gamma \times \overline{AB} = -39 \times 2{,}0 = -78$ cm (figure).
3. **Interprétation** : l'étoile mesure $78$ cm ; le signe moins indique qu'elle est renversée.

::: resultat
L'étoile projetée mesure $78$ cm de diamètre.
:::

::: attention Erreur fréquente
Arrondir trop tôt $\overline{OA}$ à $-15$ cm : on trouverait $\gamma = -40$ et $80$ cm ; il faut garder la valeur exacte $-\dfrac{600}{39}$ cm.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Les caractéristiques de l'image",
            "partie": _C,
            "enonce": r"Quelles affirmations sur l'image du gobo sont justes ?",
            "choix": [
                "L'image est réelle",
                "L'image est renversée",
                r"L'image est $39$ fois plus grande que le gobo",
                "L'image est droite, dans le même sens que le gobo",
                "On ne voit l'image qu'en regardant à travers la lentille",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Position de l'objet** : le gobo est avant le foyer objet ($15{,}4$ cm $> 15$ cm) : l'image est réelle, recueillie sur le mur : juste.
2. **Sens et taille** : $\gamma = -39$ : image renversée ($\gamma < 0$) et $39$ fois plus grande ($|\gamma| = 39$) : justes ; « droite » est faux (figure).
3. **Observation** : on regarde l'image directement sur le mur, sans passer par la lentille : faux.

::: resultat
Justes : réelle, renversée, $39$ fois plus grande.
:::

::: attention Erreur fréquente
Oublier le renversement : pour qu'un texte projeté soit lisible, il faut placer le gobo tête en bas dans le projecteur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Projeter plus loin",
            "partie": _R,
            "enonce": r"Pour un autre spectacle, le mur est à $9{,}0$ m de la lentille. Comment régler le projecteur pour garder une image nette, et quelle sera la taille de l'étoile ?",
            "choix": [
                r"Rapprocher le gobo de la lentille d'environ $1{,}3$ mm ; l'étoile mesure alors environ $1{,}2$ m",
                r"Éloigner le gobo de la lentille d'environ $1{,}3$ mm ; l'étoile mesure alors environ $1{,}2$ m",
                r"Rapprocher le gobo de la lentille de $3{,}0$ m ; l'étoile garde sa taille de $78$ cm",
                "Ne rien changer : une image réelle reste nette à toute distance",
            ],
            "bonne": 0,
            "explication": r"""1. **Nouvelle position** : $\dfrac{1}{\overline{OA}} = \dfrac{1}{900} - \dfrac{1}{15} = -\dfrac{59}{900}$, donc $\overline{OA} \approx -15{,}25$ cm.
2. **Réglage** : le gobo passe de $15{,}38$ cm à $15{,}25$ cm de la lentille : on le rapproche d'environ $0{,}13$ cm, soit $1{,}3$ mm, vers le foyer objet.
3. **Taille** : $\gamma = \dfrac{900}{-15{,}25} = -59$ ; l'étoile mesure $59 \times 2{,}0 = 118$ cm, environ $1{,}2$ m (figure).

::: resultat
Rapprocher le gobo d'environ $1{,}3$ mm ; l'étoile mesure environ $1{,}2$ m.
:::

::: attention Erreur fréquente
Déplacer l'objet de la même distance que l'écran : quand l'image est lointaine, l'objet reste tout près du foyer et ne se déplace que de quelques millimètres.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L'œil d'un spectateur",
            "partie": _O,
            "enonce": r"Un spectateur assis à $20$ m du mur regarde l'étoile. Son œil est modélisé par un cristallin et une rétine distants de $17$ mm. Doit-il accommoder ?",
            "choix": [
                "Beaucoup : la vergence de son cristallin augmente d'environ 20 dioptries",
                r"Presque pas : la vergence de son cristallin n'augmente que d'environ $0{,}05\ \delta$",
                "Non : il éloigne simplement sa rétine du cristallin",
                "Il ne peut pas voir l'étoile : une image réelle ne se voit pas à l'œil nu",
            ],
            "bonne": 1,
            "explication": r"""1. **Au repos** : objet à l'infini : $f' = 17$ mm, soit $C_0 = \dfrac{1}{0{,}017} \approx 58{,}8\ \delta$.
2. **À $20$ m** : $C = \dfrac{1}{0{,}017} + \dfrac{1}{20} \approx 58{,}8 + 0{,}05\ \delta$ : la vergence n'augmente que de $0{,}05\ \delta$ (figure).
3. **Conclusion** : à $20$ m, l'objet est pratiquement « à l'infini » pour l'œil ; l'étoile du mur diffuse la lumière dans toute la salle et se voit sans effort.

::: resultat
Presque pas : $+0{,}05\ \delta$ seulement.
:::

::: attention Erreur fréquente
Croire que l'œil accommode fortement pour tout objet regardé : l'accommodation n'est importante que pour les objets proches, à moins de quelques mètres.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les réglages calculés en Python",
            "partie": _PY,
            "enonce": r"""L'éclairagiste prépare ses réglages avec ce programme : `D` est la distance lentille-mur, en mètres.

```python
f = 0.15
for D in [3.0, 6.0, 12.0]:
    OA = 1 / (1/D - 1/f)
    g = D / OA
    print(D, round(OA, 4), round(g))
```

Il affiche `3.0 -0.1579 -19`, `6.0 -0.1538 -39` et `12.0 -0.1519 -79`. Que montre-t-il ?""",
            "choix": [
                "Plus le mur est loin, plus le gobo doit être proche du foyer objet, et plus l'image est grande",
                "Plus le mur est loin, plus le gobo doit être éloigné de la lentille",
                "Le grandissement ne dépend pas de la distance du mur",
                r"Le signe moins de `g` indique que l'image est virtuelle",
            ],
            "bonne": 0,
            "explication": r"""1. **Le calcul** : `1/D - 1/f` vaut $\dfrac{1}{\overline{OA'}} - \dfrac{1}{f'} = \dfrac{1}{\overline{OA}}$ : c'est la conjugaison résolue pour l'objet ; `D / OA` est le grandissement.
2. **Lecture** : $|\overline{OA}|$ passe de $15{,}79$ cm à $15{,}19$ cm et se rapproche de $f' = 15$ cm, tandis que $|\gamma|$ passe de $19$ à $79$ (figure).
3. **Signe** : `g` est négatif : l'image est **renversée** ; elle est réelle, puisque `D` est positif.

::: resultat
Plus le mur est loin, plus le gobo s'approche du foyer objet et plus l'étoile est grande.
:::

::: attention Erreur fréquente
Interpréter un grandissement négatif comme une image virtuelle : le signe de $\gamma$ renseigne sur le sens de l'image ; c'est le signe de $\overline{OA'}$ qui dit si elle est réelle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
