# CM2 — 295 : Prendre une fraction d’une quantité

Programme officiel : [BO du 17 avril 2025, annexe mathématiques du cycle 3](https://www.education.gouv.fr/sites/default/files/ensel620_annexe2-v2.pdf), pages 9-11 du PDF, rubriques CM2 « Les fractions » et « Le calcul mental », applicable au CM2 à la rentrée 2026. Mise en œuvre : [exemples de réussite Éduscol CM2](https://eduscol.education.fr/document/64866/download), page numérotée 4 (produit comme addition itérée ; fraction de quantité ou grandeur) et calcul mental. Sources consultées le 9 novembre 2026.

Le chapitre distingue explicitement **prendre trois quarts de cent mètres** (le tout de référence est une longueur de 100 m) et **répéter sept fois trois quarts de mètre** (chaque ruban mesure trois quarts d'un mètre). Le produit n'est pas introduit comme une nouvelle définition de la fraction-quotient.

| Compétence ou point de vigilance | Cours | Exercices |
|---|---|---|
| Identifier le tout, partager en parts égales, prendre le nombre de parts du numérateur | I-II | 3927, 3928, 3942, 3947 |
| Fraction d'une quantité discrète | I | 3927, 3937, 3939, 3943, 3947 |
| Fraction d'une longueur, d'une masse, d'une contenance et d'une durée | II-IV-V | 3928, 3935, 3942 |
| Produit d'un entier et d'une fraction comme répétition | III | 3931, 3945 |
| Répétition d'une fraction supérieure à un et décomposition du résultat | III | 3931 |
| Complément et vérification par réunion des parties | V | 3927, 3942, 3943, 3945, 3947 |
| Retrouver le tout en revenant à une part, sans division par une fraction | V | 3939, 3947 |
| Même fraction, touts différents ; ordre de grandeur et unités | II | 3928, 3937, 3945 |
| Identifier le nouveau tout dans une fraction du reste | V | 3943, placé en fin de progression et découpé en quatre questions |
| Réserver n'est pas consommer ; distinguer total, réserve et usage effectif | V | 3947 |
| Moitiés des huit impairs de 1 à 15 | IV, tableau explicite | 3935, écritures en entiers et demi-unités, sans imposer de décimaux |
| Relations usuelles : deux quarts = un demi ; trois quarts = moitié + quart ; un quart = moitié de la moitié | IV | 3935 ; quarts d'heure dans 3928 |

Dix exercices distincts : trois découvertes (3927, 3928, 3931), trois entraînements (3937, 3935, 3939), trois problèmes (3942, 3943, 3945), une synthèse (3947). **32 questions**, dix identifiants existants conservés, aucun ajout. Onze variantes retirées et leurs compétences reprises sont listées avec leur raison précise dans `exercices_retires.txt`.

Périmètre : dénominateurs ordinaires ≤60 ; ici 2, 3, 4, 5, 6, 7, 8, 12 selon les situations. Les techniques générales de comparaison et d'opérations entre fractions appartiennent à 294 ; les liens décimaux détaillés à 296 et 299. Les calculs de moitié d'impairs sont donnés avec un entier et un demi, pour rester sur le sens du partage.

Sources internes adaptées : `livre/livre-maths/livre-cm2/contenu_06_08.py`, chapitre 8, et `generer_figures.py` (bandes de quantités, répétitions, tout reconstitué). Modèles de format et de correction relus : 5e 261 et pilote CM2 291, puis réalisation 293. Toutes les figures sont originales et compilées avec `outils/figures_livre.py`. Aucun fichier de livre ou PDF copié hors du projet.
