# -*- coding: utf-8 -*-
import glob, re

target_words = [
    'Friendly', 'Pet', 'Hub', 'hub', 'Resort', 'resort', 'Spa', 'Yoga', 'design',
    'wifi', 'Wi-Fi', 'business', 'store', 'check', 'marketing', 'smart', 'tech',
    'trending', 'app', 'App', 'Prime', 'Coworking', 'coworking', 'Feedback', 'feedback',
    'arrow', 'forward', 'handshake', 'how', 'query', 'rocket', 'room', 'safety',
    'seat', 'security', 'send', 'star', 'stars', 'sunny', 'takeoff', 'touch', 'toy',
    'user', 'visibility', 'workspace', 'loyalty', 'emergency', 'currency', 'meeting', 'military'
]

pattern = re.compile(r'\b(' + '|'.join(re.escape(w) for w in target_words) + r')\b')

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    matches_in_file = []
    for lno, line in enumerate(lines, 1):
        # ignore script/style tags if simple
        if '<script' in line or '<style' in line or '<link' in line:
            continue
        m = pattern.findall(line)
        if m:
            matches_in_file.append((lno, line.strip(), set(m)))
            
    if matches_in_file:
        print(f"=== {f} ({len(matches_in_file)} lines) ===")
        for lno, text, words in matches_in_file[:25]:
            print(f"  L{lno} [{', '.join(words)}]: {text[:110]}")
