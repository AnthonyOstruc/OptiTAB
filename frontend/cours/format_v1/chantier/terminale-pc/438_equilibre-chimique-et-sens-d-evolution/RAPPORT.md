# Rapport : notion 438, Équilibre chimique et sens d'évolution (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high, chapitre délicat relu avec soin). `verif_438.py` : 180
contrôles justes (calculs, équations du second degré résolues par sympy, programmes exécutés, largeur
des formules). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert
Taux d'avancement final, caractère non total (mise en évidence par ajout de réactif), équilibre dynamique,
Qr (solvant et solides exclus), K(T) indépendante de l'état initial (mesures conductimétriques), critère
d'évolution, composition d'équilibre (second degré, dichotomie Python). Les piles (transfert d'électrons)
sont traitées en 439, la force des acides en 440.

## Exercices (12)
Découverte : totale ou non ; écrire Qr ; prévoir le sens (FeSCN²⁺). Entraînement : ajout de réactif ;
τ change, K reste ; équilibre dynamique (I3⁻, marquage) ; estérification (K = 4, excès d'alcool).
Problème : K par spectrophotométrie ; deux sens pour Fe³⁺/Ag ; dichotomie Python. Type bac :
mutarotation du glucose ; extraction du diiode (une ou deux extractions).

## Figures : 6. Pièges : `\lt` est propre à MathJax (dans une figure LaTeX, écrire `<`) ; les fractions
à long dénominateur débordent au téléphone : calculer numérateur et dénominateur à part.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours réécrit (15,0 k au lieu de 9,4 k) : exemple résolu avec tableau d'avancement, remarque sur le
  marquage isotopique, attention sur l'écriture de Qr, constante de la réaction inverse K' = 1/K
  (démonstration + exemple 5,9 × 10^4), exemple de transformation totale (K ≈ 1,7 × 10^9), méthode
  complète + exemple résolu acide benzoïque (x ≈ 7,6 × 10^-4, pH 3,12, τ 0,076), exemple résolu d'évolution
  dans le sens inverse, propriété « perturber un équilibre ».
- Exercices : chaque question = méthode + étape(s) + résultat ; 82 étapes, 12 « attention », 12 « à retenir » ;
  corrigé moyen 3 091 caractères (1 725 avant). Questions ajoutées : 5887 (Q4 concentrations, Q5 dilution
  Qr = 2K), 5888 (Q5 nouvel équilibre, 140x² − 1,63x + 3,15 × 10^-4 = 0, [FeSCN²+] ≈ 5,1 × 10^-4).
- 5 figures nouvelles : c_barres et c_qr_temps (cours), ex3_axe_cor, ex9_axe_cor, ex12_ampoule_cor ;
  5 figures dans les corrigés. Piège : \ce{Cl-} en mode texte dans TikZ donne un double tiret → macro \cm.
- Tableau d'avancement : 3 colonnes maximum sur téléphone (4 colonnes débordent).
- verif_438 : 243 contrôles justes ; controle_pedagogie conforme ; controle_apercu : aucun problème.
