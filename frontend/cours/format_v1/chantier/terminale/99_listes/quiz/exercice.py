# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Notion de liste » (notion 99) : abonnés d'une plateforme.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
u0 = 5 000, u(n+1) = 0,9 u(n) + 800, seuil 7 000 (rang 11) ; u(n) = 8 000 − 3 000 × 0,9^n.
Vérifications : verif_quiz.py (le programme du contexte est exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les abonnés d'une plateforme",
    "intro": "Une épreuve type bac en 8 questions : suite et liste, tableau d'exécution, seuil, liste en compréhension et parcours d'une liste.",
    "duree": 25,
    "parties": [
        "Créer et lire une liste",
        "Générer une liste",
        "Ajouter, supprimer, parcourir",
        "Listes et suites",
    ],
    "contexte": r"""Une plateforme compte $5\,000$ abonnés au départ. Chaque mois, $10\,\%$ des abonnés se désabonnent et $800$ nouveaux abonnés s'inscrivent.

On note $u_n$ le nombre d'abonnés au bout de $n$ mois : $u_0 = 5\,000$ et $u_{n+1} = 0{,}9\,u_n + 800$. On considère le programme :

```python
u = [5000]
while u[-1] <= 7000:
    u.append(0.9 * u[-1] + 800)
print(len(u) - 1)
```""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Premiers tours de boucle",
            "partie": "Créer et lire une liste",
            "enonce": r"Après les deux premiers tours de boucle, la liste `u` vaut :",
            "choix": [r"`[5000, 5300.0, 5570.0]`", r"`[5300.0, 5570.0]`", r"`[5000, 5300.0]`", r"`[5000, 5800, 6600]`"],
            "bonne": 0,
            "explication": r"""$u_1 = 0{,}9 \times 5\,000 + 800 = 5\,300$ et $u_2 = 0{,}9 \times 5\,300 + 800 = 5\,570$. Python écrit `5300.0` : un calcul avec `0.9` donne un nombre décimal.

::: resultat
`u = [5000, 5300.0, 5570.0]` : les termes $u_0$, $u_1$, $u_2$.
:::

::: attention Erreur fréquente
Oublier $u_0$, déjà dans la liste au départ ; ou oublier le coefficient $0{,}9$ (on obtiendrait $5\,800$).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Lire un terme",
            "partie": "Créer et lire une liste",
            "enonce": r"Que vaut `u[3]` ?",
            "nature": "nombre",
            "reponses": ["5813"],
            "placeholder": "un nombre",
            "acceptees": ["5813", "5813,0", "0,9*5570+800"],
            "refusees": ["5570", "6013", "6031,7", "5300"],
            "explication": r"""L'indice est le rang : `u[3]` est $u_3 = 0{,}9 \times 5\,570 + 800 = 5\,013 + 800$.

::: resultat
`u[3]` vaut $5\,813$.
:::

::: attention Erreur fréquente
Répondre $5\,570$, qui est `u[2]` : le premier terme a l'indice $0$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Sortie de la boucle",
            "partie": "Listes et suites",
            "enonce": r"Quand le programme s'arrête, `u[-2]` est inférieur ou égal à $7\,000$.",
            "reponse": True,
            "explication": r"""La boucle a fait un tour de plus pour ajouter `u[-1]` : au début de ce tour, le dernier terme était `u[-2]`, et le test `u[-1] <= 7000` était vrai.

::: resultat
Vrai : `u[-2]` $\le 7\,000 <$ `u[-1]`.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Forme explicite",
            "partie": "Listes et suites",
            "enonce": r"Remettre dans l'ordre la démonstration de la formule explicite de $u_n$.",
            "etapes": [
                r"On pose $v_n = u_n - 8\,000$.",
                r"$v_{n+1} = 0{,}9\,u_n + 800 - 8\,000 = 0{,}9\,(u_n - 8\,000) = 0{,}9\,v_n$.",
                r"$(v_n)$ est géométrique de raison $0{,}9$, de premier terme $v_0 = -3\,000$.",
                r"Donc $u_n = 8\,000 - 3\,000 \times 0{,}9^n$.",
            ],
            "explication": r"""Méthode : la suite auxiliaire $v_n = u_n - \ell$, où $\ell = 8\,000$ est la solution de $\ell = 0{,}9\,\ell + 800$, est géométrique.

::: resultat
$u_n = 8\,000 - 3\,000 \times 0{,}9^n$.
:::

::: attention Erreur fréquente
Écrire $v_0 = 3\,000$ : $v_0 = u_0 - 8\,000 = 5\,000 - 8\,000 = -3\,000$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Seuil",
            "partie": "Listes et suites",
            "enonce": r"Quel nombre le programme affiche-t-il ?",
            "nature": "nombre",
            "reponses": ["11"],
            "placeholder": "un nombre",
            "acceptees": ["11"],
            "refusees": ["12", "10", "7000", "10,43"],
            "explication": r"""On cherche le premier rang $n$ tel que $u_n > 7\,000$, c'est-à-dire $8\,000 - 3\,000 \times 0{,}9^n > 7\,000$ :

$$
\begin{aligned}
u_n \gt 7\,000 &\iff 0{,}9^n \lt \tfrac{1}{3} \\
&\iff n \ln(0{,}9) \lt \ln\left(\tfrac{1}{3}\right) \\
&\iff n \gt \frac{\ln(1/3)}{\ln(0{,}9)} \approx 10{,}43
\end{aligned}
$$

(le sens change à la dernière étape car $\ln(0{,}9) < 0$). Le tableau d'exécution le confirme : $u_{10} \approx 6\,953{,}96$ et $u_{11} \approx 7\,058{,}57$.

::: resultat
Le programme affiche $11$ : il faut $11$ mois pour dépasser $7\,000$ abonnés.
:::

::: attention Erreur fréquente
Afficher `len(u)` ($12$) au lieu de `len(u) - 1`, ou arrondir $10{,}43$ à $10$ : le rang est le premier entier **supérieur**.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Liste en compréhension",
            "partie": "Générer une liste",
            "enonce": r"Quelle liste en compréhension contient les mêmes termes que `u` à la fin du programme (aux arrondis de calcul près) ?",
            "choix": [
                r"`[8000 - 3000 * 0.9**n for n in range(12)]`",
                r"`[8000 - 3000 * 0.9**n for n in range(11)]`",
                r"`[8000 - 3000 * 0.9**n for n in range(1, 12)]`",
                r"`[8000 - 3000 * 0.9 * n for n in range(12)]`",
            ],
            "bonne": 0,
            "explication": r"""À la fin, `u` contient les $12$ termes $u_0$ à $u_{11}$ : il faut $n$ de $0$ à $11$, soit `range(12)`, et la puissance `0.9**n`.

::: resultat
`[8000 - 3000 * 0.9**n for n in range(12)]`.
:::

::: attention Erreur fréquente
Écrire `range(11)` (il manque $u_{11}$) ou `range(1, 12)` (il manque $u_0$).
:::""",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Liste des différences",
            "partie": "Ajouter, supprimer, parcourir",
            "enonce": r"""À la fin, on exécute :

```python
d = [u[i+1] - u[i] for i in range(len(u) - 1)]
```

Cocher les affirmations **vraies**.""",
            "choix": [
                r"`d` contient $11$ éléments.",
                r"Tous les éléments de `d` sont positifs : la suite semble croissante.",
                r"`d[0]` vaut $5\,300$.",
                r"Chaque élément de `d` vaut $0{,}9$ fois le précédent.",
                r"`max(d)` est le dernier élément de `d`.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- `u` a $12$ éléments, donc $11$ différences.
- $u_{n+1} - u_n = 300 \times 0{,}9^n > 0$.
- Faux : `d[0]` $= u_1 - u_0 = 300$ ($5\,300$ est `u[1]`).
- Vrai : $u_{n+2} - u_{n+1} = 0{,}9\,(u_{n+1} - u_n)$.
- Faux : les différences diminuent, le plus grand élément est `d[0]`.

::: resultat
Vraies : $11$ éléments, tous positifs, et chacun vaut $0{,}9$ fois le précédent.
:::

::: attention Erreur fréquente
Confondre une différence $u_{n+1} - u_n$ et un terme $u_{n+1}$.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Filtrer une liste",
            "partie": "Ajouter, supprimer, parcourir",
            "enonce": r"Combien d'éléments contient la liste `[x for x in u if x > 6000]` ?",
            "nature": "nombre",
            "reponses": ["8"],
            "placeholder": "un nombre",
            "acceptees": ["8", "11-4+1"],
            "refusees": ["7", "4", "12", "9"],
            "explication": r"""$u_3 = 5\,813 \le 6\,000$ et $u_4 \approx 6\,031{,}7 > 6\,000$. La suite est croissante : les termes supérieurs à $6\,000$ sont $u_4$, $u_5$, …, $u_{11}$.

$$11 - 4 + 1 = 8$$

::: resultat
La liste filtrée contient $8$ éléments.
:::

::: attention Erreur fréquente
Compter $11 - 4 = 7$ : de $u_4$ à $u_{11}$ inclus, il y a $8$ termes.
:::""",
        },
    ],
}
