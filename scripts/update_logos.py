import re

# 1. Update contato.html and memorial-90-anos.html
pattern1 = re.compile(
    r'<a href="index\.html" class="flex items-center gap-3 group flex-shrink-0">\s*'
    r'<img alt="ACIA Cabo Frio Logo" class="h-10 w-auto object-contain transition-transform group-hover:scale-105" src="assets/img/logo-acia\.png"/>\s*'
    r'<div class="flex flex-col">\s*'
    r'<span class="font-headline font-bold text-xl uppercase tracking-tight text-primary leading-none">ACIA</span>\s*'
    r'<span class="text-xs text-on-surface-variant font-medium tracking-wide">Cabo Frio • Desde 1932</span>\s*'
    r'</div>\s*'
    r'</a>',
    re.IGNORECASE
)

replacement1 = (
    '<a href="index.html" class="flex items-center gap-3 group flex-shrink-0" aria-label="ACIA Cabo Frio - Página Inicial">\n'
    '        <img alt="ACIA Cabo Frio" class="h-10 sm:h-12 w-auto object-contain transition-transform group-hover:scale-105" src="assets/img/acia-h-mini.png"/>\n'
    '        <span class="hidden sm:inline-block text-xs text-on-surface-variant font-medium tracking-wide border-l border-slate-300 pl-3">Cabo Frio • Desde 1932</span>\n'
    '      </a>'
)

for fname in ["contato.html", "memorial-90-anos.html"]:
    with open(fname, "r", encoding="utf-8") as f:
        content = f.read()
    new_content, count = pattern1.subn(replacement1, content)
    print(f"{fname}: {count} matches replaced")
    with open(fname, "w", encoding="utf-8") as f:
        f.write(new_content)

# 2. Update guia-turismo.html, hub-associado.html, observatorio-economico.html, ofertas-prime.html
pattern2 = re.compile(
    r'<a href="index\.html" class="flex items-center gap-space-md flex-shrink-0 hover:opacity-90 transition-opacity">'
    r'<img alt="ACIA Cabo Frio Logo" class="h-8 w-auto object-contain" [^>]*>'
    r'<div class="flex flex-col">'
    r'<span class="font-headline-sm text-headline-sm uppercase tracking-tight text-on-surface leading-none">ACIA</span>'
    r'<span class="font-label-sm text-label-sm text-on-surface-variant">Cabo Frio • Fundada em 1932</span>'
    r'</div>(?:</div>)?</a>',
    re.IGNORECASE
)

replacement2 = (
    '<a href="index.html" class="flex items-center gap-space-md flex-shrink-0 hover:opacity-90 transition-opacity" aria-label="ACIA Cabo Frio - Página Inicial">'
    '<img alt="ACIA Cabo Frio" class="h-10 sm:h-11 w-auto object-contain transition-transform hover:scale-105" src="assets/img/acia-h-mini.png"/>'
    '<span class="hidden sm:inline-block font-label-sm text-label-sm text-on-surface-variant border-l border-outline-variant/40 pl-3">Cabo Frio • Fundada em 1932</span>'
    '</a>'
)

for fname in ["guia-turismo.html", "hub-associado.html", "observatorio-economico.html", "ofertas-prime.html"]:
    with open(fname, "r", encoding="utf-8") as f:
        content = f.read()
    new_content, count = pattern2.subn(replacement2, content)
    print(f"{fname}: {count} matches replaced")
    with open(fname, "w", encoding="utf-8") as f:
        f.write(new_content)
