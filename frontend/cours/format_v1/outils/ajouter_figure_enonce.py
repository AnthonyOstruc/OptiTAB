# -*- coding: utf-8 -*-
"""Ajoute une figure dans l'énoncé d'exercices existants (format v1), sans casser les figures déjà placées.

    python ajouter_figure_enonce.py <dossier_notion> <fichier_json> [--appliquer]

<fichier_json> : {"<id exercice>": {"nom": "<figure de figures.py>", "alt": "<texte de remplacement>",
                  "apres": "<début exact d'une ligne de l'énoncé>" (facultatif)}, …}

Pour chaque exercice :
  - insère [IMAGE_1] dans l'énoncé : juste avant la première question numérotée (« 1. »), ou après la ligne
    commençant par « apres » si elle est donnée ;
  - décale de 1 les numéros [IMAGE_k] déjà présents dans l'exercice (énoncé et corrigé) ;
  - décale de même les positions dans figures/correspondance.json et ajoute la position 1 (fichier <nom>.png).
Consigne du propriétaire (2026-11-25) : « il faut avoir dans l'énoncé ainsi que le corrigé toutes les figures ».
Sans --appliquer : simulation (affiche les changements, n'écrit rien).
"""
import json
import re
import sys
from pathlib import Path

dossier = Path(sys.argv[1])
demandes = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
appliquer = "--appliquer" in sys.argv

ex_f = dossier / "exercices.txt"
cor_f = dossier / "figures" / "correspondance.json"
texte = ex_f.read_text(encoding="utf-8")
corr = json.loads(cor_f.read_text(encoding="utf-8"))
blocs = re.split(r"(\n===\n)", texte)

for i, b in enumerate(blocs):
    m = re.search(r"^Id:\s*(\S+)\s*$", b, re.M)
    if not m or m.group(1) not in demandes:
        continue
    eid = m.group(1)
    d = demandes[eid]
    if "Énoncé:" not in b or "Étapes:" not in b:
        sys.exit(f"{eid} : bloc sans Énoncé ou Étapes")
    tete, reste = b.split("Énoncé:", 1)
    enonce, apres_en = reste.split("Étapes:", 1)
    if re.search(r"\[IMAGE_\d+\]", enonce):
        print(f"{eid} : l'énoncé a déjà une figure, rien à faire")
        continue
    # décalage des numéros existants (du plus grand au plus petit)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b)}, reverse=True)
    for k in nums:
        b = b.replace(f"[IMAGE_{k}]", f"[IMAGE_{k + 1}]")
    tete, reste = b.split("Énoncé:", 1)
    enonce, apres_en = reste.split("Étapes:", 1)
    lignes = enonce.split("\n")
    if d.get("apres"):
        pos = next(j for j, l in enumerate(lignes) if l.startswith(d["apres"])) + 1
    else:
        pos = next((j for j, l in enumerate(lignes) if re.match(r"^\s*1[.)]\s", l)), None)
        if pos is None:
            pos = len(lignes) - 1
            while pos > 0 and not lignes[pos - 1].strip():
                pos -= 1
    lignes[pos:pos] = ["[IMAGE_1]", ""] if lignes[pos - 1].strip() == "" else ["", "[IMAGE_1]", ""]
    b = tete + "Énoncé:" + "\n".join(lignes) + "Étapes:" + apres_en
    blocs[i] = b
    ancien = corr.setdefault("exercices", {}).get(eid, {})
    nouveau = {"1": {"fichier": d["nom"] + ".png", "alt": d["alt"]}}
    for p, v in ancien.items():
        nouveau[str(int(p) + 1)] = v
    corr["exercices"][eid] = dict(sorted(nouveau.items(), key=lambda kv: int(kv[0])))
    print(f"{eid} : figure « {d['nom']} » en position 1 de l'énoncé ; figures existantes décalées : {sorted(int(p) for p in ancien)} -> {[int(p) + 1 for p in ancien]}")

manquants = [e for e in demandes if not re.search(rf"^Id:\s*{re.escape(e)}\s*$", texte, re.M)]
if manquants:
    sys.exit(f"Id introuvables : {manquants}")
if appliquer:
    ex_f.write_text("".join(blocs), encoding="utf-8")
    cor_f.write_text(json.dumps(corr, ensure_ascii=False, indent=2), encoding="utf-8")
    print("écrit :", ex_f, cor_f)
else:
    print("Simulation : rien n'a été écrit.")
