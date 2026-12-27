import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
MOD=r'''
/* ---------- CARRERAS (marca de Strava) ---------- */
const runSecs=r=>r?((+r.h||0)*3600+(+r.m||0)*60+(+r.s||0)):0;
const runKm=r=>{const n=num(r&&r.km);return n!=null&&n>0?n:null};
const runKmh=r=>{const n=num(r&&r.kmh);if(n!=null&&n>0)return n;const km=runKm(r),t=runSecs(r);return km&&t?km/(t/3600):null};
const fmtHMS=t=>{t=Math.round(t);const h=Math.floor(t/3600),m=Math.floor(t%3600/60),x=t%60;return h?`${h}:${String(m).padStart(2,'0')}:${String(x).padStart(2,'0')}`:`${m}:${String(x).padStart(2,'0')}`};
const fmtTot=t=>{t=Math.round(t);const h=Math.floor(t/3600),m=Math.floor(t%3600/60),x=t%60;return `${h} h ${String(m).padStart(2,'0')} min ${String(x).padStart(2,'0')} s`};
const fmtPace=kmh=>{if(!kmh)return'';const p=3600/kmh;return `${Math.floor(p/60)}:${String(Math.round(p%60)).padStart(2,'0').replace('60','59')} min/km`};
const fmtKmh=v=>fmtNum(v)+' km/h';
const fmtKm=v=>(Math.round(v*100)/100).toLocaleString('es-ES')+' km';
function runList(skip){const out=[];weekList().forEach(w=>Object.entries(w.progress||{}).forEach(([k,g])=>{if(!g||!g.run)return;if(skip&&skip.w===w.num&&skip.k===k)return;
  const r=g.run,km=runKm(r),t=runSecs(r),v=runKmh(r);if(!km&&!t&&!v)return;
  const p=dayPlan(w,k);out.push({w:w.num,k,km,t,v,name:p.sport==='Otro'?(p.sportOther||'Carrera'):(p.sport||'Carrera')})}));
  return out.sort((a,b)=>a.w-b.w||dayIdx(a.k.split('_')[0])-dayIdx(b.k.split('_')[0]))}
function runStats(l){const s={n:l.length,tot:0,km:0,bestV:null,bestK:null};l.forEach(x=>{s.tot+=x.t;s.km+=x.km||0;
  if(x.v&&(!s.bestV||x.v>s.bestV.v))s.bestV=x;if(x.km&&(!s.bestK||x.km>s.bestK.km))s.bestK=x});return s}
function runStatsHTML(s){return `<div class="pstats runstats">
  <div class="pstat"><span class="label">Mejor ritmo</span><b>${s.bestV?fmtKmh(s.bestV.v):'—'}</b>${s.bestV?`<small>${fmtPace(s.bestV.v)} · Semana ${s.bestV.w}, ${esc(dayName(s.bestV.k))}</small>`:''}</div>
  <div class="pstat"><span class="label">Distancia más larga</span><b>${s.bestK?fmtKm(s.bestK.km):'—'}</b>${s.bestK?`<small>Semana ${s.bestK.w}, ${esc(dayName(s.bestK.k))}</small>`:''}</div>
  <div class="pstat wide"><span class="label">Tiempo total corriendo</span><b>${fmtTot(s.tot)}</b><small>${s.n} carrera${s.n===1?'':'s'} · ${fmtKm(s.km)} en total</small></div></div>`}
function runCard(full){const l=runList();if(!l.length&&!full)return'';const s=runStats(l);
  return `<div class="card"><div class="card-head"><div><div class="label">Récords de carrera</div><h2>Carrera</h2></div><span class="muted">🏃</span></div>
    ${l.length?runStatsHTML(s):`<span class="muted">Cuando Adri marque un deporte como carrera y ${isAdmin()?esc(CFG.student)+' apunte':'apuntes'} el tiempo, la distancia y el ritmo, aquí saldrán los récords.</span>`}
    ${full&&l.length?`<details class="pdet" open><summary>Todas las carreras</summary><table class="ptable"><thead><tr><th>Día</th><th>Distancia</th><th>Tiempo</th><th>Ritmo</th></tr></thead>
      <tbody>${[...l].reverse().map(x=>`<tr><td>S${x.w} · ${esc(dayName(x.k))}</td><td>${x.km?fmtKm(x.km):'—'}${s.bestK===x?' 🏆':''}</td><td>${x.t?fmtHMS(x.t):'—'}</td><td>${x.v?fmtKmh(x.v):'—'}${s.bestV===x?' 🏆':''}${x.v?`<br><small class="muted">${fmtPace(x.v)}</small>`:''}</td></tr>`).join('')}</tbody></table></details>`:''}
  </div>`}
function runForm(g){const r=g.run||{};const auto=!num(r.kmh)&&runKmh(r);
  const inp=(k,ph,w,mode)=>`<input class="input" id="run-${k}" data-f="run" data-k="${k}" value="${esc(r[k]??'')}" placeholder="${ph}" inputmode="${mode||'numeric'}" autocomplete="off" style="width:${w}px" aria-label="${ph}">`;
  return `<div class="runbox"><span class="label">Marca de la carrera</span>
    <div class="runf"><span class="rl">Tiempo</span><div class="hms">${inp('h','h',52)}<span>h</span>${inp('m','min',60)}<span>min</span>${inp('s','s',56)}<span>s</span></div></div>
    <div class="runf"><span class="rl">Distancia</span><div class="hms">${inp('km','0,0',90,'decimal')}<span>km</span></div></div>
    <div class="runf"><span class="rl">Ritmo</span><div class="hms">${inp('kmh',auto?fmtNum(auto):'0,0',90,'decimal')}<span>km/h</span></div></div>
    ${runKmh(r)?`<span class="muted" style="font-size:13px">${auto?'Calculado con el tiempo y la distancia: ':''}${fmtKmh(runKmh(r))} = ${fmtPace(runKmh(r))}</span>`:''}
  </div>`}
function runSummary(g){const r=g&&g.run;if(!r)return'';const km=runKm(r),t=runSecs(r),v=runKmh(r);if(!km&&!t&&!v)return'';
  return `<div class="runsum">🏃 ${km?`<b>${fmtKm(km)}</b>`:''}${t?` en <b>${fmtHMS(t)}</b>`:''}${v?` · <b>${fmtKmh(v)}</b> (${fmtPace(v)})`:''}</div>`}
function runCheck(){const w=curWeek();if(!w)return;const k=GK();const g=dayProg(w,k);const r=g.run;if(!r)return;
  const km=runKm(r),v=runKmh(r),t=runSecs(r);const prev=runStats(runList({w:w.num,k}));const msgs=[];
  if(v&&prev.n&&(!prev.bestV||v>prev.bestV.v+1e-9))msgs.push(`mejor ritmo: ${fmtKmh(v)}`);
  if(km&&prev.n&&(!prev.bestK||km>prev.bestK.km+1e-9))msgs.push(`distancia más larga: ${fmtKm(km)}`);
  if(msgs.length){toast('🏆 ¡Nuevo récord! '+msgs.join(' y '));notify('admin',`🏆 ${CFG.student}: nuevo récord de carrera (${msgs.join(', ')}).`,'runrec-'+w.num+k)}
  if(km&&t)notify('admin',`🏃 ${CFG.student} ha apuntado su carrera del ${dayName(k)}: ${fmtKm(km)} en ${fmtHMS(t)}${v?` (${fmtKmh(v)})`:''}.`,'run-'+w.num+k)}
'''
CSS=r'''
.runbox{display:flex;flex-direction:column;gap:8px;border:1px solid var(--line);border-radius:14px;padding:12px;background:var(--bg)}
.runf{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.runf .rl{width:72px;font-weight:700;font-size:14px}
.hms{display:flex;align-items:center;gap:5px;flex-wrap:wrap}
.hms .input{text-align:center;padding:8px 6px;font-weight:700}
.hms span{color:var(--muted);font-size:13px}
.runsum{font-size:14px;line-height:1.5}
.runstats .pstat small{display:block;color:var(--muted);font-size:12px;font-weight:500;margin-top:2px}
.runstats .pstat.wide{grid-column:1/-1}
'''
for f in sys.argv[1:]:
    s=open(f).read()
    s=rep(s,"/* ---------- avisos por Telegram ---------- */",MOD+"\n/* ---------- avisos por Telegram ---------- */")
    i=s.index("</style>",s.index("</style>")+1);s=s[:i]+CSS+s[i:]
    # coach sport toggle + summary
    s=rep(s,"""      ${progressBadge(dayProg(w,GK()))}
      ${(dayProg(w,GK()).photos||[]).length?""","""      <button class="chip runchip" data-act="sport-run" aria-pressed="${!!p.run}">🏃 Es carrera: pedir foto de Strava y la marca</button>
      ${progressBadge(dayProg(w,GK()))}
      ${runSummary(dayProg(w,GK()))}
      ${(dayProg(w,GK()).photos||[]).length?""")
    # student sport
    s=rep(s,"""    html+=`<div class="field"><span class="label">Fotos para Adri</span><span class="muted" style="font-size:13px">Sube una captura de Strava, del reloj o lo que quieras enseñarle.</span>""",
"""    if(p.run)html+=runForm(g);
    html+=`<div class="field"><span class="label">${p.run?'Foto de Strava':'Fotos para Adri'}</span><span class="muted" style="font-size:13px">${p.run?'Adri te pide la captura de Strava de esta carrera.':'Sube una captura de Strava, del reloj o lo que quieras enseñarle.'}</span>""")
    # actions
    s=rep(s,"    case'sport-pick':","""    case'sport-run':{const p=dayPlan(w,GK());patchWeek({days:{[GK()]:{run:!p.run}}});if(!p.run)notify('alumno',`🏃 Adri quiere la marca de tu carrera del ${dayName(GK())}: foto de Strava, tiempo, distancia y ritmo.`,'runask-'+(w&&w.num)+GK());break}
    case'sport-pick':""")
    s=rep(s,"    case'sport-h':","""    case'run':{const k=el.dataset.k;let val=v.trim().replace(/[^0-9.,]/g,'');if(['h','m','s'].includes(k))val=val?String(Math.max(0,Math.min(k==='h'?99:59,parseInt(val,10)||0))):'';
      patchWeek({progress:{[gk]:{run:{[k]:val}}}});runCheck();render();break}
    case'sport-h':""")
    # views
    s=rep(s,"""  return `<div class="card"><div class="card-head"><div><div class="label">Tus récords</div><h2>Pesos máximos</h2></div></div>""",
            """  return runCard(false)+`<div class="card"><div class="card-head"><div><div class="label">Tus récords</div><h2>Pesos máximos</h2></div></div>""")
    s=rep(s,"""  if(!all.length)return `<div class="card"><div class="card-head"><div><div class="label">Pesos máximos</div><h2>Progreso</h2></div></div>${intro}""",
            """  if(!all.length)return runCard(false)+`<div class="card"><div class="card-head"><div><div class="label">Pesos máximos</div><h2>Progreso</h2></div></div>${intro}""")
    s=rep(s,"""  return `<div class="card"><div class="card-head"><div><div class="label">Pesos máximos · ${esc(sel.ex.group||'')}</div>""",
            """  return runCard(true)+`<div class="card"><div class="card-head"><div><div class="label">Pesos máximos · ${esc(sel.ex.group||'')}</div>""")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-27',only:'admin',title:'Novedades',items:[
    'Carreras: en un día de deporte pulsa «🏃 Es carrera» y '+CFG.student+' tendrá que subir la foto de Strava y apuntar tiempo, distancia y ritmo. En Máximos y Progreso salen su mejor ritmo, su distancia más larga y el tiempo total que lleva corriendo.'
  ]},
  {v:'2026-12-27',only:'alumno',title:'Novedades',items:[
    'Carreras: cuando Adri marque un deporte como carrera, sube la foto de Strava y apunta el tiempo (h, min, s), la distancia en km y el ritmo en km/h (si lo dejas vacío se calcula solo). En Máximos y Progreso verás tu mejor ritmo, tu distancia más larga y el tiempo total que llevas corriendo.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
