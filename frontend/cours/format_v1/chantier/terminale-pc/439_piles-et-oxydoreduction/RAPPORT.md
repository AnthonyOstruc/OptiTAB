# Rapport : notion 439, Piles et oxydoréduction (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_439.py` : 214 contrôles justes, dont 76 équations
(\ce) vérifiées en éléments et en charges, toutes les capacités et durées recalculées, programmes exécutés,
largeur des formules. verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert
Oxydants et réducteurs usuels (O2, Cl2, eau de Javel, H2, acide ascorbique, métaux), métaux du bloc s ;
transfert spontané par contact et par circuit extérieur (lien avec Qr et K) ; pile, demi-piles, pont salin,
tension à vide, polarité, réactions aux électrodes ; usure ; capacité Q = n(e⁻)max F (avec programme Python).

## Exercices (12)
Découverte : demi-équations ; arbre de Diane ; polarité (Ni/Ag). Entraînement : pont salin ; oxydants et
réducteurs du quotidien (Javel, vitamine C) ; pile Daniell (zinc limitant) ; sodium et eau. Problème : pile
de montre ; zinc-air avec Python ; pile de concentration. Type bac : stimulateur cardiaque (Li/I2) ; voiture à hydrogène.

## Figures : 6 (fonction `pile` réutilisable). Piège : ne jamais insérer de LaTeX par un script Python
avec des chaînes non brutes (`\f`, `\a`, `\t` deviennent des caractères de contrôle) : utiliser Edit.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours réécrit (14,9 k au lieu de 9,7 k) : exemple résolu pas à pas de la demi-équation de l'ion
  dichromate (+ équation avec Fe²⁺), attention sur l'écriture des équations, schéma de la couche de
  valence du sodium, critère d'évolution appliqué au contact Zn/Cu, schéma du rôle du pont salin,
  exemple résolu pile cuivre-argent (polarité, électrodes, porteurs de charge), exemple résolu de
  capacité avec coefficient 2 (pile nickel-argent, 4,8 × 10² C), appel de la fonction Python.
- Exercices : chaque question = méthode + étape(s) + résultat ; 89 étapes, 21 « attention »,
  13 « à retenir », corrigé moyen 3 003 caractères (1 579 avant) ; vérifications en A·h ajoutées.
- 5 figures nouvelles : c_valence, c_pont (cours), ex2_contact_cor, ex10_concentration_cor,
  ex12_pac_cor ; 6 figures dans les corrigés (ex6_pile_cor réutilisée pour le pont salin).
- verif_439 : 273 contrôles justes (82 équations équilibrées) ; controle_apercu : aucun problème.
