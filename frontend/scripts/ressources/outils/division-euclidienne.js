/* Division exacte sur les entiers, y compris les dividendes négatifs.
 * BigInt évite les erreurs d'arrondi ; le reste reste toujours positif ou nul. */
(function () {
  'use strict'
  function entier(brut) {
    var s = String(brut).trim().replace(/[\s\u00a0\u202f]/g, '').replace('−', '-')
    if (!/^[+-]?\d+$/.test(s) || s.replace(/^[+-]/, '').length > 30) return null
    return BigInt(s)
  }
  function fmt(n) { return n.toLocaleString('fr-FR').replace('-', '−') }
  window.OTC.outil('division-euclidienne', {
    calculer: function (v) {
      if (!String(v.a).trim() || !String(v.b).trim()) return { erreur: 'Saisissez le dividende et le diviseur.' }
      var a = entier(v.a), b = entier(v.b)
      if (a === null || b === null) return { erreur: 'Saisissez des nombres entiers de 30 chiffres au maximum, sans virgule ni point.' }
      if (b <= 0n) return { erreur: 'Le diviseur doit être un entier strictement positif : on ne peut pas diviser par zéro.' }
      var q = a / b, r = a % b
      if (r < 0n) { q -= 1n; r += b }
      var quotient = q < 0n ? '(' + fmt(q) + ')' : fmt(q)
      var lignes = [fmt(a) + ' = ' + fmt(b) + ' × ' + quotient + ' + ' + fmt(r), 'Vérification du reste : 0 ≤ ' + fmt(r) + ' < ' + fmt(b) + '.', 'Le plus grand multiple de ' + fmt(b) + ' inférieur ou égal à ' + fmt(a) + ' est ' + fmt(b * q) + '.']
      if (r === 0n) lignes.push('Le reste est nul : ' + fmt(a) + ' est divisible par ' + fmt(b) + '.')
      return { res: 'Quotient : ' + fmt(q) + '\nReste : ' + fmt(r), calc: lignes }
    }
  })
})()
