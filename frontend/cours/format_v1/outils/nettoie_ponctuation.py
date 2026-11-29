"""Après une formule centrée ($$…$$), supprime la ponctuation orpheline au début de la ligne suivante.

- ligne réduite à « . », « , », « ; » : supprimée ;
- ligne commençant par « , », « ; » ou « : » suivie de texte : ponctuation retirée, majuscule mise ;
- « , soit » devient « Soit ».
Usage : python nettoie_ponctuation.py fichier [fichier…]
"""
import re
import sys
from pathlib import Path

for nom in sys.argv[1:]:
    p = Path(nom)
    lignes = p.read_text(encoding="utf-8").split("\n")
    out, n = [], 0
    for i, l in enumerate(lignes):
        precedente = out[-1] if out else ""
        if precedente.strip() == "$$" and i > 0:
            # la ligne $$ précédente ferme-t-elle un bloc ? (nombre impair de $$ depuis le début)
            ouvertures = sum(1 for x in out if x.strip() == "$$")
            if ouvertures % 2 == 0:
                if l.strip() in (".", ",", ";", ":"):
                    n += 1
                    continue
                m = re.match(r"^\s*[,;:]\s+(\S)(.*)$", l)
                if m:
                    l = m.group(1).upper() + m.group(2)
                    n += 1
        out.append(l)
    p.write_text("\n".join(out), encoding="utf-8")
    print(nom, n, "corrections")
