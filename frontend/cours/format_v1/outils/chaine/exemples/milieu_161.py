# Notion 161 « Variables aléatoires réelles » (Première) — reprise du 26/11 (programme 2026,
# 10 exercices au plus) : 1 Découverte, 6 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 1 + ["Entraînement"] * 6 + ["Problème"] * 2 + ["DS"] * 1
# énoncés avec figure : questions flash (diagramme), 1332, 1333, 4936, 4937, 1336 ;
# 4933, 4934, 4935, 1334 : énoncés textuels ou programmes ; corrigés sans schéma : 4933 (tombola), 4934 (algorithme).
SANS_FIGURE_ENONCE = {"4933", "4934", "1334"}
SANS_FIGURE_CORRIGE = {"4933", "4934"}

import json
import subprocess
import sys

for script, marque in (("verif_variables_aleatoires.py", "0 erreur(s)"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE"), ("verif_ajouts_20261127.py", "TOUT EST JUSTE")):
    res = subprocess.run([sys.executable, str(ICI / script)], capture_output=True, text=True, encoding="utf-8")
    ok(res.returncode == 0 and marque in res.stdout, f"{script} : " + res.stdout[-600:] + res.stderr[-600:])

corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok(TITRE == "Variables aléatoires réelles", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
