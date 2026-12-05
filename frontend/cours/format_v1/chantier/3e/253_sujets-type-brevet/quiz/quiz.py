# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Méthode : réussir l'épreuve de mathématiques du brevet » (3e, notion 253).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les sept sections du cours ; quiz _P[0:2] (l'épreuve, automatismes),
_P[2:4] (résoudre, rédiger), _P[4:7] (temps, pièges, jour J).
Données différentes du cours (12 et 9, 2,5 et 4, x² = 49, 1 h 30, cos 60°) et des dix sujets d'entraînement :
priorités −6 + 4 × 3, fractions 3/4 − 1/8, puissances de 3, 0,000 58, 90 ; 1 h 24 min ; f(x) = x² − 5, g(x) = 3x − 6,
séries 7 ; 2 ; 9 ; 4 ; 6 et −3 ; 5 ; 1 ; 8 ; bâche 1,6-3-3,4 ; DEF (7 m, 36°) ; √40 ; tarifs 8 € ou 30 € + 5 € ;
remise 92 € ; 2,3 m² ; 2 h 12 min ; rapport 1/2 ; x² = 81 ; 9 ; 3 ; 7 ; 1 ; 5. Épreuve : brevet blanc de Malo (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_253", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 253,
    "titre": "Méthode : réussir l'épreuve de mathématiques du brevet",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : l'épreuve et les automatismes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La partie 1 de l'épreuve",
        "partie": _P[0],
        "enonce": r"Combien de points rapporte la partie 1 (automatismes) du brevet de mathématiques, et dans quelles conditions se passe-t-elle ?",
        "choix": [r"$6$ points, sans calculatrice", r"$14$ points, avec calculatrice", r"$6$ points, avec calculatrice",
                  r"$2$ points, sans calculatrice"],
        "bonne": 0,
        "explication": r"""1. **Le découpage des $2$ heures** : partie 1 pendant $20$ minutes, partie 2 pendant 1 h 40 (figure).
2. **La partie 1** : $6$ points d'automatismes, **sans calculatrice** ; les copies sont ramassées au bout des $20$ minutes.
3. **Les autres réponses** : $14$ points avec calculatrice, c'est la partie 2 ; $2$ points, ce sont les points de rédaction de la partie 2.

::: resultat
La partie 1 rapporte $6$ points et se passe sans calculatrice.
:::

::: attention Erreur fréquente
Sortir la calculatrice dès le début : elle n'est autorisée qu'en partie 2.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les points de rédaction",
        "partie": _P[0],
        "enonce": r"Affirmation : « Sur les $14$ points de la partie 2, $2$ points évaluent la rédaction et la clarté des raisonnements. »",
        "reponse": True,
        "explication": r"""1. **La partie 2** est notée sur $14$ points : raisonnement et résolution de problèmes (figure).
2. **Dans ces $14$ points**, $2$ points récompensent une rédaction claire : hypothèses, calculs ligne par ligne, phrase de conclusion.
3. **Conclure** : l'affirmation est vraie ; une réponse juste mais mal rédigée peut perdre ces points.

::: resultat
Vrai : $2$ des $14$ points de la partie 2 évaluent la rédaction et la clarté.
:::

::: attention Erreur fréquente
Penser que seul le résultat compte : en partie 2, toutes les réponses doivent être justifiées.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Des automatismes de calcul",
        "partie": _P[1],
        "enonce": r"Cocher les égalités justes.",
        "choix": [
            r"$-6 + 4 \times 3 = 6$",
            r"$\dfrac{3}{4} - \dfrac{1}{8} = \dfrac{5}{8}$",
            r"$3^2 \times 3^5 = 9^7$",
            r"$0{,}000\,58 = 5{,}8 \times 10^{-4}$",
            r"$90 = 2 \times 3 \times 5$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Priorités et fractions** : $-6 + 4 \times 3 = -6 + 12 = 6$ (vrai) ; $\dfrac{3}{4} = \dfrac{6}{8}$, donc $\dfrac{6}{8} - \dfrac{1}{8} = \dfrac{5}{8}$ (vrai) (figure).
2. **Puissances et écriture scientifique** : $3^2 \times 3^5 = 3^{2 + 5} = 3^7$, on garde la base $3$ (faux) ; $0{,}000\,58 = 5{,}8 \times 10^{-4}$, avec $1 \leqslant 5{,}8 < 10$ (vrai).
3. **Décomposition** : $2 \times 3 \times 5 = 30$, pas $90$ ; $90 = 2 \times 3^2 \times 5$ (faux).

::: resultat
Vraies : $-6 + 4 \times 3 = 6$ ; $\dfrac{3}{4} - \dfrac{1}{8} = \dfrac{5}{8}$ ; $0{,}000\,58 = 5{,}8 \times 10^{-4}$.
:::

::: attention Erreur fréquente
Multiplier les bases : $3^2 \times 3^5$ ne fait pas $9^7$ ; on garde la base et on additionne les exposants.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Convertir une durée",
        "partie": _P[1],
        "enonce": r"Écrire 1 h 24 min en heures, sous forme décimale.",
        "nature": "nombre",
        "reponses": ["1,4"],
        "acceptees": ["1,4", "1,40"],
        "refusees": ["1,24", "84", "1,2"],
        "placeholder": "en heures",
        "explication": r"""1. **Une heure fait $60$ minutes**, pas $100$ : on ne peut pas écrire « $1{,}24$ » (figure).
2. **Convertir les minutes** : $24$ min $= \dfrac{24}{60}$ h $= 0{,}4$ h.
3. **Ajouter l'heure entière** : 1 h 24 min $= 1 + 0{,}4 = 1{,}4$ h.

::: resultat
1 h 24 min $= 1{,}4$ h.
:::

::: attention Erreur fréquente
Écrire $1{,}24$ h : les minutes ne sont pas des centièmes d'heure.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Quatre automatismes",
        "partie": _P[1],
        "enonce": r"Associer chaque question à sa réponse.",
        "gauche": [
            r"Image de $-2$ par la fonction $f : x \mapsto x^2 - 5$",
            r"Antécédent de $9$ par la fonction $g : x \mapsto 3x - 6$",
            r"Médiane de la série $7$ ; $2$ ; $9$ ; $4$ ; $6$",
            r"Étendue de la série $-3$ ; $5$ ; $1$ ; $8$",
        ],
        "droite": [r"$-1$", r"$5$", r"$6$", r"$11$"],
        "explication": r"""1. **Fonctions** : $f(-2) = (-2)^2 - 5 = 4 - 5 = -1$ ; pour l'antécédent, on résout $3x - 6 = 9$, soit $3x = 15$ et $x = 5$ (figure).
2. **Médiane** : on range la série, $2$ ; $4$ ; $6$ ; $7$ ; $9$ ; la valeur du milieu est $6$.
3. **Étendue** : plus grande valeur moins plus petite, $8 - (-3) = 11$.

::: resultat
Image de $-2$ : $-1$ ; antécédent de $9$ : $5$ ; médiane : $6$ ; étendue : $11$.
:::

::: attention Erreur fréquente
Prendre la valeur du milieu sans ranger la série : on trouverait $9$ au lieu de $6$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : résoudre un problème et rédiger
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un triangle rectangle ?",
        "partie": _P[2],
        "enonce": r"Une bâche triangulaire a des côtés de $1{,}6$ m, $3$ m et $3{,}4$ m. Pour savoir si elle a un angle droit, quel outil faut-il utiliser ?",
        "choix": [r"La réciproque du théorème de Pythagore.", r"Le théorème de Pythagore.", r"Le théorème de Thalès.",
                  r"Le cosinus d'un angle."],
        "bonne": 0,
        "explication": r"""1. **Ce que l'on connaît** : les trois longueurs ; ce que l'on cherche : savoir si le triangle est rectangle (figure).
2. **L'outil** : on compare le carré du plus grand côté à la somme des carrés des deux autres, c'est la réciproque du théorème de Pythagore : $3{,}4^2 = 11{,}56$ et $1{,}6^2 + 3^2 = 2{,}56 + 9 = 11{,}56$.
3. **Conclure** : les deux résultats sont égaux, la bâche a un angle droit. Le théorème de Pythagore, lui, suppose le triangle déjà rectangle.

::: resultat
On utilise la réciproque du théorème de Pythagore ; ici, la bâche est rectangle.
:::

::: attention Erreur fréquente
Écrire « d'après le théorème de Pythagore » pour prouver qu'un triangle est rectangle : c'est sa réciproque qui le prouve.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir le bon outil",
        "partie": _P[2],
        "enonce": r"Associer chaque situation de problème à l'outil qui permet de la résoudre.",
        "gauche": [
            r"Calculer la hauteur d'un arbre connaissant une longueur et un angle dans un triangle rectangle.",
            r"Répartir des crayons et des gommes en un plus grand nombre de lots identiques, sans reste.",
            r"Trouver le tarif le plus avantageux selon le nombre de séances.",
            r"Calculer la probabilité d'obtenir deux fois pile en lançant deux pièces.",
        ],
        "droite": [r"Trigonométrie", r"Plus grand diviseur commun", r"Équation ou graphique", r"Arbre de probabilités"],
        "explication": r"""1. **Géométrie** : un triangle rectangle, une longueur et un angle connus : cosinus, sinus ou tangente (figure).
2. **Arithmétique** : des lots identiques, le plus possible : on cherche le plus grand diviseur commun des deux nombres.
3. **Fonctions et probabilités** : comparer deux tarifs se fait par une équation ou une lecture graphique ; deux épreuves successives se représentent par un arbre.

::: resultat
Hauteur de l'arbre : trigonométrie ; lots : plus grand diviseur commun ; tarifs : équation ou graphique ; deux lancers : arbre de probabilités.
:::

::: attention Erreur fréquente
Se lancer dans les calculs sans avoir repéré l'outil : on lit d'abord tout l'énoncé et on note ce qui est connu et ce qui est cherché.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une rédaction de trigonométrie",
        "partie": _P[3],
        "enonce": r"Le triangle $DEF$ est rectangle en $E$, avec $DE = 7$ m et $\widehat{EDF} = 36^\circ$ (figure). Ranger dans l'ordre les lignes de la rédaction qui calcule $EF$, arrondie au décimètre.",
        "figure": "b3_enonce",
        "etapes": [
            r"Dans le triangle $DEF$ rectangle en $E$,",
            r"$\tan(\widehat{EDF}) = \dfrac{EF}{DE}$",
            r"$EF = 7 \times \tan(36^\circ)$",
            r"$EF \approx 5{,}1$",
            r"$EF$ mesure environ $5{,}1$ m.",
        ],
        "explication": r"""1. **L'hypothèse d'abord** : le triangle est rectangle en $E$ ; c'est elle qui autorise la trigonométrie (figure).
2. **La formule, puis le calcul** : $[EF]$ est le côté opposé à l'angle de $36^\circ$ et $[DE]$ le côté adjacent ; d'où la tangente, puis $EF = 7 \times \tan(36^\circ) \approx 5{,}1$ (calculatrice en degrés).
3. **La phrase de conclusion**, avec l'unité, répond à la question.

::: resultat
Hypothèse ; $\tan(\widehat{EDF}) = \dfrac{EF}{DE}$ ; $EF = 7 \times \tan(36^\circ)$ ; $EF \approx 5{,}1$ ; $EF$ mesure environ $5{,}1$ m.
:::

::: attention Erreur fréquente
Écrire la formule sans préciser le triangle rectangle : sans hypothèse, la trigonométrie ne s'applique pas.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Égal ou environ ?",
        "partie": _P[3],
        "enonce": r"Dans un calcul de Pythagore, on trouve $BC = \sqrt{40}$ ; la calculatrice affiche $6{,}324\,555\ldots$ Affirmation : « On rédige : $BC = 6{,}3$ cm. »",
        "reponse": False,
        "explication": r"""1. **Valeur exacte ou valeur arrondie** : $\sqrt{40}$ est la valeur exacte ; $6{,}3$ n'en est qu'un arrondi au dixième (figure).
2. **Le contrôle** : $6{,}3^2 = 39{,}69$, qui n'est pas égal à $40$ ; écrire « $=$ » est donc faux.
3. **La bonne rédaction** : $BC = \sqrt{40} \approx 6{,}3$ cm, avec « $\approx$ » pour la valeur arrondie.

::: resultat
Faux : on écrit $BC \approx 6{,}3$ cm (ou $BC = \sqrt{40}$ cm).
:::

::: attention Erreur fréquente
Mettre « $=$ » devant une valeur arrondie : le correcteur attend « $\approx$ ».
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Comparer deux tarifs",
        "partie": _P[2],
        "enonce": r"Une salle d'escalade propose le tarif A : $8$ € la séance, et le tarif B : un abonnement de $30$ € puis $5$ € la séance. À partir de combien de séances le tarif B est-il strictement moins cher ?",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["10", "6"],
        "placeholder": "nombre de séances",
        "explication": r"""1. **Mettre en équation** : pour $n$ séances, le tarif A coûte $8n$ € et le tarif B coûte $30 + 5n$ € (figure).
2. **Résoudre** : $8n = 30 + 5n$ donne $3n = 30$, soit $n = 10$ ; à $10$ séances, les deux tarifs coûtent $80$ €.
3. **Conclure** : au-delà, B augmente moins vite ; à $11$ séances, A coûte $88$ € et B $85$ €.

::: resultat
Le tarif B est moins cher à partir de $11$ séances.
:::

::: attention Erreur fréquente
Répondre $10$ : à $10$ séances, les deux tarifs sont égaux, B n'est pas encore moins cher.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : temps, pièges, jour J
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Bloqué sur une question",
        "partie": _P[4],
        "enonce": r"Pendant la partie 2, Nolan bloque sur une question depuis plus de $5$ minutes. Que doit-il faire ?",
        "choix": [r"Passer à la question suivante et revenir à la fin.", r"Rester sur la question jusqu'à trouver.",
                  r"Rendre sa copie.", r"Recommencer tout l'exercice depuis le début."],
        "bonne": 0,
        "explication": r"""1. **Le signal** : plus de $5$ minutes sans avancer (figure).
2. **La règle** : passer à la question suivante ; les exercices sont indépendants, et une question suivante se traite souvent sans la précédente.
3. **Revenir ensuite** : s'il reste du temps à la fin, il reprend la question laissée de côté.

::: resultat
Il passe à la question suivante et revient à la fin.
:::

::: attention Erreur fréquente
S'acharner sur une seule question : on perd le temps de plusieurs questions faciles.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Retrouver un prix de départ",
        "partie": _P[5],
        "enonce": r"Après une remise de $20\ \%$, une veste coûte $92$ €. Affirmation : « Avant la remise, elle coûtait $92 \times 1{,}2 = 110{,}40$ €. »",
        "reponse": False,
        "explication": r"""1. **Le sens de la remise** : on passe du prix de départ au prix soldé en multipliant par $1 - 0{,}2 = 0{,}8$ (figure).
2. **Remonter au départ** : on divise par $0{,}8$ : $92 \div 0{,}8 = 115$ € ; contrôle : $115 \times 0{,}8 = 92$.
3. **Le piège** : les $20\ \%$ portent sur le prix de départ, pas sur $92$ € ; avec $110{,}40$ €, la remise ramènerait à $88{,}32$ €.

::: resultat
Faux : la veste coûtait $115$ € avant la remise.
:::

::: attention Erreur fréquente
Ajouter $20\ \%$ au prix soldé : un pourcentage se calcule par rapport à la valeur de départ.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Convertir une aire",
        "partie": _P[5],
        "enonce": r"Convertir $2{,}3$ m² en cm².",
        "nature": "nombre",
        "reponses": ["23000"],
        "acceptees": ["23000", "23 000"],
        "refusees": ["230", "2300"],
        "placeholder": "en cm²",
        "explication": r"""1. **Un carré de $1$ m de côté** mesure $100$ cm sur $100$ cm (figure).
2. **Son aire** : $1$ m² $= 100 \times 100 = 10\,000$ cm².
3. **Le calcul** : $2{,}3$ m² $= 2{,}3 \times 10\,000 = 23\,000$ cm².

::: resultat
$2{,}3$ m² $= 23\,000$ cm².
:::

::: attention Erreur fréquente
Multiplier par $100$ comme pour une longueur : pour une aire, on multiplie par $100 \times 100$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cinq pièges classiques",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [
            r"2 h 12 min $= 2{,}2$ h.",
            r"Une réduction de rapport $\dfrac{1}{2}$ divise les volumes par $8$.",
            r"L'équation $x^2 = 81$ a une seule solution : $9$.",
            r"La médiane de la série $9$ ; $3$ ; $7$ ; $1$ ; $5$ est $7$.",
            r"$1$ m³ $= 100$ L.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Durée et réduction** : $12$ min $= \dfrac{12}{60}$ h $= 0{,}2$ h, donc 2 h 12 min $= 2{,}2$ h (vrai) ; les volumes sont multipliés par $\left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$ (vrai) (figure).
2. **Équation et médiane** : $x^2 = 81$ a deux solutions, $9$ et $-9$ (faux) ; rangée, la série devient $1$ ; $3$ ; $5$ ; $7$ ; $9$ et sa médiane est $5$ (faux).
3. **Volume** : $1$ m³ $= 1\,000$ dm³ $= 1\,000$ L (faux).

::: resultat
Vraies : 2 h 12 min $= 2{,}2$ h ; une réduction de rapport $\dfrac{1}{2}$ divise les volumes par $8$.
:::

::: attention Erreur fréquente
Oublier la solution négative de $x^2 = 81$ : $(-9)^2 = 81$ aussi.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "La chronologie du jour J",
        "partie": _P[6],
        "enonce": r"Ranger dans l'ordre chronologique les étapes d'une épreuve réussie.",
        "etapes": [
            r"La veille : préparer le matériel (calculatrice en mode examen, règle, équerre, compas, rapporteur).",
            r"Partie 1 : répondre vite, sans calculatrice, et remplir toutes les cases avant le ramassage.",
            r"Partie 2 : lire tout le sujet.",
            r"Commencer par l'exercice le plus sûr.",
            r"Garder $5$ minutes pour relire sa copie.",
        ],
        "explication": r"""1. **Avant l'épreuve** : le matériel se prépare la veille, pas le matin même (figure).
2. **Partie 1** : $20$ minutes, sans calculatrice ; toutes les cases sont remplies avant le ramassage.
3. **Partie 2** : lire tout le sujet, commencer par l'exercice le plus sûr, puis garder $5$ minutes à la fin pour relire.

::: resultat
Matériel la veille ; partie 1 complète ; lecture du sujet ; exercice le plus sûr ; relecture finale.
:::

::: attention Erreur fréquente
Commencer la partie 2 sans avoir lu tout le sujet : on risque de s'enliser dans un exercice difficile et de manquer des points faciles plus loin.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L'épreuve et les automatismes",
        "intro": "Le déroulement des deux parties, puis des automatismes de calcul, de conversion, de fonctions et de statistiques.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Résoudre un problème et rédiger",
        "intro": "Choisir le bon outil, mettre en équation, rédiger avec les hypothèses, « ≈ » et une phrase de conclusion.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Temps, pièges et jour J",
        "intro": "Gérer ses 2 heures, déjouer les pièges classiques (pourcentages, conversions, solutions oubliées) et préparer le jour J.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
