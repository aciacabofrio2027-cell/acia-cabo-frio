import re

def build_nav_html(active_id):
    links = [
        ("index.html", "inicio", "Início"),
        ("hub-associado.html", "hub-do-associado", "Hub do Associado"),
        ("guia-turismo.html", "guia-turismo-365", "Guia Turismo 365"),
        ("observatorio-economico.html", "observatorio-economico", "Observatório Econômico"),
        ("ofertas-prime.html", "inicio-e-ofertas-prime", "Ofertas Prime"),
        ("memorial-90-anos.html", "memorial-90-anos", "Memorial 90+ Anos"),
        ("contato.html", "contato", "Contato & Sedes"),
    ]

    desktop_links = []
    for href, link_id, label in links:
        if link_id == active_id:
            desktop_links.append(f'<a aria-current="page" class="font-label-lg text-label-lg transition-colors whitespace-nowrap text-secondary font-bold border-b-2 border-secondary pb-0.5" href="{href}">{label}</a>')
        else:
            desktop_links.append(f'<a class="font-label-lg text-label-lg text-on-surface-variant hover:text-on-surface transition-colors whitespace-nowrap" href="{href}">{label}</a>')

    desktop_nav = '\n'.join(desktop_links)

    mobile_links = []
    for href, link_id, label in links:
        if link_id == active_id:
            mobile_links.append(f'''<a href="{href}" class="flex items-center justify-between px-3 py-2.5 rounded-lg bg-secondary/10 text-secondary font-semibold text-sm">
          <span>{label}</span>
          <span class="material-symbols-outlined text-sm">arrow_forward</span>
        </a>''')
        else:
            mobile_links.append(f'''<a href="{href}" class="flex items-center justify-between px-3 py-2.5 rounded-lg text-on-surface hover:bg-surface-container-low font-medium text-sm">
          <span>{label}</span>
          <span class="material-symbols-outlined text-sm text-outline">arrow_forward</span>
        </a>''')

    mobile_nav = '\n'.join(mobile_links)

    nav_block = f'''
    <nav class="hidden xl:flex items-center gap-space-lg">
{desktop_nav}
    </nav>
    <div class="flex items-center gap-space-md flex-shrink-0">
      <a class="relative inline-flex items-center gap-space-xs px-space-md py-space-sm bg-primary text-on-primary rounded-lg font-label-lg text-label-lg hover:bg-inverse-surface transition-all shadow-[0_1px_3px_0_rgba(15,23,42,0.05)]" href="hub-associado.html#simulador">
        <span class="w-2 h-2 rounded-full bg-tertiary-fixed-dim ring-2 ring-tertiary-fixed"></span>
        <span>Seja um Associado ACIA</span>
      </a>
      <a href="hub-associado.html" title="Hub do Associado" class="w-8 h-8 rounded-full bg-primary flex items-center justify-center hover:bg-inverse-surface transition-colors">
        <span class="material-symbols-outlined text-on-primary text-[18px]">person</span>
      </a>
      <!-- Mobile Menu Button -->
      <button id="mobile-menu-btn" type="button" aria-label="Menu" class="xl:hidden w-8 h-8 rounded-lg bg-surface-container-high flex items-center justify-center text-on-surface hover:bg-surface-container transition-colors">
        <span class="material-symbols-outlined text-[20px]" id="mobile-menu-icon">menu</span>
      </button>
    </div>
  </div>

  <!-- Mobile Drawer Menu -->
  <div id="mobile-menu-drawer" class="hidden xl:hidden bg-surface border-b border-surface-container px-4 pt-3 pb-6 shadow-xl transition-all">
    <div class="flex flex-col gap-2">
{mobile_nav}
      <div class="pt-3 border-t border-surface-container flex flex-col gap-2">
        <div class="text-xs text-on-surface-variant flex items-center justify-between">
          <span>Sede Centro: (22) 3058-4186</span>
          <span class="text-secondary font-semibold">09h às 18h</span>
        </div>
        <a href="hub-associado.html#simulador" class="w-full text-center py-2.5 bg-primary text-on-primary rounded-lg text-sm font-semibold hover:bg-inverse-surface transition-colors">
          Filie-se à ACIA Online
        </a>
      </div>
    </div>
  </div>
'''
    return nav_block

def process_file(src_path, dst_path, active_id, title):
    with open(src_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Favicon and Title
    if '<head>' in content:
        head_inject = f'''<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <link rel="icon" type="image/png" href="assets/img/logo-acia.png"/>'''
        content = re.sub(r'<head>\s*<meta charset="utf-8"/?>', head_inject, content, count=1)

    # 2. Make logo clickable to index.html
    # Pattern: <div class="flex items-center gap-space-md flex-shrink-0"><img ... /><div class="flex flex-col"><span class="font-headline-sm ...>ACIA</span>...</div></div>
    logo_pattern = r'(<div class="flex items-center gap-space-md flex-shrink-0">)(\s*<img[^>]+>)(\s*<div class="flex flex-col">.*?</div>\s*</div>)'
    def logo_repl(m):
        return f'<a href="index.html" class="flex items-center gap-space-md flex-shrink-0 hover:opacity-90 transition-opacity">{m.group(2)}{m.group(3)}</a>'
    content = re.sub(logo_pattern, logo_repl, content, flags=re.DOTALL)

    # 3. Replace nav and right items inside header
    nav_pattern = r'<nav class="hidden xl:flex items-center gap-space-lg".*?</header>'
    new_nav_block = build_nav_html(active_id) + '</header>'
    content = re.sub(nav_pattern, new_nav_block, content, flags=re.DOTALL)

    # 4. In footer: replace dead '#' links with real page links
    content = content.replace('href="#"', 'href="index.html"')
    # replace specific data-paths if any remaining
    content = re.sub(r'data-path="inicio-e-ofertas-prime"\s+href="[^"]*"', 'href="ofertas-prime.html"', content)
    content = re.sub(r'data-path="guia-turismo-365"\s+href="[^"]*"', 'href="guia-turismo.html"', content)
    content = re.sub(r'data-path="observatorio-economico"\s+href="[^"]*"', 'href="observatorio-economico.html"', content)
    content = re.sub(r'data-path="hub-do-associado"\s+href="[^"]*"', 'href="hub-associado.html"', content)
    content = re.sub(r'data-path="memorial-90-anos"\s+href="[^"]*"', 'href="memorial-90-anos.html"', content)
    content = re.sub(r'data-path="seja-um-associado-acia"\s+href="[^"]*"', 'href="hub-associado.html#simulador"', content)

    # 5. Add mobile menu script before </body>
    script_inject = '''
  <script>
    // Universal Mobile Menu Toggle
    (function() {
      const btn = document.getElementById('mobile-menu-btn');
      const drawer = document.getElementById('mobile-menu-drawer');
      const icon = document.getElementById('mobile-menu-icon');
      if (btn && drawer) {
        btn.addEventListener('click', function(e) {
          e.stopPropagation();
          const isHidden = drawer.classList.contains('hidden');
          if (isHidden) {
            drawer.classList.remove('hidden');
            if (icon) icon.textContent = 'close';
          } else {
            drawer.classList.add('hidden');
            if (icon) icon.textContent = 'menu';
          }
        });
        document.addEventListener('click', function(e) {
          if (!drawer.contains(e.target) && !btn.contains(e.target) && !drawer.classList.contains('hidden')) {
            drawer.classList.add('hidden');
            if (icon) icon.textContent = 'menu';
          }
        });
      }
    })();
  </script>
</body>'''
    content = content.replace('</body>', script_inject)

    with open(dst_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated {dst_path} successfully ({len(content)} bytes)")

# Run conversions
process_file('hub_do_associado_simulador/code.html', 'hub-associado.html', 'hub-do-associado', 'Hub do Associado & Simulador de Mensalidade | ACIA Cabo Frio')
process_file('guia_turismo_365_dias/code.html', 'guia-turismo.html', 'guia-turismo-365', 'Guia Oficial de Turismo 365 Dias | ACIA Cabo Frio')
process_file('observat_rio_econ_mico_calend_rio/code.html', 'observatorio-economico.html', 'observatorio-economico', 'Observatório Econômico & Radiografia Municipal | ACIA Cabo Frio')
process_file('portal_acia_ofertas_prime/code.html', 'ofertas-prime.html', 'inicio-e-ofertas-prime', 'Portal ACIA Ofertas Prime — Clube de Benefícios | Cabo Frio')
