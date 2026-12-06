# -*- coding: utf-8 -*-
import glob, re

patterns = {
    'anchor': re.compile(r'anchor', re.I),
    'bg-primary': re.compile(r'class="[^"]*bg-primary[^"]*"'),
    'bg-slate-900': re.compile(r'class="[^"]*bg-slate-900[^"]*"'),
    'bg-black': re.compile(r'class="[^"]*bg-black[^"]*"')
}

all_clean = True
for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    for name, p in patterns.items():
        m = p.findall(content)
        if m:
            all_clean = False
            print(f'Found {name} in {f}: {len(m)} occurrences -> {m[:2]}')

if all_clean:
    print('ALL HTML FILES ARE COMPLETELY CLEAN of anchor, bg-primary, bg-slate-900, and bg-black!')
