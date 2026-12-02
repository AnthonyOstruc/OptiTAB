# -*- coding: utf-8 -*-
"""Republie, niveau par niveau, les chapitres dont les figures ont été recompilées par renforcer_lot.py (règle de
lisibilité du 01/12) : chapitres « ok » du journal + ceux validés à la main (--ok), sauf --sauf. Écrit en
PRODUCTION via publier_lot.ps1 (sauvegarde automatique, simulation puis application), par paquets de 8.

    python outils/chaine/publier_renforces.py <journal.jsonl> <niveau> [--ok 337,367] [--sauf 137,138]
"""
import json
import subprocess
import sys
from pathlib import Path

CHAINE = Path(__file__).resolve().parent
FV1 = CHAINE.parents[1]
args = sys.argv[1:]
journal, niveau = Path(args[0]), args[1]
opt = {"--ok": set(), "--sauf": set()}
for k in opt:
    if k in args:
        opt[k] = set(args[args.index(k) + 1].split(","))
ids = []
for l in journal.read_text(encoding="utf-8").splitlines():
    r = json.loads(l)
    if r["niveau"] != niveau or r["id"] in opt["--sauf"]:
        continue
    if r.get("ok") or r["id"] in opt["--ok"]:
        if r["id"] not in ids:
            ids.append(r["id"])
print(f"{niveau} : {len(ids)} chapitre(s) à republier : {' '.join(ids)}", flush=True)
for i in ids:
    d = next((FV1 / "chantier" / niveau).glob(f"{i}_*"))
    subprocess.run([sys.executable, str(CHAINE / "pret.py"), str(d)], check=True, capture_output=True)
for k in range(0, len(ids), 8):
    lot = ids[k:k + 8]
    r = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(FV1 / "outils" / "publier_lot.ps1"), niveau, *lot],
                       cwd=FV1, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3600)
    lignes = [x for x in r.stdout.splitlines() if x.strip() and x.strip() != "{}"]
    print(f"  lot {lot} : code {r.returncode}", flush=True)
    for x in lignes[-4:]:
        print("   ", x[:200], flush=True)
    for i in lot:
        d = next((FV1 / "chantier" / niveau).glob(f"{i}_*"))
        e = json.loads((d / "etat.json").read_text(encoding="utf-8"))
        print(f"    {i} : {e.get('statut')} {e.get('import', '')}", flush=True)
