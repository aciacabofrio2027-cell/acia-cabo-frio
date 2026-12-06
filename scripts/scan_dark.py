import glob, re

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # find all elements with dark backgrounds
    matches = re.findall(r'class="([^"]*(?:bg-black|bg-slate-9\d\d|bg-gray-9\d\d|bg-neutral-9\d\d|bg-primary\b|bg-zinc-9\d\d)[^"]*)"', content)
    if matches:
        print(f"=== {f} ({len(matches)} items) ===")
        for m in matches[:10]:
            print(f"   {m[:90]}")
