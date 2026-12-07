/* Diviseurs communs de deux nombres : décompositions en facteurs premiers,
 * diviseurs communs, plus grand diviseur commun, partage en lots identiques,
 * fraction irréductible et plus petit multiple commun. Onglet « Un nombre » :
 * critères de divisibilité, diviseurs, nombre premier, décomposition.
 * window.OTDivCom expose les calculs (contrôlés par
 * contenu/exercices-corriges/arithmetique-3e/verifier.py). */
(function () {
  'use strict'
  var C = window.OTC
  var MAX = 1e9

  function facteurs(n) {
    var out = [], d = 2
    while (d * d <= n) {
      var k = 0
      while (n % d === 0) { n /= d; k++ }
      if (k) out.push([d, k])
      d += d === 2 ? 1 : 2
    }
    if (n > 1) out.push([n, 1])
    return out
  }

  function diviseurs(fac) {
    var l = [1]
    fac.forEach(function (pk) {
      var nl = []
      l.forEach(function (x) { for (var i = 0, p = 1; i <= pk[1]; i++, p *= pk[0]) nl.push(x * p) })
      l = nl
    })
    return l.sort(function (a, b) { return a - b })
  }

  function produit(fac) { return fac.reduce(function (p, pk) { return p * Math.pow(pk[0], pk[1]) }, 1) }

  // facteurs communs (plus petit exposant) et réunion (plus grand exposant)
  function communs(fa, fb) {
    var out = []
    fa.forEach(function (pa) {
      fb.forEach(function (pb) { if (pa[0] === pb[0]) out.push([pa[0], Math.min(pa[1], pb[1])]) })
    })
    return out
  }
  function reunion(fa, fb) {
    var m = {}
    fa.concat(fb).forEach(function (pk) { m[pk[0]] = Math.max(m[pk[0]] || 0, pk[1]) })
    return Object.keys(m).map(Number).sort(function (a, b) { return a - b }).map(function (p) { return [p, m[p]] })
  }

  var SUP = { 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' }
  function puiss(k) { return String(k).split('').map(function (c) { return SUP[c] }).join('') }
  function f(n) { return C.fmt(n, 0) }
  function facTxt(fac) { return fac.map(function (pk) { return f(pk[0]) + (pk[1] > 1 ? puiss(pk[1]) : '') }).join(' × ') }
  function decTxt(n, fac) {
    if (n === 1) return '1 n’a aucun facteur premier'
    if (fac.length === 1 && fac[0][1] === 1) return f(n) + ' est un nombre premier'
    return f(n) + ' = ' + facTxt(fac)
  }
  function liste(l) {
    return l.length <= 200 ? l.map(f).join(' ; ') : l.slice(0, 200).map(f).join(' ; ') + ' …'
  }

  function controle(n) {
    if (isNaN(n)) return null
    if (n !== Math.floor(n) || n < 1) return 'Saisissez des nombres entiers supérieurs ou égaux à 1.'
    if (n > MAX) return 'Saisissez des nombres inférieurs ou égaux à 1 000 000 000.'
    return ''
  }

  function deux(v) {
    var a = v.a, b = v.b
    var ca = controle(a), cb = controle(b)
    if (ca === null || cb === null) return null
    if (ca || cb) return { erreur: ca || cb }
    var fa = facteurs(a), fb = facteurs(b), fg = communs(fa, fb), fm = reunion(fa, fb)
    var g = produit(fg), m = produit(fm)
    var lignes = [decTxt(a, fa), decTxt(b, fb)]
    if (g === 1) {
      lignes.push('Aucun facteur premier commun : ' + f(a) + ' et ' + f(b) + ' n’ont que 1 comme diviseur commun.')
      lignes.push('Partage en lots identiques : impossible, sauf en un seul lot.')
      lignes.push('Fraction : ' + f(a) + '/' + f(b) + ' est déjà irréductible.')
    } else {
      var simple = fg.length === 1 && fg[0][1] === 1
      lignes.push('Facteurs premiers communs : ' + facTxt(fg) + (simple ? '' : ' = ' + f(g)))
      var dc = diviseurs(fg)
      lignes.push(dc.length + ' diviseurs communs : ' + liste(dc))
      lignes.push('Partage en lots identiques : au plus ' + f(g) + ' lots, avec ' + f(a / g) + ' et ' + f(b / g) + ' dans chaque lot.')
      lignes.push('Fraction irréductible : ' + f(a) + '/' + f(b) + ' = ' + f(a / g) + '/' + f(b / g))
    }
    if (m <= Number.MAX_SAFE_INTEGER) {
      var plat = fm.length === 1 && fm[0][1] === 1
      lignes.push('Plus petit multiple commun : ' + (fm.length && !plat ? facTxt(fm) + ' = ' : '') + f(m))
    } else {
      lignes.push('Plus petit multiple commun : ' + facTxt(fm) + ' (nombre trop grand pour être écrit en entier)')
    }
    return { res: 'Plus grand diviseur commun : ' + f(g), calc: lignes, pgcd: g, ppcm: m }
  }

  function sommeChiffres(n) { return String(n).split('').reduce(function (s, c) { return s + +c }, 0) }

  function nombre(v) {
    var n = v.n
    var c = controle(n)
    if (c === null) return null
    if (c) return { erreur: c.replace('des nombres entiers', 'un nombre entier').replace('des nombres inférieurs', 'un nombre inférieur') }
    var s = sommeChiffres(n), u = n % 10
    var crit = [
      ['2', n % 2 === 0, 'chiffre des unités ' + u + (n % 2 === 0 ? ' pair' : ' impair')],
      ['3', s % 3 === 0, 'somme des chiffres ' + s + (s % 3 === 0 ? ', multiple de 3' : ', pas multiple de 3')],
      ['5', n % 5 === 0, 'chiffre des unités ' + u],
      ['9', s % 9 === 0, 'somme des chiffres ' + s + (s % 9 === 0 ? ', multiple de 9' : ', pas multiple de 9')],
      ['10', n % 10 === 0, 'chiffre des unités ' + u]
    ]
    var fac = facteurs(n)
    var premier = n > 1 && fac.length === 1 && fac[0][1] === 1
    var lignes = crit.map(function (x) { return (x[1] ? '✓ divisible par ' : '✗ pas divisible par ') + x[0] + ' (' + x[2] + ')' })
    var divs = diviseurs(fac)
    lignes.push(divs.length + ' diviseur' + (divs.length > 1 ? 's' : '') + ' : ' + liste(divs))
    if (n > 1 && !premier) lignes.push('Décomposition en facteurs premiers : ' + f(n) + ' = ' + facTxt(fac))
    return { res: n === 1 ? '1 n’est pas premier' : premier ? f(n) + ' est premier' : f(n) + ' n’est pas premier', calc: lignes }
  }

  window.OTDivCom = { facteurs: facteurs, diviseurs: diviseurs, deux: deux, nombre: nombre }
  if (typeof document === 'undefined' || !C) return
  C.outil('diviseurs-communs', { deux: deux, nombre: nombre })
})()
