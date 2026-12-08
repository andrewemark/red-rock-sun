// Layout-shift harness for the viewer (task viewer-layout-shift). Paste into the page's console (or eval it), then e.g.
//   await H.time()   await H.date()   await H.click('#mDay')   await H.tips()   H.load()
// Each returns the elements whose box (left, top, width, height in page coordinates) changed, grouped by how it changed.
window.H=(()=>{
const key=e=>{if(e.id)return '#'+e.id;if(e===document.body)return 'body';const p=e.parentElement,sib=[...p.children].filter(c=>c.tagName===e.tagName);
  return key(p)+'>'+e.tagName.toLowerCase()+(typeof e.className==='string'&&e.className.trim()?'.'+e.className.trim().split(/\s+/).filter(c=>c!=='open').join('.'):'')+(sib.length>1?'['+sib.indexOf(e)+']':'')};
const snap=()=>{const o={};for(const e of document.body.querySelectorAll('*')){if(/^(SCRIPT|STYLE|OPTION|OPTGROUP|BR|B|I)$/.test(e.tagName)||e.closest('.tipbox')||e.closest('#labels')||e.closest('#ticks'))continue;
  if(e.classList.contains('z'))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;o[key(e)]=[r.left+scrollX,r.top+scrollY,r.width,r.height]}
  o['(page height)']=[0,0,0,document.documentElement.scrollHeight];return o};
const raf=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,0))));
// elements whose box differs anywhere in a list of snapshots, grouped by the size of the change (px)
const movers=snaps=>{const keys=new Set(snaps.flatMap(s=>Object.keys(s))),g={};
  for(const k of keys){const have=snaps.filter(s=>s[k]);let sig;
    if(have.length<snaps.length)sig='appears/disappears';
    else{const rg=[0,1,2,3].map(i=>{const v=snaps.map(s=>s[k][i]);return Math.round((Math.max(...v)-Math.min(...v))*10)/10});if(rg.every(v=>v<=.5))continue;
      sig=['x','y','w','h'].map((n,i)=>rg[i]>.5?n+'±'+rg[i]:'').filter(Boolean).join(' ')}
    (g[sig]||=[]).push(k)}
  return Object.fromEntries(Object.entries(g).map(([s,ks])=>[s,ks.length>4?ks.slice(0,4).concat('+'+(ks.length-4)+' more'):ks]))};
const fire=(el,type)=>el.dispatchEvent(new Event(type,{bubbles:true}));
const q=s=>document.querySelector(s);
return{snap,movers,raf,
  // canyon map only: do the wall labels on the map move as the time changes? (how many, and by how much at most)
  async labels(step=30){const inp=q('#time'),keep=inp.value,S=[];for(let m=240;m<=1230;m+=step){inp.value=m;fire(inp,'input');await raf();S.push([...document.querySelectorAll('.wl')].map(b=>{const r=b.getBoundingClientRect();return[r.left,r.top,r.width]}))}
    inp.value=keep;fire(inp,'input');await raf();const rg=S[0].map((_,k)=>[0,1,2].map(i=>{const v=S.map(s=>s[k][i]);return Math.round(Math.max(...v)-Math.min(...v))}));
    return{labels:rg.length,moved:rg.filter(r=>r[0]>1||r[1]>1).length,maxShift:Math.max(...rg.map(r=>Math.max(r[0],r[1]))),maxWidthChange:Math.max(...rg.map(r=>r[2]))}},
  // drag the time slider across its whole range
  async time(step=30){const inp=q('#time'),keep=inp.value,S=[];for(let m=240;m<=1230;m+=step){inp.value=m;fire(inp,'input');await raf();S.push(snap())}inp.value=keep;fire(inp,'input');await raf();return movers(S)},
  // step the date through a year (the 21st of each month)
  async date(){const inp=q('#date'),keep=inp.value,S=[];for(let m=1;m<=12;m++){inp.value=`2026-${String(m).padStart(2,'0')}-21`;fire(inp,'change');await raf();S.push(snap())}
    inp.value=keep;fire(inp,'change');await raf();return movers(S)},
  // click something and compare before and after
  async click(sel,wait=0){const a=snap();q(sel).click();await raf();if(wait)await new Promise(r=>setTimeout(r,wait));const b=snap();return movers([a,b])},
  // open each "more info" note in turn
  async tips(){const out={};for(const t of document.querySelectorAll('.tip')){if(!t.getClientRects().length)continue;const a=snap();t.click();await raf();const b=snap();t.click();await raf();const c=snap();out[t.textContent.trim().slice(0,30)]=movers([a,b,c])}return out},
  // the browser's own layout-shift entries since the page started (loading)
  load(){return new Promise(res=>{const out=[],po=new PerformanceObserver(l=>{for(const e of l.getEntries())out.push({t:Math.round(e.startTime),score:+e.value.toFixed(4),
    moved:e.sources.slice(0,4).map(s=>(s.node&&s.node.nodeType===1?key(s.node):'(text)')+' y '+Math.round(s.previousRect.y)+'→'+Math.round(s.currentRect.y)+' h '+Math.round(s.previousRect.height)+'→'+Math.round(s.currentRect.height))})});po.observe({type:'layout-shift',buffered:true});
    setTimeout(()=>{po.disconnect();res({total:+out.reduce((a,e)=>a+e.score,0).toFixed(4),entries:out.filter(e=>e.score>=.0005)})},50)})},
  // everything on a wall page: date steps, the three colour buttons, Play, the notes
  async rest(){const o={date:await this.date()};for(const b of['#mDay','#mEnergy','#mNow'])if(q(b).getClientRects().length)o[b]=await this.click(b);o.play=await this.click('#play',500);q('#play').click();await raf();o.tips=await this.tips();return o}}})();
