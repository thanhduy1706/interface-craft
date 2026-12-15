import json,tempfile,subprocess,os,time,requests
from pathlib import Path
from websockets.sync.client import connect
f=Path('docs/index.html').resolve()
with tempfile.TemporaryDirectory() as profile:
 proc=subprocess.Popen([os.environ['CHROME'],'--headless','--disable-background-networking',*(['--no-sandbox'] if os.getuid()==0 else []),'--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],stderr=subprocess.DEVNULL)
 try:
  time.sleep(.6);port=(Path(profile)/'DevToolsActivePort').read_text().splitlines()[0]; ws=connect(requests.get('http://localhost:'+port+'/json/list').json()[0]['webSocketDebuggerUrl'],max_size=10000000)
  def cmd(m,**kwargs):
   ws.send(json.dumps(dict(id=1,method=m,params=kwargs)))
   while True:
    r=json.loads(ws.recv(timeout=5))
    if r.get('id'):return r['result']
  def ev(x):return cmd('Runtime.evaluate',expression=x,returnByValue=True)['result'].get('value')
  print(cmd('Browser.getVersion')['product']);cmd('Page.navigate',url=f.as_uri());time.sleep(.45)
  for w,h in [(320,640),(375,812),(768,1024),(1440,900)]:
   cmd('Emulation.setDeviceMetricsOverride',width=w,height=h,deviceScaleFactor=1,mobile=False)
   for i in range(3):
    for j in range(2):
     r=ev(f"tabs[{i}].click();states[{j}].click();[document.documentElement.scrollWidth-document.documentElement.clientWidth,Math.round(screens[index].querySelector('button').getBoundingClientRect().top-box.getBoundingClientRect().top)]")
     print(w,i,j,*r);assert r[0]==0
     assert ev("screens[0].querySelector('button').click();!screens[0].lastElementChild.hidden" if i==0 else "screens[index].querySelector('button').click();!!screens[index].querySelector('output').textContent")
     if not i:ev("screens[0].querySelector('button').click()")
  # Round trip without click() or refocusing between steps.
  def keypress(key,code,vk,shift=False):
   for event in ('keyDown','keyUp'):
    cmd('Input.dispatchKeyEvent',type=event,text=(chr(13) if vk==13 else key if vk==32 else "") if event=="keyDown" else "",key=key,code=code,windowsVirtualKeyCode=vk,modifiers=8 if shift else 0)
  for width,height in [(320,568),(1440,900)]:
   cmd('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=False)
   for mode in range(2):
    ev(f'tabs[2].click();states[{mode}].click();screens[2].querySelector("button").focus()')
    for expected in ('Weekly route digest', 'Weekly route digest, New map editions'):
     keypress('Enter','Enter',13)
     assert ev('screens[2].querySelector("output").textContent')=='Saved in this preview: '+expected
     keypress('Tab','Tab',9,True)
     assert ev('document.activeElement===screens[2].querySelectorAll("input")[1]')
     keypress(' ','Space',32)
     assert ev('screens[2].querySelector("output").textContent')=='Unsaved changes', (width,mode,'stale confirmation')
     keypress(' ','Space',32)
     assert ev('screens[2].querySelector("output").textContent')=='Saved in this preview: '+expected
     keypress(' ','Space',32)
     keypress('Tab','Tab',9)
     assert ev('document.activeElement===screens[2].querySelector("button")')
  print('PASS: keyboard save, edit, save again in both modes at narrow and wide widths')
  # Exercise the repaired examples after interaction, not just their resting state.
  errors=[]
  for w,h in [(320,568),(375,667),(390,844),(619,800),(620,800),(621,800),(844,390),(1440,900)]:
   cmd('Emulation.setDeviceMetricsOverride',width=w,height=h,deviceScaleFactor=1,mobile=False)
   for i in range(3):
    ev(f'tabs[{i}].click();states[1].click()')
    if i==0: ev('screens[0].querySelector("button").click()')
    if i==1: ev('all(".item b")[0].textContent="NorthCoastSurveyRevision2026FinalProofMap"')
    if i==2: ev('all("input")[1].checked=true')
    for k in range(3 if i==1 else 1):
     if i!=0:
      ev(f'screens[index].querySelectorAll("button")[{k}].click()')
      assert ev('screens[index].querySelector("output").textContent.includes(index===1?screens[index].querySelectorAll("b")['+str(k)+'].textContent:"New map editions")')
     issues=ev("""(() => {
       const root=screens[index], bounds=box.getBoundingClientRect(), bad=[];
       const actions=[...root.querySelectorAll('.item button')];
       if(actions.some(b=>Math.abs(b.getBoundingClientRect().left-actions[0].getBoundingClientRect().left)>1))bad.push('review alignment');
       for(const e of root.querySelectorAll('button,b,span,label,output,h2,p')){
         const r=e.getBoundingClientRect(); if(!r.width)continue;
         if(r.right>bounds.right+1||r.left<bounds.left-1||e.scrollWidth>e.clientWidth+1||(getComputedStyle(e).overflowY!=='visible'&&e.scrollHeight>e.clientHeight+1))bad.push(e.tagName+' overflow');
         if(e.matches('label,button')){
           if(r.width<44||r.height<44)bad.push(e.tagName+' height '+r.height);
           e.scrollIntoView({block:'center'});const t=e.getBoundingClientRect();
           if(!e.contains(document.elementFromPoint(t.x+t.width/2,t.y+t.height/2)))bad.push('covered');
         }
       }
       if(document.documentElement.scrollWidth>innerWidth)bad.push('page overflow');
       return bad;
     })()""")
     assert issues is not None
     if issues:errors.append((w,i,k,issues))
    if i==0: ev('screens[0].querySelector("button").click()')
  assert not errors, errors
  # Change panel width independently of the desktop viewport.
  cmd('Emulation.setDeviceMetricsOverride',width=1440,height=900,deviceScaleFactor=1,mobile=False)
  failures=[]
  widths=sorted(set(range(240,961,20)) | {359,361,499,501,559,561})
  for width in widths:
   ev(f'box.style.boxSizing="content-box";box.style.width="{width}px"')
   for i in range(3):
    ev(f'tabs[{i}].click()')
    problem=ev("""(() => {
      const root=screens[index], rect=e=>e.getBoundingClientRect(), area=rect(root), w=area.width;
      const button=rect(root.querySelector('button'));
      for(const e of root.querySelectorAll('button,b,span,label,output,h2,p,svg')){
        const r=rect(e); if(!r.width)continue;
        if(r.left<area.left-1||r.right>area.right+1)return 'outside panel';
      }
      if(index===0){
        const art=rect(root.querySelector('svg'));
        if(w<500 ? art.top<button.bottom : art.left<button.right)return 'illustration placement';
      }else if(index===1){
        for(const row of root.querySelectorAll('.item')){
          const title=rect(row.children[0]),status=rect(row.children[1]),action=rect(row.children[2]);
          if(w<360 ? action.top<status.bottom || action.width<w-1 : action.left<title.right)return 'review placement';
          if(w<560 ? status.top<title.bottom : status.left<title.right)return 'status placement';
        }
      }else{
        const title=rect(root.querySelector('h2')),choice=rect(root.querySelector('label'));
        if(w<560 ? choice.top<title.bottom : choice.left<title.right)return 'preferences grouping';
      }
      return 'ok';
    })()""")
    if problem!='ok':failures.append((width,i,problem))
  assert not failures,(len(failures),failures[:6])
  print('PASS:',len(widths)*3,'panel layouts including breakpoint neighbors')
  print('PASS: post-action bounds, targets, hit tests and output checks')
 finally:
  if proc.poll() is None:
   try:
    cmd('Browser.close');proc.wait(timeout=5)
   except Exception:
    proc.terminate();proc.wait()
