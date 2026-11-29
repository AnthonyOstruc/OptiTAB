# Rapport : notion 443, Stratégies de synthèse organique (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_443.py` : 319 contrôles justes (équations équilibrées,
quantités et réactifs limitants, rendements, équilibres d'estérification résolus, économies d'atomes,
rendements globaux, programmes exécutés dont celui à compléter, formules centrées et en ligne, tiret final
mhchem). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées (une incohérence
d'arrondi corrigée dans l'exercice 10, équations des listes passées en deux morceaux).

## Programme couvert (BO 2019, partie 4 « Optimisation » et « Stratégie multi-étapes »)
Facteurs de vitesse dans un protocole (reflux, catalyseur, concentration) ; rendement augmenté par excès de
réactif ou élimination d'un produit (Qr < K, Dean-Stark) ; substitution, addition, élimination, acide-base,
oxydoréduction ; modification de groupe, de chaîne, polymérisation ; séquence à partir d'une banque de
réactions ; protection / déprotection (dipeptide) ; synthèses écoresponsables (économie d'atomes, énergie,
solvants, sous-produits, nombre d'étapes).

## Exercices (12)
Découverte : catégories de réactions ; montage à reflux ; rendement (arôme de banane). Entraînement :
estérification (K = 4, excès, Dean-Stark) ; protocole de l'aspirine ; groupe ou chaîne ; économie d'atomes.
Problème : rendement multi-étapes en Python ; dipeptide Gly-Ala ; synthèse du paracétamol. Type bac :
ibuprofène Boots/BHC ; séquence à partir d'une banque de réactions.

## Figures : 8
Montage à reflux (repris du livre), schémas en boîtes (fonction `chaine` : chaque boîte placée SOUS la
précédente, écart fixe ; \hyphenpenalty=10000 contre les coupures de mots), réactions chemfig empilées.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours enrichi (14,1 k au lieu de 8,0 k) : exemples résolus (leviers cinétiques d'un protocole, calcul
  d'un rendement, choix du réactif en excès, classement d'une réaction, séquence éthène → éthanoate
  d'éthyle, coût d'une protection, économie d'atomes de deux voies), démonstration de l'effet d'un excès
  par Qr, Dean-Stark, rappel séparation / purification / identification, enzymes ; schéma c_etapes
  (rendement global selon le nombre d'étapes).
- Exercices : chaque question = méthode + étape(s) + résultat (6 étapes avant, 90 environ après) ;
  questions ajoutées (pierre ponce, masse à 90 %, polymérisation et EA, rendement par étape pour 10 étapes,
  masse de réactifs par voie, CCM de l'aspirine, déchets évités par an) ; schéma ex8_rendement_cor.
- verif_443 : 512 contrôles justes (demi-équations acceptées par le vérificateur) ; aperçu : aucun problème.

## 2026-11-12 — correctif de mise en page
- Encadré « À retenir » replacé à la fin des corrigés auxquels une question avait été ajoutée (outils/retenir_a_la_fin.py) ; contrôles relancés, conformes.
