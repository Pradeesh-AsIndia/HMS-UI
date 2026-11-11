#!/usr/bin/env python3
"""Checks that every in-page target ('#id' in href / formaction / action) exists on the page it points to.

usage: python tools/check-anchors.py <folder> [<folder> ...]     e.g. python tools/check-anchors.py minibar-setup laundry
Run from the project folder. Pages of the JavaScript screens may build some targets at run time - check those by hand.
"""
import re,sys,pathlib
root=pathlib.Path('.')
mods=sys.argv[1:]
cache={}
def ids(path):
    if path not in cache:
        f=root/path.strip('/')/'index.html' if path.endswith('/') else root/path.strip('/')
        cache[path]=set(re.findall(r'\bid="([^"]+)"',f.read_text(encoding='utf-8'))) if f.exists() else None
    return cache[path]
bad=0
for m in mods:
  for pg in sorted(root.glob(m+'/*/index.html')):
    s=pg.read_text(encoding='utf-8'); url='/'+pg.parent.as_posix()+'/'
    for a,h in re.findall(r'\b(href|formaction|action)="([^"]*#[^"]+)"',s):
        if 'sprite.svg' in h: continue
        p,_,f=h.partition('#')
        p=p.split('?')[0] or url
        if not p.startswith('/'): continue
        i=ids(p)
        if i is None or f not in i:
            bad+=1; print(url,'->',h)
print('bad',bad)
