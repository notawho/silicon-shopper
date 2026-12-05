(() => {
  const agents=[];
  for(const tolerance of [0,1,2]) for(const confidence of [1,2]) for(const attachment of [0,1])
    agents.push({tolerance,confidence,attachment});
  const outcomes=['Try offer','Ask for proof','Keep workaround'];
  function verdict(agent,s){
    const margin=s.urgency+agent.tolerance-s.effort-agent.attachment;
    const outcome=margin<0?2:s.proof<agent.confidence?1:0;
    return {margin,outcome};
  }
  const settings=()=>({effort:Number($('effort').value),proof:Number($('proof').value),urgency:Number($('urgency').value)});
  function scenario(i){return 'Scenario '+String(i+1).padStart(2,'0')}
  for(const [i] of agents.entries()){
    const o=el('option',scenario(i));o.value=i;$('inspect').append(o);
  }
  let baseline=settings();
  function svg(name,attributes){
    const node=document.createElementNS('http://www.w3.org/2000/svg',name);
    for(const [k,v] of Object.entries(attributes))node.setAttribute(k,v);
    return node;
  }
  function draw(){
    const s=settings(),index=Number($('inspect').value),map=$('route-map');map.replaceChildren();
    const changed=agents.filter(a=>verdict(a,baseline).outcome!==verdict(a,s).outcome).length;
    $('delta').textContent=changed+' of 12 scenarios changed destination from baseline.';
    $('journey-count').textContent='12 RULE-BASED SCENARIOS';
    const order=agents.map((a,i)=>i).filter(i=>i!==index).concat(index);
    for(const i of order){
      const y=25+i*21,out=verdict(agents[i],s).outcome,end=50+out*94;
      const d='M 18 '+y+' H 85 C 145 '+y+' 145 '+end+' 210 '+end+' H 354';
      const g=svg('g',{'class':'track t'+out+(i===index?' active':'')});
      const p=svg('path',{d,fill:'none'});g.append(p,svg('circle',{cx:18,cy:y,r:3}));
      const pulse=svg('circle',{r:i===index?4:2,'class':'pulse'});
      pulse.append(svg('animateMotion',{dur:'4s',repeatCount:'indefinite',path:d,begin:(-i*.29)+'s'}));g.append(pulse);
      g.addEventListener('click',()=>{$('inspect').value=i;draw()});map.append(g);
    }
    for(const [i,label] of outcomes.entries()){
      const count=agents.filter(a=>verdict(a,s).outcome===i).length;
      const t=svg('text',{x:366,y:55+i*94});t.textContent=label+' · '+count;map.append(t);
    }
    const a=agents[index],v=verdict(a,s);
    $('reason').replaceChildren(el('h3',outcomes[verdict(a,baseline).outcome]+' → '+outcomes[v.outcome]),
      el('p',v.margin<0?'The cost of switching exceeds the pressure to act.':s.proof<a.confidence?'Switching is feasible, but this scenario needs stronger proof.':'The offer clears both the switching and evidence requirements.'),
      el('small','Switching margin = need '+s.urgency+' + tolerance '+a.tolerance+' − effort '+s.effort+' − attachment '+a.attachment+' = '+v.margin+'. Evidence '+s.proof+' / required '+a.confidence+'.'));
  }
  $('baseline').onclick=()=>{baseline=settings();draw()};
  for(const key of ['effort','urgency','proof','inspect'])$(key).onchange=draw;
  $('save-trace').onclick=()=>{
    const current=settings(),record={version:1,method:'rule-based switching sensitivity',offer:$('offer-name').value,audience:$('segment').value,baseline,current,
      traces:agents.map((a,i)=>({scenario:i+1,...a,before:outcomes[verdict(a,baseline).outcome],after:outcomes[verdict(a,current).outcome]}))};
    const link=el('a','');link.download='switching-rehearsal.json';link.href=URL.createObjectURL(new Blob([JSON.stringify(record,null,2)],{type:'application/json'}));link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
  };
  let order=0;
  function showTrace(){
    const run=runs[Number($('trace-model').value)];
    const record=run.records[order];
    $('trace-response').replaceChildren(el('h3',record.order.split('').join(' then ')+' → '+record.choice),
      el('p','A offers immediate paste. B opens a worked example first.'),el('p',record.challenge.reply),
      el('small','Archived inference · GitHub run '+run.run));
  }
  runs.forEach((run,i)=>{const o=el('option',run.lock.model);o.value=i;$('trace-model').append(o)});
  $('trace-model').onchange=showTrace;
  $('reverse-order').onclick=()=>{order=1-order;showTrace()};
  showTrace();
  draw();
})();
