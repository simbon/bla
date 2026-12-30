from playwright.sync_api import sync_playwright
import pathlib, sys
root=pathlib.Path(__file__).resolve().parents[2]
url='http://127.0.0.1:8765/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
 page=c.new_page();errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto(url);page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller')
 page.screenshot(path=str(root/'bla-anteprima-mobile.png'),full_page=True)
 assert page.locator('#readyBadge').inner_text()=='Da configurare'
 page.locator('#prepare').click();page.locator('#error').wait_for(state='visible');assert 'Motore TinyASR non ancora installato' in page.locator('#error').inner_text()
 page.locator('#privacy').click();assert page.locator('#privacyDialog').is_visible();page.locator('#closePrivacy').click()
 # Simulate the browser's POST to the share endpoint while offline: real worker, no external traffic.
 c.set_offline(True)
 response=page.evaluate('''async()=>{const f=new FormData();f.append('audio',new Blob(['test'],{type:'audio/ogg'}),'test.ogg');const r=await fetch('share-inbox',{method:'POST',body:f});return {url:r.url,status:r.status}}''')
 assert 'inbox=' in response['url'] and response['status']==200,response
 page.goto(response['url']);page.locator('#error').wait_for(state='visible');assert 'Prepara il modello' in page.locator('#error').inner_text()
 assert page.evaluate('''async()=>{const m=await import('./inbox.js');return (await m.take('nonexistent')).length===0}''')
 page.reload();assert page.locator('h1').is_visible();assert not errors,errors
 c.close();d=b.new_context(viewport={'width':1280,'height':980},device_scale_factor=1);pg=d.new_page();pg.goto(url);pg.evaluate('navigator.serviceWorker.ready');pg.screenshot(path=str(root/'bla-anteprima-desktop.png'),full_page=True);b.close()
 print('PASS: UI mobile e desktop, errore motore mancante, dialog privacy, POST locale offline simulato, consumo inbox, reload offline; nessuna eccezione JS.')
