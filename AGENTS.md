# Consignes pour les assistants IA (Codex, Claude, autres)

Projet OptiTAB : site de cours de maths (Vue 3 + Django). Le propriétaire est
francophone et non technicien ; il veut un résultat « ultra propre, impeccable,
professionnel » et des comptes rendus courts en français.

## Avant toute chose
- `backend/.env` pointe sur la base et le stockage de **PRODUCTION** : tout ce qui
  est écrit en local est en ligne immédiatement. Toujours une sauvegarde et une
  simulation avant d'écrire.
- Aucun `git commit` / `git push` sans accord explicite du propriétaire.
- Ne jamais copier de livre, PDF ou audio sur le Bureau.

## Refaire ou améliorer un chapitre du site (cours, fiche, exercices, schémas)
**À lire en premier : `frontend/cours/format_v1/MANUEL_CODEX.md`** — le manuel
complet en un seul fichier (règles, structure exacte d'un chapitre, schémas et
leur rigueur, vérification, publication, pièges, liste de contrôle). Les outils
de la chaîne de travail sont dans `frontend/cours/format_v1/outils/chaine/`.
Tout est documenté dans `frontend/cours/format_v1/` :
1. `GUIDE_CHANTIER.md` — méthode complète : consignes du propriétaire (pédagogie,
   structure des exercices et des corrigés, où mettre les schémas, style des
   figures), règles, déroulé, contrôles, orchestration (§ 8).
   **§ 5 bis = liste de contrôle obligatoire** : nombre d'exercices, méthode +
   étapes + résultat + erreur fréquente à CHAQUE question, un schéma dans chaque
   énoncé et dans chaque corrigé, rigueur physique des schémas, profondeur
   (cours ≥ 14 000 caractères), largeurs pour le téléphone, `verif_<id>.py`.
2. `FORMAT.md` — syntaxe du format OptiTAB v1 (encadrés, tableaux, code, images).
3. Chapitres modèles déjà en ligne : voir le début de `GUIDE_CHANTIER.md`.
4. `FILE_3E.md` / `FILE_FINITION.md` — ce qui est fait, ce qui reste, dans quel ordre.

Chaque chapitre a son dossier `frontend/cours/format_v1/chantier/<niveau>/<id>_<slug>/`
avec `RAPPORT.md` (historique) et `etat.json` (a_faire / en_cours / pret / importe).
Ne jamais travailler sur un dossier « en_cours » d'un autre agent.

## Ressources gratuites (formulaires, tables, méthodes, outils, fiches à imprimer)
Pages publiques de `/ressources-gratuites/`, faites pour être trouvées sur Google
et reprises par les IA. Avant d'en créer ou d'en modifier une, lire
`frontend/contenu/GUIDE-RESSOURCES-GRATUITES.md` : référencement (titres,
descriptions, données structurées, images, indexation), rédaction, téléphone,
contrôles obligatoires, mise en ligne sans embarquer le travail des autres
sessions, pièges connus et liste de ce qui reste à faire.
Exercices corrigés du supérieur (prépa, BUT, BTS, licence) : jamais avec ceux
des classes de l'école, mais dans `contenu/exercices-corriges-<maths|physique|chimie>-superieur/`
(une rubrique par matière, consigne du 14/12/2026 ; guide, § 2 bis).

## Chiffres, prix et offres : une seule source (consigne du 30/11/2026)
Le propriétaire ne veut AUCUNE contradiction entre les pages (Google et les IA
les comparent). Donc :
- Ne jamais écrire en dur un nombre de chapitres, d'exercices ou de classes, un
  prix, une liste de classes ou de matières, ni ce que donne une offre. Les lire
  dans `frontend/src/config/vitrineContent.js` (`chiffresSite`, `vitrinePrix`,
  `vitrineMatieres`, `matieresEnTexte`) et `vitrineCoursParticuliers.js`
  (`coursPrixDepart`). Dans un article du blog : repères `{{prix.abonnement}}`,
  `{{chiffres.exercices}}`… (liste en tête de `scripts/ressources/blog.mjs`).
- Ces valeurs viennent de `frontend/src/config/faits.js`, relevé dans la base par
  `backend\venv\Scripts\python.exe frontend\scripts\faits\actualiser_faits.py`
  (lecture seule). À relancer après un import de chapitres, un retrait
  d'exercices ou un changement de prix, puis `node scripts/vitrine/instantanes.mjs`
  (site local lancé) et `npm run build`.
- `npm run build` se termine par `scripts/coherence/verifier.mjs` : la
  construction échoue si une page contredit la source (Render garde alors
  l'ancienne version). Corriger la page, jamais le contrôle.

## Blog (articles et conseils de maths)
Avant de créer ou modifier un article du blog, lire
`frontend/contenu/GUIDE-BLOG.md` : modèle commun, articles existants, recherche
de sujets, rédaction, référencement, boutons et contrôles avant livraison.
