const assert=require('node:assert/strict');
const {once}=require('node:events');
const {mkdtempSync,rmSync}=require('node:fs');
const {tmpdir}=require('node:os');
const {join}=require('node:path');
const {start}=require('./service.cjs');
const engine=require('./switch-engine.cjs');
(async()=>{
  const dir=mkdtempSync(join(tmpdir(),'switchtrial-')),path=join(dir,'trial.sqlite');
  let server;
  try{
    async function boot(){server=start(path);await once(server,'listening');return 'http://127.0.0.1:'+server.address().port}
    let url=await boot();
    const input={offer:'Test product',audience:'Designers',baseline:{effort:1,proof:1,urgency:1},current:{effort:0,proof:1,urgency:1}};
    const post=(v,origin=url)=>fetch(url+'/api/runs',{method:'POST',headers:{Origin:origin,'Content-Type':'application/json'},body:JSON.stringify(v)});
    assert.match(await (await fetch(url)).text(),/data-ledger="server"/);
    const both=await Promise.all([post(input),post(input)]);assert.deepEqual(both.map(r=>r.status).sort(),[200,201]);
    const records=await Promise.all(both.map(r=>r.json()));assert.deepEqual(records[0],records[1]);assert.deepEqual(records[0].result,engine.run(input));
    assert.equal((await post({...input,current:{}})).status,400);
    assert.equal((await post(input,'http://example.org')).status,403);
    await new Promise(r=>server.close(r));url=await boot();
    assert.deepEqual(await (await fetch(url+'/api/runs')).json(),[records[0]]);
    console.log('HTTP, restart persistence, duplicate requests, input validation and engine parity passed.');
  }finally{if(server?.listening)await new Promise(r=>server.close(r));rmSync(dir,{recursive:true,force:true})}
})().catch(e=>{console.error(e);process.exitCode=1});
