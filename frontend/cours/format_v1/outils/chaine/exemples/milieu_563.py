# Notion 563 « Nombres complexes : module, argument et forme exponentielle » (option maths expertes) — créée le 26/11.
# 10 exercices : 2 Découverte, 4 Entraînement, 2 Problème, 2 DS (maths expertes : contrôle continu, onglet « DS »).
# 956, 957, 960, 961 repris de la notion 102 (même Id, déplacés), complétés (EF à chaque question, « À retenir »).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"7136", "956", "957", "961", "960", "7137", "7138", "7140", "7141"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_module_argument.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_module_argument.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Nombres complexes : module, argument et forme exponentielle", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
