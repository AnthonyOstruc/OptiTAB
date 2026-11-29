# Rapport — MPSI / MP2I, notion 474 « Probabilités »

**État : prêt** (agent mpsi-474-probabilites, 2026-11-10). Dix-septième chapitre MPSI au format v1, sur le modèle des chapitres
114 (validé « excellent »), 459 à 468 et 473.

Source : livre OptiTAB MPSI, chapitre 17 (essentiel, 24 exercices, corrigés, défi, `verifications/chapitre_17.py`), entièrement
réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, section « Probabilités », lignes
1866 à 2015 de `PROGRAMME_OFFICIEL_MPSI.txt`, introduction et colonne de droite comprises), couvert en entier, univers **finis**
seulement, sans hors-programme : formule du crible citée hors programme et jamais utilisée ; inégalité de Cantelli démontrée dans
un exercice et signalée « pas au programme comme résultat » ; Stirling et sommes de Riemann seulement utilisées comme renvois aux
chapitres « Analyse asymptotique » et « Intégration ».
Cours (475) et fiche (413) en ligne : vides (« En préparation ») → écrits de zéro, titre « Probabilités ».
`meta.json` du 10/11 : cours 475 et fiche 413 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait) : chapitre 16 « Dénombrement » (473) seulement utilisé (cardinaux, C(n, k), injective ⇒ bijective
entre ensembles de même cardinal) — **aucun** de ses comptages n’est repris (ni tirages avec/sans remise comptés, ni mains de
cartes, ni dérangements, ni anagrammes, ni chemins, ni Vandermonde, ni surjections ; le maximum de tirages, compté au 473, a été
évité dans l’exercice 1) ; chapitre 9 (466, croisements génétiques, matrices stochastiques) : la chaîne de Markov de l’exercice 7
a un autre contexte (Ehrenfest) et un autre angle (graphe, parité, loi invariante, espérance), sans matrice ; chapitre 2 (binôme)
et chapitre 1 (ensembles, indicatrices) cités.

## Cours (`cours_475.txt`, 10 figures)
Objectifs, prérequis, fil du chapitre, puis :
- **I. Univers, événements, variables aléatoires** : trois lancers (exemple fil rouge), univers, issue, événement, tableau du
  vocabulaire, système complet ; variable aléatoire = application, notations (X ∈ A), (X = x), (X ≤ x), figure « S comme
  application » ; remarque « l’univers, source d’aléa » (n-uplet de variables) ; méthode « traduire un énoncé ».
- **II. Espaces probabilisés finis** : définition, règles (contraire, différence, réunion, croissance, démontrées), crible hors
  programme, méthode « au moins un » ; distribution de probabilités et théorème (existence, unicité, démontré) ; dé truqué ;
  probabilité uniforme ; piège de l’univers non équiprobable (deux enfants).
- **III. Probabilités conditionnelles** : intuition sur les trois lancers, définition, P_B est une probabilité (démontré),
  convention P(A|B)P(B) = 0, piège P(A|B) / P(B|A) ; **composées** (concours en 3 épreuves, arbre, démontré), **totales**
  (dépistage, arbre, démontré), **Bayes** (démontré, 1/3 de vrais positifs) ; figure + **méthode « composées, totales ou Bayes »**.
- **IV. Loi d’une variable aléatoire** : loi P_X (démontré), X ∼ Y (F = 3 − S ∼ S mais F ≠ S), loi de f(X) et « X ∼ Y ⇒ f(X) ∼ f(Y) »
  (démontré) ; lois uniforme, Bernoulli (indicatrices), binomiale (somme 1 par le binôme, figure) ; loi conditionnelle ; couples,
  loi conjointe, marginales (démontré), tableau en figure, piège « les marginales ne déterminent pas la conjointe », n-uplets.
- **V. Indépendance** : deux événements, A et contraire de B (démontré), piège « indépendants ≠ incompatibles » ; familles,
  mutuelle / deux à deux, contre-exemple des deux pièces (figure), contraires dans une famille indépendante (démontré) ;
  variables indépendantes (définition officielle), caractérisation par la loi conjointe (démontrée), familles, modélisation de
  n expériences ; f(X) ⊥⊥ g(Y) (démontré), **lemme des coalitions** (idée de preuve, cas général admis), exemple et
  contre-exemple ; somme de Bernoulli indépendantes = binomiale (démontré), interprétation, piège « sans remise ».
- **VI. Espérance** : ticket de grattage, définition (réelle ou complexe), formule par les issues (démontrée), espérances de
  référence (E(1_A) = P(A)) ; linéarité, positivité, croissance, inégalité triangulaire (démontrées) ; E(B(n, p)) = np (démontré,
  puis retrouvé par linéarité) ; méthode « découper en indicatrices » (valeurs distinctes en 6 lancers) ; **transfert**
  (démontré, couples et n-uplets), E(f(X)) ≠ f(E(X)) ; E(XY) = E(X)E(Y) si indépendance (démontré, extension à n variables).
- **VII. Variance, écart type, covariance** : définition, König-Huygens et V(aX + b) (démontrés), variance nulle, centrée
  réduite, grattage (σ = 4,5) ; V(B(p)), V(B(n, p)) (démontrés par E(X(X − 1))) ; covariance, Cov = E(XY) − E(X)E(Y),
  indépendantes ⇒ décorrélées, bilinéarité, contre-exemple X, X² ; variance d’une somme (démontrée), cas décorrélé, on retrouve
  la binomiale, pièges.
- **VIII. Concentration et loi faible** : Markov (guichet, démontré, figure de l’escalier sous y = x) ; Bienaymé-Tchebychev
  (démontré, k écarts types, machine à paquets, B(20, 1/2) : borne 0,2 contre 0,041 exact, figure) ; **loi faible des grands
  nombres** non asymptotique (démontrée), interprétation fréquentiste, figure de la concentration de F_n (n = 10, 50, 250),
  **programme Python** (fréquence du 6, graine fixée, exécuté) ; « À retenir ».

## Fiche (`fiche_413.txt`, 2 figures réutilisées)
Modèle et règles (encadré), conditionnement (définition, composées, totales, Bayes) + figure de méthode ; tableau des lois
usuelles avec E et V, couples ; indépendance et coalitions ; encadrés espérance / variance / covariance ; inégalités et loi faible
+ figure de concentration ; méthode en 7 réflexes ; 8 pièges ; réflexe final.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Univers et variables aléatoires : deux dés à quatre faces | événements écrits avec des variables, uniforme, contraire, réunion, incompatibilité, différence, loi de S, systèmes complets (oui / non), bijections de Ω : (X1, 5 − X2) ∼ (X1, X2), d’où D + 5 ∼ S et 10 − S ∼ S (« X ∼ Y ⇒ f(X) ∼ f(Y) ») |
| nouveau-2 | Découverte - Probabilités composées : l’urne de Pólya | composées le long d’une suite, probabilité k!(n − k)!/(n + 1)! d’une suite, échangeabilité, N_n uniforme, comparaison avec B(n, 1/2), non-indépendance |
| nouveau-3 | Découverte - Formule de Bayes : le jeu des trois portes | arbre, totales, Bayes (1/3 – 2/3), animateur biaisé q/(1 + q) ≤ 1/2, animateur ignorant (1/2) : l’information dépend du modèle |
| nouveau-4 | Découverte - Loi binomiale : la surréservation d’un vol | reconnaître B(n, p) comme somme de Bernoulli, E, σ, queue P(X ≥ 51), mode par le quotient, croissance de s_n par couplage (croissance de P), choix de 52 billets |
| nouveau-5 | Entraînement - Événements indépendants : la fiabilité d’un réseau | indépendance mutuelle, contraires, A ⊂ B non indépendants, indicatrices indépendantes et coalitions, pont de Wheatstone par conditionnement sur L5, r_d − r_c = 2p³(1 − p)² |
| nouveau-6 | Entraînement - Couple de variables aléatoires : un entier, puis un entier plus petit | loi conjointe par composées, marginales, lois conditionnelles (Bayes), non-indépendance, transfert sur le couple, covariance 5/8, E(Y) = (n + 3)/4 |
| nouveau-7 | Entraînement - Chaîne de Markov : le modèle des urnes d’Ehrenfest | transitions justifiées par coalitions, graphe de transition, totales, lois de X1…X4, parité (pas de convergence), loi invariante B(N, 1/2), récurrence arithmético-géométrique de l’espérance |
| nouveau-8 | Entraînement - Inégalités de Markov et de Bienaymé-Tchebychev : des bornes optimales | Markov et cas d’égalité, BT (majorer, minorer, intervalle à 95 %), loi extrémale pour BT, inégalité unilatérale (Cantelli) par optimisation, comparaison exacte avec B(100, 1/5) (programme) |
| nouveau-9 | Approfondissement - Permutation aléatoire : le nombre de records | loi uniforme sur S_n, rangs relatifs : bijection S_n → produit, indépendance et lois uniformes, I_k ∼ B(1/k) indépendantes, E = H_n, V = H_n − K_n, encadrement de H_n, concentration de R_n autour de ln n |
| nouveau-10 | Approfondissement - Loi faible des grands nombres : estimer π par la méthode de Monte-Carlo | fréquence de Bernoulli indépendantes, p(1 − p) ≤ 1/4, taille d’échantillon (50 000, puis 5 000 000), programme Monte-Carlo (graine fixée), fréquence observée des grands écarts (0,9 % contre 25 %) |
| nouveau-11 | Type concours - Marche aléatoire sur ℤ : dispersion et retours à l’origine | loi de S_n par la binomiale, E(S_n²) = n par E(ε_iε_j) = 0, E|S_n| ≤ √n, échelle √n (BT), u_k, nombre moyen de retours = Σ u_k = (2m + 1)u_m − 1, Stirling : ∼ 2√(m/π), simulation |
| nouveau-12 | Type concours - Graphe aléatoire : le seuil d’apparition des triangles | E(T) par linéarité, premier moment (Markov), coalitions sur les arêtes, covariance p⁵ − p⁶, comptage des paires de triangles, V(T), second moment (BT), seuil 1/n, application numérique |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés (symétrie et
égalité de lois en 1 ; composées en 2 ; Bayes en 3 ; binomiale et mode en 4 ; indépendance d’événements en 5 ; couple et loi
conditionnelle en 6 ; chaîne de Markov en 7 ; optimalité des inégalités en 8 ; permutation aléatoire en 9 ; loi faible et
simulation en 10 ; marche aléatoire en 11 ; graphe aléatoire en 12). Aucun exemple du cours repris (exemples du cours : trois
lancers, dé truqué k/21, deux enfants, basketteurs, concours en 3 épreuves, dépistage, F = 3 − S, X uniforme sur {−2..2},
tableau des deux lancers, (X1, X2) / (X1, X1), deux pièces A, B, C, coalitions sur trois lancers, grattage, valeurs distinctes
en 6 lancers, X et X², guichet, paquets, B(20, 1/2), fréquence du 6). Chaque corrigé : `methode` (pourquoi cette méthode),
étapes détaillées, `resultat`, et `attention` ou `retenir` ; `Solution:` courte (sous-listes là où plusieurs fractions se
suivraient). Les exercices 4, 9, 11, 12 s’appuient sur des chapitres en ligne (Analyse asymptotique pour Stirling et les
équivalents) ; l’exercice 10 cite les sommes de Riemann (Intégration, 472) comme simple admis.

## Figures (39 emplacements, 37 fichiers, toutes nouvelles, style livre)
- Cours (10) : variable S comme application, arbre des composées, arbre du dépistage, tableau de méthode
  « composées / totales / Bayes », binomiales B(10, 1/5) et B(10, 1/2), tableau de loi conjointe avec marges, indépendance
  deux à deux (trois grilles), escalier de Markov sous y = x, concentration de B(20, 1/2) (Bienaymé-Tchebychev), lois de la
  fréquence pour n = 10, 50, 250. Fiche (2, réutilisées).
- Exercices (27 emplacements) : énoncés **sans la réponse** (grille Ω, arbre de Pólya sans poids, montages (a)(b)(c) et pont,
  tableau de loi conjointe vide, graphe de transition sans probabilités, permutation, grille de Monte-Carlo, trajectoire de
  marche, graphe à 7 sommets) et corrigés **complétés en vert** (événements A, B, C, lois de S et D, arbre de Pólya complet,
  comparaison uniforme / binomiale, deux arbres des portes, loi B(52 ; 0,9) avec mode et queue, deux cas du pont, tableaux
  remplis avec marges, graphe complété, lois de X1…X4, B(100, 1/5) et ses queues, records, retours en 0, triangles,
  paires de triangles).
- Arbres pondérés : moteur repris de la notion 1ère 183 (adapté : ancre forcée, fractions `\dfrac` en taille normale) ; toutes
  les probabilités de chemins sont calculées en Python (fractions exactes), jamais recopiées.
- `figures_livre.py` : 37/37, **aucun texte sur un trait** ; toutes **≤ 656 px** de large ; chaque PNG regardé (3 passes :
  espacements des panneaux, titres raccourcis, arbres agrandis en `\dfrac`, figure « deux à deux » recomposée sur deux rangées
  pour un texte en taille normale, tableau de méthode refait).

## Contrôles
- `verif_474.py` : **209 contrôles, 0 échec** (≈ 15 s). **Énumération exhaustive** des univers finis avec fractions exactes :
  règles de calcul sur toutes les paires de parties (loi non uniforme), P_B, composées, totales, Bayes ; trois lancers ; dé
  truqué ; dépistage ; lois de S, de X², conditionnelles ; tableau conjoint ; contre-exemples (deux à deux, X et X²,
  marginales) ; contraires dans une famille indépendante (8 cas) ; coalitions ; somme de Bernoulli = binomiale (n ≤ 6) ; E et V
  de B(n, p) (sympy, n ≤ 9) ; 46 656 issues pour les valeurs distinctes ; Markov et BT sur 30 lois ; loi faible (dés, n ≤ 6) ;
  exercices : Ω des dés et bijections, Pólya par toutes les suites (n ≤ 9) et par programmation dynamique (n ≤ 24), portes en q,
  surréservation (quotient, mode, s_n pour n ≤ 61), réseaux par énumération des 2⁵ états (sympy) et conditionnement, couple
  (n ≤ 15), Ehrenfest par énumération des N^T suites (N = 3, 4, 5 : transitions, totales, m_n), loi invariante (N ≤ 12),
  optimalité (sympy) et Cantelli sur 40 lois, records (Φ bijection, indépendances, E et V, n ≤ 7), |D| = 784 387 par comptage
  brut, marche (n ≤ 8, retours m ≤ 6, identité Σ u_k pour m < 80, Stirling numérique), triangles (E et V exacts par
  énumération des graphes, n ≤ 5, sympy ; comptage des paires n ≤ 10) ; **4 programmes Python** extraits des fichiers,
  exécutés, sortie comparée à l’affichage (cours, ex. 8, 10, 11) ; valeurs des figures ; forme (12 exercices, types,
  difficultés, titres, méthode et résultat dans chaque question, autant de « ## Question » que de questions et de lignes de
  solution, images numérotées et déclarées, code ≤ 35 caractères, aucun < ou > nu, aucun `aligned` commençant par « [ »,
  chaque `$$` seul sur sa ligne, crible seulement cité, aucune « récurrence immédiate », figures ≤ 656 px).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 475, fiche 413, 12 exercices à créer, 39 emplacements de
  figures, 0 image en ligne), au premier passage puis sur la version finale.
- Mesure à 390 px (script de session, toutes les formules, tableaux, images et blocs de code, onglet par onglet) : première
  passe 100 formules réduites (70 à 98 %) ou qui défilent et 1 tableau trop large → **0 formule réduite, 0 qui défile,
  0 tableau, 0 image, 0 code qui défile** après découpage (chaînes en `aligned` à une égalité par ligne, membres de gauche
  seuls, tableau remplacé par une liste).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, journal `captures_log.txt`) : 76 vues (38 téléphone +
  38 ordinateur), 74 à 0 et 2 vues avec un « $$ » brut (ex. 7, `$$` collé au texte qui suivait) → corrigé, contrôle ajouté à
  `verif_474.py`, puis `verifier_notion --navigateur` repassé : OK. Comme chez les agents précédents, le script est resté bloqué
  à la fermeture de Chrome : mon processus (et ses fils) arrêté, mon seul verrou `chrome_0.lock` retiré.
- Captures téléphone regardées en 2 passes : cours (tranches), fiche, les 12 énoncés, les 12 corrigés (tranches) et les
  12 solutions (captures complémentaires de session) ; corrections faites : fractions `\dfrac` qui se touchaient d’une ligne à
  l’autre (résultat et solutions des ex. 1, 3, 5, 6, 7, 8, 9 passés en sous-listes ou en `aligned`), virgule en début de ligne
  (ex. 2), point en début de ligne (énoncé ex. 7, question 4, formule passée en display), identités de l’ex. 7 en display,
  espérance et variance de l’ex. 8 en display.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures). Corrections faites :
- cours : « récurrence immédiate » remplacée par la récurrence rédigée (composées) ; « la symétrie est claire » justifiée
  (covariance) ; preuve de la réunion reformulée ; formule à trois événements des composées passée en display ;
- ex. 7 : horizon T « aussi grand que l’on veut » précisé dans l’énoncé et dans l’argument de non-convergence (sinon la
  « suite des lois » n’aurait pas de sens dans un univers fini) ; Φ(π) écrit en display ;
- ex. 2 : phrase sur P(N₃ = 0) réécrite ; ex. 11 : figure des retours ajoutée au corrigé de la question 4 (R₁₀ = 5) ;
- ex. 8 : tableau de comparaison remplacé par une liste (trop large).
Vérifié : aucune notation utilisée sans définition (Ω, P_B, P_X, ∼, ⊥⊥, 𝒰, ℬ, E, V, σ, Cov, X*, M_n ; dans les exercices :
S, D, φ, R_k, B_k, N_n, V, H, q, O, X_i, s_n, F_i, q, r_a…r_d, G, M₁, M₂, U_k, C_n, a_j, c_j, Φ, π, m_n, r, g, t₀, σ, r_k, E_n,
I_k, R_n, H_n, K_n, G, D, p, M_k, F_n, ε_i, S_k, B_n, u_k, R_m, Y_e, 𝒯, A_t, T, C), aucun « on voit facilement », chaque
démonstration annonce son idée, chaque théorème dit à quoi il sert, chaque corrigé dit pourquoi la méthode est choisie, chaque
notion part d’un exemple concret.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 475 et fiche 413 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois seulement cités : chapitres « Dénombrement » (473, en ligne), « Analyse asymptotique » (468, en ligne : Stirling,
  équivalents), « Intégration » (472, en cours : sommes de Riemann, seulement « admis » dans l’ex. 10, question 4 — l’exercice
  reste compréhensible sans ce chapitre).
- Symbole d’indépendance de variables : `X \perp\!\!\!\perp Y` (rendu vérifié en capture).
- Verrous : je n’ai pris que des emplacements libres (`chrome_k.lock` par les outils et mes scripts de mesure / captures,
  `lualatex_*` par `figures_livre.py`), tous libérés ; aucun verrou d’un autre agent touché ; dossiers 469 et 472 non touchés.

## Remarques pour les chapitres suivants
- `figures/figures.py` : moteur d’arbres `arbre()` + `N()` (ancre forcée `ancre=`, taille des poids `fpoids=`, feuilles
  calculées), `batons()` (diagramme en bâtons générique, couleurs par valeur, graduations), `tableau_loi()` (loi conjointe avec
  marges, modes énoncé / corrigé), réseaux série-parallèle (`_lien`, styles `lien`, `borne`, `fil`), graphe de transition
  (flèches `bend left`), trajectoire de marche, graphe sur un cercle avec triangles.
- Sur téléphone, deux fractions `\dfrac` en ligne sur deux lignes consécutives se touchent : dans les `resultat` et les
  `Solution:`, passer en `aligned` ou en sous-liste « - » (une formule par puce).
- Après un remplacement de bloc `$$ … $$`, vérifier qu’aucun `$$` n’est collé au texte suivant (contrôle ajouté dans
  `verif_474.py`).
- Un heredoc Bash avale les antislashs des chaînes Python : écrire les scripts de remplacement avec l’outil Write.

## Reprise des schémas — 17/11 18 h 42
2 schémas au cours : espérance comme point d'équilibre (VI, ticket de grattage) ; deux jeux de même espérance, variances 0 et 10 000 (VII). Vérificateur verif_474 périmé (« nouveau-1 »)
