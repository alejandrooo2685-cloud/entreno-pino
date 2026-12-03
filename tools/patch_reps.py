import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    R='''<label class="kg" for="rp-${e.uid}">Repes hechas <input class="input reps" id="rp-${e.uid}" data-f="prog-reps" data-uid="${e.uid}" value="${esc((g.reps&&g.reps[e.uid])||'')}" placeholder="Ej: 8 o 8-7-6" autocomplete="off"></label>'''
    s=rep(s,'''${e.nw?`<span class="bwtag">Peso corporal · solo repeticiones</span>`:`<div class="kgrow">${g.nokg&&g.nokg[e.uid]?'':`''',
      '''${e.nw?`<div class="kgrow"><span class="bwtag">Peso corporal · solo repeticiones</span>'''+R+'''</div>`:`<div class="kgrow">${g.nokg&&g.nokg[e.uid]?`'''+R+'''`:`''')
    s=rep(s,"const nokg=prog&&prog.nokg&&prog.nokg[e.uid];","const nokg=prog&&prog.nokg&&prog.nokg[e.uid];const reps=prog&&prog.reps&&prog.reps[e.uid];")
    s=rep(s,"${done||kg||nokg?`<div class=\"statusline\">","${done||kg||nokg||reps?`<div class=\"statusline\">")
    s=rep(s,":nokg?`<span class=\"muted\">· sin peso</span>`:''}</div>`:''}",
            ":nokg?`<span class=\"muted\">· sin peso</span>`:''}${reps?`<span class=\"muted\">· hizo ${esc(reps)} repes</span>`:''}</div>`:''}")
    s=rep(s,"    case'prog-kg':{","    case'prog-reps':patchWeek({progress:{[gk]:{reps:{[el.dataset.uid]:v.trim()}}}});break;\n    case'prog-kg':{")
    s=rep(s,".kgrow{display:flex;",".kg .input.reps{width:120px}\n.kgrow{display:flex;")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-03b',title:'Novedades',items:[
    'Si marcas «No he usado peso» (o el ejercicio es de peso corporal), ahora puedes apuntar las repes que has hecho, por ejemplo «8» o «8-7-6» si es por series. Adri lo ve en ese ejercicio.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
