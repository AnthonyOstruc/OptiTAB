# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Algorithmique et programmation » (4e, notion 290).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (vrais blocs Scratch ; chaque script y est décrit une fois et exécuté par verif_quiz.py).
Parties = les sept sections du cours ; quiz _P[0:2] (scripts, variables), _P[2:4] (conditions, boucles),
_P[4:7] (tracés, blocs personnalisés, événements et messages).
Données différentes du cours (n − 2 puis × 5 ; note < 10 ; x = 0, 5 fois + 3 ; x = 100, − 30 jusqu'à x < 0 ; carré 60 ;
triangle (30, 60, 90) ; flèches ± 10 ; Chat et Chien, total + 4 trois fois), des exercices (carré 100 ; 3x − 5 ;
somme des compteurs ; âge > 17 ; triangle par « aller à » ; doublements jusqu'à 100 ; orientation 80-60-40-20 ;
polygone (5, 80) ; étoile 150 ; frise de carrés 30 ; (x + 3) × 2 ; flèches ± 20 ; débogage 100-60 ; Bonjour-Salut ;
nombre mystère ; spirale 10 ; monnaie ; températures ; robot du jardin ; carrés emboîtés ; Chat-Chien « calcule »)
et de la fiche.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_290", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 290,
    "titre": "Algorithmique et programmation",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : scripts, variables, programmes de calcul
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les familles de blocs",
        "partie": _P[0],
        "enonce": r"Dans Scratch, chaque famille de blocs a sa couleur (figure). Associer chaque bloc à sa famille.",
        "figure": "a1_enonce",
        "gauche": [r"« quand le drapeau est cliqué »", r"« répéter 8 fois »", r"« ajouter 1 à score »",
                   r"« stylo en position d'écriture »"],
        "droite": [r"Événements", r"Contrôle", r"Variables", r"Stylo"],
        "explication": r"""1. **Le chapeau jaune** « quand le drapeau est cliqué » est un événement : il déclenche le script (figure).
2. **Les blocs orange** : « répéter 8 fois », en forme de C, est un bloc de contrôle ; « ajouter 1 à score », orange plus foncé, modifie une variable.
3. **Le bloc vert foncé** « stylo en position d'écriture » appartient à la famille Stylo : le lutin trace quand il se déplace.

::: resultat
Drapeau : Événements ; répéter : Contrôle ; ajouter à score : Variables ; stylo : Stylo.
:::

::: attention Erreur fréquente
Confondre Contrôle et Variables, deux familles orange : « répéter » et « si » sont des blocs de contrôle, « mettre » et « ajouter » agissent sur une variable.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une affectation garde sa valeur",
        "partie": _P[1],
        "enonce": r"On clique sur le drapeau vert pour exécuter le script de la figure. Affirmation : « Le lutin dit $6$. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux premiers blocs** : a $= 7$, puis b $= a + 4 = 7 + 4 = 11$ (figure).
2. **« mettre a à 2 »** remplace la valeur de a, mais ne recalcule pas b : b a été calculé avec a $= 7$ et reste égal à $11$.
3. **La sortie** : « dire b » affiche $11$, et non $2 + 4 = 6$ ; l'affirmation est fausse.

::: resultat
Faux : le lutin dit $11$.
:::

::: attention Erreur fréquente
Lire « mettre b à a + 4 » comme une formule qui suit a : le calcul est fait une seule fois, avec la valeur de a à ce moment-là.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un programme de calcul avec un relatif",
        "partie": _P[1],
        "enonce": r"On exécute le script de la figure et on répond $-5$. Quel nombre le lutin dit-il ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["-1"],
        "acceptees": ["-1", "−1"],
        "refusees": ["14", "8", "17", "1"],
        "placeholder": "nombre dit",
        "explication": r"""1. **L'entrée** : la réponse $-5$ est rangée dans le bloc réponse, puis dans n (figure).
2. **Les blocs dans l'ordre** : r $= -5 + 7 = 2$, puis r $= 2 \times 4 = 8$, puis « ajouter −9 à r » donne r $= 8 + (-9) = -1$.
3. **La sortie** : « dire r » affiche la dernière valeur de r, $-1$.

::: resultat
Le lutin dit $-1$.
:::

::: attention Erreur fréquente
Calculer $-5 + 7 \times 4 - 9 = 14$ : le script calcule d'abord n $+ 7$, puis multiplie ce résultat par $4$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Assembler un script",
        "partie": _P[0],
        "enonce": r"On veut un script qui demande un nombre, le multiplie par $6$, retire $1$ au résultat et dit ce résultat. Ranger les blocs dans l'ordre, de haut en bas.",
        "etapes": [
            r"« quand le drapeau est cliqué »",
            r"« demander Nombre de départ ? et attendre »",
            r"« mettre n à réponse »",
            r"« mettre r à n $\ast$ 6 »",
            r"« ajouter −1 à r »",
            r"« dire r »",
        ],
        "explication": r"""1. **Le chapeau d'abord** : un script commence par l'événement qui le déclenche, ici le clic sur le drapeau vert (figure).
2. **L'entrée avant le calcul** : « demander » range le nombre tapé dans réponse, puis « mettre n à réponse » le copie dans n ; on ne peut pas calculer avec n avant.
3. **Le calcul, puis la sortie** : r $=$ n $\ast$ 6, puis « ajouter −1 à r » retire $1$ ; « dire r » vient en dernier, quand r est calculé.

::: resultat
Drapeau ; demander ; mettre n à réponse ; mettre r à n $\ast$ 6 ; ajouter −1 à r ; dire r.
:::

::: attention Erreur fréquente
Placer « ajouter −1 à r » avant « mettre r à n $\ast$ 6 » : « mettre » remplace la valeur de r, et le $-1$ serait perdu.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un résultat qui ne change pas",
        "partie": _P[1],
        "enonce": r"On exécute plusieurs fois le script de la figure. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Avec $2$, le lutin dit $15$.",
            r"Avec $-4$, le lutin dit $3$.",
            r"Pour tout nombre n, le lutin dit $3(n + 5) - 3n$.",
            r"Le lutin dit toujours $15$.",
            r"Pour que le lutin dise $0$, il faut répondre $-5$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Deux essais** : avec $2$, r $= 2 + 5 = 7$, puis r $= 7 \times 3 = 21$, puis r $= 21 - 3 \times 2 = 15$ (vrai) ; avec $-4$, r $= 1$, puis $3$, puis $3 - 3 \times (-4) = 3 + 12 = 15$, et non $3$ (faux) (figure).
2. **Avec une lettre** : le script calcule $3(n + 5) - 3n$ (vrai) ; en développant, $3n + 15 - 3n = 15$.
3. **La conclusion** : le lutin dit toujours $15$ (vrai), quel que soit le nombre ; aucune réponse ne donne $0$, pas même $-5$ (faux).

::: resultat
Vraies : avec $2$, le lutin dit $15$ ; il dit $3(n + 5) - 3n$ ; il dit toujours $15$.
:::

::: attention Erreur fréquente
Conclure après deux essais seulement : seul le calcul avec la lettre n prouve que le résultat vaut $15$ pour tous les nombres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conditions et boucles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une seule branche",
        "partie": _P[2],
        "enonce": r"On exécute le script de la figure et on répond $50$. Que dit le lutin ?",
        "figure": "b1_enonce",
        "choix": [r"« Vitesse correcte »", r"« Trop vite ! »", r"« Trop vite ! », puis « Vitesse correcte »", r"Rien du tout."],
        "bonne": 0,
        "explication": r"""1. **La condition** : avec la réponse $50$, le test « réponse > 50 » devient « $50 > 50$ » (figure).
2. **La valeur frontière** : $50 > 50$ est faux ; la branche « alors » n'est pas exécutée.
3. **La branche « sinon »** : une seule des deux branches est exécutée, ici « sinon » : le lutin dit « Vitesse correcte ».

::: resultat
Le lutin dit « Vitesse correcte ».
:::

::: attention Erreur fréquente
Lire « $>$ » comme « $\geqslant$ » : $50$ n'est pas strictement supérieur à $50$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Multiplier à chaque tour",
        "partie": _P[3],
        "enonce": r"Quel nombre le lutin du script de la figure dit-il ?",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["162"],
        "acceptees": ["162"],
        "refusees": ["14", "54", "486", "24"],
        "placeholder": "nombre dit",
        "explication": r"""1. **Avant la boucle** : x $= 2$ (figure).
2. **Les quatre tours** : à chaque tour, x est multiplié par $3$ : x vaut $6$, puis $18$, puis $54$, puis $162$.
3. **Après la boucle** : « dire x » est exécuté une seule fois, avec la dernière valeur de x.

::: resultat
Le lutin dit $162$.
:::

::: attention Erreur fréquente
Ajouter $3$ à chaque tour ($2 + 4 \times 3 = 14$) : « mettre x à x $\ast$ 3 » multiplie la valeur de x par $3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une condition « ou »",
        "partie": _P[2],
        "enonce": r"On exécute le script de la figure. Affirmation : « Avec la réponse $70$, le lutin dit « Entrée gratuite ». »",
        "figure": "b3_enonce",
        "reponse": False,
        "explication": r"""1. **La condition composée** : « (âge < 6) ou (âge > 70) » est vraie dès que l'une des deux conditions est vraie (figure).
2. **Avec $70$** : « $70 < 6$ » est fausse et « $70 > 70$ » est fausse aussi ; les deux sont fausses, donc la condition « ou » est fausse.
3. **La branche exécutée** : c'est la branche « sinon », le lutin dit « Entrée payante » ; l'affirmation est fausse.

::: resultat
Faux : avec $70$, le lutin dit « Entrée payante ».
:::

::: attention Erreur fréquente
Compter la valeur frontière $70$ dans « âge > 70 » : l'entrée n'est gratuite qu'à partir de $71$ ans.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Une boucle « jusqu'à »",
        "partie": _P[3],
        "enonce": r"Quel nombre le lutin du script de la figure dit-il ?",
        "figure": "b4_enonce",
        "choix": [r"$67$", r"$60$", r"$55$", r"$79$"],
        "bonne": 0,
        "explication": r"""1. **Le test avant chaque tour** : la condition « s > 60 » est testée avant chaque passage ; la boucle s'arrête dès qu'elle est vraie (figure).
2. **Les valeurs** : s vaut $7$, puis $19$, $31$, $43$, $55$ et $67$ ; la condition est fausse jusqu'à $55$, vraie pour $67$.
3. **La sortie** : la boucle s'arrête avec s $= 67$, et « dire s », placé après la boucle, affiche $67$.

::: resultat
Le lutin dit $67$.
:::

::: attention Erreur fréquente
Croire que la boucle s'arrête « à $60$ » ou juste avant : elle s'arrête à la première valeur qui rend la condition vraie, ici $67$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une boucle qui ne s'arrête pas",
        "partie": _P[3],
        "enonce": r"On étudie le script de la figure et quelques modifications. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"La boucle ne s'arrête jamais.",
            r"Avec la condition « t < 0 », le lutin dirait $-10$.",
            r"Le lutin dit $5$.",
            r"Avec « mettre t à 45 », la boucle s'arrêterait après $3$ tours.",
            r"Avec la condition « t < 0 », le bloc « ajouter −15 à t » serait exécuté $3$ fois.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les valeurs de t** : $50$, $35$, $20$, $5$, $-10$, $-25$… ; t passe de $5$ à $-10$ sans jamais valoir $0$ : la condition « t = 0 » n'est jamais vraie, la boucle ne s'arrête jamais (vrai) et « dire t » n'est jamais atteint (faux pour $5$) (figure).
2. **Avec « t < 0 »** : la première valeur négative est $-10$ ; la boucle s'arrête et le lutin dit $-10$ (vrai), après $4$ passages ($35$, $20$, $5$, $-10$), et non $3$ (faux).
3. **Avec « mettre t à 45 »** : t vaut $30$, $15$ puis $0$ ; la condition « t = 0 » est vraie après $3$ tours (vrai).

::: resultat
Vraies : la boucle ne s'arrête jamais ; avec « t < 0 », le lutin dirait $-10$ ; avec « mettre t à 45 », $3$ tours.
:::

::: attention Erreur fréquente
Tester l'égalité avec une valeur que la variable peut sauter : « t < 0 » arrête la boucle à coup sûr, « t = 0 » seulement si t tombe exactement sur $0$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : tracés, blocs personnalisés, événements et messages
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ajouter à x, ajouter à y",
        "partie": _P[4],
        "enonce": r"Où se trouve le lutin à la fin du script de la figure ?",
        "figure": "c1_enonce",
        "choix": [r"$(-90\ ;\ 30)$", r"$(-150\ ;\ 70)$", r"$(-120\ ;\ 50)$", r"$(-140\ ;\ 80)$"],
        "bonne": 0,
        "explication": r"""1. **Le départ** : « aller à x : −120 y : 50 » place le lutin en $(-120\ ;\ 50)$ (figure).
2. **Horizontalement** : « ajouter 30 à x » donne x $= -120 + 30 = -90$ ; y ne change pas.
3. **Verticalement** : « ajouter −20 à y » donne y $= 50 + (-20) = 30$ ; x ne change pas.

::: resultat
Le lutin se trouve en $(-90\ ;\ 30)$.
:::

::: attention Erreur fréquente
Échanger les rôles de x et de y : « ajouter … à x » déplace le lutin horizontalement, « ajouter … à y » verticalement.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un polygone régulier à dix côtés",
        "partie": _P[4],
        "enonce": r"Le lutin exécute le script de la figure. Affirmation : « Le lutin trace un polygone régulier à $10$ côtés et revient à son point de départ. »",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Les côtés** : la boucle fait $10$ tours ; à chaque tour, le lutin trace un côté de $30$ pas et tourne de $36^\circ$ (figure).
2. **Le tour complet** : $10 \times 36^\circ = 360^\circ$ ; $36 = \dfrac{360}{10}$ est l'angle extérieur d'un polygone régulier à $10$ côtés.
3. **La conclusion** : $10$ côtés égaux, le même virage à chaque sommet et un tour complet : la figure se referme au point de départ ; l'affirmation est vraie.

::: resultat
Vrai : le lutin trace un décagone régulier et revient à son point de départ.
:::

::: attention Erreur fréquente
Croire que l'angle dont tourne le lutin est l'angle intérieur : l'angle intérieur mesure $180^\circ - 36^\circ = 144^\circ$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un escalier",
        "partie": _P[5],
        "enonce": r"Le lutin exécute le script de la figure. Quelle est son ordonnée y à la fin ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["30"],
        "acceptees": ["30"],
        "refusees": ["60", "10", "-10"],
        "placeholder": "ordonnée y",
        "explication": r"""1. **Le paramètre** : l'appel « escalier (20) » exécute la définition avec m $= 20$ (figure).
2. **Une marche** : « tourner ↺ de 90 degrés » tourne le lutin vers le haut, il monte de $20$ ; « tourner ↻ de 90 degrés » le remet vers la droite, il avance de $20$.
3. **Trois marches** : y augmente de $3 \times 20 = 60$ à partir de $-30$ : y $= -30 + 60 = 30$ (et x $= -50 + 60 = 10$).

::: resultat
À la fin, l'ordonnée du lutin est $30$.
:::

::: attention Erreur fréquente
Oublier le point de départ ($3 \times 20 = 60$) : le lutin part de y $= -30$, pas de y $= 0$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Piloter le lutin au clavier",
        "partie": _P[6],
        "enonce": r"Le lutin a les trois scripts de la figure et se trouve en $(0\ ;\ 0)$. On appuie successivement sur : flèche haut, flèche haut, flèche haut, espace, flèche bas, flèche haut, flèche bas. Où se trouve le lutin à la fin ?",
        "figure": "c4_enonce",
        "choix": [r"$(0\ ;\ {-15})$", r"$(0\ ;\ 30)$", r"$(0\ ;\ 0)$", r"$(0\ ;\ 15)$"],
        "bonne": 0,
        "explication": r"""1. **Chaque touche déclenche son script** : flèche haut ajoute $15$ à y, flèche bas ajoute $-15$, espace ramène le lutin en $(0\ ;\ 0)$ (figure).
2. **Avant l'espace** : trois flèches haut mènent en y $= 45$ ; la touche espace remet le lutin en $(0\ ;\ 0)$.
3. **Après l'espace** : bas, haut, bas donnent y $= -15$, puis $0$, puis $-15$.

::: resultat
Le lutin se trouve en $(0\ ;\ {-15})$.
:::

::: attention Erreur fréquente
Oublier l'effet de la touche espace ($(0\ ;\ 30)$) : « aller à x : 0 y : 0 » efface les déplacements précédents.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Envoyer un message et attendre",
        "partie": _P[6],
        "enonce": r"Le projet de la figure compte deux lutins, l'Abeille et la Fleur. On clique sur le drapeau vert. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"L'Abeille dit $50$.",
            r"Le script de la Fleur démarre au clic sur le drapeau vert.",
            r"Le bloc « mettre miel à miel $\ast$ 2 » est exécuté avant la boucle de la Fleur.",
            r"Sans « et attendre », l'Abeille pourrait dire $20$.",
            r"Si la Fleur répétait $4$ fois, l'Abeille dirait $60$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Le message** : au clic sur le drapeau, l'Abeille met miel à $10$ et envoie « récolte » ; c'est ce message, et non le drapeau, qui démarre le script de la Fleur (faux pour le drapeau) (figure).
2. **« et attendre »** : l'Abeille attend la fin du script de la Fleur, qui ajoute $5$ trois fois : miel $= 25$ ; ensuite seulement, miel $= 25 \times 2 = 50$ (vrai pour $50$, faux pour « avant la boucle »). Sans « et attendre », l'Abeille pourrait doubler miel tout de suite et dire $10 \times 2 = 20$ (vrai).
3. **Avec $4$ tours** : miel $= 10 + 4 \times 5 = 30$, puis $30 \times 2 = 60$ (vrai).

::: resultat
Vraies : l'Abeille dit $50$ ; sans « et attendre », elle pourrait dire $20$ ; avec $4$ tours, elle dirait $60$.
:::

::: attention Erreur fréquente
Oublier « et attendre » quand la suite du script utilise une variable que les autres scripts modifient : le résultat dépend alors de l'ordre d'exécution.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Scripts, variables et programmes de calcul",
        "intro": "Reconnaître les familles de blocs, assembler un script, suivre les variables d'un programme de calcul.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conditions et boucles",
        "intro": "Exécuter un test « si … alors … sinon », compter les tours d'une boucle, repérer une boucle infinie.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Tracés, blocs personnalisés et messages",
        "intro": "Suivre la position du lutin, appeler un bloc avec un paramètre, déclencher des scripts par une touche ou un message.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
