# Notion 166 « Utiliser les notions de multiple, diviseur et de nombre premier » (Seconde) — reprise du 26/11
# (programme 2026, 10 exercices au plus) : 3 Découverte, 5 Entraînement, 1 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 5 + ["Problème"] * 1 + ["DS"] * 1
SANS_FIGURE_ENONCE = {"1915", "1916", "1914", "1918", "1917", "1924", "1921", "7199", "1925", "7200"}
# corrigés de calcul pur (critères, démonstrations algébriques, simplifications) : pas de schéma utile
SANS_FIGURE_CORRIGE = {"1918", "1924", "1921"}

import json
import subprocess
import sys

for script, marque in (("verif_arith.py", "Tout est juste"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Utiliser les notions de multiple, diviseur et de nombre premier", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
