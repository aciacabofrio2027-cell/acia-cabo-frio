import glob, re

for f in sorted(glob.glob("*.html")):
    content = open(f, encoding="utf-8").read()
    styles = re.findall(r'font-family:[^;\"}]+', content, re.IGNORECASE)
    if styles:
        print(f, styles)
