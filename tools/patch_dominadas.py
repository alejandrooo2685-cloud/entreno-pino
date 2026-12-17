import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    REPS='''<label class="kg" for="rp-${e.uid}">Repes hechas <input class="input reps" id="rp-${e.uid}" data-f="prog-reps" data-uid="${e.uid}" value="${esc((g.reps&&g.reps[e.uid])||'')}" placeholder="Ej: 8 o 8-7-6" autocomplete="off"></label>'''
    old='''          ${e.nw?`<div class="kgrow"><span class="bwtag">'''
    new='''          ${isDom(e)?domHTML(e,g):e.nw?`<div class="kgrow"><span class="bwtag">'''
    s=rep(s,old,new)
    s=rep(s,"const tmExName=","""const isDom=e=>!!e&&norm(e.name||'').includes('dominad');
const DMODES=[['libre','Libre'],['asis','Asistida'],['last','Lastrada']];
function domHTML(e,g){const u=e.uid;const m=(g.dmode&&g.dmode[u])||'libre';
  return `<div class="domrow"><div class="seg dmseg" role="group" aria-label="Cómo has hecho las dominadas">${DMODES.map(([k,l])=>`<button type="button" data-act="prog-dmode" data-uid="${u}" data-v="${k}" aria-pressed="${m===k}">${l}</button>`).join('')}</div>
    <div class="kgrow">${m==='asis'?`<label class="kg" for="ak-${u}">Asistencia <input class="input" id="ak-${u}" data-f="prog-akg" data-uid="${u}" inputmode="decimal" value="${esc((g.akg&&g.akg[u])||'')}" placeholder="kg"></label>`
      :m==='last'?`<label class="kg" for="kg-${u}">Lastre <input class="input" id="kg-${u}" data-f="prog-kg" data-uid="${u}" inputmode="decimal" value="${esc((g.kg&&g.kg[u])||'')}" placeholder="kg"></label>`:''}
    <label class="kg" for="rp-${u}">Repes hechas <input class="input reps" id="rp-${u}" data-f="prog-reps" data-uid="${u}" value="${esc((g.reps&&g.reps[u])||'')}" placeholder="Ej: 8 o 8-7-6" autocomplete="off"></label></div>
    <span class="muted dmhint">${m==='asis'?'Pon los kilos de ayuda (goma o máquina).':m==='last'?'Pon los kilos que te has colgado. Cuenta para tu máximo.':'Solo con tu peso.'}</span></div>`}
const domLabel=(prog,u)=>{const m=prog&&prog.dmode&&prog.dmode[u];if(!m)return'';const ak=prog.akg&&prog.akg[u],kg=prog.kg&&prog.kg[u];
  return m==='asis'?`asistida${ak?` (${ak} kg de ayuda)`:''}`:m==='last'?`lastrada${kg?` (+${kg} kg)`:''}`:'libre'};
const tmExName=""")
    # coach status line
    s=rep(s,"const nokg=prog&&prog.nokg&&prog.nokg[e.uid];const reps=prog&&prog.reps&&prog.reps[e.uid];",
            "const nokg=prog&&prog.nokg&&prog.nokg[e.uid];const reps=prog&&prog.reps&&prog.reps[e.uid];const dml=domLabel(prog,e.uid);")
    s=rep(s,"${done||kg||nokg||reps?`<div class=\"statusline\">","${done||kg||nokg||reps||dml?`<div class=\"statusline\">")
    s=rep(s,"${kg?`<span class=\"muted\">· usó ${esc(kg)} kg</span>`:nokg?","${dml?`<span class=\"muted\">· ${esc(dml)}</span>`:kg?`<span class=\"muted\">· usó ${esc(kg)} kg</span>`:nokg?")
    # actions
    s=rep(s,"    case'tm-add':{","""    case'prog-dmode':{const u=b.dataset.uid,v=b.dataset.v,gk=DAYS[state.gymDay].k;patchWeek({progress:{[gk]:{dmode:{[u]:v},kg:{[u]:''},akg:{[u]:''},nokg:{[u]:v!=='last'}}}});break}
    case'tm-add':{""")
    s=rep(s,"    case'prog-reps':","    case'prog-akg':patchWeek({progress:{[gk]:{akg:{[el.dataset.uid]:v.trim()}}}});break;\n    case'prog-reps':")
    s=rep(s,".kgrow{display:flex;",".domrow{display:flex;flex-direction:column;gap:8px}\n.dmseg{max-width:330px}\n.dmhint{font-size:12px}\n.kgrow{display:flex;")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-17',title:'Novedades',items:[
    'Dominadas: ahora eliges si las has hecho libres, asistidas o lastradas. Asistida pide los kilos de ayuda, lastrada los kilos de lastre (cuentan para el máximo), y en las tres puedes apuntar las repes.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
