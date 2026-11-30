// HERMES_NABOU_FULL_V1: only an embedded link from the Ερμής origin may ask for the full NABOU//X interface.
const test=require('node:test'),assert=require('node:assert/strict'),P=require('./n7-map-protocol.js');
const frag=o=>'#n7map='+encodeURIComponent(JSON.stringify({schema:P.SCHEMA,nonce:'a'.repeat(32),...o}));
test('full interface for an embedded Ερμής link',()=>{assert.equal(P.opening(frag({origin:P.HERMES,embed:true,full:true})).full,true);});
test('no full interface for N7, popups or a missing flag',()=>{
 assert.equal(P.opening(frag({origin:P.BOT,embed:true,full:true})).full,false);
 assert.equal(P.opening(frag({origin:P.HERMES,embed:false,full:true})).full,false);
 assert.equal(P.opening(frag({origin:P.HERMES,embed:true})).full,false);
 assert.equal(P.opening(frag({origin:'https://evil.example',embed:true,full:true})),null);
});
