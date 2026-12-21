import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    # student sport view
    s=rep(s,"""<div class="muted">${esc(p.reason||'Sustituye al gimnasio de hoy.')}</div></div></div>`;
  }""","""<div class="muted">${esc(p.reason||'Sustituye al gimnasio de hoy.')}</div></div></div>`;
    html+=`<div class="field"><span class="label">Fotos para Adri</span><span class="muted" style="font-size:13px">Sube una captura de Strava, del reloj o lo que quieras enseñarle.</span>
      ${state.assets?photosHTML(g.photos,true,'data-kind="sphoto"',`data-act="up-sphoto" data-key="sp-${GK()}"`):photosHTML(g.photos,false,'','')}</div>`;
  }""")
    # coach sport view
    s=rep(s,"""      ${progressBadge(dayProg(w,GK()))}`;
  }""","""      ${progressBadge(dayProg(w,GK()))}
      ${(dayProg(w,GK()).photos||[]).length?`<div class="field"><span class="label">Fotos de ${esc(CFG.student)}</span>${photosHTML(dayProg(w,GK()).photos,false,'','')}</div>`:''}`;
  }""")
    s=rep(s,'alt="Foto de la comida" loading="lazy"','alt="Foto" loading="lazy"')
    # upload
    s=rep(s,"    else if(p.kind==='photo'){data=await shrinkImage(file);type=data.type||'image/jpeg'}",
            "    else if(p.kind==='photo'||p.kind==='sphoto'){data=await shrinkImage(file);type=data.type||'image/jpeg'}")
    s=rep(s,"    else{const cur=((dayProg(w,p.day).videos)||{})[p.uid]||[];",
"""    else if(p.kind==='sphoto'){const cur=dayProg(w,p.day).photos||[];await Store.update('weeks/'+p.week,{progress:{[p.day]:{photos:[...cur,item]}}});toast('Foto subida');
      notify('admin',`📷 ${CFG.student} ha subido una foto de su deporte del ${dayName(p.day.split('#')[0].split('_')[0])}.`,'spp-'+p.week+p.day)}
    else{const cur=((dayProg(w,p.day).videos)||{})[p.uid]||[];""")
    s=rep(s,"  else{const k=GK();const cur=((dayProg(w,k).videos)||{})[b.dataset.uid]||[];",
            "  else if(b.dataset.kind==='sphoto'){const k=GK();const cur=dayProg(w,k).photos||[];await patchWeek({progress:{[k]:{photos:cur.filter(x=>x.id!==id)}}});}\n  else{const k=GK();const cur=((dayProg(w,k).videos)||{})[b.dataset.uid]||[];")
    s=rep(s,"    case'up-video':","    case'up-sphoto':pickFile({kind:'sphoto',key:b.dataset.key,week:state.weekId,day:GK()},'image/*');return;\n    case'up-video':")
    s=rep(s,"const CHANGELOG=[\n","""const CHANGELOG=[
  {v:'2026-12-21',title:'Novedades',items:[
    'Días de deporte: ahora puedes subir fotos (por ejemplo la captura de Strava con los kilómetros y el ritmo). Adri las ve en ese día y le llega un aviso.'
  ]},
""")
    open(f,'w').write(s);print('ok',f)
