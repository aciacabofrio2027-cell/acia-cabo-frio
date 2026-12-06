# -*- coding: utf-8 -*-
import glob, re

target = re.compile(r'(?i)\b(?:city\s*tour|tour\b|resort|spa\b|yoga|lounge|pet\s*friendly|wi-fi|wifi|hub|kpi|kpis|feed\b|briefing|pitch|workshop|masterclass|cases?\b|insights?\b|leads?\b)')

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    for i, line in enumerate(lines, 1):
        if '<script' in line or '<style' in line or '<link' in line:
            continue
        cleaned = re.sub(r'data-alt="[^"]*"', '', line)
        cleaned = re.sub(r'class="[^"]*"', '', cleaned)
        m = target.findall(cleaned)
        if m:
            print(f"{f}:{i} {m}: {line.strip()[:100]}")
