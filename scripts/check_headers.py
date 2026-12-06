import glob
from bs4 import BeautifulSoup

for f in sorted(glob.glob("*.html")):
    soup = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
    h = soup.find("header")
    if h:
        print("===", f, "===")
        for s in h.stripped_strings:
            if "ACIA" in s or "acia" in s.lower():
                print("  -", s)
