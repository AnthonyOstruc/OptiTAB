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

**Exercices du supérieur (prépa, BUT, BTS, licence) : à part** (consigne du
propriétaire du 14/12/2026). Jamais dans `exercices-corriges/` ni dans
`exercices-corriges-physique-chimie/` (réservés aux classes de l'école, CE1 →
Terminale et 5e → Terminale), mais dans la rubrique de leur matière :
`contenu/exercices-corriges-maths-superieur/<slug>/`,
`contenu/exercices-corriges-physique-superieur/<slug>/` ou
`contenu/exercices-corriges-chimie-superieur/<slug>/` (même contenu de dossier
que ci-dessous). Dans le bloc d'informations : `"section"` = le thème, pris
dans la liste `sections` de la matière (`rubriqueSuperieur()` de
`scripts/ressources/formulaires.mjs` : maths `analyse`, `algebre`,
`probabilites` ; physique `mecanique`, `electricite`, `thermodynamique`,
`optique-ondes` ; chimie `electrochimie`, `solutions`, `thermochimie`,
`organique` ; un nouveau thème s'ajoute à cette liste, sinon la construction
s'arrête), `"niveaux": ["Supérieur"]`, `"theme"` = le nom de la page seul. Rien
d'autre à faire : la page de la rubrique, la carte de l'accueil (« Exercices
corrigés de maths du supérieur »…), le nombre d'exercices, la FAQ, `index.md`,
`llms.txt` et le plan du site se font tout seuls à la construction ; une
rubrique sans page n'a ni page ni carte. Modèle :
`exercices-corriges-chimie-superieur/electrochimie-corrosion`. Détails : § 13.

Compléments du 14/12/2026 pour le supérieur :
- **Niveaux précis** : champ `"cursus"` obligatoire, de 2 à 6 valeurs prises
  dans `CURSUS_SUPERIEUR` de `formulaires.mjs` et dans son ordre (MPSI, PCSI,
  PTSI, MP2I, BCPST, MP, MPI, PC, PSI, PT, L1, L2, L3, BUT, BTS) : ce sont les
  pastilles de niveau de la page, comme CE1, CE2… pour l'école.
- **Pas d'abonnement en physique et en chimie** (consigne du propriétaire :
  « pour cours particuliers seulement », la plateforme n'a pas ces matières au
  supérieur) : `coursSeulement: true` dans `rubriqueSuperieur()` remplace,
  sur ces pages et sur la page de leur rubrique, la ligne sous chaque
  correction, l'encadré `[ABONNEMENT]` et l'appel de fin de page par les cours
  particuliers. Les maths du supérieur gardent l'abonnement (la MPSI est sur
  la plateforme). Le bouton « S'abonner » de l'en-tête commun ne change pas.
- **Vérification** : chaque page a son `verifier.py`, qui recalcule toutes ses
  formules chiffrées (registre), ses courbes et ses schémas, et appelle le
  module commun `scripts/ressources/verif_exercices_superieur.py` (forme,
  référencement, FAQ unique sur tout le site, liens retour). Modèles :
  `exercices-corriges-physique-superieur/circuits-rc-rl-rlc-regime-transitoire`
  et `…/mecanique-des-fluides-statique-et-bernoulli`. Après chaque page, des
  essais de mutation (fausser un nombre, une flèche, une courbe) doivent tous
  faire échouer le vérificateur.

Décision du propriétaire : à terme, les pages « cours par classe » des
ressources gratuites seront remplacées par des **exercices corrigés par thème**,
écrits exprès pour ces pages (jamais copiés de la plateforme), pour attirer
Google et les IA sans donner le contenu payant. Adresse :
`/ressources-gratuites/exercices-corriges/<slug>/`, dossier
`contenu/exercices-corriges/<slug>/` (`formulaire.md`, `figures/figures.py`,
`verifier.py`). Modèles : `suites-terminale` (outil : simulateur de suite) et
`exponentielle-terminale` (outil : étude de (ax + b)e^(cx) + d, tableaux de
variations `::: tableau` dans les corrigés, vérification Node de l'outil sur
3 000 cas tirés au hasard) ; `nombres-relatifs-4e` (outil : calcul pas à pas
avec des relatifs, chaque ligne intermédiaire recalculée par `verifier.py`,
ordre des priorités contrôlé, saisies fautives refusées avec un message clair ;
dernier exercice « Synthèse » car avant la 3e) ; `suites-premiere` (outil :
suite arithmétique ou géométrique, à partir du premier terme et de la raison ou
de deux termes ; `verifier.py` recalcule chaque égalité écrite par l'outil et
interdit « = » devant une valeur arrondie ; la fonction Python de l'exercice
type bac est exécutée ; termes de l'outil en cartes `<dl>`, jamais `<table>`) ;
`fractions-4e` (outil : calcul pas à pas avec des fractions, « / » entre deux
entiers = barre de fraction et ÷ ou : = division ; `verifier.py` relit les
expressions A à N dans les énoncés, contrôle que chaque fraction de résultat est
irréductible et que chaque « ≠ » d'erreur fréquente est vraiment différent ;
caractères spéciaux d'un outil, comme l'espace fine des milliers, écrits en
échappement `'\u202f'`, car l'écriture du fichier peut les changer :
l'outil d'écriture de l'assistant transforme `\uXXXX` en caractère ; après
écriture, remettre l'échappement avec Python, `chr(92) + 'u202f'`, et le
contrôler dans `verifier.py`) ; `produit-scalaire-premiere` (outil : produit
scalaire, normes, cosinus et angle de deux vecteurs, ou de AB et AC à partir
de trois points, en valeurs exactes avec racines ; `verifier.py` relit chaque
relation de la page avec sympy, vérifie chaque chaîne « ⟺ » et chaque étape de
résolution par une solution connue, contrôle la tangente, le projeté et le
cercle de diamètre [AB] des schémas ; les nombres des axes d'un repère sont
placés au-dessus de la ligne de quadrillage, sinon « 2 » se lit « −2 ») ;
`thales-3e` (premier modèle à 4 exercices et sans outil ; `verifier.py`
remplace chaque longueur nommée, AM, OU, SO′…, par sa valeur dans l'exercice
ou la question où elle est écrite, ce qui recalcule chaque égalité de rapports
et chaque produit en croix ; il contrôle aussi chaque « ∥ » et « ⊥ » écrit sur
les coordonnées des schémas, et que les schémas sont à l'échelle ; un nom de
longueur qui change de valeur d'une question à l'autre, ici ES, a son propre
jeu de valeurs) ; `pythagore-4e` (4e, dernier exercice « Synthèse », jamais
« brevet » ; `verifier.py` reprend celui de Thalès et ajoute : chaque « ≈ »
doit être l'arrondi exact au nombre de décimales écrit (8,1 pour √65, 36 pour
36,14), les lignes « &= » d'un bloc aligné continuent la ligne d'avant (plus de
relations recalculées), un angle droit exactement aux sommets annoncés sur
chaque schéma ; les seuils de relations sont comptés avant les schémas ;
tester le vérificateur par mutation, sur une copie qui contient aussi les pages
liées, sinon il plante sans rien afficher. Le chapitre « carrés et racines
carrées » n'est pas mis dans `chapitresLies` : son ancienne adresse doit
continuer de mener à la table des carrés) ; `second-degre-premiere` (1re,
modèle des pages de fonctions : `verifier.py` lit aussi les expressions en x,
f(2), h(x)… avec les fonctions de chaque exercice : une égalité entre deux
expressions de x doit être une identité (forme canonique, factorisation,
développement), une égalité « = 0 » ou une inéquation en x est une condition
et n'est pas recalculée ; Δ, α, β, x₁, x₂, a, b, c valent ce qu'ils valent dans
la question, mais seulement dans les étapes et le résultat (les méthodes et
les erreurs fréquentes en parlent en général) ; chaque tableau de signes ou de
variations est refait à partir de sa fonction (signes, zéros, flèches, images,
pas de limite en 1re) ; les « y = … » écrits sur un schéma sont comparés à la
courbe tracée. Placement des libellés sur une parabole : le nom d'une racine
du côté de l'axe où la courbe ne passe pas, aucune graduation sur une racine
ni sur l'axe de symétrie, les équations en légende sous le repère. Un exemple
déjà pris par le formulaire du même thème est remplacé, pour ne pas dupliquer
de contenu) ; `derivation-premiere` (1re, modèle des pages de dérivation :
`verifier.py` reprend celui du second degré et ajoute la variable h (taux
d'accroissement), les dérivées sous le nom f′ (écrit `f'(x)`, calculées par
sympy), la dérivée de tout « (…)′ » écrit dans la page, des fonctions propres
à chaque question (u et v d'un produit, g la fonction cube…), les identités
avec racines et quotients (`simplify(together(…))`), la double barre `d` /
`D+/` des tableaux là où le dénominateur s'annule, et les lignes de suite
`&\quad {} - 8x^2 …` d'un bloc aligné (le `{}` donne l'espacement d'une
soustraction). Les cases d'un tableau se découpent comme le site
(`splitTop` de `src/utils/optitabDoc.js` : `2\,000` reste une seule case).
Une erreur fréquente qui écrit un calcul faux l'écrit avec « ≠ », sinon le
vérificateur la signale comme fausse) ; `trigonometrie-3e` (3e, modèle des pages
de trigonométrie : écrire `\cos(40°)` avec parenthèses et signe degré, les
angles `\widehat{ABC}` et les touches `\cos^{-1}`, `\sin^{-1}`, `\tan^{-1}` ;
`verifier.py` reprend celui de Pythagore et lit tout cela en degrés, sympy à
50 chiffres ; chaque angle et chaque longueur nommés deviennent un jeton
`nomK` relu avec sa valeur exacte (insérer le texte d'une valeur comme
`12*cos(2*pi/9)` ferait ignorer la relation, sans erreur) ; chaque arc d'angle
tracé sur un schéma doit avoir la mesure de l'angle qu'il marque. Schémas : la
mesure d'un angle se place dans l'angle, loin des côtés, en faisant tourner le
triangle si l'angle est étroit (bissectrice verticale) ; légendes à droite du
triangle, avec un pas plus grand pour les lignes à fraction ; un texte ne se
pose jamais sur le sol hachuré ni sur un mur. Un triplet pythagoricien déjà
dans le formulaire, ici 5-12-13, est remplacé par un triplet décimal inédit :
4,8 ; 5,5 ; 7,3) ; `probabilites-3e` (3e, modèle des pages de probabilités :
chaque probabilité nommée, `P(R)`, `P(\overline{V})`, `P(\text{vert})`,
`P(RR)`, une fréquence `f_{10}` ou l'inconnue `x`, devient un jeton relu avec
sa valeur dans la question où il est écrit (`P(RR)` vaut 4/9 avec remise,
1/3 sans remise) ; chaque réponse est refaite par un dénombrement
indépendant : couples de deux dés, boules et jetons numérotés, avec et sans
remise, nombres premiers par sympy ; « $\dfrac{1}{4}$, soit $0{,}25$ » et
« soit environ $16{,}8\,\%$ » sont contrôlés ; les listes écrites (nombres
premiers, couples de somme 7, issues R₁R₂…) sont relues et comparées. Les
données d'un énoncé de fréquences doivent être plausibles pour un dé
équilibré (écart de moins de 3 écarts types) : 16 six sur 60 lancers était
déjà rare (3 %), la page dit « rien d'anormal », remplacé par 14. Schémas :
aucun texte sur un fond foncé (le détecteur le prend pour un trait : fonds à
22 % au plus sous un texte) ; nombres des légendes en police du site quand
il n'y a pas de calcul ; arbres aérés, `dy1 = 2,4` et `dy2 = 1,1`) ; `puissances-4e` (4e, modèle des pages de puissances et
d'écriture scientifique : `sympy_de` traduit `^{…}` en `**(…)`, donc chaque
puissance écrite est recalculée ; les égalités d'un « vrai ou faux » de
l'énoncé sont retirées du contrôle des relations et comparées une à une à la
réponse annoncée ; l'écriture scientifique est refaite par recherche de
l'exposant en fractions exactes, et les rangs parcourus par la virgule
(« recule de 5 rangs ») sont relus. Schémas : un ordre de grandeur se montre
sur un axe gradué en puissances de 10 (1,3 cm par graduation, points à
log10 près) ; un agrandissement « très agrandi » doit couvrir exactement la
longueur réelle des objets dessinés (12 globules = 0,0096 cm) ; la Terre et
la Lune sont à l'échelle des diamètres et de la distance. En 4e, le dernier
exercice s'intitule sans préfixe, niveau « Synthèse », jamais « brevet ») ;
`probabilites-conditionnelles-premiere` (1re, modèle des pages où une lettre
reste dans les calculs : `p` est un symbole sympy, « 0,95p » devient
« 0.95*(p) », une égalité se teste par `simplify`, une inégalité doit être
vraie sur tout l'intervalle de l'énoncé, « p = 0,1 » est une affectation et
n'est pas comparée ; une chaîne d'équivalences ⟺ est contrôlée par
`solveset` : chaque ligne doit avoir le même ensemble de solutions. Sur
téléphone, une chaîne ⟺ s'écrit une ligne par équivalence (`& \iff …`).
Schémas : diagramme en mosaïque aux aires proportionnelles aux effectifs,
carré unité pour l'indépendance, barres partagées à l'échelle pour une
probabilité « inverse » ; les résultats écrits au bout des chemins rouges
d'un arbre sont en rouge, ce qui relie le chemin à son calcul) ;
`vecteurs-seconde` (2de, modèle des pages de géométrie repérée : chaque
coordonnée écrite, de point « D(9 ; 2) » ou de vecteur avec son coefficient
« 2AB(8 ; 2) », est comparée aux points de l'exercice ; chaque égalité de
vecteurs (Chasles, AC = 3AB) est contrôlée sur ses deux coordonnées, avec un
point M quelconque à deux inconnues ; « det(AB, AD) », « x_D », « AB » sont
remplacés par leur valeur. L'erreur fréquente qui décrit un mauvais calcul
(« AB = CD donne D(10 ; 7) ») est vérifiée dans le contexte de cette erreur.
Un point très proche d'une droite est montré avec une loupe : un cercle
autour du point, agrandi dans un disque blanc posé à l'écart du quadrillage) ;
`logarithme-terminale` (Tle, modèle des pages d'analyse avec domaine :
chaque équation écrite est résolue sur son domaine, solutions annoncées et
aucune autre, par changements de signe sur une grille fine ; chaque chaîne ⟺
est contrôlée maillon par maillon sur un domaine donné dans `DOMAINES` (mêmes
zéros, ou même ensemble pour une inéquation), les chaînes écrites avec des
lettres génériques (a, b, k) sont listées à part ; les nombres nommés de
l'exercice (A à F) sont remplacés par leur valeur, Euler s'écrit `EE` pour ne
pas gêner un nombre « E » ; « 0{,}011\,5 » est relu sans l'espace fine. Les
conclusions en toutes lettres (sens de variation, position relative) sont
relues mot pour mot, sinon une faute qui inverse « au-dessus / au-dessous »
passe. Schémas : courbes tracées point par point avec des points resserrés
près des bornes (sans doublons, sinon la flèche de bout de courbe part de
travers), une zone « non définie » en couleur transparente pour garder les
axes visibles, l'aire entre deux courbes remplie par un polygone calculé) ;
`equations-4e` (4e, modèle des pages d'équations : chaque relation avec
l'inconnue est classée par sympy, identité (développement juste pour tout x),
égalité toujours fausse, ou équation résolue ; la solution doit être l'une de
celles de la question (`BONNES`), et les valeurs fausses ne sont admises que
dans l'erreur fréquente (`FAUSSES`) ; dans un bloc `aligned`, toutes les
équations ont la même solution (étapes équivalentes). Le vérificateur refuse
aussi tout caractère de contrôle (une tabulation née d'un « \t » avalé par un
heredoc transformait « \times » en « imes » sans autre alerte). Schémas :
balances de Roberval aux plateaux chargés des masses de l'énoncé, masses
retirées des deux côtés en pointillés, étapes de résolution alignées sur
« = » avec l'opération écrite entre deux lignes) ;
`limites-terminale` (Tle, modèle des pages de limites : chaque limite est
écrite seule dans une formule « $\lim\limits_{x \to a} … = …$ » (a = ±\infty,
un nombre, ou « 2^- », « 0^+ ») et recalculée par `sympy.limit` avec une
variable réelle ; une limite écrite autrement, ou dans un bloc, est refusée, et
la liste des limites annoncées doit être exactement celle prévue. Une
substitution posée dans le corrigé (X = √x) est appliquée avant de comparer.
Sur téléphone, un calcul long s'écrit en `aligned` avec des lignes qui
commencent par « &- » ou « &= » (le vérificateur relit la chaîne d'un seul
tenant), et un tableau de variations à 4 valeurs ou avec double barre se met
hors de l'encadré « étape », sinon il déborde de 10 à 17 px. Schémas :
graduations écrites à la main (`grad`, fond blanc) au-dessus ou au-dessous de
l'axe selon le côté libre de la courbe, avec `xticklabels={}` — et non
`xticklabel={}`, qui laisse les graduations d'origine) ;
`integrales-terminale` (Tle, modèle des pages d'intégrales : les intégrales
s'écrivent `\int_{a}^{b} … \,\mathrm{d}x` et les crochets
`\Big[F(x)\Big]_{a}^{b}`, le vérificateur les calcule (`INTEG`, `CROCHET`) ;
une intégrale qui dépend de n (suite d'intégrales Iₙ) reste non calculée et
se contrôle en plusieurs valeurs de n ; les noms u, v, u′, v′ d'une
intégration par parties sont propres à la question (`NOMMES_Q`) ; une
équation écrite (« x(3 − x) = 0 ») est déclarée dans `EQUATIONS` et résolue.
Aires : toujours le signe de f d'abord, l'aire d'une partie sous l'axe est
l'opposé de l'intégrale, et l'aire totale se recalcule avec la valeur
absolue. Pas de `\lim` dans cette page : les limites sont dites en mots) ;
`loi-binomiale-terminale` (Tle, modèle des pages de probabilités avec une
loi : chaque `P(X = k)`, `P(X \leqslant k)`, `P(X \geqslant k)`, `E(X)`,
`V(X)`, `\sigma(X)` écrit dans la page OU dans un schéma est remplacé par sa
valeur exacte, tirée de la loi refaite à partir des seules données de
l'énoncé (`probas`), avant de contrôler égalités et arrondis ; les événements
d'un arbre (`P(R \cap G)`, `P_G(R)`…) sont dans un dictionnaire calculé, pas
recopié ; chaque `\mathcal{B}(n\,;p)` écrit doit être la loi de son exercice ;
les textes des schémas passent par le même contrôle que la page, et les
barres des diagrammes sont mesurées dans le code TikZ (hauteur = probabilité ×
échelle). Un bloc `aligned` peut contenir plusieurs calculs : une ligne qui
commence par « & » ou « \iff » continue la précédente, sinon elle en commence
un nouveau. Une chaîne « ⟺ » s'écrit `&A \\ \iff {} &B \\ …` (une équivalence
par ligne, sinon 83 % sur téléphone) et chaque maillon doit avoir les mêmes
solutions sur une grille de valeurs de n. Une affirmation fausse volontaire
d'une « Erreur fréquente » (« P(X ⩾ 2) = 1 − P(X = 2) ») est déclarée dans
`FAUSSES`. Contexte : jamais celui d'une page voisine — l'association
sportive d'un lycée était déjà dans probabilites-conditionnelles-premiere,
l'exercice 4 est donc devenu « graines de tomates » avec les mêmes nombres).
Dans un `verifier.py`, toute boucle qui cherche une écriture décimale
(`while (x * 10 ** d).denominator != 1`) est bornée : une faute volontaire
qui donne 10 000/7 la faisait tourner sans fin.
`fonctions-seconde` (2nde, modèle des pages de fonctions avec des courbes :
chaque relation en x est résolue sur le domaine de l'exercice — ℝ, [0 ; 4] ou
[0 ; 20] — ; vraie partout, c'est une identité ; sinon elle est déclarée dans
`EQUATIONS` avec son ensemble de solutions exact ; les chaînes « ⟺ » sont
contrôlées maillon par maillon, « \text{ou} » et « x \in intervalle » compris ;
les tableaux de signes et de variations `::: tableau` sont refaits : signe au
milieu de chaque intervalle, zéros, valeurs et sens des flèches). Schémas des
courbes : classe `Repere` de `figures/figures.py`, qui enregistre chaque trait
et place chaque étiquette dans une position libre (plusieurs ancres, distances
et décalages essayés ; sinon erreur avec la raison de chaque essai). Piège du
détecteur : le gris clair du quadrillage ressemble aux bords lissés des
lettres, donc une étiquette traversée par une ligne horizontale du quadrillage
est signalée « visible > 18 px » même sans vrai chevauchement : graduations de
l'axe des ordonnées posées au-dessus de leur ligne (ancre « south east »,
distance 0,05 cm) et étiquettes jamais coupées par une ligne du quadrillage.
Le schéma d'un énoncé ne donne ni la réponse ni ce que la question demande
d'exprimer (enclos : côté noté ℓ, pas « 40 − 2x »). Un tableau de signes à
4 valeurs se met hors de l'encadré « étape » (18 px de trop sur téléphone).
`statistiques-3e` (3e, modèle des pages de statistiques : séries et tableaux
d'effectifs déclarés une seule fois en tête de `figures/figures.py`, relus par
`verifier.py` ; chaque nombre de la page est évalué en fractions exactes —
milliers « 1\,404 », « ^\circ », « \% », « \div », « \dfrac » — et comparé au
calcul refait : moyenne, médiane, étendue, fréquences, effectifs cumulés,
angles du diagramme circulaire ; les lignes alignées sont coupées sur
« \qquad » ; les listes rangées de la page sont refaites à partir des données).
Schémas : la hauteur de chaque barre est mesurée dans le code et comparée à la
valeur (tolérance 0,000 6 cm, due aux arrondis), les arcs du diagramme
circulaire et les cases du tableur sont relus, et chaque légende chiffrée est
tirée d'un dictionnaire `LEGENDES` recalculé. Piège : ranger les données pour
que l'erreur fréquente se voie (si la 5e valeur non rangée vaut déjà la
médiane, l'erreur « oublier de ranger » donne le bon résultat et ne montre
rien). En 3e, l'exercice d'examen s'appelle « Type brevet ».
`exercices-corriges-physique-chimie/loi-d-ohm-4e` (modèle des pages d'exercices de
physique-chimie : dossier `contenu/exercices-corriges-physique-chimie/<sujet>-<classe>/`,
rubrique « Exercices corrigés de physique-chimie » (voir plus bas), champs
`section` (la classe), `theme` et `niveaux`, pas de `chapitresLies` ; [CORRECTION], [FIN_CORRECTION] et [ABONNEMENT] y marchent
comme en maths ; les anciens chapitres sont redirigés par la table `FICHES_PC`
de `scripts/ressources/retraits.mjs` : y déplacer les chapitres traités, chacun
une seule fois). Le `verifier.py` relit chaque relation AVEC SES UNITÉS : mA,
A, V, Ω, kΩ, W, J, kJ, Wh, s, min, h ramenés au SI, dimensions en (V, A, s)
comparées ; un côté sans unité est comparé au nombre écrit de l'autre côté ;
« , soit » vaut « = » et « , soit environ » vaut « ≈ » ; une grandeur nommée
en tête de chaîne (U, R, I, P, E…) impose sa dimension à chaque côté qui porte
une unité (« R = … = 220 A » est refusé). Circuits dessinés à la main (pas de
circuitikz) : pile avec le grand trait fin (+) en haut, DEL dans le sens
passant, ampèremètre qui coupe le fil, voltmètre branché aux deux bornes ; le
vérificateur contrôle ces quatre points et mesure les graphiques avec les
graduations dessinées. Piège du test de mutation : lancer le vérificateur avec
`python -B`, sinon un `figures.py` modifié puis remis à l'identique dans la même
seconde (même taille) est relu depuis un `.pyc` périmé.
`exercices-corriges-physique-chimie/tableau-d-avancement-premiere` (1re, modèle des pages
de chimie : les tableaux d'avancement, trop larges pour un tableau Markdown
(≤ 3 colonnes sur téléphone), sont DESSINÉS (`tableau_av` de `figures.py`) et
chaque case est recalculée ; le réactif limitant, seul en orange. Le
`verifier.py` relit les unités de chimie (mol, g, L, mL, g/mol, mol/L, g/L,
g/mL, L/mol, %), la notation « 6{,}00 \times 10^{-4} », équilibre chaque
équation (page et FAQ) atome par atome et charge, recalcule les masses
molaires, chaque « 0,0250 − 2x = 0 donne x = 0,0125 », chaque valeur nommée
écrite seule (x_max, m_max, x_f, η, C₀…) dans la page, les schémas et les
textes des images (hors « Erreur fréquente »), et vérifie que chaque nombre
du schéma d'un énoncé est celui de l'énoncé. Rigueur des schémas de chimie :
burette graduée vers le bas, lecture au bas du ménisque ; niveaux des béchers
proportionnels aux volumes ; eau du réfrigérant entrant par le bas ;
chauffe-ballon qui épouse le ballon ; diiode dissous grâce aux ions iodure.
Téléphone : une formule de chimie avec \mathrm{…} est large ; tout calcul
« grandeur = formule = valeurs = résultat » s'écrit en `aligned` sur deux ou
trois lignes (`&=`), sinon il est rétréci jusqu'à 64 %. Schémas : largeur
≤ 9,0 cm à 240 ppi (900 px) ; dans TikZ, « % » s'écrit « \% » (sinon le
reste de la ligne disparaît et la compilation échoue). Le lien retour ajouté
dans une page voisine ne cite pas le contexte de la nouvelle page (le contrôle
« contexte déjà présent » le refuse : « aspirine » est devenu « le rendement
d'une synthèse »). Piège d'Edit : une espace insécable (« 0,10 mol ») fait
échouer la recherche du texte ; copier le texte exact.
`proportionnalite-5e` (5e, modèle des pages de proportionnalité, pourcentages
et échelles ; en 5e, dernier exercice « Synthèse », titre sans préfixe, le mot
« brevet » interdit). Le `verifier.py` lit les données DANS LES ÉNONCÉS de la
page (motifs « $2$ stylos coûtent $3{,}60$ € »…), recalcule chaque réponse
(quotients, coefficient, droite forfait + prix par heure, quatrièmes
proportionnelles, reste d'une division, proportions, pourcentages, échelles,
aires) et refait chaque phrase d'étape, de résultat et d'erreur fréquente.
Schémas mesurés dans le TikZ : cases des tableaux relues dans l'ordre, points
des graphiques aux coordonnées et alignés sur la droite tracée (qui coupe
l'axe au bon endroit), barres et bandes à l'échelle, 28 perles sur le
bracelet, 35 cases sur 100, jardins aux proportions 3:2, potager = 40 % de
la hauteur, allée à l'échelle dans le gazon. Les calculs écrits en texte
simple (FAQ, textes des images : « 1 800 ÷ 4,5 = 400 ») sont recalculés.
Contextes comparés aussi au chapitre de la plateforme
(`cours/format_v1/chantier/5e/271_…/exercices.txt`, cours, fiche) : les
cahiers (exercice de Sami) et l'échelle 1/50 (chambre de Hugo) y étaient
déjà, d'où stylos et 1/20 dans la FAQ. Piège du contrôle de cohérence :
« 8 € par heure » (ou « € de l’heure », « €/h ») est lu comme un prix de
cours particuliers et bloque la construction ; écrire « 8 € pour chaque
heure » ou « l’heure coûte 8 € », dans la page ET dans les textes des images.
Test de mutation : 103 fautes sur 103 détectées.
`pourcentages-seconde` (Seconde, modèle des pages de pourcentages : proportion
de proportion, taux, coefficient multiplicateur, évolutions successives et
réciproques, points de pourcentage ; dernier exercice « Type bac »). Le
`verifier.py` écrit chaque nombre avec `n(x)` : sans nombre de décimales, le
nombre doit être un décimal exact écrit en entier (0,375 et non 0,38) ; avec
un nombre de décimales, c'est un arrondi (≈ 0,143), que le contrôle des
relations recalcule. Les égalités avec une lettre (« $N \times 0{,}36 =
1\,368$ », « $t = \dfrac{…}{…}$ ») sont comptées à part (« avec une lettre »)
au lieu d'être refusées comme illisibles ; leurs valeurs sont contrôlées par
les phrases refaites. Schémas mesurés : 35 cases sur 100, rectangle de la
proportion de proportion (largeur 35 %, hauteur 40 %, aire 14 %), barres
depuis zéro à l'échelle et graduations à leur hauteur, base 100 des trois
hausses de 10 %, barres empilées triés / non triés. Piège : un nombre de
réponse peut coïncider avec une graduation (3 000 t sur l'axe) ; interdire
alors « 3 000 t » et non « 3 000 » seul. Dans un schéma d'énoncé, ne pas
écrire une masse que la question 2 fait calculer (déchets non triés).
Contextes comparés au chapitre `chantier/2nde/174_…` (vélos et tarifs de
musée y sont, d'où le marathon, le musée sans tarif de groupe, la chaîne de
vidéos et les déchets). Test de mutation : 103 fautes sur 103 détectées.
`equations-de-droites-seconde` (Seconde, modèle des pages de géométrie
repérée : pente, équations réduite et cartésienne, vecteur directeur et
déterminant, parallélisme, intersection ; dernier exercice « Type bac »).
PROGRAMME : les systèmes de deux équations sont sortis du programme de Seconde
à la rentrée 2026 (BO n° 14 du 2 avril 2026, et chapitre 170 du site) ; la page
prévue « droites et systèmes » a donc été recentrée : l'exercice 3 calcule des
points d'intersection à partir des équations réduites, la tirelire est
résolue comme l'intersection de deux droites, et une question de la FAQ
explique le changement. Avant toute page, vérifier que chaque notion est
encore au programme de la classe. Le `verifier.py` lit chaque relation avec
sympy : entre nombres, elle doit être vraie ; en x et y, elle doit être
l'équation d'une droite de l'exercice (droites refaites depuis les données) ;
à une inconnue (x, y, p, c, m, a, b), la valeur doit être celle attendue POUR
CETTE QUESTION (sinon « x = 2 » passerait dans la question où x = 1) ; une
famille « y = 3x + p » doit redonner une droite connue. Il contrôle aussi les
coordonnées des points nommés, chaque point « (a ; b) » écrit (sur une droite
de l'exercice), les vecteurs et les déterminants. Schémas : chaque trait et
chaque point sur une droite de l'exercice, repères orthonormés, pièces de
1 € et 2 € aux diamètres réels (23,25 et 25,75 mm), bougies à l'échelle.
Pièges : dans le texte des images, « 3x − 2y − 1 = 0 » donne un faux calcul
« − 1 = 0 » (un membre qui commence par un opérateur suivi d'une espace est
ignoré) ; un vecteur écrit « (−3 ; 2) » est pris pour un point (écrire
$\vec{w}(-3\,;2)$) ; ne jamais passer « \vec » par `python -c` ni heredoc
(« \v » devient une tabulation verticale, repérée par le contrôle des
caractères). Test de mutation : 75 fautes sur 75 détectées.
`volumes-3e` (3e, modèle des pages de SOLIDES EN PERSPECTIVE : pavé, cylindre,
prisme, pyramide, cône, boule, agrandissement-réduction k, k², k³ ; dernier
exercice « Type brevet »). Contextes : comparer AUSSI aux exercices retirés du
chapitre (`exercices_retires.txt`) et à son quiz (`quiz/quiz.py`,
`quiz/exercice.py`) : la « pyramide de verre » retirée du chapitre 247 a fait
remplacer la pyramide par une salle de concert. Schémas 3D (module
`figures/figures.py`, à reprendre) : vraie projection orthogonale (azimut −24°,
élévation 25°), donc toutes les ellipses ont le rapport sin 25° ; une arête est
cachée (pointillés) quand toutes ses faces sont tournées vers l'arrière ;
génératrices du cône TANGENTES à l'ellipse (angle calculé et vérifié) ; moitié
arrière des bases de cylindre et de l'équateur de la boule en pointillés ;
rayons intérieurs (cône, boule) en pointillés ; même échelle pour les solides
d'une même figure ; rapport 1,1 mesuré sur les deux cuves ; coupe et barres à
l'échelle. Le `verifier.py` mesure ces longueurs dans le code TikZ (rayon ET
hauteur du cône : la boule de même rayon cachait un cône mal dessiné). Dans un
texte TikZ, « % » s'écrit `\%` (sinon la fin de ligne devient un commentaire).
Sur téléphone, couper en `aligned` (`&=` en début de 2e ligne) toute formule
signalée par `controle-formules-telephone.mjs`. Test de mutation : 86 fautes
sur 86 détectées.
`geometrie-espace-terminale` (Terminale, modèle des pages de GÉOMÉTRIE DANS
L'ESPACE REPÉRÉE : vecteurs, représentation paramétrique, point d'un plan,
droites non coplanaires, produit scalaire, vecteur normal, équation de plan,
intersection droite-plan, projeté orthogonal, distance, volume d'un tétraèdre ;
dernier exercice « Type bac », 5 questions). Contextes comparés aux chapitres
92, 93, 180 et 369 de Terminale (exercices, cours, fiche, quiz) et à la page
du sujet de bac (son tétraèdre OABC). Le moteur 3D de `figures/figures.py` est
réutilisable : une VUE par exercice (azimut, élévation) choisie pour que le
solide se lise (la voile était plate à 22°, la piste vue par la tranche, un
sommet du tétraèdre tombait dans le triangle des trois autres : chercher la vue
par programme) ; parties cachées CALCULÉES par lancer de rayon vers
l'observateur contre les faces opaques, chaque trait découpé en morceaux vus ou
cachés (dichotomie) ; un vecteur qui part derrière une face est en pointillés
puis plein (`cache_permis`), jamais caché sans le dire ; étiquettes placées
dans le plus grand angle libre ; contrôle de COÏNCIDENCE de perspective (deux
points nommés à 0,3 cm au moins, aucun point à moins de 0,1 cm d'un trait qui
ne passe pas par lui en 3D : un point P tombait sur l'arête cachée [FG], le
point d'impact du drone sur l'axe des cotes) ; légendes sous le dessin
(`legende_bas`). Le `verifier.py` refait les parties cachées par une AUTRE
méthode (point du dessin dans le polygone projeté d'une face, profondeur
interpolée), vérifie que chaque morceau caché est bien écrit en pointillés dans
le TikZ, que chaque trait part de la projection recalculée de ses points, et
que les points nommés ont les coordonnées de la page ; identités contrôlées en
polynômes (sympy). Relations recalculées QUESTION PAR QUESTION (table `CTX` du
`verifier.py`, encadré « Erreur fréquente » à part) : chaque équation (« 2z = 40 »,
« z = 20 », « x = 4t », « 60 + d = 0 ») est résolue avec les valeurs de sa
question (droites paramétrées, valeurs possibles des inconnues, plans, inconnues
qui ne doivent avoir aucune solution comme « 1,5 = k × 0 », faux vecteur normal
de l'encadré) ; chaque égalité écrite avec des noms (DV, AB, angle BAC,
OG = 2 DK, n · AB) est recalculée depuis les points ; chaque point et vecteur
écrit avec ses coordonnées (page, textes des images, légendes des schémas) est
comparé au calcul, et les calculs des légendes sont refaits. Leçon du test de
mutation : chercher une phrase refaite « dans la question » ne suffit pas quand
elle y est écrite deux fois (étape puis résultat) — la faute glissée dans l'une
passait (6 fautes manquées au premier essai : OG = 3 DK, angle 87,7°, c = 25,
z = 25, I et H faux) ; il faut contrôler TOUTES les occurrences. Les pages liées
écrites par un générateur (`bac/…/generer.py`) se modifient dans le générateur,
puis on le relance. Test de mutation : 115 fautes sur 115 détectées (en 3 copies
parallèles : `mutation_geo.py <partie> 3`).
`fractions-6e` (6e, modèle des pages de COLLÈGE et de PRIMAIRE avec des
fractions DESSINÉES : rectangle et disque partagés, galettes, demi-droite
graduée, bandes de même longueur, frise à l'échelle ; dernier exercice
« Synthèse », jamais « Type brevet » avant la 3e). Contextes comparés aux
chapitres 132 et 284 de 6e (exercices, cours 135 et 280, fiches 203 et 204).
Programme de 6e respecté : addition de fractions de dénominateurs multiples
l'un de l'autre seulement, pas de produit de deux fractions. Le `verifier.py`
apporte QUATRE MÉTHODES À REPRENDRE sur les pages suivantes :
(1) COUVERTURE : `ecrit()` et `lire()` notent les morceaux de la page qu'ils ont
contrôlés ; à la fin, toute formule `$…$` qui contient un chiffre doit tomber
dans un morceau contrôlé (sinon « formule non vérifiée ») — plus aucun nombre
de la page n'échappe au contrôle ;
(2) TEXTES ALTERNATIFS refaits EN ENTIER depuis les données et comparés à
l'égalité (liste `ALTS`), au lieu d'y chercher quelques mots ;
(3) FAQ lue par des modèles `re.fullmatch` (avec renvois `\1`) puis ses nombres
recalculés ;
(4) MESURE DES DESSINS : nombre de parts et de parts coloriées (rectangles et
secteurs du TikZ), points à la bonne abscisse sur la demi-droite, graduations,
accolades, bonds, frise à l'échelle, horaires de la frise refaits.
Test de mutation en deux parties : texte (variable `FR6_TEXTE` = copie modifiée
de la page ; chaque nombre des formules, des textes alternatifs et de la FAQ
augmenté de 1 : 973 fautes sur 973 détectées, `mutation_fr6.py 8`, 1 min) et
DESSINS (variable `FR6_FIGURES` = dossier d'une copie modifiée de
`figures.py` : point déplacé, part en plus ou en moins, graduation, accolade,
horaire décalé : 18 fautes sur 18 détectées, `mutation_fig_fr6.py`). Le test a
trouvé une vraie faute de fond (« 2 h comme 100 min » dans une erreur
fréquente, incohérent) : toujours relire les erreurs fréquentes en calculant.

`nombres-decimaux-6e` (6e, ordre 3 ; remplace les chapitres 129, 130 et 131 de
6e : entiers et décimaux, repérer-comparer-arrondir, calculer avec les
décimaux). Modèle des pages de CALCUL POSÉ et de TABLEAU DE NUMÉRATION. Les
chiffres sont dessinés un par un (`chiffre()`, police du site) et la virgule est
DESSINÉE entre deux colonnes (`virgule()`), ce qui permet au `verifier.py` de
RELIRE chaque nombre : dans un tableau, chaque chiffre est rattaché à la colonne
de son en-tête (« dixièmes »…) ; dans une opération posée, chaque ligne est
relue chiffre par chiffre, avec virgule sous virgule pour l'addition et la
soustraction, chiffres alignés à droite pour la multiplication, et la DIVISION
POSÉE est simulée chiffre par chiffre puis comparée à chaque ligne dessinée
(nombre et rang de son dernier chiffre). Les demi-droites sont relues sur leurs
étiquettes (`axe()` : graduations régulières, une grande graduation étiquetée
tous les…), puis chaque point est contrôlé à son abscisse ; le point M de
l'énoncé (donnée que seul le schéma montre) est MESURÉ sur le dessin et comparé
à la lecture de la correction. Arrondis recalculés à la valeur la plus proche
(pas avec la règle des chiffres), nombre écrit en lettres recalculé
(orthographe de 1990). Avant d'écrire, comparer les exemples aux chapitres de
la plateforme : 47/10, 9/100 et 0,045 y étaient déjà, ils ont été remplacés.
Mutation : texte 1 288 fautes sur 1 290 (les 2 restantes donnent encore des
phrases justes : 9,53 s'arrondit aussi à 9,5), dessins 33 sur 33
(`mutation_nd6.py`, `mutation_fig_nd6.py`, variables `ND6_TEXTE` et
`ND6_FIGURES`). Le dossier des images reste celui de la page pendant la
mutation des dessins (sinon chaque faute « passe » pour une image manquante).

`nombres-relatifs-5e` (5e, ordre 3 ; remplace les chapitres 263 et 264 de 5e :
découvrir les relatifs, additionner et soustraire). Modèle des pages avec un
REPÈRE DU PLAN et des JETONS. Les données que seul le schéma donne sont relues
sur le dessin : écarts du mini-golf dans le tableau, points du plan MESURÉS
(origine = point marqué, unité = pas du quadrillage, chaque point sur un nœud),
scores des matchs dans le tableau ; les coordonnées écrites à côté d'un point
sont comparées à sa position mesurée. Jetons : le « + » et le « − » sont des
TRAITS blancs (jamais du texte sur un disque) et le vérificateur les compte.
Repère : quadrillage `otMuted!45` en 0,55 pt (plus pâle, la règle de lisibilité
le renforce et les étiquettes « touchent un trait ») ; une graduation traversée
par un pointillé de lecture passe au-dessus de l'axe ou à droite, en orange ;
une graduation sous un chemin ou un segment est retirée ; une étiquette posée
exactement sur une ligne du quadrillage est prise pour « texte sur un trait »
(la décaler d'une demi-case). Le vérificateur s'arrête proprement
(`arret_si`) quand un tableau ou le repère de l'énoncé est illisible, au lieu
de planter. Avant d'écrire, les contextes ont été comparés au chapitre 263 :
fontaine, R(4 ; −1) et P(−4 ; −3) y étaient déjà, remplacés par le kiosque,
A(4 ; −3) et P(−5 ; −3). Liens retour posés dans nombres-relatifs-4e (avec une
phrase dans le texte), symboles-mathematiques, proportionnalite-5e et
angles-5e, dont les vérificateurs comparent à leur tour leurs contextes à
cette page. Mutation : texte 739 fautes sur 739, dessins 46 sur 46
(`mutation_nr5.py`, `mutation_fig_nr5.py`, variables `NR5_TEXTE` et
`NR5_FIGURES`).

`calcul-litteral-5e` (5e, ordre 4 ; remplace les chapitres 268 et 269 de 5e :
lettres, formules et motifs ; développer, réduire et démontrer). Modèle des
pages de CALCUL LITTÉRAL : le vérificateur contrôle aussi les égalités entre
EXPRESSIONS (« 6(x + 4) = 6x + 24 ») en remplaçant les lettres par trois jeux
de fractions ; multiplication sous-entendue rétablie (`5x`, `3(…)`), les
expressions nommées A à H de l'énoncé remplacées par leur valeur ; « x = 3 »
est une affectation ; les ÉQUATIONS que la page teste (« 7x + 1 = 4x + 13 »)
sont listées à part et le vérificateur s'assure qu'elles ne sont PAS des
identités. En texte simple, un calcul n'est lu que s'il n'a aucune lettre
autour (sinon « 4 × c » ou « b + 7b » seraient pris pour des nombres). Les
lettres seules ($x$, $n$…) sont contrôlées partie par partie (une lettre
changée dans une phrase sans chiffre échappait sinon). Données relues sur les
dessins : perles COMPTÉES une à une (motifs réguliers), cotes de la fresque
(plage à l'échelle 4/6), étapes du programme de calcul, dimensions des
parterres (rectangle et carré à la même échelle pour une même valeur de x,
codage des côtés égaux, angles droits). Contexte comparé au chapitre 269 :
« P = 4x + 16 = 4(x + 4) » y était déjà, l'exercice 4 a été refait avec
x + 7, x + 3 et un carré de côté x + 5 (4x + 20). Liens retour posés dans
calcul-litteral-4e (avec une phrase), priorites-de-calcul (champ `liees`
créé), nombres-relatifs-5e et equations-4e (son vérificateur exige aussi le
lien dans le texte). Mutation : texte 1 090 fautes sur 1 090 (chiffres ET
lettres x ↔ y, a ↔ b, n ↔ m), dessins 57 sur 57 (`mutation_cl5.py`,
`mutation_fig_cl5.py`, variables `CL5_TEXTE` et `CL5_FIGURES`).

**École primaire (CM2 → CE1, consigne du 10/12).** Les sections `cm2`, `cm1`,
`ce2` et `ce1` (« école primaire ») ont été ajoutées à la rubrique des
exercices dans `scripts/ressources/formulaires.mjs` : une page d'une section
inconnue fait échouer la construction. Pages du primaire : niveau
`["Primaire"]`, titres d'exercices finissant par `{Primaire}`, 3 exercices en
CM2 et CM1, 2 en CE2 et CE1, le dernier de type « Synthèse » (jamais
« brevet »). Programme 2025 : en CM2, fractions de dénominateur ≤ 60 et
décimaux jusqu'aux millièmes, sans calculatrice, sans tableau de conversion
ni produit en croix ; en CM1, dénominateurs ≤ 20 et décimaux jusqu'aux
centièmes. Un schéma dans chaque énoncé et pour chaque question du corrigé.

`fractions-cm2` (CM2, ordre 1 ; remplace les chapitres de CM2 « Les
fractions : du tout au nombre », « Comparer et calculer avec des fractions »
et « Prendre une fraction d'une quantité »). Sentier gradué en sixièmes (pont,
cabane, cascade : points MESURÉS sur la droite de l'énoncé, 17/6 = 2 + 5/6),
carnet de lancers en fractions décimales (relu sur le dessin et comparé à la
liste du texte ; tableau de numération recalculé, virgule entre unités et
dixièmes, droite en centièmes, écart en deux sauts), marché de Noël (48 pots
COMPTÉS, bandes de douzièmes, accolades mesurées en parts, moitié = 6/12). La
carte reprend le pont (5/6) : bande et point contrôlés. Contextes comparés aux
chapitres de CM2 293 à 296. Liens retour posés dans fractions-6e (avec une
phrase), calculer-avec-des-fractions et la table fractions-décimaux-
pourcentages. Mutation : texte 562 fautes sur 562 (chiffres et lettres P, C,
K), dessins 59 sur 59 (`mutation_fcm2.py`, `mutation_fig_fcm2.py`, variables
`FCM2_TEXTE` et `FCM2_FIGURES`).

`nombres-decimaux-cm2` (CM2, ordre 2 ; remplace « Les nombres décimaux
jusqu'aux millièmes » et « Calculer avec les nombres décimaux »). Dictée de
nombres (A, B, C RELUS EN LETTRES dans l'énoncé : « trois unités et
soixante-quatre millièmes » → 3,064 ; tableau de numération recalculé, valeur
des chiffres avec une flèche depuis chaque chiffre, décompositions posées
virgule sous virgule), course d'escargots (escargots régulièrement espacés et
alignés pour ne pas donner le classement ; zéros ajoutés en gris, droite en
millièmes, tableau des arrondis avec l'égalité surlignée), sortie à vélo
(parcours à l'échelle des distances, addition posée avec retenues RECALCULÉES
colonne par colonne, sauts jusqu'au défi, division posée refaite chiffre par
chiffre). B valait d'abord 3,028 puis 3,056 : 2/100 = 0,02 et 0,056 étaient
déjà dans nombres-decimaux-6e (son vérificateur l'a signalé une fois le lien
retour posé). Les exemples de la FAQ sont fixés dans le vérificateur (un
exemple changé en un autre encore juste est signalé). Liens retour posés dans
nombres-decimaux-6e et fractions-cm2 (avec une phrase), arrondir-un-nombre
(phrase), addition-posee et division-posee (`liees`). Mutation : texte 731
fautes sur 731 (chiffres et lettres A, B, C), dessins 68 sur 68
(`mutation_ndcm2.py`, `mutation_fig_ndcm2.py`, variables `NDCM2_TEXTE` et
`NDCM2_FIGURES`).

`problemes-cm2` (CM2, ordre 3 ; remplace « Additionner, soustraire et
multiplier des entiers », « Diviser et interpréter le quotient » et
« Raisonner en situation de proportionnalité » : une page d'exercices de la
même classe passe avant division-posee dans les redirections). Stand de
crêpes (schémas en barres à la MÊME échelle dans les trois corrigés, accolades
mesurées, écart « de moins » en pointillés), bulbes de tulipes (263 ÷ 12, 8 et
9 : quotient plus un, quotient, reste ; divisions posées refaites chiffre par
chiffre, groupes de la barre comptés), sablés du goûter (30 = 12 + 12 + 6 sans
produit en croix, 1 000 ÷ 15 avec 65 séparations comptées, tableau 12 → 1 →
66). Le vérificateur refuse « produit en croix » dans la page. Liens retour
posés dans nombres-decimaux-cm2 et proportionnalite-5e (avec une phrase),
multiplication-posee, division-posee et division-euclidienne (`liees`).
Mutation : texte 448 fautes sur 448, dessins 71 sur 71 (`mutation_pcm2.py`,
`mutation_fig_pcm2.py`, variables `PCM2_TEXTE` et `PCM2_FIGURES`).

`fractions-cm1` (CM1, ordre 1 ; remplace « Découvrir les fractions » et
« Utiliser les fractions »). Drapeaux en bandes (bandes COMPTÉES une à une, de
même largeur, peintes d'abord ; pointillés au milieu, moitié « 2 bandes et
demie » pour 5 bandes ; accolade sous les bandes blanches), sauts de
grenouilles sur une demi-droite en cinquièmes de 0 à 3 m (graduations
régulières, points mesurés : 3/5, 8/5, 12/5 ; accolades 8/5 = 1 + 3/5 et
12/5 = 2 + 2/5, saut de 4/5), potager de 12 parcelles en 3 rangées de 4
(parcelles comptées : un quart = une colonne, un tiers = une rangée,
3/12 + 4/12 = 7/12, reste 5/12, rangement). Premier jet refait : 7/5 = 1 + 2/5
et 9/8 > 1 étaient dans les chapitres de CM1 317-318, et 5/12 + 3/12 = 8/12
dans fractions-cm2 ; le vérificateur cherche désormais les fractions sous
toutes leurs écritures (\frac, \dfrac, a/b) dans les pages liées et les
chapitres. Aucun dénominateur au-delà de 20, aucun nombre décimal. Liens retour
posés dans fractions-cm2, fractions-6e et calculer-avec-des-fractions (avec une
phrase). Mutation : texte 570 fautes sur 570 (chiffres et lettres P, R, M),
dessins 56 sur 56 (`mutation_fcm1.py`, `mutation_fig_fcm1.py`, variables
`FCM1_TEXTE` et `FCM1_FIGURES`).

`nombres-decimaux-cm1` (CM1, ordre 2 ; remplace « Fractions décimales et
écriture à virgule », « Comparer, encadrer et arrondir les décimaux » et
« Calculer avec les décimaux »). Jeu du banquier (jetons COMPTÉS un à un par
couleur, rangés par couleur, sans chevauchement ; tableaux de numération
unités / dixièmes / centièmes aux colonnes égales, virgule juste après les
unités sans barrer les en-têtes ; échange de 34 jetons bleus : 3 paquets de
10 entourés, une flèche par jeton rouge, les 4 restants descendent tels
quels), 50 m nage libre (couloirs égaux, 42,7 = 42,70 en gris, podium
2e-1er-3e aux marches de hauteurs décroissantes, droite de 41 à 43 en
dixièmes : points mesurés, pointillés à 41,5 et 42,5, accolades « plus près
de »), aquarium de 12 L (addition posée 2,47 + 4,90 avec la retenue dans la
colonne des unités, sauts 7,37 → 8 → 12 sur une droite à l'échelle, repères de
11 L à 12 L et niveau de l'eau mesuré à 11,68 L). Premier jet refait : le seau
et l'arrosoir étaient dans le chapitre « masses et contenances » de CM1 (323),
remplacés par un broc et une bassine ; 45,27 (rappel) donnait 2/10, exemple
de la FAQ de fractions-cm1 ; le vérificateur relit aussi le chapitre 323.
Décimaux jusqu'aux centièmes seulement, fractions décimales sur 10 ou 100.
Liens retour posés dans nombres-decimaux-cm2, fractions-cm1, addition-posee,
soustraction-posee et arrondir-un-nombre (avec une phrase). Mutation : texte
619 fautes sur 619 (chiffres et prénoms échangés), dessins 80 sur 80
(`mutation_ndcm1.py`, `mutation_fig_ndcm1.py`, variables `NDCM1_TEXTE` et
`NDCM1_FIGURES`).

`problemes-cm1` (CM1, ordre 3 ; remplace « Additionner et soustraire »,
« Multiplier des entiers », « Diviser : partages et restes » et « La
proportionnalité »). Collecte de bouchons (schémas en barres À LA MÊME ÉCHELLE
dans les trois corrigés : 3 barres de 845 bout à bout, CM2 = 845 + 1 270,
pointillés du bout des CM1 à la barre des CM2, ce qui manque au sac de 6 000
en pointillés rouges), miel de l'apicultrice (166 pots, lots de 6 et cagettes
de 8 dessinés et COMPTÉS un à un : 27 lots + 4 pots, 20 cagettes pleines + une
de 6 pots avec 2 places vides, 3 jours de 9 lots), robot de la classe (table
et robot à la même échelle dans l'énoncé et le corrigé, mesures prises à
l'AVANT du robot ; tableau 4-8-12 s avec flèches « × 2 » ; droite graduée de 7
en 7 et 9 sauts ; « vu de plus près » qui montre exactement la portion
encadrée, 120 à 160 cm). Rigueur : un robot a une longueur, donc la question 3
parle de « l'avant du robot » ; 150 ÷ 7 ≈ 21,4, l'erreur « 22 » vient du reste
compté en plus, pas d'un arrondi. Premier jet refait : exemples de la FAQ
(images, pages, billes) déjà dans les chapitres de CM1 313-315 et dans
problemes-cm2, remplacés (chaises, ficelle, autocollants). Diviseurs à un
chiffre, nombres jusqu'à 999 999, pas de produit en croix. Liens retour posés
dans problemes-cm2, multiplication-posee, division-posee, soustraction-posee et
nombres-decimaux-cm1 (avec une phrase). Mutation : texte 600 fautes sur 600
(chiffres, titres, mots-clés échangés), dessins 74 sur 74 (`mutation_pcm1.py`,
`mutation_fig_pcm1.py`, variables `PCM1_TEXTE` et `PCM1_FIGURES`).

`problemes-ce2` (CE2, ordre 1, 2 EXERCICES seulement — consigne du 10/12 :
« de ce2 à ce1, 2 exercices » ; abonnement entre l'exercice 1 et l'exercice 2 ;
remplace « Résoudre un problème en une étape », « Organiser deux étapes
additives », « Combiner les opérations » et « Distinguer de plus et fois
plus »). Chapiteau du cirque (énoncé : chapiteau rayé et deux panneaux
samedi / dimanche ; corrigés à LA MÊME ÉCHELLE : dimanche = 1 186 + 245,
places vides en pointillés rouges sur la barre des 1 500 places, droite du
complément graduée à son échelle 1 431 → 1 440 → 1 500 avec les sauts + 9 et
+ 60, week-end bout à bout), coquillages de la plage (énoncé : deux seaux ;
corrigés : 4 barres de 42, les 3 barres « de plus » en vert, 210 = 42 + 168
au-dessus de 7 boîtes de 30, même longueur). CE2 : aucun signe de division
(le partage se fait avec les tables : 7 × 3 = 21, donc 7 × 30 = 210),
multiplication par décomposition, nombres jusqu'à 10 000. Premier jet refait :
l'écart 108 (36, 4 fois plus, 6 boîtes) était un résultat de problemes-cm1,
données passées à 42, 4 fois plus, 7 boîtes. Liens retour posés dans
problemes-cm1, addition-posee, soustraction-posee et multiplication-posee (avec
une phrase). Mutation : texte 406 fautes sur 406, dessins 64 sur 64
(`mutation_pce2.py`, `mutation_fig_pce2.py`, variables `PCE2_TEXTE` et
`PCE2_FIGURES`).

`multiplication-ce2` (CE2, ordre 2, 2 exercices ; remplace « Multiplier en
décomposant », « Multiplier par 10, par 100 et par des dizaines », « Multiplier
en colonnes par un chiffre », « … par deux chiffres » et « Multiplier par 4 et
par 8 », y compris là où multiplication-posee, la fiche de CE2 ou la table de
multiplication les réclamaient aussi : la page d'exercices de la classe passe
en premier). Verger (énoncé : les 7 rangées de 26 pommiers TOUTES dessinées,
au même pas dans l'énoncé et le corrigé ; 7 × 26 = 7 × 20 + 7 × 6 avec les
20 colonnes en bleu, les 6 en vert et les pointillés entre la 20e et la 21e ;
26 × 30 = 78 × 10 dans un tableau c-d-u où chaque chiffre avance d'un rang ;
26 × 37 posée avec le module `contenu/operations/poser.py`, chaque ligne
annotée « le premier verger » / « le verger voisin » : 182 + 780 = 962),
course solidaire en synthèse (385 × 8 posée avec les retenues 4 et 6 ; barres
à l'échelle 8 tours / 6 tours, les 2 tours de plus en vert = 770 m ; 14 cases
de 4 €, 14 × 2 × 2 = 56 en doublant deux fois). Premier jet refait : 375 × 4
était déjà dans le chapitre 344 (tour passé à 385 m) ; prénoms Lina / Malo
déjà pris ailleurs (Romane / Milo). `figures.py` importe `poser.py` par
`parents[3] / "operations"` : un harnais qui copie `figures.py` ailleurs doit
remplacer ce chemin par le chemin absolu. Les coordonnées passent toutes par
`f2()` (3 décimales), sinon le vérificateur ne les lit pas. La table de
multiplication est ÉCRITE par `tables/table-de-multiplication/generer.py` :
un lien retour s'y pose dans `generer.py` (liées + phrase), puis on relance le
générateur et on compare octet par octet. Liens retour posés dans
multiplication-posee, la fiche multiplications-posees-ce2, la table de
multiplication et problemes-ce2 (avec une phrase, sans reprendre le contexte du
verger : le vérificateur refuse « verger » dans une page liée). Mutation : texte
383 fautes sur 383, dessins 71 sur 71 (`mutation_mce2.py`,
`mutation_fig_mce2.py`, variables `MCE2_TEXTE` et `MCE2_FIGURES`).

`fractions-ce2` (CE2, ordre 3, 2 exercices ; remplace « Reconnaître des
fractions égales », « Comparer des fractions », « Mesurer avec des fractions
d'unité » et « Additionner et soustraire des fractions » de CE2). Feuille de
gommettes (énoncé : 2 rangées de 6 gommettes, la colonne de Capucine et la
rangée d'Elio dessinées sans écrire de fraction ; corrigés : 2/12 « deux
douzièmes », les 6 colonnes de 2 gommettes pour 2/12 = 1/6, puis les deux
feuilles côte à côte, 2/12 < 6/12 donc 1/6 < 1/2), citronnade de la kermesse
en synthèse (fontaine cylindrique graduée en 8 parts égales, robinet et deux
pieds ; 1/2 = 4/8, 3/8 + 4/8 = 7/8, il reste 1/8, puis 4/8 − 1/8 = 3/8 pour
revenir à la moitié). Les 3/8 à rajouter valent ce qu'on a servi le matin :
ce n'est pas une réponse donnée dans l'énoncé (l'après-midi a vidé une moitié,
donc on retrouve le matin) ; le contrôle « sans réponse » de l'énoncé exclut
ce cas en le vérifiant (`ok(A == M)`) et la phrase de résultat l'explique.
CE2 : dénominateurs jusqu'à 12, aucun signe de division. Premier jet refait :
la tablette de chocolat, 3/12 < 4/12, 1/8 < 1/4 et 6/8 − 1/8 étaient déjà dans
les chapitres 352 à 355 ; fractions-cm1 interdit dans ses pages liées les
fractions de sa FAQ et de ses exercices (2/10, 5/10, 8/9, 7/12…). Le
vérificateur refuse toute comparaison ou opération déjà présente dans les
chapitres 352 à 355, les pages liées ou fractions-cm2 (les égalités sont
permises). Liens retour posés dans fractions-cm1, la méthode
calculer-avec-des-fractions, problemes-ce2 et multiplication-ce2 (avec une
phrase). Mutation : texte 376 fautes sur 376, dessins 75 sur 75
(`mutation_fce2.py`, `mutation_fig_fce2.py`, variables `FCE2_TEXTE` et
`FCE2_FIGURES`).

`problemes-ce1` (CE1, ordre 1, 2 exercices ; remplace « Le tout, les parties
et le départ », « Comparer deux quantités », « Résoudre en deux étapes » et
« Grouper et partager » de CE1). Ligne de dominos (énoncé : 12 dominos debout
sur le sol, points dans les deux moitiés, panneaux Ambre en bleu et Timéo en
orange ; corrigés À LA MÊME ÉCHELLE : 64 − 18 = 46 avec le morceau en moins en
pointillés rouges qui finit au bout de la barre d'Ambre, 64 + 46 = 110 bout à
bout, puis 93 tombés + 17 debout et la droite du complément 93 → 100 → 110),
barques du lac en synthèse (énoncé : 8 barques entières sur le lac, places
DANS la coque, ponton qui part du bord, légende « une barque : 4 places » ;
corrigés : les barques deux par deux, 8 + 8 + 8 + 8 = 32 ; 3 promenades de 32
= 96 ; 7 barques de 4 enfants et 1 au ponton). CE1 : nombres jusqu'à 1 000,
multiplications par un nombre d'un chiffre (tables), aucun signe de division.
Le vérificateur refuse tout calcul « propre » à la page (un nombre ≥ 11 qui
n'est pas une dizaine entière) déjà présent dans les chapitres 383 à 386 ou
les pages liées ; les faits des tables (7 × 4) restent permis. Premier jet
refait : « crayon » (exemple de la FAQ) était dans le chapitre 385.

**Piège des fiches (10/12).** Les fiches sont servies sous
`/ressources-gratuites/fiches-a-imprimer/<fiche>/`, pas sous `/fiches/` (le
dossier de contenu) : multiplication-ce2 avait un lien mort, que son
vérificateur exigeait (il refaisait l'adresse à partir du dossier). Les
vérificateurs de multiplication-ce2 et problemes-ce1 passent désormais par
`url_publique()` et refusent `/ressources-gratuites/fiches/`. Les pages des
fiches sont ÉCRITES par `contenu/fiches/generer_fiches.py` : un lien retour
s'y pose dans la table `EXERCICES_LIES` (le lien de multiplication-ce2, posé
à la main, y a été repris). Pour régénérer les pages sans recompiler les PDF :
importer le module, `ICI` vers un dossier temporaire, tirer les séries avec
`random.Random(f"{slug}-{k}")`, appeler `ecrire_page`, comparer octet par
octet (les 6 autres fiches sortent identiques). Contrôle de tout le site :
lire chaque `href` interne de `dist/` et vérifier que la page existe (1 389
pages, 0 lien mort après correction). Liens retour posés dans problemes-ce2,
les fiches d'additions et de soustractions posées de CE1 et la table de
multiplication (par son `generer.py`). Mutation : texte 388 fautes sur 388,
dessins 99 sur 99 (`mutation_pce1.py`, `mutation_fig_pce1.py`, variables
`PCE1_TEXTE` et `PCE1_FIGURES`).

`nombres-jusqu-a-1000-ce1` (CE1, ordre 2, 2 exercices ; remplace « Lire et
écrire jusqu'à 1 000 », « Décomposer et échanger » et « Comparer et placer
jusqu'à 1 000 » de CE1). **Piège des adresses** : dans le catalogue, ces
chapitres s'écrivent `ce1/lire-et-ecrire-jusqu-a-1-000` et
`ce1/comparer-et-placer-jusqu-a-1-000` (avec « jusqu-a »), alors que leurs
dossiers du chantier s'écrivent `370_lire-et-ecrire-jusqua-1-000` : prendre
la clé dans le catalogue (`lireInstantane()` de
`scripts/ressources/instantane.mjs`), jamais dans le nom du dossier ; sinon la
génération s'arrête sur « chapitre lié inconnu ». Bûchettes de la classe
(énoncé : 7 cartons de 100, 4 fagots de 10 bûchettes sous un élastique, 6
bûchettes seules, au code couleur du CE1 : centaines en orange, dizaines en
bleu, unités en vert ; corrigés : tableau des centaines, des dizaines et des
unités avec le matériel dans chaque colonne et « sept-cent-quarante-six » en
trois couleurs ; le carton ouvert devient 10 fagots, 6 cartons et 14 fagots ;
746 < 764 avec le cadre vert sur les dizaines). Tombola de la kermesse en
synthèse (affiche : droite de 800 à 900 graduée de 10 en 10, lettres A, B, C,
billets 856, 865, 586, 805 ; corrigés : toutes les graduations écrites, zoom
de 850 à 860 graduée de 1 en 1 avec 4 sauts de « +1 », billets rangés aux
chiffres colorés). Le vérificateur LIT les numéros A, B et C SUR LE DESSIN
(graduation visée par la flèche de chaque lettre), puis les compare aux
réponses ; il compte chaque bûchette de chaque fagot (10 sous chaque
élastique) ; il refait les nombres en lettres avec sa propre fonction
(orthographe rectifiée, « cents » seulement en fin de nombre), relit toute
suite de mots-nombres de la page et de la FAQ, et la compare à celle de
`figures.py` pour 0 à 1 000. Liens retour : problemes-ce1 (à la main), fiche
d'additions posées de CE1 (`EXERCICES_LIES` de `generer_fiches.py`, une entrée
par ligne : le vérificateur cherche la page sur la ligne de la fiche), tableau
des nombres de 1 à 100 (par son `generer.py`, exécuté dans une copie du
dossier pour ne pas réécrire les PDF de `public/` ; ce `formulaire.md` est
suivi en CRLF par git, il le reste). Mutation : texte 405 fautes sur 405, avec
le dernier mot de chaque nombre en lettres changé ; dessins 80 sur 80 (la
faute manquée au premier passage, un élastique étiré sur la moitié du fagot,
a fait ajouter : élastique fin, autour du milieu, et coins des rectangles
remis dans l'ordre avant tout contrôle) (`mutation_n1000.py`,
`mutation_fig_n1000.py`, variables `N1000_TEXTE` et `N1000_FIGURES`).

`monnaie-ce1` (CE1, ordre 3, 2 exercices ; remplace « Euros, centimes et prix
à virgule » de CE1, clé `ce1/euros-centimes-et-prix-a-virgule`). **Pièces et
billets à leur vraie taille** : diamètres officiels des 8 pièces en euros et
formats des billets, à la même échelle dans toutes les figures (`MM` de
`figures.py`) ; 1, 2 et 5 centimes cuivrés, 10, 20 et 50 centimes dorés, 1 €
argent autour d'un cœur doré, 2 € l'inverse. **Teintes claires** : l'or foncé
(E5C766) était pris pour un trait sous le texte par le détecteur de
chevauchements ; or F3DD8E, cuivre F0C3A3, argent D9DDE3, valeur en 6,5 pt
sans marge. **« € » collé au nombre** : `$5$` + espace insécable + `€` dans le
texte et la FAQ (aucune autre page ne le faisait ; le rendu est vérifié sur
téléphone), espaces ordinaires dans les textes des images. **Tous les calculs
en centimes** (aucun calcul sur des nombres à virgule en CE1). Prix choisis
par programme (`prix_libres.py` du brouillon) : 110, 125, 265, 385 et 1,15 €
étaient déjà dans le chapitre 392, son quiz ou les pages liées ; reste
croissant 1,05 € (le 0 donne l'erreur fréquente « 1 € 50 »), brioche 1,70 €,
billet de 5 €, monnaie 2,25 € = 2 € + 20 c + 5 c. Tirelire de Maëlle (billet
de 5 €, 2 × 2 €, 50 c, 2 × 20 c, 5 c ; corrigés : euros et centimes sous deux
accolades, barre de 9 blocs de 100 et un bloc de 95 à l'échelle, droite de
990 à 1 000 avec 5 sauts de « +1 » pour le puzzle à 10 €). Boulangerie en
synthèse (comptoir, étiquettes au-dessus du croissant et de la brioche ;
barre 105 + 170 à l'échelle ; droite 275 → 300 → 500 à l'échelle ; les 3
pièces rendues). Le vérificateur lit chaque pièce dessinée (valeur, rayon,
couleurs, cœur dessiné par-dessus, aucune pièce qui en touche une autre ou un
billet), recalcule la monnaie de deux façons (plus grosse pièce d'abord, et
toutes les façons de payer) et ne regarde, pour une accolade, que la rangée
posée juste dessus. Liens retour : nombres-jusqu-a-1000-ce1 et problemes-ce1
(à la main ; le mot « billet » a été retiré des contextes propres du
vérificateur des nombres, ses billets de tombola restant repérés par
« tombola »), fiche de soustractions posées de CE1 (`EXERCICES_LIES`,
régénérée dans une copie du dossier). Mutation : texte 520 fautes sur 520
(avec l'espace insécable avant « € » et la virgule `{,}` abîmées), dessins
63 sur 63 (`mutation_mon.py`, `mutation_fig_mon.py`, variables `MON_TEXTE` et
`MON_FIGURES`).

`identites-remarquables-seconde` (2nde, ordre 5 ; 1re page de la série du
10/12 « les thèmes les plus cherchés, SEO et IA au mieux »). Développer,
factoriser, résoudre en factorisant, puis deux carrés sur un segment (type
contrôle, aire minimale). Le vérificateur (2 138 contrôles) refait chaque
développement avec sympy et mesure chaque cote des figures à l'échelle.
Mutation : dessins 31 sur 31 ; texte, les 361 fautes manquées au premier
passage sont toutes trouvées après ajout de phrases épinglées refaites à
partir des données (`mutation_ir.py`, `mutation_fig_ir.py`, variables
`IR_TEXTE` et `IR_FIGURES`).

`equations-differentielles-terminale` (Terminale, ordre 8 ; remplace le
chapitre `terminale/equations-differentielles`). y′ = ay et y′ = ay + b, second
membre affine, croissance d'une truite, chute d'un parachutiste (type bac).
Familles de courbes tracées avec leur condition initiale, asymptotes et
solutions constantes ; le vérificateur (3 591 contrôles) dérive chaque solution
avec sympy et relit chaque phrase de résultat dans un bloc « phrases
épinglées » construit à partir des données (fonction `epingle`, une seule
occurrence exigée). Mutation : texte 1 408 sur 1 408, dessins 60 sur 60
(`mutation_ed.py`, `mutation_fig_ed.py`, variables `ED_TEXTE`, `ED_FIGURES`,
`ED_ARRET=1` pour s'arrêter à la première faute et aller plus vite).

`denombrement-terminale` (Terminale, ordre 9 ; remplace le chapitre
`terminale/combinatoire-et-denombrement`, dont l'ancienne adresse est
redirigée vers elle). Playlist de Jade (13⁴, 13!, 13 × 12 × 11, 3 parmi 13),
pizzeria (combinaisons avec conditions, 2¹¹ parties), cinéma (Inès et Malik
côte à côte : bloc, complémentaire, 12!/3!), jeu de tirage type bac (5 parmi
49 et 1 parmi 10, loi binomiale, plus petit n par le logarithme). Schéma de
méthode en arbre (l'ordre compte-t-il ? un élément peut-il revenir ?) dans
l'énoncé de l'exercice 1. Le vérificateur (2 203 contrôles) **recompte chaque
réponse par énumération** (itertools, dont les 9! placements un par un), relit
toute relation écrite (factorielles, k parmi n, produits avec « ⋯ »,
équivalences), et **réécrit à partir des données de la page la liste
complète des textes de chaque schéma** (dictionnaire `ATTENDU`) : c'est ce
contrôle qui a trouvé 35 fautes de dessin d'abord manquées. Il vérifie aussi
que chaque accolade couvre exactement les parts de la barre qu'elle nomme, que
chaque flèche oui / non de l'arbre va de la bonne question à la bonne formule,
et que le cadre « le bloc » n'entoure que deux sièges ; ce dernier contrôle a
trouvé un vrai défaut (cadre posé sur le bord du siège voisin : pas des sièges
porté de 0,78 à 0,84 cm). Liens retour : formulaire de combinatoire (liées) et
loi-binomiale-terminale (liées + une phrase). Mutation : texte 970 sur 970,
dessins 119 sur 119 (`mutation_dn.py`, `mutation_fig_dn.py`, variables
`DN_TEXTE`, `DN_FIGURES`, `DN_ARRET`). Le premier passage du texte n'en
voyait que 770 : les 200 manquées étaient surtout dans les **textes des
images** (alt) et les phrases des méthodes et des énoncés. Remède : chaque alt
est réécrit en entier à partir des données (liste `ALTS`), chaque phrase de
méthode et d'énoncé est épinglée, et la FAQ est comparée mot pour mot. Une
boucle sans borne (plus petit n) a bloqué un passage : toujours borner ces
boucles (`range(1, 10 ** 5)`), une faute ne doit jamais faire tourner le
vérificateur sans fin.

`exponentielle-premiere` (1re, ordre 6 ; remplace le chapitre
`premiere/fonction-exponentielle`). Propriétés, équation e^(4x − 7) = e^(x + 8)
et inéquation e^(x² − 4x) ≤ e¹², étude de (5 − 2x)eˣ (dérivée d'un produit,
maximum, tangente, signe), lumière sous l'eau E(x) = 100e^(−0,15x) (dérivée de
e^(kx), suite géométrique, seuil par boucle), recharge d'une batterie type bac
f(t) = 100 − 80e^(−0,05t). Les données de l'exercice 1 ont été changées en
cours de route : e^(3x − 1), e^(x + 2) et le trinôme x² − 2x − 3 étaient déjà
dans le chapitre 182 ou dans derivation-premiere ; le vérificateur cherche
désormais les exemples et les contextes de la page dans les pages liées, le
sujet de bac et les fichiers du chapitre 182 (en ignorant commentaires et
notices des `figures.py`). Mutation : texte 1 258 sur 1 258, dessins 135 sur
135 (`mutation_ep.py`, `mutation_fig_ep.py`). Vérificateur (2 617 contrôles) : chaque
relation recalculée en valeurs exactes, chaque équation ou inéquation avec
exactement l'ensemble de solutions attendu, tableaux refaits, programmes Python
exécutés (et la condition fausse de l'erreur fréquente aussi), chaque phrase et
chaque texte d'image refaits à partir des données, et **le dessin relu dans le
code TikZ lui-même** (points `\pnt`, pointillés `\guides`, intervalle `\sol`,
coordonnées des courbes, place de chaque étiquette, rectangles des barres,
remplissage de la batterie, échelle du lac), pas seulement dans ce que le
programme des figures dit avoir dessiné. Pièges de cette page : (1) les quatre
`[FIN_CORRECTION]` manquaient et seul `generer.mjs` l'a vu (« ne vont pas par
paires ») : le vérificateur contrôle maintenant les paires ; (2) onze formules
rétrécies sur téléphone : une chaîne longue s'écrit `&(2x + 7) + (3x - 5) \\`
puis `&= …` ligne par ligne, et le trinôme du tableau à 4 valeurs est nommé
`p(x)` ; (3) un code en ligne de 39 caractères dans une erreur fréquente
(`while 100 - 80 * exp(-0.05 * t) >= 90:`) sortait de l'écran à 360 px :
ne garder en ligne que des bouts courts (« `>= 90` » au lieu de `< 90`).
**Lancer `generer.mjs`, le contrôle téléphone et les captures AVANT les tests
de mutation** : chaque retouche de la page oblige à les relancer. Liens
retour : formulaire exponentielle et logarithme, derivation-premiere,
suites-premiere (liées) et exponentielle-terminale (liées + une phrase).
Variables du test de mutation : `EP_TEXTE`, `EP_FIGURES`, `EP_ARRET`.
**Une faute qui fait planter `figures.py` (« aucune place libre », « hors du
cadre ») doit sortir en `ERREUR` propre** : entourer `import figures` d'un
`try/except Exception` qui appelle `ok(False, …)` puis `fin_si_erreur()`,
sinon le test de mutation la compte comme manquée (7 cas sur 135 ici).

`trigonometrie-premiere` (1re, ordre 7 ; remplace le chapitre
`premiere/fonctions-trigonometriques`, la dernière page de maths de la série :
consigne du 11/12, on passe ensuite à la physique-chimie). Radians, longueur
d'arc et points images, valeurs remarquables et angles associés, équations
cos x = a et sin x = a sur le cercle, horloge d'une gare type bac.
Vérificateur : 3 043 contrôles (égalités exactes, ensembles de solutions des
équations et inéquations, arrondis, 22 figures mesurées). Mutation : texte
1 448 sur 1 448, dessins 148 sur 148 (`mutation_tp.py`,
`mutation_fig_tp.py`). Piège de cette page : sur téléphone, deux fractions
`\dfrac` en ligne sur deux lignes qui se suivent se touchaient (le
dénominateur de l'une sur le numérateur de l'autre). Remède commun à toutes
les pages, dans `ressources.css` : `mjx-container[jax="SVG"]:not([display="true"]) > svg { margin-block: 3px; }`,
qui n'agrandit l'interligne que si la formule dépasse la hauteur de la ligne.
Liens retour : formulaire de trigonométrie, Pythagore-Thalès-trigonométrie,
produit scalaire (liées), trigonometrie-3e et produit-scalaire-premiere.

**Texte sur un aplat foncé = texte sur un trait.** Le détecteur de
chevauchements de `figures_livre.py` traite comme un trait tout fond dont la
luminance est sous 200 : otNavy!35, otMuted!40 ou otOrange!75 sous un nombre
font refuser la figure. Prendre des teintes claires (otNavy!15, otMuted!20,
otGreen!35, otOrange jusqu'à 40) et n'écrire le nombre dans une part de barre
que si elle est assez large (sinon dans la légende). Largeur des textes des
schémas : compter environ 0,2 cm par caractère.

**Exercices corrigés de physique-chimie : une rubrique à part** (consigne du
11/12 : « même principe que les exercices corrigés de maths, ne pas prendre
les formulaires »). Dossier `contenu/exercices-corriges-physique-chimie/<slug>/`,
adresse `/ressources-gratuites/exercices-corriges-physique-chimie/<slug>/`,
`RUBRIQUES.exercicesPC` dans `formulaires.mjs` (drapeau `exercices: true`,
comme `RUBRIQUES.exercices` : ligne « abonnement » sous chaque correction,
recherche d'une notion et choix de la classe sur la page de la rubrique,
bloc par classe sur l'accueil, carte dans « Toutes les ressources »). Slug
`<sujet>-<classe>` comme en maths (`loi-d-ohm-4e`) ; champ `section` = classe
(`terminale`, `premiere`, `seconde`, `3e`, `4e`, `5e` ; le supérieur a ses propres rubriques, voir § 13) ; `theme`
= « 4e · Loi d’Ohm » (la partie après « · » est le nom affiché sur
l'accueil) ; `titreCourt` sans « (exercices) ». La rubrique « Physique-chimie »
(`contenu/physique-chimie/`) ne garde QUE les formulaires, le tableau
périodique et les unités, en trois parties (`physique-chimie`, `physique`,
`chimie`). Une page déplacée garde ses anciennes adresses dans le champ
`anciennesAdresses` : `generer.mjs` y écrit une page de renvoi (noindex +
canonical + refresh). Les 3 premières pages ont été déplacées le 11/12 :
`loi-d-ohm-exercices-corriges` → `loi-d-ohm-4e`,
`tableau-d-avancement-exercices-corriges` → `tableau-d-avancement-premiere`,
`electrochimie-corrosion-exercices-corriges` → `electrochimie-corrosion`
(table `FICHES_PC` de `retraits.mjs` mise à jour : elle cherche dans les deux
rubriques). **Instantanés de la
vitrine** : `instantanes.mjs` a besoin du serveur local (sinon les tarifs sont
dégradés) ; sans lui, ne pas garder son résultat et corriger les JSON de
`contenu/vitrine/` à la main.

`exercices-corriges-physique-chimie/masse-volumique-4e` (4e, ordre 5 ; 1re page
NOUVELLE de la rubrique, le 11/12 ; remplace le chapitre `4e/la-masse-volumique`,
redirigé par l'entrée `'masse-volumique-4e'` de `FICHES_PC`). Sirop d'érable,
lait et miel (ρ, m, V), cylindre de métal identifié par déplacement d'eau,
colonne grenadine-eau-huile et quatre objets, marée noire en synthèse (volume,
aire de la nappe, cuves). Vérificateur (1 946 contrôles) : chaque relation
relue avec ses unités (g, kg, t, mL, L, cm³, m³, mm, km², g/mL, g/cm³, kg/L,
kg/m³) ; **les grandeurs nommées prennent leur valeur question par question**
(`VALEURS` : « V = V_2 − V_1 », « m = 330 g » sont recalculés) ; **chaque
nombre écrit dans un exercice doit être une donnée, un résultat ou une
conversion de cet exercice, avec la même unité** (inventaire `NOMBRES`) ;
groupes de chiffres « 1\,000 » contrôlés ; textes des images (`ALTS`) et des
schémas (`TEXTES`) réécrits à partir des données ; FAQ mot pour mot. Dessins
mesurés : niveaux lus au bas du ménisque sur les graduations dessinées et
traits de lecture à ce niveau, éprouvette et cylindre à la même échelle,
couches de 100 mL dans un verre de 6 cm, objets à l'échelle du verre (perles,
bouchon, écrou hexagonal percé) enfoncés selon le rapport des masses
volumiques, cubes en perspective cavalière (coefficient 0,5), traits de rappel
partis de l'objet désigné. Valeurs prises dans le tableau des masses
volumiques du site, relu par le vérificateur (huile 0,92, acier 7 850, plomb
11 340 ; ce tableau écrit ses nombres avec des espaces fines U+202F).
Mutation : texte 802 sur 802, dessins 145 sur 145 (`mutation_mv.py`,
`mutation_fig_mv.py`, variables `MV_TEXTE`, `MV_FIGURES`, `MV_ARRET`) ; le
premier passage n'en trouvait que 585 et 88 : l'inventaire des nombres, les
valeurs des grandeurs nommées et les textes des schémas ont fait le reste.
Une échelle changée partout à la fois redonne un dessin juste : ces
changements ne sont pas des fautes et ne sont pas comptés. Piège : les
`generer.py` des pages de physique-chimie n'écrivaient pas le champ `section`
(la génération refuse alors la page) ; il est ajouté aux six. Liens retour :
tableau des masses volumiques (liées + une phrase, dans son `generer.py`) et
formules de physique-chimie du brevet (liées + une phrase).

`exercices-corriges-physique-chimie/quantite-de-matiere-seconde` (Seconde,
ordre 8, le 11/12 ; remplace le chapitre `seconde/compter-les-entites-la-mole`,
retiré de l'entrée `'quantite-de-matiere-concentration'` de `FICHES_PC` et
redirigé par sa propre entrée). Programme de Seconde **sans masse molaire** :
masse d'une entité (somme des atomes), N = m/m_entité en kg, n = N/N_A, puis
N = n × N_A et m = N × m_entité ; « masse d'une mole » = N_A × m_entité.
Acétone et ion Cu²⁺ (électrons négligeables), ballon de 1,60 g d'hélium
(0,400 mol, une mole = 4,00 g), bracelet en argent 925 (12,0 % des atomes sont
du cuivre pour 7,5 % de la masse), type bac sur un comprimé de vitamine C
(500 mg contre 5 verres de jus d'orange). Masses des atomes = masse molaire × u
à 0,5 % près, mêmes valeurs que le chapitre 503 du site. Vérificateur
(2 373 contrôles) : **écriture scientifique lue exactement** (« 2,41 × 10²³ »
devient un nombre et le pas de son dernier chiffre), unités kg, g, mg, mol,
mol⁻¹, mL, % ; une grandeur nommée face à un calcul sans unité est comparée
dans l'unité où elle est donnée (« 2 m_e = 2 × 9,11 × 10⁻³¹ ») ; modèle de
l'acétone mesuré (atomes, liaisons d'un centre à l'autre, valences C 4, O 2,
H 1, longueurs C–C/C=O/C–H dans les proportions réelles, 120°, symétrie),
loupes tangentes, solution neutre (3 Cu²⁺, 3 SO₄²⁻), ion plus petit que
l'atome, barres et axes à l'échelle, calculs en chaîne sur une colonne.
Mutation : texte 1 550 sur 1 550, dessins 133 sur 133 (`mutation_qm.py`,
`mutation_fig_qm.py`, variables `QM_TEXTE`, `QM_FIGURES`, `QM_ARRET`).
Pièges : « , soit » est lu comme « = » (ne jamais l'écrire entre deux valeurs
différentes, ni « argent 925, soit 92,5 % ») ; jamais « 1 mol = 6,02 × 10²³ »
mais « 1 mol : 6,02 × 10²³ atomes » ; sur téléphone, une chaîne « a = b = c »
avec deux puissances de 10 dépasse : la couper en `aligned` (`&m = …` seul
sur la première ligne). Le détecteur de chevauchement compte comme trait tout
fond plus sombre que 200 : fonds des barres éclaircis, pas de lettres dans les
boules des atomes (légende de couleurs à côté). Liens retour : formulaire de
la quantité de matière (liées + une phrase dans la partie V).

`exercices-corriges-physique-chimie/vitesse-4e` (4e et 3e, ordre 6, le 11/12 ;
remplace les chapitres « décrire un mouvement » de 5e, 4e et 3e, redirigés par
l'entrée `'vitesse-4e'` de `retraits.mjs`). Cross de 3 × 900 m en 15 min
(3 m/s = 10,8 km/h, amie à 9 km/h : 18 min), chronophotographie d'une voiture
radiocommandée (11 positions toutes les 0,5 s : accéléré M0→M3, uniforme
M3→M7 à 1,6 m/s, ralenti M7→M10, moyenne 1,12 m/s), graphique distance-temps
de rollers avec pause (15 km/h, 12 km/h, moyenne 11 km/h ≠ moyenne des
vitesses), type brevet sur la traversée de la Manche à la nage (33 km en ligne
droite, 44 km sur la trajectoire en S, 6 h 00 → 19 h 20 = 40/3 h, 3,3 km/h).
Carte à l'échelle : direction réelle Douvres → cap Gris-Nez (−53°), trajectoire
en deux arcs de Bézier dont l'écart est cherché par dichotomie pour mesurer
44 km à 0,5 % près, contrôlée en mer et coupant une fois la ligne droite.
Vérificateur (2 911 contrôles) : unités m, km, s, min, h, m/s, km/h ; une durée
« 13 h 20 min » est lue comme 13 h + 20 min ; noms des positions « de M_a à
M_b » limités à l'ensemble et aux phases ; indices des grandeurs (d₂, t₂, v₁,
v₂) connus même dans une fraction ; aiguille du chronomètre, grandes
graduations aux quarts d'heure, sens de la course, deux instants (mobiles côte
à côte, repère fixe immobile), règle et barres à l'échelle, graphique (lectures,
triangle, droite moyenne), frise, flèche de la vignette. Mutation : texte 928
sur 928, dessins 167 sur 167 (`mutation_vt.py`, `mutation_fig_vt.py`,
variables `VT_TEXTE`, `VT_FIGURES`, `VT_ARRET`). Pièges : un nombre nu dans un
résultat (« entre $20$ et $30$ min ») est refusé : écrire l'unité deux fois ;
« , soit » entre « 19 h 20 » et « 13 h 20 min » est faux (heure ≠ durée) ;
sur le graphique, les annotations passent sous l'axe (cotes) car le
quadrillage renforcé par la règle de lisibilité gêne les étiquettes ; les deux
égalités « d₂ = … » et « t₂ = … » sur une seule ligne dépassent sur
téléphone : deux blocs.
Liens retour : formules de physique-chimie du brevet (liées + une phrase avant
la partie IV).

`exercices-corriges-physique-chimie/poids-et-masse-3e` (3e, ordre 7, le 11/12 ;
remplace les chapitres « gravitation et poids » de 3e et « actions mécaniques,
forces et poids » de 4e, redirigés par l'entrée `'poids-et-masse-3e'` de
`retraits.mjs`). Citrouille géante de 612 kg (P = 5 997,6 N ≈ 6 000 N, flèche
de 3 cm à 1 cm pour 2 000 N, deuxième citrouille 3 920 N → 400 kg), pots de
confiture (5 mesures alignées, quotients ≈ 9,8 N/kg, pot de 1,10 kg → 10,78 N
au-delà d'un dynamomètre de 10 N), boules de pétanque de 0,700 kg à 10 cm
(F ≈ 3,3 × 10⁻⁹ N, poids 6,86 N ≈ 2,1 × 10⁹ fois plus grand, attraction de la
Terre ≈ 6,87 N ≈ poids, à 20 cm F ÷ 4), type brevet sur la sonde Huygens posée
sur Titan le 14 janvier 2005 (318 kg, 3 116,4 N et 429,3 N, rapport ≈ 7,3,
g retrouvé par la loi de la gravitation ≈ 1,35 N/kg, Saturne–Titan
≈ 3,4 × 10²¹ N). Données réelles relues à 0,5 % près (NASA, ESA). Vérificateur
(2 980 contrôles) : unités kg, N, m, cm, km, N/kg, N·m²/kg², kg², m² ;
écriture scientifique lue comme un nombre ; un « ≈ » suivi d'un calcul fait
sur des valeurs arrondies a pour tolérance la somme des demi-pas relatifs de
ses nombres ; renvois « document 1 » vérifiés ; la distance toujours au carré ;
poids depuis G, verticaux, vers le bas, à l'échelle ; croix du graphique, droite
par l'origine, échelle des puissances de dix ; anneaux de Saturne devant et
derrière la planète. Mutation : texte 981 sur 981, dessins 114 sur 114
(`mutation_pm.py`, `mutation_fig_pm.py`, variables `PM_TEXTE`, `PM_FIGURES`,
`PM_ARRET`). Pièges : « m² » écrit après la formule (hors `$…$`) doit être lu
comme une unité ; dès qu'une valeur arrondie est réutilisée, écrire « ≈ » et
non « = » ; l'écriture scientifique dans une fraction dépasse sur téléphone :
blocs `aligned` avec une ligne `&\quad \times …` ; des prénoms (Sacha, Malo,
Jade) et des situations déjà prises par les chapitres 522, 524, 526, 540 :
chercher chaque prénom dans les chapitres de physique-chimie avant de l'écrire ;
« P = m × 9,8 » mélange un nombre et une grandeur : écrire « il vaut 9,8 N/kg,
et P = m × g ». Liens retour : formules de physique-chimie du brevet (liées
+ une phrase à la fin de la partie VI).

`exercices-corriges-physique-chimie/energie-cinetique-3e` (3e, ordre 11, le
11/12 ; remplace le chapitre « énergie cinétique et sécurité routière » de 3e,
redirigé par l'entrée `'energie-cinetique-3e'` de `retraits.mjs`). Tir au hockey
sur glace (palet de 160 g à 108 km/h = 30 m/s → 72 J, passe à 15 m/s → 18 J,
4 fois moins, 50 J → 25 m/s = 90 km/h), noix de 10 g lâchée par une corneille
à 10 m (Ep 0,98 J → Ec 0,98 J, 14 m/s ; à mi-hauteur 0,49 J + 0,49 J ; vitesse
double → hauteur 40 m), TER de 150 t à 108 km/h devant un tracteur sur un
passage à niveau à 500 m (Ec = 67 500 000 J, 100 fois une voiture de
1 500 kg ; réaction 30 m ; tableau de freinage d_F = (v ÷ 3,6)², 900 m ; arrêt
930 m > 500 m), type brevet sur le record du monde de ski de vitesse (255,5 km/h
le 22 mars 2023 à Vars ≈ 71,0 m/s, 100 kg, Ec ≈ 252 000 J, Ep perdue
392 000 J, ≈ 140 000 J en énergie thermique). Données réelles relues (masse
d'un palet 156 à 170 g, record homologué). Vérificateur (4 924 contrôles) :
unités kg, g, t, m, km, s, J, m/s, km/h, N/kg ; racines carrées exactes ou
approchées (`racines()`, `rac()`) ; ½ et `\sqrt{}` lus par `norm` ; tolérance
des « ≈ » pondérée par l'exposant ; v toujours au carré ; d_R = v × t_R ;
palet sur la glace, barres et courbe à l'échelle, hauteurs de la noix à
l'échelle, barres empilées où Em reste la même, roues sur les rails, 100
carrés contre 1, train de 60 m à la même échelle que d_R, skieur parallèle à
la pente. Mutation : texte 936 sur 936, dessins 132 sur 132 (`mutation_ec.py`,
`mutation_fig_ec.py`, variables `EC_TEXTE`, `EC_FIGURES`, `EC_ARRET`). Pièges :
« 81 km/h = 81 ÷ 3,6 » est refusé (un nombre avec unité égalé à un nombre nu) :
écrire la division d'abord ou « c'est-à-dire à » ; la question de FAQ
« Comment convertir des km/h en m/s ? » existait déjà sur 3 pages : remplacée
par « Quelle est l'unité de l'énergie cinétique ? » ; les 100 carrés de la
comparaison train–voiture sont en `otInk!70` (couleur à autoriser dans le
contrôle) ; étiquettes du schéma du passage à niveau à la taille du texte et
décalées pour ne pas toucher les cotes. Liens retour : formules de
physique-chimie du brevet (liées + une phrase dans la partie VII).

`exercices-corriges-physique-chimie/dilution-seconde` (Seconde, ordre 12, le
11/12 ; remplace le chapitre « solutions aqueuses » de Seconde, redirigé par
l'entrée `'dilution-seconde'` de `retraits.mjs`, retirée de l'entrée
`quantite-de-matiere-concentration`). Engrais liquide à 60 g/L dans un
arrosoir (bouchon de 5 mL dans 1,5 L → 0,20 g/L, facteur 300 ; semis à
0,080 g/L → 2 mL), bleu de méthylène 60,0 → 2,40 mg/L dans une fiole de
250,0 mL (F = 25, pipette jaugée de 10,0 mL ; protocole A–F à remettre dans
l'ordre D B F E A C), fluorescéine diluée au dixième de proche en proche
(S₁ à S₅, seuil de visibilité 0,020 mg/L, plus petite pipette 1,0 mL), type bac
sur la fontaine à soda (1 volume de sirop à 630 g/L pour 5 volumes d'eau
→ 105 g/L, 42 g de sucres dans 400 mL contre 50 g pour l'OMS, cible 70 g/L
→ 8 volumes d'eau, sirop dilué 9 fois).
Vérificateur (4 587 contrôles) : unités g/L et mg/L, « % » lu comme « /100 »,
indices `C_0`, `S_{1}` et ₀–₉ ramenés à `C0`, `S1` ; C₀ × V₀ = C₁ × V₁ toujours
dans cet ordre, jamais F = C₁/C₀ ; méthodes, titres d'étapes et questions figés
mot pour mot (sans cela 42 mutations passaient) ; verrerie à l'échelle (volume
d'une pipette ∝ rx²·ry, d'une fiole ∝ r³, à 8 % près), 300 cases dont une verte,
axes logarithmiques à pas constant, barres de sucre à 0,12 cm par gramme.
Mutation : texte 1 074 sur 1 074, dessins 123 sur 123 (`mutation_dl.py`,
`mutation_fig_dl.py`, variables `DL_TEXTE`, `DL_FIGURES`, `DL_ARRET` ; les
constantes d'échelle ne sont pas mutées, un changement d'échelle cohérent
donne une figure juste). Pièges : les 10 cases de la dilution au dixième
étaient dessinées de 2 c de haut tous les c, elles se chevauchaient et la case
du haut dépassait la cote de la fiole (vu seulement à la relecture de la
figure agrandie : dessiner de vrais rectangles de hauteur c) ; le bouchon et
l'arrosoir ne sont pas à l'échelle : écrire « sans échelle » ; « V₀ = C₁ × V₁ ÷ C₀
= … L » sur une ligne était réduite à 85 % sur téléphone : passer en
`aligned`. Liens retour : quantité de matière et concentration (liées + une
phrase dans la partie III).

`exercices-corriges-physique-chimie/refraction-snell-descartes-seconde`
(Seconde, ordre 14 car 13 est pris par l'électrochimie, le 11/12 ; remplace le
chapitre `seconde/refraction-et-dispersion`, redirigé par `retraits.mjs`).
Sculpture de glace (n = 1,31, faisceau à 35° de la surface → i₁ = 55°, r = 55°,
i₂ ≈ 38,7°, v ≈ 2,29 × 10⁸ m/s, 22,9 cm en 1 ns contre 30,0), verres de
lunettes amincis (5 mesures au disque gradué, quotients sin i₁ / sin i₂ de 1,66
à 1,68, n = 1,67 parmi 1,50 / 1,60 / 1,67 / 1,74 ; à 70° : 38,8° pour le verre
standard contre 34,0°), lustre en cristal (pampille, 1,555 pour le rouge,
1,580 pour le violet, 60° → 33,8° et 33,2°, écart 0,6°, lame à faces
parallèles), type bac sur la table de Ptolémée (vers l'an 150, 8 lignes ; à
70° la loi donne 45,0° contre 45,5°, à 80° 47,8° contre 50°, soit un indice
apparent de 1,29 ; écarts qui diminuent exactement de 0,5°).
Vérificateur (4 710 contrôles) : sin et sin⁻¹ calculés en degrés si l'angle
porte « ° », en radians sinon ; un angle tiré d'un sinus arrondi garde
l'incertitude de cet arrondi et doit avoir le même arrondi que l'angle exact ;
chaque rayon mesuré à son angle de la normale, du bon côté ; arcs de la
normale au rayon ; texte de chaque arc sur sa bissectrice ou au bout de l'arc,
de sa couleur ; « I » contre le point d'incidence ; graduations et nombres des
axes à l'échelle ; noms et valeurs contre leur barre (sans ces contrôles de
place, 11 fautes de dessin passaient) ; angle d'incidence toujours noté i₁, de
réfraction i₂ (i_R, i_V en exercice 3), en-têtes des tableaux figés.
Mutation : texte 1 168 sur 1 168, dessins 72 sur 72 (`mutation_rf.py`,
`mutation_fig_rf.py`, variables `RF_TEXTE`, `RF_FIGURES`, `RF_ARRET`).
Pièges : le chapitre 513 du site calcule déjà 45° → 28,1°, 50° → 35,2°, et son
programme Python 20/40/60/80° → 14,9 / 28,9 / 40,6 / 47,8° ; il raconte aussi
Ibn Sahl, Snell et Descartes : angles passés à 70°, histoire retirée du
document (47,8° gardé : une valeur de la loi dans un autre contexte) ; le
contrôle des classes prenait « vitesse-4e » dans l'adresse d'un lien et
« Première ligne » de la table ; la courbe de la loi était confondue avec le
trait de sa légende. Liens retour : unités SI et constantes (liées + une phrase
dans la partie V, écrite dans `generer.py`, puis page régénérée).

`exercices-corriges-physique-chimie/lentille-convergente-seconde`
(Seconde, ordre 15, le 11/12 ; remplace le chapitre
`seconde/lentilles-minces-et-vision`, redirigé par `retraits.mjs`). Lentille
de Fresnel d'un phare (f′ = 920 mm, dessin 1 cm pour 30 cm, FF′ = 1,84 m,
lampe en F → faisceau parallèle, Soleil concentré sur la lampe, sixième ordre
150 mm, quotient 6,1), flamme d'escape game sur quadrillage (un carreau pour
2,5 cm : f′ = 6, OA = 10, AB = 2 carreaux → A′ à 15 carreaux, B′ 3 sous l'axe,
37,5 cm et 7,5 cm, γ = −1,5 par les deux quotients), œil qui accommode
(modèle de l'œil réduit 17 mm, éolienne de 200 m à 10 km → 0,34 mm,
coccinelle de 8,0 mm à 20 cm → 0,68 mm, f′ = 17 × 200 / 217 ≈ 15,7 mm par
Thalès en F′), type bac sur la Lune à la grande lunette de Meudon (83 cm,
f′ = 16,23 m, données de l'Observatoire de Paris ; 3 474 km et 384 400 km comme
la page des unités SI ; image de 14,7 cm sur une plaque 18 × 24, 0,15 mm sur
la rétine, 955 fois plus grande, γ ≈ −4,2 × 10⁻⁸, pôle Nord en bas).
Programme de Seconde : ni relation de conjugaison ni vergence dans la page
(contrôlé) ; la position de l'image est recalculée par la relation de
conjugaison dans le vérificateur seulement.
Vérificateur (3 632 contrôles) : mesures algébriques surlignées (barOA, γ)
lues comme grandeurs ; chaque rayon particulier vérifié (par O aligné, parallèle
puis par F′, par F puis parallèle), image au croisement, nœuds du quadrillage,
foyers à la distance focale à l'échelle, une flèche au milieu de chaque rayon,
cotes de bout en bout avec leur texte contre le milieu, énoncés sans réponse.
Mutation : texte 609 sur 609, dessins 76 sur 76 (`mutation_lc.py`,
`mutation_fig_lc.py`). Pièges : le chapitre 514 fait lire un livre à 25 cm
(lettres de 3,0 mm, 15,9 mm) : la lettre de la première version a été remplacée
par la coccinelle ; « lunettes » (de vue) est interdit, d'où « deuxième plus
grande lunette astronomique du monde » (en 1893) ; « convergence » contenait
« vergence » et « 35 minutes » l'exemple « 35 cm » de la FAQ (contrôles
corrigés) ; le phare du chapitre 532 n'est qu'un exemple de signal lumineux.
Lien retour : réfraction (liées + une phrase après le paragraphe des liens ;
son vérificateur ôte cette phrase de la recherche du mot « lentille »).

`exercices-corriges-physique-chimie/titrage-terminale` (Terminale, ordre 16,
le 11/12 ; remplace `premiere/titrages-colorimetriques` et
`terminale/titrages-ph-metriques-et-conductimetriques`, redirigés par
`retraits.mjs`). Acidité d'une huile d'olive (10,0 g dans l'éthanol, potasse
2,00 × 10⁻² mol/L, phénolphtaléine, V_E = 11,00 mL → 2,20 × 10⁻⁴ mol d'acide
oléique, M = 282 g/mol, 0,620 % ≤ 0,8 % : vierge extra ; seuils européens
0,8 % et 2,0 %), kombucha (courbe de pH calculée exactement, tangentes
parallèles, V_E = 15,0 mL, pKa ≈ 4,8 à la demi-équivalence → acide
éthanoïque parmi citrique, gluconique, éthanoïque ; 4,50 g/L ; prédominance),
détartrant à l'acide sulfamique (conductimétrie, loi de Kohlrausch avec
dilution, droites par 0/7 et 9/16 mL, V_E = 8,0 mL, pureté 97 %), type bac sur
l'acide formique des apiculteurs (60 %, ρ = 1,14, dilution au 1/500, méthode
de la dérivée, V_E ≈ 14,9 mL, 60,1 %, incertitude u(c₀) ≈ 0,18 mol/L,
quotient 0,2 < 2). Vérificateur (5 619 contrôles) : pH exact par
électroneutralité recalculé point par point, tangentes, dérivée et pic,
Kohlrausch, chaque formule en \mathrm figée, chaque équation équilibrée
(atomes et charges), masses molaires = formules brutes, documents et
solutions S₀/S₁ du type bac. Mutation : texte 1 110 sur 1 110, dessins 90 sur
90 (`mutation_tt.py`, `mutation_fig_tt.py`). Pièges : le chapitre 434 (cours)
titre déjà l'acidité d'un lait par la soude 5,00 × 10⁻² mol/L : le premier
exercice sur le lait Dornic a été remplacé par l'huile d'olive ; l'acide
lactique (chapitres 432 et 440) a cédé la place à l'acide gluconique dans le
tableau du kombucha ; « 16,0 » de la FAQ tombait sur M(O) = 16,0 g/mol :
exemple de la FAQ passé à 17,5 mL. Moteur : un membre qui prolonge un calcul
littéral (« m_A / m × 100 = … ») n'est plus lu comme « 100 = … ». Lien retour :
tableau d'avancement (liées + une phrase après le paragraphe des liens).

`exercices-corriges-physique-chimie/deuxieme-loi-de-newton-terminale` (Terminale,
ordre 17, le 12/12 ; remplace `terminale/deuxieme-loi-de-newton` et
`terminale/mouvement-dans-un-champ-uniforme`, redirigés par `retraits.mjs` et
retirés du bloc de `formules-de-mecanique`). Catapultage d'un avion de chasse
sur un porte-avions (2,00 × 10⁴ kg, poussée 1,50 × 10⁵ N, vitesse relevée
toutes les 0,25 s → a = 32,0 m/s², F_C = 4,90 × 10⁵ N, sortie à 2,17 s et
69,3 m/s = 249 km/h > 240 km/h), pénalité au rugby (22,0 m/s à 40,0°, poteaux
à 40,0 m, barre à 3,00 m : ballon à 5,93 m ; sommet 10,2 m à 24,3 m),
imprimante à jet d'encre (q = −2,40 × 10⁻¹³ C, 3,00 kV sur 4,00 mm →
7,50 × 10⁵ V/m, F/P ≈ 153, y_S = 0,270 mm, Y = 0,900 mm, q′ = −1,60 × 10⁻¹³ C
pour 0,600 mm), type bac sur le plongeon de haut vol (27,0 m, pointage vidéo
v_x = 2,00 m/s et v_z(0) = 1,50 m/s, pente −9,81 m/s², v₀ = 2,50 m/s à 36,9°,
entrée à 5,01 m > 3,00 m après 2,50 s, 83,3 km/h contre 81 km/h et 2,55 s
mesurés, 1,1 × 10³ J dissipés, 5,5 %). Vérificateur (7 996 contrôles) : forces
depuis leur point d'application à l'échelle de la barre, jamais deux couleurs
de même teinte dans une figure (sauf la vitesse sur sa trajectoire), paraboles
recalculées, champ de + vers −, force vers le haut pour q < 0, pointage relu sur
la figure, pointillés de lecture et arcs d'angle à leur place, formules
littérales figées, documents du type bac. Mutation : texte 1 449 sur 1 449,
dessins 150 sur 150 (`mutation_nw.py`, `mutation_fig_nw.py` ; les constantes
d'échelle n'y sont pas, elles agrandissent tout le dessin sans rien fausser).
Pièges : 13 formules trop larges sur téléphone (notation scientifique de
l'exercice 3) coupées en lignes alignées ; virgule ou point rejeté seul en
début de ligne quand formule + unité remplissent la ligne (contrôle ajouté le
12/12 à `controle-formules-telephone.mjs`, 390 et 360 px ; remède : formule
plus courte, 0,0120² au lieu de (1,20 × 10⁻²)², ou calcul centré) ; « ≈ »
remplacé par « = » quand l'égalité est exacte (5,93 ; 1,1 × 10³) ; « train »
de la page = train d'atterrissage, pas un contexte repris. Moteur : lignes
« \\ &= », « \\ &\approx » et « \\ &\quad » lues comme suite du calcul ;
tolérance des sommes = somme des demi-pas absolus. Lien retour : formules de
mécanique (liées + une phrase dans la partie VI, ôtée par le vérificateur avant
la recherche des contextes).

`exercices-corriges-physique-chimie/ph-acides-bases-terminale` (Terminale,
ordre 18, le 12/12 ; remplace `terminale/transformations-acide-base` et
`terminale/force-des-acides-et-des-bases`, redirigés par `retraits.mjs`).
Chaulage d'un lac suédois (3,0 × 10⁶ m³, pH 4,70 → 6,20 : 2,0 × 10⁻⁵ et
6,3 × 10⁻⁷ mol/L, division par 32, [HO⁻] = 1,6 × 10⁻⁸ mol/L, 2,9 t de
calcaire au minimum), acide propanoïque E280 du pain de mie (c = 1,00 × 10⁻²
mol/L, pH 3,44 contre 2,00 pour HCl : τ = 3,6 %, K_A = 1,37 × 10⁻⁵, pK_A =
4,86 contre 4,87 dans les tables, dilution par 10 → τ′ = 11 %, pH + 0,52 contre
+ 1,00), acide urique et pH de l'urine (pK_A = 5,5 à 37 °C, 76 % de AH à pH
5,0, 9,1 % à pH 6,5, plage 6,5 à 7,0), type bac sur le bain des bretzels (soude
à 4,0 % : 1,04 mol/L, pH 14,0 ; carbonate 0,50 mol/L à pH 12,0 : τ = 2,0 %,
base faible ; bicarbonate à pH 8,3 ; HO⁻ multiplié par 5 000 par le chauffage).
Vérificateur (4 071 contrôles) : pH recalculés depuis les pK_A (3,44 ; 3,96 ;
12,0 ; (6,35 + 10,33)/2 = 8,3), masse volumique de la soude relue, axes de pH,
longueurs des barres, courbe de distribution point par point (101 points),
frontières de prédominance, axe logarithmique, équations équilibrées (y compris
celle coupée sur deux lignes), couples séparés d'un seul H⁺, contextes comparés
aux chapitres 432, 434, 438, 440, 458, 500 et 505. Mutation : texte 1 478 sur
1 478, dessins 82 sur 82 (`mutation_ph.py`, `mutation_fig_ph.py`). Moteur de
calcul étendu : log décimal (« \log », « log ») calculé en Decimal, puissances
de 10 à exposant calculé (exactes si entières, 60 chiffres sinon), « n % » lu
comme n × 10⁻², m³ et t et °C comme unités, \mathrm{pH}, \mathrm{p}K_A, τ et
_{\max} normalisés ; tolérance 1e-40 relative sur les « = ». Piège MathJax :
un « [ » en début de ligne dans un bloc aligned est pris pour un argument
optionnel et disparaît ; l'écrire `{[\mathrm{H_3O^+}]_f}` (le vérificateur le
teste désormais ; la même faute corrigée dans `electrochimie-corrosion`,
ligne 303). Lien retour : titrage (liées + une phrase après le paragraphe des
liens, vérificateur du titrage régénéré : 5 681 contrôles).

`exercices-corriges-physique-chimie/cinetique-chimique-terminale` (Terminale,
ordre 19, le 12/12 ; remplace `terminale/cinetique-chimique` et
`terminale/mecanismes-reactionnels`, redirigés par `retraits.mjs`, le premier
ôté de la liste de `quantite-de-matiere-concentration`). Bâton lumineux (bains
à 0, 20 et 40 °C, [E]₀ = 60 mmol/L, t½ = 270, 90 et 30 min, tangentes à 130 et
43 min : v = 0,46 et 1,4 mmol·L⁻¹·min⁻¹, éclairage utile 3 t½ = 270 et 90 min),
bétanine E162 de la betterave à 80 °C (A = 6,0 × 10⁴ [B] à 535 nm, [B]₀ =
2,0 × 10⁻⁵ mol/L, tangentes : v₀ = 8,0 × 10⁻⁷ et v₂₀ = 3,6 × 10⁻⁷
mol·L⁻¹·min⁻¹, k = 0,040 min⁻¹, t½ ≈ 17 min, 80 % gardés en 5,6 min),
anhydrase carbonique (k = 0,10 s⁻¹ sans enzyme : t½ ≈ 6,9 s, 9,5 % transformés
pendant la traversée d'un capillaire en 1,0 s ; × 1,0 × 10⁴ avec l'enzyme :
t′½ ≈ 6,9 × 10⁻⁴ s, 99 % en 4,6 × 10⁻³ s ; mécanisme en trois actes, flèches
courbes de l'acte 1), type bac sur le sucre inverti des pâtissiers (Wilhelmy
1850, [S]₀ = 0,800 mol/L, t½ = 40, 14 et 5,0 min à 60, 70 et 80 °C, k ≈ 1,73 ×
10⁻² min⁻¹ gardée sans arrondi, v₀ ≈ 1,39 × 10⁻² et v₄₀ ≈ 6,93 × 10⁻³
mol·L⁻¹·min⁻¹, 90 % en 3,32 t½ : 133, 46,5 et 16,6 min, d'où 70 °C ; H⁺
catalyseur, quatre actes). Vérificateur (5 805 contrôles) : ln et e^(−kt) à 60
chiffres, unités min, s, ms, h, nm, mmol/L et vitesses composées, tableaux de
mesures conformes à la loi d'ordre 1, énergies d'activation tirées des t½
(bâton : 30 à 50 kJ/mol ; inversion du saccharose : 95 à 115), courbes
recalculées point par point, tangentes (elles coupent l'axe des temps 1/k plus
loin), pointillés de lecture, axe logarithmique, cycle du catalyseur dans le
sens des actes, schémas de Lewis (liaisons, doublets non liants, charges) et
flèches courbes d'un doublet vers le site accepteur, équations et actes
équilibrés (somme des actes = équation, catalyseur et intermédiaires),
contextes comparés aux chapitres 433 et 435 à 438. Mutation : texte 1 381 sur
1 381, dessins 135 sur 135 (`mutation_ck.py`, `mutation_fig_ck.py`) ; les titres
des questions corrigées sont désormais figés (« acte 1 », « ordre 1 »
échappaient). Pièges : équation-bilan trop large dans un encadré à 360 px,
coupée en deux lignes alignées (`&\mathrm{A} \\ &\longrightarrow \mathrm{B}`,
relue par le vérificateur comme une seule équation) ; listes d'actes sans « ; »
final (le point-virgule dépassait à 360 px) ; calcul « 40 − 0 = 80 − 40 = 120 −
80 = 40 min » plus large que l'encadré, raccourci. Lien retour : pH (liées + une
phrase, vérificateur du pH régénéré).

`exercices-corriges-physique-chimie/decroissance-radioactive-terminale`
(Terminale, ordre 20, le 12/12 ; remplace `terminale/decroissance-radioactive`,
redirigé par `retraits.mjs`). Détecteur de fumée à l'américium 241 (α → Np 237,
A₀ = 37 kBq, t½ = 432 ans : λ ≈ 1,60 × 10⁻³ an⁻¹ = 5,08 × 10⁻¹¹ s⁻¹, 36 kBq
après 10 ans, − 1,6 % seulement ; 7,3 × 10¹⁴ noyaux, 0,29 µg), potassium 40
d'une banane (0,42 g de K, 0,0117 %, β⁻ → Ca 40 dans le diagramme (N, Z),
7,6 × 10¹⁷ noyaux, λ ≈ 1,76 × 10⁻¹⁷ s⁻¹, A ≈ 13 Bq ; corps de 70 kg à 140 g
de K : 4,4 × 10³ Bq, environ 333 bananes), âge d'Ötzi (rapport ¹⁴C/C de 1,20 ×
10⁻¹² chez le vivant, 6,32 × 10⁻¹³ mesuré : 0,232 Bq/g, 835 désintégrations
par heure, 8 par heure pour 10 mg d'où le comptage des noyaux par spectrométrie
de masse ; N/N₀ ≈ 0,527, lecture 5 300 ans, calcul 5,27 × 10³ ans, mort vers
3 300 av. J.-C.), type bac sur les sangliers de Bavière (césium 137 de
Tchernobyl, β⁻ puis γ du baryum 137 excité, λ ≈ 2,30 × 10⁻² an⁻¹, 39,8 %
restant en 2026, 2 400 Bq/kg pour 600 autorisés : 2 t½ = 60,2 ans, vente vers
2086 ; 3,29 × 10¹² noyaux, 7,5 × 10⁻¹⁰ g par kilogramme ; paradoxe du
sanglier : le césium descend vers la truffe du cerf). Vérificateur (4 996
contrôles) : équations de désintégration (A et Z conservés, Z réels, liste
figée), λ, activités, nombres de noyaux et âges recalculés, ordres de grandeur
du texte (« cent fois », « milliardième »…), chambre d'ionisation (plaques et
signes, pile reliée à la plaque +, ampèremètre en série, sens des ions),
diagramme (N, Z) (A = N + Z, seul le potassium 40 radioactif, flèche β⁻ en
diagonale), grille de 333 carrés, courbes point par point, pointillés de
lecture, niveaux d'énergie Cs > Ba* > Ba (flèche γ ondulée), coupe du sol
(densité de césium décroissante avec la profondeur), droite de la limite de
vente, une couleur par exercice ; contextes comparés aux chapitres 435 à 438,
456 et 507. Moteur de calcul étendu : produit implicite en tête de chaîne
(« λN », « λt »), an⁻¹, h⁻¹, s⁻¹, mol⁻¹, Bq/kg et µg ; « , soit » est lu
comme « = » (« 137, soit m ≈ … » faisait « 137 = m » : écrire « d'une masse »).
Mutation : texte 1 262 sur 1 262, dessins 127 sur 127 (`mutation_rad.py`,
`mutation_fig_rad.py`, liste dans `mut_fig_rad_liste.py` ; une chaîne brute
`r"…\n"` ne contient pas de retour à la ligne). Lien retour : cinétique
chimique (liées + une phrase, vérificateur régénéré : 5 828 contrôles).

`exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale`
(Terminale, ordre 21, le 12/12 ; remplace `terminale/circuit-rc-et-capteurs-capacitifs`,
redirigé par `retraits.mjs`, chapitre qui figurait aussi sur la page des lois de
l'électricité). Sonde capacitive d'une jardinière (charge à I = 5,0 µA jusqu'à
2,5 V : terre sèche 50 pF en 25 µs, terre arrosée 250 pF en 125 µs, aujourd'hui
Δt = 80 µs donc 160 pF, seuil d'arrosage 100 pF ; q = 1,25 × 10⁻¹⁰ C ;
permittivités 5, 16 et 80 ε₀ pour une sonde de 10 pF dans l'air),
essuie-glace intermittent (E = 12 V, C = 100 µF, R = 39 kΩ réglable de 18 à
180 kΩ : τ = 3,9 s, 63 % de E = 7,6 V, seuil 8,0 V atteint à τ ln 3 ≈ 4,3 s,
pause de 2,0 à 19,8 s, 10 s pour R ≈ 91 kΩ), feu arrière de vélo alimenté par
un condensateur de 1,0 F (U₀ = 5,0 V, τ = 270 s par la tangente, R = 270 Ω,
i(0) ≈ −18,5 mA, visible tant que u ≥ 2,0 V : 247 s), type bac sur la mémoire
vive (cellule de 20 fF sous 1,2 V : 2,4 × 10⁻¹⁴ C, 1,5 × 10⁵ électrons ;
écriture τ = 0,10 ns, 5τ = 0,50 ns ; fuites R_f = 6,0 × 10¹² Ω, τ_f = 0,12 s,
seuil de lecture 0,60 V atteint à 83 ms, rafraîchie toutes les 64 ms à
0,70 V ; à 95 °C τ_f = 60 ms, 42 ms, d'où 32 ms). Vérificateur (5 145
contrôles) : circuits relus fil par fil (générateur, pôle + en haut,
résistance réglable, armatures, déclencheur en dérivation, transistor ouvert,
masse), sens du courant et des flèches de tension (convention générateur pour
E, récepteur pour u et u_R, u + u_R = 0 à la décharge), lignes de champ de la
piste + vers la piste −, courbes de charge et de décharge point par point,
tangentes à l'origine jusqu'à (τ, E) et (τ, 0), seuils, intensité négative
sous l'axe des temps placé en haut, échelles des capacités et des
permittivités ; contextes comparés aux chapitres 457 et 491. Moteur de calcul
adapté à l'électricité : dimensions charge, capacité et résistance, unités du
fF au F et du Ω au MΩ, u(0), i(t) et Δt lus comme des grandeurs, produit
implicite devant l'exponentielle (« E e^(−t/τ) »). Piège : une expression
régulière à accolades facultatives (`\varepsilon_\{?0\}?`) avalait
l'accolade fermante de `\dfrac{…}{\varepsilon_0}` : écrire `(?:\{0\}|0)`.
Mutation : texte 954 sur 954, dessins 171 sur 171 (`mutation_rc.py`,
`mutation_fig_rc.py`, liste dans `mut_fig_rc_liste.py`). Liens retour : lois
de l'électricité et décroissance radioactive (liées + une phrase, vérificateur
de la décroissance régénéré : 5 038 contrôles).

`exercices-corriges-physique-chimie/loi-de-beer-lambert-premiere`
(Première, ordre 22, le 12/12 ; remplace `premiere/absorbance-et-dosage-par-etalonnage`,
retiré de la page `quantite-de-matiere-concentration` dans `retraits.mjs` et
redirigé). Bonbons bleus à la spiruline (λmax = 620 nm, solution bleu-cyan,
complémentaire de l'orange ; bonbon vert = curcumine + spiruline, les deux tiers
de la spiruline d'un bonbon bleu, mesure à 620 nm où la curcumine n'absorbe
pas), vitamine B2 d'une ampoule buvable (0,14 g/L, A ≈ 4,54 > 2 sans dilution,
dilution 20 fois à la pipette de 5,00 mL et à la fiole de 100,0 mL :
A ≈ 0,23 ; 1,39 mg pour 1,4 mg annoncés, écart 0,7 %), nitrites d'un bassin
aux carpes koï (gamme étalon par dilution 5 fois, k ≈ 0,76 L/mg, 0,35 mg/L
au-dessus du seuil de 0,30 mg/L, 0,21 mg/L après renouvellement de l'eau),
type bac sur le chlore d'une piscine (réactif DPD, λmax = 515 nm,
k = 0,280 L/mg de 0 à 2,50 mg/L ; chlore libre 0,85 mg/L conforme, chlore
combiné 0,70 mg/L au-dessus des 0,6 mg/L). Vérificateur (4 827 contrôles) :
spectres point par point et lectures, cercle chromatique (teinte de chaque
couleur à son angle, paires complémentaires, flèche par le centre), couleur
de chaque solution = complémentaire de la lumière absorbée (teintes relues
avec `colorsys`), spectrophotomètre (faisceau de la couleur choisie distinct
des rayons de la lampe, cuve, ℓ), verrerie de la dilution (épaule < jauge <
haut de la fiole, jauge de la pipette au-dessus du renflement, pointe dans le
bécher), droites d'étalonnage avec croix, seuils, barres à l'échelle ;
contextes comparés aux chapitres 479, 433 et 496. Moteur de calcul : produit
implicite de plusieurs grandeurs nommées (« ε ℓ c », plus seulement « k c ») ;
« fois » compte comme une unité (« diluée 5 fois »). Pièges : le tableau des
étalons de l'exercice 3 était pris pour le tableau des exercices (lire
seulement ce dernier pour niveaux et thèmes) ; « technicienne » et
« laboratoire de contrôle » sont des contextes des pages réfraction et
titrage ; l'exemple du permanganate est celui du chapitre 479 (FAQ refaite).
Téléphone : erreurs fréquentes et calcul de n de l'exercice 2 sur deux ou
trois lignes alignées ; sur `quantite-de-matiere-concentration`, deux calculs
anciens trop larges (masse d'une molécule d'eau, n₀ du dosage au
permanganate) centrés sur deux lignes. Mutation : texte 885 sur 885, dessins
116 sur 116 (`mutation_bl.py`, `mutation_fig_bl.py`, liste dans
`mut_fig_bl_liste.py`). Liens retour : quantité de matière et concentration,
et dilution (liées + une phrase, vérificateur de la dilution passé à trois
liens : 4 845 contrôles).

`exercices-corriges-physique-chimie/oxydoreduction-premiere`
(Première, ordre 23, le 12/12 ; remplace `premiere/reactions-d-oxydoreduction`,
retiré de la page `electrochimie-corrosion` dans `retraits.mjs` et redirigé).
Argenterie noircie nettoyée sur une feuille d'aluminium dans l'eau chaude
(3 Ag₂S + 2 Al → 6 Ag + 2 Al³⁺ + 3 S²⁻, 6 électrons par le contact ; 12,4 mg
de sulfure : 0,90 mg d'aluminium, 10,8 mg d'argent reformé), eau-forte du
graveur (cuivre et acide nitrique, NO incolore qui roussit à l'air ; traits de
4,20 cm² sur 0,150 mm : 0,564 g de cuivre, 0,142 L de NO, hotte), dichlore de
Scheele (MnO₂ + 4 H⁺ + 2 Cl⁻ ; 2,61 g de MnO₂ et 25,0 mL d'acide à 10,0 mol/L :
MnO₂ limitant, 0,720 L de dichlore, état final), type bac sur l'iode du sel de
table (iodate + iodure en excès → 3 I₂, titrage par le thiosulfate à
5,00 × 10⁻³ mol/L, V_E = 13,6 mL : 28,8 mg/kg, conforme aux 20 à 40 mg/kg de
l'OMS). Vérificateur (5 745 contrôles, 41 équations chimiques relues) :
conservation des éléments et de la charge atome par atome, électrons égalisés
par le PPCM, équations fausses des erreurs fréquentes bien fausses, données
réelles (masses molaires, ρ du cuivre, dichlore plus dense que l'air) ; dessins
relus en chimiste : cuillère posée sur la feuille qui tapisse le fond, chemin
des électrons par le point de contact, bulles qui grossissent en montant et
restent sous la surface, appareil de Scheele (ampoule dont la tige plonge dans
le ballon posé sur un valet, tube jusqu'au fond du flacon, gaz plus dense en
bas, air chassé par le haut), plaque de cuivre posée au fond de la cuve,
erlenmeyer posé sur l'agitateur avec le barreau dans le liquide, pointe de la
burette juste au-dessus du col, ordre des couleurs du titrage, jauge de l'OMS ;
contextes comparés aux chapitres 480, 481, 482, 433 et 439. Pièges : « soit »
est lu comme une égalité et « soit environ » comme ≈ (reformuler quand les deux
côtés n'ont pas la même unité) ; `physique-chimie/ions-courants/generer.py`
était en retard sur sa page (une liée ajoutée à la main par une autre session) :
le lancer écrasait la page, donc mettre le générateur à jour d'abord ; le
vérificateur de `tableau-d-avancement-premiere` interdit « thiosulfate » et
« Zn + 2 » dans les pages qu'il lie, donc pas de lien retour depuis cette page.
Téléphone : demi-équations suivies de « : » et deux erreurs fréquentes mises en
bloc centré ; trois blocs encore rétrécis (88 à 89 %) écrits sur plusieurs
lignes alignées. Mutation : texte 1 152 sur 1 152, dessins 93 sur 93
(`mutation_ox.py`, `mutation_fig_ox.py`, liste dans `mut_fig_ox_liste.py`).
Liens retour : ions courants (générateur et page, liées + une phrase sur les
couleurs) et électrochimie-corrosion (liées + une phrase, 67 contrôles).

`exercices-corriges-physique-chimie/ondes-mecaniques-premiere`
(Première, ordre 24, le 12/12 ; remplace `premiere/ondes-mecaniques`, redirigé
dans `retraits.mjs`). Ressort-jouet étendu de la main au pied d'une table
(onde longitudinale ou transversale selon le geste ; zone serrée filmée en
x₁ = 1,25 m à 0,45 s et en x₂ = 3,05 m à 1,05 s : v = 3,0 m/s ; ruban à 3,90 m :
retard 1,30 s), camions vibreurs de prospection géothermique (géophones à
300 m ; 5 périodes en 0,200 s : 25 Hz, son audible ; retard 0,600 s : 500 m/s ;
λ = 20 m dans le sol, 13,6 m dans l'air), piscine à vagues (T = 4,0 s,
λ = 12 m, 3,0 m/s, 15 s jusqu'à la plage à 45 m ; nageurs en opposition à
6,0 m, en phase à 24 m), type bac sur l'anémomètre à ultrasons (salve à
40 kHz ; 20,0 cm parcourus en 571,4 et 606,1 µs : c = 340 m/s, vent de
10 m/s ; une seule durée et c supposée à 346 m/s donnerait 4 m/s).
Vérificateur (3 560 contrôles) : chaque spire du ressort recalculée (geste
A sin²(π u / D), retard x / v) et comparée au dessin, zones serrée et étirée
mesurées sur les écarts entre spires, bosse transversale, ruban immobile,
déplacé puis revenu, courbes point par point, crêtes, creux et nageurs sur la
surface, échelle logarithmique des fréquences (bornes 20 Hz et 20 kHz, zones à
leur place), sens de chaque flèche, cotes ; contextes comparés aux chapitres
494, 497, 511, 515, 531, 546 et 452 (le capteur de recul à 40 kHz du 494 est un
autre contexte). Pièges : le centre de la zone serrée vu sur l'image est la
spire de repos v (t − D/4) poussée de A/2 (5 cm) : les positions annoncées
(1,20 et 3,00 m) ont été passées à 1,25 et 3,05 m, la célérité ne change pas ;
une graduation du temps tous les 0,040 s donnait la période de l'énoncé :
axe gradué tous les 0,050 s ; « 1 Hz = 1 s⁻¹ » de la page des unités est
écrit avec des espaces insécables (le contrôle des liens doit les reprendre).
Téléphone : d = x₂ − x₁ et Δt = t₂ − t₁ calculés en blocs centrés, λ_air en
deux temps (relation dans la phrase, calcul centré). Mutation : texte 630 sur
630, dessins 95 sur 95 (`mutation_om.py`, `mutation_fig_om.py`, liste dans
`mut_fig_om_liste.py`). Liens retour : formules de physique-chimie du brevet
(liées + une phrase à la fin de la partie sur les sons) ; les vérificateurs
des cinq pages qui la lisent repassés.

`exercices-corriges-physique-chimie/energie-mecanique-premiere`
(Première, ordre 25, le 12/12 ; remplace `premiere/energie-potentielle-et-energie-mecanique`,
redirigé dans `retraits.mjs` et retiré de `formulaire-mecanique-prepa`, qui garde
`premiere/travail-et-energie-cinetique`). Cycliste montant du village V (715 m)
au col du Tourmalet (2 115 m), 75 kg, 1 h 40 min : E_pp avec deux origines
(mer, village), ΔE_pp ≈ 1,03 × 10⁶ J dans les deux cas, travail du poids
résistant, puissance au moins 172 W (même vitesse au départ et à l'arrivée) ;
balle de jonglage de 120 g lancée à 1,00 m (courbes a, b, c à identifier,
E_m ≈ 2,7 J constante, E_c(0) = 1,5 J : v₀ = 5,0 m/s, z_max ≈ 2,3 m,
rattrapée à 0,80 m : 5,4 m/s) ; descente en bouée sur une piste de neige damée
(pente de 60,0 m pour 12,0 m de dénivelé, radar 9,0 m/s au lieu de 15,3 m/s,
3,09 × 10³ J dissipés, tapis de 20,0 m : f = 81 N) ; type bac sur le
trébuchet (contrepoids de 2,00 t descendu de 4,00 m : 7,85 × 10⁴ J ; boulet de
20,0 kg lâché à 12,0 m à 40,0 m/s et 45° : rendement 23 %, sommet 52,8 m,
v_I ≈ 42,8 m/s). Vérificateur (3 956 contrôles) : courbes d'énergie recalculées
point par point à partir de m, z₀, v₀ et g (E_c + E_pp = E_m à chaque
instant), chaque lettre contre sa courbe, route et axes des altitudes à
l'échelle (second axe partant du village), piste à l'échelle (la pente mesure
bien 60,0 m sur le dessin), forces de la bouée depuis leur point
d'application (poids en G, réaction et frottement au contact, R = P),
trébuchet (bras de même longueur avant et au lâcher autour de l'axe, centre
du contrepoids sous le côté court et 4,00 m plus bas, boulet posé au sol au
bout de la même fronde tendue), trajectoire parabolique dont le sommet est
l'altitude trouvée par l'énergie, v_I tangente à la trajectoire, toutes les
vitesses à la même échelle, barres d'énergie empilées jusqu'au niveau de E_m.
Contextes comparés aux chapitres 490, 492, 493, 508 à 510, 444 à 447, 526,
527, 542 et 558 (le randonneur qui monte à un col du 493 est un autre
contexte). Pièges : « 2\,g\,h » était lu comme 2 grammes (le moteur écrit
maintenant 2 × g) ; une barre d'énergie cinétique hors d'échelle et une flèche
vitesse qui finissait sur la balle, retirées ; le lien vers la page de
Terminale ne cite pas son plongeon (son vérificateur refuse ce contexte ailleurs). Téléphone : 8 calculs centrés passés
sur deux ou trois lignes alignées, 2 sommes écrites en deux temps (« avec
ΔE_c = 0, donc … »), un point seul en début de ligne à 360 px évité (« m/s
mais, pour… »). Mutation : texte 894 sur 894, dessins 93 sur 93
(`mutation_em.py`, `mutation_fig_em.py`, liste dans `mut_fig_em_liste.py`).
Lien retour : énergie cinétique (3e), liées + une phrase « Au lycée… » à la fin
du paragraphe des liens (son vérificateur : quatre liens, 0 erreur).

`exercices-corriges-physique-chimie/satellites-lois-de-kepler-terminale`
(Terminale, ordre 26, du 12 au 14/12 ; remplace `terminale/mouvement-dans-un-champ-de-gravitation`,
redirigé dans `retraits.mjs` et retiré de `formules-de-mecanique`). Données
réelles : Sentinel-2 (Copernicus, 786 km, 1 140 kg : F ≈ 8,86 × 10³ N,
a ≈ 7,78 m/s², v ≈ 7,46 × 10³ m/s, T ≈ 100 min, 14,3 tours par jour) ;
les cinq gros satellites d'Uranus (tableau r, T ; T²/r³ ≈ 6,80 × 10⁻¹⁵ s²/m³
pour Miranda, 6,81 pour Obéron, graphique T² = f(r³), M_U ≈ 8,70 × 10²⁵ kg,
Puck prévu à 18,3 h comme la mesure, 0,7618 jour) ; orbite Molniya (600 et
39 700 km d'altitude, a = 26 520 km, T ≈ 11,9 h, positions heure par heure,
v_A ≈ 1,51 km/s, v_P = 9,96 km/s cohérente avec l'énergie) ; type bac Dawn
autour de Cérès (2015, h₁ = 1 470 km, T₁ = 19,0 h, M_C ≈ 9,24 × 10²⁰ kg,
ρ ≈ 2,12 × 10³ kg/m³ entre glace et roches, orbite 2 à 385 km : 5,56 h,
268 m/s). Vérificateur (3 850 contrôles) : moteur étendu aux unités
N·m²/kg², s²/m³, kg/m³, m/s², km/s, m³ et jour, π exact, ρ ; « a » vaut une
accélération dans les exercices 1 et 4 et un demi-grand axe dans le 3
(`sens_de_a`). Schémas : Terre, Uranus, Cérès et orbites à l'échelle, sens
de parcours trigonométrique, F, a et v depuis le satellite (F et a vers le
centre, v tangente), 14 tours bout à bout sur 24 h, points du graphique et
pente, ellipse de demi-axes a et √(r_P r_A) avec la Terre au foyer, positions
heure par heure recalculées par l'équation de Kepler, aires de 0 à 1 h et de
6 à 7 h égales à π a b / T à 1 % près, v_P et v_A dans le rapport r_A / r_P.
Contextes comparés aux chapitres 444 à 447, 455, 488, 508, 509, 522 et 525
(Saturne et Titan sont pris par le quiz 447 et la page poids et masse ;
Voyager, Mars, Jupiter et la Lune écartés). Téléphone : 16 calculs trop
larges passés en calculs centrés, sur deux ou trois lignes alignées ; les
erreurs fréquentes annoncent le calcul par une phrase (« … conduit à une
vitesse absurde : »). FAQ : un « ≈ » entre 6,30 × 10³ s et 105 min, égaux,
remplacé par « soit ». Mutation : texte 1 124 sur 1 124, dessins 93 sur 93
(`mutation_kp.py`, `mutation_fig_kp.py`, liste dans `mut_fig_kp_liste.py`).
Lien retour : poids et masse (3e), liées + une phrase « Au lycée… » à la fin
du paragraphe des liens (son vérificateur : quatre liens, 0 erreur).

`exercices-corriges-physique-chimie/puissance-et-energie-electrique-3e`
(3e, ordre 27, le 14/12 ; remplace `3e/puissance-et-energie-electriques`,
redirigé dans `retraits.mjs` et retiré de `lois-de-l-electricite`). Première
page à **3 exercices** (consigne du 14/12 : 2 de thème + 1 type brevet ; les
pages déjà faites gardent 4). Appareil à raclette (230 V, 1 200 W, 2 h 30 min :
5,2 A, 3 kWh = 1,08 × 10⁷ J, 0,60 €) ; multiprise d'une buvette (gaufrier
1 400 W + café 1 100 W : 10,9 A, P_max = 3 680 W, chauffe-plat de trop :
16,1 A > 16 A) ; type brevet voiture électrique (52 kWh, prise 10 A et borne
32 A, 20 → 80 %, heures creuses de 22 h à 6 h : 31,2 kWh, 13,6 h et 4,2 h,
4,99 €, 195 km). Vérificateur (3 300 contrôles) assemblé à partir de parties
communes au collège (`scratchpad/college/` : moteur, lecture, outils des
schémas) par `remplir_verif_college.py page=… dossier=…`. Schémas : frise de la
soirée à 2 cm par heure, appareils en dérivation (chaque branche reliée aux
deux fils, nœuds), barres de 1 cm pour 400 W, cadran 0-20 A (aiguille à
16,1 A dans la zone rouge à partir de 16 A), jauge 7 cm pour 100 %, frise de
la nuit à 0,5 cm par heure ; une couleur par grandeur contrôlée dans chaque
encadré et chaque texte (tension bleu, intensité orange, puissance violet,
énergie vert, coût brun). Contextes comparés aux chapitres 526, 528 à 530,
542 à 545 et 558 à 560 (leurs voitures de 50 kWh et multiprises de 18,9 A
évitées). FAQ : exemples changés pour ne pas reprendre 0,20 €, 3 680 W, 2,5 et
15. Téléphone : P_max passé sur deux lignes alignées. Mutation : texte 25 sur
25, dessins 22 sur 22. Lien retour : loi d'Ohm (4e), liées + une phrase « En
3e… » à la fin du paragraphe des liens (son vérificateur : 0 erreur).

`exercices-corriges-physique-chimie/atomes-et-ions-3e` (3e, ordre 28, le
14/12, 3 exercices ; remplace `3e/les-constituants-de-l-atome`, retiré de
`tableau-periodique`, et `3e/les-ions-et-le-ph`, retiré de `ions-courants`,
dans `retraits.mjs`). Titane d'une prothèse de hanche (Z = 22, 48 nucléons :
26 neutrons, q = 3,52 × 10⁻¹⁸ C, noyau 8,02 × 10⁻²⁶ kg contre 2,00 × 10⁻²⁹ kg,
environ 4 000 fois ; rayon 34 000 fois celui du noyau, bille de 1 cm → 340 m) ;
sel de déneigement CaCl₂ (Ca²⁺ et Cl⁻ à 18 électrons, 3,2 × 10⁻¹⁹ C et
−1,6 × 10⁻¹⁹ C, +2 − 1 − 1 = 0, 3,6 × 10²³ ions chlorure) ; type brevet
bouillie bordelaise (tests à la soude : sac B = sulfate de cuivre, Cu²⁺ à
27 électrons, Fe²⁺ → Fe³⁺ perd 1 électron, pH 4 acide puis 7 avec la chaux).
Constantes contrôlées par rapport aux valeurs mesurées (e, masses du nucléon et
de l'électron), rayons du titane et des ions vraisemblables. Schémas : 48
nucléons et 22 électrons comptés un à un sans chevauchement (modèle dit « pas à
l'échelle »), barres des charges à 0,5 cm pour 10⁻¹⁸ C, des masses à 1 cm pour
10⁻²⁶ kg, terrains de football à 1 cm pour 50 m, ions Ca²⁺ et Cl⁻ dans le
rapport de leurs rayons (100 et 181 pm) et qui se touchent, électrons qui
partent ou arrivent dessinés et comptés, précipités de la bonne couleur sous le
bon tube, échelle de pH à 0,55 cm par unité ; rouge = protons et charges +,
bleu = électrons et charges −, vert = masses, bleu marine = longueurs.
Contextes comparés aux chapitres 518 à 521, 537 et 554. Mutation : texte 18 sur
18, dessins 40 sur 40. Lien retour : quantité de matière (Seconde), liées + une
phrase « Au collège… » à la fin du paragraphe des liens (son vérificateur :
trois liens, 0 erreur).

`exercices-corriges-physique-chimie/circuit-electrique-5e` (5e, ordre 29, le
14/12, 3 exercices dont une **Synthèse** en dernier, jamais de brevet avant la
3e ; remplace `5e/le-circuit-electrique` et
`5e/circuits-en-serie-et-en-derivation`, retirés de `lois-de-l-electricite`
dans `retraits.mjs`). Lampe frontale (pile plate de 4,5 V, interrupteur,
résistance de protection, DEL : générateur et récepteurs, schéma normalisé,
sens du courant, pile retournée = sens bloquant) ; deux lampes d'une maquette
de train (montage A en série : 1 boucle, éclat faible, L2 s'éteint quand L1 est
dévissée ; montage B en dérivation : 2 boucles, éclat normal, 2 nœuds et
3 branches) ; synthèse sur la cabane du potager (K1 dans la branche principale,
K2 dans celle du moteur, sens du courant dans les trois branches, fil de cuivre
nu = court-circuit de la pile). Page sans calcul : les erreurs fréquentes sont
des idées fausses corrigées, le contrôle « calcul dans l'erreur fréquente » est
remplacé par « idée fausse puis correction ». Le vérificateur (11 170 contrôles)
**résout chaque circuit dessiné par les lois de Kirchhoff** en fractions
exactes (fils sans résistance, lampes de même résistance, DEL idéale), sans le
modèle de `figures.py` : une lampe qui reçoit l'intensité d'une lampe seule
brille normalement, moins = faiblement ; il **relit chaque schéma dans le code
TikZ** (symbole reconnu à son dessin, fils de raccord, pile : trait long et fin
du côté +, pointe de la DEL du côté de l'arrivée), compare le circuit lu à celui
de `figures.py`, puis l'éclat dessiné (fond et rayons des lampes, halo de la
DEL, flèche du moteur), les flèches du courant (sur un fil, dans le sens
calculé), les points des nœuds (là où se rejoignent trois fils), les boucles et
branches surlignées (elles suivent les fils, une couleur chacune) et le chemin
du court-circuit (fils seuls de la borne + à la borne −). Montage réel : lamelle
courte = borne +, patte longue de la DEL du côté +, traits de rappel qui
touchent leur objet. Contextes comparés aux chapitres 543, 544, 559 et 560
(leurs lampes de poche, guirlandes, ventilateurs et jouets évités) ; « semis »
remplacé par « plantations » (déjà dans la page de la dilution). Mutation :
texte 28 sur 28, dessins 32 sur 32 (deux autres mutations sans effet sur le
dessin). Lien retour : loi d'Ohm (4e), liées + une phrase « Pour revoir les
bases de 5e… » à la fin du paragraphe des liens (son vérificateur : 0 erreur).

`exercices-corriges-physique-chimie/changements-d-etat-5e` (5e, ordre 30, le
14/12, 3 exercices, **Synthèse** en dernier ; remplace
`5e/les-etats-physiques-de-la-matiere` et `5e/les-changements-d-etat` dans
`retraits.mjs`). Patinoire (quatre phénomènes A à D placés sur un plan :
solidification, fusion, liquéfaction, évaporation ; chaleur reçue ou cédée ;
400 L d'eau donnent 400 kg et 436 L de glace) ; cristaux de bismuth (courbe de
refroidissement, palier vers 270 °C de 4 à 26 min, états à trois instants, corps
pur, masse conservée) ; synthèse sur un distillateur solaire (vaporisation puis
liquéfaction sous la vitre, 12,0 − 3,5 = 8,5 kg, le sel reste : 420 g, environ
49 g par kg ; document 2 : eau du bidon avec palier à 0 °C, eau de mer sans
palier). Le bismuth remplace l'étain (déjà dans le quiz de 3e), le mélange
réfrigérant remplace le congélateur (chapitre 550). Le vérificateur (2 909
contrôles) relit les **six noms dans le cours de 5e du site** (« condensation »
= gaz → solide), recalcule la chaleur reçue ou cédée par l'ordre des états,
**relit les courbes dans le code TikZ** (graduations comprises) et vérifie la
**durée des paliers par la physique** (chaleur de solidification ÷ capacité
thermique × vitesse de refroidissement juste avant le palier, à 8 % près, pour
le bismuth et pour l'eau), le début du gel de l'eau de mer par la formule de
l'UNESCO, l'ébullition à 3 000 m (FAQ) par la pression de l'air et la formule de
Clapeyron ; il relit aussi le triangle des changements (chaque flèche relie les
bons états et porte le bon nom, rouge si le corps reçoit de la chaleur), les
barres à l'échelle écrite, le distillateur (vitre qui descend vers la
gouttière, gouttes dessous, tuyau qui descend au bidon), les mêmes grains de
sel matin et soir. Piège des étiquettes sur un quadrillage renforcé : le
détecteur voit le texte gris « sur un trait » ; `etiq(..., fond=True)` pose une
pastille blanche à la taille du texte (nœud invisible nommé puis
`\fill[white]`), mais elle peut cacher une courbe sans que le détecteur le
voie : regarder chaque planche. Un point posé sur une courbe doit en être un
sommet (le début du gel était entre deux points de la courbe : 0,3 mm d'écart).
Mutation : texte 38 sur 38, dessins 40 sur 40. Lien retour : masse volumique
(4e), liées + une phrase « Pour revoir les bases de 5e… » (son vérificateur :
0 erreur).

`exercices-corriges-physique-chimie/masse-et-volume-5e` (5e, ordre 31, le
14/12, 3 exercices, **Synthèse** en dernier ; remplace `5e/masse-et-volume`
dans `retraits.mjs`, retiré du bloc de `masse-volumique-des-materiaux`). Pâte à
pain (touche TARE : 500 g de farine, 950 g sans la tare ; verre mesureur lu à
325 mL, 25 mL par trait ; conversions 0,5 kg, 0,325 L, 32,5 cL ; pâte de
840 g, 4 pâtons de 210 g en boule ou en baguette) ; cadenas et pavé de bois
(5 × 4 × 3 = 60 cm³ ; éprouvette de 2 mL par trait, 56 puis 68 mL, cadenas de
12 cm³ ; pavé plus gros, cadenas plus lourd, 6 g de bois pour 12 cm³) ;
synthèse sur le jus de pomme (225 − 120 = 105 g pour 100 mL, quotient 1,05 pour
toutes les mesures, droite par l'origine, plus lourd que l'eau, 0,4 m³ = 400 L
→ 420 kg). Le vérificateur (3 422 contrôles) **relit les lectures dans le code
TikZ** : écrans des balances, nombres et traits du verre et de l'éprouvette
(écart entre deux traits, bas du ménisque sur un trait, eau jusqu'au ménisque,
fond à 0 mL, éprouvette entière et partie agrandie d'accord), points du
graphique relus sur ses axes, chiffres et virgule des tableaux de conversion ;
il compare le pavé (0,5 g/cm³) et le cadenas (7,83) au **tableau des masses
volumiques du site** (pin sylvestre, acier ; espaces fines insécables dans les
nombres), vérifie que boule et baguette (bouts en demi-cercles : volume d'une
capsule) ont le même volume à 1 % près, que le cadenas repose au fond et reste
entièrement sous l'eau. Piège du moteur de relations : « 3 traits au-dessus de
$50$, soit $50 + 3 \times 2 = 56$ » est lu « 50 = 50 + 6 » ; écrire « … de
$50$ : $V_1 = …$ ». Mutation : texte 40 sur 40, dessins 42 sur 42 (une anse de
cadenas démesurée passait : contrôle ajouté). Liens : masse volumique (4e) et
changements d'état (5e) ont la page dans leurs liées, la 4e une phrase « Les
exercices corrigés sur la masse et le volume… » (leurs vérificateurs : 0
erreur).

**Formules qui débordent (contrôle ajouté le 12/12).**
`controle-formules-telephone.mjs` signale aussi, à 390 et 360 px, toute formule
du texte qui, avec l'unité ou la ponctuation que le générateur lui colle (espace
insécable, donc pas de passage à la ligne), sort de plus de 4 px du bord
intérieur de son bloc. Remède : calcul centré sur sa ligne (sur deux lignes
alignées s'il est encore trop large), ou phrase qui continue par un mot (« …
en oubliant l'eau » au lieu de « … : »). Corrigé le 12/12 dans
`electrochimie-corrosion` (5 calculs centrés, 15 à 20 px de trop),
`ph-acides-bases-terminale` (erreur fréquente de l'exercice 2, 6 px) et
`deuxieme-loi-de-newton-terminale` (v_z à la ligne de but, 31 px ;
discriminant, 6 px) ; vérificateurs régénérés.

**Fins de ligne : LF.** Les fichiers du dépôt sont en LF (`git ls-files --eol`
→ `i/lf w/lf`). Python sous Windows écrit en CRLF avec `write_text` : écrire
avec `write_bytes(t.encode("utf-8"))`, puis contrôler qu'aucun `.md` ou `.py`
des pages n'a de `\r\n`.

Règles données par le propriétaire (à respecter sans lui redemander) :

1. **Choisir les thèmes les plus recherchés**, toutes classes confondues (pas
   forcément la Terminale) : suggestions de Google (« soupe alphabétique » sur
   « exercice corrigé <classe> … », « exercices <classe> maths … ») et pages
   déjà classées. Une page = une classe + un thème (« calcul littéral 3e »).
2. **4 exercices** par page (consigne du 08/12/2026, qui remplace celle des
   5 exercices du 07/12 ; toutes les pages, y compris celles déjà faites,
   ramenées à 4 le 08/12) :
   3 exercices sur les sous-thèmes les plus cherchés, du plus simple au plus
   difficile (fusionner deux sous-thèmes proches dans un même exercice si
   besoin), puis 1 exercice type examen (« type brevet » seulement en 3e,
   « type bac » au lycée, « synthèse » avant la 3e). Plus, on donne trop
   gratuitement (l'abonnement en souffre). `[ABONNEMENT]` après l'exercice 2,
   `[OUTIL]` après le 3 quand la page a un outil.
   Depuis le 11/12 : **plus de maths** ; la physique-chimie, une page après
   l'autre, dans sa rubrique `exercices-corriges-physique-chimie/` (décision
   du 11/12, qui remplace celle du 08/12). L'onglet « Calculateurs » viendra
   plus tard.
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
8. **Un outil interactif seulement si les élèves le cherchent** (décision du
   08/12/2026) : on crée un calculateur uniquement quand une recherche
   « calculatrice / calculateur <thème> » montre une vraie demande, car un
   outil coûte environ 40 % du temps d'une page et le référencement vient
   surtout du texte, des images et de la FAQ. Sinon, page sans `[OUTIL]` ni
   champ `outil` (exemple : `thales-3e`). Quand il y en a un : son résultat
   est écrit dans la page sans JavaScript, et il est vérifié.
9. **Schémas** : noms de fichiers en mots séparés par des tirets (adresse de
   l'image = recherche Google Images), texte alternatif précis ; le JSON-LD
   déclare chaque exercice (`hasPart`) et chaque image (`ImageObject`).
10. `verifier.py` recalcule tous les nombres de l'énoncé et du corrigé, et
    contrôle l'outil ; captures 390 / 820 / 1 440 px sans débordement.
    **Aucune formule rétrécie sur téléphone** :
    `node scripts/ressources/controle-formules-telephone.mjs <adresse>` doit
    répondre « Aucune formule rétrécie ». Une longue chaîne d'égalités
    s'écrit sur plusieurs lignes (`\begin{aligned}`), jamais sur une seule.
    **Aucun tableau de signes ou de variations qui dépasse** : à 390 et à
    360 px, dans une étape, il reste environ 275 px (un tableau à 3 valeurs de
    x tient, un tableau à 4 valeurs avec −∞ et +∞ dépasse). Un tableau à
    4 valeurs se place donc juste après l'étape, hors de l'encadré, avec un
    nom court en tête de ligne (`p(x)` plutôt que `x^2 - 4x + 1`, `x_1` et `x_2`
    plutôt que `2 - \sqrt{3}`, définis dans l'étape). Le même
    `controle-formules-telephone.mjs` le contrôle (depuis le 08/12) : il doit
    aussi répondre « Aucun tableau de signes ou de variations ne dépasse ».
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
14. **Retirer un exercice d'une page faite** (les 12 premières pages sont
    passées de 5 à 4 exercices le 08/12) : renuméroter les exercices, le
    tableau et les `[IMAGE_n]`, remettre `[ABONNEMENT]` et `[OUTIL]` à leur
    place, corriger le conseil (« Après l'exercice 3 »), la description, le
    chapo, les mots-clés et le texte de la carte (puis la recompiler), et tout
    renvoi « question k » ou « exercice k » du texte. Dans `verifier.py` :
    retirer les contrôles de l'exercice **avant** de renuméroter, car les
    données rangées par numéro d'exercice (dictionnaires `{4: …}`, couples
    `(5, 2)`, positions `list(fig)[8:12]`, `INFO["figures"][18]`) ne se
    renumérotent pas seules ; un `range(1, 6)` peut aussi servir à autre chose
    qu'aux exercices (formes de test d'un outil) ; un seuil de contrôle
    (`nb_relations >= …`) ne se baisse que de ce que l'exercice retiré
    apportait. Enfin, retirer de `figures/figures.py` les dessins qui ne
    servent plus (chaque schéma restant doit sortir identique) et
    renuméroter ses commentaires.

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
- Le générateur colle à la formule l'unité ou la ponctuation qui la suit
  (espace insécable) : « formule + m/s » ne se coupe pas non plus. Contrôle :
  `node scripts/ressources/controle-formules-telephone.mjs <adresse>` (formules
  rétrécies, tableaux, ponctuation seule en début de ligne et, depuis le 12/12,
  formules qui sortent de plus de 4 px de leur bloc, à 390 et 360 px). À
  reprendre : relevé du 12/12 sur les pages de maths d'exercices corrigés,
  18 pages avec des calculs qui dépassent (jusqu'à 37 px) ou une ponctuation
  seule en début de ligne : calcul-litteral-4e, calcul-litteral-5e,
  equations-4e, equations-de-droites-seconde, equations-differentielles-terminale,
  exponentielle-premiere, fonctions-seconde, fractions-6e,
  geometrie-espace-terminale, integrales-terminale, nombres-decimaux-6e,
  nombres-relatifs-5e, perimetres-aires-6e, probabilites-conditionnelles-premiere,
  produit-scalaire-premiere, suites-premiere, trigonometrie-premiere, volumes-3e
  (remède : calcul centré, au besoin sur deux lignes alignées ; mettre à jour
  le vérificateur de la page s'il fige la phrase). Les pages de
  physique-chimie sont toutes propres.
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
- Un exposant ne se pose JAMAIS dans un nœud à part placé à la main (le « 4 » de
  3⁴ et le « n » de 10ⁿ flottaient loin de la base, 10/12/2026) : écrire la
  puissance d'un seul tenant, `$3^{\color{otOrange}4}$`, LaTeX place l'exposant.
- Un crochet ou un trait qui désigne une partie d'une formule ne se place jamais
  à des coordonnées devinées (celui de −2⁶ tombait entre le « − » et le « 2 ») :
  le MESURER avec des nœuds fantômes de même police posés au même point
  (`\phantom{-}` et `\phantom{-2}` encadrent le « 2 »), ou utiliser
  `\underbrace` dans la formule. `\underline` ne prend pas la couleur et ressemble
  à une barre de fraction. Une suite de facteurs s'écrit en UNE formule
  (espacement régulier), pas en nœuds alignés à la main.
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
- l'accueil des ressources : grandes cartes « Toutes les rubriques »
  (`RUBRIQUES_ACCUEIL`), puces « Choisir sa classe » (maths et physique-chimie)
  et volets « Tous les exercices corrigés, thème par thème » (voir § 13) ;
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
`exercices-corriges-chimie-superieur/electrochimie-corrosion` (déplacée le 11/12 dans les exercices de physique-chimie, puis le 14/12 dans les exercices de chimie du supérieur ; niveau Supérieur :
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

## 13. Accueil des ressources (refait le 11/12/2026)

Demande du propriétaire : une page d'accueil « pas trop dense », qui fasse
professionnelle, mieux faite pour Google et les IA, avec l'essentiel en haut.
Code : `donneesAccueil` (`formulaires.mjs`), `pageAccueil` (`pages.mjs`),
`faqAccueil`, `jsonldAccueil`, `markdownAccueil`, `llmsTxt` (`seo.mjs`),
bloc « Accueil des ressources » de `ressources.css` (classes `ra-`).

Ce qui a été fait :
- **Haut de page** : un seul H1 calculé (« Ressources gratuites de maths et de
  physique-chimie »), un chapeau court et citable, la recherche, trois atouts
  (`ATOUTS_ACCUEIL` de `pages.mjs` : gratuit et sans inscription, corrigés pas à
  pas, programmes officiels) et la date de mise à jour (la plus récente des pages).
- **Toutes les rubriques** : grandes cartes pour les rubriques principales
  (exercices de maths, exercices de physique-chimie, formulaires, tables,
  méthodes et calculateurs, physique-chimie), petites cartes « Aussi en accès
  libre » pour les autres. Le choix est la 4e valeur (`principale`) de
  `RUBRIQUES_ACCUEIL`.
- **Exercices du supérieur à part** (demandes du propriétaire du 14/12/2026 :
  « les études supérieures dans des pages à part », « juste pour les exercices
  corrigés, pas pour les formulaires », « exercices corrigés de maths supérieur,
  un autre pour physique et un pour chimie ») : **une rubrique par matière**,
  faite par `rubriqueSuperieur()` dans `formulaires.mjs` :
  `RUBRIQUES.superieurMaths`, `superieurPhysique`, `superieurChimie`, adresses
  `/ressources-gratuites/exercices-corriges-<maths|physique|chimie>-superieur/<slug>/`,
  dossiers `contenu/exercices-corriges-<matière>-superieur/<slug>/`. Le champ
  `section` d'une page est son **thème** (liste `sections` de la matière :
  analyse, algèbre… ; ajouter le thème à la liste avec la première page qui en
  a besoin, sinon la construction s'arrête) ; `theme` = le nom de la page seul
  (« Électrochimie et corrosion ») ; `niveaux` = `["Supérieur"]`. Filtre
  « Tous les thèmes » ; pas de classe dans les données structurées
  (`sectionsThemes`) ; appel au prof de physique-chimie pour la physique et la
  chimie, « préparer les partiels ou les concours » (`examens`). Sur l'accueil,
  chaque rubrique est une **grande carte comme les autres**, après « Formules
  de physique-chimie », avec le nombre d'exercices et le public (« Prépa, BUT,
  BTS, licence », champ `public`) ; aussi dans la FAQ « Pour quelles classes ? »
  (`CONTENU_RUBRIQUE` de `seo.mjs`), `index.md` et `llms.txt`. **Une rubrique
  sans page n'a ni page ni carte** : maths et physique du supérieur
  apparaîtront d'elles-mêmes avec leur première page. Les rubriques d'exercices
  de maths et de physique-chimie n'ont que les classes de l'école (CE1 →
  Terminale, 5e → Terminale). Les formulaires du supérieur (développements
  limités, électrocinétique…) restent dans leurs rubriques. Première page :
  `exercices-corriges-chimie-superieur/electrochimie-corrosion` (thème
  `electrochimie`), déplacée le 14/12 ; ses deux anciennes adresses renvoient
  vers la nouvelle (`anciennesAdresses`).
- **Choisir sa classe** : une ligne par matière, classes regroupées par cycle ;
  chaque puce ouvre la liste filtrée (`?classe=…`), la maternelle ses sections.
- **Tous les exercices corrigés, thème par thème** : un volet fermé
  (`<details>`) par classe et par matière. Les liens sont dans le HTML (lus par
  les robots) sans charger l'écran.
- Puis encart cours particuliers, « Les plus recherchées » (`ACCES_RAPIDE`),
  `appelsAction` et la FAQ.
- **Référencement** : title de 65 caractères au plus, description de 140 à 160
  caractères (`donneesAccueil` s'arrête sinon), JSON-LD CollectionPage avec la
  liste des rubriques (ItemList), FAQPage, BreadcrumbList ; version Markdown
  `/ressources-gratuites/index.md` et `llms.txt` écrits avec les mêmes données.

Règles pour garder la page légère :
1. **Aucun nombre ni liste écrits à la main** : comptes, classes, étendues
   (« du CE1 à la Terminale ») et date viennent de `donneesAccueil(pages)` ou de
   `vitrineContent.js`. Une nouvelle page d'exercices (maths ou physique-chimie)
   apparaît seule : puce de classe, volet, compte, JSON-LD, index.md, llms.txt.
2. **Nouvelle rubrique** : l'ajouter à `RUBRIQUES_ACCUEIL` en petite carte
   (`principale` à `false`), sauf décision du propriétaire ; 6 grandes cartes au plus.
3. **Pas de liste de thèmes ouverte** : le détail reste dans les volets fermés
   et sur les pages de rubrique (liens « Tout voir »).
4. **Un seul H1** ; H2 pour les sections, H3 pour les cartes et les colonnes.
5. **FAQ** : une question s'ajoute dans `faqAccueil` et nulle part ailleurs ;
   la page et le JSON-LD la reprennent ensemble (jamais de texte différent).
6. **Styles** : classes `ra-` propres à l'accueil ; ne pas modifier les classes
   communes `rg-` pour l'accueil. Sur téléphone (640 px et moins), le texte des
   cartes est masqué : le titre et le compte doivent suffire.
7. **Contrôles** après chaque modification : captures à 360, 390 et 1 440 px
   (aucun débordement), un seul H1, JSON-LD valide, FAQ affichée = FAQ du
   JSON-LD, liens du contenu finissant par « / ».

**Aperçu local toujours à jour (14/12/2026)** : pendant `npm run dev`, le
serveur refait `.ressources-local` tout seul (`regenererRessources` de
`vite.config.js`) au démarrage puis 3 s après chaque modification d'une page
(`contenu/`), du générateur (`scripts/ressources/`), de `src/config/` ou des
styles des contenus. Environ une minute ; l'ancienne version reste servie
pendant ce temps ; la console affiche « [ressources] pages gratuites à jour »
(ou l'erreur qui a arrêté la génération). Plus besoin de lancer
`npm run ressources:local` à la main. En ligne, les comptes sont recalculés à
chaque `npm run build`.

Bon à savoir : l'en-tête, le pied de page et les appels communs écrivent
`/tarifs`, `/cours-particuliers`… sans « / » ; à la construction,
`scripts/vitrine/prerendu.mjs` (`liensAvecBarre`) ajoute le « / » final dans
toutes les pages de `dist`. En local (`.ressources-local`), c'est normal de les
voir sans « / ».
