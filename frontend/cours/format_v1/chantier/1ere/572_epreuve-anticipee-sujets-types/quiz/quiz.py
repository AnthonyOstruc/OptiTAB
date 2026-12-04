# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Épreuve anticipée : sujets types » (mathématiques Première, notion 572).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (arbre : outils/quiz_arbres.py). Vérifications : verif_quiz.py (fractions exactes, sympy).
Parties = sections I à VIII du cours (cours_574.txt). Tout se fait sans calculatrice, comme à l'épreuve.
Données différentes du cours (plan 25/5/80/10 min, 0,96², √48, 0,5u + 30, −x² + 6x − 5, x³ − 3x, (2x − 1)e^(−x),
cos 3π/4, carré de côté 3, bus 40 %/15 %/5 %, x² − 6x + 8), des trois sujets types (5/6 − 3/4, 45 € après −25 %,
x² = 3x, 80 → 92 €, (3x − 2)², x² − 4 < 0, cos 2π/3, bus 60 %/10 %/5 %, adhérents 0,8u + 100, −x² + 8x − 12,
(x + 1)e^(−x), carré de côté 4, 1,05², 35 % de 60) et de la fiche :
20 points (6 + 12 + 2) ; calculatrice interdite ; Léa 30/5/15 min → 70 min ; plan en 5 étapes ; 0,375 = 3/8,
÷ 0,8 = × 1,25, √18, 1,02², 2/5 ; x² − 36 < 0 ; 18/45 → 6/15 ; loyer 500 → 520 € ; consignes ; conclusions rédigées
(C décroissante, Δ = 9 pour x² − 7x + 10, P_F(T) = 0,55) ; 0,6u + 20 ; tangente à x² − 4x + 1 en 3 ; cos 5π/6 ;
copie modèle pour x² − 10x + 21 sur [0 ; 8] ; pièges (+10 % deux fois, P_V(R), √2 ≈ 1,4 trop tôt) ;
épreuve : vélos en libre-service.
"""

_CHAPITRE = {
    "notion": 572,
    "titre": "Épreuve anticipée : sujets types",
    "parties": [
        "L’épreuve en bref",
        "Organiser ses deux heures",
        "Calculer sans calculatrice",
        "Réussir les questions à réponses courtes",
        "Lire le sujet et rédiger",
        "Les questions types et leurs méthodes",
        "Un exemple de rédaction",
        "Erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le format, le temps, le calcul
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le barème",
        "partie": _P[0],
        "enonce": r"À l'épreuve anticipée de mathématiques, la première partie (questions à réponses courtes) est notée sur :",
        "choix": [r"$6$ points", r"$14$ points", r"$2$ points", r"$12$ points"],
        "bonne": 0,
        "explication": r"""1. **Le barème sur $20$** : première partie sur $6$ points ; seconde partie sur $14$ points (figure).
2. **Dans la seconde partie** : $12$ points pour les exercices rédigés et $2$ points pour la maîtrise de la langue, soit $12 + 2 = 14$.
3. **Contrôle** : $6 + 14 = 20$ points.

::: resultat
La première partie est notée sur $6$ points.
:::

::: attention Erreur fréquente
Négliger la première partie parce qu'elle est « facile » : $6$ points sur $20$, c'est près d'un tiers de la note, en environ $25$ minutes.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La calculatrice",
        "partie": _P[0],
        "enonce": r"La calculatrice est autorisée pendant la seconde partie de l'épreuve, celle des exercices rédigés.",
        "reponse": False,
        "explication": r"""1. **La règle** : la calculatrice est **interdite pendant toute l'épreuve**, les $2$ heures (figure).
2. **Ce que fournit le sujet** : quand un calcul est délicat, une « aide au calcul » donne la valeur utile (par exemple $\sqrt{3} \approx 1{,}732$).
3. **Conséquence** : on s'entraîne aux calculs à la main et on garde les valeurs exactes jusqu'au bout.

::: resultat
Faux : la calculatrice est interdite pendant toute l'épreuve, première et seconde parties.
:::

::: attention Erreur fréquente
Réviser les exercices avec la calculatrice : le jour de l'épreuve, on bute sur des calculs simples ; il faut s'entraîner sans elle.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le temps des exercices",
        "partie": _P[1],
        "enonce": r"Léa prévoit $30$ minutes pour la première partie, $5$ minutes pour lire les exercices et $15$ minutes de relecture. Combien de minutes lui reste-t-il pour rédiger les exercices ?",
        "nature": "nombre",
        "reponses": ["70"],
        "placeholder": "une durée",
        "unite": "min",
        "acceptees": ["70", "120-50"],
        "refusees": ["80", "50", "90", "10"],
        "explication": r"""1. **Durée totale** : $2$ heures, soit $2 \times 60 = 120$ minutes.
2. **Temps déjà prévu** : $30 + 5 + 15 = 50$ minutes.
3. **Temps restant** : $120 - 50 = 70$ minutes pour les exercices (figure).

::: resultat
Il reste $70$ minutes à Léa pour rédiger les exercices.
:::

::: attention Erreur fréquente
Compter $100$ minutes pour $2$ heures : une heure fait $60$ minutes, donc $2$ heures font $120$ minutes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le plan de travail",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre le plan de travail conseillé pour les deux heures de l'épreuve.",
        "etapes": [
            r"Traiter la première partie dans l'ordre, en sautant les questions qui bloquent",
            r"Revenir aux questions sautées de la première partie",
            r"Lire tous les exercices de la seconde partie",
            r"Commencer par l'exercice que l'on maîtrise le mieux",
            r"Relire : calculs, orthographe, une réponse à chaque question",
        ],
        "explication": r"""1. **Première partie** : on avance dans l'ordre et on saute ce qui bloque, pour ne pas perdre de temps ; on y revient à la fin de la partie.
2. **Lecture** : environ $5$ minutes pour lire **tous** les exercices et choisir par lequel commencer.
3. **Exercices** : on commence par le mieux maîtrisé, on rédige au fil de l'eau.
4. **Relecture** : les dernières minutes servent à vérifier les calculs, l'orthographe et qu'aucune question n'est restée sans réponse (figure).

::: resultat
Partie 1 dans l'ordre, retour aux questions sautées, lecture de tous les exercices, exercice le mieux maîtrisé d'abord, relecture.
:::

::: attention Erreur fréquente
Commencer le premier exercice sans avoir lu les autres : on peut s'enliser sur le plus difficile et manquer de temps pour celui que l'on maîtrisait.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculer sans calculatrice",
        "partie": _P[2],
        "enonce": r"Cocher les égalités ou affirmations justes.",
        "choix": [
            r"$0{,}375 = \dfrac{3}{8}$",
            r"Diviser par $0{,}8$ revient à multiplier par $1{,}25$",
            r"$\sqrt{18} = 9\sqrt{2}$",
            r"$1{,}02^2 = 1{,}0404$",
            r"$\dfrac{2}{5} = 0{,}25$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Fraction** : $\dfrac{3}{8} = \dfrac{375}{1\,000} = 0{,}375$ : juste.
2. **Diviser par $0{,}8$** : $0{,}8 = \dfrac{4}{5}$, donc diviser par $\dfrac{4}{5}$, c'est multiplier par $\dfrac{5}{4} = 1{,}25$ : juste.
3. **Racine** : $\sqrt{18} = \sqrt{9 \times 2} = 3\sqrt{2}$, et non $9\sqrt{2}$ : faux.
4. **Identité remarquable** : $1{,}02^2 = (1 + 0{,}02)^2 = 1 + 0{,}04 + 0{,}0004 = 1{,}0404$ : juste (figure).
5. **Décimal** : $\dfrac{2}{5} = \dfrac{4}{10} = 0{,}4$, et non $0{,}25$ : faux.

::: resultat
Justes : $0{,}375 = \frac{3}{8}$ ; diviser par $0{,}8$, c'est multiplier par $1{,}25$ ; $1{,}02^2 = 1{,}0404$.
:::

::: attention Erreur fréquente
Sortir le nombre de la racine sans prendre sa racine : $\sqrt{9 \times 2} = \sqrt{9} \times \sqrt{2} = 3\sqrt{2}$, pas $9\sqrt{2}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : réponses courtes et rédaction
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Bornes incluses ou exclues",
        "partie": _P[3],
        "enonce": r"Question à réponse courte : « Donner l'ensemble des solutions de l'inéquation $x^2 - 36 \lt 0$. » Quelle réponse rapporte le point ?",
        "choix": [r"${]-6\,;6[}$", r"$[-6\,;6]$", r"$x = -6$ ou $x = 6$", r"${]-\infty\,;-6[} \cup {]6\,;+\infty[}$"],
        "bonne": 0,
        "explication": r"""1. **Factoriser** : $x^2 - 36 = (x - 6)(x + 6)$, qui s'annule en $-6$ et en $6$.
2. **Signe** : le coefficient de $x^2$ est positif ; $x^2 - 36$ est négatif **entre** les racines (figure).
3. **Bornes** : l'inégalité est **stricte** ($\lt 0$) ; en $-6$ et en $6$, $x^2 - 36 = 0$, qui n'est pas strictement négatif : les bornes sont exclues.

::: resultat
L'ensemble des solutions est ${]-6\,;6[}$.
:::

::: attention Erreur fréquente
Écrire $[-6\,;6]$ : les bornes donnent $0$, et $0 \lt 0$ est faux ; une inégalité stricte exclut les bornes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La forme demandée",
        "partie": _P[3],
        "enonce": r"On demande d'écrire $\dfrac{18}{45}$ sous forme de fraction irréductible. La réponse $\dfrac{6}{15}$ rapporte le point.",
        "reponse": False,
        "explication": r"""1. **La valeur** : $\dfrac{18}{45} = \dfrac{6}{15}$ (on divise par $3$) : l'égalité est juste.
2. **La forme** : $6$ et $15$ sont encore divisibles par $3$ ; $\dfrac{6}{15} = \dfrac{2}{5}$, et $2$ et $5$ n'ont plus de diviseur commun (figure).
3. **Le barème** : une réponse juste mais pas sous la forme demandée peut ne rapporter aucun point.

::: resultat
Faux : la fraction irréductible est $\dfrac{2}{5}$ ; $\dfrac{6}{15}$ n'est pas simplifiée jusqu'au bout.
:::

::: attention Erreur fréquente
S'arrêter à la première simplification : on divise directement par le plus grand diviseur commun, ici $9$ : $\dfrac{18 \div 9}{45 \div 9} = \dfrac{2}{5}$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un taux en pourcentage",
        "partie": _P[3],
        "enonce": r"Un loyer passe de $500$ € à $520$ €. Donner son taux d'évolution, en pourcentage.",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "un pourcentage",
        "unite": "%",
        "acceptees": ["4", "20/500*100"],
        "refusees": ["20", "0,04", "104", "1,04"],
        "explication": r"""1. **Variation** : $520 - 500 = 20$ €.
2. **Taux** : on divise par la valeur de **départ** : $\dfrac{20}{500} = \dfrac{4}{100} = 0{,}04$ (figure).
3. **Forme demandée** : un pourcentage : $0{,}04 = 4\,\%$.

::: resultat
Le loyer augmente de $4\,\%$.
:::

::: attention Erreur fréquente
Répondre $0{,}04$ ou $20$ : $0{,}04$ n'est pas écrit en pourcentage et $20$ € est la variation, pas le taux.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les mots de la consigne",
        "partie": _P[4],
        "enonce": r"Associer chaque consigne à ce qui est attendu.",
        "gauche": [r"Montrer que", r"En déduire", r"Conjecturer", r"Interpréter"],
        "droite": [r"un raisonnement complet", r"utiliser la question précédente", r"une observation, sans preuve", r"une phrase en contexte, avec l'unité"],
        "explication": r"""1. **Montrer que** : le résultat est donné ; on attend un raisonnement complet qui y conduit.
2. **En déduire** : on réutilise le résultat de la question précédente, même si on l'a admis (figure).
3. **Conjecturer** : on observe (tableau, graphique, premiers termes) et on énonce ce qui semble vrai, sans preuve.
4. **Interpréter** : on traduit un nombre en une phrase dans le contexte, avec l'unité.

::: resultat
Montrer que : un raisonnement complet ; en déduire : utiliser la question précédente ; conjecturer : une observation sans preuve ; interpréter : une phrase en contexte avec l'unité.
:::

::: attention Erreur fréquente
Recopier le résultat d'un « montrer que » sans démonstration : il est donné dans l'énoncé, le recopier ne rapporte rien.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une rédaction qui rapporte",
        "partie": _P[4],
        "enonce": r"Cocher les phrases correctement rédigées.",
        "choix": [
            r"« Pour tout $x$ de $[0\,;4]$, $C'(x) \lt 0$, donc la fonction $C$ est décroissante sur $[0\,;4]$. »",
            r"« La courbe augmente sur $[0\,;4]$. »",
            r"« $\Delta = (-7)^2 - 4 \times 1 \times 10 = 9 \gt 0$, donc l'équation $x^2 - 7x + 10 = 0$ a deux solutions. »",
            r"« $x^2 - 7x + 10 = 0 = \Delta = 9$ »",
            r"« $P_F(T) = 0{,}55$ : $55\,\%$ des filles font du théâtre. »",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Propriété citée, conclusion** : « $C'(x) \lt 0$, donc $C$ est décroissante » : juste.
2. **Vocabulaire** : c'est la **fonction** qui est croissante ; « la courbe augmente » n'est pas du vocabulaire mathématique : faux.
3. **Calcul puis conclusion** : $\Delta = 49 - 40 = 9 \gt 0$ : deux solutions ; phrase juste (figure).
4. **Le signe $=$** : il relie des expressions égales, jamais deux idées ; $x^2 - 7x + 10$ n'est pas égal à $\Delta$ : faux.
5. **Interprétation** : $P_F(T)$ est la probabilité de $T$ **sachant** $F$ : $55\,\%$ des filles font du théâtre : juste.

::: resultat
Bien rédigées : la phrase sur $C$, celle sur $\Delta$ et l'interprétation de $P_F(T)$.
:::

::: attention Erreur fréquente
Enchaîner des « $=$ » entre des objets différents : on écrit une phrase (« donc », « or », « ainsi ») pour passer d'une idée à l'autre.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : questions types, copie modèle, pièges
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Suite arithmético-géométrique",
        "partie": _P[5],
        "enonce": r"On considère la suite définie par $u_0 = 10$ et $u_{n+1} = 0{,}6u_n + 20$. Le nombre $\ell$ tel que $\ell = 0{,}6\ell + 20$ vaut :",
        "choix": [r"$50$", r"$20$", r"$12{,}5$", r"$32$"],
        "bonne": 0,
        "explication": r"""1. **Équation** : $\ell = 0{,}6\ell + 20 \iff \ell - 0{,}6\ell = 20 \iff 0{,}4\ell = 20$.
2. **Résolution** : $\ell = \dfrac{20}{0{,}4} = \dfrac{200}{4} = 50$ ; contrôle : $0{,}6 \times 50 + 20 = 30 + 20 = 50$.
3. **Usage** : $v_n = u_n - 50$ est géométrique de raison $0{,}6$ ; les termes se rapprochent de $50$ (figure : $10$ ; $26$ ; $35{,}6$…).

::: resultat
$\ell = 50$.
:::

::: attention Erreur fréquente
Diviser par $0{,}6$ ou par $1{,}6$ : on regroupe les $\ell$ d'un côté, $\ell - 0{,}6\ell = 0{,}4\ell$, puis on divise par $0{,}4$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation d'une tangente",
        "partie": _P[5],
        "enonce": r"$f(x) = x^2 - 4x + 1$. La tangente à la courbe de $f$ au point d'abscisse $3$ a pour équation réduite $y = mx + p$. Donner $p$.",
        "nature": "nombre",
        "reponses": ["-8"],
        "placeholder": "un nombre",
        "acceptees": ["-8", "2*(-3)-2"],
        "refusees": ["-2", "2", "8", "-4"],
        "explication": r"""1. **Image** : $f(3) = 9 - 12 + 1 = -2$.
2. **Nombre dérivé** : $f'(x) = 2x - 4$, donc $f'(3) = 2$.
3. **Formule** : $y = f'(3)(x - 3) + f(3) = 2(x - 3) - 2 = 2x - 8$ (figure).

::: resultat
La tangente a pour équation $y = 2x - 8$ : $p = -8$.
:::

::: attention Erreur fréquente
Répondre $p = f(3) = -2$ : $f(3)$ est l'ordonnée du point de contact, pas l'ordonnée à l'origine ; il faut développer $2(x - 3) - 2$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Valeur remarquable",
        "partie": _P[5],
        "enonce": r"$\cos\dfrac{5\pi}{6} = \dfrac{\sqrt{3}}{2}$.",
        "reponse": False,
        "explication": r"""1. **Angle associé** : $\dfrac{5\pi}{6} = \pi - \dfrac{\pi}{6}$, et $\cos(\pi - x) = -\cos x$.
2. **Valeur** : $\cos\dfrac{5\pi}{6} = -\cos\dfrac{\pi}{6} = -\dfrac{\sqrt{3}}{2}$.
3. **Contrôle sur le cercle** : le point associé à $\dfrac{5\pi}{6}$ est à gauche de l'axe des ordonnées, son abscisse est négative (figure).

::: resultat
Faux : $\cos\dfrac{5\pi}{6} = -\dfrac{\sqrt{3}}{2}$.
:::

::: attention Erreur fréquente
Oublier le signe : on place le point sur le cercle avant de répondre ; à gauche de l'axe des ordonnées, le cosinus est négatif.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Une copie modèle",
        "partie": _P[6],
        "enonce": r"Énoncé : « $k(x) = x^2 - 10x + 21$ sur $[0\,;8]$. Étudier le signe de $k(x)$, puis les variations de $k$. » Remettre la copie dans l'ordre.",
        "etapes": [
            r"Trouver deux racines : $k(3) = 0$ et $k(7) = 0$",
            r"Factoriser : $k(x) = (x - 3)(x - 7)$",
            r"Signe : $k(x) \lt 0$ sur ${]3\,;7[}$, $k(x) \ge 0$ sur $[0\,;3]$ et sur $[7\,;8]$",
            r"Dériver : $k'(x) = 2x - 10$, qui s'annule en $5$",
            r"Conclure : $k$ décroît sur $[0\,;5]$, croît sur $[5\,;8]$ ; minimum $k(5) = -4$",
        ],
        "explication": r"""1. **Racines** : $k(3) = 9 - 30 + 21 = 0$ et $k(7) = 49 - 70 + 21 = 0$, d'où $k(x) = (x - 3)(x - 7)$.
2. **Signe** : coefficient de $x^2$ positif : $k(x)$ est négatif entre les racines, positif à l'extérieur (figure).
3. **Variations** : $k'(x) = 2x - 10$ est négatif sur $[0\,;5]$ et positif sur $[5\,;8]$.
4. **Conclusion** : minimum $k(5) = 25 - 50 + 21 = -4$.

::: resultat
Racines, factorisation, signe, dérivée, puis conclusion sur les variations avec le minimum $k(5) = -4$.
:::

::: attention Erreur fréquente
Confondre le signe de $k(x)$ et celui de $k'(x)$ : le signe de $k(x)$ vient de la factorisation, les variations viennent du signe de $k'(x)$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les pièges qui coûtent",
        "partie": _P[7],
        "enonce": r"Cocher les réponses qui font perdre des points.",
        "choix": [
            r"« Deux hausses successives de $10\,\%$ : hausse globale de $20\,\%$. »",
            r"« Un élève est en retard ($R$) ; la probabilité qu'il soit venu à vélo ($V$) se note $P_V(R)$. »",
            r"Remplacer $\sqrt{2}$ par $1{,}4$ dès la première question, puis réutiliser cette valeur",
            r"« $\dfrac{14}{21}$ sous forme irréductible : $\dfrac{2}{3}$. »",
            r"« Le coût est minimal pour $350$ pièces ; il vaut alors $1\,200$ €. »",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Évolutions** : $1{,}1 \times 1{,}1 = 1{,}21$ : la hausse globale est de $21\,\%$, pas $20\,\%$ : fait perdre des points.
2. **Probabilité conditionnelle** : l'événement **connu** (le retard) se met en indice : c'est $P_R(V)$, pas $P_V(R)$ : fait perdre des points (figure).
3. **Valeur approchée trop tôt** : on garde $\sqrt{2}$ jusqu'au bout ; l'arrondi n'intervient qu'à la fin : fait perdre des points.
4. **Fraction** : $\dfrac{14}{21} = \dfrac{2 \times 7}{3 \times 7} = \dfrac{2}{3}$, irréductible : réponse juste.
5. **Conclusion en contexte** : une phrase, avec les unités : réponse juste.

::: resultat
Font perdre des points : additionner les deux hausses, écrire $P_V(R)$ au lieu de $P_R(V)$, arrondir $\sqrt{2}$ trop tôt.
:::

::: attention Erreur fréquente
Se croire à l'abri parce que la méthode est connue : ces erreurs sont des réflexes ; on les note pendant les révisions et on les relit la veille.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_572", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le format, le temps, le calcul",
        "intro": "Le barème, la calculatrice interdite, le temps des exercices, le plan de travail, calculer à la main.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Réponses courtes et rédaction",
        "intro": "Bornes d'un intervalle, fraction irréductible, taux en pourcentage, mots de la consigne, phrases bien rédigées.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Questions types, copie modèle et pièges",
        "intro": "Suite, tangente, valeur remarquable, une copie modèle à remettre en ordre, les erreurs qui coûtent des points.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
