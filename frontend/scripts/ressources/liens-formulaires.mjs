// Liens du texte des ressources : le format v1 reste rendu par son moteur
// habituel. On protège les liens avant ce rendu, puis on insère des ancres
// échappées. Le HTML libre et les protocoles exécutables restent interdits.
const echapper = (texte) => String(texte).replace(/[&<>"']/g, (c) => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[c]))

export function rendreAvecLiens(source, rendre) {
  let prefixe = 'OTLIENRESSOURCE'
  while (source.includes(prefixe)) prefixe += 'X'
  const liens = []
  const protege = source.replace(/\[([^\[\]\n]+)\]\(([^\s()]+)\)/g, (tout, libelle, adresse) => {
    // Adresse interne absolue ou site HTTPS uniquement, sans caractère de
    // contrôle, antislash ou URL relative au protocole (//exemple.fr).
    if (/[\u0000-\u0020\u007f\\]/.test(adresse)) return tout
    const interne = adresse.startsWith('/') && !adresse.startsWith('//')
    if (!interne && !/^https:\/\//i.test(adresse)) return tout
    try { new URL(adresse, 'https://www.optitab.net') } catch { return tout }
    const marque = `${prefixe}${liens.length}FIN`
    liens.push(`<a href="${echapper(adresse)}">${echapper(libelle)}</a>`)
    return marque
  })
  return rendre(protege).replace(new RegExp(`${prefixe}(\\d+)FIN`, 'g'), (_, index) => liens[Number(index)])
}
