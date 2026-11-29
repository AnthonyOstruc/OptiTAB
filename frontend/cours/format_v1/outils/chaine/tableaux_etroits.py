"""tableaux_etroits.py <dossier> [--appliquer] : tableaux de plus de 3 colonnes (cours, fiche, exercices).
Un tableau d'au plus 3 lignes (en-tête compris) est transposé : « k | 0 | 1 | 2 » / « P(X = k) | … » devient
un tableau à 2 ou 3 colonnes, une ligne par valeur. Les autres tableaux trop larges sont seulement signalés."""
import glob
import os
import re
import sys


def cellules(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]


def separateur(l):
    return set(l.replace("|", "").strip()) <= set("-: ")


def traite(p, appliquer):
    L = open(p, encoding="utf-8").read().split("\n")
    i, n, restes = 0, 0, []
    while i < len(L):
        if L[i].startswith("|") and i + 1 < len(L) and L[i + 1].startswith("|") and separateur(L[i + 1]):
            j = i
            while j < len(L) and L[j].startswith("|"):
                j += 1
            rangs = [cellules(l) for l in L[i:j] if not separateur(l)]
            if max(len(r) for r in rangs) > 3:
                if len(rangs) <= 3 and len({len(r) for r in rangs}) == 1:
                    tr = list(map(list, zip(*rangs)))
                    nouv = ["| " + " | ".join(tr[0]) + " |", "|" + "---|" * len(tr[0])] + ["| " + " | ".join(r) + " |" for r in tr[1:]]
                    L[i:j] = nouv
                    n += 1
                    j = i + len(nouv)
                else:
                    restes.append(L[i])
            i = j
        else:
            i += 1
    if appliquer and n:
        open(p, "w", encoding="utf-8").write("\n".join(L))
    return n, restes


if __name__ == "__main__":
    d = sys.argv[1]
    app = "--appliquer" in sys.argv
    for p in sorted(glob.glob(os.path.join(d, "cours_*.txt")) + glob.glob(os.path.join(d, "fiche_*.txt")) + [os.path.join(d, "exercices.txt")]):
        n, r = traite(p, app)
        print(f"{os.path.basename(p)} : {n} tableau(x) transposé(s)" + ("" if app else " (simulation)"))
        for x in r:
            print("   à traiter à la main :", x)
