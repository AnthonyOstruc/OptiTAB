# Rapport : notion 458, Mesures et incertitudes (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_458.py` : 405 contrôles justes (moyennes, écarts-types,
incertitudes de type A et B, écritures arrondies, incertitudes composées, écarts normalisés, régression de la
loi d'Ohm ; deux simulations de Monte-Carlo exécutées avec graine fixée et sorties comparées). verifier_notion :
OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Mesure et incertitudes », Terminale)
Variabilité, histogramme, moyenne et écart-type ; incertitude-type de type A (s/√n) et de type B ; écriture d'un
résultat ; incertitude-type composée (relations fournies, simulation de Monte-Carlo en Python) ; comparaison à
une valeur de référence par l'écart normalisé z.

## Exercices (12)
Découverte : période d'un pendule ; une seule mesure (type B) ; bien écrire un résultat. Entraînement :
compatible ou non ; identifier un métal ; cinquante chronométrages ; mesurer une petite différence. Problème :
Monte-Carlo en Python ; loi d'Ohm ; g avec un pendule. Type bac : contrôle qualité d'une solution ; vitesse du son.

## Figures : 9
c_histogramme (cours + ex. 6), c_compat (cours + fiche), ex4_cor, ex7_cor, ex8_cor, ex9_ohm, ex10_cor,
ex11_cor, ex12_dispositif.

## Refonte du 2026-11-12 (profondeur pédagogique)
- Cours 459 réécrit (14,4 k car.) : erreurs aléatoires et systématiques, méthode d’exploitation d’une série, exemple chiffré de cinq mesures (type A), tableur et Python, méthode de choix du type d’évaluation, burette (deux lectures), source dominante (chronomètre / temps de réaction), écriture à un ou deux chiffres, comparaison de précisions, méthode d’incertitude composée, somme et grandeur au carré, nouvelle figure c_monte (distribution simulée), intérêt de la simulation, méthode de conclusion sur la compatibilité, résultat non compatible, comparaison de deux mesures, lecture d’intervalle, amélioration d’une mesure.
- 12 exercices réécrits : chaque question = méthode + étapes + résultat ; 12 « Erreur fréquente », 12 « À retenir » ; 6126 et 6127 restructurés (une section par question) ; tableau de 6133 en 2 colonnes ; une question ajoutée à 6125 à 6129, 6131, 6136.
- Contrôles : verif_458.py 994 contrôles justes ; controle_pedagogie conforme (corrigé moyen 3 104 car., 152 étapes, 5 figures en corrigé, cours 3 figures) ; verifier_notion + captures sans problème.
