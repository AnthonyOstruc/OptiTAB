from pathlib import Path
import json
D=Path(__file__).resolve().parent
p=D/'figures/plan.json';plan=json.loads(p.read_text(encoding='utf-8'))
pairs=[
('Ligne de 400 à 500 graduée de dix en dix, repères A, B et C sans étiquette numérique.', 'Ligne graduée complétée : A vaut 420, B vaut 450 et C vaut 480, lectures en vert.'),
('Trois couples à comparer : 306 et 360 ; 721 et 719 ; deux cartes portant 500.', 'Comparaisons complétées en vert : 306 inférieur à 360, 721 supérieur à 719 et 500 égal à 500.'),
('Cinq cartes non rangées portant 423, 342, 432, 324 et 400.', 'Les cinq cartes rangées en vert dans l’ordre croissant : 324, 342, 400, 423 et 432.'),
('Portion de 550 à 580, graduée de un en un, avec le nombre étudié 568 indiqué à sa position exacte.', 'Zoom de 560 à 570 : huit unités jusqu’à 568, puis deux unités jusqu’à 570, cotes en vert.'),
('Ligne graduée de un en un autour de 799 et 802, avec deux traits intermédiaires sans valeur écrite.', 'Les graduations intermédiaires 800 et 801 complétées en vert entre les bornes 799 et 802.'),
('Ligne de zéro à mille, pas de cent, avec A situé six intervalles après le départ, sans valeur indiquée.', 'Point A complété à 600 et point B placé à 400, deux positions et valeurs en vert.'),
('Écoles A et B représentées sur une graduation de un en un, aux effectifs donnés 398 et 403.', 'Points des deux écoles annotés en vert : A à 398 et B à 403, de part et d’autre du repère 400.'),
('Portion de règle de un en un portant les étiquettes voisines 240, 241 et 242, avec des traits avant et après.', 'Sur la règle de un en un, 238 est marqué quatre intervalles avant 242 et 246 quatre intervalles après.'),
('Cartes 509 et 490 dans l’ordre proposé par Lina, sans signe de comparaison.', 'Comparaison corrigée en vert : 490 est inférieur à 509.'),
('Compteur de 940 à mille, deux intervalles jusqu’à 960 et A situé trois intervalles après 940, sans valeur révélée.', 'Compteur régulièrement gradué, point A annoté en vert à 970 entre 960 et mille.')]
for k,(a,b) in enumerate(pairs,1):
 plan['alt'][f'ex{k}_en']=a;plan['alt'][f'ex{k}_cor']=b
p.write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
