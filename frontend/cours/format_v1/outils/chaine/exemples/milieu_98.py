
# Notion 98 « Concentration, loi des grands nombres » — reprise du 26/11.
# 11 exercices : 2 Découverte, 4 Entraînement, 3 Problème, 2 Type bac (823 réécrit en vrai ou faux, 5561 numéroté).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"5558", "824", "5559", "5561", "823"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_lgn.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "OK : tout est vérifié" in res.stdout, "verif_lgn.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Concentration, loi des grands nombres", f"titre {TITRE}")
ok("## VII. Méthodes du bac" in COURS, "cours : partie VII")
b_ = [b for b in EXOS.split("\n===\n") if "Id: 5561" in b][0]
ok(len(re.findall(r"^\d+\. ", b_.split("Étapes:")[0], re.M)) == 10, "5561 : 10 questions")
