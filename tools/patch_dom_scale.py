import sys
def rep(s,a,b,n=1):
    assert s.count(a)==n,(a[:80],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    s=rep(s,"const maxFor=id=>{const m=maxes()[id];return m&&num(m.kg)?num(m.kg):null};","const maxFor=id=>{const m=maxes()[id];return m&&num(m.kg)!=null?num(m.kg):null};")
    # helpers
    s=rep(s,"const domLabel=(prog,u)=>","""const domFmt=v=>v<0?`asistida ${fmtNum(-v)} kg`:v>0?`lastrada +${fmtNum(v)} kg`:'libre';
const fmtEx=(ex,v)=>isDom(ex)?domFmt(v):fmtKg(v);
const domEff=(prog,u)=>{const m=prog&&prog.dmode&&prog.dmode[u];if(!m)return null;if(m==='libre')return 0;
  if(m==='asis'){const a=num(prog.akg&&prog.akg[u]);return a==null?null:-Math.abs(a)}const k=num(prog.kg&&prog.kg[u]);return k==null?null:Math.abs(k)};
function maxIfBetter(ex,kg){const mx=ex&&ex.exId?maxFor(ex.exId):null;if(!ex||!ex.exId||kg==null||(mx!=null&&kg<=mx))return;
  if(!isDom(ex)&&kg<=0)return;
  const old=maxes()[ex.exId]||{};const hist=Array.isArray(old.hist)?[...old.hist]:[];if(mx!=null)hist.unshift({kg:old.kg,week:old.week||null});const cw=curWeek();
  Store.update('library/maxes',{byEx:{[ex.exId]:{kg:String(kg),week:cw?cw.num:null,hist:hist.slice(0,60)}}});
  notify('admin',`🏆 ${CFG.student}: ${mx==null?'primer récord':'nuevo récord'} en ${ex.name}: ${fmtEx(ex,kg)}.`);
  toast(mx==null?`Primer récord en ${ex.name}: ${fmtEx(ex,kg)}`:`¡Nuevo récord en ${ex.name}! ${fmtEx(ex,mx)} → ${fmtEx(ex,kg)}`)}
function domCheck(u){const gk=DAYS[state.gymDay].k;const w=curWeek();const prog=w&&(w.progress||{})[gk];const ex=getList('day').find(x=>x.uid===u);
  if(!ex||!isDom(ex))return;let m=prog&&prog.dmode&&prog.dmode[u];
  if(!m){if(!(prog&&prog.reps&&prog.reps[u]))return;m='libre'}
  const e=m==='libre'?0:domEff(prog,u);if(e!=null)maxIfBetter(ex,e)}
const domLabel=(prog,u)=>""")
    # generic prog-kg uses maxIfBetter
    a=s[s.index("    case'prog-kg':{patchWeek("):]
    a=a[:a.index("      break}")+len("      break}")]
    s=s.replace(a,"""    case'prog-kg':{const u=el.dataset.uid;patchWeek({progress:{[gk]:{kg:{[u]:v.trim()}}}});
      const ex=getList('day').find(x=>x.uid===u);if(ex&&isDom(ex))domCheck(u);else maxIfBetter(ex,num(v));
      break}""")
    s=rep(s,"    case'prog-akg':patchWeek({progress:{[gk]:{akg:{[el.dataset.uid]:v.trim()}}}});break;",
            "    case'prog-akg':patchWeek({progress:{[gk]:{akg:{[el.dataset.uid]:v.trim()}}}});domCheck(el.dataset.uid);break;")
    s=rep(s,"    case'prog-reps':patchWeek({progress:{[gk]:{reps:{[el.dataset.uid]:v.trim()}}}});break;",
            "    case'prog-reps':patchWeek({progress:{[gk]:{reps:{[el.dataset.uid]:v.trim()}}}});domCheck(el.dataset.uid);break;")
    s=rep(s,"nokg:{[u]:v!=='last'}}}});break}","nokg:{[u]:v!=='last'}}}});if(v==='libre')domCheck(u);break}")
    # progress series: include dominadas effective values
    s=rep(s,"""      const o=get(e.exId).best;o[w.num]=Math.max(o[w.num]||0,kg)})})});""",
"""      const o=get(e.exId).best;o[w.num]=Math.max(o[w.num]||0,kg)})})});
  weekList().forEach(w=>{const pr=w.progress||{};Object.keys(pr).forEach(sk=>{const g=pr[sk];if(!g||!g.dmode)return;const ex=dayPlan(w,sk).exercises||[];
    Object.keys(g.dmode).forEach(u=>{const v=g.dmode[u]==='libre'?0:domEff(g,u);if(v==null)return;const e=ex.find(x=>x&&x.uid===u);if(!e||!e.exId)return;
      const o=get(e.exId).best;o[w.num]=o[w.num]==null?v:Math.max(o[w.num],v)})})});""")
    s=rep(s,"    const vals=rows.map(r=>Math.max(r.max??0,r.best??0)).filter(v=>v>0);",
            "    const vals=rows.map(r=>{const vv=[r.max,r.best].filter(x=>x!=null);return vv.length?Math.max(...vv):null}).filter(v=>v!=null&&(v>0||isDom(ex)));if(!vals.length)return null;")
    # chart allows negatives
    s=rep(s,"const ticks=niceTicks(Math.max(0,lo-(hi-lo)*.1),hi+(hi-lo)*.1);","const ticks=niceTicks(lo<0?lo-(hi-lo)*.1:Math.max(0,lo-(hi-lo)*.1),hi+(hi-lo)*.1);")
    s=rep(s,"""font-weight="700" fill="var(--ink)">${fmtKg(lastM.max)}</text>""","""font-weight="700" fill="var(--ink)">${isDom(sr.ex)?fmtNum(lastM.max)+' kg':fmtKg(lastM.max)}</text>""")
    s=rep(s,"<b>${fmtKg(sel.cur)}</b>","<b>${fmtEx(sel.ex,sel.cur)}</b>")
    s=rep(s,"<b>${fmtKg(sel.first)}</b>","<b>${fmtEx(sel.ex,sel.first)}</b>")
    s=rep(s,"<td>${r.max!=null?fmtKg(r.max):'—'}</td><td>${r.best!=null?fmtKg(r.best):'—'}</td>","<td>${r.max!=null?fmtEx(sel.ex,r.max):'—'}</td><td>${r.best!=null?fmtEx(sel.ex,r.best):'—'}</td>")
    s=rep(s,"""    <div class="pc-legend">""","""    ${isDom(sel.ex)?`<span class="muted" style="font-size:12px">En dominadas: asistida cuenta en negativo (−25 = 25 kg de ayuda), libre es 0 y lastrada en positivo. Cuanto más arriba, mejor.</span>`:''}
    <div class="pc-legend">""")
    # max view: allow negative and hint for dominadas
    s=rep(s,"""<small>${m.kg?`Actualizado en la Semana""","""<small>${isDom(e)?`<span class="dmmax">${m.kg!=null&&m.kg!==''?esc(domFmt(num(m.kg))):''}</span> · −kg asistida, 0 libre, +kg lastre · `:''}${m.kg?`Actualizado en la Semana""")
    s=rep(s,"""data-f="max-kg" data-id="${e.id}" inputmode="decimal\"""","""data-f="max-kg" data-id="${e.id}" inputmode="${isDom(e)?'text':'decimal'}\"""")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-17b',title:'Novedades',items:[
    'Dominadas con récord: asistida cuenta en negativo (25 kg de ayuda = −25), libre es 0 y lastrada en positivo (+15). Si bajas la ayuda o subes el lastre, se actualiza el récord y sale en Progreso.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
