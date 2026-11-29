
# Notion 179 « Probabilités conditionnelles et succession d’épreuves » — reprise du 26/11.
# 12 exercices : 1 Découverte, 4 Entraînement, 5 Problème, 2 Type bac (5263 « Type examen » et 1283 « DS » passés en Type bac).
TYPES_ATTENDUS = ["Découverte"] + ["Entraînement"] * 4 + ["Problème"] * 5 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1273", "1274", "1280", "1281", "1275", "1277", "1278", "1282", "1283"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_probas.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and res.stdout.strip().endswith("TOUT EST JUSTE"), "verif_probas.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Probabilités conditionnelles et succession d’épreuves", f"titre {TITRE}")
ok("## V. Méthodes du bac" in COURS, "cours : partie V")
b_ = [b for b in EXOS.split("\n===\n") if "Id: 1283" in b][0]
ok(len(re.findall(r"^\d+\. ", b_.split("Étapes:")[0], re.M)) == 10, "1283 : 10 questions")
