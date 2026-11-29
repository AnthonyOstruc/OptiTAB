# -*- coding: utf-8 -*-
"""Ajoute un sujet type bac (fichier texte « === Type bac - Sujet NN … Id: nouveau-N ») à la notion 369.

    python ajouter_sujet_bac.py <dossier_369> <sujet.txt> <images.json>

images.json : {"1": ["nom.png", "texte alternatif"], "2": [...], ...} (numéros des [IMAGE_k] du sujet).
Ajoute les marqueurs <!-- optitab:1 -->, colle le sujet à la fin de exercices.txt et inscrit ses images
dans figures/correspondance.json. Refuse si la clé existe déjà ou si les numéros d'images ne concordent pas.
"""
import json
import re
import sys
from pathlib import Path

D, src, imgs = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
s = src.read_text(encoding="utf-8")
cle = re.search(r"^Id: (nouveau-\d+)$", s, re.M).group(1)
for k in ("Énoncé:", "Étapes:", "Solution:"):
    assert f"\n{k}\n" in s, k
    s = s.replace(f"\n{k}\n", f"\n{k}\n<!-- optitab:1 -->\n", 1)
A = json.loads(imgs.read_text(encoding="utf-8"))
nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", s)})
assert nums == sorted(int(k) for k in A), (nums, sorted(A))
for k, (f, alt) in A.items():
    assert (D / "figures" / "images" / f).exists(), f
    assert len(alt) >= 40, f
ex = D / "exercices.txt"
t = ex.read_text(encoding="utf-8")
assert f"Id: {cle}\n" not in t, cle
ex.write_text(t.rstrip("\n") + "\n\n===\n\n" + s.rstrip("\n") + "\n", encoding="utf-8")
p = D / "figures" / "correspondance.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert cle not in d["exercices"]
d["exercices"][cle] = {k: {"fichier": f, "alt": alt} for k, (f, alt) in A.items()}
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ajouté :", cle, "images", nums)
