import glob, re

for f in sorted(glob.glob("*.html")):
    content = open(f, encoding="utf-8").read()
    gfonts = re.findall(r'<link[^>]*fonts\.googleapis\.com[^>]*>', content)
    print("===", f, "===")
    for g in gfonts:
        print("  ", g)
