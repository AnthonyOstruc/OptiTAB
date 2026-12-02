"""Ajoute des clés figure / figure_corrige à des questions (quiz.py et exercice.py d'un chapitre).

    python outils/quiz_ajout_figures.py <dossier quiz> id=cle:nom [id=cle:nom …]
    ex. : a4=figure_corrige:a4_corrige  b1=figure:b1_enonce
"""
import re
import sys
from pathlib import Path

dossier = Path(sys.argv[1])
for arg in sys.argv[2:]:
    qid, rest = arg.split("=")
    cle, nom = rest.split(":")
    fait = False
    for f in ("quiz.py", "exercice.py"):
        p = dossier / f
        s = p.read_text(encoding="utf-8")
        m = re.search(r'(\n(\s*)"id": "' + re.escape(qid) + r'",\n)', s)
        if not m:
            continue
        # vérifie que la question n'a pas déjà cette clé
        debut = m.end()
        suite = s.find('"id": "', debut)
        bloc = s[debut:suite if suite > 0 else len(s)]
        assert f'"{cle}":' not in bloc, f"{qid} a déjà {cle}"
        s = s[:debut] + f'{m.group(2)}"{cle}": "{nom}",\n' + s[debut:]
        p.write_text(s, encoding="utf-8")
        fait = True
        print(f"{f} : {qid} -> {cle} = {nom}")
        break
    assert fait, qid
