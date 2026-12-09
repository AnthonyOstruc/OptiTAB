/* Calcul pas à pas avec des fractions (4e).
 * On tape un calcul (2/3 + 5/4, −4/9 × 15/8, (1 − 2/7) ÷ 5/14, (2/3)²…) :
 * « / » entre deux nombres entiers est une barre de fraction, « ÷ » ou « : »
 * une division. L'outil effectue le calcul en respectant les priorités
 * (parenthèses les plus intérieures, puis puissances, puis multiplications et
 * divisions de gauche à droite, puis additions et soustractions de gauche à
 * droite), une étape par ligne, et explique chaque opération : même
 * dénominateur (le plus petit multiple commun), produit des numérateurs et des
 * dénominateurs, division = multiplication par l'inverse, règle des signes,
 * simplification. Les fractions tapées gardent leur écriture (6/8 reste 6/8
 * jusqu'au calcul) ; chaque résultat est simplifié. Calculs EXACTS (BigInt).
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/calcul-fractions.mjs l'exécute (sans
 *    document) pour écrire le résultat du premier exemple dans le HTML lisible
 *    sans JavaScript.
 * window.OTFractions expose le calcul ; contenu/exercices-corriges/fractions-4e/
 * verifier.py le compare à un calcul exact indépendant. */
(function () {
  'use strict'
  var MOINS = '−'
  var FINE = ' '                    // espace fine insécable (milliers)
  var MAX_NOMBRES = 30
  var MAX_ETAPES = 40
  var MAX_CHIFFRES = 9
  var LIMITE = BigInt('1000000000000000')  // 10^15 : au-delà, l'outil refuse
  var SYM = { '+': '+', '-': MOINS, '*': '×', '/': '÷' }

  // Exemples proposés : [libellé, calcul]. Aucun n'est un calcul de la page ni n'en donne une réponse.
  var EXEMPLES = [
    ['Dénominateurs différents', '3/4 + 1/6'],
    ['Résultat négatif', '2/5 − 7/10'],
    ['Produit et simplification', '−4/9 × 15/8'],
    ['Diviser par une fraction', '7/8 ÷ 21/4'],
    ['Priorités', '1/3 + 2/3 × 9/8'],
    ['Parenthèses et entier', '(1 − 2/7) ÷ 5/14']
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
  function ppcm(a, b) { return a / pgcd(a, b) * b }
  function fr(n, d) {
    if (d === undefined) d = 1n
    if (d < 0n) { n = -n; d = -d }
    var g = pgcd(n, d)
    return g > 1n ? [n / g, d / g] : [n, d]
  }
  function fMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]) }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function fOpp(a) { return [-a[0], a[1]] }
  function fAbs(a) { return a[0] < 0n ? [-a[0], a[1]] : a }
  function absB(x) { return x < 0n ? -x : x }
  function tropGrand(a) { return absB(a[0]) > LIMITE || a[1] > LIMITE }

  // ---------- Écriture des nombres ----------
  function milliers(s) { return s.length > 4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, FINE) : s }
  function ent(x) { return milliers(absB(x).toString()) }
  // Écriture décimale exacte d'un nombre décimal (sinon null) : 0,75 ; 1,5.
  function decimal(a) {
    var n = absB(a[0]), d = a[1], d2 = d
    while (d2 % 2n === 0n) d2 /= 2n
    while (d2 % 5n === 0n) d2 /= 5n
    if (d2 !== 1n) return null
    var k = 0, p = 1n
    while (p % d !== 0n) { p *= 10n; k++ }
    var s = (n * (p / d)).toString()
    if (k === 0) return milliers(s)
    while (s.length <= k) s = '0' + s
    return (a[0] < 0n ? MOINS : '') + milliers(s.slice(0, s.length - k)) + ',' + s.slice(s.length - k).replace(/0+$/, '')
  }
  // Fraction écrite en hauteur ; num et den sont du texte HTML (un nombre ou une expression).
  function fracH(num, den) { return '<span class="cr__frac"><span>' + num + '</span><span>' + den + '</span></span>' }
  // Nombre tel qu'il est écrit [n, d] (non simplifié) : entier si d = 1, sinon fraction ; signe devant.
  function nbH(a) {
    var s = a[0] < 0n ? MOINS : ''
    return s + (a[1] === 1n ? ent(a[0]) : fracH(ent(a[0]), ent(a[1])))
  }
  function nbT(a) {
    var s = a[0] < 0n ? MOINS : ''
    return s + ent(a[0]) + (a[1] === 1n ? '' : '/' + ent(a[1]))
  }
  // Un nombre négatif s'écrit entre parenthèses s'il n'est pas en tête du calcul.
  function nbDans(a, debut, html) {
    var t = html ? nbH(a) : nbT(a)
    return a[0] < 0n && !debut ? '(' + t + ')' : t
  }
  function facteur(x) { return x < 0n ? '(' + MOINS + ent(x) + ')' : ent(x) }

  // ---------- Lecture ----------
  var EXPOSANTS = '⁰¹²³⁴⁵⁶⁷⁸⁹'
  function normaliser(s) {
    return String(s)
      .replace(/[−‒–—﹣－]/g, '-')
      .replace(/[×xX*·•⋅∙✕]/g, '*')
      .replace(/[÷:]/g, '÷')
      .replace(/[\s   ]/g, '')
      .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, function (m) {
        return '^' + m.split('').map(function (c) { return EXPOSANTS.indexOf(c) }).join('')
      })
  }
  function Erreur(message) { this.message = message }
  function err(m) { return new Erreur(m) }
  function aff(c) { return c === '/' ? '/' : SYM[c] || c }

  function lexemes(s) {
    var t = [], i = 0, m
    while (i < s.length) {
      var c = s[i]
      m = /^\d+/.exec(s.slice(i))
      if (m) {
        if (/^[.,]\d/.test(s.slice(i + m[0].length))) throw err('L’outil calcule avec des fractions : écrivez un nombre décimal en fraction, par exemple 0,5 = 1/2 ou 2,5 = 5/2.')
        if (m[0].length > MAX_CHIFFRES) throw err('Nombre trop long : ' + MAX_CHIFFRES + ' chiffres au plus.')
        t.push({ k: 'n', s: m[0], v: BigInt(m[0]) })
        i += m[0].length
        continue
      }
      if (c === '÷') { t.push({ k: 'op', s: 'div' }); i++; continue }
      if ('+-*/^'.indexOf(c) >= 0) { t.push({ k: 'op', s: c }); i++; continue }
      if (c === '(' || c === '[') { t.push({ k: 'ouv', s: c }); i++; continue }
      if (c === ')' || c === ']') { t.push({ k: 'fer', s: c }); i++; continue }
      if (c === '.' || c === ',') throw err('Virgule mal placée : l’outil calcule avec des fractions, comme 3/4 ou 5/2.')
      throw err('Caractère non reconnu : « ' + c + ' ». Utilisez des nombres entiers, / pour une fraction, + − × ÷ et des parenthèses.')
    }
    return t
  }

  // Arbre : n {v (valeur simplifiée), b (écriture [n, d] telle quelle)} ; op {o, a, b} ; neg {a} ; pow {a, k} ; par {a, br}.
  function analyser(toks) {
    var i = 0, nombres = 0, prof = 0
    function voir(k) { return toks[i + (k || 0)] }
    function prendre() { return toks[i++] }
    function estOp(x, l) { return x && x.k === 'op' && l.indexOf(x.s) >= 0 }
    function finManque(o) { if (!voir()) throw err('Le calcul se termine par « ' + aff(o) + ' » : il manque un nombre.') }
    function expr() {
      var a = terme()
      while (estOp(voir(), '+-')) {
        var o = prendre().s
        finManque(o)
        a = { t: 'op', o: o, a: a, b: terme() }
      }
      return a
    }
    function terme() {
      var a = unaire()
      for (;;) {
        var x = voir()
        if (x && x.k === 'op' && (x.s === '*' || x.s === 'div' || x.s === '/')) {
          prendre()
          finManque(x.s === 'div' ? '/' : x.s)
          a = { t: 'op', o: x.s === '*' ? '*' : '/', a: a, b: unaire() }
          continue
        }
        // multiplication sous-entendue devant une parenthèse : 2(1/3 + 1)
        if (x && x.k === 'ouv') { a = { t: 'op', o: '*', a: a, b: unaire() }; continue }
        return a
      }
    }
    function unaire() {
      var x = voir()
      if (estOp(x, '+-')) {
        prendre()
        finManque(x.s)
        var a = unaire()
        if (x.s === '+') return a
        // −3/4 est un nombre ; seul −(−3/4) ou −(2/3)² demande une étape
        if (a.t === 'n' && (a.lit || fSigne(a.v) >= 0)) return { t: 'n', v: fOpp(a.v), b: [-a.b[0], a.b[1]], lit: a.lit }
        return { t: 'neg', a: a }
      }
      return puissance()
    }
    function puissance() {
      var a = primaire()
      if (estOp(voir(), '^')) {
        if (a.t === 'n' && a.lit && a.b[1] !== 1n) throw err('Puissance d’une fraction : écrivez-la entre parenthèses, par exemple (2/3)².')
        prendre()
        var y = voir(), par = false
        if (y && y.k === 'ouv') { prendre(); par = true; y = voir() }
        if (estOp(y, '-')) throw err('Exposant négatif : l’outil calcule les puissances d’exposant entier de 0 à 6.')
        if (!y || y.k !== 'n' || Number(y.s) > 6) throw err('Exposant : un nombre entier de 0 à 6.')
        prendre()
        if (par) {
          if (!voir() || voir().k !== 'fer') throw err('Il manque la parenthèse fermante de l’exposant.')
          prendre()
        }
        a = { t: 'pow', a: a, k: Number(y.s) }
        if (estOp(voir(), '^')) throw err('Puissance de puissance : ajoutez des parenthèses.')
      }
      return a
    }
    function primaire() {
      var x = prendre()
      if (!x) throw err('Le calcul est incomplet : il manque un nombre à la fin.')
      if (x.k === 'n') {
        if (++nombres > MAX_NOMBRES) throw err('Calcul trop long : ' + MAX_NOMBRES + ' nombres au plus.')
        // 3/4 : barre de fraction entre deux entiers
        if (estOp(voir(), '/') && voir(1) && voir(1).k === 'n') {
          prendre()
          var d = prendre().v
          if (d === 0n) throw err('Dénominateur nul : « ' + x.s + '/0 » n’a pas de sens, on ne divise jamais par 0.')
          return { t: 'n', v: fr(x.v, d), b: [x.v, d], lit: true }
        }
        return { t: 'n', v: [x.v, 1n], b: [x.v, 1n], lit: true }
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
        if (a.t === 'n') return { t: 'n', v: a.v, b: a.b, lit: false }
        return { t: 'par', a: a, br: x.s }
      }
      if (x.k === 'fer') throw err('« ' + x.s + ' » ferme une parenthèse qui n’a pas été ouverte, ou il manque un nombre avant.')
      throw err('Un nombre manque avant « ' + aff(x.s === 'div' ? '/' : x.s) + ' ».')
    }
    var arbre = expr()
    if (i < toks.length) {
      var z = toks[i]
      if (z.k === 'fer') throw err('« ' + z.s + ' » en trop : cette parenthèse n’a pas été ouverte.')
      if (z.k === 'n') throw err('Il manque une opération avant « ' + z.s + ' ».')
      throw err('Calcul mal écrit près de « ' + aff(z.s === 'div' ? '/' : z.s) + ' ».')
    }
    return arbre
  }

  // ---------- Écriture d'une expression ----------
  function ecrire(n, debut, html) {
    if (n.t === 'n') {
      var t = nbDans(n.b, debut, html)
      return html && n.nv ? '<mark class="cr__nv">' + t + '</mark>' : t
    }
    if (n.t === 'op') return ecrire(n.a, debut, html) + ' ' + SYM[n.o] + ' ' + ecrire(n.b, false, html)
    if (n.t === 'par') return n.br + ecrire(n.a, true, html) + (n.br === '[' ? ']' : ')')
    if (n.t === 'pow') {
      var b = n.a.t === 'n' ? (n.a.b[0] < 0n || n.a.b[1] !== 1n ? '(' + (html ? nbH(n.a.b) : nbT(n.a.b)) + ')' : (html ? nbH(n.a.b) : nbT(n.a.b))) : ecrire(n.a, true, html)
      return b + (html ? '<sup>' + n.k + '</sup>' : expTxt(n.k))
    }
    var c = MOINS + ecrire(n.a, false, html)
    return debut ? c : '(' + c + ')'
  }
  function expTxt(k) { return String(k).split('').map(function (c) { return EXPOSANTS[Number(c)] }).join('') }

  // ---------- Une étape ----------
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

  // Fin d'un calcul : « = 18/12 = 3/2 » et la note de simplification.
  function finSimplifiee(num, den) {
    var r = fr(num, den), g = pgcd(num, den)
    var brut = nbH([num, den])
    if (num === 0n) return { r: [0n, 1n], calc: den === 1n ? '' : ' = ' + brut + ' = 0', note: den === 1n ? '' : ' ; le numérateur est nul, donc la fraction vaut 0' }
    if (g === 1n) return { r: r, calc: ' = ' + brut, note: den === 1n ? '' : ' ; la fraction ' + nbH([num, den]) + ' est irréductible' }
    return {
      r: r,
      calc: ' = ' + brut + ' = ' + nbH(r),
      note: ' ; on simplifie par ' + ent(g) + ' : ' + ent(num) + ' = ' + ent(r[0]) + ' × ' + ent(g) + ' et ' + ent(den) + ' = ' + ent(r[1]) + ' × ' + ent(g)
    }
  }
  function signeProduit(sa, sb, mot) {
    if (sa === 0 || sb === 0) return ''
    if (sa < 0 && sb < 0) return ' ; deux nombres négatifs, donc ' + mot + ' est positif'
    if (sa < 0 || sb < 0) return ' ; un seul des deux nombres est négatif, donc ' + mot + ' est négatif'
    return ''
  }
  // Produit de deux écritures A × B : « (a × b)/(c × d) », signe devant.
  function produit(A, B) {
    var num = A[0] * B[0], den = A[1] * B[1]
    var s = num < 0n ? MOINS : ''
    var hautTxt = A[1] === 1n && B[1] === 1n ? null : ent(A[0]) + ' × ' + ent(B[0])
    var basTxt = A[1] === 1n ? ent(B[1]) : B[1] === 1n ? ent(A[1]) : ent(A[1]) + ' × ' + ent(B[1])
    var expr = s + fracH(hautTxt, basTxt)
    var f = finSimplifiee(num, den)
    return { r: f.r, calc: ' = ' + expr + f.calc, simpl: f.note }
  }

  // Calcule un nœud prêt ; renvoie [valeur, explication HTML].
  function calculer(n) {
    var r, calc, note
    if (n.t === 'op') {
      var A = n.a.b, B = n.b.b, sa = fSigne(n.a.v), sb = fSigne(n.b.v)
      var debut = nbDans(A, true, true) + ' ' + SYM[n.o] + ' ' + nbDans(B, false, true)
      if (n.o === '+' || n.o === '-') {
        var plus = n.o === '+'
        if (A[1] === 1n && B[1] === 1n) {
          var x = plus ? A[0] + B[0] : A[0] - B[0]
          r = [x, 1n]
          calc = debut + ' = ' + nbH(r)
          note = plus ? 'somme de deux nombres entiers' : 'différence de deux nombres entiers'
          if (!plus && B[0] < 0n) { calc = debut + ' = ' + nbDans(A, true, true) + ' + ' + ent(B[0]) + ' = ' + nbH(r); note = 'soustraire ' + nbH(B) + ', c’est ajouter son opposé, ' + ent(B[0]) }
        } else {
          var m = ppcm(A[1], B[1]), ka = m / A[1], kb = m / B[1]
          var na = A[0] * ka, nb = B[0] * kb, num = plus ? na + nb : na - nb
          var sym = plus ? ' + ' : ' ' + MOINS + ' '
          calc = debut
          if (ka !== 1n || kb !== 1n) calc += ' = ' + nbDans([na, m], true, true) + sym + nbDans([nb, m], false, true)
          calc += ' = ' + fracH((na < 0n ? MOINS : '') + ent(na) + sym + facteur(nb), ent(m))
          var f = finSimplifiee(num, m)
          r = f.r
          calc += f.calc
          var verbe = plus ? 'additionne' : 'soustrait'
          if (A[1] === B[1]) note = 'même dénominateur ' + ent(m) + ' : on ' + verbe + ' les numérateurs et on garde le dénominateur'
          else {
            var ecr = []
            if (ka !== 1n) ecr.push(A[1] === 1n ? nbH(A) + ' = ' + nbH([na, m]) : 'de ' + nbH(fAbs(A)) + ' par ' + ent(ka))
            if (kb !== 1n) ecr.push(B[1] === 1n ? nbH(B) + ' = ' + nbH([nb, m]) : 'de ' + nbH(fAbs(B)) + ' par ' + ent(kb))
            note = A[1] === 1n || B[1] === 1n
              ? 'on écrit le nombre entier en fraction de dénominateur ' + ent(m) + ' (' + ecr.join(', ') + '), puis on ' + verbe + ' les numérateurs'
              : 'dénominateurs différents : on écrit les deux fractions avec le même dénominateur ' + ent(m) +
                (m !== A[1] * B[1] ? ', le plus petit multiple commun de ' + ent(A[1]) + ' et ' + ent(B[1]) : ', le produit des deux dénominateurs') +
                ' (on multiplie le numérateur et le dénominateur ' + ecr.join(', ') + '), puis on ' + verbe + ' les numérateurs'
          }
          note += f.note
        }
      } else if (n.o === '*') {
        if (A[1] === 1n && B[1] === 1n) {
          r = [A[0] * B[0], 1n]
          calc = debut + ' = ' + nbH(r)
          note = 'produit de deux nombres entiers' + signeProduit(sa, sb, 'le produit')
        } else {
          var p = produit(A, B)
          r = p.r
          calc = debut + p.calc
          note = 'on multiplie les numérateurs entre eux et les dénominateurs entre eux' + signeProduit(sa, sb, 'le produit') + p.simpl
        }
      } else {
        if (sb === 0) throw err('Division par 0 impossible : 0 n’a pas d’inverse.')
        if (A[1] === 1n && B[1] === 1n) {
          var nn = B[0] < 0n ? -A[0] : A[0], dd = absB(B[0])
          if (nn % dd === 0n) {
            r = [nn / dd, 1n]
            calc = debut + ' = ' + nbH(r)
            note = 'la division tombe juste' + signeProduit(sa, sb, 'le quotient')
          } else {
            var f2 = finSimplifiee(nn, dd)
            r = f2.r
            calc = debut + f2.calc
            note = 'la division ne tombe pas juste : le quotient s’écrit en fraction' + signeProduit(sa, sb, 'le quotient') + f2.note
          }
        } else {
          var inv = B[0] < 0n ? [-B[1], -B[0]] : [B[1], B[0]]
          var q = produit(A, inv)
          r = q.r
          calc = debut + ' = ' + nbDans(A, true, true) + ' × ' + nbDans(inv, false, true) + q.calc
          note = 'diviser par ' + nbH(B) + ', c’est multiplier par son inverse ' + nbH(inv) + ' ; on multiplie les numérateurs entre eux et les dénominateurs entre eux' + signeProduit(sa, sb, 'le quotient') + q.simpl
        }
      }
    } else if (n.t === 'pow') {
      var X = n.a.b
      if (X[0] === 0n && n.k === 0) throw err('0⁰ n’a pas de valeur : l’exposant 0 ne s’applique qu’à un nombre non nul.')
      var base = X[0] < 0n || X[1] !== 1n ? '(' + nbH(X) + ')' : nbH(X)
      var pn = X[0] ** BigInt(n.k), pd = X[1] ** BigInt(n.k)
      calc = base + '<sup>' + n.k + '</sup>'
      if (n.k === 0) { r = [1n, 1n]; calc += ' = 1'; note = 'un nombre non nul à la puissance 0 vaut 1' }
      else if (n.k === 1) { r = fr(X[0], X[1]); calc += ' = ' + nbH(X); note = 'un nombre à la puissance 1 est égal à lui-même' }
      else {
        if (n.k <= 4) calc += ' = ' + Array(n.k + 1).join(base + ' × ').slice(0, -3)
        var fp = finSimplifiee(pn, pd)
        r = fp.r
        calc += fp.calc
        note = (X[1] !== 1n ? 'on élève le numérateur et le dénominateur à la puissance ' + n.k : n.k + ' facteurs égaux à ' + nbH(X)) +
          (X[0] < 0n ? (n.k % 2 === 0 ? ' ; l’exposant est pair, donc le résultat est positif' : ' ; l’exposant est impair, donc le résultat est négatif') : '') + fp.note
      }
    } else {
      // neg : opposé d'un nombre, ou −(2/3)²
      if (n.a.t === 'pow') {
        var P = n.a, Y = P.a.b
        if (Y[0] === 0n && P.k === 0) throw err('0⁰ n’a pas de valeur : l’exposant 0 ne s’applique qu’à un nombre non nul.')
        var py = fr(Y[0] ** BigInt(P.k), Y[1] ** BigInt(P.k))
        r = fOpp(py)
        var bb = Y[0] < 0n || Y[1] !== 1n ? '(' + nbH(Y) + ')' : nbH(Y)
        calc = MOINS + bb + '<sup>' + P.k + '</sup> = ' + (fSigne(py) < 0 ? MOINS + nbDans(py, false, true) + ' = ' : '') + nbH(r)
        note = 'on calcule d’abord ' + bb + '<sup>' + P.k + '</sup> = ' + nbH(py) + ', puis on prend l’opposé'
      } else {
        r = fOpp(n.a.v)
        calc = MOINS + nbDans(n.a.b, false, true) + ' = ' + nbH(r)
        note = 'l’opposé de ' + nbH(n.a.b) + ' est ' + nbH(r)
      }
    }
    if (tropGrand(r)) throw err('Nombres trop grands pour l’outil : essayez un calcul plus petit.')
    return [r, '<span class="cr__calc">' + calc + '</span> : ' + note + '.']
  }

  function copier(n, faits, ops) {
    if (faits.indexOf(n) >= 0) {
      var c = calculer(n)
      ops.push(c[1])
      return { t: 'n', v: c[0], b: c[0], nv: true }
    }
    if (n.t === 'n') return { t: 'n', v: n.v, b: n.b }
    if (n.t === 'op') return { t: 'op', o: n.o, a: copier(n.a, faits, ops), b: copier(n.b, faits, ops) }
    if (n.t === 'pow') return { t: 'pow', a: copier(n.a, faits, ops), k: n.k }
    if (n.t === 'neg') {
      var sous = copier(n.a, faits, ops)
      if (sous.t === 'n' && fSigne(sous.v) >= 0) return { t: 'n', v: fOpp(sous.v), b: [-sous.b[0], sous.b[1]], nv: sous.nv }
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

  // Texte brut : une fraction en hauteur devient a/b, ou (a + b)/c si un terme est une expression.
  function texteBrut(h) {
    return String(h).replace(/<span class="cr__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, function (m, a, b) {
      var p = function (x) { return /^[\d  ]+$/.test(x) ? x : '(' + x + ')' }
      return p(a) + '/' + p(b)
    })
      .replace(/<sup>(\d+)<\/sup>/g, function (m, k) { return expTxt(k) })
      .replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
  }

  // ---------- Calcul complet ----------
  function construire(saisie) {
    var brut = String(saisie == null ? '' : saisie).trim()
    if (!brut) return { erreur: 'Tapez un calcul, par exemple 2/3 + 5/4.', vide: true }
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
    // Une fraction tapée seule, comme 6/8 : on la simplifie.
    var B = arbre.b, v = arbre.v
    if (B[0] !== v[0] || B[1] !== v[1]) {
      var g = ent(pgcd(B[0], B[1]))
      var calc = nbH(B) + ' = ' + (B[0] < 0n ? MOINS : '') + fracH(ent(v[0]) + ' × ' + g, ent(v[1]) + ' × ' + g) + ' = ' + nbH(v)
      var fin = { t: 'n', v: v, b: v, nv: true }
      etapes.push({ titre: 'On simplifie la fraction', html: ecrire(fin, true, true), txt: ecrire(fin, true, false),
        ops: ['<span class="cr__calc">' + calc + '</span> : on divise le numérateur et le dénominateur par ' + g + ', leur plus grand diviseur commun.'] })
    }
    return {
      depart: depart,
      etapes: etapes,
      valeur: v,
      decimal: v[1] !== 1n ? decimal(v) : null,
      approx: v[1] !== 1n && decimal(v) === null ? approx(v) : null,
      verif: { valeur: v[0].toString() + '/' + v[1].toString(), lignes: [depart.txt].concat(etapes.map(function (x) { return x.txt })) }
    }
  }
  // Valeur approchée au millième, calculée en entiers (arrondi au plus proche).
  function approx(v) {
    var n = absB(v[0]), d = v[1]
    var m = (2n * n * 1000n + d) / (2n * d)
    var ip = (m / 1000n).toString(), dp = (m % 1000n).toString()
    while (dp.length < 3) dp = '0' + dp
    dp = dp.replace(/0+$/, '')
    return (v[0] < 0n && m !== 0n ? MOINS : '') + milliers(ip) + (dp ? ',' + dp : '')
  }

  // ---------- Rendu ----------
  function resultatHtml(r) {
    if (r.erreur) return '<p class="sr__erreur">' + e(r.erreur) + '</p>'
    var o = []
    var fin = nbH(r.valeur)
    o.push('<p class="sr__formule cr__formule">' + r.depart.html + (r.etapes.length ? ' = ' + fin : '') + '</p>')
    if (!r.etapes.length) {
      o.push('<p class="sr__nature">Il n’y a aucune opération à effectuer : c’est le nombre ' + fin + (r.valeur[1] !== 1n ? ', une fraction irréductible' : '') + '.</p>')
      return o.join('')
    }
    o.push('<p class="sr__nature cr__ordre">Ordre des calculs : parenthèses, puis puissances, puis × et ÷, puis + et −, de gauche à droite. Chaque résultat est simplifié.</p>')
    o.push('<ol class="cr__etapes">')
    r.etapes.forEach(function (x, k) {
      o.push('<li><p class="cr__titre"><span class="cr__num">Étape ' + (k + 1) + '</span> ' + x.titre + '</p>' +
        '<p class="cr__ligne">= ' + x.html + '</p>' +
        '<ul class="cr__ops">' + x.ops.map(function (y) { return '<li>' + y + '</li>' }).join('') + '</ul></li>')
    })
    o.push('</ol>')
    var apres = r.decimal ? ' <span class="cr__approx">(soit ' + r.decimal + ')</span>' : r.approx ? ' <span class="cr__approx">(environ ' + r.approx + ')</span>' : ''
    o.push('<p class="cr__fin">Résultat : <strong>' + fin + '</strong>' + apres + '</p>')
    return o.join('')
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    if (!r.etapes.length) return 'Aucune opération : ' + r.depart.txt + '.'
    return r.verif.lignes.join(' = ') + '.' + (r.decimal ? ' Soit ' + r.decimal + '.' : r.approx ? ' Environ ' + r.approx + '.' : '')
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, texteBrut: texteBrut }
  if (typeof window !== 'undefined') window.OTFractions = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="calcul-fractions"]')
  if (!s) return
  var champ = s.querySelector('[data-cf-champ]')
  var zone = s.querySelector('[data-cf-resultat]'), annonce = s.querySelector('[data-cf-annonce]')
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
    ;[].forEach.call(s.querySelectorAll('[data-cf-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
  }
  s.addEventListener('click', function (ev) {
    var bouton = ev.target.closest('[data-cf-exemple]')
    if (bouton) {
      champ.value = EXEMPLES[Number(bouton.getAttribute('data-cf-exemple'))][1]
      ;[].forEach.call(s.querySelectorAll('[data-cf-exemple]'), function (y) { y.setAttribute('aria-pressed', y === bouton ? 'true' : 'false') })
      maj()
      return
    }
    var touche = ev.target.closest('[data-cf-touche]')
    if (!touche) return
    var t = touche.getAttribute('data-cf-touche')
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
