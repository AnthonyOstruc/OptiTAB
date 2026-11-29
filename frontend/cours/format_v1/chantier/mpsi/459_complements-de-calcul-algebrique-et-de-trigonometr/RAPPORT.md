# Rapport — MPSI / MP2I, notion 459 « Compléments de calcul algébrique et de trigonométrie »

**État : prêt** (agent mpsi-459-calcul-algebrique-trigonometrie, 2026-11-09). Deuxième chapitre MPSI au format v1,
sur le modèle du chapitre 114 (validé « excellent »).

Source : livre OptiTAB MPSI, chapitre 02 (essentiel, 24 exercices, corrigés, `verifications/chapitre_02.py`, figures TikZ),
entièrement réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes
411 à 493 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier, sans hors-programme.
Cours (460) et fiche (398) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 460 et fiche 398 bien rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

## Cours (`cours_460.txt`)
Objectifs, prérequis, phrase d’entrée « boîte à outils », puis :
- **I. Sommes et produits** : notations Σ/Π et cas de I vide (pourquoi 0 et 1) ; linéarité, Chasles, produits (piège λⁿ) ;
  changements d’indice (translation, renversement) ; regroupements (somme alternée) ; télescopage (théorème démontré,
  figure, exemples Σ1/(k(k+1)) et Π(1 + 1/k)) ; sommes de référence Σk (idée de Gauss + figure), Σk² (par télescopage),
  Σxᵏ — démontrées ; factorisation de aⁿ − bⁿ (démontrée, divisibilité, cas aⁿ + bⁿ pour n impair) ; sommes doubles,
  produit de deux sommes, carré d’une somme, sommes triangulaires (figure de lecture par colonnes / par lignes, méthode,
  exemple) ; factorielle, coefficients binomiaux avec la convention, symétrie, Pascal et pion (démontrés, convention
  utilisée pour k ∈ ℤ), triangle de Pascal (figure) ; formule du binôme (intuition combinatoire + récurrence démontrée).
- **II. Petits systèmes linéaires** : vocabulaire, opérations Lᵢ ↔ Lⱼ, Lᵢ ← λLᵢ (λ ≠ 0), Lᵢ ← Lᵢ + λLⱼ (démonstration
  par réversibilité, piège des opérations simultanées), algorithme du pivot, exemple 3 × 3, interprétation géométrique
  (figures : droites sécantes / parallèles / confondues ; plans sécants en un point / contenant une droite).
- **III. Inégalités** : compatibilité de ≤ avec les opérations (démontrée), pièges, intervalles ; valeur absolue,
  |x − a| ≤ b sur la droite réelle (figure), inégalité triangulaire (démontrée, cas d’égalité, |x| − |y|) ; majorant,
  minorant, maximum (unicité, [0 ; 1[ sans maximum démontré, caractérisation d’une partie bornée) ; partie entière
  (unicité démontrée, existence admise → chapitre Nombres réels, propriétés, figure de l’escalier) ; majorer sommes,
  produits, quotients (deux exemples) ; inéquations par factorisation et tableau de signes (exemple, tableau natif).
- **IV. Trigonométrie** : cercle et paramétrisation (figure), congruence modulo 2π, mesure principale ; angles associés
  (deux figures, tableau, justification par symétries) ; valeurs usuelles (tableau + figure du premier quadrant) ;
  formules d’addition avec **justification géométrique par le produit scalaire** (figure) ; duplication, linéarisation ;
  produits en sommes (à retrouver) et lecture inverse ; fonctions cos, sin (courbes, sin x ≤ x ≤ tan x par les aires
  avec figure, |sin x| ≤ |x|, limites sin x/x et (cos x − 1)/x, **dérivées justifiées**, tableaux de variations) ;
  tangente (définition, lecture sur le cercle avec figure, parité, π-périodicité, tan(π ± x), valeurs usuelles, dérivée,
  variations, courbe, tan(a ± b), tan 2a, expression de cos t, sin t, tan t avec tan(t/2), démontrée) ; équations
  (cos, sin, tan, démonstration sur le cercle, figure), méthode, exemple avec division du module, inéquation sur le
  cercle (figure), pièges ; « À retenir ».

## Fiche (`fiche_398.txt`)
Sommes (conventions, indices, télescopage, encadré des sommes de référence et de aⁿ − bⁿ, sommes doubles et triangulaires
+ figure), binôme, tableau des opérations du pivot, inégalités (règles, |x − a| ≤ b, triangulaire, maximum, partie
entière, inéquations), trigonométrie (figure des angles associés, table cos/sin/tan, formules encadrées, produits,
angle moitié, dérivées, équations + figure), 6 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`)
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Sommes et produits : notations, changements d’indice, sommes de référence | Σ(2k − 1) (figure des équerres), Σ de n à 2n (changement d’indice), Σk(n − k), sommes et produits vides, deux sommes géométriques (discussion x = ±1, 3ⁿ⁺¹ − 2ⁿ⁺¹), x⁵ − 32 et x³ + 8, majoration aⁿ − bⁿ ≤ n aⁿ⁻¹(a − b), produits des pairs, des impairs (regroupement dans (2n)!), de puissances |
| nouveau-2 | Découverte - Coefficients binomiaux et formule du binôme | calculs et convention, triangle de Pascal à compléter (figure), (2x − 1)⁵, terme constant de (x + 2/x²)⁶, (1 + √2)⁵ + (1 − √2)⁵ = 82 et partie entière, quotient de deux coefficients voisins et maximum d’une ligne (figure en barres) |
| nouveau-3 | Découverte - Systèmes linéaires : pivot de Gauss et interprétation géométrique | trois systèmes 2 × 2 (sécantes, parallèles, confondues : 3 figures), un 3 × 3 avec pivot nul au départ (L₁ ↔ L₂), un 3 × 3 à droite de solutions puis incompatible (plans en faisceau / sans point commun) |
| nouveau-4 | Découverte - Cercle trigonométrique, angles associés et valeurs usuelles | mesures principales (dont 2026π/3) sur cercle gradué (énoncé vierge, corrigé complété), cos/sin/tan, simplifications avec angles associés et périodicités (sin, cos, tan), angles associés à π/8 (figure) |
| nouveau-5 | Entraînement - Sommes et produits télescopiques | Σk·k!, quantité conjuguée Σ1/(√k + √(k+1)), Π(1 − 1/k²) et limite, décomposition de 1/(k(k+1)(k+2)) et limite, Σcos(kx) par produit en somme + télescopage |
| nouveau-6 | Entraînement - Sommes doubles et sommes triangulaires | Σmin(i, j) (tableau en énoncé, lecture par niveaux en corrigé), Σ_{i<j} ij par le carré d’une somme, interversion ΣΣ1/j = n (figure), Σ_{i≤j} C(j, i) = 2ⁿ⁺¹ − 1 |
| nouveau-7 | Entraînement - Valeur absolue, partie entière et inéquations | |2x − 3| ≤ 5 et |x + 1| > 3 sur la droite réelle (figure), |x − 1| + |x + 2| ≤ 5 par cas et par distances (figure), inéquation rationnelle avec tableau de signes, √(x + 3) > x + 1 (piège du carré, figure), ⌊x⌋ + ⌊−x⌋ et ⌊x⌋ + ⌊x + 1/2⌋ = ⌊2x⌋ (figure) |
| nouveau-8 | Entraînement - Équations et inéquations trigonométriques | sin 2x = cos x de deux façons (figure), équation du second degré en cos x, √3 cos x + sin x = √2 (forme R cos(x − φ)), cos x ≥ −1/2 et 2 sin²x + sin x − 1 ≤ 0 lus sur le cercle (figures) |
| nouveau-9 | Approfondissement - Majorer, minorer, encadrer : maximum, factorielle, sinus et cosinus | max et min de {x/(1 + x²)} (figure), partie minorée sans minimum {(−1)ⁿ + 1/n} (figure), n^{n/2} ≤ n! ≤ ((n + 1)/2)ⁿ, encadrements de sin et cos par des polynômes (dérivées successives, figure) et application numérique |
| nouveau-10 | Approfondissement - Formules d’addition : la valeur de cos(π/5) et la formule de Machin | cos 3a et sin 3a, cos(π/5) par sin 3θ = sin 2θ (pentagone : énoncé et corrigé), cos(2π/5), différence et produit (produit en somme), tan 2a, tan 4a, tan(4a − π/4) = 1/239, injectivité de tan → π/4 = 4a − b |
| nouveau-11 | Type concours - Système à paramètre et position relative de trois plans | échelonnement sans division par une expression qui peut s’annuler, discussion m ∉ {1, −2}, m = 1, m = −2, droites d’intersection parallèles à (1, 1, 1) : prisme (figure) |
| nouveau-12 | Type concours - Tangente de l’angle moitié et paramétrage rationnel du cercle | étude de t ↦ tan(t/2) et bijection (figure), droite Dᵤ issue de A(−1, 0) (énoncé et corrigé avec angle inscrit), Mᵤ = M(t), bijection ℝ → 𝒞 ∖ {A}, points rationnels, triplets pythagoriciens (3, 4, 5), (5, 12, 13), (15, 8, 17) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne reprend une méthode, un contexte
ou un exemple du cours (exemples du cours : Σ1/(k(k+1)), Π(1 + 1/k), somme alternée, Σ_{i≤j} j, système (1, 2, 3),
x/(x − 1) ≥ 2, Σn/(n² + k), [0 ; 1[, cos(π/12), cos(2x − π/3) = cos x, sin x ≥ 1/2 : aucun n’est repris).
Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention` ou `retenir` ;
`Solution:` courte.

## Figures (52 emplacements, 48 fichiers, toutes nouvelles, style livre)
- Cours (19) : télescopage, idée de Gauss, somme triangulaire, triangle de Pascal, droites, plans, |x − a| ≤ b, partie
  entière, cercle et définition de cos/sin, angles associés (×2), premier quadrant, produit scalaire (addition), courbes de
  sin et cos, aires sin x ≤ x ≤ tan x, tangente sur le cercle, courbe de tan, équations cos/sin, inéquation sin x ≥ 1/2.
  Fiche (3, réutilisées).
- Exercices (30 emplacements) : énoncés sans la réponse (triangle de Pascal à compléter, cercle gradué vierge, tableau des
  min(i, j), pentagone, droite Dᵤ) et corrigés complétés en vert (Pascal rempli, points placés, équerres, barres des
  coefficients, droites des systèmes, plans, angles associés à π/8, niveaux du tableau des min, triangle d’indices, droite
  réelle, graphe de |x − 1| + |x + 2|, racine, partie entière, solutions et arcs sur le cercle, quotient, suite, encadrement
  de sin, projetés du pentagone, prisme, tan(t/2), angle inscrit).
- `figures_livre.py` : 48/48, aucun texte sur un trait ; étiquettes d’angles en `\dfrac` (lisibles) ; toutes les figures
  ≤ 658 px de large (affichage en taille réelle dans le cadre de 328 px du téléphone) ; chaque PNG regardé (planches).

## Contrôles
- `verif_459.py` : **619 contrôles, 0 échec** (durée ≈ 16 s) — sympy pour toutes les identités, sommes (symboliques et
  pour de nombreuses valeurs de n), systèmes (solutions et chaque opération élémentaire), inéquations, valeurs
  trigonométriques, limites, dérivées ; équations trigonométriques vérifiées exactement + par recherche numérique de
  toutes les racines ; inégalités vérifiées sur des grilles de fractions exactes ; formule d’Euclide contrôlée
  exhaustivement (triplets primitifs, c ≤ 300) ; valeurs des figures. Aucun programme Python dans ce chapitre.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 460, fiche 398, 12 exercices, 52 figures).
- Mesure à 390 px (script temporaire sur toutes les formules, tous les tableaux et toutes les images, panneau par panneau) :
  **0 formule qui défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite** (après 3 passes de corrections :
  une cinquantaine de chaînes découpées — une égalité par ligne, équivalences en colonne —, formules en ligne scindées,
  tableaux de variations ramenés à ≤ 4 valeurs, figures ramenées à ≤ 656 px).
- `controle_apercu.mjs` (version finale) : **76 vues (38 téléphone 390 px + 38 ordinateur), 0 débordement, 0 erreur
  de formule, 0 $ brut, 0 image manquante, 0 élément trop large** ; 57 captures dans `captures/`, journal dans
  `captures_log.txt` (le processus est resté bloqué à la fermeture de Chrome après la dernière vue : arrêté, verrou
  `chrome_0.lock` libéré).
- Captures téléphone (`captures/` + captures de mesure) regardées en 2 passes : cours (début, sommes, angles associés,
  tangente, « À retenir »), fiche, énoncés et corrigés des exercices 7, 10, 12 ; puis contrôle après corrections.
- **Relecture finale** (comme un étudiant qui découvre), corrections faites : condition de Chasles (p ≤ m ≤ n, morceau
  vide permis) ; démonstration des aires détaillée (H, base, hauteur, aire de OIT) ; produit scalaire (normes égales à 1
  dites explicitement) ; exercice 3 (justification « plans non parallèles / droites d’intersection parallèles » par les
  vecteurs normaux) ; exercice 7 (cas x < −2 traité à part, tableau sur ]−2 ; +∞[) ; exercice 12 (factorisation par
  x + 1 rédigée avec P(x)) ; exercice 6 et 10 (étapes intermédiaires explicitées) ; fractions des tableaux et des
  étiquettes de figures en grand format (`\dfrac`) ; coefficients binomiaux de la fiche en `\dbinom`. Aucune notation
  utilisée sans définition (Q, N, D, P, s_k, b_k, c_k, θ sont introduits avant usage).

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 460 et fiche 398 rattachés dans `meta.json`.
- Les figures du cours et de la fiche sont toutes nouvelles (aucune image en ligne).
- Vocabulaire hors chapitre seulement signalé comme renvoi : borne supérieure/inférieure, développements limités,
  arctangente (chapitres suivants), existence de la partie entière admise (propriété d’Archimède, chapitre 5).

## Remarques pour les chapitres suivants
- `figures/figures.py` : fonction `cercle()` (cercle trigonométrique, étiquettes radiales en `\dfrac`), `lab_haut()`
  (étiquettes au-dessus d’une horizontale, sans toucher la droite), `_grille_triangle()` (tableaux d’indices),
  `_pascal()`, projection oblique `_proj()`/`_poly()` pour des plans de l’espace.
- Pièges du détecteur : un remplissage foncé (navy ≥ 30 %) sous un texte compte comme un « trait » → teintes ≤ 22 % ;
  une étiquette d’axe peut tomber sur une courbe (choisir `XLAB` côté libre, ou supprimer l’étiquette).
- Tableaux de signes / de variations : au plus 4 valeurs de x sur téléphone (avec 5 valeurs, le tableau fait ~350 px et
  défile, même hors encadré) ; sinon traiter un intervalle à part dans le texte.
- `sympy.solveset` sur des équations trigonométriques est lent et peu fiable : contrôle exact des solutions annoncées
  + recherche numérique des racines (fonctions `equation_trig`, `inequation_trig` de `verif_459.py`).
