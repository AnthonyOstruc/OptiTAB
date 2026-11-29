
# Notion 96 « Sommes de variables aléatoires » — reprise du 26/11.
# 11 exercices : 4 Découverte, 3 Entraînement, 2 Problème, 2 Type bac (1288 « DS » et 5250 « Type examen » passés en Type bac).
TYPES_ATTENDUS = ["Découverte"] * 4 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"5247", "1287", "5250", "1288"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_sommes-de-variables-aleatoires.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "Tout est juste." in res.stdout, "verif_sommes-de-variables-aleatoires.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
ok(TITRE == "Sommes de variables aléatoires", f"titre {TITRE}")
ok("## VI. Méthodes du bac" in COURS, "cours : partie VI")
b_ = [b for b in EXOS.split("\n===\n") if "Id: 1288" in b][0]
ok(len(re.findall(r"^\d+\. ", b_.split("Étapes:")[0], re.M)) == 11, "1288 : 11 questions")
