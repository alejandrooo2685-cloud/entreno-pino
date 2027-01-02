import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    # helper after xaName
    s=rep(s,"const xaName=a=>a.kind==='Otro'?(a.other||'Otra actividad'):a.kind;",
"""const xaName=a=>a.kind==='Otro'?(a.other||'Otra actividad'):a.kind;
/* día con rutina o deporte asignado que no se hizo, pero con actividad extra apuntada: cuenta como hecho, en naranja */
const xaOf=(w,k)=>xaList(w).filter(a=>a.day===baseDay(k));
const altDone=(w,k)=>{const p=dayPlan(w,k),g=dayProg(w,k);return (p.type==='gym'||p.type==='sport')&&g.status!=='hecho'&&xaOf(w,k).length>0};
const xaTxt=(w,k)=>xaOf(w,k).map(a=>xaName(a)+((+a.h||+a.m)?' '+fmtDur(a.h,a.m):'')).join(', ');""")
    # markers
    s=rep(s,"""  if(st.length&&st.every(x=>x==='hecho'))return['m-done',lab];
  if(st.length&&st.every(x=>x==='no_fui'))return['m-miss',lab];""","""  if(st.length&&st.every(x=>x==='hecho'))return['m-done',lab];
  if(st.length&&xaOf(w,k).length&&ks.some(x=>altDone(w,x)))return['m-alt','+ '+xaName(xaOf(w,k)[0])];
  if(st.length&&st.every(x=>x==='no_fui'))return['m-miss',lab];""")
    s=rep(s,"""  if(g.status==='hecho')return['m-done','Hecho'];
  if(g.status==='no_fui')return['m-miss','No fue'];""","""  if(g.status==='hecho')return['m-done','Hecho'];
  if(altDone(w,k))return['m-alt','+ '+xaName(xaOf(w,k)[0])];
  if(g.status==='no_fui')return['m-miss','No fue'];""")
    s=rep(s,".m-done{background:var(--green)!important}",".m-done{background:var(--green)!important}.m-alt{background:var(--orange)!important}")
    s=rep(s,"--blue:#F6C21B; --amber:#EDE3C6;","--blue:#F6C21B; --amber:#EDE3C6; --orange:#F0861A;")
    # stats
    s=rep(s,"const s={planned:0,done:0,missed:0,","const s={alt:0,planned:0,done:0,missed:0,")
    s=rep(s,"    if(p.type==='gym'){s.planned++;if(g.status==='hecho')s.done++;if(g.status==='no_fui')s.missed++}",
            "    if(p.type==='gym'){s.planned++;if(g.status==='hecho')s.done++;else if(altDone(w,sk))s.alt++;else if(g.status==='no_fui')s.missed++}\n    if(p.type==='sport'&&altDone(w,sk))s.alt++;")
    s=rep(s,"""<div class="k">Entrenos hechos</div><div class="bar"><i style="width:${pct}%"></i></div></div>""",
            """<div class="k">Entrenos hechos${s.alt?` · <span class="alt-txt">+${s.alt} con otro deporte</span>`:''}</div><div class="bar"><i style="width:${pct}%"></i>${s.alt&&s.planned?`<i class="alt" style="width:${Math.min(100-pct,Math.round(s.alt/s.planned*100))}%"></i>`:''}</div></div>""")
    # week table
    s=rep(s,"""      if(p.type==='gym')t=esc(p.title||'Gym')+(g.status==='hecho'?' <span class="badge-ok">✓</span>':g.status==='no_fui'?' <span class="badge-no">✗ no fue</span>':'');""",
            """      if(p.type==='gym')t=esc(p.title||'Gym')+(g.status==='hecho'?' <span class="badge-ok">✓</span>':altDone(w,sk)?` <span class="badge-alt">● hizo ${esc(xaTxt(w,sk))}</span>`:g.status==='no_fui'?' <span class="badge-no">✗ no fue</span>':'');""")
    s=rep(s,"""+' · '+fmtDur(p.h??1,p.m??0)+(g.status==='hecho'?' <span class="badge-ok">✓</span>':'');""",
            """+' · '+fmtDur(p.h??1,p.m??0)+(g.status==='hecho'?' <span class="badge-ok">✓</span>':altDone(w,sk)?` <span class="badge-alt">● hizo ${esc(xaTxt(w,sk))}</span>`:'');""")
    # coach day badge: progressBadge is called with g only; add alt line in adminDay via wrapper
    s=rep(s,"""function progressBadge(g){
  if(g.status==='hecho')""","""function altBadge(w,k){return altDone(w,k)?`<div class="statusline badge-alt">● ${isAdmin()?esc(CFG.student)+' no hizo lo que le pusiste, pero':'No has hecho la rutina, pero'} ${isAdmin()?'hizo':'has hecho'} ${esc(xaTxt(w,k))}. Cuenta como día de ejercicio (en naranja).</div>`:''}
function progressBadge(g){
  if(g.status==='hecho')""")
    s=rep(s,"    html+=progressBadge(g);\n    html+=`<div class=\"btnrow\"><button class=\"btn primary\" data-act=\"open-sess-picker\">",
            "    html+=progressBadge(g)+altBadge(w,GK());\n    html+=`<div class=\"btnrow\"><button class=\"btn primary\" data-act=\"open-sess-picker\">")
    s=rep(s,"      ${progressBadge(dayProg(w,GK()))}\n      ${runSummary(","      ${progressBadge(dayProg(w,GK()))}${altBadge(w,GK())}\n      ${runSummary(")
    # student: before ¿Cómo fue?
    s=rep(s,"""  html+=`<div class="field"><span class="label">¿Cómo fue?</span><div class="seg">""","""  html+=altBadge(w,GK());
  html+=`<div class="field"><span class="label">¿Cómo fue?</span><div class="seg">""")
    s=rep(s,".badge-ok{color:var(--green)}",".badge-ok{color:var(--green)}.badge-alt{color:var(--orange)}.alt-txt{color:var(--orange);font-weight:700}\n.bar i.alt{background:var(--orange)}")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2027-01-02',title:'Novedades',items:[
    'Días en naranja: si un día tenías rutina (o deporte) y no la hiciste, pero apuntaste una actividad extra (correr, pádel…), ese día sale en naranja y cuenta como día de ejercicio. Así Adri ve que hubo deporte aunque no fuera lo que te puso.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
