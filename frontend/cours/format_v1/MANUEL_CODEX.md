# Manuel complet : écrire un chapitre OptiTAB impeccable

Destiné à Codex et à tout agent qui écrit ou refait un chapitre du site (cours,
fiche, exercices, schémas). Il réunit tout ce qui a été appris en écrivant les
chapitres de 2026 (mathématiques CP → MPSI, physique-chimie Terminale et
Première). **Le lire en entier avant de commencer.** Pour la syntaxe exacte des
fichiers : `FORMAT.md`. Pour l'historique et l'orchestration : `GUIDE_CHANTIER.md`.

Le propriétaire est francophone et non technicien. Il veut un résultat « ultra
propre, impeccable, professionnel », des schémas rigoureux partout où ils
aident, et des comptes rendus **courts, en français**.

---

## 1. Règles absolues

1. `backend/.env` pointe sur la base de **PRODUCTION** : tout ce qui est écrit
   en base est en ligne immédiatement. Toujours une **sauvegarde** et une
   **simulation** avant d'écrire. Ne publier qu'avec l'accord du propriétaire
   pour la session.
2. **Aucun `git commit` ni `git push`** sans accord explicite du propriétaire.
3. **Rien sur le Bureau** (ni livre, ni PDF, ni audio).
4. Jamais le nom **SWEELCO** sur le site, jamais de nom d'auteur (signer
   « l'équipe pédagogique OptiTAB » si besoin).
5. Ne jamais travailler dans un dossier de chapitre dont `etat.json` est
   « en_cours » pour un autre agent.
6. **Antislashs** : écrire les fichiers LaTeX et Python avec un éditeur ou un
   script Python enregistré dans un fichier, **jamais** par heredoc Bash ni
   `sed` (les `\f`, `\b`, `\\` y sont corrompus). En Python, chaînes LaTeX en
   `r"…"` ou antislashs doublés.
7. `etat.json` toujours en UTF-8 **sans BOM** (jamais `Set-Content` de
   PowerShell) : utiliser `outils/chaine/pret.py`.
8. Ne jamais changer une ligne `Id:` existante ni retirer un bloc d'exercice en
   ligne : l'historique des élèves y est rattaché. On remplace son contenu.

## 2. Où sont les choses

| Chemin (depuis `frontend/cours/format_v1/`) | Rôle |
|---|---|
| `chantier/<niveau>/<id>_<slug>/` | le dossier d'UN chapitre (une « notion ») |
| `…/source_en_ligne/` | ce qui est en ligne (lecture seule) : `meta.json` donne les identifiants du cours, de la fiche, des exercices |
| `…/cours_<idcours>.txt`, `…/fiche_<idfiche>.txt`, `…/exercices.txt` | les textes à écrire |
| `…/figures/figures.py` | les schémas (TikZ / pgfplots), un dictionnaire `FIGURES` |
| `…/figures/images/*.png` | schémas compilés (ne pas éditer) |
| `…/figures/plan.json` → `correspondance.json` | quelle image va à quel `[IMAGE_N]` |
| `…/verif_<id>.py` | vérification de TOUT le chapitre (§ 6) |
| `…/etat.json`, `…/RAPPORT.md` | statut et compte rendu |
| `outils/figures_livre.py` | compile un schéma et refuse les défauts de lisibilité |
| `outils/controle_pedagogie.py` | contrôle la profondeur (doit dire « conforme ») |
| `outils/verifier_notion.py`, `outils/controle_apercu.mjs` | contrôle de structure et rendu téléphone |
| `outils/chaine/` | chaîne de travail : `creer_verif.py`, `verif_tete.py`, `verif_pied.py`, `assembler.py`, `coupe_formules.py`, `planche_noms.py`, `publie.sh`, `pret.py`, `controle_base.py`, `exemples/` |
| `FILE_*.md` (ex. `FILE_PC_PREMIERE.md`) | suivi d'un niveau : une ligne par chapitre terminé |
| `backend/venv/Scripts/python.exe manage.py shell` | seul moyen de lire ou d'écrire la base |

**Modèles à imiter** (les plus récents et les plus rigoureux) :
`chantier/premiere-pc/494_ondes-mecaniques` à `498_mesures-et-incertitudes`,
`chantier/premiere-pc/478` et `479` (remis au niveau). Ouvrir leur cours, leurs
exercices, leur `figures/figures.py` et leur `verif_<id>.py` avant d'écrire.

## 3. Ce que contient un chapitre fini

### 3.1 Le cours (`cours_<id>.txt`)

- En-tête `Titre: <intitulé officiel du programme>`, puis `<!-- optitab:1 -->`.
- `::: objectifs`, `::: prerequis`, un court paragraphe d'accroche concret.
- Parties `## I. …`, `## II. …` (4 à 6 parties), avec des encadrés :
  `definition`, `formule` (formule centrée + liste des grandeurs et unités),
  `propriete`, `theoreme`, `methode` (étapes numérotées en gras), `exemple`
  (calcul complet posé), `remarque`, `attention`, `demonstration` si au programme.
- **Au moins 14 000 caractères**, au moins **3 figures** (4 de préférence),
  des exemples chiffrés, des erreurs à éviter.
- Une partie « … avec Python » si le programme le prévoit : bloc
  ```` ```python ```` exécuté, puis ```` ```console ```` avec la sortie EXACTE.
- Dernier bloc : `::: retenir` (5 ou 6 puces), dont la dernière est
  `- Fiche de synthèse dans l’onglet Fiches !`

### 3.2 La fiche (`fiche_<id>.txt`)

- `Titre: Résumé : <même titre que le cours>`, `<!-- optitab:1 -->`, `::: objectifs`.
- 4 parties courtes en puces (formules clés, méthodes), **1 figure** (`[IMAGE_1]`).
- Dernière partie `## V. Les pièges à éviter` avec
  `::: attention Les 5 erreurs classiques` (5 erreurs numérotées).

### 3.3 Les exercices (`exercices.txt`)

- **Lycée, prépa, physique-chimie : 12 exercices** = 3 `Découverte`,
  4 `Entraînement`, 3 `Problème`, 2 `Type bac` (ou `Type concours`), dans cet
  ordre, **5 questions chacun**. `Difficulté:` easy (Découverte), medium
  (Entraînement, Problème), hard (Type bac).
- **5e → CP : 10 exercices au plus** ; jamais « Type brevet » avant la 3e : le
  dernier type s'appelle `Synthèse`.
- Titres `Type - Sujet` uniques, sans le nom du chapitre.
- Un exercice neuf a `Id: nouveau-1`, `nouveau-2`… ; un exercice en ligne garde son Id.

Modèle d'un exercice :

```
=== Entraînement - Combien de photons ?
Id: nouveau-6
Difficulté: medium

Énoncé:
<!-- optitab:1 -->
Contexte concret en deux ou trois phrases.

Données : $h = 6{,}63 \times 10^{-34}$ J$\cdot$s ; …

[IMAGE_1]

1. Première question.
2. …
5. Cinquième question.

Étapes:
<!-- optitab:1 -->
## Question 1 : Titre court

::: methode
L’idée ou la formule à utiliser, en une ou deux phrases.
:::

::: etape Conversion
$\lambda = 532$ nm $= 5{,}32 \times 10^{-7}$ m.
:::

::: etape Calcul
$$E = \dfrac{1{,}989 \times 10^{-25}}{5{,}32 \times 10^{-7}}$$
$$E = 3{,}74 \times 10^{-19}\ \text{J}$$
:::

::: resultat
$E = 3{,}74 \times 10^{-19}$ J.
:::

::: attention Erreur fréquente
Laisser la longueur d’onde en nanomètres : le résultat serait un milliard de fois trop petit.
:::

## Question 2 : …
(… même structure, l’image du corrigé [IMAGE_2] placée juste avant le ::: resultat
de la question où elle sert …)

::: retenir
- Deux ou trois puces : ce qu’il faut retenir de l’exercice.
:::

Solution:
<!-- optitab:1 -->
1. Réponse courte.
…
5. Réponse courte.

===
```

**Chaque question du corrigé**, dans cet ordre et sans exception :
1. `::: methode` ;
2. **au moins deux** `::: etape Titre` (raisonnement, conversions, calcul posé, unités) ;
3. `::: resultat` (réponse avec unité et bon nombre de chiffres) ;
4. `::: attention Erreur fréquente` : **à CHAQUE question**, rédigée en mots,
   commençant souvent par un infinitif (« Oublier… », « Confondre… »,
   « Croire que… ») : l'erreur réelle d'un élève ET pourquoi elle est fausse.

Fin des `Étapes:` de chaque exercice : `::: retenir`. Le corrigé moyen fait
**au moins 3 000 caractères** par exercice. La `Solution:` reprend les réponses,
cohérentes mot pour mot avec les `::: resultat`.

## 4. Écrire juste et clair

- **Programme officiel** du niveau, rien de hors programme (sinon « Pour aller
  plus loin »). Exercices au niveau réel de la classe en France.
- Contextes concrets et vrais (valeurs réalistes, objets réels).
- **Arrondir seulement à la fin** ; une valeur intermédiaire est gardée avec un
  chiffre de plus et on le dit (« on garde un chiffre de plus pour la suite »).
- Chiffres significatifs cohérents avec les données ; virgule décimale `{,}`
  dans les formules (`2{,}5`) ; unités partout ; espaces insécables usuels.
- Choisir des données qui évitent les arrondis ambigus (une valeur qui tombe
  pile sur un 5 à arrondir, par exemple 487,5 ou z = 2,25 : soit changer la
  donnée, soit écrire le chiffre de plus).
- Calculer avec les constantes ARRONDIES données dans l'énoncé ; si le
  résultat diffère un peu de la valeur tabulée (ex. 658 nm calculés contre
  656 nm mesurés), l'expliquer dans le texte.
- Physique : ne jamais simplifier au point d'être faux. Exemples corrigés :
  un photon plus énergétique que l'énergie d'ionisation **ionise** l'atome
  (il ne « traverse » pas) ; une tension, une force, un sens de courant
  doivent être cohérents avec le schéma.
- Chimie : équations équilibrées en éléments ET en charges (vérifiées par
  `bilan()` dans `verif_tete.py`) ; mhchem `\ce{…}` ; tiret final en mhchem :
  `\bond{-}`.
- Pas d'emoji, pas de HTML, pas de couleur dans le texte.

**Largeurs pour le téléphone** (contrôlées par `verif_pied.py`) :
- formule en ligne `$…$` ≤ **28** caractères visibles (sinon `coupe_formules.py`
  la coupe en « …, soit … », ou la mettre en formule centrée) ;
- chaque ligne d'une formule centrée `$$…$$` ≤ **30** caractères visibles :
  une égalité par ligne, quitte à introduire le produit des constantes
  (« $h \times c = 1{,}989 \times 10^{-25}$ J$\cdot$m ») ;
- ligne de code Python ≤ **36** caractères (couper une liste sur deux lignes,
  passer par une variable intermédiaire) ;
- pas de code en ligne de plus de 30 caractères dans un énoncé ;
- tableaux de 3 colonnes au plus (un tableau de 6 colonnes ou plus est
  transposé en vertical).

## 5. Les schémas

### 5.1 Où et combien

- Au moins **un schéma dans CHAQUE énoncé** (`[IMAGE_1]`) qui **ne donne pas la
  réponse**, et **un dans CHAQUE corrigé** (`[IMAGE_2]`), complété : valeurs
  lues, constructions, réponses en vert (`otGreenDark`) ou en orange.
- Cours : 3 à 4 figures ; fiche : 1 figure.
- Davantage partout où cela aide (géométrie, courbes, montages, diagrammes). Consigne du 2026-11-23 :
  « toujours faire les schémas nécessaires dans l'exercice ET dans la correction quand c'est besoin » →
  relire chaque question du corrigé : si elle décrit un mouvement, une construction, un changement de
  point de vue ou une prévision, lui donner son propre schéma (`[IMAGE_3]`, `[IMAGE_4]`…).
- La numérotation `[IMAGE_N]` d'un exercice est commune à Énoncé, Étapes et
  Solution. `figures/plan.json` dit quelle figure va à quelle place (§ 6.2).

### 5.2 Rigueur (consignes du 2026-11-19 et du 2026-11-20 : « sois plus rigoureux sur les schémas »)

- **Un schéma est calculé à partir des mêmes données que le texte** : séries de
  mesures, niveaux d'énergie, positions, longueurs d'onde… sont définis UNE
  fois dans `figures.py` et relus par `verif_<id>.py`. Jamais de valeur placée
  à vue.
- Forces : chaque vecteur part de son point d'application (le poids en G,
  la réaction au contact), longueur proportionnelle à la valeur, une couleur
  par force.
- Échelle respectée, ou signalée (« schéma sans échelle », axe interrompu
  dessiné par un double trait oblique).
- Une longueur se cote là où elle est vraie : pendule → L le long du fil au
  repos (la hauteur d'un fil incliné vaut L cos θ, pas L).
- Optique : rayons construits géométriquement (image calculée par la relation
  de conjugaison puis rayons tracés) ; ombres limitées par les tangentes
  exactes à l'objet ; image renversée étiquetée en bas à gauche.
- Spectres : raies placées à leur longueur d'onde exacte, couleur calculée à
  partir de λ ; raie UV ou IR dessinée en gris et signalée invisible.
- Diagrammes d'énergie à l'échelle, niveaux étiquetés avec leurs valeurs ;
  axe interrompu signalé quand un niveau est très bas.
- Verrerie : liquide jusqu'au trait de jauge dans une fiole « prête », fiole
  vide si la solution reste à préparer ; ménisque lu en bas, œil à sa hauteur.
- Signaux, oscillogrammes : grille cohérente avec l'échelle annoncée
  (« 1,0 ms par division »), Δt mesuré entre deux points homologues.
- Graphes de mesures : moyenne, bande « moyenne ± écart-type », référence en
  pointillés, chaque série sur sa ligne.

### 5.3 Lisibilité (le compilateur refuse sinon)

- **Aucun texte sur un trait.** `figures_livre.py` compare la figure avec et
  sans texte et refuse toute étiquette posée sur un trait visible.
- **Aucun texte sur un aplat de couleur foncée** : le détecteur traite tout gris
  < 200 comme un trait. Solutions : étiquette **hors** de la couleur reliée par
  un **trait de rappel** (avec un petit point dans la zone), ou **pastille** de
  couleur + nom écrit à côté. Un aplat très clair (`otNavy!12`, `otOrange!20`)
  peut porter du texte.
- Aucune étiquette qui en touche une autre (le détecteur ne le voit pas
  toujours : **regarder chaque image**).
- Largeur ≤ 900 px conseillée, refus au-delà de 1 100 px : légendes longues
  sur deux lignes (`align=left`, `\\`), labels à deux lignes (« filtre\\cyan »).
- Fond blanc (`fill=white`) réservé aux cotes et graduations.

### 5.4 Fabrication

- `figures/figures.py` : un dictionnaire `FIGURES = {"nom": "<code tikz>"}` ;
  `PREAMBULE_EXTRA` pour les styles propres au chapitre (couleurs `cR`, `cV`…,
  styles `leg`, `legV`, `legG`, `legN`, `legO`, `vec`, `cote`). Le préambule
  commun (polices, palette `otNavy`, `otGreenDark`, `otOrange`, `otMuted`,
  `otInk`, style pgfplots `otWeb`) est dans `outils/figures_livre.py`.
- Noms : `c_<sujet>` (cours), `en<k>_<sujet>` (énoncé de l'exercice k),
  `ex<k>_cor` (corrigé de l'exercice k).
- Compiler UN schéma à la fois, depuis le dossier du chapitre :
  `PYTHONUTF8=1 python ../../../outils/figures_livre.py . <nom>`
  (une boucle sur les noms ; au plus 8 compilations LuaLaTeX en même temps sur
  la machine). Sortie : `figures/images/<nom>.png`. Lire chaque message `✗`
  (refus) et `⚠` (avertissement).
- **Regarder chaque image** : `python ../../../outils/chaine/planche_noms.py
  figures/images planche.png nom1 nom2 …` puis ouvrir `planche.png`. Vérifier
  en physicien : point d'application, échelle, sens, valeurs identiques au
  texte, rien qui se touche, rien de coupé.
- Techniques qui marchent :
  - positions d'étiquettes calculées (`anchor` selon l'angle, décalage
    perpendiculaire au trait) plutôt que tapées à la main ;
  - graphes pgfplots : `axis lines=left` + ligne de zéro tracée à part (avec
    `axis lines=middle`, les graduations tombent sur les courbes) ; légende
    sous le graphe avec `clip=false` et
    `\node at (axis description cs:0.5,-0.2) {…}` ; `scaled y ticks=false`
    quand on fixe les étiquettes ; jamais `scale` sur un `axis` (régler
    `width`/`height`) ; dans un `axis`, dérouler les boucles en Python plutôt
    qu'un `\foreach` ;
  - lignes d'étiquettes d'un tableau alignées avec `\strut` ;
  - zones d'intersection coloriées par `\clip` successifs.
- Piège Python : une chaîne qui n'est pas une f-string ne doit pas contenir
  `}}` (accolade en trop → erreur TikZ « Undefined control sequence ») ; dans
  une f-string, toute accolade LaTeX est doublée.

## 6. Vérifier

### 6.1 `verif_<id>.py` : tout est recalculé

Écrire un fichier « milieu » propre au chapitre, puis :

```
PYTHONUTF8=1 python outils/chaine/creer_verif.py chantier/<niveau>/<dossier> milieu.py
cd chantier/<niveau>/<dossier> && PYTHONUTF8=1 python verif_<id>.py
```

Le milieu (exemples complets dans `outils/chaine/exemples/`) :
- recalcule **toutes** les valeurs écrites (cours, fiche, chaque étape de chaque
  corrigé) avec `egal(x, attendu, décimales, "nom")` ou
  `sci(x, mantisse, chiffres, "nom")` ;
- importe `figures/figures.py` et vérifie que les données des schémas sont
  celles du texte ;
- exécute chaque programme (`lance(code)`), compare la sortie au bloc
  `console`, et exécute aussi les versions modifiées demandées par les questions ;
- vérifie les équations chimiques (`bilan(...)`).

La fin commune (`verif_pied.py`) contrôle : nombre et types d'exercices
(`TYPES_ATTENDUS` à redéfinir pour 10 exercices), titres, renvoi à la fiche,
méthode → étape → résultat → erreur fréquente à chaque question, `retenir`,
schéma dans chaque énoncé et chaque corrigé, largeur des formules, du code et
des tableaux. Il doit finir par **« TOUT EST JUSTE : n contrôles. »**

### 6.2 Images, formules, profondeur

1. `figures/plan.json` puis `python outils/chaine/assembler.py <dossier>` →
   écrit `correspondance.json` (refuse s'il manque une image, un texte
   alternatif d'au moins 15 caractères, ou si les `[IMAGE_N]` ne se suivent pas).
2. `PYTHONUTF8=1 python outils/chaine/coupe_formules.py <dossier>` : liste les
   formules en ligne trop larges ; `--appliquer` coupe celles qui peuvent
   l'être ; couper les autres à la main.
3. `PYTHONUTF8=1 python outils/controle_pedagogie.py <dossier>` → doit afficher
   « profondeur pédagogique conforme » (cours ≥ 14 000 caractères, corrigés
   assez détaillés, figures de corrigé, erreurs fréquentes, retenir).

## 7. Publier (seulement avec l'accord du propriétaire)

1. `bash outils/chaine/publie.sh <niveau> chantier/<niveau>/<dossier> <id>` :
   bloque si `verif` ≠ « TOUT EST JUSTE », si la pédagogie n'est pas
   « conforme », si `verifier_notion.py` signale un problème ou si le rendu
   téléphone montre un débordement, une formule cassée, une image manquante ;
   sinon passe `etat.json` à « pret » et lance `outils/publier_lot.ps1`
   (sauvegarde automatique, simulation, puis import ; les `nouveau-N` reçoivent
   leur vrai Id dans `exercices.txt`).
2. Si `verifier_notion.py` dit « Id d'exercice inconnu en ligne » : la copie
   `source_en_ligne/` est périmée → depuis `backend/` :
   `venv/Scripts/python.exe manage.py shell -c "import sys; sys.argv=['x','<id>']; exec(open(r'<chemin absolu>/outils/exporter.py', encoding='utf-8').read())"`
   (lecture seule), puis republier.
3. Contrôle en base (lecture seule) : `outils/chaine/controle_base.py` (mode
   d'emploi en tête du fichier) : chaque exercice présent, 2 images ou plus,
   5 erreurs fréquentes ; cours de la bonne longueur avec ses images.
4. Physique-chimie : activer la notion avec `outils/activer_pc.py` via
   `manage.py shell` (`sys.argv=['x','<id>']` = simulation, puis
   `['x','<id>','--appliquer']`) ; il active aussi le thème.
5. Exercices retirés (petites classes) : `outils/retirer_exercices.py <dossier>
   --appliquer` après la publication (sauvegarde automatique).
6. Publier **chapitre par chapitre**, dès qu'un chapitre est prêt.

## 8. Suivi et compte rendu

- Une ligne datée dans le `FILE_<niveau>.md` du niveau à chaque chapitre en
  ligne : ce qui a été fait, Id des exercices, nombre de contrôles, fichier de
  sauvegarde, « Suivant : … ».
- `RAPPORT.md` du chapitre : court, en français (contenu, figures, contrôles).
- Au propriétaire, après chaque chapitre en ligne : 2 ou 3 phrases et le
  tableau **Fait / Prochain / Restants**.

## 9. Pièges déjà rencontrés (ne pas les refaire)

- Texte posé sur un aplat coloré foncé → refusé : étiquette dehors + trait de rappel.
- Étiquettes de niveaux d'énergie trop rapprochées → augmenter l'échelle
  verticale ou retirer un niveau inutile ; axe interrompu pour le niveau fondamental.
- Cote tracée verticalement sur un objet incliné → fausse ; coter sur l'objet au repos.
- Réponse visible dans le schéma d'énoncé → refaire le schéma d'énoncé sans elle.
- Programme dont une ligne dépasse 36 caractères → couper.
- Somme ou calcul long écrit en ligne → le dire en mots ou le centrer sur plusieurs lignes.
- Cours trop court au premier jet → viser 14 000 caractères dès l'écriture.
- Valeur arrondie trop tôt → résultat final faux d'un chiffre : garder un chiffre de plus.
- Banque d'arrondis de Python (`round(2.5) = 2`) → choisir des données sans ex aequo.
- Chaîne non f-string contenant `}}` → erreur TikZ ; `\\` mal doublé → `\absent` au lieu d'un retour à la ligne.
- `etat.json` écrit avec un BOM → illisible par les outils.
- Copie `source_en_ligne/` vide ou ancienne → « Id d'exercice inconnu » : relancer `exporter.py`.
- **Le site affiche les formules avec MathJax 3.2.2, pas KaTeX.** MathJax refuse des formules que KaTeX
  accepte : `\mathrm{M_iM_{i+1}}` → « Double subscripts » en ligne (une lettre en indice suivie d'une lettre,
  dans `\mathrm`). Écrire `\mathrm{M_{i}M_{i+1}}`. Depuis le 23/11, `publie.sh` passe toutes les formules du
  chapitre dans MathJax (`outils/chaine/extraire_formules.py` + `test_mathjax.cjs`) et bloque s'il y a une erreur.
- Sur téléphone, l'élève ne peut pas mesurer un schéma à la règle : écrire dans l'énoncé les longueurs mesurées.

## 10. Liste de contrôle finale d'un chapitre

- [ ] Titre = intitulé officiel ; programme officiel couvert ; niveau de la classe.
- [ ] Cours ≥ 14 000 caractères, ≥ 3 figures, `retenir` final avec renvoi à la fiche.
- [ ] Fiche avec 1 figure et « Les 5 erreurs classiques ».
- [ ] 12 exercices (ou 10 en 5e → CP), types dans l'ordre, 5 questions chacun.
- [ ] Chaque question : méthode, deux étapes ou plus, résultat, erreur fréquente.
- [ ] `retenir` à la fin de chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [ ] Un schéma dans chaque énoncé (sans la réponse) et un dans chaque corrigé (complété).
- [ ] Chaque schéma regardé agrandi, en physicien ; données des schémas = données du texte.
- [ ] `verif_<id>.py` → « TOUT EST JUSTE » ; `controle_pedagogie.py` → « conforme ».
- [ ] Publication par `publie.sh` (avec l'accord du propriétaire), contrôle en base, activation si besoin.
- [ ] Ligne dans `FILE_<niveau>.md`, `RAPPORT.md`, compte rendu court au propriétaire.
