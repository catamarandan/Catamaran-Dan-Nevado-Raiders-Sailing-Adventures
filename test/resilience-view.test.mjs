import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const html=readFileSync(new URL('../groan-resilience.html',import.meta.url),'utf8');
const js=readFileSync(new URL('../groan-ui/resilience-view.mjs',import.meta.url),'utf8');
const overview=readFileSync(new URL('../groan.html',import.meta.url),'utf8');
test('pilot is linked from existing overview and local assets',()=>{
 assert.ok(overview.includes('href="groan-resilience.html"'));
 assert.ok(html.includes('src="groan-ui/resilience-view.mjs"'));
 assert.ok(html.includes('href="groan-ui/resilience.css"'));
 assert.ok(js.includes("from './resilience-data.mjs'"));
});
test('all direct controller IDs exist exactly once; gated forms disabled initially',()=>{
 const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
 assert.equal(new Set(ids).size,ids.length);
 for(const id of [...js.matchAll(/\$\(\s*'([^']+)'\)/g)].map(x=>x[1]))assert.ok(ids.includes(id),id);
 for(const field of ['evidence-fields','economic-fields','review-fields','outcome-fields','export'])assert.match(html,new RegExp('id="'+field+'"[^>]*\\bdisabled\\b'));
});
test('pilot explicitly local and unvalidated with no network or browser storage calls',()=>{
 assert.match(html,/Data stays in this tab/);assert.match(html,/not an operational warning system/);
 assert.doesNotMatch(js,/\bfetch\s*\(|\b(localStorage|sessionStorage|indexedDB|XMLHttpRequest|WebSocket)\b/);
});
