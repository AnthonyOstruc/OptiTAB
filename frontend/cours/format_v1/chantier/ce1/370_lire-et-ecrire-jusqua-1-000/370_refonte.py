"""Refonte locale autorisée ; sauvegarde des seuls fichiers modifiés avant écriture."""
from pathlib import Path
import ast
import json
import shutil
import datetime

D = Path(__file__).resolve().parent
backup = D / '370_sauvegarde_avant_refonte_20261120'
backup.mkdir(exist_ok=True)
for name in ['cours_371.txt', 'fiche_309.txt', 'exercices.txt', 'verif_370.py', 'etat.json', 'figures/figures.py', 'figures/correspondance.json']:
    src = D / name
    dst = backup / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        shutil.copy2(src, dst)

def write(name, text):
    (D / name).write_text(text.strip().replace('1 000','1\u00a0000') + '\n', encoding='utf-8')

write('cours_371.txt', (D / '370_cours_nouveau.txt').read_text(encoding='utf-8'))
write('fiche_309.txt', (D / '370_fiche_nouvelle.txt').read_text(encoding='utf-8'))

# Les données de l'ancien script sont lues sans exécuter sa rédaction initiale.
tree = ast.parse((D / '370_rediger.py').read_text(encoding='utf-8'))
records = []
for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == 'add':
        records.append(([ast.literal_eval(x) for x in node.value.args], {k.arg: ast.literal_eval(k.value) for k in node.value.keywords}))

# Pour chaque question : une vérification spécifique et une erreur réelle expliquée.
DETAILS = {
4957: [
('Pointer chaque groupe une seule fois : les grandes plaques restent dans les centaines, les barres dans les dizaines et les petits cubes dans les unités. Le comptage est organisé par sorte de matériel.', 'Compter chaque plaque comme un seul cube : une plaque représente cent cubes. Le nombre de pièces et la quantité de cubes sont différents.'),
('On peut recomposer le total : 300 + 20 + 5 = 325. Les trois quantités occupent trois rangs différents ; aucune ne doit être oubliée.', 'Écrire 32 en oubliant les cinq cubes isolés : toutes les parties de la collection doivent être prises en compte.'),
('On reconnaît vingt-cinq dans les deux derniers chiffres. La lecture redonne trois centaines, deux dizaines et cinq unités : elle correspond bien au matériel de départ.', 'Lire trois-deux-cinq : cela nomme les chiffres séparément. Le nom du nombre doit faire entendre les centaines et les dizaines.'),
('Remplacer mentalement le 3 par trois plaques de cent. Ces plaques contiennent 300 petits cubes ; on doit donc annoncer la quantité représentée, et pas seulement nommer le chiffre.', 'Répondre trois unités : le 3 est au rang des centaines, il représente trois groupes de cent unités.'),
('Les centaines et les unités isolées restent en place. Seul le nombre de barres passe de deux à trois. On vérifie aussi : 325 + 10 = 335.', 'Ajouter un seul cube et trouver 326 : la consigne demande une barre entière de dix cubes, pas une unité.')],
4958: [
('En relisant les trois rangs, on retrouve une centaine et sept unités. Le zéro est indispensable pour laisser le 1 au rang des centaines ; le nombre obtenu se lit bien cent-sept.', 'Écrire 17 : le 1 représenterait alors une dizaine. Le mot cent demande une centaine, donc un nombre de trois chiffres.'),
('Les chiffres doivent être placés dans l’ordre : 4, puis 6, puis 0. Relire quatre-cent-soixante permet de contrôler que le soixante est bien au rang des dizaines.', 'Écrire 406 : le chiffre 6 serait au rang des unités. Soixante représente six dizaines, pas six unités.'),
('On relit neuf-cent-deux : neuf plaques de cent, aucune barre isolée, puis deux cubes. Le zéro au milieu empêche les deux autres chiffres de se rapprocher.', 'Écrire 920 : cette écriture représente neuf centaines et deux dizaines, alors que le nom se termine par deux unités.'),
('Si on supprime le zéro, le 1 se retrouve au rang des dizaines. La quantité devient dix-sept ; le nombre n’est plus celui demandé au départ.', 'Dire que le zéro ne sert à rien parce qu’il ne se prononce pas : il garde la place nécessaire entre la centaine et les unités.'),
('Pour vérifier, on nomme chaque rang vide : pas de petit cube pour 460, pas de barre de dix pour 902. On ne déplace donc pas le zéro au hasard.', 'Placer toujours le zéro à droite : il doit occuper le rang absent dans chaque nombre, qui n’est pas toujours celui des unités.')],
4959: [
('La fin 80 se lit quatre-vingts. Comme vingt termine le nom du nombre, on garde son s. Une centaine et quatre-vingts unités redonnent bien la carte A.', 'Lire cent-huit : le 8 est au rang des dizaines. Il représente quatre-vingts unités, pas huit unités.'),
('La carte contient cinq plaques de cent et huit cubes isolés. Il n’y a aucune dizaine isolée ; on passe directement de cinq-cent à huit dans la lecture.', 'Lire cinq-cent-quatre-vingts : cela correspondrait à 580. Il faut regarder la place du 8 avant de prononcer la fin.'),
('Le 9 est dans les dizaines et le 0 dans les unités. Les deux derniers chiffres forment 90 ; on utilise donc le nom quatre-vingt-dix après sept-cent.', 'Lire sept-cent-neuf : cela correspond à 709. Dans la carte C, le 9 représente des dizaines.'),
('On vérifie l’écriture : un 1 suivi de trois zéros forme mille. Ce nombre peut être représenté par dix plaques de cent ; il ne se lit pas comme une liste de chiffres.', 'Dire cent parce qu’on reconnaît des zéros : cent a deux zéros, tandis que mille en a trois après le 1.'),
('On retrouve cinq centaines, aucune dizaine et huit unités pour 508 ; sept centaines, neuf dizaines et aucune unité isolée pour 790. Les deux zéros signalent des rangs différents.', 'Dire que les deux zéros gardent la même place : l’un est au milieu du nombre, l’autre à droite, donc ils n’indiquent pas le même rang vide.')],
4960: [
('Les deux derniers chiffres forment quinze. Relire le nom permet de retrouver deux centaines, une dizaine et cinq unités, comme dans le nombre écrit sur la carte.', 'Écrire deux-cents-quinze avec un s à cent : quinze suit cent, donc cent ne termine pas le nombre et reste sans s.'),
('La fin 81 se lit quatre-vingt-un, sans et. Vingt est suivi de un : on ne lui ajoute pas de s. L’écriture complète doit garder les trois centaines du début.', 'Ajouter et dans quatre-vingt-et-un : on dit quatre-vingt-un. Ce nom se distingue de soixante-et-un.'),
('Il n’y a ni dizaine ni unité isolée après les six centaines. Cent termine bien le nom et il est multiplié par six : les deux conditions du s sont réunies.', 'Écrire six-cent sans s : ici cent est multiplié et termine le nombre, il faut écrire six-cents.'),
('On relit les deux noms jusqu’au dernier mot. Dans le premier, le dernier mot est quinze ; dans le troisième, c’est cents. La présence des traits d’union ne change pas cette règle.', 'Mettre un s à cent dès qu’il y a plusieurs centaines : il faut aussi vérifier qu’aucun autre nombre ne suit cent.'),
('Pour le second nombre, on doit poursuivre la lecture après vingt pour dire trois. Vingt n’est donc plus le dernier mot ; c’est pourquoi il perd le s de quatre-vingts.', 'Garder le s de quatre-vingts devant trois : quand un autre nombre suit vingt, on écrit quatre-vingt-trois sans s.')],
4961: [
('La bande complète est 397, 398, 399, 400, 401. On peut la lire à voix haute pour vérifier que chaque nombre avance d’une seule unité, y compris au changement de centaine.', 'Écrire 3910 après 399 : les dix unités se regroupent, puis les dix dizaines forment une nouvelle centaine. Le suivant est 400.'),
('La bande complète est 598, 599, 600, 601, 602. Les nombres retrouvés prennent exactement la place des deux cases vides et restent entre leurs voisins immédiats.', 'Placer 600 dans la première case vide : ce nombre est déjà écrit dans la case suivante ; il manquerait alors 599 dans la suite.'),
('Avec le matériel, une unité ajoutée aux neuf unités permet un échange. Les dizaines obtenues forment une nouvelle centaine ; il ne reste ni dizaine ni unité isolée.', 'Garder sept centaines et écrire 7100 : les échanges doivent être faits jusqu’au bout. Huit centaines s’écrivent 800.'),
('On vérifie en avançant d’une unité depuis 999 : on arrive exactement à mille. Le nombre cherché est donc bien son voisin juste avant, sans laisser de nombre entre les deux.', 'Répondre 990 : il reste plusieurs nombres à dire entre 990 et mille. Juste avant signifie qu’une seule unité les sépare.'),
('Le passage transforme cinq centaines en six centaines. Les deux derniers chiffres deviennent zéro parce que les unités et les dizaines isolées ont été regroupées dans la centaine.', 'Changer seulement le dernier chiffre en écrivant 590 : passer au nombre suivant demande une unité de plus et des échanges, pas une unité de moins.')],
4962: [
('On peut vérifier chaque pas en ajoutant une plaque de cent. Les nombres de la bande gardent cinq dizaines et aucune unité isolée ; seules les centaines changent.', 'Écrire 351 après 350 : cela ajoute une unité. La bande demande un pas de cent, donc le prochain nombre est 450.'),
('On vérifie les quatre ajouts dans l’ordre : une nouvelle plaque à chaque pas. Les deux derniers chiffres restent 25, ce qui aide à contrôler la suite sans tout recompter.', 'Oublier le nombre de départ et commencer par 100 : il faut ajouter cent à 125, et non repartir de zéro.'),
('Ajouter une plaque ne change pas les deux dizaines ni les cinq cubes isolés. Les rangs des dizaines et des unités restent donc respectivement occupés par les mêmes chiffres.', 'Dire que tous les chiffres changent : on ajoute une centaine entière ; ici, les dizaines et les unités ne sont pas modifiées.'),
('En pointant une plaque supplémentaire à chaque nombre, on arrive à dix plaques au dernier pas. On a bien annoncé le départ zéro et l’arrivée mille, comme le demande la consigne.', 'S’arrêter à 900 : jusqu’à mille compris demande aussi le dernier nombre, obtenu avec une plaque de cent supplémentaire.'),
('On peut mimer les deux actions : déposer un petit cube, puis déposer une plaque. La seconde action apporte cent cubes d’un coup ; la première n’en apporte qu’un seul.', 'Penser qu’ajouter une centaine consiste à écrire le chiffre 1 à côté du nombre : il faut ajouter une quantité, pas coller un chiffre à son écriture.')],
4963: [
('On recompose : 400 + 20 + 7 = 427. Les boîtes ont été prises selon leur valeur ; les cubes isolés sont comptés en dernier pour ne pas les oublier.', 'Compter les boîtes comme des cubes : une grande boîte contient cent cubes et une petite en contient dix. Leur valeur doit être conservée.'),
('La fin du nombre est 27, soit vingt-sept. En relisant quatre-cent-vingt-sept, on retrouve les quatre grandes boîtes, les deux boîtes de dix et les sept cubes.', 'Lire quatre-cent-soixante-douze : ce serait 472, la quantité de l’autre stock. Il faut rester sur le stock A.'),
('On recompose : 400 + 70 + 2 = 472. Le chiffre des dizaines est maintenant 7 ; il représente les sept boîtes de dix du stock B.', 'Recopier 427 parce que les deux stocks ont les mêmes chiffres : les quantités de dizaines et d’unités sont échangées.'),
('Les deux boîtes de dix du stock A contiennent vingt petits cubes. On annonce donc la quantité vingt, même si le chiffre visible dans le nombre est seulement 2.', 'Répondre deux cubes : le 2 est au rang des dizaines dans le stock A. Il représente deux groupes de dix cubes.'),
('On contrôle : 300 + 2 = 302. Prendre une boîte de dix ajouterait une quantité qui n’est pas demandée. Les trois boîtes de cent suffisent pour les centaines et les deux cubes complètent.', 'Préparer trois boîtes de cent et deux boîtes de dix : on obtiendrait 320. Le mot deux désigne ici les cubes isolés.')],
4964: [
('On peut pointer les plaques de gauche à droite, sur une rangée puis sur l’autre. Cinq plaques et encore cinq plaques font dix plaques, sans en compter une deux fois.', 'Compter seulement une rangée : le dessin comporte deux rangées de plaques et elles appartiennent toutes à la collection.'),
('On vérifie : 10 × 100 = 1 000. Le résultat porte sur les cubes représentés, et non sur le nombre de plaques. Il faut donc passer des groupes à leur valeur.', 'Répondre dix unités : dix est le nombre de plaques. Chaque plaque représente cent unités, ce qui change le total.'),
('Le nom mille correspond à un 1 suivi de trois zéros. Comme le mot mille ne prend jamais de s, on l’écrit de la même façon pour nommer la collection.', 'Écrire milles : le nom du nombre mille ne prend pas de s. Il faut garder cette orthographe même lorsqu’il représente beaucoup d’unités.'),
('Dix barres par plaque et dix plaques donnent cent barres. On contrôle le total : 100 × 10 = 1 000. La quantité de cubes reste la même après l’échange.', 'Répondre dix barres en ne traitant qu’une seule plaque : il faut remplacer chacune des dix plaques de la collection.'),
('On peut montrer à Lina une plaque et ses cent cases. Répéter cette quantité pour les dix plaques donne mille cubes. Le nombre de groupes et la taille des groupes doivent tous les deux être pris en compte.', 'Accepter cent cubes parce qu’on voit dix objets : ces objets sont des plaques de cent, pas des barres de dix. La nature des objets est essentielle.')],
4965: [
('On prépare quatre plaques, chacune valant cent cubes. Avant de s’occuper des cinq unités, on sait donc déjà que le chiffre 4 doit rester dans la colonne des centaines.', 'Préparer quatre barres de dix : le début quatre-cent indique des centaines. Une barre de dix ne représente pas la quantité demandée.'),
('On relit les trois chiffres : quatre centaines, aucune dizaine isolée et cinq unités. Cette lecture correspond à quatre-cent-cinq ; elle permet de contrôler la correction proposée.', 'Écrire 450 : le 5 serait placé dans les dizaines. Le nom quatre-cent-cinq demande cinq unités isolées.'),
('Si le zéro disparaît, le 4 glisse dans les dizaines et on retrouve l’écriture erronée 45. Le zéro n’ajoute aucun cube, mais garde une place indispensable entre les deux autres chiffres.', 'Dire que le zéro indique zéro centaine : le chiffre 4 occupe déjà les centaines. Le zéro est dans la colonne des dizaines.'),
('Le dessin doit distinguer les quatre plaques des cinq cubes isolés. On recompte les centaines puis les unités ; aucune barre n’est ajoutée, car aucune dizaine isolée n’est demandée.', 'Dessiner cinq barres à la place de cinq cubes : cela représenterait cinquante unités au lieu de cinq et modifierait la quantité.'),
('Pour utiliser cette méthode, Noé peut reprendre son tableau et pointer chaque titre avant d’écrire. La relecture finale doit retrouver les centaines et la fin du nombre qu’il a entendues.', 'Écrire directement les seuls chiffres entendus : un rang peut être vide sans que le mot zéro soit prononcé. Le tableau permet de garder ce rang.')]
}

out = []
for args, kw in records:
    ident, title, intro, questions, answers, old_error, shorts, *rest = args
    diff = rest[0] if rest else kw.get('diff', 'medium')
    image_after = kw.get('image_after', 1)
    extra = kw.get('extra')
    text = f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n[IMAGE_1]\n\n'
    text += '\n'.join(f'{j}. {q}' for j, q in enumerate(questions, 1))
    text += '\n\nÉtapes:\n<!-- optitab:1 -->\n'
    results = []
    for j, (heading, method, reason, result) in enumerate(answers, 1):
        detail, error = DETAILS[ident][j-1]
        if ident == 4962 and j == 4:
            result = '0 ; 100 ; 200 ; 300 ; 400 ; 500 ; 600 ; 700 ; 800 ; 900 ; 1 000.'
        text += f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{reason}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
        if j == image_after:
            text += '\n[IMAGE_2]\n'
        if j == extra:
            text += '\n[IMAGE_3]\n'
        text += f'\n::: resultat\n{result}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
        results.append(result)
    text += '\n::: retenir\n- ' + answers[0][1] + '\n- ' + old_error + '\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    text += '\n'.join(f'{j}. {result}' for j, result in enumerate(results, 1)) + '\n\n===\n'
    out.append(text)

questions = [
('Lire les indices', 'Quel nombre correspond à la carte A ?', 'Lire les trois indices en respectant leur rang.', 'La carte A demande six centaines, une dizaine et quatre unités.', 'On place 6 dans les centaines, 1 dans les dizaines et 4 dans les unités. On peut contrôler : 600 + 10 + 4 = 614.', 'La carte A correspond à 614.', 'Écrire 641 : cela échange les dizaines et les unités. Les indices demandent une dizaine et quatre unités, dans cet ordre.'),
('Écrire le nom', 'Écris le nombre A en lettres.', 'Lire les centaines, puis les deux derniers chiffres ensemble.', 'Six centaines se lisent six-cent quand un autre nombre suit. Les deux derniers chiffres forment quatorze.', 'Le nombre 14 se lit quatorze, et non un-quatre. On relie les deux parties avec un trait d’union puis on relit le nom entier.', 'Six-cent-quatorze.', 'Écrire six-cents-quatorze : cent est suivi de quatorze, donc il ne prend pas de s. Le nom doit être relu jusqu’au bout.'),
('Trouver un rang vide', 'Quel nombre correspond à la carte B ?', 'Chercher le rang qui ne contient aucun groupe isolé.', 'La carte B demande six centaines, aucune dizaine et quatre unités.', 'Le zéro occupe les dizaines : il doit rester entre le 6 et le 4. On vérifie la quantité : 600 + 4 = 604.', 'La carte B correspond à 604.', 'Supprimer le zéro et écrire 64 : le 6 représenterait alors des dizaines. Les six centaines ne seraient plus représentées.'),
('Contrôler une proposition', 'Zoé propose 640 pour la carte B. Explique ce qu’il faut corriger.', 'Comparer chaque chiffre de la proposition avec les indices.', 'Dans 640, le 4 est au rang des dizaines. Il représente quarante unités, alors que la carte B demande seulement quatre unités isolées.', 'Il faut donc remettre le 4 à droite et le zéro au milieu. On garde les six centaines ; on corrige la place des deux autres chiffres.', 'Il faut écrire 604 : le 4 est dans les unités et le 0 dans les dizaines.', 'Dire seulement que les chiffres sont bons : leur place compte aussi. Les mêmes chiffres peuvent représenter des quantités différentes.'),
('Construire et vérifier', 'Dessine la collection de la carte A, puis ajoute une unité. Quel nombre obtiens-tu ?', 'Préparer les groupes de la carte A, puis modifier seulement ce qui est demandé.', 'On dessine six plaques de cent, une barre de dix et quatre cubes isolés. On ajoute un seul petit cube : les unités isolées deviennent cinq.', 'Les six centaines et la dizaine restent les mêmes. On contrôle : 614 + 1 = 615. Il n’y a pas de nouvel échange, car cinq unités ne forment pas une dizaine.', 'On obtient 615 : six centaines, une dizaine et cinq unités.', 'Ajouter une barre au lieu d’un petit cube : une barre vaut dix unités. La consigne demande une seule unité supplémentaire.')]
text = '=== Synthèse - Les cartes à indices\nId: nouveau-1\nDifficulté: hard\n\nÉnoncé:\n<!-- optitab:1 -->\nDeux cartes décrivent des collections de cubes. Une plaque vaut cent cubes et une barre vaut dix cubes. Retrouve les étiquettes en utilisant tous les indices.\n\nCarte A : six centaines, une dizaine, quatre unités.\nCarte B : six centaines, aucune dizaine, quatre unités.\n\n[IMAGE_1]\n\n'
text += '\n'.join(f'{j}. {q[1]}' for j, q in enumerate(questions, 1)) + '\n\nÉtapes:\n<!-- optitab:1 -->\n'
for j, (head, _, method, a, b, result, err) in enumerate(questions, 1):
    text += f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{a}\n:::\n\n::: etape Vérifier\n{b}\n:::\n'
    if j == 5:
        text += '\n[IMAGE_2]\n'
    text += f'\n::: resultat\n{result}\n:::\n\n::: attention Erreur fréquente\n{err}\n:::\n'
text += '\n::: retenir\n- Chaque indice donne la quantité d’un rang précis.\n- Un zéro garde le rang vide ; ajouter une unité ne change pas toujours les autres rangs.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
text += '\n'.join(f'{j}. {q[5]}' for j, q in enumerate(questions, 1)) + '\n\n===\n'
out.append(text)
write('exercices.txt', '\n'.join(out))
write('etat.json', json.dumps({'statut':'en_cours','agent':'Codex principal — reprise autorisée le 20 novembre 2026','maj':'2026-11-20'}, ensure_ascii=False))
print('Rédaction locale :',len((D/'cours_371.txt').read_text(encoding='utf-8')),'caractères de cours ;',len(out),'exercices.')
