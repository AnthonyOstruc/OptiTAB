# Rapport — MPSI / MP2I, notion 467 « Polynômes et fractions rationnelles »

**État : prêt** (agent mpsi-467-polynomes-fractions, 2026-11-09, terminé le 2026-11-10 après l’interruption de la limite
d’usage). Dixième chapitre MPSI au format v1, dernier du premier semestre, sur le modèle des chapitres 114 (validé
« excellent ») et 459 à 465.

Source : livre OptiTAB MPSI, chapitre 10 (essentiel, 24 exercices, corrigés, défi Gauss-Lucas, `verifications/chapitre_10.py`),
entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 1147
à 1270 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (a à i), avec 𝕂 = ℝ ou ℂ, sans hors-programme : constructions de
𝕂[X] et 𝕂(X), démonstrations de d’Alembert-Gauss et de la décomposition en éléments simples signalées hors programme et
admises ; aucune technicité dans les décompositions (facteurs X² + pX + q simples). Les deux points soulignés par le programme
sont traités dans le cours ET en exercice : localisation des racines (réel : TVI/variations/Rolle ; complexe : disque de Cauchy
démontré ; exercices 9 et 11) et erreur d’interpolation (théorème démontré par Rolle itéré, phénomène de Runge ; exercice 10).
Cours (468) et fiche (406) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 468 et fiche 406 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple ni exercice repris) : chapitre 3 (racines carrées, second degré, z − a, 𝕌ₙ,
Tchebychev) seulement utilisé — Xⁿ − 1 est factorisé dans ℂ[X] à partir des racines n-ièmes connues, sans les recalculer ;
chapitre 6 (Rolle, Leibniz, Legendre, Newton) utilisé (erreur d’interpolation, Gauss-Lucas réel, Leibniz formel « comme pour les
fonctions ») ; chapitre 7 : l’arithmétique de 𝕂[X] suit le même plan, démonstrations renvoyées au chapitre 7 en une ligne, avec
les spécificités traitées en détail (degré, associés, inversibles = constantes, PGCD unitaire A ∧ B, irréductibles dépendant du
corps) ; chapitre 4 (primitives de 1/(ax² + bx + c)) cité pour les éléments de seconde espèce, sans reprendre ses exemples ;
chapitre 8 (anneau intègre, inversibles) utilisé. Le théorème des racines rationnelles (chapitre 7, ex. 6) n’est pas repris ;
X⁵ − 1 et cos(π/5) (chapitre 2) évités ; Tchebychev seulement cité dans un « À retenir » (ex. 10).

## Cours (`cours_468.txt`, 13 figures)
Objectifs, prérequis, phrase d’entrée (fil du chapitre) + **schéma du fil** (3 théorèmes clés en vert), puis :
- **I. L’anneau 𝕂[X]** : polynômes (intuition par les coefficients, identification), opérations (produit de Cauchy, exemple
  contrôlé), anneau commutatif (admis) ; degré, coefficient dominant, unitaire, 𝕂ₙ[X], deg 0 = −∞ ; degré d’une somme et d’un
  produit (démontrés), chute du degré ; intégrité et inversibles = constantes non nulles (démontrés) ; composition, degré de P∘Q
  (démontré), non-commutativité.
- **II. Divisibilité** : règles (démontrées), **polynômes associés** (caractérisation B = λA démontrée), normalisation ; **division
  euclidienne** (existence par récurrence forte, unicité, démontrées), méthode et **division posée** (figure).
- **III. Fonctions polynomiales et racines** : fonction polynomiale ; **Horner** (intuition, méthode, théorème « quotient par
  X − c » démontré, figure, **programme Python exécuté**) ; racine ⇔ X − a | P (démontré), racines distinctes, **au plus n racines**,
  conséquences (polynôme déterminé par sa fonction, sin non polynomiale) ; **multiplicité** (figure traverse / touche / à plat,
  caractérisation par un facteur, racines comptées avec multiplicité, démontrées) ; **scindés** ; fonctions symétriques
  élémentaires et **formules de Viète** (démontrées ; somme et produit encadrés) ; méthode des expressions symétriques ;
  **localisation** : réelle (TVI, variations, Rolle ; exemple X³ − 4X + 1, figure) et complexe (**disque de Cauchy** démontré,
  exemple X⁵ − 2X⁴ + X − 3, figure).
- **IV. Dérivation** : dérivée formelle, degré, (Xⁿ)⁽ᵏ⁾, opérations et **Leibniz** ; **formule de Taylor** (démontrée) ;
  **multiplicité par les dérivées** (démontrée par Taylor), conséquences (P(a) = P′(a) = 0, multiplicité m − 1 pour P′).
- **V. Arithmétique** : dictionnaire ℤ ↔ 𝕂[X] (tableau) ; PGCD (diviseur commun de degré maximal), lemme clé, **Euclide**,
  PGCD unitaire A ∧ B, tous associés (démontrés) ; **Bézout**, **Euclide étendu** (tableau en figure) ; PPCM, (A ∧ B)(A ∨ B) = AB ;
  premiers entre eux, **Bézout, Gauss** et conséquences (preuves « mot pour mot » de ℤ, rappelées en une ligne) ; plusieurs
  polynômes (dans leur ensemble / deux à deux, exemple) ; irréductibles, critère degré 2 ou 3 (démontré), contre-exemple (X² + 1)².
- **VI. ℂ[X] et ℝ[X]** : **d’Alembert-Gauss** (admis), irréductibles et décomposition dans ℂ[X] (démontrées), **divisibilité par
  les racines**, **premiers entre eux ⇔ aucune racine commune** (démontrés), P ∧ P′ = 1 ⇔ racines simples ; **Xⁿ − 1** dans ℂ[X] ;
  **racines conjuguées de même multiplicité** (démontré par les dérivées) ; **irréductibles de ℝ[X]** (démontré) et décomposition ;
  méthode ; X⁴ + 1 (figure), Xⁿ − 1 dans ℝ[X] (facteurs Cₖ, figure de X⁶ − 1), degré impair ⇒ racine réelle.
- **VII. Lagrange** : théorème (existence, unicité, expression, démontrés ; figures des Lᵢ et de la parabole), **tous les Q**
  (P + NR, démontré) ; **erreur d’interpolation** (démontrée : fonction auxiliaire + Rolle n fois), **phénomène de Runge** (figure).
- **VIII. Fractions rationnelles** : 𝕂(X) (corps, admis), **forme irréductible** (existence et unicité démontrées), degré, **partie
  entière** (démontrée), zéros, pôles, multiplicités, fonction rationnelle ; piège de la simplification ; étude de X³/(X² − 1)
  (figure : pôles et asymptote oblique).
- **IX. Éléments simples** : intuition 1/(x² − 4) ; théorèmes sur ℂ et sur ℝ (admis) ; **coefficient d’un pôle simple**
  P(λ)/Q′(λ) (démontré) ; pôle multiple (méthode, exemple) ; décomposition réelle (méthode, exemple) ; **P′/P = Σ mₖ/(X − λₖ)**
  (démontré) et somme sur les racines de l’unité ; **applications** : primitives (méthode, exemple), **dérivées k-ièmes** (méthode,
  exemple 1/(x² − 1)) ; « À retenir ».

## Fiche (`fiche_406.txt`, 3 figures réutilisées)
Degré et division (encadré), Horner ; racines et multiplicités, encadrés Taylor/multiplicité et Viète, localisation ; tableau
PGCD/Bézout/PPCM, encadré des théorèmes clés, Euclide étendu ; factorisation (d’Alembert-Gauss, irréductibles, divisibilité par
les racines, conjuguées), encadré Xⁿ − 1 ; encadré Lagrange + erreur ; fractions et éléments simples (encadré des coefficients,
P′/P), applications ; 6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Degré, coefficient dominant et équations polynomiales | (X+1)ⁿ − (X−1)ⁿ (chute du degré), deg(P(X+1) − P(X)) = d − 1 ⇒ P(X+1) = P(X) ⇔ constant, P² = XQ² (parité, intégrité), P∘P = P (degré d’une composée), P(X²) = (X²+1)P (degré puis identification) |
| nouveau-2 | Découverte - Division euclidienne posée, schéma de Horner et restes | division posée par un diviseur non unitaire (fractions), Horner en 3 (schéma à compléter), Horner répété = coefficients de Taylor (programme Python exécuté), reste de Xⁿ par X² − 3X + 2 par évaluation aux racines |
| nouveau-3 | Découverte - Formules de Viète : sommes de puissances des racines et système symétrique | racines de X³ − X − 1 (une réelle) : σₖ, Σa², Σ1/a, Σa³ ; polynôme de racines a², b², c² ; système symétrique x+y+z = 2… (Newton) ; X³ − 7X + λ avec une racine double d’une autre (λ = ±6) |
| nouveau-4 | Découverte - Factorisation dans ℂ[X] et ℝ[X] : racines complexes et polygones réguliers | X⁴ + 4 (racines et Sophie Germain), X² + X + 1 \| X²ⁿ + Xⁿ + 1 ⇔ 3 ∤ n et jamais le carré (divisibilité par les racines, multiplicité), 1 + X + … + Xⁿ⁻¹ = ∏(X − ωᵏ) ⇒ ∏(1 − ωᵏ) = n et ∏sin(kπ/n) = n/2ⁿ⁻¹ (cordes de l’hexagone), polynôme réel minimal à racines prescrites (conjuguées de même multiplicité) |
| nouveau-5 | Entraînement - Racines multiples : dérivées successives et formule de Taylor | nXⁿ⁺¹ − (n+1)Xⁿ + 1 = (X−1)²Qₙ, contrôle par Taylor ; P ∈ ℝ₃[X] à deux contacts (courbe tangente à y = ±1) ; Eₙ = ΣXᵏ/k! à racines simples ; P′ \| P ⇔ P = c(X − a)ⁿ (Leibniz + Taylor) |
| nouveau-6 | Entraînement - PGCD, algorithme d’Euclide étendu et lemme de Gauss | Euclide (PGCD X² + 1), tableau étendu à compléter, A₁ ∧ B₁ = 1 par les racines et par Bézout, PPCM, toutes les solutions de A₁U + B₁V = 1 (Gauss) et unicité sous deg U < 2 |
| nouveau-7 | Entraînement - Interpolation de Lagrange : l’unicité au service du calcul | interpolateur (X−1)²(X+1), tous les interpolateurs et l’unitaire de degré 4, ΣLᵢ = 1 et ΣxᵢLᵢ = X (premiers entre eux dans leur ensemble, pas deux à deux : plusieurs polynômes), P(k) = 2ᵏ ⇒ P(n+1) = 2ⁿ⁺¹ − 1 |
| nouveau-8 | Entraînement - Fractions rationnelles : forme irréductible, éléments simples et primitives | (X⁵ + X)/(X⁴ − X²) : forme irréductible (0 pôle simple, piège), zéros complexes, partie entière, décomposition sur ℝ par P(λ)/Q′(λ), asymptotes et position, primitive ; 1/(X(X² + 1)) sur ℂ puis ℝ (regroupement des conjugués), primitive |
| nouveau-9 | Approfondissement - Localiser les racines : le théorème d’Eneström-Kakeya | coefficients croissants ⇒ \|z\| ≤ 1 (multiplication par 1 − X), décroissants ⇒ \|z\| ≥ 1 (polynôme renversé), couronne α ≤ \|z\| ≤ β (changement d’échelle), application (4/3 ≤ \|z\| ≤ 2 contre Cauchy \|z\| ≤ 7) et cas 1 + X + … + Xⁿ |
| nouveau-10 | Approfondissement - Erreur d’interpolation : majorer l’erreur, puis bien choisir les points | interpolation linéaire M₂(b−a)²/8, table de ln (borne 1,25·10⁻⁵ presque atteinte), max\|x(x² − a²)\| et choix optimal a* = √3/2 (1/4 contre 0,385), application au sinus (bornes 0,064 et 0,042 contre 0,060 et 0,040) |
| nouveau-11 | Type concours - Le théorème de Gauss-Lucas : où se trouvent les racines du polynôme dérivé ? | P′/P et conjugaison, barycentres à coefficients positifs, exemple X(X−2)(X−2i) (racines de P′ et coefficients), cas réel par Rolle et multiplicités, même centre de gravité (Viète) |
| nouveau-12 | Type concours - Dérivées successives de 1/(1 + x²) : éléments simples sur ℂ et zéros | décomposition sur ℂ et f⁽ⁿ⁾ = (−1)ⁿn! Im(1/(x − i)ⁿ⁺¹), x = cotan θ (Moivre), zéros cotan(kπ/(n+1)) et \|f⁽ⁿ⁾\| ≤ n!, polynôme Pₙ (degré, coefficients), factorisation (scindé à racines simples), Σcotan = 0 et Σcotan² = n(n−1)/3 ; lien Euler et Runge |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés (ex. : reste
par évaluation aux racines seulement en ex. 2 ; multiplicités par les dérivées en ex. 5, par les racines dans ℂ en ex. 4 ;
Lagrange-construction en ex. 7, erreur en ex. 10 ; localisation par domination en ex. 9, par barycentres en ex. 11 ; primitives en
ex. 8, dérivées k-ièmes en ex. 12) ; aucun exemple du cours repris (exemples du cours : (1 + 2X − X²)(3 − X), X² − 3X + 1, division
de X⁴ + 3X³ − X + 2, Horner de 3X³ − 7X² + 2X + 5, X³ − 2X² − 5X + 6, 2X³ + 3X² − X + 5, X³ − 4X + 1, X⁵ − 2X⁴ + X − 3,
X³ − 2X + 1, X⁴ − 2X³ + 2X − 1, Euclide de X⁴ − X³ + X² − X et X³ − 1, X(X−1)…, X⁴ + 1, X⁶ − 1, points (−1, 4), (1, 0), (2, 1),
Runge, (X² − 4)/(X² + X − 6), X³/(X² − 1), 1/(X² − 4), 1/(X(X−1)²), X/((X−1)(X²+1)), Σ1/(2 − ωₖ), 1/(x² − 1)). Chaque corrigé :
`methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention`, `retenir` ou `remarque` ; `Solution:` courte.

## Figures (40 emplacements, 37 fichiers, toutes nouvelles, style livre)
- Cours (13) : fil du chapitre, division posée, schéma de Horner, multiplicités (traverse / touche / à plat), racines réelles de
  X³ − 4X + 1 et de P′, disque de Cauchy, tableau d’Euclide étendu, racines de X⁴ + 1 et de X⁶ − 1 regroupées par paires
  conjuguées, polynômes de Lagrange, parabole interpolatrice, phénomène de Runge, courbe de x³/(x² − 1) avec asymptotes.
  Fiche (3, réutilisées).
- Exercices (24 emplacements) : énoncés **sans la réponse** (schéma de Horner vierge, hexagone, tableau d’Euclide étendu à
  compléter, quatre points, triangle des racines de P) et corrigés **complétés en vert** (division posée, Horner, Horner répété,
  triangle des racines de X³ − X − 1 et centre de gravité O, courbes λ = ±6, racines ±1 ± i, cordes de l’hexagone, contacts de
  (x³ − 3x)/2, tableau complété, interpolateur, (x³ + 5x + 6)/6 contre 2ˣ, courbe de (x⁴ + 1)/(x³ − x), couronne 4/3–2, ω_a,
  erreurs du sinus, racines de P′ dans le triangle, Rolle sur un polynôme scindé, construction des cotangentes, f‴).
- Toutes les valeurs sont calculées en Python dans `figures/figures.py` (division posée générée par l’algorithme, colonnes
  ajustées aux termes) ; `verif_467.py` importe ce fichier et recontrôle les valeurs dessinées.
- `figures_livre.py` : 37/37, **aucun texte sur un trait** ; toutes ≤ 657 px de large (affichage en taille réelle sur
  téléphone) ; chaque PNG regardé (planches et montages, 4 passes : étiquettes déplacées hors des courbes, notes ramenées à
  ≤ 35 caractères par ligne, signes des divisions posées séparés des termes, colonnes adaptées).

## Contrôles
- `verif_467.py` : **236 contrôles, 0 échec** (≈ 40 s). Chaque division, PGCD, ligne de tableau d’Euclide étendu (R = AU + BV),
  couple de Bézout, factorisation, interpolation et décomposition en éléments simples recalculés avec sympy ; théorèmes du cours
  testés sur des familles aléatoires (degrés, division, Horner, Viète pour toutes les σₖ, multiplicités ⇔ facteur ⇔ dérivées,
  disque de Cauchy sur 400 polynômes complexes, Taylor, Leibniz, Bézout/PGCD/PPCM, racines conjuguées, degré impair, P ∧ P′,
  Lagrange et description P + NR, erreur d’interpolation pour exp, sin, ln, coefficient d’un pôle simple, P′/P) ; Xⁿ − 1 (ℂ et ℝ,
  n ≤ 12) ; exercices : solutions de systèmes par sympy, Eneström-Kakeya sur 400 tirages, Gauss-Lucas sur 150 polynômes (calcul
  exact des racines non multiples de P′), cas réel sur 150 polynômes scindés (racines comptées avec multiplicité), formules de
  l’ex. 12 jusqu’à n = 12 et sommes de cotangentes jusqu’à n = 40 ; valeurs numériques annoncées (1,24·10⁻⁵, 0,385, 0,064,
  0,060…) ; **2 programmes Python exécutés** (Horner du cours, Horner répété de l’ex. 2) et sortie comparée au bloc `console` ;
  forme (12 exercices, Id, types, difficultés, titres, méthode et résultat dans chaque question, nombre de questions = nombre de
  « ## Question » = nombre de lignes de solution, code ≤ 35 caractères, aucun < ou > nu, titres officiels).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 468, fiche 406, 12 exercices à créer, 40 emplacements de
  figures, 0 image en ligne). Un premier passage le 10/11 signalait 3 « éléments trop larges » dans le cours au téléphone : la
  formule en ligne P(z̄) = conj(P(z)) dépassait de 9 px en fin de ligne (barre de conjugaison) → passée en formule centrée,
  contrôle refait : 0.
- Mesure à 390 px (script de session, toutes les formules, tableaux, images et blocs de code, onglet par onglet) : première passe
  262 formules réduites et 59 défilantes (95 formules distinctes) → **0 formule réduite, 0 qui défile, 0 tableau qui défile, 0 image
  réduite, 0 code qui défile** après découpage (une égalité par ligne, `aligned`, phrases « qui vaut … »). Toutes les fractions des
  formules en ligne passées en grand format (`\dfrac`, 283 fractions) pour la lisibilité, puis mesure refaite : 0.
- Captures téléphone regardées en 2 passes : cours en entier (36 vues), fiche (4), 12 énoncés, corrigés des exercices 2, 4, 5,
  6, 8, 9, 10, 11, 12 ; corrections faites après la première passe (formules découpées, fractions agrandies) et la seconde
  (ex. 5 : valeurs en ±1 en affichage ; ex. 8 : décomposition et primitive en affichage ; ex. 9 : quotient c_{k+1}/c_k ;
  ex. 10 : maximum de |ω_a| en affichage).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, journal `captures_log.txt`, 10/11) : **76 vues sur 76 à
  0** (38 téléphone + 38 ordinateur : cours, fiche, énoncé / étapes / solution des 12 exercices) — débordement 0 px, 0 erreur
  de formule, 0 $ brut, 0 image manquante, 0 bloc en erreur, 0 élément trop large. Le script est resté bloqué à la fermeture de
  Chrome après la dernière vue (d’où « fin code 1 ») : arrêté à la main, seul mon verrou `chrome_0.lock` a été retiré.

## Relecture finale (comme un étudiant qui découvre)
Cours (texte et captures), fiche et 12 exercices relus en entier, calcul par calcul. Corrections faites :
- ex. 3 : les coefficients de P étaient notés a₃, a₂, a₁, a₀ alors que a désigne une racine → coefficients écrits en clair ;
- ex. 5 : dérivées de Pₙ détaillées (P′ₙ = n(n+1)(Xⁿ − Xⁿ⁻¹), puis P″ₙ en affichage) ;
- ex. 7 : notation xᵢ non définie dans la question 2 remplacée par les points −1, 0, 1, 2 ;
- ex. 11 : décompte des racines de P′ justifié (« au moins n − 1 racines comptées avec multiplicité », produit qui divise P′ et de
  même degré) ;
- cours : exemple numérique pour l’idée de Horner (3 multiplications au lieu de 6), preuve du disque de Cauchy réécrite avec
  S = Σ aₖzᵏ, notation Cₖ pour les facteurs réels de Xⁿ − 1, preuve « racines comptées avec multiplicité » allégée
  (S = Q₂∏(X − aᵢ)^{mᵢ}) ;
- vérifié : aucune notation utilisée sans définition (σₖ, Cₖ, Lᵢ, N, Rᵢ/Uᵢ/Vᵢ, Qₙ, Eₙ, A₁/B₁, P*, α, β, ω_a, a*, μₖ, θₖ, Pₙ, xₖ,
  cotan sont introduits avant usage), aucun « on voit facilement », chaque démonstration annonce son idée, chaque corrigé dit
  pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 468 et fiche 406 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; `images_en_ligne/` est vide.
- Renvois seulement signalés, sans contenu hors programme : chapitre 3 (racines n-ièmes), chapitre 4 (primitive de
  1/(x² + px + q) par Arctan), chapitre 6 (Rolle, Leibniz), chapitre 7 (démonstrations de l’arithmétique), chapitre 8 (anneaux) ;
  ex. 12 : mention d’Euler (Σ1/k² = π²/6) dans un « À retenir » ; ex. 10 : points de Tchebychev seulement nommés comme cosinus.
- Dans l’aperçu, le badge des exercices « Type concours » affiche le niveau de difficulté (comme aux chapitres précédents).
- Verrous : je n’ai pris que des emplacements libres (`chrome_k.lock` par mes scripts) ; aucun verrou d’un autre agent touché
  (les `lualatex_*.lock` présents le 10/11 appartiennent à l’agent 466).

## Remarques pour les chapitres suivants
- `figures/figures.py` : `division()` + `_division_posee()` (division posée générée automatiquement, signe séparé du terme,
  largeur de colonne adaptée aux termes, fractions), `_horner_schema()` (modes énoncé vierge / corrigé), `horner_repete()`,
  `_tableau_euclide()` à entrées polynomiales (lignes vertes, cases vides), `_cercle_racines()` (racines sur le cercle, paires
  conjuguées reliées), classe `Repere` avec courbes coupées hors fenêtre (pôles).
- Mesure 390 px : les formules en ligne de plus de ~30 caractères sont réduites ; un passage global `\frac` → `\dfrac` dans les
  formules en ligne (niveau 0 des accolades) améliore nettement la lisibilité, sans créer de débordement après découpage.
- Un bloc de code placé entre deux questions numérotées d’un énoncé est bien géré (la numérotation reprend).
