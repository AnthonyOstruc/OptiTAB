# Rapport — MPSI / MP2I, notion 114 « Raisonnement et vocabulaire ensembliste »

**État : prêt** (agent mpsi-114-raisonnement, 2026-11-09). Premier chapitre MPSI au format v1, modèle pour les suivants.

Source : livre OptiTAB MPSI, chapitre 01 (cours, 24 exercices, corrigés, `verifications/chapitre_01.py`),
réécrit pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021), « Raisonnement et vocabulaire ensembliste ».
Ancien cours et ancienne fiche (HTML, non v1) : entièrement remplacés.

## ⚠ Point bloquant pour l’import (orchestrateur)
Le ré-export du 09/11 (`source_en_ligne/meta.json`) contient **`"cours": []` et `"fiches": []`** : en base, la notion 114
n’a plus de cours ni de fiche rattachés (les fichiers `source_en_ligne/cours_120.txt` et `fiche_57.txt` datent du 27/10 et
n’ont pas été réécrits par l’export). Conséquences :
- `importer_v1.py` ne met à jour que les cours/fiches listés dans meta.json : en l’état, **`cours_120.txt` et `fiche_57.txt`
  ne seraient pas importés** (seuls les 12 exercices le seraient).
- `verifier_notion.py` sur le dossier réel ne contrôle donc que les exercices. J’ai contrôlé l’ensemble sur une copie
  temporaire (`114_copie`, dossier temporaire de session) dont le meta liste cours 120 et fiche 57 : **0 problème**.
- À faire avant import : vérifier en base si le cours 120 / la fiche 57 existent encore (rattachés à une autre notion ?
  supprimés ?) ; les rattacher à la notion 114, ou les créer, puis ré-exporter. Les noms de fichiers `cours_120.txt` /
  `fiche_57.txt` ont été gardés comme demandé.

## Cours (`cours_120.txt`, titre officiel)
Plan : objectifs + prérequis ;
I. Rudiments de logique (propositions, connecteurs, table de vérité, règles de calcul avec preuve, réciproque/contraposée
+ théorème de contraposition démontré, CN/CS, quantificateurs, négation, ordre des quantificateurs, méthode) ;
II. Modes de raisonnement (direct, contraposée : n² pair ⇒ n pair, absurde : √2 irrationnel démontré, disjonction de cas,
analyse-synthèse : paire + impaire démontré, piège de la synthèse) ;
III. Récurrence (bon ordre de ℕ admis, récurrence simple démontrée, rédaction, Σk³, double : uₙ = 2ⁿ − 1, forte : diviseur
premier, pièges dont 4ⁿ + 1) ;
IV. Ensembles (∈/⊂, double inclusion, 𝒫(E), opérations, règles + De Morgan démontré, produit cartésien, recouvrement
disjoint / partition) ;
V. Applications (graphe, ℱ(E,F) = F^E, famille, identité, indicatrice, restriction/prolongement, images directe et
réciproque, composée, injection/surjection/bijection, composées démontrées, bijection réciproque démontrée,
(g∘f)⁻¹ = f⁻¹∘g⁻¹ démontré, compatibilité de la notation f⁻¹) ;
VI. Relations binaires (graphe d’une relation, équivalence, les classes forment une partition — démontré, congruence modulo
un entier et modulo un réel, ordre total/partiel, ⊂ et divisibilité, plus petit élément) ; « À retenir ».
Notations officielles : 𝒫(E), Ē / A^c / E∖A, 𝟏_A (écrit `\mathbf{1}_A`, MathJax n’ayant pas d’indicatrice ajourée),
f|_A, f⁻¹(B), x ≡ y [c]. Ensemble quotient (hors programme) : non abordé.

## Fiche (`fiche_57.txt`)
Négations (tableau), implication/contraposée/CN-CS, tableau des raisonnements, récurrences + schéma, ensembles + Venn,
applications + schéma injective/surjective/bijective, relations (tableau), 6 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle / TD / écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Quantificateurs : traduire, nier, comparer | traduction (bornée, croissante, périodique, stationnaire), négations, convergence niée, « non monotone », ∀∃ / ∃∀ |
| nouveau-2 | Découverte - Connecteurs, contraposée, conditions nécessaires et suffisantes | table de vérité, (P et Q)⇒R, non-associativité de ⇒, réciproque/contraposée, 5 CN/CS, négation d’un « tout » |
| nouveau-3 | Découverte - Ensemble des parties et produit cartésien | 𝒫(∅), 𝒫(𝒫(∅)), ∈ vs ⊂ (E = {1, 2, {1, 2}}), (A×B)∩(C×D), réunion stricte, A×B = ∅ |
| nouveau-4 | Découverte - Images directes, images réciproques et premiers diagnostics | diagramme fini, f⁻¹ vide, aller-retour, sin : images, images réciproques, restriction bijective |
| nouveau-5 | Entraînement - Contraposée, absurde et disjonction de cas | « abs(a) ≤ ε pour tout ε > 0 ⇒ a = 0 », 8 divise n² − 1, ln2/ln3 ∉ ℚ, terme ≥ moyenne, 4k + 3 non somme de deux carrés |
| nouveau-6 | Entraînement - Raisonner par analyse-synthèse | √(x+2) = x (solution parasite), f = affine + h nulle en 0 et 1, f(x)f(y) − f(xy) = x + y |
| nouveau-7 | Entraînement - Récurrences simple, double et forte | Bernoulli, Fibonacci ≤ (7/4)ⁿ, sommes de puissances de 2 distinctes + programme Python récursif, paradoxe des chevaux |
| nouveau-8 | Entraînement - Calcul ensembliste, différence symétrique et indicatrices | A∪B = A∩B ⇔ A = B, simplification, indicatrices, associativité de Δ, équation A Δ X = B |
| nouveau-9 | Approfondissement - Images directes et réciproques : propriétés et caractérisations | f(A∪A′), f(A∩A′) ⊂, f⁻¹ et opérations, caractérisations de l’injectivité (2) et de la surjectivité |
| nouveau-10 | Approfondissement - Composition, injections, surjections et bijections | g∘f inj ⇒ f inj, g∘f surj ⇒ g surj, contre-exemple, u∘u∘u = u, involution homographique, x/(1 + abs(x)) |
| nouveau-11 | Type concours - Relations d’équivalence et relations d’ordre | graphe de relation, R_f (même image), cercles concentriques, congruence modulo c (représentant unique), non-transitivité, divisibilité + Hasse de D₁₂, ordre produit |
| nouveau-12 | Type concours - Bijections entre ensembles infinis et théorème de Cantor | ℕ ≃ ℤ (zigzag), ℕ² ≃ ℕ par 2^p(2q+1) − 1 (récurrence forte + unicité), théorème de Cantor, conséquences |
Progression 4 + 4 + 2 + 2 ; difficultés easy ×4, medium ×4, hard ×4. Aucun exercice ne répète une méthode ou un contexte
(les exemples du cours — √2, paire + impaire, Σk³, uₙ = 2ⁿ − 1, diviseur premier, x² — ne sont pas repris en exercice).
Chaque corrigé : `methode`, étapes détaillées, `resultat`, et `attention` ou `retenir`.

## Figures (37 emplacements, 34 fichiers, toutes nouvelles, style livre)
- Cours (9) : schéma des trois récurrences, 4 diagrammes de Venn, partition, images directe/réciproque, composée,
  injective/surjective/bijective, graphe de « divise », classes modulo 3, Hasse de 𝒫({1,2,3}). Fiche (3, réutilisées).
- Exercices (25) : énoncés sans réponse (carrés A×B / C×D, diagramme de f, chevaux, Venn vierge, graphe de relation,
  application φ de Cantor) et corrigés complétés en vert (intersection et point (0, 3), f⁻¹({a}), sinus, √(x+2) = x avec
  la solution parasite en orange, chaîne d’appels de `decomposition(100)`, chevaux pour n + 1 = 2, A Δ B, (AΔB)ΔC,
  contre-exemple f(A∩A′), f⁻¹(f(A)), composée, x/(1+|x|) et asymptotes, classes du graphe, cercles, congruence, Hasse de
  D₁₂, ordre produit, zigzag ℕ → ℤ, D = {2}).
- `figures_livre.py` : 34/34, aucun texte sur un trait, toutes ≤ 900 px ; chaque PNG regardé.

## Contrôles
- `verif_114.py` : **205 contrôles, 0 échec** (sympy : identités, équations, images d’intervalles, réciproques ;
  vérifications EXHAUSTIVES : tables de vérité, lois ensemblistes, toutes les relations d’équivalence sur 4 éléments,
  toutes les applications entre petits ensembles pour les exercices 9 et 10, les 512 applications {1,2,3} → 𝒫({1,2,3}) ;
  contre-exemples ; valeurs des figures). Le programme Python de nouveau-7 est extrait de `exercices.txt`, exécuté, et sa
  sortie comparée au bloc `console` affiché.
- `verifier_notion.py --navigateur` : **OK, 0 problème** sur la copie au meta complété (cours 120 + fiche 57 + 12 exercices).
  Sur le dossier réel, avec le meta actuel, il signale 12 « problèmes » qui ne sont que la conséquence du point bloquant
  (figures du cours et de la fiche « jamais appelées », puisque meta.json ne liste ni cours ni fiche) : ils disparaîtront
  après ré-export. Une correction faite : bloc de code trop large sur téléphone (lignes ramenées à 35 caractères).
- Mesure à 390 px (script temporaire, toutes les formules et figures) : 0 formule qui défile, 0 formule réduite
  (une trentaine découpées : négations quantifiées, résultats côte à côte séparés, chaînes d’équivalences) ; figures
  ramenées à ≤ 730 px pour s’afficher en taille réelle sur téléphone.
- Captures (`captures/`) regardées : cours en entier (12 vues), fiche (3), exercices 1 et 4 (énoncé et étapes), puis
  contrôle après corrections.

## Remarques pour les chapitres suivants
- Fonctions d’aide de `figures/figures.py` réutilisables : `ensemble()` + `fleches()` (schémas d’applications, verts =
  réponse), `venn()` + remplissages (`F_UNION`, `F_INTER`, `F_DIFF`, `F_COMPL`, `F_DELTA`), Venn à 3 ensembles par
  `even odd rule`, styles `boite`/`boiteV` (récurrences, Hasse), `sommet`/`sommetV`/`sommetO` (graphes).
- Gabarit de vérification : `verif_114.py` (exhaustif sur petits ensembles + sympy + exécution des programmes).
- MathJax : pas de `\llbracket` ni d’indicatrice ajourée ; utiliser `\{1, \dots, n\}` et `\mathbf{1}_A`.
- Code Python : lignes ≤ 35 caractères (largeur téléphone).
- Figures : viser ≤ 650 px de large (le cadre de contenu fait ~330 px sur téléphone, la figure s’affiche à la moitié de
  ses pixels) ; notes sous les figures sur 2 ou 3 lignes courtes.
- Formules : jamais deux résultats côte à côte (`\qquad`) ; une égalité par ligne ; chaînes en `aligned` courtes.

## Reprise des schémas — 17/11 18 h 24
2 schémas au cours : condition nécessaire / suffisante sur deux droites graduées (I) ; courbe de |x − 1| + |x + 1| par cas (II). Vérificateur verif_114 périmé (cherche « nouveau-7 »), sans lien avec l'ajout
