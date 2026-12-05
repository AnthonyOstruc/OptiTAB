# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Sujets type bac » (Terminale, notion 369) : la méthode de l'épreuve de mathématiques.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (frises du temps, barème, consignes, courbes et diagrammes calculés).
Parties = les six sections de contenu du cours (I à VI). La section VII « Les pièges classiques » récapitule les
erreurs des parties I à VI (chacune est reprise dans les erreurs fréquentes des corrections) et la section VIII
« Le jour de l'épreuve » est une liste de contrôle qui reprend I à V : ni l'une ni l'autre n'est une partie à part
du bilan. Quiz _P[0:2] (épreuve, temps), _P[2:4] (lire, rédiger), _P[4:6] (calculatrice, questions types).
Données différentes du cours (f(x) = x³ - 3x² + 1, u_0 = 5 et u_{n+1} = 0,5u_n + 1, B(10 ; 0,3), B(50 ; 0,071),
P(L) = 0,071, e^x - x², x e^x, plan 2x - y + 2z - 3 = 0, 1 - 2/e), des sujets et de la fiche : Inès (8 h → 12 h),
Hugo (option expertes), exercice sur 7 points, Lucas et P(A) = 0,138, g(x) = x + ln x sur [1 ; 4], Camille et
h(+∞), B(40 ; 0,15), plan Q, x³/e^x, ln 8 - ln 2, B(5 ; 0,2), 3x² sur [0 ; 2], f(x) = (2 - x)e^x.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_369", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 369,
    "titre": "Sujets type bac",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : l'épreuve et le temps
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La durée de l’épreuve",
        "partie": _P[0],
        "enonce": r"Inès passe l’épreuve écrite de spécialité mathématiques, qui commence à 8 h (sans temps supplémentaire). À quelle heure se termine-t-elle ?",
        "choix": [
            r"À 12 h.",
            r"À 11 h.",
            r"À 11 h 30.",
            r"À 13 h.",
        ],
        "bonne": 0,
        "explication": r"""1. **La durée** : l’épreuve écrite de spécialité dure $4$ heures (figure).
2. **Le calcul** : $8 \text{ h} + 4 \text{ h} = 12 \text{ h}$.
3. **La conclusion** : l’épreuve se termine à 12 h.

::: resultat
À 12 h.
:::

::: attention Erreur fréquente
Prévoir 3 heures, comme pour d’autres épreuves : celle de spécialité mathématiques dure $4$ heures, à organiser dès la lecture du sujet.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’option mathématiques expertes",
        "partie": _P[0],
        "enonce": r"Hugo suit l’option mathématiques expertes. Il affirme : « Le sujet de spécialité contiendra un exercice sur les notions de mon option. »",
        "reponse": False,
        "explication": r"""1. **Le programme évalué** : celui de la spécialité de Terminale ; les notions de Première peuvent aussi servir (figure).
2. **L’option** : les mathématiques expertes ne sont pas évaluées dans cette épreuve.
3. **La conclusion** : aucun exercice ne porte sur l’option ; l’affirmation est fausse.

::: resultat
Faux : l’option mathématiques expertes n’est pas évaluée.
:::

::: attention Erreur fréquente
Croire que seules les notions de Terminale servent : les notions de Première peuvent être mobilisées dans un exercice.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le temps d’un exercice",
        "partie": _P[1],
        "enonce": r"Avec le repère du cours (environ $12$ minutes par point), combien de minutes faut-il prévoir pour un exercice noté sur $7$ points ?",
        "nature": "nombre",
        "reponses": ["84"],
        "placeholder": "durée en minutes",
        "acceptees": ["84"],
        "refusees": ["70", "12", "19", "60"],
        "explication": r"""1. **Le repère** : environ $12$ minutes par point (figure).
2. **Le calcul** : $7 \times 12 = 84$.
3. **La conclusion** : il faut prévoir environ $84$ minutes, soit $1$ h $24$ min.

::: resultat
$84$ minutes
:::

::: attention Erreur fréquente
Additionner au lieu de multiplier ($7 + 12 = 19$) : le temps est proportionnel au nombre de points.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Organiser ses 4 heures",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre l’organisation des $4$ heures de l’épreuve.",
        "etapes": [
            r"Lire tout le sujet (10 à 15 minutes) et choisir l’ordre de traitement.",
            r"Traiter d’abord l’exercice sur lequel on se sent le plus sûr.",
            r"Traiter les autres exercices, en passant toute question qui bloque plus de 5 minutes.",
            r"Relire pendant les 15 dernières minutes : résultats encadrés, unités, arrondis, orthographe.",
        ],
        "explication": r"""1. **Le début** : une lecture complète du sujet, pour repérer les questions faciles et choisir son ordre (figure).
2. **Le cœur de l’épreuve** : l’exercice le plus sûr d’abord, pour se mettre en confiance, puis les autres, sans rester bloqué plus de $5$ minutes.
3. **La fin** : $15$ minutes de relecture.

::: resultat
Lecture du sujet, exercice le plus sûr, autres exercices, relecture.
:::

::: attention Erreur fréquente
Commencer à rédiger dès la première minute : sans lecture complète, on ne repère ni les questions faciles ni les parties indépendantes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bloqué sur une question",
        "partie": _P[1],
        "enonce": r"Lucas cherche depuis $8$ minutes la question 2 : « Montrer que $P(A) = 0{,}138$. » La question 3 commence par « En déduire… ». Cocher toutes les décisions conformes à la méthode du cours.",
        "choix": [
            r"Abandonner la fin de l’exercice, puisque la question 3 dépend de la question 2.",
            r"Passer à la question 3 en utilisant $P(A) = 0{,}138$, même sans l’avoir démontré.",
            r"Noter la question 2 pour y revenir à la fin, s’il reste du temps.",
            r"Rester sur la question 2 tant qu’elle n’est pas résolue.",
            r"Écrire dans la question 3 : « D’après l’énoncé, $P(A) = 0{,}138$ (résultat admis). »",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **La règle des 5 minutes** : bloqué plus de $5$ minutes, on passe à la suite ; ici, $8$ minutes, il faut avancer (figure).
2. **Le résultat donné** : l’énoncé fournit $P(A) = 0{,}138$ ; on peut l’utiliser dans la question 3 même sans l’avoir démontré, en le signalant comme admis.
3. **Le retour** : on note la question 2 pour la reprendre à la fin. Abandonner la fin de l’exercice ou s’entêter fait perdre des points.

::: resultat
Vraies : passer à la question 3 avec $P(A) = 0{,}138$ ; noter la question 2 pour y revenir ; écrire que le résultat est admis.
:::

::: attention Erreur fréquente
Abandonner la fin d’un exercice à cause d’une question ratée : un résultat donné par l’énoncé se réutilise toujours.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : lire le sujet et rédiger
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "« Conjecturer »",
        "partie": _P[2],
        "enonce": r"La courbe d’une fonction $f$ est tracée ci-dessous. La consigne est : « Conjecturer, à l’aide de la figure, le sens de variation de $f$ sur $[0\,;4]$. » Qu’est-ce qui est attendu ?",
        "figure": "b1_enonce",
        "choix": [
            r"Une affirmation lue sur la figure, sans preuve.",
            r"Une démonstration complète, avec le signe de la dérivée.",
            r"Un calcul de contrôle, en remplaçant $x$ par une valeur.",
            r"Une phrase qui interprète le résultat dans le contexte de l’énoncé.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le mot de la consigne** : « conjecturer » demande une affirmation tirée de la figure ou d’une table, sans preuve.
2. **La lecture** : la courbe descend de $x = 0$ à $x = 2$, puis monte de $x = 2$ à $x = 4$ (figure).
3. **La réponse** : « Il semble que $f$ soit décroissante sur $[0\,;2]$ et croissante sur $[2\,;4]$. » La preuve viendra plus tard, avec la dérivée.

::: resultat
Une affirmation lue sur la figure, sans preuve.
:::

::: attention Erreur fréquente
Écrire une conjecture comme une certitude (« $f$ est décroissante ») : on écrit « il semble que », la preuve n’a pas encore été faite.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les mots de la consigne",
        "partie": _P[2],
        "enonce": r"Associer chaque mot de consigne à ce que le correcteur attend.",
        "gauche": [
            r"Justifier",
            r"En déduire",
            r"Interpréter",
            r"Donner",
        ],
        "droite": [
            r"Un argument qui prouve : théorème, propriété ou calcul.",
            r"Réutiliser obligatoirement le résultat de la question précédente.",
            r"Une phrase qui répond dans le contexte de l’énoncé.",
            r"La réponse seule, sans justification.",
        ],
        "explication": r"""1. **Justifier** : on cite un théorème, une propriété ou un calcul (figure).
2. **En déduire** : on réutilise le résultat qui précède ; **interpréter** : on répond par une phrase dans le contexte (une probabilité, une durée…).
3. **Donner** : la réponse seule suffit ; c’est la seule de ces consignes qui ne demande pas de justification.

::: resultat
Justifier → un argument ; En déduire → le résultat précédent ; Interpréter → une phrase dans le contexte ; Donner → la réponse seule.
:::

::: attention Erreur fréquente
Répondre à « interpréter » par un nombre seul : il faut une phrase qui dit ce que ce nombre signifie dans la situation.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Rédiger le théorème des valeurs intermédiaires",
        "partie": _P[3],
        "enonce": r"Soit $g(x) = x + \ln x$ sur $[1\,;4]$. Quelle rédaction justifie que l’équation $g(x) = 3$ admet une unique solution $\alpha$ dans $[1\,;4]$ ?",
        "choix": [
            r"« $g$ est continue et strictement croissante sur $[1\,;4]$ ; $g(1) = 1$ et $g(4) \approx 5{,}39$, donc $3$ est compris entre $g(1)$ et $g(4)$. D’après le corollaire du théorème des valeurs intermédiaires, $g(x) = 3$ admet une unique solution $\alpha$ dans $[1\,;4]$. »",
            r"« À la calculatrice, la courbe de $g$ coupe une seule fois la droite d’équation $y = 3$ : l’équation $g(x) = 3$ admet une unique solution $\alpha$ dans $[1\,;4]$. »",
            r"« $g$ est continue sur $[1\,;4]$ ; $g(1) = 1$ et $g(4) \approx 5{,}39$, donc $3$ est compris entre $g(1)$ et $g(4)$ : l’équation $g(x) = 3$ admet une unique solution $\alpha$ dans $[1\,;4]$. »",
            r"« $g$ est strictement croissante sur $[1\,;4]$, donc l’équation $g(x) = 3$ admet une unique solution $\alpha$ dans $[1\,;4]$. »",
        ],
        "bonne": 0,
        "explication": r"""1. **Les hypothèses** : $g$ est continue et, comme $g'(x) = 1 + \frac{1}{x} \gt 0$, strictement croissante sur $[1\,;4]$ (figure).
2. **Les valeurs** : $g(1) = 1$ et $g(4) = 4 + \ln 4 \approx 5{,}39$, donc $3$ est compris entre $g(1)$ et $g(4)$.
3. **La conclusion** : on cite le corollaire du théorème des valeurs intermédiaires. Sans « strictement croissante », l’unicité n’est pas prouvée ; sans continuité ni valeurs, l’existence non plus ; la calculatrice ne justifie rien.

::: resultat
La rédaction qui cite continuité, stricte croissance, les valeurs $g(1) = 1$ et $g(4) \approx 5{,}39$, puis le corollaire du théorème des valeurs intermédiaires.
:::

::: attention Erreur fréquente
Affirmer l’unicité avec la seule continuité : c’est la stricte monotonie qui garantit qu’il n’y a qu’une solution.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Écrire une limite",
        "partie": _P[3],
        "enonce": r"Pour dire que la fonction $h$ tend vers $0$ quand $x$ tend vers $+\infty$, Camille écrit « $h(+\infty) = 0$ ». Affirmation : « Cette écriture est correcte. »",
        "reponse": False,
        "explication": r"""1. **Le sens** : $+\infty$ n’est pas un nombre, on ne peut pas calculer $h(+\infty)$ (figure).
2. **L’écriture juste** : $\lim\limits_{x \to +\infty} h(x) = 0$.
3. **La conclusion** : l’écriture de Camille est incorrecte ; l’affirmation est fausse.

::: resultat
Faux : on écrit $\lim\limits_{x \to +\infty} h(x) = 0$.
:::

::: attention Erreur fréquente
Écrire « $u_n$ vaut $0$ à l’infini » pour une suite : on écrit « la suite $(u_n)$ converge vers $0$ ».
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le vocabulaire juste",
        "partie": _P[3],
        "enonce": r"Cocher toutes les phrases rédigées avec le vocabulaire attendu au bac.",
        "choix": [
            r"« $X$ suit la loi binomiale $\mathcal{B}(40\,;0{,}15)$. »",
            r"« Le vecteur $\vec{n}$ est normal au plan $\mathcal{Q}$. »",
            r"« $X$ est binomiale. »",
            r"« Par croissance comparée, $\lim\limits_{x \to +\infty} \dfrac{x^3}{e^x} = 0$. »",
            r"« La courbe monte sur $[2\,;5]$. »",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les lois** : on donne la loi avec ses paramètres, $\mathcal{B}(40\,;0{,}15)$ ; « $X$ est binomiale » ne suffit pas (figure).
2. **La géométrie et les limites** : « normal au plan » est le mot juste ; « par croissance comparée » annonce la propriété utilisée.
3. **Les variations** : on écrit « $f$ est strictement croissante sur $[2\,;5]$ », pas « la courbe monte ».

::: resultat
Vraies : « $X$ suit la loi binomiale $\mathcal{B}(40\,;0{,}15)$ », « $\vec{n}$ est normal au plan $\mathcal{Q}$ », « par croissance comparée, $\lim\limits_{x \to +\infty} \frac{x^3}{e^x} = 0$ ».
:::

::: attention Erreur fréquente
Écrire « $\vec{n}$ est perpendiculaire au plan » : pour un vecteur et un plan, le mot juste est « normal ».
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : calculatrice et questions types
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le mode examen",
        "partie": _P[4],
        "enonce": r"Au début de l’épreuve, les surveillants demandent d’activer le mode examen de la calculatrice. Qu’est-ce que cela change ?",
        "choix": [
            r"Les programmes et les notes personnels deviennent inaccessibles.",
            r"La calculatrice est interdite pendant toute l’épreuve.",
            r"La calculatrice ne peut plus calculer d’intégrale.",
            r"Les résultats de la calculatrice suffisent alors comme justification.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le mode examen** : il s’active en début d’épreuve, à la demande des surveillants (figure).
2. **Ce qui est bloqué** : les programmes et les notes personnels ; les fonctions de calcul (suites, tables, loi binomiale, intégrales) restent disponibles.
3. **Ce qui ne change pas** : la calculatrice contrôle ou donne une valeur approchée, mais ne justifie toujours rien.

::: resultat
Les programmes et les notes personnels deviennent inaccessibles.
:::

::: attention Erreur fréquente
Compter sur un programme ou un résumé enregistré dans la calculatrice : en mode examen, ils sont inaccessibles.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Valeur exacte ou approchée",
        "partie": _P[4],
        "enonce": r"Une question demande la valeur exacte de $\ln 8 - \ln 2$. Affirmation : « La réponse attendue est $2\ln 2$ ; la valeur $1{,}386$ lue sur la calculatrice ne suffit pas. »",
        "reponse": True,
        "explication": r"""1. **Le calcul exact** : $\ln 8 - \ln 2 = \ln\dfrac{8}{2} = \ln 4 = \ln\left(2^2\right) = 2\ln 2$.
2. **La calculatrice** : $2\ln 2 \approx 1{,}386$ est une valeur approchée ; elle sert à contrôler (figure).
3. **La conclusion** : « valeur exacte » impose $2\ln 2$ ; l’affirmation est vraie.

::: resultat
Vrai : la valeur exacte est $2\ln 2$ ; $1{,}386$ n’en est qu’une valeur approchée.
:::

::: attention Erreur fréquente
Donner une valeur approchée quand la valeur exacte est demandée, ou l’inverse : on lit la consigne avant d’écrire le résultat.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "« Au moins un »",
        "partie": _P[5],
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(5\,;0{,}2)$. Calculer la valeur exacte de $P(X \geqslant 1)$.",
        "nature": "nombre",
        "reponses": ["0,67232"],
        "placeholder": "valeur exacte (nombre décimal)",
        "acceptees": ["0,67232", "1-0,8^5"],
        "refusees": ["0,32768", "0,4096", "1", "0,2"],
        "explication": r"""1. **L’événement contraire** : « au moins un succès » a pour contraire « aucun succès » : $P(X \geqslant 1) = 1 - P(X = 0)$ (figure).
2. **Le calcul** : $P(X = 0) = (1 - 0{,}2)^5 = 0{,}8^5 = 0{,}32768$.
3. **La conclusion** : $P(X \geqslant 1) = 1 - 0{,}32768 = 0{,}67232$.

::: resultat
$P(X \geqslant 1) = 1 - 0{,}8^5 = 0{,}67232$
:::

::: attention Erreur fréquente
S’arrêter à $0{,}8^5 = 0{,}32768$ : c’est la probabilité de n’avoir aucun succès, il reste à la retrancher de $1$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Valeur moyenne",
        "partie": _P[5],
        "enonce": r"Calculer la valeur moyenne de la fonction $x \mapsto 3x^2$ sur $[0\,;2]$.",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "valeur moyenne",
        "acceptees": ["4", "8/2"],
        "refusees": ["8", "6", "2", "12"],
        "explication": r"""1. **La formule** : $\mu = \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,\mathrm{d}x$, ici avec $a = 0$ et $b = 2$.
2. **L’intégrale** : une primitive de $3x^2$ est $x^3$, donc $\displaystyle\int_0^2 3x^2\,\mathrm{d}x = 2^3 - 0^3 = 8$.
3. **La valeur moyenne** : $\mu = \dfrac{8}{2} = 4$ ; le rectangle de hauteur $4$ sur $[0\,;2]$ a la même aire que le domaine sous la courbe (figure).

::: resultat
$\mu = 4$
:::

::: attention Erreur fréquente
Oublier de diviser par la longueur $b - a = 2$ : $8$ est l’intégrale, pas la valeur moyenne.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dérivée et convexité",
        "partie": _P[5],
        "enonce": r"Soit $f(x) = (2 - x)e^x$ sur $\mathbb{R}$. On admet que $f''(x) = -xe^x$. Cocher toutes les affirmations justes.",
        "choix": [
            r"Pour tout réel $x$, $f'(x) = (1 - x)e^x$.",
            r"$f$ est croissante sur $[0\,;+\infty[$.",
            r"$f$ est concave sur $[0\,;+\infty[$.",
            r"La courbe de $f$ a un point d’inflexion d’abscisse $1$.",
            r"$\lim\limits_{x \to -\infty} f(x) = 0$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La dérivée** : $(uv)' = u'v + uv'$ donne $f'(x) = -e^x + (2 - x)e^x = (1 - x)e^x$, du signe de $1 - x$ : $f$ croît sur $]{-\infty}\,;1]$ puis décroît sur $[1\,;+\infty[$ ; elle n’est donc pas croissante sur $[0\,;+\infty[$.
2. **La convexité** : $f''(x) = -xe^x \leqslant 0$ sur $[0\,;+\infty[$, donc $f$ y est concave ; $f''$ change de signe en $0$, pas en $1$ : le point d’inflexion a pour abscisse $0$ (figure). En $1$, $f'$ s’annule : c’est le maximum.
3. **La limite** : $f(x) = 2e^x - xe^x$ ; $\lim\limits_{x \to -\infty} e^x = 0$ et, par croissance comparée, $\lim\limits_{x \to -\infty} xe^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 0$.

::: resultat
Vraies : $f'(x) = (1 - x)e^x$ ; $f$ concave sur $[0\,;+\infty[$ ; $\lim\limits_{x \to -\infty} f(x) = 0$.
:::

::: attention Erreur fréquente
Confondre le point où $f'$ s’annule (un extremum) et le point où $f''$ change de signe (le point d’inflexion).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’épreuve et la gestion du temps",
        "intro": "Durée, programme évalué, barème ; environ 12 minutes par point, ordre de traitement, question qui bloque.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Lire le sujet et rédiger",
        "intro": "Les mots de la consigne ; annoncer, calculer, conclure ; le vocabulaire juste.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculatrice et questions types",
        "intro": "Mode examen, valeur exacte ou approchée ; loi binomiale, valeur moyenne, dérivée et convexité.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
