# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 260 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Q[(Id, k)] : k = rang de la question dans le corrigé.
SAUVEGARDE = "avant_transition_20261130"

RETIRES = {
    2690: "même démarche que 2704 (partie A) et 2692 : moyenne, médiane par les rangs et étendue d'un tableau d'effectifs",
    2691: "même démarche que 2703 : deux séries de même ordre de grandeur comparées par moyenne, médiane et étendue",
    2700: "même démarche que 2688 : moyenne pondérée par des coefficients, puis note à viser au dernier contrôle",
}

REMPLACE = [
    # ---------------------------------------------------------------- 2684
    (2684, "5. Construire un diagramme en barres représentant les effectifs.",
     "5. Construire un diagramme en barres représentant les effectifs (repère ci-dessus)."),
    (2684, r"""| Sport | Effectif | Fréquence |
|---|---|---|
| Football | $8$ | $32\ \%$ |
| Basket | $5$ | $20\ \%$ |
| Natation | $4$ | $16\ \%$ |
| Danse | $6$ | $24\ \%$ |
| Tennis | $2$ | $8\ \%$ |
| Total | $25$ | $100\ \%$ |

""", ""),
    (2684, r"""Les fréquences sont $32\ \%$, $20\ \%$, $16\ \%$, $24\ \%$ et $8\ \%$ ; leur somme vaut bien $100\ \%$, car chaque élève est compté une fois et une seule.""",
     r"""Basket $20\ \%$, natation $16\ \%$, danse $24\ \%$, tennis $8\ \%$ ; la somme vaut bien $100\ \%$."""),
    (2684, r"""On trace cinq barres séparées, de hauteurs $8$, $5$, $4$, $6$ et $2$, et on écrit le nom du sport sous chaque barre.""",
     r"""Cinq barres séparées, de hauteurs $8$, $5$, $4$, $6$ et $2$, le nom du sport dessous."""),
    (2684, r"""Le diagramme est ci-dessus : la barre du football est la plus haute, celle du tennis la plus basse.""",
     r"""Voir le diagramme : le football en tête, le tennis en dernier."""),
    (2684, r"""Le tennis passe à environ $23{,}3\ \%$ et le football descend à environ $26{,}7\ \%$, alors que son effectif n'a pas changé.""",
     r"""Tennis : environ $23{,}3\ \%$ ; football : environ $26{,}7\ \%$."""),
    (2684, r"""Garder l'ancien effectif total ($25$) : quand de nouveaux élèves arrivent, **toutes** les fréquences changent, même celles des sports que personne n'a choisis.""",
     r"""Garder l'ancien total ($25$) : dès que l'effectif total change, **toutes** les fréquences changent."""),
    # ---------------------------------------------------------------- 2685
    (2685, r"""| Frères et sœurs | Effectif |
|---|---|
| $0$ | $4$ |
| $1$ | $9$ |
| $2$ | $7$ |
| $3$ | $3$ |
| $4$ | $2$ |

""", ""),
    (2685, r"""| Frères et sœurs | Effectif | Produit |
|---|---|---|
| $0$ | $4$ | $0 \times 4 = 0$ |
| $1$ | $9$ | $1 \times 9 = 9$ |
| $2$ | $7$ | $2 \times 7 = 14$ |
| $3$ | $3$ | $3 \times 3 = 9$ |
| $4$ | $2$ | $4 \times 2 = 8$ |""",
     r"""$0 \times 4 = 0$ ; $1 \times 9 = 9$ ; $2 \times 7 = 14$ ; $3 \times 3 = 9$ ; $4 \times 2 = 8$."""),
    # ---------------------------------------------------------------- 2687
    (2687, r"""La nouvelle médiane est $10$ : $4$ valeurs lui sont inférieures, $4$ lui sont supérieures.""",
     r"""La nouvelle médiane est $10$."""),
    (2687, r"""Prendre seulement la 4ᵉ valeur ($9$) : avec un nombre pair de valeurs, il y a deux valeurs au milieu, et la médiane peut ne pas être une valeur de la série.""",
     r"""Prendre seulement la 4ᵉ valeur ($9$) : avec un effectif pair, on fait la moyenne des deux valeurs du milieu."""),
    (2687, r"""La moyenne passe de $11$ à $21$, alors que la médiane reste $10$ : une seule valeur extrême a fait presque doubler la moyenne, sans changer la médiane.""",
     r"""La moyenne passe de $11$ à $21$ ; la médiane reste $10$."""),
    # ---------------------------------------------------------------- 2688
    (2688, r"""| Matière | Note $\times$ coefficient |
|---|---|
| Mathématiques | $14 \times 4 = 56$ |
| Français | $12 \times 3 = 36$ |
| Histoire | $15 \times 2 = 30$ |
| Sport | $18 \times 1 = 18$ |
""", r"""$14 \times 4 = 56$ ; $12 \times 3 = 36$ ; $15 \times 2 = 30$ ; $18 \times 1 = 18$.
"""),
    (2688, r"""Diviser par $4$ (le nombre de matières) au lieu de $10$ (la somme des coefficients) : on obtiendrait $35$, une « moyenne » supérieure à $20$, ce qui est absurde.""",
     r"""Diviser par $4$ (le nombre de matières) au lieu de $10$ : on trouverait $35$, plus que $20$, ce qui est absurde."""),
    (2688, r"""Les coefficients donnent plus de poids à certaines matières ; ici, les notes les plus « lourdes » sont plus basses que le $18$ de sport, donc la moyenne pondérée ($14$) est plus basse que la moyenne simple ($14{,}75$).""",
     r"""Les notes qui comptent le plus sont basses : la moyenne pondérée ($14$) est plus basse que la moyenne simple ($14{,}75$)."""),
    # ---------------------------------------------------------------- 2689
    (2689, r"""1. Tracer un cercle et un rayon vertical.
2. Reporter $108^\circ$ (à pied), puis $54^\circ$ (vélo), puis $144^\circ$ (bus) ; le dernier secteur mesure $54^\circ$ (voiture).
3. Écrire le nom de chaque mode de transport dans ou à côté de son secteur.""",
     r"""Rayon vertical, puis $108^\circ$, $54^\circ$ et $144^\circ$ au rapporteur ; il reste $54^\circ$ pour la voiture."""),
    (2689, r"""Le diagramme circulaire est ci-dessus : le bus occupe le plus grand secteur, un peu moins de la moitié du disque.""",
     r"""Voir le diagramme : le bus occupe le plus grand secteur."""),
    (2689, r"""Prendre l'angle égal au pourcentage ($30^\circ$ pour $30\ \%$) : le disque entier mesure $360^\circ$, pas $100^\circ$. Ici, $1\ \%$ correspond à $3{,}6^\circ$.""",
     r"""Prendre l'angle égal au pourcentage ($30^\circ$ pour $30\ \%$) : $1\ \%$ correspond à $3{,}6^\circ$."""),
    # ---------------------------------------------------------------- 2692
    (2692, r"""| Note | Effectif | Produit |
|---|---|---|
| $6$ | $2$ | $6 \times 2 = 12$ |
| $8$ | $3$ | $8 \times 3 = 24$ |
| $10$ | $5$ | $10 \times 5 = 50$ |
| $12$ | $6$ | $12 \times 6 = 72$ |
| $14$ | $4$ | $14 \times 4 = 56$ |
| $16$ | $3$ | $16 \times 3 = 48$ |
| $18$ | $2$ | $18 \times 2 = 36$ |
| Total | $25$ | $298$ |""",
     r"""Produits : $12$ ; $24$ ; $50$ ; $72$ ; $56$ ; $48$ ; $36$ (par exemple $10 \times 5 = 50$).
$$
\begin{aligned}
12 + 24 + 50 + 72 &= 158 \\
56 + 48 + 36 &= 140 \\
158 + 140 &= 298
\end{aligned}
$$"""),
    (2692, r"""« Au moins $10$ » : notes $10$, $12$, $14$, $16$ et $18$.
$$5 + 6 + 4 + 3 + 2 = 20$$""", r"""$$5 + 6 + 4 + 3 + 2 = 20$$"""),
    (2692, r"""Penser que l'étendue augmente aussi de $1$ : la plus grande et la plus petite note augmentent toutes les deux de $1$, donc leur différence ne change pas.""",
     r"""Ajouter $1$ à l'étendue : le maximum et le minimum augmentent tous deux de $1$, leur différence ne change pas."""),
    # ---------------------------------------------------------------- 2693
    (2693, r"""| | A | B |
|---|---|---|
| 1 | Jour | Glaces vendues |
| 2 | lundi | $45$ |
| 3 | mardi | $52$ |
| 4 | mercredi | $38$ |
| 5 | jeudi | $61$ |
| 6 | vendredi | $70$ |
| 7 | samedi | $84$ |
| 8 | dimanche | $57$ |
| 9 | Total | `=SOMME(B2:B8)` |
| 10 | Moyenne | ? |

""", ""),
    (2693, r"""Environ $34{,}6\ \%$ des ventes ont été réalisées le week-end (sur $2$ jours sur $7$).""",
     r"""Environ $34{,}6\ \%$ des ventes, en $2$ jours sur $7$."""),
    # ---------------------------------------------------------------- 2694
    (2694, r"""On ne fait pas la moyenne de deux moyennes de groupes d'effectifs différents : la vraie moyenne est $11{,}98$, et non $12$.""",
     r"""La vraie moyenne est $11{,}98$, et non $12$ : la 4e B, plus nombreuse, pèse davantage."""),
    # ---------------------------------------------------------------- 2695
    (2695, r"""| Salaire (€) | Effectif | Produit |
|---|---|---|
| $1\,500$ | $4$ | $6\,000$ |
| $1\,800$ | $2$ | $3\,600$ |
| $2\,100$ | $1$ | $2\,100$ |
| $2\,600$ | $1$ | $2\,600$ |
| $8\,000$ | $1$ | $8\,000$ |
| Total | $9$ | $22\,300$ |""",
     r"""$1\,500 \times 4 = 6\,000$ et $1\,800 \times 2 = 3\,600$.
$$
\begin{aligned}
6\,000 + 3\,600 &= 9\,600 \\
2\,100 + 2\,600 &= 4\,700 \\
9\,600 + 4\,700 &= 14\,300 \\
14\,300 + 8\,000 &= 22\,300
\end{aligned}
$$"""),
    (2695, r"""
::: retenir
Quand une série contient une valeur très éloignée des autres, la médiane est plus représentative que la moyenne.
:::
""", ""),
    (2695, r"""L'étendue passe de $6\,500$ € à $1\,100$ € : une seule valeur extrême suffit à rendre l'étendue très grande.
:::""", r"""L'étendue passe de $6\,500$ € à $1\,100$ € : une seule valeur extrême suffit à rendre l'étendue très grande.
:::

::: retenir
Quand une série contient une valeur très éloignée des autres, la médiane est plus représentative que la moyenne.
:::"""),
    (2695, r"""Sans la directrice, le salaire moyen est $1\,787{,}50$ € et le salaire médian $1\,650$ € : les deux indicateurs sont maintenant proches.""",
     r"""Moyenne $1\,787{,}50$ €, médiane $1\,650$ € : les deux sont maintenant proches."""),
    # ---------------------------------------------------------------- 2697
    (2697, r"""::: etape Lecture
| Classe (h) | Effectif |
|---|---|
| $[0\ ;\ 1[$ | $12$ |
| $[1\ ;\ 2[$ | $25$ |
| $[2\ ;\ 3[$ | $30$ |
| $[3\ ;\ 4[$ | $18$ |
| $[4\ ;\ 5[$ | $15$ |
:::""", r"""::: etape Lecture
Les hauteurs sont $12$ ; $25$ ; $30$ ; $18$ ; $15$ : la plus grande est $30$.
:::"""),
    (2697, r"""| Classe (h) | Centre | Effectif | Produit |
|---|---|---|---|
| $[0\ ;\ 1[$ | $0{,}5$ | $12$ | $6$ |
| $[1\ ;\ 2[$ | $1{,}5$ | $25$ | $37{,}5$ |
| $[2\ ;\ 3[$ | $2{,}5$ | $30$ | $75$ |
| $[3\ ;\ 4[$ | $3{,}5$ | $18$ | $63$ |
| $[4\ ;\ 5[$ | $4{,}5$ | $15$ | $67{,}5$ |
| Total | | $100$ | $249$ |

Par exemple, pour la première classe : $0{,}5 \times 12 = 6$.""",
     r"""Centres $\times$ effectifs : $6$ ; $37{,}5$ ; $75$ ; $63$ ; $67{,}5$ (par exemple $0{,}5 \times 12 = 6$).
$$
\begin{aligned}
6 + 37{,}5 + 75 &= 118{,}5 \\
63 + 67{,}5 &= 130{,}5 \\
118{,}5 + 130{,}5 &= 249
\end{aligned}
$$"""),
    # ---------------------------------------------------------------- 2698
    (2698, r"""| Mode | Jean-Moulin | Pasteur |
|---|---|---|
| À pied | $26\ \%$ | $32\ \%$ |
| Vélo | $12\ \%$ | $15\ \%$ |
| Bus | $42\ \%$ | $32\ \%$ |
| Voiture | $20\ \%$ | $21\ \%$ |""",
     r"""Jean-Moulin : $26\ \%$ ; $12\ \%$ ; $42\ \%$ ; $20\ \%$. Pasteur : $32\ \%$ ; $15\ \%$ ; $32\ \%$ ; $21\ \%$."""),
    (2698, r"""La marche est plus répandue au collège Pasteur ($32\ \%$ des élèves contre $26\ \%$). Les effectifs ne permettent pas de comparer deux groupes de tailles différentes : il faut comparer les fréquences.""",
     r"""La marche est plus répandue au collège Pasteur ($32\ \%$ contre $26\ \%$)."""),
    (2698, r"""Le diagramme est ci-dessus : on voit d'un coup d'œil que le bus domine à Jean-Moulin, et que la marche et le vélo sont plus fréquents à Pasteur.""",
     r"""Voir le diagramme : le bus domine à Jean-Moulin ; marche et vélo sont plus fréquents à Pasteur."""),
    (2698, r"""$13{,}2\ \%$ des élèves des deux collèges viennent à vélo. Ce n'est pas la moyenne des deux fréquences ($13{,}5\ \%$), car Jean-Moulin, plus grand, pèse davantage.""",
     r"""$13{,}2\ \%$ des élèves viennent à vélo : ce n'est pas la moyenne des deux fréquences ($13{,}5\ \%$)."""),
    # ---------------------------------------------------------------- 2699
    (2699, r"""Le titre est acceptable : « près d'un sur deux » reste proche de $43\ \%$, à condition que l'échantillon soit représentatif. Un titre plus précis serait : « La mer, première destination avec $43\ \%$ des réponses ».""",
     r"""Titre acceptable si l'échantillon est représentatif : $43\ \%$ reste proche de « un sur deux ». Plus précis : « La mer, première destination avec $43\ \%$ »."""),
    # ---------------------------------------------------------------- 2702
    (2702, r"""::: etape Lecture du diagramme
| Mois | Pluie (mm) | Mois | Pluie (mm) |
|---|---|---|---|
| janvier | $52$ | juillet | $35$ |
| février | $45$ | août | $30$ |
| mars | $48$ | septembre | $55$ |
| avril | $55$ | octobre | $70$ |
| mai | $68$ | novembre | $80$ |
| juin | $50$ | décembre | $65$ |
:::

""", ""),
    (2702, r"""Les $6$ premières valeurs ($30$ ; $35$ ; $45$ ; $48$ ; $50$ ; $52$) sont inférieures à $55$ : il tombe moins de $55$ mm pendant $6$ mois sur $12$.""",
     r"""Les $6$ plus petites valeurs (jusqu'à $52$) sont inférieures à $55$ : $6$ mois sur $12$."""),
    (2702, r"""La médiane est $53{,}5$ mm. L'affirmation est exacte : la moitié des mois ($6$ sur $12$) reçoivent moins de $55$ mm.""",
     r"""Médiane : $53{,}5$ mm. L'affirmation est exacte ($6$ mois sur $12$ sous $55$ mm)."""),
    (2702, r"""Environ $31{,}4\ \%$ des pluies de l'année tombent en automne, alors que l'automne ne dure que $3$ mois sur $12$ ($25\ \%$ de l'année).""",
     r"""Environ $31{,}4\ \%$ des pluies tombent en automne, qui ne dure que $25\ \%$ de l'année."""),
    # ---------------------------------------------------------------- 2703
    (2703, r"""B est en général plus rapide : sa moyenne ($23$ min) et surtout sa médiane ($19{,}5$ min) sont plus basses que celles de A ($25$ min).""",
     r"""B est souvent plus rapide : moyenne $23$ min, médiane $19{,}5$ min (A : $25$ min)."""),
    (2703, r"""Pour être sûr d'arriver à l'heure, il vaut mieux conseiller l'itinéraire A : un peu plus long en moyenne, mais très régulier. B fait gagner du temps la plupart des jours, au risque d'arriver en retard.""",
     r"""Conseiller A pour arriver à l'heure : un peu plus long en moyenne, mais très régulier."""),
    # ---------------------------------------------------------------- 2704
    (2704, "## Partie A : Le club Olympia\n\n## Question 1 : L'âge moyen",
     "**Partie A : Le club Olympia**\n\n## Question 1 : L'âge moyen"),
    (2704, "## Partie B : Comparer avec un autre club\n\n## Question 1 : La médiane du club Étoile",
     "**Partie B : Comparer avec un autre club**\n\n## Question 1 : La médiane du club Étoile"),
    (2704, "## Partie C : De nouveaux membres\n\n## Question 1 : Le nouvel âge moyen",
     "**Partie C : De nouveaux membres**\n\n## Question 1 : Le nouvel âge moyen"),
    (2704, r"""| Âge | Effectif | Produit |
|---|---|---|
| $12$ | $5$ | $12 \times 5 = 60$ |
| $13$ | $8$ | $13 \times 8 = 104$ |
| $14$ | $10$ | $14 \times 10 = 140$ |
| $15$ | $7$ | $15 \times 7 = 105$ |
| $16$ | $6$ | $16 \times 6 = 96$ |
| $17$ | $4$ | $17 \times 4 = 68$ |
| Total | $40$ | $573$ |""",
     r"""Produits âge $\times$ effectif : $60$ ; $104$ ; $140$ ; $105$ ; $96$ ; $68$.
$$
\begin{aligned}
60 + 104 + 140 &= 304 \\
105 + 96 + 68 &= 269 \\
304 + 269 &= 573
\end{aligned}
$$"""),
    (2704, r"""« Moins de $14$ ans » : $12$ ans et $13$ ans, soit $5 + 8 = 13$ membres.""", r"""$$5 + 8 = 13 \text{ membres}$$"""),
    (2704, r"""Faux : les deux clubs n'ont pas le même effectif ($40$ et $30$), donc l'âge moyen des $70$ membres (environ $14{,}61$ ans) n'est pas la moyenne des deux moyennes (environ $14{,}66$ ans).""",
     r"""Faux : environ $14{,}61$ ans, et non $14{,}66$ ans, car les deux clubs n'ont pas le même effectif."""),
]

# Resserrage du texte lu (plafond de 365 caractères par question en 4e)
REMPLACE += [
    (2684, r"""L'effectif total change : il faut recalculer **toutes** les fréquences avec le nouveau total.""",
     r"""Le total change : on recalcule **toutes** les fréquences."""),
    (2684, r"""- Tennis : $\dfrac{7}{30} \approx 0{,}2333$, soit environ $23{,}3\ \%$.
- Football : $\dfrac{8}{30} \approx 0{,}2667$, soit environ $26{,}7\ \%$.""",
     r"""- Tennis : $\dfrac{7}{30} \approx 23{,}3\ \%$.
- Football : $\dfrac{8}{30} \approx 26{,}7\ \%$."""),
    (2685, r"""Une moyenne n'est pas forcément une valeur possible (personne n'a $1{,}6$ frère !) : c'est un indicateur qui résume la série.""",
     r"""Une moyenne n'est pas forcément une valeur possible : personne n'a $1{,}6$ frère !"""),
    (2686, r"""On range les notes dans l'ordre croissant ; avec $5$ notes (nombre impair), la médiane est la 3ᵉ : il y a $2$ notes avant et $2$ notes après.""",
     r"""On range les notes ; avec $5$ notes, la médiane est la 3ᵉ."""),
    (2686, r"""Prendre la 3ᵉ note **dans l'ordre de l'énoncé** ($8$) : on range **toujours** la série avant de chercher la valeur du milieu.""",
     r"""Prendre la 3ᵉ note de l'énoncé ($8$) sans ranger la série."""),
    (2687, r"""Avec $7$ valeurs (nombre impair), la médiane est la valeur de rang $\dfrac{7 + 1}{2} = 4$ : il y a $3$ valeurs avant et $3$ valeurs après.""",
     r"""$7$ valeurs : la médiane est la 4ᵉ ($3$ valeurs avant, $3$ après)."""),
    (2687, r"""Avec $8$ valeurs (nombre pair), il y a **deux** valeurs au milieu, de rangs $4$ et $5$ : la médiane est leur moyenne.""",
     r"""$8$ valeurs : la médiane est la moyenne des 4ᵉ et 5ᵉ valeurs."""),
    (2687, r"""La série rangée devient $5$ ; $7$ ; $9$ ; $9$ ; $11$ ; $12$ ; $15$ ; $100$. Les 4ᵉ et 5ᵉ valeurs sont toujours $9$ et $11$ : la médiane reste $10$.""",
     r"""Les 4ᵉ et 5ᵉ valeurs sont toujours $9$ et $11$ : la médiane reste $10$."""),
    (2688, r"""- Sa meilleure note ($18$, en sport) a le plus petit coefficient : elle compte une seule fois.
- Ses notes de mathématiques ($14$) et de français ($12$) comptent $4$ fois et $3$ fois.""",
     r"""Le $18$ (sport) compte $1$ fois ; le $14$ (maths) et le $12$ (français) comptent $4$ et $3$ fois."""),
    (2688, r"""Vérification : $16{,}5 \times 4 + 84 = 66 + 84 = 150$ et $150 \div 10 = 15$.""",
     r"""Vérification : $66 + 84 = 150$ et $150 \div 10 = 15$."""),
    (2692, r"""On compte, pour chaque note, combien de fois elle apparaît dans la liste ; on barre chaque note comptée pour n'en oublier aucune.""",
     r"""On compte chaque note de la liste, en barrant celles déjà comptées."""),
    (2692, r"""$$2 + 3 + 5 + 6 + 4 + 3 + 2 = 25$$
On retrouve bien les $25$ élèves.""", r"""$$2 + 3 + 5 + 6 + 4 + 3 + 2 = 25$$"""),
    (2692, r"""Les notes sur l'axe horizontal, régulièrement espacées ; l'axe vertical gradué à partir de $0$ ; un bâton par note, de hauteur égale à l'effectif.""",
     r"""Notes régulièrement espacées ; axe vertical gradué depuis $0$ ; hauteur $=$ effectif."""),
    (2692, r"""Le diagramme en bâtons est ci-dessus : la note la plus fréquente est $12$.""",
     r"""Voir le diagramme : la note la plus fréquente est $12$."""),
    (2693, r"""Oublier le signe `=` au début (la cellule affiche alors le texte) ou écrire `=B2+B8` : cette formule n'additionne que deux cellules, pas toute la plage B2:B8.""",
     r"""Oublier le signe `=` (la cellule afficherait du texte) ou écrire `=B2+B8`, qui n'additionne que deux cellules."""),
    (2695, r"""Le salaire de la directrice ($8\,000$ €) est très éloigné des autres : il « tire » la moyenne vers le haut, si bien que presque tout le monde est en dessous.""",
     r"""Le salaire de $8\,000$ € « tire » la moyenne vers le haut : presque tout le monde est en dessous."""),
    (2695, r"""$8$ salaires (nombre pair) : on fait la moyenne des 4ᵉ et 5ᵉ valeurs de la série rangée $1\,500$ ; $1\,500$ ; $1\,500$ ; $1\,500$ ; $1\,800$ ; $1\,800$ ; $2\,100$ ; $2\,600$.""",
     r"""$8$ salaires : moyenne des 4ᵉ et 5ᵉ valeurs rangées, $1\,500$ et $1\,800$."""),
    (2695, r"""Quand une série contient une valeur très éloignée des autres, la médiane est plus représentative que la moyenne.
:::""", r"""Avec une valeur très éloignée des autres, la médiane représente mieux la série que la moyenne.
:::"""),
    (2697, r"""On ne connaît pas les durées exactes : on remplace chaque classe par son centre, puis on calcule une moyenne pondérée.""",
     r"""Chaque classe est remplacée par son centre, puis on calcule une moyenne pondérée."""),
    (2697, r"""Utiliser les bornes ($0$, $1$, $2$…) au lieu des centres des classes : on sous-estimerait la moyenne. Et ce résultat reste une **estimation**.""",
     r"""Prendre les bornes ($0$, $1$, $2$…) au lieu des centres : la moyenne serait sous-estimée."""),
    (2698, r"""- À pied : $\dfrac{117}{450} = 0{,}26$, soit $26\ \%$.
- Vélo : $\dfrac{54}{450} = 0{,}12$, soit $12\ \%$.
- Bus : $\dfrac{189}{450} = 0{,}42$, soit $42\ \%$.
- Voiture : $\dfrac{90}{450} = 0{,}20$, soit $20\ \%$.""",
     r"""- À pied : $\dfrac{117}{450} = 26\ \%$.
- Vélo : $\dfrac{54}{450} = 12\ \%$.
- Bus : $\dfrac{189}{450} = 42\ \%$.
- Voiture : $\dfrac{90}{450} = 20\ \%$."""),
    (2698, r"""- À pied : $\dfrac{96}{300} = 0{,}32$, soit $32\ \%$.
- Vélo : $\dfrac{45}{300} = 0{,}15$, soit $15\ \%$.
- Bus : $\dfrac{96}{300} = 0{,}32$, soit $32\ \%$.
- Voiture : $\dfrac{63}{300} = 0{,}21$, soit $21\ \%$.""",
     r"""- À pied : $\dfrac{96}{300} = 32\ \%$.
- Vélo : $\dfrac{45}{300} = 15\ \%$.
- Bus : $\dfrac{96}{300} = 32\ \%$.
- Voiture : $\dfrac{63}{300} = 21\ \%$."""),
    (2698, r"""Jean-Moulin a plus d'élèves en tout ($450$ contre $300$) : il peut avoir plus de marcheurs en nombre, tout en ayant une **proportion** plus faible de marcheurs.""",
     r"""Jean-Moulin est plus grand ($450$ élèves contre $300$) : plus de marcheurs en nombre, mais une **proportion** plus faible."""),
    (2698, r"""Comparer directement les effectifs de deux groupes qui n'ont pas la même taille : $117 > 96$ ne signifie pas que la marche est plus fréquente à Jean-Moulin.""",
     r"""Comparer les effectifs de groupes de tailles différentes : $117 > 96$ ne dit rien des proportions."""),
    (2698, r"""Pour chaque mode de transport, deux barres côte à côte (une par collège), de hauteur égale à la fréquence ; une légende indique la couleur de chaque collège.""",
     r"""Deux barres par mode (une par collège), de hauteur égale à la fréquence, et une légende."""),
    (2698, r"""Pour comparer deux groupes d'effectifs différents, on compare des **fréquences** ; pour les réunir, on additionne les **effectifs**.""",
     r"""Groupes de tailles différentes : on compare les **fréquences** ; pour les réunir, on additionne les **effectifs**."""),
    (2699, r"""« Un habitant sur deux » correspond à $50\ \%$. La mer obtient $43\ \%$ : un peu moins, mais du même ordre.""",
     r"""La mer obtient $43\ \%$ : un peu moins que $50\ \%$, mais du même ordre."""),
    (2701, r"""Le graphique est trompeur car son axe vertical commence à $100$. Pour être honnête, il faut graduer l'axe vertical à partir de $0$ : les deux barres ont alors presque la même hauteur (graphique de droite).""",
     r"""Il faut graduer l'axe vertical à partir de $0$ : les deux barres ont alors presque la même hauteur (graphique de droite)."""),
    (2702, r"""Écrire `=MOYENNE(B2;B13)` : avec un point-virgule, le tableur ne prend que les deux cellules B2 et B13. Les deux-points `B2:B13` désignent toute la plage.""",
     r"""Écrire `=MOYENNE(B2;B13)` : le point-virgule ne prend que B2 et B13 ; `B2:B13` désigne toute la plage."""),
    (2703, r"""Choisir B « parce que sa moyenne est plus petite » sans regarder sa dispersion ni les retards qu'elle entraîne.""",
     r"""Choisir B pour sa moyenne plus petite, sans regarder sa dispersion."""),
    (2703, r"""Médiane de A : $25$ min ; médiane de B : $19{,}5$ min. La moitié des jours, B prend $19{,}5$ min ou moins.""",
     r"""Médiane de A : $25$ min ; médiane de B : $19{,}5$ min."""),
    (2704, r"""Effectif $45$ (impair) : la médiane est la 23ᵉ valeur. Les membres de $14$ ans occupent toujours les rangs $14$ à $23$ : la 23ᵉ valeur est $14$.""",
     r"""$45$ membres : la médiane est la 23ᵉ valeur ; les $14$ ans occupent toujours les rangs $14$ à $23$."""),
    (2704, r"""Des valeurs ajoutées à une extrémité de la série modifient la moyenne et l'étendue, mais peuvent laisser la médiane inchangée.""",
     r"""Ajouter des valeurs à une extrémité change la moyenne et l'étendue, pas forcément la médiane."""),
]

REMPLACE += [
    (2684, r"""- Basket : $\dfrac{5}{25} = 0{,}20$, soit $20\ \%$.
- Natation : $\dfrac{4}{25} = 0{,}16$, soit $16\ \%$.
- Danse : $\dfrac{6}{25} = 0{,}24$, soit $24\ \%$.
- Tennis : $\dfrac{2}{25} = 0{,}08$, soit $8\ \%$.""",
     r"""- Basket : $\dfrac{5}{25} = 20\ \%$.
- Natation : $\dfrac{4}{25} = 16\ \%$.
- Danse : $\dfrac{6}{25} = 24\ \%$.
- Tennis : $\dfrac{2}{25} = 8\ \%$."""),
    (2686, r"""Puisque moyenne $= \dfrac{\text{somme}}{\text{nombre de notes}}$, on a somme $=$ moyenne $\times$ nombre de notes.""",
     r"""Somme $=$ moyenne $\times$ nombre de notes."""),
    (2688, r"""Il faut donc que $4 \times (\text{note de mathématiques}) = 150 - 84 = 66$.""",
     r"""Les mathématiques doivent apporter $150 - 84 = 66$ points."""),
    (2688, r"""Il compte $4$ fois : la somme pondérée augmente de $4$, donc la moyenne augmente de $\dfrac{4}{10} = 0{,}4$.""",
     r"""Somme $+4$, donc moyenne $+\dfrac{4}{10} = +0{,}4$."""),
    (2688, r"""Il compte $1$ fois : la somme augmente de $1$, donc la moyenne augmente de $\dfrac{1}{10} = 0{,}1$.""",
     r"""Somme $+1$, donc moyenne $+\dfrac{1}{10} = +0{,}1$."""),
    (2688, r"""Somme pondérée $=$ moyenne $\times$ somme des coefficients : c'est la clé pour « remonter » à une note.""",
     r"""Somme pondérée $=$ moyenne $\times$ somme des coefficients : la clé pour retrouver une note."""),
    (2689, r"""- À pied : $0{,}30 \times 360 = 108$, soit $108^\circ$.
- Vélo : $0{,}15 \times 360 = 54$, soit $54^\circ$.
- Bus : $0{,}40 \times 360 = 144$, soit $144^\circ$.
- Voiture : $0{,}15 \times 360 = 54$, soit $54^\circ$.""",
     r"""- À pied : $0{,}30 \times 360^\circ = 108^\circ$.
- Vélo : $0{,}15 \times 360^\circ = 54^\circ$.
- Bus : $0{,}40 \times 360^\circ = 144^\circ$.
- Voiture : $0{,}15 \times 360^\circ = 54^\circ$."""),
    (2689, r"""$$144 + 54 = 198$$

On retrouve ce résultat avec $0{,}55 \times 360 = 198$.""", r"""$$144 + 54 = 198$$"""),
    (2693, r"""Un tableur recalcule automatiquement le total, la moyenne et l'étendue quand on modifie une valeur.""",
     r"""Le tableur recalcule seul total, moyenne et étendue quand une valeur change."""),
    (2694, r"""Puisque moyenne $= \dfrac{\text{somme}}{\text{effectif}}$, on a somme $=$ moyenne $\times$ effectif.""",
     r"""Somme $=$ moyenne $\times$ effectif."""),
    (2694, r"""Si les deux classes avaient $25$ élèves : sommes $12{,}5 \times 25 = 312{,}5$ et $11{,}5 \times 25 = 287{,}5$, total $600$, et $\dfrac{600}{50} = 12$, qui est bien $\dfrac{12{,}5 + 11{,}5}{2}$.""",
     r"""Avec $25$ élèves par classe : $312{,}5 + 287{,}5 = 600$ et $600 \div 50 = 12$, la moyenne des deux moyennes."""),
    (2696, r"""Connaître la moyenne et l'effectif, c'est connaître la somme : on peut alors retrouver une valeur manquante.""",
     r"""Moyenne $\times$ effectif $=$ somme : de quoi retrouver une valeur manquante."""),
    (2697, r"""Effectif $100$ (pair) : la médiane est entre la 50ᵉ et la 51ᵉ valeur. On ajoute les effectifs dans l'ordre jusqu'à dépasser $51$.""",
     r"""$100$ valeurs : la médiane est entre la 50ᵉ et la 51ᵉ ; on cumule les effectifs."""),
    (2697, r"""Avec des données regroupées en classes, on situe la médiane dans une classe et on **estime** la moyenne avec les centres des classes.""",
     r"""Données en classes : la médiane est située dans une classe, la moyenne seulement **estimée**."""),
    (2699, r"""- Mer : $\dfrac{154{,}8}{360} = 0{,}43$, soit $43\ \%$.
- Montagne : $\dfrac{86{,}4}{360} = 0{,}24$, soit $24\ \%$.
- Campagne : $\dfrac{64{,}8}{360} = 0{,}18$, soit $18\ \%$.
- Ville : $\dfrac{54}{360} = 0{,}15$, soit $15\ \%$.""",
     r"""- Mer : $\dfrac{154{,}8}{360} = 43\ \%$.
- Montagne : $\dfrac{86{,}4}{360} = 24\ \%$.
- Campagne : $\dfrac{64{,}8}{360} = 18\ \%$.
- Ville : $\dfrac{54}{360} = 15\ \%$."""),
    (2699, r"""$$48 + 36 = 84$$

On retrouve ce résultat avec $0{,}42 \times 200 = 84$.""", r"""$$48 + 36 = 84$$"""),
    (2699, r"""Pour lire un diagramme circulaire : fréquence $=$ angle $\div 360^\circ$, puis effectif $=$ fréquence $\times$ effectif total.""",
     r"""Fréquence $=$ angle $\div 360^\circ$ ; effectif $=$ fréquence $\times$ total."""),
    (2701, r"""$$106 - 102 = 4$$

soit $4$ milliers d'articles.""", r"""$$106 - 102 = 4 \text{ milliers}$$"""),
    (2701, r"""On compare l'augmentation à la valeur de départ :
$$\frac{4}{102} \approx 0{,}039$$""", r"""$$\frac{4}{102} \approx 0{,}039$$"""),
    (2701, r"""Comparer les hauteurs des barres sans regarder les graduations : c'est exactement ce que ce graphique cherche à provoquer.""",
     r"""Comparer les hauteurs sans lire les graduations : c'est le piège de ce graphique."""),
    (2702, r"""Regrouper les données (par saison) fait apparaître des tendances que l'on ne voit pas mois par mois.""",
     r"""Regrouper par saison fait voir des tendances invisibles mois par mois."""),
    (2703, r"""B est très irrégulier (étendue $22$ min contre $2$ min pour A) et provoque des retards un jour sur cinq.""",
     r"""B est irrégulier (étendue $22$ min contre $2$) : un retard un jour sur cinq."""),
]

# « À retenir » à la fin des trois corrigés qui n'en avaient pas
REMPLACE += [
    (2686, "Prendre la 3ᵉ note de l'énoncé ($8$) sans ranger la série.\n:::",
     "Prendre la 3ᵉ note de l'énoncé ($8$) sans ranger la série.\n:::\n\n::: retenir\n"
     "Pour viser une moyenne, on raisonne sur la somme : somme $=$ moyenne $\\times$ nombre de notes.\n:::"),
    (2689, "ce qui représente un angle de $198^\\circ$.\n:::",
     "ce qui représente un angle de $198^\\circ$.\n:::\n\n::: retenir\n"
     "Angle $=$ fréquence $\\times 360^\\circ$ ; les angles d'un diagramme circulaire font $360^\\circ$.\n:::"),
    (2692, "leur différence ne change pas.\n:::",
     "leur différence ne change pas.\n:::\n\n::: retenir\n"
     "Ajouter le même nombre à toutes les valeurs décale la moyenne et la médiane, pas l'étendue.\n:::"),
]

Q = {
    # ---------------------------------------------------------------- 2684
    (2684, 1): dict(a=r"""Compter les sports ($5$) au lieu des élèves : l'effectif total est la somme des effectifs."""),
    (2684, 2): dict(a=r"""Calculer $25 \div 8$ : la fréquence est la part sur le tout, donc toujours inférieure à $1$."""),
    (2684, 3): dict(m=r"""Même calcul pour chaque sport : effectif $\div 25$, puis $\times 100$.""",
                    a=r"""Ne pas vérifier la somme : si elle ne vaut pas $100\ \%$, un calcul est faux.""", img="tr2684_q3"),
    (2684, 4): dict(a=r"""Faire la moyenne des deux fréquences : on additionne les parts, on n'en fait pas la moyenne."""),
    (2684, 5): dict(a=r"""Graduer l'axe vertical sans partir de $0$ : les hauteurs ne seraient plus proportionnelles."""),
    (2684, 6): dict(img="tr2684_q6"),
    # ---------------------------------------------------------------- 2685
    (2685, 1): dict(a=r"""Lire la valeur sous le bâton ($2$) au lieu de sa hauteur ($7$)."""),
    (2685, 2): dict(m=r"""On lit la hauteur de chaque bâton, puis on additionne.""",
                    a=r"""Additionner les valeurs $0 + 1 + 2 + 3 + 4$ au lieu des effectifs."""),
    (2685, 3): dict(m=r"""Fréquence $=$ effectif $\div$ effectif total.""",
                    a=r"""Lire le bâton « $1$ » : « ni frère ni sœur » correspond à la valeur $0$."""),
    (2685, 5): dict(a=r"""Additionner seulement les effectifs ($25$) : c'est le nombre d'élèves, pas de frères et sœurs."""),
    (2685, 6): dict(a=r"""Diviser par $5$ (le nombre de valeurs) au lieu de $25$ (le nombre d'élèves).""", img="tr2685_q6"),
    # ---------------------------------------------------------------- 2686
    (2686, 1): dict(a=r"""Diviser par $20$ (la note maximale) au lieu de $5$ (le nombre de notes)."""),
    (2686, 2): dict(m=r"""On ajoute la note à la somme et on divise par le nouveau nombre de notes.""",
                    a=r"""Calculer $\dfrac{13 + 9}{2}$ : la moyenne de deux nombres oublie que $13$ résume cinq notes."""),
    (2686, 3): dict(a=r"""Répondre $14$ : la sixième note doit rattraper les points qui manquent.""", img="tr2686_q3"),
    (2686, 4): dict(m=r"""Même raisonnement : somme nécessaire $= 16 \times 6$.""",
                    a=r"""Conclure sans comparer à $20$ : une note trouvée par le calcul doit rester possible.""",
                    img="tr2686_q4"),
    (2686, 5): dict(a=r"""Faire « dernière note $-$ première note » : on prend la plus grande et la plus petite."""),
    # ---------------------------------------------------------------- 2687
    (2687, 1): dict(a=r"""Écrire une seule fois le $9$ : une valeur répétée garde toutes ses places."""),
    (2687, 2): dict(a=r"""Prendre le milieu de la série non rangée ($15$)."""),
    (2687, 4): dict(m=r"""Étendue $=$ plus grande valeur $-$ plus petite valeur.""",
                    a=r"""Faire « dernière $-$ première » de l'énoncé : on cherche le maximum et le minimum."""),
    (2687, 5): dict(m=r"""Somme des $8$ valeurs, divisée par $8$.""",
                    a=r"""Diviser par $7$ : avec la valeur $20$, la série compte $8$ valeurs."""),
    (2687, 6): dict(m=r"""On recalcule la somme, puis on regarde si les valeurs du milieu changent.""",
                    a=r"""Croire que la médiane change aussi : seules les extrémités bougent.""", img="tr2687_q6"),
    # ---------------------------------------------------------------- 2688
    (2688, 1): dict(a=r"""Utiliser déjà les coefficients : la moyenne simple donne le même poids à chaque note."""),
    (2688, 2): dict(img="tr2688_q2"),
    (2688, 3): dict(m=r"""On regarde quelles notes ont les plus gros coefficients.""",
                    a=r"""Croire qu'une moyenne pondérée est toujours plus haute : tout dépend des notes les plus « lourdes »."""),
    (2688, 4): dict(m=r"""On remplace $14$ par $10$ dans la somme pondérée.""",
                    a=r"""Retirer $4$ points à la moyenne : la note compte $4$ fois, la somme perd $16$ points."""),
    (2688, 5): dict(m=r"""Un point de plus ajoute autant de points que le coefficient à la somme.""",
                    a=r"""Croire qu'un point rapporte autant partout : il rapporte coefficient $\div 10$.""",
                    img="tr2688_q5"),
    (2688, 6): dict(a=r"""Diviser $150$ par $4$ tout de suite : on retire d'abord la part des autres matières ($84$)."""),
    # ---------------------------------------------------------------- 2689
    (2689, 1): dict(a=r"""Répondre $85\ \%$ : c'est la part des trois autres modes de transport."""),
    (2689, 2): dict(a=r"""Calculer $30 \times 240$ : $30\ \%$ de $240$, c'est $0{,}30 \times 240$.""", img="tr2689_q2"),
    (2689, 3): dict(a=r"""Multiplier l'effectif par $360$ ($72 \times 360$) : c'est la fréquence qu'on multiplie."""),
    (2689, 4): dict(m=r"""Les secteurs remplissent le disque : leurs angles font $360^\circ$.""",
                    a=r"""Ne pas vérifier : une somme différente de $360^\circ$ signale un angle faux."""),
    (2689, 6): dict(m=r"""On additionne les pourcentages, puis les angles.""",
                    a=r"""Prendre la somme des effectifs ($132$) pour un angle.""", img="tr2689_q6"),
    # ---------------------------------------------------------------- 2692
    (2692, 1): dict(a=r"""Oublier une note en comptant : la somme des effectifs doit redonner $25$."""),
    (2692, 2): dict(a=r"""Espacer les notes au hasard ou ne pas partir de $0$ sur l'axe vertical."""),
    (2692, 3): dict(a=r"""Faire la moyenne des sept notes du tableau, sans tenir compte des effectifs."""),
    (2692, 4): dict(a=r"""Prendre la 13ᵉ note de la liste de l'énoncé, qui n'est pas rangée."""),
    (2692, 5): dict(m=r"""« Au moins $10$ » : notes $10$, $12$, $14$, $16$ et $18$.""",
                    a=r"""Oublier la note $10$ : « au moins $10$ » veut dire $10$ ou plus.""", img="tr2692_q5"),
    (2692, 6): dict(m=r"""On regarde l'effet de « $+1$ » sur chaque indicateur.""", img="tr2692_q6"),
    # ---------------------------------------------------------------- 2693
    (2693, 1): dict(a=r"""Additionner aussi une cellule hors de la plage : B2:B8 va de la ligne $2$ à la ligne $8$."""),
    (2693, 2): dict(m=r"""Une formule commence par `=` ; `MOYENNE` traite toute une plage."""),
    (2693, 3): dict(a=r"""Prendre la vente du milieu du tableau (jeudi, $61$) sans ranger."""),
    (2693, 4): dict(m=r"""Étendue $=$ maximum $-$ minimum ; au tableur, `MAX` et `MIN`.""",
                    a=r"""Écrire `=B7-B4` : juste ici, mais faux dès qu'une vente change.""", img="tr2693_q4"),
    (2693, 5): dict(m=r"""Part du week-end $=$ ventes du week-end $\div$ total.""",
                    a=r"""Diviser par $7$ jours : on cherche une part des glaces vendues.""", img="tr2693_q5"),
    (2693, 6): dict(a=r"""Ajouter $60 - 57 = 3$ glaces : c'est toute la semaine qui doit totaliser $420$."""),
    # ---------------------------------------------------------------- 2694
    (2694, 1): dict(a=r"""Diviser $12{,}5$ par $24$ : la somme, c'est la moyenne multipliée par l'effectif."""),
    (2694, 2): dict(m=r"""Somme $=$ moyenne $\times$ effectif.""",
                    a=r"""Utiliser l'effectif de la 4e A ($24$) pour la 4e B ($26$)."""),
    (2694, 3): dict(a=r"""Diviser par $2$ (deux classes) au lieu de $50$ (élèves).""", img="tr2694_q3"),
    (2694, 4): dict(m=r"""On compare le poids des deux classes dans le total."""),
    (2694, 5): dict(m=r"""Nouvelle somme $\div$ nouvel effectif.""",
                    a=r"""Garder $26$ élèves : le nouvel élève compte, l'effectif passe à $27$."""),
    (2694, 6): dict(m=r"""On teste avec deux classes de même effectif.""",
                    a=r"""Croire la moyenne des moyennes toujours fausse : elle est juste à effectifs égaux."""),
    # ---------------------------------------------------------------- 2695
    (2695, 1): dict(a=r"""Diviser par $5$ (salaires différents) au lieu de $9$ (personnes)."""),
    (2695, 2): dict(a=r"""Prendre le salaire du milieu du tableau ($2\,100$) sans compter les effectifs."""),
    (2695, 3): dict(m=r"""On compare chaque salaire à la moyenne de la question 1.""",
                    a=r"""Croire que la moitié gagne moins que la moyenne : c'est la médiane qui partage en deux.""",
                    img="tr2695_q3"),
    (2695, 4): dict(m=r"""On repère une valeur très éloignée des autres.""",
                    a=r"""Choisir la moyenne parce qu'elle utilise tous les salaires : un seul la fausse ici."""),
    (2695, 5): dict(m=r"""Sans la directrice : $8$ salaires ; la somme et les rangs changent."""),
    (2695, 6): dict(m=r"""Étendue $=$ plus grand salaire $-$ plus petit salaire.""",
                    a=r"""Calculer l'étendue avec les effectifs au lieu des salaires.""", img="tr2695_q6"),
    # ---------------------------------------------------------------- 2696
    (2696, 1): dict(a=r"""Additionner les quatre valeurs connues : la somme vient de la moyenne ($11 \times 5$)."""),
    (2696, 2): dict(m=r"""Somme totale $-$ somme des valeurs connues.""",
                    a=r"""Ne pas vérifier : avec $x = 13$, la moyenne doit redonner $11$.""", img="tr2696_q2"),
    (2696, 3): dict(m=r"""On range la série complète, $x$ compris.""",
                    a=r"""Prendre la 3ᵉ valeur de l'énoncé ($x$) sans ranger."""),
    (2696, 4): dict(m=r"""Étendue $=$ maximum $-$ minimum.""",
                    a=r"""Oublier $x = 13$ : il fait partie de la série."""),
    (2696, 5): dict(m=r"""Somme nécessaire $=$ nouvelle moyenne $\times 6$."""),
    (2696, 6): dict(m=r"""$6$ valeurs : moyenne des 3ᵉ et 4ᵉ valeurs rangées.""",
                    a=r"""Prendre la 3ᵉ valeur seule ($11$) : avec $6$ valeurs, il y en a deux au milieu.""",
                    img="tr2696_q6"),
    # ---------------------------------------------------------------- 2697
    (2697, 1): dict(a=r"""Répondre $30$ : la question demande la classe, pas l'effectif."""),
    (2697, 2): dict(m=r"""On additionne les effectifs des classes concernées ; sur $100$ élèves, effectif $=$ pourcentage.""",
                    a=r"""Oublier la classe $[4\ ;\ 5[$ : elle aussi compte au moins $3$ h.""", img="tr2697_q2"),
    (2697, 3): dict(m=r"""Même méthode avec les classes situées avant $2$ h.""",
                    a=r"""Compter la classe $[2\ ;\ 3[$ : $2$ h n'est pas « moins de $2$ h »."""),
    (2697, 4): dict(a=r"""Prendre la classe la plus haute : c'est le cumul des effectifs qui situe le 50ᵉ élève."""),
    (2697, 5): dict(img="tr2697_q5"),
    (2697, 6): dict(m=r"""$0{,}49$ h $= 0{,}49 \times 60$ min.""",
                    a=r"""Lire $2{,}49$ h comme $2$ h $49$ min : une heure compte $60$ minutes."""),
    # ---------------------------------------------------------------- 2698
    (2698, 1): dict(m=r"""On compare les nombres d'élèves (les effectifs).""",
                    a=r"""Répondre avec les pourcentages : la question porte sur les nombres."""),
    (2698, 2): dict(a=r"""Diviser par $750$ : chaque fréquence se calcule avec le total de son collège."""),
    (2698, 3): dict(m=r"""On compare les fréquences, pas les effectifs."""),
    (2698, 4): dict(a=r"""Tracer les effectifs : le plus grand collège paraîtrait toujours en tête."""),
    (2698, 5): dict(a=r"""Multiplier l'effectif $189$ par $360$ : c'est la fréquence qu'on multiplie.""", img="tr2698_q5"),
    (2698, 6): dict(m=r"""On additionne les effectifs à vélo et les totaux, puis on divise.""",
                    a=r"""Faire la moyenne des deux fréquences : les collèges n'ont pas le même effectif.""",
                    img="tr2698_q6"),
    # ---------------------------------------------------------------- 2699
    (2699, 1): dict(m=r"""La moitié du disque correspond à $180^\circ$.""",
                    a=r"""Conclure « plus de la moitié » parce que c'est le plus grand secteur."""),
    (2699, 3): dict(a=r"""Multiplier l'angle par $200$ : on part de la fréquence."""),
    (2699, 4): dict(m=r"""On applique la fréquence de l'échantillon à toute la ville."""),
    (2699, 5): dict(m=r"""On additionne les pourcentages, puis les effectifs.""",
                    a=r"""Prendre la somme des angles ($151{,}2$) pour un pourcentage.""", img="tr2699_q5"),
    (2699, 6): dict(m=r"""« Un sur deux », c'est $50\ \%$ : on compare à $43\ \%$.""",
                    a=r"""Juger le titre sans le comparer au pourcentage calculé."""),
    # ---------------------------------------------------------------- 2701
    (2701, 1): dict(a=r"""Lire $2$ et $6$ : l'axe commence à $100$, en milliers d'articles."""),
    (2701, 2): dict(m=r"""Pourcentage d'augmentation $=$ augmentation $\div$ valeur de départ.""",
                    a=r"""Diviser par $106$ (la valeur d'arrivée) au lieu de $102$."""),
    (2701, 3): dict(m=r"""On compte les graduations visibles au-dessus de l'axe horizontal.""",
                    a=r"""Compter à partir de $0$ : le bas visible des barres est $100$."""),
    (2701, 4): dict(m=r"""Rapport réel $=$ ventes de $2023 \div$ ventes de $2022$.""",
                    a=r"""Diviser les hauteurs visibles ($6 \div 2$) : c'est l'illusion du graphique."""),
    (2701, 5): dict(m=r"""On regarde où commence l'axe vertical."""),
    (2701, 6): dict(m=r"""On compare la hausse calculée au mot « explosé ».""",
                    a=r"""Juger le titre sur l'allure du graphique au lieu du pourcentage."""),
    # ---------------------------------------------------------------- 2702
    (2702, 1): dict(m=r"""On repère le plus haut et le plus bas bâton.""",
                    a=r"""Donner l'étendue en mois : elle se calcule sur les hauteurs de pluie.""", img="tr2702_q1"),
    (2702, 2): dict(m=r"""Total des $12$ mois, puis total $\div 12$.""",
                    a=r"""Diviser par $4$ saisons : la moyenne mensuelle porte sur $12$ mois."""),
    (2702, 4): dict(a=r"""Prendre la 6ᵉ valeur seule ($52$) : avec $12$ valeurs, on prend la moyenne des 6ᵉ et 7ᵉ."""),
    (2702, 5): dict(m=r"""On compare chaque mois à la moyenne, $54{,}42$ mm.""",
                    a=r"""Oublier avril et septembre : $55$ dépasse bien $54{,}42$."""),
    (2702, 6): dict(m=r"""Part $=$ pluie d'automne $\div$ pluie de l'année.""",
                    a=r"""Répondre $25\ \%$ ($3$ mois sur $12$) : on parle de quantité de pluie.""", img="tr2702_q6"),
    # ---------------------------------------------------------------- 2703
    (2703, 1): dict(m=r"""Une courbe presque plate indique des durées régulières.""",
                    a=r"""Choisir la courbe la plus basse : la régularité se voit aux écarts, pas à la hauteur."""),
    (2703, 2): dict(a=r"""Oublier un jour : chaque moyenne porte sur $10$ durées."""),
    (2703, 3): dict(m=r"""Étendue $=$ durée maximale $-$ durée minimale.""",
                    a=r"""Mélanger les deux séries ($40 - 24$) : chaque itinéraire a son étendue.""", img="tr2703_q3"),
    (2703, 4): dict(a=r"""Prendre les valeurs du milieu de la série non rangée."""),
    (2703, 5): dict(a=r"""Compter $30$ min pile comme un retard : Malik arrive alors à $8$ h, à l'heure."""),
    (2703, 6): dict(m=r"""On compare la position (moyenne, médiane) et la dispersion (étendue)."""),
    # ---------------------------------------------------------------- 2704 (A : k = 1 à 4 ; B : 5 à 7 ; C : 8, 9)
    (2704, 1): dict(a=r"""Diviser par $6$ (âges différents) au lieu de $40$ (membres)."""),
    (2704, 2): dict(a=r"""Prendre la 20ᵉ valeur seule : avec $40$ membres, on fait la moyenne des 20ᵉ et 21ᵉ."""),
    (2704, 3): dict(m=r"""Étendue $=$ âge maximal $-$ âge minimal.""",
                    a=r"""Calculer avec les effectifs ($10 - 4$) au lieu des âges."""),
    (2704, 4): dict(m=r"""« Moins de $14$ ans » : on additionne les effectifs de $12$ et $13$ ans.""", img="tr2704_q4"),
    (2704, 5): dict(m=r"""La médiane partage la série rangée en deux moitiés.""",
                    a=r"""Raisonner avec la moyenne : c'est la médiane qui parle de « la moitié »."""),
    (2704, 6): dict(m=r"""On compare les étendues des deux clubs.""",
                    a=r"""Comparer les moyennes : la dispersion se mesure ici par l'étendue.""", img="tr2704_q6"),
    (2704, 7): dict(m=r"""Somme des âges $=$ moyenne $\times$ effectif, pour chaque club.""",
                    a=r"""Faire la moyenne des deux moyennes : les clubs n'ont pas le même effectif."""),
    (2704, 8): dict(m=r"""Nouvelle somme $= 573 + 5 \times 18$ ; nouvel effectif $45$.""",
                    a=r"""Garder l'effectif $40$ : les cinq nouveaux membres comptent aussi."""),
    (2704, 9): dict(m=r"""On recalcule le rang du milieu avec $45$ membres.""",
                    a=r"""Croire que la médiane bouge forcément : le 23ᵉ membre a toujours $14$ ans.""", img="tr2704_q9"),
}

ENONCE = {2684: "en2684", 2686: "en2686", 2688: "en2688", 2693: "en2693", 2694: "en2694", 2695: "en2695",
          2696: "en2696", 2704: "en2704"}

ALT = {
    "en2684": "Repère vide pour le diagramme en barres : axe vertical des effectifs gradué de 0 à 9, et les cinq sports sous l'axe horizontal (football, basket, natation, danse, tennis).",
    "en2686": "Les cinq notes de Léo sur des étiquettes numérotées de 1 à 5 : 12, 15, 8, 17 et 13.",
    "en2688": "Bulletin de Sarah : mathématiques 14 avec 4 carrés de coefficient, français 12 avec 3, histoire 15 avec 2, sport 18 avec 1.",
    "en2693": "Feuille de calcul : colonne A les jours, colonne B les glaces vendues (lundi 45, mardi 52, mercredi 38, jeudi 61, vendredi 70, samedi 84, dimanche 57) ; en B9 la formule =SOMME(B2:B8), en B10 un point d'interrogation.",
    "en2694": "Deux groupes de points : la 4e A, 24 élèves en bleu, moyenne 12,5 ; la 4e B, 26 élèves en orange, moyenne 11,5.",
    "en2695": "Diagramme en barres des neuf salaires : quatre barres à 1 500 €, deux à 1 800 €, une à 2 100 €, une à 2 600 € et une barre orange à 8 000 € pour la directrice.",
    "en2696": "Cinq étiquettes : 8, 11, x en orange, 14 et 9 ; la moyenne des cinq valeurs vaut 11.",
    "en2704": "Diagramme en bâtons des âges du club Olympia : 5 membres de 12 ans, 8 de 13 ans, 10 de 14 ans, 7 de 15 ans, 6 de 16 ans et 4 de 17 ans.",
    "tr2684_q3": "Bande de 100 % partagée entre les sports : football 32 %, basket 20 %, natation 16 %, danse 24 %, tennis 8 %, pour 25 élèves.",
    "tr2684_q6": "Deux bandes de même longueur : avant, 25 élèves, football 32 % et tennis 8 % ; après, 30 élèves, football environ 26,7 % et tennis environ 23,3 %.",
    "tr2685_q6": "Diagramme en bâtons des frères et sœurs avec un triangle vert sous l'axe à 1,6 : la moyenne est le point d'équilibre des bâtons.",
    "tr2686_q3": "Bande de 84 points, somme nécessaire 14 fois 6 : 65 points pour les cinq premières notes et 19 en vert pour la sixième.",
    "tr2686_q4": "Bande de 96 points, somme nécessaire 16 fois 6 : 65 points déjà obtenus et 31 qui manquent, alors qu'une note vaut 20 au plus.",
    "tr2687_q6": "Droite graduée de 0 à 100 avec les valeurs 5, 7, 9, 9, 11, 12, 15 et 100 : la médiane reste 10, la moyenne passe à 21, tirée par la valeur 100.",
    "tr2688_q2": "Dix cases : quatre fois 14 (maths), trois fois 12 (français), deux fois 15 (histoire), une fois 18 (sport) ; somme 140, moyenne 140 ÷ 10 = 14.",
    "tr2688_q5": "Un point de plus en mathématiques ajoute 4 carrés à la somme, soit 0,4 de moyenne ; un point de plus en sport ajoute 1 carré, soit 0,1.",
    "tr2689_q2": "Bande des 240 élèves : 72 à pied (30 %), 36 à vélo (15 %), 96 en bus (40 %), 36 en voiture (15 %).",
    "tr2689_q6": "Diagramme circulaire du transport : les secteurs bus (144°) et vélo (54°) en vert, soit 198° et 55 % des élèves.",
    "tr2692_q5": "Diagramme en bâtons des notes, les notes de 10 à 18 en vert : 5 + 6 + 4 + 3 + 2 = 20 élèves sur 25 ont au moins 10.",
    "tr2692_q6": "Bâtons bleus des notes avant et bâtons orange décalés d'un point après : tout glisse de 1, moyenne et médiane augmentent de 1, l'étendue reste 12.",
    "tr2693_q4": "Ventes de glaces par jour en barres : le samedi, 84, en vert, le mercredi, 38, en orange ; l'étendue 84 − 38 = 46 est marquée par une flèche.",
    "tr2693_q5": "Bande des 407 glaces de la semaine : 266 du lundi au vendredi et 141 le week-end en vert, soit environ 34,6 %.",
    "tr2694_q3": "Bande de 599 points pour 50 élèves : somme 300 pour la 4e A (24 élèves) et 299 pour la 4e B (26 élèves) ; moyenne 599 ÷ 50 = 11,98.",
    "tr2695_q3": "Barres des neuf salaires avec la ligne de la moyenne, environ 2 478 € : les sept salaires sous la ligne sont en vert.",
    "tr2695_q6": "Les salaires sur une droite graduée de 0 à 8 000 € : étendue avec la directrice 8 000 − 1 500 = 6 500 €, sans elle 2 600 − 1 500 = 1 100 €.",
    "tr2696_q2": "Les cinq valeurs 8, 11, 13, 14, 9, la valeur x = 13 en vert : somme 11 × 5 = 55, donc x = 55 − 42 = 13.",
    "tr2696_q6": "Série rangée 8, 9, 11, 13, 14, 17 : les 3e et 4e valeurs en vert, médiane (11 + 13) ÷ 2 = 12.",
    "tr2697_q2": "Histogramme du temps d'écran, les classes de 3 à 4 h et de 4 à 5 h en vert : 18 + 15 = 33 élèves sur 100.",
    "tr2697_q5": "Histogramme du temps d'écran avec, sous chaque classe, son centre (0,5 ; 1,5 ; 2,5 ; 3,5 ; 4,5) et le produit centre × effectif ; moyenne estimée 2,49 h.",
    "tr2698_q5": "Diagramme circulaire du collège Jean-Moulin : à pied 93,6°, vélo 43,2°, bus 151,2° en vert, voiture 72°.",
    "tr2698_q6": "Trois bandes : 54 élèves à vélo sur 450 (12 %), 45 sur 300 (15 %) et 99 sur 750 (13,2 %) pour les deux collèges réunis.",
    "tr2699_q5": "Diagramme circulaire des vacances : les secteurs montagne (24 %) et campagne (18 %) en vert, soit 42 % et 84 personnes.",
    "tr2702_q1": "Pluie mois par mois en barres : novembre, 80 mm, en vert, août, 30 mm, en orange ; l'étendue de 50 mm est marquée par une flèche.",
    "tr2702_q6": "Pluie mois par mois : septembre (55 mm), octobre (70 mm) et novembre (80 mm) en vert, soit 205 mm sur 653 mm.",
    "tr2703_q3": "Les durées des deux itinéraires sur une droite graduée : A groupé entre 24 et 26 min (étendue 2), B étalé de 18 à 40 min (étendue 22).",
    "tr2704_q4": "Bâtons des âges du club Olympia, 12 et 13 ans en vert : 5 + 8 = 13 membres sur 40 ont moins de 14 ans.",
    "tr2704_q6": "Deux segments : l'étendue du club Olympia, 5 ans, et celle du club Étoile, 8 ans, plus longue.",
    "tr2704_q9": "Tableau des âges avec 5 membres de 18 ans en plus : rangs de 1 à 45, la 23e valeur, dans la case des 14 ans, en vert ; médiane 14 ans.",
    "cours_frequences": "Bande de 100 % pour 25 élèves : 0 livre 8 %, 1 livre 24 %, 2 livres 36 %, 3 livres 20 %, 4 livres 12 %.",
    "cours_trompeur": "Mêmes valeurs 48 et 52 dans deux graphiques : à gauche l'axe commence à 46 et B paraît trois fois plus haut ; à droite l'axe commence à 0 et les barres sont presque égales.",
}
