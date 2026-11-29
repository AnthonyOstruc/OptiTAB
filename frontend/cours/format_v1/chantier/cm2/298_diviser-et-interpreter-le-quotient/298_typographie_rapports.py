from pathlib import Path
D=Path(__file__).resolve().parent
# Normaliser la typographie des rapports sans toucher aux liens ni aux fichiers.
remplacements={
'novembre2026':'novembre 2026','du9novembre':'du 9 novembre','le10novembre2026':'le 10 novembre 2026',
'BO2025':'BO 2025','Éduscol, pages':'Éduscol, pages','neuf paires':'neuf paires',
'quotient9906':'quotient 9906','pour507':'pour 507','de10000':'de 10000','par les produits4':'par les produits 4',
'au chapitre299':'au chapitre 299','à299':'à 299',':3990':': 3990',':377':': 377',':21':': 21',':47':': 47',
'de1 à9':'de 1 à 9','entiers de1':'entiers de 1','au dixième dans4007':'au dixième dans 4007',
'Largeurs419 à756px':'Largeurs 419 à 756 px','les26':'les 26','téléphone390px':'téléphone 390 px',
'programme2025':'programme 2025','tickets contre75euros':'tickets contre 75 euros','morceaux de9,4m':'morceaux de 9,4 m',
'cinq rubans de9,4m':'cinq rubans de 9,4 m','seuil9m':'seuil 9 m','rubans de10m':'rubans de 10 m','exigeraient3m':'exigeraient 3 m',
'4010 :75':'4010 : 75','18 tickets et3':'18 tickets et 3','mais18,75euros':'mais 18,75 euros','erreur18,3':'erreur 18,3',
'377 assertions':'377 assertions','47 captures':'47 captures','21 dessins':'21 dessins','Les exercices3994':'Les exercices 3994',
'figure(s)':'figure(s)',
}
for name in ['RAPPORT.md','COUVERTURE.md']:
    p=D/name;t=p.read_text(encoding='utf-8')
    for a,b in remplacements.items():t=t.replace(a,b)
    p.write_text(t,encoding='utf-8')
