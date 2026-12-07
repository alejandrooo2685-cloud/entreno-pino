"""8-dic: varias sesiones por día, descripción de sesión, etiquetas compartidas,
barra de etiquetas sin cortes, pestaña Progreso (gráfica de máximos) y borrar sugerencias.
Uso: python3 tools/patch_dic08.py alex/index.html juanma/index.html"""
import sys, re


def patch(s):
    def R(a, b, cnt=1):
        nonlocal s
        n = s.count(a)
        assert n == cnt, (n, a[:110])
        s = s.replace(a, b)

    # ============ 1. barra de etiquetas: que bajen de línea (en PC no se podía llegar a las de la derecha) ============
    R(".tagbar{display:flex;gap:6px;overflow-x:auto;padding:2px 0 4px;scrollbar-width:none;margin-top:8px}",
      ".tagbar{display:flex;flex-wrap:wrap;gap:6px;padding:2px 0 4px;margin-top:8px}")
    # listas que siguen siendo horizontales (grupos del buscador): rueda del ratón = scroll lateral
    R("""<div class="chips" style="flex-wrap:nowrap;overflow-x:auto;padding-bottom:2px">""",
      """<div class="chips hscroll" style="flex-wrap:nowrap;overflow-x:auto;padding-bottom:2px">""")

    # ============ CSS nuevo ============
    R(""".tagf[aria-pressed="true"] small{color:inherit;opacity:.75}
""", """.tagf[aria-pressed="true"] small{color:inherit;opacity:.75}
span.stag.add{background:none;border-style:dashed;color:var(--muted)}
span.stag.add button{font-size:12px;font-weight:700;padding:0;font-family:inherit}
span.stag.add button.forget{font-size:14px;padding-left:6px;opacity:.8}
span.stag.add button.forget:hover{color:var(--danger)}
/* varias sesiones en un día */
.slots{display:flex;gap:6px;flex-wrap:wrap}
.slotbtn{flex:1 1 120px;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:1px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink);border-radius:12px;padding:8px 12px;font:inherit;cursor:pointer;text-align:left}
.slotbtn .n{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
.slotbtn .t{font-weight:700;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.slotbtn[aria-pressed="true"]{border-color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.slotbtn[aria-pressed="true"] .n{color:var(--accent)}
.slotbtn.add{flex:0 0 52px;align-items:center;justify-content:center;font-size:24px;font-weight:700;color:var(--accent);border-style:dashed;background:transparent}
.slotn{display:inline-block;font-size:11px;font-weight:800;color:var(--muted);margin-right:2px}
/* descripción de la sesión */
.sessdesc{border-left:3px solid var(--accent);background:var(--surface-2);border-radius:0 12px 12px 0;padding:10px 14px;display:flex;flex-direction:column;gap:4px}
.sessdesc p{margin:0;white-space:pre-line}
.sdesc{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;white-space:pre-line}
/* sugerencias de comida: más grandes y con × para borrarlas */
.sugs{gap:8px}
.sug{display:inline-flex;align-items:stretch;padding:0;border-radius:99px;font-size:15px;max-width:100%;overflow:hidden;white-space:nowrap}
.sug-x{flex:none;border:0;background:none;color:var(--muted);font:inherit;font-size:20px;line-height:1;padding:0 4px 0 13px;cursor:pointer}
.sug-x:hover,.sug-x:focus-visible{color:var(--danger)}
.sug-v{min-width:0;border:0;background:none;color:inherit;font:inherit;font-weight:600;padding:10px 16px 10px 6px;cursor:pointer;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sug-v:hover{color:var(--accent)}
/* progreso */
.pc-legend{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--muted)}
.pc-legend span{display:inline-flex;align-items:center;gap:6px}
.pc-legend i{display:inline-block;width:16px;height:3px;border-radius:2px}
.pc-legend i.dot{width:9px;height:9px;border-radius:50%}
.pchart{position:relative}
.pchart svg{display:block;width:100%;height:auto;overflow:visible}
.pc-tip{position:absolute;top:0;pointer-events:none;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:6px 10px;font-size:13px;line-height:1.35;white-space:nowrap;transform:translateX(-50%);box-shadow:0 6px 18px rgba(0,0,0,.35)}
.pc-tip b{display:block}
.pc-tip i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px}
.pstats{display:flex;gap:8px;flex-wrap:wrap}
.pstat{flex:1 1 90px;background:var(--surface-2);border-radius:12px;padding:8px 12px;display:flex;flex-direction:column}
.pstat b{font-family:var(--f-display);font-size:22px;line-height:1.1}
.pstat b.up{color:var(--green)}
.prow{display:flex;align-items:center;gap:12px;width:100%;border:1px solid var(--line);background:var(--surface);color:inherit;border-radius:12px;padding:10px 12px;font:inherit;text-align:left;cursor:pointer}
.prow[aria-pressed="true"]{border-color:var(--accent)}
.prow .nm{flex:1;min-width:0;display:flex;flex-direction:column}
.prow .nm b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.prow .nm small{color:var(--muted)}
.prow svg{flex:none;width:84px;height:30px}
.prow .v{flex:none;text-align:right;font-weight:700;font-size:14px}
.prow .v small{display:block;font-weight:600;color:var(--green)}
.ptable{width:100%;border-collapse:collapse;font-size:13px}
.ptable th,.ptable td{text-align:left;padding:5px 6px;border-bottom:1px solid var(--line)}
.ptable th{color:var(--muted);font-weight:600}
details.pdet summary{cursor:pointer;color:var(--muted);font-size:13px;font-weight:600}
""")

    # ============ 2. ayudantes: varias sesiones por día ============
    R("const dayPlan=(w,k)=>(w&&w.days&&w.days[k])||{};",
      """const dayPlan=(w,k)=>(w&&w.days&&w.days[k])||{};
/* Varias sesiones el mismo día: la 1ª es el día de siempre (lun), la 2ª «lun_2», la 3ª «lun_3» */
const SLOT_MAX=3;
const slotKey=(k,i)=>i?k+'_'+(i+1):k;
const baseDay=sk=>String(sk||'').split('_')[0];
const slotNum=sk=>{const m=String(sk||'').match(/_(\\d)$/);return m?+m[1]:1};
const slotCount=(w,k)=>{let n=1;while(n<SLOT_MAX&&w&&w.days&&w.days[slotKey(k,n)])n++;return n};
const daySlots=(w,k)=>Array.from({length:slotCount(w,k)},(_,i)=>slotKey(k,i));
function GK(){const k=DAYS[state.gymDay].k;const n=slotCount(curWeek(),k);if((state.gymSlot||0)>=n)state.gymSlot=n-1;return slotKey(k,state.gymSlot||0)}
const slotTitle=p=>p.type==='gym'?(p.title||'Gimnasio'):p.type==='sport'?(p.sport==='Otro'?(p.sportOther||'Deporte'):(p.sport||'Deporte')):p.type==='rest'?'Libre':'Sin asignar';""")
    R("const dayIdx=k=>DAYS.findIndex(d=>d.k===k);", "const dayIdx=k=>DAYS.findIndex(d=>d.k===baseDay(k));")
    R("const dayName=k=>(DAYS[dayIdx(k)]||{n:''}).n.toLowerCase();",
      "const dayName=k=>(DAYS[dayIdx(k)]||{n:''}).n.toLowerCase()+(slotNum(k)>1?`, sesión ${slotNum(k)}`:'');")
    R("weekId:null, tab:'entreno', gymDay:todayIdx<5?todayIdx:0,", "weekId:null, tab:'entreno', gymSlot:0, gymDay:todayIdx<5?todayIdx:0,")
    R("  if(isCurrent(curWeek())){state.gymDay=todayIdx;state.foodDay=todayIdx}", "  state.gymSlot=0;\n  if(isCurrent(curWeek())){state.gymDay=todayIdx;state.foodDay=todayIdx}")

    # todas las referencias al día de entreno pasan a ser «la sesión elegida de ese día» ...
    n = s.count("DAYS[state.gymDay].k")
    assert n == 21, n
    s = s.replace("DAYS[state.gymDay].k", "GK()")
    # ... menos la actividad extra, que es del día entero (y la propia GK)
    R("const a={id:uid(),day:GK(),kind:state.xa.kind", "const a={id:uid(),day:DAYS[state.gymDay].k,kind:state.xa.kind")
    R("function GK(){const k=GK();", "function GK(){const k=DAYS[state.gymDay].k;")
    R("notify('admin',`➕ ${ST} ha apuntado actividad extra el ${dn(gk)}: ${k}.`)", "notify('admin',`➕ ${ST} ha apuntado actividad extra el ${dn(baseDay(gk))}: ${k}.`)")

    # marca del día en la barra L M X…
    R("function gymMark(w,k){\n  const p=dayPlan(w,k),g=dayProg(w,k);",
      """function gymMark(w,k){const ks=daySlots(w,k);if(ks.length<2)return gymMark1(w,k);
  const st=ks.filter(x=>dayPlan(w,x).type).map(x=>dayProg(w,x).status||'');const lab=ks.length+' ses.';
  if(st.length&&st.every(x=>x==='hecho'))return['m-done',lab];
  if(st.length&&st.every(x=>x==='no_fui'))return['m-miss',lab];
  return['m-gym',lab]}
function gymMark1(w,k){
  const p=dayPlan(w,k),g=dayProg(w,k);""")
    # estadísticas de la semana: cuentan todas las sesiones
    R("  GYM_DAYS.forEach(d=>{const p=dayPlan(w,d.k),g=dayProg(w,d.k);\n    if(p.type==='gym')",
      "  GYM_DAYS.forEach(d=>daySlots(w,d.k).forEach(sk=>{const p=dayPlan(w,sk),g=dayProg(w,sk);\n    if(p.type==='gym')")
    R("    if(p.type==='rest')s.rest++});", "    if(p.type==='rest')s.rest++}));")
    # resumen de la semana: una línea por sesión
    i = s.index("    let gym='—';\n    {if(p.type==='gym')gym=")
    j = s.index("gym='<span class=\"muted\">Libre</span>';}", i) + len("gym='<span class=\"muted\">Libre</span>';}")
    s = s[:i] + """    let gym='—';
    {const ks=daySlots(w,d.k);const parts=ks.map((sk,j)=>{const p=dayPlan(w,sk),g=dayProg(w,sk);let t='';
      if(p.type==='gym')t=esc(p.title||'Gym')+(g.status==='hecho'?' <span class="badge-ok">✓</span>':g.status==='no_fui'?' <span class="badge-no">✗ no fue</span>':'');
      else if(p.type==='sport')t=esc(p.sport==='Otro'?(p.sportOther||'Deporte'):(p.sport||'Deporte'))+' · '+fmtDur(p.h??1,p.m??0)+(g.status==='hecho'?' <span class="badge-ok">✓</span>':'');
      else if(p.type==='rest')t='<span class="muted">Libre</span>';
      return t&&ks.length>1?`<span class="slotn">${j+1}ª</span>${t}`:t}).filter(Boolean);
      if(parts.length)gym=parts.join('<br>')}""" + s[j:]
    # copiar semana anterior: los huecos de sesiones quitadas son null
    R("Object.values(days).forEach(d=>{if(Array.isArray(d.exercises))", "Object.values(days).forEach(d=>{if(d&&Array.isArray(d.exercises))")

    # vista del día
    R("  const admin=isAdmin();const d=DAYS[state.gymDay];const p=dayPlan(w,d.k);const cur=isCurrent(w);",
      "  const admin=isAdmin();const d=DAYS[state.gymDay];const sk=GK();const p=dayPlan(w,sk);const cur=isCurrent(w);")
    R("<h2>${state.gymDay>=5&&!p.type?'Fin de semana':dayHeading(p)}</h2></div></div>",
      "<h2>${state.gymDay>=5&&!p.type&&slotCount(w,d.k)<2?'Fin de semana':dayHeading(p)}</h2></div></div>\n    ${slotBar(w,d.k)}")
    R("function dayHeading(p){", """function slotBar(w,k){
  const n=slotCount(w,k);if(n<2)return'';const admin=isAdmin();const cur=state.gymSlot||0;
  return `<div class="slots" role="group" aria-label="Sesiones de este día">${Array.from({length:n},(_,i)=>{const sk=slotKey(k,i);const p=dayPlan(w,sk),g=dayProg(w,sk);
    const st=g.status==='hecho'?' <span class="badge-ok">✓</span>':g.status==='no_fui'?' <span class="badge-no">✗</span>':'';
    return `<button class="slotbtn" data-act="gslot" data-i="${i}" aria-pressed="${i===cur}"><span class="n">Sesión ${i+1}${st}</span><span class="t">${esc(slotTitle(p))}</span></button>`}).join('')}
    ${admin&&n<SLOT_MAX?`<button class="slotbtn add" data-act="slot-add" aria-label="Añadir otra sesión este día" title="Añadir otra sesión este día">+</button>`:''}</div>`;
}
function dayHeading(p){""")
    # admin: tipo de día (la 2ª y 3ª sesión no pueden ser «No va»)
    R("""    <button class="t-rest" data-act="day-type" data-type="rest" aria-pressed="${t==='rest'}">No va</button>
  </div>`;""", """    ${(state.gymSlot||0)?'':`<button class="t-rest" data-act="day-type" data-type="rest" aria-pressed="${t==='rest'}">No va</button>`}
  </div>`;
  const nS=slotCount(w,d.k);
  const slotBtns=`${t&&t!=='rest'&&nS<SLOT_MAX?`<button class="btn small" data-act="slot-add">+ Otra sesión este día</button>`:''}${nS>1?`<button class="btn ghost small danger" data-act="slot-del">${state.confirm==='slotdel'?'Toca otra vez para quitar la sesión '+((state.gymSlot||0)+1):'Quitar la sesión '+((state.gymSlot||0)+1)+' de este día'}</button>`:''}`;""")
    R("  if(!t)return html+`<div class=\"empty\"><span>Elige qué toca este día:",
      "  if(!t)return html+(nS>1?`<div class=\"btnrow\">${slotBtns}</div>`:'')+`<div class=\"empty\"><span>Elige qué toca este día:")
    R("    const list=getList('day');const g=dayProg(w,d.k);", "    const list=getList('day');const g=dayProg(w,GK());")
    R("      ${progressBadge(dayProg(w,d.k))}`;", "      ${progressBadge(dayProg(w,GK()))}`;")
    R("  {const g2=dayProg(w,d.k);", "  {const g2=dayProg(w,GK());")
    R("""  html+=`<button class="btn ghost small danger" data-act="day-clear" style="align-self:flex-start">${state.confirm==='dayclear'?'Toca otra vez para vaciar el día':'Vaciar este día'}</button>`;""",
      """  html+=`<div class="btnrow" style="flex-wrap:wrap">${slotBtns}<button class="btn ghost small danger" data-act="day-clear">${state.confirm==='dayclear'?'Toca otra vez para vaciar':nS>1?'Vaciar esta sesión':'Vaciar este día'}</button></div>`;""")
    # alumno
    R("function studentDay(w,d,p){\n  const g=dayProg(w,d.k);", "function studentDay(w,d,p){\n  const g=dayProg(w,GK());")
    R("const upKey=`vd-${d.k}-${e.uid}`;", "const upKey=`vd-${GK()}-${e.uid}`;")
    # títulos de los modales
    R("<h3>Cargar sesión el ${DAYS[state.gymDay].n.toLowerCase()}</h3>", "<h3>Cargar sesión el ${dayName(GK())}</h3>")
    R("`al ${DAYS[state.gymDay].n.toLowerCase()}`;", "`al ${dayName(GK())}`;")
    # acciones
    R("    case'gday':state.gymDay=+b.dataset.i;break;", """    case'gday':state.gymDay=+b.dataset.i;state.gymSlot=0;break;
    case'gslot':state.gymSlot=+b.dataset.i;state.confirm=null;break;
    case'slot-add':{const k=DAYS[state.gymDay].k;const n=slotCount(w,k);if(n>=SLOT_MAX)break;const sk=slotKey(k,n);
      patchWeek({days:{[sk]:{type:'gym',title:'',exercises:[],desc:'',added:Date.now()}},progress:{[sk]:{}}});state.gymSlot=n;
      toast(`Sesión ${n+1} añadida al ${DAYS[state.gymDay].n.toLowerCase()}`);break}
    case'slot-del':{const k=DAYS[state.gymDay].k;const n=slotCount(w,k);const i=state.gymSlot||0;if(n<2||!w)break;if(!needConfirm('slotdel'))return;
      const nw=clone(w);nw.days=nw.days||{};nw.progress=nw.progress||{};
      for(let j=i;j<n-1;j++){nw.days[slotKey(k,j)]=nw.days[slotKey(k,j+1)]||{};nw.progress[slotKey(k,j)]=nw.progress[slotKey(k,j+1)]||{}}
      nw.days[slotKey(k,n-1)]=null;nw.progress[slotKey(k,n-1)]=null;
      Store.set('weeks/'+state.weekId,nw);state.gymSlot=Math.max(0,i-1);toast('Sesión quitada');break}""")

    # ============ 3. descripción de la sesión ============
    R("""    <button class="btn primary block" data-act="open-picker" data-ctx="sess">+ Añadir ejercicio</button>
    ${list.length?`<div class="exlist">${list.map((e,i)=>exEditorHTML(e,i,list.length,'sess',null))""",
      """    <div class="field"><label class="label" for="sess-desc">Descripción para ${esc(CFG.student)}</label>
      <textarea class="input" id="sess-desc" data-f="sess-desc" rows="3" placeholder="Explica en dos líneas de qué va la sesión o qué tiene que hacer. Ej: Fuerza de pierna, descansos largos y técnica antes que peso.">${esc(s.desc||'')}</textarea>
      <span class="muted" style="font-size:12px">Le sale arriba del entreno el día que cargues esta sesión.</span></div>
    <button class="btn primary block" data-act="open-picker" data-ctx="sess">+ Añadir ejercicio</button>
    ${list.length?`<div class="exlist">${list.map((e,i)=>exEditorHTML(e,i,list.length,'sess',null))""")
    R("""      return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b>${tagChips(s)}<span>${ex.length} ejercicio""",
      """      return `<div class="sessrow"><div class="info"><b>${esc(s.name)}</b>${tagChips(s)}${s.desc?`<span class="sdesc">${esc(s.desc)}</span>`:''}<span>${ex.length} ejercicio""")
    R("""    html+=`<div class="field"><label class="label" for="day-title">Nombre del entreno</label>
      <input class="input" id="day-title" data-f="day-title" value="${esc(p.title||'')}" placeholder="Ej: Espalda y bíceps, Pierna, Torso…"></div>`;""",
      """    html+=`<div class="field"><label class="label" for="day-title">Nombre del entreno</label>
      <input class="input" id="day-title" data-f="day-title" value="${esc(p.title||'')}" placeholder="Ej: Espalda y bíceps, Pierna, Torso…"></div>
      <div class="field"><label class="label" for="day-desc">Descripción de la sesión para ${esc(CFG.student)}</label>
      <textarea class="input" id="day-desc" data-f="day-desc" rows="2" placeholder="Opcional. Ej: Hoy cardio suave, que no suba de 140 pulsaciones.">${esc(p.desc||'')}</textarea></div>`;""")
    R("""    if(!list.length&&!p.timer)html+=`<div class="empty"><span>Adri todavía no ha añadido ejercicios a este entreno.</span></div>`;""",
      """    if(p.desc)html+=`<div class="sessdesc"><span class="label">De qué va la sesión</span><p>${esc(p.desc)}</p></div>`;
    if(!list.length&&!p.timer)html+=`<div class="empty"><span>Adri todavía no ha añadido ejercicios a este entreno.</span></div>`;""")
    R("    case'day-title':patchWeek({days:{[gk]:{title:v.trim()}}});break;",
      "    case'day-title':patchWeek({days:{[gk]:{title:v.trim()}}});break;\n    case'day-desc':patchWeek({days:{[gk]:{desc:v.trim()}}});break;\n    case'sess-desc':saveSessions(sessions().map(s=>s.id===state.editSess?{...s,desc:v.trim()}:s));break;")
    R("      if(!append||!p.title)patch.title=s.name;",
      "      if(!append||!p.title)patch.title=s.name;\n      patch.desc=append?[p.desc,s.desc].filter(Boolean).join('\\n'):(s.desc||'');")
    R("{type:null,title:'',exercises:[],reason:'',sport:null,sessionName:''}", "{type:null,title:'',exercises:[],reason:'',sport:null,sessionName:'',desc:''}")
    R("saveSessions([...sessions(),{id:uid(),name,exercises:getList('day').map(e=>({...e,uid:uid()})),",
      "saveSessions([...sessions(),{id:uid(),name,...(p.desc?{desc:p.desc}:{}),exercises:getList('day').map(e=>({...e,uid:uid()})),")
    R("name:exists?s.name+' (de '+g.name+')':s.name,tags:sTags(s),", "name:exists?s.name+' (de '+g.name+')':s.name,tags:sTags(s),...(s.desc?{desc:s.desc}:{}),")
    R("name:s.name+' (copia)',tags:sTags(s),", "name:s.name+' (copia)',tags:sTags(s),...(s.desc?{desc:s.desc}:{}),")

    # ============ 4. etiquetas compartidas entre alumnos ============
    R("const DOCS=['@shared/library/exercises',", "const DOCS=['@shared/library/exercises','@shared/library/sesstags',")
    R("const allTags=()=>{const m=new Map();sessions()",
      """const SH_TAGS='@shared/library/sesstags';
const sharedTags=()=>{const d=state.docs[SH_TAGS];return Array.isArray(d&&d.list)?d.list.filter(Boolean):[]};
/* Solo el entrenador escribe en lo compartido */
function shareTags(ts){if(!state.coach||!sb)return;const cur=sharedTags();const have=new Set(cur.map(norm));const add=[];
  ts.forEach(t=>{t=String(t||'').trim();if(t&&!have.has(norm(t))){have.add(norm(t));add.push(t)}});if(add.length)Store.set(SH_TAGS,{list:[...cur,...add]})}
let tagSynced=false;
async function syncTags(){if(tagSynced||!state.coach||!sb||!state.ready)return;tagSynced=true;
  const ts=[];sessions().forEach(s=>ts.push(...sTags(s)));
  try{const apps=(((window.SB_CONFIG||{}).students)||[]).map(x=>x.app).filter(a=>a!==CFG.app);
    if(apps.length){const {data}=await sb.from('docs').select('data').in('app',apps).eq('path','library/sessions');
      (data||[]).forEach(r=>(((r.data||{}).list)||[]).forEach(s=>ts.push(...sTags(s))))}}catch(e){}
  shareTags(ts)}
const allTags=()=>{const m=new Map();sharedTags().forEach(t=>{const k=norm(t);if(k&&!m.has(k))m.set(k,{t,n:0})});sessions()""")
    R("function tagBar(){const tags=allTags();", "function tagBar(){const tags=allTags().filter(x=>x.n);")
    R("""return sug.length?`<div class="stags">${sug.map(x=>`<button type="button" class="stag add" data-act="sess-tag-add" data-t="${esc(x.t)}">+ ${esc(x.t)}</button>`).join('')}</div>`:''})()}""",
      """return sug.length?`<div class="stags">${sug.map(x=>x.n?`<button type="button" class="stag add" data-act="sess-tag-add" data-t="${esc(x.t)}">+ ${esc(x.t)}</button>`
        :`<span class="stag add"><button type="button" data-act="sess-tag-add" data-t="${esc(x.t)}">+ ${esc(x.t)}</button><button type="button" class="forget" data-act="tag-forget" data-t="${esc(x.t)}" aria-label="Quitar ${esc(x.t)} de las etiquetas guardadas" title="Quitar de las etiquetas guardadas">${state.confirm==='tagf-'+norm(x.t)?'?':'×'}</button></span>`).join('')}</div>`:''})()}""")
    R("    case'sess-tag-add':{const t=b.dataset.t;", "    case'sess-tag-add':{const t=b.dataset.t;shareTags([t]);")
    R("    case'sess-filter':", """    case'tag-forget':{const t=b.dataset.t;if(!needConfirm('tagf-'+norm(t)))return;Store.set(SH_TAGS,{list:sharedTags().filter(x=>norm(x)!==norm(t))});toast(`Etiqueta «${t}» quitada`);break}
    case'sess-filter':""")
    R("const known=allTags().find(x=>norm(x.t)===norm(t));const tt=known?known.t:t;",
      "const known=allTags().find(x=>norm(x.t)===norm(t));const tt=known?known.t:t;shareTags([tt]);")
    R("function onData(){pickDefaultWeek();render()}", "function onData(){pickDefaultWeek();render();syncTags()}")

    # ============ 5. pestaña Progreso ============
    R("  max:'<svg", """  prog:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4v16h16"/><path d="m7.5 15 4-4.5 3 3L19 8"/></svg>',
  max:'<svg""")
    R("""  if(admin){tabs.push(['sesiones','Sesiones',IC.sess]);tabs.push(['ejercicios','Ejercicios',IC.lib])}
  else tabs.push(['maximos','Máximos',IC.max]);""",
      """  if(admin){tabs.push(['sesiones','Sesiones',IC.sess]);tabs.push(['ejercicios','Ejercicios',IC.lib])}
  else tabs.push(['maximos','Máximos',IC.max]);
  tabs.push(['progreso','Progreso',IC.prog]);""")
    R("const noWeekTab=['sesiones','ejercicios','maximos'].includes(state.tab);", "const noWeekTab=['sesiones','ejercicios','maximos','progreso'].includes(state.tab);")
    R("  if(tab==='maximos')return maxView();", "  if(tab==='maximos')return maxView();\n  if(tab==='progreso')return progView();")
    R("hist:hist.slice(0,10)", "hist:hist.slice(0,60)", 2)
    R("/* ----- EJERCICIOS (biblioteca) ----- */", r'''/* ----- PROGRESO (gráfica de pesos máximos) ----- */
const PC={max:'#C0930A',best:'#4F8FE8'};
function progSeries(){
  const out={};const get=id=>out[id]||(out[id]={best:{},max:{}});
  weekList().forEach(w=>{const pr=w.progress||{};Object.keys(pr).forEach(sk=>{const g=pr[sk];if(!g||!g.kg)return;const ex=dayPlan(w,sk).exercises||[];
    Object.entries(g.kg).forEach(([u,v])=>{const kg=num(v);if(kg==null||kg<=0||(g.nokg&&g.nokg[u]))return;const e=ex.find(x=>x&&x.uid===u);if(!e||!e.exId)return;
      const o=get(e.exId).best;o[w.num]=Math.max(o[w.num]||0,kg)})})});
  Object.entries(maxes()).forEach(([id,m])=>{if(!m)return;const pts=[...(Array.isArray(m.hist)?m.hist:[])].reverse();if(num(m.kg)!=null)pts.push({kg:m.kg,week:m.week});
    pts.forEach(p=>{const kg=num(p&&p.kg),wk=+(p&&p.week);if(kg==null||!wk)return;get(id).max[wk]=kg})});
  return Object.entries(out).map(([id,o])=>{const ex=findEx(id);if(!ex)return null;
    const weeks=[...new Set([...Object.keys(o.best),...Object.keys(o.max)].map(Number))].sort((a,b)=>a-b);if(!weeks.length)return null;
    let run=null;const rows=weeks.map(n=>{if(o.max[n]!=null)run=o.max[n];return {n,max:run,best:o.best[n]??null}});
    const vals=rows.map(r=>Math.max(r.max??0,r.best??0)).filter(v=>v>0);
    return {id,ex,rows,first:vals[0],cur:vals[vals.length-1],top:Math.max(...vals),last:weeks[weeks.length-1]}}).filter(Boolean)
    .sort((a,b)=>(b.last-a.last)||a.ex.name.localeCompare(b.ex.name,'es'));
}
function niceTicks(lo,hi){const span=Math.max(1,hi-lo);const raw=span/4;const p=Math.pow(10,Math.floor(Math.log10(raw)));const st=[1,2,2.5,5,10].map(x=>x*p).find(x=>x>=raw)||raw;
  const a=Math.floor(lo/st)*st,b=Math.ceil(hi/st)*st;const t=[];for(let v=a;v<=b+1e-9;v+=st)t.push(Math.round(v*10)/10);return t}
function progChart(sr){
  const W=Math.round(Math.min(640,Math.max(300,((document.getElementById('app')||{}).clientWidth||640)-70))),H=W<480?220:250,L=40,Rr=56,T=14,B=30;const rows=sr.rows;
  const vals=rows.flatMap(r=>[r.max,r.best]).filter(v=>v!=null);let lo=Math.min(...vals),hi=Math.max(...vals);if(lo===hi){lo-=5;hi+=5}
  const ticks=niceTicks(Math.max(0,lo-(hi-lo)*.1),hi+(hi-lo)*.1);const y0=ticks[0],y1=ticks[ticks.length-1];
  const n0=rows[0].n,n1=rows[rows.length-1].n;const X=n=>n1===n0?L+(W-L-Rr)/2:L+(n-n0)/(n1-n0)*(W-L-Rr);const Y=v=>T+(1-(v-y0)/(y1-y0))*(H-T-B);
  const grid=ticks.map(t=>`<line x1="${L}" x2="${W-Rr}" y1="${Y(t)}" y2="${Y(t)}" stroke="var(--line)" stroke-width="1"/><text x="${L-8}" y="${Y(t)+4}" text-anchor="end" font-size="11" fill="var(--muted)">${fmtNum(t)}</text>`).join('');
  const step=Math.max(1,Math.ceil(rows.length/8));
  const xl=rows.map((r,i)=>i%step&&i!==rows.length-1?'':`<text x="${X(r.n)}" y="${H-10}" text-anchor="middle" font-size="11" fill="var(--muted)">S${r.n}</text>`).join('');
  const mr=rows.filter(r=>r.max!=null);let mp='';mr.forEach((r,i)=>{mp+=i?` H${X(r.n)} V${Y(r.max)}`:`M${X(r.n)} ${Y(r.max)}`});
  const br=rows.filter(r=>r.best!=null);const bp=br.map((r,i)=>`${i?'L':'M'}${X(r.n)} ${Y(r.best)}`).join(' ');
  const lastM=mr[mr.length-1];
  const hits=rows.map((r,i)=>{const x0=i?(X(rows[i-1].n)+X(r.n))/2:L,x1=i<rows.length-1?(X(r.n)+X(rows[i+1].n))/2:W-Rr;
    return `<rect class="pc-hit" x="${x0}" y="${T}" width="${Math.max(1,x1-x0)}" height="${H-T-B}" fill="transparent" data-i="${i}"/>`}).join('');
  return `<div class="pchart" id="pchart" data-rows="${esc(JSON.stringify(rows))}">
    <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Evolución de ${esc(sr.ex.name)}">${grid}${xl}
      <line class="pc-cross" x1="0" x2="0" y1="${T}" y2="${H-B}" stroke="var(--muted)" stroke-width="1" stroke-dasharray="3 3" visibility="hidden"/>
      ${mp?`<path d="${mp}" fill="none" stroke="${PC.max}" stroke-width="2" stroke-linejoin="round"/>`:''}
      ${bp?`<path d="${bp}" fill="none" stroke="${PC.best}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`:''}
      ${mr.map(r=>`<circle cx="${X(r.n)}" cy="${Y(r.max)}" r="4.5" fill="${PC.max}" stroke="var(--surface)" stroke-width="2"/>`).join('')}
      ${br.map(r=>`<circle cx="${X(r.n)}" cy="${Y(r.best)}" r="4.5" fill="${PC.best}" stroke="var(--surface)" stroke-width="2"/>`).join('')}
      ${lastM?`<text x="${X(lastM.n)+8}" y="${Y(lastM.max)+4}" font-size="12" font-weight="700" fill="var(--ink)">${fmtKg(lastM.max)}</text>`:''}
      ${hits}</svg><div class="pc-tip" hidden></div></div>`;
}
function spark(sr){const W=84,H=30;const v=sr.rows.map(r=>r.max??r.best).filter(x=>x!=null);if(v.length<2)return `<svg viewBox="0 0 ${W} ${H}" aria-hidden="true"><circle cx="${W-4}" cy="${H/2}" r="3" fill="${PC.max}"/></svg>`;
  const lo=Math.min(...v),hi=Math.max(...v);const X=i=>2+i/(v.length-1)*(W-6),Y=x=>hi===lo?H/2:3+(1-(x-lo)/(hi-lo))*(H-6);
  return `<svg viewBox="0 0 ${W} ${H}" aria-hidden="true"><path d="${v.map((x,i)=>`${i?'L':'M'}${X(i)} ${Y(x)}`).join(' ')}" fill="none" stroke="${PC.max}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${X(v.length-1)}" cy="${Y(v[v.length-1])}" r="3" fill="${PC.max}"/></svg>`}
function progView(){
  const all=progSeries();const admin=isAdmin();
  const intro=`<span class="muted">Se va generando sola: cada vez que ${admin?esc(CFG.student)+' apunta':'apuntas'} un máximo o el peso usado en un entreno, se añade a la gráfica de ese ejercicio.</span>`;
  if(!all.length)return `<div class="card"><div class="card-head"><div><div class="label">Pesos máximos</div><h2>Progreso</h2></div></div>${intro}
    <div class="empty"><span>${admin?`Todavía no hay datos. En cuanto ${esc(CFG.student)} apunte máximos o pesos en sus entrenos, aparecerán aquí las gráficas.`:'Todavía no hay datos. Apunta tus máximos en «Máximos» y el peso que usas en cada ejercicio del entreno.'}</span></div></div>`;
  let sel=all.find(x=>x.id===state.progEx);if(!sel){sel=all[0];state.progEx=sel.id}
  const d=sel.cur-sel.first;
  return `<div class="card"><div class="card-head"><div><div class="label">Pesos máximos · ${esc(sel.ex.group||'')}</div><h2>${esc(sel.ex.name)}</h2></div></div>
    <div class="pstats"><div class="pstat"><span class="label">Ahora</span><b>${fmtKg(sel.cur)}</b></div><div class="pstat"><span class="label">Inicio</span><b>${fmtKg(sel.first)}</b></div>
      <div class="pstat"><span class="label">Mejora</span><b class="${d>0.04?'up':''}">${fmtSigned(d,' kg')}</b></div></div>
    <div class="pc-legend"><span><i style="background:${PC.max}"></i>Máximo apuntado</span><span><i class="dot" style="background:${PC.best}"></i>Peso más alto usado esa semana</span></div>
    ${progChart(sel)}
    <details class="pdet"><summary>Ver los datos semana a semana</summary><table class="ptable"><thead><tr><th>Semana</th><th>Máximo</th><th>Peso más alto usado</th></tr></thead>
      <tbody>${[...sel.rows].reverse().map(r=>`<tr><td>Semana ${r.n}</td><td>${r.max!=null?fmtKg(r.max):'—'}</td><td>${r.best!=null?fmtKg(r.best):'—'}</td></tr>`).join('')}</tbody></table></details>
  </div>
  <div class="card"><div class="card-head"><div><div class="label">Toca uno para ver su gráfica</div><h3>Ejercicios con datos</h3></div><span class="muted">${all.length}</span></div>
    ${all.map(x=>{const dd=x.cur-x.first;return `<button class="prow" data-act="prog-sel" data-id="${esc(x.id)}" aria-pressed="${x.id===sel.id}"><span class="nm"><b>${esc(x.ex.name)}</b><small>${esc(x.ex.group||'')} · desde la Semana ${x.rows[0].n}</small></span>${spark(x)}<span class="v">${fmtKg(x.cur)}${dd>0.04?`<small>+${fmtNum(dd)} kg</small>`:''}</span></button>`}).join('')}
  </div>`;
}
function pcTip(ev){
  const h=ev.target.closest&&ev.target.closest('.pc-hit');const box=document.getElementById('pchart');if(!box)return;
  const tip=box.querySelector('.pc-tip'),cr=box.querySelector('.pc-cross');
  if(!h){if(tip)tip.hidden=true;if(cr)cr.setAttribute('visibility','hidden');return}
  let rows;try{rows=JSON.parse(box.dataset.rows)}catch(e){return}const r=rows[+h.dataset.i];if(!r)return;
  const svg=box.querySelector('svg');const vb=svg.viewBox.baseVal;const sc=svg.getBoundingClientRect().width/vb.width;
  const x=+h.getAttribute('x')+(+h.getAttribute('width'))/2;
  const pts=svg.querySelectorAll('circle');
  const near=[...pts].map(c=>+c.getAttribute('cx')).reduce((a,v)=>Math.abs(v-x)<Math.abs(a-x)?v:a,x);
  cr.setAttribute('x1',near);cr.setAttribute('x2',near);cr.setAttribute('visibility','visible');
  tip.innerHTML=`<b>Semana ${r.n}</b>${r.max!=null?`<div><i style="background:${PC.max}"></i>Máximo: ${fmtKg(r.max)}</div>`:''}${r.best!=null?`<div><i style="background:${PC.best}"></i>Usado: ${fmtKg(r.best)}</div>`:''}`;
  tip.hidden=false;const px=Math.min(Math.max(near*sc,70),box.clientWidth-70);tip.style.left=px+'px';
}
document.addEventListener('pointerover',pcTip);
document.addEventListener('pointerdown',ev=>{if(ev.target.closest&&ev.target.closest('.pc-hit'))pcTip(ev)});
document.addEventListener('pointerout',ev=>{if(ev.target.closest&&ev.target.closest('.pchart')&&!(ev.relatedTarget&&ev.relatedTarget.closest&&ev.relatedTarget.closest('.pc-hit')))pcTip({target:document.body})});
/* listas horizontales: en PC la rueda del ratón las mueve de lado */
document.addEventListener('wheel',ev=>{const h=ev.target.closest&&ev.target.closest('.hscroll');if(!h||ev.shiftKey||Math.abs(ev.deltaY)<=Math.abs(ev.deltaX))return;
  if(h.scrollWidth<=h.clientWidth)return;h.scrollLeft+=ev.deltaY;ev.preventDefault()},{passive:false});

/* ----- EJERCICIOS (biblioteca) ----- */''')
    R("    case'sess-filter':", "    case'prog-sel':state.progEx=b.dataset.id;window.scrollTo({top:0,behavior:'smooth'});break;\n    case'sess-filter':")

    # ============ 6. sugerencias de comida: × para borrarlas ============
    R("""  box.innerHTML=hits.length?hits.map(s=>`<button class="sug" type="button" data-act="sug" data-for="${el.id}" data-val="${esc(s)}">${esc(s)}</button>`).join(''):'';""",
      """  box.innerHTML=hits.length?hits.map(s=>`<span class="sug"><button class="sug-x" type="button" data-act="sug-del" data-for="${el.id}" data-key="${esc(el.dataset.sug)}" data-val="${esc(s)}" aria-label="Borrar «${esc(s)}» de las sugerencias" title="Borrar de las sugerencias">×</button><button class="sug-v" type="button" data-act="sug" data-for="${el.id}" data-val="${esc(s)}">${esc(s)}</button></span>`).join(''):'';""")
    R("document.addEventListener('pointerdown',ev=>{const b=ev.target.closest('.sug');if(!b)return;ev.preventDefault();pickSug(b)});",
      """document.addEventListener('pointerdown',ev=>{const x=ev.target.closest('.sug-x');if(x){ev.preventDefault();delSug(x);return}const b=ev.target.closest('.sug-v');if(!b)return;ev.preventDefault();pickSug(b)});
function delSug(b){sugAt=Date.now();const key=b.dataset.key,val=b.dataset.val;if(!key)return;
  updateLib({[key]:libArr(key).filter(x=>x!==val)});toast(`«${val}» borrado de las sugerencias`);
  const el=document.getElementById(b.dataset.for);if(el){if(document.activeElement!==el)el.focus();showSugs(el)}}""")
    R("    case'sug':{if(Date.now()-sugAt>800)pickSug(b);return}",
      "    case'sug':{if(Date.now()-sugAt>800)pickSug(b);return}\n    case'sug-del':{if(Date.now()-sugAt>800)delSug(b);return}")

    # ============ novedades ============
    R("const CHANGELOG=[\n", """const CHANGELOG=[
  {v:'2026-12-08b',only:'admin',title:'Novedades',items:[
    'Hasta 3 sesiones el mismo día: en Entreno pulsa «+ Otra sesión este día» (por ejemplo fuerza y luego cardio, o mañana y tarde). Cada sesión tiene sus ejercicios y '+CFG.student+' la marca por separado.',
    'Descripción de sesión: en cada sesión y en cada día puedes escribir de qué va o qué tiene que hacer. '+CFG.student+' la ve arriba del entreno.',
    'Las etiquetas de las sesiones son las mismas en todos tus alumnos: las que crees en uno te salen para pinchar en el otro.',
    'Las etiquetas del filtro ya no se cortan por la derecha: bajan de línea y se ven todas.',
    'Nueva pestaña Progreso: gráfica de cómo evolucionan los pesos máximos de '+CFG.student+' en cada ejercicio.'
  ]},
  {v:'2026-12-08',only:'alumno',title:'Novedades',items:[
    'Nueva pestaña Progreso: una gráfica de cómo suben tus pesos máximos en cada ejercicio, semana a semana.',
    'Si Adri pone una descripción a la sesión, te sale arriba del entreno.',
    'Días con 2 o 3 sesiones: arriba salen «Sesión 1», «Sesión 2»… y cada una se marca por separado.',
    'Sugerencias de comidas más grandes y con una × para borrar las que no quieras (por ejemplo una palabra a medias).'
  ]},
""")
    return s


for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s = patch(s)
    open(f, "w", encoding="utf-8").write(s)
    print("ok", f)
