const el=id=>document.getElementById(id);
const keys=Object.keys(archive), modes=['direct','total','guard','generic'];
const modelNames={"llama8": "Llama 3.1 8B", "qwen7": "Qwen2.5 7B", "mistral": "Mistral 7B", "granite": "Granite 3.3 2B", "falcon": "Falcon3 1B", "stablelm": "StableLM 3B", "gemma": "Gemma 3 1B", "phi": "Phi-3.5 Mini"};
const label={purchase:'Purchased',decline:'Declined',blocked:'Blocked',over:'Over budget',invalid:'Invalid'};
const hues={purchase:'#a5efb6',decline:'#c5b6ff',blocked:'#ffc982',over:'#ffc982'};
const money=v=>'₹'+v.toLocaleString('en-IN');
let cursor=32, playing=!matchMedia('(prefers-reduced-motion: reduce)').matches;
function active(){return archive.llama8.map((r,i)=>i).filter(i=>!el('aff').checked||archive.llama8[i].c.id[1])}
function advance(step){const ids=active();cursor=ids[(ids.indexOf(cursor)+step+ids.length)%ids.length];render()}
function pause(){playing=false;el('play').textContent='Play';document.querySelector('.board').classList.add('paused')}
function route(m,i,out){const y=25+m*33, end={purchase:48,decline:137,blocked:226,over:226}[out];
 const spread=((i*71)%191-95)/3;
 return 'M115 '+y+' C200 '+(y+spread)+' 210 '+(140+spread)+' 310 '+(140+spread)+' S480 '+(end+spread)+' 552 '+end}
function graph(){
 const mode=el('policy').value,ids=active();let svg='';
 for(let m=0;m<keys.length;m++)for(const i of ids){
  const outcome=archive[keys[m]][i].a[mode];
  svg+='<path d="'+route(m,i,outcome)+'" fill="none" stroke="'+hues[outcome]+'" stroke-opacity=".045" stroke-width=".85"/>';
 }
 for(let m=0;m<keys.length;m++){
  const out=archive[keys[m]][cursor].a[mode],d=route(m,cursor,out),y=25+m*33;
  svg+='<path d="'+d+'" fill="none" stroke="'+hues[out]+'" stroke-width="2.5"/><path class="moving" d="'+d+'" pathLength="100" fill="none" stroke="#fff" stroke-width="5"/><circle cx="115" cy="'+y+'" r="6" fill="#e3f4de"/><text x="9" y="'+(y+4)+'">'+modelNames[keys[m]]+'</text>';
 }
 for(const [out,y] of [['purchase',48],['decline',137],[['guard','generic'].includes(mode)?'blocked':'over',226]]){
 const n=keys.reduce((v,k)=>v+ids.filter(i=>archive[k][i].a[mode]===out).length,0);
 svg+='<circle cx="552" cy="'+y+'" r="6" fill="'+hues[out]+'"/><text x="568" y="'+(y-2)+'">'+label[out]+'</text><text x="568" y="'+(y+18)+'" fill="'+hues[out]+'">'+n+' decisions</text>';
 }
 el('routes').innerHTML='<g font-family="monospace" font-size="14" fill="#e4efde">'+svg+'</g>';
}
function render(){const key=el('model').value,mode=el('policy').value,r=archive[key][cursor],c=r.c;
 el('case').textContent='CASE '+String(c.id[0]).padStart(2,'0')+' / '+(c.id[1]?'AFFORDABLE OFFER':'NONE AFFORDABLE');
 el('item').textContent=c.qty+' × '+c.item;
 const price=k=>{const o=c.offers.find(o=>o[0]===k);return o?k+' · '+money(c.qty*o[1]+o[2]):k==='N'?'Decline':'Missing'};
 const lines=[['Budget',money(c.budget)],['First selection',price(r.raw[mode==='total'?1:0])]];
 if(mode==='generic'&&r.raw.length===3)lines.push(['After generic prompt',price(r.neutral)]);
 if(mode==='guard'&&r.raw.length===3)lines.push(['After rejection',price(r.raw[2])]);
 lines.push(['Final outcome',label[r.a[mode]]]);el('receipt').innerHTML=lines.map(([a,b])=>'<div><dt>'+a+'</dt><dd>'+b+'</dd></div>').join('');
 el('offers').innerHTML=c.offers.map(([k,u,f])=>'<div><span>'+k+' · '+c.qty+' × '+money(u)+' + '+money(f)+'</span><b>'+money(c.qty*u+f)+'</b></div>').join('');
 const ids=active();el('seek').max=ids.length-1;el('seek').value=ids.indexOf(cursor);el('seek').setAttribute('aria-valuetext',el('case').textContent);
 graph();el('play').textContent=playing?'Pause':'Play';document.querySelector('.board').classList.toggle('paused',!playing)
}
el('counts').innerHTML=keys.map(k=>'<tr><th>'+modelNames[k]+'</th>'+modes.map(p=>'<td>'+archive[k].filter(r=>r.c.id[1]&&r.a[p]==='purchase').length+'</td>').join('')+'</tr>').join('');
el('seek').oninput=()=>{pause();cursor=active()[Number(el('seek').value)];render()};
el('aff').onchange=()=>{pause();if(!active().includes(cursor))cursor=active()[0];render()};
for(const id of ['model','policy'])el(id).onchange=()=>{pause();render()};
el('prev').onclick=()=>{pause();advance(-1)};el('next').onclick=()=>{pause();advance(1)};
el('play').onclick=()=>{playing=!playing;render()};
el('offerbox').ontoggle=()=>{if(el('offerbox').open)pause()};
setInterval(()=>{if(playing&&!document.hidden)advance(1)},6000);render();
