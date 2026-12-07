# Guide du blog OptiTAB — à lire avant chaque article

État et recherche initiale : **29 novembre 2026**. Ce document est le mode
d'emploi des prochaines IA et personnes qui créent ou améliorent le blog.
Réexaminer les fichiers et les sources à chaque intervention : cet inventaire
est une photographie locale, pas une preuve de ce qui est déjà en ligne.

## 1. Règles du propriétaire

- Résultat soigné, fiable, pédagogique, accessible sur téléphone ; compte rendu
  court en français. Seule la marque **OptiTAB** ; signature existante :
  « l’équipe pédagogique OptiTAB ». Ne pas inventer d'auteur, de diplôme,
  de témoignage, de résultat ni de validation par un professeur.
- Ne jamais toucher à `backend/.env` ni écrire dans la base ou le stockage de
  production pour un article. Cette chaîne utilise les fichiers locaux.
- Aucun `git commit` ni `git push` sans accord explicite du propriétaire.
  Ne jamais embarquer les modifications d'autres sessions. Ne jamais copier de
  livre, PDF ou audio sur le Bureau.
- Pour une ressource gratuite, lire aussi
  [GUIDE-RESSOURCES-GRATUITES.md](GUIDE-RESSOURCES-GRATUITES.md) ; pour un
  chapitre, suivre le manuel de `frontend/cours/format_v1/`.

## 2. Ce qui existe déjà

Le blog local répond sur `/blog/`. Sa source est dans `frontend/contenu/blog/` :
**chaque fichier `.md` de ce dossier est interprété comme un article**. Ce guide
est volontairement dans `frontend/contenu/`, sinon la construction échouerait.
Le rendu commun est dans `frontend/scripts/ressources/blog.mjs` et `blog.css` ;
la construction est dans `generer.mjs`. Les images sont dans
`frontend/public/blog/images/`. Ce blog statique est distinct de l'ancien code
d'administration/API du blog ; ne pas supposer qu'il faut écrire dans Django.

Articles présents dans les fichiers locaux au 29/11/2026 :

| Sujet déjà traité | Slug |
|---|---|
| Apprendre les tables de multiplication | `apprendre-les-tables-de-multiplication` |
| Astuces de calcul mental | `astuces-calcul-mental` |
| Choisir sa calculatrice au collège et au lycée | `calculatrice-college-lycee` |
| Aider son enfant en maths | `comment-aider-son-enfant-en-maths` |
| Progresser en maths | `comment-progresser-en-maths` |
| Cours de maths en ligne | `cours-de-maths-en-ligne` |
| Cours particuliers de maths | `cours-particuliers-de-maths` |
| Épreuve anticipée de maths en Première | `epreuve-anticipee-de-maths-premiere` |
| Réviser le brevet de maths | `reviser-le-brevet-de-maths` |
| Réviser les maths pendant les vacances | `reviser-les-maths-pendant-les-vacances` |
| Réviser un contrôle de maths | `reviser-un-controle-de-maths` |
| Choix de la spécialité maths et options | `specialite-maths-premiere-terminale` |
| Réviser le bac de spécialité maths | `reviser-bac-specialite-maths` |
| Aider son enfant à résoudre les problèmes au primaire | `aider-enfant-problemes-maths-primaire` |
| Exercices d'automatismes du brevet | `automatismes-brevet-maths-exercices` |
| Exercices d'automatismes de Première | `automatismes-bac-maths-premiere-exercices` |
| Maths aux concours d'ingénieurs post-bac (article invité de Groupe Réussite) | `maths-concours-ingenieurs-post-bac` |
| Choisir sa prépa scientifique : MPSI, PCSI, PTSI, MP2I | `choisir-prepa-scientifique-mpsi-pcsi-ptsi-mp2i` |
| Parcoursup 2027 : vœux de prépas et écoles d'ingénieurs | `parcoursup-ecole-ingenieur-voeux-prepas-concours` |
| Prépa intégrée ou CPGE pour devenir ingénieur | `prepa-integree-ou-cpge-ecole-ingenieur` |

Les trois derniers articles ont été préparés et validés par le propriétaire le
06/12/2026 pour publication. Vérifier leur déploiement sur Render après le push.

Préparé et envoyé au dépôt le 29/11/2026 : `reviser-bac-specialite-maths`
(révisions de la spécialité maths de Terminale). Déploiement Render à vérifier.
Trois autres articles ont été validés pour publication le 29/11/2026 :
`aider-enfant-problemes-maths-primaire`, `automatismes-brevet-maths-exercices`
et `automatismes-bac-maths-premiere-exercices`.

Chaque adresse est `/blog/<slug>/`. Vérifier aussi les ressources : il existe
notamment des pages sur les pourcentages, les fractions, un simulateur de
brevet et un sujet de bac corrigé. Avant d'ajouter une page, chercher dans
`frontend/contenu/`, les cours et le blog ; distinguer l'intention de recherche.
Si la question reçoit déjà une bonne réponse, enrichir la page existante ou
créer un guide complémentaire qui y renvoie, plutôt qu'un doublon.

### Organisation du blog (depuis le 30/11/2026 : prévue pour des milliers d'articles)

- **Accueil** `/blog/` : recherche, pastilles de rubriques, article « à la une »
  (champ `une: true`, sinon le plus récent), les 6 derniers articles et un bloc
  « Explorer par rubrique ». Son poids ne dépend pas du nombre d'articles.
- **Rubriques** : une page par rubrique, `/blog/rubrique/<slug>/`, et la liste
  complète `/blog/articles/`, découpées en pages de 12 (`…/page/2/`, etc.). Les
  rubriques (nom, adresse, titre, description pour Google) sont dans
  `RUBRIQUES_BLOG` de `scripts/ressources/blog.mjs`. Le champ `rubrique` d'un
  article doit reprendre un de ces noms ; une rubrique nouvelle reçoit sa page
  automatiquement, mais lui ajouter titre et description dans `RUBRIQUES_BLOG`.
- **Article** : fil d'Ariane Accueil › Blog › Rubrique › Article ; la rubrique
  au-dessus du titre mène à sa page ; « D'autres articles » propose d'abord ceux
  choisis (`lireAussi`), puis ceux de la même rubrique.
- **Recherche** : `/blog/recherche.json` (titre, rubrique, 5 premiers `motsCles`),
  chargé au premier usage de la case. Choisir des `motsCles` utiles.
- **Adresses réservées** (refusées comme `slug`) : `rubrique`, `articles`, `page`,
  `categorie`, `tag`.
- Plan du site : chaque article et la première page de chaque liste ; `llms.txt` :
  les rubriques et les 200 articles les plus récents.

### Le modèle commun déjà généré

- Même en-tête que les ressources : navigation, fil d'Ariane, rubrique, H1,
  chapeau **si `chapo` est renseigné**, signature, date et temps de lecture.
- Image de couverture ; bloc « L’essentiel » si `enBref` est renseigné ;
  sommaire à partir de trois titres `##` ; texte et encadrés.
- Bouton vers les exercices corrigés dans le sommaire et encart automatique
  avant le troisième `##` (outils du primaire pour un article de l'école
  primaire). En bas : création de compte, tarifs, FAQ, exercices corrigés des
  classes de l'article, articles suggérés et appels à l'action communs au site.
  Les cours de maths gratuits sont retirés depuis le 07/12/2026 : **aucun lien
  vers `/ressources-gratuites/maths/`** (la construction le refuse) ; renvoyer
  vers une page d'exercices corrigés, un formulaire ou une méthode.
- FAQ affichée si `faq` est renseignée : la fournir pour chaque nouvel article.
  `lireAussi` choisit des articles existants ; les suggestions complètent si
  nécessaire. `liensClasses` choisit les classes dont on montre les exercices
  corrigés en bas de l'article (toutes les pages s'il n'y en a pas encore pour
  ces classes ; outils du primaire si toutes les classes sont en primaire).
- HTML statique lisible sans JavaScript ; titre et description, canonique,
  Open Graph, `BlogPosting`, `BreadcrumbList` et `FAQPage` ; image dans
  `sitemap-blog.xml`, version texte `/blog/<slug>/index.md` et entrée
  dans `llms.txt`. Contrôler le résultat construit, pas seulement la source.

L'encart commun `encartMilieu()` a été corrigé dans le dépôt le 29/11/2026 :
il parle d'une sélection d'exercices gratuits. Vérifier les promesses similaires
dans les anciens articles. Les boutons et blocs existent déjà : éviter de les
dupliquer.

L'article `epreuve-anticipee-de-maths-premiere` a été actualisé le 29/11/2026 :
le [BO de septembre 2026](https://www.education.gouv.fr/bo/2026/Special4/MENE2622640N)
prévoit des questions à réponses courtes pour les élèves de Première en 2026-2027
(épreuve anticipée au titre du bac 2028). Contrôler le déploiement de cette correction.

## 3. Choisir le prochain sujet : recherche réelle

1. Relever les questions des élèves et parents, la saison, les résultats de
   recherche français et les contenus OptiTAB existants. Comparer si possible
   Google Search Console (requêtes, impressions, clics), Google Trends France
   (période, zone, terme et indice relatif) et un outil de mots-clés ; noter
   source et date. Trends n'est pas un volume absolu.
2. Sans accès à ces données, parler d'**hypothèses à valider**, ne pas inventer
   de nombre de recherches ni de classement des « plus demandés ». Un article
   trouvé sur Google ne prouve pas à lui seul la popularité d'une requête.
3. Pour chaque idée, consigner requête, public, intention, intérêt spécifique,
   sources, saison, page existante, liens internes et décision
   « créer / enrichir / abandonner ». Actualiser l'inventaire ci-dessus après
   chaque ajout ou changement significatif.
4. Les sujets d'examen et d'orientation vieillissent vite : consulter les
   textes officiels en vigueur, distinguer année scolaire, année de passation et
   session du diplôme ; vérifier dates et programmes avant publication.

### Pistes initiales — à valider, ordre éditorial proposé, pas classement de volumes

| Priorité proposée | Question et public | Travail et pages à relier |
|---|---|---|
| 1 | Comment réviser la spécialité maths au bac en Terminale ? | `reviser-bac-specialite-maths` envoyé au dépôt, déploiement à vérifier. Guide distinct du choix des spécialités et de l'épreuve anticipée de Première ; liens vers un sujet officiel et les cours de Terminale. Recherche : [L'Étudiant](https://www.letudiant.fr/bac/bac-comment-reviser-la-specialite-maths.html), [Kartable](https://www.kartable.fr/ressources/mathematiques/methodologie/organiser-ses-revisions-2/46547). |
| 2 | Comment aider son enfant à résoudre un problème de maths au primaire ? | Méthode pour parents, exemple guidé et erreurs courantes ; compléter l'article général sur l'aide aux enfants. Besoin pédagogique documenté par la [DEPP](https://www.education.gouv.fr/depp/les-resultats-2025-des-evaluations-reperes-l-ecole-elementaire-en-mathematiques-504917) : cela mesure des difficultés, pas les recherches Google. Voir aussi [Alloprof](https://www.alloprof.qc.ca/fr/parents/articles/reussir-examens/resoudre-situation-probleme-mathematique-k1253), à adapter aux programmes français. |
| 3 | Comment préparer les automatismes du brevet ? | Vérifier qu'un guide spécifique apporte davantage que l'article brevet et le calcul mental ; proposer un plan d'entraînement, relier les cours et les outils. Source : [BO brevet à partir de 2027](https://www.education.gouv.fr/bo/2026/Hebdo4/MENE2623228N). |
| 4 | Comment s'entraîner aux automatismes de l'épreuve anticipée en Première ? | Compléter l'article sur le format avec une méthode et des exemples propres à chaque parcours, uniquement si l'intention est distincte ; source : [Éduscol](https://eduscol.education.gouv.fr/5688/epreuve-anticipee-de-mathematiques-aux-baccalaureats-general-et-technologique). |
| 5 | Comment reprendre les bases en maths au collège ou au lycée ? | Vérifier le chevauchement avec « progresser en maths » ; envisager un diagnostic et un parcours progressif seulement s'ils apportent une vraie réponse nouvelle. Relier les ressources sur fractions, pourcentages et équations. |
| 6 | Que faire quand on bloque sur un exercice ou que le stress monte ? | Vérifier l'intention face aux articles sur le contrôle et la progression ; conseils pratiques mesurés, sans diagnostic médical ni promesse. |

Les ressources sur les pourcentages et fractions répondent déjà à des questions
de calcul : améliorer ou relier ces pages plutôt que copier leur cours dans un
article. La demande exacte de chaque piste reste à mesurer.

### Recherche orientation — 06/12/2026

Recherche web française sur « quelle prépa scientifique choisir », « MPSI PCSI
PTSI MP2I », « Parcoursup école ingénieur vœux concours » et « prépa intégrée
ou CPGE ». Les pages concurrentes montrent que ces questions sont traitées,
mais ne prouvent ni un volume de recherche ni un classement. Pas de données
Search Console, Google Trends ou outil de mots-clés accessibles pendant cette
recherche : sujets saisonniers proposés comme **hypothèses à valider**, sans
revendiquer qu'ils sont les plus recherchés.

| Requête et public | Intention, valeur ajoutée et décision | Sources et liens OptiTAB |
|---|---|---|
| Quelle prépa scientifique choisir ? Lycéens de voie générale | **Créer** : comparer MPSI, PCSI, PTSI et MP2I, leur contenu et leur deuxième année ; distinct du choix de spécialité au lycée. | [Onisep MPSI](https://www.onisep.fr/formation/apres-le-bac-les-etudes-superieures/les-principales-filieres-d-etudes-superieures/les-cpge-classes-preparatoires-aux-grandes-ecoles/les-prepas-scientifiques/la-prepa-mpsi-mathematiques-physique-et-sciences-de-l-ingenieur), [Onisep MP2I](https://www.onisep.fr/formation/apres-le-bac-les-etudes-superieures/les-principales-filieres-d-etudes-superieures/les-cpge-classes-preparatoires-aux-grandes-ecoles/les-prepas-scientifiques/la-prepa-mp2i-mathematiques-physique-ingenierie-et-informatique) ; article spécialité maths et deux guides ci-dessous. |
| Parcoursup école d'ingénieurs et prépas, vœux 2027. Candidats et parents | **Créer** : calendrier, décompte illustré et étapes de candidature ; distinct de l'article existant sur les épreuves de maths aux concours. Actualiser chaque session. | [Calendrier Parcoursup](https://www.parcoursup.gouv.fr/calendrier), [FAQ vœux](https://www.parcoursup.gouv.fr/faq/thematiques/fonctionnement-de-parcoursup/formuler-ses-voeux) ; article maths aux concours et deux autres guides. |
| Prépa intégrée ou CPGE. Lycéens et parents | **Créer** : comparer le moment du choix d'école, les admissions, la validation et les frais ; distinct du choix entre filières de CPGE. | [Onisep prépas intégrées](https://www.onisep.fr/formation/les-principaux-domaines-de-formation/les-ecoles-d-ingenieurs/les-prepas-integrees-en-ecole-d-ingenieurs) et [voies d'accès](https://www.onisep.fr/formation/les-principaux-domaines-de-formation/les-ecoles-d-ingenieurs/les-differentes-voies-d-acces-en-ecole-d-ingenieurs) ; article maths aux concours et deux autres guides. |

## 4. Créer un article avec exactement le même modèle

Créer `frontend/contenu/blog/<slug>.md`, jamais ce guide dans ce dossier. Le
fichier commence par du **JSON valide**, pas du YAML, entre deux lignes `---`,
puis du Markdown. S'inspirer de `reviser-le-brevet-de-maths.md` et
`comment-progresser-en-maths.md`. Le seul jeu de champs exigé par le lecteur est
`slug`, `titre`, `description`, `publie` ; les autres champs ci-dessous sont
nécessaires pour respecter la qualité et le modèle souhaités. Remplacer tous
les exemples et choisir des slugs existants pour `lireAussi`.

```markdown
---
{
  "slug": "sujet-precis",
  "titre": "Question principale : bénéfice précis",
  "titreCourt": "Sujet précis",
  "titreSeo": "Question principale : méthode et conseils",
  "description": "Description unique et exacte de la réponse et de son intérêt pour le lecteur.",
  "chapo": "Réponse claire et utile à la question principale, adaptée au public.",
  "rubrique": "Méthode",
  "publie": "2026-11-29",
  "modifie": "2026-11-29",
  "image": "/blog/images/sujet-precis.png",
  "imageAlt": "Description fidèle de la couverture et de son sujet",
  "motsCles": ["requête principale", "variante naturelle"],
  "enBref": ["Premier conseil concret.", "Deuxième conseil concret.", "Troisième conseil concret."],
  "faq": [
    ["Première vraie question ?", "Réponse autonome, exacte et utile."],
    ["Deuxième vraie question ?", "Autre réponse autonome et utile."]
  ],
  "liensClasses": ["3e"],
  "lireAussi": ["comment-progresser-en-maths"],
  "couverture": {
    "titre": "Sujet",
    "accent": "précis",
    "sous": "Une promesse exacte et courte.",
    "visuel": {"icone": "liste", "chiffre": "3 étapes", "legende": "pour commencer"}
  }
}
---

Introduction utile, qui répond immédiatement à la question.

## Première étape

Explication et exemple concret.

## Deuxième étape

Méthode et lien pertinent vers une ressource existante.

## Troisième étape

Application et erreur fréquente à éviter.
```

Le bloc ci-dessus est un squelette, pas un article prêt à publier : écrire en
général **4 à 6 vraies questions fréquentes** adaptées au sujet, avec réponses
autonomes ; ne pas recopier les deux exemples. Au moins trois `##` pour obtenir
sommaire et encart automatique. Éviter un titre « Questions fréquentes » dans
le corps : la FAQ est générée à partir de `faq`. Dates réelles ISO : conserver
`publie`, changer `modifie` seulement après une modification réelle. Garder
une URL déjà publiée ; `brouillon: true` exclut l'article, mais les liens
`lireAussi` vers lui échouent pendant la construction.

**Liens sortants et articles invités.** Par défaut, tout lien vers un autre
site reçoit `target="_blank" rel="noopener nofollow"`. Si un accord prévoit un
lien sans `nofollow` (article invité, partenariat), lister l'adresse exacte dans
le champ `liensSuivis` de l'article : ce lien reçoit seulement `rel="noopener"`,
et la construction échoue si l'adresse ne figure pas dans le texte. Vérifier un
article invité comme un article maison : le 03/12/2026, le texte reçu de Groupe
Réussite contenait des règles périmées (barème Avenir 2027, format de l'épreuve
anticipée), corrigées d'après les règlements officiels.

Pour la couverture, choisir une icône et une rubrique existantes dans
`scripts/ressources/couvertures.mjs`, puis depuis `frontend/` :

```sh
node scripts/ressources/couvertures.mjs sujet-precis
```

L'outil écrit une image 1 200 × 630 versionnée. Vérifier visuellement le texte
et la lisibilité en petit ; `imageAlt` doit décrire ce qui est réellement
montré. Contrôler les droits de toute image extérieure. Le Markdown utilise le
rendu `marked`, pas automatiquement le format OptiTAB des chapitres : tester
les formules et blocs spéciaux au lieu de supposer qu'ils fonctionnent. Pour
les tableaux ou encadrés, reprendre les classes et exemples des articles
existants et vérifier aussi la version `index.md` ; certaines conversions
texte ne couvrent que certains blocs HTML.

## 5. Écrire pour les lecteurs, les moteurs et les IA

- Une intention et un public précis ; répondre dès `chapo` puis développer
  avec titres explicites, étapes applicables, exemples vérifiés, erreurs
  fréquentes et FAQ utile. Rédaction originale, ton clair et encourageant,
  sans texte de remplissage ni promesses de notes ou de progrès garantis.
- Utiliser un titre et une description uniques et naturels ; viser environ
  65 caractères pour `titreSeo` et 140–160 pour `description`, sans prétendre
  que Google impose ces longueurs ni garantit l'affichage. Pas de bourrage de
  mots-clés ; Google peut choisir un autre titre ou extrait.
- Relier naturellement les ressources précises, les cours, exercices ou
  services adaptés au sujet, avec libellés explicites. Vérifier les destinations
  et ce qui est gratuit avant toute promesse. Les liens vers les ressources et
  articles utilisent leur `/` final ; vérifier la forme des autres routes.
  Les appels à l'action automatiques suffisent généralement ; n'en ajouter
  dans le texte que s'ils aident vraiment à poursuivre la lecture ou à agir.
- Vérifier les calculs, niveaux, dates et informations de programme auprès de
  sources officielles ; fournir des liens vers les sources pertinentes et leurs
  dates, sans recopier des contenus protégés. Employer des conseils prudents si
  les preuves ne permettent pas d'affirmer une efficacité certaine.
- Garder le contenu important visible dans la page et en texte, avec lien,
  image descriptive et données structurées conformes à ce qui est affiché.
  `llms.txt`, Markdown et `FAQPage` ne garantissent ni indexation ni citation
  par une IA. Les FAQ restent utiles aux lecteurs ; ne pas promettre de résultat
  enrichi Google. Il n'existe pas de référencement parfait garanti : suivre
  [Google Search Essentials](https://developers.google.com/search/docs/essentials)
  et ses [recommandations pour la recherche avec IA](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing).

## 6. Contrôles avant livraison

Depuis `frontend/`, générer dans un **dossier temporaire dédié**, jamais dans
la base de production. `--formulaires-seuls` ne génère pas le blog :

```sh
node scripts/ressources/generer.mjs --sortie <dossier-temporaire>
node --test scripts/ressources/catalogue.test.mjs scripts/ressources/instantane.test.mjs
```

La construction lit l'instantané local ; elle ne contacte pas le backend.
Servir le dossier temporaire avec un serveur HTTP local, puis vérifier :

- page d'accueil et article complets, contenu lisible sans JavaScript ; un H1,
  titre, description, canonique et image corrects ; données JSON-LD valides et
  cohérentes avec la page ; présence dans le sitemap, `llms.txt` et `index.md` ;
- couverture, chapeau, signature, sommaire, FAQ, classes, suggestions, boutons
  et liens internes ; aucun lien cassé, aucune promesse commerciale inexacte ;
- captures et navigation à 390, 820 et 1 440 px : aucun débordement, texte et
  boutons lisibles, navigation clavier et accordéons utilisables ; contrôler
  la console et le chargement des images ;
- relecture humaine, sources, calculs, dates et programme ; comparaison aux
  articles déjà présents pour éviter les doublons. Mettre à jour cet inventaire
  et les recherches, sans modifier les fichiers d'autres travaux.

Ouvrir la page locale si possible et donner le lien au propriétaire. Préciser
ce qui est uniquement local. Après accord explicite seulement, suivre la
procédure de publication du guide des ressources, en n'incluant que ses propres
fichiers ; demander l'indexation après déploiement si approprié, sans la garantir.
