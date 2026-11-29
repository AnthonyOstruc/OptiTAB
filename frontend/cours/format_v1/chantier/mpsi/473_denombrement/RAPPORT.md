# Rapport — MPSI / MP2I, notion 473 « Dénombrement »

**État : prêt** (agent mpsi-473-denombrement, 2026-11-10). Seizième chapitre MPSI au format v1, sur le modèle des chapitres
114 (validé « excellent ») et 459 à 467.

Source : livre OptiTAB MPSI, chapitre 16 (essentiel, 24 exercices, corrigés, défi Stirling, `verifications/chapitre_16.py`),
entièrement réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, section
« Dénombrement », lignes 1836 à 1868 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (a et b), sans hors-programme :
notations |A| et Card(A) ; fondements du cardinal admis ; propriétés intuitives admises (unicité du cardinal, réunion
disjointe, principe multiplicatif) ; **formule du crible seulement citée comme hors programme** (jamais utilisée : les
surjections sur 3 éléments sont comptées en classant selon l’image) ; bijections employées comme méthode possible, jamais
comme attendu (chaque fois une construction par étapes est donnée à côté). Aucune probabilité : le chapitre suivant est
seulement annoncé dans l’introduction du cours.
Cours (474) et fiche (412) en ligne : vides (« En préparation ») → écrits de zéro, titre « Dénombrement ».
`meta.json` du 10/11 : cours 474 et fiche 412 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait) : chapitre 1 (ensembles, 𝒫(E), produit cartésien, injections, indicatrices, F^E, ℕ → ℕ
n ↦ n + 1) seulement utilisé ; chapitre 2 (factorielle, définition de C(n, p) par les factorielles, Pascal et binôme
**algébriques**, triangle) : ici, on démontre que C(n, p) compte les parties à p éléments, puis les preuves **combinatoires**
de la symétrie, de Pascal et du binôme ; chapitre 7 (PPCM, Gauss, inverse modulo n par Euclide étendu) cité ; chapitre 8
(anneau intègre, corps, S_n) cité ; chapitre 15 (Taylor-Lagrange) utilisé dans l’exercice 11.

## Cours (`cours_474.txt`, 10 figures)
Objectifs, prérequis, phrase d’entrée et fil du chapitre (principes additif et multiplicatif ; trois modèles ; double
comptage), puis :
- **I. Ensembles finis et cardinal** : compter = numéroter (bijection), définition, notations |E|, Card(E) ; entiers d’un
  intervalle b − a + 1 et erreur des piquets ; cardinal et bijections (admis) ; remarque sur les fondements (hors programme)
  et les bijections (méthode, jamais obligation) ; **principe additif** (réunion disjointe, admis ; méthode ; exemple des
  2 889 chiffres) ; **cardinal d’une partie et cas d’égalité** (démontré), méthode « égalité par les cardinaux » ;
  **différence** (démontrée, piège B ⊄ A) ; **réunion quelconque** (démontrée, Venn, exemple) ; crible signalé hors
  programme ; **produit cartésien** (démontré), arbre de choix, **principe multiplicatif** (énoncé précis : nombre de
  possibilités indépendant des choix précédents, objets distincts pour des suites de choix distinctes ; mises en garde).
- **II. Applications et parties** : regrouper selon l’image (|f(E)| ≤ |E|, égalité ⇔ injective) et **principe des
  bergers** (démontrés) ; comparer des cardinaux (démontré) ; **principe des tiroirs** ; **même cardinal : injective ⇔
  surjective ⇔ bijective** (démontré par le cas d’égalité, figure), contre-exemples, méthode, exemple « un anneau intègre
  fini est un corps » ; **nombre d’applications n^p** (démontré, exemple concret d’abord) ; **nombre de parties 2^n**
  (arbre des décisions, démontré, remarque avec les indicatrices).
- **III. Listes et combinaisons** : p-listes (n^p) ; **listes d’éléments distincts n!/(n − p)!** (podium d’abord,
  démontré) ; **injections** (démontré) ; **permutations n!**, S_n ; **parties à p éléments C(n, p)** (exemple des équipes
  et figure 12 = 2 × 6 d’abord ; démontré par le principe des bergers) ; **preuves combinatoires** de la symétrie, de
  **Pascal** (élément distingué, figure des 10 parties de {a, b, c, d, e}) et du **binôme** (choix des facteurs, figure des
  8 mots de (a + b)³) ; Σ C(n, k) = 2^n.
- **IV. Méthodes** : **arbre de décision « ordre ? répétitions ? »** (figure) et tableau tirages avec remise / sans remise /
  simultanés ; cas « sans ordre, avec répétitions » traité par disjonction de cas (sans formule) ; additionner ou
  multiplier (exemple 738) ; complémentaire (exemple 3 439) ; **pièges du double comptage** (choix qui se recouvrent :
  144 au lieu de 100 ; ordre inexistant : diagonales, figure) et méthode pour s’en protéger ; **double comptage pour
  démontrer une identité** (crosse de hockey, démontrée, figure) ; **programme Python** `itertools` exécuté ; « À retenir ».

## Fiche (`fiche_412.txt`, 3 figures réutilisées)
Tableau des cardinaux, Venn, propriétés (partie, comparaisons, tiroirs, bergers, crible hors programme), encadré « même
cardinal » ; encadré des comptes (applications, injections, bijections, parties), tableau des trois modèles, arbre de
décision ; encadré C(n, p), Pascal, binôme et leurs lectures combinatoires, figure de Pascal ; méthode en 6 points ;
6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Cardinaux : multiples, réunion, complémentaire et produit cartésien | ⌊N/d⌋ multiples (piquets), A ∩ B = multiples du PPCM (piège 60), réunion, complémentaire, différences, « exactement un », couples « x ∈ A ou y ∈ B » par la réunion et par le complémentaire |
| nouveau-2 | Découverte - Applications entre ensembles finis : compter, puis conclure par le cardinal | n^p, injections, aucune surjection, tiroirs, même cardinal (injective = surjective = bijective), k ↦ ak mod 8 (φ₃ bijective, φ₆ : bergers), k ↦ ak mod n bijective ⇒ inverse modulo n sans calcul |
| nouveau-3 | Découverte - Tirages dans une urne : avec remise, sans remise ou simultanés | les trois modèles, complémentaire, listes croissantes ↔ parties, « exactement un pair », plus grand numéro par différence (équerre 7² − 6²) |
| nouveau-4 | Découverte - Anagrammes : lettres répétées, blocs et places libres | ENSEMBLE : deux méthodes (places des E ; indices + bergers), bloc EEE, intervalles entre consonnes, contraire bien formulé, formule multinomiale (ANANAS) |
| nouveau-5 | Entraînement - Chemins dans une grille : passage obligé, rue barrée et formule de Pascal | codage par les places des pas D, passage par A (multiplicatif), rue barrée (pas imposé), Pascal par le dernier pas, grille remplie |
| nouveau-6 | Entraînement - Mains de cartes : « exactement », « au moins » et pièges du double comptage | mains, exactement 2 as, 2 as et 2 cœurs (as de cœur : partition en 4 paquets), au moins un as et analyse de l’erreur (Σ k N_k), une paire et l’erreur d’ordre (facteur 3!) |
| nouveau-7 | Entraînement - Surjections sur deux ou trois éléments : classer selon l’image | 2^n − 2, s_n = 3^n − 3·2^n + 3 par la taille de l’image (sans crible), surjections de E_{n+1} sur E_n, programme Python `product` exécuté |
| nouveau-8 | Entraînement - Formule de Vandermonde : un comité, deux façons de compter | comités 6 F / 5 H, Vandermonde par double comptage, Σ C(n,k)², Σ C(n,k)C(n,k+1), preuve polynomiale (identification) |
| nouveau-9 | Approfondissement - Double comptage sur les parties : éléments distingués, parité et parties emboîtées | Σ k C(n,k) (tableau à double entrée), Σ k(k−1) C(n,k) et Σ k² C(n,k), involution τ (parties paires/impaires), couples A ⊂ B : 3^n = Σ C(n,k) 2^k |
| nouveau-10 | Approfondissement - Relations binaires sur un ensemble fini : compter selon les propriétés | 2^{n²}, réflexives, symétriques, réflexives et symétriques, antisymétriques 2^n 3^{n(n−1)/2}, ordres totaux n! (liste rangée), relations d’équivalence sur 4 éléments = 15 partitions (piège 2 + 2) |
| nouveau-11 | Type concours - Les dérangements : compter les permutations sans point fixe | D₁ … D₄, n! = Σ C(n,k) D_{n−k}, récurrence D_n = (n−1)(D_{n−1} + D_{n−2}) par le court-circuit, formule n! Σ (−1)^k/k!, Taylor-Lagrange : D_n → n!/e et entier le plus proche, programme `permutations` exécuté |
| nouveau-12 | Type concours - Le principe des tiroirs : géométrie, diviseurs, amitiés et suites monotones | 5 points dans un carré (√2), l’un divise l’autre parmi n + 1 entiers de {1..2n} (optimalité), même nombre d’amis, théorème d’Erdős-Szekeres (étiquettes (c_k, d_k), optimalité n²) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés (par
exemple : complémentaire « ou → et » seulement en ex. 1 ; théorème « même cardinal » en ex. 2 ; modèles de tirage en ex. 3 ;
division par les répétitions en ex. 4 ; Pascal par le dernier pas en ex. 5, par l’élément distingué dans le cours ; analyse
quantitative du surcompte en ex. 6 ; classement par l’image en ex. 7 ; partition par un paramètre pour une identité en ex. 8 ;
comptage de couples dans les deux ordres en ex. 9 ; contraintes par cases en ex. 10 ; récurrence combinatoire en ex. 11 ;
tiroirs en ex. 12) ; aucun exemple du cours repris (exemples du cours : pages 12 à 47, piquets, 2 889 chiffres, classe de 45,
menus, codes 2 lettres + 3 chiffres, berger, anneau intègre fini, 3 amis et 4 films, parties de {a, b, c}, QCM, podium,
stagiaires, file de 6, équipes de 2 parmi 4, poignées de main, Pascal sur {a, b, c, d, e}, (a + b)³, croissants, 738,
3 439, emprunts de livres, diagonales, crosse de hockey, programme `itertools`). Chaque corrigé : `methode` (pourquoi cette
méthode), étapes détaillées, `resultat`, et `attention` ou `retenir` ; `Solution:` courte.

## Figures (39 emplacements, 36 fichiers, toutes nouvelles, style livre)
- Cours (10) : Venn (intersection comptée deux fois), arbre des menus, même cardinal / tiroirs, arbre des parties de
  {a, b, c}, listes regroupées par parties (12 = 2 × 6), Pascal combinatoire, mots de (a + b)³, arbre de décision, diagonales
  de l’hexagone, crosse de hockey dans le triangle. Fiche (3, réutilisées).
- Exercices (26 emplacements) : énoncés **sans la réponse** (Venn vierge, grille avec A et la rue barrée, jeu de 32 cartes,
  tableau parties × éléments vierge, relation x ≤ y sur {1, 2, 3, 4}, nuage de la suite) et corrigés **complétés en vert**
  (Venn chiffré, carré E² en bandes, φ₃ / φ₆, équerre, places et intervalles des E, chemin par A, grille de Pascal, paquets
  du jeu, tailles d’image, surjection E₅ → E₄, comités par nombre de femmes, tableau complété, trois zones, cases
  diagonales et paires symétriques, deux cas du court-circuit, D_n/n! → 1/e, carré coupé en 4, chaînes 2^a m, sous-suite
  croissante).
- Toutes les valeurs dessinées sont calculées en Python dans `figures/figures.py` ; `verif_473.py` les relit.
- `figures_livre.py` : 36/36, **aucun texte sur un trait** ; toutes ≤ 654 px de large ; chaque PNG regardé (planches et
  montages, 3 passes : points en `geoPoint`, notes ramenées à ≤ 35 caractères par ligne, étiquettes sorties des ellipses,
  boîte « parties » de l’arbre de décision agrandie, nombres de la grille de Pascal en taille normale).

## Contrôles
- `verif_473.py` : **222 contrôles, 0 échec** (≈ 5 s). Dénombrement **exhaustif** (itertools) : propriétés du cours sur
  toutes les applications entre ensembles de cardinal ≤ 4 (lemme de l’image, bergers, comparaisons, même cardinal), toutes
  les paires de parties de {0..4} (différence, réunion, produit), listes, injections, bijections, parties à p éléments
  (p! listes par partie), Pascal par l’élément distingué, crosse de hockey par le plus grand élément, binôme (sympy, n ≤ 12),
  exemples du cours (2 889, 738, 3 439, 144 / 100 avec chaque emprunt compté k fois, diagonales n ≤ 12, croissants 35) ;
  exercices : les 10⁶ couples de l’ex. 1, toutes les applications de l’ex. 2 et k ↦ ak mod n (n < 40), les 1 000 / 720 / 120
  tirages, les 40 320 permutations de ENSEMBLE, tous les chemins de la grille (rue barrée par énumération et par
  remplissage), les **201 376 mains** (2 as et 2 cœurs = 5 733, Σ k N_k = 125 860, paires = 107 520), surjections (n ≤ 9),
  comités classés par nombre de femmes, Vandermonde (sympy et exhaustif), parties pointées et τ (n ≤ 7), couples A ⊂ B,
  **toutes les relations sur 1 à 4 éléments** (65 536 pour n = 4 : réflexives, symétriques, antisymétriques, ordres
  totaux, équivalences), partitions par type et nombres de Bell, dérangements (n ≤ 8) et bijection de court-circuit (n ≤ 7),
  inégalité |n!/e − D_n| ≤ 1/(n+1) (sympy, n ≤ 29), « l’un divise l’autre » (n ≤ 7), tous les graphes à n ≤ 6 sommets,
  étiquettes d’Erdős-Szekeres (tableau du corrigé relu dans le texte) ; **3 programmes Python** (cours, ex. 7, ex. 11)
  extraits des fichiers, exécutés, sortie comparée au bloc `console` ; valeurs des figures ; forme (12 exercices, Id,
  types, difficultés, titres, méthode et résultat dans chaque question, autant de « ## Question » que de questions et de
  lignes de solution, images numérotées sans trou, lignes de code ≤ 35 caractères, aucun < ou > nu, aucun `aligned`
  commençant par « [ », pas de crible à trois ensembles, aucune probabilité calculée).
- `verifier_notion.py --navigateur` : **OK, 0 problème**, au premier passage puis sur la version finale (cours 474,
  fiche 412, 12 exercices à créer, 39 emplacements de figures, 0 image en ligne) ; `verif_473.py` relancé sur la version
  finale : 222 / 0.
- Mesure à 390 px (script de session, toutes les formules, tableaux, images et blocs de code, onglet par onglet) : première
  passe 7 formules légèrement réduites (80 à 97 %) et 1 tableau de la fiche trop large de 7 px → **0 formule réduite, 0 qui
  défile, 0 tableau qui défile, 0 image réduite, 0 code qui défile** après découpage (chaînes en `aligned`, tableau
  simplifié).
- Captures téléphone regardées en 2 passes : cours en entier (18 vues), fiche (3), les 12 énoncés et les 12 corrigés en
  entier ; corrections faites (formules découpées, coefficients binomiaux et fractions en ligne en grand format, remarque
  « sans ordre, avec répétitions » reformulée, p ≥ 1 pour les listes d’éléments distincts, grille de Pascal agrandie).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, 54 captures, journal `captures_log.txt`) : **76 vues sur
  76 à 0** (38 téléphone + 38 ordinateur : cours, fiche, énoncé / étapes / solution des 12 exercices) — débordement 0 px,
  0 erreur de formule, 0 $ brut, 0 image manquante, 0 bloc en erreur, 0 élément trop large. Comme chez les agents
  précédents, le script est resté bloqué à la fermeture de Chrome après la dernière vue (d’où « fin code 1 ») : mon
  processus arrêté, mon seul verrou `chrome_0.lock` (créé par ce processus) retiré.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures). Corrections faites :
- cours : preuve de la crosse de hockey (encadrement p ≤ k ≤ n justifié pas à pas) ; listes d’éléments distincts énoncées
  pour 1 ≤ p ≤ n, cas p = 0 en remarque ; exemples dont le contexte touchait un exercice remplacés (cinéma au lieu de
  lettres et boîtes, emprunts de livres au lieu de comités, file d’attente) ;
- ex. 6 : mise en garde de la question 2 corrigée (une main formée « 2 as puis 2 cœurs » peut contenir trois cœurs) ;
- ex. 8 : parenthèse inexacte retirée (aucun terme k = n dans la seconde somme) ;
- ex. 11 : « récurrence immédiate » remplacée par la récurrence rédigée ; mention des probabilités retirée ;
- figure de l’ex. 4 : le mot obtenu est ENSEMBLE lui-même (qui n’a pas deux E voisins).
Vérifié : aucune notation utilisée sans définition (N, d, q, C, R, φ_a, M_k, E_n, s_n, N(p, q), N_k, C_k, G, Ω₁, 𝒫₀, 𝒫₁,
τ, D_n, 𝒟_j, σ′, u_n, K, F, c_k, d_k, f), aucun « on voit facilement », chaque démonstration annonce son idée, chaque
corrigé dit pourquoi la méthode est choisie, chaque formule du cours est précédée d’un exemple concret.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 474 et fiche 412 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; `images_en_ligne/` est vide.
- Renvois seulement cités : chapitre 7 (PPCM, Gauss, Euclide étendu), chapitre 8 (anneau intègre, corps, S_n),
  chapitre 15 « Intégration » (inégalité de Taylor-Lagrange, utilisée dans l’ex. 11), chapitre 17 (annoncé dans
  l’introduction du cours). Si le chapitre « Intégration » (472) n’est pas encore en ligne au moment de l’import, l’ex. 11
  question 5 reste compréhensible (l’inégalité est rappelée dans le corrigé).
- Nombres de Bell seulement nommés dans un « À retenir » (ex. 10) ; formule du crible seulement signalée hors programme.
- Verrous : je n’ai pris que des emplacements libres (`chrome_k.lock` par les outils et mon script de mesure, `lualatex_*`
  par `figures_livre.py`), tous libérés ; aucun verrou d’un autre agent touché.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `_venn()` (zones colorées ou chiffrées), `_colonne()` + ellipses (applications entre petits
  ensembles, étiquettes à l’intérieur, points `geoPoint`), `_pascal_tri()` (cases encadrées bleues/vertes), `_grille()`
  (chemins, rue barrée, nombres aux nœuds), `_barres()` (diagramme en barres simple), `_tableau9()` (tableau à double entrée
  à compléter / complété), arbre de décision en nœuds `boite`/`boiteV`.
- Les points dessinés comme nœuds TikZ doivent hériter du style `geoPoint` : sinon le détecteur les efface dans la version
  « sans texte » et signale les flèches qui les touchent comme du texte sur un trait.
- Remplissages sous un texte : vert ≤ 40 % (otGreen!55 est compté comme un trait).
