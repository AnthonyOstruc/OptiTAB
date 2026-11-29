# Audit de la physique-chimie de Seconde (27/11/2026)

Demande du propriétaire : vérifier que les exercices sont complets et du niveau attendu en France, que les énoncés et
les corrigés ont tous les schémas nécessaires, que les cours ne sont pas trop longs et contiennent les schémas utiles,
et que tout le programme est couvert.

## 1. Sources

- **Programme officiel** : BO spécial n° 1 du 22 janvier 2019 (arrêté du 17/01/2019), annexe lue en entier
  (cache.media.education.gouv.fr, spe634_annexe_1062989.pdf). **Il n’a pas changé pour la rentrée 2026** (seul le
  programme de mathématiques de Seconde change, BO n° 14 du 2/04/2026). Quatre parties : Mesure et incertitudes ;
  Constitution et transformations de la matière ; Mouvement et interactions ; Ondes et signaux.
- **Niveau réel des évaluations** : devoirs surveillés de Seconde publiés par des enseignants (DS d’une heure sur
  20 points : situation concrète, données, 3 à 7 questions de calcul justifié ; composition corrigée) et cahier de
  vacances « Seconde vers Première spécialité » d’un lycée de l’académie de Versailles.
- **Mesure et incertitudes** : ressources académiques (Strasbourg, Nice) : en Seconde, sensibilisation (histogramme,
  moyenne, écart-type, incertitude-type par approche statistique, chiffres significatifs, comparaison qualitative).
- Il n’existe **pas d’examen national** de physique-chimie en Seconde (l’épreuve anticipée de juin 2027 ne concerne que
  les mathématiques) : le « niveau examen » est celui des DS de Seconde et des attendus de la spécialité de Première.

Outils : scratchpad exp/audit_pc2nde.py (structure, schémas, longueurs) et exp/couverture_pc2nde.py (capacités du BO).

## 2. Constats

### Exercices : complets
- 17 chapitres × 12 exercices = **204 exercices, 1 021 questions** ; 3 Découverte, 4 Entraînement, 3 Problème,
  2 Type examen par chapitre.
- **100 % des questions** ont méthode, étapes, résultat et erreur fréquente ; un « À retenir » par exercice ; aucune
  question à moins de quatre questions par exercice.
- **Niveau** : conforme à la Seconde ; aucune notion de Première (pas d’avancement, de masse molaire, de relation de
  conjugaison, de loi de Wien, de réflexion totale, de formule logarithmique du niveau sonore). Les « Type examen »
  ressemblent aux vrais DS (situation concrète, données, cinq questions justifiées) ; il leur manque seulement le
  **barème en points et la durée**, présents dans un vrai devoir.

### Schémas des énoncés
- **204 énoncés sur 204 ont un schéma** (données sous forme de figure, sans la réponse).

### Schémas des corrigés
- Chapitres 12 à 17 (inertie → capteurs, écrits après la consigne « un schéma par question qui en a besoin ») :
  **16 à 30 schémas de corrigé par chapitre** : conformes.
- Chapitres 1 à 11 (499 → 509) : **12 à 15 schémas de corrigé par chapitre, souvent un seul par exercice** ; la règle
  « un schéma par question qui en a besoin » n’y est pas appliquée. Manques nets repérés : 508 « La chute d’une bille »
  Q4 (représenter v₁ et v₃) ; 509 « La lampe suspendue » Q5 (représenter P et T) ; 508 trajectoires et vecteur vitesse
  constant ; 514 positions d’image (écran, appareil photo, même taille). Une passe complète est à faire sur 499 → 509.

### Cours
- Longueur : **14,0 à 15,2 k caractères** (environ quatre pages, comme les autres niveaux du site) ; seul 506
  « Synthèse » est plus long (16,7 k). Fiches : 1,5 à 2,2 k, une figure chacune.
- Figures : **4 à 6 par cours**. Parties sans schéma où un schéma aiderait vraiment : 509 « actions réciproques » et
  « le poids » ; 514 « lentilles minces » (formes) et « grandissement » ; 511 « propagation d’un son » ; 502 « stabilité
  des gaz nobles » ; 500 « concentration en masse » ; 507 « transformations nucléaires » (conservations) ; 504 « écriture
  symbolique d’un changement d’état ».

### Couverture du programme
- **Partie absente : « Mesure et incertitudes »** (capacités exigibles : histogramme, moyenne et écart-type d’une série
  de mesures, influence de l’instrument et du protocole, incertitude-type par approche statistique, écriture du résultat
  avec un nombre adapté de chiffres significatifs, comparaison à une valeur de référence ; capacité numérique : histogramme
  au tableur). Aucun chapitre, aucun histogramme, aucun écart-type sur tout le niveau.
- Petits manques :
  - 501 : les **blocs s et p** du tableau périodique ne sont pas nommés.
  - 499 : la **masse volumique de l’air** (environ 1,2 g/L) n’est pas citée.
  - 504 : « **distinguer fusion et dissolution** » : une phrase dans le cours, aucun exercice.
  - 505 : trois équations imposées absentes : **combustion du carbone**, **action d’un acide sur le calcaire**,
    **acide chlorhydrique + hydroxyde de sodium** (seulement citée pour l’effet thermique).
  - 508 : capacités numériques « représenter les positions successives » et « représenter des vecteurs vitesse » avec un
    langage de programmation : les programmes **affichent des valeurs mais ne tracent rien**.
  - 513 : dispersion par un **réseau** : citée dans le cours, aucun exercice.
  - 511 et 515 : microcontrôleur (produire un son) et nuage de points en Python : traités en exercice, absents du cours.

## 3. Plan de corrections proposé

1. Créer le chapitre « **Mesure et incertitudes** » (cours, fiche, 12 exercices, schémas : histogrammes, verrerie,
   séries de mesures, comparaison à la valeur de référence).
2. **Passe schémas des corrigés** sur 499 → 509 (un schéma par question qui en a besoin), puis contrôle de 514.
3. **Schémas de cours** manquants (liste ci-dessus).
4. **Compléments de programme** : 505 (trois équations), 501 (blocs), 499 (air), 504 (fusion / dissolution),
   508 (programme qui trace positions et vecteurs vitesse, avec la figure obtenue), 513 (réseau), 511 et 515 (cours).
5. **Barème en points et durée** dans les 34 exercices « Type examen ».

## 4. Corrections faites (27/11, 10 h 52 → 12 h 39)

Les cinq étapes du plan sont faites ; chaque chapitre a été republié (sauvegarde automatique, contrôles, aperçu téléphone).

1. **Nouveau chapitre 573 « Mesure et incertitudes »** (thème 163 placé en tête, actif) : cours 14,5 k (5 schémas), fiche,
   12 exercices 7270–7281, 49 schémas, 1 250 contrôles ; tableur (MOYENNE, ECARTYPE), histogramme, u = σ/√n, chiffres
   significatifs, comparaison qualitative à une référence (sans écart normalisé, réservé à la Première).
2. **Schémas de corrigé** : 499 (+9), 500 (+6), 501 (+4), 502 (+3), 503 (+2), 504 (+3), 505 (+4), 506 (+6), 507 (+3),
   508 (+2), 509 (+2), 513 (+1), 514 (+2) ; dont les manques nets de l’audit (508 vecteurs v1/v3, 509 P et T, 514 écran
   et capteur). L’outil questions_sans_schema ne signale plus que des questions sur des variables Python ou des définitions.
3. **Schémas de cours** : 500 (solution saturée ; concentration ≠ masse volumique), 501 (blocs s/p ; isotopes),
   502 (stabilité des gaz nobles), 504 (équation de la fusion ; fusion ≠ dissolution), 505 (acide et calcaire),
   507 (conservations), 509 (actions réciproques ; poids), 511 (cloche à vide ; écho), 514 (formes des lentilles ;
   grandissement), 515 (nuage de points tracé par Python).
4. **Compléments de programme** : 499 masse volumique de l’air ; 501 blocs s et p ; 504 question « fusion ou
   dissolution » ; 505 trois équations (C + O₂, calcaire + acide, H⁺ + HO⁻), vérifiées ; 508 partie de cours « tracer
   positions et vecteurs vitesse avec Python » et question qui trace ; 511 microcontrôleur ; 513 question sur le réseau ;
   515 nuage de points en Python.
5. **Barème et durée** : les 36 « Type examen » (34 + les 2 du nouveau chapitre) portent « Durée conseillée :
   25 minutes. Barème : 10 points. » et les points de chaque question ; la vérification contrôle la somme.

Outils : scratchpad exp/reprise2nde.py (Reprise(n) : image, image_cours, question, bareme, remplacer, verif) et
exp/reprise_<n>.py pour chaque chapitre ; sauvegardes des fichiers dans chaque dossier, sauvegardes/avant_reprise_20261127/.
