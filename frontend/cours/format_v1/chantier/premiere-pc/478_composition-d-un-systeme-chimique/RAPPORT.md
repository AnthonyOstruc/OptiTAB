# Rapport : notion 478, Composition d'un système chimique (Première, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_478.py` : 432 contrôles justes (masses molaires,
quantités de matière, nombres d'entités, volume molaire, concentrations, dissolution, dilution, mélanges ;
programme du cours exécuté et sortie comparée ; programme à compléter exécuté). verifier_notion : OK ;
controle_apercu : aucun problème ; captures regardées. Formules en ligne coupées par `outils/coupe_en_ligne.py`.

## Programme couvert (BO 2019, Première, « Suivi de l'évolution d'un système, siège d'une transformation »)
Quantité de matière, constante d'Avogadro ; masse molaire ; volume molaire d'un gaz ; concentration en quantité
de matière et en masse ; dilution ; composition d'un mélange ; capacité numérique (masse molaire en Python).

## Exercices (12)
Découverte : masses molaires ; atomes d'un morceau de sucre ; ballon d'hélium. Entraînement : éthanol ;
dissolution ; dilution ; air d'une salle. Problème : masse molaire en Python ; gaz d'un comprimé effervescent ;
sérum physiologique. Type bac : caféine des boissons ; bouteille de butane.

## Figures : 6
c_relations (cours + fiche), c_dilution (cours + ex. 6), ex5_dissolution, ex9_gaz, ex11_cor, ex12_cor.

## Refonte du 2026-11-12 (profondeur pédagogique, avant activation)
- Cours 480 réécrit (14,5 k car.) : méthode nombre d’entités ↔ quantité de matière, goutte d’eau, origine de N_A, méthode de calcul d’une masse molaire, solide hydraté, liquide mesuré en volume, pourquoi le même volume molaire, mesure d’un gaz par déplacement d’eau (figure ex9_gaz reprise), passage t ↔ c, concentration d’un ion, méthode de dissolution (nouvelle figure c_dissolution), exemple résolu de dilution, alliage, air, méthode « décrire la composition d’un système ».
- 12 exercices réécrits : chaque question = méthode + étapes + résultat ; 13 « Erreur fréquente », 12 « À retenir » ; 6137 restructuré (une section par question) ; une question ajoutée à 11 exercices.
- Contrôles : verif_478.py 988 contrôles justes ; controle_pedagogie conforme (corrigé moyen 3 026 car., 155 étapes) ; verifier_notion + captures sans problème.
