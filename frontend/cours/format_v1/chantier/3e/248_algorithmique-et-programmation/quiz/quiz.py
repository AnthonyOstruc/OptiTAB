# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Algorithmique et programmation » (3e, notion 248).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (vrais blocs Scratch ; chaque script y est décrit une fois et exécuté par verif_quiz.py).
Parties = les sept sections du cours ; quiz _P[0:3] (scripts, variables, conditions), _P[3:5] (boucles, tracés),
_P[5:7] (blocs personnalisés, messages, hasard).
Données différentes du cours (n + 3 puis × 2 ; âge < 18 ; 5 fois + 2 ; × 3 jusqu'à > 100 ; carré 50 ; carré (20, 40, 60) ;
Chat et Balle, score + 5 × 4 ; dé), des exercices (x = 3, + 5, × 2 ; + 4 puis × 3 ; x < 10 ; tracé A B C D ; carré 40 ;
somme 1 à 5 ; + 6 jusqu'à > 20 ; modulo 3 ; diviseurs de 12 ; flèches ; carrés 30 ; dé 600 fois ; rectangle 80 × 50 ;
Guide et Joueur ; 4n + 8 ; escalier ; polygone (6, 30), pentagone ; nombre secret ; triangles ; deux dés) et de la fiche :
formes des blocs ; total 8, + 5, mettre 4 ; n × 5 + 6 puis / 2 avec 2,4 ; 15 < t < 25 ; pair et multiple de 6 ;
m = 10, 7 fois + 4 ; orientation -90 puis ↻ 90 ; v = 200, - 45 jusqu'à v < 30 ; ajouter à x et à y, orientation -90 ;
octogone de 25 ; motif (60) rectangle a × a/2 ; Chef, Robot, Fusée ; spirale 10-20-30-40 ; « bonus » ; urne de 5 boules.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_248", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 248,
    "titre": "Algorithmique et programmation",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : scripts, variables, conditions
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "La forme d'un bloc",
        "partie": _P[0],
        "enonce": r"Dans Scratch, la forme d'un bloc indique son rôle (figure). Associer chaque forme à son rôle.",
        "figure": "a1_enonce",
        "gauche": [r"Le bloc chapeau", r"Le bloc en forme de C", r"Le bloc hexagonal", r"Le bloc arrondi"],
        "droite": [
            r"démarre un script",
            r"contient d'autres blocs : boucle ou test",
            r"une condition, vraie ou fausse",
            r"une valeur : nombre, variable ou calcul",
        ],
        "explication": r"""1. **Le chapeau**, arrondi en haut, ne s'emboîte sous aucun bloc : il commence le script ; c'est l'événement qui le déclenche (figure).
2. **Le bloc en C** entoure d'autres blocs : « répéter », « répéter jusqu'à », « si … alors ».
3. **Les blocs qui se glissent dans une case** : l'hexagone est une condition, vraie ou fausse, comme « a = 5 » ; l'arrondi est une valeur, comme « a $\ast$ 2 ».

::: resultat
Chapeau : démarre un script ; bloc en C : contient d'autres blocs ; hexagone : une condition ; arrondi : une valeur.
:::

::: attention Erreur fréquente
Confondre l'hexagone et l'arrondi : seul l'hexagone, vrai ou faux, peut servir de condition dans « si » ou dans « répéter jusqu'à ».
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "« Mettre » ou « ajouter »",
        "partie": _P[1],
        "enonce": r"On clique sur le drapeau vert pour exécuter le script de la figure. Affirmation : « Le lutin dit $17$. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux premiers blocs** : « mettre total à 8 » donne total $= 8$ ; « ajouter 5 à total » donne total $= 8 + 5 = 13$ (figure).
2. **« mettre total à 4 »** remplace la valeur : total vaut $4$, et $13$ est effacé.
3. **La sortie** : le lutin dit $4$, et non $8 + 5 + 4 = 17$ ; l'affirmation est fausse.

::: resultat
Faux : le lutin dit $4$.
:::

::: attention Erreur fréquente
Lire « mettre » comme « ajouter » : « mettre total à 4 » remplace la valeur, il n'ajoute rien.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un programme de calcul",
        "partie": _P[1],
        "enonce": r"On exécute le script de la figure et on répond $2{,}4$. Quel nombre le lutin dit-il ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9", "9,0"],
        "refusees": ["21", "18", "15"],
        "placeholder": "nombre dit",
        "explication": r"""1. **L'entrée** : la réponse $2{,}4$ est rangée dans le bloc réponse, puis dans n (figure).
2. **Les blocs dans l'ordre** : r $= 2{,}4 \times 5 = 12$, puis r $= 12 + 6 = 18$, puis r $= 18 / 2 = 9$.
3. **La sortie** : « dire r » affiche la dernière valeur de r, $9$.

::: resultat
Le lutin dit $9$.
:::

::: attention Erreur fréquente
Changer l'ordre des calculs, par exemple diviser $6$ par $2$ avant de l'ajouter ($15$) : on suit les blocs de haut en bas, avec la dernière valeur de r.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Deux conditions à la fois",
        "partie": _P[2],
        "enonce": r"Pour quelle réponse le lutin du script de la figure dit-il « agréable » ?",
        "figure": "a4_enonce",
        "choix": [r"$19$", r"$15$", r"$25$", r"$30$"],
        "bonne": 0,
        "explication": r"""1. **La condition composée** : « (t > 15) et (t < 25) » n'est vraie que si les deux conditions sont vraies (figure).
2. **Les autres réponses** : pour $15$, $15 > 15$ est faux ; pour $25$, $25 < 25$ est faux ; pour $30$, $30 < 25$ est faux : le lutin dit « à éviter ».
3. **Pour $19$** : $19 > 15$ et $19 < 25$ sont vraies, la branche « alors » est exécutée.

::: resultat
Le lutin dit « agréable » pour la réponse $19$.
:::

::: attention Erreur fréquente
Croire que $15$ ou $25$ conviennent : les signes $>$ et $<$ sont stricts, les valeurs frontières sont exclues.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Pair, impair, multiple de 6",
        "partie": _P[2],
        "enonce": r"On exécute plusieurs fois le script de la figure, en répondant chaque fois un entier différent. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Avec $12$, le lutin dit « multiple de 6 ».",
            r"Avec $21$, le lutin dit « multiple de 6 ».",
            r"Avec $8$, le lutin dit « pair ».",
            r"Avec $15$, le lutin dit « impair ».",
            r"Avec $30$, le lutin dit « pair ».",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le premier test** : « (n modulo 2) = 0 » est vrai quand n est pair ; sinon, le lutin dit « impair », ce qui arrive avec $21$ et avec $15$ (vrai pour $15$) (figure).
2. **Le second test**, seulement pour un n pair : « (n modulo 3) = 0 » ; $12$ et $30$ sont multiples de $3$, le lutin dit « multiple de 6 » (vrai pour $12$ ; faux pour $30$, avec lequel il ne dit pas « pair ») ; $8$ a pour reste $2$ dans la division par $3$, le lutin dit « pair » (vrai).
3. **Le cas de $21$** : $21$ est multiple de $3$ mais impair ; le second test n'est jamais atteint et le lutin dit « impair » (faux).

::: resultat
Vraies : avec $12$, « multiple de 6 » ; avec $8$, « pair » ; avec $15$, « impair ».
:::

::: attention Erreur fréquente
Tester la divisibilité par $3$ sans regarder la parité : le « si » intérieur n'est exécuté que lorsque le premier test est vrai.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : boucles et tracés
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une boucle de sept tours",
        "partie": _P[3],
        "enonce": r"Quel nombre le lutin du script de la figure dit-il ?",
        "figure": "b1_enonce",
        "choix": [r"$38$", r"$28$", r"$14$", r"$42$"],
        "bonne": 0,
        "explication": r"""1. **Avant la boucle** : m $= 10$ (figure).
2. **Dans la boucle** : « ajouter 4 à m » est exécuté $7$ fois, donc m $= 10 + 7 \times 4 = 38$.
3. **Après la boucle** : « dire m » est exécuté une seule fois, avec la dernière valeur de m.

::: resultat
Le lutin dit $38$.
:::

::: attention Erreur fréquente
Oublier la valeur de départ ($7 \times 4 = 28$) : m commence à $10$, pas à $0$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tourner dans le sens des aiguilles",
        "partie": _P[4],
        "enonce": r"Un lutin est orienté à $-90$. Il exécute « tourner ↻ de 90 degrés ». Affirmation : « Il regarde alors vers le bas. »",
        "reponse": False,
        "explication": r"""1. **L'orientation de départ** : à $-90$, le lutin regarde vers la gauche (figure).
2. **Le sens** : « tourner ↻ » fait tourner dans le sens des aiguilles d'une montre ; un quart de tour à partir de la gauche mène vers le haut.
3. **Le calcul** : $-90 + 90 = 0$, l'orientation « vers le haut » ; l'affirmation est fausse.

::: resultat
Faux : le lutin regarde vers le haut (orientation $0$).
:::

::: attention Erreur fréquente
Associer « sens des aiguilles d'une montre » à « vers le bas » : ce n'est vrai qu'en partant de la droite.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une boucle « jusqu'à »",
        "partie": _P[3],
        "enonce": r"Combien de fois le bloc « mettre v à v − 45 » du script de la figure est-il exécuté ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["5", "3"],
        "placeholder": "nombre de fois",
        "explication": r"""1. **Le test avant chaque tour** : la condition « v < 30 » est testée avant chaque passage ; la boucle s'arrête dès qu'elle est vraie (figure).
2. **Les valeurs** : v vaut $200$, puis $155$, $110$, $65$ et $20$ ; la condition est fausse pour les quatre premières valeurs, vraie pour $20$.
3. **Compter** : le bloc est exécuté $4$ fois, puis le lutin dit $20$.

::: resultat
Le bloc est exécuté $4$ fois.
:::

::: attention Erreur fréquente
Compter les valeurs de v ($5$) au lieu des passages dans la boucle : la valeur de départ, $200$, ne vient d'aucun passage.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Suivre le lutin",
        "partie": _P[4],
        "enonce": r"Le lutin exécute le script de la figure. Ranger dans l'ordre les points par lesquels il passe.",
        "figure": "b4_enonce",
        "etapes": [r"$(-50\ ;\ 40)$", r"$(30\ ;\ 40)$", r"$(30\ ;\ {-30})$", r"$(-30\ ;\ {-30})$"],
        "explication": r"""1. **Le départ** : « aller à x : −50 y : 40 » place le lutin en $(-50\ ;\ 40)$ ; ensuite, le stylo écrit (figure).
2. **Les déplacements** : « ajouter 80 à x » mène en $(30\ ;\ 40)$ ; « ajouter −70 à y » mène en $(30\ ;\ {-30})$.
3. **L'orientation** : « s'orienter à −90 » tourne le lutin vers la gauche ; « avancer de 60 pas » le mène en $(30 - 60\ ;\ {-30})$, soit $(-30\ ;\ {-30})$.

::: resultat
$(-50\ ;\ 40)$, puis $(30\ ;\ 40)$, puis $(30\ ;\ {-30})$, puis $(-30\ ;\ {-30})$.
:::

::: attention Erreur fréquente
Faire avancer le lutin vers la droite à la fin : l'orientation $-90$ le fait regarder vers la gauche.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un polygone régulier",
        "partie": _P[4],
        "enonce": r"Le lutin exécute le script de la figure. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"Le lutin trace un octogone régulier.",
            r"Le lutin tourne en tout de $360^\circ$.",
            r"Chaque angle intérieur de la figure mesure $45^\circ$.",
            r"La figure a un périmètre de $200$ pas.",
            r"À la fin, le lutin regarde vers le bas.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La figure** : $8$ côtés de $25$ pas et le même virage à chaque sommet, c'est un octogone régulier (vrai) ; son périmètre vaut $8 \times 25 = 200$ pas (vrai) (figure).
2. **Les virages** : $8 \times 45^\circ = 360^\circ$, un tour complet (vrai) ; le lutin finit donc avec son orientation de départ, $90$ : il regarde vers la droite, pas vers le bas (faux).
3. **Les angles** : $45^\circ$ est l'angle extérieur ; l'angle intérieur mesure $180^\circ - 45^\circ = 135^\circ$ (faux).

::: resultat
Vraies : un octogone régulier ; $360^\circ$ en tout ; un périmètre de $200$ pas.
:::

::: attention Erreur fréquente
Prendre l'angle dont tourne le lutin pour l'angle intérieur : le lutin tourne de l'angle extérieur, $\dfrac{360}{8} = 45^\circ$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : blocs personnalisés, messages, hasard
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un bloc à paramètre",
        "partie": _P[5],
        "enonce": r"Quelle figure l'appel « motif (60) » du script de la figure trace-t-il ?",
        "figure": "c1_enonce",
        "choix": [
            r"Un rectangle de $60$ pas sur $30$ pas.",
            r"Un carré de côté $60$ pas.",
            r"Un rectangle de $60$ pas sur $120$ pas.",
            r"Un carré de côté $30$ pas.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le paramètre** : l'appel « motif (60) » exécute la définition avec a $= 60$ (figure).
2. **Un tour de boucle** : avancer de a, soit $60$ pas, quart de tour, avancer de a / 2, soit $30$ pas, quart de tour.
3. **Deux tours** : $60$, $30$, $60$, $30$ pas avec quatre quarts de tour, la figure se referme.

::: resultat
Un rectangle de $60$ pas sur $30$ pas.
:::

::: attention Erreur fréquente
Lire « a / 2 » comme « a $\ast$ 2 » ($120$ pas) ou oublier la division : la largeur vaut la moitié de a.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un message pour plusieurs lutins",
        "partie": _P[6],
        "enonce": r"Le projet de la figure compte trois lutins. Affirmation : « Quand on clique sur le drapeau vert, le message « go » déclenche à la fois le script du Robot et celui de la Fusée. »",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **L'envoi** : au clic sur le drapeau vert, le Chef exécute « envoyer à tous go » (figure).
2. **La réception** : « envoyer à tous » déclenche tous les scripts « quand je reçois go », de tous les lutins : celui du Robot et celui de la Fusée.
3. **Le résultat** : le Robot dit « Je pars ! » et la Fusée dit « Décollage ! » ; l'affirmation est vraie.

::: resultat
Vrai : le message déclenche les deux scripts.
:::

::: attention Erreur fréquente
Croire qu'un message ne va qu'à un seul lutin : « envoyer à tous » s'adresse à tous les lutins du projet.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une spirale",
        "partie": _P[5],
        "enonce": r"Quelle longueur totale, en pas, le lutin du script de la figure trace-t-il ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["100"],
        "acceptees": ["100"],
        "refusees": ["40", "160", "150"],
        "unite": "pas",
        "placeholder": "longueur en pas",
        "explication": r"""1. **Le paramètre change à chaque appel** : « étape (d) » reçoit la valeur de d au moment de l'appel, puis « ajouter 10 à d » l'augmente (figure).
2. **Les quatre appels** : étape ($10$), étape ($20$), étape ($30$), étape ($40$), soit quatre traits de $10$, $20$, $30$ et $40$ pas.
3. **Le total** : $10 + 20 + 30 + 40 = 100$ pas.

::: resultat
Le lutin trace $100$ pas en tout.
:::

::: attention Erreur fréquente
Croire que chaque trait mesure $10$ pas ($40$ en tout) : d augmente de $10$ après chaque appel.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Messages et hasard",
        "partie": _P[6],
        "enonce": r"Associer chaque bloc Scratch à ce qu'il fait.",
        "gauche": [
            r"« envoyer à tous bonus »",
            r"« envoyer à tous bonus et attendre »",
            r"« quand je reçois bonus »",
            r"« nombre aléatoire entre 1 et 6 »",
        ],
        "droite": [
            r"déclenche les scripts qui reçoivent « bonus », puis continue aussitôt",
            r"déclenche ces scripts et attend qu'ils soient terminés",
            r"démarre un script à l'arrivée du message « bonus »",
            r"simule le lancer d'un dé équilibré",
        ],
        "explication": r"""1. **Sans « et attendre »** : le message part et le script qui l'envoie continue tout de suite, pendant que les scripts « quand je reçois bonus » s'exécutent (figure).
2. **Avec « et attendre »** : le script qui envoie le message attend la fin de ces scripts avant de passer au bloc suivant.
3. **Les deux autres blocs** : « quand je reçois bonus » est un chapeau, déclenché par le message ; « nombre aléatoire entre 1 et 6 » donne au hasard l'un des entiers de $1$ à $6$, comme un dé.

::: resultat
Envoyer : continue aussitôt ; envoyer et attendre : attend la fin des scripts ; quand je reçois : démarre à l'arrivée du message ; nombre aléatoire entre 1 et 6 : un dé.
:::

::: attention Erreur fréquente
Envoyer le message sans « et attendre », puis lire une variable que les autres scripts n'ont pas fini de modifier.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Simuler un tirage",
        "partie": _P[6],
        "enonce": r"Une urne contient $5$ boules numérotées de $1$ à $5$ ; on gagne si l'on tire la boule $1$ ou la boule $2$. Le script de la figure simule $500$ tirages. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"La probabilité de gagner est $0{,}4$.",
            r"Le lutin dit exactement $0{,}4$ à chaque exécution.",
            r"Le lutin dit une fréquence, en général proche de $0{,}4$.",
            r"On pourrait placer « mettre gains à 0 » dans la boucle.",
            r"Avec la condition « p < 2 », le script simulerait une probabilité de $0{,}2$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La probabilité** : $2$ boules gagnantes sur $5$, qui ont toutes la même chance : $\dfrac{2}{5} = 0{,}4$ (vrai) ; « p < 3 » correspond aux boules $1$ et $2$ (figure).
2. **La simulation** : le lutin dit gains / 500, la fréquence des gains sur $500$ tirages ; elle change d'une exécution à l'autre et reste en général proche de $0{,}4$ (vrai), sans valoir exactement $0{,}4$ à chaque fois (faux).
3. **Le compteur** : il est mis à $0$ une seule fois, avant la boucle ; dans la boucle, il serait remis à $0$ à chaque tirage (faux). Avec « p < 2 », seule la boule $1$ gagne : $\dfrac{1}{5} = 0{,}2$ (vrai).

::: resultat
Vraies : la probabilité vaut $0{,}4$ ; le lutin dit une fréquence proche de $0{,}4$ ; avec « p < 2 », on simule une probabilité de $0{,}2$.
:::

::: attention Erreur fréquente
Confondre fréquence et probabilité : la fréquence observée varie d'une simulation à l'autre ; seule la probabilité vaut exactement $0{,}4$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Scripts, variables et conditions",
        "intro": "Reconnaître la forme des blocs, suivre les variables, exécuter un test « si … alors … sinon ».",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Boucles et tracés",
        "intro": "Compter les tours d'une boucle, suivre la position et l'orientation du lutin, tracer un polygone.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Blocs personnalisés, messages et hasard",
        "intro": "Appeler un bloc avec un paramètre, déclencher des scripts par un message, simuler un tirage.",
        "duree": 8,
        "parties": _P[5:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
