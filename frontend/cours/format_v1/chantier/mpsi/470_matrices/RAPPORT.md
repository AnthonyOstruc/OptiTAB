# Rapport — MPSI / MP2I, notion 470 « Matrices »

**État : prêt** (agent mpsi-470-matrices, 2026-11-10). Treizième chapitre MPSI au format v1, sur le modèle des chapitres
114 (validé « excellent »), 459 à 469 et 473.

Source : livre OptiTAB MPSI, chapitre 13 (`chapitres/13-matrices.tex`, corrigés, défi, `verifications/chapitre_13.py`),
entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 1567
à 1660 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (A : matrices et applications linéaires, application canoniquement
associée, systèmes ; B : changements de bases, équivalence et rang, similitude et trace), avec 𝕂 = ℝ ou ℂ, sans hors-programme.
Cours (471) et fiche (409) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel « Matrices ».
`meta.json` du 10/11 : cours 471 et fiche 409 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Matrices par blocs : elles **ne figurent pas** dans la section « Matrices » du programme MPSI 2021 (le calcul par blocs est au
programme de deuxième année). Elles servent seulement de notation (forme $J_r$, base adaptée, formes des matrices de l’exercice 8,
figure de l’exercice 10), sans théorie du calcul par blocs. Le déterminant (chapitre 14) n’est utilisé nulle part : il est seulement
cité comme futur invariant de similitude ; les « valeurs propres » ne sont jamais nommées (on parle de vecteurs tels que u(x) = λx et
de « λ tels que A − λIₙ n’est pas inversible »).

Articulation (rien n’est refait, aucun exemple ni exercice repris) :
- chapitre 9 (466) : produit, transposée, inverse, opérations élémentaires, pivot, Gauss-Jordan sont utilisés sans être refaits ;
  « un inverse d’un seul côté suffit » et le critère des matrices triangulaires, prouvés au chapitre 9 par le pivot, sont
  **redémontrés par les applications linéaires**, comme le demande le programme (« retour sur… ») ; l’exemple obligatoire du
  programme (multiplication par a + ib dans la base (1, i)) est traité en cours, en renvoyant aux matrices M(a, b) du chapitre 9,
  sans refaire l’exercice publié ; aucun exercice n’utilise J, Pascal, le commutant, les graphes, Markov, ℂ dans 𝓜₂(ℝ) ou le décalage ;
  la trace, seulement rencontrée dans l’exercice 9 du chapitre 9, est ici définie officiellement (et l’exercice 9 de 470 ne refait
  pas « AB − BA ≠ Iₙ ») ;
- chapitre 12 (469) : bases, dimension, détermination par l’image d’une base, théorème du rang (forme géométrique), projecteurs,
  symétries, base incomplète sont utilisés ; aucun exercice de rang 1, d’homothéties, de Fitting, de Sylvester ou d’Hermite ; la
  dimension de 𝓛(E, F) est retrouvée par l’isomorphisme matriciel ;
- chapitre 3 (460) : forme trigonométrique, pour la similitude z ↦ (a + ib)z.

## Cours (`cours_471.txt`, 13 emplacements de figures)
Objectifs, prérequis, phrase d’entrée et fil du chapitre en 5 points, **carte du chapitre**, puis l’exemple fil rouge **« une même
application, deux matrices »** (la symétrie s(x, y) = (−x + y, y), illisible dans la base canonique, diag(1, −1) dans une base
adaptée, figure) :
- **I. Matrice d’une application linéaire** : matrice d’un vecteur, d’une famille (exemple polynôme dans deux bases),
  isomorphisme des coordonnées (démontré) et méthode ; matrice dans un couple de bases (figure de lecture des colonnes), d’un
  endomorphisme, méthode, dérivation R₃[X] → R₂[X], **ℂ vu comme plan réel** (exemple du programme), matrices de référence
  (identité, homothétie, projecteur et symétrie en base adaptée, figure 3D) ; **Y = AX** (démontré, réciproque utile) ;
  **isomorphisme 𝓛(E, F) ≃ 𝓜ₙ,ₚ(𝕂)** (démontré) ; **matrice d’une composée** (démontrée, figure), dérivée seconde ;
  **isomorphisme d’anneaux 𝓛(E) ≃ 𝓜ₙ(𝕂)** et conséquences (projecteur ⇔ A² = A…) ; **isomorphismes et matrices inversibles**
  (démontré, GL(E) ≃ GLₙ(𝕂)), exemple P ↦ P + P′ inversé sans pivot.
- **II. Noyau, image et rang d’une matrice** : application canoniquement associée ; colonnes → image, lignes → équations du
  noyau, théorème du rang (démontré) ; exemple 3 × 4 de rang 2 ; **les notions de rang coïncident** (démontré) ;
  **caractérisations de l’inversibilité** (démontrées) ; **inverse d’un seul côté** (démontré par les applications linéaires,
  contre-exemple rectangulaire) ; **retour sur les triangulaires** (démontré par les colonnes) ; **systèmes** : noyau, rang du
  système, dimension p − r, compatibilité B ∈ Im A, structure affine, Cramer (démontrés), exemple et figure 3D (plan image).
- **III. Changements de bases** : matrice de passage, **P = Mat_{B′,B}(id)** (démontré : inverse, enchaînement), toute matrice
  inversible est de passage ; **X = PX′** (démontré, exemple, figure « un vecteur, deux bases », mise en garde sur le sens) ;
  **A′ = Q⁻¹AP** (démontré, diagramme) ; **A′ = P⁻¹AP** (démontré) et **schéma mnémotechnique** (figure « remonter, appliquer,
  redescendre ») ; mise en garde P⁻¹AP / PAP⁻¹ avec contrôle AP = PA′ ; retour à la symétrie ; **chercher une base où la matrice
  est simple** (méthode, endomorphisme de carré nul).
- **IV. Matrices équivalentes et rang** : J_r (figure), **forme normale** (démontrée), matrices équivalentes (relation
  d’équivalence, interprétation, démontrées), **rang r ⇔ équivalente à J_r**, classification par le rang (démontré),
  **rg Aᵀ = rg A** (démontré) et conséquences, **matrices extraites** (rang ≤, caractérisation par les extraites inversibles,
  démontrées, figure), **opérations élémentaires** : lignes → noyau, colonnes → image, rang (démontré), mise en garde, méthode et
  exemple jusqu’à J₂.
- **V. Matrices semblables et trace** : similitude (relation d’équivalence, interprétation géométrique, semblables ⇒ équivalentes,
  réciproque fausse, démontrés ; figure des classes dans 𝓜₂(𝕂)), invariants (démontrés), méthode « semblables ou non » ;
  **trace** (linéarité, tr(AB) = tr(BA) pour des rectangulaires, invariance par similitude, démontrées ; pièges : non
  multiplicative, seulement circulaire), **trace d’un endomorphisme**, **trace d’un projecteur = rang** (démontré), trace d’une
  symétrie ; « À retenir ».

## Fiche (`fiche_409.txt`, 4 figures réutilisées du cours)
Dictionnaire (6 points) ; noyau, image, rang, inversibilité, encadré « systèmes » ; tableau des formules de changement de bases et
schéma mnémotechnique ; encadré « forme normale », transposée, extraites, opérations ; similitude, invariants, encadré « trace » ;
6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Matrices d’une application linéaire : colonnes, couple de bases et composée | u : ℝ³ → ℝ² ; Y = AX ; noyau ; bases B′ = (e₁, e₂, k) et C′ = (u(e₁), u(e₂)) donnant J₂ directement, puis par Q⁻¹AP ; permutation circulaire c (C³ = I₃), u ∘ c ↔ AC, c ∘ u sans objet |
| nouveau-2 | Découverte - Changement de base dans le plan : une dilatation vue dans deux bases | P, P⁻¹, X′ = P⁻¹X (erreur PX signalée), D = diag(1, 3), A = PDP⁻¹ (erreur P⁻¹DP chiffrée), f(3, 4) de deux façons, A⁻¹ et Aᵏ pour k ∈ ℤ ; 2 figures (réseau a v₁ + b v₂, puis chemins verts/orange) |
| nouveau-3 | Découverte - Produit vectoriel par un vecteur fixe : noyau, image et compatibilité | matrice lue ligne par ligne, Aᵀ = −A, Ker A = Vect(a), Im A plan y₁ + 2y₂ + 2y₃ = 0 (relations entre colonnes et entre lignes), compatibilité de a ∧ w = b, solutions affines, A³ = −9A et solution particulière −Ab/9 ; figure 3D |
| nouveau-4 | Découverte - Inversible ou non : choisir la bonne caractérisation | relation entre colonnes (noyau, rang), famille de polynômes ↔ matrice, triangulaire à coefficient diagonal nul (colonnes), relation B² − B = 2I (un seul produit), rg(UV) ≤ 2 pour des rectangulaires |
| nouveau-5 | Entraînement - La symétrie P ↦ P(1 − X) : base adaptée, matrice diagonale et trace | matrice, A² = I (isomorphisme d’anneaux), F et G (interprétation graphique), base adaptée, contrôle AP = PA′ (erreur d’ordre chiffrée), trace, projecteur ½(id + u) et rang par la trace, cas de ℝₙ[X] (trace et dimensions) ; 2 figures |
| nouveau-6 | Entraînement - Rang de matrices définies par une formule : colonnes, opérations élémentaires, matrices extraites | (i + j) : image = progressions arithmétiques, rang 2, base du noyau ; min(i, j) : opérations dans le bon ordre, rang n ; cos(i + j) : rang 2 par extraite ; Q, P explicites avec QA₃P = J₂, noyau lu sur QA₃ ; figure |
| nouveau-7 | Entraînement - Semblables ou non : invariants de similitude et construction d’une base | invariants (rg(A − λI), trace), A et B non semblables, M ~ B par construction d’une base (chaîne), C ~ B et B ~ Bᵀ par réordonnement, B non semblable à une diagonale ; figure |
| nouveau-8 | Entraînement - Sous-espaces d’endomorphismes décrits par leurs matrices : bases adaptées et dimensions | {F ⊂ Ker u}, {Im u ⊂ F}, {u(F) ⊂ F} par l’isomorphisme 𝓛(E) ≃ 𝓜ₙ(𝕂) en base adaptée (dimensions), stabilité par composition, 𝒦 ∩ ℐ de carré nul, exemple dans ℝ₃[X], cas général u(F) ⊂ G avec deux bases différentes : n² − p(n − q) ; figure des formes |
| nouveau-9 | Approfondissement - La trace des endomorphismes de l’espace des matrices carrées | tr φ lue sur les φ(E_{i,j}), matrice 4 × 4 de L_A, tr L_A = n tr A, tr R_B, tr(M ↦ AMB) = tr A tr B, transposition (tr = n) et dimensions de 𝒮ₙ, 𝒜ₙ par la trace d’une symétrie, formes f(MN) = f(NM) = multiples de la trace |
| nouveau-10 | Approfondissement - La forme normale au travail : inverse généralisé, diviseurs de zéro, inversible fois projecteur | J_rJ′_rJ_r = J_r, G = P⁻¹J′_rQ⁻¹ (AGA = A, GAG = G), AG et GA projecteurs de trace r, diviseurs de zéro de 𝓜ₙ(𝕂), A = (inversible)(projecteur), exemple 2 × 2 complet ; figure par blocs |
| nouveau-11 | Type concours - Matrices à diagonale strictement dominante : inversibilité, systèmes et disques de Gershgorin | lemme d’Hadamard (noyau), optimalité, systèmes tridiagonaux (−1, 3, −1) et (−1, 2, −1) (suite arithmétique), disques de Gershgorin et application, dominance par colonnes par transposition ; figure des disques |
| nouveau-12 | Type concours - Une matrice et sa transposée : rang, compatibilité et système normal | Ker AᵀA = Ker A, rg AᵀA = rg AAᵀ = rg A, Im AᵀA = Im Aᵀ, système normal toujours compatible, contre-exemple complexe, compatibilité par Ker Aᵀ, droite par trois points (incompatible, puis système normal : y = 5/6 + 3x/2) ; 2 figures |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4 ; 61 questions. Aucune méthode ni aucun contexte répétés
(changement de couple de bases : ex. 1 ; d’endomorphisme dans le plan, en partant de la base adaptée : ex. 2 ; base adaptée
trouvée par les noyaux : ex. 5 ; base construite pour une similitude : ex. 7 ; J_r explicite par opérations : ex. 6 ; J_r abstrait :
ex. 10 ; compatibilité par Im A : ex. 3, par Ker Aᵀ : ex. 12 ; inversibilité par le noyau : ex. 4 et 11 dans des contextes
différents ; trace d’endomorphismes de polynômes : ex. 5, de matrices : ex. 9). Aucun exemple du cours repris (exemples du cours :
symétrie (−x + y, y), polynôme 3 − X + 2X², dérivations, multiplication par a + ib, P ↦ P + P′, matrice 3 × 4 de rang 2, base
((2, 1), (1, 2)) et x = (4, 5), matrice (2 −4 ; 1 −2), projecteur (2 −1 ; 2 −1), (1 1 ; 0 1) et I₂, E₁₁E₁₂E₂₁). Chaque corrigé :
`methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention`, `retenir` ou `remarque` (erreurs classiques
chiffrées : P⁻¹AP / PAP⁻¹, sens de la matrice de passage, ordre des opérations, lignes / colonnes) ; `Solution:` courte.

## Figures (29 emplacements, 24 fichiers, toutes nouvelles, style livre)
- Cours (13 emplacements, 12 fichiers) : carte, symétrie dans deux bases, lecture des colonnes, projecteur en base adaptée (3D,
  réutilisé pour la trace d’un projecteur), composée, plan image d’une matrice 3 × 4 avec B et B′ (3D), un vecteur dans deux
  bases, diagramme A′ = Q⁻¹AP, **schéma mnémotechnique** de P⁻¹AP, forme J_r par blocs, matrice extraite et relation entre
  lignes, classes d’équivalence et de similitude dans 𝓜₂(𝕂). Fiche (4, réutilisées).
- Exercices (12) : énoncés **sans la réponse** (réseau a v₁ + b v₂, graphes de P et u(P), trois points) et corrigés **complétés
  en vert** (décompositions de x et f(x), plan image et droite des solutions, éléments de F et G, colonnes de A₅, action de M,
  formes des matrices, produit de blocs, disques de Gershgorin et disque |λ| < 1, droite du système normal et écarts). Les
  exercices 1, 4 et 9 n’en ont pas besoin (une figure de la matrice de L_A, redondante avec le texte, a été retirée).
- Toutes les données dessinées sont rangées dans `figures/figures.py` (classes `Vue3D` et `Repere` reprises du chapitre 469,
  `grille_cases`, `parens` du chapitre 466, accolades) ; `verif_470.py` les relit et les recontrôle.
- `figures_livre.py` : 24/24, **aucun texte sur un trait** ; **toutes ≤ 656 px** (taille réelle dans le cadre de 328 px du
  téléphone) ; chaque PNG regardé (planches, 3 passes : vue 3D de l’exercice 3 changée car b et a se projetaient sur la même
  direction, étiquettes sorties des traits, légendes raccourcies, dix figures resserrées).

## Contrôles
- `verif_470.py` : **827 contrôles, 0 échec**. Exemples du cours recalculés avec sympy ; théorèmes testés sur des tirages
  aléatoires à graine fixe (Y = AX et composée dans des bases quelconques, Mat(u⁻¹) = Mat(u)⁻¹, enchaînement des matrices de
  passage, X = PX′, A′ = Q⁻¹AP, A′ = P⁻¹AP, invariance du rang, rg Aᵀ = rg A, rang = plus grande extraite inversible (exhaustif),
  opérations élémentaires et noyau / image, invariants de similitude, tr(AB) = tr(BA) rectangulaire, critère triangulaire,
  projecteurs et symétries) ; classes d’équivalence comptées exhaustivement sur les matrices 0/1 ; toutes les valeurs des 12
  exercices (matrices, inverses, puissances Aᵏ pour k = −6 … 8, noyaux, images, compatibilités, A³ = −9A, rangs de (i + j),
  min(i, j), cos(i + j) pour n ≤ 8, Q et P reconstruits à partir des opérations, similitudes et matrices de passage, absence de
  diagonale semblable à B, dimensions de l’exercice 8 recalculées en résolvant les conditions linéaires pour n ≤ 4 et toutes
  valeurs de p, q, traces de L_A, R_B, M ↦ AMB, T pour n = 2 et 3, formes f(MN) = f(NM) résolues pour n = 2 et 3, inverse
  généralisé sur 6 tailles, Hadamard sur 60 matrices complexes, Gershgorin, AᵀA et alternative de Fredholm sur 15 tirages,
  moindres carrés) ; valeurs des figures ; forme (12 exercices, Id, types 4 + 4 + 2 + 2, difficultés, titres sans « _ » ni « ∧ »,
  méthode et résultat dans chaque question, questions = « ## Question » = lignes de solution, encadrés équilibrés, aucun < ou > nu,
  aucun `\qquad`, aucun `aligned` qui commence par « [ », formules centrées indentées, sous-questions « - a) », positions
  d’images = correspondance, toutes les figures utilisées, titres officiels).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 471, fiche 409, 12 exercices à créer, 29 emplacements de figures,
  0 image en ligne), relancé après les dernières corrections du 10/11.
- Mesure à 390 px (script de session `470_mesure.mjs`, toutes les formules, tableaux, codes et images, panneau par panneau) :
  première passe 0 formule qui défile, 17 formules réduites (74 à 96 %), 10 images réduites ; deuxième passe 1 formule réduite
  (96 %) → mesure finale : **0 formule qui défile, 0 formule réduite, 0 tableau qui défile, 0 code qui défile, 0 image réduite**,
  après découpage (une égalité par ligne, `aligned`) et figures resserrées.
- Captures téléphone regardées en 2 passes (cours en entier en 35 tranches, fiche, énoncés et corrigés des 12 exercices
  découpés en tranches lisibles) ; corrections après la première passe (encadrés « formule » de la fiche en paragraphes,
  continuation des éléments de liste indentée, figure redondante de l’exercice 9 retirée).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, 57 images, journal `captures_log.txt`, 10/11) :
  **76 vues sur 76 à 0** (38 téléphone + 38 ordinateur : cours, fiche, énoncé / étapes / solution des 12 exercices) —
  débordement 0 px, 0 erreur de formule, 0 $ brut, 0 image manquante, 0 bloc en erreur, 0 élément trop large. Le processus
  est resté bloqué à la fermeture de Chrome après la dernière vue (défaut connu) : arrêté par moi (c’est le mien), d’où
  l’absence de la ligne finale « Aucun problème détecté » dans le journal.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier. Corrections faites :
- notations qui se télescopaient : exercice 6, la matrice des cosinus Cₙ devient Kₙ (Cⱼ désigne les colonnes de Aₙ) ; cours, la
  phrase d’entrée de la composée parlait de « v(y) » sans définir y (réécrite) ;
- cours : exemple de l’endomorphisme de carré nul (colonnes de la matrice et de P explicitées), second membre de l’exemple
  de système choisi distinct d’une colonne (B = (2, 1, 3) = C₁ + C₂, pour que la figure soit lisible) ;
- titres d’exercices sans symbole mal rendu par la police des titres (« ∧ », « J_r ») ;
- fiche : « v ∘ u ↔ BA » (B non défini dans la fiche) remplacé par Mat(v)Mat(u) ; exercice 8 : « muni de la base » rattaché à E ;
  exercice 7 : « ne suffisent jamais » nuancé en « en général, ne suffisent pas » ; exercice 9 : la diagonale de la matrice de L_A
  est commentée dans le texte ;
- vérifié : aucune notation utilisée sans définition, aucun « on voit facilement », chaque démonstration annonce son idée, chaque
  théorème dit à quoi il sert, chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 471 et fiche 409 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; la fiche réutilise 4 figures du cours, et le cours réutilise la
  figure du projecteur (emplacements 4 et 13).
- Renvois seulement cités : « Calcul matriciel et systèmes linéaires » (pivot, matrices M(a, b), inverse d’un seul côté par le
  pivot), « Espaces vectoriels et applications linéaires » (théorème du rang, projecteurs), « Nombres complexes » (similitudes),
  « Espaces préhilbertiens réels » (moindres carrés, en ouverture dans l’exercice 12), déterminant (chapitre suivant, en ouverture).
- Le produit vectoriel (exercice 3) est défini par sa formule ; le vocabulaire de physique n’est qu’un repère.
- Dans l’aperçu, le badge des exercices « Type concours » affiche le niveau de difficulté (comme aux chapitres précédents).
- Verrous : je n’ai pris que des emplacements libres (`lualatex_k.lock` par `figures_livre.py`, `chrome_0.lock` par
  `controle_apercu.mjs`, `chrome_7.lock` par mon script de mesure). Trois fois, un de mes processus Node est resté bloqué à la
  fermeture de Chrome : je l’ai arrêté (vérification préalable de sa ligne de commande) et j’ai supprimé le verrou qu’il avait
  créé, identifié par son heure de création (même seconde que le processus). Aucun verrou d’un autre agent touché
  (`lualatex_0.lock`, présent à la fin, n’est pas à moi) ; dossiers 472 et 474 jamais ouverts.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `Vue3D` + `lignes=(r1, r2)` (choisir la vue pour que les directions importantes ne se projettent pas sur
  la même droite : vérifier les projections avant de dessiner), `grille_cases` + `parens` (matrices dessinées), `accolade_h` /
  `accolade_v` (tailles de blocs), `_bloc` (matrices par blocs avec séparations), `Repere`.
- Les encadrés `formule` fusionnent les lignes successives en un seul paragraphe centré : séparer les phrases par une ligne vide
  ou les mettre en formule centrée.
- Un heredoc Bash passé à `python -` abîme les caractères non ASCII (apostrophe typographique) : écrire les scripts avec l’outil
  Write.
- Un script de mesure qui garde Chrome ouvert peut rester bloqué à `browser.close()` : borner la fermeture (`Promise.race`) et ne
  pas faire passer la sortie par `tail` (elle n’est affichée qu’à la fin).
