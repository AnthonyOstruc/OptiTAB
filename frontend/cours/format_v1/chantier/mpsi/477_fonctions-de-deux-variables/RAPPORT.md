# Rapport — MPSI / MP2I, notion 477 « Fonctions de deux variables »

**État : prêt** (agent mpsi-477-deux-variables, 2026-11-10). Chapitre 20, le dernier du programme, sur le modèle des
chapitres 114 (validé « excellent »), 459 à 470 et 472 à 475.

Source : livre OptiTAB MPSI, chapitre 20 (`chapitres/20-fonctions-deux-variables.tex`, corrigés, défi « point de Fermat »,
`verifications/chapitre_20.py`), entièrement réécrit et très développé pour le site (le livre ne donnait qu’un « essentiel » de
4 pages) ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, `PROGRAMME_OFFICIEL_MPSI.txt` à partir de la ligne 2208),
couvert en entier, au point de vue pratique demandé :
a) norme euclidienne, boules, ouverts, continuité (seulement comme outil), surface représentative ; b) dérivées partielles,
notations ∂f/∂x(x₀, y₀), contre-exemple « dérivées partielles sans continuité », classe 𝒞¹ (définie par la continuité des
dérivées partielles), développement limité à l’ordre 1 (admis, démonstration hors programme : seulement une idée en remarque),
approximation affine, plan tangent z − z₀ = …, gradient ∇f, DL avec le gradient, direction de plus forte croissance ;
c) dérivée selon un vecteur et D_v f = ⟨∇f, v⟩, règle de la chaîne (démontrée à partir du DL) et (f∘γ)′ = ⟨∇f(γ), γ′⟩, gradient
orthogonal aux lignes de niveau, dérivées partielles de (u, v) ↦ f(φ(u, v), ψ(u, v)) (démontrées), coordonnées polaires ;
d) extremums locaux et globaux sur une partie, point critique, condition nécessaire sur un ouvert (démontrée), exemples d’étude
sans hessienne (signe de f(a + (h, k)) − f(a)).
Rien hors programme : pas de différentiabilité, pas de dérivées secondes ni de hessienne, pas de théorème des fonctions implicites
(la tangente à une ligne de niveau est énoncée pour une ligne parcourue par un arc 𝒞¹ de vitesse non nulle). Seul résultat de
deuxième année utilisé, **et dit admis** : une fonction continue sur un disque, un rectangle ou un triangle fermé atteint ses
bornes (cours IV.4, exercice 8), analogue du théorème des bornes atteintes du chapitre 6.
Cours (478) et fiche (416) en ligne : vides (« En préparation ») → écrits de zéro, titre « Fonctions de deux variables ».
`meta.json` : cours 478 et fiche 416 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple ni exercice repris) :
- chapitre 4 (461) : premiers calculs de dérivées partielles cités en prérequis ; ses exemples (x²y + e^{xy}, gaz parfait) et
  l’oscillateur forcé ne sont pas repris ;
- chapitre 6 (463) : condition nécessaire d’extremum à une variable (utilisée dans la preuve du théorème des points critiques),
  accroissements finis (idée de preuve du DL), bornes atteintes sur un segment (analogie) ;
- chapitre 11 (468) : notation o ;
- chapitre 18 (475) : norme, Cauchy-Schwarz (plus forte pente, exercices 2 et 12), bases orthonormées (exercice 11).
  La droite des moindres carrés et √t n’apparaissent pas ;
- chapitre 4 encore : équations différentielles linéaires d’ordre 1 (exercices 3 et 7).

## Cours (`cours_478.txt`, 18 figures)
Objectifs, prérequis, introduction « carte de randonnée » (surface et carte, les trois questions du randonneur, point de vue
pratique) + carte du chapitre + relief W(x, y) = (x² − 1)² + y² (deux cuvettes, un col), fil rouge du chapitre, puis :
- **I. Le plan ℝ², fonctions de deux variables** : norme, distance, boules ouverte et fermée ; trois inégalités utiles (démontrées) ;
  ouverts (intuition « de la place autour de chaque point ») ; une boule ouverte est un ouvert (démontré, figure) ; exemples et
  contre-exemples (demi-plan, plan privé d’un point, disque fermé ; figure) ; intersection finie d’ouverts (démontré) ; dans un
  ouvert on part dans toutes les directions (démontré) ; surface, lignes de niveau, fonctions partielles, coupes ; paraboloïde
  (figure surface + carte) ; méthode « lire une carte » ; continuité (définition ε-δ, opérations admises, {g > 0} est ouvert —
  démontré, domaines ouverts) ; méthode pour un point « à problème » (deux chemins / majoration) ; exemple xy²/(x² + y²) ;
  attention « les droites ne suffisent pas » (renvoi à l’exercice 9).
- **II. Dérivées partielles, développement limité, plan tangent** : définition, pente d’une coupe (figure), méthode, exemple x^y ;
  **contre-exemple xy/(x² + y²)** (dérivées partielles nulles, f(t, t) = 1/2, lignes de niveau = droites, figure) ; classe 𝒞¹,
  opérations (admises), x^y et √(x² + y²) (cône, pas de dérivée partielle en 0) ; **DL d’ordre 1 (admis)**, idée de preuve en
  remarque, 𝒞¹ ⇒ continue (démontré) ; approximation affine, 1,02^2,97 ≈ 1,06 (calculatrice 1,0606), incertitudes en physique ;
  **plan tangent** (définition, normale, exemple du paraboloïde avec position par une somme de carrés, figure ; x^y en (1, 3, 1)) ;
  attention (l’ordre 1 ne donne pas la position) ; **gradient**, DL avec le gradient.
- **III. Dérivée selon un vecteur, règle de la chaîne** : définition, D_v f = ⟨∇f, v⟩ (démontré, vérifié sur x^y) ; **plus forte
  pente** (Cauchy-Schwarz, cas d’égalité, D_u f = ‖∇f‖ cos θ, figure « ombre du gradient », exemple du paraboloïde) ; **règle de la
  chaîne** (démontrée, exemple (e^t, t), figure sur une carte), méthode et piège « où évaluer » ; **gradient orthogonal aux lignes
  de niveau** (démontré, figure des gradients de W), tangente à une ligne de niveau (exemple x^y = 2 en (2, 1) contrôlé par
  y = ln 2/ln x, figure), attention « gradient nul » ; **dérivées partielles d’une composée** (démontrées), méthode, **coordonnées
  polaires** (formules, contrôle avec xy, lecture ⟨∇f, u_r⟩ et r⟨∇f, u_θ⟩, figure), abus de notation f(r, θ) ; **équations aux
  dérivées partielles** : cas de base ∂f/∂x = 0 sur ℝ² (démontré), changement de variables (renvoi aux exercices), contre-exemple
  sur un ouvert non « convexe » (figure).
- **IV. Extremums** : vocabulaire (local, global, strict), relief W ; point critique, **condition nécessaire sur un ouvert**
  (démontrée) ; deux erreurs (bord d’un carré, figure ; col) ; **col de x² − y²** (figure surface + carte) ; méthode en trois
  temps, « un point critique n’est qu’un candidat » ; forme canonique Q = (x − y + 1)² + 2(y − 2)² − 9 ; **étude complète de
  x⁴ + y⁴ − 4xy** (col à l’origine, minimum global −2 en ±(1, 1) par l’identité F + 2 = (x² − y²)² + 2(xy − 1)², figure) ;
  **parties fermées bornées** : bornes atteintes (admis), méthode intérieur + bord ; **aire maximale d’un triangle de périmètre
  donné** (h = xy(1 − x − y) sur le triangle fermé, maximum 1/27, Héron → triangle équilatéral, figure) ; « À retenir ».

## Fiche (`fiche_416.txt`, 3 figures reprises du cours)
Ouverts, surfaces, continuité ; dérivées partielles, contre-exemple, 𝒞¹ ; encadrés DL d’ordre 1, gradient et plan tangent,
dérivée selon un vecteur et règle de la chaîne, composée, coordonnées polaires ; EDP ; extremums (point critique, condition
nécessaire, méthode, parties fermées bornées) ; 6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Domaine ouvert, lignes de niveau, coupes et plus grand disque : la fonction ln(y − x²) | a) : U = {y > x²} ouvert par {g > 0}, lignes de niveau y = x² + e^c, coupes ln y et ln(1 − x²) (ligne de crête, falaise), plus grande boule de centre (0, 1) incluse dans U : rayon √3/2 (inégalité directe, points de contact (±1/√2, 1/2)) |
| nouveau-2 | Découverte - Une demi-sphère : dérivées partielles, plan tangent et valeur approchée | b) : domaine fermé, 𝒞¹ sur le disque ouvert, pente infinie au bord, plan tangent x + 2y + 2z = 9 orthogonal au rayon, demi-sphère sous son plan tangent (Cauchy-Schwarz, cas d’égalité), DL et √(9 − 1,1² − 1,9²) ≈ 2,05 (2,0445…), erreur par excès |
| nouveau-3 | Découverte - Sur une carte de randonnée : pente dans une direction, plus forte pente et chemin de plus forte montée | b), c) : ∇h(A) = (−2, −2), pentes −2 et 6/√5 ≈ 2,68, plus forte pente 2√2 qui ne vise pas le sommet (≈ 18°), directions de pente nulle tangentes à l’ellipse, chemin γ′ = ∇h(γ) : parabole y = x²/4, dérivée de l’altitude ‖∇h‖² |
| nouveau-4 | Découverte - Points critiques : un minimum local qui n’est pas global, et un col | d) : x³ − 3x + y² − 2y, points critiques (±1, 1), différences h²(3 + h) + k² et h²(h − 3) + k², minimum local non global, col, f + 3 = (x − 1)²(x + 2) + (y − 1)² : minimum global sur le demi-plan x > −2 |
| nouveau-5 | Entraînement - Une fonction prolongée en (0, 0) : classe C¹ et plan tangent traversé | a), b) : xy(x² − y²)/(x² + y²) continue (|f| ≤ r²/2), dérivées partielles hors de 0 et en 0, continuité en 0 par |∂f/∂x| ≤ 3r/2 : 𝒞¹ sur ℝ² ; f = (r²/4) sin 4θ, plan tangent z = 0 traversé (huit secteurs) |
| nouveau-6 | Entraînement - Le folium de Descartes : une ligne de niveau, ses tangentes et son point double | c) : paramétrage de la ligne de niveau 0 (et réciproque par t = y/x), ⟨∇f(γ), γ′⟩ = 0 par la règle de la chaîne, tangente x + y = 3, tangentes horizontale en (∛2, ∛4) et verticale en (∛4, ∛2), point double à l’origine (gradient nul, deux tangentes, col) |
| nouveau-7 | Entraînement - Équations aux dérivées partielles : le changement de variables u = x + y, v = x − y | c) : bijection, dérivées de la composée, ∂f/∂x + ∂f/∂y = 0 ⟺ f = φ(x − y) (dérivée selon (1, 1)), onde 1/(1 + (x − y)²) qui avance à vitesse 1, ∂f/∂x + ∂f/∂y = f ⟺ f = C(x − y) e^{(x+y)/2} |
| nouveau-8 | Entraînement - Température d’une plaque circulaire : extremums sur un disque fermé | d) sur un compact : existence (admise), point critique intérieur (1/2, 0), bord paramétré 2 − cos²t − cos t, maximum 9/4 sur le bord en (−1/2, ±√3/2) (gradient non nul, normal au cercle), minimum −1/4 ; vérification par inégalités directes |
| nouveau-9 | Approfondissement - Dérivable selon tout vecteur, mais pas continue : pourquoi il faut la classe C¹ | b), c) : x²y/(x⁴ + y²) : D_v f(0) = v₁²/v₂ existe pour tout v, limite nulle sur toute droite mais 1/2 sur y = x², D_{(1,1)} f = 1 ≠ ⟨∇f, (1, 1)⟩ = 0, ∂f/∂x(x, 2x²) = 12/(25x) non bornée |
| nouveau-10 | Approfondissement - Fonctions homogènes : la relation d’Euler et sa réciproque | c) : homogénéité (lignes de niveau homothétiques, figure), relation d’Euler par la règle de la chaîne le long d’une demi-droite, réciproque (t^{−α} f(tx, ty) constante), dérivées partielles homogènes de degré α − 1, homogène de degré 1 et 𝒞¹ sur ℝ² ⇒ linéaire, x³/(x² + y²) n’est pas 𝒞¹ |
| nouveau-11 | Type concours - Coordonnées polaires : gradient, fonctions radiales et une équation sans solution | c) : ∇f = ∂g/∂r u_r + (1/r)∂g/∂θ u_θ et ‖∇f‖² (base orthonormée), x f_x + y f_y = r g_r, x f_y − y f_x = g_θ, fonctions radiales, x f_y − y f_x = x² + y² : aucune solution sur ℝ² ∖ {0} (périodicité), solutions sur x > 0 : (x² + y²) Arctan(y/x) + k(√(x² + y²)) |
| nouveau-12 | Type concours - Le point de Fermat : minimiser la somme des distances à trois points | b), d) : ∇d_P unitaire, points critiques u_A + u_B + u_C = 0, angles de 2π/3, **tout point critique est le minimum global unique** (Cauchy-Schwarz), exemple A(−1, 0), B(1, 0), C(0, 2) : F = (0, 1/√3), minimum 2 + √3 = CC′ (triangle équilatéral ABC′) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4 ; 52 questions. Aucune méthode ni aucun contexte répétés :
ouverts et cartes en ex. 1 ; plan tangent et approximation en ex. 2 ; pentes et gradient sur une carte en ex. 3 ; étude locale de
points critiques en ex. 4 ; régularité 𝒞¹ démontrée en ex. 5, mise en défaut en ex. 9 ; règle de la chaîne le long d’un
paramétrage en ex. 6, le long d’une demi-droite en ex. 10 ; changements de variables linéaire en ex. 7, polaire en ex. 11 ;
compact (intérieur + bord) en ex. 8 ; minimum global par une inégalité géométrique en ex. 12. Aucun exemple du cours repris
(exemples du cours : W, x² + y², x² − y², x^y, xy/(x² + y²), xy²/(x² + y²), √(x² + y²), xy en polaires, Q, x⁴ + y⁴ − 4xy,
x + y sur le carré, xy(1 − x − y)). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et
`attention` ou `retenir` ; `Solution:` courte.
Choix signalés : le « laplacien en polaires » suggéré n’a pas été retenu, car il demande les dérivées partielles secondes, absentes
du programme de MPSI (classe 𝒞², Schwarz : deuxième année) ; l’exercice 11 traite les polaires à l’ordre 1 (gradient en base
polaire, équation sans solution). L’« aire maximale d’un triangle » est traitée dans le cours (Héron), pas en exercice ; la
« distance » apparaît dans les exercices 1 (distance à une parabole) et 12 (somme de distances).

## Figures (45 emplacements, 42 fichiers, toutes nouvelles, style livre)
- Deux outils écrits pour ce chapitre dans `figures/figures.py` : **`Vue`** (surfaces de l’espace en projection orthographique,
  algorithme du peintre : facettes triées, éclairage doux, maillage ; courbes, plans, points et axes dans le même tri, donc les
  parties cachées restent cachées) et **`Carte`** (repère et lignes de niveau calculées par contourpy).
- Cours (18) : carte du chapitre, relief W (surface + carte), boule ouverte, ouverts / non ouverts, paraboloïde et ses cercles de
  niveau, coupe et pente, contre-exemple (droites de niveau), plan tangent au paraboloïde, ombre du gradient, règle de la chaîne
  sur une carte, gradients de W orthogonaux aux lignes de niveau, tangente à x^y = 2, coordonnées polaires, ouvert non convexe,
  carré fermé, col x² − y² (surface + carte), carte de x⁴ + y⁴ − 4xy, triangle de Héron. Fiche : 3 reprises.
- Exercices (24) : énoncés **sans la réponse** (domaine U, demi-sphère et M, carte de la colline, folium, plaque, triangle et M)
  et corrigés **complétés en vert** (lignes de niveau, disque tangent à la parabole, plan tangent et rayon, gradient et tangente,
  chemin de plus forte montée, carte du col, secteurs de signes, tangentes du folium, droites caractéristiques, profils de l’onde,
  isothermes et extrémums, paraboles de niveau, homothétie des lignes de niveau, pentes cos³θ / cos θ, gradient en base polaire,
  « tour » de l’angle, vecteurs à 120°, point de Fermat et construction de CC′).
- Toutes les valeurs dessinées sont calculées dans `figures/figures.py` ; `verif_477.py` les relit.
- `figures_livre.py` : 42/42, **aucun texte sur un trait** ; toutes ≤ 656 px de large (taille réelle sur téléphone) ; chaque
  figure regardée en planches et montages, en 4 passes (relief et coupe réorientés pour la symétrie, étiquettes sorties des traits
  ou remplacées par des légendes, légendes recoupées en lignes courtes, deux figures trop larges ramenées sous 656 px).

## Contrôles
- `verif_477.py` : **1 945 contrôles, 0 échec** (≈ 10 s) — sympy exact : toutes les dérivées partielles, gradients, plans
  tangents, DL (y compris le o(‖(h, k)‖) numériquement), dérivées selon un vecteur, règle de la chaîne (exemples du cours et tests
  symboliques), formules des composées et des polaires (tests sur plusieurs fonctions), points critiques (résolution complète),
  identités des études locales et globales (formes canoniques, factorisations, F + 2 = …), contre-exemples (limites, taux,
  12/(25x)), solutions des équations aux dérivées partielles (substitution avec fonctions arbitraires), homogénéité et Euler,
  Héron ; inégalités testées sur grilles et tirages (Cauchy-Schwarz sur la demi-sphère, B(a, √3/2) ⊂ U, majorations de l’ex. 5,
  T ≤ 9/4 sur le disque, f ≥ f(F) pour le point de Fermat, minimum numérique 2 + √3 en F) ; valeurs des figures ; forme (12
  exercices, Id, types, difficultés, titres, méthode et résultat par question, autant de « ## Question » que de questions et de
  lignes de solution, formules centrées indentées dans les listes, aucune formule centrée dans une sous-question « - a) », aucun
  < ou > nu, aucun \qquad ni « \quad \text{et} », aucune ligne d’`aligned` commençant par « [ », pas de \cos suivi d’un signe,
  images numérotées, déclarées, produites, chaque figure utilisée).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 478, fiche 416, 12 exercices à créer, 45 emplacements de figures,
  0 image en ligne).
- Mesure à 390 px (`477_mesure.mjs`, cours + fiche + 12 exercices × 3 onglets) : première passe **57 formules réduites et 1 qui
  défilait** → **0** après découpage (une égalité par ligne en `aligned`, membre de gauche seul, formules longues en ligne passées
  en formules centrées).
- Captures téléphone regardées en 2 passes : cours en entier (dont la fin, au-delà des 28 800 px de `controle_apercu.mjs`,
  capturée par tranches), fiche, énoncés et corrigés des exercices 1, 3, 5, 7, 10, 11, 12 ; corrections faites : fractions
  `\dfrac` en ligne sur deux lignes consécutives qui se touchaient (≈ 12 endroits → formules centrées), point ou virgule rejetés
  en début de ligne (2), résultat « a) … b) » mis en liste.
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, journal `captures_log.txt`) : **76 vues sur 76 à 0**
  (téléphone 390 px et ordinateur) — débordement 0 px, 0 erreur de formule, 0 « $ » brut, 0 image manquante, 0 bloc en erreur,
  0 élément trop large. Le script reste bloqué à la fermeture de Chrome après la dernière vue (défaut connu, deux passages) : seul
  mon processus a été arrêté chaque fois, et seul son verrou a été retiré (`chrome_0.lock` au premier passage, `chrome_1.lock` au
  second, identifiés par leur heure de création) ; les verrous des autres agents (cm2 311, MPSI 471) n’ont pas été touchés.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source, puis captures). Corrections faites :
- **erreur corrigée** dans l’encadré « Deux fonctions différentes » (polaires) : l’exemple « f(1, 0) et g(1, 0) » désignait en fait
  la même valeur ; remplacé par g(1, π/2) = f(0, 1), à comparer avec f(1, π/2) ;
- justifications ajoutées : col de W (W(t, 0) < 1 < W(0, t)), continuité de g dans l’exercice 10 (|g| ≤ |x|), positivité de x, y,
  1 − x − y par les inégalités triangulaires (Héron), « sauf mention contraire » pour les ouverts (la partie IV.4 travaille sur des
  parties fermées), composées dans la preuve du théorème des dérivées partielles d’une composée ;
- précisions : encadré « Une boule ouverte est un ouvert » complété par son énoncé ; « au moins sur un intervalle ouvert » ;
  exercice 4, sens du col décrit par les axes (et non « verticale / horizontale », ambigu sur une surface) ; exercice 7, condition
  initiale rédigée en phrase.
Vérifié : aucune notation utilisée sans définition (U, a, L_c, ∇f, D_v f, γ, u_r, u_θ, Δ(h, k), S(M), e_P… introduits avant
usage), aucun « on voit facilement », chaque théorème dit à quoi il sert, chaque démonstration annonce son idée, chaque corrigé dit
pourquoi la méthode est choisie, chaque nouvelle affirmation de la relecture est contrôlée par `verif_477.py`.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 478 et fiche 416 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; la fiche réutilise 3 figures du cours (mêmes fichiers).
- Renvois seulement cités, par leur titre : « Fonctions d’une variable réelle : limites et continuité, dérivabilité, convexité »
  (463), « Analyse asymptotique » (468), « Espaces préhilbertiens réels » (475), « Techniques fondamentales de calcul
  différentiel et intégral » (461). Le cours renvoie aux exercices par leur type (« un exercice Approfondissement »).
- Résultat admis signalé comme tel : bornes atteintes sur une partie fermée bornée (deuxième année).
- Le cours est long (≈ 45 000 px sur téléphone) : c’est le chapitre le plus visuel (18 figures), conformément à la demande.
- Dossiers 471 et 476 (autres agents) jamais ouverts ; aucune écriture en base, aucun git ; fichiers temporaires préfixés « 477_ »
  dans le dossier de session.

## Remarques pour la suite (physique-chimie, deuxième année)
- `figures/figures.py` : la classe `Vue` (surfaces z = f(x, y) ou paramétrées, plans tangents translucides, courbes tracées sur la
  surface avec `ligne_sur`, points masqués par `point_sur`, axes en morceaux) et la fonction `empiler` (surface au-dessus de sa
  carte) sont réutilisables pour tout champ scalaire (potentiels, isothermes) ; `Carte.niveaux` trace des lignes de niveau
  propres avec contourpy, y compris sur un domaine masqué (valeurs NaN) ou découpé (`clip`, ellipse).
- Pièges : un domaine rectangulaire donne des « murs » aux coins d’une surface ; préférer un disque ou une ellipse paramétrés en
  polaires (bords `bords=(False, True, False, False)`) ; sur une carte de lignes de niveau, presque toute étiquette tombe sur un
  trait : légende sous la figure, ou valeurs de niveau sur fond blanc posées comme des cotes.
