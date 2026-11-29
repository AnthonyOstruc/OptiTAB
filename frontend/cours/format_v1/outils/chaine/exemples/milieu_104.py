# Notion 104 « Graphes et matrices » (option maths expertes) — reprise du 26/11 : la partie Markov part en 567.
# 10 exercices : 2 Découverte, 3 Entraînement, 3 Problème, 2 DS (anciens « Type examen » 1141, 1142).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"1134", "1135", "1136", "1139", "1137", "5549", "1141"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script in ("verif_graphes_matrices.py", "verif_ajouts_20261126.py"):
    res = subprocess.run([sys.executable, str(ICI / script)], capture_output=True, text=True, encoding="utf-8")
    ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, f"{script} : " + res.stdout[-600:] + res.stderr[-600:])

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
ok("Type examen" not in EXOS and "Type bac" not in EXOS, "étiquettes (maths expertes : pas de « Type bac »)")
ok(TITRE == "Graphes et matrices", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
for eid in ("1140", "5547"):
    ok(f"Id: {eid}\n" not in EXOS, f"{eid} : exercice déplacé vers 567")
