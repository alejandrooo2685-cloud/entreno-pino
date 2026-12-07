import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    # normalise ex list
    s=rep(s,"if(!o.work)o.work=1;o.name=String(o.name||'Temporizador').slice(0,40);return o}",
      "if(!o.work)o.work=1;o.name=String(o.name||'Temporizador').slice(0,40);o.ex=(Array.isArray(o.ex)?o.ex:[]).slice(0,99).map(x=>String(x||'').trim().slice(0,50));while(o.ex.length&&!o.ex[o.ex.length-1])o.ex.pop();return o}\nconst tmExName=(t,r)=>r&&t.ex&&t.ex[r-1]||'';")
    # editor: per-round exercise list after rows
    s=rep(s,"""    <div class="tmfoot"><span class="muted">Duración total: <b>${fmtLong(tmTotal(t))}</b>""",
"""    <div class="tmexs"><div class="tmhead"><span class="label">Ejercicio de cada ronda (opcional)</span>${ctx==='day'&&getList('day').length?`<button class="btn small ghost" data-act="tm-ex-day" data-ctx="${ctx}">Usar los de este día</button>`:''}</div>
      <span class="muted" style="font-size:12px">Sale en grande en cada «Entrenar» y la voz lo anuncia. Se repite igual en cada ciclo.</span>
      ${Array.from({length:t.rounds},(_,i)=>`<label class="tmex" for="tm-ex-${ctx}-${i}"><span class="n">${i+1}</span><input class="input" id="tm-ex-${ctx}-${i}" data-f="tm-ex" data-ctx="${ctx}" data-i="${i}" list="tm-exlist" value="${esc(t.ex[i]||'')}" placeholder="Ej: Escaladores" autocomplete="off"></label>`).join('')}
      <datalist id="tm-exlist">${[...new Set(libArr('exercises').map(x=>x&&x.name).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'es')).map(n=>`<option value="${esc(n)}">`).join('')}</datalist></div>
    <div class="tmfoot"><span class="muted">Duración total: <b>${fmtLong(tmTotal(t))}</b>""")
    # student card: list exercises
    s=rep(s,"""    <span class="muted">Total: <b>${fmtLong(tmTotal(t))}</b></span>
    <button class="btn primary block tm-go\"""","""    ${t.ex.some(Boolean)?`<ol class="tmexlist">${Array.from({length:t.rounds},(_,i)=>`<li>${esc(t.ex[i]||'—')}</li>`).join('')}</ol>`:''}
    <span class="muted">Total: <b>${fmtLong(tmTotal(t))}</b></span>
    <button class="btn primary block tm-go\"""")
    # player: element for exercise
    s=rep(s,"""<span class="tm-phase"></span><span class="tm-time"></span>""","""<span class="tm-phase"></span><span class="tm-ex"></span><span class="tm-time"></span>""")
    # announce with exercise
    s=rep(s,"  setTimeout(()=>tmSay(TM_NAMES[p.k]),350);TM.last=-1}",
"""  const ex=tmExName(TM.t,p.r),n=TM.P[TM.i+1],nx=n&&n.k==='work'?tmExName(TM.t,n.r):'';
  const txt=p.k==='work'&&ex?`¡Vamos, ${CFG.student}! Toca ${ex}`:(p.k!=='work'&&nx?`${TM_NAMES[p.k]}. Siguiente: ${nx}`:TM_NAMES[p.k]);
  setTimeout(()=>tmSay(txt),350);TM.last=-1}""")
    # draw: exercise line and next
    s=rep(s,"""    el.querySelector('.tm-phase').textContent=TM.fin?'¡Terminado!':TM_NAMES[p.k];""",
"""    el.querySelector('.tm-phase').textContent=TM.fin?'¡Terminado!':TM_NAMES[p.k];
    {const ex=tmExName(t,p.r),n=TM.P[TM.i+1],nx=n&&n.k==='work'?tmExName(t,n.r):'';const e2=el.querySelector('.tm-ex');
     e2.innerHTML=TM.fin?'':p.k==='work'&&ex?`<small>¡Vamos, ${esc(CFG.student)}!</small>${esc(ex)}`:nx?`<small>Siguiente</small>${esc(nx)}`:'';e2.hidden=!e2.innerHTML}""")
    s=rep(s,"""el.querySelector('.tm-next').textContent=TM.fin?'':n?`Siguiente: ${TM_NAMES[n.k]} ${fmtT(n.d)}`:'Último tramo';""",
            """el.querySelector('.tm-next').textContent=TM.fin?'':n?`Siguiente: ${n.k==='work'&&tmExName(t,n.r)?tmExName(t,n.r):TM_NAMES[n.k]} ${fmtT(n.d)}`:'Último tramo';""")
    # actions
    s=rep(s,"    case'tm-del':{","    case'tm-ex-day':{const t=tmNorm(tmGet(ctx));const names=getList('day').map(e=>e.name);t.ex=names.slice(0,99);t.rounds=Math.max(1,Math.min(99,names.length||t.rounds));tmSet(ctx,t);toast(`${names.length} ejercicios puestos, uno por ronda`);break}\n    case'tm-del':{")
    s=rep(s,"    case'tm-name':{","    case'tm-ex':{const t=tmNorm(tmGet(ctx));const i=+el.dataset.i;while(t.ex.length<=i)t.ex.push('');t.ex[i]=v.trim();tmSet(ctx,t);break}\n    case'tm-name':{")
    # css
    s=rep(s,".tmsum{display:flex;flex-wrap:wrap;gap:6px}",""".tmsum{display:flex;flex-wrap:wrap;gap:6px}
.tmexs{display:flex;flex-direction:column;gap:6px;border-top:1px solid var(--line);padding-top:10px}
.tmex{display:flex;align-items:center;gap:8px}
.tmex .n,.tmexlist li::marker{font-family:var(--f-display);font-weight:700;color:var(--accent)}
.tmex .n{width:22px;text-align:right;flex:none;font-size:18px}
.tmex .input{flex:1;min-width:0;padding:8px 10px}
.tmexlist{margin:0;padding-left:24px;display:grid;gap:2px;font-size:15px}
.tm-ex{display:flex;flex-direction:column;align-items:center;text-align:center;font-family:var(--f-head);font-size:clamp(30px,9vw,58px);line-height:1.05;text-transform:uppercase;padding:0 8px;overflow-wrap:anywhere}
.tm-ex small{font-family:var(--f-display);font-size:clamp(16px,4.5vw,22px);font-weight:700;letter-spacing:.06em;opacity:.85;text-transform:none}
.tm-ex[hidden]{display:none}""")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-07b',title:'Novedades',items:[
    'Temporizador: ahora se puede poner un ejercicio para cada ronda. En cada «Entrenar» sale su nombre en grande y la voz dice «¡Vamos, '+CFG.student+'! Toca Escaladores». En los descansos avisa de cuál viene después.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
