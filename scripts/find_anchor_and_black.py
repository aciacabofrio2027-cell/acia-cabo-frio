import glob, re

for fname in sorted(glob.glob('*.html')):
    if fname == 'hub-associado.html': continue
    with open(fname, 'r', encoding='utf-8') as f:
        text = f.read()
    
    print(f"\n==================== {fname} ====================")
    # Check for anchor
    anchor_matches = re.findall(r'([^<>\n]*anchor[^<>\n]*)', text, re.IGNORECASE)
    print(f"Anchor occurrences ({len(anchor_matches)}):")
    for am in anchor_matches[:10]:
        print("  ", am.strip()[:100])
        
    # Check for black/dark backgrounds
    dark_bg_patterns = [
        r'bg-primary\b',
        r'bg-primary-container\b',
        r'bg-slate-900\b',
        r'bg-slate-950\b',
        r'bg-black\b',
        r'bg-\[#0[fF]172[aA]\]',
        r'bg-gray-900\b'
    ]
    dark_matches = []
    for p in dark_bg_patterns:
        m = re.findall(p, text)
        if m:
            dark_matches.append((p, len(m)))
    print("Dark backgrounds:", dark_matches)
