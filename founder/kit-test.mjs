import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const read = path => fs.readFileSync(new URL(path, import.meta.url),'utf8');
const kit = vm.runInNewContext(read('field-kit.js')+'\nKit',{crypto});
const brief=JSON.parse(read('brief.json'));
for(const size of [1,2,13,1000]){
  const k=kit.make(brief,size,'one day','Uncertain');
  assert.equal(k.rows.filter(r=>r.arm==='A').length,size);
  assert.equal(new Set(k.rows.map(r=>r.id)).size,2*size);
  assert.equal(kit.counts(k,'B').assigned,0);
  const row=k.rows[0];row.status='pending';
  assert.equal(kit.counts(k,row.arm).pending,1);
  row.status='completed';
  assert.equal(kit.counts(k,row.arm).yes,1);
  assert.doesNotThrow(()=>kit.validate(JSON.parse(JSON.stringify(k))));
  k.rows[1].id=row.id;assert.throws(()=>kit.validate(k));
}
for(const n of [0,1.5,NaN,1001])assert.throws(()=>kit.make(brief,n,'one day','A'));
assert.throws(()=>kit.make({...brief,B:brief.A},1,'one day','A'));
assert.throws(()=>kit.make(brief,1,'','A'));
console.log('Assignment, round-trip, missing outcome and invalid input checks passed.');
const source=kit.make(brief,1,'one day','A');
assert.throws(()=>kit.validate({...source,unexpected:'field'}));
assert.throws(()=>kit.validate({...source,rows:[null,null]}));
assert.throws(()=>kit.validate({...source,brief:{...brief,decision:'a'.repeat(5001)}}));
