(() => {
  const groups=[
    ['Freelance designer','Audience',270,325,'Reviews client feedback and tracks requested changes.',[
      'Solo projects','Client work','Design handoff']],
    ['Client feedback','Action',108,150,'Comments arrive during review and must become actionable revisions.',[
      'Feedback round','Client reply','Requested edits']],
    ['Deadline','Constraint',318,128,'A looming delivery date can make switching workflows more costly.',[
      'Revision window','Review time','Delivery date']],
    ['Revision checklist','Tool',507,327,'Tracks open changes in the current workflow.',[
      'Open tasks','Completed edits','Checklist owner']],
    ['Worked example','Tool',410,481,'The sample-first version opens an example before asking for client comments.',[
      'Sample content','Explore checklist','Replace sample']],
    ['First import','Action',130,469,'The paste-first version opens the input for the designer’s own comments.',[
      'Paste comments','Create checklist','Mark complete']],
    ['Email thread','Tool',100,308,'An existing place to keep feedback if the designer skips the offer.',[
      'Inbox','Reply chain','Search history']],
    ['Project handoff','Action',268,553,'Review the outstanding changes before delivering the final files.',[
      'Final review','Deliver files','Close project']]
  ];
  const nodes=[],edges=[];
  groups.forEach(([name,kind,x,y,note,children],i)=>{
    nodes.push({name,kind,x,y,note,main:true});
    if(i)edges.push([0,i]);
  });
  groups.forEach((g,i)=>g[5].forEach((name,j)=>{
    const angle=i*1.12+j*2.09,r=39+j*7;
    const n=nodes.length;nodes.push({name,kind:g[1],x:g[2]+Math.cos(angle)*r,y:g[3]+Math.sin(angle)*r,note:'Illustrative detail linked to '+g[0]+'.'});
    edges.push([i,n]);if(j===2)edges.push([n,n-1]);
  }));
  edges.push([1,6],[2,7],[4,5],[3,7],[3,5]);
  const svg=$('network'),ns=svg.namespaceURI;
  function shape(tag,attrs){const s=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))s.setAttribute(k,v);return s}
  const lines=edges.map(([a,b])=>{
    const p=nodes[a],q=nodes[b],line=shape('path',{d:'M '+p.x+' '+p.y+' Q '+((p.x+q.x)/2+14)+' '+((p.y+q.y)/2-12)+' '+q.x+' '+q.y});svg.append(line);return line;
  });
  function log(msg){const line=el('div',msg);$('events').prepend(line);while($('events').children.length>4)$('events').lastChild.remove()}
  function select(i){
    const n=nodes[i];$('node-name').textContent=n.name;$('node-kind').textContent=n.kind;
    $('node-note').textContent=n.note;$('node-source').textContent='Source · Illustrative launch brief';
    lines.forEach((line,j)=>line.classList.toggle('linked',edges[j].includes(i)));
    elements.forEach((e,j)=>{e.classList.toggle('focus-node',j===i);e.setAttribute('aria-pressed',j===i)});
    $('node-fields').hidden=false;syncInspector();log('Selected node · '+n.name);
  }
  function syncInspector(){const closed=$('node-fields').hidden;$('toggle-info').textContent=closed?'+':'−';$('toggle-info').setAttribute('aria-expanded',!closed);$('toggle-info').setAttribute('aria-label',closed?'Expand node details':'Collapse node details')}
  const elements=nodes.map((n,i)=>{
    const g=shape('g',{transform:'translate('+n.x+' '+n.y+')',tabindex:0,role:'button','aria-label':n.name,class:n.kind});
    const title=shape('title',{});title.textContent=n.name;g.append(title,shape('circle',{r:12,class:'hit'}),shape('circle',{r:n.main?5.5:3.8,class:'pin'}));
    if(n.main){const t=shape('text',{x:10,y:4});t.textContent=n.name;g.append(t)}
    g.onclick=()=>select(i);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();select(i)}};svg.append(g);return g;
  });
  $('toggle-info').onclick=()=>{$('node-fields').hidden=!$('node-fields').hidden;syncInspector()};
  $('reset-focus').onclick=()=>select(0);
  const narrow=matchMedia('(max-width:760px)');
  function view(which){
    $('studio').dataset.view=which;document.querySelectorAll('[data-view][type=button],.modes button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.view===which));
  }
  document.querySelectorAll('.modes button').forEach(b=>b.onclick=()=>view(b.dataset.view));
  function initial(){view(narrow.matches?'work':'split')}narrow.addEventListener('change',initial);initial();
  document.querySelectorAll('[data-profile]').forEach(b=>b.onclick=()=>{ $('inspect').value=b.dataset.profile;$('inspect').dispatchEvent(new Event('change'));select(0);log('Inspecting · '+b.firstElementChild.textContent);$('params').open=true;$('reason').scrollIntoView({block:'nearest'})});
  $('compare-launch').onclick=()=>{
    $('effort').value='1';$('proof').value='1';$('baseline').click();
    $('effort').value='0';$('proof').value='2';$('effort').dispatchEvent(new Event('change'));
    $('comparison-note').textContent=$('delta').textContent+' Sample first → paste first. Assumed effort falls from 1 to 0 and evidence rises from 1 to 2.';
    log('Rule-based replay · '+$('delta').textContent);select(5);
  };
  select(0);
})();
