import glob, re

for f in sorted(glob.glob("*.html")):
    content = open(f, encoding="utf-8").read()
    fonts = re.findall(r'fonts\.googleapis\.com/css2\?[^"\'\s]+', content)
    tw_fonts = re.findall(r'"fontFamily":\s*\{[^}]+\}', content)
    tw_fonts2 = re.findall(r'fontFamily:\s*\{[^}]+\}', content)
    print("===", f, "===")
    print("Google fonts:", list(set(fonts)))
    if tw_fonts:
        print("Tailwind font config:", tw_fonts[0][:150])
    elif tw_fonts2:
        print("Tailwind font config:", tw_fonts2[0][:150])
    
    # Check body classes
    body_match = re.search(r'<body[^>]*>', content)
    if body_match:
        print("Body tag:", body_match.group(0))
