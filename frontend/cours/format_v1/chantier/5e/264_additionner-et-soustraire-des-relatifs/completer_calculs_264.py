# -*- coding: utf-8 -*-
# 30/11 : après la réécriture du cours et de la fiche, on remet les calculs détaillés que verif_264_origine.py
# contrôle (étape « ajouter l'opposé » visible). Relançable : un remplacement déjà fait est ignoré.
from pathlib import Path

ICI = Path(__file__).resolve().parent
NB = chr(160)
CHANGES = {
    "cours_259.txt": [
        ("- $(+2{,}5) + (+4) = 6{,}5$ ; $(+7) + (-2) = 5$ ; $(-1{,}8) + (+0{,}6) = -1{,}2$.",
         "- $(-6) + (-3) = -9$ ; $(+2{,}5) + (+4) = +6{,}5$.\n- $(-9) + (+4) = -5$ ; $(+7) + (-2) = +5$ ; $(-1{,}8) + (+0{,}6) = -1{,}2$."),
        ("on recule encore de $3$, donc $-8$.", "on recule encore de $3$, donc $(-5) + (-3) = -8$."),
        ("- $6 - 10 = -4$ ; $0 - (-7) = 7$ ; $-2{,}4 - 1{,}6 = -4$.",
         "- $6 - 10 = 6 + (-10) = -4$ ; $-5 - (-2) = -5 + 2 = -3$ ; $0 - (-7) = 0 + 7 = 7$.\n- $-2{,}4 - 1{,}6 = -2{,}4 + (-1{,}6) = -4$."),
        ("le nombre cherché est $3 - (-4) = 7$.", "le nombre cherché est $3 - (-4) = 3 + 4 = 7$."),
        ("$5 - (-7) = 12$, une hausse", "$5 - (-7) = 5 + 7 = 12$, une hausse"),
        ("écart $12 - (-9) = 21$ m", "écart $12 - (-9) = 12 + 9 = 21$ m"),
        ("$10 - 4 - 3 = 3$, mais $10 - (4 - 3) = 9$.", "$10 - 4 - 3 = 3$, mais $10 - (4 - 3) = 10 - 1 = 9$."),
    ],
    "fiche_179.txt": [
        ("- $2 - (-3) = 5$ ; $-1 - (+4) = -5$.", "- $2 - (-3) = 2 + 3 = 5$ ; $-1 - (+4) = -1 + (-4) = -5$."),
        ("les parenthèses d'abord : $10 - (2 - 6) = 14$.", "les parenthèses d'abord : $10 - (2 - 6) = 10 - (-4) = 14$."),
        ("de $-7$ °C à $5$ °C, $+12$ °C.", "de $-7$ °C à $5$ °C : $5 - (-7) = +12$ °C."),
    ],
}
for nom, reps in CHANGES.items():
    p = ICI / nom
    brut = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, n in reps:
        tn = t.replace(NB, " ")
        if n in tn:
            continue
        assert tn.count(a) == 1, (nom, a)
        k = tn.index(a)
        t = t[:k] + n + t[k + len(a):]
    p.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, len(t))
