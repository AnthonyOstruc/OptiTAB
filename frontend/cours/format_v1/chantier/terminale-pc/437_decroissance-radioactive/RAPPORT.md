# Rapport : notion 437, Décroissance radioactive (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_437.py` : 259 contrôles justes (conservation de A
et Z dans chaque équation nucléaire du texte, numéros atomiques, loi de décroissance résolue par sympy,
tous les calculs, programme de simulation exécuté, largeur des formules). verifier_notion : OK ;
controle_apercu : aucun problème ; captures téléphone regardées.

## Programme couvert
Diagramme (N,Z), isotopes radioactifs, α/β−/β+/γ, lois de conservation ; dN = −λN dt, N = N0 e^(−λt),
activité (Bq), t1/2 = ln2/λ (démonstration) ; exploitation de courbes ; simulation Python du hasard ;
datation (carbone 14, uranium-plomb) ; applications médicales (Tc 99m, F 18, I 131) ; radioprotection.

## Exercices (12)
Découverte : diagramme (N,Z) ; équations ; courbe du sodium 24. Entraînement : établir la loi (P 32) ;
iode 131 ; datation d'un foyer (C 14) ; radon. Problème : simulation Python ; TEP (F 18) ; radioprotection
(distance, plomb, décroissance). Type bac : zircon de Jack Hills (U-Pb) ; générateur au plutonium de Curiosity.

## Figures : 10 (13 emplacements). Piège : texte sur fond foncé refusé par le détecteur → fonds clairs.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Corrigés réécrits question par question : méthode, étapes détaillées, résultat, erreurs fréquentes
  (85 étapes, 20 « attention », 12 « à retenir » ; corrigé moyen 3 058 caractères au lieu de 1 971).
- Cinquièmes questions ajoutées (C 11 en β+, P 32 en S 32, encadrement et second échantillon C 14,
  dangers du radon inhalé, contamination, hypothèses de la datation U-Pb…).
- Cours enrichi (14,4 k) : exemples α/β+ (Po 210, Na 22), exemple résolu cobalt 60 (A ≈ 4,2 × 10^7 Bq),
  exemple résolu « droite ln A » (manganèse 56, t1/2 ≈ 2,6 h), datation précise (1,13 × 10^4 ans).
- 5 figures nouvelles : c_lnA (cours), ex1_nz_cor, ex9_tep_cor (couronne TEP), ex11_cor (abaque
  Pb/U), ex12_cor (puissance de Curiosity) ; 7 figures dans les corrigés.
- verif_437 : 324 contrôles justes ; controle_pedagogie conforme ; controle_apercu : aucun problème.
