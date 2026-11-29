# -*- coding: utf-8 -*-
"""assembler.py <dossier_notion>

Écrit figures/correspondance.json à partir de figures/plan.json et vérifie que chaque [IMAGE_N] du cours, de la
fiche et de chaque exercice a sa figure, compilée (figures/images/<nom>.png), avec un texte alternatif.

figures/plan.json (à écrire pour chaque notion) :
{
  "cours":     {"500": ["c_cibles", "c_histogramme", "c_lecture", "c_comparaison"]},
  "fiches":    {"438": ["c_cibles"]},
  "exercices": {"nouveau-1": ["en1_cibles", "ex1_cor"], "nouveau-2": ["en2_pendule", "ex2_cor"]},
  "alt": {"c_cibles": "Quatre cibles : …", "en1_cibles": "…", "ex1_cor": "…"}
}
La position k de chaque liste correspond à [IMAGE_k] (numérotation commune à Énoncé, Étapes et Solution).
Les clés d'exercices sont les « Id: » de exercices.txt (nombre pour un exercice en ligne, nouveau-N sinon).
"""
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
plan = json.loads((D / "figures" / "plan.json").read_text(encoding="utf-8"))
alt = plan.get("alt", {})
erreurs = []


def numeros(texte):
    return sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", texte)})


def entree(nom):
    if not (D / "figures" / "images" / f"{nom}.png").exists():
        erreurs.append(f"figure non compilée : {nom}.png")
    if len(alt.get(nom, "")) < 15:
        erreurs.append(f"texte alternatif manquant ou trop court : {nom}")
    return {"fichier": f"{nom}.png", "alt": alt.get(nom, "")}


corr = {"cours": {}, "fiches": {}, "exercices": {}}
for cle, motif in (("cours", "cours_{}.txt"), ("fiches", "fiche_{}.txt")):
    for ident, noms in plan.get(cle, {}).items():
        texte = (D / motif.format(ident)).read_text(encoding="utf-8")
        if numeros(texte) != list(range(1, len(noms) + 1)):
            erreurs.append(f"{motif.format(ident)} : [IMAGE_N] {numeros(texte)} ≠ {len(noms)} figure(s) prévue(s)")
        corr[cle][ident] = {str(k + 1): entree(n) for k, n in enumerate(noms)}

exos = (D / "exercices.txt").read_text(encoding="utf-8")
vus = set()
for bloc in exos.split("\n===\n"):
    m = re.search(r"^Id: (\S+)", bloc, re.M)
    if not m:
        continue
    ident = m.group(1)
    vus.add(ident)
    noms = plan.get("exercices", {}).get(ident)
    if noms is None:
        erreurs.append(f"exercice {ident} absent de plan.json")
        continue
    if numeros(bloc) != list(range(1, len(noms) + 1)):
        erreurs.append(f"exercice {ident} : [IMAGE_N] {numeros(bloc)} ≠ {len(noms)} figure(s) prévue(s)")
    corr["exercices"][ident] = {str(k + 1): entree(n) for k, n in enumerate(noms)}
for ident in set(plan.get("exercices", {})) - vus:
    erreurs.append(f"plan.json cite l'exercice {ident}, absent de exercices.txt")

if erreurs:
    print("ASSEMBLAGE REFUSÉ :")
    for e in erreurs:
        print(" -", e)
    sys.exit(1)
(D / "figures" / "correspondance.json").write_text(json.dumps(corr, ensure_ascii=False, indent=1), encoding="utf-8")
n = sum(len(v) for part in corr.values() for v in part.values())
print(f"correspondance.json écrit : {n} emplacement(s) d'images")
