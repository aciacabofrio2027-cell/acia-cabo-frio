import glob
import re

img_urls = set()
for p in glob.glob('*/*.html'):
    with open(p, 'r', encoding='utf-8') as f:
        matches = re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', f.read())
        img_urls.update(matches)

print(f"Found {len(img_urls)} distinct images across files:")
for u in sorted(img_urls):
    print(" - ", u[:100])
