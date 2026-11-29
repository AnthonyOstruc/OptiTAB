# Rapport : notion 456, Photons et effet photoélectrique (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_456.py` : 442 contrôles justes (énergies de photons,
flux, seuils du zinc et du césium, énergies cinétiques et vitesses, constante de Planck par régression,
rendements, DEL, niveaux de l'hydrogène ; programme du cours exécuté et sortie comparée ; programme à compléter
exécuté, y compris la variante zinc). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Décrire la lumière par un flux de photons »)
Photon (énergie, vitesse, masse), flux de photons ; effet photoélectrique, caractéristiques, importance
historique, interprétation particulaire, travail d'extraction, bilan Ec,max = hν − Wext ; absorption et
émission, applications (cellules photovoltaïques, capteurs, DEL, spectroscopies) ; rendement d'une cellule.

## Exercices (12)
Découverte : énergie d'un photon ; photons par seconde ; de l'énergie à la couleur. Entraînement : expérience
de Hertz ; vitesse des électrons ; mesurer h ; rendement d'un panneau. Problème : seuil en Python ; ce que
l'onde ne savait pas expliquer ; des photons au courant. Type bac : DEL ; hydrogène et césium.

## Figures : 9
c_photoelec (cours + fiche), c_ec_nu, ex4_hertz, ex6_cor, ex7_cor, ex8_cor, ex9_cor, ex11_cor, ex12_niveaux.

## Refonte du 2026-11-12 (profondeur pédagogique)
- Cours 457 réécrit (14,4 k car.) : méthode de calcul de l’énergie d’un photon, lumière du Soleil en photons, dualité onde-particule, prévisions du modèle ondulatoire, bilan d’Einstein en étapes, lecture de la droite Ec(ν), tableau de travaux d’extraction (3 colonnes), exemple résolu vitesse d’un électron, nouvelle partie III « La cellule photoélectrique » (nouvelle figure c_cellule, méthode, comptage d’électrons), absorption/émission (nouvelle figure c_absem), méthode du rendement, limites du rendement photovoltaïque.
- 12 exercices réécrits : chaque question = méthode + étapes + résultat ; 12 « Erreur fréquente », 12 « À retenir » ; tableaux de 6106 et 6111 remis en 2 colonnes (téléphone) ; une question ajoutée à 6101 à 6106, 6109, 6111, 6112. Seuils calculés avec h·c non arrondi (654 nm) pour rester cohérents avec le cours.
- Contrôles : verif_456.py 1 017 contrôles justes ; controle_pedagogie conforme (corrigé moyen 3 073 car., 120 étapes, 5 figures en corrigé, cours 4 figures) ; verifier_notion + captures sans problème.
