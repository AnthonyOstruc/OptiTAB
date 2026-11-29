# Notion 570 « Logique et raisonnement » (Première) — chapitre créé le 27/11
# (programme 2026, partie « Vocabulaire ensembliste et logique ») : 2 Découverte, 5 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 5 + ["Problème"] * 2 + ["DS"] * 1
# énoncés : diagrammes des ensembles (exercices 2, 4 et DS : ce sont les données) ; ailleurs, les énoncés sont des
# propositions à analyser ou des raisonnements à rédiger (un schéma donnerait la réponse) ; chaque corrigé a sa figure.
SANS_FIGURE_ENONCE = {"7257", "7259", "7261", "7262", "7263", "7264", "7265"}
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
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
    for v in corr[genre].values():
        for w in v.values():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
ok(TITRE == "Logique et raisonnement", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
