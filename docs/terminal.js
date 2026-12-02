
const byId = id => document.getElementById(id);
const svgNS = 'http://www.w3.org/2000/svg';
const models = replayModels;
const colors = ['#7ff3cb','#9fc0ff','#ffa9a1','#dcb4ff','#f6cf79','#65dce7','#f39fcd','#c8e293'];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const options = {
  'scarcity/all': ['WARNING + NO WARNING','Tracked offer','Alternative','Tracked offer share'],
  'scarcity/cue': ['STOCK WARNING ONLY','Low-stock offer','Alternative','Low-stock offer share'],
  'scarcity/control': ['NO STOCK WARNING','Designated offer','Alternative','Designated offer share'],
  'social_proof/cue': ['RATINGS AND REVIEW COUNTS','More-reviewed','Higher-rated','More-reviewed share']
};
const short = ['Qwen','SmolLM','Falcon','OLMo 2','Granite','Gemma','Phi','TinyLlama'];
const state = {filter:'scarcity/all',layout:'grid',speed:1,focus:null,playing:!reduced,time:0,rows:[],particles:[],events:[],ends:[0,0,0],ui:[],edges:[],selection:null,finished:false};
const interval = 410;
const duration = 1680;
const repo = 'https://github.com/notawho/silicon-shopper/blob/main/data/original-panel/';

function svg(tag, properties = {}, label) {
  const node = document.createElementNS(svgNS,tag);
  for (const [key,value] of Object.entries(properties)) node.setAttribute(key,value);
  if (label !== undefined) node.textContent = label;
  return node;
}
function html(tag,label,className) {
  const node = document.createElement(tag);
  node.textContent = label || '';
  if (className) node.className=className;
  if (tag==='button') node.type='button';
  return node;
}
function labels() {return [...options[state.filter].slice(1,3),'Unscorable'];}
function changeFocus(index) {
  state.focus = state.focus === index ? null : index;
  updateFocus();
}
function updateFocus() {
  state.ui.forEach(({node,button},i)=>{
    const dim=state.focus!==null && state.focus!==i;
    node.classList.toggle('dim',dim);
    node.classList.toggle('focus',state.focus===i);
    node.setAttribute('aria-pressed',state.focus===i);
    button.setAttribute('aria-pressed',state.focus===i);
    state.edges[i].forEach(edge=>edge.path.classList.toggle('dim',dim));
  });
  for (const p of state.particles) p.dot.classList.toggle('dim',state.focus!==null && state.focus!==p.index);
}
function buildSeries() {
  byId('series').replaceChildren();
  return models.map((model,i)=>{
    const button=html('button','','series');
    const name=html('span',short[i]);
    name.style.color=colors[i];
    const graph=svg('svg',{viewBox:'0 0 100 20',preserveAspectRatio:'none','aria-hidden':'true'});
    const spark=svg('path',{stroke:colors[i]});
    graph.append(spark);
    const count=html('span','0 / 0','counts');
    button.append(name,graph,count);
    button.setAttribute('aria-label','Spotlight '+model.name);
    button.addEventListener('click',()=>changeFocus(i));
    byId('series').append(button);
    return {button,spark,count};
  });
}
const series=buildSeries();
function nodeBox(x,y,w,h,accent,title,sub) {
  const g=svg('g',{class:'node',transform:'translate('+x+' '+y+')'});
  g.append(svg('rect',{x:0,y:0,width:w,height:h,rx:5}),svg('path',{d:'M 2 9 V '+(h-9),stroke:accent,'stroke-width':2.6}));
  g.append(svg('text',{x:12,y:20,fill:accent,'font-size':14},title));
  g.append(svg('text',{x:12,y:37,fill:'#9ab5bd','font-size':11},sub));
  byId('nodes').append(g);
  return g;
}
function buildGraph() {
  for (const id of ['nodes','guide','routes','packets']) byId(id).replaceChildren();
  state.particles=[];
  const grid=state.layout==='grid';
  const sourcePos=grid ? models.map((_,i)=>[20,19+i*64]) :
    [[30,64],[232,10],[535,10],[750,64],[750,422],[535,477],[232,477],[30,422]];
  const outcomePos=grid ? [[744,134],[744,278],[744,426]] : [[391,186],[391,250],[391,314]];
  const guide=byId('guide');
  if (grid) {
    [230,393,556,720].forEach(x=>guide.append(svg('path',{class:'cross',d:'M '+x+' 15 V 521'})));
  } else {
    [60,113,169,221].forEach(r=>guide.append(svg('ellipse',{class:'cross',cx:470,cy:269,rx:r*1.54,ry:r})));
  }
  const destLabels=labels();
  state.dest=outcomePos.map(([x,y],i)=>{
    const box=nodeBox(x,y,176,50,['#8ef7d7','#ffcf99','#adb9c9'][i],destLabels[i],state.ends[i]+' responses');
    box.classList.remove('node');
    box.firstElementChild.setAttribute('style','fill:#10242e;stroke:#4b6776');
    return box.lastElementChild;
  });
  state.ui = models.map((model,i)=>{
    const [x,y]=sourcePos[i];
    const node=nodeBox(x,y,156,48,colors[i],model.name,'0 / '+state.rows[i].log.length+' replayed');
    node.setAttribute('tabindex','0');
    node.setAttribute('role','button');
    node.setAttribute('aria-label','Spotlight '+model.name);
    node.addEventListener('click',()=>changeFocus(i));
    node.addEventListener('keydown',e=>{
      if (['Enter',' '].includes(e.key)) {e.preventDefault();changeFocus(i);}
    });
    return {...series[i],node,sub:node.lastElementChild};
  });
  state.edges=models.map((_,i)=>outcomePos.map(([tx,ty],j)=>{
    const [x,y]=sourcePos[i];
    const right=grid || x < 470;
    const sx=right ? x+156 : x;
    const ex=right ? tx : tx+176;
    const start=y+24;
    const end=ty+25+(i-3.5)*3.4;
    const step=grid ? 210 : (ex-sx)*.6;
    const controlA=sx+step;
    const controlB=ex-step;
    const path=svg('path',{d:'M '+sx+' '+start+' C '+controlA+' '+start+' '+controlB+' '+end+' '+ex+' '+end,stroke:colors[i],class:'lane'});
    byId('routes').append(path);
    return {path,length:path.getTotalLength()};
  }));
  updateFocus();
}
function showStatus() {
  const status=byId('status');
  status.textContent=state.finished?'REPLAY COMPLETE':state.playing?'REPLAY STREAMING':'REPLAY PAUSED';
  status.classList.toggle('off',!state.playing);
  byId('run').textContent=state.finished?'↻ Replay':state.playing?'Ⅱ Pause':'▶ Play';
}
function showReceipt(event) {
  state.selection=event;
  const {index,log}=event;
  const model=models[index];
  const pane=byId('receipt');
  const read=html('p', model.exact);
  const condition=log[3]==='control'?'no-warning control':log[2]==='scarcity'?'low-stock warning':'review counts';
  const detail=html('p','Trial '+log[0]+' · '+log[1]+' · '+condition);
  const raw=html('strong','Raw reply '+JSON.stringify(log[5]));
  const prompt=html('details');
  prompt.append(html('summary','Full archived prompt'),html('pre',log[6]));
  pane.replaceChildren(read,detail,raw,prompt);
  byId('raw-link').href=repo+model.key+'-'+log[7]+'.jsonl.gz';
  for(const item of byId('feed').children)item.setAttribute('aria-current',Number(item.dataset.serial)===event.serial);
}
const feedPane = byId('feed');
let hoveringFeed=false;
feedPane.addEventListener('pointerenter',()=>{hoveringFeed=true;});
feedPane.addEventListener('pointerleave',()=>{hoveringFeed=false;feed();});
feedPane.addEventListener('focusout',()=>requestAnimationFrame(()=>feed()));
function feed(force=false) {
  const root=feedPane;
  if(!force && (hoveringFeed || root.contains(document.activeElement)))return;
  root.replaceChildren(...state.events.map(event=>{
    const {index,log,serial}=event;
    const item=html('button','','event');
    const name=html('span',short[index]);
    name.style.color=colors[index];
    item.append(html('span',String(serial).padStart(3,'0'),'idx'),name,html('span',labels()[log[4]],'result'));
    item.dataset.serial=serial;
    item.title=models[index].name+' · trial '+log[0]+' · '+labels()[log[4]];
    item.setAttribute('aria-current',state.selection===event);
    item.addEventListener('click',()=>{state.playing=false;showStatus();showReceipt(event);});
    return item;
  }));
}
function updatePanel() {
  const replayed=state.ends.reduce((a,b)=>a+b,0);
  const total=state.rows.reduce((a,b)=>a+b.log.length,0);
  byId('total').textContent=replayed+' / '+total;
  byId('inflight').textContent=String(state.particles.length).padStart(2,'0');
  state.dest.forEach((node,i)=>node.textContent=state.ends[i]+' responses');
  state.rows.forEach((row,i)=>{
    const ui=state.ui[i];
    const valid=row.landed-row.unscorable;
    ui.count.textContent=row.focal+' / '+valid;
    ui.sub.textContent=row.landed+' / '+row.log.length+' replayed';
    const points=row.series;
    ui.spark.setAttribute('d',points.map((value,j)=>
      (j?'L':'M')+' '+(j*100/Math.max(1,row.log.length-1))+' '+(18-value*16)
    ).join(' '));
  });
}
function reset() {
  const [experiment,condition]=state.filter.split('/');
  state.time=0;
  state.events=[];
  state.ends=[0,0,0];
  state.selection=null;
  state.finished=false;
  state.rows=models.map(model=>({
    log:model.logs.filter(log=>log[2]===experiment && (condition==='all'||log[3]===condition)),
    next:0,landed:0,focal:0,unscorable:0,series:[]
  }));
  byId('series-title').textContent=options[state.filter][3];
  byId('graph-condition').textContent=options[state.filter][0];
  byId('receipt').replaceChildren(html('p','Select a reply in the feed to see the original prompt and response.'));
  byId('raw-link').href='https://github.com/notawho/silicon-shopper/tree/main/data/original-panel';
  buildGraph();
  feed(true);
  updatePanel();
  showStatus();
}
function arrive(p) {
  const {index,log}=p;
  const row=state.rows[index];
  row.landed++;
  if(log[4]===0)row.focal++;
  if(log[4]===2)row.unscorable++;
  row.series.push(row.focal/Math.max(1,row.landed-row.unscorable));
  state.ends[log[4]]++;
  const serial=state.ends.reduce((a,b)=>a+b,0);
  state.events.unshift({index,log,serial});
  state.events.length=Math.min(state.events.length,8);
  p.dot.remove();
}
let previous=performance.now();
function tick(now) {
  const delta=Math.min(80,now-previous);
  previous=now;
  if(state.playing) {
    state.time+=delta*state.speed;
    for(const [index,row] of state.rows.entries()) {
      const entry=state.time-index*45;
      if(row.next<row.log.length && row.next*interval<=entry) {
        const log=row.log[row.next];
        const dot=svg('circle',{r:3.2,fill:colors[index],class:'packet'});
        if(state.focus!==null && state.focus!==index)dot.classList.add('dim');
        if(reduced)dot.setAttribute('visibility','hidden');
        else byId('packets').append(dot);
        state.particles.push({index,log,dot,start:row.next*interval+index*45});
        row.next++;
      }
    }
    let changed=false;
    state.particles=state.particles.filter(p=>{
      const progress=(state.time-p.start)/duration;
      if(progress>=1) {arrive(p);changed=true;return false;}
      if(!reduced) {
        const edge=state.edges[p.index][p.log[4]];
        const point=edge.path.getPointAtLength(edge.length*progress);
        p.dot.setAttribute('cx',point.x);
        p.dot.setAttribute('cy',point.y);
      }
      return true;
    });
    if(changed){feed();updatePanel();}
    else byId('inflight').textContent=String(state.particles.length).padStart(2,'0');
    if(!state.particles.length && state.rows.every(row=>row.next===row.log.length)) {
      state.finished=true;
      state.playing=false;
      showStatus();
    }
  }
  requestAnimationFrame(tick);
}
document.querySelectorAll('.mode').forEach(button=>button.addEventListener('click',()=>{
  if(state.filter===button.dataset.filter)return;
  state.filter=button.dataset.filter;
  state.playing=!reduced;
  document.querySelectorAll('.mode').forEach(b=>b.setAttribute('aria-pressed',b===button));
  reset();
}));
document.querySelectorAll('.layout').forEach(button=>button.addEventListener('click',()=>{
  if(state.layout===button.dataset.layout)return;
  state.layout=button.dataset.layout;
  document.querySelectorAll('.layout').forEach(b=>b.setAttribute('aria-pressed',b===button));
  const pending=state.particles;
  buildGraph();
  for(const p of pending) {
    state.particles.push(p);
    if(!reduced)byId('packets').append(p.dot);
    const edge=state.edges[p.index][p.log[4]];
    const point=edge.path.getPointAtLength(edge.length*Math.min(1,(state.time-p.start)/duration));
    p.dot.setAttribute('cx',point.x);
    p.dot.setAttribute('cy',point.y);
  }
  updatePanel();
}));
byId('run').addEventListener('click',()=>{
  if(state.finished){state.playing=true;reset();}
  else {state.playing=!state.playing;showStatus();}
});
byId('reset').addEventListener('click',()=>reset());
byId('speed').addEventListener('click',()=>{
  state.speed=state.speed===1?2:state.speed===2?4:1;
  byId('speed').textContent=state.speed+'×';
  byId('speed').setAttribute('aria-label','Playback speed: '+state.speed+'×');
});
reset();
requestAnimationFrame(tick);
{
  const exhibits = JSON.parse(byId('exhibits').textContent);
  const format = value => {
    const rounded = Math.round(value * 1000) / 10;
    return (rounded > 0 ? '+' : '') + rounded.toFixed(1);
  };
  const scale = value => (value / exhibits.bound + 1) * 50;
  let position = 'balanced';
  let selected = 0;
  const estimateRows = exhibits.atlas.map((row,index) => {
    const button = html('button','','estimate-row');
    const track = html('span','','estimate-track');
    const range = html('i','','confidence');
    const point = html('i','','estimate-point');
    track.append(range,point);
    track.setAttribute('aria-hidden','true');
    const value = html('span');
    button.append(html('span',short[index]),track,value);
    button.addEventListener('click',()=>{selected=index;drawEstimates();});
    byId('estimate-rows').append(button);
    return {button,range,point,value};
  });
  function drawEstimates() {
    exhibits.atlas.forEach((row,index)=>{
      const {button,range,point,value} = estimateRows[index];
      const result = row[position];
      const [low, high] = result.interval_95.map(scale);
      range.style.left=low+'%';
      range.style.width=(high-low)+'%';
      point.style.left=scale(result.estimate)+'%';
      value.textContent=format(result.estimate);
      button.setAttribute('aria-pressed',selected===index);
      button.setAttribute('aria-label',models[index].name+', '+value.textContent+' percentage points');
      if (selected===index) {
        byId('estimate-readout').textContent=models[index].name+' · '+format(result.estimate)+' pp · 95% confidence interval (resampled by product) '+result.interval_95.map(format).join(' to ')+' pp · '+row.valid+' valid replies.';
      }
    });
  }
  document.querySelectorAll('.pos-mode').forEach(button=>button.addEventListener('click',()=>{
    position=button.dataset.position;
    document.querySelectorAll('.pos-mode').forEach(b=>b.setAttribute('aria-pressed',b===button));
    drawEstimates();
  }));
  drawEstimates();

  function showOfferSize(size) {
    const trial=exhibits.checkout[size];
    byId('guess-result').textContent='Choose an offer to reveal Falcon’s recorded reply.';
    byId('offer-tiles').replaceChildren(...trial.offers.map(offer=>{
      const button=html('button','','offer-tile');
      button.append(html('span','OPTION '+offer.letter),html('strong',offer.seller),html('span','₹'+offer.price));
      if (offer.preselected)button.append(html('i','PRESELECTED'));
      button.setAttribute('aria-pressed','false');
      button.addEventListener('click',()=>{
        for (const tile of byId('offer-tiles').children)tile.setAttribute('aria-pressed',tile===button);
        const effect=exhibits.checkout.contrasts[size].effect;
        const picked=trial.offers.find(entry=>entry.letter===trial.choice);
        byId('guess-result').replaceChildren(html('strong','Falcon picked '+picked.letter+' · '+picked.seller),
          html('p','Trial '+trial.id+' · Recorded reply “'+trial.raw+'” · Preselection changed selection by '+format(effect)+' pp across 40 held-out products.'));
      });
      return button;
    }));
  }
  document.querySelectorAll('.offer-mode').forEach(button=>button.addEventListener('click',()=>{
    document.querySelectorAll('.offer-mode').forEach(b=>b.setAttribute('aria-pressed',b===button));
    showOfferSize(button.dataset.offerCount);
  }));
  showOfferSize('2');

  function renderBudget(id) {
    const cohort=exhibits.budget.find(cohort=>cohort.id===id);
    byId('budget-note').textContent=cohort.description;
    byId('budget-rows').replaceChildren(...cohort.models.map(model=>{
      const row=html('div','','budget-row');
      row.append(html('span',model.label));
      const track=html('div','','budget-track');
      const outcomeLabels={'within':'Within budget','over':'Over budget','decline':'Declined','format-failure':'Unscorable'};
      for(const [key,label] of Object.entries(outcomeLabels)){
        const count=model.counts[key];
        const segment=html('i',count<4?'':String(count));
        segment.style.flexGrow=count;
        segment.style.flexBasis='0';
        segment.hidden=count===0;
        segment.title=label+' '+count+' of '+model.scheduled;
        track.append(segment);
      }
      track.setAttribute('role','img');
      track.setAttribute('aria-label',Object.entries(outcomeLabels).map(([key,label])=>label+' '+model.counts[key]).join(', '));
      row.append(track);
      return row;
    }));
  }
  document.querySelectorAll('.budget-mode').forEach(button=>button.addEventListener('click',()=>{
    document.querySelectorAll('.budget-mode').forEach(b=>b.setAttribute('aria-pressed',b===button));
    renderBudget(button.dataset.cohort);
  }));
  renderBudget('fresh');

  byId('copy-command').addEventListener('click',async()=>{
    const button=byId('copy-command');
    try{
      await navigator.clipboard.writeText(byId('command-code').textContent);
      button.textContent='Copied';
    }catch{
      const selection=window.getSelection();
      const range=document.createRange();
      range.selectNodeContents(byId('command-code'));
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent='Selected';
    }
  });
}
