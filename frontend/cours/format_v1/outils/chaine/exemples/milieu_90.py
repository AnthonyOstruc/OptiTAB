
# Notion 90 « Équations différentielles » — reprise du 25/11 (audit des types du bac).
# 12 exercices : 2 Découverte, 7 Entraînement, 1 Problème, 2 Type bac
# (1129 réécrit : méthode d'Euler + Python ; 1130 réécrit : vrai ou faux ; 5259 passé en « Type bac » ; 1123 Q4 ajoutée).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 7 + ["Problème"] + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1132", "1123", "1126", "1127", "1125", "1124", "1128", "1129", "1131", "5259", "1130"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_equations-differentielles.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "Tout est juste." in res.stdout, "verif_equations-differentielles.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Équations différentielles", f"titre {TITRE}")
b1130 = [b for b in EXOS.split("\n===\n") if "Id: 1130" in b][0]
reps = re.findall(r"^\d\. (Vrai|Faux) :", b1130.split("Solution:")[1], re.M)
ok(reps == ["Faux", "Vrai", "Vrai", "Vrai", "Faux"], f"1130 : vrai/faux {reps}")
for rep, mot in zip(reps, re.findall(r"^\*\*(Vrai|Faux)\*\* :", b1130.split("Solution:")[0], re.M)):
    ok(rep == mot, "1130 : corrigé et solution en désaccord")
b1129 = [b for b in EXOS.split("\n===\n") if "Id: 1129" in b][0]
code = re.findall(r"```python\n(.*?)```", b1129.split("Étapes:")[1], re.S)[0]
ns_ = {}
exec(code, ns_)
egal(ns_["euler"](0.5, 3), 1.75, 6, "1129 : programme complété, euler(0.5, 3)")
egal(ns_["euler"](0.1, 10), 1.302643, 6, "1129 : programme complété, euler(0.1, 10)")
code_c = re.findall(r"```python\n(.*?)```", COURS, re.S)[0]
ns_ = {}
exec(code_c, ns_)
egal(ns_["euler"](1, 0, 1, 0.1, 10), 2.5937, 4, "cours VII : euler(1, 0, 1, 0.1, 10)")
for mot in ("## VI. Se ramener", "## VII. Méthode d’Euler", "## VIII. Méthodes du bac"):
    ok(mot in COURS, f"cours : partie manquante {mot}")
ok(len(re.findall(r"^\d\. ", [b for b in EXOS.split("\n===\n") if "Id: 1123" in b][0].split("Étapes:")[0], re.M)) == 4, "1123 : 4 questions")
