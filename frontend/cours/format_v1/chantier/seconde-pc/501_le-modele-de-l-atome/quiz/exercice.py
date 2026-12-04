# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Le modèle de l'atome » (physique-chimie Seconde, notion 501).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Les glaces de l'Antarctique : oxygène 16 et oxygène 18 ; composition de 18O (8 p, 10 n, 8 e) ; isotopes ;
masse d'un atome d'oxygène 18 (18 × 1,67e-27 = 3,01e-26 kg) ; configuration 1s2 2s2 2p4 (8 électrons, pas 18) ;
position (période 2, colonne 16, 6 électrons de valence, bloc p) ; rayons 6,0e-11 m et 3,0e-15 m → rapport 2,0e4,
bille de 2 mm → atome de 40 m ; soufre sous l'oxygène ; programme Python des deux isotopes.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La constitution de l’atome",
    "Masse et taille de l’atome",
    "L’élément chimique",
    "Le cortège électronique",
    "Le tableau périodique",
    "Écrire une configuration électronique avec Python",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'oxygène des glaces de l'Antarctique",
    "intro": "Une épreuve en 8 questions : composition d'un noyau, isotopes, masse et taille, configuration électronique, tableau périodique et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""L'eau des glaces de l'Antarctique contient deux sortes principales d'atomes d'oxygène : l'oxygène 16, $^{16}_{8}\text{O}$, et l'oxygène 18, $^{18}_{8}\text{O}$. Leur proportion dans une couche de glace renseigne sur la température de l'époque où la neige est tombée : en forant des carottes de glace (figure), les glaciologues reconstituent ainsi le climat passé.

Données : masse d'un nucléon $m_{\text{n}} = 1{,}67 \times 10^{-27}$ kg ; rayon de l'atome d'oxygène $r_{\text{a}} \approx 6{,}0 \times 10^{-11}$ m ; rayon de son noyau $r_{\text{n}} \approx 3{,}0 \times 10^{-15}$ m.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Composition d'un atome",
            "partie": _I,
            "enonce": r"Quelle est la composition de l'atome d'oxygène 18, $^{18}_{8}\text{O}$ ?",
            "choix": [
                "$8$ protons, $10$ neutrons et $8$ électrons",
                "$8$ protons, $18$ neutrons et $8$ électrons",
                "$10$ protons, $8$ neutrons et $10$ électrons",
                "$18$ protons, $8$ neutrons et $18$ électrons",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire l'écriture** : en bas, $Z = 8$, le nombre de protons ; en haut, $A = 18$, le nombre de nucléons.
2. **Les neutrons** : $N = A - Z = 18 - 8 = 10$ (figure).
3. **Les électrons** : l'atome est électriquement neutre ; il a autant d'électrons que de protons, soit $8$.

::: resultat
L'atome d'oxygène 18 contient $8$ protons, $10$ neutrons et $8$ électrons.
:::

::: attention Erreur fréquente
Prendre $A = 18$ pour le nombre de neutrons : $A$ compte **tous** les nucléons, protons compris ; il faut retrancher $Z$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Isotopes",
            "partie": _III,
            "enonce": r"L'oxygène 16 et l'oxygène 18 sont deux isotopes de l'élément oxygène.",
            "reponse": True,
            "explication": r"""1. **Comparer les numéros atomiques** : les deux noyaux ont $Z = 8$, donc $8$ protons ; ils appartiennent au même élément, l'oxygène.
2. **Comparer les nombres de masse** : $A = 16$ et $A = 18$ ; ils ont $8$ et $10$ neutrons (figure).
3. **Conclure** : même $Z$, $A$ différents, ce sont des isotopes.

::: resultat
Vrai : ce sont deux isotopes de l'oxygène.
:::

::: attention Erreur fréquente
Croire que des isotopes sont des éléments différents parce que leurs masses diffèrent : l'élément est fixé par $Z$ seul ; seul le nombre de neutrons change.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse d'un atome",
            "partie": _II,
            "enonce": r"Calculer la masse d'un atome d'oxygène 18. Écrire le résultat sous la forme $m = \ldots \times 10^{-26}$ kg et saisir le nombre qui précède $\times 10^{-26}$, arrondi au centième.",
            "nature": "nombre",
            "reponses": ["3,01"],
            "acceptees": ["3,01", "3,006"],
            "refusees": ["2,67", "1,34", "1,67", "30,1", "0,301"],
            "tolerance": 0.01,
            "unite": "× 10⁻²⁶ kg",
            "placeholder": "masse (× 10⁻²⁶ kg)",
            "explication": r"""1. **La relation** : la masse des électrons est négligeable, donc $m_{\text{atome}} \approx A \times m_{\text{n}}$.
2. **Le calcul** : $m = 18 \times 1{,}67 \times 10^{-27} = 30{,}06 \times 10^{-27}$ kg (figure).
3. **L'écriture scientifique** : $30{,}06 \times 10^{-27} = 3{,}006 \times 10^{-26} \approx 3{,}01 \times 10^{-26}$ kg.

::: resultat
$m \approx 3{,}01 \times 10^{-26}$ kg.
:::

::: attention Erreur fréquente
Multiplier par $Z = 8$ ou par $N = 10$ : la masse du noyau compte **tous** ses nucléons, $A = 18$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Configuration électronique",
            "partie": _IV,
            "enonce": r"Quelle est la configuration électronique de l'atome d'oxygène 18 ?",
            "choix": [
                "$1s^2\\,2s^2\\,2p^4$",
                "$1s^2\\,2s^2\\,2p^6\\,3s^2\\,3p^6$",
                "$1s^2\\,2s^2\\,2p^6$",
                "$1s^2\\,2s^6$",
            ],
            "bonne": 0,
            "explication": r"""1. **Compter les électrons** : un atome en a $Z$, ici $8$ ; le nombre de masse $A = 18$ n'intervient pas.
2. **Remplir dans l'ordre** : $2$ électrons dans $1s$, $2$ dans $2s$, et les $4$ restants dans $2p$ (figure).
3. **Vérifier** : $2 + 2 + 4 = 8$ ; aucune sous-couche ne dépasse sa capacité ($2$ pour $s$, $6$ pour $p$).

::: resultat
$1s^2\,2s^2\,2p^4$, la même que celle de l'oxygène 16.
:::

::: attention Erreur fréquente
Placer $A = 18$ électrons : la configuration ne dépend que de $Z$ ; deux isotopes ont exactement la même configuration électronique.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Position dans le tableau",
            "partie": _V,
            "enonce": r"Associer chaque caractéristique de l'oxygène à sa valeur.",
            "gauche": [
                "sa période",
                "sa colonne",
                "son nombre d'électrons de valence",
                "son bloc",
            ],
            "droite": [
                "$2$",
                "$16$",
                "$6$",
                "bloc p",
            ],
            "explication": r"""1. **La période** : la couche externe de $1s^2\,2s^2\,2p^4$ est $n = 2$ ; l'oxygène est dans la deuxième période.
2. **Les électrons de valence et la colonne** : la couche $n = 2$ porte $2 + 4 = 6$ électrons ; la colonne vaut $6 + 10 = 16$ (figure).
3. **Le bloc** : la configuration se termine par une sous-couche $p$ : bloc p.

::: resultat
Période $2$ ; colonne $16$ ; $6$ électrons de valence ; bloc p.
:::

::: attention Erreur fréquente
Compter seulement les $4$ électrons de $2p$ : les électrons de valence sont tous ceux de la couche externe, $2s$ **et** $2p$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un atome presque vide",
            "partie": _II,
            "enonce": r"À l'aide des rayons donnés, calculer le rapport $\dfrac{r_{\text{a}}}{r_{\text{n}}}$. Si le noyau d'oxygène était une bille de $2$ mm de rayon, quel serait le rayon de l'atome, en mètres ?",
            "nature": "nombre",
            "reponses": ["40"],
            "acceptees": ["40", "40,0"],
            "refusees": ["0,04", "4000", "20", "400", "4"],
            "tolerance": 0.5,
            "unite": "m",
            "placeholder": "rayon de l'atome",
            "explication": r"""1. **Le rapport** : $\dfrac{r_{\text{a}}}{r_{\text{n}}} = \dfrac{6{,}0 \times 10^{-11}}{3{,}0 \times 10^{-15}} = 2{,}0 \times 10^{4}$ : l'atome est $20\,000$ fois plus grand que son noyau.
2. **L'agrandissement** : on garde le même rapport ; l'atome aurait un rayon de $2 \times 20\,000 = 40\,000$ mm (figure).
3. **Convertir** : $40\,000$ mm $= 40$ m, presque la longueur d'une piscine olympique, autour d'une bille de $2$ mm.

::: resultat
L'atome aurait un rayon d'environ $40$ m.
:::

::: attention Erreur fréquente
Oublier de convertir les millimètres : $40\,000$ mm, c'est $40$ m (et non $4\,000$ m) ; $1$ m $= 1\,000$ mm.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une même famille",
            "partie": _V,
            "enonce": r"Le soufre ($Z = 16$) est placé juste sous l'oxygène dans le tableau périodique. Que peut-on en déduire ?",
            "choix": [
                "Il a aussi $6$ électrons de valence, sur la couche $n = 3$ : ses propriétés chimiques sont voisines de celles de l'oxygène.",
                "Il a la même configuration électronique que l'oxygène.",
                "Il a $6$ électrons en tout.",
                "Il a $2$ électrons de valence de plus que l'oxygène.",
            ],
            "bonne": 0,
            "explication": r"""1. **La configuration du soufre** : $16$ électrons, $1s^2\,2s^2\,2p^6\,3s^2\,3p^4$ ; sa couche externe est $n = 3$ (troisième période).
2. **Les électrons de valence** : $2 + 4 = 6$, comme l'oxygène ($2s^2\,2p^4$) ; ils sont dans la même colonne, la $16$ (figure).
3. **Conclure** : même colonne, même nombre d'électrons de valence, donc même famille et propriétés chimiques voisines ; seules les couches externes diffèrent ($n = 2$ et $n = 3$).

::: resultat
Le soufre a lui aussi $6$ électrons de valence : il appartient à la même famille que l'oxygène.
:::

::: attention Erreur fréquente
Confondre « même colonne » et « même configuration » : le soufre a $8$ électrons de plus que l'oxygène ; seule la **structure** de la couche externe ($s^2\,p^4$) est la même.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les deux isotopes avec Python",
            "partie": _VI,
            "enonce": r"""On compare les deux isotopes avec le programme suivant.

```python
m_n = 1.67e-27
for A in [16, 18]:
    N = A - 8
    m = A * m_n
    print(A, N, round(m / 1e-26, 2))
```

Cocher les affirmations vraies.""",
            "choix": [
                "La variable `N` contient le nombre d'électrons de l'atome.",
                "Le programme affiche deux lignes.",
                "La première ligne affichée est `16 8 2.67`.",
                "Les deux isotopes ont la même masse, car ils ont le même nombre de protons.",
                "Le nombre `8` de la ligne `N = A - 8` est le numéro atomique de l'oxygène.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **La boucle** : `A` prend les valeurs $16$ puis $18$ ; deux passages, deux lignes (vrai).
2. **Les calculs** : `N = A - 8` retranche $Z = 8$ (vrai) et donne le nombre de **neutrons**, pas d'électrons (faux) ; pour $A = 16$ : $N = 8$ et $16 \times 1{,}67 \times 10^{-27} = 2{,}67 \times 10^{-26}$ kg, d'où `16 8 2.67` (vrai) (figure).
3. **Les masses** : la seconde ligne est `18 10 3.01` ; l'oxygène 18 est plus lourd, car son noyau a deux neutrons de plus (faux).

::: resultat
Vraies : le programme affiche deux lignes ; la première est `16 8 2.67` ; le `8` de `N = A - 8` est le numéro atomique de l'oxygène.
:::

::: attention Erreur fréquente
Penser que des isotopes ont la même masse : ils ont le même nombre de protons, mais pas le même nombre de neutrons ; leur masse diffère d'environ $2$ nucléons.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
