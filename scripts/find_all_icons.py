# -*- coding: utf-8 -*-
import glob, re

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    icons = re.findall(r'<span class="[^"]*material-symbols-outlined[^"]*">([^<]+)</span>', content)
    english_words_in_icons = [icon for icon in icons if re.match(r'^[a-zA-Z_]+$', icon)]
    print(f"{f}: {len(english_words_in_icons)} icons: {sorted(set(english_words_in_icons))}")
