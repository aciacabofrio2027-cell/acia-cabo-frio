# -*- coding: utf-8 -*-
import glob, re
from html.parser import HTMLParser

class VisibleWordCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.words = set()
        self.in_script = False
        self.in_style = False
    
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.in_script = True
            
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.in_script = False
            
    def handle_data(self, data):
        if not self.in_script and not self.in_style:
            # extract words
            for w in re.findall(r'[a-zA-Z]{3,}', data):
                self.words.add(w)

all_words = set()
for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    parser = VisibleWordCollector()
    parser.feed(content)
    all_words.update(parser.words)

# Portuguese word list approximation or common patterns
# Let's check which words look strictly English
with open('scripts/all_visible_words.txt', 'w', encoding='utf-8') as out:
    for w in sorted(all_words):
        out.write(w + '\n')

print(f"Collected {len(all_words)} unique visible words.")
