# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer et mesurer des aires » (6e, notion 137).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (découpage et recollement, pavage par une unité, carré de 1 m² partagé en dm²,
quadrillage avec carreaux entiers et demi-carreaux, rectangles à l'échelle avec leurs rangées de carreaux, figures
en L complétées ou découpées, tableaux des calculs).
Vérifications : verif_quiz.py (aires recalculées en fractions exactes, conversions, figures mesurées sur le dessin,
carreaux comptés par découpage du quadrillage, pavages contrôlés, appariements uniques).
Unités écrites dans les formules ($56\ \text{cm}^2$) : l'unité ne passe jamais seule à la ligne.
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_137", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 137,
    "titre": "Comparer et mesurer des aires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : comparer, mesurer, unités
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Découper et recoller",
        "partie": _P[0],
        "enonce": r"Le carré $E$ est découpé le long du trait pointillé en deux rectangles. On recolle les deux morceaux bout à bout, sans trou ni chevauchement : on obtient la bande $F$ (figure). Que peut-on dire de leurs aires ?",
        "figure": "a1_enonce",
        "choix": [
            r"Le carré $E$ et la bande $F$ ont la même aire",
            r"La bande $F$ a une plus grande aire, car elle est plus longue",
            r"Le carré $E$ a une plus grande aire, car il est plus haut",
            r"On ne peut pas les comparer sans les mesurer",
        ],
        "bonne": 0,
        "explication": r"""1. **Les mêmes morceaux** : la bande $F$ est formée exactement des deux rectangles découpés dans le carré $E$ (figure).
2. **Sans trou ni chevauchement** : rien n'a été ajouté, rien n'a été retiré ; seule la forme a changé.
3. **Conclure** : découper et recoller ne change pas l'aire ; le quadrillage le confirme, avec $16$ carreaux dans chaque figure.

::: resultat
Le carré $E$ et la bande $F$ ont la même aire.
:::

::: attention Erreur fréquente
Croire que la bande, plus longue, a une plus grande aire : « plus long » ne veut pas dire « plus grande aire ».
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Changer d'unité",
        "partie": _P[1],
        "enonce": r"Une surface mesure $18$ carreaux. On la mesure avec une nouvelle unité : une barre de $3$ carreaux. Elle mesure alors $54$ barres.",
        "reponse": False,
        "explication": r"""1. **Comparer les unités** : une barre vaut $3$ carreaux ; c'est une unité $3$ fois plus grande (figure).
2. **Grouper les carreaux par $3$** : $18 \div 3 = 6$, donc la surface mesure $6$ barres.
3. **Contrôler** : $6$ barres de $3$ carreaux font $6 \times 3 = 18$ carreaux.

::: resultat
Faux : la surface mesure $6$ barres, et non $54$.
:::

::: attention Erreur fréquente
Multiplier par $3$ ($18 \times 3 = 54$) : avec une unité plus grande, le nombre trouvé est plus petit.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des m² aux dm²",
        "partie": _P[2],
        "enonce": r"Convertir $6{,}08\ \text{m}^2$ en $\text{dm}^2$.",
        "nature": "nombre",
        "reponses": ["608"],
        "acceptees": ["608"],
        "refusees": ["60,8", "6080", "68", "0,0608"],
        "placeholder": "nombre de dm²",
        "explication": r"""1. **Le facteur** : un carré de $1$ m de côté contient $10$ rangées de $10$ carrés de $1$ dm de côté, donc $1\ \text{m}^2 = 100\ \text{dm}^2$ (figure).
2. **Multiplier par $100$** : $6{,}08 \times 100 = 608$.
3. **Contrôler** : $6\ \text{m}^2 = 600\ \text{dm}^2$ et $0{,}08\ \text{m}^2 = 8\ \text{dm}^2$ ; $600 + 8 = 608$.

::: resultat
$6{,}08\ \text{m}^2 = 608\ \text{dm}^2$.
:::

::: attention Erreur fréquente
Multiplier par $10$ comme pour les longueurs ($60{,}8$), ou oublier le zéro et écrire $68$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Aires égales",
        "partie": _P[2],
        "enonce": r"Associer chaque aire à l'aire qui lui est égale.",
        "gauche": [
            r"$2\ \text{dm}^2$",
            r"$0{,}2\ \text{m}^2$",
            r"$2\ \text{cm}^2$",
            r"$200\ \text{dm}^2$",
        ],
        "droite": [r"$200\ \text{cm}^2$", r"$20\ \text{dm}^2$", r"$0{,}02\ \text{dm}^2$", r"$2\ \text{m}^2$"],
        "explication": r"""1. **Les facteurs** : $1\ \text{m}^2 = 100\ \text{dm}^2$ et $1\ \text{dm}^2 = 100\ \text{cm}^2$ (figure).
2. **Vers une unité plus petite, on multiplie par $100$** : $2\ \text{dm}^2 = 200\ \text{cm}^2$ et $0{,}2\ \text{m}^2 = 20\ \text{dm}^2$.
3. **Vers une unité plus grande, on divise par $100$** : $2\ \text{cm}^2 = 0{,}02\ \text{dm}^2$ et $200\ \text{dm}^2 = 2\ \text{m}^2$.

::: resultat
$2\ \text{dm}^2 = 200\ \text{cm}^2$ ; $0{,}2\ \text{m}^2 = 20\ \text{dm}^2$ ; $2\ \text{cm}^2 = 0{,}02\ \text{dm}^2$ ; $200\ \text{dm}^2 = 2\ \text{m}^2$.
:::

::: attention Erreur fréquente
Utiliser $10$ au lieu de $100$ : on croirait alors que $0{,}2\ \text{m}^2 = 2\ \text{dm}^2$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Compter sur un quadrillage",
        "partie": _P[1],
        "enonce": r"La figure est tracée sur un quadrillage ; chaque carreau est un carré de $2\ \text{cm}$ de côté (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"La figure mesure $12$ carreaux",
            r"Un carreau a une aire de $4\ \text{cm}^2$",
            r"L'aire de la figure est $48\ \text{cm}^2$",
            r"La figure mesure $15$ carreaux",
            r"L'aire de la figure est $24\ \text{cm}^2$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Compter** : $9$ carreaux entiers et $6$ demi-carreaux (figure).
2. **Regrouper les demi-carreaux deux par deux** : $6 \div 2 = 3$ carreaux, donc $9 + 3 = 12$ carreaux.
3. **Passer aux $\text{cm}^2$** : un carreau de $2$ cm de côté a une aire de $2 \times 2 = 4\ \text{cm}^2$, donc $12 \times 4 = 48\ \text{cm}^2$.

::: resultat
Justes : la figure mesure $12$ carreaux ; un carreau a une aire de $4\ \text{cm}^2$ ; l'aire de la figure est $48\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Compter chaque demi-carreau comme un carreau entier ($15$ carreaux), ou prendre $2\ \text{cm}^2$ pour l'aire d'un carreau ($24\ \text{cm}^2$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : formules, figures composées, aire ou périmètre
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aire d'un rectangle",
        "partie": _P[3],
        "enonce": r"Un rectangle mesure $8\ \text{cm}$ sur $7\ \text{cm}$. Quelle est son aire ?",
        "choix": [r"$56\ \text{cm}^2$", r"$30\ \text{cm}$", r"$15\ \text{cm}^2$", r"$56\ \text{cm}$"],
        "bonne": 0,
        "explication": r"""1. **Des rangées de carreaux** : le rectangle contient $7$ rangées de $8$ carrés de $1$ cm de côté (figure).
2. **La formule** : $\mathcal{A} = L \times \ell = 8 \times 7 = 56$.
3. **L'unité** : des longueurs en cm donnent une aire en $\text{cm}^2$.

::: resultat
L'aire du rectangle est $56\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Calculer $2 \times (8 + 7) = 30$ : c'est le périmètre, en cm ; ou écrire « $56$ cm » : une aire s'écrit en $\text{cm}^2$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Aire d'un carré",
        "partie": _P[3],
        "enonce": r"Un carré a pour côté $1{,}5\ \text{m}$. Son aire est $2{,}25\ \text{m}^2$.",
        "reponse": True,
        "explication": r"""1. **La formule** : $\mathcal{A} = c \times c = 1{,}5 \times 1{,}5$ (figure).
2. **Calculer** : $1{,}5 \times 1{,}5 = 2{,}25$.
3. **Contrôler en découpant le carré** : un carré de $1\ \text{m}^2$, deux bandes de $0{,}5\ \text{m}^2$ et un petit carré de $0{,}25\ \text{m}^2$ ; $1 + 0{,}5 + 0{,}5 + 0{,}25 = 2{,}25$.

::: resultat
Vrai : l'aire du carré est $2{,}25\ \text{m}^2$.
:::

::: attention Erreur fréquente
Calculer $1{,}5 \times 2 = 3$, ou $4 \times 1{,}5 = 6$ (le périmètre, en m), au lieu de $1{,}5 \times 1{,}5$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une figure en L",
        "partie": _P[4],
        "enonce": r"Une salle a la forme d'un rectangle de $9\ \text{m}$ sur $7\ \text{m}$ auquel il manque un coin rectangulaire de $4\ \text{m}$ sur $2{,}5\ \text{m}$ (figure). Quelle est l'aire de la salle, en $\text{m}^2$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["53"],
        "acceptees": ["53"],
        "refusees": ["63", "73", "10", "32"],
        "placeholder": "nombre de m²",
        "explication": r"""1. **Compléter en un grand rectangle** : $9 \times 7 = 63\ \text{m}^2$ (figure).
2. **Retirer le coin** : $4 \times 2{,}5 = 10\ \text{m}^2$, donc $63 - 10 = 53\ \text{m}^2$.
3. **Vérifier en découpant** : longueurs manquantes $9 - 4 = 5$ m et $7 - 2{,}5 = 4{,}5$ m ; $5 \times 7 + 4 \times 4{,}5 = 35 + 18 = 53$.

::: resultat
L'aire de la salle est $53\ \text{m}^2$.
:::

::: attention Erreur fréquente
Ajouter l'aire du coin au lieu de la retirer ($63 + 10 = 73$), ou s'arrêter au grand rectangle ($63$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des aires",
        "partie": _P[3],
        "enonce": r"Ranger ces surfaces de la plus petite aire à la plus grande.",
        "etapes": [
            r"Rectangle de $9\ \text{cm}$ sur $4{,}5\ \text{cm}.$",
            r"Carré de côté $6{,}5\ \text{cm}.$",
            r"Surface de $0{,}46\ \text{dm}^2.$",
            r"Rectangle de $1\ \text{dm}$ sur $4{,}8\ \text{cm}.$",
            r"Surface de $0{,}5\ \text{dm}^2.$",
        ],
        "explication": r"""1. **Calculer en $\text{cm}^2$** : rectangle $9 \times 4{,}5 = 40{,}5$ ; carré $6{,}5 \times 6{,}5 = 42{,}25$ (figure).
2. **Tout dans la même unité** : $0{,}46\ \text{dm}^2 = 46\ \text{cm}^2$ et $0{,}5\ \text{dm}^2 = 50\ \text{cm}^2$ ; $1$ dm $= 10$ cm, donc $10 \times 4{,}8 = 48$.
3. **Ranger** : $40{,}5 < 42{,}25 < 46 < 48 < 50$ (en $\text{cm}^2$).

::: resultat
Rectangle de $9$ cm sur $4{,}5$ cm, carré de côté $6{,}5$ cm, $0{,}46\ \text{dm}^2$, rectangle de $1$ dm sur $4{,}8$ cm, $0{,}5\ \text{dm}^2$.
:::

::: attention Erreur fréquente
Calculer $1 \times 4{,}8 = 4{,}8$ sans convertir : les deux longueurs doivent être dans la même unité ; ou croire que $0{,}46 > 0{,}5$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Aire ou périmètre",
        "partie": _P[5],
        "enonce": r"Sur un quadrillage de $1$ cm, on a tracé le rectangle $R$ de $6\ \text{cm}$ sur $3\ \text{cm}$ et le rectangle $S$ de $9\ \text{cm}$ sur $2\ \text{cm}$ (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$R$ et $S$ ont la même aire, $18\ \text{cm}^2$",
            r"Le périmètre de $S$ est $22\ \text{cm}$, plus grand que celui de $R$",
            r"Un carré de côté $4{,}5\ \text{cm}$ a le même périmètre que $R$",
            r"$R$ et $S$ ont le même périmètre",
            r"$S$ est plus long, donc il a une plus grande aire",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les aires** : $6 \times 3 = 18$ et $9 \times 2 = 18$ : même aire, $18\ \text{cm}^2$ (figure).
2. **Les périmètres** : pour $R$, $2 \times (6 + 3) = 18$ cm ; pour $S$, $2 \times (9 + 2) = 22$ cm.
3. **Le carré** : $4 \times 4{,}5 = 18$ cm, comme $R$ ; mais son aire est $4{,}5 \times 4{,}5 = 20{,}25\ \text{cm}^2$.

::: resultat
Justes : $R$ et $S$ ont la même aire, $18\ \text{cm}^2$ ; le périmètre de $S$ est $22$ cm, plus grand que celui de $R$ ; un carré de côté $4{,}5$ cm a le même périmètre que $R$.
:::

::: attention Erreur fréquente
Croire qu'une même aire donne un même périmètre, ou qu'une figure plus longue a forcément une plus grande aire.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer, mesurer et convertir",
        "intro": "Comparer des aires sans les mesurer, compter sur un quadrillage, changer d'unité et convertir des cm², dm² et m².",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer des aires",
        "intro": "Aire d'un carré et d'un rectangle, figures formées de rectangles et différence entre aire et périmètre.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
