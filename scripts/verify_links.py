import glob
import re
import os

html_files = sorted(glob.glob('*.html'))
print(f"Verifying {len(html_files)} root HTML files:")

all_good = True
for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    links = re.findall(r'href=[\'"]([a-zA-Z0-9_\-]+\.html(?:#[a-zA-Z0-9_\-]*)?)[\'"]', content)
    broken = []
    for l in links:
        target_file = l.split('#')[0]
        if not os.path.exists(target_file):
            broken.append(l)
    status = "OK" if not broken else f"BROKEN: {broken}"
    print(f" - {hf} ({len(links)} links): {status}")
    if broken:
        all_good = False

print("\nAll links successfully validated!" if all_good else "\nSome broken links were found.")
