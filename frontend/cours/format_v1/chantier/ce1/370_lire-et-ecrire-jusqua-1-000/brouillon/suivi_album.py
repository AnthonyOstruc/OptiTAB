import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parents[2]
M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")

f = FV1 / "FILE_CE1.md"
s = f.read_text(encoding="utf-8")
entete = """# CE1 — refonte chapitre par chapitre, ouverte le 20 novembre 2026
"""
assert s.startswith(entete)
ajout = """
## REFONTE « ALBUM » (ouverte le 23 novembre 2026, demande du propriétaire)
« Beaucoup d’écriture et pas trop de schémas en cette classe : bcp plus de schémas, moins de texte, des images propres,
professionnelles, épurées, sans chevauchement, qui donnent envie de s’abonner. »
Format : cours de 2 000 à 6 000 caractères avec au moins 10 images (une par idée) ; corrigés courts (≤ 2 500 caractères en
moyenne) avec UNE IMAGE PAR QUESTION ; mêmes Id d’exercices, mêmes notions. Outils : `outils/album_ce1.py` (dessins communs,
code couleur centaines orange / dizaines bleu / unités vert) et `outils/controle_pedagogie.py` (seuils « album » pour /ce1/).
Ancienne version de chaque chapitre gardée dans `<chapitre>/_avant_album_20261123/`.

| Notion | Refonte album |
|---|---|
| 370 Lire et écrire jusqu’à 1 000 | PILOTE EN LIGNE 23/11 16 h 13 (cours 18 900 → 2 300 car., 6 → 12 images ; corrigés ~5 000 → 1 200 car., 10 → 38 images) — en attente de validation du style |
| 371 → 401 | à faire après validation du pilote |
"""
s = s.replace(entete, entete + ajout, 1)
s = s.rstrip("\n") + ("\n- 23 novembre 2026 16 h 13 : 370 refait au format « album » (pilote) et publié (sauvegarde "
                      "`370_lire-et-ecrire-jusqua-1-000/sauvegardes/avant_import_20261123-161333.json`) : cours 2 300 car. et 12 images, "
                      "10 exercices courts (Id inchangés) avec 59 images au total, verif_370 : 252 contrôles (orthographe rectifiée des "
                      "nombres en lettres, décompositions, données des schémas, énoncés sans réponse). Attente du feu vert pour 371 → 401.\n")
f.write_text(s, encoding="utf-8")

(M / "ce1-album.md").write_text("""---
name: ce1-album
description: Refonte « album » du CE1 (moins de texte, une image par idée et par question) lancée le 23/11 ; pilote 370 en ligne, outils album_ce1.py, seuils, pièges, estimation
metadata:
  type: project
---
Demande du propriétaire (23/11) : le CE1 (32 chapitres 370 → 401, faits par Codex au 23/11) a « bcp d'écriture et pas trop de
schémas » → beaucoup plus de schémas, moins de texte, images propres/pro/épurées sans chevauchement, qui donnent envie de s'abonner.

**Format album** : cours 2 000–6 000 car. avec ≥ 10 images (une par idée, phrases courtes) ; exercices aux mêmes Id, 3–4 questions
courtes, corrigé ≤ 2 500 car. en moyenne avec UNE IMAGE PAR QUESTION (méthode, 1 étape, résultat, erreur fréquente d'une ligne).
Code couleur constant : centaines orange, dizaines bleu (#2C6BC9), unités vert. Nombres en texte (pas en maths). Orthographe
rectifiée des nombres en lettres (traits d'union partout ; cents/vingts au pluriel seulement en fin).

**Outils** : `outils/album_ce1.py` (plaque, barre, cube, collection avec étiquettes espacées automatiquement, tableau C/D/U,
nombre_colore, mots en étiquettes colorées, carte, bulle, bande avec sauts « +1 », faux_vrai croix/coche au-dessus) ;
`outils/controle_pedagogie.py` applique SEUILS_ALBUM pour tout dossier sous /ce1/ (maximums de texte + image par question).
Ancienne version gardée dans `<chapitre>/_avant_album_20261123/`.

**Pilote 370** publié 23/11 16 h 13 : cours 18 900 → 2 300 car. (6 → 12 images), corrigés ~5 000 → 1 200 car. (10 → 38 images).
Attente du feu vert du propriétaire sur le style avant 371 → 401. Estimation donnée : 30–40 min par chapitre ensuite (~20 h).

**Pièges** : le détecteur ne voit PAS les textes qui se touchent entre eux ni les textes qui débordent d'une carte claire →
toujours regarder la planche ; l'aperçu (apercu.html) est régénéré par `outils/verifier_notion.py`, pas par assembler.py ;
compilation de 60 figures ≈ 10 min (lancer en arrière-plan) ; heredoc bash = antislashs mangés (\\f devient un saut de page).
Lien : [[site-optitab-lycee-remise-en-forme]], [[feedback-schemas-partout-petites-classes]].
""", encoding="utf-8")

idx = M / "MEMORY.md"
t = idx.read_text(encoding="utf-8")
ligne = "- [CE1 format album](ce1-album.md) — 23/11 : CE1 refait « moins de texte, une image par idée et par question » ; pilote 370 EN LIGNE 16 h 13, attente du feu vert pour 371 → 401 ; outils album_ce1.py + seuils album ; pièges\n"
if "ce1-album.md" not in t:
    t = t.rstrip("\n") + "\n" + ligne
idx.write_text(t, encoding="utf-8")
print("ok")
