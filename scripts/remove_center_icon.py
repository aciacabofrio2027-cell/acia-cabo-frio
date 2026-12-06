# -*- coding: utf-8 -*-
import glob, re

pattern = re.compile(
    r'\s*<!--\s*Centro:\s*Imagem\s*[^\n]*-->\s*'
    r'<div class="absolute left-1/2 -translate-x-1/2 flex items-center justify-center pointer-events-auto">\s*'
    r'<a href="index\.html" class="flex items-center justify-center group" aria-label="ACIA Cabo Frio">\s*'
    r'<div class="p-1\.5 sm:p-2 rounded-2xl bg-white/60 border border-white/80 shadow-\[0_4px_20px_rgba\(0,0,0,0\.04\),inset_0_1px_1\.5px_rgba\(255,255,255,1\)\] backdrop-blur-md transition-all duration-300 group-hover:scale-110 group-hover:bg-white/90 group-hover:shadow-\[0_8px_25px_rgba\(13,148,136,0\.15\),inset_0_1px_2px_#ffffff\]">\s*'
    r'<img src="assets/img/icone\.png" alt="ACIA" class="h-9 w-9 sm:h-10 sm:w-10 object-contain drop-shadow-sm transition-transform"/>\s*'
    r'</div>\s*'
    r'</a>\s*'
    r'</div>',
    re.DOTALL
)

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if pattern.search(content):
        content = pattern.sub('', content, count=1)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Removed center icon from {f}")
    else:
        # Check if there is any other icone.png in header
        m = re.search(r'<div class="absolute left-1/2 -translate-x-1/2.*?</div>\s*</a>\s*</div>', content, re.DOTALL)
        if m:
            content = content[:m.start()] + content[m.end():]
            with open(f, 'w', encoding='utf-8') as file:
                file.write(content)
            print(f"Removed center icon (fallback) from {f}")
        else:
            print(f"No center icon found in {f}")
