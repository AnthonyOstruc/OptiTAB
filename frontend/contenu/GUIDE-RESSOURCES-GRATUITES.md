# Guide des ressources gratuites : référencement maximal (Google et IA)

À lire **avant** de créer ou de modifier une page de `/ressources-gratuites/`
(formulaires, tables, méthodes, outils, fiches à imprimer, physique-chimie…).

Le but de ces pages est d'**être trouvé** : premières positions sur Google et
sur Bing, et réponses reprises par les IA (ChatGPT, Claude, Perplexity, Gemini).
Le propriétaire veut un résultat **impeccable**. Mieux vaut une page parfaite
que trois pages moyennes. Ne rien inventer ; tout vérifier.

---

## 1. Règles du propriétaire (non négociables)

- **Aucun `git commit` ni `git push` sans son accord explicite.** Après un push,
  rien ne change en ligne tant qu'il n'a pas fait **Manual Deploy** sur Render.
- `backend/.env` pointe sur la base de **production** : ces pages n'en ont pas
  besoin. Ne jamais y écrire pour une ressource gratuite.
- Seule la marque **OptiTAB** apparaît : jamais « SWEELCO », jamais de nom de
  personne (signature : « l'équipe pédagogique OptiTAB »).
- Ne jamais copier de livre, de PDF ou d'audio sur le Bureau.
- Contenus conformes aux **programmes officiels français** de la classe visée.
- Comptes rendus au propriétaire : courts, en français, sans jargon.

## 2. Comment le site fabrique ces pages

- `npm run build` lance `scripts/ressources/generer.mjs` : chaque page devient
  une page **HTML statique complète**. Le texte, les formules (SVG + MathML) et
  les images sont lisibles sans JavaScript, donc par les robots et les IA.
- Une page = un dossier `frontend/contenu/<rubrique>/<slug>/` avec :
  - `formulaire.md` : bloc d'informations JSON entre `---`, puis le texte au
    format OptiTAB v1 (voir `frontend/cours/format_v1/FORMAT.md`) ;
  - `figures/figures.py` et `figures/images/*.png` (schémas) ;
  - `generer.py` quand le texte vient de données (tables, listes, fiches PDF).
    **Dans ce cas, ne jamais modifier `formulaire.md` à la main** : modifier
    `generer.py`, puis le relancer.
- Les rubriques (dossier, adresse, textes, référencement) sont définies dans
  `RUBRIQUES` (`scripts/ressources/formulaires.mjs`) : `formulaires`, `tables`,
  `methodes`, `operations`, `fiches`, `maternelle`, `physique-chimie`.
- L'adresse d'une page est `/ressources-gratuites/<racine>/<slug>/`, toujours avec
  « / » final. **Ne jamais changer l'adresse d'une page déjà en ligne.**
- **Cours, fiches et exercices des chapitres : PLUS PUBLIÉS depuis le 07/12/2026**
  (maths puis physique-chimie, voir plus bas). Ils venaient de la base, via l'instantané versionné
  `contenu/ressources/catalogue.json.gz` (`npm run ressources:actualiser` le
  relit sur l'API publique, puis le commit le met en ligne). `catalogue.mjs`
  range chaque chapitre selon sa **matière** : `catalogue.classes` = maths,
  `catalogue.pc.classes` = physique-chimie (`CLASSES_PC` dans `classes.mjs`).
  Adresses : `/ressources-gratuites/maths/<classe>/<chapitre>/` et
  `/ressources-gratuites/physique-chimie/<classe>/<chapitre>/` (+ `fiche/`,
  `exercices/`). Ces anciennes adresses sont toutes des redirections. L'instantané
  reste lu : il sert aux `chapitresLies` (maths) et aux renvois. **Ne pas
  l'actualiser** (`ressources:actualiser`) après avoir refermé des chapitres en
  base : absents de l'instantané, leurs anciennes adresses perdraient leur
  redirection (erreur 404).
- **Cours gratuits RETIRÉS le 07/12/2026** (décisions du propriétaire : d'abord
  les maths, puis la physique-chimie le même jour ; les exercices corrigés par
  thème et les fiches de formules les remplacent, les cours complets sont sur la
  plateforme). Aucune page de classe, de cours, de fiche ou d'exercices de chapitre
  n'est plus générée. Chaque ancienne adresse `/ressources-gratuites/maths/…`
  (843 adresses, CP compris) devient une page de redirection (`noindex`, canonique
  = page d'arrivée) vers la page gratuite la plus proche, règles dans
  `scripts/ressources/retraits.mjs` (testées par `retraits.test.mjs`) :
  exercices corrigés de la même classe liés au chapitre → formulaire, table,
  méthode, opération, fiche ou sujet lié → exercices d'une autre classe →
  exercices de la classe (`exercices-corriges/?classe=3e`) ou toute la liste
  (collège, lycée) → accueil des ressources (primaire). Son `index.md` indique la
  page la plus proche. `redirections.json` (anciennes adresses de l'application)
  pointe directement sur la page d'arrivée. **Ne jamais remettre de lien vers
  `/ressources-gratuites/maths/`** : le contrôle de cohérence (`npm run build`)
  refuse la construction. Plus on écrit de pages d'exercices corrigés (avec leurs
  `chapitresLies`), plus les anciennes adresses mènent à une page précise : rien
  d'autre à faire, les renvois se recalculent à chaque construction.
- **Physique-chimie** : les 345 anciennes adresses
  `/ressources-gratuites/physique-chimie/<classe>/…` (6 classes, 113 chapitres)
  renvoient vers la fiche de la rubrique qui traite le sujet du chapitre : table
  `FICHES_PC` de `retraits.mjs`, faite d'après les parties de chaque fiche. Un
  chapitre sans fiche va, en 3e, vers les formules du brevet (`FICHE_PC_DE_CLASSE`),
  sinon vers la rubrique `/ressources-gratuites/physique-chimie/`. **Nouvelle fiche
  de physique-chimie** : ajouter dans `FICHES_PC` les anciens chapitres qu'elle
  traite (chacun une seule fois ; la construction s'arrête sur une fiche ou un
  chapitre inconnus). Même contrôle de cohérence : aucun lien vers
  `/ressources-gratuites/physique-chimie/<classe>/`. Les droits en base
  (`access_scope`) n'ont pas été changés : l'aperçu gratuit de l'application ne
  dépend pas de ces pages.
- **Classe retirée** (le CP, désactivé le 01/12/2026 : le site commence au CE1) :
  elle est dans `CLASSES_RETIREES` (`classes.mjs`) ; ses anciennes adresses suivent
  les mêmes renvois (accueil des ressources) et les `chapitresLies` vers elle sont
  ignorés. Les textes « du CE1 à la Terminale » sont calculés à partir de la
  première classe de `CLASSES`.
- Les outils interactifs (calculateurs, horloge, tableau périodique) sont dans
  `scripts/ressources/outils.mjs` et `scripts/ressources/outils/<nom>.js`. Un
  outil sur mesure a un champ `html` (exemples : `tableau-periodique.mjs`,
  `horloge.mjs`). Son HTML doit être **lisible sans JavaScript**.

## 2 bis. Exercices corrigés par thème (rubrique créée le 07/12/2026)

Décision du propriétaire : à terme, les pages « cours par classe » des
ressources gratuites seront remplacées par des **exercices corrigés par thème**,
écrits exprès pour ces pages (jamais copiés de la plateforme), pour attirer
Google et les IA sans donner le contenu payant. Adresse :
`/ressources-gratuites/exercices-corriges/<slug>/`, dossier
`contenu/exercices-corriges/<slug>/` (`formulaire.md`, `figures/figures.py`,
`verifier.py`). Modèle : `suites-terminale`.

Règles données par le propriétaire (à respecter sans lui redemander) :

1. **Choisir les thèmes les plus recherchés**, toutes classes confondues (pas
   forcément la Terminale) : suggestions de Google (« soupe alphabétique » sur
   « exercice corrigé <classe> … », « exercices <classe> maths … ») et pages
   déjà classées. Une page = une classe + un thème (« calcul littéral 3e »).
2. **6 à 8 exercices** par page : 8 pour un gros thème, 6 pour un petit, du
   plus simple au type examen (« type brevet » seulement en 3e, « type bac »
   au lycée). Ni plus (page trop longue), ni moins (page trop mince pour Google).
3. **Chaque exercice** : `## Exercice k : titre {Niveau}`, une ligne en
   italique (notion · niveau de difficulté · durée), l'énoncé, puis la
   correction entre `[CORRECTION]` et `[FIN_CORRECTION]`. Chaque question :
   méthode, étapes, résultat, erreur fréquente. **Un schéma dans l'énoncé**
   (sauf calcul pur, et jamais la réponse) **et dans la correction**.
4. La correction est **repliée** sous « Voir la correction détaillée » : l'élève
   cherche d'abord. Son texte reste dans le HTML et dans la version `index.md`,
   donc Google et les IA la lisent en entier (vérifié le 07/12).
5. **Abonnement** : une ligne sobre « Voir l'abonnement » sous **chaque**
   correction (automatique, phrase différente à chaque exercice, repère
   `ressources_exercices_exercice_k`), et un encadré `[ABONNEMENT]` au milieu
   de la page. Jamais de grand encadré sous chaque exercice. Aucun chiffre ni
   prix écrit en dur.
6. **Pas de bouton « Imprimer »** sur ces pages (demande du 07/12).
7. **Introduction sous le titre (`chapo`) : 1 à 2 lignes** avec les mots que
   les élèves tapent ; le tableau des exercices dit le reste.
8. **Un outil interactif** quand le thème s'y prête (exemple : simulateur de
   suite), son résultat écrit dans la page sans JavaScript, et vérifié.
9. **Schémas** : noms de fichiers en mots séparés par des tirets (adresse de
   l'image = recherche Google Images), texte alternatif précis ; le JSON-LD
   déclare chaque exercice (`hasPart`) et chaque image (`ImageObject`).
10. `verifier.py` recalcule tous les nombres de l'énoncé et du corrigé, et
    contrôle l'outil ; captures 390 / 820 / 1 440 px sans débordement.
    **Aucune formule rétrécie sur téléphone** :
    `node scripts/ressources/controle-formules-telephone.mjs <adresse>` doit
    répondre « Aucune formule rétrécie ». Une longue chaîne d'égalités
    s'écrit sur plusieurs lignes (`\begin{aligned}`), jamais sur une seule.
11. Le propriétaire a donné son accord pour enchaîner les pages sans attendre
    son « go » ; **toujours aucun commit ni push sans son accord**.
12. **Recherche et filtre par classe** sur la page de liste (demande du
    07/12) : case « Une méthode : … », une puce par classe qui a des pages,
    et, si rien ne correspond, l'encadré « Un prof de maths peut te
    l'expliquer en cours particulier » (bouton vers `/cours-particuliers`,
    repère `ressources_exercices_recherche`). Une carte trouvée annonce
    l'exercice ciblé et y mène directement (ancre). L'index est fabriqué à la
    construction (titre, résumé, mots-clés, questions de la FAQ, titres des
    exercices et des questions) : **rien à faire quand on ajoute une page**,
    sinon de bons titres d'exercices et de questions, avec les mots des
    élèves. Code : `scripts/ressources/filtre-exercices.js` ; abréviations
    (PGCD, PPCM…) : `SYNONYMES` dans `formulaires.mjs`. Contrôle :
    `node --test scripts/ressources/filtre-exercices.test.mjs` (après la
    génération) ; chaque exemple de la case doit trouver une page.
13. Pièges : texte barré interdit dans les schémas (le détecteur le refuse :
    entourer en couleur plutôt que barrer) ; jamais de Python avec des
    antislashs dans un « heredoc » bash (ils disparaissent : utiliser l'outil
    d'édition, ou `chr(92)`) ; les valeurs de départ d'un outil ne donnent
    jamais une réponse de la page (contrôlé dans `verifier.py`).

## 3. Choisir le sujet : la demande réelle

1. Partir de ce que les gens tapent vraiment. Exemples : « tableau périodique »,
   « comment calculer un pourcentage » (26 000 recherches par mois),
   « lire l'heure », « formule concentration ».
2. **Pas de doublon.** Chercher d'abord si une page existante répond déjà à la
   question : `grep -ril "<mot>" frontend/contenu`, la recherche de l'accueil
   des ressources, les rubriques. Deux pages sur la même requête se font
   concurrence : il vaut mieux enrichir l'existante ou relier les deux.
3. Une page = une intention de recherche claire. Une page par chapitre, et non
   une page fourre-tout.

## 4. Le bloc d'informations (référencement)

| Champ | Règle |
|---|---|
| `slug` | nom du dossier, mots-clés de la requête, minuscules, tirets, sans accents (`tableau-periodique`). |
| `titre` | titre H1 de la page : la requête principale en tête (« Tableau périodique des éléments »). |
| `titreSeo` | titre pour Google : **≤ 65 caractères** (le build refuse au-delà), la requête exacte d'abord, puis le bénéfice (« interactif et à imprimer »). Unique sur le site. |
| `description` | **140 à 160 caractères** (refus au-delà de 160) : la requête, ce que la page contient, ce qu'on y gagne. Unique. |
| `chapo` | la réponse en deux phrases, en tête de page : c'est souvent ce que reprennent les IA. |
| `resume` | une ligne pour les cartes. |
| `motsCles` | les variantes réelles de la requête (orthographes, synonymes, questions). |
| `figures` | chaque figure avec un `alt` **descriptif et précis** (≥ 15 caractères) : ce que montre la figure, avec les valeurs. Exemple : « Tableau d'avancement de la réaction CH4 + 2 O2… ». |
| `vignette` | la figure la plus parlante : image de partage (og:image), image des cartes et première image pour Google. |
| `niveaux`, `ordre` | pastilles de niveau et place dans la rubrique (un nombre décimal est accepté, par exemple 3.5). |
| `publie`, `modifie` | dates ISO ; mettre à jour `modifie` à chaque vraie modification du contenu. |
| `faq` | 5 à 6 **vraies questions des gens** (« Comment… ? », « Quelle est la formule… ? »), réponses autonomes de 2 à 4 phrases, sans LaTeX, avec un exemple chiffré. |
| `liees` | 2 à 4 pages proches (`dossier/slug`), **dans les deux sens** : ajouter aussi le lien retour sur l'autre page. |
| `chapitresLies` | chapitres de cours correspondants (`classe/slug` existant) : relie la page aux cours. |
| `outil`, `telechargements` | outil interactif ; PDF à imprimer (`titre`, `libelle`, `pdf`, `corrige`). |

## 5. Rédaction

- Répondre à la question **dès le haut de la page** (chapo, outil, première partie).
- Parties `## I. …` numérotées, avec la pastille de niveau en fin de titre :
  `{Primaire}`, `{Collège}`, `{Lycée}`, `{Supérieur}`. Pour le lycée, ajouter
  sous le titre : `*Programme de Seconde.*` (ou Première, ou Terminale).
- En haut, un encadré `::: conseil Par où commencer ?` qui dit quelle partie
  lire selon la classe.
- Pour chaque formule : l'encadré `::: formule`, le tableau Lettre / Grandeur /
  Unité, un `::: exemple` **recalculé**, et un `::: attention` pour le piège classique.
- **Vérifier sur le programme officiel.** Les textes sont dans
  `livre/archives/programmes-officiels/` et
  `livre/livre-physique/livre-pc-*/recherche*/programme-*.txt`.
- **Valeurs générées et contrôlées par script** dès que c'est possible : données
  avec `assert`, recoupement de deux sources (exemple :
  `physique-chimie/tableau-periodique/construire_elements.py`), calcul automatique
  (exemple : les formules des composés de `physique-chimie/ions-courants/generer.py`).
- Typographie :
  - espace insécable entre un nombre et son unité (« 0,50 mol »), espace fine
    insécable pour les milliers ; le moteur ajoute l'espace avant « : ; ! ? » ;
  - pas de `\text{…}` avec accents ;
  - pas de formule dans un titre ;
  - formule longue en `aligned` sur deux lignes.

## 6. Téléphone d'abord (la majorité des visiteurs)

- Tableaux de 3 colonnes au plus, avec des cellules courtes. Quand les noms
  sont longs, passer à **2 colonnes**, qui s'empilent sur téléphone.
- Ne jamais mettre tout un texte dans une seule formule `$…$` : elle ne se coupe
  pas et déborde.
- Figures : **900 px de large au plus** (1 100 px est refusé). Pas de longue
  légende dans une figure : des numéros dans la figure, et le texte dans la page.
- Contrôle : captures à 390, 820 et 1 440 px, **0 débordement**, décalage
  d'affichage (CLS) inférieur à 0,1.
- Attention, faux débordement : `mjx-assistive-mml` est la copie des formules
  pour les lecteurs d'écran. Vérifier plutôt les SVG visibles.

## 7. Images : référencement maximal

- Schémas en TikZ avec `frontend/cours/format_v1/outils/figures_livre.py <dossier> --planche`.
  Le contrôle refuse tout texte posé sur un trait. Il prend aussi pour du texte
  sur un trait un **nœud rempli** ou du texte blanc sur fond foncé : dessiner les
  cadres en chemins (`\draw … rectangle`) et mettre le texte dans des nœuds sans fond.
- Relire **chaque figure en grand** avant de livrer (le propriétaire le fait).
- Le texte alternatif décrit l'image précisément, avec les mots que les gens cherchent.
- Une information importante ne doit jamais se trouver **seulement** dans une image :
  la redire dans le texte, que Google et les IA lisent.
- Automatique au build, ne rien casser :
  - les images de la page sont déclarées dans les données structurées (`image`) ;
  - elles figurent dans `sitemap-ressources.xml` (`image:image`) ;
  - la vignette sert d'image de partage ;
  - `max-image-preview:large` est déclaré.
- Pour un PDF à imprimer, faire aussi un aperçu en image (exemple :
  `tableau-periodique/generer.py`, avec `pdftoppm`).

## 8. Indexation et visibilité dans les IA

Les textes des ressources acceptent aussi les liens `[libellé](adresse)` :
adresse interne commençant par `/` (avec `/` final pour une page) ou source
externe en `https://`. Le libellé est du texte simple ; le HTML libre reste
interdit. Les liens `liees` restent nécessaires pour les cartes de navigation.

Ce que le build fait déjà, et qu'il ne faut **jamais casser** :

- HTML statique complet, adresse canonique avec « / » final,
  `index,follow,max-snippet:-1,max-image-preview:large` ;
- données structurées : `LearningResource`, `FAQPage`, `BreadcrumbList`, plus
  `ItemList` et `WebApplication` selon la page ; une seule organisation,
  `https://www.optitab.net/#organization` ;
- `sitemap-ressources.xml` (le blog a le sien : `sitemap-blog.xml`, depuis le
  07/12/2026), avec les images et les dates de modification ; les deux sont
  déclarés dans `public/robots.txt` et lus par `indexnow.mjs` ;
- `llms.txt`, plus une version Markdown `index.md` de chaque page, pour les IA ;
- `robots.txt` ouvert à tous les robots, IA comprises. Le 19/11/2026, GPTBot,
  OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, Googlebot et bingbot
  recevaient tous une réponse 200.

**Interdit :**
- mettre `noindex` sur une ressource ;
- bloquer un robot ;
- écrire un lien interne sans « / » final ;
- changer une adresse ;
- dupliquer une page ;
- publier une page vide ou « à venir ».

Maillage interne (les liens qui font monter une page) :
- `ACCES_RAPIDE` dans `formulaires.mjs` : les 12 pages les plus demandées, mises en avant sur l'accueil ;
- les liens `liees`, dans les deux sens ;
- les `chapitresLies` : deux pages qui partagent un chapitre se relient seules
  (`pagesParChapitre` dans `formulaires.mjs`) — sur un formulaire, une table ou une
  méthode, bloc « S’entraîner : exercices corrigés » ; sur une page d'exercices,
  bloc « Revoir les formules et les méthodes » (4 cartes au plus, sans répéter
  « À voir aussi ») ;
- l'accueil des ressources : bloc « Exercices de maths corrigés » par classe (sous
  la recherche) et carte « Exercices corrigés de maths » en tête de « Toutes les
  ressources gratuites » (`RUBRIQUES_ACCUEIL`) ;
- en bas des articles du blog : les exercices corrigés des classes de l'article
  (outils du primaire pour un article de l'école primaire) ;
- la rubrique ;
- le pied de page (colonnes « Exercices corrigés » par classe et « Physique-chimie »,
  liste `FICHES_PC_PIED` de `pages.mjs`).

## 9. Contrôles obligatoires avant de livrer

Depuis `frontend/` :

```sh
PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/<rubrique>/<slug> --planche --jobs 1
python -X utf8 contenu/<rubrique>/<slug>/generer.py          # si la page en a un
node scripts/ressources/generer.mjs --sortie <dossier temporaire> --formulaires-seuls
node --test scripts/ressources/catalogue.test.mjs scripts/ressources/instantane.test.mjs
node scripts/ressources/generer.mjs --sortie <dossier temporaire>   # construction complète
```

Puis, sur la page générée (servie en local) :
- titre ≤ 65 caractères, description ≤ 160, un seul H1, JSON-LD valides, aucun
  lien interne cassé ;
- captures à 3 tailles, sans débordement ;
- test de chaque outil interactif avec Playwright (clics, résultats, aucune
  erreur JavaScript) ;
- ouvrir la page dans le navigateur du propriétaire et lui donner le lien.

Supprimer ensuite `figures/build`, `figures/__pycache__` et les planches.

## 10. Mise en ligne (seulement avec l'accord du propriétaire)

1. **Ne valider que ses propres fichiers** : `git commit --only -- <fichiers>`.
   D'autres sessions ont des travaux non enregistrés, dont **3 744 suppressions
   déjà préparées** qui ne doivent pas partir.
2. Vérifier d'abord dans une **copie propre** (worktree creux) :
   ```sh
   git worktree add --no-checkout --detach <dossier> HEAD
   cd <dossier>
   MSYS_NO_PATHCONV=1 git sparse-checkout set --no-cone /frontend/scripts/ /frontend/contenu/ /frontend/public/ /frontend/src/ /frontend/package.json
   git read-tree -mu HEAD
   ```
   Copier ses fichiers dedans, puis créer une jonction vers `frontend/node_modules`.
   Construire et comparer le HTML avec la version testée. Ensuite, **retirer la
   jonction avec `cmd /c rmdir` AVANT** `git worktree remove --force`.
3. `git push origin main`. Prévenir le propriétaire qu'il doit faire **Manual
   Deploy → Deploy latest commit** sur Render.
4. Après le déploiement :
   - **IndexNow** (Bing, donc Copilot et la recherche de ChatGPT) : signaler les
     pages nouvelles ou modifiées, depuis `frontend/` :
     ```sh
     node scripts/ressources/indexnow.mjs --url /ressources-gratuites/<rubrique>/<slug>/ --url /ressources-gratuites/<rubrique>/
     node scripts/ressources/indexnow.mjs --depuis AAAA-MM-JJ    # pages dont la date de modification est récente
     ```
     Ajouter `--essai` pour voir la liste sans rien envoyer. Le script refuse une
     adresse absente du plan du site en ligne. La clé est
     `public/972077ebf71c7764ee5ced535382ebee.txt` : ne jamais la supprimer ni la
     renommer. Ne pas renvoyer la même page plusieurs fois par jour ;
   - dans Google Search Console (Google n'utilise pas IndexNow), inspecter
     l'adresse et demander l'indexation.

### Appels à l'action (cours particuliers, abonnement, contact)

- Sous chaque outil interactif, la barre `apresOutil` (formulaires.mjs) : le visiteur d'un
  outil lit rarement le bas de page. Cours particuliers : jamais pour une page de
  primaire seulement. Abonnement : toujours (il inclut les maths et la
  physique-chimie, confirmé par le propriétaire le 20/11/2026). Contact : toujours.
- En bas de page : les cartes habituelles, puis la ligne « Une question ? Écris-nous »
  vers /contact. Ne pas promettre de délai de réponse.

## 11. Pièges déjà rencontrés

- L'outil Bash (heredoc, `python -c`, `sed`) mange les `\\`. Écrire le LaTeX avec
  les outils d'édition, ou construire les barres obliques avec `chr(92)`.
- Les séquences d'échappement Unicode (barre oblique + `u00a0`) sont converties
  en caractère réel par les outils d'édition. Dans le code JavaScript, construire
  la séquence avec `chr(92)` ou utiliser `String.fromCharCode(160)`.
- Dans le terminal Git Bash, les chemins qui commencent par « / » sont
  transformés : préfixer la commande par `MSYS_NO_PATHCONV=1`.
- PDF LuaLaTeX : Montserrat existe en `SemiBold` (pas de `Bold`).
- Render (service `optitab-frontend`, onglet Redirects/Rewrites) : les règles
  ajoutent le « / » final (`/ressources-gratuites` → `/ressources-gratuites/`, idem
  pour `/cours`, `/exercices`, `/syntheses`) ; la dernière règle `/*` → `/index.html`
  (Rewrite) doit rester en dernier. Ne jamais créer de règle qui retire le « / » :
  elle tourne en boucle (corrigé le 20/11/2026). Les liens du site ont toujours le « / » final.

## 12. Où en est le chantier (20/11/2026)

**Préparé localement le 06/12/2026, à valider avant publication :** formulaire
`formulaires/division-euclidienne` (formule et conditions, quotient/reste,
boîtes et bus, divisibilité, durées et dividende négatif). Complète la page
`operations/division-posee`, consacrée à la technique opératoire. Calculateur
`division-euclidienne` dans `outils.mjs` et `outils/division-euclidienne.js` :
dividende entier, diviseur entier positif, calcul exact en BigInt ;
`verifier.py` recalcule les exemples. Liens réciproques avec division posée,
PGCD/PPCM, nombres premiers et calcul de durée ; carte sur les pages CM2 et 6e.

**Préparé localement le 07/12/2026, à valider avant publication :** formulaire
`formulaires/division-euclidienne-polynomes` (théorème dans ℝ[X] et ℂ[X], division
posée, Horner, équation de degré 3 dans ℂ, coefficients complexes, restes sans
poser la division ; 6 schémas). Calculateur `division-polynomes` (`outils.mjs` et
`outils/division-polynomes.js`) : coefficients réels ou complexes en fractions
exactes (BigInt), étapes affichées. `verifier.py` recalcule les exemples avec
sympy et compare le calculateur à sympy sur 2 007 divisions. Il renvoie vers
`formulaires/division-euclidienne` : **les deux pages doivent partir ensemble**
(sinon le build refuse le lien `liees`). Liens retour ajoutés sur nombres
complexes, second degré, factorisation et division euclidienne.

**Préparé localement le 07/12/2026, à valider avant publication :** page
`physique-chimie/electrochimie-corrosion-exercices-corriges` (niveau Supérieur :
BUT, BTS, prépa, licence). 8 exercices originaux corrigés (Nernst et électrodes
de référence, pile cuivre-argent, règle du gamma et K°, diagramme E-pH du nickel,
acier galvanisé et loi de Faraday, diagramme d'Evans et inhibiteur, anodes
sacrificielles, rapport des surfaces), 12 schémas, `verifier.py` (62 contrôles :
chaque nombre recalculé et retrouvé dans la page). Nouveau champ facultatif
`typeRessource` dans le bloc d'informations (ici « Exercices corrigés ») : il
remplace celui de la rubrique dans les données structurées (`formulaires.mjs`).
Lien retour ajouté sur `ions-courants`. Exercices écrits de zéro : ne jamais
reprendre l'énoncé d'un TD fourni par un établissement.

**Fait localement le 07/12/2026 (décision du propriétaire), à pousser avec son
accord :** retrait des cours de maths gratuits (843 anciennes adresses
redirigées, voir § 1), accueil des ressources refait (titre « Ressources
gratuites de maths et de physique-chimie », bloc des exercices corrigés par
classe, carte « Exercices corrigés » en tête des rubriques, FAQ), pied de page
(colonnes Exercices corrigés, Physique-chimie, Outils gratuits, OptiTAB), blog
(encadrés et 21 phrases d'articles), pied de page et page Tarifs de la vitrine
(tableau : plus de cours de maths « sans compte »), contrôle de cohérence (aucun
lien vers `/ressources-gratuites/maths/`). Puis, le même jour, retrait des cours
de physique-chimie gratuits (345 adresses redirigées vers les fiches de formules,
rubrique Physique-chimie, offre « Sans inscription » et ligne de la page Tarifs
corrigées). Le plan des ressources passe de 1 246 à 120 pages, plus 29 pour le blog.

**En ligne ou poussé :**
- maths : formulaires, tables, méthodes de calcul (dont **lire l'heure**, avec
  horloge interactive et fiches CP, CE1, CE2), opérations posées, fiches à
  imprimer, maternelle ;
- **simulateur du brevet** (`methodes/simulateur-brevet`, poussé le 19/11) : calcul officiel depuis 2026 (40 % contrôle
  continu, 60 % épreuves), mention, note à viser. Le calcul existe en trois
  exemplaires qui doivent rester identiques : `scripts/ressources/brevet.mjs`
  (page), `scripts/ressources/outils/brevet.js` (saisie) et `generer.py` (texte) ;
  `generer.py` les compare sur 5 000 cas. Si les règles du brevet changent
  (nouvel arrêté, BO de rentrée), modifier les trois, relancer `generer.py`,
  puis mettre à jour `modifie` ;
- physique-chimie : formules du brevet, électricité, électrocinétique, quantité
  de matière et concentration, **tableau périodique** (interactif, PDF),
  **ions courants**, **formules de mécanique** (Seconde → Terminale :
  vitesse, forces, lois de Newton, chute libre, satellites ; `generer.py`
  recalcule chaque exemple) et **formulaire de mécanique du supérieur**
  (`formulaire-mecanique-prepa` : prépa 1re et 2e année, licence, Lagrange
  et Hamilton). Une page par public : lycée et supérieur sont séparés, et reliés.
- **unités SI et constantes physiques** (`physique-chimie/unites-si-constantes-physiques`) :
  `generer.py` compare chaque constante à CODATA 2022 (scipy.constants) ; à
  relancer après chaque nouvelle publication du CODATA (tous les 4 ans).
- **convertisseur d'unités** (`methodes/convertisseur-d-unites`, outil `convertisseur`) :
  15 grandeurs. Les unités sont dans `scripts/ressources/convertisseur.mjs`,
  SOURCE UNIQUE du convertisseur et des tableaux de la page ; pour ajouter une
  unité, l'ajouter là puis relancer `generer.py`, qui vérifie chaque facteur
  (scipy.constants) et que la page calcule comme le module. Lien direct vers une
  grandeur : `…/convertisseur-d-unites/#pression`.
- **masse volumique des matériaux** (`physique-chimie/masse-volumique-des-materiaux`, outil
  `masses-volumiques`) : 126 lignes (liquides, gaz, métaux, bois, sols, autres) et
  poids volumiques de l'Eurocode (EN 1991-1-1, annexe A, relevés dans la norme).
  Les données sont dans `generer.py`, qui écrit `materiaux.json` (lu par l'outil)
  et vérifie métaux (PubChem, `sources/pubchem.csv`), gaz (gaz parfaits) et
  cohérence avec l'Eurocode.
- **maillage des pages de classe** (20/11) : bloc « Outils et fiches gratuits utiles
  en … » sur les 12 pages de classe ; **IndexNow** prêt (`scripts/ressources/indexnow.mjs`).

- **sujet de bac de maths corrigé** (26/11, rubrique `bac`, adresse
  `/ressources-gratuites/bac/sujet-bac-maths-corrige/`) : nouvelle rubrique `RUBRIQUES.bac`
  (formulaires.mjs, carte d'accueil, pied de page, FAQ de l'accueil, bloc de la page Terminale
  `bacMaths`). Le texte vient TEL QUEL du sujet 02 de la notion 369 (exercice 7133, vérifié par
  `verif_sujets.py`) : ne jamais modifier `formulaire.md`, relancer `generer.py`. Les figures sont
  reprises de la notion 369 par `figures/figures.py`. Corrections communes faites à cette occasion :
  l'image de partage (og:image) est désormais la `vignette` (generer.mjs), et les étapes sont
  numérotées question par question même sous un titre `### Question` (src/utils/optitabDoc.js).

**À faire ensuite, par demande décroissante :**
1. **Énergie** (Première) : énergie cinétique, travail d'une force, théorème de
   l'énergie cinétique, énergie potentielle et mécanique. Page à relier à
   `physique-chimie/formules-de-mecanique` dans les deux sens.
2. **Automatismes** : QCM de l'épreuve anticipée de Première, et calcul mental
   en CM1 et CM2.
3. Primaire : **problèmes** classés par type (CP au CE2), la **monnaie**.
4. Physique-chimie : couples acide-base (pKa) et indicateurs colorés, ondes,
   optique (réfraction, lentilles), thermodynamique, mécanique de prépa.
