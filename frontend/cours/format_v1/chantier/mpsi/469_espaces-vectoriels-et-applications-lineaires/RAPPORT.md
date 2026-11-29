# Rapport — MPSI / MP2I, notion 469 « Espaces vectoriels et applications linéaires »

**État : prêt** (agent mpsi-469-espaces-vectoriels, 2026-11-10). Douzième chapitre MPSI au format v1, premier grand chapitre
d’algèbre linéaire du second semestre, sur le modèle des chapitres 114 (validé « excellent »), 459 à 465 et 467.

Source : livre OptiTAB MPSI, chapitre 12 (`chapitres/12-espaces-vectoriels.tex`, corrigés, `verifications/chapitre_12.py`),
entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 1377
à 1566 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (A espaces vectoriels, B dimension finie, C applications linéaires,
D sous-espaces affines), avec 𝕂 = ℝ ou ℂ, sans hors-programme (ni dual, ni sommes de plus de deux sous-espaces, ni matrice
d’une application linéaire). Le programme demande « de nombreuses figures » : chaque notion part d’une situation de ℝ² ou ℝ³
dessinée (droites et plans vectoriels, ombre portée pour les projecteurs, plans qui se coupent pour Grassmann…).
Cours (470) et fiche (408) en ligne : vides → écrits de zéro, titre = intitulé officiel. `meta.json` du 10/11 : cours 470 et
fiche 408 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple ni exercice repris) :
- chapitre 1 (114) : applications, image directe et réciproque, analyse-synthèse (paires/impaires seulement citées) ;
- chapitre 8 (465) : groupes, sous-groupes, morphismes, noyau et injectivité, anneaux — ici appliqués aux applications
  linéaires en une ligne (u est un morphisme de groupes additifs), 𝓛(E) anneau non commutatif, non intègre ;
- chapitre 9 (466, en cours chez un autre agent) : pivot, systèmes, matrices utilisés sans être refaits ; 𝓜ₙ(𝕂) = 𝓢ₙ ⊕ 𝓐ₙ
  seulement cité (dimensions calculées ici, et retrouvé par la transposition vue comme symétrie) ;
- chapitre 10 (467) : 𝕂ₙ[X], degrés, Taylor, Lagrange utilisés comme exemples de bases ; l’existence-unicité de Lagrange est
  redémontrée « par la dimension » (injectivité + dimensions), sans refaire l’exercice publié ; l’exercice 8 traite un autre
  problème (Hermite) ;
- chapitre 4 (461) et chapitre 5 (462) : équations différentielles linéaires et suites récurrentes d’ordre 2 utilisées pour les
  espaces de solutions (dimension 1 ou 2) ;
- chapitre 13 « Matrices » : matrice d’une application linéaire, changement de base, rang matriciel **non traités**, seulement
  évoqués (le rang d’une famille est calculé par le pivot sur les vecteurs).

## Cours (`cours_470.txt`, 19 figures)
Objectifs, prérequis, phrase d’entrée (fil du chapitre en 5 points) + **carte du chapitre**, puis :
- **I. Espaces vectoriels** : intuition (combinaisons de vecteurs, polynômes, fonctions), définition, règles de calcul
  (démontrées), combinaison linéaire ; espaces de référence ; 𝓕(Ω, E) et produit d’espaces (démontrés) ; **familles presque
  nulles** et combinaison d’une famille quelconque.
- **II. Sous-espaces vectoriels** : caractérisation (démontrée), méthode, sous-espaces de référence (figure plan et droite de
  ℝ³), contre-exemples (figure) ; intersection, **réunion** (F ∪ G sev ⇔ inclusion, démontré) ; **Vect(A)** plus petit
  sous-espace (démontré), paramétrer ou donner une équation (figure), règles de calcul sur les Vect.
- **III. Familles** : génératrices, **libres / liées** (figure), premières propriétés et ajout d’un vecteur (démontrés),
  méthode (ℝⁿ, fonctions, polynômes), e^{kx} ; polynômes de degrés distincts ; **bases et coordonnées** (démontré, figure),
  bases canoniques, degrés échelonnés (démontré), bases de Taylor et de Lagrange ; le corps des scalaires compte (ℂ sur ℝ).
- **IV. Somme de deux sous-espaces** : somme = Vect(F ∪ G) (démontré) ; **somme directe** et caractérisation par l’intersection
  (démontrée, figure) ; **supplémentaires**, méthode (analyse-synthèse, intersection et somme, dimensions), exemple plan + droite,
  supplémentaires déjà rencontrés (paires/impaires, 𝓢ₙ ⊕ 𝓐ₙ, division euclidienne), non-unicité (figure).
- **V. Dimension finie** : **lemme fondamental** (démontré par récurrence, idée du pivot), **base incomplète** (forme générale
  démontrée) et base extraite, invariance du cardinal, **dimension**, dimensions de référence, produit (démontré),
  **caractérisation des bases en dimension n** (démontrée), dim 𝓢ₙ et 𝓐ₙ ; **espaces de solutions** (EDL d’ordre 1 et 2,
  suites récurrentes linéaires d’ordre 2 : dimension 1 ou 2, démontré) ; **rang d’une famille** et calcul par le pivot.
- **VI. Sous-espaces et dimension** : dim F ≤ dim E et cas d’égalité (démontrés), méthode « inclusion + dimension » ;
  **Grassmann** (démontrée, 2 figures : deux plans de l’espace, bases complétées) ; existence d’un supplémentaire et
  **caractérisation dimensionnelle** (démontrées) ; bases adaptées.
- **VII. Applications linéaires** : définition, conséquences, exemples de référence (X ↦ AX, dérivation, évaluation, intégrale,
  transposition, conjugaison ℝ-linéaire et pas ℂ-linéaire), contre-exemples ; opérations, **bilinéarité de la composition**,
  réciproque d’un isomorphisme (démontrées) ; image directe / réciproque, **noyau et image** (figure), injectivité ⇔ noyau nul,
  image d’une famille génératrice, méthode, dérivation sur 𝕂ₙ[X] ; **rang**, rang d’une composée (démontré).
- **VIII. Endomorphismes** : anneau 𝓛(E) (non commutatif, exemple ; puissances ; non intègre) ; **projecteurs** (intuition de
  l’ombre, propriétés et caractérisation p² = p démontrées, méthode, exemple dans ℝ², figures dans ℝ² et ℝ³) ; **symétries**
  (caractérisation s² = id démontrée, figure, transposition = symétrie par rapport à 𝓢ₙ parallèlement à 𝓐ₙ) ; **GL(E)**.
- **IX. Applications linéaires et bases** : **détermination par l’image d’une base** (démontrée, exemple), injective / surjective
  / bijective lues sur l’image d’une base ; **recollement** sur une somme directe ; **isomorphismes et dimension** (tout espace de
  dimension n est isomorphe à 𝕂ⁿ), **injective ⇔ surjective ⇔ bijective** en même dimension, inverse d’un seul côté
  (démontrés), contre-exemple en dimension infinie (D et I sur 𝕂[X]) ; Lagrange vu par la dimension ; **dim 𝓛(E, F)**.
- **X. Théorème du rang** : **forme géométrique** (isomorphisme d’un supplémentaire du noyau sur l’image, démontrée, figure),
  théorème du rang, piège Ker u ⊕ Im u, conséquences, méthode ; opérateur de différence Δ sur 𝕂ₙ[X] (sommes Σ Q(k)
  polynomiales sans calcul).
- **XI. Formes linéaires et hyperplans** : formes coordonnées, **hyperplans** (exemples, dont l’intégrale nulle), droite
  supplémentaire (démontré, figure), hyperplans = sous-espaces de dimension n − 1, **équations proportionnelles** (démontré),
  intersection de m hyperplans (dimension ≥ n − m) et réciproque (démontrées), systèmes d’équations (figure : droite de ℝ³
  intersection de deux plans).
- **XII. Sous-espaces affines** : points et vecteurs, translations ; **sous-espace affine**, direction (propriétés démontrées,
  figure) ; intersection (vide ou de direction F ∩ G), deux droites affines du plan ; **équation linéaire u(x) = a** (vide ou
  x₀ + Ker u, démontré, figure) et encadré « solution générale = solution particulière + solution homogène » (systèmes, EDL,
  suites arithmético-géométriques, interpolation) ; « À retenir ».

## Fiche (`fiche_408.txt`, 4 figures réutilisées du cours)
Espaces et sous-espaces (réflexe) ; familles et bases ; encadré somme directe ; tableau des dimensions à connaître ; lemme,
base extraite / incomplète, caractérisation des bases ; encadré Grassmann et supplémentaires ; applications linéaires (6 points) ;
encadré théorème du rang ; tableau projecteur / symétrie et relations ; formes linéaires, hyperplans, encadré u(x) = a ;
6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Sous-espaces vectoriels : reconnaître, engendrer, décrire par une équation | sev ou pas (x² = y², suites 3-périodiques, suites monotones, P(1) = P′(1) = 0, A² = 0 dans 𝓜₂) ; écrire chaque sev comme un Vect ; Vect(cos, sin) (cos(x − π/3) oui, cos² non), Vect(1, cos², sin²) = Vect(1, c₂) ; réunion de deux droites et plus petit sev qui la contient (D₁ + D₂) |
| nouveau-2 | Découverte - Familles libres et liées : un paramètre, des polynômes, des fonctions et le corps des scalaires | (1,1,m), (1,m,1), (m,1,1) libre ⇔ m ∉ {1, −2} et relations ; base (X², (X−1)², (X−2)²) et coordonnées ; \|x − k\| libres sur ℝ (points anguleux), avec x et 1 encore libres, liées sur [3, +∞[ ; (1+i, 1−i) liée sur ℂ, base sur ℝ |
| nouveau-3 | Découverte - Supplémentaires d’un plan de l’espace : existence, choix et décompositions | P ⊕ D_a ⇔ a ≠ 3 ; décomposition de (1, 2, 3) qui dépend du supplémentaire choisi (figure) ; tous les supplémentaires de P ; P + Q = ℝ³ non directe, deux décompositions de e₁ |
| nouveau-4 | Découverte - Noyau, image et rang : trois applications linéaires de natures différentes | u sur ℝ³ (noyau, image avec base et équation, théorème du rang, Ker u ⊕ Im u) ; v(P) = XP′ − P sur ℝ₃[X] (noyau, image, équations v(P) = 2X³ − 1 et v(P) = X) ; décalages σ, τ sur ℝ^ℕ (σ∘τ = id, τ∘σ ≠ id : contraste avec la dimension finie) |
| nouveau-5 | Entraînement - Rang d’une famille de ℝ⁴ : pivot, base extraite, équation et base incomplète | rang 3 par le pivot, base extraite (v₁, v₂, v₅) et relations, équation x + z − 2t = 0 (hyperplan), base incomplète avec la base canonique (e₂ ∈ F refusé), supplémentaire |
| nouveau-6 | Entraînement - Sous-espaces de polynômes définis par des conditions : hyperplans et formule de Grassmann | H_a et K hyperplans de ℝ₄[X] ⇒ dim ≥ 3 ; bases de F (P(±1) = 0) et G (P(0) = P′(0) = 0) ; F ∩ G et F + G = E par Grassmann ; supplémentaire G′ ⊂ G et décompositions ; deux sev de dimension 3 dans un espace de dimension 5, trois hyperplans |
| nouveau-7 | Entraînement - Projecteurs et symétries : de la formule à la figure, puis l’interpolation affine | reconnaître un projecteur de ℝ³ donné par une formule ; symétrie par rapport à Δ parallèlement à Π (formule, s∘s = id, s(1,0,0), figure) ; 𝓒([0,1]) = A ⊕ B (fonctions nulles aux bords ⊕ fonctions affines), projecteur = corde, décomposition de exp |
| nouveau-8 | Entraînement - Interpolation d’Hermite : un isomorphisme qui évite les calculs | Φ(P) = (P(0), P′(0), P(1), P′(1)) injective ⇒ isomorphisme (dimension 4), base d’Hermite H₀, K₀, H₁, K₁, raccord de route −X³ + X² + X (figures) ; Ψ(P) = (P(0), P(1), P′(1/2)) non injective : noyau, image c = b − a, solutions = sous-espace affine |
| nouveau-9 | Approfondissement - Endomorphismes de rang 1 : une forme linéaire, un vecteur et un projecteur caché | u = φ(·)a, unicité du couple à un facteur près, u² = φ(a)u, projecteur si φ(a) ≠ 0, u² = 0 si φ(a) = 0 (figure des deux cas), inverse de id + u (formule à la Sherman-Morrison), application dans ℝ³ |
| nouveau-10 | Approfondissement - Les endomorphismes qui commutent avec tous les autres | (x, u(x)) toujours liée ⇒ homothétie ; commuter avec un projecteur ⇔ stabiliser Im p et Ker p ; centre de 𝓛(E) = homothéties, puis même conclusion avec GL(E) seulement (transvections/cisaillements, figure) ; commutant du projecteur (x, 0) : sev de dimension 2 |
| nouveau-11 | Type concours - Noyaux et images itérés : le lemme de Fitting | suites Ker uᵏ croissante, Im uᵏ décroissante, stabilisation à un rang r ≤ n, E = Ker uʳ ⊕ Im uʳ, induit automorphisme sur l’image et nilpotent sur le noyau ; exemple u(P) = P(0) + P″ sur ℝ₃[X] (figure des dimensions, r = 2) |
| nouveau-12 | Type concours - Rang d’une composée : inégalité de Sylvester et endomorphismes tels que Ker u = Im u | rg(v∘u) = rg u − dim(Ker v ∩ Im u) (schéma), majoration par min et inégalité de Sylvester, v∘u = 0 ⇒ rg u + rg v ≤ dim F, u² = 0 ⇒ rg u ≤ n/2, Ker u = Im u ⇔ n pair (construction par chaînes, exemple dans ℝ₃[X]), sous-additivité du rang |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4 ; 52 questions au total. Aucune méthode ni aucun contexte
répétés (ex. : liberté par le pivot en ex. 2, rang par le pivot en ex. 5 ; Grassmann dans ℝ₄[X] en ex. 6, dans ℝ³ seulement
dans le cours ; projecteurs « par la formule » en ex. 7, « cachés » dans le rang 1 en ex. 9, et outil de preuve en ex. 10 ;
isomorphisme par l’injectivité en ex. 8, théorème du rang itéré en ex. 11, sur une composée en ex. 12) ; aucun exemple du cours
repris (exemples du cours : plan 2x − y − z = 0 engendré par (1, 0, 2) et (0, 1, −1), familles (1,1,0)… et (1,2,3)…, e^{kx},
plan x + 2y + 3z = 0 et droite Vect(1,1,1), rang de (1,1,1), (1,2,3), (2,3,4), (0,1,2), dérivation sur 𝕂ₙ[X], projecteur sur
Vect(1,0) parallèlement à Vect(1,1), u(1,1) = (2,0) et u(1,2) = (1,1), Δ, droite x − y = 0 et 2x − z = 0, droite affine
x + 2y = 3). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention`, `retenir` ou
`remarque` ; `Solution:` courte.

## Figures (48 emplacements, 44 fichiers, toutes nouvelles, style livre)
- Cours (19) : carte du chapitre, plan et droite de ℝ³, parties qui ne sont pas des sous-espaces, plan engendré par u et v,
  familles libres / liées du plan, coordonnées dans une base non orthonormée, somme directe plan + droite, plusieurs
  supplémentaires d’une droite, deux plans qui se coupent (Grassmann), bases complétées de la preuve de Grassmann, noyau et
  image, projection dans le plan et dans l’espace (ombre portée), symétrie, schéma du théorème du rang, hyperplan et droite
  supplémentaire, droite de ℝ³ intersection de deux plans, droite affine et sa direction, solutions x₀ + Ker u.
  Fiche (4, réutilisées : somme directe, théorème du rang, symétrie, hyperplan).
- Exercices (25 emplacements) : énoncés **sans la réponse** (plans x = ±y vus de dessus, courbes |x − k|, plan P et droites
  D₀, D₁, décalages, tronçons de route à raccorder, schéma de v∘u, cisaillement…) et corrigés **complétés en vert** (plan
  D₁ + D₂, triangle u + v + w = 0, coins des courbes et droites parallèles sur [3, +∞[, deux décompositions de w, droite D₃
  contenue dans P, P ∩ Q, noyau traversant l’image, courbe de x⁴ − x², symétrie de (1, 0, 0), corde de exp, base d’Hermite,
  raccord −X³ + X² + X, paraboles de même pente en 1/2, rang 1 dans les deux cas, projecteur sur Vect(x), dimensions de
  Fitting, Ker v ∩ Im u écrasé, chaînes eₘ₊ₖ ↦ eₖ ↦ 0).
- Toutes les valeurs (vecteurs, plans, courbes, décompositions) sont calculées en Python dans `figures/figures.py` (classe
  `Vue3D` : projection cavalière, parties cachées en pointillés, projections sur mesure pour les figures 3D difficiles ;
  classe `Repere` pour les courbes) ; `verif_469.py` importe ce fichier et recontrôle les valeurs dessinées.
- `figures_livre.py` : 44/44, **aucun texte sur un trait** ; toutes ≤ 650 px de large (affichage en taille réelle sur
  téléphone) ; chaque PNG regardé (planches, montages et zooms, plusieurs passes : plans 3D redessinés pour être lisibles,
  étiquettes sorties des traits ou passées en légende, notes raccourcies).

## Contrôles
- `verif_469.py` : **233 contrôles, 0 échec**. Exemples du cours recalculés avec sympy (Vect et équations, liberté, rangs,
  décompositions sur P ⊕ D, dimensions de 𝓢ₙ et 𝓐ₙ, projecteur et symétrie de ℝ², détermination par l’image d’une base, Δ,
  droite intersection de deux plans, droite affine) ; théorèmes testés sur des tirages aléatoires (lemme fondamental, base
  incomplète, Grassmann sur 80 tirages, rang d’une composée, projecteurs et symétries, hyperplans et équations proportionnelles,
  lemme de Fitting sur 40 endomorphismes, Sylvester sur 80 couples, rang 1 sur 60 tirages, commutants) ; toutes les valeurs des
  12 exercices (rangs, bases, noyaux, images, décompositions, symétrie s, projecteur q, base d’Hermite, raccord, Ψ, inverse de
  id + u, dimensions de Fitting, endomorphisme de ℝ₃[X] tel que Ker u = Im u…) ; valeurs des figures ; forme (12 exercices, Id,
  types 4 + 4 + 2 + 2, difficultés, titres, méthode et résultat dans chaque question, nombre de questions = nombre de
  « ## Question » = nombre de lignes de solution, aucun < ou > nu, aucun `\qquad`, formules centrées indentées dans les
  questions numérotées, titres officiels).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 470, fiche 408, 12 exercices à créer, 48 emplacements de
  figures, 0 image en ligne), relancé après les dernières corrections du 10/11.
- Mesure à 390 px (script de session, toutes les formules, tableaux, images, onglet par onglet) : première passe 221 formules
  réduites, 7 qui défilent, 1 tableau qui défile, 70 images réduites → **0 formule réduite, 0 qui défile, 0 tableau qui défile, 0 image réduite, 0 code qui défile**
  après découpage (une égalité par ligne, `aligned`), tableau projecteur / symétrie réorganisé et figures ramenées à ≤ 650 px.
  Fractions des formules en ligne passées en grand format (`\dfrac`) pour la lisibilité ; la mesure finale (après relecture)
  signalait encore une formule réduite à 95 % (ex. 7, décomposition de (1, 0, 0)) → passée en affichage sur deux lignes,
  mesure refaite : 0 partout.
- Captures téléphone regardées en 2 passes (68 vues de session : cours en entier, fiche, énoncés et corrigés) ; corrections
  après la première passe (espacement après cos et exp, fractions agrandies, résultats en liste, notations qui se télescopaient).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, 57 images, journal `captures_log.txt`, 10/11) :
  **76 vues sur 76 à 0** (38 téléphone + 38 ordinateur : cours, fiche, énoncé / étapes / solution des 12 exercices) —
  débordement 0 px, 0 erreur de formule, 0 $ brut, 0 image manquante, 0 bloc en erreur, 0 élément trop large ; « Aucun
  problème détecté », fin code 0. Fiche et figures retouchées regardées une dernière fois au téléphone.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier, calcul par calcul. Corrections faites :
- notations qui se télescopaient : ex. 4 (la suite v devient w, v étant l’endomorphisme de la question 2), ex. 5 (vecteur t
  renommé s, t étant une coordonnée), ex. 9 (inverse noté g, v désignant un vecteur), cours XII (suite arithmético-géométrique
  notée w, u étant l’application linéaire ; second membre c(x) de l’EDL, b étant un coefficient) ;
- ex. 4 : vecteurs w, w′ définis avant usage (linéarité de u) ; ex. 7 : `\qquad` retiré d’une formule découpée ; ex. 8 : méthode de la question 4 reformulée (on calcule d’abord le noyau) et Ψ en
  affichage ; ex. 10 : base canonique (e₁, e₂) introduite ; ex. 12 : renvoi explicite au théorème de détermination par l’image
  d’une base ;
- cours : preuve « bases et sommes directes » écrite avec les coefficients ; troisième conséquence du théorème du rang
  détaillée (injective ⇒ dim E ≤ dim F, surjective ⇒ dim F ≤ dim E) ; exemple « deux droites affines du plan » réécrit
  rigoureusement ; fiche : « E ≃ F ⇔ dim E = dim F » précisé (E de dimension finie) ;
- vérifié : aucune notation utilisée sans définition, aucun « on voit facilement », chaque démonstration annonce son idée,
  chaque corrigé dit pourquoi la méthode est choisie, chaque théorème dit à quoi il sert.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 470 et fiche 408 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; `images_en_ligne/` est vide ; la fiche réutilise 4 figures du
  cours (mêmes fichiers).
- Renvois seulement signalés, sans contenu refait : chapitres « Raisonnement et vocabulaire ensembliste » (paires/impaires),
  « Techniques fondamentales… » (EDL), « Nombres réels et suites » (récurrences d’ordre 2), « Structures algébriques usuelles »
  (morphismes, anneaux), « Calcul matriciel et systèmes linéaires » (pivot, 𝓢ₙ ⊕ 𝓐ₙ — chapitre 466 encore en cours : le
  renvoi est fait par le titre, pas par un numéro), « Polynômes et fractions rationnelles » (Taylor, Lagrange, division
  euclidienne). Le chapitre 13 (matrice d’une application linéaire) n’est pas abordé.
- L’exemple Δ (opérateur de différence) du cours utilise que Δ baisse le degré : c’est un fait de degré, distinct de l’exercice 1
  du chapitre 467 (qui étudiait deg(P(X+1) − P(X))) ; ici l’intérêt est le théorème du rang (Im Δ = 𝕂ₙ₋₁[X] sans calcul).
- Dans l’aperçu, le badge des exercices « Type concours » affiche le niveau de difficulté (comme aux chapitres précédents).
- Verrous : je n’ai pris que des emplacements libres (`chrome_k.lock` par mes scripts, `lualatex_k.lock` par
  `figures_livre.py`) ; aucun verrou d’un autre agent touché ; dossiers des autres agents MPSI (466, 468, puis 472 et 474) jamais
  ouverts en écriture ; `.verrous` vide à la fin de mes contrôles.

## Remarques pour les chapitres suivants
- `figures/figures.py` : classe `Vue3D` (projection cavalière réglable, `lignes=(r1, r2)` pour une projection sur mesure résolue
  par Cramer, profondeur le long de r1 × r2 pour les parties cachées, `plan`, `segment`, `fleche`, `texte`, `point`) ; elle
  servira pour le chapitre « Matrices » et pour l’algèbre bilinéaire (projections orthogonales).
- Les plans de ℝ³ dessinés en parallélogrammes paraissent plats si la projection est mal choisie : régler `kx`, `ky` figure par
  figure et vérifier au zoom ; les étiquettes de plans vont mieux en légende qu’au milieu d’un parallélogramme traversé de
  traits.
- MathJax : `\cos`, `\exp` suivis de + ou − rendent un signe unaire ; écrire `\cos{} + …`.
