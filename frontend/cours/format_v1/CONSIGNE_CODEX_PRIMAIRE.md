# Consigne pour Codex — refonte CP, CE1, CE2, CM1, CM2 (rédigée le 2026-11-09)

Le propriétaire veut pour le primaire le MÊME résultat que pour la 5e et la 6e : ultra
propre, impeccable, pédagogique, au style des livres OptiTAB, avec schémas et figures
partout où ils aident. Il est francophone et non technicien : comptes rendus courts en
français, sans jargon.

## 0. Avant tout (obligatoire)
- `backend/.env` pointe sur la base et le stockage de PRODUCTION : tout ce qui est écrit
  est en ligne immédiatement. Toujours sauvegarde + simulation avant d'écrire.
- Aucun `git commit` / `git push` sans accord explicite du propriétaire.
- Ne jamais copier de livre, PDF ou audio sur le Bureau.
- Une autre IA (Claude) travaille en même temps sur `chantier/6e/` et `chantier/mpsi/` :
  n'y touche JAMAIS. Respecte les verrous `outils/.verrous` (outil de figures partagé).
  Préfixe tes fichiers temporaires par l'id de la notion. N'arrête que tes processus.

## 1. À lire d'abord (dans `frontend/cours/format_v1/`)
1. `GUIDE_CHANTIER.md` : méthode complète (pédagogie, structure des exercices et des
   corrigés, place des schémas, style des figures, contrôles).
2. `FORMAT.md` : syntaxe du format OptiTAB v1.
3. `FILE_5E.md`, section « Consigne de chapitre » (§ 0 à 7) : c'est LA règle à suivre,
   adaptée ici au primaire. `FILE_6E.md` : même chose, et le journal montre le rythme.
4. Chapitres modèles (structure, qualité des corrigés, figures énoncé/corrigé en vert) :
   `chantier/6e/129_*` à `chantier/6e/142_*` et `chantier/5e/*`. Lis au moins 2 chapitres
   complets (cours, fiche, exercices.txt, figures/figures.py, verif_<id>.py, RAPPORT.md).

## 2. Règles de chaque chapitre (identiques à la 5e / 6e)
- **Programme officiel en vigueur** pour la classe (cycle 2 : CP, CE1, CE2 ; cycle 3 :
  CM1, CM2 — programmes de mathématiques publiés en 2024-2025 ; vérifie le texte exact
  sur eduscol / BO). TOUTES les capacités de la notion couvertes, rien des classes
  suivantes (sauf « Pour aller plus loin »). Vrais exercices de la classe en France.
- **10 exercices AU PLUS par chapitre**, tous différents (aucune copie où seuls les
  nombres changent). Types : Découverte, Entraînement, Problème, **Synthèse** —
  JAMAIS « brevet ». Titres « Type - Sujet ».
- Exercices en trop ou en double : on garde les meilleurs Id (réécrits), les autres
  Id vont dans `exercices_retires.txt` (un Id par ligne + la raison), ils seront
  supprimés en base à la publication. Nouveaux exercices : `Id: nouveau-N` avec une
  clé JAMAIS utilisée dans `sauvegardes/avant_import_*.json` du dossier.
- **Corrigés complets et pédagogiques** : méthode, étapes, résultat encadré, erreur
  fréquente / « À retenir », adaptés à l'âge (phrases courtes, vocabulaire de la classe).
- **Cours et fiche réécrits façon manuel** : on part d'une situation concrète, puis la
  règle, des exemples, les erreurs fréquentes, « À retenir ». Fiche courte et claire.
- **Figures partout où elles aident** (au primaire : presque partout — quantités,
  collections, bandes, droites graduées, monnaie, horloges, mesures, solides, quadrillages,
  tableaux, frises) : style des livres via `outils/figures_livre.py`. Dans l'énoncé SANS
  la réponse ; dans le corrigé complétée EN VERT. Jamais de texte sur un trait, aucun
  débordement, lisibles sur téléphone. Les anciennes images sont remplacées.
- **Sources** : livres OptiTAB `livre/livre-maths/livre-cp`, `livre-ce1`, `livre-ce2`,
  `livre-cm1`, `livre-cm2` (cours, exercices, corrigés, figures TikZ) — à adapter au
  site, jamais copier de PDF ailleurs que dans le projet.
- **Vérifications** : `verif_<id>.py` (sympy / calculs exacts) recalcule chaque nombre,
  chaque réponse et les valeurs des figures ; `verifier_notion.py --navigateur` =
  0 problème ; captures téléphone regardées en 1 ou 2 passes ; relecture finale comme un
  élève de la classe ; `etat.json` = « pret » ; `RAPPORT.md` + `COUVERTURE.md`.

## 3. Organisation
- Ordre : **CM2 → CM1 → CE2 → CE1 → CP**, chapitre par chapitre.
- Les dossiers actuels `chantier/cp/01_*`, `chantier/cm2/…` datent d'une conversion en
  LOT du 02/11 (scripts `rediger_lot.py`, etc.) : ce ne sont PAS des modèles. Avant de
  commencer un niveau, déplace-les dans `chantier/<niveau>/_ancien_lot_20261102/`.
- `outils/exporter.py` ne connaît pas encore ces niveaux : ajoute dans `NIVEAUX`
  `50: "cm2", 51: "cm1", 52: "ce2", 53: "ce1", 54: "cp"` (contextes en base), puis
  ré-exporte le niveau (`sys.argv=['x','--contexte','50']`) : un dossier
  `<id>_<slug>/source_en_ligne/` par notion = l'état en ligne, qui fait foi.
- Crée `FILE_CM2.md` (puis CM1…) sur le modèle de `FILE_6E.md` : file des notions,
  statut, journal horodaté.
- État en ligne au 09/11 : CP 30 notions / 270 ex., CE1 32 / 288, CE2 36 / 324,
  CM1 21 / 315, CM2 21 / 441 (tous actifs).

## 4. Publication — chaque chapitre dès qu'il est prêt
Depuis PowerShell (remplacer <niveau> et <id>) :
```
$env:PYTHONIOENCODING='utf-8'; $o='C:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1'
& "$o\outils\publier_lot.ps1" <niveau> <id>
Set-Location C:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\backend
$d=(Get-ChildItem "$o\chantier\<niveau>" -Directory -Filter '<id>_*').FullName
.\venv\Scripts\python.exe manage.py shell -c "import sys; sys.argv=['x', r'$d', '--appliquer']; exec(open(r'$o\outils\retirer_exercices.py', encoding='utf-8').read())"
```
`publier_lot.ps1` fait sauvegarde, simulation puis mise en ligne ; `retirer_exercices.py`
supprime (avec sauvegarde) les Id de `exercices_retires.txt`. Vérifie que `publier_lot.ps1`
accepte bien le niveau (sinon adapte-le prudemment, en simulation d'abord).
Après chaque chapitre : mettre à jour `FILE_<NIVEAU>.md` et prévenir le propriétaire en
3 à 5 lignes (exercices, figures, contrôles).
