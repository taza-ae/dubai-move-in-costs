// Run the shared vectors in tests/vectors.json against the JavaScript library: node js/test.mjs
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { moveInCosts, rdcClaimFee, checklist } from './index.js';

const V = JSON.parse(readFileSync(new URL('../tests/vectors.json', import.meta.url), 'utf8'));
let n = 0;
for (const c of V.move_in_costs) {
  const r = moveInCosts(c.input);
  for (const [k, v] of Object.entries(c.expect)) { assert.deepStrictEqual(r[k], v, c.name + ' ' + k); n++; }
  assert.deepStrictEqual(r.items.map((i) => [i.id, i.amount, i.bucket]), c.expect_items, c.name); n++;
}
for (const c of V.rdc_claim_fee) { assert.equal(rdcClaimFee(c.amount, c.channel), c.expect); n++; }
for (const e of V.errors) { assert.throws(() => moveInCosts(e)); n++; }
const r = moveInCosts({ annual_rent: 85000 });
const en = checklist(r, 'en'), ar = checklist(r, 'ar');
assert.equal(en.length, ar.length); assert.ok(en.at(-2).includes('32,295.25')); assert.ok(ar.at(-2).includes('32,295.25')); n++;
console.log(`ok: ${n} checks`);
