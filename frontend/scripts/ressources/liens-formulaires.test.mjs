import assert from 'node:assert/strict'
import test from 'node:test'
import { rendreAvecLiens } from './liens-formulaires.mjs'

test('liens internes et sources HTTPS conservés après le rendu v1', () => {
  const source = 'Voir [division posée](/ressources-gratuites/operations/division-posee/) et [Éduscol](https://eduscol.education.gouv.fr/5817/).'
  const html = rendreAvecLiens(source, (texte) => `<p>${texte}</p>`)
  assert.equal(html, '<p>Voir <a href="/ressources-gratuites/operations/division-posee/">division posée</a> et <a href="https://eduscol.education.gouv.fr/5817/">Éduscol</a>.</p>')
})

test('protocoles exécutables, URL ambiguës et HTML ne deviennent pas du HTML actif', () => {
  const source = '[a](javascript:alert) [b](//exemple.fr) [c](/\\exemple.fr) [d](data:text/html,test)'
  assert.equal(rendreAvecLiens(source, (texte) => texte), source)
  assert.equal(rendreAvecLiens('[<img src=x onerror=alert>](https://exemple.fr/?a=1&b="x")', (texte) => texte), '<a href="https://exemple.fr/?a=1&amp;b=&quot;x&quot;">&lt;img src=x onerror=alert&gt;</a>')
})

test('les marques existantes et les formules ne sont pas altérées', () => {
  const source = 'OTLIENRESSOURCE0FIN $a = b \\times q + r$ ; [fiche](/fiche/).'
  assert.equal(rendreAvecLiens(source, (texte) => texte), 'OTLIENRESSOURCE0FIN $a = b \\times q + r$ ; <a href="/fiche/">fiche</a>.')
})
