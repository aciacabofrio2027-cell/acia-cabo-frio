import re

print("=== CHECKING INDEX.HTML FOOTER AND BADGE ===")
with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

m = re.search(r'<footer.*?</footer>', c, re.DOTALL)
if m:
    print(m.group(0)[:300])

print("\n=== CHECKING CONTATO.HTML FOOTER ===")
with open('contato.html', 'r', encoding='utf-8') as f:
    c = f.read()
m = re.search(r'<footer.*?</footer>', c, re.DOTALL)
if m:
    print(m.group(0)[:300])

print("\n=== CHECKING MEMORIAL-90-ANOS.HTML FOOTER & HERO ===")
with open('memorial-90-anos.html', 'r', encoding='utf-8') as f:
    c = f.read()
m = re.search(r'<footer.*?</footer>', c, re.DOTALL)
if m:
    print(m.group(0)[:300])
