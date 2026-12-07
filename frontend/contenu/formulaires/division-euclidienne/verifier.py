# -*- coding: utf-8 -*-
"""Recalcule les exemples du formulaire, sans accès réseau ni base de données."""
import json
import re
from pathlib import Path
from fractions import Fraction

DOSSIER = Path(__file__).resolve().parent
source = (DOSSIER / 'formulaire.md').read_text(encoding='utf-8')
metadata = json.loads(re.match(r'---\s*\n(.*?)\n---', source, re.S)[1])
assert len(metadata['titreSeo']) <= 65
assert 140 <= len(metadata['description']) <= 160
CAS = [(47, 6, 7, 5), (847, 23, 36, 19), (125, 49, 2, 27),
       (4, 9, 0, 4), (0, 7, 0, 0), (48, 6, 8, 0), (23, 1, 23, 0),
       (137, 60, 2, 17), (-47, 6, -8, 1), (94, 7, 13, 3),
       (120, 8, 15, 0), (5, 12, 0, 5)]
for a, b, q, r in CAS:
    assert divmod(a, b) == (q, r), (a, b, q, r)
    assert a == b*q + r and 0 <= r < b
    assert Fraction(a, b) == q + Fraction(r, b)
assert 6*6 + 11 == 47 and not 0 <= 11 < 6
assert 6*(-7) - 5 == -47 and not 0 <= -5 < 6
assert 47 // 6 == 7 and (47+6-1)//6 == 8
assert 49*2 < 125 <= 49*3 and 49*3 - 125 == 22
assert 2*60 + 17 == 137 and Fraction(217, 100)*60 != 137
print(f'{len(CAS)} divisions et les interprétations concrètes vérifiées.')
print(f'Titre SEO : {len(metadata["titreSeo"])} caractères ; description : {len(metadata["description"])} caractères.')
