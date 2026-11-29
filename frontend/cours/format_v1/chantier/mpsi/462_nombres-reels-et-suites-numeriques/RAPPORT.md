# Rapport — MPSI / MP2I, notion 462 « Nombres réels et suites numériques »

**État : prêt** (agent mpsi-462-reels-suites, 2026-11-09). Cinquième chapitre MPSI au format v1, sur le modèle des chapitres
114 (validé « excellent ») et 459.

Source : livre OptiTAB MPSI, chapitre 05 (essentiel, 24 exercices + défi, corrigés, `verifications/chapitre_05.py`, figures
TikZ), entièrement réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes
727 à 814 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier, sans hors-programme (constructions de ℝ non abordées,
signalées hors programme). Cours (463) et fiche (401) en ligne : vides (« En préparation ») → écrits de zéro, titre =
intitulé officiel. `meta.json` du 09/11 : cours 463 et fiche 401 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.
Travail interrompu par la pause demandée par le propriétaire, puis repris : `exercices.txt` n’avait pas encore été écrit
(aucun fichier partiel), cours et fiche étaient complets.

## Cours (`cours_463.txt`)
Objectifs, prérequis, introduction « qualitatif / quantitatif » (demandé par le programme), puis :
- **I. Les nombres réels** : ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ (figure des ensembles emboîtés), inclusions strictes justifiées (1/3 ∉ 𝔻),
  rationnel + irrationnel, constructions hors programme ; droite achevée.
- **II. Borne supérieure** : définition (plus petit des majorants), lien avec le maximum (démontré), exemple {1 − 1/n} non
  atteint (figure), propriété de la borne supérieure (admise, cas inf démontré par −X), pourquoi elle est fondamentale
  (échec dans ℚ), notation sup X = +∞ ; caractérisation par ε (démontrée, figure) ; **propriété d’Archimède et existence de
  la partie entière démontrées** (promesse du chapitre 2 tenue) ; caractérisation des intervalles (démontrée, figure).
- **III. Approximations décimales et densité** : d_n = ⌊10ⁿx⌋/10ⁿ, exemple 2/7 ; densité de 𝔻, ℚ, ℝ∖ℚ (démontrée, figure
  de la grille de pas 10⁻ⁿ).
- **IV. Généralités** : vocabulaire, bornée ⇔ |uₙ| majorée (démontré), monotone, stationnaire, méthode de monotonie ;
  modes explicite, par récurrence, **implicite** (exemple x² + nx − 1 = 0, suivi jusqu’à n·uₙ → 1).
- **V. Limites** : définition avec inégalités larges (figure bande + rang N), rang explicite, méthode ; unicité ; limite
  infinie (figure) ; convergente ⇒ bornée ; signe si ℓ ≠ 0 ; majoration |uₙ − ℓ| ≤ vₙ ; bornée × nulle ; opérations
  (démontrées) + tableaux des cas infinis et formes indéterminées ; passage à la limite (inégalités larges), encadrement
  (figure), minoration/majoration, n!/nⁿ → 0, limite de qⁿ (par Bernoulli).
- **VI. Suites monotones** : limite monotone (démontrée par la borne supérieure, figure, exemple Σ1/k²), suites adjacentes
  (démontré, figure, exemple : les approximations décimales par défaut et par excès sont adjacentes).
- **VII. Suites extraites** : définition, φ(n) ≥ n, limite des suites extraites, méthode de divergence, (−1)ⁿ, qⁿ (q ≤ −1),
  divergence de la série harmonique par H₂ₙ − Hₙ ≥ 1/2, recollement pairs/impairs (démontré), **Bolzano-Weierstrass par
  dichotomie** (démonstration complète, figure).
- **VIII. Traduction séquentielle** : caractérisation séquentielle de la densité (démontrée), suite tendant vers sup X
  (ou +∞), réciproque, méthode.
- **IX. Suites complexes** : définitions, Re/Im (démontré), ce qui reste vrai / n’a plus de sens, zⁿ selon |z|,
  Bolzano-Weierstrass complexe (double extraction).
- **X. Suites particulières** : arithmétiques/géométriques, arithmético-géométriques avec a ∈ ℂ ∖ {1} (démontré, méthode,
  exemple), récurrences linéaires d’ordre 2, cas complexe et cas réel (Δ > 0, = 0, < 0), **démontrées** (unicité par
  récurrence double, racine double, ρⁿcos nθ) + deux exemples ; uₙ₊₁ = f(uₙ) : intervalle stable, représentation en
  escalier/escargot (2 figures), f(ℓ) = ℓ si f continue en ℓ (caractérisation séquentielle de la continuité admise, renvoi
  au chapitre suivant), monotonie par le signe de f(x) − x et par la croissance de f, f décroissante (sous-suites paires et
  impaires), plan d’étude en 5 étapes, exemple complet √(2 + uₙ) avec vitesse |uₙ − 2| ≤ 2/3ⁿ ; « À retenir ».

## Fiche (`fiche_401.txt`)
Nombres réels (approximations, borne supérieure + formule de caractérisation, Archimède, intervalles, densité), limites
(définition encadrée, figure, outils, passage à la limite, qⁿ), monotones et adjacentes (figure), extraites, Bolzano-Weierstrass,
complexes, récurrences linéaires (formules + tableau des trois cas), plan d’étude de uₙ₊₁ = f(uₙ) (figure), 6 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`)
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Bornes supérieure et inférieure de parties de ℝ | {1/n + 1/m} (max, inf non atteint), {(−1)ⁿ(1 − 1/n)} (sup et inf non atteints, suite vers sup), {x + 1/x} (min, sup = +∞ dans ℝ̄), inclusion et bornes |
| nouveau-2 | Découverte - Définition de la limite : rangs explicites, valeur absolue, suites d’entiers | ε-N avec rang explicite et plus petit rang (100 contre 10 001), limite +∞ avec A, \|uₙ\| → \|ℓ\| et réciproque fausse, suite d’entiers convergente ⇒ stationnaire |
| nouveau-3 | Découverte - Calculs de limites : opérations, formes indéterminées, comparaisons | terme dominant (2ⁿ⁺¹ + 3ⁿ)/(3ⁿ⁺¹ − 2ⁿ), quantité conjuguée, bornée × nulle, encadrement Σ⌊kx⌋/n² → x/2, minoration Σ1/√k ≥ √n, forme 1^∞ (1 + 1/n)ⁿ → e |
| nouveau-4 | Découverte - Suites arithmético-géométriques et récurrences linéaires d’ordre 2 | deux suites réelles couplées → zₙ₊₁ = azₙ + 1 avec a = (1 + i)/2 (spirale, Re/Im), racine double, racines complexes (suite non bornée), moyenne des deux précédents → (α + 2β)/3 |
| nouveau-5 | Entraînement - Approximations décimales et parties denses de ℝ | √7 à 10⁻³, meilleure approximation par défaut, réel déterminé par ses approximations, infinité de rationnels, dyadiques (séquentiel), densité de {√p − √q} (méthode des petits pas) |
| nouveau-6 | Entraînement - Une suite définie implicitement | xⁿ + x = 1 : existence, f_{n+1}(xₙ) < 0 ⇒ croissance, limite monotone, absurde ⇒ ℓ = 1, xₙⁿ → 0 (piège 1^∞) |
| nouveau-7 | Entraînement - Suite récurrente avec f croissante : discussion selon le premier terme | f(x) = (x² + 2)/3 : parité, trois intervalles stables, signe de f(x) − x, limites 1, 2 ou +∞ selon \|u₀\|, preuve quantitative uₙ ≥ u₀ + nc |
| nouveau-8 | Entraînement - Suites extraites : prouver qu’une suite n’a pas de limite | n^{(−1)ⁿ}, cos(2nπ/3), (u₂ₙ), (u₂ₙ₊₁), (u₃ₙ) ⇒ convergence (+ contre-exemple), divergence de (cos n) et (sin n) |
| nouveau-9 | Approfondissement - Borne supérieure : somme de parties, intervalles et point fixe | sup(A + B) (par ε), diamètre (séquentiel), intersection/réunion d’intervalles (caractérisation), point fixe de Knaster-Tarski + contre-exemple |
| nouveau-10 | Approfondissement - Suites adjacentes : encadrer e et démontrer son irrationalité | Σ1/k! et Σ1/k! + 1/(n·n!) adjacentes, encadrement strict, n = 9 pour 10⁻⁶, programme Python (fractions exactes), irrationalité de e |
| nouveau-11 | Type concours - Itérer le cosinus : escargot, vitesse de convergence et critère d’arrêt | intervalle stable, point fixe α, alternance (escargot), contraction \|cos a − cos b\| ≤ sin 1·\|a − b\| sans IAF, rang a priori 81 contre arrêt a posteriori 35 (programme Python) |
| nouveau-12 | Type concours - Valeurs d’adhérence et théorème de Bolzano-Weierstrass | définition, exemples (dont une suite non bornée à une seule valeur d’adhérence), caractérisation par une infinité d’indices, bornée + une seule valeur d’adhérence ⇒ convergente (BW), suite complexe (1 + 1/n)iⁿ |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne reprend un exemple du cours
(exemples du cours : 1/3, √2, {1 − 1/n}, [0;1] ∪ [2;3], 2/7, n/2ⁿ, x² + nx − 1, (2n+1)/(n+3), √n, (n² + cos n)/n², sin n/√n,
n!/nⁿ, qⁿ, Σ1/k², approximations décimales adjacentes, (−1)ⁿ, Hₙ, −uₙ/2 + 3, uₙ₊₂ = uₙ₊₁ + 2uₙ, uₙ₊₂ = 2uₙ₊₁ − 2uₙ,
√(2 + x), 2/(1 + x)) ni un exemple ou exercice des chapitres 1 à 4 (en particulier l’ensemble {(−1)ⁿ + 1/n} et x/(1 + x²)
du chapitre 2 ne sont pas repris). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et
`attention` ou `retenir` ; `Solution:` courte.

## Figures (37 emplacements, 34 fichiers, toutes nouvelles, style livre)
- Cours (14) : ensembles emboîtés, sup atteint / non atteint, caractérisation par ε, caractérisation des intervalles,
  densité (grille), bande et rang N, limite +∞, encadrement, limite monotone, adjacentes, extraites paires/impaires,
  dichotomie de Bolzano-Weierstrass, escalier, escargot. Fiche (3, réutilisées).
- Exercices (20 emplacements) : énoncés sans la réponse (courbes de fₙ, graphe de (x² + 2)/3, nuage de cos n, fonction en
  escalier de Tarski, cosinus et y = x, points zₙ) et corrigés complétés en vert (bornes de B, minimum de C, bande de
  largeur 2/3, (1 + 1/n)ⁿ vers e, spirale vers Ω, moyenne → 2, petits pas, (xₙ) et (xₙⁿ), escaliers, sous-suites de bₙ,
  ensemble E et M, aₙ < e < bₙ, escargot du cosinus, valeurs d’adhérence).
- `figures_livre.py` : 34/34, aucun texte sur un trait (un seul avertissement normal : la cote « b − a » de la figure de
  densité) ; repères tracés en TikZ simple (classe `Repere`, coordonnées calculées en Python) ; **toutes les figures ≤ 656 px**
  (affichage en taille réelle dans le cadre de 328 px du téléphone) ; chaque PNG regardé (planches, 3 passes).

## Contrôles
- `verif_462.py` : **177 contrôles, 0 échec** (≈ 1 min) — sympy pour toutes les limites, identités, termes généraux
  (symboliquement et pour de nombreuses valeurs de n), racines caractéristiques ; inégalités sur grilles de fractions exactes ;
  bornes supérieures sur des ensembles finis aléatoires (sup(A + B), diamètre, Tarski sur 300 fonctions en escalier) ;
  suites récurrentes itérées (799 valeurs de u₀ pour l’exercice 7, 101 pour le cosinus) ; densité des {√p − √q} sur 400
  intervalles aléatoires ; valeurs des figures relues depuis `figures.py` ; **les deux programmes Python (exercices 10 et 11)
  extraits de `exercices.txt`, exécutés, sortie comparée au bloc `console`** ; forme (lignes de code ≤ 35 caractères,
  aucun « on voit facilement », aucun < ou > nu dans une formule).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 463, fiche 401, 12 exercices, 37 figures).
- `controle_apercu.mjs` (version finale) : **76 vues (38 téléphone 390 px + 38 ordinateur), 0 débordement, 0 erreur de
  formule, 0 $ brut, 0 image manquante, 0 élément trop large** ; 57 captures dans `captures/`, journal dans
  `captures_log.txt`. Comme pour le chapitre 459, le processus est resté bloqué à la fermeture de Chrome après la dernière
  vue : arrêté (mon seul processus), verrou `chrome_3.lock` libéré, aucun Chrome orphelin.
- Mesure à 390 px (script temporaire, toutes les formules, tableaux, images et blocs de code, onglet par onglet) :
  **0 formule qui défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite, 0 code qui défile** (après 2 passes :
  une vingtaine de chaînes découpées, un tableau de signes sorti de son encadré, figures ramenées à ≤ 656 px).
- Captures téléphone regardées en 2 passes (cours : début, borne supérieure, opérations et tableaux des formes
  indéterminées, suites arithmético-géométriques ; énoncés des exercices 4, 8, 9, 10 ; étapes de l’exercice 7). Corrections :
  sous-questions a), b), c) des exercices 10 et 11 mises en liste, formules centrées retirées des listes des exercices 4 et 8
  (elles cassaient l’indentation des sous-questions).
- **Relecture finale** (comme un étudiant qui découvre), corrections faites : lettre m utilisée deux fois dans
  l’exercice 1 (minorant renommé c) ; « dix premiers termes » → « termes d’indices 0 à 10 » (exercice 2) ; conflit de
  notation a (raison complexe / coefficient) dans l’exercice 4 (méthode écrite avec p, q) ; valeurs par défaut et par excès
  de √7 énoncées explicitement (exercice 5) ; conclusion par la caractérisation séquentielle ajoutée au diamètre
  (exercice 9) ; vérification que chaque notation est introduite avant usage (D, E, s_k, J_k, ψ, θ, δ définis localement).

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 463 et fiche 401 rattachés dans `meta.json`.
- Les figures du cours et de la fiche sont toutes nouvelles (aucune image en ligne).
- Renvois vers d’autres chapitres (sans contenu hors programme) : caractérisation séquentielle de la continuité et inégalité
  des accroissements finis (chapitre « Fonctions d’une variable réelle… »), égalité e = exp(1) pour la limite de Σ1/k!
  (chapitre « Intégration »), valeur π²/6 de Σ1/k² (admise).
- La notion de valeur d’adhérence (exercice 12) n’est pas au programme comme notion de cours : elle est définie dans
  l’énoncé, comme dans les sujets de concours.

## Remarques pour les chapitres suivants
- `figures/figures.py` : classe `Repere` (repère TikZ à échelles séparées, graduations `gx`/`gy`, points, courbes calculées
  en Python), `legende()` (légende en colonne sous la figure), `crochet()` (crochets d’intervalles ouverts), escaliers et
  escargots génériques (`_escalier`, `_escargot`, `_n7`, `_n11`).
- Une formule centrée `$$…$$` placée dans une sous-question « - a) » casse l’indentation de la liste dans le moteur : la
  mettre dans l’intitulé de la question ou en ligne. Des sous-questions « 3. a) … b) … » sans tiret sont fusionnées en un
  paragraphe : toujours écrire « - a) ».
- Les notes sous les figures fixent souvent la largeur : lignes de 35 caractères environ pour rester ≤ 656 px.
- `sympy.solve` avec un symbole déclaré réel ne renvoie pas les racines complexes : utiliser un symbole sans hypothèse.

## Reprise des schémas — 17/11 18 h 34
1 schéma au cours (IX) : suites géométriques complexes, spirale vers 0 si |z| < 1, rotation sans limite si |z| = 1. Vérificateur verif_462 périmé (« nouveau-i »)
