# Rapport : notion 445, Deuxième loi de Newton (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_445.py` : 363 contrôles justes (projections et
accélérations, forces déduites du mouvement, vitesse limite exacte et par la méthode d'Euler du programme
exécuté, quantités de mouvement, largeur des formules centrées et en ligne ; sin, cos, log comptés sur trois
lettres). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Relier les actions appliquées à un système à son mouvement »)
Centre de masse (justification qualitative) ; référentiel galiléen (discussion qualitative) ; deuxième loi de
Newton ; équilibre ; usage dans les deux sens : forces connues → accélération, mouvement connu → somme des forces.

## Exercices (12)
Découverte : centre de masse ; galiléen ou non ; curling. Entraînement : ascenseur ; skieur sur la pente ;
du mouvement aux forces (voiture) ; décollage d'Ariane 5. Problème : chute avec frottements en Python
(Euler, vitesse limite) ; virage sans déraper ; deux patineurs. Type bac : saut de Baumgartner ; téléski.

## Figures : 12
Fonctions `vecteur` (étiquette au bout, décalée perpendiculairement) et `pente` (plan incliné, solide, forces).
Piège rencontré : un script passé par heredoc a converti des antislashs en caractères de contrôle ; corrigé en
recollant un fichier écrit avec l'outil d'écriture (règle : jamais de LaTeX dans un heredoc).

## 2026-11-11 — refonte « profondeur pédagogique »
- Cours 446 réécrit (14,8 k caractères, 14 méthodes/exemples) : centre de masse (méthode, haltère, saut en hauteur), référentiels (sac, train, manège), forces usuelles, loi + lien avec la première, ordres de grandeur, erreurs fréquentes, exemples résolus (caisse poussée, skieur, ascenseur, virage, caisse immobile sur une rampe, chute avec frottements par Euler), méthode de contrôle d’un résultat.
- Exercices 5969–5980 réécrits : chaque question = méthode + étape(s) + résultat (+ erreur fréquente) ; 12 questions ajoutées (une par exercice) ; 96 étapes, 24 « attention », 12 « à retenir ».
- Figures nouvelles : c_caisse_pente (cours, image 5), ex8_vt_cor (courbe d’Euler, 5976), ex11_vt_cor (vitesse de Baumgartner comparée à la chute libre, 5979) ; ex4_ascenseur et ex9_virage réutilisées dans le cours (images 3 et 4).
- Correction : accélération de la fusée à mi-masse 23,5 m·s⁻² (et non 23).
- Formules longues coupées sur plusieurs lignes pour le téléphone.
- Contrôles : verif_445 927 contrôles (programme exécuté, chaque question complète), controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.

## 2026-11-12 — correctif de mise en page
- Encadré « À retenir » replacé à la fin des corrigés auxquels une question avait été ajoutée (outils/retenir_a_la_fin.py) ; contrôles relancés, conformes.
