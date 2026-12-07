# -*- coding: utf-8 -*-
"""Réduit un chapitre à 10 exercices au plus (consigne du 2026-12-07 : 4e, 3e, Seconde ; 10 exercices complets qui
couvrent tout le chapitre). Fichiers seulement, AUCUNE écriture en base :
  - exercices.txt ne garde que les blocs des Id choisis (ordre d'origine conservé) ;
  - exercices_retires.txt reçoit une ligne par Id retiré (avec son titre) ;
  - le texte complet des blocs retirés est copié dans sauvegardes/exercices_retires_10_<date>.txt.
Ensuite, en base : outils/retirer_exercices.py <dossier> (simulation, puis --appliquer).

    python reduire10.py <dossier_notion> <id1,id2,…> [--libres 1,2,3] [--appliquer]
Contrôles : 10 Id au plus, tous présents dans exercices.txt, les exercices gratuits (--libres) tous gardés,
au moins un exercice de chaque difficulté.
"""
import datetime
import re
import sys
from pathlib import Path

args = sys.argv[1:]
dossier = Path(args[0]).resolve()
gardes = [g.strip() for g in args[1].split(",") if g.strip()]
libres = set(args[args.index("--libres") + 1].split(",")) if "--libres" in args else set()
appliquer = "--appliquer" in args
f = dossier / "exercices.txt"
texte = f.read_text(encoding="utf-8")
morceaux = re.split(r"(?m)^(?==== )", texte)
tete, blocs = (morceaux[0], morceaux[1:]) if not morceaux[0].startswith("=== ") else ("", morceaux)
ids = [re.search(r"(?m)^Id:\s*(\S+)\s*$", b).group(1) for b in blocs]
dif = {i: re.search(r"(?m)^Difficulté:\s*(\S+)", b).group(1) for i, b in zip(ids, blocs)}
erreurs = []
if len(gardes) > 10 or len(set(gardes)) != len(gardes):
    erreurs.append(f"{len(gardes)} Id gardés (10 au plus, sans doublon)")
inconnus = [g for g in gardes if g not in ids]
if inconnus:
    erreurs.append(f"Id absents de exercices.txt : {inconnus}")
perdus = sorted(libres - set(gardes))
if perdus:
    erreurs.append(f"exercices gratuits retirés : {perdus}")
if {dif.get(g) for g in gardes} != {"easy", "medium", "hard"}:
    erreurs.append("il faut au moins un exercice de chaque difficulté")
retires = [(i, b) for i, b in zip(ids, blocs) if i not in gardes]
print(f"{dossier.name} : {len(ids)} exercices → {len(gardes)} gardés "
      f"({sum(dif[g] == 'easy' for g in gardes)} faciles, {sum(dif[g] == 'medium' for g in gardes)} moyens, "
      f"{sum(dif[g] == 'hard' for g in gardes)} difficiles), {len(retires)} retirés")
if erreurs:
    print("ARRÊT : " + " ; ".join(erreurs))
    sys.exit(1)
if not appliquer:
    print("Simulation : rien n'a été écrit.")
    sys.exit(0)
quand = datetime.datetime.now()
sv = dossier / "sauvegardes"
sv.mkdir(exist_ok=True)
(sv / f"exercices_retires_10_{quand:%Y%m%d-%H%M%S}.txt").write_text("".join(b for _, b in retires), encoding="utf-8")
(sv / f"exercices_avant_10_{quand:%Y%m%d-%H%M%S}.txt").write_text(texte, encoding="utf-8")
lignes = [f"\n# Retirés le {quand:%d/%m/%Y} : 10 exercices au plus par chapitre, ceux qui couvrent tout le chapitre "
          f"(consigne du 2026-12-07)\n"]
lignes += [f"{i}  # {b.splitlines()[0][4:]}\n" for i, b in retires]
r = dossier / "exercices_retires.txt"
ancien = r.read_text(encoding="utf-8") if r.exists() else f"# Notion {dossier.name} : exercices retirés\n"
r.write_text(ancien.rstrip("\n") + "\n" + "".join(lignes), encoding="utf-8")
f.write_text(tete + "".join(b for i, b in zip(ids, blocs) if i in gardes), encoding="utf-8")
print("Écrit : exercices.txt, exercices_retires.txt, sauvegardes/.")
