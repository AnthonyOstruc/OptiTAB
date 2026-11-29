import pathlib
import re

v = pathlib.Path(__file__).resolve().parent / "v509_milieu.py"
u = v.read_text(encoding="utf-8")
# comparaison des longueurs de flèches avec une tolérance de 0,006 cm (coordonnées écrites au millième dans le code TikZ)
u = u.replace(
    "def longueurs(nom):\n    return sorted(round(f[3], 2) for f in forces(nom))\n",
    "def longueurs(nom):\n    return sorted(f[3] for f in forces(nom))\n\n\n"
    "def proche(mesures, attendues):\n"
    "    attendues = sorted(attendues)\n"
    "    return len(mesures) == len(attendues) and all(abs(a - b) < 0.006 for a, b in zip(mesures, attendues))\n")
n = 0


def remp(m):
    global n
    n += 1
    return f"proche(longueurs({m.group(1)}), {m.group(2)})"


u = re.sub(r"longueurs\(([^()]*)\) == (\[[^\]]*\](?: \* \d)?|sorted\((?:[^()]|\([^()]*\))*\))", remp, u)
u = u.replace('proche(longueurs("ex8_cor"), [1.23, 1.23]) or proche(longueurs("ex8_cor"), [1.22, 1.22])', 'proche(longueurs("ex8_cor"), [1.225, 1.225])')
v.write_text(u, encoding="utf-8")
print("remplacements :", n)
print([l for l in u.split("\n") if "longueurs(" in l and "proche" not in l and "def " not in l])
