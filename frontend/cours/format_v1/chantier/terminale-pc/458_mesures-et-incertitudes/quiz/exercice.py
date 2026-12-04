# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Mesures et incertitudes » (notion 458).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Pointeur laser annoncé à 650 nm, fentes d'Young : 9 mesures de L = 10 i, dont 52,4 mm aberrante (11 interfranges) ;
moyenne des 8 autres 47,45 mm, s = 0,41 mm, u(L) = 0,145 mm, u(i) = 0,015 mm ; a = 0,200 mm ± 0,005 mm (fabricant,
u = 0,0029 mm) ; D = 1,500 m au mètre ruban gradué au cm (u = 0,003 m) ; λ = a i / D ≈ 632,7 nm ; u(λ)/λ ≈ 1,50 %,
u(λ) ≈ 9,5 nm, l'écart a domine ; λ = (632,7 ± 9,5) nm ; z ≈ 1,8 avec 650 nm : compatible ; avec u/3, z ≈ 5,5.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la longueur d'onde d'un laser",
    "intro": "Une épreuve type bac en 9 questions : valeur aberrante, moyenne, types d'incertitude, interfrange, longueur d'onde, incertitude composée, écriture du résultat et comparaison à la valeur annoncée.",
    "duree": 25,
    "parties": [
        "La variabilité de la mesure",
        "L’incertitude-type",
        "Écrire un résultat",
        "Incertitude-type composée",
        "Comparer à une valeur de référence",
    ],
    "contexte": r"""Le fabricant d'un pointeur laser rouge annonce une longueur d'onde de $650\ \mathrm{nm}$. Pour la vérifier, des élèves éclairent deux fentes fines et observent des franges d'interférences sur un écran (figure).

- **Fentes** : écart $a = 0{,}200\ \mathrm{mm}$, avec une précision de $\pm\, 0{,}005\ \mathrm{mm}$ indiquée par le fabricant.
- **Distance fentes-écran** : $D = 1{,}500\ \mathrm{m}$, lue une fois sur un mètre ruban gradué au centimètre.
- **Mesures** : neuf groupes mesurent la largeur $L$ de dix interfranges ($L = 10\,i$), en millimètres : $47{,}2$ ; $47{,}8$ ; $46{,}9$ ; $52{,}4$ ; $47{,}5$ ; $48{,}1$ ; $47{,}4$ ; $47{,}0$ ; $47{,}7$.
- **Relation** : la longueur d'onde vaut $\lambda = \dfrac{a\,i}{D}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Valeur aberrante",
            "partie": "La variabilité de la mesure",
            "enonce": r"Avant tout calcul, faut-il écarter une des neuf mesures de $L$ ?",
            "choix": [
                r"Oui, $52{,}4\ \mathrm{mm}$ : elle est très éloignée des autres ; ce groupe a sans doute mesuré onze interfranges au lieu de dix.",
                r"Oui, $46{,}9\ \mathrm{mm}$ : c'est la plus petite valeur de la série.",
                r"Oui, $48{,}1\ \mathrm{mm}$ et $46{,}9\ \mathrm{mm}$ : ce sont les deux valeurs extrêmes.",
                r"Non : une mesure ne doit jamais être écartée.",
            ],
            "bonne": 0,
            "explication": r"""1. **Examiner la série** : huit valeurs sont comprises entre $46{,}9$ et $48{,}1\ \mathrm{mm}$ ; $52{,}4\ \mathrm{mm}$ est à plus de $4\ \mathrm{mm}$ de toutes les autres (figure).
2. **Chercher la cause** : $\dfrac{52{,}4}{11} \approx 4{,}76\ \mathrm{mm}$, très proche de l'interfrange des autres groupes ($\approx 4{,}75\ \mathrm{mm}$) : ce groupe a compté onze interfranges.
3. **Décider** : on écarte $52{,}4\ \mathrm{mm}$ **en le justifiant** ; les valeurs extrêmes des huit autres relèvent de la dispersion normale et sont conservées.

::: resultat
On écarte $52{,}4\ \mathrm{mm}$, erreur de comptage probable (onze interfranges) ; on garde les huit autres mesures.
:::

::: attention Erreur fréquente
Supprimer les valeurs extrêmes pour « resserrer » la série : cela sous-estime la dispersion. On n'écarte qu'une valeur aberrante, avec une raison expérimentale.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Moyenne de la série",
            "partie": "La variabilité de la mesure",
            "enonce": r"Calculer la moyenne $\bar{L}$ des huit mesures retenues, en millimètres.",
            "nature": "nombre",
            "reponses": ["47.45"],
            "placeholder": "en mm",
            "tolerance": 0.02,
            "acceptees": ["47,45", "47.45", "47,450"],
            "refusees": ["48", "4.745", "379.6", "47.9"],
            "explication": r"""1. **Somme** : $47{,}2 + 47{,}8 + 46{,}9 + 47{,}5 + 48{,}1 + 47{,}4 + 47{,}0 + 47{,}7 = 379{,}6\ \mathrm{mm}$.
2. **Moyenne** : $\bar{L} = \dfrac{379{,}6}{8} = 47{,}45\ \mathrm{mm}$ (figure).
3. **Contrôle** : la moyenne se place au milieu du nuage des huit valeurs. Avec la valeur aberrante, on aurait trouvé $\dfrac{432{,}0}{9} = 48{,}0\ \mathrm{mm}$, une moyenne tirée vers le haut.

::: resultat
$\bar{L} = 47{,}45\ \mathrm{mm}$, donc $i = \dfrac{\bar{L}}{10} = 4{,}745\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Garder la valeur aberrante ($48{,}0\ \mathrm{mm}$) ou diviser par $9$ au lieu de $8$ après l'avoir écartée.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Évaluer chaque incertitude",
            "partie": "L’incertitude-type",
            "enonce": r"Associer chaque grandeur à la façon d'évaluer son incertitude-type.",
            "gauche": [
                r"La largeur $L$ : huit mesures indépendantes",
                r"L'écart $a$ des fentes : précision $\pm\, 0{,}005\ \mathrm{mm}$ du fabricant",
                r"La distance $D$ : une lecture sur un mètre ruban gradué au centimètre",
                r"L'interfrange $i = \dfrac{L}{10}$",
            ],
            "droite": [
                r"Type A : $u(\bar{L}) = \dfrac{s}{\sqrt{8}}$",
                r"Type B : $u(a) = \dfrac{0{,}005}{\sqrt{3}} \approx 0{,}0029\ \mathrm{mm}$",
                r"Type B : $u(D) = \dfrac{1\ \mathrm{cm}}{\sqrt{12}} \approx 0{,}3\ \mathrm{cm}$",
                r"$u(i) = \dfrac{u(\bar{L})}{10}$",
            ],
            "explication": r"""1. **$L$** : série de mesures répétées : type A, $u(\bar{L}) = \dfrac{s}{\sqrt{n}}$ avec $n = 8$.
2. **$a$** : précision $\pm\, a$ donnée par le fabricant : type B, divisée par $\sqrt{3}$.
3. **$D$** : une seule lecture sur un appareil gradué : type B, graduation divisée par $\sqrt{12}$, soit $0{,}003\ \mathrm{m}$.
4. **$i$** : $i$ est $L$ divisée par le nombre exact $10$ : son incertitude est aussi divisée par $10$.

::: resultat
$L$ → type A ; $a$ → $\dfrac{0{,}005}{\sqrt{3}}$ ; $D$ → $\dfrac{1\ \mathrm{cm}}{\sqrt{12}}$ ; $i$ → $\dfrac{u(\bar{L})}{10}$.
:::

::: attention Erreur fréquente
Utiliser $\sqrt{12}$ pour une précision donnée par le fabricant, ou $\sqrt{3}$ pour une graduation. Le facteur $10$ de $i = \dfrac{L}{10}$ est un nombre exact : il n'apporte aucune incertitude.
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Incertitude sur l'interfrange",
            "partie": "L’incertitude-type",
            "enonce": r"La calculatrice donne, pour les huit mesures retenues, un écart-type $s = 0{,}41\ \mathrm{mm}$. Quelle est l'incertitude-type sur l'interfrange $i$, arrondie par excès ?",
            "choix": [
                r"$0{,}015\ \mathrm{mm}$",
                r"$0{,}15\ \mathrm{mm}$",
                r"$0{,}041\ \mathrm{mm}$",
                r"$0{,}0051\ \mathrm{mm}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Incertitude sur $\bar{L}$** : type A, $u(\bar{L}) = \dfrac{0{,}41}{\sqrt{8}} \approx 0{,}145\ \mathrm{mm}$.
2. **Incertitude sur $i$** : $u(i) = \dfrac{u(\bar{L})}{10} \approx 0{,}0145\ \mathrm{mm}$.
3. **Arrondi par excès** : $u(i) = 0{,}015\ \mathrm{mm}$.
4. **Intérêt de la méthode** : mesurer dix interfranges d'un coup divise l'incertitude sur $i$ par $10$ par rapport à une mesure de lecture équivalente sur un seul interfrange.

::: resultat
$u(i) \approx 0{,}015\ \mathrm{mm}$, pour $i = 4{,}745\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Oublier de diviser par $10$ ($0{,}15$, qui est $u(\bar{L})$), diviser $s$ par $10$ sans le diviser par $\sqrt{8}$ ($0{,}041$), ou diviser par $8$ au lieu de $\sqrt{8}$ ($0{,}0051$).
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Longueur d'onde",
            "partie": "Incertitude-type composée",
            "enonce": r"Calculer la longueur d'onde $\lambda = \dfrac{a\,i}{D}$, en nanomètres, avec $i = 4{,}745\ \mathrm{mm}$.",
            "nature": "nombre",
            "reponses": ["633"],
            "placeholder": "en nm",
            "tolerance": 1,
            "acceptees": ["633", "632,7", "632.7", "632,67"],
            "refusees": ["6327", "0.633", "63.3", "650"],
            "explication": r"""1. **Unités** : $a = 0{,}200 \times 10^{-3}\ \mathrm{m}$, $i = 4{,}745 \times 10^{-3}\ \mathrm{m}$, $D = 1{,}500\ \mathrm{m}$.
2. **Calcul** : $\lambda = \dfrac{0{,}200 \times 10^{-3} \times 4{,}745 \times 10^{-3}}{1{,}500} \approx 6{,}327 \times 10^{-7}\ \mathrm{m}$.
3. **Conversion** : $1\ \mathrm{nm} = 10^{-9}\ \mathrm{m}$, donc $\lambda \approx 632{,}7\ \mathrm{nm}$, dans le rouge.

::: resultat
$\lambda \approx 633\ \mathrm{nm}$ (plus précisément $632{,}7\ \mathrm{nm}$ avant l'écriture finale).
:::

::: attention Erreur fréquente
Utiliser $L$ au lieu de $i$ (résultat dix fois trop grand, $6\,327\ \mathrm{nm}$) ou oublier de convertir les millimètres en mètres.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Incertitude composée",
            "partie": "Incertitude-type composée",
            "enonce": r"On retient $u(a) = 0{,}0029\ \mathrm{mm}$, $u(i) = 0{,}015\ \mathrm{mm}$ et $u(D) = 0{,}003\ \mathrm{m}$. Calculer l'incertitude-type $u(\lambda)$, en nanomètres, à l'aide de la relation fournie : $\dfrac{u(\lambda)}{\lambda} = \sqrt{\left(\dfrac{u(a)}{a}\right)^2 + \left(\dfrac{u(i)}{i}\right)^2 + \left(\dfrac{u(D)}{D}\right)^2}$.",
            "nature": "nombre",
            "reponses": ["9.5"],
            "placeholder": "en nm",
            "tolerance": 0.6,
            "acceptees": ["9,5", "9.5", "9,47", "10"],
            "refusees": ["12.4", "0.015", "1.5", "0.0095"],
            "explication": r"""1. **Incertitudes relatives** : $\dfrac{0{,}0029}{0{,}200} = 1{,}45\ \%$ ; $\dfrac{0{,}015}{4{,}745} \approx 0{,}32\ \%$ ; $\dfrac{0{,}003}{1{,}500} = 0{,}20\ \%$.
2. **Combinaison** : $\dfrac{u(\lambda)}{\lambda} = \sqrt{1{,}45^2 + 0{,}32^2 + 0{,}20^2}\ \% \approx 1{,}50\ \%$.
3. **Incertitude absolue** : $u(\lambda) \approx 0{,}0150 \times 632{,}7 \approx 9{,}5\ \mathrm{nm}$.
4. **Source dominante** : l'écart $a$ des fentes ; les mesures de $L$ et de $D$ comptent peu (figure).

::: resultat
$u(\lambda) \approx 9{,}5\ \mathrm{nm}$ (environ $10\ \mathrm{nm}$ avec un seul chiffre significatif).
:::

::: attention Erreur fréquente
Additionner les incertitudes relatives ($1{,}97\ \%$, soit $12{,}4\ \mathrm{nm}$) ou répondre l'incertitude relative ($1{,}5\ \%$) au lieu de l'incertitude-type en nanomètres.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Écrire le résultat",
            "partie": "Écrire un résultat",
            "enonce": r"On garde deux chiffres significatifs pour l'incertitude. Quelle écriture du résultat est correcte ?",
            "choix": [
                r"$\lambda = (632{,}7 \pm 9{,}5)\ \mathrm{nm}$",
                r"$\lambda = (632{,}67 \pm 9{,}5)\ \mathrm{nm}$",
                r"$\lambda = (632{,}7 \pm 9{,}4)\ \mathrm{nm}$",
                r"$\lambda = (633 \pm 9{,}47)\ \mathrm{nm}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Incertitude** : $u(\lambda) \approx 9{,}47\ \mathrm{nm}$, arrondie **par excès** à deux chiffres significatifs : $9{,}5\ \mathrm{nm}$.
2. **Valeur** : arrondie à la même décimale, les dixièmes : $632{,}67 \to 632{,}7\ \mathrm{nm}$.
3. **Écriture** : $\lambda = (632{,}7 \pm 9{,}5)\ \mathrm{nm}$.

::: resultat
$\lambda = (632{,}7 \pm 9{,}5)\ \mathrm{nm}$.
:::

::: attention Erreur fréquente
Laisser des décimales en trop sur la valeur ($632{,}67$) ou sur l'incertitude ($9{,}47$), ou arrondir l'incertitude par défaut ($9{,}4$), ce qui la sous-estime.
:::""",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Comparer à la valeur annoncée",
            "partie": "Comparer à une valeur de référence",
            "enonce": r"Le résultat $\lambda = (632{,}7 \pm 9{,}5)\ \mathrm{nm}$ est compatible avec la longueur d'onde de $650\ \mathrm{nm}$ annoncée par le fabricant.",
            "reponse": True,
            "explication": r"""1. **Écart** : $|632{,}7 - 650| = 17{,}3\ \mathrm{nm}$.
2. **Écart normalisé** : $z = \dfrac{17{,}3}{9{,}5} \approx 1{,}8$.
3. **Conclusion** : $z \le 2$ : la valeur annoncée se trouve dans l'intervalle $632{,}7 \pm 2 \times 9{,}5$, de $613{,}7$ à $651{,}7\ \mathrm{nm}$ (figure). Le résultat est compatible, mais de justesse.

::: resultat
Vrai : $z \approx 1{,}8 \le 2$.
:::

::: attention Erreur fréquente
Conclure « non compatible » parce que $633 \ne 650$ : deux valeurs ne sont jamais rigoureusement égales ; c'est l'écart rapporté à l'incertitude qui compte.
:::""",
            "figure_corrige": "x8_corrige",
        },
        {
            "id": "x9",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Améliorer la mesure",
            "partie": "Comparer à une valeur de référence",
            "enonce": r"Les élèves veulent une conclusion plus nette. Quelles affirmations sont exactes ?",
            "choix": [
                r"La contribution dominante à $u(\lambda)$ vient de l'écart $a$ des fentes.",
                r"Doubler le nombre de mesures de $L$ réduirait nettement $u(\lambda)$.",
                r"Des fentes dont l'écart est connu à $\pm\, 0{,}001\ \mathrm{mm}$ réduiraient nettement $u(\lambda)$.",
                r"Si $u(\lambda)$ était divisée par $3$ sans que $\lambda$ change, le résultat deviendrait incompatible avec $650\ \mathrm{nm}$.",
                r"Une erreur systématique sur $D$ apparaîtrait dans l'écart-type des mesures de $L$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Contribution dominante** : exact ; $1{,}45\ \%$ pour $a$, contre $0{,}32\ \%$ pour $i$ et $0{,}20\ \%$ pour $D$.
2. **Plus de mesures de $L$** : faux ; seule la petite contribution de $i$ diminuerait, et $u(\lambda)$ resterait voisine de $9{,}4\ \mathrm{nm}$.
3. **Fentes plus précises** : exact ; avec $\pm\, 0{,}001\ \mathrm{mm}$, $\dfrac{u(a)}{a} \approx 0{,}29\ \%$ et $u(\lambda)$ tomberait vers $3\ \mathrm{nm}$.
4. **Incertitude divisée par $3$** : exact ; $z = \dfrac{17{,}3}{9{,}47 / 3} \approx 5{,}5 > 2$ (figure) : il faudrait alors chercher une erreur systématique, ou douter de la valeur annoncée.
5. **Erreur sur $D$** : faux ; une erreur sur $D$ décale le résultat sans disperser les mesures de $L$ : l'écart-type ne la révèle pas.

::: resultat
Exactes : $a$ domine ; des fentes plus précises réduiraient nettement $u(\lambda)$ ; avec une incertitude trois fois plus petite, $z \approx 5{,}5$ et le résultat ne serait plus compatible.
:::

::: attention Erreur fréquente
Multiplier les mesures de la grandeur la mieux connue : pour améliorer un résultat, on agit sur la **source dominante** d'incertitude.
:::""",
            "figure_corrige": "x9_corrige",
        },
    ],
}
