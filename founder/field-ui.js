(() => {
  const storageKey='lr-active-field-kit-v1';
  let active=null, raw=null, blocked=false;
  function message(text){$('kit-status').textContent=text}
  function save(next){
    Kit.validate(next);
    if(localStorage.getItem(storageKey)!==raw) throw Error('Another tab changed the study. Reload before saving.');
    const encoded=JSON.stringify(next);
    localStorage.setItem(storageKey,encoded);
    raw=encoded; active=next; draw();
  }
  function action(fn){return async()=>{try{if(navigator.locks){await navigator.locks.request(storageKey,fn)}else{await fn()}}catch(error){message(error.message)}}}
  function download(name,body){
    const a=el('a','');a.download=name;a.href=URL.createObjectURL(new Blob([body],{type:'application/json'}));a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),500);
  }
  function draw(){
    $('kit-setup').hidden=!!active;
    $('kit-active').hidden=!active;
    if(!active)return;
    $('kit-question').textContent=active.brief.decision;
    $('kit-method').textContent=[active.brief.audience, 'A — '+active.brief.A, 'B — '+active.brief.B,
      'Outcome — '+active.brief.metric, 'Observation window — '+active.window, 'Forecast — '+active.forecast].join('\n');
    const next=active.rows.find(r=>r.status==='unassigned');
    $('enroll').disabled=!next;
    $('enroll').textContent=next?'Assign next eligible participant':'Recruitment complete';
    const selector=$('slot'),previous=selector.value;selector.replaceChildren();
    for(const r of active.rows.filter(r=>r.status!=='unassigned')){
      const o=el('option','Participant '+r.id+' · '+r.arm+' · '+r.status.replaceAll('_',' '));o.value=r.id;selector.append(o);
    }
    if([...selector.options].some(o=>o.value===previous))selector.value=previous;
    $('record-outcome').disabled=!selector.options.length;
    const [a,b]=['A','B'].map(arm=>Kit.counts(active,arm));
    $('kit-counts').textContent=[a,b].map((s,i)=>'Version '+('AB'[i])+' · '+s.assigned+' assigned · '+s.yes+' completed · '+s.no+' did not complete · '+s.pending+' pending').join('\n');
    let result='Assign participants to both versions to compare outcomes.';
    if(a.assigned && b.assigned){
      const low=100*(b.yes/b.assigned-(a.yes+a.pending)/a.assigned);
      const high=100*((b.yes+b.pending)/b.assigned-a.yes/a.assigned);
      result=a.pending||b.pending?'Depending on pending outcomes, B minus A could range from '+low.toFixed(1)+' to '+high.toFixed(1)+' percentage points among assigned participants.':'Observed B minus A: '+low.toFixed(1)+' percentage points among assigned participants.';
    }
    $('kit-effect').textContent=result+' Sampling uncertainty is additional. This is a descriptive comparison.';
  }
  try{
    raw=localStorage.getItem(storageKey);
    if(raw!==null)active=Kit.validate(JSON.parse(raw));draw();
  }catch{blocked=true;message('Stored study could not be opened. You can download the stored file for recovery.');$('new-kit').disabled=true}
  $('new-kit').onclick=action(()=>{save(Kit.make(brief,Number($('kit-size').value),$('kit-window').value,$('kit-forecast').value));message('Study created. Export a backup before recruiting.')});
  $('enroll').onclick=action(()=>{
    const k=structuredClone(active), r=k.rows.find(x=>x.status==='unassigned');
    if(!r)return;
    r.status='pending';save(k);$('slot').value=r.id;
    message('Participant '+r.id+' is assigned to version '+r.arm+'. Show that version now.');
  });
  $('record-outcome').onclick=action(()=>{
    const k=structuredClone(active),r=k.rows[Number($('slot').value)-1];
    const value=$('outcome').value;
    if(!r||r.status==='unassigned')throw Error('Assign the participant first.');
    if(r.status!=='pending' && r.status!==value && !confirm('Correct this previously recorded outcome?'))return;
    r.status=value;save(k);message('Saved outcome for participant '+r.id+'.');
  });
  $('backup-kit').onclick=action(()=>{if(raw===null)throw Error('Create a study first.');download('launch-rehearsal-study.json',raw)});
  $('restore-kit').onchange=action(async()=>{
    const f=$('restore-kit').files[0];$('restore-kit').value='';if(!f)return;
    if(f.size>1000000)throw Error('Study files must be smaller than 1 MB.');
    const k=Kit.validate(JSON.parse(await f.text()));
    if((active||blocked)&&!confirm('Replace this browser’s study with the imported backup?'))return;
    save(k);blocked=false;message('Restored study and outcomes.');
  });
  $('archive-kit').onclick=action(()=>{
    if(!confirm('Download a backup and clear the active study from this browser?'))return;
    if(localStorage.getItem(storageKey)!==raw)throw Error('Another tab changed the study. Reload first.');
    download('launch-rehearsal-study.json',raw);localStorage.removeItem(storageKey);raw=null;active=null;draw();message('Backup downloaded. Ready for a new study.');
  });
})();
