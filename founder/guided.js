(() => {
  const presets={
    effort:{title:'Make the first step easier',value:0,test:'Offer the same proof in both versions. Count who completes the first step when it takes less effort.'},
    proof:{title:'Let people try their own work',value:2,test:'Keep the setup steps identical. Compare a worked example with a trial using the customer’s own material.'},
    urgency:{title:'Reach people closer to a deadline',value:2,test:'Record the timing of the need before exposure. Check whether customers closer to a deadline actually try the offer more often.'}
  };
  function restore(r){
    const x=r.result;
    $('offer-name').value=x.offer;$('segment').value=x.audience;
    for(const k of Object.keys(x.baseline))$(k).value=x.baseline[k];
    $('baseline').click();
    for(const k of Object.keys(x.current))$(k).value=x.current[k];
    $('effort').dispatchEvent(new Event('change'));
    const lever=Object.keys(presets).find(k=>x.current[k]!==x.baseline[k]);
    if(lever)$('change-choice').value=lever;
    $('comparison-note').textContent=x.changed+' of 12 scenarios changed their decision. These are simulated responses to your assumptions.';
    $('next-test').textContent=lever?presets[lever].test:'The settings are identical.';
    const first=x.traces.find(t=>t.before!==t.after);
    $('changed-example').textContent=first?'For example, scenario '+first.scenario+' moves from “'+first.before+'” to “'+first.after+'”.':'Every scenario keeps its original decision.';
    $('finding').hidden=false;
    $('run-status').textContent='Saved · '+new Date(r.created).toLocaleString();
  }
  async function history(){
    const rows=await RunLedger.list();$('history-list').replaceChildren();
    $('history-label').textContent='Saved comparisons ('+rows.length+(rows.length===25?'+':'')+')';
    if(!rows.length)$('history-list').append(el('p','Run a comparison to save it here.'));
    for(const r of rows){
      const key=Object.keys(presets).find(k=>r.result.baseline[k]!==r.result.current[k]);
      const b=el('button',r.result.offer+' · '+(presets[key]?.title||'Same settings')+' · '+r.result.changed+'/12');
      b.onclick=()=>restore(r);$('history-list').append(b);
    }
  }
  $('compare-launch').onclick=async()=>{
    const b=$('compare-launch'),k=$('change-choice').value;
    const base={effort:1,proof:1,urgency:1},input={offer:$('offer-name').value,audience:$('segment').value,baseline:base,current:{...base,[k]:presets[k].value}};
    b.disabled=true;$('run-status').textContent='Saving comparison…';
    try{restore(await RunLedger.save(input));await history()}catch(error){$('run-status').textContent='Could not save. '+error.message}finally{b.disabled=false}
  };
  $('view-why').onclick=()=>{$('params').open=true;$('params').scrollIntoView({block:'start'});$('inspect').focus()};
  for(const id of ['offer-name','segment','change-choice'])$(id).addEventListener('input',()=>{$('finding').hidden=true;$('run-status').textContent='Ready to compare.'});
  history().catch(()=>{$('history-label').textContent='Saved comparisons unavailable'});
})();
