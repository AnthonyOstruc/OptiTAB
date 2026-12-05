# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Raisonner et démontrer » (3e, notion 250).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les quatre sections du cours ; quiz _P[0:2] (conjecture, contre-exemple,
réciproque, contraposée), _P[2:3] (géométrie), _P[3:4] (calcul littéral).
Données différentes du cours (x = 0,5 ; losange ; trapèze ; DEF 5-6-8 ; ABC 5-12-13 ; somme des angles ; deux
consécutifs ; (x + 4)x + 4), des exemples de la fiche (trois consécutifs) et des exercices (carré, premiers, double,
divisible par 4, rectangles de périmètre 20 ; n² + n + 41 ; quadrilatères ; P1 multiple de 6, P2 équilatéral, P3 carrés ;
6-8-10 parallélogramme ; triangle d'or ; k² - 1 ; 7-24-25 ; Thalès 2-5 et 3-6 ; 9-12-15 et (EF) ; programmes + 5 × 2,
+ 3 au carré, + 6 ; identités ; moyenne 12 ; aire maximale) : somme de deux nombres (-4 et 6) ; somme des premiers
impairs ; « se termine par 0 » ; Thalès OR 3, OP 7,5, OS 2,8, OQ 7 ; angles opposés par le sommet ; RSTU ; GHI
6-7-9,2 ; XYZ 38°-52° ; losange KLMN ; STU 55°-70° ; 2a et 2b ; quatre consécutifs ; × 4, + 6, ÷ 2, - x ;
n(n + 2) + 1 ; 6n + 15. Épreuve : recette 2n, n² - 1, n² + 1 (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_250", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 250,
    "titre": "Raisonner et démontrer",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : contre-exemple, réciproque, contraposée
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver un contre-exemple",
        "partie": _P[0],
        "enonce": r"Affirmation : « La somme de deux nombres est toujours plus grande que chacun de ces deux nombres. » Quel couple de nombres est un contre-exemple ?",
        "choix": [r"$3$ et $5$", r"$0{,}5$ et $0{,}2$", r"$-4$ et $6$", r"$12$ et $7$"],
        "bonne": 2,
        "explication": r"""1. **Tester chaque couple** : $3 + 5 = 8$, $0{,}5 + 0{,}2 = 0{,}7$ et $12 + 7 = 19$ ; chaque somme est plus grande que ses deux nombres, l'affirmation est vérifiée pour ces trois couples.
2. **Le couple $-4$ et $6$** : $-4 + 6 = 2$, et $2 < 6$ : la somme n'est pas plus grande que $6$ (figure).
3. **Conclure** : un seul cas suffit ; $-4$ et $6$ forment un contre-exemple, et l'affirmation est fausse.

::: resultat
Le couple $-4$ et $6$ est un contre-exemple : $-4 + 6 = 2$ et $2 < 6$.
:::

::: attention Erreur fréquente
Chercher le piège entre $0$ et $1$, comme pour le carré d'un nombre : ici, c'est un nombre négatif qui fait tomber l'affirmation.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des exemples ou une preuve ?",
        "partie": _P[0],
        "enonce": r"Théo calcule $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$ et $1 + 3 + 5 + 7 + 9 = 25$. Affirmation : « Ces quatre calculs démontrent que la somme des premiers nombres impairs est toujours un carré. »",
        "reponse": False,
        "explication": r"""1. **Ce que montrent les calculs** : $4 = 2^2$, $9 = 3^2$, $16 = 4^2$ et $25 = 5^2$ ; la propriété est vraie dans ces $4$ cas (figure).
2. **Ce qui manque** : on peut additionner $6$, $7$, $100$… nombres impairs, et ces cas ne sont pas vérifiés. Quatre exemples permettent une conjecture, pas une démonstration.
3. **Conclure** : il faudrait une démonstration valable dans tous les cas ; la propriété est d'ailleurs vraie, mais elle se démontre avec des lettres, pas avec des exemples. L'affirmation est fausse.

::: resultat
Faux : quatre exemples donnent une conjecture ; ils ne démontrent pas une propriété générale.
:::

::: attention Erreur fréquente
Confondre « vérifié sur des exemples » et « démontré » : même cent exemples ne suffisent pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les morceaux d'une propriété",
        "partie": _P[1],
        "enonce": r"On considère la propriété : « Si un nombre entier se termine par $0$, alors il est divisible par $5$. » Associer chaque élément à la phrase qui lui correspond.",
        "gauche": [r"L'hypothèse", r"La conclusion", r"La réciproque", r"La contraposée"],
        "droite": [
            r"« le nombre entier se termine par $0$ »",
            r"« il est divisible par $5$ »",
            r"« Si un nombre entier est divisible par $5$, alors il se termine par $0$. »",
            r"« Si un nombre entier n'est pas divisible par $5$, alors il ne se termine pas par $0$. »",
        ],
        "explication": r"""1. **Hypothèse et conclusion** : ce qui suit « si » est l'hypothèse, « le nombre entier se termine par $0$ » ; ce qui suit « alors » est la conclusion, « il est divisible par $5$ » (figure).
2. **La réciproque** échange les deux : « Si un nombre entier est divisible par $5$, alors il se termine par $0$. » Elle est fausse : $15$ est divisible par $5$ et se termine par $5$.
3. **La contraposée** dit « si la conclusion n'est pas vraie, l'hypothèse ne l'est pas non plus » : « Si un nombre entier n'est pas divisible par $5$, alors il ne se termine pas par $0$. » Elle est vraie, comme la propriété.

::: resultat
Hypothèse : « se termine par $0$ » ; conclusion : « divisible par $5$ » ; réciproque : « si divisible par $5$, alors se termine par $0$ » ; contraposée : « si pas divisible par $5$, alors ne se termine pas par $0$ ».
:::

::: attention Erreur fréquente
Croire que la réciproque d'une propriété vraie est toujours vraie : ici, $15$ la met en défaut.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Choisir la bonne propriété",
        "partie": _P[1],
        "enonce": r"Sur la figure, $R$ est sur $[OP]$ et $S$ sur $[OQ]$, avec $OR = 3$ cm, $OP = 7{,}5$ cm, $OS = 2{,}8$ cm et $OQ = 7$ cm. Quelle propriété permet de démontrer que les droites $(RS)$ et $(PQ)$ sont parallèles ?",
        "figure": "a4_enonce",
        "choix": [
            r"La réciproque du théorème de Thalès.",
            r"Le théorème de Thalès.",
            r"La contraposée du théorème de Thalès.",
            r"La réciproque du théorème de Pythagore.",
        ],
        "bonne": 0,
        "explication": r"""1. **Calculer les rapports** : $\dfrac{OR}{OP} = \dfrac{3}{7{,}5} = 0{,}4$ et $\dfrac{OS}{OQ} = \dfrac{2{,}8}{7} = 0{,}4$ : ils sont égaux (figure).
2. **Vérifier la position des points** : $O$, $R$, $P$ d'une part, $O$, $S$, $Q$ d'autre part, sont alignés dans le même ordre.
3. **Choisir la propriété** : pour **prouver** un parallélisme, on utilise la réciproque du théorème de Thalès ; le théorème sert à calculer une longueur, la contraposée à prouver que deux droites ne sont pas parallèles.

::: resultat
On utilise la réciproque du théorème de Thalès : $(RS) \parallel (PQ)$.
:::

::: attention Erreur fréquente
Citer le théorème de Thalès : il suppose les droites déjà parallèles, alors que c'est ce que l'on veut démontrer.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Réciproque et contraposée",
        "partie": _P[1],
        "enonce": r"On considère la propriété (vraie) : « Si deux angles sont opposés par le sommet, alors ils ont la même mesure. » Cocher les affirmations vraies.",
        "choix": [
            r"Sa réciproque est : « Si deux angles ont la même mesure, alors ils sont opposés par le sommet. »",
            r"Sa réciproque est vraie.",
            r"Sa contraposée est : « Si deux angles n'ont pas la même mesure, alors ils ne sont pas opposés par le sommet. »",
            r"Sa contraposée peut être fausse.",
            r"Les deux angles à la base d'un triangle isocèle forment un contre-exemple à sa réciproque.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La réciproque** échange l'hypothèse et la conclusion : « Si deux angles ont la même mesure, alors ils sont opposés par le sommet » ; c'est bien elle (vrai).
2. **Elle est fausse** : les deux angles à la base d'un triangle isocèle ont la même mesure sans être opposés par le sommet (figure) ; c'est un contre-exemple (vrai), donc « sa réciproque est vraie » est faux.
3. **La contraposée** : « Si deux angles n'ont pas la même mesure, alors ils ne sont pas opposés par le sommet » ; c'est bien elle (vrai). Elle est vraie dès que la propriété est vraie : « elle peut être fausse » est faux.

::: resultat
Vraies : la réciproque est « si deux angles ont la même mesure, alors ils sont opposés par le sommet » ; la contraposée est « si deux angles n'ont pas la même mesure, alors ils ne sont pas opposés par le sommet » ; les angles à la base d'un triangle isocèle sont un contre-exemple à la réciproque.
:::

::: attention Erreur fréquente
Croire que la réciproque est vraie parce que la propriété l'est : il faut la vérifier, et ici un contre-exemple la réfute.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : démontrer en géométrie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La propriété après « Or »",
        "partie": _P[2],
        "enonce": r"$RSTU$ est un parallélogramme dont les diagonales ont la même longueur : $RT = SU$ (figure). Mila veut démontrer que $RSTU$ est un rectangle. Quelle propriété doit-elle écrire après « Or » ?",
        "figure": "b1_enonce",
        "choix": [
            r"« Si un parallélogramme a des diagonales de même longueur, alors c'est un rectangle. »",
            r"« Si un quadrilatère est un rectangle, alors ses diagonales ont la même longueur. »",
            r"« Si un quadrilatère a des diagonales de même longueur, alors c'est un rectangle. »",
            r"« Si un parallélogramme a un angle droit, alors c'est un rectangle. »",
        ],
        "bonne": 0,
        "explication": r"""1. **On sait que** : $RSTU$ est un parallélogramme et $RT = SU$ (figure).
2. **Or** : la propriété citée doit avoir pour hypothèses exactement ces données, et « rectangle » pour conclusion : « Si un parallélogramme a des diagonales de même longueur, alors c'est un rectangle. »
3. **Les autres phrases** : « si c'est un rectangle, alors… » part de ce que l'on veut démontrer ; « si un quadrilatère a des diagonales de même longueur… » est fausse (un trapèze peut les avoir) ; l'angle droit n'est pas une donnée.

::: resultat
Mila écrit : « Or, si un parallélogramme a des diagonales de même longueur, alors c'est un rectangle. »
:::

::: attention Erreur fréquente
Citer la propriété dans le mauvais sens (« si c'est un rectangle, alors… ») : c'est utiliser ce que l'on veut démontrer.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un angle qui a l'air droit",
        "partie": _P[2],
        "enonce": r"Dans le triangle $GHI$, $GH = 6$ cm, $HI = 7$ cm et $GI = 9{,}2$ cm (figure). Ana écrit : « Sur la figure, l'angle en $H$ a l'air droit, donc $GHI$ est rectangle en $H$. » Affirmation : « Ana a démontré que $GHI$ est rectangle en $H$. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Une lecture n'est pas une preuve** : « l'angle a l'air droit » est une information lue sur le dessin ; elle n'est ni donnée ni démontrée (figure).
2. **Le calcul** : le plus grand côté est $[GI]$ ; $GI^2 = 9{,}2^2 = 84{,}64$ et $GH^2 + HI^2 = 36 + 49 = 85$.
3. **Conclure** : $84{,}64 \neq 85$ ; d'après la contraposée du théorème de Pythagore, $GHI$ n'est **pas** rectangle. L'angle en $H$ mesure environ $89{,}75^\circ$ : l'œil ne voit pas la différence.

::: resultat
Faux : Ana n'a rien démontré, et le triangle $GHI$ n'est même pas rectangle.
:::

::: attention Erreur fréquente
Lire un angle droit sur le dessin : il doit être donné dans l'énoncé ou démontré.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Enchaîner les étapes",
        "partie": _P[2],
        "enonce": r"Dans le triangle $XYZ$, $\widehat{X} = 38^\circ$ et $\widehat{Y} = 52^\circ$ (figure). Ranger dans l'ordre les phrases de la démonstration.",
        "figure": "b3_enonce",
        "etapes": [
            r"On sait que $\widehat{X} = 38^\circ$ et $\widehat{Y} = 52^\circ$.",
            r"Or la somme des angles d'un triangle vaut $180^\circ$.",
            r"Donc $\widehat{Z} = 180^\circ - 38^\circ - 52^\circ = 90^\circ$.",
            r"Le triangle $XYZ$ a un angle droit en $Z$ : il est rectangle en $Z$.",
        ],
        "explication": r"""1. **On sait que** : les deux angles donnés viennent d'abord (figure).
2. **Or… Donc** : la propriété de la somme des angles permet de calculer $\widehat{Z} = 180^\circ - 38^\circ - 52^\circ = 90^\circ$.
3. **La dernière étape** utilise ce résultat comme une nouvelle donnée : un triangle qui a un angle droit est rectangle, ici en $Z$.

::: resultat
Données ; somme des angles ; $\widehat{Z} = 90^\circ$ ; « $XYZ$ est rectangle en $Z$ ».
:::

::: attention Erreur fréquente
Conclure « rectangle » avant d'avoir calculé $\widehat{Z}$ : la conclusion d'une étape sert de donnée à la suivante.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Démontrer un losange",
        "partie": _P[2],
        "enonce": r"$KLMN$ est un parallélogramme. Cocher les informations qui, à elles seules, permettent de démontrer que $KLMN$ est un losange.",
        "choix": [r"$KL = LM$", r"$(KM) \perp (LN)$", r"$KM = LN$", r"L'angle $\widehat{KLM}$ est droit.", r"$KL = MN$"],
        "bonnes": [0, 1],
        "explication": r"""1. **Les deux propriétés du losange** : un parallélogramme qui a deux côtés consécutifs de même longueur est un losange ; un parallélogramme qui a des diagonales perpendiculaires est un losange (figure). Donc $KL = LM$ et $(KM) \perp (LN)$ conviennent.
2. **Le rectangle** : des diagonales de même longueur ($KM = LN$) ou un angle droit font d'un parallélogramme un rectangle, pas un losange.
3. **Le piège** : $KL = MN$ concerne deux côtés **opposés** ; c'est vrai dans tout parallélogramme, cela ne démontre rien.

::: resultat
Vraies : $KL = LM$ ; $(KM) \perp (LN)$.
:::

::: attention Erreur fréquente
Confondre côtés consécutifs et côtés opposés : $KL$ et $MN$ sont opposés, donc toujours égaux dans un parallélogramme.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Une chaîne de déductions",
        "partie": _P[2],
        "enonce": r"Sur la figure, la droite $(d)$ passe par $S$ et elle est parallèle à $(TU)$ ; $V$ et $W$ sont sur $(d)$, $\widehat{VST} = 55^\circ$ et $\widehat{TSU} = 70^\circ$. Quelle est la nature du triangle $STU$ ?",
        "figure": "b5_enonce",
        "choix": [r"Isocèle en $S$.", r"Équilatéral.", r"Rectangle en $S$.", r"Isocèle en $T$."],
        "bonne": 0,
        "explication": r"""1. **Angle plat** : $V$, $S$ et $W$ sont alignés, donc $\widehat{WSU} = 180^\circ - 55^\circ - 70^\circ = 55^\circ$ (figure).
2. **Angles alternes-internes** : $(d) \parallel (TU)$ ; avec la sécante $(ST)$, $\widehat{STU} = \widehat{VST} = 55^\circ$ ; avec la sécante $(SU)$, $\widehat{SUT} = \widehat{WSU} = 55^\circ$.
3. **Conclure** : le triangle $STU$ a deux angles égaux, en $T$ et en $U$ ; il est isocèle en $S$. Contrôle : $55^\circ + 55^\circ + 70^\circ = 180^\circ$.

::: resultat
Le triangle $STU$ est isocèle en $S$.
:::

::: attention Erreur fréquente
Répondre « isocèle en $T$ » : les angles égaux sont en $T$ et en $U$, et le sommet principal est le troisième sommet, $S$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : calcul littéral
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux nombres pairs quelconques",
        "partie": _P[3],
        "enonce": r"Pour démontrer une propriété de **deux** nombres pairs quelconques, comment les écrire ($a$ et $b$ désignent des entiers) ?",
        "choix": [r"$2a$ et $2b$", r"$2a$ et $2a$", r"$2a$ et $2a + 2$", r"$a$ et $b$"],
        "bonne": 0,
        "explication": r"""1. **Un nombre pair** s'écrit $2 \times$ un entier, par exemple $2a$ (figure).
2. **Deux nombres quelconques** : une lettre différente pour chacun, $2a$ et $2b$, pour qu'ils puissent être égaux ou non.
3. **Les autres écritures** : $2a$ et $2a$ sont deux nombres égaux ; $2a$ et $2a + 2$ sont deux nombres pairs consécutifs ; $a$ et $b$ ne sont pas forcément pairs.

::: resultat
On écrit $2a$ et $2b$.
:::

::: attention Erreur fréquente
Utiliser la même lettre pour les deux nombres : on ne traite alors que le cas de deux nombres égaux.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Quatre entiers consécutifs",
        "partie": _P[3],
        "enonce": r"Affirmation : « La somme de quatre entiers consécutifs est toujours un nombre pair. »",
        "reponse": True,
        "explication": r"""1. **Traduire** : quatre entiers consécutifs s'écrivent $n$, $n + 1$, $n + 2$ et $n + 3$, avec $n$ entier (figure).
2. **Calculer** : $n + (n + 1) + (n + 2) + (n + 3) = 4n + 6$.
3. **Factoriser** : $4n + 6 = 2(2n + 3)$, et $2n + 3$ est un entier : la somme est paire, quel que soit $n$. Exemple : $5 + 6 + 7 + 8 = 26$.

::: resultat
Vrai : la somme vaut $2(2n + 3)$, un nombre pair.
:::

::: attention Erreur fréquente
S'arrêter à $4n + 6$ sans factoriser : c'est l'écriture $2 \times (\ldots)$ qui montre que le nombre est pair.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Démontrer un programme de calcul",
        "partie": _P[3],
        "enonce": r"Programme : choisir un nombre $x$ ; le multiplier par $4$ ; ajouter $6$ ; diviser par $2$ ; soustraire le nombre de départ (figure). Exprimer le résultat en fonction de $x$, sous la forme la plus simple.",
        "figure": "c3_enonce",
        "nature": "expression",
        "variable": "x",
        "reponses": ["x+3"],
        "acceptees": ["x+3", "3+x", "x + 3"],
        "refusees": ["2x+3", "3x+3", "3", "x+6"],
        "placeholder": "expression en x",
        "explication": r"""1. **Suivre le programme avec $x$** : $x \times 4 = 4x$, puis $4x + 6$ (figure).
2. **Diviser par $2$, puis soustraire** : $\dfrac{4x + 6}{2} = 2x + 3$, puis $2x + 3 - x = x + 3$.
3. **Contrôler** avec $5$ : $20$, $26$, $13$, puis $13 - 5 = 8$, et $5 + 3 = 8$. Le calcul avec $x$ démontre le résultat pour **tous** les nombres.

::: resultat
Le résultat est $x + 3$ : le programme ajoute $3$ au nombre de départ.
:::

::: attention Erreur fréquente
Ne diviser par $2$ que le $6$ : $\dfrac{4x + 6}{2} = 2x + 3$, et non $4x + 3$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Un produit qui devient un carré",
        "partie": _P[3],
        "enonce": r"On veut démontrer : « Le produit de deux entiers qui diffèrent de $2$, augmenté de $1$, est toujours le carré d'un entier. » Par exemple, $3 \times 5 + 1 = 16$ et $6 \times 8 + 1 = 49$. Ranger les étapes de la démonstration dans l'ordre.",
        "etapes": [
            r"Soit $n$ un entier ; l'autre entier s'écrit $n + 2$.",
            r"Le nombre étudié s'écrit $n(n + 2) + 1$.",
            r"On développe : $n(n + 2) + 1 = n^2 + 2n + 1$.",
            r"On factorise : $n^2 + 2n + 1 = (n + 1)^2$.",
            r"$n + 1$ est un entier : le nombre est le carré d'un entier.",
        ],
        "explication": r"""1. **Traduire avec une lettre** : on nomme $n$ le plus petit entier ; l'autre vaut $n + 2$, et le nombre étudié est $n(n + 2) + 1$.
2. **Calculer** : on développe, $n^2 + 2n + 1$, puis on reconnaît l'identité $a^2 + 2ab + b^2 = (a + b)^2$ : $(n + 1)^2$ (figure).
3. **Conclure par une phrase** : $n + 1$ est un entier, donc le nombre est le carré d'un entier, pour tout $n$. Avec $3$ et $5$ : $(3 + 1)^2 = 16$.

::: resultat
Lettre $n$ ; écriture $n(n + 2) + 1$ ; développement ; factorisation $(n + 1)^2$ ; phrase de conclusion.
:::

::: attention Erreur fréquente
Se contenter des exemples $16$ et $49$ : ils donnent une conjecture, seule la démonstration avec $n$ la prouve.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Prouver ou réfuter",
        "partie": _P[3],
        "enonce": r"Soit $n$ un entier. Cocher les affirmations vraies pour **tous** les entiers $n$.",
        "choix": [
            r"$6n + 15$ est un multiple de $3$.",
            r"$6n + 15$ est un nombre impair.",
            r"$6n + 15$ est un multiple de $6$.",
            r"$6n + 15$ est un multiple de $5$.",
            r"$6n + 15$ est un multiple de $9$.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Multiple de $3$** : $6n + 15 = 3(2n + 5)$, et $2n + 5$ est un entier (vrai) (figure).
2. **Impair** : $6n + 15 = 6n + 14 + 1 = 2(3n + 7) + 1$, et $3n + 7$ est un entier (vrai).
3. **Les autres** : pour $n = 1$, $6n + 15 = 21$, qui n'est un multiple ni de $6$, ni de $5$, ni de $9$ ; un contre-exemple suffit (faux). D'ailleurs, un nombre impair n'est jamais un multiple de $6$.

::: resultat
Vraies : $6n + 15$ est un multiple de $3$ ; $6n + 15$ est un nombre impair.
:::

::: attention Erreur fréquente
Conclure « multiple de $5$ » parce que $15$ l'est (cas $n = 0$) : il faut que ce soit vrai pour tous les $n$, et $n = 1$ donne $21$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Contre-exemple, réciproque et contraposée",
        "intro": "Réfuter par un contre-exemple, distinguer exemples et démonstration, utiliser une réciproque ou une contraposée.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Démontrer en géométrie",
        "intro": "Rédiger « On sait que… Or… Donc… », choisir la bonne propriété, ne rien lire sur le dessin.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Démontrer avec le calcul littéral",
        "intro": "Écrire des nombres pairs, impairs ou consécutifs avec une lettre, puis démontrer par le calcul.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
