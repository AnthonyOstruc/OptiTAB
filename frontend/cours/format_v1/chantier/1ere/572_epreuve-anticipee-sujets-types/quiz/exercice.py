# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Épreuve anticipée : sujets types » (notion 572).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Vélos en libre-service : u_0 = 2 000 abonnés, chaque année 10 % résilient et 300 s'abonnent : u_{n+1} = 0,9u_n + 300 ;
u_1 = 2 100, u_2 = 2 190 ; ℓ = 3 000 ; v_n = u_n − 3 000 géométrique (raison 0,9, v_0 = −1 000) ;
u_n = 3 000 − 1 000 × 0,9^n ; dépasse 2 500 quand 0,9^n < 0,5 : n = 7, année 2033 (aide : 0,9^6 ≈ 0,53, 0,9^7 ≈ 0,48).
Trajets : P(E) = 0,8 ; P_E(L) = 0,2 ; P_Ē(L) = 0,45 → P(E ∩ L) = 0,16, P(Ē ∩ L) = 0,09, P(L) = 0,25, P_L(E) = 0,64.
Vérifications : verif_quiz.py (fractions exactes, programme exécuté).
"""

_CA = "Calculer sans calculatrice"
_RC = "Réussir les questions à réponses courtes"
_LS = "Lire le sujet et rédiger"
_QT = "Les questions types et leurs méthodes"
_ER = "Erreurs fréquentes"

_CODE = r"""```python
def annee():
    n = 0
    u = 2000
    while ...:
        n = n + 1
        u = 0.9 * u + 300
    return 2026 + n
```"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les vélos en libre-service",
    "intro": "Une épreuve en 8 questions, sans calculatrice, comme un exercice de l'épreuve anticipée : suite, programme Python, arbre pondéré et pièges de rédaction.",
    "duree": 30,
    "parties": [_CA, _RC, _LS, _QT, _ER],
    "contexte": r"""Une ville propose des vélos en libre-service.

- Au 1er janvier 2026, le service compte $2\,000$ abonnés. Chaque année, $10\,\%$ des abonnés résilient leur abonnement et $300$ nouvelles personnes s'abonnent. On note $u_n$ le nombre d'abonnés au 1er janvier de l'année $2026 + n$ ; ainsi $u_0 = 2\,000$.
- Parmi les trajets, $80\,\%$ sont faits avec un vélo électrique. Un trajet en vélo électrique dure plus de $30$ minutes dans $20\,\%$ des cas ; un trajet en vélo classique, dans $45\,\%$ des cas (arbre ci-dessous).

On choisit un trajet au hasard ; on note $E$ : « le trajet est fait en vélo électrique » et $L$ : « le trajet dure plus de $30$ minutes ».

Aide au calcul : $0{,}9^6 \approx 0{,}53$ et $0{,}9^7 \approx 0{,}48$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Traduire l'énoncé",
            "partie": _LS,
            "enonce": r"Pour tout entier naturel $n$, on a :",
            "choix": [r"$u_{n+1} = 0{,}9u_n + 300$", r"$u_{n+1} = 1{,}1u_n + 300$", r"$u_{n+1} = 0{,}1u_n + 300$", r"$u_{n+1} = 0{,}9u_n - 300$"],
            "bonne": 0,
            "explication": r"""1. **Résiliations** : $10\,\%$ des abonnés partent ; il en reste $90\,\%$ : $u_n \times 0{,}9$.
2. **Nouveaux abonnés** : $300$ personnes s'ajoutent : $+\,300$ (figure).
3. **Relation** : $u_{n+1} = 0{,}9u_n + 300$.

::: resultat
$u_{n+1} = 0{,}9u_n + 300$.
:::

::: attention Erreur fréquente
Multiplier par $0{,}1$ : $0{,}1u_n$ est le nombre d'abonnés **qui partent** ; ceux qui restent sont $u_n - 0{,}1u_n = 0{,}9u_n$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Premiers termes",
            "partie": _CA,
            "enonce": r"$u_2 = 2\,190$.",
            "reponse": True,
            "explication": r"""1. **Premier terme** : $u_1 = 0{,}9 \times 2\,000 + 300 = 1\,800 + 300 = 2\,100$.
2. **Deuxième terme** : $u_2 = 0{,}9 \times 2\,100 + 300 = 1\,890 + 300 = 2\,190$ (figure).
3. **Calcul à la main** : $0{,}9 \times 2\,100 = 2\,100 - 210 = 1\,890$ : multiplier par $0{,}9$, c'est retirer $10\,\%$.

::: resultat
Vrai : $u_1 = 2\,100$ et $u_2 = 2\,190$.
:::

::: attention Erreur fréquente
Calculer $u_2$ à partir de $u_0$ ($0{,}9 \times 2\,000 + 600$) : on applique la relation **une année après l'autre**, à partir de $u_1$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le nombre limite",
            "partie": _QT,
            "enonce": r"Quel nombre réel $\ell$ vérifie $\ell = 0{,}9\ell + 300$ ?",
            "nature": "nombre",
            "reponses": ["3000"],
            "placeholder": "un nombre",
            "acceptees": ["3000", "300/0,1"],
            "refusees": ["333", "2700", "270", "-3000"],
            "explication": r"""1. **Regrouper** : on retire $0{,}9\ell$ des deux côtés : $\ell - 0{,}9\ell = 300$, soit $0{,}1\ell = 300$.
2. **Résoudre** : on divise par $0{,}1$ : $\ell = \dfrac{300}{0{,}1} = 3\,000$ (figure).
3. **Contrôle** : $0{,}9 \times 3\,000 + 300 = 2\,700 + 300 = 3\,000$.

::: resultat
$\ell = 3\,000$.
:::

::: attention Erreur fréquente
Diviser $300$ par $0{,}9$ : on regroupe d'abord les $\ell$ ($\ell - 0{,}9\ell = 0{,}1\ell$), puis on divise par $0{,}1$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Terme général",
            "partie": _QT,
            "enonce": r"On pose $v_n = u_n - 3\,000$ ; la suite $(v_n)$ est géométrique de raison $0{,}9$. Pour tout entier naturel $n$ :",
            "choix": [
                r"$u_n = 3\,000 - 1\,000 \times 0{,}9^n$",
                r"$u_n = 2\,000 \times 0{,}9^n + 300$",
                r"$u_n = 3\,000 + 1\,000 \times 0{,}9^n$",
                r"$u_n = 2\,000 - 1\,000 \times 0{,}9^n$",
            ],
            "bonne": 0,
            "explication": r"""1. **Premier terme** : $v_0 = u_0 - 3\,000 = 2\,000 - 3\,000 = -1\,000$.
2. **Suite géométrique** : $v_n = v_0 \times 0{,}9^n = -1\,000 \times 0{,}9^n$.
3. **Retour à $u_n$** : $u_n = v_n + 3\,000 = 3\,000 - 1\,000 \times 0{,}9^n$ ; comme $0{,}9^n$ diminue, $u_n$ augmente et se rapproche de $3\,000$ (figure).

::: resultat
$u_n = 3\,000 - 1\,000 \times 0{,}9^n$.
:::

::: attention Erreur fréquente
Prendre $v_0 = 1\,000$ : $v_0 = u_0 - 3\,000 = -1\,000$ est négatif ; le signe change tout (la suite croît vers $3\,000$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Compléter la boucle",
            "partie": _QT,
            "enonce": r"La fonction ci-dessous doit renvoyer l'année où le nombre d'abonnés dépasse $2\,500$ pour la première fois. Par quoi remplacer les points de la ligne `while` ?" + "\n\n" + _CODE,
            "choix": [r"`u <= 2500`", r"`u > 2500`", r"`n <= 2500`", r"`u == 2500`"],
            "bonne": 0,
            "explication": r"""1. **Ce que l'on cherche** : le premier rang où $u \gt 2\,500$.
2. **La boucle** : `while` répète **tant que** la condition est vraie ; on écrit donc la condition **contraire** : `u <= 2500`.
3. **Tableau de suivi** (figure) : la boucle tourne tant que $u \le 2\,500$ et s'arrête au premier terme qui dépasse $2\,500$.

::: resultat
On écrit `while u <= 2500:`.
:::

::: attention Erreur fréquente
Écrire la condition cherchée (`u > 2500`) : au départ $u = 2\,000$, la condition est fausse, la boucle ne tourne jamais et la fonction renvoie $2026$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'année du seuil",
            "partie": _RC,
            "enonce": r"En quelle année le nombre d'abonnés dépasse-t-il $2\,500$ pour la première fois ? Utiliser l'aide au calcul.",
            "nature": "nombre",
            "reponses": ["2033"],
            "placeholder": "une année",
            "acceptees": ["2033", "2026+7"],
            "refusees": ["7", "2032", "2034", "6"],
            "explication": r"""1. **Traduire** : $u_n \gt 2\,500 \iff 3\,000 - 1\,000 \times 0{,}9^n \gt 2\,500 \iff 1\,000 \times 0{,}9^n \lt 500 \iff 0{,}9^n \lt 0{,}5$.
2. **Aide au calcul** : $0{,}9^6 \approx 0{,}53 \gt 0{,}5$ et $0{,}9^7 \approx 0{,}48 \lt 0{,}5$ ; comme $0{,}9^n$ diminue, le premier rang est $n = 7$ (figure).
3. **Forme demandée** : une **année** : $2026 + 7 = 2033$ ($u_7 \approx 2\,522$).

::: resultat
Le nombre d'abonnés dépasse $2\,500$ pour la première fois en $2033$.
:::

::: attention Erreur fréquente
Répondre $7$ : c'est le rang $n$ ; la question demande une année, $2026 + 7 = 2033$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Probabilités totales",
            "partie": _QT,
            "enonce": r"Calculer $P(L)$.",
            "nature": "nombre",
            "reponses": ["0,25"],
            "placeholder": "une probabilité",
            "acceptees": ["0,25", "0.25", "1/4", "0,8*0,2+0,2*0,45"],
            "refusees": ["0,65", "0,16", "0,325", "0,09"],
            "explication": r"""1. **Chemins** (figure) : $P(E \cap L) = 0{,}8 \times 0{,}2 = 0{,}16$ et $P(\overline{E} \cap L) = 0{,}2 \times 0{,}45 = 0{,}09$.
2. **Probabilités totales** : $E$ et $\overline{E}$ forment une partition, donc $P(L) = 0{,}16 + 0{,}09$.
3. **Résultat** : $P(L) = 0{,}25$ : un trajet sur quatre dure plus de $30$ minutes.

::: resultat
$P(L) = 0{,}25$.
:::

::: attention Erreur fréquente
Ajouter les probabilités conditionnelles ($0{,}2 + 0{,}45 = 0{,}65$) : on additionne les probabilités des **chemins** qui mènent à $L$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Éviter les pièges",
            "partie": _ER,
            "enonce": r"Un trajet dure plus de $30$ minutes. Cocher les affirmations justes.",
            "choix": [
                r"$P_L(E) = 0{,}64$",
                r"Parmi les trajets de plus de $30$ minutes, $64\,\%$ sont faits en vélo électrique",
                r"$P_E(L) = 0{,}64$",
                r"$P(E \cap L) = 0{,}2$",
                r"Les événements $E$ et $L$ sont indépendants",
            ],
            "bonnes": [0, 1],
            "explication": r"""1. **Formule** : $P_L(E) = \dfrac{P(E \cap L)}{P(L)} = \dfrac{0{,}16}{0{,}25} = \dfrac{16}{25} = 0{,}64$ : juste (figure).
2. **Interprétation** : $64\,\%$ des trajets longs sont faits en vélo électrique : juste.
3. **Indice** : $P_E(L) = 0{,}2$ (donnée de l'énoncé), pas $0{,}64$ : faux.
4. **Intersection** : $P(E \cap L) = 0{,}8 \times 0{,}2 = 0{,}16$ ; $0{,}2$ est $P_E(L)$ : faux.
5. **Indépendance** : $P(E) \times P(L) = 0{,}8 \times 0{,}25 = 0{,}2 \ne 0{,}16 = P(E \cap L)$ : pas indépendants, faux.

::: resultat
Justes : $P_L(E) = 0{,}64$ et son interprétation (« $64\,\%$ des trajets longs sont en vélo électrique »).
:::

::: attention Erreur fréquente
Confondre $P_L(E)$ et $P_E(L)$ : l'événement **que l'on sait réalisé** (ici « le trajet est long ») se met en indice.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
