// Single-user, loopback-only service. Serve the UI and its ledger on the same origin.
const http=require('node:http');
const {DatabaseSync}=require('node:sqlite');
const {createHash}=require('node:crypto');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const engine=require('./switch-engine.cjs');
function start(filename,port=0){
  const db=new DatabaseSync(filename);
  db.exec(`PRAGMA journal_mode=WAL; PRAGMA busy_timeout=3000;
    CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, created TEXT NOT NULL, result TEXT NOT NULL);`);
  const insert=db.prepare('INSERT OR IGNORE INTO runs VALUES(?,?,?)');
  const one=db.prepare('SELECT * FROM runs WHERE id=?');
  const list=db.prepare('SELECT * FROM runs ORDER BY created DESC,id DESC LIMIT 25');
  const unpack=r=>({id:r.id,created:r.created,result:JSON.parse(r.result)});
  const page=readFileSync(join(__dirname,'launch-rehearsal.html'),'utf8')
    .replace('<html lang="en">','<html lang="en" data-ledger="server">')
    .replace("connect-src 'none'","connect-src 'self'");
  const server=http.createServer(async(req,res)=>{
    const host='127.0.0.1:'+server.address().port;
    const reply=(status,data)=>{res.writeHead(status,{'Content-Type':'application/json'});res.end(JSON.stringify(data))};
    res.setHeader('Cache-Control','no-store');res.setHeader('X-Content-Type-Options','nosniff');res.setHeader('X-Frame-Options','DENY');
    if(req.headers.host!==host || (req.headers.origin && req.headers.origin!=='http://'+host))return reply(403,{error:'Local origin required.'});
    if(req.url==='/'&&req.method==='GET'){res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});return res.end(page)}
    if(req.url!=='/api/runs')return reply(404,{error:'Unknown resource.'});
    try{
      if(req.method==='GET')return reply(200,list.all().map(unpack));
      if(req.method!=='POST')return reply(405,{error:'Use GET or POST.'});
      if(req.headers.origin!=='http://'+host || req.headers['content-type']!=='application/json')return reply(403,{error:'Use the local workspace.'});
      const parts=[];let length=0;
      for await(const chunk of req){length+=chunk.length;if(length>8192)return reply(413,{error:'Brief too large.'});parts.push(chunk)}
      let result;
      try{result=engine.run(JSON.parse(Buffer.concat(parts).toString('utf8')))}catch{return reply(400,{error:'Invalid run inputs.'})}
      const encoded=JSON.stringify(result),id=createHash('sha256').update(encoded).digest('hex');
      const added=insert.run(id,new Date().toISOString(),encoded).changes;
      return reply(added?201:200,unpack(one.get(id)));
    }catch{return reply(500,{error:'Could not access the run ledger.'})}
  });
  server.once('close',()=>db.close());
  return server.listen(port,'127.0.0.1');
}
if(require.main===module){
  const {mkdirSync}=require('node:fs'),dir=join(require('node:os').homedir(),'.switchtrial');
  mkdirSync(dir,{recursive:true,mode:0o700});
  const server=start(join(dir,'runs.sqlite'),Number(process.env.PORT||4173));
  server.on('listening',()=>console.log('Switchtrial is running at http://127.0.0.1:'+server.address().port));
}
module.exports={start};
