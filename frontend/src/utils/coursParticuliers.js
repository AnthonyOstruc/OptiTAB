// Mise en forme commune aux pages des cours particuliers (professeur et payeur).

// 90 → « 1 h 30 », 60 → « 1 h », 45 → « 45 min » (comme le serveur).
export function dureeTexte(minutes) {
  const total = Number(minutes) || 0
  const h = Math.floor(total / 60)
  const m = total % 60
  if (!h) return `${m} min`
  return m ? `${h} h ${String(m).padStart(2, '0')}` : `${h} h`
}

// 45 → « 45,00 € » (espace insécable avant l'euro).
export function euros(montant) {
  return `${Number(montant || 0).toFixed(2).replace('.', ',')} €`
}

// Partage du lien de paiement par WhatsApp : le professeur choisit le contact.
export function lienWhatsapp(cours) {
  const texte = `Bonjour, voici le lien pour régler le cours de ${cours.eleve} (${cours.jour}, ${euros(cours.montant)}) : ${cours.lien}`
  return `https://wa.me/?text=${encodeURIComponent(texte)}`
}

// Copie dans le presse-papiers, avec repli pour les anciens navigateurs.
export async function copier(texte) {
  try {
    await navigator.clipboard.writeText(texte)
    return true
  } catch {
    const zone = document.createElement('textarea')
    zone.value = texte
    zone.setAttribute('readonly', '')
    zone.style.position = 'fixed'
    zone.style.opacity = '0'
    document.body.appendChild(zone)
    zone.select()
    const ok = document.execCommand('copy')
    zone.remove()
    return ok
  }
}

export const STATUTS = {
  a_regler: { texte: 'À régler', classe: 'es-pill--review' },
  paye: { texte: 'Payé', classe: 'es-pill--done' },
  annule: { texte: 'Annulé', classe: '' },
  rembourse: { texte: 'Remboursé', classe: '' }
}
