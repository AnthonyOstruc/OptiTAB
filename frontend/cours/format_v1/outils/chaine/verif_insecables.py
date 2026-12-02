# -*- coding: utf-8 -*-
"""Fait lire les espaces insécables comme des espaces dans un verif d'origine (verif_<id>_origine.py).

finir_textes.py (transition texte → images) met des espaces insécables entre un nombre et son unité
(« $5$ cm ») : les recherches de chaînes exactes du verif d'origine (« AB = 5$ cm, les points… ») ne les
trouveraient plus. On ajoute .replace("\\u00a0", " ").replace("\\u202f", " ") à chaque lecture de texte
(read_text(encoding="utf-8") hors json.loads) : le contrôle reste le même, seule la lecture change.

    python verif_insecables.py <verif_xxx_origine.py>
"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
AJOUT = '.replace("\\u00a0", " ").replace("\\u202f", " ")'
lignes, n = [], 0
for ligne in s.split("\n"):
    if 'read_text(encoding="utf-8")' in ligne and "json.loads" not in ligne and AJOUT not in ligne:
        ligne = ligne.replace('read_text(encoding="utf-8")', 'read_text(encoding="utf-8")' + AJOUT)
        n += 1
    lignes.append(ligne)
s2 = "\n".join(lignes)
# chaînes cherchées écrites avec une espace insécable dans le verif (« 5$ cm ») : lues comme le texte, en espace simple
m = s2.count(" ") + s2.count(" ")
s2 = s2.replace(" ", " ").replace(" ", " ")
p.write_text(s2, encoding="utf-8")
print(f"{p.name} : {n} lecture(s) de texte modifiée(s), {m} espace(s) insécable(s) du code remplacée(s)")
