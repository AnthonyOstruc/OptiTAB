# Rapport — MPSI / MP2I, notion 476 « Procédés sommatoires discrets »

**État : prêt** (agent mpsi-476-procedes-sommatoires, 2026-11-10). Dix-neuvième chapitre MPSI au format v1, sur le modèle des
chapitres 114 (validé « excellent »), 459 à 469 et 472 à 474. Travail interrompu deux fois à la demande du propriétaire, repris
sans perte (vérification de l’état des fichiers à chaque reprise).

Source : livre OptiTAB MPSI, chapitre 19 (essentiel, 24 exercices, corrigés, défi « problème de Bâle »,
`verifications/chapitre_19.py`), entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1
du 11/02/2021, « Procédés sommatoires discrets », lignes 2074 à 2207 de `PROGRAMME_OFFICIEL_MPSI.txt`, introduction et colonne de
droite comprises), couvert en entier et sans hors-programme : critère de Cauchy et théorème de réarrangement de Riemann seulement
**cités** comme hors programme ; règle de d’Alembert seulement en exercice, démontrée et signalée « pas au programme de première
année » ; semi-convergence limitée aux exemples du théorème des séries alternées (esprit du programme) ; aucune intégrale
généralisée (les restes sont encadrés par des intégrales sur [N ; M], puis M → +∞).
Cours (477) et fiche (415) en ligne : vides (« En préparation ») → écrits de zéro, titre officiel « Procédés sommatoires discrets ».
`meta.json` du 10/11 : cours 477 et fiche 415 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple repris) : chapitre 2 (459) — télescopage et sommes doubles seulement utilisés
(ni Σ1/(k(k+1)), ni Π(1 − 1/k²), ni Σ1/(√k + √(k+1)), exemples du 459) ; chapitre 5 (462) — majoration de Σ1/k² et divergence de
H_n seulement **citées** ; chapitre 11 (468) — H_n = ln n + γ + o(1) seulement admis (ex. 8 et 10), ni constante d’Euler, ni
Stirling, ni l’accélération de 1 − 1/2 + … par ∫xⁿ/(1 + x) (la somme ln 2 est citée) ; chapitre 15 (472) — l’exercice « série
exponentielle réelle » est cité, le cours démontre e^z = Σ zⁿ/n! pour z **complexe** par Taylor-Lagrange ; la comparaison
série-intégrale est faite ici ; chapitre 10 (467) — la somme des cotangentes, obtenue là par une autre méthode, est signalée dans
l’ex. 11 (méthode de Moivre-binôme ici) ; chapitre 17 (474) non utilisé.

## Cours (`cours_477.txt`, 11 figures)
Objectifs, prérequis, intuition de Zénon (barre de longueur 2, figure), fil du chapitre, puis :
- **I. Séries numériques** : série = suite des sommes partielles ; convergence, somme, nature ; piège « Σ u_n / Σ_{n=0}^{+∞} u_n » ;
  Σ 1/2ⁿ (figure des sommes partielles), Σ(−1)ⁿ ; premiers termes sans effet (démontré) ; linéarité, convergente + divergente
  (démontrés), piège du découpage ; **reste** (démontré) ; terme général → 0 (démontré), divergence grossière, méthode « premier
  réflexe », réciproque fausse (harmonique, figure H_N contre Σ1/n²) ; **lien suite-série** (démontré, deux usages), télescopages
  convergent (Σ(2n+1)/(n²(n+1)²) = 1) et divergent (Σ ln(1 + 1/n)) ; **géométriques** (démontré, avec z^p/(1 − z)),
  0,2727… = 3/11 ; **série exponentielle complexe** (démontrée par Taylor-Lagrange sur t ↦ e^{tz}).
- **II. Termes positifs** : sommes partielles majorées (démontré) ; comparaison (démontré) ; domination et équivalents (démontrés,
  sans quotient), piège du signe ; **comparaison série-intégrale** (figure à deux panneaux, deux théorèmes démontrés, méthode,
  Σ√k ~ (2/3)n^{3/2} pour une fonction croissante) ; **Riemann** (démontré), notation ζ ; reste de Riemann encadré et équivalent,
  **programme** (ζ(2) à 10⁻³ près avec 32 termes) ; application : Σ_{k≤n} 1/√k = 2√n + C + o(1) par le lien suite-série ; méthode
  et règle n^α u_n (e^{−√n}).
- **III. Convergence absolue** : définition, ACV ⇒ CV et inégalité (démontrées, cas réel et complexe), Cauchy hors programme,
  domination O (démontrée), exemples, semi-convergence.
- **IV. Séries alternées** : intuition et figure de l’oscillation, **théorème** avec somme entre deux sommes partielles, signe et
  majoration de la somme et des restes (tout démontré par les suites adjacentes) ; harmonique alternée (semi-convergente, ln 2
  cité) ; contre-exemple aux équivalents ((−1)ⁿ/√n contre (−1)ⁿ/√n + 1/n) ; méthode « alterné + signe constant + absolument
  convergent », exemple Σ ln(1 + (−1)ⁿ/√n) (diverge, figure).
- **V. Familles positives** : [0 ; +∞], conventions, borne supérieure ; somme d’une famille, sommabilité, cas fini, lien avec les
  séries (démontrés), notation Σ = +∞ ; invariance par permutation (démontrée) ; opérations (démontrées) ; **paquets** (démonstration
  hors programme, idée), **Fubini positif** (démontré par les paquets), figure lignes / colonnes / diagonales ; méthode « calculer,
  c’est étudier la sommabilité » ; exemples Σ_{n∈ℤ} r^{|n|} et **somme des restes de ζ(3) = ζ(2)** (figure du triangle).
- **VI. Familles sommables complexes** : ℓ¹(I), somme (u⁺, u⁻, Re, Im) ; propriétés (lien séries, sous-famille, approximation par
  une partie finie, permutation, domination, linéarité — démontrées sauf l’égalité des sommes) ; paquets et Fubini (admis) ;
  méthode du programme « calcul formel justifié ensuite » sur Σ_{n∈ℤ} r^{|n|}e^{inθ} = (1 − r²)/(1 − 2r cos θ + r²) ; **Fubini en
  défaut** sans sommabilité (tableau 1 / −1, figure) ; produit de familles sommables (démontré) ; **produit de Cauchy** (figure des
  diagonales, démontré par paquets) ; **exponentielle morphisme** (démontrée par le binôme) ; piège de l’absolue convergence.
- **VII. Méthode** : organigramme (figure) et méthode en 5 points ; « À retenir ».

## Fiche (`fiche_415.txt`, 4 figures réutilisées)
Vocabulaire (formules), séries de référence, termes positifs (5 outils + formule série-intégrale + figure + restes de Riemann),
convergence absolue, séries alternées (formule + figure + méthode du signe non constant), familles positives (formule, paquets +
figure), familles sommables et produit de Cauchy (formule), organigramme, 7 pièges, réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Sommes partielles, restes et divergence grossière | télescopage par Arctan (somme π/2, reste exact ~ 1/N), géométrique complexe (1 + i, séries en cos et sin, figure de la spirale), divergences grossières ((1 − 1/n)ⁿ, cos n par l’absurde), vrai/faux sur u_n², u_n + u_{n+1}, u_{2n} |
| nouveau-2 | Découverte - Séries à termes positifs : équivalents, règle n^α u_n et pièges | quantité conjuguée, DL, termes dominants (géométrique), règle n^α u_n (ln n/n², (ln n)^{−ln n}), piège n^{−1−1/n}, paramètre a^{1/n} − 1 et termes de signe constant négatif |
| nouveau-3 | Découverte - Séries alternées : critère, signe de la somme et majoration du reste | semi-convergence (1/ln n, ln n/n avec décroissance à partir d’un rang), encadrement d’une somme inconnue, nombre de termes garanti (N = 21), signe des restes et encadrement par programme, contre-exemple sans décroissance (figure) |
| nouveau-4 | Découverte - Familles positives : la somme des ζ(n) − 1 par le théorème de Fubini | Fubini positif (Σ(ζ(n) − 1) = 1, figure du tableau), paquets (pairs 3/4, impairs 1/4), sommabilité puis Fubini pour Σ(−1)ⁿ(ζ(n) − 1) = 1/2, de deux façons |
| nouveau-5 | Entraînement - Comparaison série-intégrale : les séries de Bertrand | α ≠ 1 par comparaison, α = 1 par série-intégrale (primitives), carte (α, β) (figure), T_n ~ ln(ln n) (plus de 10^{3000} termes pour dépasser 10), reste R_n ~ 1/ln n |
| nouveau-6 | Entraînement - Développement décimal d’un réel : existence, unicité, périodicité | télescopage des parties entières (figure des zooms), restes géométriques, 0,999… = 1, unicité du développement propre, périodique ⇒ rationnel (7/22), rationnel ⇒ périodique (division posée, tiroirs, programme) |
| nouveau-7 | Entraînement - Règle de d’Alembert : démonstration, cas douteux et paramètre | comparaison géométrique, divergence grossière, cas ℓ = 1, binomial central, n^{100}/1,01ⁿ, Σ aⁿn!/nⁿ avec le cas limite a = e (quotient > 1, figure) |
| nouveau-8 | Entraînement - Terme général de signe non constant : nature selon un paramètre | piège des équivalents, décomposition exacte alterné − positif, carte en α (figure), cas α = 1/2 : S_N = −ln N + C + o(1) (figure) |
| nouveau-9 | Approfondissement - Produit de Cauchy : puissances de 1/(1 − x) et un contre-exemple | carré de la géométrique (figure des diagonales), Σ C(n+p, p)xⁿ par récurrence (Pascal télescopé), Σ n²xⁿ et Σ n²/2ⁿ = 6, produit de Cauchy divergent de Σ(−1)ⁿ/√(n + 1) (inégalité arithmético-géométrique, figure) |
| nouveau-10 | Approfondissement - Réarranger une série semi-convergente : la somme change | S_{2N} = H_{2N} − H_N, réarrangement 2 + / 1 − vers (3/2) ln 2 (figure), bijection, cas p + / q − : ln 2 + (1/2) ln(p/q), somme nulle, invariance par permutation des familles sommables |
| nouveau-11 | Type concours - Le problème de Bâle : ζ(2) = π²/6 par les cotangentes | Moivre et binôme, polynôme P_m, racines et Viète, sin θ < θ < tan θ (figure), encadrement et limite, π²/8 et π²/12 par paquets justifiés |
| nouveau-12 | Type concours - Séries doubles : sommabilité selon un paramètre et ordre de sommation | paquets diagonaux (figures énoncé / corrigé) : sommable ⇔ s > 2, somme ζ(s − 1) − ζ(s) ; 1/(p² + q²)^α ⇔ α > 1 ; famille 1/(q² − p²) : lignes 3/(4p²), colonnes −3/(4q²) (figure des signes), non sommable, Fubini non contredit |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucune méthode ni aucun contexte répétés, aucun exemple du
cours repris (exemples du cours : 1/2ⁿ, (−1)ⁿ, (2n+1)/(n²(n+1)²), ln(1 + 1/n), 0,2727…, n/(2n+1), e^{inθ}, 1/(n2ⁿ), 1/ln n en
comparaison, sin(1/n²), √k, ζ(2) et son reste, 1/√k, e^{−√n}, e^{in}/n^{3/2}, sin(n²)/(n² + cos n), harmonique alternée,
ln(1 + (−1)ⁿ/√n), r^{|n|}, restes de ζ(3), r^{|n|}e^{inθ}, tableau 1 / −1, xᵖy^q, exponentielles). Chaque corrigé : `methode`
(pourquoi cette méthode), étapes détaillées, `resultat`, et `attention` ou `retenir` ; `Solution:` courte.

## Figures (33 emplacements, 28 fichiers, toutes nouvelles, style livre)
- Cours (11) : barre de Zénon, sommes partielles de Σ1/2ⁿ, harmonique contre Σ1/n², série-intégrale (deux panneaux), série alternée,
  équivalents trompeurs, paquets (lignes / colonnes / diagonales), triangle des restes de ζ(3), Fubini en défaut, diagonales du
  produit de Cauchy, organigramme de méthode. Fiche (4, réutilisées).
- Exercices (18 emplacements) : énoncés **sans la réponse** (tableau des 1/kⁿ, grille des paquets I_n) et corrigés **complétés en
  vert** (spirale vers 1 + i, contre-exemple sans décroissance, sommes des colonnes, rectangles et carte de Bertrand, zooms décimaux,
  quotients de d’Alembert, carte en α et sommes partielles, diagonales x^{k+ℓ}, valeurs de c_n, réarrangement, encadrement de 1/θ²,
  paquets I_n comptés, tableau des signes de 1/(q² − p²)) ; l’organigramme du cours est repris dans le corrigé de l’ex. 2.
- Toutes les valeurs dessinées sont calculées dans `figures/figures.py` (et contrôlées par `verif_476.py`).
- `figures_livre.py` : 28/28, **aucun texte sur un trait** ; toutes **≤ 656 px** ; planches regardées en 3 passes (corrections :
  fractions en ligne dans les tableaux, organigramme élargi sans césure, étiquettes déplacées hors des flèches et des pointillés,
  zooms et grilles recomposés, notes raccourcies).

## Contrôles
- `verif_476.py` : **218 contrôles, 0 échec** — sommes exactes (sympy, fractions), natures par limites et équivalents sympy,
  encadrements numériques de sommes partielles et de restes (mpmath : ζ, η, nombres harmoniques), majorations de Taylor-Lagrange
  complexes, inégalités vérifiées sur de grands échantillons (série-intégrale, restes de Riemann et de Bertrand, cotangentes,
  AM-GM des c_n, encadrements de l’ex. 12), identités exactes (H_{2N} − H_N, T_{3N}, sommes partielles de l’ex. 12, Pascal, binôme
  de Moivre pour m ≤ 4, racines de P_m pour m ≤ 12), réarrangement bijectif (3 000 termes), **3 programmes** extraits des
  fichiers, exécutés, sorties comparées (cours, ex. 3, ex. 6), valeurs des figures, forme (12 exercices, types, difficultés,
  titres, méthode et résultat dans chaque question, autant de questions que de corrigés et de solutions, images numérotées et
  déclarées, code ≤ 35 caractères, aucun < ou > nu, aucun `aligned` commençant par « [ », `$$` seuls, hors-programme seulement cité,
  figures ≤ 656 px, 28 figures toutes utilisées).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 477, fiche 415, 12 exercices à créer, 33 emplacements de figures,
  0 image en ligne).
- Mesure à 390 px (script de session, toutes les formules, blocs, tableaux et images, onglet par onglet) : première passe 30
  formules (1 qui défilait, 29 réduites de 71 à 98 %) → **0** après découpage (chaînes en `aligned`, membre de gauche seul,
  phrases au lieu de chaînes en ligne).
- Captures téléphone (390 px) regardées : cours (tranches), fiche, énoncés et corrigés (dont ex. 4 et 11 en entier).

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus. Corrections faites : démonstration des équivalents réécrite sans quotient (u_n = v_n(1 + ε_n)) ;
sortie du programme du cours recalculée (1,64447 / 1,64542) et phrase sur la précision rectifiée ; sorties du programme de l’ex. 3
recalculées (encadrement 0,90149 < S < 0,90160) ; ex. 5 : nombre de termes formulé de façon rigoureuse (« plus de 10^{3000} ») ;
mot « immédiat » supprimé ; numérotation des figures de l’ex. 3 corrigée ; ex. 8 : calcul de v_n et des sommes partielles
réécrit étape par étape. Vérifié : aucune notation sans définition (S_N, R_N, ζ, H_n, γ, ℓ¹(I), u⁺, u⁻, I_n, P_m, x_r, θ_r, Σ_m,
T_n, a_n, v_n, c_n, d_n, D_n, r_n…), aucun « on voit facilement », chaque démonstration annonce son idée, chaque théorème dit à
quoi il sert, chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 477 et fiche 415 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois seulement cités : chapitres 2 (télescopage), 4 (dérivée de t ↦ e^{tz}), 5 (limite monotone, Σ1/k² majorée, H_n → +∞),
  10 (somme des cotangentes), 11 (H_n = ln n + γ + o(1), somme ln 2), 15 (Taylor-Lagrange complexe, série exponentielle réelle).
- Le badge des exercices « Type concours » affiche « Approfondissement » dans l’aperçu (calculé d’après la difficulté, comme aux
  chapitres précédents) : sans effet sur le contenu.
- Verrous : je n’ai pris que des emplacements libres (`lualatex_k` par `figures_livre.py`, `chrome_k` par les outils et par mon
  script de mesure, numéro ≥ 3), tous libérés ; aucun verrou d’un autre agent touché ; dossiers 470, 471, 475 et 477 jamais ouverts.

## Remarques pour les chapitres suivants
- Un heredoc Bash altère les antislashs (`\\node` devient un saut de ligne) : écrire les scripts de remplacement avec l’outil Write.
- Dans les tableaux TikZ à cases étroites, les fractions `\frac` deviennent minuscules : écrire `1/8` en ligne.
- `execute at begin node={\hyphenpenalty=10000}` (avec accolades) évite les césures dans les boîtes d’un organigramme.
- Dans un graphique où la suite change de signe, `axis lines=left` évite que les graduations de l’axe des abscisses croisent la courbe.

## Reprise des schémas — 17/11 18 h 46
1 schéma au cours (III) : sommes partielles de la série des |u_n| (croissantes) et de la série des u_n (oscillantes). Vérificateur verif_476 périmé (« nouveau-3 »)
