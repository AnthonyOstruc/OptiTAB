# -*- coding: utf-8 -*-
"""Après la mise en ligne d’un chapitre CE1 refait au format « album » : met à jour FILE_CE1.md (tableau de la refonte
+ journal) et la mémoire (ce1-album.md, MEMORY.md).

Usage : python outils/suivi_album_ce1.py <dossier_chapitre> "<bilan court>"
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

FV1 = Path(__file__).resolve().parents[1]
MEM = Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")
DEBUT, FIN = "## REFONTE « ALBUM »", "**Chantier CE1 terminé"

d = Path(sys.argv[1]).resolve()
bilan = sys.argv[2]
notion = int(d.name.split("_")[0])
etat = json.loads((d / "etat.json").read_text(encoding="utf-8"))
quand = datetime.fromisoformat(etat["import"])
heure = quand.strftime("%d/%m %H h %M")
titre = json.loads((d / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))["titre"]

f = FV1 / "FILE_CE1.md"
s = f.read_text(encoding="utf-8")
i, j = s.index(DEBUT), s.index(FIN)
album = s[i:j]
ligne = f"| {notion} {titre} | EN LIGNE {heure} — {bilan} |"
m = re.search(rf"^\| {notion} [^→\n][^\n]*$", album, re.M)
if m:
    album = album.replace(m.group(0), ligne)
else:
    r = re.search(r"^\| (\d+) → 401 \| à faire[^\n]*$", album, re.M)
    assert r, "ligne « → 401 » introuvable dans le tableau de la refonte"
    reste = f"\n| {notion + 1} → 401 | à faire (feu vert du 23/11 : enchaîner sans attendre) |" if notion < 401 else ""
    album = album.replace(r.group(0), ligne + reste)
s = s[:i] + album + s[j:]
s = s.rstrip("\n") + f"\n- {quand.day} novembre {quand.year} {quand.strftime('%H h %M')} : {notion} refait au format « album » et publié ({bilan}) ; sauvegarde `{Path(etat['sauvegarde']).name}`.\n"
f.write_text(s, encoding="utf-8")

faits = sorted(int(x) for x in re.findall(r"^\| (\d{3}) [^|]*\| (?:PILOTE )?EN LIGNE", album, re.M))
m = MEM / "ce1-album.md"
t = m.read_text(encoding="utf-8")
t = re.sub(r"\n\*\*Avancement\*\* :[^\n]*", "", t)
t = t.rstrip("\n") + f"\n**Avancement** : {len(faits)}/32 chapitres refaits et en ligne ({', '.join(map(str, faits))}) ; dernier : {notion} le {heure}.\n"
m.write_text(t, encoding="utf-8")
k = MEM / "MEMORY.md"
u = k.read_text(encoding="utf-8")
u = re.sub(r"(\[CE1 format album\]\(ce1-album\.md\) — )[^\n]*",
           rf"\g<1>23/11 : CE1 refait « moins de texte, une image par idée et par question » ; {len(faits)}/32 EN LIGNE (dernier {notion}, {heure}), suite sans attendre ; outils album_ce1.py, verif_album.py, suivi_album_ce1.py", u)
k.write_text(u, encoding="utf-8")
print(f"suivi à jour : {notion} ({len(faits)}/32)")
