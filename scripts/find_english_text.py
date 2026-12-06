# -*- coding: utf-8 -*-
import glob, re
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.texts = []
        self.in_script = False
        self.in_style = False
    
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.in_script = True
        # Check title and placeholder attributes
        for attr, val in attrs:
            if attr in ('title', 'placeholder', 'alt', 'aria-label') and val:
                self.texts.append((val, f'attr:{attr}'))
    
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.in_script = False
            
    def handle_data(self, data):
        if not self.in_script:
            t = data.strip()
            if t:
                self.texts.append((t, 'text'))

common_english = [
    'coworking', 'hub', 'app', 'online', 'feedback', 'networking', 'know-how',
    'case', 'cases', 'insight', 'insights', 'dashboard', 'stand', 'stands',
    'performance', 'workshop', 'workshops', 'business', 'leads', 'lead',
    'download', 'downloads', 'check-in', 'check-out', 'booking', 'buffet',
    'resort', 'resorts', 'flat', 'flats', 'hostel', 'hostels', 'delivery',
    'trending', 'newsletter', 'briefing', 'pitch', 'masterclass', 'store',
    'showroom', 'ticket', 'design', 'expert', 'pool', 'deck', 'rooftop',
    'lounge', 'fast', 'smart', 'food', 'drink', 'drinks', 'coffee', 'break',
    'all inclusive', 'day use', 'pet friendly', 'wifi', 'wi-fi', 'tour', 'city tour',
    'street food', 'seafood', 'sunset', 'beach', 'club', 'fitness', 'spa',
    'wellness', 'check', 'rating', 'ranking', 'status', 'prime'
]

pattern = re.compile(r'\b(' + '|'.join(re.escape(w) for w in common_english) + r')\b', re.IGNORECASE)

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    parser = TextExtractor()
    parser.feed(content)
    
    results = []
    for txt, origin in parser.texts:
        found = pattern.findall(txt)
        if found:
            results.append((txt, found, origin))
            
    if results:
        print(f"=== {f} ({len(results)} matches) ===")
        for txt, words, origin in results:
            print(f"  [{', '.join(set(w.lower() for w in words))}] ({origin}): {txt[:80]}")
