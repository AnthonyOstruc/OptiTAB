
# Notion 93 « Représentations paramétriques et équations cartésiennes » — reprise du 25/11.
# 11 exercices : 2 Découverte, 3 Entraînement, 3 Problème, 3 Type bac (991 réécrit en QCM type bac).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["Type bac"] * 3
SANS_FIGURE_ENONCE = {"983", "984", "986", "989", "985", "1109", "990", "988", "992", "991"}  # données analytiques : figures dans les corrigés
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_parametriques.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and res.stdout.strip().startswith("TOUT EST JUSTE"), "verif_parametriques.py : " + res.stdout[-800:] + res.stderr[-800:])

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
    for v in corr[genre].values():
        for p, w in v.items():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
ok(TITRE == "Représentations paramétriques et équations cartésiennes", f"titre {TITRE}")
ok("## VII. Méthodes du bac" in COURS, "cours : partie VII")
b991 = [b for b in EXOS.split("\n===\n") if "Id: 991" in b][0]
reps = re.findall(r"^\d\. Réponse ([a-d])\)", b991.split("Solution:")[1], re.M)
ok(reps == ["b", "b", "c", "c", "a"], f"991 : réponses du QCM {reps}")
for rep, mot in zip(reps, re.findall(r"^Réponse \*\*([a-d])\)\*\*", b991.split("Solution:")[0], re.M)):
    ok(rep == mot, "991 : corrigé et solution en désaccord")
