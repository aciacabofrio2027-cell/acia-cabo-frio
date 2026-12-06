# -*- coding: utf-8 -*-
import glob, re

words = [
    'tour', 'delivery', 'hall', 'lounge', 'stand', 'stands', 'performance',
    'insight', 'insights', 'target', 'leads', 'lead', 'cases', 'case',
    'pitch', 'workshop', 'workshops', 'ranking', 'status', 'online',
    'check-in', 'check-out', 'buffet', 'deck', 'beach', 'shopping',
    'smart', 'expert', 'premium', 'banner', 'card', 'briefing', 'masterclass',
    'ticket', 'feed', 'newsletter', 'setup', 'fast', 'layout', 'timing',
    'networking', 'know-how', 'b2b', 'b2c', 'kpi', 'kpis', 'dashboard'
]

pattern = re.compile(r'\b(' + '|'.join(re.escape(w) for w in words) + r')\b', re.IGNORECASE)

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    matches = []
    for idx, l in enumerate(lines, 1):
        # exclude script/style and classes like target="_blank"
        cleaned_line = re.sub(r'target="_blank"', '', l)
        cleaned_line = re.sub(r'class="[^"]*"', '', cleaned_line)
        cleaned_line = re.sub(r'data-alt="[^"]*"', '', cleaned_line)
        if '<script' in l or '<style' in l or '<link' in l:
            continue
        m = pattern.findall(cleaned_line)
        if m:
            matches.append((idx, l.strip(), set(w.lower() for w in m)))
            
    if matches:
        print(f"=== {f} ({len(matches)} lines) ===")
        for idx, line, wset in matches:
            print(f"  L{idx} {list(wset)}: {line[:100]}")
