# -*- coding: utf-8 -*-
# Transition 130 (01/12) : le cours réécrit faisait 4 094 car. lus (minimum 6e : 4 500) ; on ajoute quatre encadrés
# utiles. À lancer APRÈS transition.py images (insère avant des repères uniques, garde CRLF et insécables).
from pathlib import Path

f = Path(__file__).resolve().parent / "cours_133.txt"
brut = f.read_bytes().decode("utf-8")
crlf = "\r\n" in brut
t = brut.replace("\r\n", "\n")
AJOUTS = [
    ("## II. Comparer et ranger",
     "::: retenir\n- Unité partagée en $10$ : un intervalle vaut $0{,}1$.\n"
     "- Un dixième partagé en $10$ : un intervalle vaut $0{,}01$.\n:::\n\n"),
    ("::: propriete Intercaler",
     "::: methode Encadrer à une précision donnée\nOn garde les chiffres jusqu'au rang demandé : c'est la borne "
     "inférieure. On ajoute $1$ au dernier chiffre gardé : c'est la borne supérieure.\n:::\n\n"),
    ("::: remarque Nombres non décimaux",
     "::: remarque Arrondir n'est pas couper\nGarder seulement les premiers chiffres, c'est tronquer : $15{,}382$ "
     "tronqué au dixième donne $15{,}3$, mais son arrondi au dixième est $15{,}4$.\n:::\n\n"),
    ("::: methode Estimer, contrôler",
     "::: definition Ordre de grandeur\nUne valeur proche d'un résultat, calculée de tête avec des nombres "
     "arrondis.\n:::\n\n"),
]
for repere, bloc in AJOUTS:
    assert t.count(repere) == 1, repere
    if bloc not in t:
        t = t.replace(repere, bloc + repere)
f.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
print("cours complété")
