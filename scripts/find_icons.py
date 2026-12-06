import glob, re

for f in sorted(glob.glob("*.html")):
    content = open(f, encoding="utf-8").read()
    icons = re.findall(r'<link[^>]*rel=["\'][^"\']*icon[^"\']*["\'][^>]*>', content)
    print(f, icons)
