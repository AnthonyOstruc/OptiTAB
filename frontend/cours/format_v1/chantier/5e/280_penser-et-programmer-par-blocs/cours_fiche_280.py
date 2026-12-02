# -*- coding: utf-8 -*-
# Transition 280 (01/12) : retouches du cours et de la fiche à partir de la sauvegarde (relançable).
# Cours : 8 026 car. lus, juste au-dessus du plafond 5e (8 000) → on retire le bloc « prérequis ».
# Fiche : 1 image → 3 (tracé du carré, script « si … alors », jetons [IMAGE:nom] renumérotés par transition.py images).
from pathlib import Path

ICI = Path(__file__).resolve().parent
S = ICI / "sauvegardes" / "avant_transition_20261130"


def traiter(nom, remplacements):
    brut = (S / nom).read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, b in remplacements:
        assert t.count(a) == 1, (nom, a[:60])
        t = t.replace(a, b)
    (ICI / nom).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, "écrit")


traiter("cours_275.txt", [(
    "::: prerequis\n"
    "- Calculer en respectant les priorités et les parenthèses.\n"
    "- Se repérer dans le plan avec une abscisse et une ordonnée.\n"
    "- Connaître les angles droits et la somme des angles d'un triangle.\n"
    ":::\n\n", "")])

traiter("fiche_195.txt", [
    ("| stylo en position d'écriture | trace ses déplacements |\n",
     "| stylo en position d'écriture | trace ses déplacements |\n\n[IMAGE:cours_carre_trace]\n"),
    ("- « si condition alors » : les blocs intérieurs ne s'exécutent que si la condition est **vraie**.\n",
     "- « si condition alors » : les blocs intérieurs ne s'exécutent que si la condition est **vraie**.\n\n[IMAGE:cours_si]\n"),
])
