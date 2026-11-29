# Rapport : notion 435, Cinétique chimique (Terminale, physique-chimie)

## État
Prêt — rédigé entièrement par le coordinateur (consigne du propriétaire du 2026-11-11 : plus d'agents),
effort high. `verif_435.py` : 176 contrôles, « TOUT EST JUSTE ». `verifier_notion.py --navigateur` : OK.
`controle_apercu` : aucun problème (téléphone + ordinateur).

## Programme couvert (BO 2019, « Suivi temporel et modélisation macroscopique »)
- Transformations lentes et rapides ; justification du choix d'un capteur (spectrophotomètre,
  conductimètre, pression, pH-mètre) ; trempe pour les titrages de prélèvements.
- Facteurs cinétiques (température, concentration, surface) ; catalyse homogène, hétérogène,
  enzymatique ; identification d'un catalyseur à partir de données.
- Vitesses volumiques de disparition et d'apparition (tangente), lien avec les nombres
  stœchiométriques (démonstration) ; temps de demi-réaction.
- Loi de vitesse d'ordre 1 : définition, $[R] = [R]_0 e^{-kt}$ et $t_{1/2} = \ln 2 / k$ (démonstration),
  trois critères de reconnaissance.
- Capacité numérique : programme Python (vitesses par taux de variation centrés, test de $v/[R]$),
  exécuté et vérifié.
- Renvoyé à la notion 436 « Mécanismes réactionnels » : modélisation microscopique (chocs, actes
  élémentaires).

## Exercices (12, tous `nouveau-N`, inspirés du livre mais réécrits, données recalculées)
Découverte : lentes/rapides et trempe ; lire un t1/2 (diiode) ; facteurs cinétiques et catalyseur.
Entraînement : vitesses par tangentes ; suivi spectrophotométrique (réactif limitant, t1/2, v à 0,
stœchiométrie) ; choisir un capteur ; titrages de prélèvements (test d'ordre 1 par quotients).
Problème : caféine (ln C affine, demi-vie, documents) ; Python cristal violet (polyfit) ; catalase / Fe³⁺.
Type bac : lentilles de contact (2ⁿ, initiative) ; chlorure de tertiobutyle (Kohlrausch, Python, température).

## Figures (20, `figures/figures.py`, données de `figures/cinetique_435.py`)
6 dans le cours, 3 dans la fiche, 14 emplacements d'exercices (énoncés et corrigés en vert).
Détecteur de chevauchement : 0 erreur. Toutes regardées à taille réelle.

## Pièges rencontrés (pour la suite)
- Lignes de formule trop longues : le vérificateur ne les voit pas (rétrécies ou coupées au téléphone).
  Script d'estimation dans le scratchpad (`435_largeur.py`) : couper toute ligne > ~30 caractères
  visibles, sortir les « donc v = … » des `aligned` en texte courant, équations chimiques longues en
  deux lignes (`&\ce{…} \\ &\quad \ce{-> …}`).
- Sorties console Python : ≤ 36 caractères par ligne aussi (afficher ligne par ligne).
- Graduations otWeb : `yticklabel style={anchor=east,yshift=0pt}` dans `axe()`.

## Complément du 2026-11-12
- 27 questions complétées (méthodes, étapes, un résultat manquant en 5856) et 8 « Erreur fréquente » ajoutées : controle_pedagogie conforme (82 étapes, 13 attention, corrigé moyen 3 480 car.) ; verif_435 juste ; affichage vérifié.
