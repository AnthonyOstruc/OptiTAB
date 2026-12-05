# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Algorithmique et programmation » (3e, notion 248).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La guirlande d'étoiles d'Inès : bloc personnalisé « étoile (c) » (stylo baissé, 5 fois « avancer de c ; tourner ↻ de 144 »,
stylo relevé) ; script principal : demander n, plafonner n à 5, x part de -200, n tours de « aller à x : x y : 0 ;
étoile (40) ; ajouter 80 à x ». Les sept parties du cours (deux questions pour le tracé).
Vérifications : verif_quiz.py (les scripts de figures/figures.py sont exécutés).
"""
PARTIES = [
    "Algorithme, programme et script",
    "Variables, entrées et sorties",
    "Instructions conditionnelles",
    "Les boucles",
    "Déplacer le lutin et tracer",
    "Blocs personnalisés",
    "Événements, messages et hasard",
]
_SCR, _VAR, _SI, _BOU, _LUT, _PERSO, _EVT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la guirlande d'étoiles",
    "intro": "Une épreuve en 8 questions : événement, variables, test, boucle, tracé, bloc personnalisé et hasard.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour une carte de vœux, Inès programme un lutin qui dessine une guirlande d'étoiles. Le script principal utilise le bloc personnalisé « étoile », dont la définition est écrite sous lui (figure).

Le lutin ne trace que lorsque le stylo est en position d'écriture.""",
    "contexte_figure": "x_etoiles",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le départ du script",
            "partie": _SCR,
            "enonce": r"Qu'est-ce qui déclenche le script principal d'Inès ?",
            "choix": [
                r"Un clic sur le drapeau vert.",
                r"L'appel « étoile (40) ».",
                r"La réponse tapée par Inès.",
                r"Le bloc « définir étoile ».",
            ],
            "bonne": 0,
            "explication": r"""1. **Le bloc chapeau** : un script commence par un bloc chapeau, l'événement qui le déclenche ; celui du script principal est « quand le drapeau est cliqué » (figure).
2. **Le bloc « définir étoile »** n'est pas un événement : ses blocs ne s'exécutent qu'à chaque appel « étoile (40) », depuis la boucle du script principal.
3. **La réponse d'Inès** arrive pendant le script, au bloc « demander » : à ce moment-là, le script a déjà démarré.

::: resultat
Le script principal démarre au clic sur le drapeau vert.
:::

::: attention Erreur fréquente
Croire que le bloc « définir » est un script qui démarre seul : il ne s'exécute que lorsqu'on appelle le bloc.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La variable x",
            "partie": _VAR,
            "enonce": r"Inès répond $3$. Affirmation : « À la fin du premier tour de la boucle « répéter n fois », la variable x vaut $-120$. »",
            "reponse": True,
            "explication": r"""1. **Avant la boucle** : « mettre x à −200 » donne x $= -200$ (figure).
2. **Le premier tour** : le lutin va en $(-200\ ;\ 0)$, trace une étoile, puis « ajouter 80 à x » donne x $= -200 + 80 = -120$.
3. **Conclure** : à la fin du premier tour, x vaut $-120$ ; l'affirmation est vraie.

::: resultat
Vrai : x vaut $-120$ à la fin du premier tour.
:::

::: attention Erreur fréquente
Confondre « ajouter 80 à x » et « mettre x à 80 » : « ajouter » augmente la valeur, il ne la remplace pas.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une réponse trop grande",
            "partie": _SI,
            "enonce": r"Inès répond $8$. Combien d'étoiles le lutin dessine-t-il ?",
            "nature": "nombre",
            "reponses": ["5"],
            "acceptees": ["5"],
            "refusees": ["8"],
            "placeholder": "nombre d'étoiles",
            "explication": r"""1. **Le test** : « si n > 5 alors mettre n à 5 » ; avec n $= 8$, la condition $8 > 5$ est vraie (figure).
2. **La branche exécutée** : « mettre n à 5 » remplace $8$ par $5$.
3. **La boucle** : « répéter n fois » fait donc $5$ tours, une étoile par tour.

::: resultat
Le lutin dessine $5$ étoiles.
:::

::: attention Erreur fréquente
Oublier le test et répondre $8$ : le bloc « si » limite le nombre d'étoiles à $5$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La valeur finale de x",
            "partie": _BOU,
            "enonce": r"Inès répond $4$. Quelle est la valeur de la variable x à la fin du script ?",
            "nature": "nombre",
            "reponses": ["120"],
            "acceptees": ["120"],
            "refusees": ["40", "320", "-120"],
            "placeholder": "valeur de x",
            "explication": r"""1. **Le nombre de tours** : $4 > 5$ est faux, n reste $4$ et la boucle fait $4$ tours (figure).
2. **Chaque tour** ajoute $80$ à x, qui part de $-200$ : x prend les valeurs $-120$, $-40$, $40$, puis $120$.
3. **Le calcul direct** : $-200 + 4 \times 80 = 120$.

::: resultat
À la fin du script, x vaut $120$.
:::

::: attention Erreur fréquente
Compter un tour de moins ($40$) : « ajouter 80 à x » est exécuté à chacun des $4$ tours, y compris le dernier.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les virages d'une étoile",
            "partie": _LUT,
            "enonce": r"Pendant le tracé d'une étoile, de combien de degrés le lutin tourne-t-il en tout ?",
            "choix": [r"$720^\circ$", r"$360^\circ$", r"$144^\circ$", r"$540^\circ$"],
            "bonne": 0,
            "explication": r"""1. **Les virages** : la boucle du bloc « étoile » fait $5$ tours ; à chaque tour, le lutin tourne de $144^\circ$ dans le sens des aiguilles d'une montre (figure).
2. **Le total** : $5 \times 144^\circ = 720^\circ$.
3. **Le sens** : $720^\circ = 2 \times 360^\circ$, deux tours complets : le lutin revient à son point de départ avec sa première orientation.

::: resultat
Le lutin tourne de $720^\circ$ en tout.
:::

::: attention Erreur fréquente
Répondre $360^\circ$ comme pour un polygone : pour cette étoile à cinq branches, le lutin fait deux tours complets.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une guirlande de trois étoiles",
            "partie": _LUT,
            "enonce": r"Inès répond $3$. Cocher les affirmations vraies.",
            "choix": [
                r"Les points de départ des trois étoiles ont tous pour ordonnée $0$.",
                r"Deux étoiles voisines se touchent.",
                r"La troisième étoile part du point $(-40\ ;\ 0)$.",
                r"Le lutin trace un trait entre deux étoiles.",
                r"Après chaque étoile, le lutin regarde de nouveau vers la droite.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Les départs** : « aller à x : x y : 0 » avec x $= -200$, puis $-120$, puis $-40$ ; l'ordonnée vaut $0$ à chaque fois (vrai) et la troisième étoile part de $(-40\ ;\ 0)$ (vrai) (figure).
2. **Les écarts** : une étoile mesure $40$ pas de large, de son départ au bout de son premier trait, et deux départs sont espacés de $80$ pas : il reste $40$ pas entre deux étoiles, qui ne se touchent pas (faux) ; le stylo est relevé à la fin du bloc « étoile », donc aucun trait entre deux étoiles (faux).
3. **L'orientation** : chaque étoile fait tourner le lutin de $720^\circ$, deux tours complets ; il regarde de nouveau vers la droite (vrai).

::: resultat
Vraies : les départs ont pour ordonnée $0$ ; la troisième étoile part de $(-40\ ;\ 0)$ ; après chaque étoile, le lutin regarde de nouveau vers la droite.
:::

::: attention Erreur fréquente
Croire que le lutin trace en allant d'une étoile à la suivante : « relever le stylo », à la fin du bloc, l'en empêche.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Des étoiles qui se touchent",
            "partie": _PERSO,
            "enonce": r"Inès veut que deux étoiles voisines se touchent exactement, pointe contre pointe. Elle ne change que le nombre écrit dans l'appel « étoile (40) ». Quel nombre doit-elle écrire ?",
            "nature": "nombre",
            "reponses": ["80"],
            "acceptees": ["80"],
            "refusees": ["40", "120", "160"],
            "placeholder": "paramètre de l'appel",
            "explication": r"""1. **La largeur d'une étoile** : la pointe de gauche est le départ, la pointe de droite est au bout du premier trait ; la largeur de l'étoile vaut donc le paramètre c (figure).
2. **L'écart des départs** : « ajouter 80 à x » espace deux départs de $80$ pas, quel que soit c.
3. **Se toucher** : la pointe de droite d'une étoile doit tomber sur le départ de la suivante, donc c $= 80$ : l'appel devient « étoile (80) ».

::: resultat
Inès écrit « étoile (80) ».
:::

::: attention Erreur fréquente
Répondre $40$, l'écart actuel entre deux étoiles : c'est la largeur de l'étoile, égale à c, qui doit atteindre $80$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un nombre d'étoiles au hasard",
            "partie": _EVT,
            "enonce": r"Inès remplace les blocs « demander … » et « mettre n à réponse » par « mettre n à nombre aléatoire entre 1 et 8 ». Quelle est la probabilité que le lutin dessine exactement $5$ étoiles ?",
            "choix": [r"$0{,}5$", r"$0{,}125$", r"$0{,}625$", r"$0{,}375$"],
            "bonne": 0,
            "explication": r"""1. **Les tirages** : « nombre aléatoire entre 1 et 8 » donne l'un des $8$ entiers de $1$ à $8$, chacun avec la même probabilité $\dfrac{1}{8}$ (figure).
2. **Les cas favorables** : n $= 5$ donne $5$ étoiles ; n $= 6$, $7$ ou $8$ est ramené à $5$ par le test « si n > 5 » : $4$ cas sur $8$.
3. **Le calcul** : $\dfrac{4}{8} = 0{,}5$.

::: resultat
La probabilité est $0{,}5$.
:::

::: attention Erreur fréquente
Ne compter que le tirage $5$ ($0{,}125$) : le test « si n > 5 » ramène aussi $6$, $7$ et $8$ à $5$ étoiles.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
