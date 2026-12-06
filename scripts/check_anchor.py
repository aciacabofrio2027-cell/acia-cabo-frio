with open('index.html', 'r', encoding='utf-8') as f:
    for i, l in enumerate(f.readlines(), 1):
        if 'anchor' in l.lower():
            print(f"index.html L{i}: {l.strip()}")

with open('ofertas-prime.html', 'r', encoding='utf-8') as f:
    for i, l in enumerate(f.readlines(), 1):
        if 'anchor' in l.lower():
            print(f"ofertas-prime.html L{i}: {l.strip()}")
