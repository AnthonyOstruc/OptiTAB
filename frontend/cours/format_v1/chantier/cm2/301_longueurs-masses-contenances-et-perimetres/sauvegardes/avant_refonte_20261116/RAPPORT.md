# CM2 — 301 Longueurs, masses, contenances et périmètres

## Refonte du 10 novembre 2026

État : **prêt**. Intervention limitée au dossier 301. Aucune écriture en base, aucune commande Django, aucun import ou git. Sources exportées et sauvegarde `sauvegardes/301_source_initiale/source_en_ligne/` préservées octet pour octet. Une seule conversion initiale ; son encadré objectifs mal fermé a été remplacé avec la rédaction complète.

- Cours 302 et fiche 240 entièrement réécrits comme un manuel : situation concrète, grandeurs et références plausibles, instruments, toutes les unités de mm à km, mg à kg et tonne, mL à hL, relations et conversions expliquées, comparaison, lecture de règle décalée, calcul de mesures et sens du contour. Rectangle, carré et L expliqués par leurs côtés. Aucun tableau utilisé pour convertir, aucune formule du cercle, aucune mémorisation de formule de périmètre exigée. Justification du périmètre CM2 dans `COUVERTURE.md`.
- **10 exercices distincts, 31 questions** : trois découvertes, trois entraînements, trois problèmes et une synthèse. Identifiants conservés : 4053, 4054, 4058, 4060, 4063, 4064, 4069, 4070, 4071, 4073. Onze variantes retirées avec raisons dans `exercices_retires.txt` ; aucun nouvel identifiant. Méthode, étapes, résultat pour chaque question ; erreur fréquente et solution courte pour chaque exercice. Problèmes de ruban, tare et limite de charge, réserve et verres, clôture avec ouverture, rouleaux et budget.
- **17 figures originales à 17 emplacements** : deux anciennes images remplacées, quinze emplacements ajoutés, aucune ancienne image conservée. Règles millimétrées, rectangle et L cohérents, triangle 4–5–6, récipient gradué, ruban partagé proportionnellement, bouteilles, caisse pleine/vide et chariot, jardin avec portail réellement proportionné. Énoncés sans réponse ; correction verte. Toutes les figures sont vues et relues par l'orchestrateur. Compilation initiale 17/17, puis cinq finitions ciblées 5/5, aucun chevauchement ni tolérance. Après revue, les cadres textuels des caisses ont été remplacés par des dessins concrets et « trait intérieur » éloigné du bord gauche.
- `verif_301.py` : **296 contrôles exacts réussis**, calculs rationnels et SymPy : conversions de chaque famille, intermédiaires, comparaisons, périmètres, longueur de chaque côté et fermeture des L, triangle, proportion du portail et des morceaux de ruban, graduations, masse et dessins des caisses, identifiants, accompagnement des 31 questions, préservation des sources. Journal : `301_calculs.log`.
- `verifier_notion.py --navigateur` : **OK, zéro problème**, après les dernières finitions (`301_verification.log`). Les 64 vues sont vérifiées en téléphone 390 px et ordinateur 1280 px : cours, fiche et dix exercices sur les trois onglets.
- Captures finales et lecture : **deux passes groupées terminées**. Première passe : cours entier, fiche, les dix énoncés et les dix corrigés vus ; figures et formules lisibles. Finition typographique : nombres et unités liés par des espaces insécables pour éviter les unités seules sur une nouvelle ligne. Seconde passe : **52 PNG** dans `captures_finales/`, avec en-tête d'aperçu statique ; 64 vues contrôlées, **aucun problème détecté** (`301_captures.log`). Cours entier, fiche et vues retouchées représentatives relus après renouvellement ; fiche 390 × 1 278 px, moins de deux écrans. Accord final de relecture reçu de l'orchestrateur sur textes, couverture, figures et rendu.

Remarque du moteur : le badge de l'aperçu indique « Entraînement » sur des exercices dont le titre est correctement « Problème » ou « Synthèse ». Aucun fichier partagé ou moteur modifié.

Publication réservée à l'orchestrateur, avec sauvegarde, simulation et retrait des onze variantes. Aucune publication effectuée par cet agent.


### Publication vérifiée — 301

Mis en ligne et relu le 2026-11-10 à 09 h 46 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 17 figures distinctes à 17 emplacements. **120 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `301_integrale_avant_publication_20261110-094226.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `301_simulation.log`, `301_publication.log`, `301_retrait.log`, `301_relecture_publication.log` et JSON de preuve.
