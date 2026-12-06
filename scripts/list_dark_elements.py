import glob, re

for fname in sorted(glob.glob('*.html')):
    if fname == 'hub-associado.html': continue
    with open(fname, 'r', encoding='utf-8') as f:
        text = f.read()
    
    print(f"\n==================== {fname} ====================")
    # Find tags with bg-primary or bg-slate-900 or bg-slate-950 or bg-black or similar
    pattern = re.compile(r'<([^>]*?\b(?:bg-primary|bg-slate-900|bg-slate-950|bg-black|bg-gray-900)\b[^>]*>)')
    matches = pattern.findall(text)
    for m in matches:
        print("  <" + m[:110] + ">")
