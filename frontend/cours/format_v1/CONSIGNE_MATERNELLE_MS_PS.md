# Consigne — pages de thème « Maternelle » Moyenne et Petite Section (2026-11-10)

La consigne de la Grande Section s'applique INTÉGRALEMENT :
`frontend/cours/format_v1/CONSIGNE_MATERNELLE_GS.md` (la lire en entier), avec ces
différences :

1. **Modèles** : la page pilote `frontend/contenu/maternelle/compter-jusqu-a-10-grande-section/`
   et les 8 autres pages GS déjà faites dans `frontend/contenu/maternelle/` (même structure,
   même ton, même qualité ; ne PAS réutiliser leurs textes mot pour mot).
2. **Cahier source** : `livre/livre-maths/livre-maternelle/ms.py` (Moyenne Section,
   « à partir de 4 ans ») ou `ps.py` (Petite Section, « avant 4 ans »). Dans
   `figures/figures.py`, changer la ligne qui choisit le cahier (gs → ms ou ps) en plus de
   `ACTIVITES` / `RETOUCHES`. Le livre n'est JAMAIS modifié.
3. **Front matter** : `theme` « Moyenne section » ou « Petite section » ; `section`
   « moyenne-section » ou « petite-section » (valeurs EXACTES, sinon la génération échoue) ;
   `niveaux` « Moyenne section de maternelle » / « Petite section de maternelle » ; `ordre`
   donné.
4. **Programme** : même référence (BO n° 41 du 31/10/2024, version consolidée BO n° 19 du
   07/05/2026), partie « à partir de 4 ans » (MS) ou « avant 4 ans » (PS). Respecter les
   limites du cahier (quantités jusqu'à six environ en MS ; un, deux, trois en PS, avec des
   comparaisons globales en PS). Ne JAMAIS attribuer à la MS ou à la PS une attente de GS.
   En PS : beaucoup de manipulation et de langage, peu d'écrit ; le texte « Pour les
   parents » le dit avec des mots simples.
5. **Activités** : 3 activités de la partie indiquée du cahier, celles qui parlent le plus à
   un parent et qui s'impriment bien. S'il n'y a pas 3 activités dessinables, en prendre 2
   et le dire dans le compte rendu.
6. **Génération concurrente** : 16 agents travaillent en même temps. Si l'aperçu échoue à
   cause de la page d'un AUTRE agent (image manquante, champ absent…), attendre 1 à 2
   minutes et relancer (jusqu'à 5 fois) ; ne jamais toucher à la page d'un autre.
   Toujours ta propre sortie `mat_<n>_sortie` et ton port.
7. **Ne pas toucher** à `scripts/ressources/*` (la phrase « bientôt » et le texte de la
   liste seront mis à jour par le coordinateur à la fin).

Compte rendu court en français : slug, titre SEO, activités, contrôles, points d'attention
(dont toute erreur trouvée dans le cahier).

8. **Aperçu d'une seule page (ajouté le 10/11 ~23 h 30)** : générer UNIQUEMENT sa page, pour ne pas être bloqué par les pages incomplètes des autres :
   `RESSOURCES_MATERNELLE_SEULE=<slug> node scripts/ressources/generer.mjs --sortie mat_<n>_sortie --formulaires-seuls` (≈ 8 s ; en PowerShell `$env:RESSOURCES_MATERNELLE_SEULE=...`).
