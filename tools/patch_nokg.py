import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    a='''`<label class="kg" for="kg-${e.uid}">Peso usado <input class="input" id="kg-${e.uid}" data-f="prog-kg" data-uid="${e.uid}" inputmode="decimal" value="${esc((g.kg&&g.kg[e.uid])||'')}" placeholder="kg"></label>`}'''
    b='''`<div class="kgrow">${g.nokg&&g.nokg[e.uid]?'':`<label class="kg" for="kg-${e.uid}">Peso usado <input class="input" id="kg-${e.uid}" data-f="prog-kg" data-uid="${e.uid}" inputmode="decimal" value="${esc((g.kg&&g.kg[e.uid])||'')}" placeholder="kg"></label>`}<label class="lefto" for="nk-${e.uid}"><input type="checkbox" id="nk-${e.uid}" data-f="prog-nokg" data-uid="${e.uid}" ${g.nokg&&g.nokg[e.uid]?'checked':''}><span>No he usado peso</span></label></div>`}'''
    s=rep(s,a,b)
    s=rep(s,"    case'prog-note':patchWeek(",
      "    case'prog-nokg':{const u=el.dataset.uid;patchWeek({progress:{[gk]:{nokg:{[u]:el.checked},...(el.checked?{kg:{[u]:''}}:{})}}});render();break}\n    case'prog-note':patchWeek(")
    s=rep(s,"const kg=prog&&prog.kg&&prog.kg[e.uid];\n  const vids","const kg=prog&&prog.kg&&prog.kg[e.uid];const nokg=prog&&prog.nokg&&prog.nokg[e.uid];\n  const vids")
    s=rep(s,"${done||kg?`<div class=\"statusline\">","${done||kg||nokg?`<div class=\"statusline\">")
    s=rep(s,"${kg?`<span class=\"muted\">· usó ${esc(kg)} kg</span>`:''}</div>`:''}","${kg?`<span class=\"muted\">· usó ${esc(kg)} kg</span>`:nokg?`<span class=\"muted\">· sin peso</span>`:''}</div>`:''}")
    s=rep(s,".kg .input{width:84px;padding:6px 8px}\n",".kg .input{width:84px;padding:6px 8px}\n.kgrow{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}\n")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-11-30',title:'Novedades',items:[
    'Nueva casilla «No he usado peso» en cada ejercicio del entreno: si la marcas, desaparece el «Peso usado» y Adri ve que ese día lo hiciste sin peso.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
