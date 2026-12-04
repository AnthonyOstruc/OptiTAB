# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Représenter algébriquement et graphiquement les fonctions » (notion 172).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un artisan fabrique et vend x centaines de bougies (0 < x ≤ 8) : coût C(x) = x² + 3x + 6 et recette R(x) = 10x
(centaines d'euros), bénéfice B(x) = R(x) − C(x) = (x − 1)(6 − x), coût moyen M(x) = C(x)/x (euros par bougie).
C(2) = 16 → 1 600 € ; E(4 ; 40) hors de la courbe (C(4) = 34) ; C(x) = R(x) ⟺ x ∈ {1 ; 6} ; B(x) > 0 ⟺ 1 < x < 6 ;
M(x) = 8 ⟺ x ∈ {2 ; 3} ; modélisation du bénéfice ; balayage de M(x) ≤ 9 → 1,3 ; bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Image, antécédent, ensemble de définition",
    "Courbe représentative",
    "Résolution graphique d’équations et d’inéquations",
    "Pour aller plus loin : fonctions paires et impaires",
    "Résolution algébrique avec un tableau de signes",
    "Équations et inéquations quotients",
    "Modéliser une situation par une fonction",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'atelier de bougies",
    "intro": "Une épreuve en 8 questions : image, point d'une courbe, lecture graphique, tableau de signes, équation quotient, modélisation, balayage, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _V, _VI, _VII, _VIII],
    "contexte": r"""Un artisan fabrique et vend des bougies. On note $x$ le nombre de centaines de bougies fabriquées et vendues dans le mois, avec $0 \lt x \le 8$. Le coût de fabrication, en centaines d'euros, est $C(x) = x^2 + 3x + 6$ ; la recette, en centaines d'euros, est $R(x) = 10x$ (une bougie est vendue $10$ €). Le bénéfice est $B(x) = R(x) - C(x)$ et le coût moyen d'une bougie, en euros, est $M(x) = \dfrac{C(x)}{x}$. Les courbes de $C$ et de $R$ sont tracées ci-dessous (figure).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le coût de fabrication",
            "partie": _I,
            "enonce": r"Quel est le coût de fabrication de $200$ bougies ?",
            "choix": [r"$1\,600$ €", r"$16$ €", r"$1\,300$ €", r"$1\,000$ €"],
            "bonne": 0,
            "explication": r"""1. **Traduire** : $200$ bougies, c'est $x = 2$ centaines.
2. **Image** : $C(2) = 2^2 + 3 \times 2 + 6 = 4 + 6 + 6 = 16$.
3. **Unité** : $C$ s'exprime en centaines d'euros : $16$ centaines d'euros, soit $1\,600$ € (figure).

::: resultat
$C(2) = 16$ : $200$ bougies coûtent $1\,600$ € à fabriquer.
:::

::: attention Erreur fréquente
Oublier l'unité ($16$ €) ou calculer $3 + 6$ au lieu de $3 \times 2 + 6$ ($1\,300$ €) : on remplace chaque $x$ par $2$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un point de la courbe du coût",
            "partie": _II,
            "enonce": r"Le point $E(4\,;40)$ appartient à la courbe de $C$.",
            "reponse": False,
            "explication": r"""1. **Critère** : $E(4\,;40)$ est sur la courbe de $C$ si et seulement si $4$ est dans le domaine et $C(4) = 40$.
2. **Calcul** : $C(4) = 4^2 + 3 \times 4 + 6 = 16 + 12 + 6 = 34$.
3. **Conclusion** : $34 \neq 40$ : le point de la courbe d'abscisse $4$ est $(4\,;34)$ et $E$ est au-dessus (figure).

::: resultat
Faux : $C(4) = 34 \neq 40$.
:::

::: attention Erreur fréquente
Se contenter d'une lecture graphique : un point très proche de la courbe n'est pas forcément dessus ; on calcule l'image.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Coût et recette sur le graphique",
            "partie": _III,
            "enonce": r"Par lecture graphique, résoudre $C(x) = R(x)$. Quelle est la plus grande solution ?",
            "nature": "nombre",
            "reponses": ["6"],
            "acceptees": ["6"],
            "refusees": ["60", "1", "10", "8"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "plus grande solution",
            "explication": r"""1. **Méthode** : les solutions de $C(x) = R(x)$ sont les abscisses des points d'intersection des deux courbes.
2. **Lecture** : la parabole et la droite se coupent en $(1\,;10)$ et $(6\,;60)$ : les solutions sont $1$ et $6$.
3. **Confirmation par le calcul** : $x^2 + 3x + 6 = 10x \iff x^2 - 7x + 6 = 0 \iff (x - 1)(x - 6) = 0$ (figure).

::: resultat
$S = \{1\,;6\}$ : la plus grande solution est $6$.
:::

::: attention Erreur fréquente
Répondre $60$, l'ordonnée du point d'intersection : les solutions d'une équation se lisent sur l'axe des abscisses.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le signe du bénéfice",
            "partie": _V,
            "enonce": r"On a $B(x) = -x^2 + 7x - 6 = (x - 1)(6 - x)$. Le tableau de signes donne $B(x) \gt 0 \iff x \lt 1$ ou $x \gt 6$.",
            "reponse": False,
            "explication": r"""1. **Signe de $x - 1$** : il s'annule en $1$ et il est positif à droite de $1$ ($a = 1 \gt 0$).
2. **Signe de $6 - x$** : il s'annule en $6$ et il est négatif à droite de $6$ ($a = -1 \lt 0$).
3. **Règle des signes** : le produit est positif quand les deux facteurs ont le même signe, c'est-à-dire entre $1$ et $6$ (figure).

::: resultat
Faux : $B(x) \gt 0 \iff 1 \lt x \lt 6$.
:::

::: attention Erreur fréquente
Appliquer « signe $+$ à l'extérieur des valeurs d'annulation » sans regarder le facteur $6 - x$, dont le coefficient de $x$ est négatif.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le coût moyen d'une bougie",
            "partie": _VI,
            "enonce": r"Le coût moyen $M(x)$ est égal à $8$ € pour deux quantités. Quelle est la plus grande de ces deux valeurs de $x$ ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["2", "8", "5", "6"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "valeur de x",
            "explication": r"""1. **Valeur interdite** : $M(x) = \dfrac{x^2 + 3x + 6}{x}$ n'existe pas pour $x = 0$, déjà exclu par le domaine ${]0\,;8]}$.
2. **Équation** : pour $x \neq 0$, $\dfrac{x^2 + 3x + 6}{x} = 8 \iff x^2 + 3x + 6 = 8x \iff x^2 - 5x + 6 = 0$.
3. **Factorisation** : $(x - 2)(x - 3) = 0 \iff x = 2$ ou $x = 3$, deux valeurs du domaine (figure).

::: resultat
$x = 3$ (et $x = 2$) : le coût moyen est de $8$ € pour $200$ ou $300$ bougies.
:::

::: attention Erreur fréquente
Multiplier seulement un terme par $x$ : on multiplie les deux membres entiers, $x^2 + 3x + 6 = 8 \times x$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Modéliser le bénéfice",
            "partie": _VII,
            "enonce": r"On cherche les quantités pour lesquelles l'artisan réalise un bénéfice. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"La variable : $x$ centaines de bougies, avec $0 \lt x \le 8$",
                r"Le bénéfice : $B(x) = 10x - (x^2 + 3x + 6) = -x^2 + 7x - 6$",
                r"La traduction : on résout $B(x) \gt 0$, soit $(x - 1)(6 - x) \gt 0$",
                r"Le tableau de signes : $B(x) \gt 0 \iff 1 \lt x \lt 6$",
                r"La conclusion : un bénéfice entre $100$ et $600$ bougies, ces deux quantités exclues",
            ],
            "explication": r"""1. **Variable et domaine** : $x$ compte des centaines de bougies, avec $0 \lt x \le 8$.
2. **Expression** : $B(x) = R(x) - C(x) = -x^2 + 7x - 6$, que l'on factorise en $(x - 1)(6 - x)$ ; la question devient $B(x) \gt 0$.
3. **Résolution et contexte** : le tableau de signes donne $1 \lt x \lt 6$ ; en $x = 1$ et $x = 6$, $B(x) = 0$ : ni bénéfice ni perte (figure).

::: resultat
L'artisan réalise un bénéfice pour $1 \lt x \lt 6$, soit entre $100$ et $600$ bougies.
:::

::: attention Erreur fréquente
Oublier la parenthèse : $10x - x^2 + 3x + 6$ est faux ; on retranche tout le coût, $-(x^2 + 3x + 6) = -x^2 - 3x - 6$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un balayage pour le coût moyen",
            "partie": _III,
            "enonce": r"""Ce programme cherche, à partir de $100$ bougies, la première quantité (au dixième) pour laquelle le coût moyen est au plus $9$ € :

```python
def M(x):
    return (x**2 + 3*x + 6) / x

k = 10
while M(k / 10) > 9:
    k = k + 1
print(k / 10)
```

Qu'affiche le programme ?""",
            "choix": [r"$1{,}3$", r"$1{,}2$", r"$4{,}8$", r"$1{,}27$"],
            "bonne": 0,
            "explication": r"""1. **Tours de boucle** : $M(1) = 10$, $M(1{,}1) \approx 9{,}55$ et $M(1{,}2) = 9{,}2$ dépassent $9$ : $k$ augmente.
2. **Arrêt** : $M(1{,}3) = \dfrac{11{,}59}{1{,}3} \approx 8{,}92 \le 9$ : la boucle s'arrête pour $k = 13$.
3. **Affichage** : $\dfrac{13}{10} = 1{,}3$ (figure).

::: resultat
Le programme affiche $1{,}3$ : à partir de $130$ bougies, le coût moyen ne dépasse plus $9$ €.
:::

::: attention Erreur fréquente
Répondre $1{,}2$, la dernière valeur pour laquelle $M(x) \gt 9$ : la boucle avance encore d'un pas avant de s'arrêter.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur l'atelier",
            "partie": _VIII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le coût moyen $M(x)$ est défini pour $x = 0$",
                r"Pour $400$ bougies, le bénéfice est de $600$ €",
                r"$C(x) \le R(x)$ se lit aux points où la courbe de $C$ est au-dessus de la droite de $R$",
                r"$B(x) = 0 \iff x = 1$ ou $x = 6$",
                r"Le nombre $16$ a deux antécédents par $C$ sur ${]0\,;8]}$",
            ],
            "bonnes": [1, 3],
            "explication": r"""1. **Valeur interdite** : $M(0)$ demanderait une division par $0$ : faux.
2. **Bénéfice** : $B(4) = -16 + 28 - 6 = 6$ centaines d'euros, soit $600$ € : vrai.
3. **Lecture** : $C(x) \le R(x)$ correspond aux points où la courbe de $C$ est sous la droite de $R$ (ou la coupe) : faux (figure).
4. **Équation produit** : $(x - 1)(6 - x) = 0 \iff x = 1$ ou $x = 6$ : vrai.
5. **Antécédents de $16$** : $x^2 + 3x + 6 = 16 \iff (x + 5)(x - 2) = 0$ ; seul $2$ est dans ${]0\,;8]}$ : faux.

::: resultat
Vraies : bénéfice de $600$ € pour $400$ bougies ; $B(x) = 0 \iff x = 1$ ou $x = 6$.
:::

::: attention Erreur fréquente
Oublier le domaine imposé par la situation : $-5$ est solution de $C(x) = 16$, mais un nombre de bougies n'est pas négatif.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
