"""Découpe des formules trop larges en lignes alignées (une ligne par « = », « ≈ », « > »).

Usage : python decoupe_formules.py <fichier> <verif.py>
Le vérificateur est exécuté pour obtenir la liste des formules trop larges (lignes « nom (n) : formule »,
tronquées à 110 caractères) ; on retrouve chaque formule complète dans le texte, puis :
- formule centrée $$…$$ (une seule ligne) : remplacée par un bloc aligned ;
- formule en ligne $…$ : remplacée par un bloc centré aligned, sur sa propre ligne.
"""
import re
import subprocess
import sys
from pathlib import Path

p = Path(sys.argv[1])
verif = sys.argv[2]
sortie = subprocess.run([sys.executable, verif], capture_output=True, text=True, encoding="utf-8",
                        env={"PYTHONIOENCODING": "utf-8", **__import__("os").environ}).stderr
debuts = [m.group(2) for m in re.finditer(r"^\w+(?: en ligne)? \((\d+)\) : (.+)$", sortie, re.M)]
s = p.read_text(encoding="utf-8")
SEP = re.compile(r"\s(=|\\approx|\\gt|\\lt)\s")


def aligne(f):
    morceaux = SEP.split(f.strip())
    gauche, reste = morceaux[0], morceaux[1:]
    lignes = []
    for k in range(0, len(reste), 2):
        op, terme = reste[k], reste[k + 1]
        lignes.append(("" if not lignes else "&") + f"{op} {terme}" if lignes else f"{gauche} &{op} {terme}")
    return "$$\n\\begin{aligned}\n" + " \\\\\n".join(lignes) + "\n\\end{aligned}\n$$"


n = 0
for debut in debuts:
    debut = debut.strip()
    if debut.startswith("&"):
        continue                                       # déjà dans un bloc aligned : à traiter à la main
    # formule centrée sur une ligne
    m = re.search(r"\$\$" + re.escape(debut[:60]) + r"[^$]*\$\$", s)
    if m:
        f = m.group(0)[2:-2]
        s = s.replace(m.group(0), aligne(f), 1)
        n += 1
        continue
    m = re.search(r"(?<!\$)\$" + re.escape(debut[:60]) + r"[^$]*\$(?!\$)", s)
    if m:
        f = m.group(0)[1:-1]
        s = s.replace(m.group(0), "\n" + aligne(f.replace(r"\dfrac", r"\frac")) + "\n", 1)
        n += 1
    else:
        print("introuvable :", debut[:80])
p.write_text(s, encoding="utf-8")
print(n, "formules découpées")
