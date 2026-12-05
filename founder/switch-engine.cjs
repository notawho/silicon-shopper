// Shared by the browser workspace and the private HTTP service.
const SwitchEngine = (() => {
  const version='switching/1';
  const agents=[];
  for(const tolerance of [0,1,2]) for(const confidence of [1,2]) for(const attachment of [0,1])
    agents.push(Object.freeze({tolerance,confidence,attachment}));
  Object.freeze(agents);
  const outcomes=['Try offer','Ask for proof','Keep workaround'];
  function verdict(agent,s){
    const margin=s.urgency+agent.tolerance-s.effort-agent.attachment;
    return {margin,outcome:margin<0?2:s.proof<agent.confidence?1:0};
  }
  function settings(s){
    const result={};
    for(const k of ['effort','proof','urgency']){
      if(!Number.isInteger(s?.[k])||s[k]<0||s[k]>2)throw Error('Settings must be whole numbers from 0 to 2.');
      result[k]=s[k];
    }
    return result;
  }
  function run(input){
    const meta={};
    for(const k of ['offer','audience']){
      if(typeof input?.[k]!=='string'||!input[k].trim()||input[k].length>400)throw Error('Enter a short offer and audience.');
      meta[k]=input[k].trim();
    }
    const baseline=settings(input.baseline),current=settings(input.current);
    const traces=agents.map((a,i)=>({scenario:i+1,...a,before:outcomes[verdict(a,baseline).outcome],after:outcomes[verdict(a,current).outcome]}));
    return {version,method:'rule-based switching sensitivity',...meta,baseline,current,traces,changed:traces.filter(t=>t.before!==t.after).length};
  }
  return {agents,outcomes,verdict,run};
})();
if(typeof module==='object' && module.exports)module.exports=SwitchEngine;
