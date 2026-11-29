# Rapport : notion 448, Écoulement des fluides (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_448.py` : 380 contrôles justes (poussée, débits,
Bernoulli, Torricelli, Venturi, Pitot, montgolfière ; programme à compléter exécuté et comparé à la durée
exacte de vidange). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.
Outils nouveaux (scratchpad, à réutiliser) : `decoupe_formules.py` (découpe automatique des formules trop
larges en lignes alignées, à partir de la liste du vérificateur) et `nettoie_ponctuation.py` (supprime la
ponctuation orpheline après une formule centrée).

## Programme couvert (BO 2019, « Modéliser l'écoulement d'un fluide »)
Poussée d'Archimède (origine qualitative, expression vectorielle, dispositif expérimental : couronne,
ballon-sonde) ; régime permanent, débit volumique et sa conservation ; relation de Bernoulli fournie ; effet
Venturi ; dispositif pour tester la relation de Bernoulli (cours, exercice 9).

## Exercices (12)
Découverte : origine de la poussée ; couronne de Hiéron ; tuyau d'arrosage. Entraînement : effet Venturi ;
tonneau percé (Torricelli) ; ballon-sonde ; artère rétrécie. Problème : vidange en Python ; débitmètre de
Venturi ; château d'eau. Type bac : tube de Pitot ; montgolfière.

## Figures : 8

## 2026-11-11 — refonte « profondeur pédagogique »
- Cours 449 réécrit (14,0 k caractères, 12 méthodes/exemples) : poussée établie sur un cube, erreurs fréquentes, flotter ou couler, iceberg (nouvelle figure c_flottaison), rocher et poids apparent, paquebot, débit (origine de S v, débit massique), ligne de courant, seringue, méthode Bernoulli, eau dans un immeuble, limites de validité, Venturi chiffré, applications, portance, Torricelli démontrée (figure ex5_tonneau dans le cours), test expérimental, pertes de charge.
- Exercices 6005–6016 réécrits : chaque question = méthode + étape(s) + résultat ; questions ajoutées (6007 en a désormais 5) ; 108 étapes, 18 « attention », 12 « à retenir ».
- Figures nouvelles de corrigé : ex2_cor, ex6_cor, ex8_cor (+ c_archimede et ex4_cor réutilisées) : 7 figures dans les corrigés.
- Contrôles : verif_448 900 contrôles environ, controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.
