/* Calcul pas à pas avec des nombres relatifs (4e).
 * On tape un calcul (−5 + 3 × (−4), [5 − 2 × (−4)] ÷ (−3), −4² + (−4)²…) :
 * l'outil l'effectue en respectant les priorités (parenthèses et crochets les
 * plus intérieurs, puis puissances, puis multiplications et divisions de
 * gauche à droite, puis additions et soustractions de gauche à droite), une
 * étape par ligne, et explique chaque opération : règle des signes du produit
 * et du quotient, somme de deux relatifs, soustraction = ajout de l'opposé,
 * puissance d'un nombre négatif, −3² ≠ (−3)². Les calculs sont EXACTS
 * (fractions de BigInt) : un quotient qui ne tombe pas juste reste une fraction.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/calcul-relatifs.mjs l'exécute (sans
 *    document) pour écrire le résultat du premier exemple dans le HTML lisible
 *    sans JavaScript.
 * window.OTRelatifs expose le calcul ; contenu/exercices-corriges/
 * nombres-relatifs-4e/verifier.py le compare à un calcul exact indépendant. */
(function () {
  'use strict'
  var MOINS = '−'
  var FINE = ' '                      // espace fine insécable (milliers)
  var MAX_NOMBRES = 40
  var MAX_ETAPES = 40
  var MAX_CHIFFRES = 12
  var LIMITE = BigInt('1000000000000000')  // 10^15 : au-delà, l'outil refuse
  var SYM = { '+': '+', '-': MOINS, '*': '×', '/': '÷' }

  // Exemples proposés : [libellé, calcul]. Aucun n'est un calcul de la page.
  var EXEMPLES = [
    ['Priorité de la multiplication', '−7 + 2 × (−6)'],
    ['Parenthèses', '(−3 − 5) × (−2) + 4'],
    ['Division et soustraction', '24 ÷ (−6) − (−3) × 5'],
    ['−4² et (−4)²', '−4² + (−4)²'],
    ['Crochets et quotient en fraction', '[5 − 2 × (−4)] ÷ (−3)']
  ]

  function e(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
  }

  // ---------- Fractions exactes [numérateur, dénominateur > 0] (BigInt) ----------
  function pgcd(a, b) {
    if (a < 0n) a = -a
    if (b < 0n) b = -b
    while (b) { var t = a % b; a = b; b = t }
    return a
  }
  function fr(n, d) {
    if (d === undefined) d = 1n
    if (d < 0n) { n = -n; d = -d }
    var g = pgcd(n, d)
    return g > 1n ? [n / g, d / g] : [n, d]
  }
  function fAdd(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]) }
  function fSub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]) }
  function fMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]) }
  function fDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]) }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function fOpp(a) { return [-a[0], a[1]] }
  function fAbs(a) { return a[0] < 0n ? [-a[0], a[1]] : a }
  function fPow(a, k) {
    var r = [1n, 1n]
    for (var i = 0; i < k; i++) r = fMul(r, a)
    return r
  }
  function fNum(a) { return Number(a[0]) / Number(a[1]) }
  function tropGrand(a) {
    var n = a[0] < 0n ? -a[0] : a[0]
    return n > LIMITE || a[1] > LIMITE
  }

  // ---------- Écriture des nombres ----------
  function milliers(s) {
    return s.length > 4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, FINE) : s
  }
  // Valeur absolue en décimal si elle s'écrit avec un nombre fini de chiffres, sinon null.
  function decimal(a) {
    var n = a[0] < 0n ? -a[0] : a[0], d = a[1], d2 = d
    while (d2 % 2n === 0n) d2 /= 2n
    while (d2 % 5n === 0n) d2 /= 5n
    if (d2 !== 1n) return null
    var k = 0, p = 1n
    while (p % d !== 0n) { p *= 10n; k++ }
    var s = (n * (p / d)).toString()
    if (k === 0) return milliers(s)
    while (s.length <= k) s = '0' + s
    var ent = s.slice(0, s.length - k), dec = s.slice(s.length - k).replace(/0+$/, '')
    return milliers(ent) + (dec ? ',' + dec : '')
  }
  // Texte simple : −12 ; 2,5 ; −13/3
  function nbTxt(a) {
    var d = decimal(a)
    var s = fSigne(a) < 0 ? MOINS : ''
    if (d !== null) return s + d
    var x = fAbs(a)
    return s + milliers(x[0].toString()) + '/' + milliers(x[1].toString())
  }
  function estFraction(a) { return decimal(a) === null }
  // HTML : la fraction est écrite en hauteur.
  function nbHtml(a) {
    var d = decimal(a)
    var s = fSigne(a) < 0 ? MOINS : ''
    if (d !== null) return s + d
    var x = fAbs(a)
    return s + '<span class="cr__frac"><span>' + milliers(x[0].toString()) + '</span><span>' + milliers(x[1].toString()) + '</span></span>'
  }
  // Un nombre négatif s'écrit entre parenthèses s'il n'est pas en tête du calcul.
  function nbDans(a, debut, html) {
    var t = html ? nbHtml(a) : nbTxt(a)
    if (fSigne(a) < 0 && !debut) return '(' + t + ')'
    if (!html && estFraction(a) && !debut) return '(' + t + ')'
    return t
  }

  // ---------- Lecture ----------
  var EXPOSANTS = '⁰¹²³⁴⁵⁶⁷⁸⁹'
  function normaliser(s) {
    return String(s)
      .replace(/[−‒–—﹣－]/g, '-')
      .replace(/[×xX*·•⋅∙✕]/g, '*')
      .replace(/[÷:/]/g, '/')
      .replace(/[{]/g, '(').replace(/[}]/g, ')')
      .replace(/[\s   ]/g, '')
      .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, function (m) {
        return '^' + m.split('').map(function (c) { return EXPOSANTS.indexOf(c) }).join('')
      })
  }
  function Erreur(message) { this.message = message }
  function err(m) { return new Erreur(m) }
  function aff(c) { return SYM[c] || c }

  function lexemes(s) {
    var t = [], i = 0, m
    while (i < s.length) {
      var c = s[i]
      m = /^\d+(?:[.,]\d+)?/.exec(s.slice(i))
      if (m) {
        if (m[0].replace(/[.,]/, '').length > MAX_CHIFFRES) throw err('Nombre trop long : ' + MAX_CHIFFRES + ' chiffres au plus.')
        var p = m[0].replace(',', '.').split('.')
        var dec = p[1] || ''
        t.push({ k: 'n', s: m[0], v: fr(BigInt(p[0] + dec), BigInt('1' + '0'.repeat(dec.length))) })
        i += m[0].length
        continue
      }
      if ('+-*/^'.indexOf(c) >= 0) { t.push({ k: 'op', s: c }); i++; continue }
      if (c === '(' || c === '[') { t.push({ k: 'ouv', s: c }); i++; continue }
      if (c === ')' || c === ']') { t.push({ k: 'fer', s: c }); i++; continue }
      if (c === '.' || c === ',') throw err('Virgule mal placée : écrivez par exemple 0,5 ou 2,5.')
      throw err('Caractère non reconnu : « ' + c + ' ». Utilisez des nombres, + − × ÷, des parenthèses et ^ ou ² pour les puissances.')
    }
    return t
  }

  // Arbre : n {v, lit} ; op {o, a, b} ; neg {a} ; pow {a, k} ; par {a, br}.
  // Un nombre entre parenthèses, comme (−4), redevient un simple nombre : il est
  // réécrit entre parenthèses à l'affichage quand il le faut.
  function analyser(toks) {
    var i = 0, nombres = 0, prof = 0
    function voir() { return toks[i] }
    function prendre() { return toks[i++] }
    function estOp(x, l) { return x && x.k === 'op' && l.indexOf(x.s) >= 0 }
    function expr() {
      var a = terme()
      while (estOp(voir(), '+-')) {
        var o = prendre().s
        if (!voir()) throw err('Le calcul se termine par « ' + aff(o) + ' » : il manque un nombre.')
        a = { t: 'op', o: o, a: a, b: terme() }
      }
      return a
    }
    function terme() {
      var a = unaire()
      for (;;) {
        var x = voir()
        if (estOp(x, '*/')) {
          prendre()
          if (!voir()) throw err('Le calcul se termine par « ' + aff(x.s) + ' » : il manque un nombre.')
          a = { t: 'op', o: x.s, a: a, b: unaire() }
          continue
        }
        // multiplication sous-entendue devant une parenthèse : 2(3 − 5), (−2)(−4)
        if (x && x.k === 'ouv') { a = { t: 'op', o: '*', a: a, b: unaire() }; continue }
        return a
      }
    }
    function unaire() {
      var x = voir()
      if (estOp(x, '+-')) {
        prendre()
        if (!voir()) throw err('Le calcul se termine par « ' + aff(x.s) + ' » : il manque un nombre.')
        var a = unaire()
        if (x.s === '+') return a
        // −3 est un nombre, et −(5) s'écrit −5 ; seul −(−3) demande une étape (l'opposé de −3)
        if (a.t === 'n' && (a.lit || fSigne(a.v) >= 0)) return { t: 'n', v: fOpp(a.v), lit: a.lit }
        return { t: 'neg', a: a }
      }
      return puissance()
    }
    function puissance() {
      var a = primaire()
      if (estOp(voir(), '^')) {
        prendre()
        var y = voir(), par = false
        if (y && y.k === 'ouv') { prendre(); par = true; y = voir() }
        if (estOp(y, '-')) throw err('Exposant négatif : l’outil calcule les puissances d’exposant entier de 0 à 12.')
        if (!y || y.k !== 'n' || !/^\d+$/.test(y.s) || Number(y.s) > 12) throw err('Exposant : un nombre entier de 0 à 12.')
        prendre()
        if (par) {
          if (!voir() || voir().k !== 'fer') throw err('Il manque la parenthèse fermante de l’exposant.')
          prendre()
        }
        a = { t: 'pow', a: a, k: Number(y.s) }
        if (estOp(voir(), '^')) throw err('Puissance de puissance : ajoutez des parenthèses, par exemple (2³)².')
      }
      return a
    }
    function primaire() {
      var x = prendre()
      if (!x) throw err('Le calcul est incomplet : il manque un nombre à la fin.')
      if (x.k === 'n') {
        if (++nombres > MAX_NOMBRES) throw err('Calcul trop long : ' + MAX_NOMBRES + ' nombres au plus.')
        return { t: 'n', v: x.v, lit: true }
      }
      if (x.k === 'ouv') {
        var fin = x.s === '[' ? ']' : ')'
        if (voir() && voir().k === 'fer') throw err('Parenthèses vides : « ' + x.s + fin + ' ».')
        if (++prof > 10) throw err('Trop de parenthèses les unes dans les autres.')
        var a = expr()
        prof--
        var y = prendre()
        if (!y || y.k !== 'fer') throw err('Il manque ' + (x.s === '[' ? 'un crochet fermant « ] »' : 'une parenthèse fermante « ) »') + '.')
        if (y.s !== fin) throw err('« ' + x.s + ' » doit être fermé par « ' + fin + ' », pas par « ' + y.s + ' ».')
        if (a.t === 'n') return { t: 'n', v: a.v, lit: false }
        return { t: 'par', a: a, br: x.s }
      }
      if (x.k === 'fer') throw err('« ' + x.s + ' » ferme une parenthèse qui n’a pas été ouverte, ou il manque un nombre avant.')
      throw err('Un nombre manque avant « ' + aff(x.s) + ' ».')
    }
    var arbre = expr()
    if (i < toks.length) {
      var z = toks[i]
      if (z.k === 'fer') throw err('« ' + z.s + ' » en trop : cette parenthèse n’a pas été ouverte.')
      if (z.k === 'n') throw err('Il manque une opération avant « ' + z.s + ' ».')
      throw err('Calcul mal écrit près de « ' + aff(z.s) + ' ».')
    }
    return arbre
  }

  // ---------- Écriture d'une expression ----------
  function ecrire(n, debut, html) {
    if (n.t === 'n') {
      var t = nbDans(n.v, debut, html)
      return html && n.nv ? '<mark class="cr__nv">' + t + '</mark>' : t
    }
    // Un nombre négatif facteur d'un produit ou d'un quotient s'écrit entre parenthèses, même en tête : (−2) × (−4).
    if (n.t === 'op') return ecrire(n.a, debut && !(n.a.t === 'n' && (n.o === '*' || n.o === '/')), html) + ' ' + SYM[n.o] + ' ' + ecrire(n.b, false, html)
    if (n.t === 'par') return n.br + ecrire(n.a, true, html) + (n.br === '[' ? ']' : ')')
    if (n.t === 'pow') {
      var b = n.a.t === 'n' ? ((fSigne(n.a.v) < 0 || estFraction(n.a.v)) ? '(' + nbTxtOuHtml(n.a.v, html) + ')' : nbTxtOuHtml(n.a.v, html)) : ecrire(n.a, true, html)
      return b + (html ? '<sup>' + n.k + '</sup>' : expTxt(n.k))
    }
    // neg
    var c = MOINS + ecrire(n.a, false, html)
    return debut ? c : '(' + c + ')'
  }
  function nbTxtOuHtml(v, html) { return html ? nbHtml(v) : nbTxt(v) }
  function expTxt(k) { return String(k).split('').map(function (c) { return EXPOSANTS[Number(c)] }).join('') }

  // ---------- Une étape ----------
  // Zones : les parenthèses (ou crochets) les plus intérieures ; s'il n'y en a plus, tout le calcul.
  function parsInternes(n, acc) {
    if (n.t === 'n') return false
    var dedans
    if (n.t === 'op') {
      var g = parsInternes(n.a, acc)
      var d = parsInternes(n.b, acc)
      dedans = g || d
    } else dedans = parsInternes(n.a, acc)
    if (n.t === 'par') {
      if (!dedans) acc.push(n)
      return true
    }
    return dedans
  }
  // Opérations prêtes, de gauche à droite : niveau 1 puissances et opposés, 2 × ÷, 3 + −.
  function candidats(n, l) {
    if (n.t === 'n') return
    if (n.t === 'pow') {
      if (n.a.t === 'n') l.push({ niv: 1, n: n })
      else candidats(n.a, l)
      return
    }
    if (n.t === 'neg') {
      if (n.a.t === 'n' || (n.a.t === 'pow' && n.a.a.t === 'n')) l.push({ niv: 1, n: n })
      else candidats(n.a, l)
      return
    }
    if (n.t === 'op') {
      if (n.a.t === 'n' && n.b.t === 'n') { l.push({ niv: n.o === '*' || n.o === '/' ? 2 : 3, n: n }); return }
      candidats(n.a, l)
      candidats(n.b, l)
      return
    }
    candidats(n.a, l)
  }

  var MOTS = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze']
  function signeMot(s) { return s > 0 ? 'positif' : 'négatif' }

  // Calcule un nœud prêt ; renvoie [valeur, explication HTML, texte du calcul].
  function calculer(n) {
    var a, b, r, ta, tb, calc, note, sa, sb, dist
    if (n.t === 'op') {
      a = n.a.v; b = n.b.v; sa = fSigne(a); sb = fSigne(b)
      ta = nbDans(a, n.o === '+' || n.o === '-', true); tb = nbDans(b, false, true)
      var debut = ta + ' ' + SYM[n.o] + ' ' + tb
      if (n.o === '*') {
        r = fMul(a, b)
        dist = ' (' + nbHtml(fAbs(a)) + ' × ' + nbHtml(fAbs(b)) + ' = ' + nbHtml(fAbs(r)) + ')'
        if (sa === 0 || sb === 0) note = 'un facteur est nul, donc le produit est nul'
        else if (sa === sb) note = (sa < 0 ? 'deux facteurs négatifs, de même signe, donc le produit est positif' + dist : 'produit de deux nombres positifs')
        else note = 'deux facteurs de signes contraires, donc le produit est négatif' + dist
        calc = debut + ' = ' + nbHtml(r)
      } else if (n.o === '/') {
        if (sb === 0) throw err('Division par 0 impossible : « ' + texteBrut(debut) + ' » n’a pas de sens.')
        r = fDiv(a, b)
        dist = ' (' + nbHtml(fAbs(a)) + ' ÷ ' + nbHtml(fAbs(b)) + ' = ' + nbHtml(fAbs(r)) + ')'
        if (sa === 0) note = '0 divisé par un nombre non nul donne 0'
        else if (sa === sb) note = (sa < 0 ? 'deux nombres négatifs, de même signe, donc le quotient est positif' + dist : 'quotient de deux nombres positifs')
        else note = 'deux nombres de signes contraires, donc le quotient est négatif' + dist
        if (sa !== 0 && estFraction(r)) note += ' ; la division ne tombe pas juste, le quotient s’écrit en fraction'
        calc = debut + ' = ' + nbHtml(r)
      } else if (n.o === '+') {
        r = fAdd(a, b)
        if (sa === 0 || sb === 0) note = 'ajouter 0 ne change rien'
        else if (sa > 0 && sb > 0) note = 'somme de deux nombres positifs'
        else if (sa < 0 && sb < 0) note = 'deux nombres négatifs, donc on ajoute leurs distances à zéro (' + nbHtml(fAbs(a)) + ' + ' + nbHtml(fAbs(b)) + ' = ' + nbHtml(fAbs(r)) + ') et le résultat est négatif'
        else if (fSigne(r) === 0) note = 'deux nombres opposés, donc leur somme est nulle'
        else {
          var grand = fSub(fAbs(a), fAbs(b))[0] > 0n ? a : b, petit = grand === a ? b : a
          note = 'signes contraires, donc on soustrait les distances à zéro (' + nbHtml(fAbs(grand)) + ' − ' + nbHtml(fAbs(petit)) + ' = ' + nbHtml(fAbs(r)) +
            ') et le résultat prend le signe du nombre le plus éloigné de zéro, ' + nbHtml(grand) + ' ; il est donc ' + signeMot(fSigne(r))
        }
        calc = debut + ' = ' + nbHtml(r)
      } else {
        r = fSub(a, b)
        if (sb === 0) { note = 'soustraire 0 ne change rien'; calc = debut + ' = ' + nbHtml(r) }
        else if (sa >= 0 && sb > 0 && fSigne(r) >= 0) { note = 'différence de deux nombres positifs'; calc = debut + ' = ' + nbHtml(r) }
        else {
          var opp = fOpp(b)
          note = 'soustraire ' + nbHtml(b) + ', c’est ajouter son opposé, ' + nbHtml(opp)
          calc = debut + ' = ' + ta + ' + ' + nbDans(opp, false, true) + ' = ' + nbHtml(r)
        }
      }
    } else if (n.t === 'pow') {
      a = n.a.v
      if (fSigne(a) === 0 && n.k === 0) throw err('0⁰ n’a pas de valeur : l’exposant 0 ne s’applique qu’à un nombre non nul.')
      r = fPow(a, n.k)
      var base = (fSigne(a) < 0 || estFraction(a)) ? '(' + nbHtml(a) + ')' : nbHtml(a)
      calc = base + '<sup>' + n.k + '</sup>'
      if (n.k === 0) note = 'un nombre non nul à la puissance 0 vaut 1'
      else if (n.k === 1) note = 'un nombre à la puissance 1 est égal à lui-même'
      else {
        if (n.k <= 4) calc += ' = ' + Array(n.k + 1).join(base + ' × ').slice(0, -3)
        note = MOTS[n.k] + ' facteurs égaux à ' + nbHtml(a)
        if (fSigne(a) < 0) note += (n.k % 2 === 0 ? ' ; l’exposant est pair, donc le résultat est positif' : ' ; l’exposant est impair, donc le résultat est négatif')
      }
      calc += ' = ' + nbHtml(r)
    } else {
      // neg : opposé d'un nombre, ou −3² (la puissance porte seulement sur 3)
      if (n.a.t === 'pow') {
        var p = n.a
        if (fSigne(p.a.v) === 0 && p.k === 0) throw err('0⁰ n’a pas de valeur : l’exposant 0 ne s’applique qu’à un nombre non nul.')
        var pv = fPow(p.a.v, p.k)
        r = fOpp(pv)
        var bb = (fSigne(p.a.v) < 0 || estFraction(p.a.v)) ? '(' + nbHtml(p.a.v) + ')' : nbHtml(p.a.v)
        calc = MOINS + bb + '<sup>' + p.k + '</sup> = ' + MOINS + '(' + (p.k >= 2 && p.k <= 4 ? Array(p.k + 1).join(bb + ' × ').slice(0, -3) : bb + '<sup>' + p.k + '</sup>') + ') = ' + nbHtml(r)
        note = fSigne(p.a.v) >= 0
          ? 'la puissance porte seulement sur ' + nbHtml(p.a.v) + ', pas sur le signe ' + MOINS + ' ; on calcule ' + bb + '<sup>' + p.k + '</sup> = ' + nbHtml(pv) + ', puis on prend l’opposé'
          : 'on calcule d’abord ' + bb + '<sup>' + p.k + '</sup> = ' + nbHtml(pv) + ', puis on prend l’opposé'
      } else {
        a = n.a.v
        r = fOpp(a)
        calc = MOINS + nbDans(a, false, true) + ' = ' + nbHtml(r)
        note = 'l’opposé de ' + nbHtml(a) + ' est ' + nbHtml(r)
      }
    }
    if (tropGrand(r)) throw err('Nombres trop grands pour l’outil : essayez un calcul plus petit.')
    return [r, '<span class="cr__calc">' + calc + '</span> : ' + note + '.']
  }

  function copier(n, faits, ops) {
    if (faits.indexOf(n) >= 0) {
      var c = calculer(n)
      ops.push(c[1])
      return { t: 'n', v: c[0], nv: true }
    }
    if (n.t === 'n') return { t: 'n', v: n.v }
    if (n.t === 'op') return { t: 'op', o: n.o, a: copier(n.a, faits, ops), b: copier(n.b, faits, ops) }
    if (n.t === 'pow') return { t: 'pow', a: copier(n.a, faits, ops), k: n.k }
    if (n.t === 'neg') {
      // −(2 + 3) devient −5 dès que la parenthèse est calculée : pas d'étape « −5 = −5 »
      var sous = copier(n.a, faits, ops)
      if (sous.t === 'n' && fSigne(sous.v) >= 0) return { t: 'n', v: fOpp(sous.v), nv: sous.nv }
      return { t: 'neg', a: sous }
    }
    var dedans = copier(n.a, faits, ops)
    return dedans.t === 'n' ? dedans : { t: 'par', a: dedans, br: n.br }
  }

  var NOMS = { '*': 'la multiplication', '/': 'la division', '+': 'l’addition', '-': 'la soustraction' }
  function libelle(niv, noeuds) {
    if (niv === 1) {
      var opp = noeuds.every(function (x) { return x.t === 'neg' && x.a.t === 'n' })
      if (opp) return noeuds.length > 1 ? 'les opposés' : 'l’opposé'
      var aucunOpp = noeuds.every(function (x) { return !(x.t === 'neg' && x.a.t === 'n') })
      if (!aucunOpp) return 'les puissances et les opposés'
      return noeuds.length > 1 ? 'les puissances' : 'la puissance'
    }
    if (noeuds.length === 1) return NOMS[noeuds[0].o]
    return niv === 2 ? 'les multiplications et les divisions' : 'les additions et les soustractions'
  }
  function majuscule(s) { return s.charAt(0).toUpperCase() + s.slice(1) }

  // Opérations de ce niveau dans une zone (sans entrer dans les parenthèses).
  function operations(n, niv, l) {
    if (n.t === 'n' || n.t === 'par') return l
    if (n.t === 'op') {
      if ((n.o === '*' || n.o === '/' ? 2 : 3) === niv) l.push(n.o)
      operations(n.a, niv, l)
      return operations(n.b, niv, l)
    }
    if (niv === 1) l.push(n.t)
    return operations(n.a, niv, l)
  }
  var CHAINES = { '*': 'les multiplications', '/': 'les divisions', '+': 'les additions', '-': 'les soustractions' }
  function nbPar(n) {
    if (n.t === 'n') return 0
    if (n.t === 'op') return nbPar(n.a) + nbPar(n.b)
    return (n.t === 'par' ? 1 : 0) + nbPar(n.a)
  }

  function etape(arbre) {
    var zonesPar = []
    parsInternes(arbre, zonesPar)
    var zones = zonesPar.length ? zonesPar.map(function (p) { return p.a }) : [arbre]
    var faits = [], niveaux = [], restants = []
    zones.forEach(function (z) {
      var l = []
      candidats(z, l)
      var m = Math.min.apply(null, l.map(function (c) { return c.niv }))
      niveaux.push(m)
      operations(z, m, restants)
      l.forEach(function (c) { if (c.niv === m) faits.push(c.n) })
    })
    var ops = []
    var nouveau = copier(arbre, faits, ops)
    var niv = niveaux[0]
    var memeNiveau = niveaux.every(function (x) { return x === niv })
    // Une chaîne comme a × b ÷ c se calcule de gauche à droite, une opération par étape.
    var sortes = restants.filter(function (o, i) { return restants.indexOf(o) === i })
    var quoi = memeNiveau && niv > 1 && restants.length > faits.length
      ? (sortes.length === 1 ? CHAINES[sortes[0]] : niv === 2 ? 'les multiplications et les divisions' : 'les additions et les soustractions') + ', de gauche à droite'
      : libelle(niv, faits)
    var titre
    if (zonesPar.length) {
      var cr = zonesPar.filter(function (p) { return p.br === '[' }).length
      titre = (cr === 0 ? 'Dans les parenthèses' : cr === zonesPar.length ? 'Dans les crochets' : 'Dans les parenthèses et les crochets') +
        (nbPar(arbre) > zonesPar.length ? (cr === 0 ? ' les plus intérieures' : ' les plus intérieurs') : '') + (memeNiveau ? ' : ' + quoi : '')
    } else titre = majuscule(quoi)
    return { arbre: nouveau, ops: ops, titre: titre }
  }

  function texteBrut(h) {
    return String(h).replace(/<span class="cr__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, '$1/$2')
      .replace(/<sup>(\d+)<\/sup>/g, function (m, k) { return expTxt(k) })
      .replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
  }

  // ---------- Calcul complet ----------
  function construire(saisie) {
    var brut = String(saisie == null ? '' : saisie).trim()
    if (!brut) return { erreur: 'Tapez un calcul, par exemple −5 + 3 × (−4).', vide: true }
    if (brut.length > 300) return { erreur: 'Calcul trop long : 300 caractères au plus.' }
    var arbre
    try {
      arbre = analyser(lexemes(normaliser(brut)))
    } catch (x) {
      if (x instanceof Erreur) return { erreur: x.message }
      throw x
    }
    var depart = { html: ecrire(arbre, true, true), txt: ecrire(arbre, true, false) }
    var etapes = []
    try {
      while (arbre.t !== 'n') {
        if (etapes.length >= MAX_ETAPES) return { erreur: 'Calcul trop long pour l’outil : ' + MAX_ETAPES + ' étapes au plus.' }
        var et = etape(arbre)
        arbre = et.arbre
        etapes.push({ titre: et.titre, html: ecrire(arbre, true, true), txt: ecrire(arbre, true, false), ops: et.ops })
      }
    } catch (x) {
      if (x instanceof Erreur) return { erreur: x.message }
      throw x
    }
    var v = arbre.v
    return {
      depart: depart,
      etapes: etapes,
      valeur: v,
      approx: estFraction(v) ? approx(v) : null,
      verif: { valeur: v[0].toString() + '/' + v[1].toString(), lignes: [depart.txt].concat(etapes.map(function (x) { return x.txt })) }
    }
  }
  function approx(v) {
    var x = Math.round(fNum(v) * 1000) / 1000
    var s = Math.abs(x).toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: 3 }).replace(/\s/g, FINE)
    return (x < 0 ? MOINS : '') + s
  }

  // ---------- Rendu ----------
  function resultatHtml(r) {
    if (r.erreur) return '<p class="sr__erreur">' + e(r.erreur) + '</p>'
    var o = []
    var fin = nbHtml(r.valeur)
    o.push('<p class="sr__formule cr__formule">' + r.depart.html + (r.etapes.length ? ' = ' + fin : '') + '</p>')
    if (!r.etapes.length) {
      o.push('<p class="sr__nature">Il n’y a aucune opération à effectuer : c’est le nombre ' + fin + '.</p>')
      return o.join('')
    }
    o.push('<p class="sr__nature cr__ordre">Ordre des calculs : parenthèses et crochets, puis puissances, puis × et ÷, puis + et −, de gauche à droite.</p>')
    o.push('<ol class="cr__etapes">')
    r.etapes.forEach(function (x, k) {
      o.push('<li><p class="cr__titre"><span class="cr__num">Étape ' + (k + 1) + '</span> ' + x.titre + '</p>' +
        '<p class="cr__ligne">= ' + x.html + '</p>' +
        '<ul class="cr__ops">' + x.ops.map(function (y) { return '<li>' + y + '</li>' }).join('') + '</ul></li>')
    })
    o.push('</ol>')
    o.push('<p class="cr__fin">Résultat : <strong>' + fin + '</strong>' + (r.approx ? ' <span class="cr__approx">(environ ' + r.approx + ')</span>' : '') + '</p>')
    return o.join('')
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    if (!r.etapes.length) return 'Aucune opération : ' + r.depart.txt + '.'
    return r.verif.lignes.join(' = ') + '.' + (r.approx ? ' Environ ' + r.approx + '.' : '')
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, texteBrut: texteBrut }
  if (typeof window !== 'undefined') window.OTRelatifs = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="calcul-relatifs"]')
  if (!s) return
  var champ = s.querySelector('[data-cr-champ]')
  var zone = s.querySelector('[data-cr-resultat]'), annonce = s.querySelector('[data-cr-annonce]')
  var minuterie = null
  function maj() {
    var r = construire(champ.value)
    champ.classList.toggle('is-faux', !!r.erreur && !r.vide)
    zone.innerHTML = resultatHtml(r)
    s.classList.toggle('is-vide', !!r.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 700)
  }
  function relacher() {
    ;[].forEach.call(s.querySelectorAll('[data-cr-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
  }
  s.addEventListener('click', function (ev) {
    var bouton = ev.target.closest('[data-cr-exemple]')
    if (bouton) {
      champ.value = EXEMPLES[Number(bouton.getAttribute('data-cr-exemple'))][1]
      ;[].forEach.call(s.querySelectorAll('[data-cr-exemple]'), function (y) { y.setAttribute('aria-pressed', y === bouton ? 'true' : 'false') })
      maj()
      return
    }
    var touche = ev.target.closest('[data-cr-touche]')
    if (!touche) return
    // Touches pour le téléphone : insère le signe à la place du curseur.
    var t = touche.getAttribute('data-cr-touche')
    if (t === 'effacer') champ.value = ''
    else {
      var d = champ.selectionStart == null ? champ.value.length : champ.selectionStart
      var f = champ.selectionEnd == null ? d : champ.selectionEnd
      champ.value = champ.value.slice(0, d) + t + champ.value.slice(f)
      champ.setSelectionRange(d + t.length, d + t.length)
    }
    champ.focus()
    relacher()
    maj()
  })
  champ.addEventListener('input', function () { relacher(); maj() })
  maj()
})()
