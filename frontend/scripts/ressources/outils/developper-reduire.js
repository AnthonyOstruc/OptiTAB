/* Outil « Développer, réduire et vérifier une expression » (collège, lycée).
 * Calcul EXACT : coefficients en fractions de BigInt, aucune erreur d'arrondi.
 * Saisie : 2(x + 4) − 5(x − 1), (2x − 1)(x + 4), (3x − 2)², x² − 49…
 *
 * L'outil écrit le développement comme au tableau, ligne par ligne :
 * produits (distributivité, double distributivité, identités remarquables),
 * parenthèses précédées d'un signe moins, puis réduction. Il vérifie aussi une
 * réponse : forme développée et réduite, ou forme factorisée (redéveloppée).
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/developper.mjs l'exécute (sans document)
 *    pour écrire le résultat du premier exemple dans le HTML lisible sans JavaScript.
 * window.OTDevelopper expose le calcul ; contenu/exercices-corriges/calcul-litteral-3e/
 * verifier.py le compare à sympy sur des milliers d'expressions.
 *
 * Niveau « 4e » (attribut data-dr-niveau="4e", ou 3e argument de construire) :
 * les identités remarquables, vues en 3e, ne sont pas utilisées ; un carré
 * (a + b)² se développe comme (a + b)(a + b), par double distributivité. */
(function () {
  'use strict'
  var MOINS = '−'
  var MAX_DEGRE = 12
  var MAX_CARACTERES = 300

  // Exemples proposés : [libellé, expression, réponse].
  var EXEMPLES = [
    ['Double distributivité', '(2x − 1)(x + 4)', ''],
    ['Simple distributivité', '2(x + 4) − 5(x − 1)', ''],
    ['Signe moins devant un produit', '(x + 2)(x − 6) − (x − 3)(x + 1)', ''],
    ['Identité remarquable', '(3x − 2)²', ''],
    ['Vérifier une factorisation', 'x² − 49', '(x − 7)(x + 7)'],
    ['Repérer une erreur', '(x + 5)²', 'x² + 25']
  ]
  var EXEMPLES_4E = [
    ['Double distributivité', '(x + 5)(x − 3)', ''],
    ['Simple distributivité', '4(2x − 3) − 3(x − 5)', ''],
    ['Signe moins devant une parenthèse', '9 − (4x − 7)', ''],
    ['Développer un carré', '(2x + 3)²', ''],
    ['Vérifier une factorisation', '18x² − 12x', '6x(3x − 2)'],
    ['Repérer une erreur', '(x + 4)²', 'x² + 16']
  ]
  function exemples(niveau) { return niveau === '4e' ? EXEMPLES_4E : EXEMPLES }
  // Vrai pendant un calcul de niveau 4e (réglé par construire, synchrone).
  var sansIdentites = false

  // ---------- Fractions de BigInt [numérateur, dénominateur > 0] ----------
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
  function fMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]) }
  function fDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]) }
  function fNeg(a) { return [-a[0], a[1]] }
  function fAbs(a) { return a[0] < 0n ? [-a[0], a[1]] : a }
  function fEq(a, b) { return a[0] === b[0] && a[1] === b[1] }
  function fNul(a) { return a[0] === 0n }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  var ZERO = [0n, 1n], UN = [1n, 1n]

  // ---------- Polynômes : tableau de fractions, indice = degré ----------
  function net(p) { while (p.length && fNul(p[p.length - 1])) p.pop(); return p }
  function pAdd(a, b, signe) {
    var s = []
    for (var k = 0; k < Math.max(a.length, b.length); k++) {
      var x = a[k] || ZERO, y = b[k] || ZERO
      s.push(fAdd(x, signe < 0 ? fNeg(y) : y))
    }
    return net(s)
  }
  function pMul(a, b) {
    if (!a.length || !b.length) return []
    if (a.length + b.length - 2 > MAX_DEGRE) throw new Error('degre')
    var s = []
    for (var k = 0; k < a.length + b.length - 1; k++) s.push(ZERO)
    for (var i = 0; i < a.length; i++) for (var j = 0; j < b.length; j++) s[i + j] = fAdd(s[i + j], fMul(a[i], b[j]))
    return net(s)
  }
  function pEgaux(a, b) {
    if (a.length !== b.length) return false
    for (var k = 0; k < a.length; k++) if (!fEq(a[k], b[k])) return false
    return true
  }
  function pValeur(p, x) {
    var v = ZERO
    for (var k = p.length - 1; k >= 0; k--) v = fAdd(fMul(v, x), p[k])
    return v
  }

  // Monômes { c: fraction, k: degré }.
  function mono(c, k) { return { c: c, k: k } }
  function mMul(a, b) { return mono(fMul(a.c, b.c), a.k + b.k) }
  function mNeg(a) { return mono(fNeg(a.c), a.k) }
  function monoDe(p) {                                // polynôme à un seul terme (ou nul)
    for (var k = p.length - 1; k >= 0; k--) if (!fNul(p[k])) return mono(p[k], k)
    return mono(ZERO, 0)
  }
  function polyDe(liste) {                            // somme d'une liste de monômes
    var p = []
    liste.forEach(function (m) {
      if (m.k > MAX_DEGRE) throw new Error('degre')
      while (p.length <= m.k) p.push(ZERO)
      p[m.k] = fAdd(p[m.k], m.c)
    })
    return net(p)
  }
  function monosDe(p) {                               // monômes non nuls, degrés décroissants
    var l = []
    for (var k = p.length - 1; k >= 0; k--) if (!fNul(p[k])) l.push(mono(p[k], k))
    return l
  }

  // ---------- Lecture de l'expression ----------
  var EXPOSANTS = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9' }
  function jetons(s) {
    var t = [], m, re = /(\d+(?:\.\d+)?)|([A-Za-z])|([-+*/^()[\]])/y
    while (re.lastIndex < s.length) {
      var debut = re.lastIndex
      m = re.exec(s)
      if (!m || m.index !== debut) return null
      if (m[1]) {
        if (m[1].replace('.', '').length > 12) throw new Error('nombre')
        var p = m[1].split('.'), dec = p[1] || ''
        t.push({ n: fr(BigInt(p[0] + dec), 10n ** BigInt(dec.length)) })
      } else if (m[2]) t.push({ v: m[2] })
      else t.push({ o: m[3] === '[' ? '(' : m[3] === ']' ? ')' : m[3] })
    }
    return t
  }

  // Arbre : n (nombre), v (lettre), g (parenthèses), m (moins), w (puissance),
  // s (somme de termes signés), p (produit), d (division par un nombre).
  function lire(brut) {
    var s = String(brut == null ? '' : brut).trim()
    s = s.replace(/^[A-Z]\d*\s*=\s*/, '')               // « E = … » : on retire le nom
    if (!s) return { vide: true }
    if (s.length > MAX_CARACTERES) return { erreur: 'long' }
    if (s.indexOf('=') >= 0) return { erreur: 'egal' }
    s = s.replace(/[−–—]/g, '-').replace(/[×·⋅∙]/g, '*').replace(/÷/g, '/')
      .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, function (x) { return '^' + x.split('').map(function (c) { return EXPOSANTS[c] }).join('') })
      .replace(/(\d),(\d)/g, '$1.$2')
      .replace(/[\s  ]/g, '')
    var t, pos = 0, lettre = null
    try { t = jetons(s) } catch (err) { return { erreur: err.message } }
    if (!t || !t.length) return { erreur: 'syntaxe' }
    function voir() { return t[pos] }
    function est(o) { return t[pos] && t[pos].o === o }
    function expr() {
      var termes = []
      var neg = false
      if (est('+') || est('-')) { neg = t[pos].o === '-'; pos++ }
      termes.push({ neg: neg, f: terme() })
      while (est('+') || est('-')) {
        neg = t[pos].o === '-'; pos++
        termes.push({ neg: neg, f: terme() })
      }
      return termes.length === 1 && !termes[0].neg ? termes[0].f : { t: 's', termes: termes }
    }
    function commence(x) { return x && (x.n || x.v || x.o === '(') }
    function terme() {
      var f = [puissance()]
      for (;;) {
        if (est('*')) { pos++; f.push(puissance()) }
        else if (est('/')) {
          pos++
          var d = puissance(), val = poly(d)
          if (val.length > 1) throw new Error('division')
          if (!val.length) throw new Error('zero')
          f.push({ t: 'd', x: d, v: fDiv(UN, val[0]) })
        } else if (commence(voir())) f.push(puissance())
        else return f.length === 1 ? f[0] : { t: 'p', facteurs: f }
      }
    }
    function puissance() {
      var b = atome()
      if (est('^')) {
        pos++
        var x = voir()
        if (!x || !x.n || x.n[1] !== 1n) throw new Error('exposant')
        if (x.n[0] > BigInt(MAX_DEGRE)) throw new Error('degre')
        pos++
        return { t: 'w', b: b, e: Number(x.n[0]) }
      }
      return b
    }
    function atome() {
      var x = voir()
      if (!x) throw new Error('fin')
      pos++
      if (x.n) return { t: 'n', v: x.n }
      if (x.v) {
        if (lettre && lettre !== x.v) throw new Error('lettres')
        lettre = x.v
        return { t: 'v' }
      }
      if (x.o === '(') {
        var e = expr()
        if (!est(')')) throw new Error('parenthese')
        pos++
        return { t: 'g', x: e }
      }
      if (x.o === '-') return { t: 'm', x: puissance() }
      throw new Error('syntaxe')
    }
    var arbre
    try {
      arbre = expr()
      if (pos !== t.length) return { erreur: est(')') ? 'parenthese' : 'syntaxe' }
      var p = poly(arbre)
    } catch (err) { return { erreur: err.message } }
    return { arbre: arbre, p: p, lettre: lettre }
  }

  function poly(a) {
    switch (a.t) {
      case 'n': return net([a.v])
      case 'v': return [ZERO, UN]
      case 'g': return poly(a.x)
      case 'm': return pAdd([], poly(a.x), -1)
      case 'd': return net([a.v])
      case 'w': {
        var r = [UN], b = poly(a.b)
        if ((b.length - 1) * a.e > MAX_DEGRE) throw new Error('degre')
        for (var k = 0; k < a.e; k++) r = pMul(r, b)
        return r
      }
      case 's': return a.termes.reduce(function (acc, x) { return pAdd(acc, poly(x.f), x.neg ? -1 : 1) }, [])
      case 'p': return a.facteurs.reduce(function (acc, x) { return pMul(acc, poly(x)) }, [UN])
    }
    throw new Error('syntaxe')
  }

  // ---------- Écriture (HTML ou texte) ----------
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }
  var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'
  function exposant(k, H) { return H ? '<sup>' + k + '</sup>' : String(k).split('').map(function (d) { return SUP[d] }).join('') }
  function milliers(t) { return t.replace(/\B(?=(\d{3})+(?!\d))/g, ' ') }
  // Nombre positif ou nul : décimal s'il a au plus 6 décimales, sinon a/b.
  function nombre(a) {
    var n = a[0] < 0n ? -a[0] : a[0], d = a[1]
    for (var k = 0; k <= 6; k++) {
      var p = 10n ** BigInt(k)
      if ((n * p) % d === 0n) {
        var v = (n * p / d).toString()
        if (k === 0) return milliers(v)
        while (v.length <= k) v = '0' + v
        return milliers(v.slice(0, v.length - k)) + ',' + v.slice(v.length - k)
      }
    }
    return milliers(n.toString()) + '/' + milliers(d.toString())
  }
  function estFraction(a) { return nombre(a).indexOf('/') >= 0 }
  function lettreDe(L, H) { return H ? '<i>' + L + '</i>' : L }
  // Monôme sans son signe : 12x, x², 7, (1/3)x.
  function monoAbs(m, L, H) {
    var c = fAbs(m.c)
    if (m.k === 0) return nombre(c)
    var coef = fEq(c, UN) ? '' : estFraction(c) ? '(' + nombre(c) + ')' : nombre(c)
    return coef + lettreDe(L, H) + (m.k > 1 ? exposant(m.k, H) : '')
  }
  // Monôme seul, avec son signe : −6x.
  function monoTxt(m, L, H) { return (fSigne(m.c) < 0 ? MOINS : '') + monoAbs(m, L, H) }
  // Facteur d'un produit écrit : (−3), 2x, (−x).
  function facteur(m, L, H) { return fSigne(m.c) < 0 ? '(' + monoTxt(m, L, H) + ')' : monoAbs(m, L, H) }
  // Liste de monômes : 2x² + 8x − x − 4 (les monômes nuls sont omis).
  function liste(ms, L, H) {
    var o = '', debut = true
    ms.forEach(function (m) {
      if (fNul(m.c)) return
      var neg = fSigne(m.c) < 0
      o += (debut ? (neg ? MOINS : '') : sep(neg, H)) + monoAbs(m, L, H)
      debut = false
    })
    return o || '0'
  }
  function polyTxt(p, L, H) { return liste(monosDe(p), L, H) }
  // Signe entre deux termes : en HTML, espace insécable après le signe (« − 3x » ne se coupe pas).
  function sep(neg, H) { return ' ' + (neg ? MOINS : '+') + (H ? '\u00a0' : ' ') }

  // L'arbre tel qu'il a été tapé.
  function rendu(a, L, H) {
    switch (a.t) {
      case 'n': return nombre(a.v)
      case 'v': return lettreDe(L, H)
      case 'g': return '(' + rendu(a.x, L, H) + ')'
      case 'm': return MOINS + rendu(a.x, L, H)
      case 'd': return rendu(a.x, L, H)
      case 'w': return rendu(a.b, L, H) + exposant(a.e, H)
      case 's': return a.termes.map(function (x, i) {
        var r = rendu(x.f, L, H)
        return i === 0 ? (x.neg ? MOINS : '') + r : sep(x.neg, H) + r
      }).join('')
      case 'p': return a.facteurs.map(function (x, i) {
        if (i === 0) return rendu(x, L, H)
        var avant = a.facteurs[i - 1]
        var signe = x.t === 'd' ? ' ÷ '
          : x.t === 'n' || x.t === 'm' || (x.t === 'w' && x.b.t === 'n') || (x.t === 'v' && avant.t === 'v') ? ' × ' : ''
        return signe + rendu(x, L, H)
      }).join('')
    }
    return ''
  }

  // ---------- Analyse d'un terme ----------
  function aSomme(a) {
    switch (a.t) {
      case 's': return true
      case 'g': case 'm': return aSomme(a.x)
      case 'w': return aSomme(a.b)
      case 'p': return a.facteurs.some(aSomme)
    }
    return false
  }
  // Parenthèse contenant une somme de monômes → liste de monômes signés.
  function listeSomme(a) {
    while (a.t === 'g' && a.x.t === 'g') a = a.x
    if (a.t !== 'g' || a.x.t !== 's') return null
    if (a.x.termes.some(function (x) { return aSomme(x.f) })) return null
    return a.x.termes.map(function (x) {
      var m = monoDe(poly(x.f))
      return x.neg ? mNeg(m) : m
    })
  }
  function memeMono(a, b) { return a.k === b.k && fEq(a.c, b.c) }

  // Un terme { neg, f } → { morceau (ligne 1), details, prod }.
  function analyser(terme, L, H) {
    var f = terme.f
    var facteurs = f.t === 'p' ? f.facteurs : [f]
    var K = mono(terme.neg ? fr(-1n) : UN, 0), nbMonos = 0, sommes = [], carres = [], autre = false
    facteurs.forEach(function (x) {
      if (!aSomme(x)) { K = mMul(K, monoDe(poly(x))); nbMonos++; return }
      var l = listeSomme(x)
      if (l) { sommes.push(l); return }
      if (x.t === 'w' && (l = listeSomme(x.b))) {
        if (x.e === 1) { sommes.push(l); return }
        if (x.e === 2) { carres.push(l); return }
      }
      autre = true
    })
    var ecrit = (terme.neg ? MOINS : '') + rendu(f, L, H)
    var res = { details: [], ecrit: ecrit }
    var avecLettre = function (m) { return liste([m], L, H) }

    if (autre || sommes.length + carres.length > 2 || (carres.length && sommes.length)) {
      var p = poly(f)
      if (terme.neg) p = pAdd([], p, -1)
      res.morceau = { type: 'monos', items: monosDe(p) }
      res.details.push(ecrit + ' = ' + polyTxt(p, L, H))
      return res
    }
    if (!sommes.length && !carres.length) {
      res.morceau = { type: 'monos', items: [K] }
      var simple = monoTxt(mono(fAbs(K.c), K.k), L, H)
      if (facteurs.length > 1 && !fNul(K.c) && rendu(f, L, H) !== simple) res.details.push(rendu(f, L, H) + ' = ' + simple)
      return res
    }
    if (sommes.length === 1 && !carres.length) {
      // simple distributivité : K × (a + b + …)
      var items = sommes[0].map(function (m) { return mMul(K, m) })
      res.morceau = { type: 'monos', items: items }
      if (nbMonos === 0 && fEq(K.c, fr(-1n)) && K.k === 0) {
        res.details.push(ecrit + ' : le signe ' + MOINS + ' devant la parenthèse change le signe de chacun de ses termes, ce qui donne ' + liste(items, L, H) + '.')
      } else {
        res.details.push(ecrit + ' : ' + sommes[0].map(function (m, i) {
          return facteur(K, L, H) + ' × ' + facteur(m, L, H) + ' = ' + avecLettre(items[i])
        }).join(' ; ') + '.')
      }
      return res
    }
    // deux parenthèses, ou une parenthèse au carré
    var interieur, texte
    var S = sommes[0], T = sommes[1]
    if (!sansIdentites && carres.length === 1 && carres[0].length === 2 && fSigne(carres[0][0].c) > 0) {
      var a = carres[0][0], b1 = carres[0][1], plus = fSigne(b1.c) > 0
      var b = plus ? b1 : mNeg(b1)
      var deuxab = mMul(mono(fr(2n), 0), mMul(a, b))
      interieur = [mMul(a, a), plus ? deuxab : mNeg(deuxab), mMul(b, b)]
      texte = 'identité (<i>a</i> ' + (plus ? '+' : MOINS) + ' <i>b</i>)' + exposant(2, H) + ' = <i>a</i>' + exposant(2, H) + ' ' + (plus ? '+' : MOINS) + ' 2<i>ab</i> + <i>b</i>' + exposant(2, H) +
        ' avec <i>a</i> = ' + avecLettre(a) + ' et <i>b</i> = ' + avecLettre(b) + ' : ' +
        [egalite(carre(a), avecLettre(interieur[0])), '2 × ' + facteur(a, L, H) + ' × ' + facteur(b, L, H) + ' = ' + avecLettre(deuxab),
          egalite(carre(b), avecLettre(interieur[2]))].filter(Boolean).join(' ; ')
      if (!H) texte = texte.replace(/<\/?i>/g, '')
    } else {
      if (carres.length) { S = carres[0]; T = carres[0] }
      var ident = !sansIdentites && S.length === 2 && T.length === 2 && memeMono(S[0], T[0]) && fSigne(S[0].c) > 0 &&
        memeMono(S[1], mNeg(T[1])) && !fNul(S[1].c)
      if (ident) {
        var aa = S[0], bb = fSigne(S[1].c) > 0 ? S[1] : T[1]
        interieur = [mMul(aa, aa), mNeg(mMul(bb, bb))]
        texte = 'identité (<i>a</i> + <i>b</i>)(<i>a</i> ' + MOINS + ' <i>b</i>) = <i>a</i>' + exposant(2, H) + ' ' + MOINS + ' <i>b</i>' + exposant(2, H) +
          ' avec <i>a</i> = ' + avecLettre(aa) + ' et <i>b</i> = ' + avecLettre(bb) + ' : ' +
          [egalite(carre(aa), avecLettre(interieur[0])), egalite(carre(bb), avecLettre(mMul(bb, bb)))].filter(Boolean).join(' et ')
        if (!H) texte = texte.replace(/<\/?i>/g, '')
      } else {
        interieur = []
        var produits = []
        S.forEach(function (s) {
          T.forEach(function (u) {
            var r = mMul(s, u)
            interieur.push(r)
            produits.push(facteur(s, L, H) + ' × ' + facteur(u, L, H) + ' = ' + avecLettre(r))
          })
        })
        texte = 'chaque terme de la première parenthèse multiplie chaque terme de la seconde : ' + produits.join(' ; ')
        if (carres.length) {
          var base = rendu(facteurs.filter(function (x) { return aSomme(x) })[0].b, L, H)
          texte = 'c’est ' + base + ' × ' + base + ', et ' + texte
        }
      }
    }
    var coeur = carres.length ? rendu(facteurs.filter(function (x) { return aSomme(x) })[0], L, H)
      : facteurs.filter(function (x) { return aSomme(x) }).map(function (x) { return rendu(x, L, H) }).join('')
    res.details.push(coeur + ' : ' + texte + '.')
    if (memeMono(K, mono(UN, 0))) res.morceau = { type: 'monos', items: interieur }
    else res.morceau = { type: 'paren', K: K, items: interieur }
    // « (3x)² = 9x² », mais rien quand les deux membres s'écrivent pareil (x² = x²).
    function egalite(g, d) { return g === d ? '' : g + ' = ' + d }
    function carre(m) {
      var nu = fSigne(m.c) >= 0 && (m.k === 0 || (fEq(m.c, UN) && m.k === 1))
      return (nu ? avecLettre(m) : '(' + avecLettre(m) + ')') + exposant(2, H)
    }
    return res
  }

  // Une ligne du calcul : morceaux monômes et parenthèses K(…).
  function ligne(morceaux, L, H) {
    var o = '', debut = true
    morceaux.forEach(function (m) {
      if (m.type === 'monos') {
        m.items.forEach(function (x) {
          if (fNul(x.c)) return
          var neg = fSigne(x.c) < 0
          o += (debut ? (neg ? MOINS : '') : sep(neg, H)) + monoAbs(x, L, H)
          debut = false
        })
      } else {
        var neg = fSigne(m.K.c) < 0
        var k = mono(fAbs(m.K.c), m.K.k)
        var bloc = (memeMono(k, mono(UN, 0)) ? '' : monoAbs(k, L, H)) + '(' + liste(m.items, L, H) + ')'
        o += (debut ? (neg ? MOINS : '') : sep(neg, H)) + (H ? '<span class="dr__bloc">' + bloc + '</span>' : bloc)
        debut = false
      }
    })
    return o || '0'
  }

  // ---------- Développement complet ----------
  function developper(lu, H) {
    var L = lu.lettre || 'x'
    var a = lu.arbre
    var termes = a.t === 's' ? a.termes : [{ neg: false, f: a }]
    var analyses = termes.map(function (x) { return analyser(x, L, H) })
    var etape1 = analyses.map(function (x) { return x.morceau })
    var lignes = [], details = []
    analyses.forEach(function (x) { details = details.concat(x.details) })
    var depart = rendu(a, L, H)
    // Une ligne n'est écrite que si elle change quelque chose (balises de mise en page ignorées).
    var nu = function (t) { return String(t).replace(/<\/?span[^>]*>/g, '') }
    function ajouter(t) { if (nu(t) !== nu(depart) && (!lignes.length || nu(t) !== nu(lignes[lignes.length - 1]))) lignes.push(t) }
    ajouter(ligne(etape1, L, H))
    // réduction dans les parenthèses
    var etape2 = etape1.map(function (m) { return m.type === 'paren' ? { type: 'paren', K: m.K, items: monosDe(polyDe(m.items)) } : m })
    ajouter(ligne(etape2, L, H))
    // suppression des parenthèses
    var parens = etape2.filter(function (m) { return m.type === 'paren' })
    parens.forEach(function (m) {
      var K = m.K
      if (K.k === 0 && fEq(K.c, fr(-1n))) details.push(MOINS + '(' + liste(m.items, L, H) + ') : le signe ' + MOINS + ' devant la parenthèse change le signe de chacun de ses termes.')
      else details.push((fSigne(K.c) < 0 ? MOINS : '') + monoAbs(mono(fAbs(K.c), K.k), L, H) + '(' + liste(m.items, L, H) + ') : on multiplie chaque terme de la parenthèse par ' + monoTxt(K, L, H) + '.')
    })
    var plats = []
    etape2.forEach(function (m) {
      if (m.type === 'monos') plats = plats.concat(m.items)
      else plats = plats.concat(m.items.map(function (x) { return mMul(m.K, x) }))
    })
    ajouter(ligne([{ type: 'monos', items: plats }], L, H))
    // réduction finale
    var p = polyDe(plats)
    var groupes = {}
    plats.forEach(function (m) { if (!fNul(m.c)) (groupes[m.k] = groupes[m.k] || []).push(m) })
    Object.keys(groupes).map(Number).sort(function (x, y) { return y - x }).forEach(function (k) {
      if (groupes[k].length < 2) return
      var somme = polyDe(groupes[k])
      details.push('Réduction : ' + liste(groupes[k], L, H) + ' = ' + (somme.length ? liste([mono(somme[k], k)], L, H) : '0') + '.')
    })
    ajouter(polyTxt(p, L, H))
    return { depart: depart, lignes: lignes, details: details, p: p, L: L, deja: lignes.length === 0 }
  }

  // ---------- Forme d'une réponse ----------
  function monomeEcrit(a) {
    if (a.t === 'n' || a.t === 'v') return true
    if (a.t === 'w') return a.b.t === 'v'
    if (a.t === 'p') return a.facteurs.length === 2 && a.facteurs[0].t === 'n' && (a.facteurs[1].t === 'v' || (a.facteurs[1].t === 'w' && a.facteurs[1].b.t === 'v'))
    return false
  }
  function forme(lu) {
    var a = lu.arbre
    var termes = a.t === 's' ? a.termes : [{ neg: false, f: a }]
    if (termes.every(function (x) { return monomeEcrit(x.f) })) {
      var degres = termes.map(function (x) { return monoDe(poly(x.f)) })
      var vus = {}, ok = true
      degres.forEach(function (m) { if (fNul(m.c) || vus[m.k]) ok = false; vus[m.k] = true })
      return ok ? 'reduite' : 'a-reduire'
    }
    if (termes.length === 1 && !termes[0].neg && aSomme(termes[0].f)) return 'factorisee'
    return 'a-developper'
  }

  // ---------- Calcul complet d'une saisie ----------
  var MESSAGES = {
    egal: 'Tapez seulement l’expression, sans signe =.',
    lettres: 'Une seule lettre à la fois, par exemple x.',
    degre: 'Puissance limitée à ' + MAX_DEGRE + '.',
    exposant: 'Après ^, un exposant entier : x^2.',
    division: 'On ne peut diviser que par un nombre.',
    zero: 'Division par zéro impossible.',
    parenthese: 'Une parenthèse n’est pas refermée, ou une parenthèse fermante est en trop.',
    nombre: 'Nombre trop long.',
    long: 'Expression trop longue (' + MAX_CARACTERES + ' caractères au plus).'
  }
  function message(lu) { return MESSAGES[lu.erreur] || 'Écriture non reconnue. Exemple : (2x − 1)(x + 4).' }

  function construire(sExpr, sRep, niveau) {
    sansIdentites = niveau === '4e'
    try { return construireNiveau(sExpr, sRep) } finally { sansIdentites = false }
  }
  function construireNiveau(sExpr, sRep) {
    var lu = lire(sExpr)
    if (lu.vide) return { vide: true, erreur: 'Tapez une expression, par exemple (2x − 1)(x + 4).', faux: {} }
    if (lu.erreur) return { erreur: message(lu), faux: { expr: true } }
    var r = { lu: lu, dev: developper(lu, true), devTxt: developper(lu, false), faux: {} }
    var rep = lire(sRep)
    if (rep.vide) return r
    if (rep.erreur) { r.reponse = { erreur: 'Votre réponse : ' + message(rep).charAt(0).toLowerCase() + message(rep).slice(1) }; r.faux.rep = true; return r }
    if (rep.lettre && lu.lettre && rep.lettre !== lu.lettre) {
      r.reponse = { erreur: 'Votre réponse doit utiliser la même lettre que l’expression : ' + lu.lettre + '.' }
      r.faux.rep = true
      return r
    }
    var L = r.dev.L
    var egal = pEgaux(rep.p, lu.p)
    var fo = forme(rep)
    var o = { egal: egal, forme: fo, saisie: rendu(rep.arbre, L, true), saisieTxt: rendu(rep.arbre, L, false) }
    if (fo !== 'reduite') {
      var d = developper({ arbre: rep.arbre, p: rep.p, lettre: L }, true)
      o.dev = d
      o.devTxt = developper({ arbre: rep.arbre, p: rep.p, lettre: L }, false)
    }
    if (!egal) {
      var essais = [1, 2, -1, 3, 0, -2, 5, 10]
      for (var i = 0; i < essais.length; i++) {
        var x = fr(BigInt(essais[i])), va = pValeur(lu.p, x), vb = pValeur(rep.p, x)
        if (!fEq(va, vb)) { o.test = { x: essais[i], va: va, vb: vb }; break }
      }
      // (a ± b)² écrit a² + b² : il manque le double produit.
      var t = lu.arbre
      if (t.t === 'w' && t.e === 2 && listeSomme(t.b) && listeSomme(t.b).length === 2) {
        var l = listeSomme(t.b), sansDouble = polyDe([mMul(l[0], l[0]), mMul(l[1], l[1])])
        if (pEgaux(rep.p, sansDouble)) {
          o.indice = sansIdentites
            ? 'Il manque des produits : (<i>a</i> + <i>b</i>)' + exposant(2, true) + ' = (<i>a</i> + <i>b</i>)(<i>a</i> + <i>b</i>), et la double distributivité donne quatre produits, pas seulement <i>a</i>' + exposant(2, true) + ' et <i>b</i>' + exposant(2, true) + '.'
            : 'Il manque le double produit 2<i>ab</i> : (<i>a</i> + <i>b</i>)' + exposant(2, true) + ' n’est pas égal à <i>a</i>' + exposant(2, true) + ' + <i>b</i>' + exposant(2, true) + '.'
        }
      }
    }
    r.reponse = o
    return r
  }

  function valeurTxt(v) { return (fSigne(v) < 0 ? MOINS : '') + nombre(v) }

  // ---------- Rendu ----------
  function resultatHtml(r) {
    if (r.erreur) return '<p class="dr__erreur">' + e(r.erreur) + '</p>'
    var d = r.dev, o = []
    o.push('<div class="dr__calcul"><p class="dr__depart"><span class="dr__petit">Expression</span><span class="dr__math">' + d.depart + '</span></p>')
    if (d.deja) o.push('<p class="dr__deja">Cette expression est déjà développée et réduite.</p>')
    else o.push('<ol class="dr__lignes">' + d.lignes.map(function (x, i) { return '<li' + (i === d.lignes.length - 1 ? ' class="is-fin"' : '') + '><span class="dr__egal">=</span> <span class="dr__math">' + x + '</span></li>' }).join('') + '</ol>')
    o.push('</div>')
    if (d.details.length) o.push('<details class="dr__details"' + (d.details.length <= 3 ? ' open' : '') + '><summary>Le détail des calculs</summary><ul>' + d.details.map(function (x) { return '<li>' + x + '</li>' }).join('') + '</ul></details>')
    o.push('<p class="dr__final"><span class="dr__petit">Forme développée et réduite</span><span class="dr__math dr__math--fin">' + polyTxt(d.p, d.L, true) + '</span></p>')
    if (r.reponse) o.push(verdictHtml(r))
    return o.join('')
  }
  function verdictHtml(r) {
    var v = r.reponse, L = r.dev.L
    if (v.erreur) return '<div class="dr__verdict is-faux"><p>' + e(v.erreur) + '</p></div>'
    var dev = v.dev && !v.dev.deja ? '<p class="dr__rep-dev">Votre réponse développée : <span class="dr__math">' + v.saisie + '</span> = <span class="dr__math">' + v.dev.lignes[v.dev.lignes.length - 1] + '</span></p>' : ''
    if (v.egal) {
      if (v.forme === 'reduite') return '<div class="dr__verdict is-ok"><p><strong>Juste.</strong> Votre réponse est égale à l’expression, et c’est bien sa forme développée et réduite.</p></div>'
      if (v.forme === 'factorisee') return '<div class="dr__verdict is-ok"><p><strong>Juste.</strong> Votre réponse est égale à l’expression : c’est une forme factorisée.</p>' + dev + '</div>'
      return '<div class="dr__verdict is-presque"><p><strong>Égale, mais pas terminée.</strong> Votre réponse est égale à l’expression, mais elle n’est pas encore développée et réduite : développez les produits, puis regroupez les termes de même puissance de <i>' + L + '</i>.</p>' + dev + '</div>'
    }
    var t = v.test
    return '<div class="dr__verdict is-faux"><p><strong>Pas égale.</strong> Votre réponse ne donne pas le même résultat que l’expression' +
      (t ? ' : pour <i>' + L + '</i> = ' + valeurTxt(fr(BigInt(t.x))) + ', l’expression vaut ' + valeurTxt(t.va) + ' et votre réponse vaut ' + valeurTxt(t.vb) : '') + '.</p>' +
      (v.indice ? '<p>' + v.indice + '</p>' : '') + dev + '</div>'
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    var d = r.devTxt
    var t = 'Forme développée et réduite : ' + polyTxt(r.lu.p, d.L, false) + '.'
    if (r.reponse) {
      var v = r.reponse
      if (v.erreur) t += ' ' + v.erreur
      else if (v.egal) t += v.forme === 'reduite' ? ' Votre réponse est juste.' : v.forme === 'factorisee' ? ' Votre réponse est juste : c’est une forme factorisée.' : ' Votre réponse est égale à l’expression, mais pas encore réduite.'
      else t += ' Votre réponse n’est pas égale à l’expression.'
    }
    return t
  }

  var api = {
    EXEMPLES: EXEMPLES, EXEMPLES_4E: EXEMPLES_4E, exemples: exemples, lire: lire, construire: construire, developper: developper,
    resultatHtml: resultatHtml, resultatTxt: resultatTxt, polyTxt: polyTxt, nombre: nombre
  }
  if (typeof window !== 'undefined') window.OTDevelopper = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="developper-reduire"]')
  if (!s) return
  var niveau = s.getAttribute('data-dr-niveau') || ''
  var EX = exemples(niveau)
  var champs = { expr: s.querySelector('[data-dr-champ="expr"]'), rep: s.querySelector('[data-dr-champ="rep"]') }
  var zone = s.querySelector('[data-dr-resultat]'), annonce = s.querySelector('[data-dr-annonce]')
  var minuterie = null
  function maj() {
    var r = construire(champs.expr.value, champs.rep.value, niveau)
    Object.keys(champs).forEach(function (k) { champs[k].classList.toggle('is-faux', !!(r.faux && r.faux[k])) })
    zone.innerHTML = resultatHtml(r)
    s.classList.toggle('is-vide', !!r.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 700)
  }
  s.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-dr-exemple]')
    if (!b) return
    var x = EX[Number(b.getAttribute('data-dr-exemple'))]
    champs.expr.value = x[1]
    champs.rep.value = x[2]
    ;[].forEach.call(s.querySelectorAll('[data-dr-exemple]'), function (y) { y.setAttribute('aria-pressed', y === b ? 'true' : 'false') })
    maj()
  })
  Object.keys(champs).forEach(function (k) {
    champs[k].addEventListener('input', function () {
      ;[].forEach.call(s.querySelectorAll('[data-dr-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
      maj()
    })
  })
  maj()
})()
