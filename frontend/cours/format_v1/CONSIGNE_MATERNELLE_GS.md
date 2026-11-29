# Consigne commune — pages de thème « Maternelle / Grande Section » (2026-11-10)

Rubrique gratuite `/ressources-gratuites/maternelle/` (objectif du propriétaire : se faire
connaître ; un rendu ultra référencé, épuré, propre et impeccable). Le pilote validé
sert de MODÈLE EXACT : `frontend/contenu/maternelle/compter-jusqu-a-10-grande-section/`
(lire `formulaire.md` et `figures/figures.py` en entier avant de commencer).

## À faire (un thème par agent)
1. Copier la structure du pilote dans `frontend/contenu/maternelle/<slug>/` (slug donné).
2. `figures/figures.py` : ne changer que `ACTIVITES` (3 activités du thème, prises dans la
   partie correspondante de `PARTIES` de `livre/livre-maths/livre-maternelle/gs.py`) et
   `RETOUCHES` si un texte est illisible sur téléphone ou si deux éléments se touchent.
   Le livre n'est JAMAIS modifié. Lancer le script : 6 PNG (énoncé + réponse en vert).
   Regarder CHAQUE image agrandie (rien qui se touche, aucun texte sur un trait, lisible
   sur téléphone, réponse juste).
3. `formulaire.md` : même structure, même ton que le pilote (équipe pédagogique
   OptiTAB, aucun nom d'auteur, jamais « SWEELCO »), réécrit pour le thème :
   - front matter : slug, titre, titreCourt, titreSeo (comme on le tape dans Google),
     description ≤ 160 caractères, chapo, resume (une ligne), vignette, theme
     « Grande section », section « grande-section », activites 3, niveaux, ordre (donné),
     dates 2026-11-10, motsCles (vraies recherches des parents), figures + alt précis,
     faq (4-5 vraies questions de parents, réponses conformes au programme) ;
   - « Pour les parents » : ce que dit le programme de maternelle (BO n° 41 du
     31/10/2024, version consolidée BO n° 19 du 07/05/2026, « à partir de 5 ans ») et
     ce qu'on attend en fin de GS ; partir du texte de la partie dans gs.py et des
     rubriques R du thème ;
   - 3 activités (consigne pour l'enfant, figure énoncé, « La bonne réponse » + figure
     réponse, ce que l'adulte peut dire, erreur fréquente / astuce) ;
   - jeux à la maison sans matériel spécial (d'après les « dans la vie » du cahier) ;
   - chapitresLies : un chapitre de CP seulement si c'est vraiment le prolongement.
4. Aucune activité ne doit reprendre une activité déjà utilisée par une autre page.

## Contrôles
- Aperçu dans TON dossier de sortie (jamais `.ressources-local`, partagé) :
  `node scripts/ressources/generer.mjs --sortie mat_<n>_sortie --formulaires-seuls`
  (depuis `frontend/`), servi par `python -m http.server <port>` (port donné) ; ouvrir
  `/ressources-gratuites/maternelle/<slug>/`.
- Captures Playwright à 390, 820 et 1440 px : 0 débordement, 0 défilement horizontal,
  images chargées. Impression : la fiche enfant seule (comme le pilote).
- HTML : un H1, canonique, JSON-LD (LearningResource + FAQPage + BreadcrumbList),
  description ≤ 160 caractères.
- À la fin : supprimer ton dossier `mat_<n>_sortie`, arrêter ton serveur.

## Règles
- Ne toucher QU'À `frontend/contenu/maternelle/<slug>/` et à tes fichiers temporaires
  (préfixe `mat_<n>_`). NE PAS modifier `scripts/ressources/*`, ni les autres pages,
  ni le livre. Si un changement de code semble nécessaire : le signaler dans le compte
  rendu, ne pas le faire.
- Ne JAMAIS lancer `npm ci` ni `npm run build` (le coordinateur le fera une fois).
- Aucune écriture en base, aucun git, rien sur le Bureau.
- Compte rendu court en français : slug, titre SEO, 3 activités, contrôles, points
  d'attention.
