#!/usr/bin/env python3
"""AUREON static preflight: file integrity, bypassed assertions and basic metadata.
This is NOT a substitute for browser, visual or real-device QA.
"""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html.parser import HTMLParser

ASSET_ATTRS = {'src', 'poster'}

class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.title_text = ''
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'title': self.in_title = True
        for key in ASSET_ATTRS:
            if d.get(key): self.refs.append(d[key])
        if tag == 'link' and d.get('rel') in ('stylesheet', 'preload', 'icon') and d.get('href'):
            self.refs.append(d['href'])
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
    def handle_data(self, text):
        if self.in_title: self.title_text += text

def local_ref(raw):
    if not raw or raw.startswith(('#', 'data:', 'blob:', 'mailto:', 'tel:', '//')): return None
    u=urlsplit(raw)
    if u.scheme or u.netloc: return None
    path=unquote(u.path)
    return path or None

def inspect_site(directory):
    directory=Path(directory).resolve()
    defects=[]; warnings=[]; metrics={}
    index=directory/'index.html'
    if not index.is_file(): return {'status':'FAIL','failures':['Missing index.html'],'warnings':[], 'metrics':{}}
    html=index.read_text(encoding='utf-8')
    p=AssetParser();p.feed(html)
    if not p.title_text.strip(): defects.append('Missing browser <title>')
    if re.search(r'(最终生日卡|未命名文档|untitled document)',p.title_text,re.I):
        defects.append('Browser title contains internal/draft wording')
    refs=set(p.refs)
    css_paths=[f for f in directory.rglob('*.css') if f.is_file()]
    for css in css_paths:
        body=css.read_text(encoding='utf-8',errors='replace')
        for u in re.findall(r'url\(\s*[\x27\x22]?([^\)\x27\x22]+)',body,re.I):
            rel=local_ref(u)
            if rel and not (css.parent/rel).is_file():
                defects.append(f'Missing CSS asset: {css.relative_to(directory)} -> {rel}')
    for ref in sorted(refs):
        rel=local_ref(ref)
        if rel and not (directory/rel.lstrip('/')).is_file(): defects.append(f'Missing HTML asset: {rel}')
    for test_file in directory.rglob('*'):
        if test_file.is_file() and (test_file.name.startswith('test_') or test_file.name.startswith('qa_')) and test_file.suffix in ('.py','.js','.mjs','.ts'):
            src=test_file.read_text(encoding='utf-8',errors='replace')
            for line_no,line in enumerate(src.splitlines(),1):
                if re.search(r'\bassert\b[^#\n]*(?:\bor\s+True\b|\|\|\s*true\b)',line):
                    defects.append(f'Nonfunctional assertion in {test_file.relative_to(directory)}:{line_no}')
    total_assets=sum(f.stat().st_size for f in directory.rglob('*') if f.is_file())
    metrics={'entry_html_bytes':len(html.encode('utf-8')),'total_project_bytes':total_assets,'html_asset_refs':len(refs)}
    if metrics['entry_html_bytes']>2_000_000:
        warnings.append('Large HTML: assess embedded media and mobile first-load cost')
    warnings.extend(['Static check does not detect runtime ReferenceError or no-JS scroll failures',
                     'Static check cannot verify actual iPhone, WeChat, browser downloads or visual glyph quality'])
    return {'status':'FAIL' if defects else 'PASS_STATIC_ONLY','failures':defects,'warnings':warnings,'metrics':metrics}

def self_test():
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as d:
        root=Path(d)
        (root/'index.html').write_text('<!doctype html><title>Wedding</title><img src="photo.webp"><script src="app.js"></script>',encoding='utf-8')
        (root/'photo.webp').write_bytes(b'x');(root/'app.js').write_text('let x = 1;')
        assert inspect_site(root)['status']=='PASS_STATIC_ONLY'
        (root/'photo.webp').unlink()
        assert any('Missing HTML asset' in e for e in inspect_site(root)['failures'])
        (root/'photo.webp').write_bytes(b'x')
        (root/'test_fake.py').write_text('assert x == 2 or True')
        assert any('Nonfunctional assertion' in e for e in inspect_site(root)['failures'])
    print('PASS: checker catches missing assets and no-op assertions; valid sample stays PASS_STATIC_ONLY')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('site',nargs='?')
    ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args()
    if args.self_test: self_test()
    else:
        if not args.site: ap.error('site directory is required')
        result=inspect_site(args.site)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        raise SystemExit(1 if result['status']=='FAIL' else 0)
