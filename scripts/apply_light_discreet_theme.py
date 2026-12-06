# -*- coding: utf-8 -*-
import re

def update_index():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Hero badge: remove anchor and black bg
    hero_badge_old = re.compile(
        r'<span class="inline-flex items-center gap-1\.5 px-3 py-1 rounded-md bg-slate-900 text-white text-xs font-semibold uppercase tracking-wider">\s*'
        r'<span class="material-symbols-outlined text-sm text-teal-400">anchor</span>\s*'
        r'Fundada em 1932 • 94 Anos\s*'
        r'</span>',
        re.DOTALL
    )
    hero_badge_new = (
        '<span class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-teal-50 border border-teal-200/80 text-teal-900 text-xs font-semibold uppercase tracking-wider shadow-sm">\n'
        '                <span class="w-2 h-2 rounded-full bg-teal-600 animate-pulse"></span>\n'
        '                Fundada em 1932 • 94 Anos\n'
        '              </span>'
    )
    assert hero_badge_old.search(content), "hero badge not found in index.html"
    content = hero_badge_old.sub(hero_badge_new, content, count=1)

    # 2. Hero image container bg-slate-900 -> bg-slate-100
    content = content.replace(
        'aspect-[4/3] bg-slate-900 border border-surface-border',
        'aspect-[4/3] bg-slate-100 border border-surface-border'
    )

    # 3. Card image containers bg-slate-900 -> bg-slate-100
    content = content.replace('overflow-hidden bg-slate-900', 'overflow-hidden bg-slate-100')

    # 4. Badges on card images: bg-slate-900/90 text-white -> bg-white/95 text-teal-900 border border-slate-200/80 shadow-sm
    content = content.replace(
        'rounded bg-slate-900/90 text-white text-[10px] font-bold uppercase tracking-wider',
        'rounded-md bg-white/95 text-teal-900 text-[10px] font-bold uppercase tracking-wider border border-slate-200/80 shadow-sm'
    )

    # 5. Buttons with bg-primary in index.html
    # Memorial button
    content = content.replace(
        'class="inline-flex items-center gap-2 px-5 py-3 bg-primary hover:bg-slate-800 text-white rounded-lg text-sm font-semibold transition-colors"',
        'class="inline-flex items-center gap-2 px-5 py-3 rounded-xl glass-btn-primary font-semibold text-sm shadow-md transition-all"'
    )
    # Sede button
    content = content.replace(
        'class="flex-1 text-center py-3 bg-primary hover:bg-slate-800 text-white rounded-lg text-xs sm:text-sm font-semibold transition-colors"',
        'class="flex-1 text-center py-3 rounded-xl glass-btn-primary font-semibold text-xs sm:text-sm shadow-md transition-all"'
    )

    # 6. Replace heavy black footer
    footer_old_pattern = re.compile(
        r'<footer class="bg-primary text-slate-300 pt-16 pb-10 border-t border-slate-800">.*?</footer>',
        re.DOTALL
    )
    footer_new = '''<footer class="w-full bg-white/75 backdrop-blur-2xl border-t border-slate-200/80 text-slate-600 pt-16 pb-10 mt-16 shadow-[0_-4px_30px_rgba(0,0,0,0.02)]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-8 mb-12">
        
        <!-- Col 1: Brand Info -->
        <div class="lg:col-span-2 flex flex-col gap-4">
          <div class="flex items-center gap-3">
            <img src="assets/img/logo-acia.png" alt="ACIA Cabo Frio" class="h-10 w-auto" onerror="this.src='https://lh3.googleusercontent.com/aida/AEtjO1VdJhhekqvBRl6MKc7M51Q4Dm6mL_JIl-PgOkYxj98N2PWKlQfVhfXwbPbTXtyCLO7NWI7pupmf1z0UBM6qf4irQM4d97RlrJa3k0D3GyfQUSzONRllrAULSfjlFfB7moXuJOGK1t1UmL6Zhdf2G4kLsyYGMki6qjy0LSHPrfzAgSoc7vGqVXVu0AJR-ZtmxsegI8XkBD3vhx9rAu2BomSbQjcgSrXxTIjDOoPVhznhCw'"/>
            <div>
              <span class="font-headline font-bold text-lg text-slate-900 block leading-none">ACIA CABO FRIO</span>
              <span class="text-xs text-slate-500 font-medium">Associação Comercial, Industrial e Turística</span>
            </div>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed max-w-sm">
            Fundada em 24 de julho de 1932. Representamos os empresários de Cabo Frio na defesa dos interesses da livre iniciativa, gerando desenvolvimento sustentável e fortalecendo os polos comerciais e turísticos do município.
          </p>
          <div class="text-xs text-slate-500 font-semibold">
            <span>CNPJ: 28.849.867/0001-35</span>
          </div>
        </div>

        <!-- Col 2: Portais Oficiais -->
        <div>
          <h3 class="font-headline text-sm font-bold text-slate-900 uppercase tracking-wider mb-3">Portais Oficiais</h3>
          <ul class="space-y-2 text-xs">
            <li><a href="guia-turismo.html" class="text-slate-600 hover:text-teal-700 transition-colors">Guia Turismo 365 Dias</a></li>
            <li><a href="observatorio-economico.html" class="text-slate-600 hover:text-teal-700 transition-colors">Observatório Econômico</a></li>
            <li><a href="ofertas-prime.html" class="text-slate-600 hover:text-teal-700 transition-colors">Portal Ofertas Prime</a></li>
            <li><a href="memorial-90-anos.html" class="text-slate-600 hover:text-teal-700 transition-colors">Memorial 90+ Anos</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Central de Atendimento</a></li>
          </ul>
        </div>

        <!-- Col 3: Serviços Empresariais -->
        <div>
          <h3 class="font-headline text-sm font-bold text-slate-900 uppercase tracking-wider mb-3">Serviços Oficiais</h3>
          <ul class="space-y-2 text-xs">
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Certificado Digital (e-CPF/CNPJ)</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Consulta Boa Vista SCPC</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Plano Unimed Corporativo</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Assessoria Jurídica Semanal</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Locação de Salas &amp; Auditório</a></li>
            <li><a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Capacitação Sebrae &amp; Senac</a></li>
          </ul>
        </div>

        <!-- Col 4: Contato & Sedes -->
        <div>
          <h3 class="font-headline text-sm font-bold text-slate-900 uppercase tracking-wider mb-3">Atendimento</h3>
          <div class="space-y-2 text-xs text-slate-600">
            <p><strong class="text-slate-800">Sede Centro:</strong><br/>Av. Henrique Terra, Centro</p>
            <p class="pt-1"><strong class="text-slate-800">Telefone:</strong><br/><a href="tel:2230584186" class="hover:text-teal-700 transition-colors">(22) 3058-4186</a></p>
            <p><strong class="text-slate-800">E-mail:</strong><br/><a href="mailto:contato@aciacabofrio.com.br" class="hover:text-teal-700 transition-colors">contato@aciacabofrio.com.br</a></p>
          </div>
        </div>

      </div>

      <!-- Bottom Bar -->
      <div class="pt-8 border-t border-slate-200/80 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
        <div>
          &copy; 1932 – 2026 ACIA Cabo Frio. Todos os direitos reservados.
        </div>
        <div class="flex items-center gap-4">
          <a href="memorial-90-anos.html" class="hover:text-teal-700 transition-colors">Estatuto Social</a>
          <span>•</span>
          <a href="contato.html" class="hover:text-teal-700 transition-colors">Ouvidoria</a>
          <span>•</span>
          <a href="contato.html" class="hover:text-teal-700 transition-colors">Privacidade &amp; LGPD</a>
        </div>
      </div>

    </div>
  </footer>'''
    assert footer_old_pattern.search(content), "footer not found in index.html"
    content = footer_old_pattern.sub(footer_new, content, count=1)

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("index.html updated successfully.")


def update_ofertas_prime():
    with open('ofertas-prime.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove anchor icon ligature
    content = content.replace(
        '<span class="material-symbols-outlined text-secondary text-[32px]">anchor</span>',
        '<span class="material-symbols-outlined text-secondary text-[32px]">explore</span>'
    )
    # 2. Replace 'ancoramos' with 'impulsionamos'
    content = content.replace(
        'Há mais de 9 décadas ancoramos o desenvolvimento',
        'Há mais de 9 décadas impulsionamos o desenvolvimento'
    )

    with open('ofertas-prime.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("ofertas-prime.html updated successfully.")


def update_contato():
    with open('contato.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Badge Sede Centro
    content = content.replace(
        '<span class="px-3 py-1 rounded-full bg-primary text-white text-xs font-bold uppercase tracking-wider">',
        '<span class="px-3.5 py-1.5 rounded-full bg-teal-50 border border-teal-200/80 text-teal-900 text-xs font-bold uppercase tracking-wider shadow-sm">'
    )

    # 2. Black footer -> Light discreet glass footer
    footer_old = re.compile(r'<footer class="bg-primary text-slate-300 pt-14 pb-8 border-t border-slate-800">.*?</footer>', re.DOTALL)
    footer_new = '''<footer class="w-full bg-white/75 backdrop-blur-2xl border-t border-slate-200/80 text-slate-600 pt-12 pb-8 mt-12 shadow-[0_-4px_20px_rgba(0,0,0,0.02)]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex flex-col md:flex-row items-center justify-between gap-4 text-xs">
        <div>&copy; 1932 – 2026 ACIA Cabo Frio. Atendimento &amp; Relações Institucionais.</div>
        <div class="flex gap-4 font-medium">
          <a href="index.html" class="text-slate-600 hover:text-teal-700 transition-colors">Início</a>
          <a href="ofertas-prime.html" class="text-slate-600 hover:text-teal-700 transition-colors">Ofertas Prime</a>
          <a href="guia-turismo.html" class="text-slate-600 hover:text-teal-700 transition-colors">Guia Turismo</a>
          <a href="observatorio-economico.html" class="text-slate-600 hover:text-teal-700 transition-colors">Observatório</a>
        </div>
      </div>
    </div>
  </footer>'''
    assert footer_old.search(content), "footer not found in contato.html"
    content = footer_old.sub(footer_new, content, count=1)

    with open('contato.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("contato.html updated successfully.")


def update_memorial():
    with open('memorial-90-anos.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Dark hero section -> Light discreet elegant section
    hero_old = re.compile(
        r'<section class="bg-primary text-white py-16 lg:py-24 relative overflow-hidden">.*?</section>',
        re.DOTALL
    )
    hero_new = '''<section class="bg-gradient-to-br from-white via-teal-50/50 to-slate-50/80 text-slate-800 py-16 lg:py-24 relative overflow-hidden border-b border-surface-border">
      <div class="absolute -right-20 -top-20 w-96 h-96 bg-teal-200/20 rounded-full blur-3xl pointer-events-none"></div>
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="max-w-3xl">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-teal-100/70 text-teal-900 border border-teal-200/80 text-xs font-semibold mb-4 shadow-sm">
            <span class="material-symbols-outlined text-sm text-teal-700">auto_stories</span>
            <span>1932 – 2026 • Nove Décadas de Tradição e Desenvolvimento</span>
          </div>
          <h1 class="font-headline text-3xl sm:text-5xl font-extrabold tracking-tight leading-tight text-slate-900">
            Memorial Histórico ACIA: Quase um Século ao Lado de Cabo Frio.
          </h1>
          <p class="text-base sm:text-lg text-slate-600 mt-4 leading-relaxed">
            Desde a fundação pelos salineiros e comerciantes de pesca em 1932 até os modernos polos de confecção e turismo sustentável, a história da ACIA se confunde com o progresso econômico e social do município.
          </p>
        </div>
      </div>
    </section>'''
    assert hero_old.search(content), "hero not found in memorial-90-anos.html"
    content = hero_old.sub(hero_new, content, count=1)

    # 2. Black footer -> Light discreet glass footer
    footer_old = re.compile(r'<footer class="bg-primary text-slate-300 pt-14 pb-8 border-t border-slate-800">.*?</footer>', re.DOTALL)
    footer_new = '''<footer class="w-full bg-white/75 backdrop-blur-2xl border-t border-slate-200/80 text-slate-600 pt-12 pb-8 mt-12 shadow-[0_-4px_20px_rgba(0,0,0,0.02)]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex flex-col md:flex-row items-center justify-between gap-4 text-xs">
        <div>&copy; 1932 – 2026 ACIA Cabo Frio. Memorial e Historiografia Oficial.</div>
        <div class="flex gap-4 font-medium">
          <a href="index.html" class="text-slate-600 hover:text-teal-700 transition-colors">Início</a>
          <a href="ofertas-prime.html" class="text-slate-600 hover:text-teal-700 transition-colors">Ofertas Prime</a>
          <a href="guia-turismo.html" class="text-slate-600 hover:text-teal-700 transition-colors">Guia Turismo 365</a>
          <a href="observatorio-economico.html" class="text-slate-600 hover:text-teal-700 transition-colors">Observatório</a>
          <a href="contato.html" class="text-slate-600 hover:text-teal-700 transition-colors">Contato</a>
        </div>
      </div>
    </div>
  </footer>'''
    assert footer_old.search(content), "footer not found in memorial-90-anos.html"
    content = footer_old.sub(footer_new, content, count=1)

    with open('memorial-90-anos.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("memorial-90-anos.html updated successfully.")


def update_guia_turismo():
    with open('guia-turismo.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Alt text clean
    content = content.replace('anchored near turquoise clear water', 'near turquoise clear water')

    # 2. Feature Card: Seal of Tourism Quality (L355)
    # <div class="lg:col-span-4 bg-primary text-on-primary p-space-lg rounded-2xl shadow-xl relative overflow-hidden flex flex-col justify-between">
    seal_old = (
        '<div class="lg:col-span-4 bg-primary text-on-primary p-space-lg rounded-2xl shadow-xl relative overflow-hidden flex flex-col justify-between">\n'
        '<div class="absolute -right-8 -bottom-8 opacity-10 pointer-events-none">\n'
        '<span class="material-symbols-outlined text-[160px]">shield</span>\n'
        '</div>\n'
        '<div>\n'
        '<div class="flex items-center justify-between mb-space-sm">\n'
        '<span class="material-symbols-outlined text-secondary-fixed text-[32px]">workspace_premium</span>\n'
        '<span class="font-label-sm text-label-sm px-space-xs py-0.5 rounded bg-surface-container-highest/20 text-secondary-fixed uppercase">Normativa Oficial</span>\n'
        '</div>\n'
        '<h2 class="font-headline-sm text-headline-sm text-on-primary" id="txt-seal-title">Selo de Qualidade ACIA &amp; ABIH-RJ</h2>\n'
        '<p class="font-body-sm text-body-sm text-on-primary-container mt-space-xs" id="txt-seal-desc">\n'
        '            Certificação concedida aos estabelecimentos que mantêm conformidade tributária, boas práticas sanitárias, acessibilidade motora e quadro funcional capacitado em qualquer época do ano.\n'
        '          </p>\n'
        '</div>\n'
        '<div class="mt-space-lg pt-space-sm bg-surface-container-highest/10 p-space-sm rounded-xl">\n'
        '<div class="flex items-center gap-space-xs">\n'
        '<span class="material-symbols-outlined text-secondary-fixed text-[18px]">fact_check</span>\n'
        '<span class="font-label-md text-label-md text-on-primary font-semibold" id="txt-seal-sub">100% dos estabelecimentos credenciados</span>\n'
        '</div>\n'
        '<p class="font-label-sm text-label-sm text-on-primary-container mt-1">Conformidade e hospitalidade certificada para sua família e eventos corporativos.</p>\n'
        '</div>'
    )
    seal_new = (
        '<div class="lg:col-span-4 bg-white/90 backdrop-blur-xl border border-teal-200/70 p-space-lg rounded-2xl shadow-lg relative overflow-hidden flex flex-col justify-between text-slate-800">\n'
        '<div class="absolute -right-8 -bottom-8 opacity-5 pointer-events-none text-teal-800">\n'
        '<span class="material-symbols-outlined text-[160px]">shield</span>\n'
        '</div>\n'
        '<div>\n'
        '<div class="flex items-center justify-between mb-space-sm">\n'
        '<span class="material-symbols-outlined text-teal-700 text-[32px]">workspace_premium</span>\n'
        '<span class="font-label-sm text-label-sm px-space-xs py-0.5 rounded bg-teal-50 border border-teal-200/80 text-teal-800 uppercase font-semibold">Normativa Oficial</span>\n'
        '</div>\n'
        '<h2 class="font-headline-sm text-headline-sm text-slate-900 font-bold" id="txt-seal-title">Selo de Qualidade ACIA &amp; ABIH-RJ</h2>\n'
        '<p class="font-body-sm text-body-sm text-slate-600 mt-space-xs" id="txt-seal-desc">\n'
        '            Certificação concedida aos estabelecimentos que mantêm conformidade tributária, boas práticas sanitárias, acessibilidade motora e quadro funcional capacitado em qualquer época do ano.\n'
        '          </p>\n'
        '</div>\n'
        '<div class="mt-space-lg pt-space-sm bg-teal-50/70 border border-teal-100 p-space-sm rounded-xl">\n'
        '<div class="flex items-center gap-space-xs">\n'
        '<span class="material-symbols-outlined text-teal-700 text-[18px]">fact_check</span>\n'
        '<span class="font-label-md text-label-md text-slate-900 font-semibold" id="txt-seal-sub">100% dos estabelecimentos credenciados</span>\n'
        '</div>\n'
        '<p class="font-label-sm text-label-sm text-slate-600 mt-1">Conformidade e hospitalidade certificada para sua família e eventos corporativos.</p>\n'
        '</div>'
    )
    if seal_old in content:
        content = content.replace(seal_old, seal_new)
    else:
        # Regex fallback
        content = re.sub(
            r'<div class="lg:col-span-4 bg-primary text-on-primary p-space-lg rounded-2xl shadow-xl relative overflow-hidden flex flex-col justify-between">',
            r'<div class="lg:col-span-4 bg-white/90 backdrop-blur-xl border border-teal-200/70 p-space-lg rounded-2xl shadow-lg relative overflow-hidden flex flex-col justify-between text-slate-800">',
            content
        )

    # 3. Feature Card at L882
    content = content.replace(
        '<div class="lg:col-span-5 bg-primary text-on-primary p-space-lg rounded-xl shadow-xl flex flex-col justify-between relative overflow-hidden">',
        '<div class="lg:col-span-5 bg-white/90 backdrop-blur-xl border border-teal-200/70 p-space-lg rounded-xl shadow-lg flex flex-col justify-between relative overflow-hidden text-slate-800">'
    )

    # 4. Institutional CTA Banner (L1114)
    cta_banner_old = (
        '<div class="bg-primary text-on-primary p-space-xl rounded-2xl shadow-xl flex flex-col lg:flex-row items-center justify-between gap-space-lg">'
    )
    cta_banner_new = (
        '<div class="bg-white/85 backdrop-blur-2xl border border-teal-200/80 text-slate-800 p-space-xl rounded-2xl shadow-xl flex flex-col lg:flex-row items-center justify-between gap-space-lg">'
    )
    content = content.replace(cta_banner_old, cta_banner_new)
    content = content.replace(
        '<h2 class="font-headline-lg text-headline-lg text-on-primary">É empresário da hospitalidade ou comércio?</h2>',
        '<h2 class="font-headline-lg text-headline-lg text-slate-900 font-bold">É empresário da hospitalidade ou comércio?</h2>'
    )
    content = content.replace(
        '<p class="font-body-md text-body-md text-on-primary-container">',
        '<p class="font-body-md text-body-md text-slate-600">'
    )

    with open('guia-turismo.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("guia-turismo.html updated successfully.")


def update_observatorio():
    with open('observatorio-economico.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. IPTU 40% Relief Banner (L543)
    content = content.replace(
        '<div class="bg-primary text-on-primary rounded-xl p-space-lg md:p-space-xl relative overflow-hidden shadow-xl">',
        '<div class="bg-white/90 backdrop-blur-2xl border border-teal-200/80 text-slate-800 rounded-xl p-space-lg md:p-space-xl relative overflow-hidden shadow-xl">'
    )
    content = content.replace(
        '<h2 class="font-headline-lg text-headline-lg text-on-primary tracking-tight">',
        '<h2 class="font-headline-lg text-headline-lg text-slate-900 font-bold tracking-tight">'
    )
    content = content.replace(
        '<p class="font-body-md text-body-md text-on-primary-container max-w-2xl">',
        '<p class="font-body-md text-body-md text-slate-600 max-w-2xl">'
    )
    content = content.replace('bg-inverse-surface/80', 'bg-slate-50 border border-slate-200/70')
    content = content.replace('text-inverse-on-surface', 'text-slate-700')

    with open('observatorio-economico.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("observatorio-economico.html updated successfully.")

if __name__ == '__main__':
    update_index()
    update_ofertas_prime()
    update_contato()
    update_memorial()
    update_guia_turismo()
    update_observatorio()
