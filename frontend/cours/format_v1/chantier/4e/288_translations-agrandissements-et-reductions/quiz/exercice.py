# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Translations, agrandissements et réductions » (4e, notion 288).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La frise de la cantine : maison PQSTU sur quadrillage (carreau de 1 cm), P(0 ; 0), Q(2 ; 0), S(2 ; 2), T(1 ; 4),
U(0 ; 2), aire 6 cm² ; translation de 5 carreaux vers la droite, 8 maisons (35 carreaux de P1 à P8, frise de
37 cm) ; affiche : PQ = 7,6 cm, k = 3,8 ; mur : 7,4 m, échelle 1/20, hauteur 80 cm, aire 2 400 cm².
Les sept parties du cours dans l'ordre : I, II, III, IV, V, VI, VI, VII.
"""
PARTIES = [
    "La translation : un glissement",
    "Translation et parallélogramme",
    "Ce que conserve une translation",
    "Frises et pavages",
    "Agrandissement et réduction",
    "Plans et maquettes : l'échelle",
    "Découverte : l'effet sur les aires",
]
_GLI, _PARA, _CONS, _FRISE, _AGR, _ECH, _AIRE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la frise de la cantine",
    "intro": "Une épreuve en 8 questions : translation, parallélogramme, conservation, frise, agrandissement, échelle et aires, autour d'une même situation.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lina prépare une frise pour le mur de la cantine. Elle dessine d'abord sur un quadrillage dont les carreaux mesurent $1$ cm :

- la maison $1$, le pentagone $PQSTU$ ;
- la maison $2$, image de la maison $1$ par la translation qui transforme $P$ en $P'$.

Elle continue avec la même translation jusqu'à la maison $8$. La figure ci-dessous montre les deux premières maisons.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Décrire la translation",
            "partie": _GLI,
            "enonce": r"Décrire la translation qui transforme la maison $1$ en la maison $2$, c'est-à-dire $P$ en $P'$.",
            "choix": [r"$5$ carreaux vers la droite", r"$3$ carreaux vers la droite", r"$2$ carreaux vers la droite",
                      r"$5$ carreaux vers la gauche"],
            "bonne": 0,
            "explication": r"""1. **Partir du point de départ** : on compte les carreaux de $P$ jusqu'à $P'$, son image (figure).
2. **Compter** : $5$ carreaux vers la droite, et aucun vers le haut ou vers le bas.
3. **Contrôler avec un autre sommet** : de $Q$ à $Q'$, on retrouve $5$ carreaux vers la droite.

::: resultat
La translation fait glisser chaque point de $5$ carreaux vers la droite.
:::

::: attention Erreur fréquente
Compter de $Q$ jusqu'à $P'$ ($3$ carreaux) : le déplacement se compte d'un point jusqu'à **son** image.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un parallélogramme",
            "partie": _PARA,
            "enonce": r"Le quadrilatère $PP'T'T$ est un parallélogramme.",
            "reponse": True,
            "explication": r"""1. **Reconnaître la situation** : la translation qui transforme $P$ en $P'$ transforme $T$ en $T'$ (figure).
2. **Appliquer la propriété** : alors $PP'T'T$ est un parallélogramme ; on parcourt $P$, $P'$, puis $T'$ et $T$.
3. **Vérifier sur le quadrillage** : $[PP']$ et $[TT']$ sont parallèles et mesurent tous deux $5$ carreaux.

::: resultat
Vrai : $PP'T'T$ est un parallélogramme.
:::

::: attention Erreur fréquente
Écrire $PP'TT'$ : ce quadrilatère est croisé ; on nomme les sommets en faisant le tour de la figure.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Ce qui ne change pas",
            "partie": _CONS,
            "enonce": r"Cocher les affirmations vraies sur la maison $2$, image de la maison $1$.",
            "choix": [
                r"La maison $2$ est retournée par rapport à la maison $1$.",
                r"$P'Q' = PQ$.",
                r"Les droites $(ST)$ et $(S'T')$ sont parallèles.",
                r"L'angle $\widehat{S'T'U'}$ est plus grand que l'angle $\widehat{STU}$.",
                r"La maison $2$ a une aire de $6$ cm².",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Une translation fait glisser** la figure, sans la tourner ni la retourner : la maison $2$ a la même orientation que la maison $1$ (figure).
2. **Elle conserve les longueurs et les angles** : $P'Q' = PQ = 2$ cm et $\widehat{S'T'U'} = \widehat{STU}$ ; l'image de la droite $(ST)$ est une droite parallèle, $(S'T')$.
3. **Elle conserve les aires** : la maison $1$ est un carré de $2 \times 2 = 4$ cm² surmonté d'un triangle de $\dfrac{2 \times 2}{2} = 2$ cm², soit $6$ cm² ; la maison $2$ aussi.

::: resultat
Vraies : $P'Q' = PQ$ ; $(ST)$ et $(S'T')$ sont parallèles ; la maison $2$ a une aire de $6$ cm².
:::

::: attention Erreur fréquente
Croire qu'une figure déplacée change de forme : une translation ne modifie ni les longueurs, ni les angles, ni l'aire.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "De la maison 1 à la maison 8",
            "partie": _FRISE,
            "enonce": r"La frise compte $8$ maisons. De combien de carreaux le point $P$ de la maison $1$ glisse-t-il pour arriver au point correspondant de la maison $8$ ?",
            "nature": "nombre",
            "reponses": ["35"],
            "acceptees": ["35"],
            "refusees": ["40", "7", "37", "14"],
            "unite": "carreaux",
            "placeholder": "un nombre de carreaux",
            "explication": r"""1. **Compter les décalages** : de la maison $1$ à la maison $8$, on applique $8 - 1 = 7$ fois la translation (figure).
2. **Chaque décalage** vaut $5$ carreaux vers la droite.
3. **Multiplier** : $7 \times 5 = 35$ carreaux vers la droite.

::: resultat
Le point $P$ glisse de $35$ carreaux vers la droite.
:::

::: attention Erreur fréquente
Calculer $8 \times 5 = 40$ : entre $8$ maisons, il n'y a que $7$ décalages.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La maison de l'affiche",
            "partie": _AGR,
            "enonce": r"Pour une affiche, Lina agrandit la maison $1$. Sur l'affiche, le côté qui correspond à $[PQ]$ mesure $7{,}6$ cm. Quel est le coefficient d'agrandissement ?",
            "nature": "nombre",
            "reponses": ["3,8"],
            "acceptees": ["3,8", "3.8", "38/10"],
            "refusees": ["5,6", "0,26", "15,2", "2"],
            "unite": "",
            "placeholder": "un nombre",
            "explication": r"""1. **Repérer deux longueurs correspondantes** : $PQ = 2$ cm sur le dessin, $7{,}6$ cm sur l'affiche (figure).
2. **Diviser** la longueur obtenue par la longueur de départ : $k = \dfrac{7{,}6}{2} = 3{,}8$.
3. **Contrôler** : $k > 1$, c'est bien un agrandissement ; la hauteur de $4$ cm devient $4 \times 3{,}8 = 15{,}2$ cm.

::: resultat
Le coefficient d'agrandissement est $k = 3{,}8$.
:::

::: attention Erreur fréquente
Calculer $7{,}6 - 2 = 5{,}6$ : agrandir, c'est **multiplier** les longueurs, pas leur ajouter une même longueur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L'échelle du dessin",
            "partie": _ECH,
            "enonce": r"Sur le dessin, la frise de $8$ maisons mesure $37$ cm de long. Peinte sur le mur, elle mesure $7{,}4$ m. Quelle est l'échelle du dessin ?",
            "choix": [r"$\dfrac{1}{20}$", r"$5$", r"$20$", r"$\dfrac{1}{200}$"],
            "bonne": 0,
            "explication": r"""1. **Mettre la même unité** : $7{,}4$ m $= 740$ cm (figure).
2. **Écrire le quotient** longueur sur le dessin sur longueur réelle : $\dfrac{37}{740}$.
3. **Simplifier** : $740 = 37 \times 20$, donc l'échelle est $\dfrac{1}{20}$ : $1$ cm sur le dessin représente $20$ cm sur le mur.

::: resultat
L'échelle du dessin est $\dfrac{1}{20}$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{37}{7{,}4} = 5$ sans convertir : les deux longueurs doivent être exprimées dans la même unité.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "La hauteur d'une maison peinte",
            "partie": _ECH,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de la hauteur réelle d'une maison peinte sur le mur.",
            "etapes": [
                r"Convertir la longueur réelle de la frise : $7{,}4$ m $= 740$ cm.",
                r"Calculer l'échelle : $\dfrac{37}{740} = \dfrac{1}{20}$.",
                r"En déduire que $1$ cm sur le dessin représente $20$ cm sur le mur.",
                r"Multiplier la hauteur du dessin par $20$ : $4 \times 20 = 80$ cm.",
            ],
            "explication": r"""1. **La même unité d'abord** : on ne compare $37$ cm et $7{,}4$ m qu'après conversion (figure).
2. **L'échelle, puis son sens** : $\dfrac{37}{740} = \dfrac{1}{20}$, donc chaque centimètre du dessin vaut $20$ cm sur le mur.
3. **Le calcul final** : la maison mesure $4$ cm de haut sur le dessin, donc $4 \times 20 = 80$ cm sur le mur.

::: resultat
Ordre : conversion ; échelle ; sens de l'échelle ; multiplication. Une maison peinte mesure $80$ cm de haut.
:::

::: attention Erreur fréquente
Diviser par $20$ au lieu de multiplier : le mur est plus grand que le dessin, les longueurs réelles sont plus grandes.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'aire d'une maison peinte",
            "partie": _AIRE,
            "enonce": r"Sur le dessin, une maison a une aire de $6$ cm². Quelle est l'aire d'une maison peinte sur le mur, en cm² ?",
            "nature": "nombre",
            "reponses": ["2400"],
            "acceptees": ["2400"],
            "refusees": ["120", "6", "0,24", "400", "36"],
            "unite": "cm²",
            "placeholder": "une aire en cm²",
            "explication": r"""1. **Le coefficient des longueurs** : du dessin au mur, les longueurs sont multipliées par $20$ (figure).
2. **Le coefficient des aires** : elles sont multipliées par $20 \times 20 = 400$.
3. **Calculer** : $6 \times 400 = 2\,400$ cm², soit $0{,}24$ m².

::: resultat
Une maison peinte a une aire de $2\,400$ cm².
:::

::: attention Erreur fréquente
Multiplier l'aire par $20$ ($120$ cm²) : les aires sont multipliées par $k^2$, ici $400$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
