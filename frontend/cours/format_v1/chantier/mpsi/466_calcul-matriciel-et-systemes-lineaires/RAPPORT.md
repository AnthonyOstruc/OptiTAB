# Rapport — MPSI / MP2I, notion 466 « Calcul matriciel et systèmes linéaires »

**État : prêt** (agent mpsi-466-calcul-matriciel, 2026-11-09 et 2026-11-10 : travail interrompu le 09/11 à 20 h 40 à la
demande du propriétaire, repris le 10/11 au même point — cours écrit, figures en cours). Neuvième chapitre MPSI au format v1,
sur le modèle des chapitres 114 (validé « excellent ») et 459 à 465.

Source : livre OptiTAB MPSI, chapitre 09 (essentiel, 24 exercices, corrigés, défi des carrés magiques,
`verifications/chapitre_09.py`), entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I
(BO spécial n° 1 du 11/02/2021, lignes 1085 à 1146 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier, sans hors-programme
(« toute technicité est exclue » : pas de rang, pas de déterminant au-delà d’une remarque d’ouverture sur ad − bc, pas
d’espaces vectoriels). Cours (467) et fiche (405) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé
officiel. `meta.json` du 09/11 : cours 467 et fiche 405 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation avec les autres chapitres (rien n’est refait) : chapitre 2 (459) — le pivot sur petits systèmes, Lᵢ ← Lᵢ + λLⱼ,
l’interprétation par plans et le système à paramètre m ne sont pas repris : le pivot est relu « en termes d’opérations
élémentaires, dans un contexte général » (matrice augmentée, E(A | B) = (EA | EB), système équivalent car E inversible,
échelonnée, inconnues principales/secondaires) ; chapitre 8 (465) — 𝓜₂(ℝ) léger, binôme dans un anneau, groupe des
inversibles, nilpotents : cités et appliqués à 𝓜ₙ(𝕂), sans redémonstration ; aucun exemple ni exercice de 459 ou 465 repris
(en particulier, ni la matrice nilpotente N² = 0 avec (I + N)ⁿ de 465, ni le système (m 1 1 ; 1 m 1 ; 1 1 m) de 459).

## Cours (`cours_467.txt`)
Objectifs, prérequis, introduction « un tableau qui agit ; le produit = composition », puis :
- **I. Matrices et combinaisons linéaires** : 𝓜ₙ,ₚ(𝕂), vocabulaire, notation [A]ᵢ,ⱼ ; combinaisons linéaires et règles ;
  symbole de Kronecker (propriété de sélection), matrices élémentaires, décomposition A = Σ aᵢ,ⱼEᵢ,ⱼ (unicité démontrée).
- **II. Produit matriciel** : AX (définition par lignes) puis **théorème AX = combinaison des colonnes** (figure) ; produit
  motivé par la composition de deux substitutions (calcul explicite) ; définition et figure ligne × colonne ; colonnes et lignes
  d’un produit (démontré) ; exemple rectangulaire AB (2 × 2) / BA (3 × 3) ; non-commutativité, figure « tourner puis étirer » ;
  bilinéarité, associativité (somme double), Iₙ (démontrées) ; Eᵢ,ⱼEₖ,ₗ = δⱼ,ₖEᵢ,ₗ (démontré, figure des dominos) ;
  Eᵢ,ⱼA et AEᵢ,ⱼ (démontré).
- **III. Transposée** : définition, figure, opérations (dont (AB)ᵀ = BᵀAᵀ démontré), XᵀX.
- **IV. L’anneau 𝓜ₙ(𝕂)** : structure, matrices scalaires ; non-commutativité, diviseurs de zéro, nilpotents (Eᵢ,ⱼ et
  (1 2 ; 2 4)(2 −4 ; −1 2) = 0) ; réflexes à abandonner ; puissances, binôme, méthode λIₙ + N avec exemple 3 × 3 (N³ = 0) ;
  diagonales et triangulaires (figure, produits démontrés, triangulaire stricte nilpotente démontrée) ; 𝒮ₙ(𝕂), 𝒜ₙ(𝕂),
  décomposition unique (analyse-synthèse) ; inversibles, GLₙ(𝕂), inverse d’une transposée (démontré), critère AX = 0,
  diagonales inversibles, cas n = 2 avec ad − bc (démontré, ouverture sur le déterminant).
- **V. Opérations élémentaires** : Tᵢ,ⱼ(λ), Dᵢ(λ), Pᵢ,ⱼ ; à gauche les lignes, à droite les colonnes (démontré, figure) ;
  inverses ; **elles préservent l’inversibilité** (démontré).
- **VI. Systèmes linéaires** : AX = B, système homogène ; **compatibilité ⟺ B combinaison des colonnes** (figure) ;
  **solutions = X₀ + solutions homogènes** (démontré, figure, lien avec les équations différentielles) ; pivot en termes
  d’opérations élémentaires (système équivalent démontré, matrice échelonnée avec figure, méthode, exemple 3 équations /
  4 inconnues avec deux paramètres, condition de compatibilité b₂ = b₁ + b₃ relue sur les colonnes).
- **VII. Calculer l’inverse** : caractérisation (inversible ⟺ AX = Y a une unique solution ⟺ AX = 0 ⇒ X = 0 ⟺ A se ramène
  à Iₙ, démontrée par le pivot) ; un inverse d’un seul côté suffit pour une matrice carrée (démontré, contre-exemple
  rectangulaire) ; méthode AX = Y et méthode de Gauss-Jordan sur la même matrice (figure) ; triangulaires : CNS et inverse
  triangulaire (démontré) ; « À retenir ».

## Fiche (`fiche_405.txt`)
Produit (encadré), lectures de AX et de AB, Eᵢ,ⱼEₖ,ₗ (encadré), transposée ; anneau, binôme (encadré), diagonales et
triangulaires, 𝒮ₙ / 𝒜ₙ ; inversibles, cas n = 2 (encadré), caractérisation, inverse à un côté ; tableau des opérations
élémentaires ; systèmes ; calcul d’un inverse ; 6 pièges ; réflexe. 4 figures réutilisées (produit, formes, opérations,
échelonnée).

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle / TD / écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Transformations du plan : lire, composer et comparer des matrices d’ordre 2 | colonnes = images de e₁, e₂, AX combinaison des colonnes ; projection, symétrie, cisaillement, N ; PS ≠ SP (composition) ; P² = P, S² = I, N² = 0 ; PR = 0 avec RP ≠ 0 ; inversibles ou non (critère AX = 0) ; 3 figures |
| nouveau-2 | Découverte - Matrices élémentaires et symbole de Kronecker : la matrice de décalage | décomposition sur les Eᵢ,ⱼ, produits par raccord des indices, Nᵏ = Σ Eᵢ,ᵢ₊ₖ par récurrence et Kronecker, indice de nilpotence exactement n, NNᵀ = Iₙ − Eₙ,ₙ ≠ NᵀN ; figure |
| nouveau-3 | Découverte - Opérations élémentaires : des produits matriciels à lire dans le bon ordre | matrices Q₁…Q₄, M = Q₄Q₃Q₂Q₁ (ordre), inverses des opérations, A = M⁻¹U, U triangulaire inversible ⇒ A inversible (préservation), A⁻¹ = U⁻¹M, opérations sur les colonnes (à droite) |
| nouveau-4 | Découverte - Transposée, matrices symétriques et antisymétriques | AAᵀ, AᵀA symétriques, produit de symétriques ⟺ commutation, XᵀAX = 0 (antisymétrique) et orthogonalité en dimension 2, A² symétrique, seule la partie symétrique compte dans XᵀMX, inverse d’une transposée (S⁻¹ symétrique, A⁻¹ antisymétrique) ; figure |
| nouveau-5 | Entraînement - Graphe et matrice d’adjacence : compter les chemins | [Aᵏ]ᵢ,ⱼ = nombre de chemins (récurrence, associativité), degrés, A², A³, énumération, triangles = (Σ[A³]ᵢ,ᵢ)/6, [A⁴]₁,₁ = 10 par A²A² ; 3 figures |
| nouveau-6 | Entraînement - Flux dans un réseau de rues : compatibilité et structure des solutions | mise en équations, MX = F (4 × 5), compatibilité ⟺ Σf = 0 (colonnes de somme nulle + échelonnement), solutions X₀ + x₄Y₁ + x₅Y₂, circulations homogènes, contraintes de positivité ; 3 figures |
| nouveau-7 | Entraînement - La matrice J : puissances par le binôme et inverse par la résolution d’un système | J² = nJ, (aIₙ + bJ)ᵏ par le binôme (somme binomiale), inverse par AX = Y (somme des inconnues), CNS a ≠ 0 et a + nb ≠ 0, formule pour k = −1, application « sommes de trois nombres » |
| nouveau-8 | Entraînement - La méthode de Gauss-Jordan : inverser, résoudre, et lire un échec | (M₁ \| I₃) → (I₃ \| M₁⁻¹) avec échange initial, résolution de deux systèmes, (M₁ᵀ)⁻¹ et (M₁²)⁻¹ sans pivot, paramètre t (inversible ⟺ t ≠ 2), cas t = 2 : noyau, relation 2C₁ − 2C₂ + C₃ = 0, compatibilité y₃ = y₁ + y₂ (L₃ = L₁ + L₂), solutions |
| nouveau-9 | Approfondissement - Commuter dans l’anneau des matrices : diagonales, centre et trace | commutant d’une diagonale (coefficients distincts ou non), centre de 𝓜ₙ(𝕂) = scalaires (diag(1,…,n) puis E₁,ⱼ), commuter avec GLₙ suffit (Eᵢ,ⱼ = Tᵢ,ⱼ(1) − Iₙ, Eᵢ,ᵢ = Dᵢ(2) − Iₙ), trace : tr(AB) = tr(BA), AB − BA ≠ Iₙ ; figure |
| nouveau-10 | Approfondissement - La matrice de Pascal : un inverse triangulaire et une formule d’inversion | Pₙ triangulaire à diagonale de 1 (CNS), P₃⁻¹ en remontant, conjecture, preuve PₙQₙ = Iₙ₊₁ par (1 − 1)ᵐ = δ, formule d’inversion de Pascal par (Pᵀ)⁻¹ = (P⁻¹)ᵀ, application aⱼ = 2ʲ ; 3 figures |
| nouveau-11 | Type concours - Croisements génétiques : matrices stochastiques, puissances et état limite | SU = U, produits et puissances stochastiques (associativité), inverse non stochastique ; chaîne de Mendel Lₖ₊₁ = LₖS (matrice ligne), PQ = 4I₃, SP = PD, Sᵏ = W + K/2ᵏ⁺¹ pour k ≥ 1 (faux pour k = 0), loi limite (1/4, 1/2, 1/4) indépendante du départ, ΛS = Λ ; 2 figures |
| nouveau-12 | Type concours - Les nombres complexes cachés dans les matrices réelles d’ordre 2 | sous-anneau commutatif 𝒞, isomorphisme ℂ ≅ 𝒞, conjugaison = transposition, 𝒞 corps (M Mᵀ = (a² + b²)I), rotations R(α)R(β) = R(α + β), R⁻¹ = Rᵀ, puissances, similitudes, A²⁰²⁶ = 2¹⁰¹³Ω, X² = −I : 2 solutions dans 𝒞, une infinité dans 𝓜₂(ℝ) (d = −a, a² + bc = −1) ; 2 figures |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne répète une méthode ou un contexte, et
aucun exemple du cours n’est repris (exemples du cours : (1 0 −2 ; 3 i 5), décomposition (4 −1 0 ; 0 2 7), A = (3 −1 ; 1 2) et
X = (1, 2), substitutions B = (1 2 ; 3 −1), A = (2 1 ; 1 −1), produit 2 × 3 / 3 × 2, R quart de tour et D, E₁,₂E₂,₃, matrices
(1 2 ; 2 4) et (2 −4 ; −1 2), A = 2I₃ + N, produit triangulaire, décomposition symétrique 3 × 3, T₂,₁(−2), D₃(5), P₁,₃,
système 3 × 4, matrice (1 1 0 ; 0 1 1 ; 1 0 1) inversée par les deux méthodes). Les trois façons d’inverser du programme
sont chacune dans un contexte différent : AX = Y avec une structure (ex. 7), Gauss-Jordan (ex. 8), remontée triangulaire
(ex. 10). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention`, `retenir` ou
`remarque` ; `Solution:` courte.

## Figures (34 emplacements, 30 fichiers, toutes nouvelles, style livre)
- Cours (11) : AX combinaison des colonnes, ligne × colonne, « tourner puis étirer » (DR ≠ RD), dominos Eᵢ,ⱼEₖ,ₗ,
  transposition, formes diagonale / triangulaires, à gauche les lignes / à droite les colonnes, compatibilité (colonnes
  proportionnelles), structure X₀ + Y, matrice échelonnée, Gauss-Jordan. Fiche (4, réutilisées).
- Exercices (19) : énoncés sans réponse (carré unité, graphe, réseau de rues, triangle de Pascal, graphe des croisements) et
  corrigés complétés en vert (images du carré, puissances du décalage, X ⟂ AX, chemins et triangles, solution particulière et
  circulations, DM / MD, P₃ et son inverse en damier, évolution de pₖ, qₖ, rₖ, similitude, orbites de e₁ par Ω et X₁).
- Toutes les données dessinées sont rangées dans `figures/figures.py` ; `verif_466.py` les relit et les recontrôle.
- `figures_livre.py` : 30/30, aucun texte sur un trait ; **toutes ≤ 654 px** (taille réelle dans le cadre de 328 px du
  téléphone) ; chaque PNG regardé (planches, 4 passes : graphes et réseau avec sommets nommés, légendes coupées en lignes
  courtes, étiquettes déplacées hors des droites, teintes ≤ 30 % sous le texte).

## Contrôles
- `verif_466.py` : **748 contrôles, 0 échec** (≈ 1 min). Exhaustif : Eᵢ,ⱼEₖ,ₗ = δⱼ,ₖEᵢ,ₗ pour toutes les tailles ≤ 3,
  effet de chaque matrice d’opération à gauche et à droite, inverses des opérations (n ≤ 4), chemins du graphe énumérés
  (k ≤ 5) ; générique sympy : bilinéarité, associativité, (AB)ᵀ, décompositions, binôme, X ↦ XᵀAX, tr(AB) = tr(BA), centre
  (n ≤ 4) ; tests aléatoires à graine fixe des théorèmes (triangulaires, nilpotence, caractérisation de l’inversibilité,
  préservation, inverses de symétriques / antisymétriques, matrices stochastiques) ; chaque produit, inverse, puissance
  (formules testées sur de nombreux exposants, A²⁰²⁶ calculée exactement), système, échelonnement affiché et contre-exemple ;
  valeurs des figures ; forme du texte (12 exercices, Id, difficultés, types, titres sans symbole, méthode et résultat dans
  chaque question, encadrés équilibrés, aucune formule paresseuse, aucun < ou > nu, aucun `aligned` qui commence par un
  crochet, notations officielles, titres officiels).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 467, fiche 405, 12 exercices, 34 emplacements de figures).
- `controle_apercu.mjs` avec captures : **76 vues (38 téléphone + 38 ordinateur), 0 débordement, 0 erreur de formule, 0 $
  brut, 0 image manquante, 0 élément trop large** (`captures_log.txt`) ; le processus est resté bloqué à la fermeture de
  Chrome (défaut connu, déjà signalé par les agents 459 à 465) : arrêté (mon processus), mon verrou `chrome_0.lock` libéré.
- Mesure à 390 px (script temporaire de session, panneau par panneau, 3 484 formules et 34 images mesurées) : 1re passe
  57 formules réduites, 20 qui défilaient (une seule formule répétée), 40 images réduites (figures de 657 à 709 px) ; après
  3 passes : **0 formule qui défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite**.
- Captures téléphone regardées : le cours **en entier** (29 tranches, l’outil standard ne capture que 28 800 px sur 50 600),
  la fiche (4), énoncés et corrigés des exercices 1, 2, 3, 6, 8, 11, 12 ; puis contrôle après corrections.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures). Corrections faites :
- **défaut de rendu trouvé sur les captures** : un `\begin{aligned}` dont la première ligne commence par « [ » perd ce crochet
  (MathJax le lit comme l’option de placement [t]/[b]) — 4 cas corrigés par `\left[ … \right]` (cours : [λ(A + B)]ᵢ,ⱼ et
  [(AB)C]ᵢ,ₗ ; exercices 5 et 10) et contrôle ajouté dans `verif_466.py` ;
- cours : figure AX décrite « en mettant bout à bout 1·C₁ et 2·C₂ » (au lieu de « parallélogramme »), fractions en ligne de la
  décomposition symétrique en `\dfrac`, démonstration de Pᵢ,ⱼA mise en colonne ; fiche : décomposition en `\dfrac` ;
- exercice 11 : notations sᵢ,ⱼ, tᵢ,ⱼ introduites, I₃ remplacé par Iₙ dans la partie générale, « Par exemple » remplacé par
  « En conditionnant » (les trois égalités sont toutes nécessaires), ΛS calculé coefficient par coefficient ;
- exercice 12 : récurrence des puissances de R(θ) rédigée (au lieu de « récurrence immédiate »), titre sans symbole ;
- exercices 3, 4, 7, 8, 9, 10, 12 : une trentaine de chaînes d’égalités découpées (une égalité par ligne).
Aucune notation utilisée sans définition (Kronecker, Eᵢ,ⱼ, [A]ᵢ,ⱼ, Tᵢ,ⱼ(λ), Dᵢ(λ), Pᵢ,ⱼ, diag, 𝒮ₙ, 𝒜ₙ, GLₙ, Qₖ, U, M,
N, J, U, s, σ, Mₜ, Pₙ, Qₙ, W, K, Λ, 𝒞, φ, R(θ), Ω, X₁, tr sont introduits avant usage) ; aucun « on voit facilement » ; chaque
démonstration annonce son idée ; chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 467 et fiche 405 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois vers d’autres chapitres seulement cités : ch. 2 (pivot, binôme), ch. 4 (équations différentielles linéaires :
  même structure X₀ + Y), ch. 8 (anneau, groupe des inversibles, binôme dans un anneau), second semestre (déterminant, en
  ouverture). L’exercice 11 utilise la formule des probabilités totales (lycée). La trace (programme du second semestre)
  n’apparaît que dans l’exercice 9, définie dans l’énoncé, « sans technicité ».
- Verrous : je n’ai pris que `chrome_0.lock` (contrôle standard, libéré après l’arrêt de mon processus bloqué) et, pour
  mes scripts de mesure et de captures, un emplacement libre de numéro ≥ 3, libéré à la fin ; les `lualatex_*.lock`
  présents appartiennent à l’autre agent (467) : non touchés.

## Remarques pour les chapitres suivants
- MathJax : ne jamais commencer la première ligne d’un `aligned` (ou d’un `cases`) par « [ » : écrire `\left[ … \right]`
  ou `&[ … ] \\ &= …`.
- Les figures doivent faire **≤ 656 px** pour s’afficher en taille réelle (cadre de 328 px) ; les légendes longues sous
  la figure sont presque toujours la cause d’un dépassement.
- Graphes / réseaux : définir les sommets comme nœuds nommés **avant** les arêtes et tracer `(a) -- (b)` : sinon le
  détecteur signale « texte sur un trait » (l’arête passe sous le cercle dans la version sans texte).
- `controle_apercu.mjs` ne capture que 28 800 px : pour un long cours, captures complémentaires par tranches.
- `figures/figures.py` : `grille_cases()` (matrices dessinées case par case, teintes par ligne ou par colonne),
  `parens()` (parenthèses de matrice), `_panneau_carre()` (image du carré unité, colonnes en bleu / orange),
  `_reseau()` (réseau orienté à sommets nommés), `_domino()`.
