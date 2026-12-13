import json,tempfile,subprocess,os,time,requests
from pathlib import Path
from websockets.sync.client import connect
f=Path('docs/index.html').resolve()
with tempfile.TemporaryDirectory() as profile:
 proc=subprocess.Popen([os.environ['CHROME'],*(['--no-sandbox'] if os.getuid()==0 else []),'--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],stderr=subprocess.DEVNULL)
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
 finally:proc.terminate();proc.wait()
