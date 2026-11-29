# Rapport — MPSI / MP2I, notion 461 « Techniques fondamentales de calcul différentiel et intégral »

**État : prêt** (agent MPSI chapitre 4, 2026-11-09). Quatrième chapitre MPSI au format v1, sur le modèle des chapitres
114 (validé « excellent ») et 459.

Source : livre OptiTAB MPSI, chapitre 04 (essentiel, 24 exercices, corrigés, défi « oscillateur amorti »,
`verifications/chapitre_04.py`, figures TikZ), entièrement réécrit et très développé pour le site ; programme officiel
MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 587 à 726 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier, au
point de vue pratique demandé (résultats de théorie des limites admis et renvoyés au chapitre 6), sans hors-programme
(fonctions hyperboliques réciproques signalées hors programme ; seule formule hyperbolique exigible mise en avant).
Cours (462) et fiche (400) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 462 et fiche 400 bien rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

## Cours (`cours_462.txt`)
Objectifs, prérequis, phrase d’entrée (point de vue pratique, renvois), puis :
- **I. Généralités** : ensemble de définition (méthode, exemple), graphe ; transformations du graphe (tableau,
  justification « suivre un point », 2 figures, piège du décalage à gauche) ; parité, imparité, périodicité (traduction
  géométrique démontrée, réduction du domaine d’étude) ; opérations, composée, monotonie (composée de monotones
  démontrée), fonctions bornées (f bornée ⇔ |f| majorée, démontré ; exemple ; piège du majorant qui dépend de x).
- **II. Dérivation** : nombre dérivé, notations f′ et d/dx, tangente (figure corde/tangente) ; opérations rappelées et
  admises ; tableaux des dérivées usuelles et des composées ; caractérisation des fonctions constantes et monotones
  (admise, « à quoi ça sert », piège de l’intervalle avec 1/x) ; extremums, condition nécessaire (admise, contre-exemple
  x³) ; méthode d’étude + étude complète de sin x/(2 + cos x) avec réduction et tableau (figure) ; démontrer une
  inégalité : inégalité de Jordan (tableau, figure) ; théorème de la bijection (rappel), courbes symétriques (démontré),
  dérivée d’une réciproque (admise, idée du calcul, interprétation géométrique pente m ↔ 1/m, tangente
  horizontale ↔ verticale, figure), exemple de la racine carrée ; classe 𝒞¹, dérivées successives, 𝒞ⁿ, 𝒞^∞ (x|x| est
  𝒞¹ non deux fois dérivable ; sin⁽ⁿ⁾ par récurrence) ; dérivées partielles (exemple, gaz parfait).
- **III. Fonctions usuelles** : exp et ln (ln′ obtenue par la dérivée de la réciproque, (ln|u|)′, figure) ; puissances
  réelles (règles démontrées, étude, prolongement en 0, tangentes en 0, exponentielle de base a, piège de x^x, figure) ;
  log₁₀ et log₂ (nombre de chiffres et de bits, 2⁶⁴) ; croissances comparées (théorème **démontré** à partir de
  ln x < 2√x, figure x³/eˣ, méthode, exemple) ; eˣ ≥ 1 + x et ln(1 + x) ≤ x (démontrées, figure des deux courbes
  réciproques et de leur tangente commune, encadrement 1 − 1/x ≤ ln x ≤ x − 1) ; Arcsin, Arccos, Arctan (définitions
  par restriction, propriétés et dérivées démontrées via la réciproque, tangentes verticales, Arcsin + Arccos = π/2
  démontré, limites de Arctan, 3 figures, table de valeurs, méthode Arccos(cos t), pièges, Arctan x + Arctan 1/x = ±π/2
  comme exemple de dérivée nulle sur une réunion d’intervalles) ; ch, sh, th (ch² − sh² = 1 démontré, dérivées,
  variations, tableau, figure, pourquoi « hyperboliques » avec figure cercle/hyperbole).
- **IV. Fonctions à valeurs complexes** : définition par Re et Im, règles, f′ = 0 ⇒ constante, (e^φ)′ = φ′e^φ
  démontré, vitesse sur le cercle (figure), pas de sens de variation.
- **V. Primitives et calcul intégral** : primitives sur un intervalle (démontré, piège de ℝ*), lien intégrale/primitive
  (admis, figure de l’aire) ; tableau des primitives usuelles et des composées ; eᵃˣcos(bx), eᵃˣsin(bx) par
  l’exponentielle complexe (exemple) ; 1/(ax² + bx + c) selon Δ (formule Arctan démontrée, deux exemples) ; intégration
  par parties (démontrée, choix de u′ et v, ∫ Arctan) ; changement de variable (démontré, méthode, aire du quart de
  disque avec figure) ; intégrale d’une fonction paire ou impaire.
- **VI. Équations du premier ordre** : vocabulaire, normalisation ; homogène (démontré par facteur intégrant) ;
  structure des solutions, superposition (démontrées) ; seconds membres simples (exemple y′ + y = 2 sin x en complexe) ;
  variation de la constante (démontrée, exemple) ; problème de Cauchy (démontré, figure de la famille de solutions avec
  la solution de Cauchy en vert, lecture graphique de l’unicité) ; circuit RC (figure).
- **VII. Équations du second ordre à coefficients constants** : équation caractéristique ; solutions complexes
  (démonstration complète par y = z e^{r₁x}) ; solutions réelles (démontrées) ; 4 exemples ; structure, superposition ;
  méthode des seconds membres (polynôme, A e^{λx} avec résonance simple/double — justifiée par P(λ), P′(λ) —, B cos ωx,
  B sin ωx) ; 3 exemples ; problème de Cauchy (admis, démonstration hors programme) ; oscillateur harmonique ;
  oscillateur amorti, trois régimes (figure). « À retenir ».

## Fiche (`fiche_400.txt`)
Généralités (transformations, symétries, bornée), dérivation (formules encadrées, intervalle, extremum, inégalités,
réciproque, 𝒞¹, dérivée partielle), tableau des dérivées usuelles, logarithmes, croissances comparées (encadré),
inégalités (figure), fonctions circulaires réciproques (figure des trois courbes), hyperboliques (figure), fonctions
complexes, primitives (composées, eᵃˣcos bx, trinômes, IPP et changement de variable encadrés), équations
différentielles (premier ordre, Cauchy, tableau du second ordre, seconds membres), 6 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle / TD / écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Ensembles de définition, transformations du graphe et réduction du domaine d’étude | 3 domaines (racine d’un quotient, ln emboîtés, dénominateur en eˣ), 3 transformations d’un graphe donné (f(x + 1) + 1, f(2x), f(|x|), figures), sin²x cos x : parité, période, centre de symétrie (π/2, 0) → étude sur [0 ; π/2] (figure), fonction logistique : monotonie par composition sans dériver, bornée |
| nouveau-2 | Découverte - Exponentielles, logarithmes et puissances : équations, échelles logarithmiques, croissances comparées | 4ˣ − 3·2ˣ⁺¹ + 8 = 0, 3ˣ > 2ˣ⁺¹ (figure), bits de 10⁹, décibels, 4 limites (dont x^√x et x^{ln x}/eˣ), inégalité arithmético-géométrique déduite de ln t ≤ t − 1 (cas d’égalité), pavé de volume maximal |
| nouveau-3 | Découverte - Arcsin, Arccos, Arctan : valeurs, simplifications et une équation | valeurs et pièges Arcsin(sin 7π/6), Arctan(tan 3π/4)…, cos et sin de Arctan x, Arcsin x = Arctan(x/√(1 − x²)), courbe en dents de scie de Arcsin(sin x) (figure), Arctan 2x + Arctan x = π/4 : condition nécessaire, racine parasite qui donne −3π/4 (figure) |
| nouveau-4 | Découverte - Primitives usuelles, trinômes du second degré et calculs d’intégrales | 6 primitives par formes composées, 1/(ax² + bx + c) avec Δ > 0, Δ < 0, Δ = 0, intégrale 2π√3/9 (figure d’aire, énoncé et corrigé), primitives sur ℝ* à deux constantes (figure) et le faux calcul ∫₋₁¹ dx/x² = −2 |
| nouveau-5 | Entraînement - Étude de x ↦ ln(x)/x : comparer e^π et π^e | étude complète (croissances comparées, maximum 1/e, figure), e^π > π^e, seul couple d’entiers aᵇ = bᵃ : (2, 4) (figure de la droite de niveau), maximum de n^{1/n} en n = 3 |
| nouveau-6 | Entraînement - Fonctions hyperboliques : formule d’addition, équations et chute d’un parachutiste | ch(a + b), ch 2x, 3 ch x − sh x = 3, th x = (e²ˣ − 1)/(e²ˣ + 1), résolution de th x = c, vitesse v_ℓ th(gt/v_ℓ) : v′ = g(1 − v²/v_ℓ²), vitesse limite, v(t) ≤ gt, temps pour 99 % (figure) |
| nouveau-7 | Entraînement - Intégration par parties et changement de variable | ∫ x² ln x, ∫ x² sin x (deux IPP), ∫ √(eˣ − 1) (u = √(eˣ − 1)), J = K = π/4 par la symétrie x ↦ π/2 − x (figure) |
| nouveau-8 | Entraînement - Variation de la constante : coefficients variables et mélange dans une cuve | (1 + x²)y′ + 2xy = 1/(1 + x²) (Arctan, Cauchy, figure de la famille), mise en équation d’une cuve à volume variable (schéma), résolution, concentration → 20 g/L, 10 g/L vers 26 min, débordement (figure) |
| nouveau-9 | Approfondissement - Fonctions à valeurs complexes : dérivées successives, intégrales et spirale logarithmique | (eˣ cos x)⁽ⁿ⁾ = 2^{n/2} eˣ cos(x + nπ/4), f⁽⁴⁾ = −4f, ∫₀^π e⁻ˣcos 2x et e⁻ˣsin 2x en une fois, spirale e^{(a+i)t} : angle constant Arctan(1/a), longueur du premier tour (figures énoncé/corrigé) |
| nouveau-10 | Approfondissement - Second ordre : seconds membres polynomial et exponentiels, superposition, solutions bornées | y″ − y′ − 2y = f : polynôme, eˣ, e⁻ˣ en résonance, superposition pour ch x, problème de Cauchy, solutions bornées sur [0 ; +∞[ (figure) |
| nouveau-11 | Type concours - La fonction W de Lambert : réciproque, dérivée et comportement asymptotique | bijection, valeurs, W′ par la dérivée d’une réciproque, classe 𝒞¹, tangente y = x en 0 et tangente verticale en −1/e (figures), x^x = 2, encadrement ln y − ln ln y ≤ W(y) ≤ ln y, W(y)/ln y → 1 |
| nouveau-12 | Type concours - Oscillateur forcé : régime permanent et résonance | extinction du régime libre (3 cas), amplitude complexe, x_p = A cos(ωt − φ), régime transitoire/permanent, dérivées partielles de A(ω, λ), résonance ω_r = √(ω₀² − 2λ²) et A_max, application numérique (schéma mécanique, courbes de résonance) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne reprend une méthode, un
contexte ou un exemple du cours (exemples du cours : √(x + 1)/ln x, sin x/(2 + cos x), Jordan, x², x|x|, sin⁽ⁿ⁾, x²y + e^{xy},
2⁶⁴, (eˣ − x⁵)/(eˣ + ln x), Arccos(cos 7π/5), Arctan x + Arctan 1/x, x/(1 + x⁴), 1/(x ln x), e²ˣ sin x, x² + 2x + 5,
x² − 3x + 2, ∫ Arctan, quart de disque, y′ + 2xy, y′ + y = 2 sin x, RC, régimes libres de l’oscillateur : aucun n’est repris),
ni ceux des chapitres 1 à 3 (Machin, tan(t/2), sin x ≥ x − x³/6, cos³ ont été évités). Chaque corrigé : `methode` (pourquoi
cette méthode), étapes détaillées, `resultat`, et `attention` ou `retenir` ; `Solution:` courte.

## Figures (49 emplacements, 47 fichiers, toutes nouvelles, style livre)
- Cours (21) : translation, dilatation, corde/tangente, étude de sin x/(2 + cos x), Jordan, réciproque x²/√x, exp/ln,
  puissances, x³ contre eˣ, eˣ − 1 et ln(1 + x) avec leur tangente commune, Arcsin, Arccos, Arctan, ch/sh/th, cercle et
  hyperbole, vitesse sur le cercle, aire F(x), quart de disque, famille de solutions (Cauchy en vert), circuit RC,
  trois régimes amortis. Fiche (3, dont 1 propre : Arcsin/Arccos/Arctan).
- Exercices (25 emplacements) : énoncés sans la réponse (graphe de f, aire non chiffrée, cuve, spirale, x eˣ, schéma de
  l’oscillateur) et corrigés complétés en vert (transformations, réduction, 3ˣ/2ˣ⁺¹, dents de scie, φ et racine parasite,
  aire chiffrée, primitive à deux constantes, ln x/x et droite de niveau, parachutiste, symétrie J/K, famille de (E₁),
  concentration, spirale avec angle constant, solutions bornées, W et ses tangentes, courbes de résonance).
- Toutes les courbes sont tracées point par point depuis les fonctions Python de `figures/figures.py` : les valeurs
  dessinées sont celles que contrôle `verif_461.py` (qui importe ce fichier).
- `figures_livre.py` : 47/47, aucun texte sur un trait (seuls avertissements : graduations à fond blanc) ; toutes les
  figures ≤ 656 px (affichage en taille réelle sur téléphone) ; chaque PNG regardé (planches + montages).

## Contrôles
- `verif_461.py` : **374 contrôles, 0 échec** (≈ 25 s) — sympy : chaque dérivée, primitive (par dérivation), intégrale
  (valeur exacte), limite ; chaque solution d’équation différentielle vérifiée par substitution avec ses conditions
  initiales ; démonstrations du cours vérifiées symboliquement (facteur intégrant, y = z e^{r₁x}, y = z e^{λx}, (e^φ)′,
  produit complexe) ; inégalités sur des grilles fines (eˣ ≥ 1 + x, Jordan, AM-GM sur 3 000 tirages, encadrement de W…) ;
  recherche exhaustive des couples aᵇ = bᵃ (b ≤ 300) ; valeurs numériques (t₉₉ ≈ 13,5 s, 26 min, 1,5596, ω_r, A_max…) ;
  valeurs des figures.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 462, fiche 400, 12 exercices, 49 figures).
- Mesure à 390 px (script de mesure, toutes les formules, tableaux et images, panneau par panneau) : **0 formule qui
  défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite** (après 3 passes : une cinquantaine de chaînes
  découpées, une égalité par ligne, figures ramenées à ≤ 656 px).
- `controle_apercu.mjs` (version finale) : **76 vues (38 téléphone 390 px + 38 ordinateur), 0 débordement, 0 erreur de
  formule, 0 $ brut, 0 image manquante, 0 élément trop large** ; 58 captures dans `captures/`, journal dans
  `captures_log.txt` (le processus est resté bloqué à la fermeture de Chrome après la dernière vue : arrêté, verrou
  `chrome_0.lock` libéré).
- Captures téléphone regardées en 2 passes : cours (début, transformations, étude et Jordan, puissances et croissances
  comparées, Arctan et hyperboliques, intégration, équations différentielles, second ordre, « À retenir »), fiche, énoncés
  des exercices 1, 6, 12 et corrigés des exercices 1, 9, 11, 12 ; puis contrôle après corrections.
- **Relecture finale** (comme un étudiant qui découvre), corrections faites : énoncé des décibels (« supérieur de 20 dB »
  au lieu de « dépasser ») ; exercice 3 : justification que cos(a + b) ≠ 0 avant la formule d’addition ; exercice 12 :
  unités (F₀/m = 1) et majoration du régime pseudo-périodique rédigée par l’inégalité triangulaire ; énoncés 6, 7, 12
  remis en ligne (sous-questions bien rattachées) ; fractions importantes en grand format ; tableau de signes de
  l’exercice 1 sorti de l’encadré (notation q(x)). Aucune notation utilisée sans définition (𝕂, 𝒞¹, A, W, D, q, φ… sont
  introduits avant usage).

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 462 et fiche 400 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois vers des chapitres suivants seulement signalés (théorème des accroissements finis, convexité, intégrale de
  Riemann, fonctions de deux variables) ; résultats admis conformément au programme (opérations sur les dérivées,
  caractérisation des fonctions monotones, dérivée d’une réciproque, théorème de la bijection, Cauchy au second ordre).
- Défaut d’outil constaté : le script de mesure à 390 px (comme `controle_apercu.mjs` chez l’agent 459) peut rester
  bloqué à la fermeture de Chrome ; mon script temporaire force désormais la sortie. Aucun verrou laissé.

## Remarques pour les chapitres suivants
- `figures/figures.py` : tracés point par point (`plot`, `plot_xy`, `param`) à partir de fonctions Python réutilisées
  par la vérification ; `lab()` pour les étiquettes ; notes sous les figures en plusieurs lignes courtes (≤ 6,5 cm).
- Pièges du détecteur : une étiquette posée sur une graduation à fond blanc masque le texte voisin (cas du « y = x »
  sous « −π/2 ») ; mieux vaut alors une note sous la figure.
- Énoncés : éviter une formule centrée suivie de sous-questions dans un même item de liste (les sous-questions se
  détachent) ; préférer la formule en ligne.
