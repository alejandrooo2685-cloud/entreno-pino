import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f).read()
    s=rep(s,"document.addEventListener('pointerdown',ev=>{if(ev.target.closest('.sug'))ev.preventDefault()});",
"""let sugAt=0;
function pickSug(b){const el=document.getElementById(b.dataset.for);sugAt=Date.now();
  if(el){el.value=b.dataset.val;el.blur();el.dispatchEvent(new Event('change',{bubbles:true}))}hideSugs()}
/* Se elige al tocar (pointerdown), antes de que el teclado se cierre y la pantalla se mueva: así basta un toque */
document.addEventListener('pointerdown',ev=>{const b=ev.target.closest('.sug');if(!b)return;ev.preventDefault();pickSug(b)});""")
    s=rep(s,"    case'sug':{const el=document.getElementById(b.dataset.for);if(el){el.value=b.dataset.val;el.dispatchEvent(new Event('change',{bubbles:true}))}hideSugs();return}",
             "    case'sug':{if(Date.now()-sugAt>800)pickSug(b);return}")
    open(f,'w').write(s);print('ok',f)
