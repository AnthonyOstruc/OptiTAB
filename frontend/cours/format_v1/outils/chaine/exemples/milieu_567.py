# Notion 567 « Chaînes de Markov » (option maths expertes) — créée le 26/11 (partie Markov de la notion 104 + nouveautés).
# 10 exercices : 2 Découverte, 4 Entraînement, 2 Problème, 2 DS. 5547 et 1140 repris de 104 (même Id, déplacés).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"nouveau-1", "1140", "nouveau-2", "nouveau-3", "nouveau-4", "nouveau-5", "nouveau-6", "nouveau-7", "nouveau-8",
                      "7167", "7168", "7169", "7170", "7171", "7172", "7173", "7174"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_markov.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_markov.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Chaînes de Markov", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("Programme de Terminale, option Mathématiques expertes" in COURS, "cours : programme officiel cité")
