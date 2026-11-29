# Rapport — MPSI / MP2I, notion 472 « Intégration »

**État : prêt** (agent mpsi-472-integration, 10/11 ; interrompu une fois par la limite d’usage pendant le corrigé de
l’exercice 10, repris sans perte : les fichiers étaient intacts). Chapitre 15 du programme, deuxième semestre.

Source : livre OptiTAB MPSI, chapitre 15 (essentiel, 24 exercices, corrigés, défi, `verifications/chapitre_15.py`),
entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes
1744 à 1835 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier : a) continuité uniforme, Heine ; b) subdivisions,
escalier, continues par morceaux, structure ; c) intégrale, interprétation géométrique, linéarité, positivité, croissance,
inégalité triangulaire, Chasles et bornes dans le désordre, continue positive d’intégrale nulle, valeur moyenne, parité,
périodicité ; d) sommes de Riemann (démonstration exigible pour f lipschitzienne + interprétation géométrique) ;
e) dérivée de x ↦ ∫ₐˣ f, existence de primitives ; f) Taylor reste intégral, inégalité de Taylor-Lagrange, local/global ;
plus l’introduction de la section : extension aux fonctions complexes, comparaison rectangles / trapèzes.
Rien hors programme : pas d’étude systématique de la continuité uniforme (elle sert seulement à construire l’intégrale),
aucune construction imposée (celle par encadrement est présentée comme un choix), égalité de Taylor-Lagrange signalée
hors programme, aucune intégrale généralisée (Dirichlet écrit comme limite d’intégrales sur des segments).
Cours (473) et fiche (411) en ligne : vides (« En préparation ») → écrits de zéro, titre « Intégration ».
`meta.json` : cours 473 et fiche 411 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait) : le calcul des primitives, l’IPP, le changement de variable restent au chapitre 4 (461) —
la formule ∫ = G(b) − G(a), admise là-bas, est démontrée ici (« une dette réglée ») ; l’IAF complexe annoncée au chapitre 6
(463) est justifiée ici ; Taylor-Young (468) est opposé aux formules globales. Ni Wallis, ni ∫xⁿ/(1+x), ni Stirling, ni
irrationalité de e (déjà au chapitre 5), ni comparaison série/intégrale (chapitre 19). L’inégalité de Taylor-Lagrange est
écrite sous sa forme standard (citée par l’exercice 11 du chapitre 16).

## Cours (`cours_473.txt`, 17 figures)
Objectifs, prérequis, introduction par l’aire et les rectangles (figure), fil du chapitre, puis :
- **I. Continuité uniforme** : pourquoi un même δ ; définition, ordre des quantificateurs, image de la fenêtre glissante ;
  lipschitzienne ⇒ UC ⇒ continue (démontré) ; exemples (sin, x² sur [0 ; A], 𝒞¹ sur un segment) ; caractérisation
  séquentielle (démontrée) ; x² sur ℝ (figure) ; **Heine** (démonstration non exigible par Bolzano-Weierstrass) ; le segment
  indispensable (1/x sur ]0 ; 1]) ; à quoi sert Heine.
- **II. Escalier, continues par morceaux** : subdivisions, pas, subdivision commune ; fonctions en escalier (figure),
  structure (démontrée) ; continues par morceaux (figure), contre-exemple 1/x, bornée, sous-espace et sous-anneau (démontrés) ;
  **approximation** φ ≤ f ≤ ψ, ψ − φ ≤ ε (démontrée par Heine ; cas complexe) (figure).
- **III. Intégrale** : intégrale d’une fonction en escalier (indépendance de la subdivision démontrée), propriétés ;
  **construction par encadrement** I⁻ = I⁺ (démontrée) ; notations, variable muette ; cas complexe ; aire algébrique
  (figure) ; valeurs en un nombre fini de points ; linéarité, positivité, croissance, **inégalité triangulaire** réelle et
  complexe (démontrées) ; majorations usuelles ; Chasles (démontré), bornes dans le désordre, piège des inégalités ;
  **continue positive d’intégrale nulle** (démontré, figure), stricte croissance, contre-exemples ; **valeur moyenne**,
  formule de la moyenne (démontrée), √ sur [0 ; 4] (figure) ; translation et symétrie (démontrées pour les fonctions continues
  par morceaux), parité (figure), périodicité (démontrée, figure), cos².
- **IV. Sommes de Riemann** : définition, interprétation (figure) ; théorème, **démonstration exigible lipschitzienne** avec
  la majoration K(b − a)²/(2n) (figure d’une maille) ; cas continu par Heine ; méthode, Σ1/(n + k) → ln 2, Σk²/n³ ;
  **rectangles et trapèzes** (figure), majorations, tableau des erreurs pour ∫₀¹ eᵗ dt, figure log-log (pentes −1 et −2).
- **V. Intégrale et primitives** : intuition (figure), **théorème fondamental** (démontré), existence de primitives, dette
  réglée, cas continu par morceaux (figure de F affine par morceaux) ; bornes variables, exemple ∫ₓ²ˣ e^{−t²} ; fonctions
  complexes, **IAF complexe** démontrée ; ce qui ne s’étend pas.
- **VI. Taylor globales** : reste intégral (démontré par récurrence et IPP), √(1 + x) encadrée sur [0 ; +∞[ par le signe du
  reste (figure) ; **Taylor-Lagrange** (démontrée), remarques (n = 0, égalité hors programme), √1,1 ; local ou global ;
  « À retenir ».

## Fiche (`fiche_411.txt`, 3 figures reprises du cours)
Continuité uniforme et Heine ; escalier / continues par morceaux, approximation ; intégrale (règles de calcul encadrées,
positivité, nullité, moyenne, parité, périodicité) ; Riemann (formule, démonstration exigible, trapèzes, méthodes) ;
primitives (formules encadrées) ; Taylor (formules encadrées, local / global) ; 7 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle / TD / écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Fonctions en escalier et continues par morceaux : reconnaître, découper, intégrer | b) : ⌊3x⌋, dents de scie, ⌊1/x⌋ (infinité de sauts), sin(1/x) (pas de limite), x sin(1/x) ; g₁ + g₂ continue ; 1/u non continue par morceaux (pas inversible dans l’anneau) ; ∫⌊x²⌋ = 5 − √2 − √3, ∫(x² − ⌊x²⌋) = √2 + √3 − 7/3 |
| nouveau-2 | Découverte - Propriétés de l’intégrale : vrai ou faux, encadrement et point fixe | c) : orientation des bornes, positivité, produit ; 1 − 1/e < ∫₀¹e^{−x²} < π/4 (stricte croissance) ; point fixe si ∫f = 1/2, contre-exemple en escalier |
| nouveau-3 | Découverte - Sommes de Riemann : limites de sommes et d’un produit | d) : π/4, √3 − 1, ((2n)!/n!)^{1/n}/n → 4/e (logarithme), somme non Riemann encadrée, u_n < π/4 (rectangles sous la courbe) |
| nouveau-4 | Découverte - Taylor avec reste intégral : la série exponentielle, réelle puis complexe | f) : reste de exp, signe du reste pour x < 0 (encadrement alterné de 1/e, S₇(−1) = 103/280), Taylor-Lagrange **complexe** pour e^{it} → série de cos, cos 1 ≈ 389/720 |
| nouveau-5 | Entraînement - Continuité uniforme : racine carrée, oscillations et croissance au plus affine | a) : √ UC non lipschitzienne, sin(x²) non UC, UC ⇒ |f| ≤ A|x| + B (exp, x³), sin(1/x) : Heine sur [a ; 1] mais pas sur ]0 ; 1] |
| nouveau-6 | Entraînement - Inégalité de Cauchy-Schwarz intégrale : trinôme, cas d’égalité, applications | c) nullité : trinôme, cas d’égalité, ∫h ∫1/h ≥ (b − a)², inégalité ∫f² ≤ ½∫f′² si f(0) = 0 |
| nouveau-7 | Entraînement - Une fonction définie par une intégrale à bornes variables, sans primitive explicite | e) : G(x) = ∫ₓ^{x²} dt/ln t : domaine, G′ = (x − 1)/ln x, encadrement par ∫dt/(t ln t) = ln 2, prolongement 𝒞¹ (G(1) = ln 2, G′(1) = 1), branches |
| nouveau-8 | Entraînement - Fonctions périodiques : intégrale sur une période, moyenne à l’infini et primitives | c) parité/périodicité, valeur moyenne : ∫|sin| sur n périodes, moyenne → 2/π, cas général, F(x + T) − F(x) = Tμ, primitive périodique de sin/(2 + cos) |
| nouveau-9 | Approfondissement - Lemme de Riemann-Lebesgue, puis une intégrale de Dirichlet | c) + approximation : cas 𝒞¹ (IPP, O(1/n)), escalier, continu par morceaux ; noyau D_n, ψ 𝒞¹ (DL), ∫₀^{(2n+1)π/2} sin u/u → π/2 |
| nouveau-10 | Approfondissement - Rectangles contre trapèzes : majorations d’erreur et programme | d) + comparaison : T_n = R_n + h(f(b) − f(a))/2, erreur d’un trapèze par deux IPP (M(β − α)³/12), ordre exact 1 des rectangles, **programme exécuté** (π), 8 165 trapèzes contre ~10⁸ rectangles |
| nouveau-11 | Type concours - Inégalité de Landau-Kolmogorov : contrôler f′ par f et f″ | f) global : M₁ ≤ √(2M₀M₂) par Taylor-Lagrange, application g → 0 et g″ bornée ⇒ g′ → 0, contre-exemple sin(x²)/(1 + x) |
| nouveau-12 | Type concours - L’intégrale de Poisson, calculée par des sommes de Riemann | d) à l’envers : ∫₀^π ln(x² − 2x cos t + 1) dt = 0 ou 2π ln|x| par la factorisation de X^{2n} − 1, symétries, **programme exécuté** |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répété (Riemann :
limites en 3, erreur et trapèzes en 10, calcul d’une intégrale en 12 ; Taylor : signe du reste et cas complexe en 4,
optimisation d’un paramètre en 11 ; nullité d’une intégrale : point fixe en 2, cas d’égalité en 6) ; aucun exemple du cours
repris (x², 1/x, φ, √ sur [0 ; 4], cos², t² sin t, |t|, Σ1/(n + k), Σk², eᵗ, ∫ₓ²ˣ e^{−t²}, √(1 + x), sin x − x restent au cours).
Chaque corrigé : `methode` (pourquoi), étapes détaillées, `resultat` encadré, `attention` ou `retenir` ; `Solution:` courte.

## Figures (42 emplacements, 39 fichiers, toutes nouvelles, style livre)
- Cours (17) : rectangles sous / sur la courbe, fenêtre de continuité uniforme, escalier, continue par morceaux, encadrement
  φ ≤ f ≤ ψ, aire algébrique, petit rectangle sous une bosse, valeur moyenne, imparité, périodicité, sommes de Riemann gauche /
  droite, maille lipschitzienne (triangle), trapèzes, erreurs log-log, aire F(x) et bande h f(x), F affine par morceaux,
  √(1 + x) dans sa bande de Taylor. Fiche (3, reprises).
- Exercices (22) : énoncés sans la réponse (parabole et droites y = 1, 2, 3 ; 1/ln t et son asymptote ; |sin| ; oscillations
  de Riemann-Lebesgue ; trapèzes pour 4/(1 + x²) ; tangente en x et points x ± h ; cercle et racines 12-ièmes) et corrigés
  complétés en vert (dents de scie, ⌊x²⌋, encadrement de e^{−x²}, points fixes, rectangles sous 1/(1 + t²), S_n(−1) alternées,
  sin(x²), trinôme et racine double, G et sa tangente, moyenne → 2/π, primitive de |sin|, ∫sin u/u → π/2, erreur d’un trapèze,
  bande des paraboles de Taylor-Lagrange, courbe de I(x)).
- Toutes les courbes sont calculées en Python dans `figures/figures.py` (Simpson pour G et Si) ; `verif_472.py` importe ce
  fichier et compare les valeurs dessinées à mpmath. `figures_livre.py` : 39/39, aucun texte sur un trait ; toutes ≤ 656 px
  (affichage en taille réelle sur téléphone) ; chaque planche regardée (étiquettes déplacées : « y = F(x) », graduation 4 de
  sin(x²) ; enveloppes de l’oscillation remises dans le cadre ; notes raccourcies).

## Contrôles
- `verif_472.py` : **162 contrôles réussis, 0 échec** — sympy (intégrales exactes, primitives par dérivation, limites,
  identités : Taylor reste intégral sur quatre fonctions et quatre ordres, w g″, noyau D_n, factorisation de X^{2n} − 1,
  discriminant, φ(h₀) = √(2M₀M₂)…), inégalités et majorations sur grilles fines ou en mpmath (encadrements, Taylor-Lagrange
  réel et complexe, majorations des rectangles et des trapèzes, signes des restes), valeurs numériques annoncées (tableau
  des erreurs, 860 000 / 400, 8 165, √1,1, cos 1, 1/e, 4/e, I(x)…), valeurs des figures, **2 programmes extraits des textes,
  exécutés, sorties identiques aux blocs « console »** (exercices 10 et 12), forme (titres, Id, progression, encadrés,
  aucun « on voit facilement », aucun < ou > nu, code ≤ 35 caractères, aucune formule alignée commençant par « [ »,
  emplacements d’images = correspondance).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 473, fiche 411, 12 exercices à créer, 42 figures).
- Mesure à 390 px (script temporaire `472_mesure.mjs`, cours + fiche + 12 exercices × 3 onglets) : **0 formule réduite,
  0 qui défile, 0 tableau, 0 figure, 0 code trop large** (au premier passage : 49 formules réduites et 5 figures trop larges,
  toutes reprises : une égalité par ligne, notations τ, E_n, L_n, Q_k, C introduites pour raccourcir).
- `controle_apercu.mjs` : **76 vues sur 76 sans défaut** (390 px et 1 280 px ; cours, fiche, 12 × 3 onglets : aucun
  débordement, aucune erreur de formule, aucun $ brut, aucune image manquante) ; captures dans `captures/`, journal
  `captures_log.txt`. Le script est resté bloqué à la fermeture de Chrome après sa dernière vue (défaut connu) : j’ai arrêté
  mon seul processus (PID 10440) et retiré mon propre `chrome_0.lock` (créé à 14 h 31 par ce processus).
- Captures téléphone regardées en 2 passes : cours entier (28 vues), fiche (4), 12 énoncés, corrigés des exercices 9, 10 et
  12 en entier ; corrections : point final isolé après une formule (exemple de x² lipschitzienne, existence de primitives).

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier. Corrections faites :
- cours : « la fonction est uniformément continue sur les segments » (au lieu de « uniforme continuité ») ; linéarité :
  « par définition de I⁻ et de I⁺ » ajouté (c’est ce qui place ∫(f + g) entre les intégrales des fonctions en escalier) ;
  translation : ψ − φ ≤ ε et renvoi à la preuve de Chasles ajoutés ; Taylor-Lagrange : le reste R_n est nommé avant usage ;
  existence de primitives : F(b) − F(a) = ∫ₐᵇ f par Chasles, sans « − 0 » ; « Par ailleurs » au lieu de « En revanche » ;
- fiche : définition du pas en toutes lettres ;
- exercices : g₂(x) = 3x − g₁(x) (au lieu d’un mélange fonction / expression, ex. 1) ; argument de croissance de
  l’exponentielle rédigé avec Ax + B > 0 (ex. 5) ; ε_A renommé η_A pour ne pas le confondre avec le ε de la question 6
  (ex. 11) ; changement de variable de la parité rédigé sans notation superflue (ex. 12) ; DL de cos t/sin² t détaillé en
  deux temps (ex. 9).
Aucune notation utilisée sans définition (𝕂, σ, 𝓔, 𝓒𝓜, I⁻, I⁺, μ(f), R_n, R′_n, T_n, h, x_k, M₂, T_n(x), g₁…g₅, u, h, S_n,
R_n(x), J, φ, C_m, P, A, B, C, λ₀, G, F, J, M(x), P(x), I_n, C, χ, D_n, ψ, m, w, τ, E, E_n, M₀, M₁, η_A, χ, Q_k, L_n sont
introduits avant usage) ; aucun « on voit facilement » ; chaque théorème dit à quoi il sert ; chaque démonstration annonce
son idée ; chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 473 et fiche 411 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois seulement cités : chapitres 4 (primitives, IPP, changement de variable, eᵘ ≥ 1 + u), 5 (Bolzano-Weierstrass,
  croissances comparées des suites), 6 (limite de la dérivée, IAF, bornes atteintes, TVI), 10 (racines de l’unité dans
  l’exercice 12), 11 (DL de l’exercice 9), 18 (Cauchy-Schwarz généralisé), deuxième année (intégrale de Dirichlet sur
  [0 ; +∞[, en remarque seulement).
- Verrous : je n’ai pris que des emplacements libres (`lualatex_k` via `figures_livre.py`, `chrome_k` via les outils et mon
  script de mesure, numéros ≥ 3) ; aucun verrou d’un autre agent n’a été touché ; les `lualatex_*.lock` présents à la fin
  appartiennent aux agents 469 / 474.
- Le badge des exercices « Type concours » affiche « Approfondissement » dans l’aperçu (calculé d’après la difficulté,
  comme aux chapitres précédents) : sans effet sur le contenu.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `aire()` et `aire_entre()` (domaines sous une courbe ou entre deux courbes), `rect()` (remplissage
  pour les styles `rempl*`, tracé sinon), `plot_xy(…, sci=True)` pour les échelles logarithmiques (sinon les petites valeurs
  sont arrondies à 0 et disparaissent), `simpson()` pour tracer une fonction définie par une intégrale.
- Dans une f-chaîne Python (`rf"…"`), doubler les accolades de TikZ (`-{{Stealth[…]}}`) ; dans les figures, écrire `<` et `>`
  (pas `\lt`, `\gt`).
- Une courbe qui sort de la fenêtre `ymin/ymax` déborde sur les notes (clip=false) : ajuster la fenêtre ou couper la courbe.
- Une formule centrée indentée de 3 espaces dans une question numérotée, suivie de sous-questions « - a) », s’affiche
  correctement (vérifié sur les captures des exercices 4 et 6).
