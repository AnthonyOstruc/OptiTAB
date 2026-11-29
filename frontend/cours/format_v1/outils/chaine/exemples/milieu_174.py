# Notion 174 « Utiliser l’information chiffrée et statistique descriptive » (Seconde) — reprise du 26/11 (programme 2026).
# 24 exercices : 3 Découverte, 17 Entraînement, 2 Problème, 2 DS.
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 17 + ["Problème"] * 2 + ["DS"] * 2
# énoncés avec figure : 7180 (histogramme à lire) et 7183 (QCM, diagramme en boîte à lire)
SANS_FIGURE_ENONCE = {"1975", "1976", "1988", "1984", "1986", "1985", "1987", "1989", "1981", "1980", "1977", "1979",
                      "1978", "3759", "1982", "1991", "7181", "7182", "1992", "3758", "1990", "1983"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, marque in (("verif_stats.py", "TOUT EST JUSTE"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Utiliser l’information chiffrée et statistique descriptive", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
