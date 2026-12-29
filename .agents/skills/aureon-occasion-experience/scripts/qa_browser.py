#!/usr/bin/env python3
"""AUREON browser QA; requires Playwright. Intercepts local assets, checks critical routes.
This is NOT an iPhone/Safari/WeChat or live-CDN performance test.
Prerequisite: pip install playwright && playwright install chromium
"""
import argparse
import json
import mimetypes
from pathlib import Path
from urllib.parse import unquote, urlsplit

def test(site,contract):
    try: from playwright.sync_api import sync_playwright
    except ImportError: return {'status':'BLOCKED','failures':['Playwright is not installed'],'warnings':[]}
    report={'status':'PASS_BROWSER_ONLY','failures':[],'warnings':[],'viewports':[]}
    if not contract.get('scenes'):
        return {'status':'FAIL','failures':['Missing scene navigation contract; STORY coverage unproven'],'warnings':[]}
    root=Path(site).resolve()
    url='https://aureon-local.invalid/index.html'
    def serve(route):
        request_path=unquote(urlsplit(route.request.url).path).lstrip('/')
        file=(root/request_path).resolve()
        if not file.is_relative_to(root) or not file.is_file():
            route.fulfill(status=404,body='Not Found',content_type='text/plain');return
        mime=mimetypes.guess_type(file.name)[0] or 'application/octet-stream'
        route.fulfill(status=200,body=file.read_bytes(),content_type=mime)
    try:
        with sync_playwright() as p:
            exe='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None
            browser=p.chromium.launch(headless=True,executable_path=exe,args=['--no-sandbox'])
            try:
                for width in contract.get('viewports',[320,390,430]):
                    context=browser.new_context(viewport={'width':width,'height':750},device_scale_factor=1)
                    page=context.new_page()
                    page.route('https://aureon-local.invalid/**',serve)
                    exceptions=[];http_errors=[]
                    page.on('pageerror',lambda err:exceptions.append(str(err)))
                    page.on('console',lambda msg:exceptions.append('Console error: '+msg.text) if msg.type=='error' else None)
                    page.on('response',lambda res:http_errors.append(str(res.status)+' '+res.url) if res.status>=400 else None)
                    v={'width':width,'scenes':[]}
                    page.goto(url,wait_until='load',timeout=20000);page.wait_for_timeout(700)
                    for scene in contract['scenes']:
                        name=scene['name']
                        if scene.get('hash'):
                            page.goto(url+scene['hash'],wait_until='load',timeout=20000);page.wait_for_timeout(700)
                        for css in scene.get('clicks',[]):
                            try:page.locator(css).first.click(timeout=5500);page.wait_for_timeout(300)
                            except Exception as err:report['failures'].append(f'{width}px {name}: click {css} failed: {str(err)[:90]}')
                        critical=scene.get('critical',[])
                        if not critical:report['failures'].append(f'{width}px {name}: no critical selector defined')
                        for css in critical:
                            try:
                                loc=page.locator(css).first
                                loc.wait_for(state='visible',timeout=3000)
                                rect=loc.bounding_box()
                                if not rect:raise ValueError('no bounding box')
                                if scene.get('must_be_in_viewport',True) and (rect['y']< -2 or rect['y']+rect['height']>750+2 or rect['x']< -2 or rect['x']+rect['width']>width+2):
                                    report['failures'].append(f'{width}px {name}: {css} clipped/offscreen: {rect}')
                            except Exception as err:report['failures'].append(f'{width}px {name}: {css} invisible: {str(err)[:90]}')
                        overflow=page.evaluate('document.documentElement.scrollWidth > window.innerWidth + 2')
                        if overflow:report['failures'].append(f'{width}px {name}: horizontal overflow')
                        v['scenes'].append(name)
                    for err in exceptions:report['failures'].append(f'{width}px JS: {err}')
                    for err in http_errors:report['failures'].append(f'{width}px HTTP: {err}')
                    context.close();report['viewports'].append(v)
                if contract.get('no_js_long_page'):
                    ctx=browser.new_context(viewport={'width':390,'height':750},java_script_enabled=False)
                    pg=ctx.new_page();pg.route('https://aureon-local.invalid/**',serve);pg.goto(url,wait_until='load',timeout=20000)
                    top=pg.evaluate('window.scrollY');height=pg.evaluate('document.documentElement.scrollHeight')
                    pg.mouse.wheel(0,1600);pg.wait_for_timeout(300)
                    after=pg.evaluate('window.scrollY')
                    if height>950 and after<=top+10:report['failures'].append('No-JS fallback: long page cannot scroll')
                    ctx.close()
            finally:browser.close()
    except Exception as err:
        report['failures'].append('Browser setup/test aborted: '+str(err)[:300])
    if report['failures']:report['status']='FAIL'
    report['warnings'].append('Chromium intercepted-resource simulation does not establish real iPhone/WeChat or production cold-load quality')
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('site');ap.add_argument('--contract',required=True);ap.add_argument('--output')
    args=ap.parse_args()
    contract=json.loads(Path(args.contract).read_text(encoding='utf-8'))
    result=test(args.site,contract)
    if args.output:Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(1 if result['status']=='FAIL' else 0)
