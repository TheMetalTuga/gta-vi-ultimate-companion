"""Real localhost HTTP smoke test, for a browser environment with normal networking."""
import functools, http.server, json, os, pathlib, threading
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root))
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if pathlib.Path('/usr/bin/chromium').exists() else None),headless=True,args=['--no-sandbox'])
  context=browser.new_context(viewport={'width':390,'height':844}); page=context.new_page();page.set_default_timeout(15000)
  page.goto(f'http://127.0.0.1:{server.server_port}/');page.wait_for_function('navigator.serviceWorker.controller !== null');assert page.evaluate('isSecureContext')
  page.locator('#real-start').click();page.locator('#setup-name').fill('Synthetic offline smoke test');page.locator('#setup-confirm').click();page.wait_for_function("JSON.parse(localStorage.getItem('gta-vi-companion-library-v1')||'null')?.active?.package.catalogRevision===3")
  before=page.evaluate("localStorage.getItem('gta-vi-companion-library-v1')");assert before
  keys=page.evaluate("async()=>{const out=[];for(const k of await caches.keys())for(const r of await (await caches.open(k)).keys())out.push(new URL(r.url).pathname);return out}")
  assert all(not any(x in k for x in ('content-rev','guide-rev','version.json','guide-manifest','mobile/')) for k in keys),keys
  context.set_offline(True);page.reload();assert page.locator('meta[name=gta-vi-app-version]').get_attribute('content')==json.loads((root/'version.json').read_text())['appVersion'];assert page.evaluate("localStorage.getItem('gta-vi-companion-library-v1')")==before
  print('PASS real Chromium service-worker installation, private state preservation and offline reload');browser.close()
finally:server.shutdown()
