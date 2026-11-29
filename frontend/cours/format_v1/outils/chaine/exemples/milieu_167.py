# Notion 167 « Utiliser le calcul littéral » (Seconde) — reprise du 26/11 (programme 2026, 10 exercices au plus) :
# 3 Découverte, 5 Entraînement, 1 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 5 + ["Problème"] * 1 + ["DS"] * 1
SANS_FIGURE_ENONCE = {"1900", "1901", "1906", "1912", "1908", "3736", "1907", "7201", "3738", "7202"}
# corrigés de calcul pur (puissances, racines, formules, tableaux de signes, QCM, DS) : pas de schéma utile
SANS_FIGURE_CORRIGE = {"1901", "1906", "1912", "3736", "7201", "7202"}

import json
import subprocess
import sys

for script, marque in (("verif_calcul_litteral.py", "OK :"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Utiliser le calcul littéral", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
