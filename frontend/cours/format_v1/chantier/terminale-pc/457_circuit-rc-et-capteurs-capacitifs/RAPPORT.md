# Rapport : notion 457, Circuit RC et capteurs capacitifs (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_457.py` : 408 contrôles justes (charges, temps
caractéristiques, charge et décharge, défibrillateur, bouton tactile, jauge de niveau, accéléromètre, flash ;
programme du cours exécuté et sortie comparée ; programme à compléter exécuté, ainsi que sa variante « charge »).
verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Dynamique d'un système électrique »)
Intensité d'un courant en régime variable i = dq/dt ; condensateur, q = Cu, ordres de grandeur, i = C du/dt ;
circuit RC série : équations différentielles de charge et de décharge, solutions, temps caractéristique τ = RC
(63 %, tangente, 5τ) ; méthode d'Euler en Python ; capteurs capacitifs (tactile, accéléromètre, niveau).

## Exercices (12)
Découverte : charge et tension ; temps caractéristique ; établir l'équation. Entraînement : courbe de charge ;
décharge ; défibrillateur ; bouton tactile. Problème : décharge en Python ; intensité pendant la décharge ;
jauge capacitive. Type bac : accéléromètre d'un téléphone ; flash d'un appareil photo.

## Figures : 11
c_condensateur, c_charge (cours + fiche), ex3_circuit, ex4_courbe, ex4_cor, ex7_cor, ex8_cor, ex9_cor,
ex10_jauge, ex11_accelero, ex12_cor.

## Refonte du 2026-11-12 (profondeur pédagogique)
- Cours 458 réécrit (14,4 k car.) : comptage de charges, lecture d’une intensité sur q(t), sens du courant et des électrons, accumulation de charges, condensateur plan chiffré, analogie hydraulique, i = C du/dt chiffré, schéma du circuit (ex3_circuit repris), résolution de l’équation différentielle en étapes, décharge chiffrée, méthodes de lecture de τ, τ à partir d’un seul point, intensité pendant la charge (nouvelle figure c_intensite), influence de R et C, analogie avec le refroidissement, méthode des capteurs capacitifs, écran tactile, microphone, capteur d’humidité, étalonnage.
- 12 exercices réécrits : chaque question = méthode + étapes + résultat ; 12 « Erreur fréquente », 12 « À retenir » ; une question ajoutée à 11 exercices.
- Contrôles : verif_457.py 1 078 contrôles justes ; controle_pedagogie conforme (corrigé moyen 3 032 car., 139 étapes, 5 figures en corrigé, cours 4 figures) ; verifier_notion + captures sans problème.
