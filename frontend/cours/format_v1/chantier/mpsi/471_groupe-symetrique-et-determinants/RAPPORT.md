# Rapport — MPSI / MP2I, notion 471 « Groupe symétrique et déterminants »

**État : prêt** (agent mpsi-471-groupe-symetrique-determinants, 2026-11-10). Quatorzième chapitre MPSI au format v1, sur le modèle des
chapitres 114 (validé « excellent »), 459 à 470 et 472 à 475.

Source : livre OptiTAB MPSI, chapitre 14 (`chapitres/14-groupe-symetrique-determinants.tex`, corrigés, défi,
`verifications/chapitre_14.py`), entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial
n° 1 du 11/02/2021, lignes 1661 à 1743 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier : A (Sₙ, cycles, transpositions,
décomposition en cycles disjoints — existence, unicité, commutativité —, décomposition en transpositions, signature) et B a) à f)
(formes n-linéaires alternées, antisymétrie, effet d’une permutation, famille liée ; det_B, unicité, formule en coordonnées, aire et
volume orientés, comparaison de det_B et det_B′, critère de base ; déterminant d’un endomorphisme, d’une composée, automorphismes ;
déterminant d’une matrice, n-linéarité en colonnes puis en lignes, det(λA) = λⁿ det A, produit, inversibilité, morphisme surjectif
de GL sur 𝕂*, transposée ; opérations élémentaires, cofacteurs, développement, triangulaires, Vandermonde et lien avec Lagrange ;
comatrice, A Com(A)ᵀ = Com(A)ᵀ A = det(A) Iₙ, inverse). Démonstrations non exigibles respectées : décomposition en cycles (idée de
preuve signalée « non exigible »), existence de la signature (admise dans le cours, **construite en exercice 9**), existence de det_B
(idée signalée « non exigible ») ; l’unicité de det_B et toutes les autres propriétés sont démontrées. Rien de hors programme :
pas de déterminant par blocs (seule la matrice diag(1, M) sert de notation dans une preuve), pas de groupe alterné nommé, l’« ordre »
d’une permutation n’est défini que dans l’exercice 5, les formules de Cramer ne sont établies qu’en exercice 8.
Cours (472) et fiche (410) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 10/11 : cours 472 et fiche 410 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple ni exercice repris) : chapitre 8 (465) — S_X, symétries du triangle, non-commutativité
cités ; chapitre 9 (466) — ad − bc et Ã d’ordre 2 repris comme point de départ et retrouvés par la comatrice ; chapitres 12-13
(469, 470) — rang, matrices extraites, similitude utilisés ; le paramétrique (1,1,m) du chapitre 12, le min(i, j) et le (i + j)
du chapitre 13, Gershgorin, Hilbert/Gram (475), P ↦ P + P′, P ↦ XP′ − P, P ↦ P(1 − X), endomorphismes de 𝓜ₙ (trace) évités ;
chapitre 16 (473) — n! cité, dérangements non repris ; chapitre 17 (474) — records non repris ; chapitre 10 (467) — Lagrange relié
à Vandermonde ; chapitre 3 (460) — j et e^{iθ} utilisés ; chapitre 7 (464) — PPCM, congruences utilisés.

## Cours (`cours_472.txt`, 760 lignes, 12 emplacements de figures)
Objectifs, prérequis, entrée par « ad − bc = aire orientée », fil du chapitre en 6 points, **carte du chapitre**, puis :
- **I. Le groupe symétrique** : définition, écriture à deux lignes, produit lu de droite à gauche (exemple dans S₄ dans les deux ordres,
  figure de la composition), cycles et transpositions (exemple, calculs sur un cycle démontrés, piège des deux écritures), **cycles
  disjoints commutent** (démontré), **décomposition en cycles disjoints** (idée de preuve par les boucles, non exigible), méthode,
  exemple dans S₉ (figure des boucles), puissance σ²⁰²⁶ par les cycles.
- **II. Transpositions et signature** : cycle = produit de p − 1 transpositions (démontré par récurrence), toute permutation est un
  produit de transpositions (démontré), non-unicité ; **signature** (unicité démontrée, existence admise avec renvoi à l’exercice 9),
  conséquences démontrées (parité, (−1)^{p−1}, morphisme, n!/2 permutations paires), méthode, piège longueur/parité.
- **III. Formes n-linéaires alternées** : intuition de l’aire orientée en quatre règles (3 figures : aire ±5, hauteurs qui s’ajoutent,
  glissement), calcul de ad − bc par les seules règles, volume orienté (figure 3D) ; définition, **antisymétrie**, **effet d’une
  permutation**, **familles liées** (démontrés) ; **théorème du déterminant dans une base** (unicité et formule démontrées, existence
  esquissée « non exigible »), notation, n = 2 et **Sarrus** (figure), piège de Sarrus en dimension 4, aire/volume, base directe ;
  **changement de base** et **caractérisation des bases** (démontrés), méthode et exemple dans ℝ₂[X].
- **IV. Endomorphismes et matrices** : intuition (figure : un quadrillage devient un quadrillage de parallélogrammes d’aire triple),
  **det u indépendant de la base** (démontré), interprétation, exemples (homothétie, symétrie (−1)^{dim G}, projecteur, rotation),
  **composée, automorphismes, morphisme surjectif de GL(E) sur 𝕂*** (démontrés), piège de non-linéarité ; déterminant d’une matrice,
  lien avec les endomorphismes, **théorème des propriétés** (1 à 6 démontrés, dont det(Aᵀ) = det A par la formule), pièges,
  antisymétrique d’ordre impair, invariant de similitude.
- **V. Calcul** : opérations élémentaires (démontrées ; figure du glissement), deux erreurs classiques ; **triangulaires** (démontré) ;
  méthode du pivot et exemple 4 × 4 (Δ = 9) ; mineurs, cofacteurs (figure mineur + damier), **développement** (démontré par la
  linéarité, les échanges voisins et diag(1, M)), méthode, exemple 4 × 4 (Δ = −12) ; **Vandermonde** (démontré par opérations et
  récurrence), **lien avec les polynômes de Lagrange** (démontré), exemple des nœuds −1, 0, 1 (figure des trois polynômes).
- **VI. Comatrice** : motivation par Ã, définition, **A Com(A)ᵀ = Com(A)ᵀ A = det(A) Iₙ** et inverse (démontrés), ordre 2, inverse
  d’ordre 3, à quoi sert la comatrice ; « À retenir ».

## Fiche (`fiche_410.txt`, 3 figures réutilisées)
Sₙ et cycles (méthode), transpositions et signature, formes alternées et encadré « déterminant dans une base », endomorphismes et
matrices (tableau des propriétés), tableau des opérations, triangulaire, développement, encadré Vandermonde, comatrice, 6 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`, 55 questions) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Permutations : composer, inverser, décomposer en cycles et calculer une signature | τ donné par des cycles **non disjoints**, στ ≠ τσ, inverse, transpositions, signatures et morphisme, conjugaison π c π⁻¹ = (π(a₁) … π(a_p)) démontrée et appliquée ; 2 figures |
| nouveau-2 | Découverte - Aires et volumes orientés : parallélogramme, droites parallèles et tétraèdre | aire orientée et base directe, alignement, droites « même aire » parallèles à (AB), volume d’un parallélépipède et d’un tétraèdre (1/6), équation d’un plan par det = 0 ; 4 figures (plan et espace, énoncé/corrigé) |
| nouveau-3 | Découverte - Calculer un déterminant d’ordre 4, puis exploiter les propriétés du déterminant | pivot (−8), det de Mᵀ, −M, 3M, M⁻¹, M⁵, MMᵀ ; vrai/faux (det(A + B), det(AB) = det(BA), cas rectangulaire faux, det nul sans lignes proportionnelles) ; nilpotente, A² = −Iₙ ⇒ n pair (et faux sur ℂ) |
| nouveau-4 | Découverte - Déterminant d’un endomorphisme : changements de variable et dérivation | P ↦ P(aX + b) : det a^{n(n+1)/2}, composée φ_{ac, bc+d}, réciproque ; dérivation sur Vect(xᵏeˣ) : det 1, primitive de x²eˣ sans IPP, D − λ id : det (1 − λ)³, λ = 2 résolu, λ = 1 sans solution dans F |
| nouveau-5 | Entraînement - Le mélange parfait d’un jeu de cartes : cycles et ordre d’une permutation | ordre (existence), ordre = PPCM des longueurs (démontré), mélange de 10 cartes (cycles, signature, ordre 6), 52 cartes par congruences (ordre 8), **programme exécuté** ; 2 figures |
| nouveau-6 | Entraînement - Déterminants tridiagonaux : une récurrence linéaire d’ordre 2 | développement (deux mineurs), D_n = xD_{n−1} − yD_{n−2}, résolution sans cas par D_n − aD_{n−1} = bⁿ, applications 2^{n+1} − 1, n + 1, sin((n+1)θ)/sin θ et valeurs non inversibles ; figure des mineurs |
| nouveau-7 | Entraînement - Le déterminant circulant d’ordre 3 : factorisations et inégalité arithmético-géométrique | Sarrus et somme des colonnes, somme de carrés, a³ + b³ + c³ ≥ 3abc et IAG à trois termes, vecteurs (1, ω, ω²), CV = VΔ avec V de Vandermonde, factorisation par j, inversibilité réelle ; 2 figures |
| nouveau-8 | Entraînement - Formules de Cramer : rapports d’aires et coordonnées barycentriques | Cramer démontré par multilinéarité/alternance, x = det(w, v)/det(u, v) rapport d’aires, déterminant à colonne de 1 = 2[PQR], coordonnées barycentriques = rapports d’aires, signes et intérieur du triangle ; 4 figures |
| nouveau-9 | Approfondissement - Construire la signature par le nombre d’inversions | diagramme de croisements, N((i j)) = 2(j − i) − 1, N(πs_k) = N(π) ± 1, tri à bulles, ε′ = (−1)^N morphisme ⇒ **existence de la signature** ; 3 figures |
| nouveau-10 | Approfondissement - Vandermonde au travail : un déterminant lacunaire, des exponentielles et des sommes de puissances | méthode polynomiale (W = (a + b + c)V), liberté de (e^{λₖx}), Σ z_kᵖ = 0 pour p ≤ n ⇒ tous nuls (regroupement + Vandermonde), contre-exemple (1, j, j²) |
| nouveau-11 | Type concours - Le jeu de taquin : un invariant de parité | coup = composition par une transposition, invariant ε × couleur de la case vide, défi 14-15 et position décalée impossibles, taquin 2 × 2 complet (tour du carré = 3-cycle), taquin 3 × 3 : 9!/2 positions (**programme exécuté**) ; 3 figures |
| nouveau-12 | Type concours - La comatrice : rang, déterminant et matrices inversibles à coefficients entiers | det Com = (det A)^{n−1}, Com = det(A)(A⁻¹)ᵀ, rang de Com (n, 1, 0) par les extraites, exemple de rang 2 (Com = YXᵀ), inverse entier ⟺ det = ±1, inversion de B |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés (signature par les cycles :
ex. 1 ; par les inversions : ex. 9 ; par un invariant de jeu : ex. 11 ; calcul par pivot : ex. 3 ; par récurrence : ex. 6 ; par somme des
colonnes et diagonalisation : ex. 7 ; par méthode polynomiale : ex. 10 ; det d’endomorphisme : ex. 4 ; géométrie : ex. 2 (aires/volumes)
et ex. 8 (Cramer, barycentres) ; comatrice : ex. 12). Aucun exemple du cours repris (exemples du cours : S₄ (2 4 3 1)/(3 2 1 4),
(2 5 3), σ ∈ S₉, u = (3, 1), v = (1, 2), (1 + X, X + X², 1 + X²), rotation, projecteur/symétrie, antisymétrique impaire, pivot Δ = 9,
développement Δ = −12, nœuds −1, 0, 1, comatrice de (1 2 0 ; 0 1 1 ; 1 0 1)). Chaque corrigé : `methode` (pourquoi cette méthode),
étapes détaillées, `resultat`, et `attention`, `retenir` ou `remarque` (erreurs classiques : det(λA) = λⁿ det A, det(A + B), signe
(−1)^{i+j}, ordre d’une composée, longueur et parité d’un cycle, positivité dans l’IAG) ; `Solution:` courte.

## Figures (36 emplacements, 32 fichiers, toutes nouvelles, style livre)
- Cours (12 emplacements, 11 fichiers) : carte, composition στ dans S₄ (chemin vert), boucles de σ ∈ S₉, aire orientée ±5, hauteurs
  qui s’ajoutent, glissement (réutilisé pour l’opération élémentaire), parallélépipède (arêtes cachées), Sarrus (bandes + et −), image
  d’un quadrillage (aire triple), mineur Δ₂,₃ et damier des signes, polynômes de Lagrange. Fiche : 3 réutilisées.
- Exercices (24 emplacements, 21 fichiers) : énoncés **sans la réponse** (flèches de σ, points A, B, D, tétraèdre PQRS, mélange de
  10 cartes, matrice circulante, vecteurs u, v, w, triangle ABC avec M et N, diagramme de croisements, taquin départ/défi) et corrigés
  **complétés en vert** (cycles de σ et τ, droites « ± 11 », parallélépipède de volume 9, cycles du mélange, mineurs de T₅, somme des
  colonnes, parallélogrammes d’aires 5 et 10, aires 3, 3, 6 et −3, 8 croisements, effet de s₄, damier, tour du carré).
- Toutes les données dessinées sont dans `figures/figures.py` ; `verif_471.py` l’importe et recontrôle les valeurs. La permutation de
  l’exercice 9 a été choisie (σ = (4 5 1 6 2 3)) pour que ses 8 croisements soient distincts : avec la première idée, trois segments
  étaient concourants et deux croisements se confondaient. La projection du tétraèdre a été choisie par une recherche numérique
  (aucune face vue par la tranche).
- `figures_livre.py` : 32/32, **aucun texte sur un trait** ; **toutes ≤ 650 px** ; chaque PNG regardé (planches, 3 passes : boîtes de
  la carte qui se chevauchaient, étiquettes A/D sur des droites, carré unité trop petit, légendes trop larges, notes resserrées).

## Contrôles
- `verif_471.py` : **288 contrôles, 0 échec** (≈ 30 s). Vérifications **exhaustives** par itertools : décomposition en cycles de toutes
  les permutations de S₇, c^k = id ⟺ p | k pour tous les cycles de S₆, signature = (−1)^{inversions} = det de la matrice de permutation
  sur S₁ … S₆, morphisme sur S₄ et S₅, unicité de la signature sur S₃ (64 applications testées), conjugaison de tous les cycles par
  toutes les π de S₅, ordre = PPCM sur S₆, N(πs_k) = N(π) ± 1 et tri à bulles sur S₂ … S₆, ε′ morphisme sur S₃ … S₅ ; 9! positions
  du taquin 3 × 3 (181 440 avec I = 1, parcours en largeur : 181 440 atteignables, toutes avec I = 1), taquin 2 × 2 complet, marches
  aléatoires sur les trois tailles ; 15 625 triplets d’entiers de Gauss (sommes de puissances). Calcul exact sympy : formule de
  Leibniz, Sarrus, formes alternées (toutes les σ de S₄ sur 25 matrices), changement de base, det u indépendant de la base, produit,
  transposée, λⁿ, opérations, développement selon toutes les lignes et colonnes, Vandermonde (n ≤ 5, avec les opérations), Lagrange,
  comatrice, et **toutes les valeurs des 12 exercices** (rangs et comatrices de matrices aléatoires de rang n, n − 1, ≤ n − 2 pour
  n ≤ 5, matrices entières, D_n symbolique jusqu’à n = 8, circulant avec j exact, Cramer sur 20 systèmes, etc.). Les **deux programmes**
  de l’énoncé (ex. 5 et 11) sont extraits, exécutés, et leur sortie comparée au bloc `console` ; lignes ≤ 35 caractères. Forme : 12
  exercices, types, difficultés, titres, méthode + résultat dans chaque question, nombre de questions = « ## Question » = lignes de
  solution, encadrés équilibrés, aucun < ou > nu, aucun `\qquad`, aucun `aligned` commençant par « [ », formules indentées, positions
  d’images = correspondance.
- `verifier_notion.py` : **OK, 0 problème** (cours 472, fiche 410, 12 exercices à créer, 36 emplacements, 0 image en ligne).
  Avec `--navigateur`, `controle_apercu.mjs` est resté bloqué à la fermeture de Chrome (défaut connu, node à 100 % CPU) : arrêté
  (mon processus). Contrôle navigateur final lancé directement sur l’aperçu à jour, avec captures : **76 vues sur 76 à 0** (38 téléphone
  390 px + 38 ordinateur : cours, fiche, énoncé / étapes / solution des 12 exercices) — débordement 0 px, 0 erreur de formule, 0 $ brut,
  0 image manquante, 0 bloc en erreur, 0 élément trop large (`captures_log.txt`, 57 captures dans `captures/`). Même blocage à la
  fermeture après la dernière vue : processus arrêté, mon verrou `chrome_0.lock` (créé à la même seconde que le processus) supprimé.
- Mesure à 390 px (script de session `471_mesure.mjs`) : 1re passe 2 formules qui défilaient, 44 réduites, 4 images réduites ; après
  découpages (une égalité par ligne, formules longues scindées en deux formules en ligne, solutions reformulées) et figures resserrées :
  **0 formule qui défile, 0 formule réduite, 0 tableau, 0 code, 0 image réduite**.
- Captures téléphone regardées en 2 passes (69 tranches : cours en 29 tranches, fiche, énoncés / étapes / solutions des 12 exercices) ;
  après la 1re passe, figure du mineur agrandie (cases et ∗ trop petits sur téléphone).

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier. Corrections faites : accord « aires orientées (resp. volumes orientés) » ; « en tenant
compte » ; « invariant de similitude » reformulé (seul le rang et la trace viennent du chapitre « Matrices ») ; **surjectivité** du
morphisme det de GL sur 𝕂* ajoutée (le programme dit « sur ») avec sa preuve ; phrase « inutilisable dès n = 4 » nuancée (24 et 120
termes) ; fiche : base (e₁, …, eₙ) nommée avant la formule ; exercice 8 : accord « aires orientées (ou volumes orientés) » ; exercice 11 :
le calcul du tour du carré rappelle pourquoi chaque coup compose par une transposition. Vérifié : aucune notation utilisée sans
définition (σ, τ, π, ρ, s_k, N, ε′, φ_{a,b}, f_k, F, D, T_n, D_n, C, X_ω, λ_ω, V, Δ, S, S_i, [PQR], W, q_k, b_i, m_i, I(π), Com),
aucun « on voit facilement », chaque démonstration annonce son idée, chaque théorème dit à quoi il sert, chaque corrigé dit pourquoi
la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 472 et fiche 410 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; le cours réutilise `c_cisaillement` aux emplacements 6 et 10, la fiche
  réutilise `c_cycles`, `c_aire`, `c_mineur`.
- Notation : `\operatorname{det}_{\mathcal{B}}` (et non `\det_{\mathcal{B}}`, que MathJax mettrait en indice sous l’opérateur en mode
  centré) ; cycles écrits `(1\ 4\ 6)` ; Sₙ noté `S_n` comme aux chapitres 465 et 473.
- Renvois seulement cités : « Structures algébriques usuelles » (S_X), « Calcul matriciel » (ad − bc, Ã), « Matrices » (rang, extraites,
  similitude), « Polynômes » (Lagrange), « Arithmétique » (PPCM, congruences), « Dénombrement » (n!).

## Remarques pour les chapitres suivants
- `figures/figures.py` : `boucle()` (cycle d’une permutation en boucle de sommets), `fleches_perm()` (diagramme sagittal),
  `_diagramme()` + `croisements()` (diagramme de croisements, points de croisement calculés), `paral_aretes()` + `proj(…, pr=…)`
  (parallélépipède avec arêtes cachées pour une projection oblique paramétrable ; vérifier que le sommet caché n’est pas voisin de
  l’origine des vecteurs), `grille_cases()` + `barres()` (déterminants dessinés), `_taquin()`.
- Dans un diagramme de croisements, des segments reliant deux progressions arithmétiques sont concourants : vérifier numériquement
  que les croisements sont distincts avant de choisir la permutation.
- Un `sp.simplify` sur un déterminant d’exponentielles bloque le script de vérification : tester numériquement.

## Reprise des schémas — 17/11 18 h 38
1 schéma au cours (II.1) : quatre cartes rangées en 3 échanges, permutation impaire. Vérificateur verif_471 périmé (« nouveau-5 »)
