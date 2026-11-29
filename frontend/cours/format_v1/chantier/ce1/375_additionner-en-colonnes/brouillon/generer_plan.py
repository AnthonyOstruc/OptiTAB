import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
OPS = {1: [234, 125], 2: [405, 78], 3: [368, 247], 4: [642, 358], 5: [579, 321], 6: [186, 47, 238], 7: [234, 7], 8: [278, 146],
       9: [185, 76, 239], 10: [307, 286]}
IDS = {1: 5002, 2: 5004, 3: 5003, 4: 5007, 5: 5006, 6: 5005, 7: 5010, 8: 5008, 9: 5009, 10: 6418}


def ecrit(ops):
    return " plus ".join(str(v) for v in ops)


plan = {"cours": {"376": ["c_poser", "c_aligner", "c_sans_retenue", "c_unites", "c_echange", "c_dizaines", "c_centaines", "c_trois",
                          "c_zero", "c_mille"]},
        "fiches": {"314": ["c_aligner", "c_unites", "c_trois"]},
        "exercices": {}, "alt": {
            "c_poser": "Addition posée 352 plus 41 : unités sous unités, dizaines sous dizaines",
            "c_aligner": "À gauche, 41 mal aligné, barré ; à droite, 41 bien aligné à droite, coché",
            "c_sans_retenue": "Addition posée 352 plus 41 égale 393, sans retenue",
            "c_unites": "268 plus 155 : la colonne des unités est entourée, 8 plus 5 égale 13, on écrit 3 et on retient 1",
            "c_echange": "13 unités deviennent 1 dizaine, la retenue, et 3 unités",
            "c_dizaines": "268 plus 155 : la colonne des dizaines est entourée, on écrit 2 et on retient 1",
            "c_centaines": "268 plus 155 égale 423 : la colonne des centaines est entourée",
            "c_trois": "Addition posée de trois nombres : 125 plus 46 plus 231 égale 402, avec deux retenues",
            "c_zero": "Addition posée 254 plus 146 égale 400, avec des zéros au résultat",
            "c_mille": "Addition posée 563 plus 437 égale 1 000, avec trois retenues"}}
for n, ops in OPS.items():
    noms = [f"en{n}"] + [f"ex{n}_q{k}" for k in range(1, 5)]
    plan["exercices"][str(IDS[n])] = noms
    tot = sum(ops)
    plan["alt"][f"en{n}"] = (f"Grille vide centaines, dizaines, unités pour poser {ecrit(ops)}" if n != 7
                             else "La pose de Noé : le 7 est placé sous le 2 de 234, dans la colonne des centaines")
    plan["alt"][f"ex{n}_q1"] = (f"Addition {ecrit(ops)} posée en colonnes, sans le résultat" if n != 7
                                else "À gauche, le 7 sous le 2, barré ; à droite, le 7 sous le 4, coché")
    plan["alt"][f"ex{n}_q2"] = f"Addition {ecrit(ops)} : la colonne des unités est entourée et calculée"
    plan["alt"][f"ex{n}_q3"] = f"Addition {ecrit(ops)} : la colonne des dizaines est entourée et calculée"
    plan["alt"][f"ex{n}_q4"] = f"Addition {ecrit(ops)} égale {tot}, entièrement calculée"
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(plan["alt"]))
