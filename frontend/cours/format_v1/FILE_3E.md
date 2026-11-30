# 3e (brevet) — passage au format v1 (GO de l'utilisateur le 2026-11-03)

Consigne du propriétaire : « vas-y 3e ; il faut faire attention à avoir des exercices
complets, pédagogiques et bien structurés ». 2 agents à la fois, effort high, import
dès « pret » avec `outils/publier_lot.ps1 3e <ids…>`.

Contenu de départ : 18 notions × 21 exercices + notion 253 « Sujets type brevet »
(10 sujets), faits le 27/10 en ANCIEN format (HTML), figures matplotlib.
Export + conversion automatique refaits le 03/11 (`chantier/3e/`).

## Consigne de lot (à lire par chaque agent)

1. **Programme** : cycle 4, attendus de fin de 3e (programme en vigueur, ajustements
   2025 compris). Titres de cours et fiche = intitulé de la notion. Tout ce qui est
   hors programme ou faible est réécrit (« même si nécessaire de refaire de zéro, tu refais »).
2. **Conversion propre** : la conversion automatique est un point de départ. Relire
   CHAQUE bloc : cours structuré façon manuel (définitions, propriétés, méthodes,
   exemples, erreurs fréquentes, à retenir), fiche dense et claire.
3. **Exercices complets et pédagogiques** (priorité du propriétaire) : énoncé clair
   avec questions numérotées ; corrigé (`Étapes:`) avec méthode, étapes détaillées,
   résultat encadré, erreur fréquente / à retenir ; `Solution:` courte. Progression
   Découverte → Entraînement → Problème → Type brevet. Doublons et exercices
   faibles remplacés (même Id, nouveau titre permis). Titres « Type - Sujet ».
4. **Figures** : TOUTES refaites au style des livres (`figures_livre.py`), aucune
   ancienne image matplotlib conservée. Présentes partout où elles aident : cours,
   fiche, énoncé (sans donner la réponse) ET corrigé (complétée en vert). Jamais de
   texte sur un trait, rien ne déborde, lisible sur téléphone. Scratch : rendu propre
   et lisible (blocs) si la notion en a.
5. **Calculs** : tout vérifié avec sympy (`verif_*.py`), programmes exécutés.
6. **Téléphone** : regarder les captures ; découper toute formule coupée ou réduite.
7. **Fin** : `verifier_notion.py --navigateur` = 0 problème (si Chrome bloque à la
   fermeture : vérificateur sans navigateur + `controle_apercu.mjs` avec délai,
   n'arrêter que ses propres processus). `etat.json` = « pret », RAPPORT.md complet.

Interdits : aucune écriture en base, aucun git, seulement ses dossiers, aucun bloc
supprimé, aucune ligne `Id:` existante modifiée. Respecter `outils/.verrous`.

## Lots

| Lot | Notions | Statut |
|---|---|---|
| C1 | 232 Thalès et triangles semblables, 244 Pythagore | IMPORTÉ 10 h 07 |
| C2 | 233 Rationnels et fractions, 234 Puissances, racines, écriture scientifique | IMPORTÉ 10 h 28 |
| C3 | 235 Arithmétique, 236 Calcul littéral | IMPORTÉ 10 h 09 |
| C4 | 237 Équations, 238 Proportionnalité et pourcentages | IMPORTÉ 10 h 44 |
| C5 | 239 Grandeurs et mesures, 240 Notion de fonction | IMPORTÉ 10 h 58 |
| C6 | 241 Fonctions linéaires et affines, 242 Statistiques | IMPORTÉS (241 11 h 33, 242 11 h 53 — 242 : corrigés 2332, 2334 Q2/Q5 à enrichir, vue téléphone des corrigés modifiés à faire) |
| C7 | 243 Probabilités (IMPORTÉ 11 h 34), 245 Trigonométrie (à faire) |  |
| C8 | 246 Transformations du plan, 247 Géométrie dans l'espace | à faire |
| C9 | 248 Algorithmique et programmation, 250 Raisonner et démontrer | à faire |
| C10 | 253 Sujets type brevet (10 sujets + méthode + fiche) | à faire |

Après le dernier lot : prévenir l'utilisateur. (Rappel : la 4e est aussi en ancien format.)

## Session du 03/11 (consigne : 3 agents, la MOITIÉ des chapitres, STOP à 12 h 00 au plus tard)
- 09 h 10 : C1, C2, C3 lancés ; heure limite donnée aux agents : « pret » à 11 h 30.
- C4/C5 lancés seulement s'il reste assez de temps (≥ 75 min avant 11 h 30) ; sinon pour la prochaine session.
- 11 h 30–12 h 00 : imports puis arrêt complet.
- 10 h 28 : C2 importé ; pas de nouveau lot (moins de 75 min avant 11 h 30) — objectif de la session = C1–C5 (10 notions).
- 10 h 58 : C1–C5 IMPORTÉS (10 notions sur 19 : 232–240, 244). ARRÊT de la session comme demandé (moitié des chapitres).
  Reste : C6 (241, 242), C7 (243, 245), C8 (246, 247), C9 (248, 250), C10 (253 sujets brevet). Reprendre seulement sur GO.
- 11 h 13 : 3 agents, UN par chapitre : 241, 242, 243 ; limite « pret » 11 h 55 (≈ 45 min demandé).
- 11 h 53 : 241, 242, 243 IMPORTÉS → 13 notions sur 19. Arrêt. Reste 245, 246, 247, 248, 250, 253 (brevet).

## Session du 03/11 après-midi (GO « je te laisse finir brevet » à 13 h 21)
- Objectif : finir la 3e (245, 246, 247, 248, 250, 253). 3 agents, UN par chapitre ; quand un agent finit → import, puis lancement du suivant.
- 13 h 22 : 245, 246, 247 lancés ; limite « pret » 14 h 35. Ensuite 248, 250, 253.
- 13 h 25 : le propriétaire supprime toute heure limite : « il faut tout finir ». Agents prévenus ; on va jusqu'au bout des 6 chapitres.
- 14 h 06 : 245 IMPORTÉ ; 14 h 08 : 246 IMPORTÉ → 15 sur 19. 14 h 10 : 248 et 250 lancés (247 en vérification). 253 brevet lancé quand 247 finit.
- 14 h 23 : 247 IMPORTÉ (22 ex., nouvel exercice 5567) → 16 sur 19. 253 découpé en 2 agents successifs (même fichier) :
  partie A = cours, fiche, sujets 01–05 (lancée 14 h 25) ; partie B = sujets 06–10 + contrôle final, après A.
- 253 partie A finie (cours, fiche, sujets 01–05 ; format vérifié : note de service BO n° 33 du 04/09/2025, partie 2 = 12 pts + 2 pts rédaction) → partie B (sujets 06–10) lancée.
- 16 h 15 : 253 IMPORTÉ (10 sujets, 939 contrôles ; erreurs corrigées : traversée s10, inéquation s08, script s08, √50 s09).
- **FIN 3e — 2026-11-03, 16 h 15 : 19/19 notions en v1 en production** (399 exercices, tous `contenu` = `question`).
  Reste mineur : 242 (corrigés 2332, 2334 Q2/Q5 à enrichir ; vue téléphone 2323, 2325, 2326 à regarder).
- 16 h 45 : 242 (finition) et 1re 164 (12 exercices, 5568–5570) IMPORTÉS ; contrôle après import : vérificateur OK sur les deux. TOUT EST FINI (sauf 4e, non demandée).
- 16 h 35 : moteur `optitabDoc.js` (local, à pousser) : « $x$ : », « $x$ ; », « « $x$ » » liés (otm-nb) → plus de ponctuation seule en début de ligne après une formule.
- 16 h 25 : « finis tout mais ne fais pas la 4e » → 2 agents : finition 242 + enrichissement 1re 164 (9 → 11-12 exercices).
- 15 h 42 : 250 IMPORTÉ (9 exercices hors sujet remplacés ; déroulé du brevet retiré du cours → 253) → 18 sur 19. Reste 253 partie B.
- 15 h 22 : 248 IMPORTÉ (tableur retiré : hors chapitre ; module Scratch réutilisable `248_*/figures/scratch.py`) → 17 sur 19.

## Reprise des schémas (consigne du 17/11 : schémas partout où c’est nécessaire, cours et corrigés)
- 17/11 13 h 54 : **232 Théorème de Thalès et triangles semblables — reprise des schémas en ligne** (3e 1/19). Suivant : 233.
- 17/11 14 h 13 : **233 Nombres rationnels et fractions — reprise des schémas en ligne** (3e 2/19). Suivant : 234.
- 17/11 14 h 17 : **234 Puissances, racines et écriture scientifique — reprise des schémas en ligne** (3e 3/19). Suivant : 235.
- 17/11 14 h 21 : **235 Arithmétique et nombres premiers — reprise des schémas en ligne** (3e 4/19). Suivant : 236.
- 17/11 14 h 25 : **236 Calcul littéral — reprise des schémas en ligne** (3e 5/19). Suivant : 237.
- 17/11 14 h 30 : **237 Équations — reprise des schémas en ligne** (3e 6/19). Suivant : 238.
- 17/11 14 h 35 : **238 Proportionnalité et pourcentages — reprise des schémas en ligne** (3e 7/19). Suivant : 239.
- 17/11 14 h 39 : **239 Grandeurs et mesures — reprise des schémas en ligne** (3e 8/19). Suivant : 240.
- 17/11 14 h 44 : **240 Notion de fonction — reprise des schémas en ligne** (3e 9/19). Suivant : 241.
- 17/11 14 h 48 : **241 Fonctions linéaires et affines — reprise des schémas en ligne** (3e 10/19). Suivant : 242.
- 17/11 14 h 52 : **242 Statistiques — reprise des schémas en ligne** (3e 11/19). Suivant : 243.
- 17/11 14 h 56 : **243 Probabilités — reprise des schémas en ligne** (3e 12/19). Suivant : 244.
- 17/11 15 h 00 : **244 Théorème de Pythagore — reprise des schémas en ligne** (3e 13/19). Suivant : 245.
- 17/11 15 h 04 : **245 Trigonométrie du triangle rectangle — reprise des schémas en ligne** (3e 14/19). Suivant : 246.
- 17/11 15 h 08 : **246 Transformations du plan — reprise des schémas en ligne** (3e 15/19). Suivant : 247.
- 17/11 15 h 13 : **247 Géométrie dans l'espace — reprise des schémas en ligne** (3e 16/19). Suivant : 248.
- 17/11 15 h 14 : **248 Algorithmique et programmation — reprise des schémas en ligne** (3e 17/19). Suivant : 250.
- 17/11 15 h 17 : **250 Raisonner et démontrer — reprise des schémas en ligne** (3e 18/19). Suivant : 253.
- 17/11 15 h 18 : **253 Sujets type brevet — reprise des schémas en ligne** (3e 19/19). Suivant : 2nde.

**REPRISE DES SCHÉMAS DE LA 3e TERMINÉE (17/11 15 h 18)** : 19/19 vérifiés ; ajouts en ligne dans 232 à 247 et 250 ; 248 et 253 déjà complets.

## Transition texte → images et retrait des doublons (29/11)
Consigne : de la 3e au CE2, un peu plus d'images et un peu moins de texte à chaque classe (seuils GRADUES de controle_pedagogie.py) ; méthode + étapes + résultat + erreur fréquente à chaque question ; exercices en double retirés (exercices_retires.txt, suppression en base avec sauvegarde par retirer_exercices.py --max=21).
- 29/11 17 h 42 : **233 Nombres rationnels et fractions** — en ligne (17 h 16), doublon 2113 retiré (17 h 26, sauvegarde retirer_exercices_233_20261129-172623.json). 20 exercices. Suivant : 234.
- 29/11 17 h 57 : **235 Arithmétique et nombres premiers** — transition faite, doublons 2144, 2191, 2154, 2156 retirés. 17 exercices. Suivant : 236.
- 29/11 18 h 08 : **236 Calcul littéral** — transition faite, doublons 2177 et 2173 retirés. 19 exercices. Suivant : 237.
- 29/11 18 h 18 : **237 Équations** — transition faite, doublon 2218 retiré. 20 exercices. Suivant : 238.
- 29/11 18 h 28 : **238 Proportionnalité et pourcentages** — transition faite, doublons 2241, 2246, 2239 retirés. 18 exercices. Suivant : 239.
- 29/11 18 h 39 : **239 Grandeurs et mesures** — transition faite, doublon 2265 retiré. 20 exercices. Suivant : 240.
- 29/11 18 h 52 : **240 Notion de fonction** — transition faite, doublons 2281 et 2283 retirés. 19 exercices. Suivant : 241.
- 29/11 19 h 02 : **241 Fonctions linéaires et affines** — transition faite, doublons 2308, 2313, 2310, 2314 retirés. 17 exercices. Suivant : 242.
- 29/11 19 h 10 : **242 Statistiques** — transition faite, doublons 2317, 2324, 2328, 2331, 2333 retirés. 16 exercices. Suivant : 243.
- 29/11 19 h 18 : **243 Probabilités** — transition faite, doublons 2341, 2344, 2353, 2354 retirés. 17 exercices. Suivant : 244.
- 29/11 19 h 23 : **244 Théorème de Pythagore** — transition faite, doublons 2372, 2371, 2374 retirés. 18 exercices. Suivant : 245.
- 29/11 19 h 41 : 246 Transformations du plan : doublon 2411 retiré (20 exercices), 19 schémas de corrigés, méthode + erreur fréquente partout, 8 « À retenir ».
- 29/11 19 h 54 : 247 Géométrie dans l'espace : doublons 2435 et 2433 retirés (20 exercices), 24 schémas de corrigés, méthode + erreur fréquente partout, 8 « À retenir ».
- 29/11 20 h 06 : 248 Algorithmique et programmation : doublons 2443, 2455, 2454 retirés (18 exercices), 14 schémas de corrigés, méthode + erreur fréquente partout, cours et fiche allégés.
- 29/11 20 h 18 : 250 Raisonner et démontrer : doublons 2496 et 2497 retirés (19 exercices), 15 schémas de corrigés, 5 énoncés illustrés, 2 schémas de cours, cours et corrigés allégés.
- 29/11 08 h 14 : 253 Sujets type brevet : 233 questions complétées, 60 schémas de corrigés, cours (8 schémas) et fiche (4 images) allégés ; aucun doublon (10 sujets distincts).
