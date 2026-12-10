---
{
  "slug": "calculer-un-pourcentage",
  "titre": "Calculer un pourcentage : méthode et calculateur",
  "titreCourt": "Calculer un pourcentage",
  "titreSeo": "Calcul de pourcentage : calculateur gratuit et méthode simple",
  "description": "Calculateur de pourcentage gratuit et méthode pas à pas : prendre x % d’un nombre, trouver un pourcentage, augmenter ou baisser un prix, taux d’évolution.",
  "chapo": "Un calculateur gratuit pour obtenir tout de suite le résultat, et la méthode expliquée pas à pas pour savoir le faire seul : prendre un pourcentage d’un nombre, trouver quel pourcentage représente une partie, appliquer une hausse ou une remise, calculer un taux d’évolution.",
  "resume": "Calculateur, hausse, remise, évolution",
  "vignette": "carte_pourcentage",
  "theme": "Pourcentages",
  "niveaux": ["Collège", "Lycée"],
  "ordre": 1,
  "outil": "pourcentage",
  "publie": "2026-11-16",
  "modifie": "2026-11-16",
  "motsCles": ["calcul pourcentage", "calculer un pourcentage", "calculateur de pourcentage", "pourcentage d’un nombre", "calcul remise", "calcul augmentation pourcentage", "taux d’évolution", "coefficient multiplicateur", "pourcentage formule"],
  "figures": [
    { "nom": "pourcentage_grille", "alt": "Un carré de 100 cases dont 15 sont colorées en vert : 15 % = 15/100 = 0,15." },
    { "nom": "pourcentage_coefficient", "alt": "80 € multiplié par 1,15 donne 92 € (hausse de 15 %) ; 60 € multiplié par 0,7 donne 42 € (baisse de 30 %)." },
    { "nom": "carte_pourcentage", "alt": "Aperçu : un carré de 100 cases dont 15 sont colorées, et l’inscription 15 %.", "carte": true }
  ],
  "liees": ["tables/pourcentages-evolution", "tables/fractions-decimaux-pourcentages", "exercices-corriges/proportionnalite-5e", "exercices-corriges/pourcentages-seconde", "exercices-corriges/statistiques-3e"],
  "chapitresLies": [
    "6e/proportions-et-pourcentages",
    "5e/proportionnalite-et-pourcentages",
    "4e/proportionnalite-et-pourcentages",
    "3e/proportionnalite-et-pourcentages",
    "seconde/utiliser-l-information-chiffree-et-statistique-descriptive"
  ],
  "faq": [
    ["Comment calculer un pourcentage d’un nombre ?", "On multiplie le nombre par le pourcentage, puis on divise par 100. Par exemple, 15 % de 80 = 80 × 15 ÷ 100 = 12. On peut aussi multiplier directement par 0,15."],
    ["Comment calculer un pourcentage à partir de deux nombres ?", "On divise la partie par le total, puis on multiplie par 100. Si 12 élèves sur 80 sont externes, cela fait 12 ÷ 80 × 100 = 15 %."],
    ["Comment calculer une remise en pourcentage ?", "On multiplie le prix par 1 moins le taux : pour une remise de 30 % sur 60 €, on calcule 60 × 0,7 = 42 €. On peut aussi calculer la remise, 30 % de 60 € = 18 €, puis la retirer : 60 − 18 = 42 €."],
    ["Comment calculer une augmentation en pourcentage ?", "On multiplie la valeur de départ par 1 plus le taux : 80 € augmentés de 15 % donnent 80 × 1,15 = 92 €."],
    ["Comment calculer un taux d’évolution ?", "On calcule (valeur d’arrivée − valeur de départ) ÷ valeur de départ × 100. De 80 à 92 : (92 − 80) ÷ 80 × 100 = 15 %, c’est une hausse de 15 %. Un résultat négatif indique une baisse."]
  ]
}
---
<!-- optitab:1 -->
[OUTIL]

## I. Ce qu’est un pourcentage {Collège}

Un pourcentage est une proportion écrite **sur 100**. « $15\,\%$ » se lit « quinze pour cent » et signifie $15$ sur $100$.

[IMAGE_1]

::: retenir Trois écritures du même nombre
$$15\,\% = \frac{15}{100} = 0{,}15$$
:::

## II. Prendre un pourcentage d’un nombre {Collège}

::: formule Calculer $t\,\%$ d’un nombre
$$t\,\% \text{ de } N = N \times \frac{t}{100}$$
:::

::: exemple $15\,\%$ de $80$
$$80 \times \frac{15}{100} = \frac{1\,200}{100} = 12 \qquad \text{ou} \qquad 80 \times 0{,}15 = 12$$
:::

::: conseil Calculer de tête
$10\,\%$, c’est diviser par $10$ ; $50\,\%$, c’est la moitié ; $25\,\%$, le quart. On combine : $15\,\% = 10\,\% + 5\,\%$, donc $15\,\%$ de $80$ font $8 + 4 = 12$.
:::

## III. Trouver quel pourcentage représente une partie {Collège}

::: formule Pourcentage d’une partie
$$\text{pourcentage} = \frac{\text{partie}}{\text{total}} \times 100$$
:::

::: exemple Dans un collège de $80$ élèves, $12$ sont externes
$$\frac{12}{80} \times 100 = 0{,}15 \times 100 = 15\,\%$$
:::

::: attention Erreur fréquente
Diviser le total par la partie : $80 \div 12 \approx 6{,}67$ n’est pas un pourcentage. On divise toujours **la partie par le total**.
:::

## IV. Augmenter ou baisser d’un pourcentage {Collège}

Pour appliquer une hausse ou une baisse en une seule opération, on multiplie par le **coefficient multiplicateur**.

[IMAGE_2]

::: formule Coefficient multiplicateur
- Hausse de $t\,\%$ : on multiplie par $1 + \dfrac{t}{100}$.
- Baisse de $t\,\%$ : on multiplie par $1 - \dfrac{t}{100}$.
:::

::: exemple Une hausse et une remise
- Un prix de $80$ € augmente de $15\,\%$ : $80 \times 1{,}15 = 92$ €.
- Un article à $60$ € est soldé à $-30\,\%$ : $60 \times 0{,}7 = 42$ €.
:::

::: remarque Pour aller plus loin
Évolutions successives, retour au prix de départ, TVA et taux moyen : tout est dans la table des pourcentages d’évolution, en bas de page.
:::

## V. Calculer un taux d’évolution {Lycée}

::: formule Taux d’évolution
$$\text{taux} = \frac{\text{arrivée} - \text{départ}}{\text{départ}} \times 100$$
:::

De $80$ à $92$ : $\dfrac{92 - 80}{80} \times 100 = 15$, c’est une **hausse** de $15\,\%$. Un résultat négatif indique une **baisse**.

