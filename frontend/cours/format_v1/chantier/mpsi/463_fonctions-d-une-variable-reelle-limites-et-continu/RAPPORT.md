# Rapport — MPSI / MP2I, notion 463 « Fonctions d’une variable réelle : limites et continuité, dérivabilité, convexité »

**État : prêt, COMPLET** (agent mpsi-463-fonctions, 2026-11-09) : cours, fiche et **12 exercices**. Sixième chapitre MPSI
au format v1, sur le modèle des chapitres 114 (validé « excellent ») et 459 à 462.

Historique : le 09/11 vers 17 h, sur consigne du propriétaire, seuls le cours, la fiche et l’exercice 1 ont été mis en ligne
(import du 09/11 à 17 h 04, exercice 1 → **Id 5634**). Sur le GO suivant, les exercices 2 à 12 ont été ajoutés : les exercices
2 à 8 repris du brouillon (entièrement revérifiés : sympy, figures, relecture), les exercices 9 à 12 écrits ensuite. Le brouillon
`463_brouillon_exercices_2_a_8.txt` a été supprimé une fois repris.

Source : livre OptiTAB MPSI, chapitre 06 (essentiel, exercices, défi), entièrement réécrit et très développé pour le site ;
programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 815 à 986 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert
en entier, sans hors-programme (aucun développement sur les barycentres ; calculs de limites très simples, les développements
limités étant au chapitre « Analyse asymptotique »). Titre du cours et de la fiche = intitulé officiel.

Articulation avec les chapitres précédents (rien n’est refait, aucun exemple repris) : le chapitre 4 (461) avait **admis**
le lien signe de f′ / monotonie, le théorème de la bijection, la dérivée d’une réciproque, les formules d’opérations ; ils sont
ici **démontrés**. Le chapitre 5 (462) avait admis la caractérisation séquentielle de la continuité (f(ℓ) = ℓ) et annoncé
l’inégalité des accroissements finis : établies ici. Exemples choisis différents de ceux des chapitres 4 et 5 (pas de cos
itéré, pas de √(2 + u), pas de Jordan, pas de x|x|, pas de sin⁽ⁿ⁾).

## Cours (`cours_464.txt`, 31 figures) — en ligne depuis le 09/11, inchangé depuis l’import
Objectifs, prérequis, introduction (ce qui était admis, ce qui est démontré), conventions (intervalle I, « au voisinage de a »), puis :
- **I. Limite en un point** : intuition, définition ε–δ avec inégalités larges (figure), δ explicite pour √x en 4 ; limites infinies
  et en ±∞ (figure 1/√x) ; unicité ; limite en un point de I = f(a), notation x → a, x ≠ a ; limite finie ⇒ bornée au voisinage ;
  limites à gauche/à droite ; caractérisation séquentielle (démontrée), sin(1/x) (figure) ; opérations et composition ;
  passage à la limite, encadrement, minoration ; limite monotone (démontrée) et sauts (figure).
- **II. Continuité en un point** : définition, à gauche/à droite ; prolongement par continuité (x sin(1/x), figure) ;
  caractérisation séquentielle et f(ℓ) = ℓ pour u_{n+1} = f(u_n) (dette du chapitre 5 réglée) ; opérations.
- **III. Continuité sur un intervalle** : TVI (figure), dichotomie (démonstration donnée, figure, programme Python exécuté),
  image d’un intervalle, cas strictement monotone ; bornes atteintes (démontrées par Bolzano-Weierstrass, figures) ;
  continue + injective ⇒ strictement monotone ; théorème de la bijection avec continuité de la réciproque démontrée.
- **IV. Dérivabilité** : cordes et vitesse (figure), DL à l’ordre 1 (figure), dérivable ⇒ continue, fonction de Takagi
  (continue nulle part dérivable, figure), demi-dérivées (point anguleux, figure), opérations, composée, réciproque
  (tangente verticale si f′(a) = 0, figure), méthode d’Euler (figure, programme), extremum local et point critique (figure).
- **V. Rolle et accroissements finis** : Rolle, égalité (radar de tronçon), inégalité, fonctions lipschitziennes (cône, figure),
  caractérisation des fonctions constantes / monotones / strictement monotones (démontrée), limite de la dérivée (ℓ fini et
  ±∞), contre-exemple x² sin(1/x) dérivable de dérivée non continue (figure).
- **VI. Suites récurrentes et vitesse** : point fixe attractif (e^{−u}, escargot), point fixe répulsif, convergences lente,
  géométrique, quadratique (figure), méthode de Newton (figure, programme, tableau d’erreurs).
- **VII. Classe 𝒞ᵏ**, formule de Leibniz (démontrée). **VIII. Fonctions complexes** (TVI et Rolle en défaut, figure ; IAF 𝒞¹).
- **IX. Convexité** : définition (figure), Jensen (figure), trois pentes (figure), sécantes (figure), f′ croissante et tangentes
  (figure), f″ ≥ 0, méthode, trois inégalités. « À retenir ».

## Fiche (`fiche_402.txt`, 3 figures réutilisées) — en ligne depuis le 09/11, inchangée
Limites et continuité, continuité sur un intervalle, dérivabilité, Rolle et accroissements finis, suites récurrentes (tableau
des trois vitesses), Newton, Leibniz, complexes, convexité, 7 pièges, réflexe.

## Exercices (12) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme | Figures |
|---|---|---|---|
| **5634** (en ligne) | Découverte - Limites : définition, limites à gauche et à droite, suites | ε–δ avec δ explicite (x² en 2), encadrement de la partie entière (x⌊1/x⌋ : prolongement en 0, continuité à gauche seulement en ½), « deux suites » (cos et partie fractionnaire en +∞), continuité aux raccords (⌊x⌋ + √(x − ⌊x⌋)) | énoncé : bande ε = 1 ; corrigé : δ = 1/5, graphe de x⌊1/x⌋, graphe de g |
| nouveau-2 | Découverte - Valeurs intermédiaires et bornes atteintes : hypothèses et premières applications | point fixe de f : [0 ; 1] → [0 ; 1] (contre-exemple sur [0 ; 1[), degré impair, continue à valeurs entières, f > 0 sur un segment ⇒ f ≥ m > 0 (faux sur ]0 ; 1]), image de ]−1 ; 2] et de ℝ par 1/(1 + x²) | énoncé : courbe de h et l’intervalle ; corrigé : point fixe et contre-exemple, image [1/5 ; 1] en vert |
| nouveau-3 | Découverte - Dérivabilité en un point : demi-tangentes, raccords et vitesse instantanée | √(x² + x⁴) (point anguleux), raccord ln(1 + x) / ax² + bx par la limite de la dérivée (𝒞¹ puis 𝒞², b = 1, a = −½), limites par taux d’accroissement (3/2 et 1/2), vitesse moyenne et instantanée de p(t) = t³ − 6t² + 9t (t = 2 ± 2√3/3, 12 m parcourus) | énoncé : courbe de p ; corrigé : demi-tangentes, raccord, tangentes parallèles à la corde |
| nouveau-4 | Découverte - Inégalité des accroissements finis : fonctions lipschitziennes, cas complexe et suite contractante | x² lipschitzienne sur [−R ; R] et pas sur ℝ, composée, IAF complexe pour e^{it} (corde ≤ arc ⇒ \|sin u\| ≤ \|u\|, 1 − cos x ≤ x²/2), u_{n+1} = ln(2 + u_n) : k = 1/3, N = 13 | corrigé : corde et arc, escalier (zoom) |
| nouveau-5 | Entraînement - Caractérisation séquentielle, densité et équations fonctionnelles | x·𝟏_ℚ continue en 0 seulement, f(2x) = f(x) ⇒ constante (contre-exemple : signe), équation de Cauchy (ℕ, ℤ, ℚ puis densité) | corrigé : graphe de g, seul point de continuité en vert |
| nouveau-6 | Entraînement - Continuité et injectivité : monotonie, bijections et tangentes verticales | pas de f continue avec f∘f = −Id, bijection continue de [0 ; 1], x + sin x : stricte croissance (f′ nulle en points isolés), réciproque continue, dérivable sauf en (2k + 1)π, ψ′(1 + π/2) = 1, tangente verticale | énoncé : courbe de φ ; corrigé : φ et ψ, tangentes horizontale / verticale en (π, π) |
| nouveau-7 | Entraînement - Accroissements finis : limites et comportement à l’infini | (x + 1)e^{1/(x+1)} − x e^{1/x} → 1, x^{2/3}(∛(x+1) − ∛x) → 1/3 (encadrement de c_x), f′ → ℓ ⇒ f(x)/x → ℓ (ε découpé), cas +∞, réciproque fausse avec sin(x²) | corrigé : sin(x²) et deux tangentes très raides |
| nouveau-8 | Entraînement - Inégalités de convexité : tangente et corde, Jensen, Young et Hölder | x ≤ tan x ≤ 4x/π sur [0 ; π/4], Jensen pour ln(1 + eᵗ) (1 + G ≤ moyenne géométrique des 1 + xᵢ), Young par concavité de ln, Hölder par normalisation, Cauchy-Schwarz | corrigé : tan, tangente et corde |
| nouveau-9 | Approfondissement - Théorème de Darboux : une dérivée vérifie les valeurs intermédiaires | bornes atteintes + condition nécessaire d’extremum (signe du taux près du bord), g = f − λx, f′(I) intervalle, ⌊x⌋ n’est pas une dérivée, une dérivée n’a pas de saut (limite de la dérivée), cas de x² sin(1/x) (oscillation) | énoncé : f′(a) < 0 < f′(b) ; corrigé : minimum intérieur en c, tangente horizontale |
| nouveau-10 | Approfondissement - Fonctions convexes : pentes, dérivées à gauche et à droite, continuité | limite monotone des pentes ⇒ f′_g(a) ≤ f′_d(a) finies ; convexe sur un ouvert ⇒ continue ; x²/2 + \|x − 1\| (0 et 2) ; contre-exemple au bord d’un segment ; convexe majorée sur ℝ ⇒ constante (faux sur [0 ; +∞[ : e^{−t}) ; f(x)/x a une limite dans ]−∞ ; +∞] | corrigé : cordes et demi-tangentes, contre-exemple |
| nouveau-11 | Type concours - Méthode de Newton : convergence monotone et quadratique | f 𝒞², croissante, convexe : α ≤ N(x) ≤ x (tangentes sous la courbe), convergence décroissante, x_{n+1} − α ≤ (M/m)(x_n − α)² (EAF sur f + IAF sur f′), e_{n+p} ≤ e_n^{2^p} ; ∛2 : x₁ = 3/2, x₂ = 35/27, e₂ < 5/27, rang 7 garanti ; programme exécuté : 6 itérations contre 50 étapes de dichotomie | énoncé : tangente en un point ; corrigé : tangentes successives |
| nouveau-12 | Type concours - Polynômes de Legendre : théorème de Rolle généralisé et formule de Leibniz | Rolle itéré (récurrence), degré et coefficient dominant (2n)!/n!, Leibniz sur (x − 1)ⁿ(x + 1)ⁿ : dérivées nulles en ±1, Lₙ(±1) = (±1)ⁿ2ⁿn!, n racines distinctes dans ]−1 ; 1[ par Rolle en comptant les zéros, L₁, L₂, L₃ | corrigé : cascade P₃, P₃′, P₃″, L₃ et zéros entrelacés |

Progression 4 + 4 + 2 + 2, difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés (ex. : IAF
d’encadrement en 4 ≠ EAF de limite en 7 ≠ EAF + IAF combinées en 11 ; convexité par tangente/corde/Jensen en 8 ≠ pentes
en 10 ≠ tangentes au service de Newton en 11 ; Rolle itéré seulement en 12) ; aucun exemple du cours repris (exemples du cours :
√x en 4, 1/√x, ⌊x⌋, sin(1/x), x sin(1/x), x³ + x − 1, x³ + x, √4,1, |x² − 1|, y′ = y, radar, ln sur [1 ; +∞[, x² ln x, ∛x,
x² sin(1/x) — seulement **cité** dans l’exercice 9 pour l’opposer au saut —, e^{−u}, u − u², (x e^{2x})⁽ⁿ⁾, e^{it}, x², |x|,
2^x, eˣ ≥ e x, √x). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées sans saut, `resultat`, et
`attention` ou `retenir` ; `Solution:` courte.

## Figures (59 emplacements, 55 fichiers, toutes nouvelles, style livre)
- Cours : 31 emplacements, 30 fichiers. Fiche : 3, réutilisées. Exercices : 25 emplacements, 25 fichiers ; énoncés **sans la
  réponse** (bande ε = 1, courbe de h, courbe de p, courbe de x + sin x, f′(a) < 0 < f′(b), tangente de Newton non
  nommée) et corrigés **complétés en vert**.
- Toutes les courbes sont calculées en Python dans `figures/figures.py` ; `verif_463.py` importe ce fichier et contrôle les
  valeurs dessinées.
- `figures_livre.py` : 55/55, aucun texte sur un trait ; **toutes ≤ 656 px** (échelle des coordonnées réglée dans `ECHELLE`,
  le texte gardant sa taille) ; chaque planche regardée (2 passes pour les exercices : 7 étiquettes déplacées, légendes
  ajoutées à la place d’étiquettes posées sur les courbes, notes coupées en lignes courtes).

## Contrôles (chapitre entier, sur le texte final du 09/11 à 19 h 10)
- `verif_463.py` : **178 contrôles réussis, 0 échec** (sympy et calcul exact, ~7 s). Cours (parties I à IX), fiche, puis
  chacun des 12 exercices : chaque résultat et chaque calcul intermédiaire des corrigés, les valeurs dessinées dans les
  figures (importées de `figures/figures.py`), les 4 programmes Python **exécutés** et leur sortie comparée au bloc
  `console` (dichotomie, Euler, Newton du cours ; Newton de l’exercice 11), titres, Id (`5634` puis `nouveau-2` à
  `nouveau-12`), difficultés et progression 4 + 4 + 2 + 2, forme (lignes de code ≤ 35 caractères, aucun < ou > nu).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (copie temporaire au meta complété, voir « Points d’attention ») ;
  11 exercices annoncés « à créer », 59 nouvelles figures, aucune image orpheline.
- `controle_apercu.mjs` : **76 vues sur 76 sans défaut** (390 px et 1 280 px ; cours, fiche, 12 × 3 onglets) : aucun
  débordement, aucune erreur de formule, aucun $ brut, aucune image manquante, aucune erreur console. Captures dans
  `captures/`, journal dans `captures_log.txt`. (Le script reste bloqué à la fermeture de Chrome une fois tout fini :
  processus arrêté et verrou `chrome_0.lock` retiré à la main, les deux étant les miens.)
- Mesure à 390 px (formules réduites ou défilantes, images réduites, blocs défilants) : **TOTAL 0** sur les 12 exercices,
  après une vingtaine de formules coupées (blocs alignés à gauche), les notations G et H introduites dans l’exercice 8 et un
  tableau remplacé par une liste dans l’exercice 12.
- Captures téléphone regardées : tous les énoncés, toutes les étapes, toutes les solutions (captures complémentaires pour
  les énoncés 3 à 12 et les longs corrigés, que `controle_apercu.mjs` ne prend pas).
- `apercu.html` régénéré (12 exercices).

## Relecture finale (comme un étudiant)
Les 12 exercices relus en entier, énoncé puis corrigé, calcul par calcul. Corrections faites pendant la relecture :
- exercice 7, question 3a : énoncé reformulé (« tel que l’inégalité … soit vraie pour tout x ≥ A »), le point final
  tombait seul sur une ligne au téléphone ;
- exercice 12, question 5 : un tableau (défilant au téléphone) remplacé par une liste, et la ligne de P₃ coupée en deux ;
- exercice 10 : figure du contre-exemple appelée dans la question 2 (elle n’était pas appelée) ;
- exercice 11, question 5b : énoncé précisé (expression de x_{n+1} − α à l’aide de f′(x_n), f′(c_n) et x_n − α) ;
- exercices 2 à 8 du brouillon : tous les calculs refaits (sympy), figures recompilées et regardées.
Aucune notation non définie, aucun « on voit facilement », chaque `methode` dit pourquoi la méthode est choisie, chaque
contre-exemple est vérifié (x ↦ (1 + x)/2, x ↦ x sur ]0 ; 1], fonction signe, e^{−t}, x²/2 + |x − 1|, sin(x²)).

## Points d’attention pour l’import
- **Exercice 1 déjà en ligne (Id 5634)** : bloc inchangé (la correspondance de ses figures est rangée sous la clé `5634`).
- **11 exercices nouveaux** `nouveau-2` … `nouveau-12` à relier ; ces clés n’ont jamais servi (seule `nouveau-1` figure dans
  `sauvegardes/avant_import_20261109-170352.json`).
- `source_en_ligne/meta.json` date d’AVANT l’import de 17 h 04 (il ne liste aucun exercice) : sur le dossier réel,
  `verifier_notion.py` signale donc « Id d’exercice inconnu en ligne : 5634 ». C’est attendu ; le ré-export fait par
  `publier_lot.ps1` règle ce point. Tous les contrôles ont été faits sur une copie temporaire dont le meta liste l’exercice 5634.
- Cours et fiche inchangés depuis l’import : seul `exercices.txt` change.
- Renvois vers des chapitres suivants seulement signalés : « Analyse asymptotique », « Intégration », « Polynômes et fractions
  rationnelles » (nombre de racines d’un polynôme, admis dans l’exercice 12), « Espaces préhilbertiens réels »
  (Cauchy-Schwarz, polynômes de Legendre).

## Remarques pour les chapitres suivants
- Le moteur coupe une liste dès qu’une ligne n’est pas indentée : dans un élément « - … », indenter de 2 espaces toute
  formule centrée et le texte qui la suit ; une figure `[IMAGE_n]` placée entre deux questions numérotées est bien gérée
  (la numérotation reprend au bon numéro).
- Les figures « style livre » dépassent vite 656 px : régler l’échelle des coordonnées (`scale=` sur la tikzpicture, sans
  `transform shape`) et couper les notes en lignes de 35 à 40 caractères ; avec une échelle, une étiquette proche d’une
  courbe peut se retrouver dessus : préférer alors une légende.
- `controle_apercu.mjs` ne capture que les 28 800 premiers pixels d’un onglet : pour un long cours, compléter les captures.
