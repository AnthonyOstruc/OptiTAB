# Notion 572 « Épreuve anticipée : sujets types » (Première) — chapitre créé le 27/11 : trois sujets complets au format de
# l’épreuve anticipée de juin 2027 (2 h sans calculatrice ; 12 questions à réponses courtes sur 6 points ; deux exercices
# sur 6 points chacun ; 2 points de maîtrise de la langue). Chaque sujet est un exercice « Type examen ».
TYPES_ATTENDUS = ["Type examen"] * 3
# chaque sujet a des figures dans l’énoncé (lecture graphique, repère, boîte, carré) et dans le corrigé
SANS_FIGURE_ENONCE = set()
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, marque in (("verif_ajouts_20261127.py", "TOUT EST JUSTE"),):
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
        ok(len(v["alt"]) >= 40, f"{cle} : texte alternatif trop court ({v['fichier']})")
    et = b_.split("Étapes:")[1].split("Solution:")[0]
    ok(et.count("::: point Barème") == len(re.findall(r"^## Question \d+ : ", et, re.M)), f"{cle} : un barème par question")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok(TITRE == "Épreuve anticipée : sujets types", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("=== DS" not in EXOS and "QCM" not in EXOS, "étiquettes : sujets « Type examen », pas de QCM")
