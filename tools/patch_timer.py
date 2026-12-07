import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)

MODULE=r'''
/* ---------- TEMPORIZADOR DE INTERVALOS (tipo Timer Plus) ---------- */
const TM_DEF={name:'Tabata',prep:5,work:20,rest:10,rounds:8,cycles:1,cycleRest:60,cool:0};
const TM_FIELDS=[
  ['prep','Prepárate','Cuenta atrás antes de empezar','t','prep',5],
  ['work','Entrenar','Hacer el ejercicio durante este tiempo','t','work',5],
  ['rest','Descansar','Descanso entre rondas','t','rest',5],
  ['rounds','Rondas','Una ronda es entrenar + descansar','n','rounds',1],
  ['cycles','Ciclos','Veces que se repiten todas las rondas','n','cycles',1],
  ['cycleRest','Descanso entre ciclos','Recuperación entre un ciclo y otro','t','crest',15],
  ['cool','Enfriamiento','Vuelta a la calma al final (0 = no hay)','t','cool',15]];
const TM_NAMES={prep:'Prepárate',work:'Entrenar',rest:'Descansar',crest:'Descanso entre ciclos',cool:'Enfriamiento'};
const fmtT=s=>{s=Math.max(0,Math.round(s));const m=Math.floor(s/60),x=s%60;return m?`${m}:${String(x).padStart(2,'0')}`:`:${String(x).padStart(2,'0')}`};
const fmtClock=s=>{s=Math.max(0,Math.ceil(s));const m=Math.floor(s/60),x=s%60;return `${m}:${String(x).padStart(2,'0')}`};
const fmtLong=s=>{s=Math.round(s);const m=Math.floor(s/60),x=s%60;return m?`${m} min${x?` ${x} s`:''}`:`${x} s`};
const parseT=v=>{v=String(v||'').trim().replace(',','.');if(!v)return 0;if(v.includes(':')){const [m,x]=v.split(':');return Math.max(0,Math.round((+m||0)*60+(+x||0)))}return Math.max(0,Math.round(+v||0))};
function tmNorm(t){const o={...TM_DEF,...(t||{})};['prep','work','rest','cycleRest','cool'].forEach(k=>o[k]=Math.max(0,Math.min(5999,Math.round(+o[k]||0))));
  o.rounds=Math.max(1,Math.min(99,Math.round(+o.rounds||1)));o.cycles=Math.max(1,Math.min(50,Math.round(+o.cycles||1)));if(!o.work)o.work=1;o.name=String(o.name||'Temporizador').slice(0,40);return o}
function tmPhases(t){t=tmNorm(t);const P=[];
  if(t.prep)P.push({k:'prep',d:t.prep});
  for(let c=1;c<=t.cycles;c++){
    for(let r=1;r<=t.rounds;r++){P.push({k:'work',d:t.work,r,c});
      const lastR=r===t.rounds,lastC=c===t.cycles;
      if(t.rest&&!(lastR&&(lastC||t.cycleRest)))P.push({k:'rest',d:t.rest,r,c});}
    if(c<t.cycles&&t.cycleRest)P.push({k:'crest',d:t.cycleRest,c});}
  if(t.cool)P.push({k:'cool',d:t.cool});
  return P}
const tmTotal=t=>tmPhases(t).reduce((a,p)=>a+p.d,0);
function tmGet(ctx){if(ctx==='sess'){const s=sessions().find(x=>x.id===state.editSess);return s&&s.timer}const w=curWeek();return w&&dayPlan(w,DAYS[state.gymDay].k).timer}
function tmSet(ctx,t){t=t?tmNorm(t):null;
  if(ctx==='sess')saveSessions(sessions().map(s=>s.id===state.editSess?{...s,timer:t}:s));
  else patchWeek({days:{[DAYS[state.gymDay].k]:{timer:t}}})}
function tmEditor(t,ctx,done){
  if(!t)return `<button class="btn block tm-add" data-act="tm-add" data-ctx="${ctx}">⏱ Añadir temporizador al final (Tabata, intervalos…)</button>`;
  t=tmNorm(t);const show=([k])=>!(k==='cycleRest'&&t.cycles<2);
  return `<div class="tmcard edit">
    <div class="tmhead"><div><span class="label">Temporizador al final del entreno</span>${done?`<div class="statusline badge-ok">✓ ${esc(CFG.student)} lo terminó</div>`:''}</div>
      <button class="btn small ghost danger" data-act="tm-del" data-ctx="${ctx}">${state.confirm==='tmdel-'+ctx?'¿Quitar?':'Quitar'}</button></div>
    <div class="field"><label class="label" for="tm-name-${ctx}">Nombre</label><input class="input" id="tm-name-${ctx}" data-f="tm-name" data-ctx="${ctx}" value="${esc(t.name)}" placeholder="Ej: Tabata" autocomplete="off"></div>
    <div class="tmrows">${TM_FIELDS.filter(show).map(([k,l,ds,kind,c])=>`<div class="tmrow ${c}"><span class="dot" aria-hidden="true"></span><div class="tl"><b>${l}</b><span>${ds}</span></div>
      <div class="tmstep"><button type="button" data-act="tm-step" data-ctx="${ctx}" data-k="${k}" data-d="-1" aria-label="Menos ${l}">−</button><input class="input" id="tm-${k}-${ctx}" data-f="tm-val" data-ctx="${ctx}" data-k="${k}" value="${kind==='t'?fmtT(t[k]):t[k]}" inputmode="${kind==='t'?'text':'numeric'}" aria-label="${l}" autocomplete="off"><button type="button" data-act="tm-step" data-ctx="${ctx}" data-k="${k}" data-d="1" aria-label="Más ${l}">+</button></div></div>`).join('')}</div>
    <div class="tmfoot"><span class="muted">Duración total: <b>${fmtLong(tmTotal(t))}</b> · tiempos como 20, 1:30 o :45</span><button class="btn small" data-act="tm-start" data-ctx="${ctx}">▶ Probar</button></div>
  </div>`}
function tmCard(t,done){t=tmNorm(t);
  return `<div class="tmcard">
    <div class="tmhead"><div><span class="label">Al final del entreno</span><h3>⏱ ${esc(t.name)}</h3></div>${done?'<span class="statusline badge-ok">✓ Hecho</span>':''}</div>
    <div class="tmsum">${TM_FIELDS.filter(([k])=>t[k]&&!(k==='cycleRest'&&t.cycles<2)).map(([k,l,,kind,c])=>`<span class="tmchip ${c}"><span class="dot" aria-hidden="true"></span>${l} <b>${kind==='t'?fmtT(t[k]):t[k]}</b></span>`).join('')}</div>
    <span class="muted">Total: <b>${fmtLong(tmTotal(t))}</b></span>
    <button class="btn primary block tm-go" data-act="tm-start" data-ctx="day">▶ ${done?'Volver a empezar':'Empezar'}</button>
  </div>`}

/* reproductor a pantalla completa: va fuera de #app para que los refrescos no lo toquen */
const TM={on:false};
function tmSound(){try{return localStorage.getItem('tm-sound')!=='0'}catch(e){return true}}
function tmBeep(f,d,vol){if(!TM.snd||!TM.ac)return;try{const ac=TM.ac,o=ac.createOscillator(),g=ac.createGain(),t0=ac.currentTime;o.type='sine';o.frequency.value=f;
  g.gain.setValueAtTime(0.0001,t0);g.gain.exponentialRampToValueAtTime(vol||.5,t0+.01);g.gain.exponentialRampToValueAtTime(0.0001,t0+d);o.connect(g).connect(ac.destination);o.start(t0);o.stop(t0+d+.02)}catch(e){}}
function tmSay(txt){if(!TM.snd||!('speechSynthesis' in window))return;try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(txt);u.lang='es-ES';u.rate=1.05;speechSynthesis.speak(u)}catch(e){}}
function tmAnnounce(){const p=TM.P[TM.i];tmBeep(p.k==='work'?988:660,.45,.6);try{navigator.vibrate&&navigator.vibrate(p.k==='work'?[250,80,250]:300)}catch(e){}
  setTimeout(()=>tmSay(TM_NAMES[p.k]),350);TM.last=-1}
async function tmWake(){try{if(navigator.wakeLock&&!TM.wl)TM.wl=await navigator.wakeLock.request('screen');TM.wl&&TM.wl.addEventListener&&TM.wl.addEventListener('release',()=>{TM.wl=null})}catch(e){}}
function tmStart(t,opts){if(TM.on)tmClose();t=tmNorm(t);
  Object.assign(TM,{on:true,t,P:tmPhases(t),i:0,paused:false,fin:false,conf:false,snd:tmSound(),last:-1,save:opts&&opts.save,gk:opts&&opts.gk,wn:opts&&opts.wn});
  TM.total=TM.P.reduce((a,p)=>a+p.d,0);
  try{TM.ac=TM.ac||new (window.AudioContext||window.webkitAudioContext)();TM.ac.resume&&TM.ac.resume()}catch(e){}
  const el=document.createElement('div');el.id='tm';el.className='tm';el.setAttribute('role','dialog');el.setAttribute('aria-label','Temporizador '+t.name);
  el.innerHTML=`<div class="tm-top"><button class="tm-ic" data-tm="close" aria-label="Salir">✕</button><div class="tm-name">${esc(t.name)}</div><button class="tm-ic" data-tm="sound" aria-label="Sonido"></button></div>
    <button class="tm-main" data-tm="toggle" aria-label="Pausar o reanudar"><span class="tm-phase"></span><span class="tm-time"></span><span class="tm-rc"></span><span class="tm-pause">EN PAUSA · toca para seguir</span></button>
    <div class="tm-bar"><i></i></div>
    <div class="tm-info"><span class="tm-next"></span><span class="tm-left"></span></div>
    <div class="tm-ctl"><button class="tm-c" data-tm="prev" aria-label="Anterior">⏮</button><button class="tm-c big" data-tm="toggle" aria-label="Pausar o reanudar"></button><button class="tm-c" data-tm="next" aria-label="Siguiente">⏭</button></div>
    <div class="tm-all"><i></i></div>`;
  document.body.appendChild(el);document.body.classList.add('tm-open');TM.el=el;
  el.addEventListener('click',tmClick);
  TM.i=0;TM.end=Date.now()+TM.P[0].d*1000;TM.left=TM.P[0].d*1000;tmAnnounce();tmDraw(true);
  TM.iv=setInterval(tmTick,100);tmWake()}
function tmGo(i){i=Math.max(0,Math.min(TM.P.length-1,i));TM.i=i;TM.left=TM.P[i].d*1000;TM.end=Date.now()+TM.left;TM.fin=false;
  if(!TM.paused)tmAnnounce();else TM.last=-1;tmDraw(true)}
function tmTick(){if(!TM.on||TM.paused||TM.fin)return;const now=Date.now();let ch=false;
  while(now>=TM.end){if(TM.i+1>=TM.P.length){tmFinish();return}TM.i++;TM.end+=TM.P[TM.i].d*1000;ch=true}
  TM.left=TM.end-now;if(ch)tmAnnounce();
  const s=Math.ceil(TM.left/1000);if(s<=3&&s>=1&&s!==TM.last){TM.last=s;tmBeep(523,.15,.45)}
  tmDraw(ch)}
function tmFinish(){TM.fin=true;TM.left=0;tmBeep(784,.2,.6);setTimeout(()=>tmBeep(988,.2,.6),220);setTimeout(()=>tmBeep(1319,.5,.6),440);
  try{navigator.vibrate&&navigator.vibrate([300,100,300,100,500])}catch(e){}setTimeout(()=>tmSay('Terminado. ¡Buen trabajo!'),700);
  if(TM.save&&TM.wn===(curWeek()||{}).num){patchWeek({progress:{[TM.gk]:{timerDone:true}}});notify('admin',`⏱ ${CFG.student} ha terminado el temporizador «${TM.t.name}» del ${dayName(TM.gk)}.`,'tmdone-'+TM.wn+TM.gk)}
  tmDraw(true)}
function tmDraw(full){const el=TM.el;if(!el)return;const p=TM.P[TM.i],t=TM.t;
  const k=TM.fin?'done':p.k;
  if(full){el.className='tm '+k+(TM.paused?' paused':'');
    el.querySelector('.tm-phase').textContent=TM.fin?'¡Terminado!':TM_NAMES[p.k];
    el.querySelector('.tm-rc').textContent=TM.fin?'Buen trabajo 💪':(p.r?`Ronda ${p.r}/${t.rounds}${t.cycles>1?` · Ciclo ${p.c}/${t.cycles}`:''}`:p.c&&t.cycles>1?`Ciclo ${p.c} de ${t.cycles} terminado`:'');
    const n=TM.P[TM.i+1];el.querySelector('.tm-next').textContent=TM.fin?'':n?`Siguiente: ${TM_NAMES[n.k]} ${fmtT(n.d)}`:'Último tramo';
    el.querySelectorAll('[data-tm="toggle"].tm-c').forEach(b=>b.textContent=TM.fin?'↺':TM.paused?'▶':'❚❚');
    el.querySelector('[data-tm="sound"]').textContent=TM.snd?'🔊':'🔇';
    el.querySelector('[data-tm="close"]').textContent=TM.conf?'¿Salir?':'✕';el.querySelector('[data-tm="close"]').classList.toggle('conf',TM.conf)}
  const left=TM.fin?0:(TM.paused?TM.left:Math.max(0,TM.end-Date.now()));
  el.querySelector('.tm-time').textContent=TM.fin?'0:00':fmtClock(left/1000);
  el.querySelector('.tm-bar i').style.width=(TM.fin?100:100*(1-left/(p.d*1000)))+'%';
  let rest=left/1000;for(let j=TM.i+1;j<TM.P.length;j++)rest+=TM.P[j].d;if(TM.fin)rest=0;
  el.querySelector('.tm-left').textContent=TM.fin?`Total ${fmtLong(TM.total)}`:`Quedan ${fmtClock(rest)}`;
  el.querySelector('.tm-all i').style.width=(100*(1-rest/TM.total))+'%'}
function tmToggle(){if(TM.fin){TM.paused=false;tmGo(0);return}
  if(TM.paused){TM.paused=false;TM.end=Date.now()+TM.left;try{TM.ac&&TM.ac.resume()}catch(e){}tmWake()}else{TM.left=Math.max(0,TM.end-Date.now());TM.paused=true;try{speechSynthesis.cancel()}catch(e){}}
  tmDraw(true)}
function tmClick(ev){const b=ev.target.closest('[data-tm]');if(!b)return;const a=b.dataset.tm;
  if(a!=='close'&&TM.conf){TM.conf=false}
  if(a==='toggle')tmToggle();
  else if(a==='next'){if(TM.i+1<TM.P.length)tmGo(TM.i+1);else tmFinish()}
  else if(a==='prev'){const el=TM.P[TM.i].d*1000-(TM.paused?TM.left:TM.end-Date.now());tmGo(el>2500||TM.fin?(TM.fin?TM.P.length-1:TM.i):TM.i-1)}
  else if(a==='sound'){TM.snd=!TM.snd;try{localStorage.setItem('tm-sound',TM.snd?'1':'0')}catch(e){}if(!TM.snd)try{speechSynthesis.cancel()}catch(e){}}
  else if(a==='close'){if(TM.fin||TM.conf){tmClose();return}TM.conf=true;setTimeout(()=>{if(TM.on&&TM.conf){TM.conf=false;tmDraw(true)}},3000)}
  tmDraw(true)}
function tmClose(){clearInterval(TM.iv);try{speechSynthesis.cancel()}catch(e){}try{TM.wl&&TM.wl.release()}catch(e){}TM.wl=null;
  TM.el&&TM.el.remove();TM.el=null;TM.on=false;document.body.classList.remove('tm-open')}
document.addEventListener('visibilitychange',()=>{if(!TM.on)return;if(document.visibilityState==='visible'){tmWake();tmTick();tmDraw(true)}});
document.addEventListener('keydown',ev=>{if(!TM.on)return;const m={' ':'toggle',ArrowRight:'next',ArrowLeft:'prev',Escape:'close'}[ev.key];
  if(m){ev.preventDefault();ev.stopPropagation();TM.el.querySelector(`[data-tm="${m}"]`).click()}},true);
'''

CSS=r'''
/* temporizador */
.tm-add{border-style:dashed}
.tmcard{display:flex;flex-direction:column;gap:10px;border:1px solid var(--line);background:var(--bg);border-radius:14px;padding:12px}
.tmcard h3{margin:2px 0 0;font-family:var(--f-display);font-size:24px}
.tmhead{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.tmrows{display:flex;flex-direction:column;gap:6px}
.tmrow{display:flex;align-items:center;gap:10px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:8px 10px}
.tmrow .tl{flex:1;min-width:0;display:flex;flex-direction:column}
.tmrow .tl b{font-family:var(--f-display);font-size:18px;text-transform:uppercase;letter-spacing:.02em;line-height:1.1}
.tmrow .tl span{font-size:12px;color:var(--muted);line-height:1.25}
.tmcard .dot,.tmchip .dot{width:12px;height:12px;border-radius:50%;flex:none;background:var(--tc)}
.prep{--tc:#F6C21B}.work{--tc:#34C759}.rest{--tc:#FF453A}.rounds{--tc:#3DA5F4}.cycles{--tc:#FF9F0A}.crest{--tc:#FF9F0A}.cool{--tc:#5AC8FA}
.tmstep{display:flex;align-items:center;gap:4px;flex:none}
.tmstep button{width:34px;height:38px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink);font-size:20px;line-height:1;cursor:pointer}
.tmstep .input{width:64px;text-align:center;font-family:var(--f-display);font-size:20px;font-weight:700;padding:6px 4px}
.tmfoot{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;font-size:13px}
.tmsum{display:flex;flex-wrap:wrap;gap:6px}
.tmchip{display:inline-flex;align-items:center;gap:6px;font-size:13px;background:var(--surface);border:1px solid var(--line);border-radius:99px;padding:4px 10px}
.tmchip b{font-family:var(--f-display);font-size:16px}
body.tm-open{overflow:hidden}
.tm{position:fixed;inset:0;z-index:1000;display:flex;flex-direction:column;gap:12px;padding:max(14px,env(safe-area-inset-top)) 16px max(18px,env(safe-area-inset-bottom));
  background:var(--tb);color:var(--tf);transition:background .35s;font-family:var(--f-display);user-select:none;-webkit-user-select:none}
.tm.prep{--tb:#F6C21B;--tf:#1a1505}.tm.work{--tb:#1FA64A;--tf:#fff}.tm.rest{--tb:#E0362B;--tf:#fff}.tm.crest{--tb:#F08A0C;--tf:#1d1200}.tm.cool{--tb:#1E8FC9;--tf:#fff}.tm.done{--tb:#0C0B09;--tf:#F6C21B}
.tm button{color:inherit;font:inherit;background:none;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
.tm-top{display:flex;align-items:center;gap:10px}
.tm-name{flex:1;text-align:center;font-family:var(--f-head);font-size:24px;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tm-ic{min-width:48px;height:48px;border-radius:24px;background:rgba(0,0,0,.18)!important;font-size:20px;padding:0 12px}
.tm-ic.conf{background:rgba(0,0,0,.45)!important;font-size:16px;font-weight:700}
.tm-main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:0}
.tm-phase{font-family:var(--f-head);font-size:clamp(34px,10vw,64px);text-transform:uppercase;letter-spacing:.03em;line-height:1}
.tm-time{font-family:var(--f-head);font-size:clamp(110px,40vw,300px);line-height:.95;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.tm-rc{font-size:clamp(20px,6vw,30px);font-weight:700;opacity:.9}
.tm-pause{display:none;margin-top:6px;font-size:16px;font-weight:700;letter-spacing:.08em;background:rgba(0,0,0,.25);padding:6px 14px;border-radius:99px}
.tm.paused .tm-pause{display:block}.tm.paused .tm-time{opacity:.55}
.tm-bar,.tm-all{height:8px;border-radius:99px;background:rgba(0,0,0,.2);overflow:hidden}.tm-all{height:4px}
.tm-bar i,.tm-all i{display:block;height:100%;width:0;background:currentColor;border-radius:99px}
.tm-info{display:flex;justify-content:space-between;gap:10px;font-size:18px;font-weight:700}
.tm-ctl{display:flex;align-items:center;justify-content:center;gap:28px}
.tm-c{width:64px;height:64px;border-radius:50%;background:rgba(0,0,0,.18)!important;font-size:24px}
.tm-c.big{width:92px;height:92px;font-size:34px;background:rgba(0,0,0,.3)!important}
.tm.done .tm-c,.tm.done .tm-ic{background:rgba(246,194,27,.14)!important}
'''

for f in sys.argv[1:]:
    s=open(f).read()
    s=rep(s,"/* ---------- avisos por Telegram ---------- */",MODULE+"\n/* ---------- avisos por Telegram ---------- */")
    i=s.rindex("</style>",0,s.index("<script"))if False else s.index("</style>",s.index("</style>")+1);s=s[:i]+CSS+s[i:]
    # admin day editor
    s=rep(s,"""    if(list.length)html+=`<button class="btn ghost small" data-act="day-to-sess" style="align-self:flex-start">Guardar este entreno como sesión</button>`;""",
"""    html+=tmEditor(p.timer,'day',g.timerDone);
    if(list.length||p.timer)html+=`<button class="btn ghost small" data-act="day-to-sess" style="align-self:flex-start">Guardar este entreno como sesión</button>`;""")
    # student day
    s=rep(s,"""    if(!list.length)html+=`<div class="empty"><span>Adri todavía no ha añadido ejercicios a este entreno.</span></div>`;""",
            """    if(!list.length&&!p.timer)html+=`<div class="empty"><span>Adri todavía no ha añadido ejercicios a este entreno.</span></div>`;""")
    s=rep(s,"""        </div><span class="n">${i+1}</span></div>`}).join('')}</div>`;
  }
  html+=`<div class="field"><span class="label">¿Cómo fue?</span>""","""        </div><span class="n">${i+1}</span></div>`}).join('')}</div>`;
    if(p.timer)html+=tmCard(p.timer,g.timerDone);
  }
  html+=`<div class="field"><span class="label">¿Cómo fue?</span>""")
    # session editor
    s=rep(s,"""      :`<div class="empty"><span>Añade los ejercicios de esta sesión. Para cada uno puedes poner el trabajo, las series, las repeticiones y el peso de cada serie.</span></div>`}
    <button class="btn block" data-act="sess-back">Listo</button>""","""      :`<div class="empty"><span>Añade los ejercicios de esta sesión. Para cada uno puedes poner el trabajo, las series, las repeticiones y el peso de cada serie.</span></div>`}
    ${tmEditor(s.timer,'sess')}
    <button class="btn block" data-act="sess-back">Listo</button>""")
    # session list shows timer
    s=rep(s,"""<b>${esc(s.name)}</b>${tagChips(s)}<span>${ex.length} ejercicio${ex.length===1?'':'s'}${groups.length?' · '+esc(groups.join(', ')):''}</span>""",
            """<b>${esc(s.name)}</b>${tagChips(s)}<span>${ex.length} ejercicio${ex.length===1?'':'s'}${groups.length?' · '+esc(groups.join(', ')):''}${s.timer?' · ⏱ '+esc(tmNorm(s.timer).name):''}</span>""")
    # sess-load copies timer
    s=rep(s,"const patch={type:'gym',exercises:append?[...getList('day'),...ex]:ex,sessionName:s.name};",
            "const patch={type:'gym',exercises:append?[...getList('day'),...ex]:ex,sessionName:s.name};if(s.timer)patch.timer=tmNorm(s.timer);else if(!append)patch.timer=null;")
    s=rep(s,"saveSessions([...sessions(),{id:uid(),name,exercises:getList('day').map(e=>({...e,uid:uid()}))}]);",
            "saveSessions([...sessions(),{id:uid(),name,exercises:getList('day').map(e=>({...e,uid:uid()})),...(p.timer?{timer:tmNorm(p.timer)}:{})}]);")
    s=rep(s,"saveSessions([...sessions(),{id:uid(),name:s.name+' (copia)',exercises:","saveSessions([...sessions(),{id:uid(),name:s.name+' (copia)',tags:sTags(s),...(s.timer?{timer:s.timer}:{}),exercises:")
    s=rep(s,"name:exists?s.name+' (de '+g.name+')':s.name,tags:sTags(s),exercises:","name:exists?s.name+' (de '+g.name+')':s.name,tags:sTags(s),...(s.timer?{timer:s.timer}:{}),exercises:")
    # actions
    s=rep(s,"    case'sess-filter':","""    case'tm-add':{tmSet(ctx,TM_DEF);if(ctx==='day'&&isAdmin())notify('alumno',`⏱ Adri te ha puesto un temporizador al final del entreno del ${dayName(DAYS[state.gymDay].k)}.`,'tmadd-'+(w&&w.num)+DAYS[state.gymDay].k);break}
    case'tm-del':{if(state.confirm!=='tmdel-'+ctx){state.confirm='tmdel-'+ctx;break}state.confirm=null;tmSet(ctx,null);break}
    case'tm-step':{const t=tmNorm(tmGet(ctx));const fd=TM_FIELDS.find(x=>x[0]===b.dataset.k);if(!fd)break;t[fd[0]]=Math.max(fd[3]==='n'?1:0,(+t[fd[0]]||0)+(+b.dataset.d)*fd[5]);tmSet(ctx,t);break}
    case'tm-start':{const t=tmGet(ctx);if(!t)break;const k=DAYS[state.gymDay].k;tmStart(t,{save:ctx==='day'&&state.role==='alumno',gk:k,wn:w&&w.num});return}
    case'sess-filter':""")
    s=rep(s,"    case'sess-tag':{","""    case'tm-name':{const t=tmNorm(tmGet(ctx));t.name=v.trim()||'Temporizador';tmSet(ctx,t);break}
    case'tm-val':{const t=tmNorm(tmGet(ctx));const k=el.dataset.k;const fd=TM_FIELDS.find(x=>x[0]===k);if(!fd)break;t[k]=fd[3]==='n'?Math.max(1,parseInt(v,10)||1):parseT(v);tmSet(ctx,t);render();break}
    case'sess-tag':{""")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-07',only:'admin',title:'Novedades',items:[
    'Temporizador de intervalos (como Timer Plus): en el día de gimnasio o dentro de una sesión pulsa «Añadir temporizador» y pon preparación, entrenar, descansar, rondas, ciclos, descanso entre ciclos y enfriamiento. Con «Probar» lo ves tal cual le saldrá a '+CFG.student+'.'
  ]},
  {v:'2026-12-07',only:'alumno',title:'Novedades',items:[
    'Temporizador de intervalos: cuando Adri te ponga uno (por ejemplo un Tabata), te sale al final del entreno con el botón «Empezar». Pantalla completa con un color para cada fase, pitidos y voz, pausa y reanudar tocando la pantalla, y botones para saltar o volver atrás.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
