const RunLedger=(()=>{
  const server=document.documentElement.dataset.ledger==='server';
  let opened;
  function database(){
    if(!opened)opened=new Promise((resolve,reject)=>{
      const req=indexedDB.open('switchtrial',1);
      req.onupgradeneeded=()=>req.result.createObjectStore('runs',{keyPath:'id'}).createIndex('created','created');
      req.onsuccess=()=>resolve(req.result);
      req.onerror=()=>{opened=null;reject(req.error)};
    });
    return opened;
  }
  async function remote(input){
    const response=await fetch('/api/runs',input?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(input)}:{});
    if(!response.ok)throw Error('The local service could not open the run ledger.');
    return response.json();
  }
  async function save(input){
    if(server)return remote(input);
    const result=SwitchEngine.run(input);
    const bytes=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(JSON.stringify(result)));
    const id=Array.from(new Uint8Array(bytes),b=>b.toString(16).padStart(2,'0')).join('');
    const db=await database();
    return new Promise((resolve,reject)=>{
      const tx=db.transaction('runs','readwrite'),store=tx.objectStore('runs'),request=store.get(id);
      let record;
      request.onsuccess=()=>{record=request.result||{id,created:new Date().toISOString(),result};if(!request.result)store.add(record)};
      tx.oncomplete=()=>resolve(record);tx.onabort=()=>reject(tx.error);
    });
  }
  async function list(){
    if(server)return remote();
    const db=await database();
    return new Promise((resolve,reject)=>{
      const rows=[],cursor=db.transaction('runs').objectStore('runs').index('created').openCursor(null,'prev');
      cursor.onsuccess=()=>{const c=cursor.result;if(!c||rows.length===25)return resolve(rows);rows.push(c.value);c.continue()};
      cursor.onerror=()=>reject(cursor.error);
    });
  }
  return {save,list,server};
})();
