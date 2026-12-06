import glob
import re

for f in sorted(glob.glob("*.html")):
    content = open(f, encoding="utf-8").read()
    m = re.search(r'(<a [^>]*href="index\.html"[^>]*>[\s\S]*?</a>)', content)
    if m:
        print("===", f, "===")
        print(m.group(1))
        print()
