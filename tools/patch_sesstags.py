import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    # helpers
    s=rep(s,"const saveSessions=list=>","""const sTags=s=>Array.isArray(s&&s.tags)?s.tags:[];
const allTags=()=>{const m=new Map();sessions().forEach(s=>sTags(s).forEach(t=>{const k=norm(t);if(!m.has(k))m.set(k,{t,n:0});m.get(k).n++}));return [...m.values()].sort((a,b)=>a.t.localeCompare(b.t,'es'))};
const sessFilter=list=>{const f=state.sessTag;if(!f)return list;if(f==='__none')return list.filter(s=>!sTags(s).length);return list.filter(s=>sTags(s).some(t=>norm(t)===f))};
const sortSess=list=>[...list].sort((a,b)=>{const ta=sTags(a)[0]||'\\uffff',tb=sTags(b)[0]||'\\uffff';return ta.localeCompare(tb,'es')||(a.name||'').localeCompare(b.name||'','es')});
function tagBar(){const tags=allTags();if(!tags.length)return'';const f=state.sessTag;const none=sessions().filter(s=>!sTags(s).length).length;
  return `<div class="tagbar" role="group" aria-label="Filtrar por etiqueta"><button class="tagf" data-act="sess-filter" data-t="" aria-pressed="${!f}">Todas</button>${tags.map(x=>`<button class="tagf" data-act="sess-filter" data-t="${esc(norm(x.t))}" aria-pressed="${f===norm(x.t)}">${esc(x.t)} <small>${x.n}</small></button>`).join('')}${none?`<button class="tagf" data-act="sess-filter" data-t="__none" aria-pressed="${f==='__none'}">Sin etiqueta <small>${none}</small></button>`:''}</div>`}
const tagChips=s=>sTags(s).length?`<span class="stags">${sTags(s).map(t=>`<span class="stag">${esc(t)}</span>`).join('')}</span>`:'';
const saveSessions=list=>""")
    # list view
    s=rep(s,"""    ${list.length?`<div class="hist">${list.map(s=>{const ex=(s.exercises||[]).map(normEx);const groups=[...new Set(ex.map(e=>e.group).filter(Boolean))];
      return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b><span>${ex.length} ejercicio${ex.length===1?'':'s'}${groups.length?' · '+esc(groups.join(', ')):''}</span></div>""",
"""    ${tagBar()}
    ${list.length?`<div class="hist">${sortSess(sessFilter(list)).map(s=>{const ex=(s.exercises||[]).map(normEx);const groups=[...new Set(ex.map(e=>e.group).filter(Boolean))];
      return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b>${tagChips(s)}<span>${ex.length} ejercicio${ex.length===1?'':'s'}${groups.length?' · '+esc(groups.join(', ')):''}</span></div>""")
    # editor
    s=rep(s,"""    <button class="btn primary block" data-act="open-picker" data-ctx="sess">+ Añadir ejercicio</button>
    ${list.length?`<div class="exlist">${list.map((e,i)=>exEditorHTML(e,i,list.length,'sess',null))""",
"""    <div class="field"><label class="label" for="sess-tag">Etiquetas</label>
      ${sTags(s).length?`<div class="stags">${sTags(s).map(t=>`<span class="stag">${esc(t)}<button type="button" data-act="sess-tag-del" data-t="${esc(t)}" aria-label="Quitar etiqueta ${esc(t)}">×</button></span>`).join('')}</div>`:''}
      <input class="input" id="sess-tag" data-f="sess-tag" placeholder="Escribe una etiqueta y pulsa Intro. Ej: Patrones de rodilla, Tabata" autocomplete="off">
      ${(()=>{const have=new Set(sTags(s).map(norm));const sug=allTags().filter(x=>!have.has(norm(x.t)));return sug.length?`<div class="stags">${sug.map(x=>`<button type="button" class="stag add" data-act="sess-tag-add" data-t="${esc(x.t)}">+ ${esc(x.t)}</button>`).join('')}</div>`:''})()}
    </div>
    <button class="btn primary block" data-act="open-picker" data-ctx="sess">+ Añadir ejercicio</button>
    ${list.length?`<div class="exlist">${list.map((e,i)=>exEditorHTML(e,i,list.length,'sess',null))""")
    # load modal
    s=rep(s,"""      <div class="modal-body">${list.length?list.map(s=>{const n=(s.exercises||[]).length;return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b><span>""",
"""      ${tagBar()}</div>
      <div class="modal-body">${list.length?sortSess(sessFilter(list)).map(s=>{const n=(s.exercises||[]).length;return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b>${tagChips(s)}<span>""")
    s=rep(s,"""«Añadir» la pone detrás.</span>`:''}</div>
      ${tagBar()}</div>""","""«Añadir» la pone detrás.</span>`:''}
      ${tagBar()}</div>""")
    # actions
    s=rep(s,"    case'sess-back':state.editSess=null;break;","""    case'sess-back':state.editSess=null;break;
    case'sess-filter':state.sessTag=b.dataset.t||null;break;
    case'sess-tag-add':{const t=b.dataset.t;saveSessions(sessions().map(x=>x.id===state.editSess&&!sTags(x).some(y=>norm(y)===norm(t))?{...x,tags:[...sTags(x),t]}:x));break}
    case'sess-tag-del':{const t=b.dataset.t;saveSessions(sessions().map(x=>x.id===state.editSess?{...x,tags:sTags(x).filter(y=>y!==t)}:x));break}""")
    s=rep(s,"    case'sess-name':{","""    case'sess-tag':{const t=v.trim().replace(/\\s+/g,' ');el.value='';if(!t)break;const known=allTags().find(x=>norm(x.t)===norm(t));const tt=known?known.t:t;
      saveSessions(sessions().map(x=>x.id===state.editSess&&!sTags(x).some(y=>norm(y)===norm(tt))?{...x,tags:[...sTags(x),tt]}:x));render();setTimeout(()=>document.getElementById('sess-tag')?.focus(),0);break}
    case'sess-name':{""")
    # import keeps tags
    s=rep(s,"name:exists?s.name+' (de '+g.name+')':s.name,exercises:","name:exists?s.name+' (de '+g.name+')':s.name,tags:sTags(s),exercises:")
    s=rep(s,".sessrow .info span{font-size:13px;color:var(--muted)}\n",""".sessrow .info span{font-size:13px;color:var(--muted)}
.stags{display:flex;flex-wrap:wrap;gap:5px;margin:4px 0 2px}
.stag{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:700;color:var(--accent);background:color-mix(in srgb,var(--accent) 14%,transparent);border:1px solid color-mix(in srgb,var(--accent) 35%,transparent);padding:2px 9px;border-radius:99px;line-height:1.5}
.stag button{border:0;background:none;color:inherit;font:inherit;font-size:15px;line-height:1;padding:0 0 0 2px;cursor:pointer}
button.stag.add{background:none;border-style:dashed;color:var(--muted);cursor:pointer;font-family:inherit}
.tagbar{display:flex;gap:6px;overflow-x:auto;padding:2px 0 4px;scrollbar-width:none;margin-top:8px}
.tagbar::-webkit-scrollbar{display:none}
.tagf{flex:none;border:1px solid var(--line);background:var(--surface-2);color:var(--ink);border-radius:99px;padding:6px 12px;font:inherit;font-size:13px;font-weight:600;cursor:pointer;white-space:nowrap}
.tagf small{color:var(--muted);font-weight:500;margin-left:2px}
.tagf[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.tagf[aria-pressed="true"] small{color:inherit;opacity:.75}
""")
    s=rep(s,"newSess:'', editSess:null,","newSess:'', editSess:null, sessTag:null,")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-03',title:'Novedades',items:[
    'Para Adri: etiquetas en las sesiones (por ejemplo «Patrones de rodilla» o «Tabata»). Se ponen al editar cada sesión y arriba de la lista puedes filtrar por etiqueta, también al cargar una sesión en un día.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
